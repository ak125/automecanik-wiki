"""Tests for _scripts/quality-gates.py against fixtures in _scripts/tests/fixtures/.

Each fixture exercises one specific gate (positive or negative case).
We run the gates in-process and assert presence/absence of expected blocked_reasons.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

FIXTURES = Path(__file__).resolve().parent / "fixtures"
SCRIPTS_DIR = Path(__file__).resolve().parent.parent

# Load quality-gates.py as a module (filename has hyphen, can't import directly)
spec = importlib.util.spec_from_file_location(
    "quality_gates", SCRIPTS_DIR / "quality-gates.py"
)
qg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qg)


@pytest.fixture(scope="module")
def registry():
    return qg.load_registry()


@pytest.fixture(scope="module")
def source_catalog():
    return qg.load_source_catalog()


# Cases : (fixture_filename, expected_pattern_in_failures_OR_None_if_should_pass)
CASES = [
    ("valid-plaquette-de-frein.md", None),
    ("valid-non-safety-filtre.md", None),
    ("invalid-no-relation-to-part.md", "relation_to_part_missing"),
    ("invalid-overclaimed-brochure-high.md", "confidence_overclaimed"),
    ("invalid-legacy-symptoms-block.md", "legacy_symptoms_block"),
    ("invalid-source-slug-unknown.md", "source_slug_unknown"),
    ("invalid-maintenance-advice-missing.md", "maintenance_advice_missing"),
    # ADR-112 / ADR-113 (amendements d'ADR-033)
    ("valid-diagnostic-claims-v12.md", None),
    ("invalid-quick-check-cause-unlinked.md", "quick_check_cause_unlinked"),
    ("invalid-citation-not-in-sources.md", "citation_source_not_in_sources"),
    ("invalid-citation-not-raw-proven.md", "citation_source_not_raw_proven"),
    ("invalid-not-applicable-with-relations.md", "diagnostic_not_applicable_with_relations"),
    ("invalid-safety-rule-slug-duplicate.md", "safety_rule_slug_duplicate"),
]


@pytest.mark.parametrize("fixture_name, expected_failure", CASES)
def test_fixture_gate(fixture_name, expected_failure, registry, source_catalog):
    fpath = FIXTURES / fixture_name
    assert fpath.exists(), f"Missing fixture {fpath}"
    failures, warnings = qg.run_gates(fpath, registry, source_catalog)

    if expected_failure is None:
        # PASS expected
        assert not failures, f"Expected PASS but got failures: {failures}"
    else:
        # Must contain the expected failure pattern
        assert any(expected_failure in f for f in failures), (
            f"Expected failure containing {expected_failure!r}; got: {failures}"
        )


def test_source_catalog_loads(source_catalog):
    """Sanity check: catalog has at least our seed entries."""
    assert "bosch_fad_2020" in source_catalog
    assert "oem_renault_clio_iii_workshop" in source_catalog
    assert source_catalog["bosch_fad_2020"]["type"] == "brochure"


_CANON = "wiki/gamme/filtre-a-huile.md"


@pytest.mark.parametrize("current, revision_of, origin, collides", [
    ("proposals/filtre-a-huile.md", {"path": _CANON, "sha256": "0" * 64}, _CANON, False),
    ("proposals/filtre-a-huile.md", None, _CANON, True),
    ("proposals/filtre-a-huile.md", {"path": "wiki/gamme/autre.md"}, _CANON, True),
    ("proposals/filtre-a-huile.md", {"path": _CANON}, "proposals/ancienne.md", True),
    ("staging/filtre-a-huile.md", {"path": _CANON}, _CANON, True),
    (_CANON, None, _CANON, False),
])
def test_slug_collision_admits_only_the_declared_revision_pair(
        tmp_path, monkeypatch, current, revision_of, origin, collides):
    """ADR-117 D5 b : sous un slug enregistré, seule une proposition de `proposals/` qui déclare
    `revision_of.path` = le canon enregistré échappe à la collision."""
    monkeypatch.setattr(qg, "REPO_ROOT", tmp_path)
    fm = {"entity_type": "gamme", "slug": "filtre-a-huile"}
    if revision_of is not None:
        fm["revision_of"] = revision_of
    registry = {"gammes": {"filtre-a-huile": {"origin": origin}}}
    failures = qg.gate_slug_collision(fm, registry, tmp_path / current)
    assert bool(failures) is collides, failures
    if collides:
        assert failures[0].startswith("slug_collision:")


# --- Décision 277 (2026-12-11) : nom d'équipementier lié à une source citée ---

_BREMBO_URL = "https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374"


@pytest.fixture
def brand_source(tmp_path, monkeypatch):
    """A RAW archive of a Brembo page, pinned by the catalog and cited by the fiche."""
    import hashlib
    rel = "sources/auto-captures/disque-de-frein/brembo-indications.md"
    archive = tmp_path / rel
    archive.parent.mkdir(parents=True)
    archive.write_text(f"---\nsource_url: {_BREMBO_URL}\n---\nIndications et rodage\n", encoding="utf-8")
    digest = "sha256:" + hashlib.sha256(archive.read_bytes()).hexdigest()
    monkeypatch.setattr(qg, "RAW_REPO_PATH", tmp_path.resolve())
    catalog = {"brembo_indications": {
        "slug": "brembo_indications", "publisher": "Brembo", "type": "oem_workshop",
        "status": "to_capture", "archived_at": f"automecanik-raw/{rel}",
        "raw_ref": {"repo": "automecanik-raw", "expected_sha256": digest}}}
    fm = {"source_refs": [{"kind": "raw", "path": rel, "cid": digest}]}
    return fm, catalog, archive


def test_pollution_brand_accepted_when_sentence_links_cited_source(brand_source):
    fm, catalog, _ = brand_source
    body = (f"Le rodage se fait en douceur. Selon Brembo, des freinages violents peuvent "
            f"faire surchauffer le disque ([indications]({_BREMBO_URL})).\n")
    assert qg.gate_pollution(body, fm, catalog) == []


def test_pollution_brand_refused_without_linked_source(brand_source):
    fm, catalog, _ = brand_source
    issues = qg.gate_pollution("Brembo recommande ce disque.\n", fm, catalog)
    assert len(issues) == 1 and "décision 277" in issues[0]


def test_pollution_page_fragment_still_refused(brand_source):
    fm, catalog, _ = brand_source
    body = f"Skip to main content\nSelon Brembo, rodage doux ([indications]({_BREMBO_URL})).\n"
    issues = qg.gate_pollution(body, fm, catalog)
    assert len(issues) == 1 and "Skip to main content" in issues[0]


@pytest.mark.parametrize("body, why", [
    # La source est liée dans la phrase suivante, pas dans celle qui porte le nom.
    (f"Selon Brembo, rodage doux. Voir ([indications]({_BREMBO_URL})).\n", "phrase"),
    # Source éditée par Brembo : elle ne couvre pas un autre nom de la liste.
    (f"Selon Textar, rodage doux ([indications]({_BREMBO_URL})).\n", "marque"),
])
def test_pollution_brand_limit_cases_refused(brand_source, body, why):
    fm, catalog, _ = brand_source
    assert qg.gate_pollution(body, fm, catalog), why


def test_pollution_brand_refused_when_source_not_cited_or_archive_drifted(brand_source):
    fm, catalog, archive = brand_source
    body = f"Selon Brembo, rodage doux ([indications]({_BREMBO_URL})).\n"
    assert qg.gate_pollution(body, {"source_refs": []}, catalog), "source non citée par la fiche"
    archive.write_text(archive.read_text(encoding="utf-8") + "modifié\n", encoding="utf-8")
    issues = qg.gate_pollution(body, fm, catalog)
    assert issues and "expected_sha256" in issues[0]


def test_pollution_without_fiche_context_keeps_legacy_behaviour():
    assert qg.gate_pollution(f"Selon Brembo ([x]({_BREMBO_URL})).\n")


# --- Décision 278 (2026-12-11) : symptom_unstructured limitée aux sections de symptômes ---

_SYM_FM = {"entity_type": "gamme", "diagnostic_relations": []}


def test_symptom_word_in_post_assembly_check_accepted():
    body = ("## Symptômes & diagnostic\n\nUn filtre colmaté se remplace.\n\n"
            "## Entretien & bonnes pratiques\n\n- **Après le montage** — faire tourner le "
            "moteur et contrôler l'absence de fuite.\n")
    assert qg.gate_symptom_unstructured(_SYM_FM, body) == []


def test_symptom_word_unstructured_in_symptom_section_refused():
    body = ("## Symptômes & diagnostic\n\nUne fuite d'huile au joint du filtre.\n\n"
            "## FAQ\n\nAucune.\n")
    issues = qg.gate_symptom_unstructured(_SYM_FM, body)
    assert issues and "fuite" in issues[0]


@pytest.mark.parametrize("body", [
    # Sous-section H3 d'une section de symptômes : elle en fait partie.
    "## Symptômes d'usure\n\n### Moteur\n\nUne fuite au joint.\n\n## FAQ\n\nRien.\n",
    # Titre du gabarit, et section « Diagnostic ».
    "## Symptômes système auxquels cette pièce peut contribuer\n\nfuite\n",
    "## Diagnostic\n\nUne fuite au joint.\n",
    # Corps sans aucun titre H2 : rien ne délimite les sections, il est lu en entier.
    "Contrôler l'absence de fuite après le montage.\n",
])
def test_symptom_limit_cases_still_refused(body):
    assert qg.gate_symptom_unstructured(_SYM_FM, body)


def test_symptom_word_mirrored_in_relations_accepted():
    fm = {"entity_type": "gamme", "diagnostic_relations": [{"symptom_slug": "fuite-huile"}]}
    assert qg.gate_symptom_unstructured(fm, "## Symptômes & diagnostic\n\nUne fuite d'huile.\n") == []
