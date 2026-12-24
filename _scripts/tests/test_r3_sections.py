"""Sections de la page conseil R3 : schéma, export, rangement RAW et pièce sans procédure."""
from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import jsonschema
import pytest
import yaml

import author_from_raw as author_mod
import build_exports_seo as builder
import gen_coverage_map as coverage
from editorial_sections import FORMER_SECTION, FORMER_TITLE, SECTION_FORMAT, SECTION_SPEC, format_facts, written_title

ROOT = Path(__file__).resolve().parents[2]
ENTITY_SCHEMA = json.loads((ROOT / "_meta/schema/entity-data/gamme.schema.json").read_text(encoding="utf-8"))
EXPORT_SCHEMA = json.loads((ROOT / "_meta/schema/exports-seo.schema.json").read_text(encoding="utf-8"))

SPEC = importlib.util.spec_from_file_location("quality_gates_r3", ROOT / "_scripts/quality-gates.py")
GATES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GATES)

NEW_SECTIONS = ("before_replacement", "safety_warnings", "pre_install_checks", "professional_help", "removal_procedure", "installation_procedure",
                "common_mistakes", "post_install_checks")


def _block(text: str) -> dict:
    return {"content_md": f"{text} : contenu de test assez long pour passer le minimum du schéma.",
            "source_ids": ["oem:notice_de_test"], "truth_level": "sourced"}


def _entity(*sections: str) -> dict:
    return {"pg_id": 7, "family": "filtration", "editorial": {s: _block(format_facts(s, [s])) for s in sections}}


def _gate(entity: dict) -> list[str]:
    return GATES.gate_schema_invalid({"schema_version": "2.0.0", "id": "gamme:piece-test", "entity_type": "gamme",
                                      "slug": "piece-test", "title": "Pièce", "lang": "fr", "entity_data": entity})


def _errors(entity: dict) -> list[str]:
    return [e.message for e in jsonschema.Draft202012Validator(ENTITY_SCHEMA).iter_errors(entity)]


def _blocks(entity: dict) -> list[dict]:
    fm = {"entity_type": "gamme", "slug": "piece-test", "source_refs": [], "entity_data": entity}
    return builder._extract_facts_sources_blocks(fm, "", "gamme")[2]


def _canon(tmp_path: Path, entity: dict) -> Path:
    """Fiche complète approuvée, dans un dépôt de test."""
    fm = {"schema_version": "2.0.0", "id": "gamme:piece-test", "entity_type": "gamme", "slug": "piece-test",
          "title": "Pièce de test", "lang": "fr", "review_status": "approved",
          "exportable": {"rag": False, "seo": True, "support": False},
          "source_refs": [{"kind": "raw", "path": "recycled/piece-test.md"}], "entity_data": entity}
    path = tmp_path / "wiki" / "gamme" / "piece-test.md"
    path.parent.mkdir(parents=True)
    path.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False)
                    + "---\n\n# Pièce de test\n", encoding="utf-8")
    return path


def test_new_sections_are_accepted_and_exported_as_r3(tmp_path: Path) -> None:
    entity = _entity("function", *NEW_SECTIONS, "faq")
    assert _errors(entity) == [] and _gate(entity) == []
    payload = builder.build_export(_canon(tmp_path, entity), tmp_path, "0" * 40, "2026-01-01T00:00:00Z")
    assert payload is not None
    jsonschema.validate(payload, EXPORT_SCHEMA)
    assert [b["section"] for b in payload["blocks"]] == ["function", *NEW_SECTIONS, "faq"]
    for block in payload["blocks"]:
        assert block["role"] == "R3_CONSEILS"
        assert block["content_md"] == entity["editorial"][block["section"]]["content_md"]
        assert block["source_ids"] == ["oem:notice_de_test"]


def test_unknown_section_is_refused() -> None:
    errors = _errors(_entity("function", "removal_steps"))
    assert len(errors) == 1 and "removal_steps" in errors[0]


@pytest.mark.parametrize("section", NEW_SECTIONS)
def test_section_without_source_or_text_is_refused_and_never_exported(section: str) -> None:
    for field, value in (("source_ids", None), ("source_ids", []), ("content_md", None)):
        entity = _entity("function", section)
        if value is None:
            del entity["editorial"][section][field]
        else:
            entity["editorial"][section][field] = value
        assert _errors(entity), f"{section} sans {field} doit être refusé"
        assert any(f"editorial.{section}" in m and field in m for m in _gate(entity))
        assert [b["section"] for b in _blocks(entity)] == ["function"]


LINE = "une phrase assez longue pour dépasser à elle seule le minimum de soixante caractères."


@pytest.mark.parametrize("section, content, defect", [
    ("removal_procedure", f"1. {LINE}\n\n2. {LINE}", "ligne 2 : ligne vide"),
    ("removal_procedure", f"1. {LINE}\n- {LINE}", "ligne 2 : « 2. » attendu"),
    ("installation_procedure", f"1. {LINE}\n3. {LINE}", "ligne 2 : « 2. » attendu"),
    ("installation_procedure", LINE, "ligne 1 : « 1. » attendu"),
    ("installation_procedure", f"1. {LINE}\n   - {LINE}", "ligne 2 : ligne en retrait"),
    ("post_install_checks", f"- {LINE}\n1. {LINE}", "ligne 2 : « - » attendu"),
    ("common_mistakes", f"| erreur | geste |\n- {LINE}", "ligne 1 : tableau"),
    ("safety_warnings", f"{LINE}\n\n- {LINE}", "ligne 3 : liste interdite"),
    ("safety_warnings", f"{LINE}\n<b>danger</b>", "ligne 2 : balise HTML"),
    ("before_replacement", f"## Montage\n{LINE}", "ligne 1 : titre"),
    ("before_replacement", f"{LINE}\n1. {LINE}", "ligne 2 : seules les listes"),
])
def test_malformed_section_names_field_and_line(section: str, content: str, defect: str) -> None:
    entity = _entity(section)
    entity["editorial"][section]["content_md"] = content
    messages = _gate(entity)
    assert any(f"editorial.{section}.content_md, {defect}" in m for m in messages), messages


@pytest.mark.parametrize("section, content", [
    ("removal_procedure", f"1. {LINE}\n2. **Filtre vissé** : {LINE}\n"),
    ("post_install_checks", f"- {LINE}\n- pression < 2 bar, selon la notice"),
    ("safety_warnings", f"{LINE}\n\n**Huile chaude** : {LINE}"),
    ("before_replacement", f"{LINE}\n\n- {LINE}\n- [Choisir la pièce](/pieces/x-1.html)"),
])
def test_well_formed_section_is_accepted(section: str, content: str) -> None:
    entity = _entity(section)
    entity["editorial"][section]["content_md"] = content
    assert _gate(entity) == []


@pytest.mark.parametrize("section", NEW_SECTIONS)
def test_truth_level_other_than_sourced_and_short_text_are_refused(section: str) -> None:
    entity = _entity(section)
    entity["editorial"][section]["truth_level"] = "inferred"
    assert any(f"{section}.truth_level : « sourced » attendu" in m for m in _gate(entity))
    entity = _entity(section)
    entity["editorial"][section]["content_md"] = format_facts(section, ["Trop court."])
    assert any(f"{section}.content_md" in m and "60 au moins" in m for m in _gate(entity))


def test_older_sections_keep_their_free_form() -> None:
    entity = _entity("failure_symptoms", "replacement_guidance", "faq")
    for block in entity["editorial"].values():
        block.update(content_md=f"## Titre\n\n1. {LINE}\n\n| a | b |", truth_level="editorial")
    assert _gate(entity) == []


def test_replacement_guidance_is_still_accepted_and_exported() -> None:
    entity = _entity("replacement_guidance")
    assert _errors(entity) == []
    assert [(b["role"], b["section"]) for b in _blocks(entity)] == [("R3_CONSEILS", "replacement_guidance")]


def test_part_without_procedure_emits_nothing_more() -> None:
    """Consommable, faisceau, pneu : ni dépose ni pose. Rien n'est émis, rien n'est refusé."""
    entity = _entity("function", "failure_symptoms", "maintenance_interval", "faq")
    assert _errors(entity) == []
    assert _gate(entity) == []
    assert {b["section"] for b in _blocks(entity)} == set(entity["editorial"])
    only_mount = copy.deepcopy(entity)
    only_mount["editorial"]["installation_procedure"] = _block("1. pose seule")
    assert _errors(only_mount) == []
    assert "removal_procedure" not in {b["section"] for b in _blocks(only_mount)}


def test_section_lists_agree() -> None:
    """Schéma, rôles d'export et titres : une section ajoutée à une seule liste est refusée ici."""
    schema = set(ENTITY_SCHEMA["properties"]["editorial"]["properties"])
    assert schema == set(builder._GAMME_EDITORIAL_ROLES) == set(SECTION_SPEC)
    assert set(author_mod.ASPECT_TO_SECTION.values()) <= schema
    assert set(SECTION_FORMAT) == set(NEW_SECTIONS)
    titles = [title for title, _ in SECTION_SPEC.values()]
    assert len(titles) == len(set(titles))


@pytest.mark.parametrize("aspect", ["common_mistakes", "selection_anti_mistakes"])
def test_raw_mistakes_go_to_their_own_section(tmp_path: Path, aspect: str) -> None:
    raw, slug = tmp_path / "raw", "piece-test"
    bucket = raw / "sources" / "web-research" / slug
    bucket.mkdir(parents=True)
    claim = "Ne pas " + "x" * 130
    (bucket / f"{aspect}.md").write_text(
        f"---\naspect: {aspect}\n---\n\n## Faits sourcés\n- {claim} — https://exemple.test/p — high\n",
        encoding="utf-8")
    proposals = tmp_path / "proposals"
    proposals.mkdir()
    (proposals / f"{slug}.md").write_text(
        "---\nentity_type: gamme\nslug: piece-test\ntitle: Pièce\nentity_data:\n  pg_id: 7\n---\n\n# Pièce\n",
        encoding="utf-8")
    md, _ = author_mod.author(slug, raw, proposals)
    fm, body = author_mod._split_fm(md)
    assert set(fm["entity_data"]["editorial"]) == {"common_mistakes"}
    assert "## Erreurs à éviter" in body
    assert fm["entity_data"]["editorial"]["common_mistakes"]["content_md"] == f"- {claim}."
    assert _gate(fm["entity_data"]) == []

    new, old = SECTION_SPEC["common_mistakes"][0], SECTION_SPEC[FORMER_SECTION["common_mistakes"]][0]
    for headings, expected in (({new}, new), ({old}, old), ({new, old}, new), (set(), new)):
        assert [c["section"] for c in coverage._collect_claims(slug, raw, headings)] == [expected]


@pytest.mark.parametrize("section, title", [
    ("pre_install_checks", "## Vérifier la pièce avant le remontage"),
    ("removal_procedure", "## Démontage de la pièce"),
    ("installation_procedure", "## Remontage de la pièce"),
    ("post_install_checks", "## Contrôles après le remontage"),
])
def test_renamed_title_is_written_and_the_former_one_still_read(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch, section: str, title: str) -> None:
    old = FORMER_TITLE[section]
    assert SECTION_SPEC[section] == (title, section) and old != title
    assert old not in {t for t, _ in SECTION_SPEC.values()}
    raw, slug = tmp_path / "raw", "piece-test"
    bucket = raw / "sources" / "web-research" / slug
    bucket.mkdir(parents=True)
    (bucket / "essai.md").write_text(
        f"---\naspect: essai\n---\n\n## Faits sourcés\n- {'x' * 130} — https://exemple.test/p — high\n",
        encoding="utf-8")
    monkeypatch.setitem(author_mod.ASPECT_TO_SECTION, "essai", section)
    for headings, expected in (({title}, title), ({old}, old), ({title, old}, title), (set(), title)):
        assert written_title(section, headings) == expected
        assert [c["section"] for c in coverage._collect_claims(slug, raw, headings)] == [expected]


def test_title_changes_leave_keys_and_other_titles_alone() -> None:
    assert set(FORMER_TITLE) == {"pre_install_checks", "removal_procedure", "installation_procedure",
                                 "post_install_checks"}
    assert all(key == section for section, (_, key) in SECTION_SPEC.items())
