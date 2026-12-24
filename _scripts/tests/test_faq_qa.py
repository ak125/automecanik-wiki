"""FAQ en paires question et réponse : forme admise, refus nommés, export, et fiches sans `qa`."""
from __future__ import annotations

import copy

import click
import jsonschema
import pytest

from editorial_sections import qa_issues, render_qa_content_md
from test_r3_sections import EXPORT_SCHEMA, _blocks, _canon, _entity, _errors, _gate, builder

NOTICE, FABRICANT = "oem:notice_de_test", "oem:fabricant_de_test"


def _faq(*pairs: dict) -> dict:
    sources = list(dict.fromkeys(s for pair in pairs for s in pair["source_ids"]))
    return {"content_md": render_qa_content_md(list(pairs)), "source_ids": sources,
            "truth_level": "sourced", "qa": list(pairs)}


def _pair(question: str, answer: str = "Une réponse courte, assez longue pour le minimum du schéma.", *sources: str) -> dict:
    return {"question": question, "answer_md": answer, "source_ids": list(sources or (NOTICE,))}


def _entity_with(faq: dict) -> dict:
    entity = _entity("function")
    entity["editorial"]["faq"] = faq
    return entity


GOOD = _faq(_pair("Pourquoi changer la pièce ?"),
            _pair("Peut-on le faire soi-même ?", "Oui, avec **prudence**.\n\n- Première chose.\n- Seconde chose.", FABRICANT, NOTICE))


def test_pairs_are_copied_word_for_word_and_text_is_built(tmp_path) -> None:
    entity = _entity_with(copy.deepcopy(GOOD))
    assert _errors(entity) == [] and _gate(entity) == []
    payload = builder.build_export(_canon(tmp_path, entity), tmp_path, "0" * 40, "2026-01-01T00:00:00Z")
    jsonschema.validate(payload, EXPORT_SCHEMA)
    block = next(b for b in payload["blocks"] if b["section"] == "faq")
    assert block["qa"] == GOOD["qa"]
    assert block["source_ids"] == [NOTICE, FABRICANT]
    assert block["content_md"].startswith("## Pourquoi changer la pièce ?\n\nUne réponse")


def test_faq_without_pairs_is_exported_as_before() -> None:
    entity = _entity("function", "faq")
    assert _errors(entity) == [] and _gate(entity) == [] and qa_issues(entity["editorial"]) == []
    block = _blocks(entity)[1]
    assert block["content_md"] == entity["editorial"]["faq"]["content_md"]
    assert set(block) == {"role", "section", "content_md", "source_ids", "truth_level", "usefulness_target"}


@pytest.mark.parametrize(("change", "expected"), [
    (lambda f: f.update(qa=[]), "au moins une question attendue"),
    (lambda f: f.update(qa="Pourquoi ?"), "au moins une question attendue"),
    (lambda f: f["qa"].append("Pourquoi ?"), "question 3 : question, answer_md et source_ids attendus"),
    (lambda f: f["qa"][0].update(question="Pourquoi changer la pièce"), "question 1 : une ligne finie par"),
    (lambda f: f["qa"][1].update(question="  pourquoi CHANGER la pièce ?"), "question 2 : question déjà posée"),
    (lambda f: f["qa"][0].update(answer_md="  "), "question 1 : réponse vide"),
    (lambda f: f["qa"][0].update(answer_md="Texte.\n## Titre"), "question 1 : titre, tableau ou HTML"),
    (lambda f: f["qa"][0].update(answer_md="| a | b |"), "question 1 : titre, tableau ou HTML"),
    (lambda f: f["qa"][0].update(answer_md="Voir <a href='x'>ici</a>."), "question 1 : titre, tableau ou HTML"),
    (lambda f: f["qa"][0].update(source_ids=[]), "question 1 : aucune source"),
    (lambda f: f["qa"][0].update(reponse="autre"), "question 1 : champ inconnu reponse"),
    (lambda f: f.update(source_ids=[NOTICE]), "source_ids du bloc différent"),
    (lambda f: f.update(content_md=f["content_md"] + " Ajout."), "content_md différent du texte fabriqué"),
])
def test_a_faulty_pair_is_refused_by_the_gate_and_the_export(change, expected) -> None:
    faq = copy.deepcopy(GOOD)
    change(faq)
    entity = _entity_with(faq)
    assert expected in " | ".join(_gate(entity))
    with pytest.raises(click.ClickException) as error:
        _blocks(entity)
    assert expected in error.value.message


def test_pairs_are_refused_outside_the_faq() -> None:
    entity = _entity("function")
    entity["editorial"]["function"]["qa"] = copy.deepcopy(GOOD["qa"])
    assert _errors(entity) and "qa interdit ici" in " | ".join(_gate(entity))
    with pytest.raises(click.ClickException, match="FAQ refusée"):
        _blocks(entity)
