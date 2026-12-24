"""Étapes séparées par montage : forme admise, refus nommés, export, et fiches sans montage."""
from __future__ import annotations

import copy
import json

import click
import jsonschema
import pytest

from editorial_sections import MOUNTING_SECTIONS, mounting_issues, render_mountings_content_md
from test_r3_sections import EXPORT_SCHEMA, _blocks, _canon, _entity, _errors, _gate, builder

VISSE, CARTOUCHE = "oem:notice_filtre_visse", "oem:notice_cartouche"


def _steps(section: str, *titles: str) -> str:
    marks = [f"{i}." if section != "post_install_checks" else "-" for i in range(1, len(titles) + 1)]
    return "\n".join(f"{mark} **{title}** : explication du geste." for mark, title in zip(marks, titles))


def _mounted(section: str) -> dict:
    return _rendered({
        "warning_md": "Moteur froid : l'huile chaude brûle.",
        "mountings": [
            {"name": "Filtre vissé", "hint": "Un pot en métal, changé en entier.",
             "content_md": _steps(section, "Premier geste", "Second geste"), "source_ids": [VISSE]},
            {"name": "Cartouche", "content_md": _steps(section, "Ouvrir le couvercle"), "source_ids": [CARTOUCHE]},
        ],
        "checklist_md": "- **Niveau** : contrôler la jauge.\n- **Fuite** : regarder sous le moteur.",
        "source_ids": [VISSE, CARTOUCHE], "truth_level": "sourced"})


def _rendered(block: dict) -> dict:
    return {"content_md": render_mountings_content_md(block), **{k: v for k, v in block.items() if k != "content_md"}}


def _mounted_entity(**changes: dict) -> dict:
    entity = _entity("function")
    entity["editorial"].update({section: _mounted(section) for section in MOUNTING_SECTIONS} | changes)
    return entity


def _refused(entity: dict, *expected: str) -> None:
    """Refus à la garde et à l'export, avec le même message."""
    gate = " | ".join(_gate(entity))
    with pytest.raises(click.ClickException) as error:
        _blocks(entity)
    for text in expected:
        assert text in gate and text in error.value.message


def test_mountings_are_copied_word_for_word_and_text_is_built(tmp_path) -> None:
    entity = _mounted_entity()
    assert _errors(entity) == [] and _gate(entity) == []
    path = _canon(tmp_path, entity)
    payload = builder.build_export(path, tmp_path, "0" * 40, "2026-01-01T00:00:00Z")
    jsonschema.validate(payload, EXPORT_SCHEMA)
    assert payload == builder.build_export(path, tmp_path, "0" * 40, "2026-01-01T00:00:00Z")
    for block in payload["blocks"][1:]:
        written = entity["editorial"][block["section"]]
        for field in ("mountings", "warning_md", "checklist_md"):
            assert block[field] == written[field]
    for field in ("warning_md", "checklist_md"):
        alone = copy.deepcopy(payload)
        del alone["blocks"][1]["mountings"]
        del alone["blocks"][1]["checklist_md" if field == "warning_md" else "warning_md"]
        with pytest.raises(jsonschema.ValidationError, match="mountings"):
            jsonschema.validate(alone, EXPORT_SCHEMA)
    assert payload["blocks"][1]["content_md"] == (
        "Moteur froid : l'huile chaude brûle.\n\n"
        "**Filtre vissé** : Un pot en métal, changé en entier.\n\n"
        "1. **Premier geste** : explication du geste.\n2. **Second geste** : explication du geste.\n\n"
        "**Cartouche**\n\n1. **Ouvrir le couvercle** : explication du geste.\n\n"
        "**Avant la remise en service**\n\n"
        "- **Niveau** : contrôler la jauge.\n- **Fuite** : regarder sous le moteur.")


def test_one_mounting_alone_or_missing_from_one_block_is_accepted() -> None:
    entity = _mounted_entity()
    pose = entity["editorial"]["installation_procedure"]
    pose["mountings"].pop()
    entity["editorial"]["installation_procedure"] = _rendered(pose)
    assert _errors(entity) == [] and _gate(entity) == []
    for section in MOUNTING_SECTIONS:
        entity["editorial"][section]["mountings"] = entity["editorial"][section]["mountings"][:1]
        entity["editorial"][section] = _rendered(entity["editorial"][section])
    assert _gate(entity) == [] and len(_blocks(entity)) == 4


@pytest.mark.parametrize("change, expected", [
    (lambda m: m.pop("name"), "montage 2 : nom absent"),
    (lambda m: m.update(name=" "), "montage 2 : nom absent"),
    (lambda m: m.update(name="filtre vissé"), "montage 2 (« filtre vissé ») : nom déjà utilisé"),
    (lambda m: m.update(hint=""), "montage 2 (« Cartouche ») : hint vide"),
    (lambda m: m.pop("content_md"), "montage 2 (« Cartouche ») : étapes absentes"),
    (lambda m: m.update(content_md="\n"), "montage 2 (« Cartouche ») : étapes absentes"),
    (lambda m: m.pop("source_ids"), "montage 2 (« Cartouche ») : aucune source"),
    (lambda m: m.update(source_ids=[]), "montage 2 (« Cartouche ») : aucune source"),
    (lambda m: m.update(source_ids=["oem:ailleurs"]), "montage 2 (« Cartouche ») : source oem:ailleurs absente du bloc"),
    (lambda m: m.update(content_md="1. Ouvrir le couvercle."),
     "montage 2 (« Cartouche ») : ligne 1 : « **Geste court** : explication » attendu"),
    (lambda m: m.update(content_md="1. **Ouvrir** : geste.\n\n1. **Sortir** : geste."),
     "montage 2 (« Cartouche ») : ligne 2 : ligne vide"),
    (lambda m: m.update(content_md="- **Ouvrir** : geste."), "montage 2 (« Cartouche ») : ligne 1 : « 1. » attendu"),
])
@pytest.mark.parametrize("section", ["removal_procedure", "installation_procedure"])
def test_faulty_mounting_is_refused_by_name(section, change, expected) -> None:
    entity = _mounted_entity()
    change(entity["editorial"][section]["mountings"][1])
    _refused(entity, f"entity_data.editorial.{section} : {expected}")


def test_checks_take_bullets_not_numbers() -> None:
    entity = _mounted_entity()
    entity["editorial"]["post_install_checks"]["mountings"][0]["content_md"] = "1. **Regarder** : pas de fuite."
    _refused(entity, "montage 1 (« Filtre vissé ») : ligne 1 : « - » attendu")


@pytest.mark.parametrize("value", [[], None, "Cartouche"])
def test_empty_mountings_are_refused(value) -> None:
    entity = _mounted_entity()
    entity["editorial"]["removal_procedure"]["mountings"] = value
    _refused(entity, "entity_data.editorial.removal_procedure : mountings : au moins un montage attendu")


def test_mounting_renamed_in_one_block_is_refused() -> None:
    entity = _mounted_entity()
    pose = entity["editorial"]["installation_procedure"]
    pose["mountings"][1]["name"] = "Cartouches"
    entity["editorial"]["installation_procedure"] = _rendered(pose)
    _refused(entity, "entity_data.editorial.installation_procedure : montage « Cartouches » absent de removal_procedure")


@pytest.mark.parametrize("field", ["warning_md", "checklist_md"])
def test_shared_text_empty_or_without_mountings_is_refused(field) -> None:
    entity = _mounted_entity()
    entity["editorial"]["installation_procedure"][field] = " "
    _refused(entity, f"entity_data.editorial.installation_procedure : {field} vide")
    entity = _entity("function", "installation_procedure")
    entity["editorial"]["installation_procedure"][field] = _mounted("installation_procedure")[field]
    _refused(entity, f"entity_data.editorial.installation_procedure : {field} présent sans mountings")


@pytest.mark.parametrize("section", ["function", "common_mistakes", "faq"])
@pytest.mark.parametrize("field", ["mountings", "warning_md", "checklist_md"])
def test_fields_in_another_block_are_refused(section, field) -> None:
    entity = _mounted_entity(**{section: _entity(section)["editorial"][section]})
    entity["editorial"][section][field] = _mounted("removal_procedure")[field]
    assert _errors(entity)
    _refused(entity, f"entity_data.editorial.{section} : {field} interdit ici")


def test_text_different_from_the_mountings_is_refused() -> None:
    entity = _mounted_entity()
    entity["editorial"]["removal_procedure"]["content_md"] += "\n3. **Ajout** : à la main."
    _refused(entity, "entity_data.editorial.removal_procedure : content_md différent du texte fabriqué")


def test_block_without_mountings_keeps_its_export() -> None:
    entity = _entity("function", *MOUNTING_SECTIONS)
    before = copy.deepcopy(entity)
    assert mounting_issues(entity["editorial"]) == []
    for block in _blocks(entity):
        assert set(block) == {"role", "section", "content_md", "source_ids", "truth_level", "usefulness_target"}
        assert block["content_md"] == before["editorial"][block["section"]]["content_md"]
    assert json.dumps(entity) == json.dumps(before)
