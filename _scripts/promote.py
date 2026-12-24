#!/usr/bin/env python3
"""
promote — Promotion WIKI auto-tiered (ADR-083, amende ADR-033 ; réf. ADR-059).

**Adapter CLI** (click) au-dessus de la bibliothèque canonique `promotion_decision`.
Frontière stricte : CLI → bibliothèque, JAMAIS bibliothèque → CLI. Le cœur métier
(evaluate_tier, gates composition, apply_promotion, résolveurs baseline) vit dans
`promotion_decision.py` (n'importe pas click : seuls `gates/` et les exporteurs qu'elle
charge à l'appel l'importent) ; ce module l'importe et l'expose au shell.

Décide la promotion d'une proposal validée vers le canon wiki
(`review_status: approved` + `exportable.seo: true`) via une PORTE DÉTERMINISTE
à deux tiers. Compose les 5 gates EXISTANTS (`_scripts/gates/`) + la formule
`compute-confidence-score.py`. **N'enrichit / ne génère JAMAIS** — il filtre,
décide, et DÉPLACE le canon proposé — écrit wiki/ puis supprime la proposal source,
move-semantics imposée par `check-slug-uniqueness` (mêmes invariants que `build_exports_seo.py`).

Pipeline :
    proposals/<slug>.md (review_status in {proposed, in_review})
        ↓ porte tiered déterministe (gates + confidence + truth_level + source diversity)
        ↓ TIER A  → wiki/<entity_type>/<slug>.md (review_status: approved, exportable.seo: true,
        ↓            reviewed_by: skill:promoter@<sha>, auto_promoted: true, promotion_tier: A)
        ↓ TIER B  → reste in_review (contrôles non satisfaits, motifs explicites).

TIER A (auto) — promu SSI TOUT est vrai :
    - les 5 gate wrappers (source/claim/contradiction/risk/confidence) = PASS ;
    - confidence_score >= AUTO_PROMOTE_THRESHOLD ;
    - truth_level in {L1, L2} ;
    - >= 2 source_refs de `kind` distincts.
TIER B (bloqué) — gate warn/fail, score insuffisant, L3/L4, diversité insuffisante
    ou vérification non couverte. Corriger les preuves puis réévaluer automatiquement.

Fail-closed : toute exception / tout doute → TIER B (jamais d'auto-approve sur erreur).
Validation automatique par défaut au seuil 0.85 ; aucun tampon humain par fiche.
Le dry-run reste le mode CLI par défaut ; --apply exécute les seules décisions éligibles.

Garde-fous (vérifiés par test_promote.py) : 0 LLM, 0 DB, 0 nouveau gate atomique,
    écriture uniquement sous wiki/<entity_type>/.

Usage :
    promote.py --wiki-root /opt/automecanik/automecanik-wiki --all --dry-run
    promote.py --wiki-root ... --target proposals/colonne-de-direction.md --apply
    promote.py --wiki-root ... --raw-root ... --all --apply
    promote.py --wiki-root ... --raw-root ... --lot mon-lot.txt --dry-run   # fiches nommées, jugées ensemble

Exit : 0 — diagnostic ou application réussie/skipped · 1 — application bloquée/échouée · 2 — usage/config invalide.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import click

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

# Frontière : le CLI IMPORTE la bibliothèque canonique (jamais l'inverse). Tout le
# cœur métier (constantes gouvernées ADR-083, evaluate_tier, apply_promotion,
# résolveurs baseline, décision canonique) vit dans promotion_decision (qui n'importe pas click).
from promotion_decision import (  # noqa: E402 — import après sys.path (adapter CLI → library)
    AUTO_PROMOTE_THRESHOLD,
    AUTO_PROMOTE_TRUTH_LEVELS,  # noqa: F401 — ré-exporté (contrat test_promote)
    PromotionInputError,
    PROMOTABLE_INPUT_STATUSES,
    _canon_already_approved,
    _declares_revision,
    _compute_shadow,  # noqa: F401 — ré-exporté (contrat test_promote)
    _encodable,
    _load_confidence_fn,
    _load_gates,
    _parse_markdown,
    _promotion_target_path,  # noqa: F401 — ré-exporté (contrat test_promote)
    apply_promotion,
    authorize_apply,
    canonical_promotion_decision,
    evaluate_tier,  # noqa: F401 — ré-exporté (contrat test_promote / test_promotion_decision)
)
from promotion_lot import apply_lot, decide_lot, read_lot  # noqa: E402 — import après sys.path


# --- CLI ----------------------------------------------------------------------
def _report_entry(file: Path, decision: dict) -> dict:
    # rétro-compat report : le pilote (SENSOR) lit `tier` (∈ {A,S}) et confidence_score.
    evaluation = decision.get("evaluation") or {}
    return {"file": str(file), **decision, "tier": evaluation.get("tier"),
            "confidence_score": evaluation.get("confidence_score")}


def _lot_report(lot_file: Path, wiki_root: Path, raw_root, threshold, gates, compute_score,
                do_apply: bool) -> tuple[dict, list[dict]]:
    """Juge le lot et, sur demande, le promeut en entier ou pas du tout."""
    try:
        files = read_lot(lot_file, wiki_root)
        lot = decide_lot(lot_file.stem, files, wiki_root, raw_root=raw_root, threshold=threshold,
                         gates=gates, compute_score=compute_score,
                         decide=canonical_promotion_decision)
    except (OSError, UnicodeError, ValueError, PromotionInputError) as exc:
        raise click.ClickException(str(exc)) from exc
    entries = {path: _report_entry(Path(path), decision) for path, decision in lot["decisions"].items()}
    codes = {r["path"]: r["codes"] for r in lot["removed"]}
    for path, why in codes.items():  # retirée du lot : non éligible ici, même si elle l'est seule
        entries[path].update(eligible=False, lot_removed=why)
        if entries[path].get("promotion_status") == "ELIGIBLE":
            entries[path]["promotion_status"] = "BLOCKED"
    if do_apply:
        kept = [r["path"] for r in lot["retained"]]
        try:
            for path, out in zip(kept, apply_lot(lot, wiki_root, raw_root=raw_root)):
                entries[path]["promoted_to"] = str(out)
        except Exception as exc:  # fail-closed : aucune fiche du lot n'est promue
            for path in kept:
                entries[path].update(tier="B", apply_error=str(exc))
    return {k: v for k, v in lot.items() if k != "decisions"}, list(entries.values())


def _candidate_files(wiki_root: Path, target: str | None, entity_id: str | None) -> list[Path]:
    proposals = wiki_root / "proposals"
    if target:
        p = (wiki_root / target).resolve() if not Path(target).is_absolute() else Path(target)
        return [p]
    # Same underscore metadata convention as the coverage/scoring batch readers.
    files = sorted(p for p in proposals.glob("*.md") if not p.name.startswith("_")) if proposals.is_dir() else []
    if entity_id:
        slug = entity_id.split(":", 1)[-1]
        files = [f for f in files if slug == f.stem]
    return files


@click.command()
@click.option("--wiki-root", type=click.Path(exists=True, file_okay=False, path_type=Path), required=True)
@click.option("--target", default=None, help="Une proposal précise (relatif au wiki-root).")
@click.option("--entity-id", default=None, help="Identité exacte (type:slug, ou slug seul pour compatibilité).")
@click.option("--all", "scan_all", is_flag=True, help="Scanner toutes les proposals/.")
@click.option("--lot", "lot_file", type=click.Path(exists=True, dir_okay=False, path_type=Path), default=None,
              help="Lot nommé : fichier texte, une fiche de proposals/ par ligne. Les fiches sont jugées "
                   "ensemble et promues toutes ou aucune.")
@click.option("--threshold", type=click.FloatRange(min=AUTO_PROMOTE_THRESHOLD, max=1.0),
              default=AUTO_PROMOTE_THRESHOLD, show_default=True,
              help="Seuil qualité automatique, au moins 0.85. Utiliser --dry-run pour ne rien écrire.")
@click.option("--raw-root", "raw_root", type=click.Path(exists=True, file_okay=False, path_type=Path),
              default=None, help="Checkout automecanik-raw (topology cross-repo). Absent ⇒ "
                                 "provenance UNAVAILABLE (fail-closed, jamais skip silencieux).")
@click.option("--apply", "do_apply", is_flag=True, help="Écrit les promotions éligibles (sinon dry-run).")
@click.option("--dry-run", "dry_run", is_flag=True, help="Force le dry-run (défaut si --apply absent).")
@click.option("--format", "output_format", type=click.Choice(["text", "json"]), default="text")
def main(wiki_root: Path, target: str | None, entity_id: str | None, scan_all: bool, lot_file: Path | None,
         threshold: float, raw_root: Path | None, do_apply: bool, dry_run: bool,
         output_format: str) -> None:
    if not (target or scan_all or entity_id or lot_file):
        raise click.UsageError("préciser --target, --entity-id, --lot ou --all")
    if lot_file and (target or scan_all or entity_id):
        raise click.UsageError("--lot s'emploie seul : la liste nomme déjà les fiches")
    if dry_run:
        do_apply = False

    # Frontière CLI : une erreur de cœur métier (PromotionInputError) est traduite ICI
    # en click.ClickException — la bibliothèque n'importe jamais click.
    try:
        gates = _load_gates()
        compute_score = _load_confidence_fn()
    except PromotionInputError as exc:
        raise click.ClickException(str(exc)) from exc
    # Topology (A3d) : --raw-root rend la provenance cross-repo enforçable. L'évaluateur
    # provenance lit AUTOMECANIK_RAW_PATH → le CLI (composition root) le renseigne depuis
    # --raw-root sans écraser un override explicite. Absent ⇒ provenance UNAVAILABLE.
    if raw_root and not os.environ.get("AUTOMECANIK_RAW_PATH"):
        os.environ["AUTOMECANIK_RAW_PATH"] = str(Path(raw_root).resolve())
    report: list[dict] = []
    lot = None
    if lot_file:
        lot, report = _lot_report(lot_file, wiki_root, raw_root, threshold, gates, compute_score, do_apply)
    files = [] if lot_file else _candidate_files(wiki_root, target, entity_id)

    for f in files:
        try:
            fm, body = _parse_markdown(f)
            if entity_id:
                requested_type, separator, requested_slug = entity_id.partition(":")
                if not separator:
                    requested_slug, requested_type = requested_type, None
                if fm.get("slug") != requested_slug or (
                        requested_type is not None and fm.get("entity_type") != requested_type):
                    report.append({"file": str(f), "tier": "B", "promotion_status": "BLOCKED",
                                   "eligible": False,
                                   "blocking_reasons": [{"code": "ENTITY_ID_MISMATCH", "evidence": {
                                       "requested": entity_id,
                                       "actual_type": fm.get("entity_type"),
                                       "actual_slug": fm.get("slug"),
                                   }}]})
                    continue
            if fm.get("review_status") not in PROMOTABLE_INPUT_STATUSES:
                report.append({"file": str(f), "tier": "skip", "promotion_status": "SKIP",
                               "eligible": False,
                               "reason": f"review_status={fm.get('review_status')} non promouvable"})
                continue
            # Une révision déclarée du canon (ADR-117 D2) va au décideur, qui la juge ; sinon
            # l'anti-écrasement (L4) saute la fiche.
            if not _declares_revision(fm) and _canon_already_approved(wiki_root, fm):
                report.append({"file": str(f), "tier": "skip", "promotion_status": "SKIP",
                               "eligible": False,
                               "reason": "canon déjà approved — pas d'écrasement (idempotent)"})
                continue
            # UN SEUL décideur canonique : dry-run ET apply partagent ce chemin
            # (snapshot → collect → decide). --apply ne redécide jamais.
            decision = canonical_promotion_decision(
                f, wiki_root, raw_root=raw_root, threshold=threshold,
                gates=gates, compute_score=compute_score)
        except Exception as exc:  # fail-closed
            report.append({"file": str(f), "tier": "B", "promotion_status": "BLOCKED",
                           "eligible": False,
                           "blocking_reasons": [{"code": "EVALUATION_ERROR",
                                                 "evidence": {"detail": str(exc)}}]})
            continue

        entry = _report_entry(f, decision)

        if do_apply:
            ok, refusal = authorize_apply(decision, f, wiki_root, raw_root=raw_root)
            if ok:
                try:
                    # apply_promotion = DUMB EXECUTOR : stampe l'évidence déjà décidée + déplace.
                    out = apply_promotion(f, wiki_root, decision, raw_root=raw_root)
                    entry["promoted_to"] = str(out)
                except Exception as exc:  # fail-closed
                    entry["tier"] = "B"
                    entry["apply_error"] = str(exc)
            else:
                entry["apply_refused"] = refusal
        report.append(entry)

    auto = sum(1 for r in report if r.get("tier") == "A")
    human = sum(1 for r in report if r.get("tier") == "B")
    eligible = sum(1 for r in report if r.get("eligible") is True)
    blocked = sum(1 for r in report if r.get("promotion_status") == "BLOCKED")
    unknown = sum(1 for r in report if r.get("promotion_status") == "UNKNOWN_FAIL_CLOSED")
    apply_failures = sum(1 for r in report if r.get("apply_error") or r.get("apply_refused")
                         or (do_apply and r.get("promotion_status") in {"BLOCKED", "UNKNOWN_FAIL_CLOSED"}))
    # Sortie UTF-8 : un demi-codet isolé (chaîne de l'auteur ou du catalogue recopiée dans le
    # rapport) y est écrit en échappement (`_encodable`) ; en json, c'est l'échappement JSON du
    # demi-codet, que `json.loads` relit tel quel — sauf une paire haut + bas, relue comme le
    # caractère qu'elle code.
    if output_format == "json":
        click.echo(_encodable(json.dumps({"threshold": threshold, "apply": do_apply,
                                          "apply_failures": apply_failures,
                                          "tier_A": auto, "tier_B": human,
                                          "eligible": eligible, "blocked": blocked,
                                          "unknown_fail_closed": unknown, "report": report,
                                          **({"lot": lot} if lot else {})},
                                         ensure_ascii=False, indent=2)))
    else:
        for r in report:
            codes = [x.get("code") for x in (r.get("blocking_reasons") or []) if isinstance(x, dict)]
            details = r.get("apply_error") or r.get("apply_refused") or codes or r.get("reason", "")
            click.echo(_encodable(f"[{r.get('promotion_status', r.get('tier'))}] "
                                  f"{Path(r['file']).name} tier={r.get('substance_tier', '-')} "
                                  f"eligible={r.get('eligible')} {details}"))
        if lot:
            click.echo(f"\nlot « {lot['name']} » : {len(lot['retained'])} fiches retenues sur "
                       f"{len(lot['members'])}, en {lot['rounds']} tours")
        click.echo(f"\néligibles={eligible}  bloqués={blocked}  unknown={unknown}  "
                   f"(TIER A legacy={auto})  seuil={threshold}  apply={do_apply}  erreurs_apply={apply_failures}")
    sys.exit(1 if do_apply and apply_failures else 0)


if __name__ == "__main__":
    main()
