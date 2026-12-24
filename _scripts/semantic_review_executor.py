#!/usr/bin/env python3
"""
semantic_review_executor — exécuteur du protocole d'auto-review de sens (ADR-119 D2).

Il lance chaque passe de détection et chaque réfutateur dans un processus neuf, par une commande
fournie à l'appel, lancé dans un répertoire vide : le relecteur ne reçoit sur stdin que son
invite et le paquet de `semantic_review.py` (texte publié découpé, captures RAW citées), jamais
la proposition de travail ni la sortie d'un autre relecteur. Il assemble l'exécution, la valide
et la dépose sous `_audit/semantic-review/` (`semantic_review.record_run`), FAIL compris. Il ne
rend aucun verdict : `promotion_decision.py` le recalcule. Le commit de l'exécution reste à faire
par PR WIKI ; non versionnée, elle met la condition D3 en HISTORY_GAP.

Une passe ou un réfutateur en échec (code non nul, délai dépassé, réponse hors contrat) n'est pas
consigné et l'exécution porte `error` : la relecture se relance. Une erreur d'exécution ne
confirme ni n'écarte jamais un candidat.

La commande est une liste d'arguments où `{model}` est remplacé par l'identifiant du modèle ; elle
lit l'invite sur stdin et écrit la réponse sur stdout. Aucune commande ni aucun modèle par défaut.

L'invite d'une réfutation a deux parties : la partie commune (consigne, segments de la fiche, puis
captures), identique octet pour octet pour toutes les réfutations d'une exécution, puis la partie
propre au candidat. Si la commande contient `{context_file}`, il est remplacé par le chemin d'un
fichier qui porte la partie commune et stdin ne reçoit que la suite ; sinon stdin reçoit tout, partie
commune en premier. Le premier appel de chaque modèle se termine avant le lancement de ses autres
appels : le fournisseur peut alors relire la partie commune en cache.

Une relecture de suite (`--follow-up CLÉ`) part d'une clé déjà relue en entier et versionnée : les
passes couvrent les seules unités changées, puis chaque remarque bloquante de la base est soumise aux
réfutateurs. L'étendue vient de `semantic_review.follow_up_context`, que le décideur recalcule.
Protocole et usage : `_meta/semantic-review.md`.
"""
from __future__ import annotations

import argparse
import json
import re
import shlex
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

import semantic_review as sr  # noqa: E402

# Invites remises aux relecteurs. Les modifier = PR WIKI ; les exécutions déjà versionnées gardent
# leur verdict.
DETECTION_PROMPT = """Relecture de sens — passe de détection (ADR-119 D2)

Tu relis le texte publié d'une fiche technique automobile. Tu ne disposes que du paquet JSON
ci-dessous : les segments du texte publié et les captures RAW que la fiche cite. N'utilise aucune
autre source.

Pour chaque segment du paquet, sans en omettre aucun :
- relève toutes ses affirmations (kind "affirmation"), valeurs, unités, conditions et précautions
  comprises ;
- relève comme affirmation de kind "omission" toute condition, précaution ou cause qu'une capture
  citée rattache au même sujet et que la fiche entière laisse de côté. Cherche-la dans tous les
  segments avant de la relever : elle n'est pas omise si un autre segment écrit la même condition,
  sur le même sujet, avec la même portée. Une mention voisine, plus faible ou limitée à un autre cas
  ne suffit pas : l'omission demeure. Relève-la une fois, dans le segment qui traite ce sujet ;
- ou déclare qu'il n'en porte aucune ("no_claims": true).
Exception pour la sécurité : les pages ne reçoivent que le segment "fm:entity_data", jamais le corps. Une
précaution de sécurité qu'une capture citée rattache à un sujet que "fm:entity_data" traite, et que ce
segment n'écrit nulle part avec la même condition et la même portée, est une omission de
"fm:entity_data", même si un autre segment l'écrit mot pour mot. Compare donc ce segment, sujet par
sujet, aux précautions du corps et des captures. Relève chacune une seule fois, dans "fm:entity_data",
avec un candidat "omission" de classe "securite". Un sujet que "fm:entity_data" ne traite pas ne lui
crée aucune omission.
Une phrase qui devient fausse ou dangereuse lue seule, parce qu'il lui manque sa condition (résumé,
FAQ), n'est pas une omission, même si un autre segment donne cette condition : c'est une affirmation
déformée, candidate en "sens" ou en "securite".

Relève ensuite comme écart candidat toute affirmation qu'aucune capture citée ne porte, toute
affirmation contredite, déformée ou sur-généralisée par une capture, toute omission, et toute
divergence entre captures que le texte ne déclare pas. Classe chaque candidat :
- "valeur" : chiffre, unité, intervalle ou quantité ;
- "securite" : écart qui peut conduire à une action ou à une omission dangereuse ;
- "sens" : affirmation contredite, déformée, sur-généralisée ou non portée, divergence non
  déclarée ;
- "formulation" : écart sans effet sur le sens.
Dans le doute, relève le candidat : un candidat injustifié sera écarté par la réfutation, un écart
manqué ne le sera jamais.

Réponds uniquement par un objet JSON, sans autre texte :
{"segments": [{"id": "<id>", "claims": [{"text": "...", "kind": "affirmation"}]},
              {"id": "<id>", "no_claims": true}],
 "candidates": [{"class": "securite", "segment_id": "<id>", "kind": "affirmation", "claims": [0],
                 "statement": "..."}]}
`kind` d'un candidat : "omission" s'il reproche seulement à la fiche entière de laisser quelque chose
de côté, "affirmation" dans tous les autres cas.
`claims` d'un candidat : indices des affirmations de son segment qu'il vise, dans l'ordre de la liste
`claims` de ce segment ; la première porte l'indice 0, et la numérotation repart de 0 à chaque segment.
Un candidat "omission" ne vise que des affirmations de kind "omission".

Paquet :
"""

REFUTATION_PROMPT = """Relecture de sens — réfutation (ADR-119 D2)

Un écart candidat a été relevé dans le texte publié d'une fiche technique automobile. Tu ne
disposes que du paquet JSON ci-dessous : tous les segments de la fiche ("fiche"), les captures RAW
qu'elle cite ("captures"), puis l'écart et le segment qu'il vise ("candidate"). N'utilise aucune autre
source : ta connaissance propre ne peut pas écarter un candidat.

- "refuted" : le candidat n'est pas un écart ; cite le passage qui le montre ;
- "upheld" : une capture confirme l'écart ; cite son passage ;
- "undecidable" : rien ne tranche ; "passage": null.

Le passage qui réfute vient d'une capture. La fiche ne se prouve jamais elle-même : qu'elle répète ou
corrige ailleurs une valeur ou une affirmation ne réfute rien. Une seule exception, quand la liste
"fiche_passage_segments" du candidat n'est pas vide, c'est-à-dire quand il reproche seulement à la fiche
d'omettre quelque chose : il est aussi réfuté par le passage de la fiche qui l'écrit, dans un segment de
cette liste ("body:" désigne tous les blocs du corps), si ce passage porte la même condition, sur le même
sujet, avec la même portée. Une mention voisine, plus faible, plus vague ou limitée à un autre cas ne
suffit pas. Si l'omission porte sur plusieurs éléments, chacun doit être écrit ; s'il en manque un, le
candidat n'est pas réfuté. Si la phrase visée devient fausse ou dangereuse lue seule, le candidat n'est
pas réfuté non plus, même si la condition est écrite ailleurs.

Un segment "fm:entity_data/..." est une partie de "fm:entity_data". Un segment "base:..." est l'ancien
texte d'un passage que la correction a retiré ou remplacé : juge ce que la fiche actuelle en a perdu,
jamais l'ancien texte lui-même.

Les pages ne reçoivent que le segment "fm:entity_data", jamais le corps. Un candidat qui reproche à
"fm:entity_data" de laisser de côté une précaution de sécurité, c'est-à-dire une consigne ou un
avertissement dont l'absence peut conduire à un geste dangereux, se juge donc sur ce segment seul, quelle
que soit la classe indiquée : un passage du corps ne le réfute pas, même s'il écrit la précaution mot
pour mot. Qu'une capture porte cette précaution confirme l'omission.

Le passage est recopié à l'identique, d'un seul tenant : depuis une capture, avec son "path" et son
"cid" ; depuis la fiche, avec le "segment_id" de son segment.

Quand "stake_required" du candidat vaut true, juge aussi l'enjeu, quel que soit ton verdict. "stake" dit,
pour chacun de ces quatre points, si ce que la fiche laisse de côté le change pour son lecteur :
- "geste" : ce qu'il faut faire ou ne pas faire, avec quoi, quand et dans quel ordre ;
- "cas_vise" : le véhicule, le moteur, la pièce, la situation ou la condition visés ;
- "risque" : un danger, un dommage ou une panne, ou l'avertissement qui les signale ;
- "attribution" : la source à qui l'affirmation est prêtée.
Réponds true pour un point que l'omission change, et true aussi au moindre doute ; false seulement si tu
es sûr qu'elle ne le change pas. Une précaution de sécurité absente change toujours le risque.

Réponds uniquement par un objet JSON, sans autre texte :
{"verdict": "refuted", "passage": {"path": "...", "cid": "sha256:...", "quote": "..."}}
ou, si "fiche_passage_segments" n'est pas vide :
{"verdict": "refuted", "passage": {"segment_id": "...", "quote": "..."}}
et, seulement si "stake_required" vaut true, avec en plus :
"stake": {"geste": true, "cas_vise": true, "risque": true, "attribution": true}

Paquet :
"""

# Relecture de suite : mêmes règles de relevé et de classement, sur les seuls passages changés.
_RULES_START = "Exception pour la sécurité"
_RULES_END = "Réponds uniquement par un objet JSON"
FOLLOW_UP_DETECTION_PROMPT = """Relecture de sens — passe de détection, relecture de suite (ADR-119 D2)

Une fiche technique automobile a déjà été relue en entier, puis corrigée. Tu relis ce que la correction
a changé. Tu ne disposes que du paquet JSON ci-dessous : les passages nouveaux ou modifiés
("changed"), les passages retirés ou remplacés, dans leur ancien texte ("removed", ids "base:..."),
la fiche actuelle entière ("fiche") et les captures RAW qu'elle cite ("captures"). N'utilise aucune
autre source.

Donne une entrée pour chaque id de "changed" et de "removed", sans en omettre aucun, et aucune autre.
Pour un passage de "changed", relis-le en entier :
- relève toutes ses affirmations (kind "affirmation"), valeurs, unités, conditions et précautions
  comprises ;
- relève comme affirmation de kind "omission" toute condition, précaution ou cause qu'une capture
  citée rattache au sujet de ce passage et que la fiche entière laisse de côté. Cherche-la dans toute
  la fiche avant de la relever : elle n'est pas omise si un autre segment écrit la même condition, sur
  le même sujet, avec la même portée. Une mention voisine, plus faible ou limitée à un autre cas ne
  suffit pas : l'omission demeure ;
- ou déclare qu'il n'en porte aucune ("no_claims": true).
Pour un passage de "removed", compare l'ancien texte à la fiche actuelle : relève comme omission toute
condition, précaution, cause ou attribution, portée par une capture citée, qu'il écrivait et que la
fiche n'écrit plus avec la même portée ; sinon "no_claims": true. Une erreur que la correction a
retirée n'est pas une omission.
Le reste de la fiche est déjà relu. N'en relève un écart que si la correction le crée, par exemple un
passage inchangé qu'elle contredit ou prive de sa condition : rattache-le au passage changé qui le crée
et nomme le segment touché dans l'énoncé.
Un id "fm:entity_data/..." est une partie du segment "fm:entity_data".
""" + DETECTION_PROMPT[DETECTION_PROMPT.index(_RULES_START):DETECTION_PROMPT.index(_RULES_END)] + (
    DETECTION_PROMPT[DETECTION_PROMPT.index(_RULES_END):])

RECHECK_PROMPT = """Relecture de sens — vérification d'une remarque (ADR-119 D2, relecture de suite)

Une remarque a été confirmée sur une version antérieure d'une fiche technique automobile, puis la fiche
a été corrigée. Dis si le texte actuel lève la remarque. Tu ne disposes que du paquet JSON ci-dessous :
les passages nouveaux ou modifiés ("changed"), l'ancien texte des passages retirés ou remplacés
("removed"), la fiche actuelle entière ("fiche"), les captures RAW qu'elle cite ("captures"), puis la
remarque ("remark"). N'utilise aucune autre source.

- "refuted" : le texte actuel ne mérite plus la remarque, sur aucun de ses éléments ; cite le passage qui
  le montre ;
- "upheld" : la remarque demeure, même en partie, ou la correction remplace l'écart par un autre sur le
  même point ; cite le passage de capture qui le montre ;
- "undecidable" : rien ne tranche ; "passage": null.

Au moindre doute, la remarque demeure. Elle demeure aussi si la correction n'a pas touché ce qu'elle vise :
tu ne rejuges pas l'ancien texte. Le passage à citer dépend de "omission" :
- true : la remarque reproche à la fiche d'omettre quelque chose. Cite le passage nouveau de la fiche qui
  l'écrit maintenant, avec la même condition, sur le même sujet et avec la même portée, pris dans un
  segment que "fiche_passage_segments" désigne ("body:" : tous les blocs du corps). Une mention voisine,
  plus faible, plus vague ou limitée à un autre cas ne lève rien, et un passage que la fiche portait déjà
  non plus. Exception, "returned" vaut true : la remarque était levée, et la correction a changé le passage
  qui la levait. Dis si la fiche actuelle écrit toujours ce que la remarque demande ; le passage cité peut
  alors être ancien. Si "fiche_passage_segments" ne désigne que "fm:entity_data", un passage du corps ne lève rien ;
- false : la remarque reproche au texte une affirmation. Cite le passage de capture qui porte ce que le
  texte actuel dit désormais ou, si l'affirmation a disparu, celui qui la contredisait. La fiche ne se
  prouve jamais elle-même. Recopie en plus dans "replaced", à l'identique et d'un seul tenant, le texte
  fautif de l'ancien passage ("removed"), assez long pour que la fiche actuelle ne l'écrive plus nulle
  part. S'il y figure encore, la remarque demeure.

Le passage est recopié à l'identique, d'un seul tenant : depuis une capture, avec son "path" et son
"cid" ; depuis la fiche, avec le "segment_id" de son segment dans "fiche".

Réponds uniquement par un objet JSON, sans autre texte :
{"verdict": "refuted", "passage": {"path": "...", "cid": "sha256:...", "quote": "..."}, "replaced": "..."}
ou, pour une omission levée :
{"verdict": "refuted", "passage": {"segment_id": "...", "quote": "..."}}

Paquet :
"""

CONTEXT_FILE = "{context_file}"
VERDICTS = ("refuted", "upheld", "undecidable")
_FENCE = re.compile(r"\A```(?:json)?\n(.*)\n```\Z", re.S)


class ReviewerFailed(Exception):
    """Passe ou réfutateur sans réponse exploitable : code non nul, délai dépassé, réponse hors
    contrat. Son vote n'est pas consigné."""


def _require(condition, message: str) -> None:
    if not condition:
        raise ReviewerFailed(f"réponse hors contrat: {message}")


def refutation_shared(fiche: list, captures: list) -> str:
    """Partie commune des réfutations : la consigne et le début du paquet JSON, avec tous les segments
    de la fiche (`id`, `text`) et toutes les captures. `refutation_own` ferme ce paquet."""
    return REFUTATION_PROMPT + json.dumps({"fiche": fiche, "captures": captures}, ensure_ascii=False,
                                          indent=2).removesuffix("\n}") + ",\n"


def recheck_shared(context: dict, fiche: list, captures: list) -> str:
    """Partie commune des vérifications d'une relecture de suite : la consigne, les passages changés, la
    fiche et les captures. `recheck_own` ferme ce paquet."""
    return RECHECK_PROMPT + json.dumps({**_changed_passages(context), "fiche": fiche, "captures": captures},
                                       ensure_ascii=False, indent=2).removesuffix("\n}") + ",\n"


def recheck_own(remark: dict) -> str:
    subject = {"class": remark["class"], "statement": remark["statement"], "segment_id": remark["segment_id"],
               "omission": remark["omission"], "returned": remark["returned"],
               "fiche_passage_segments": remark["scope"]}
    return json.dumps({"remark": subject}, ensure_ascii=False, indent=2).removeprefix("{\n")


def _changed_passages(context: dict) -> dict:
    return {name: [{"id": u["id"], "text": u["text"]} for u in context[source]]
            for name, source in (("changed", "changed"), ("removed", "removed_units"))}


def refutation_own(candidate: dict, segment_text: str, scope: list[str], stake: bool = False) -> str:
    """Partie propre à un candidat : la fin du paquet JSON ouvert par `refutation_shared`. `scope` et
    `stake` : résultats de `semantic_review.fiche_passage_scope` et `stake_applies`, que le décideur
    recalcule."""
    subject = {"class": candidate["class"], "statement": candidate["statement"],
               "fiche_passage_segments": scope, "stake_required": stake,
               "segment": {"id": candidate["segment_id"], "text": segment_text}}
    return json.dumps({"candidate": subject}, ensure_ascii=False, indent=2).removeprefix("{\n")


def _unwrap(stdout: str) -> tuple[str, dict | None]:
    """Texte de la réponse et usage déclaré par la commande. Deux enveloppes sont lues : l'objet de
    `claude --output-format json` et les événements de `codex exec --json`. Toute autre sortie est la
    réponse elle-même, sans usage."""
    try:
        events = [json.loads(line) for line in stdout.splitlines() if line.strip()]
    except json.JSONDecodeError:
        return stdout, None
    if not events or not all(isinstance(e, dict) and isinstance(e.get("type"), str) for e in events):
        return stdout, None
    last = events[-1]
    if len(events) == 1 and last["type"] == "result":
        if last.get("is_error") or not isinstance(last.get("result"), str):
            raise ReviewerFailed(f"erreur du relecteur: {str(last.get('result') or last.get('subtype'))[-300:]}")
        usage = last.get("usage") or {}
        return last["result"], {
            "input_tokens": usage.get("input_tokens"), "cache_read_tokens": usage.get("cache_read_input_tokens"),
            "cache_write_tokens": usage.get("cache_creation_input_tokens"),
            "output_tokens": usage.get("output_tokens"), "cost_usd": last.get("total_cost_usd")}
    if last["type"] == "turn.completed":
        items = [e.get("item") or {} for e in events if e["type"] == "item.completed"]
        messages = [i.get("text") for i in items if i.get("type") == "agent_message"]
        if not messages or not isinstance(messages[-1], str):
            raise ReviewerFailed("aucun message final dans les événements du relecteur")
        usage = last.get("usage") or {}
        total, cached = usage.get("input_tokens"), usage.get("cached_input_tokens")
        # Codex compte les tokens relus en cache dans `input_tokens` ; Claude les compte à part.
        return messages[-1], {
            "input_tokens": total - cached if None not in (total, cached) else total,
            "cache_read_tokens": cached, "cache_write_tokens": usage.get("cache_write_input_tokens"),
            "output_tokens": usage.get("output_tokens"), "cost_usd": None}
    return stdout, None


def ask(command: list[str], model: str, prompt: str, timeout, *, context_file: Path | None = None,
        on_usage=None) -> dict:
    """Une invite dans un processus neuf, lancé dans un répertoire vide. `context_file` porte la
    partie commune, qui précède `prompt` : la commande la reçoit par ce fichier si elle contient
    `{context_file}`, sinon en tête de stdin. Réponse : un objet JSON, seul ou dans un unique bloc
    ```json, éventuellement dans l'enveloppe de la CLI (`_unwrap`). `on_usage` reçoit l'usage que la
    commande déclare, ou None."""
    argv = [arg.replace("{model}", model) for arg in command]
    if context_file is not None:
        if any(CONTEXT_FILE in arg for arg in argv):
            argv = [arg.replace(CONTEXT_FILE, str(context_file)) for arg in argv]
        else:
            prompt = context_file.read_bytes().decode("utf-8") + prompt
    with tempfile.TemporaryDirectory(prefix="semantic-review-") as cwd:
        try:
            done = subprocess.run(argv, input=prompt, capture_output=True, text=True, encoding="utf-8",
                                  errors="replace", cwd=cwd, timeout=timeout)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ReviewerFailed(f"{type(exc).__name__}: {exc}") from exc
    if done.returncode != 0:
        raise ReviewerFailed(f"code {done.returncode}: {done.stderr.strip()[-300:]}")
    text, usage = _unwrap(done.stdout.strip())
    if on_usage:
        on_usage(usage)
    text = text.strip()
    fenced = _FENCE.match(text)
    try:
        answer = json.loads(fenced.group(1) if fenced else text)
    except json.JSONDecodeError as exc:
        raise ReviewerFailed(f"réponse illisible: {exc}") from exc
    _require(isinstance(answer, dict), "objet JSON attendu")
    return answer


def parse_detection(answer: dict, segment_ids: set) -> tuple[dict, list]:
    """Segments couverts par la passe (avec leurs affirmations) et ses candidats. Une entrée hors
    contrat rejette toute la passe, sauf un indice d'affirmation mal numéroté : le candidat reste, sans
    affirmation rattachée, donc réfutable par une capture seulement. Il en va de même d'un candidat dont
    les indices ne désignent que des omissions alors qu'il ne s'annonce pas comme `omission`."""
    entries, candidates = answer.get("segments"), answer.get("candidates")
    _require(isinstance(entries, list) and isinstance(candidates, list), "segments et candidates attendus")
    covered: dict[str, list] = {}
    for entry in entries:
        _require(isinstance(entry, dict) and entry.get("id") in segment_ids, "segment inconnu")
        _require(entry["id"] not in covered, f"segment {entry['id']} répété")
        claims = entry.get("claims")
        if entry.get("no_claims") is True:
            _require(not claims, f"segment {entry['id']}: no_claims et affirmations à la fois")
            covered[entry["id"]] = []
            continue
        _require(isinstance(claims, list) and claims and all(
            isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"].strip()
            and c.get("kind") in ("affirmation", "omission") for c in claims),
            f"segment {entry['id']}: affirmations ou no_claims attendus")
        covered[entry["id"]] = [{"text": c["text"], "kind": c["kind"]} for c in claims]
    found = []
    for c in candidates:
        _require(isinstance(c, dict) and c.get("class") in sr.PROTOCOL["classes"], "classe inconnue")
        _require(c.get("segment_id") in covered, "candidat hors des segments couverts")
        _require(isinstance(c.get("statement"), str) and c["statement"].strip(), "énoncé vide")
        indexes = c.get("claims", [])
        _require(isinstance(indexes, list) and all(type(i) is int for i in indexes), "indices attendus")
        targets = covered[c["segment_id"]]
        if not all(0 <= i < len(targets) for i in indexes) or (
                c.get("kind") != "omission" and all(targets[i]["kind"] == "omission" for i in indexes)):
            indexes = []
        found.append({"class": c["class"], "segment_id": c["segment_id"],
                      "claims": sorted(set(indexes)), "statement": c["statement"]})
    return covered, found


def parse_stake(answer: dict) -> dict:
    """Enjeu jugé par un réfutateur. Absent ou mal formé, le vote n'est pas consigné : il ne vaut ni un
    doute ni une certitude."""
    stake = answer.get("stake")
    _require(isinstance(stake, dict) and set(stake) == set(sr.PROTOCOL["stake_criteria"])
             and all(isinstance(value, bool) for value in stake.values()), "enjeu attendu")
    return dict(stake)


def parse_replaced(answer: dict) -> dict:
    """Texte fautif cité par une vérification, s'il y en a un : son absence ne lève rien."""
    replaced = answer.get("replaced")
    return {"replaced": replaced} if isinstance(replaced, str) and replaced else {}


def parse_refutation(answer: dict) -> tuple[str, dict | None]:
    """Verdict et passage d'un réfutateur. Un passage bien formé est consigné tel quel : le
    décideur le cherche dans les captures de la clé ou, pour une omission, dans la fiche."""
    _require(answer.get("verdict") in VERDICTS, "verdict inconnu")
    _require("passage" in answer, "passage attendu")
    passage = answer["passage"]
    if passage is not None:
        _require(isinstance(passage, dict) and set(passage) in ({"path", "cid", "quote"}, {"segment_id", "quote"})
                 and all(isinstance(v, str) and v.strip() for v in passage.values())
                 and ("cid" not in passage or sr._CID.match(passage["cid"])), "passage malformé")
    return answer["verdict"], passage


def _attempt(call):
    try:
        return call(), None
    except ReviewerFailed as exc:
        return None, str(exc)


def _first_per_model(pool, call, jobs: list, models: list[str]) -> list:
    """Résultats de `call` dans l'ordre de `jobs`. Le premier appel de chaque modèle se termine avant
    le lancement des autres : ceux-ci trouvent la partie commune déjà en cache."""
    first = {models.index(model) for model in models}
    results = {}
    for batch in (sorted(first), [i for i in range(len(jobs)) if i not in first]):
        results.update(zip(batch, pool.map(lambda i: call(jobs[i]), batch)))
    return [results[i] for i in range(len(jobs))]


def execute(fm: dict, body: str, raw_root, command: list[str], models: list[str], *,
            passes: int, refuters: int, timeout=None, jobs: int = 1, usage_log: list | None = None,
            follow_up: dict | None = None) -> dict:
    """Une exécution du protocole sur le texte publié `fm` + `body`, prête à déposer : complète ou, avec
    `follow_up` (résultat de `semantic_review.follow_up_context`), relecture de suite.
    `usage_log` reçoit une entrée par réponse : appel, modèle et usage déclaré par la commande ou
    None. L'usage n'entre jamais dans l'exécution."""
    packet = sr.build_packet(fm, body, raw_root)
    if not packet["key_inputs"]["captures"]:
        raise ValueError("no_capture: la fiche ne cite aucune capture RAW, la relecture est impossible")
    to_review = follow_up["changed"] + follow_up["removed_units"] if follow_up else packet["segments"]
    texts = {s["id"]: s["text"] for s in to_review}
    hashes = {s["id"]: s["sha256"] for s in to_review}
    captures = packet["captures"]
    fiche = [{"id": s["id"], "text": s["text"]} for s in packet["segments"]]
    detection_prompt = FOLLOW_UP_DETECTION_PROMPT if follow_up else DETECTION_PROMPT
    detection_input = json.dumps({**_changed_passages(follow_up), "fiche": fiche, "captures": captures}
                                 if follow_up else {"segments": fiche, "captures": captures},
                                 ensure_ascii=False, indent=2)
    pass_specs = [(f"p{i}", models[i % len(models)]) for i in range(passes)]
    errors = []

    def note(call_id, model):
        return None if usage_log is None else lambda usage: usage_log.append(
            {"call": call_id, "model": model, "usage": usage})

    with (tempfile.TemporaryDirectory(prefix="semantic-review-context-") as context_dir,
          ThreadPoolExecutor(max_workers=jobs) as pool):
        detection_context = Path(context_dir) / "detection.txt"
        detection_context.write_bytes(detection_prompt.encode("utf-8"))
        refutation_context = Path(context_dir) / "refutation.txt"
        refutation_context.write_bytes(refutation_shared(fiche, captures).encode("utf-8"))

        def detect(spec):
            pass_id, model = spec
            return _attempt(lambda: parse_detection(
                ask(command, model, detection_input, timeout, context_file=detection_context,
                    on_usage=note(pass_id, model)), set(texts)))

        detections = _first_per_model(pool, detect, pass_specs, [spec[1] for spec in pass_specs])

        claims: dict[str, list] = {}
        run_passes, candidates = [], []
        for (pass_id, model), (result, error) in zip(pass_specs, detections):
            if error:
                errors.append(f"passe {pass_id}: {error}")
                continue
            covered, found = result
            for sid, items in covered.items():
                claims.setdefault(sid, []).extend(
                    {"id": f"{pass_id}-{n}", **claim} for n, claim in enumerate(items, start=1))
            run_passes.append({"pass_id": pass_id, "model": model, "covered_segments": sorted(covered)})
            for c in found:
                candidates.append({
                    "id": f"c{len(candidates) + 1}", "class": c["class"], "segment_id": c["segment_id"],
                    "claim_ids": [f"{pass_id}-{i + 1}" for i in c["claims"]],
                    "statement": c["statement"], "raised_by": [pass_id], "refutations": []})

        def refute(job):
            candidate, refuter_id, model = job
            kinds = {claim["id"]: claim["kind"] for claim in claims[candidate["segment_id"]]}
            stake = sr.stake_applies(candidate, kinds)
            prompt = refutation_own(candidate, texts[candidate["segment_id"]],
                                    sr.fiche_passage_scope(candidate, kinds), stake)

            def vote():
                answer = ask(command, model, prompt, timeout, context_file=refutation_context,
                             on_usage=note(f"{candidate['id']}-{refuter_id}", model))
                return (*parse_refutation(answer), {"stake": parse_stake(answer)} if stake else {})

            return _attempt(vote)

        jobs_list = [(c, f"r{j}", models[j % len(models)]) for c in candidates for j in range(refuters)]
        votes = _first_per_model(pool, refute, jobs_list, [job[2] for job in jobs_list])
        for (candidate, refuter_id, model), (result, error) in zip(jobs_list, votes):
            if error:
                errors.append(f"candidat {candidate['id']} {refuter_id}: {error}")
                continue
            verdict, passage, judged = result
            candidate["refutations"].append({"refuter_id": refuter_id, "model": model, "verdict": verdict,
                                             "passage": passage, **judged})

        rechecks = []
        if follow_up:
            recheck_context = Path(context_dir) / "recheck.txt"
            recheck_context.write_bytes(recheck_shared(follow_up, fiche, captures).encode("utf-8"))
            rechecks = [{"run": ref[0], "candidate": ref[1], "refutations": []} for ref in follow_up["remarks"]]

            def recheck(job):
                item, refuter_id, model = job

                def vote():
                    answer = ask(command, model, recheck_own(follow_up["remarks"][(item["run"], item["candidate"])]),
                                 timeout, context_file=recheck_context,
                                 on_usage=note(f"{item['candidate']}-{refuter_id}-recheck", model))
                    return (*parse_refutation(answer), parse_replaced(answer))

                return _attempt(vote)

            jobs_list = [(item, f"r{j}", models[j % len(models)]) for item in rechecks for j in range(refuters)]
            votes = _first_per_model(pool, recheck, jobs_list, [job[2] for job in jobs_list])
            for (item, refuter_id, model), (result, error) in zip(jobs_list, votes):
                if error:
                    errors.append(f"remarque {item['candidate']} {refuter_id}: {error}")
                    continue
                verdict, passage, replaced = result
                item["refutations"].append({"refuter_id": refuter_id, "model": model, "verdict": verdict,
                                            "passage": passage, **replaced})

    # Un segment qu'aucune passe n'a couvert reste absent : la relecture est incomplète.
    segments = [{"id": sid, "sha256": hashes[sid],
                 **({"claims": claims[sid]} if claims[sid] else {"no_claims": True})}
                for sid in texts if sid in claims]
    used = ({p["model"] for p in run_passes}
            | {r["model"] for c in candidates + rechecks for r in c["refutations"]}
            or {model for _, model in pass_specs})
    if follow_up:  # les relecteurs de la base ont relu ce qui n'a pas changé
        used |= follow_up["models"]
    run = {"schema_version": sr.SCHEMA_VERSION, "key": packet["key"], "key_inputs": packet["key_inputs"],
           "models": sorted(used), "segments": segments, "passes": run_passes, "candidates": candidates,
           "published_text": sr.published_text(fm, body)}
    if follow_up:
        run.update(follow_up={"base_key": follow_up["base_key"]}, rechecks=rechecks)
    if errors:
        run["error"] = "; ".join(errors)
    return run


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Exécute l'auto-review de sens d'une fiche WIKI (ADR-119 D2) "
                                                 "et dépose l'exécution sous _audit/semantic-review/.")
    parser.add_argument("fiche", type=Path)
    parser.add_argument("--command", required=True,
                        help="commande du relecteur ; {model} y est remplacé, {context_file} aussi s'il y figure "
                             "(fichier de la partie commune) ; invite sur stdin, réponse sur stdout")
    parser.add_argument("--model", action="append", required=True, dest="models",
                        help="identifiant de modèle, répétable : passes et réfutateurs les prennent à tour de rôle")
    parser.add_argument("--passes", type=int, default=sr.PROTOCOL["detection_passes_min"])
    parser.add_argument("--refuters", type=int, default=sr.PROTOCOL["refuters_min"])
    parser.add_argument("--follow-up", metavar="CLÉ", default=None,
                        help="relecture de suite : clé versionnée, relue en entier, dont la fiche est la correction")
    parser.add_argument("--timeout", type=float, default=None, help="délai par appel, en secondes")
    parser.add_argument("--jobs", type=int, default=1, help="appels simultanés")
    parser.add_argument("--usage-file", type=Path, default=None,
                        help="fichier JSONL, hors du WIKI, où écrire les tokens de chaque appel quand la "
                             "commande les déclare")
    parser.add_argument("--wiki-root", type=Path, default=SCRIPTS_DIR.parent)
    parser.add_argument("--raw-root", type=Path, default=None,
                        help="racine RAW (défaut : AUTOMECANIK_RAW_PATH, puis ../automecanik-raw)")
    args = parser.parse_args(argv)

    command = shlex.split(args.command)
    problems = []
    if not any("{model}" in arg for arg in command):
        problems.append("--command doit transmettre {model} : le modèle consigné est celui qui relit")
    if args.passes < sr.PROTOCOL["detection_passes_min"] or args.refuters < sr.PROTOCOL["refuters_min"]:
        problems.append("passes ou réfutateurs sous le protocole : l'assouplir exige un ADR")
    if args.jobs < 1:
        problems.append("--jobs doit valoir au moins 1")
    if args.usage_file and args.usage_file.resolve().is_relative_to(args.wiki_root.resolve()):
        problems.append("--usage-file doit rester hors du WIKI : l'usage n'est pas versionné")
    if problems:
        print("; ".join(problems), file=sys.stderr)
        return 2

    decision = sr._decision_module()
    usage_log: list = []
    try:
        raw_fm, body = decision._parse_markdown(args.fiche)
        fm = decision._published_frontmatter(raw_fm)
        raw_root = decision._effective_raw_root(args.raw_root, args.wiki_root)
        context = args.follow_up and sr.follow_up_context(args.wiki_root, raw_fm.get("slug"), args.follow_up,
                                                          fm, body, raw_root)
        run = execute(fm, body, raw_root, command, args.models, passes=args.passes,
                      refuters=args.refuters, timeout=args.timeout, jobs=args.jobs,
                      usage_log=usage_log, follow_up=context or None)
        target = sr.record_run(args.wiki_root, raw_fm.get("slug"), fm, body, run)
        evaluation = sr.evaluate_recorded(args.wiki_root, raw_fm.get("slug"), fm, body, run, raw_root)
    except sr.BaseRejected as exc:
        print(f"relecture complète nécessaire: {exc}", file=sys.stderr)
        return 2
    except (sr.ReviewInputUnavailable, sr.RunInvalid, decision.PromotionInputError, ValueError, OSError) as exc:
        print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    if args.usage_file:
        try:
            args.usage_file.write_text("".join(json.dumps(e) + "\n" for e in usage_log), encoding="utf-8")
        except OSError as exc:  # l'exécution est déposée : seule la mesure manque
            print(f"usage non écrit: {exc}", file=sys.stderr)
    print(json.dumps({"recorded": target.resolve().relative_to(args.wiki_root.resolve()).as_posix(),
                      **evaluation}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
