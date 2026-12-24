"""
Un lot nommé se juge ensemble (`_meta/quality-gates.md` §4).

Deux fiches bonnes qui se citent l'une l'autre ne pouvaient passer ni l'une ni l'autre : un lien ne
compte que vers une fiche déjà promue. Dans un lot, un lien compte aussi vers une autre fiche du
même lot, si elle passe tous les autres contrôles et la relecture indépendante.

Calcul par retrait : on part de la liste entière, on retire toute fiche refusée, on rejuge celles
qui la citaient, jusqu'à ce que plus rien ne change. Retirer une fiche ne peut que faire baisser
les notes : le résultat ne dépend pas de l'ordre de la liste.

Ce module n'a ni seuil, ni formule, ni contrôle à lui : chaque fiche est jugée par
`canonical_promotion_decision`. 0 LLM, 0 DB. Il n'écrit que par `apply_promotion`, tout ou rien.
"""
from __future__ import annotations

import functools
import hashlib
import json
import os
from pathlib import Path

from promotion_decision import (
    PROMOTABLE_INPUT_STATUSES,
    STATUS_ELIGIBLE,
    PromotionInputError,
    _canon_already_approved,
    _declares_revision,
    _load_confidence_fn,
    _load_module,
    _parse_markdown,
    _promotion_target_path,
    apply_promotion,
    authorize_apply,
    canonical_promotion_decision,
)


def read_lot(lot_file, wiki_root) -> list[Path]:
    """Fiches du lot, une par ligne (`proposals/<slug>.md`, `#` pour un commentaire). La liste est
    écrite en clair : ni motif, ni dossier, ni liste vide, ni doublon."""
    proposals = (Path(wiki_root) / "proposals").resolve()
    lines = [raw.split("#", 1)[0].strip()
             for raw in Path(lot_file).read_text(encoding="utf-8").splitlines()]
    files: list[Path] = []
    for name in filter(None, lines):
        path = Path(wiki_root) / name
        if (path.is_symlink() or not path.is_file() or path.suffix != ".md"
                or path.name.startswith("_") or path.resolve().parent != proposals):
            raise PromotionInputError(f"lot : « {name} » n'est pas une fiche de proposals/")
        if path.resolve() in files:
            raise PromotionInputError(f"lot : « {name} » est écrite deux fois")
        files.append(path.resolve())
    if not files:
        raise PromotionInputError("lot vide : nommer les fiches une par une")
    return files


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _lot_key(name: str, retained: list[dict]) -> str:
    return hashlib.sha256(json.dumps([name, retained], sort_keys=True,
                                     ensure_ascii=False).encode("utf-8")).hexdigest()


def _refusal(decision: dict) -> list[str]:
    """Codes qui écartent la fiche du lot ; vide si elle passe tout, relecture de sens comprise.
    La relecture est exigée de toute fiche du lot : une autre va s'appuyer sur elle."""
    codes = [r.get("code") for r in decision.get("blocking_reasons") or [] if isinstance(r, dict)]
    eligible = decision.get("eligible") is True and decision.get("promotion_status") == STATUS_ELIGIBLE
    if not eligible and not codes:
        codes = ["NOT_ELIGIBLE"]
    if (decision.get("semantic_review") or {}).get("pass") is not True:
        codes.append("LOT_INDEPENDENT_REVIEW_MISSING")
    return codes


def decide_lot(name: str, files, wiki_root, *, raw_root=None, threshold=None, gates=None,
               compute_score=None, decide=canonical_promotion_decision) -> dict:
    """Décision du lot, sans rien écrire. `retained` : fiches promouvables ensemble ;
    `removed` : fiches retirées, avec le tour et les motifs ; `decisions` : dernière décision
    de chaque fiche, par chemin."""
    wiki_root = Path(wiki_root)
    score = compute_score or _load_confidence_fn()
    link_re = _load_module("_confidence_lot", "compute-confidence-score.py").WIKILINK_RE
    paths = [Path(f) for f in files]
    if not paths:
        raise PromotionInputError("lot vide : nommer les fiches une par une")
    slugs, links, shas = {}, {}, {}
    decisions, removed = {}, []
    for path in paths:
        shas[path] = _sha256(path)
        fm, body = _parse_markdown(path)
        slugs[path] = _promotion_target_path(wiki_root, fm).stem
        links[path] = {m.strip() for m in link_re.findall(body)}
        code = None
        if fm.get("review_status") not in PROMOTABLE_INPUT_STATUSES:
            code = "LOT_STATUS_NOT_PROMOTABLE"
        elif not _declares_revision(fm) and _canon_already_approved(wiki_root, fm):
            code = "LOT_CANON_ALREADY_APPROVED"
        if code:
            decisions[path] = {"promotion_status": "BLOCKED", "eligible": False,
                               "blocking_reasons": [{"code": code}]}
            removed.append({"path": str(path), "round": 0, "codes": [code]})
    if len(set(slugs.values())) != len(paths):
        raise PromotionInputError("lot : deux fiches ont le même slug")

    retained = [p for p in paths if p not in decisions]
    pending, rounds = set(retained), 0
    while pending:
        rounds += 1
        out = []
        for path in [p for p in retained if p in pending]:
            # Jamais la fiche elle-même : elle ne se donne pas de point.
            others = frozenset(slugs[p] for p in retained if p != path)
            try:
                decision = decide(path, wiki_root, raw_root=raw_root, threshold=threshold, gates=gates,
                                  compute_score=functools.partial(score, lot_slugs=others))
            except Exception as exc:  # fail-closed
                decision = {"promotion_status": "BLOCKED", "eligible": False, "blocking_reasons": [
                    {"code": "EVALUATION_ERROR", "evidence": {"detail": str(exc)}}]}
            decisions[path] = decision
            codes = _refusal(decision)
            if codes:
                out.append(path)
                removed.append({"path": str(path), "round": rounds, "codes": codes})
        retained = [p for p in retained if p not in out]
        gone = {slugs[p] for p in out}
        # Seules les fiches qui citaient une fiche retirée peuvent changer de note.
        pending = {p for p in retained if links[p] & gone}

    if any(_sha256(p) != shas[p] for p in paths):
        raise PromotionInputError("STALE_LOT : une fiche a changé pendant le calcul du lot")
    kept = [{"path": str(p), "sha256": shas[p]} for p in retained]
    key = _lot_key(name, kept)
    for path in retained:
        decisions[path] = {**decisions[path], "lot": {"name": name, "key": key}}
    return {"name": name, "members": [str(p) for p in paths], "retained": kept, "removed": removed,
            "rounds": rounds, "key": key, "decisions": {str(p): decisions[p] for p in paths}}


def apply_lot(lot: dict, wiki_root, *, raw_root=None) -> list[Path]:
    """Promeut toutes les fiches retenues, ou aucune. Tout est vérifié avant la première écriture ;
    si une écriture échoue ensuite, les fichiers déjà touchés sont remis en l'état.

    Un arrêt brutal de la machine entre deux fiches n'est pas rattrapé ici : le lot n'est acquis
    qu'une fois commité."""
    wiki_root = Path(wiki_root)
    retained = lot["retained"]
    if not retained:
        return []
    if lot["key"] != _lot_key(lot["name"], retained):
        raise PromotionInputError("STALE_LOT : la liste retenue n'est plus celle du calcul")
    try:
        import fcntl
    except ImportError as exc:
        raise PromotionInputError("promotion requires POSIX flock; no unlocked fallback") from exc
    lock_fd = os.open(wiki_root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        try:
            fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise PromotionInputError("PROMOTION_BUSY: another promoter holds this checkout") from exc
        before: dict[Path, tuple[bytes, int] | None] = {}
        for item in retained:
            path, decision = Path(item["path"]), lot["decisions"].get(item["path"]) or {}
            if (decision.get("lot") or {}).get("key") != lot["key"] or _refusal(decision):
                raise PromotionInputError(f"STALE_LOT : {path.name} n'a pas été retenue par ce calcul")
            if _sha256(path) != item["sha256"]:
                raise PromotionInputError(f"STALE_LOT : {path.name} a changé depuis le calcul")
            ok, refusal = authorize_apply(decision, path, wiki_root, raw_root=raw_root, lot_written=[])
            if not ok:
                raise PromotionInputError(f"refus du lot, {path.name} : {refusal}")
            for file in (path, _promotion_target_path(wiki_root, _parse_markdown(path)[0])):
                before[file] = (file.read_bytes(), file.stat().st_mode & 0o7777) if file.is_file() else None
        written, outputs = [], []
        try:
            for item in retained:
                out = apply_promotion(Path(item["path"]), wiki_root, lot["decisions"][item["path"]],
                                      raw_root=raw_root, lot_written=written)
                old = before.get(out)
                written.append({"path": out.resolve().relative_to(wiki_root.resolve()).as_posix(),
                                "sha256": _sha256(out),
                                "before": hashlib.sha256(old[0]).hexdigest() if old else None})
                outputs.append(out)
        except BaseException:
            _restore(before)
            raise
        return outputs
    finally:
        os.close(lock_fd)


def _restore(before: dict) -> None:
    failed = []
    for file, content in before.items():
        try:
            if content is None:
                file.unlink(missing_ok=True)
            elif not file.is_file() or file.read_bytes() != content[0]:
                file.write_bytes(content[0])
                file.chmod(content[1])
        except OSError as exc:
            failed.append(f"{file}: {exc}")
    if failed:
        raise PromotionInputError(f"LOT_PARTIAL : remise en état incomplète, à reprendre par git : {failed}")
