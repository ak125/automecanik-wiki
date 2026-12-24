#!/usr/bin/env python3
"""
semantic_review — auto-review de sens d'une fiche WIKI (ADR-119 D2, D3, D8).

Module déterministe : il n'appelle aucun modèle. Les passes de détection et les réfutateurs
tournent hors du dépôt, sur le paquet que ce module produit ; ce module :

  - découpe le texte publié en segments (`segments`) : un par champ du frontmatter publié, un
    par bloc du corps ;
  - calcule la clé de relecture (`review_key`) : empreinte du texte publié, captures RAW citées,
    révision du protocole ;
  - valide et dépose une exécution sous `_audit/semantic-review/<slug>/<clé>/<sha256>.json`
    (`record_run`), sans verdict ;
  - recalcule le verdict de chaque exécution (`evaluate_run`) et l'état de la condition D3
    (`review_status`) pour `promotion_decision.py`, seul décideur ;
  - pour une relecture de suite, recalcule depuis les exécutions versionnées de sa base ce qui a
    changé et les remarques bloquantes à lever (`follow_up_context`).

Fail-closed : une exécution absente, périmée, incomplète, en erreur ou illisible ne donne jamais
`pass`. Un FAIL sur une clé n'est jamais remplacé par un PASS sur la même clé : les exécutions
sont adressées par leur contenu, et une exécution versionnée puis retirée de l'arbre est un trou
d'historique qui bloque. Protocole et usage : `_meta/semantic-review.md`.

CLI : `semantic_review.py packet|record|verdict FICHE ...` (voir `--help`).
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path, PurePosixPath

import yaml
from jsonschema import Draft202012Validator
from markdown_it import MarkdownIt

SCRIPTS_DIR = Path(__file__).resolve().parent
SCHEMA_VERSION = "semantic-review/v1"
PACKET_SCHEMA_VERSION = "semantic-review-packet/v1"
REVIEW_DIR = Path("_audit") / "semantic-review"
RUN_SCHEMA_RELPATH = Path("_meta") / "schema" / "semantic-review-run.schema.json"

# Protocole D2. Le durcir (passes ou réfutateurs plus nombreux, classe bloquante ajoutée) = PR
# WIKI ; l'assouplir = ADR. Toute modification change `protocol_revision`, donc la clé : les
# exécutions déjà versionnées deviennent périmées.
PROTOCOL = {
    "detection_passes_min": 2,
    "refuters_min": 3,
    "refutation": "unanimous_with_capture_passage",
    # Seule exception au passage de capture : un candidat qui ne vise que des omissions peut aussi être
    # réfuté par un passage de la fiche, pris dans un segment que cette liste désigne (`body:` : tout le
    # corps).
    "omission_refutation": "unanimous_with_capture_or_fiche_passage",
    "fiche_passage_segments": ["body:", "fm:diagnostic_relations", "fm:entity_data"],
    # Classe -> segments jugés seuls : les pages ne reçoivent que `entity_data`, donc une omission de
    # sécurité relevée dans ce segment ne se réfute que par un passage de ce segment (ou une capture).
    "own_segment_omissions": {"securite": ["fm:entity_data"]},
    "classes": ["valeur", "securite", "sens", "formulation"],
    "blocking_classes": ["valeur", "securite", "sens"],
    # Classe -> classe retenue pour une omission confirmée dont tous les réfutateurs disent qu'elle ne
    # change aucun des points de `stake_criteria`. Un seul doute, et la classe d'origine reste.
    "no_stake_omissions": {"sens": "formulation"},
    "stake_criteria": ["geste", "cas_vise", "risque", "attribution"],
    # Relecture de suite : les unités changées depuis une base relue en entier, et chaque remarque
    # bloquante de cette base, levée à l'unanimité avec un passage.
    "follow_up": "changed_units_and_every_blocking_remark",
    "follow_up_units": 1,
    "segmenter": 1,
}

VERDICT_PASS = "PASS"
VERDICT_FAIL = "FAIL"
VERDICT_INCOMPLETE = "INCOMPLETE"
VERDICT_ERROR = "ERROR"

_CID = re.compile(r"\Asha256:[0-9a-f]{64}\Z")
_RUN_NAME = re.compile(r"\A[0-9a-f]{64}\.json\Z")
# Blocs feuilles du corps : chacun ouvre un segment. Une ligne de tableau est un bloc à part
# entière ; une ligne non blanche qu'aucun bloc ne porte (séparateur de tableau, marqueur de
# liste vide) prolonge le segment contigu.
_BOLD_TITLE = re.compile(r"\A\*\*[^\n]+\*\*\s*\Z")
_LEAF_BLOCKS = frozenset({"paragraph_open", "heading_open", "fence", "code_block",
                          "html_block", "hr", "tr_open"})
_MARKDOWN = MarkdownIt("commonmark").enable("table")


class ReviewInputUnavailable(Exception):
    """Entrée absente du contexte évalué (racine ou capture RAW, historique git, schéma) :
    défaut d'infrastructure, jamais un verdict sur le contenu."""


class RunInvalid(Exception):
    """Exécution illisible : schéma, références internes, nom ou clé incohérents."""


class BaseRejected(Exception):
    """Base inadmissible pour une relecture de suite : une relecture complète est nécessaire."""


def _canonical_json(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def protocol_revision() -> str:
    return _sha256_text(_canonical_json(PROTOCOL))


# --- Texte publié, segments et clé -------------------------------------------------------

def _yaml(value) -> str:
    return yaml.safe_dump(value, allow_unicode=True, sort_keys=True)


def published_text(fm: dict, body: str) -> str:
    """Texte publié relu : le frontmatter publié (sans cachets de promotion, voir
    `promotion_decision._published_frontmatter`), puis le corps."""
    return f"{_yaml(fm)}---\n{body}"


def parse_published_text(text: str) -> tuple[dict, str]:
    """Inverse de `published_text` ; ValueError si l'aller-retour ne rend pas le même texte."""
    head, separator, body = text.partition("\n---\n")
    try:
        fm = yaml.safe_load(head)
    except yaml.YAMLError as exc:
        raise ValueError(f"published_text_malformed: {exc}") from exc
    if not separator or not isinstance(fm, dict) or published_text(fm, body) != text:
        raise ValueError("published_text_malformed: aller-retour différent")
    return fm, body


def _body_blocks(body: str) -> list[tuple[int, str]]:
    """Blocs du corps, avec le numéro de leur première ligne."""
    lines = body.split("\n")
    owner: dict[int, int] = {}
    for index, token in enumerate(_MARKDOWN.parse(body)):
        if token.type in _LEAF_BLOCKS and token.map:
            for line in range(*token.map):
                owner.setdefault(line, index)
    groups: list[list[str]] = []
    starts: list[int] = []
    current, contiguous = None, False
    for number, line in enumerate(lines):
        block = owner.get(number)
        if block is not None:
            if contiguous and block == current:
                groups[-1].append(line)
            else:
                groups.append([line])
                starts.append(number)
            current, contiguous = block, True
        elif line.strip():
            if contiguous:
                groups[-1].append(line)
            else:
                groups.append([line])
                starts.append(number)
                current = None
            contiguous = True
        else:
            current, contiguous = None, False
    return [(start, "\n".join(group)) for start, group in zip(starts, groups)]


def _body_groups(body: str) -> list[str]:
    return [text for _, text in _body_blocks(body)]


def segments(fm: dict, body: str) -> list[dict]:
    """Découpage déterministe du texte publié (ADR-119 D2, complétude) : `fm:<champ>` pour chaque
    champ du frontmatter publié, puis `body:<n>` pour chaque bloc du corps. Toute ligne non blanche
    du corps appartient à un et un seul segment."""
    parts = [(f"fm:{key}", _yaml({key: fm[key]})) for key in sorted(fm, key=str)]
    parts += [(f"body:{n}", text) for n, text in enumerate(_body_groups(body), start=1)]
    return [{"id": sid, "sha256": _sha256_text(text), "text": text} for sid, text in parts]


# --- Unités d'une relecture de suite -------------------------------------------------------

def _leaf_units(value, path: tuple):
    if isinstance(value, dict) and value:
        for key in sorted(value, key=str):
            yield from _leaf_units(value[key], (*path, key))
        return
    nested = value
    for key in reversed(path):
        nested = {key: nested}
    yield "fm:" + "/".join(str(k).replace("~", "~0").replace("/", "~1") for k in path), _yaml(nested)


def _block_contexts(body: str, blocks: list[tuple[int, str]]) -> list[tuple]:
    """Ce qui donne son sens à chaque bloc sans être dans son texte : titres qui le couvrent (un
    paragraphe tout en gras compte comme un titre), en-tête de son tableau, bloc qui introduit sa
    liste, phrase terminée par deux-points juste avant lui."""
    contexts: list[list] = [[] for _ in blocks]
    headings = {}
    for token in _MARKDOWN.parse(body):
        if token.type == "heading_open" and token.map:
            headings[token.map[0]] = int(token.tag[1])
        elif token.type in ("table_open", "bullet_list_open", "ordered_list_open") and token.map:
            first, end = token.map
            before = [i for i, (start, _) in enumerate(blocks) if start < first]
            inside = [i for i, (start, _) in enumerate(blocks) if first <= start < end]
            if token.type == "table_open":
                lead, inside = inside[:1], inside[1:]
            else:
                lead = before[-1:]
            for i in inside:
                contexts[i] += [(token.type, blocks[n][1]) for n in lead]
    chain: list[tuple[int, str]] = []
    for i, (start, text) in enumerate(blocks):
        level = headings.get(start) or (7 if _BOLD_TITLE.match(text) else None)
        if level:
            chain = [item for item in chain if item[0] < level]
        contexts[i] += chain
        if level:
            chain.append((level, text))
        if i and blocks[i - 1][1].rstrip(" *_").endswith(":"):
            contexts[i].append(("intro", blocks[i - 1][1]))
    return [tuple(context) for context in contexts]


def review_units(fm: dict, body: str) -> list[dict]:
    """Découpage fin d'une relecture de suite : une unité par clé terminale d'`entity_data`
    (`fm:entity_data/<clé>/<clé>`, une liste entière formant une unité), par autre champ du frontmatter
    publié et par bloc du corps. `context` : contexte d'un bloc, comparé avec son texte."""
    parts = []
    for key in sorted(fm, key=str):
        leaves = _leaf_units(fm[key], (key,)) if key == "entity_data" else [(f"fm:{key}", _yaml({key: fm[key]}))]
        parts += [(uid, text, ()) for uid, text in leaves]
    blocks = _body_blocks(body)
    parts += [(f"body:{n}", text, context)
              for n, ((_, text), context) in enumerate(zip(blocks, _block_contexts(body, blocks)), start=1)]
    if _duplicates(uid for uid, _, _ in parts):
        raise ValueError(f"units_duplicated: {_duplicates(uid for uid, _, _ in parts)}")
    return [{"id": uid, "sha256": _sha256_text(text), "text": text, "context": context}
            for uid, text, context in parts]


def follow_up_changes(base_fm: dict, base_body: str, fm: dict, body: str) -> dict:
    """Différence entre deux textes publiés. `changed` : unités du texte courant nouvelles ou
    modifiées ; `removed` : unités de la base modifiées ou retirées, sous l'id `base:<id>` ;
    `successors` : id d'une unité de la base -> ids des unités courantes qui la prolongent. Un bloc du
    corps déplacé est à la fois retiré et nouveau."""
    before, after = review_units(base_fm, base_body), review_units(fm, body)
    old = {u["id"]: u for u in before if not u["id"].startswith("body:")}
    new = {u["id"]: u for u in after if not u["id"].startswith("body:")}
    changed = [u for uid, u in new.items() if uid not in old or old[uid]["sha256"] != u["sha256"]]
    removed = [u for uid, u in old.items() if uid not in new or new[uid]["sha256"] != u["sha256"]]
    successors = {uid: [uid] if uid in new else [] for uid in old}
    old_body = [u for u in before if u["id"].startswith("body:")]
    new_body = [u for u in after if u["id"].startswith("body:")]
    matcher = difflib.SequenceMatcher(None, [(u["context"], u["text"]) for u in old_body],
                                      [(u["context"], u["text"]) for u in new_body], autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        for offset, unit in enumerate(old_body[i1:i2]):
            successors[unit["id"]] = ([new_body[j1 + offset]["id"]] if tag == "equal"
                                      else [u["id"] for u in new_body[j1:j2]])
        if tag != "equal":
            removed += old_body[i1:i2]
            changed += new_body[j1:j2]

    def unit(item, prefix=""):
        return {"id": prefix + item["id"], "sha256": item["sha256"], "text": item["text"]}

    return {"changed": [unit(u) for u in changed], "removed": [unit(u, "base:") for u in removed],
            "successors": successors}


def _segment_of(unit_id: str) -> str:
    """Segment du texte publié auquel appartient une unité."""
    return unit_id.removeprefix("base:").split("/", 1)[0]


def cited_captures(fm: dict) -> list[dict]:
    """Captures RAW citées (`source_refs` de kind `raw`), triées et dédoublonnées. Une capture
    sans `cid` ou à chemin non relatif ne peut pas lier la relecture à ses octets : ValueError."""
    refs = fm.get("source_refs")
    if refs is None:
        return []
    if not isinstance(refs, list):
        raise ValueError("source_refs_malformed: liste attendue")
    found = set()
    for i, ref in enumerate(refs):
        if not isinstance(ref, dict) or ref.get("kind") != "raw":
            continue
        path, cid = ref.get("path"), ref.get("cid")
        if not isinstance(path, str) or not path or "\\" in path:
            raise ValueError(f"capture_ref_malformed: source_refs[{i}].path")
        pure = PurePosixPath(path)
        if pure.is_absolute() or ".." in pure.parts:
            raise ValueError(f"capture_ref_malformed: source_refs[{i}].path")
        if cid is None:
            raise ValueError(f"capture_ref_unpinned: source_refs[{i}] sans cid")
        if not isinstance(cid, str) or not _CID.match(cid):
            raise ValueError(f"capture_ref_malformed: source_refs[{i}].cid")
        found.add((path, cid))
    return [{"path": path, "cid": cid} for path, cid in sorted(found)]


def review_key(fm: dict, body: str) -> tuple[str, dict]:
    """Clé D2 : sha256 du JSON canonique de {empreinte du texte publié, captures citées,
    révision du protocole}."""
    key_inputs = {"text_sha256": _sha256_text(published_text(fm, body)),
                  "captures": cited_captures(fm),
                  "protocol_revision": protocol_revision()}
    return _sha256_text(_canonical_json(key_inputs)), key_inputs


def load_captures(captures: list[dict], raw_root) -> dict:
    """Texte de chaque capture citée, ses octets vérifiés contre son `cid`."""
    root = Path(raw_root)
    if not root.is_dir():
        raise ReviewInputUnavailable("racine RAW")
    texts = {}
    for capture in captures:
        try:
            data = (root / capture["path"]).read_bytes()
        except OSError as exc:
            raise ReviewInputUnavailable(f"capture RAW {capture['path']}") from exc
        if f"sha256:{hashlib.sha256(data).hexdigest()}" != capture["cid"]:
            raise ValueError(f"capture_cid_mismatch: {capture['path']}")
        try:
            texts[(capture["path"], capture["cid"])] = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError(f"capture_not_text: {capture['path']}") from exc
    return texts


def build_packet(fm: dict, body: str, raw_root) -> dict:
    """Paquet remis aux passes et aux réfutateurs : le texte publié découpé et les captures
    citées, rien d'autre (ADR-119 D2, entrées)."""
    key, key_inputs = review_key(fm, body)
    texts = load_captures(key_inputs["captures"], raw_root)
    return {
        "schema_version": PACKET_SCHEMA_VERSION,
        "key": key,
        "key_inputs": key_inputs,
        "protocol": PROTOCOL,
        "segments": segments(fm, body),
        "captures": [{**capture, "text": texts[(capture["path"], capture["cid"])]}
                     for capture in key_inputs["captures"]],
    }


# --- Exécutions -----------------------------------------------------------------------------

def load_run_schema(wiki_root) -> dict:
    path = Path(wiki_root) / RUN_SCHEMA_RELPATH
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ReviewInputUnavailable(RUN_SCHEMA_RELPATH.as_posix()) from exc


def _duplicates(values) -> list:
    seen, dup = set(), []
    for value in values:
        if value in seen and value not in dup:
            dup.append(value)
        seen.add(value)
    return dup


def validate_run(run, schema: dict) -> None:
    """Schéma, puis références internes et clé. RunInvalid à la première incohérence."""
    errors = sorted(Draft202012Validator(schema).iter_errors(run), key=lambda e: list(e.absolute_path))
    if errors:
        raise RunInvalid("schema: " + "; ".join(
            f"{'/'.join(map(str, e.absolute_path)) or '$'}: {e.message}" for e in errors[:5]))
    problems = []
    segment_claims = {}
    for segment in run["segments"]:
        claim_ids = [c["id"] for c in segment.get("claims", [])]
        if _duplicates(claim_ids):
            problems.append(f"claims dupliquées dans {segment['id']}: {_duplicates(claim_ids)}")
        segment_claims[segment["id"]] = set(claim_ids)
    if _duplicates(s["id"] for s in run["segments"]):
        problems.append(f"segments dupliqués: {_duplicates(s['id'] for s in run['segments'])}")
    pass_ids = [p["pass_id"] for p in run["passes"]]
    if _duplicates(pass_ids):
        problems.append(f"passes dupliquées: {_duplicates(pass_ids)}")
    models = set(run["models"])
    for p in run["passes"]:
        if p["model"] not in models:
            problems.append(f"passe {p['pass_id']}: modèle non consigné")
        unknown = sorted(set(p["covered_segments"]) - set(segment_claims))
        if unknown:
            problems.append(f"passe {p['pass_id']}: segments inconnus {unknown}")
    if _duplicates(c["id"] for c in run["candidates"]):
        problems.append(f"candidats dupliqués: {_duplicates(c['id'] for c in run['candidates'])}")
    for c in run["candidates"]:
        if not set(c["raised_by"]) <= set(pass_ids):
            problems.append(f"candidat {c['id']}: passe inconnue dans raised_by")
        if c["segment_id"] not in segment_claims:
            problems.append(f"candidat {c['id']}: segment inconnu")
        elif not set(c.get("claim_ids", [])) <= segment_claims[c["segment_id"]]:
            problems.append(f"candidat {c['id']}: affirmation inconnue dans son segment")
        if _duplicates(r["refuter_id"] for r in c["refutations"]):
            problems.append(f"candidat {c['id']}: réfutateur dupliqué")
        if any(r["model"] not in models for r in c["refutations"]):
            problems.append(f"candidat {c['id']}: modèle de réfutateur non consigné")
    if _duplicates((r["run"], r["candidate"]) for r in run.get("rechecks", [])):
        problems.append("remarques vérifiées dupliquées")
    for r in run.get("rechecks", []):
        if _duplicates(v["refuter_id"] for v in r["refutations"]):
            problems.append(f"remarque {r['candidate']}: réfutateur dupliqué")
        if any(v["model"] not in models for v in r["refutations"]):
            problems.append(f"remarque {r['candidate']}: modèle de réfutateur non consigné")
    if "published_text" in run and _sha256_text(run["published_text"]) != run["key_inputs"]["text_sha256"]:
        problems.append("published_text différent de text_sha256")
    if run.get("follow_up", {}).get("base_key") == run["key"]:
        problems.append("relecture de suite sur sa propre clé")
    if _sha256_text(_canonical_json(run["key_inputs"])) != run["key"]:
        problems.append("clé différente de l'empreinte de key_inputs")
    if problems:
        raise RunInvalid("; ".join(problems))


def read_run(path: Path, schema: dict, key: str) -> dict:
    """Une exécution versionnée : nom = sha256 de ses octets, répertoire = sa clé."""
    data = path.read_bytes()
    if path.name != f"{hashlib.sha256(data).hexdigest()}.json":
        raise RunInvalid("nom différent de l'empreinte du contenu")
    try:
        run = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RunInvalid(f"JSON illisible: {exc}") from exc
    validate_run(run, schema)
    if run["key"] != key or path.parent.name != key:
        raise RunInvalid("clé différente de celle de la fiche")
    return run


def _normalize(text: str) -> str:
    return " ".join(unicodedata.normalize("NFC", text).split())


def targets_only_omissions(candidate: dict, kinds: dict) -> bool:
    """Vrai si le candidat vise au moins une affirmation et que toutes sont de kind `omission`.
    `kinds` : kind de chaque affirmation du segment visé, par id. Un candidat sans affirmation
    rattachée n'est jamais une omission prouvable par la fiche."""
    claim_ids = candidate.get("claim_ids") or []
    return bool(claim_ids) and all(kinds.get(cid) == "omission" for cid in claim_ids)


def fiche_passage_scope(candidate: dict, kinds: dict) -> list[str]:
    """Segments de la fiche dont un passage peut réfuter le candidat, au format de
    `fiche_passage_segments`. Liste vide : seule une capture le peut."""
    if not targets_only_omissions(candidate, kinds):
        return []
    segment_id = _segment_of(candidate["segment_id"])
    if segment_id in PROTOCOL["own_segment_omissions"].get(candidate["class"], []):
        return [segment_id]
    return list(PROTOCOL["fiche_passage_segments"])


def stake_applies(candidate: dict, kinds: dict) -> bool:
    """Vrai si les réfutateurs jugent aussi l'enjeu du candidat : une pure omission d'une classe de
    `no_stake_omissions`, et rien d'autre."""
    return candidate["class"] in PROTOCOL["no_stake_omissions"] and targets_only_omissions(candidate, kinds)


def _without_stake(refutation: dict) -> bool:
    stake = refutation.get("stake")
    return (isinstance(stake, dict) and set(stake) == set(PROTOCOL["stake_criteria"])
            and all(value is False for value in stake.values()))


def _in_scope(segment_id: str, scope: list[str]) -> bool:
    return any(segment_id == s or (s.endswith(":") and segment_id.startswith(s)) for s in scope)


_QUOTING = re.compile(r"[\"'\\\s]+")
# Échappements d'un scalaire YAML entre guillemets doubles ; les autres se lisent sans leur barre oblique.
_ESCAPE = re.compile(r"\\(?:x([0-9A-Fa-f]{2})|u([0-9A-Fa-f]{4})|U([0-9A-Fa-f]{8})|([0abtnvfreNLP_]))")


def _leaf_texts(value) -> list[str]:
    if isinstance(value, dict):
        return [text for item in value.values() for text in _leaf_texts(item)]
    if isinstance(value, list):
        return [text for item in value for text in _leaf_texts(item)]
    return [str(value)]


def _comparable(text: str) -> str:
    """Texte sans blancs, guillemets, apostrophes ni barres obliques inverses."""
    return _QUOTING.sub("", unicodedata.normalize("NFC", text))


def _unescaped(text: str) -> str:
    """Texte dont les échappements YAML sont décodés ; un caractère de contrôle ou blanc devient une espace."""
    def decode(match) -> str:
        code = int(match[1] or match[2] or match[3] or "20", 16)
        return chr(code) if 0x20 < code <= 0x10FFFF else " "
    return _ESCAPE.sub(decode, text)


def _writings(segment: dict) -> list[str]:
    """Écritures d'un segment où chercher un passage : son texte et, pour le frontmatter, ce texte
    sans échappements et ses valeurs décodées. La mise en forme YAML d'une valeur dépend de tout son
    contenu : comparer le seul texte ferait passer un passage inchangé pour nouveau ou disparu."""
    texts = [segment["text"]]
    if segment["id"].startswith("fm:"):
        texts.append(_unescaped(segment["text"]))
        texts.append("\n".join(_leaf_texts(yaml.safe_load(segment["text"]))))
    return [_comparable(text) for text in texts]


def _written(quote: str, writings: list[str]) -> bool:
    """Vrai si une lecture de la citation, telle quelle ou sans ses échappements, y figure."""
    readings = {_comparable(quote), _comparable(_unescaped(quote))} - {""}
    return any(reading in text for reading in readings for text in writings)


def _verdict(run: dict, fiche_segments: list[dict], capture_texts: dict,
             follow_up: dict | None) -> tuple[dict, dict, dict]:
    """Évaluation d'une exécution (voir `evaluate_run`), ses remarques bloquantes par id, et les
    remarques qu'elle n'écarte ou ne lève que par des passages de la fiche (`quotes`)."""
    allowed = {(c["path"], c["cid"]) for c in run["key_inputs"]["captures"]}
    sources = {ref: _normalize(text) for ref, text in capture_texts.items() if ref in allowed}
    fiche = {s["id"]: _normalize(s["text"]) for s in fiche_segments}
    written = [text for s in fiche_segments for text in _writings(s)]
    kinds = {s["id"]: {c["id"]: c["kind"] for c in s.get("claims", [])} for s in run["segments"]}
    is_follow_up = "follow_up" in run
    context = follow_up if is_follow_up and follow_up and "rejected" not in follow_up else None

    def quoted(passage, source) -> bool:
        quote = _normalize(passage["quote"])
        # Une citation faite de seuls guillemets ou blancs figure partout et ne prouve rien.
        return bool(_comparable(quote)) and source is not None and quote in source

    def anchored(refutation, scope: list[str]) -> bool:
        passage = refutation["passage"]
        if not isinstance(passage, dict):
            return False
        if "segment_id" in passage:
            # La fiche ne prouve que la présence de ce qu'on lui reproche d'omettre, jamais un écart.
            admitted = refutation["verdict"] == "refuted" and _in_scope(passage["segment_id"], scope)
            return quoted(passage, fiche.get(passage["segment_id"]) if admitted else None)
        return quoted(passage, sources.get((passage["path"], passage["cid"])))

    def lifted(refutation, remark: dict) -> bool:
        """Vote qui lève une remarque de la base, avec une preuve que la base n'avait pas : pour une
        omission, un passage nouveau de la fiche ; sinon une capture et le texte fautif (`replaced`),
        recopié du passage visé de la base et que la fiche n'écrit plus nulle part. Nouveau : absent
        de chaque version où la remarque bloquait (`known`), même si une correction l'avait levée depuis."""
        passage = refutation["passage"]
        if refutation["verdict"] != "refuted" or not isinstance(passage, dict):
            return False
        if not remark["omission"]:
            faulty = refutation.get("replaced") or ""
            gone = not _written(faulty, written) and any(
                _written(faulty, context["base_fiche"].get(_segment_of(target), [])) for target in remark["targets"])
            return gone and "segment_id" not in passage and anchored(refutation, [])
        if "segment_id" not in passage or not anchored(refutation, remark["scope"]):
            return False
        return not any(
            _written(passage["quote"], texts) for version in remark["known"] for sid, texts in version.items()
            if _in_scope(sid, remark["scope"]))

    confirmed = {name: 0 for name in PROTOCOL["classes"]}
    blocking: dict[str, dict] = {}
    relied: dict[str, dict] = {}

    def fiche_quotes(refutations) -> list[str]:
        return sorted({_normalize(r["passage"]["quote"]) for r in refutations if "segment_id" in r["passage"]})

    dismissed = by_fiche = pending = unsettled = no_stake = lifted_count = 0
    for candidate in run["candidates"]:
        own_kinds = kinds.get(candidate["segment_id"], {})
        scope = fiche_passage_scope(candidate, own_kinds)
        remark = {"class": candidate["class"], "statement": candidate["statement"],
                  "segment_id": candidate["segment_id"], "omission": targets_only_omissions(candidate, own_kinds),
                  "scope": scope, "returned": False, "known": [],
                  # L'ancien texte d'un passage retiré n'a pas de place dans la fiche relue : aucun texte
                  # fautif ne peut y être retrouvé, la remarque ne se lève que par une relecture complète.
                  "targets": [s for s in [candidate["segment_id"]] if not s.startswith("base:")]}
        votes = [(r["verdict"], anchored(r, scope)) for r in candidate["refutations"]]
        if any(verdict != "refuted" or not ok for verdict, ok in votes):
            klass = candidate["class"]
            if stake_applies(candidate, own_kinds) and all(
                    ok and _without_stake(r) for (_, ok), r in zip(votes, candidate["refutations"])):
                if len(votes) < PROTOCOL["refuters_min"]:
                    pending += 1
                    continue
                klass = PROTOCOL["no_stake_omissions"][klass]
                no_stake += 1
            confirmed[klass] += 1
            if not any(verdict == "upheld" and ok for verdict, ok in votes):
                unsettled += 1
            if klass in PROTOCOL["blocking_classes"]:
                blocking[candidate["id"]] = remark
        elif len(votes) >= PROTOCOL["refuters_min"]:
            dismissed += 1
            quotes = fiche_quotes(candidate["refutations"])
            by_fiche += bool(quotes)
            if quotes and candidate["class"] in PROTOCOL["blocking_classes"]:
                relied[candidate["id"]] = {**remark, "quotes": quotes}
        else:
            pending += 1

    incomplete = []
    if is_follow_up and context is None:
        reason = (follow_up or {}).get("rejected", "non vérifiée")
        incomplete.append(f"base de la relecture de suite: {reason}")
    if context:
        rechecks = {(r["run"], r["candidate"]): r["refutations"] for r in run["rechecks"]}
        unknown = sorted(ref for ref in rechecks if ref not in context["remarks"])
        forgotten = sorted(ref for ref in context["remarks"] if ref not in rechecks)
        if unknown:
            incomplete.append(f"remarques absentes de la base: {unknown}")
        if forgotten:
            incomplete.append(f"remarques bloquantes de la base non vérifiées: {forgotten}")
        relied.update({f"{ref[0]}#{ref[1]}": remark for ref, remark in context["relied"].items()})
        waiting = 0
        for ref, remark in context["remarks"].items():
            votes = rechecks.get(ref, [])
            if any(not lifted(r, remark) for r in votes):
                confirmed[remark["class"]] += 1
                blocking[f"{ref[0]}#{ref[1]}"] = {**remark, "returned": False, "targets": [
                    after for target in remark["targets"] for after in context["follow"](target)]}
            elif len(votes) >= PROTOCOL["refuters_min"]:
                lifted_count += 1
                if quotes := fiche_quotes(votes):
                    relied[f"{ref[0]}#{ref[1]}"] = {**remark, "quotes": quotes}
            elif ref in rechecks:
                waiting += 1
        if waiting:
            incomplete.append(f"remarques en attente de réfutateurs: {waiting}")
        missing_models = sorted(context["models"] - set(run["models"]))
        if missing_models:
            incomplete.append(f"modèles de la base non consignés: {missing_models}")

    to_review = context["changed"] + context["removed_units"] if context else fiche_segments
    expected = {s["id"]: s["sha256"] for s in to_review}
    reviewed = {s["id"]: s["sha256"] for s in run["segments"]}
    missing = [sid for sid in expected if sid not in reviewed]
    extra = sorted(sid for sid in reviewed if sid not in expected)
    changed = [sid for sid in expected if sid in reviewed and reviewed[sid] != expected[sid]]
    if missing:
        incomplete.append(f"segments absents: {missing}")
    if extra:
        incomplete.append(f"segments inconnus: {extra}")
    if changed:
        incomplete.append(f"segments d'empreinte différente: {changed}")
    if len(run["passes"]) < PROTOCOL["detection_passes_min"]:
        incomplete.append(f"passes: {len(run['passes'])} < {PROTOCOL['detection_passes_min']}")
    for p in run["passes"]:
        uncovered = [sid for sid in expected if sid not in p["covered_segments"]]
        if uncovered:
            incomplete.append(f"passe {p['pass_id']}: segments non couverts {uncovered}")
    if pending:
        incomplete.append(f"candidats en attente de réfutateurs: {pending}")

    total_confirmed = sum(confirmed.values())
    if any(confirmed[name] for name in PROTOCOL["blocking_classes"]):
        verdict = VERDICT_FAIL
    elif run.get("error"):
        verdict = VERDICT_ERROR
    elif incomplete:
        verdict = VERDICT_INCOMPLETE
    else:
        verdict = VERDICT_PASS
    evaluation = {
        "verdict": verdict,
        "confirmed_by_class": confirmed,
        "confirmed_without_stake": no_stake,
        "dismissed": dismissed,
        "dismissed_by_fiche_passage": by_fiche,
        "pending": pending,
        "unsettled_confirmed": unsettled,
        "unsettled_share": round(unsettled / total_confirmed, 4) if total_confirmed else None,
        "incomplete": incomplete,
        "error": run.get("error"),
        "models": run["models"],
    }
    if is_follow_up:
        evaluation["follow_up"] = {"base_key": run["follow_up"]["base_key"], "lifted": lifted_count,
                                   "remarks": len(context["remarks"]) if context else None}
    return evaluation, blocking, relied


def evaluate_run(run: dict, expected_segments: list[dict], capture_texts: dict,
                 follow_up: dict | None = None) -> dict:
    """Verdict recalculé d'une exécution valide (ADR-119 D2). Un candidat est écarté seulement
    si au moins `refuters_min` réfutateurs distincts le réfutent tous avec un passage retrouvé
    dans une capture citée ou, pour un candidat qui ne vise que des omissions, dans le segment de la
    fiche qu'ils nomment, s'il est admis pour ce candidat (`fiche_passage_scope`) ; un seul
    réfutateur qui ne réfute pas, ou un passage introuvable ou non admis, le confirme. Une pure
    omission de sens confirmée n'est consignée en formulation que si tous ses réfutateurs, au moins
    `refuters_min`, citent un passage retrouvé et la disent sans enjeu. Avec moins de réfutateurs,
    tous réfutant ou tous sans enjeu, le candidat reste en attente : relecture incomplète. FAIL dès
    qu'un écart d'une classe bloquante est confirmé, même incomplète.

    Relecture de suite (`run["follow_up"]`) : `follow_up` est le résultat de `follow_up_context`,
    recalculé depuis la base versionnée. Elle couvre les unités changées et vérifie chaque remarque
    bloquante de la base ; sans base admise, elle est incomplète."""
    return _verdict(run, expected_segments, capture_texts, follow_up)[0]


def _check_slug(slug) -> str:
    if not isinstance(slug, str) or not slug or "/" in slug or "\\" in slug or slug.startswith("."):
        raise ValueError(f"slug_malformed: {slug!r}")
    return slug


def _git(wiki_root: Path, *args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=wiki_root, check=True,
                              capture_output=True, text=True).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ReviewInputUnavailable(f"historique git du WIKI (git {args[0]})") from exc


def _history_gaps(wiki_root: Path, key_dir: Path) -> list[str]:
    """Exécutions de `key_dir` versionnées un jour puis retirées de l'arbre, ou présentes sans être
    versionnées telles quelles. Historique superficiel ou absent : ReviewInputUnavailable."""
    if _git(wiki_root, "rev-parse", "--is-shallow-repository").strip() != "false":
        raise ReviewInputUnavailable("historique git complet du WIKI (clone superficiel)")
    top = Path(_git(wiki_root, "rev-parse", "--show-toplevel").strip()).resolve()
    rel = key_dir.resolve().relative_to(top).as_posix()
    added = {line for line in _git(wiki_root, "log", "--format=", "--name-only", "--no-renames",
                                   "--diff-filter=A", "HEAD", "--", rel).splitlines() if line}
    gaps = [f"retirée de l'arbre: {path}" for path in sorted(added) if not (top / path).is_file()]
    status = _git(wiki_root, "status", "--porcelain", "--untracked-files=all", "--", rel)
    gaps += [f"non versionnée ou modifiée: {line[3:]}" for line in status.splitlines() if line]
    return gaps


def _version_ranks(wiki_root: Path, slug_dir: Path) -> tuple[dict, dict]:
    """Rangs du dernier et du premier commit qui ont ajouté chaque exécution de la fiche, 0 pour le plus
    récent : une exécution retirée puis remise en a deux."""
    top = Path(_git(wiki_root, "rev-parse", "--show-toplevel").strip()).resolve()
    rel = slug_dir.resolve().relative_to(top).as_posix()
    latest: dict[Path, int] = {}
    first: dict[Path, int] = {}
    rank = -1
    for line in _git(wiki_root, "log", "--topo-order", "--format=commit:%H", "--name-only", "--no-renames",
                     "--diff-filter=A", "HEAD", "--", rel).splitlines():
        if line.startswith("commit:"):
            rank += 1
        elif line:
            latest.setdefault(top / line, rank)
            first[top / line] = rank
    return latest, first


def _model_of(fm: dict) -> tuple:
    """Modèle de fiche : une fiche qui en change se relit en entier."""
    return fm.get("entity_type"), fm.get("schema_version"), fm.get("slug"), tuple(sorted(fm, key=str))


def follow_up_context(wiki_root, slug, base_key: str, fm: dict, body: str, raw_root,
                      _chain: tuple = ()) -> dict:
    """Ce qu'une relecture de suite de `fm` + `body` doit couvrir, recalculé depuis toutes les
    exécutions versionnées de `base_key` : unités changées, remarques bloquantes à vérifier. La base
    est une clé, pas une exécution : aucune de ses remarques ne peut être laissée de côté.
    BaseRejected si une relecture complète est nécessaire : base absente, incomplète, illisible ou
    non versionnée, captures, protocole ou modèle de fiche changés, texte inchangé, exécution de la
    fiche plus récente que la base et hors de la chaîne, chaîne sans relecture complète."""
    wiki_root = Path(wiki_root)
    slug_dir = wiki_root / REVIEW_DIR / _check_slug(slug)
    key, key_inputs = review_key(fm, body)
    chain = (*_chain, key)
    if base_key in chain:
        raise BaseRejected("la base est la clé courante ou forme une boucle")
    base_dir = slug_dir / base_key
    if not _RUN_NAME.match(f"{base_key}.json") or not base_dir.is_dir():
        raise BaseRejected("aucune exécution de la base")
    gaps = [g for g in _history_gaps(wiki_root, slug_dir) if f"/{chain[0]}/" not in g]
    if gaps:
        raise BaseRejected(f"historique de la fiche: {gaps}")
    schema = load_run_schema(wiki_root)
    capture_texts = load_captures(key_inputs["captures"], raw_root)

    current = {s["id"]: _normalize(s["text"]) for s in segments(fm, body)}

    def standing(remark: dict) -> bool:
        return all(any(quote in text for sid, text in current.items() if _in_scope(sid, remark["scope"]))
                   for quote in remark["quotes"])

    remarks, kept, models, complete = {}, {}, set(), []
    for path in sorted(base_dir.iterdir()):
        try:
            if not _RUN_NAME.match(path.name):
                raise RunInvalid("fichier hors convention <sha256>.json")
            run = read_run(path, schema, base_key)
            base_fm, base_body = parse_published_text(run.get("published_text", ""))
            if review_key(base_fm, base_body)[1] != run["key_inputs"]:
                raise RunInvalid("texte, captures ou protocole différents de la clé")
        except (OSError, RunInvalid, ValueError) as exc:
            raise BaseRejected(f"exécution {path.name}: {exc}") from exc
        if run["key_inputs"]["captures"] != key_inputs["captures"]:
            raise BaseRejected("captures citées changées")
        if _model_of(base_fm) != _model_of(fm):
            raise BaseRejected("modèle de fiche changé")
        context = None
        if "follow_up" in run:
            context = follow_up_context(wiki_root, slug, run["follow_up"]["base_key"], base_fm, base_body,
                                        raw_root, chain)
        evaluation, blocking, relied = _verdict(run, segments(base_fm, base_body), capture_texts, context)
        if not evaluation["incomplete"] and not evaluation["error"]:
            complete.append(path)
        base_fiche = {s["id"]: _writings(s) for s in segments(base_fm, base_body)}
        remarks.update({(path.name, rid): {**remark, "known": [*remark["known"], base_fiche]}
                        for rid, remark in blocking.items()})
        # Remarque écartée ou levée par un passage que la fiche n'a plus : à vérifier de nouveau.
        for rid, remark in relied.items():
            if standing(remark):
                kept[(path.name, rid)] = remark
            else:
                remarks[(path.name, rid)] = {**remark, "returned": True}
        models |= set(run["models"])
    if not complete:
        raise BaseRejected("aucune exécution complète de la base")

    # Une exécution hors de la chaîne, aussi récente que la base ou plus, peut porter une remarque que
    # la base ignore : partir d'une base plus ancienne ne l'efface pas, la relancer non plus. La base
    # date donc de sa première exécution complète.
    latest, first = _version_ranks(wiki_root, slug_dir)
    limit = max(first[path.resolve()] for path in complete)
    ancestors = _ancestor_keys(slug_dir, base_key)
    for path in sorted(p for p in slug_dir.glob("*/*") if p.is_file()):
        if path.parent.name in ancestors or path.parent.name in chain or latest.get(path.resolve(), 0) > limit:
            continue
        try:
            other = json.loads(path.read_text(encoding="utf-8"))["key_inputs"]["protocol_revision"]
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise BaseRejected(f"exécution plus récente illisible: {path.name}") from exc
        if other == key_inputs["protocol_revision"]:
            raise BaseRejected(f"exécution hors de la chaîne aussi récente que la base: {path.parent.name}")

    changes = follow_up_changes(base_fm, base_body, fm, body)
    if not changes["changed"] and not changes["removed"]:
        raise BaseRejected("aucun passage modifié")
    successors = changes["successors"]

    def follow(target: str) -> list[str]:
        if target in successors:
            return successors[target]
        return [target] if any(uid.startswith(f"{target}/") for uid in successors) else []

    return {"base_key": base_key, "changed": changes["changed"], "removed_units": changes["removed"],
            "remarks": remarks, "relied": kept, "follow": follow,
            "models": models, "base_fiche": base_fiche}


def _ancestor_keys(slug_dir: Path, base_key: str) -> set[str]:
    """La base et toutes celles dont elle descend."""
    keys, todo = set(), [base_key]
    while todo:
        key = todo.pop()
        if key in keys:
            continue
        keys.add(key)
        for path in (slug_dir / key).glob("*.json"):
            run = json.loads(path.read_text(encoding="utf-8"))
            if "follow_up" in run:
                todo.append(run["follow_up"]["base_key"])
    return keys


def evaluate_recorded(wiki_root, slug, fm: dict, body: str, run: dict, raw_root) -> dict:
    """Évaluation d'une exécution de la fiche courante, base d'une relecture de suite comprise."""
    context = None
    if "follow_up" in run:
        try:
            context = follow_up_context(wiki_root, slug, run["follow_up"]["base_key"], fm, body, raw_root)
        except BaseRejected as exc:
            context = {"rejected": str(exc)}
    return evaluate_run(run, segments(fm, body), load_captures(run["key_inputs"]["captures"], raw_root), context)


def review_status(wiki_root, slug, fm: dict, body: str, raw_root) -> dict:
    """État de la condition D3 pour la fiche (`fm` = frontmatter publié). `pass` n'est vrai que
    si une exécution versionnée de la clé courante rend PASS et qu'aucune ne rend FAIL, sans
    exécution illisible ni trou d'historique sur cette clé. Statuts, du plus fort au plus faible :
    FAIL, HISTORY_GAP, UNREADABLE, PASS, INCOMPLETE, ERROR, STALE (exécutions d'une autre clé
    seulement), ABSENT ; NO_CAPTURE si la fiche ne cite aucune capture RAW."""
    wiki_root = Path(wiki_root)
    slug = _check_slug(slug)
    key, key_inputs = review_key(fm, body)
    result = {"key": key, "key_inputs": key_inputs, "status": None, "pass": False,
              "verdict_run": None, "runs": [], "unreadable": [], "history_gaps": []}
    if not key_inputs["captures"]:
        result["status"] = "NO_CAPTURE"
        return result
    load_captures(key_inputs["captures"], raw_root)
    schema = load_run_schema(wiki_root)
    slug_dir = wiki_root / REVIEW_DIR / slug
    key_dir = slug_dir / key
    result["history_gaps"] = _history_gaps(wiki_root, key_dir)
    if key_dir.is_dir():
        for path in sorted(key_dir.iterdir()):
            try:
                if not path.is_file() or not _RUN_NAME.match(path.name):
                    raise RunInvalid("fichier hors convention <sha256>.json")
                run = read_run(path, schema, key)
            except (OSError, RunInvalid) as exc:
                result["unreadable"].append({"file": path.name, "error": str(exc)})
                continue
            result["runs"].append({"file": path.name,
                                   **evaluate_recorded(wiki_root, slug, fm, body, run, raw_root)})
    verdicts = [r["verdict"] for r in result["runs"]]
    if VERDICT_FAIL in verdicts:
        status = "FAIL"
    elif result["history_gaps"]:
        status = "HISTORY_GAP"
    elif result["unreadable"]:
        status = "UNREADABLE"
    elif VERDICT_PASS in verdicts:
        status = "PASS"
    elif VERDICT_INCOMPLETE in verdicts:
        status = "INCOMPLETE"
    elif VERDICT_ERROR in verdicts:
        status = "ERROR"
    elif slug_dir.is_dir() and any(p.name != key for p in slug_dir.iterdir()):
        status = "STALE"
    else:
        status = "ABSENT"
    result["status"] = status
    result["pass"] = status == "PASS"
    result["verdict_run"] = next((r["file"] for r in result["runs"] if r["verdict"] == status), None)
    return result


def record_run(wiki_root, slug, fm: dict, body: str, run: dict) -> Path:
    """Dépose une exécution valide de la fiche courante, adressée par son contenu. N'écrit jamais
    la fiche ; ne remplace jamais une exécution existante."""
    wiki_root = Path(wiki_root)
    slug = _check_slug(slug)
    validate_run(run, load_run_schema(wiki_root))
    key, key_inputs = review_key(fm, body)
    if run["key"] != key or run["key_inputs"] != key_inputs:
        raise RunInvalid("l'exécution ne porte pas sur le texte, les captures ou le protocole courants")
    data = (json.dumps(run, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    target = wiki_root / REVIEW_DIR / slug / key / f"{hashlib.sha256(data).hexdigest()}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        target.write_bytes(data)
    return target


# --- CLI ------------------------------------------------------------------------------------

def _decision_module():
    """`promotion_decision.py`, chargé par chemin pour la CLI seulement : lecture de la fiche,
    frontmatter publié et racine RAW identiques à ceux du décideur."""
    spec = importlib.util.spec_from_file_location("_promotion_decision_cli", SCRIPTS_DIR / "promotion_decision.py")
    decision = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(decision)
    return decision


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Auto-review de sens d'une fiche WIKI (ADR-119 D2).")
    parser.add_argument("--wiki-root", type=Path, default=SCRIPTS_DIR.parent)
    parser.add_argument("--raw-root", type=Path, default=None,
                        help="racine RAW (défaut : AUTOMECANIK_RAW_PATH, puis ../automecanik-raw)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("packet", help="paquet JSON des segments et des captures, sur stdout").add_argument("fiche", type=Path)
    record = sub.add_parser("record", help="dépose une exécution sous _audit/semantic-review/")
    record.add_argument("fiche", type=Path)
    record.add_argument("run", type=Path)
    sub.add_parser("verdict", help="état de la condition D3 ; code 0 seulement si PASS").add_argument("fiche", type=Path)
    args = parser.parse_args(argv)

    decision = _decision_module()
    try:
        raw_fm, body = decision._parse_markdown(args.fiche)
        fm = decision._published_frontmatter(raw_fm)
        raw_root = decision._effective_raw_root(args.raw_root, args.wiki_root)
        if args.command == "packet":
            print(json.dumps(build_packet(fm, body, raw_root), ensure_ascii=False, indent=2))
            return 0
        if args.command == "record":
            run = json.loads(args.run.read_text(encoding="utf-8"))
            target = record_run(args.wiki_root, raw_fm.get("slug"), fm, body, run)
            print(target.resolve().relative_to(args.wiki_root.resolve()).as_posix())
            return 0
        status = review_status(args.wiki_root, raw_fm.get("slug"), fm, body, raw_root)
        print(json.dumps(status, ensure_ascii=False, indent=2))
        return 0 if status["pass"] else 1
    except (ReviewInputUnavailable, RunInvalid, decision.PromotionInputError, ValueError, OSError) as exc:
        print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
