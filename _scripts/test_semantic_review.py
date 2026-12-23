#!/usr/bin/env python3
"""
Tests de l'auto-review de sens (ADR-119 D2, D3, D8) : `semantic_review.py` et son branchement dans
`promotion_decision.py`.

Précondition (d) d'ADR-119 D4 : la condition `semantic_auto_review_pass` est fausse pour une
exécution absente, périmée, incomplète, en erreur ou illisible ; un FAIL n'est jamais remplacé par
un PASS sur la même clé ; le branchement vaut quelle que soit `SAFETY_AUTO_APPROVAL_ADR`.

Discipline test_promote : 0 LLM / 0 DB. Les exécutions sont écrites à la main, ou produites par
l'exécuteur avec un relecteur simulé, dans un dépôt git temporaire, avec une capture RAW temporaire.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

import semantic_review as sr  # noqa: E402
import semantic_review_executor as sre  # noqa: E402

CAPTURE_PATH = "sources/auto-captures/plaquette-test/capture.md"
CAPTURE = ("# Remplacement\n\nToujours remplacer les plaquettes par essieu complet.\n"
           "Contrôler l'épaisseur minimale   indiquée par le constructeur.\n")
QUOTE = "remplacer les plaquettes par essieu complet"
BODY = ("## Rôle technique\n\nLa plaquette frotte sur le disque.\n\n"
        "- Remplacer par essieu.\n- Contrôler l'épaisseur.\n\n"
        "| Pièce | Usure |\n|---|---|\n| Plaquette | Oui |\n\n"
        "> Attention au rodage.\n\n```\nnote\n```\n")


def _load_decision():
    spec = importlib.util.spec_from_file_location("_promotion_decision_sr", SCRIPTS_DIR / "promotion_decision.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                           "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
                          cwd=root, check=True, capture_output=True, text=True).stdout


def _commit(root: Path, message: str = "test") -> None:
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--allow-empty", "-m", message)


@pytest.fixture
def w(tmp_path):
    """WIKI temporaire versionné (schéma d'exécution copié) et RAW temporaire à une capture."""
    root, raw = tmp_path / "wiki", tmp_path / "raw"
    capture = raw / CAPTURE_PATH
    capture.parent.mkdir(parents=True)
    capture.write_text(CAPTURE, encoding="utf-8")
    cid = "sha256:" + hashlib.sha256(capture.read_bytes()).hexdigest()
    (root / sr.RUN_SCHEMA_RELPATH).parent.mkdir(parents=True)
    shutil.copy(SCRIPTS_DIR.parent / sr.RUN_SCHEMA_RELPATH, root / sr.RUN_SCHEMA_RELPATH)
    _git(root, "init", "-q")
    _commit(root, "init")
    fm = {"entity_type": "gamme", "slug": "plaquette-test", "title": "Plaquette",
          "source_refs": [{"kind": "raw", "path": CAPTURE_PATH, "cid": cid},
                          {"kind": "external_url", "url": "https://example.invalid/a"}]}
    return SimpleNamespace(root=root, raw=raw, fm=fm, body=BODY, cid=cid)


def _refutation(w, i, verdict, quote=QUOTE):
    passage = None if quote is None else {"path": CAPTURE_PATH, "cid": w.cid, "quote": quote}
    return {"refuter_id": f"r{i}", "model": "model-a", "verdict": verdict, "passage": passage}


def _candidate(w, klass, verdicts, *, quotes=None, cid="c1"):
    quotes = quotes or [QUOTE] * len(verdicts)
    return {"id": cid, "class": klass, "segment_id": "body:2", "claim_ids": ["a1"],
            "statement": "La fiche omet le remplacement par essieu.", "raised_by": ["p0"],
            "refutations": [_refutation(w, i, v, q) for i, (v, q) in enumerate(zip(verdicts, quotes))]}


def _run(w, *, fm=None, body=None, candidates=(), passes=2, drop_segment=False, error=None):
    packet = sr.build_packet(fm or w.fm, body or w.body, w.raw)
    segments = [{"id": s["id"], "sha256": s["sha256"], "no_claims": True} for s in packet["segments"]]
    for s in segments:
        if s["id"] == "body:2":  # « La plaquette frotte sur le disque. »
            del s["no_claims"]
            s["claims"] = [{"id": "a1", "text": "La plaquette frotte sur le disque.", "kind": "affirmation"}]
    if drop_segment:
        segments = [s for s in segments if s["id"] != "body:1"]
    ids = [s["id"] for s in segments]
    run = {"schema_version": sr.SCHEMA_VERSION, "key": packet["key"], "key_inputs": packet["key_inputs"],
           "models": ["model-a", "model-b"], "segments": segments,
           "passes": [{"pass_id": f"p{i}", "model": "model-b", "covered_segments": ids}
                      for i in range(passes)],
           "candidates": list(candidates)}
    if error:
        run["error"] = error
    return run


def _record(w, run, *, commit=True):
    path = sr.record_run(w.root, w.fm["slug"], w.fm, w.body, run)
    if commit:
        _commit(w.root, "run")
    return path


def _status(w, fm=None, body=None):
    return sr.review_status(w.root, w.fm["slug"], fm or w.fm, body or w.body, w.raw)


# --- Statut de la fiche (D3) --------------------------------------------------------------

def test_absent_run_is_never_a_pass(w):
    status = _status(w)
    assert status["status"] == "ABSENT" and status["pass"] is False


def test_clean_run_passes_and_traces_d8_fields(w):
    _record(w, _run(w))
    status = _status(w)
    assert status["status"] == "PASS" and status["pass"] is True, status
    run = status["runs"][0]
    assert run["verdict"] == "PASS"
    assert run["confirmed_by_class"] == {"valeur": 0, "securite": 0, "sens": 0, "formulation": 0}
    assert run["dismissed"] == 0 and run["unsettled_share"] is None
    assert status["key"] == sr.review_key(w.fm, w.body)[0]


def test_candidate_dismissed_by_three_anchored_refutations(w):
    """Citation retrouvée malgré casse d'origine, espaces et retour à la ligne normalisés."""
    _record(w, _run(w, candidates=[_candidate(w, "securite", ["refuted"] * 3, quotes=[
        QUOTE, "Contrôler l'épaisseur minimale indiquée", "Toujours remplacer les plaquettes"])]))
    status = _status(w)
    assert status["pass"] is True, status
    assert status["runs"][0]["dismissed"] == 1


@pytest.mark.parametrize("verdicts, quotes, unsettled", [
    # Un passage introuvable dans la capture confirme le candidat, même réfuté.
    (["refuted"] * 3, [QUOTE, QUOTE, "remplacer une seule plaquette"], 1),
    # Aucune capture ne tranche : le candidat reste confirmé.
    (["refuted", "refuted", "undecidable"], [QUOTE, QUOTE, None], 1),
    # Écart confirmé par un passage : tranché.
    (["refuted", "upheld", "refuted"], [QUOTE] * 3, 0),
])
def test_candidate_not_unanimously_refuted_with_passage_is_confirmed(w, verdicts, quotes, unsettled):
    _record(w, _run(w, candidates=[_candidate(w, "sens", verdicts, quotes=quotes)]))
    status = _status(w)
    assert status["status"] == "FAIL" and status["pass"] is False, status
    run = status["runs"][0]
    assert run["confirmed_by_class"]["sens"] == 1
    assert run["unsettled_confirmed"] == unsettled
    assert run["unsettled_share"] == float(unsettled)


# Preuve par la fiche : « La plaquette frotte sur le disque. » est body:2, « Remplacer par essieu. » body:3.
FICHE_PASSAGE = {"segment_id": "body:3", "quote": "Remplacer par essieu."}
OMISSION, AFFIRMATION = {"kind": "omission"}, {"kind": "affirmation"}


def _fiche_run(w, passages, *, claims=(OMISSION,), claim_ids=None, verdicts=None, klass="securite"):
    """Exécution dont l'unique candidat vise des affirmations `claims` de body:2 et porte `passages`."""
    candidate = _candidate(w, klass, verdicts or ["refuted"] * len(passages))
    candidate["claim_ids"] = [f"a{n}" for n in range(1, len(claims) + 1)] if claim_ids is None else claim_ids
    for refutation, passage in zip(candidate["refutations"], passages):
        refutation["passage"] = passage
    run = _run(w, candidates=[candidate])
    segment = next(s for s in run["segments"] if s["id"] == "body:2")
    segment["claims"] = [{"id": f"a{n}", "text": "x", **claim} for n, claim in enumerate(claims, start=1)]
    return run


def _capture_passage(w):
    return {"path": CAPTURE_PATH, "cid": w.cid, "quote": QUOTE}


def test_omission_is_dismissed_by_the_fiche_passage_that_states_it(w):
    _record(w, _fiche_run(w, [FICHE_PASSAGE] * 3))
    status = _status(w)
    assert status["pass"] is True, status
    assert (status["runs"][0]["dismissed"], status["runs"][0]["dismissed_by_fiche_passage"]) == (1, 1)


def test_omission_may_be_refuted_by_captures_and_fiche_together(w):
    _record(w, _fiche_run(w, [_capture_passage(w), FICHE_PASSAGE, _capture_passage(w)],
                          claims=(OMISSION, OMISSION)))
    assert _status(w)["runs"][0]["dismissed_by_fiche_passage"] == 1


@pytest.mark.parametrize("claims, claim_ids", [
    ((AFFIRMATION,), None),
    ((OMISSION, AFFIRMATION), None),
    ((OMISSION,), []),
])
@pytest.mark.parametrize("klass", ["valeur", "securite", "sens"])
def test_fiche_never_proves_anything_but_a_pure_omission(w, claims, claim_ids, klass):
    _record(w, _fiche_run(w, [FICHE_PASSAGE] * 3, claims=claims, claim_ids=claim_ids, klass=klass))
    status = _status(w)
    assert status["status"] == "FAIL" and status["runs"][0]["confirmed_by_class"][klass] == 1
    # Le même candidat reste réfutable par une capture.
    run = _fiche_run(w, [_capture_passage(w)] * 3, claims=claims, claim_ids=claim_ids, klass=klass)
    assert sr.evaluate_run(run, sr.segments(w.fm, w.body), {(CAPTURE_PATH, w.cid): CAPTURE})["dismissed"] == 1


@pytest.mark.parametrize("passage", [
    {"segment_id": "body:4", "quote": "Remplacer par essieu."},  # présent, mais dans un autre segment
    {"segment_id": "body:3", "quote": "Remplacer par essieu complet."},  # absent mot pour mot
    {"segment_id": "body:99", "quote": "Remplacer par essieu."},  # segment inconnu
    {"segment_id": "fm:title", "quote": "Plaquette"},  # champ qui ne porte pas le contenu lu
    {"segment_id": "body:3", "quote": "   "},
    None,
])
def test_one_unfound_fiche_passage_confirms_the_omission(w, passage):
    _record(w, _fiche_run(w, [FICHE_PASSAGE, FICHE_PASSAGE, passage]))
    status = _status(w)
    assert status["status"] == "FAIL" and status["runs"][0]["dismissed_by_fiche_passage"] == 0


# Les pages ne reçoivent que `entity_data` : une omission de sécurité relevée là se juge là.
ENTITY_DATA = {"editorial": {"replacement": "Remplacer par essieu complet, selon la capture."}}
ENTITY_PASSAGE = {"segment_id": "fm:entity_data", "quote": "Remplacer par essieu complet"}


def _entity_data_run(w, passages, *, klass="securite", segment_id="fm:entity_data", kind="omission"):
    """Exécution dont l'unique candidat reproche une omission à `segment_id`, sur une fiche qui a un
    `entity_data` et un champ au nom voisin."""
    fm = {**w.fm, "entity_data": ENTITY_DATA, "entity_data_notes": "Remplacer par essieu complet",
          "diagnostic_relations": ["Remplacer par essieu complet"]}
    candidate = {**_candidate(w, klass, ["refuted"] * len(passages)), "segment_id": segment_id, "claim_ids": ["e1"]}
    for refutation, passage in zip(candidate["refutations"], passages):
        refutation["passage"] = passage
    run = _run(w, fm=fm, candidates=[candidate])
    segment = next(s for s in run["segments"] if s["id"] == segment_id)
    segment.pop("no_claims", None)
    segment["claims"] = [{"id": "e1", "text": "x", "kind": kind}]
    schema = json.loads((SCRIPTS_DIR.parent / sr.RUN_SCHEMA_RELPATH).read_text(encoding="utf-8"))
    sr.validate_run(run, schema)
    return sr.evaluate_run(run, sr.segments(fm, w.body), {(CAPTURE_PATH, w.cid): CAPTURE})


@pytest.mark.parametrize("passage", [
    FICHE_PASSAGE,  # le corps porte la précaution : la page ne l'affiche pas
    {"segment_id": "fm:diagnostic_relations", "quote": "Remplacer par essieu complet"},
    {"segment_id": "fm:entity_data_notes", "quote": "Remplacer par essieu complet"},
])
def test_entity_data_security_omission_is_never_dismissed_from_another_segment(w, passage):
    assert _entity_data_run(w, [passage] * 3)["confirmed_by_class"]["securite"] == 1
    # Un seul vote ancré hors de `entity_data` suffit à confirmer.
    evaluation = _entity_data_run(w, [ENTITY_PASSAGE, ENTITY_PASSAGE, passage])
    assert evaluation["verdict"] == "FAIL" and evaluation["dismissed_by_fiche_passage"] == 0


def test_entity_data_security_omission_is_dismissed_from_entity_data_or_a_capture(w):
    evaluation = _entity_data_run(w, [ENTITY_PASSAGE] * 3)
    assert (evaluation["verdict"], evaluation["dismissed_by_fiche_passage"]) == ("PASS", 1)
    assert _entity_data_run(w, [_capture_passage(w)] * 3)["dismissed"] == 1
    # `entity_data` ne prouve pas davantage une affirmation que le reste de la fiche.
    assert _entity_data_run(w, [ENTITY_PASSAGE] * 3, kind="affirmation")["confirmed_by_class"]["securite"] == 1


@pytest.mark.parametrize("klass, segment_id", [
    ("valeur", "fm:entity_data"), ("sens", "fm:entity_data"), ("formulation", "fm:entity_data"),
    ("securite", "body:2"), ("securite", "fm:diagnostic_relations"),
])
def test_other_omissions_are_still_judged_on_the_whole_fiche(w, klass, segment_id):
    for passage in (FICHE_PASSAGE, ENTITY_PASSAGE):
        assert _entity_data_run(w, [passage] * 3, klass=klass, segment_id=segment_id)["dismissed"] == 1


@pytest.mark.parametrize("verdict", ["upheld", "undecidable"])
def test_fiche_passage_never_settles_a_vote_that_does_not_refute(w, verdict):
    _record(w, _fiche_run(w, [FICHE_PASSAGE] * 3, verdicts=["refuted", "refuted", verdict]))
    run = _status(w)["runs"][0]
    assert run["verdict"] == "FAIL" and run["unsettled_confirmed"] == 1


def test_fiche_passage_still_needs_every_refuter(w):
    _record(w, _fiche_run(w, [FICHE_PASSAGE] * 2))
    assert _status(w)["status"] == "INCOMPLETE"


def test_passage_is_either_from_a_capture_or_from_the_fiche(w):
    run = _fiche_run(w, [{**_capture_passage(w), "segment_id": "body:3"}] * 3)
    with pytest.raises(sr.RunInvalid):
        sr.validate_run(run, sr.load_run_schema(w.root))


def test_passage_from_an_uncited_capture_never_dismisses(w):
    candidate = _candidate(w, "valeur", ["refuted"] * 3)
    candidate["refutations"][0]["passage"]["cid"] = "sha256:" + "0" * 64
    _record(w, _run(w, candidates=[candidate]))
    status = _status(w)
    assert status["status"] == "FAIL" and status["runs"][0]["confirmed_by_class"]["valeur"] == 1


def test_fewer_refuters_than_protocol_leaves_candidate_pending(w):
    _record(w, _run(w, candidates=[_candidate(w, "securite", ["refuted"] * 2)]))
    status = _status(w)
    assert status["status"] == "INCOMPLETE" and status["pass"] is False, status
    assert status["runs"][0]["pending"] == 1


def test_formulation_discrepancy_does_not_block(w):
    _record(w, _run(w, candidates=[_candidate(w, "formulation", ["upheld"] * 3)]))
    status = _status(w)
    assert status["pass"] is True, status
    assert status["runs"][0]["confirmed_by_class"]["formulation"] == 1


@pytest.mark.parametrize("kwargs, expected", [
    ({"passes": 1}, "INCOMPLETE"),
    ({"drop_segment": True}, "INCOMPLETE"),
    ({"error": "délai dépassé"}, "ERROR"),
])
def test_incomplete_or_errored_run_is_never_a_pass(w, kwargs, expected):
    _record(w, _run(w, **kwargs))
    status = _status(w)
    assert status["status"] == expected and status["pass"] is False, status


def test_blocking_discrepancy_fails_even_when_review_is_incomplete(w):
    _record(w, _run(w, passes=1, candidates=[_candidate(w, "valeur", ["upheld"])]))
    assert _status(w)["status"] == "FAIL"


def test_run_for_a_previous_text_is_stale(w):
    _record(w, _run(w))
    changed = w.body.replace("frotte sur", "serre")
    status = _status(w, body=changed)
    assert status["status"] == "STALE" and status["pass"] is False


def test_key_binds_published_text_captures_and_protocol(w, monkeypatch):
    key, inputs = sr.review_key(w.fm, w.body)
    assert inputs["captures"] == [{"path": CAPTURE_PATH, "cid": w.cid}]
    assert inputs["protocol_revision"] == sr.protocol_revision()
    assert sr.review_key(w.fm, w.body + "Ajout.\n")[0] != key
    assert sr.review_key({**w.fm, "title": "Autre"}, w.body)[0] != key
    monkeypatch.setitem(sr.PROTOCOL, "refuters_min", 4)
    assert sr.review_key(w.fm, w.body)[0] != key


def test_fail_is_never_replaced_by_a_pass_on_the_same_key(w):
    _record(w, _run(w, candidates=[_candidate(w, "securite", ["upheld"] * 3)]))
    _record(w, _run(w))
    status = _status(w)
    assert sorted(r["verdict"] for r in status["runs"]) == ["FAIL", "PASS"]
    assert status["status"] == "FAIL" and status["pass"] is False


def test_removed_fail_is_a_history_gap(w):
    failed = _record(w, _run(w, candidates=[_candidate(w, "securite", ["upheld"] * 3)]))
    failed.unlink()
    _record(w, _run(w))
    status = _status(w)
    assert status["status"] == "HISTORY_GAP" and status["pass"] is False, status
    assert any("retirée" in gap for gap in status["history_gaps"])


def test_uncommitted_or_modified_run_is_a_history_gap(w):
    path = _record(w, _run(w), commit=False)
    assert _status(w)["status"] == "HISTORY_GAP"
    _commit(w.root)
    assert _status(w)["status"] == "PASS"
    path.write_text(path.read_text(encoding="utf-8").replace("model-a", "model-c"), encoding="utf-8")
    assert _status(w)["status"] == "HISTORY_GAP"


def test_unreadable_run_blocks(w):
    key = sr.review_key(w.fm, w.body)[0]
    _record(w, _run(w))
    key_dir = w.root / sr.REVIEW_DIR / w.fm["slug"] / key
    (key_dir / ("f" * 64 + ".json")).write_text("{}\n", encoding="utf-8")
    _commit(w.root)
    status = _status(w)
    assert status["status"] == "UNREADABLE" and status["pass"] is False, status
    assert status["unreadable"][0]["error"].startswith("nom différent")


@pytest.mark.parametrize("mutate", [
    lambda run: run["candidates"][0].update(raised_by=["p9"]),
    lambda run: run["candidates"][0]["refutations"][0].update(model="model-z"),
    lambda run: run["candidates"][0].update(segment_id="body:99"),
    lambda run: run["candidates"][0].update(claim_ids=["a9"]),
    lambda run: run["passes"].append(dict(run["passes"][0])),
    lambda run: run.update(key="0" * 64),
    lambda run: run.update(verdict="PASS"),
])
def test_run_with_inconsistent_references_is_invalid(w, mutate):
    run = _run(w, candidates=[_candidate(w, "sens", ["refuted"] * 3)])
    mutate(run)
    with pytest.raises(sr.RunInvalid):
        sr.validate_run(run, sr.load_run_schema(w.root))


def test_record_refuses_a_run_for_another_text(w):
    run = _run(w)
    with pytest.raises(sr.RunInvalid):
        sr.record_run(w.root, w.fm["slug"], w.fm, w.body + "\nAjout.\n", run)


def test_shallow_or_absent_history_is_unavailable(w, tmp_path):
    _record(w, _run(w))
    shallow = tmp_path / "shallow"
    subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{w.root}", str(shallow)],
                   check=True, capture_output=True)
    with pytest.raises(sr.ReviewInputUnavailable):
        sr.review_status(shallow, w.fm["slug"], w.fm, w.body, w.raw)
    plain = tmp_path / "plain"
    shutil.copytree(w.root, plain, ignore=shutil.ignore_patterns(".git"))
    with pytest.raises(sr.ReviewInputUnavailable):
        sr.review_status(plain, w.fm["slug"], w.fm, w.body, w.raw)


def test_capture_bytes_must_match_their_cid(w):
    (w.raw / CAPTURE_PATH).write_text(CAPTURE + "ajout\n", encoding="utf-8")
    with pytest.raises(ValueError, match="capture_cid_mismatch"):
        _status(w)
    (w.raw / CAPTURE_PATH).unlink()
    with pytest.raises(sr.ReviewInputUnavailable):
        _status(w)


@pytest.mark.parametrize("ref, code", [
    ({"kind": "raw", "path": CAPTURE_PATH}, "capture_ref_unpinned"),
    ({"kind": "raw", "path": "../hors-raw.md", "cid": "sha256:" + "0" * 64}, "capture_ref_malformed"),
    ({"kind": "raw", "path": "/abs.md", "cid": "sha256:" + "0" * 64}, "capture_ref_malformed"),
    ({"kind": "raw", "path": CAPTURE_PATH, "cid": "0" * 64}, "capture_ref_malformed"),
])
def test_capture_reference_must_be_pinned_and_relative(w, ref, code):
    with pytest.raises(ValueError, match=code):
        sr.cited_captures({**w.fm, "source_refs": [ref]})


def test_fiche_without_raw_capture_never_passes(w):
    fm = {**w.fm, "source_refs": [{"kind": "external_url", "url": "https://example.invalid/a"}]}
    status = _status(w, fm=fm)
    assert status["status"] == "NO_CAPTURE" and status["pass"] is False


@pytest.mark.parametrize("slug", ["", "../x", "a/b", ".cache", None])
def test_slug_must_be_a_single_safe_path_segment(w, slug):
    with pytest.raises(ValueError, match="slug_malformed"):
        sr.review_status(w.root, slug, w.fm, w.body, w.raw)


# --- Enjeu d'une omission de sens ------------------------------------------------------------

STAKE = {"geste": False, "cas_vise": False, "risque": False, "attribution": False}


def _stake_run(w, stakes, *, klass="sens", claims=(OMISSION,), verdicts=None, passages=None):
    run = _fiche_run(w, passages or [_capture_passage(w)] * len(stakes), klass=klass, claims=claims,
                     verdicts=verdicts or ["upheld"] * len(stakes))
    for refutation, stake in zip(run["candidates"][0]["refutations"], stakes):
        if stake is not None:
            refutation["stake"] = stake
    return run


def test_sense_omission_without_stake_for_every_refuter_is_only_recorded(w):
    _record(w, _stake_run(w, [STAKE] * 3, verdicts=["upheld", "refuted", "upheld"]))
    run = _status(w)["runs"][0]
    assert run["verdict"] == "PASS" and run["confirmed_without_stake"] == 1
    assert (run["confirmed_by_class"]["sens"], run["confirmed_by_class"]["formulation"]) == (0, 1)


@pytest.mark.parametrize("doubt", [None, *({**STAKE, point: True} for point in STAKE)])
def test_one_doubt_on_the_stake_keeps_the_omission_blocking(w, doubt):
    _record(w, _stake_run(w, [STAKE, doubt, STAKE]))
    run = _status(w)["runs"][0]
    assert run["verdict"] == "FAIL" and run["confirmed_without_stake"] == 0


@pytest.mark.parametrize("passage, verdict", [
    (None, "undecidable"), ({"segment_id": "body:3", "quote": "absent"}, "refuted"), (FICHE_PASSAGE, "upheld")])
def test_stake_without_a_found_passage_is_a_doubt(w, passage, verdict):
    _record(w, _stake_run(w, [STAKE] * 3, verdicts=["upheld", "upheld", verdict],
                          passages=[_capture_passage(w), _capture_passage(w), passage]))
    assert _status(w)["status"] == "FAIL"


@pytest.mark.parametrize("klass, claims", [
    ("valeur", (OMISSION,)), ("securite", (OMISSION,)), ("sens", (AFFIRMATION,)), ("sens", (OMISSION, AFFIRMATION))])
def test_stake_never_lowers_anything_but_a_pure_sense_omission(w, klass, claims):
    _record(w, _stake_run(w, [STAKE] * 3, klass=klass, claims=claims))
    run = _status(w)["runs"][0]
    assert run["verdict"] == "FAIL" and run["confirmed_by_class"][klass] == 1


def test_stake_needs_every_refuter(w):
    _record(w, _stake_run(w, [STAKE] * 2))
    assert _status(w)["status"] == "INCOMPLETE"


# --- Relecture de suite ----------------------------------------------------------------------

FIXED = "Remplacer les plaquettes par essieu complet."


@pytest.fixture
def f(w):
    """Fiche dont la relecture complète, versionnée, a confirmé une omission de sécurité relevée dans
    `entity_data` ; `fix()` rend la fiche corrigée."""
    w.fm = {**w.fm, "entity_data": {"editorial": {
        "guidance": {"content_md": "Remplacer par essieu."}, "wear": {"content_md": "Contrôler l'épaisseur."}}}}
    w.fixed = json.loads(json.dumps(w.fm))
    w.fixed["entity_data"]["editorial"]["guidance"]["content_md"] = FIXED
    return w


def _base(w, *, klass="securite", kind="omission", segment_id="fm:entity_data", verdicts=("upheld",) * 3,
          passages=None, mutate=None, commit=True):
    """Dépose la relecture complète de la fiche courante, avec un candidat."""
    candidate = {**_candidate(w, klass, list(verdicts)), "segment_id": segment_id, "claim_ids": ["e1"]}
    for refutation, passage in zip(candidate["refutations"], passages or []):
        refutation["passage"] = passage
    run = _run(w, candidates=[candidate])
    segment = next(s for s in run["segments"] if s["id"] == segment_id)
    segment.pop("no_claims", None)
    segment["claims"] = [{"id": "e1", "text": "x", "kind": kind}]
    run["published_text"] = sr.published_text(w.fm, w.body)
    if mutate:
        mutate(run)
    return _record(w, run, commit=commit)


def _follow(w, fm, body, base_key, *, passage=None, replaced=None, verdicts=("refuted",) * 3, mutate=None,
            commit=True):
    """Dépose une relecture de suite conforme de `fm` + `body`, puis altérée par `mutate`."""
    context = sr.follow_up_context(w.root, w.fm["slug"], base_key, fm, body, w.raw)
    key, key_inputs = sr.review_key(fm, body)
    units = context["changed"] + context["removed_units"]
    run = {"schema_version": sr.SCHEMA_VERSION, "key": key, "key_inputs": key_inputs,
           "models": ["model-a", "model-b"], "candidates": [], "published_text": sr.published_text(fm, body),
           "segments": [{"id": u["id"], "sha256": u["sha256"], "no_claims": True} for u in units],
           "passes": [{"pass_id": f"p{i}", "model": "model-b", "covered_segments": [u["id"] for u in units]}
                      for i in range(2)],
           "follow_up": {"base_key": base_key},
           "rechecks": [{"run": ref[0], "candidate": ref[1], "refutations": [
               {"refuter_id": f"r{i}", "model": "model-a", "verdict": v,
                "passage": passage or {"segment_id": "fm:entity_data", "quote": FIXED},
                **({"replaced": replaced} if replaced else {})}
               for i, v in enumerate(verdicts)]} for ref in context["remarks"]]}
    if mutate:
        mutate(run)
    path = sr.record_run(w.root, w.fm["slug"], fm, body, run)
    if commit:
        _commit(w.root, "suite")
    return path


def _key(w, fm=None, body=None):
    return sr.review_key(fm or w.fm, body or w.body)[0]


def test_follow_up_passes_on_changed_units_and_lifted_remarks_only(f):
    _base(f)
    assert _status(f)["status"] == "FAIL"
    path = _follow(f, f.fixed, f.body, _key(f))
    status = _status(f, fm=f.fixed)
    assert status["pass"] is True, status
    assert status["runs"][0]["follow_up"] == {"base_key": _key(f), "lifted": 1, "remarks": 1}
    unit = "fm:entity_data/editorial/guidance/content_md"
    assert [s["id"] for s in json.loads(path.read_text(encoding="utf-8"))["segments"]] == [unit, f"base:{unit}"]
    # Le FAIL de la base demeure sur sa propre clé.
    assert _status(f)["status"] == "FAIL"


def _drop_unit(run):
    unit = run["segments"].pop(0)["id"]
    for p in run["passes"]:
        p["covered_segments"].remove(unit)


def _drop_removed(run):
    unit = run["segments"].pop()["id"]
    for p in run["passes"]:
        p["covered_segments"].remove(unit)


@pytest.mark.parametrize("mutate, reason", [
    (_drop_unit, "segments absents"),  # passage modifié non déclaré
    (_drop_removed, "segments absents"),  # passage retiré non déclaré
    (lambda run: run["rechecks"].clear(), "non vérifiées"),  # remarque oubliée
    (lambda run: run["segments"][0].update(sha256="0" * 64), "empreinte différente"),
    (lambda run: run["rechecks"][0].update(candidate="c9"), "non vérifiées"),
    (lambda run: run["rechecks"][0]["refutations"].pop(), "en attente"),
    (lambda run: run["passes"].pop(), "passes"),
    (lambda run: run["passes"][0]["covered_segments"].pop(), "non couverts"),
    (lambda run: run["follow_up"].update(base_key="0" * 64), "base de la relecture de suite"),
])
def test_follow_up_that_leaves_something_out_is_incomplete(f, mutate, reason):
    _base(f)
    _follow(f, f.fixed, f.body, _key(f), mutate=mutate)
    status = _status(f, fm=f.fixed)
    assert status["status"] == "INCOMPLETE" and reason in " ".join(status["runs"][0]["incomplete"]), status


@pytest.mark.parametrize("verdicts, passage", [
    (("refuted", "refuted", "upheld"), None),
    (("refuted", "undecidable", "refuted"), None),
    (("refuted",) * 3, {"segment_id": "fm:entity_data", "quote": "Contrôler l'épaisseur."}),  # déjà dans la base
    (("refuted",) * 3, {"segment_id": "fm:entity_data", "quote": "introuvable"}),
    (("refuted",) * 3, {"segment_id": "body:3", "quote": "Remplacer par essieu."}),  # sécurité : hors entity_data
    (("refuted",) * 3, "capture"),  # l'omission se lève par la fiche corrigée
])
def test_remark_is_lifted_only_unanimously_with_a_new_passage(f, verdicts, passage):
    _base(f)
    _follow(f, f.fixed, f.body, _key(f), verdicts=verdicts,
            passage=_capture_passage(f) if passage == "capture" else passage)
    status = _status(f, fm=f.fixed)
    assert status["status"] == "FAIL" and status["runs"][0]["confirmed_by_class"]["securite"] == 1


@pytest.mark.parametrize("replaced, status", [
    ("frotte sur le disque.", "PASS"),
    (None, "FAIL"),  # texte fautif non cité
    ("La plaquette frotte", "FAIL"),  # encore écrit
    ("frotte sur le tambour", "FAIL"),  # jamais écrit
    ("Attention au rodage.", "FAIL"),  # disparu aussi, mais d'un autre passage que celui de la remarque
])
def test_wrong_statement_is_lifted_only_when_its_faulty_text_is_gone(f, replaced, status):
    _base(f, klass="valeur", kind="affirmation", segment_id="body:2")
    fixed = f.body.replace("sur le disque.", "sur le disque de frein.").replace("au rodage.", "aux disques.")
    _follow(f, f.fm, fixed, _key(f), passage=_capture_passage(f), replaced=replaced)
    assert _status(f, body=fixed)["status"] == status


def test_wrong_statement_of_entity_data_stays_when_another_key_changes(f):
    _base(f, klass="valeur", kind="affirmation")
    other = json.loads(json.dumps(f.fm))
    other["entity_data"]["editorial"]["wear"]["content_md"] = "Contrôler l'épaisseur minimale."
    _follow(f, other, f.body, _key(f), passage=_capture_passage(f), replaced="Remplacer par essieu.")
    assert _status(f, fm=other)["status"] == "FAIL"


def test_heading_or_position_change_never_lifts_a_wrong_statement(f):
    _base(f, klass="valeur", kind="affirmation", segment_id="body:2")
    moved = f.body.replace("## Rôle technique", "## Rôle")
    _follow(f, f.fm, moved, _key(f), passage=_capture_passage(f), replaced="La plaquette frotte sur le disque.")
    assert _status(f, body=moved)["status"] == "FAIL"


def test_fiche_never_lifts_a_wrong_statement(f):
    _base(f, klass="valeur", kind="affirmation", segment_id="body:2")
    fixed = f.body.replace("frotte sur le disque", "frotte sur le disque de frein")
    _follow(f, f.fm, fixed, _key(f), passage={"segment_id": "body:2", "quote": "le disque de frein"},
            replaced="sur le disque.")
    assert _status(f, body=fixed)["status"] == "FAIL"


def test_new_gap_in_a_changed_unit_fails_the_follow_up(f):
    _base(f)

    def add(run):
        unit = run["segments"][0]
        del unit["no_claims"]
        unit["claims"] = [{"id": "n1", "text": "x", "kind": "omission"}]
        candidate = {**_candidate(f, "securite", ["refuted"] * 3), "segment_id": unit["id"], "claim_ids": ["n1"]}
        for refutation in candidate["refutations"]:  # l'unité appartient à entity_data : le corps ne prouve rien
            refutation["passage"] = FICHE_PASSAGE
        run["candidates"].append(candidate)

    _follow(f, f.fixed, f.body, _key(f), mutate=add)
    assert _status(f, fm=f.fixed)["status"] == "FAIL"


def _second_fix(f):
    second = json.loads(json.dumps(f.fixed))
    second["entity_data"]["editorial"]["wear"]["content_md"] = "Contrôler l'épaisseur minimale."
    return second


def test_chain_starts_from_a_versioned_complete_review(f):
    _base(f)
    _follow(f, f.fixed, f.body, _key(f))
    second = _second_fix(f)
    _follow(f, second, f.body, _key(f, f.fixed))
    assert _status(f, fm=second)["pass"] is True
    # La base retirée de l'arbre, plus rien ne tient, même deux relectures plus loin.
    shutil.rmtree(f.root / sr.REVIEW_DIR / f.fm["slug"] / _key(f))
    _commit(f.root, "retrait")
    status = _status(f, fm=second)
    assert status["status"] == "INCOMPLETE" and "historique" in status["runs"][0]["incomplete"][0]


def test_uncommitted_base_is_rejected(f):
    _base(f, commit=False)
    with pytest.raises(sr.BaseRejected, match="historique"):
        sr.follow_up_context(f.root, f.fm["slug"], _key(f), f.fixed, f.body, f.raw)


@pytest.mark.parametrize("mutate", [
    lambda run: run["passes"].pop(),
    lambda run: run.update(error="p1: échec"),
    lambda run: run.pop("published_text"),
])
def test_incomplete_review_is_never_a_base(f, mutate):
    _base(f, mutate=mutate)
    with pytest.raises(sr.BaseRejected):
        sr.follow_up_context(f.root, f.fm["slug"], _key(f), f.fixed, f.body, f.raw)


def test_unlifted_remark_follows_the_chain(f):
    _base(f)
    _follow(f, f.fixed, f.body, _key(f), verdicts=("refuted", "refuted", "upheld"))
    second = _second_fix(f)
    context = sr.follow_up_context(f.root, f.fm["slug"], _key(f, f.fixed), second, f.body, f.raw)
    assert [remark["class"] for remark in context["remarks"].values()] == ["securite"]


def test_side_review_cannot_be_left_behind_by_restarting_from_an_older_base(f):
    _base(f)
    _follow(f, f.fixed, f.body, _key(f), verdicts=("upheld",) * 3)
    with pytest.raises(sr.BaseRejected, match="hors de la chaîne"):
        sr.follow_up_context(f.root, f.fm["slug"], _key(f), _second_fix(f), f.body, f.raw)


def test_running_the_base_again_never_hides_a_side_review(f):
    _base(f)
    _follow(f, f.fixed, f.body, _key(f), verdicts=("upheld",) * 3)
    _base(f, verdicts=("upheld", "upheld", "refuted"))  # seconde exécution complète de la même clé
    with pytest.raises(sr.BaseRejected, match="hors de la chaîne"):
        sr.follow_up_context(f.root, f.fm["slug"], _key(f), _second_fix(f), f.body, f.raw)


def test_base_removed_then_restored_never_hides_a_side_review(f):
    path = _base(f)
    _follow(f, f.fixed, f.body, _key(f), verdicts=("upheld",) * 3)
    content = path.read_bytes()
    path.unlink()
    _commit(f.root, "retrait")
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(content)
    _commit(f.root, "retour")
    with pytest.raises(sr.BaseRejected, match="hors de la chaîne"):
        sr.follow_up_context(f.root, f.fm["slug"], _key(f), _second_fix(f), f.body, f.raw)


def _requoted(f):
    """Même phrase, mais le deux-points ajouté oblige YAML à la mettre entre guillemets et à doubler ses
    apostrophes."""
    fm = json.loads(json.dumps(f.fm))
    fm["entity_data"]["editorial"]["wear"]["content_md"] = "Contrôler l'épaisseur. À noter : voir la notice."
    assert "l''épaisseur" in sr.published_text(fm, f.body)
    return fm


def test_yaml_quoting_never_makes_a_passage_new_or_gone(f):
    _base(f)
    fm = _requoted(f)
    _follow(f, fm, f.body, _key(f), passage={"segment_id": "fm:entity_data", "quote": "Contrôler l''épaisseur."})
    assert _status(f, fm=fm)["status"] == "FAIL"


def test_yaml_quoting_never_lifts_a_wrong_statement(f):
    _base(f, klass="valeur", kind="affirmation")
    fm = _requoted(f)
    _follow(f, fm, f.body, _key(f), passage=_capture_passage(f), replaced="Contrôler l'épaisseur.")
    assert _status(f, fm=fm)["status"] == "FAIL"


@pytest.mark.parametrize("kind, passage, replaced", [
    ("omission", "entity", None), ("affirmation", "capture", "Contrôler l'épaisseur.\nAvant la pose.")])
def test_yaml_line_breaks_never_make_a_passage_new_or_gone(f, kind, passage, replaced):
    wear = f.fm["entity_data"]["editorial"]["wear"]
    wear["content_md"] = "Contrôler l'épaisseur.\nAvant la pose."
    _base(f, kind=kind)
    fm = json.loads(json.dumps(f.fm))
    # L'espace en fin de ligne impose à YAML la forme échappée : « \\n » au lieu d'un retour à la ligne.
    fm["entity_data"]["editorial"]["wear"]["content_md"] = "Contrôler l'épaisseur. \nAvant la pose."
    text = next(s["text"] for s in sr.segments(fm, f.body) if s["id"] == "fm:entity_data")
    quote = text[text.index("Contrôler"):text.index("la pose.") + len("la pose.")]
    assert "\\n" in quote
    _follow(f, fm, f.body, _key(f), replaced=replaced,
            passage={"segment_id": "fm:entity_data", "quote": quote} if passage == "entity" else _capture_passage(f))
    assert _status(f, fm=fm)["status"] == "FAIL"


@pytest.mark.parametrize("quote", ["Contrôler l'épaisseur minimale.", "'"])
def test_lifted_remark_that_returns_needs_a_passage_its_failure_did_not_have(f, quote):
    f.fm["entity_data"]["editorial"]["wear"]["content_md"] = "Contrôler l'épaisseur minimale."
    _base(f)
    fixed = json.loads(json.dumps(f.fm))
    fixed["entity_data"]["editorial"]["guidance"]["content_md"] += " " + FIXED
    _follow(f, fixed, f.body, _key(f))
    assert _status(f, fm=fixed)["pass"] is True
    # La correction est retirée : l'ancien passage n'avait pas empêché la remarque, il ne la lève pas.
    gone = json.loads(json.dumps(f.fm))
    gone["entity_data"]["editorial"]["guidance"]["content_md"] += " Autre texte."
    _follow(f, gone, f.body, _key(f, fixed), passage={"segment_id": "fm:entity_data", "quote": quote})
    assert _status(f, fm=gone)["status"] == "FAIL"


def test_yaml_form_never_hides_that_a_passage_is_still_written():
    def segment(value):
        return next(s for s in sr.segments({"entity_data": {"content_md": value}}, "") if s["id"] == "fm:entity_data")

    plain = segment("Serrer l'écrou \U0001f527 sans forcer.")
    escaped = segment("Serrer l'écrou \U0001f527 sans forcer. \nPuis\x07.")
    assert "\\n" in escaped["text"]
    for quote in (plain["text"].strip(), "content_md: 'Serrer l''écrou \U0001f527 sans forcer.",
                  'content_md: "Serrer l\'écrou \\U0001F527 sans forcer.'):
        assert sr._written(quote, sr._writings(escaped)), quote
    assert not sr._written("Serrer l'écrou à la main.", sr._writings(escaped))


def test_markdown_escape_never_lifts_a_wrong_statement(f):
    f.body = f.body.replace("sur le disque.", "sur le_disque.")
    _base(f, klass="valeur", kind="affirmation", segment_id="body:2")
    escaped = f.body.replace("le_disque", "le\\_disque")
    _follow(f, f.fm, escaped, _key(f), passage=_capture_passage(f), replaced="sur le_disque.")
    assert _status(f, body=escaped)["status"] == "FAIL"


def test_wrong_statement_on_a_removed_passage_needs_a_complete_review(f):
    _base(f)

    def add(run):
        unit = next(s for s in run["segments"] if s["id"] == "base:body:2")
        del unit["no_claims"]
        unit["claims"] = [{"id": "n1", "text": "x", "kind": "affirmation"}]
        run["candidates"].append({**_candidate(f, "sens", ["upheld"] * 3), "segment_id": unit["id"],
                                  "claim_ids": ["n1"]})

    shorter = f.body.replace("La plaquette frotte sur le disque.\n\n", "")
    _follow(f, f.fixed, shorter, _key(f), mutate=add)
    # body:2 est désormais un autre bloc : le retirer ne lève pas la remarque.
    again = shorter.replace("- Remplacer par essieu.\n", "")
    _follow(f, f.fixed, again, _key(f, f.fixed, shorter), passage=_capture_passage(f), replaced="Remplacer par essieu.")
    assert _status(f, fm=f.fixed, body=again)["status"] == "FAIL"


def test_every_run_of_the_base_key_counts(f):
    _base(f)
    clean = _run(f)
    clean["published_text"] = sr.published_text(f.fm, f.body)
    _record(f, clean)
    context = sr.follow_up_context(f.root, f.fm["slug"], _key(f), f.fixed, f.body, f.raw)
    assert len(context["remarks"]) == 1


@pytest.mark.parametrize("change", ["capture", "entity_type", "champ", "aucun", "protocole"])
def test_changed_capture_model_or_protocol_needs_a_complete_review(f, monkeypatch, change):
    _base(f)
    key, fm = _key(f), json.loads(json.dumps(f.fixed))
    if change == "capture":
        other = f.raw / "sources/autre.md"
        other.write_text(CAPTURE, encoding="utf-8")
        fm["source_refs"].append({"kind": "raw", "path": "sources/autre.md", "cid": f.cid})
    elif change == "entity_type":
        fm["entity_type"] = "support"
    elif change == "champ":
        fm["diagnostic_relations"] = []
    elif change == "aucun":
        fm = f.fm
    else:
        monkeypatch.setitem(sr.PROTOCOL, "segmenter", 2)
    with pytest.raises(sr.BaseRejected):
        sr.follow_up_context(f.root, f.fm["slug"], key, fm, f.body, f.raw)


@pytest.mark.parametrize("quote, lifted", [("Contrôler l'épaisseur minimale.", True), ("absent", False)])
def test_dismissal_falls_with_the_fiche_passage_it_relies_on(f, quote, lifted):
    guidance = {"segment_id": "fm:entity_data", "quote": "Remplacer par essieu."}
    _base(f, verdicts=("refuted",) * 3, passages=[guidance] * 3)
    assert _status(f)["pass"] is True
    kept = json.loads(json.dumps(f.fm))
    kept["entity_data"]["editorial"]["wear"]["content_md"] = "Contrôler l'épaisseur minimale."
    _follow(f, kept, f.body, _key(f))
    assert _status(f, fm=kept)["pass"] is True
    # Deux relectures plus loin, le passage disparaît : la remarque revient.
    gone = json.loads(json.dumps(kept))
    gone["entity_data"]["editorial"]["guidance"]["content_md"] = "Remplacer les plaquettes."
    context = sr.follow_up_context(f.root, f.fm["slug"], _key(f, kept), gone, f.body, f.raw)
    assert len(context["remarks"]) == 1 and not context["relied"]
    # Elle se lève par ce que la fiche écrit encore, même si ce n'est pas nouveau ; sinon elle bloque.
    _follow(f, gone, f.body, _key(f, kept), passage={
        "segment_id": "fm:entity_data", "quote": quote})
    assert _status(f, fm=gone)["pass"] is lifted


def test_units_follow_keys_and_blocks_not_positions():
    fm = {"slug": "s", "entity_data": {"a": {"x": "1", "y": ["2", "3"]}, "b/c": "4", "vide": {}}}
    assert [u["id"] for u in sr.review_units(fm, "")] == [
        "fm:entity_data/a/x", "fm:entity_data/a/y", "fm:entity_data/b~1c", "fm:entity_data/vide", "fm:slug"]
    body = "# T\n\nUn.\n\nDeux.\n\nTrois.\n"

    def changes(new):
        diff = sr.follow_up_changes(fm, body, fm, new)
        return [u["id"] for u in diff["changed"]], [u["id"] for u in diff["removed"]]

    assert changes(body.replace("Un.", "Zéro.\n\nUn.")) == (["body:2"], [])
    assert changes(body.replace("Deux.\n\n", "")) == ([], ["base:body:3"])
    # Un bloc déplacé, ou placé sous un autre titre, se relit.
    assert changes("# T\n\nDeux.\n\nUn.\n\nTrois.\n")[0]
    assert changes(body.replace("# T", "# U"))[0] == ["body:1", "body:2", "body:3", "body:4"]
    assert changes(body.replace("Trois.", "**Titre**\n\nTrois."))[0] == ["body:4", "body:5"]


@pytest.mark.parametrize("before, after", [
    ("Interdit :\n\n- Forcer.\n", "Conseillé :\n\n- Forcer.\n"),
    ("| Oui |\n|---|\n| Forcer |\n", "| Non |\n|---|\n| Forcer |\n"),
])
def test_block_is_read_again_when_its_introduction_changes(before, after):
    changed = sr.follow_up_changes({}, before, {}, after)["changed"]
    assert "Forcer" in changed[-1]["text"]


def test_published_text_round_trip_is_exact():
    fm = {"slug": "s", "entity_data": {"a": "x\n---\ny", "b": [1, None, True, "2026-12-23"]}}
    assert sr.parse_published_text(sr.published_text(fm, "corps\n---\nfin\n")) == (fm, "corps\n---\nfin\n")
    with pytest.raises(ValueError):
        sr.parse_published_text("b: 1\na: 2\n---\ncorps")


# --- Protocole, schéma, découpage -----------------------------------------------------------

def test_protocol_is_never_looser_than_adr_119():
    assert sr.PROTOCOL["detection_passes_min"] >= 2
    assert sr.PROTOCOL["refuters_min"] >= 3
    assert sr.PROTOCOL["refutation"] == "unanimous_with_capture_passage"
    # Décision de Marwane du 2026-12-23 : l'exception des omissions, et rien d'autre.
    assert sr.PROTOCOL["omission_refutation"] == "unanimous_with_capture_or_fiche_passage"
    assert sr.PROTOCOL["fiche_passage_segments"] == ["body:", "fm:diagnostic_relations", "fm:entity_data"]
    assert sr.PROTOCOL["own_segment_omissions"] == {"securite": ["fm:entity_data"]}
    assert {"valeur", "securite", "sens"} <= set(sr.PROTOCOL["blocking_classes"])
    # Décision de Marwane du 2026-12-23 : l'enjeu ne se juge que pour une omission de sens.
    assert sr.PROTOCOL["no_stake_omissions"] == {"sens": "formulation"}
    assert sr.PROTOCOL["stake_criteria"] == ["geste", "cas_vise", "risque", "attribution"]
    assert sr.PROTOCOL["follow_up"] == "changed_units_and_every_blocking_remark"
    assert set(sr.PROTOCOL["blocking_classes"]) <= set(sr.PROTOCOL["classes"])


def test_run_schema_matches_the_module():
    schema = json.loads((SCRIPTS_DIR.parent / sr.RUN_SCHEMA_RELPATH).read_text(encoding="utf-8"))
    assert schema["properties"]["schema_version"]["const"] == sr.SCHEMA_VERSION
    assert schema["$defs"]["candidate"]["properties"]["class"]["enum"] == sr.PROTOCOL["classes"]
    assert schema["$defs"]["stake"]["required"] == sr.PROTOCOL["stake_criteria"]


def _body_lines(segments):
    return [line for s in segments if s["id"].startswith("body:")
            for line in s["text"].split("\n") if line.strip()]


@pytest.mark.parametrize("body", [
    BODY,
    "Texte sans titre\nsur deux lignes\n\n\n* puce\n  suite\n\n1. un\n2. deux\n",
    "<div>\nhtml\n</div>\n\n---\n\n    code indenté\n\nfin",
    "",
])
def test_segmenter_is_a_deterministic_total_partition(body):
    first = sr.segments({"slug": "x"}, body)
    assert first == sr.segments({"slug": "x"}, body)
    assert _body_lines(first) == [line for line in body.split("\n") if line.strip()]
    assert len({s["id"] for s in first}) == len(first)


def test_segmenter_covers_every_published_frontmatter_field():
    fm = {"b": [1, 2], "a": {"x": "é"}}
    segments = sr.segments(fm, "")
    assert [s["id"] for s in segments] == ["fm:a", "fm:b"]
    assert "é" in segments[0]["text"]


def test_segmenter_covers_the_real_safety_fiche_when_present():
    dec = _load_decision()
    path = SCRIPTS_DIR.parent / "wiki" / "gamme" / "plaquette-de-frein.md"
    if not path.is_file():
        pytest.skip("fiche plaquette-de-frein absente de cet arbre")
    fm, body = dec._parse_markdown(path)
    segments = sr.segments(dec._published_frontmatter(fm), body)
    assert _body_lines(segments) == [line for line in body.split("\n") if line.strip()]


# --- Frontmatter publié : proposition et canon promu partagent la clé ------------------------

PROPOSAL_FM = {
    "entity_type": "gamme", "slug": "plaquette-test", "title": "Plaquette",
    "review_status": "in_review", "exportable": {"seo": False, "rag": False},
    "provenance": {"ingested_by": "test"},
    "diagnostic_relations": [{"symptom_slug": "bruit", "evidence": {"reviewed": False, "confidence": "low"}},
                             "entrée libre"],
}


@pytest.mark.parametrize("fm, revision", [
    (PROPOSAL_FM, None),
    ({k: v for k, v in PROPOSAL_FM.items() if k not in ("exportable", "provenance")}, None),
    ({**PROPOSAL_FM, "revision_of": {"sha256": "a" * 64}}, {"replaced": {"sha256": "a" * 64}}),
])
@pytest.mark.parametrize("relation_review_adr", [None, "ADR-TEST"])
def test_promoted_canon_keeps_the_proposal_review_key(monkeypatch, fm, revision, relation_review_adr):
    dec = _load_decision()
    monkeypatch.setattr(dec, "RELATION_REVIEW_ADR", relation_review_adr)
    promoted = dec._promoted_frontmatter(
        fm, {"gate_status": {"source": "pass"}, "confidence_score": 0.9, "shadow_score": {"tier": "A"}},
        target_rel="wiki/gamme/plaquette-test.md", sha="abc1234", now="2026-10-30T00:00:00+00:00",
        relation_verdicts={0: True}, decider_revision="d" * 64, revision=revision)
    assert promoted != fm
    assert dec._published_frontmatter(promoted) == dec._published_frontmatter(
        {k: v for k, v in fm.items() if k != "revision_of"} if revision else fm)
    assert sr.review_key(dec._published_frontmatter(promoted), "corps")[0] == \
        sr.review_key(dec._published_frontmatter(fm), "corps")[0]


def test_published_frontmatter_keeps_editorial_content():
    dec = _load_decision()
    published = dec._published_frontmatter(PROPOSAL_FM)
    assert published["exportable"] == {"rag": False}
    assert published["provenance"] == {"ingested_by": "test"}
    assert published["diagnostic_relations"] == [
        {"symptom_slug": "bruit", "evidence": {"confidence": "low"}}, "entrée libre"]
    assert "review_status" not in published and PROPOSAL_FM["review_status"] == "in_review"


def test_module_calls_no_model():
    source = (SCRIPTS_DIR / "semantic_review.py").read_text(encoding="utf-8")
    for forbidden in ("anthropic", "openai", "groq", "cohere", "mistralai", "generate_", "requests", "urllib"):
        assert forbidden not in source, forbidden


# --- Branchement dans le décideur (ADR-119 D3, précondition (d)) ----------------------------
# Conditions de la fiche seulement ; une fiche sécurité aux autres conditions toutes prouvées,
# éligible ou non selon sa seule relecture : test_promotion_decision.py.

def _write_fiche(w, fm, name):
    target = w.root / "proposals" / f"{name}.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True) + "---\n" + w.body, encoding="utf-8")
    _commit(w.root, "fiche")
    return target


def _evaluate(dec, w, fm, target):
    gates = [(n, lambda t: SimpleNamespace(status="pass", violations=[])) for n in dec.CANONICAL_GATE_NAMES]
    return dec.evaluate_tier(fm, w.body, target, w.root, threshold=0.8, gates=gates,
                             compute_score=lambda *a: 0.99, raw_root=w.raw)


def _record_published(dec, w, fm, run):
    sr.record_run(w.root, fm["slug"], dec._published_frontmatter(fm), w.body, run)
    _commit(w.root, "run")


@pytest.mark.parametrize("policy", [None, "ADR-TEST"])
@pytest.mark.parametrize("state, expected", [
    ("absent", False), ("pass", True), ("fail_then_pass", False), ("incomplete", False),
    ("error", False), ("stale", False),
])
def test_safety_condition_reads_the_versioned_review(monkeypatch, w, policy, state, expected):
    dec = _load_decision()
    monkeypatch.setattr(dec, "SAFETY_AUTO_APPROVAL_ADR", policy)
    fm = {**w.fm, "slug": "colonne-de-direction", "truth_level": "L1", "no_disputed_claims": True}
    assert dec._is_safety_proposal(fm) is True
    target = _write_fiche(w, fm, fm["slug"])
    published = dec._published_frontmatter(fm)
    if state in ("pass", "stale", "fail_then_pass"):
        if state == "fail_then_pass":
            _record_published(dec, w, fm, _run(w, fm=published,
                                               candidates=[_candidate(w, "securite", ["upheld"] * 3)]))
        _record_published(dec, w, fm, _run(w, fm=published))
    elif state == "incomplete":
        _record_published(dec, w, fm, _run(w, fm=published, passes=1))
    elif state == "error":
        _record_published(dec, w, fm, _run(w, fm=published, error="interrompu"))
    if state == "stale":
        fm = {**fm, "title": "Plaquette modifiée"}
    substance = _evaluate(dec, w, fm, target)
    check = next(c for c in substance["checks"] if c["code"] == "SAFETY_HUMAN_REVIEW")
    assert check["evidence"]["conditions"]["semantic_auto_review_pass"] is expected
    assert substance["semantic_review"]["blocking"] is True
    assert substance["semantic_review"]["status"] == {
        "absent": "ABSENT", "pass": "PASS", "fail_then_pass": "FAIL", "incomplete": "INCOMPLETE",
        "error": "ERROR", "stale": "STALE"}[state]
    decision = dec.decide_promotion({"substance": substance})
    assert decision["semantic_review"]["evaluated"] is True
    assert decision["semantic_review"]["pass"] is expected
    reason = next(r for r in decision["blocking_reasons"] if r["code"] == "SAFETY_HUMAN_REVIEW")
    assert ("semantic_auto_review_pass" in reason["evidence"]["blocking_conditions"]) is (not expected)


def test_unavailable_raw_is_reported_as_unavailable_condition(w):
    dec = _load_decision()
    fm = {**w.fm, "slug": "colonne-de-direction", "truth_level": "L1"}
    target = _write_fiche(w, fm, fm["slug"])
    shutil.rmtree(w.raw)
    substance = _evaluate(dec, w, fm, target)
    assert substance["semantic_review"]["status"] == "UNAVAILABLE"
    reason = next(r for r in dec.decide_promotion({"substance": substance})["blocking_reasons"]
                  if r["code"] == "SAFETY_HUMAN_REVIEW")
    assert "semantic_auto_review_pass" in reason["evidence"]["unavailable_conditions"]


def test_non_safety_fiche_is_traced_but_never_blocked_by_the_review(w):
    dec = _load_decision()
    fm = {**w.fm, "slug": "filtre-a-huile", "title": "Filtre à huile", "truth_level": "L1"}
    assert dec._is_safety_proposal(fm) is False
    substance = _evaluate(dec, w, fm, _write_fiche(w, fm, fm["slug"]))
    assert substance["semantic_review"]["blocking"] is False
    assert substance["semantic_review"]["status"] == "ABSENT"
    decision = dec.decide_promotion({"substance": substance})
    assert decision["semantic_review"]["evaluated"] is True and decision["semantic_review"]["pass"] is False
    assert all(r["code"] != "SAFETY_HUMAN_REVIEW" for r in decision["blocking_reasons"])


def test_decision_without_trace_is_never_a_pass():
    dec = _load_decision()
    assert dec.decide_promotion({"substance": {}})["semantic_review"] == {"evaluated": False, "pass": False}


def test_manifest_binds_runs_schema_and_captures(w):
    dec = _load_decision()
    target = _write_fiche(w, w.fm, w.fm["slug"])
    before = dec.capture_input_manifest(target, w.root, w.raw, None)["input_manifest"]
    roles = {e["role"]: e for e in before}
    assert roles["semantic_review_schema"]["sha256"] is not None
    assert roles["semantic_review_capture"]["path"] == CAPTURE_PATH
    assert "semantic_review_run" not in roles
    _record_published(dec, w, w.fm, _run(w))
    after = dec.capture_input_manifest(target, w.root, w.raw, None)["input_manifest"]
    assert [e["role"] for e in after].count("semantic_review_run") == 1
    assert after != before


def test_semantic_review_is_part_of_the_evaluation_engine():
    assert "semantic_review.py" in _load_decision()._EVALUATION_ENGINE_FILES


# --- CLI -----------------------------------------------------------------------------------

def test_cli_packet_record_verdict_round_trip(w, capsys):
    dec = _load_decision()
    fiche = _write_fiche(w, w.fm, w.fm["slug"])
    common = ["--wiki-root", str(w.root), "--raw-root", str(w.raw)]
    assert sr.main(common + ["verdict", str(fiche)]) == 1
    capsys.readouterr()
    assert sr.main(common + ["packet", str(fiche)]) == 0
    packet = json.loads(capsys.readouterr().out)
    assert packet["captures"][0]["text"] == CAPTURE
    fm, body = dec._parse_markdown(fiche)
    run_file = w.root.parent / "run.json"
    run_file.write_text(json.dumps(_run(w, fm=dec._published_frontmatter(fm), body=body)), encoding="utf-8")
    assert sr.main(common + ["record", str(fiche), str(run_file)]) == 0
    recorded = capsys.readouterr().out.strip()
    assert recorded.startswith("_audit/semantic-review/plaquette-test/")
    _commit(w.root, "run")
    assert sr.main(common + ["verdict", str(fiche)]) == 0


# --- Exécuteur (relecteur simulé) ----------------------------------------------------------

FAKE_REVIEWER = """
import json, os, pathlib, sys
prompt = sys.stdin.buffer.read().decode("utf-8")
model = sys.argv[1] if len(sys.argv) > 1 else None
kind = ("detection" if prompt.startswith("Relecture de sens — passe de détection")
        else "recheck" if prompt.startswith("Relecture de sens — vérification") else "refutation")
with open(os.environ["FAKE_REVIEWER_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps({"kind": kind, "model": model, "cwd": os.getcwd(),
                          "files": os.listdir("."), "prompt": prompt}) + "\\n")
scenario = json.loads(pathlib.Path(os.environ["FAKE_REVIEWER_SCENARIO"]).read_text(encoding="utf-8"))
if model in scenario["fail"].get(kind, []):
    sys.exit(3)
sys.stdout.buffer.write(scenario[kind].encode("utf-8"))
"""

SECURITY_GAP = {"class": "securite", "segment_id": "body:2", "claims": [0],
                "statement": "La fiche omet le remplacement par essieu complet."}


def _detection(w, candidates=()):
    entries = [{"id": s["id"], "no_claims": True} for s in sr.segments(w.fm, w.body)]
    for entry in entries:
        if entry["id"] == "body:2":
            del entry["no_claims"]
            entry["claims"] = [{"text": "La plaquette frotte sur le disque.", "kind": "affirmation"}]
    return json.dumps({"segments": entries, "candidates": list(candidates)}, ensure_ascii=False)


def _verdict(w, verdict, quote=QUOTE):
    return json.dumps({"verdict": verdict, "passage": {"path": CAPTURE_PATH, "cid": w.cid, "quote": quote}})


@pytest.fixture
def ex(w, tmp_path, monkeypatch):
    """Exécuteur branché sur un relecteur simulé : il journalise chaque appel (modèle, répertoire,
    invite) et répond selon un scénario."""
    reviewer, log, scenario = tmp_path / "fake_reviewer.py", tmp_path / "calls.jsonl", tmp_path / "scenario.json"
    reviewer.write_text(FAKE_REVIEWER, encoding="utf-8")
    monkeypatch.setenv("FAKE_REVIEWER_LOG", str(log))
    monkeypatch.setenv("FAKE_REVIEWER_SCENARIO", str(scenario))
    base = f"{shlex.quote(sys.executable)} {shlex.quote(str(reviewer))}"
    default_fiche = _write_fiche(w, w.fm, w.fm["slug"])

    def run(detection, refutation="{}", *, recheck="{}", fail=None, extra=(), command=None, fiche=None):
        scenario.write_text(json.dumps({"detection": detection, "refutation": refutation, "recheck": recheck,
                                        "fail": fail or {}}), encoding="utf-8")
        code = sre.main([str(fiche or default_fiche), "--command", command or f"{base} {{model}}",
                         "--model", "model-a", "--model", "model-b",
                         "--wiki-root", str(w.root), "--raw-root", str(w.raw), *extra])
        calls = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
        log.unlink(missing_ok=True)
        if code == 0:
            _commit(w.root, "run")
        return code, calls

    return SimpleNamespace(run=run, base=base)


def test_executor_isolates_each_pass_and_records_a_clean_review(w, ex, capsys):
    code, calls = ex.run(_detection(w))
    assert code == 0
    out = json.loads(capsys.readouterr().out)
    assert out["verdict"] == "PASS" and out["recorded"].startswith("_audit/semantic-review/plaquette-test/")
    assert _status(w)["status"] == "PASS"
    assert [c["kind"] for c in calls] == ["detection", "detection"]
    assert sorted(c["model"] for c in calls) == ["model-a", "model-b"]
    # Processus neufs, répertoires vides et distincts ; l'invite ne porte que segments et captures.
    assert all(c["files"] == [] for c in calls) and len({c["cwd"] for c in calls}) == 2
    payload = json.loads(calls[0]["prompt"][len(sre.DETECTION_PROMPT):])
    assert payload == {"segments": [{"id": s["id"], "text": s["text"]} for s in sr.segments(w.fm, w.body)],
                       "captures": [{"path": CAPTURE_PATH, "cid": w.cid, "text": CAPTURE}]}


@pytest.mark.parametrize("jobs", ["1", "4"])
def test_executor_records_an_upheld_gap_as_a_fail(w, ex, capsys, jobs):
    code, calls = ex.run(_detection(w, [SECURITY_GAP]), _verdict(w, "upheld"), extra=["--jobs", jobs])
    assert code == 0 and json.loads(capsys.readouterr().out)["verdict"] == "FAIL"
    status = _status(w)
    assert status["status"] == "FAIL" and status["pass"] is False
    run = status["runs"][0]
    assert run["confirmed_by_class"]["securite"] == 2 and run["unsettled_confirmed"] == 0
    refutations = [c for c in calls if c["kind"] == "refutation"]
    assert len(refutations) == 6 and sorted(c["model"] for c in refutations) == ["model-a"] * 4 + ["model-b"] * 2
    payload = json.loads(refutations[0]["prompt"][len(sre.REFUTATION_PROMPT):])
    assert set(payload) == {"candidate", "fiche", "captures"}
    assert payload["fiche"] == [{"id": s["id"], "text": s["text"]} for s in sr.segments(w.fm, w.body)]
    assert payload["candidate"]["fiche_passage_segments"] == []
    assert payload["candidate"]["segment"] == {"id": "body:2", "text": "La plaquette frotte sur le disque."}


def test_executor_dismisses_a_candidate_every_refuter_refutes_from_a_capture(w, ex, capsys):
    assert ex.run(_detection(w, [SECURITY_GAP]), _verdict(w, "refuted"))[0] == 0
    status = _status(w)
    assert status["status"] == "PASS" and status["runs"][0]["dismissed"] == 2


def test_executor_may_harden_the_protocol(w, ex, capsys):
    code, calls = ex.run(_detection(w, [SECURITY_GAP]), _verdict(w, "refuted"),
                         extra=["--passes", "3", "--refuters", "4"])
    assert code == 0
    status = _status(w)
    assert status["status"] == "PASS" and status["runs"][0]["dismissed"] == 3
    assert [c["kind"] for c in calls].count("refutation") == 12


def test_failed_pass_is_an_error_never_a_verdict(w, ex, capsys):
    assert ex.run(_detection(w), fail={"detection": ["model-b"]})[0] == 0
    status = _status(w)
    assert status["status"] == "ERROR" and status["pass"] is False
    assert "passe p1" in status["runs"][0]["error"]


@pytest.mark.parametrize("refutation, fail", [
    ("refuted", {"refutation": ["model-b"]}),
    ("pas du JSON", None),
    ("malformed_passage", None),
])
def test_failed_refuter_neither_confirms_nor_dismisses(w, ex, capsys, refutation, fail):
    answer = {"refuted": _verdict(w, "refuted"), "pas du JSON": "pas du JSON",
              "malformed_passage": json.dumps({"verdict": "upheld",
                                               "passage": {"path": CAPTURE_PATH, "cid": "sha256:zz", "quote": QUOTE}})}
    assert ex.run(_detection(w, [SECURITY_GAP]), answer[refutation], fail=fail)[0] == 0
    status = _status(w)
    run = status["runs"][0]
    assert status["status"] == "ERROR" and sum(run["confirmed_by_class"].values()) == 0
    assert run["pending"] == 2 and run["dismissed"] == 0


@pytest.mark.parametrize("answer", [
    "pas du JSON",
    json.dumps({"segments": [{"id": "body:99", "no_claims": True}], "candidates": []}),
    json.dumps({"segments": [{"id": "body:1", "no_claims": True, "claims": [{"text": "x", "kind": "affirmation"}]}],
                "candidates": []}),
    json.dumps({"segments": [{"id": "body:2", "claims": [{"text": "x", "kind": "avis"}]}], "candidates": []}),
    json.dumps({"segments": [{"id": "body:2", "no_claims": True}],
                "candidates": [{"class": "grave", "segment_id": "body:2", "statement": "x"}]}),
    json.dumps({"segments": [{"id": "body:2", "no_claims": True}],
                "candidates": [{"class": "sens", "segment_id": "body:2", "claims": ["0"], "statement": "x"}]}),
    json.dumps({"segments": [{"id": "body:2", "no_claims": True}],
                "candidates": [{"class": "sens", "segment_id": "body:3", "statement": "x"}]}),
])
def test_detection_out_of_contract_drops_the_pass(w, ex, capsys, answer):
    code, calls = ex.run(answer)
    assert code == 0 and [c["kind"] for c in calls] == ["detection", "detection"]
    status = _status(w)
    run = status["runs"][0]
    assert status["status"] == "ERROR" and "réponse" in run["error"]
    assert "passes: 0 < 2" in run["incomplete"]


def _omission_detection(w, candidate):
    """Passe où body:2 porte une affirmation (indice 0) et une omission (indice 1)."""
    answer = json.loads(_detection(w, [{"class": "securite", "segment_id": "body:2",
                                        "statement": "La fiche omet l'essieu.", **candidate}]))
    entry = next(e for e in answer["segments"] if e["id"] == "body:2")
    entry["claims"].append({"text": "Remplacer par essieu.", "kind": "omission"})
    return json.dumps(answer, ensure_ascii=False)


FICHE_VERDICT = json.dumps({"verdict": "refuted", "passage": FICHE_PASSAGE})


def test_executor_dismisses_an_omission_written_elsewhere_in_the_fiche(w, ex, capsys):
    code, calls = ex.run(_omission_detection(w, {"kind": "omission", "claims": [1]}), FICHE_VERDICT)
    assert code == 0 and _status(w)["runs"][0]["dismissed_by_fiche_passage"] == 2
    payloads = [json.loads(c["prompt"][len(sre.REFUTATION_PROMPT):]) for c in calls if c["kind"] == "refutation"]
    assert all(p["candidate"]["fiche_passage_segments"] == sr.PROTOCOL["fiche_passage_segments"] for p in payloads)


@pytest.mark.parametrize("klass, scope, passage, verdict", [
    ("securite", ["fm:entity_data"], FICHE_PASSAGE, "FAIL"),
    ("securite", ["fm:entity_data"], ENTITY_PASSAGE, "PASS"),
    ("sens", sr.PROTOCOL["fiche_passage_segments"], FICHE_PASSAGE, "PASS"),
])
def test_executor_judges_an_entity_data_security_omission_on_entity_data(
        w, ex, capsys, klass, scope, passage, verdict):
    w.fm = {**w.fm, "entity_data": ENTITY_DATA}
    answer = json.loads(_detection(w, [{"class": klass, "segment_id": "fm:entity_data", "kind": "omission",
                                        "claims": [0], "statement": "entity_data omet l'essieu."}]))
    entry = next(e for e in answer["segments"] if e["id"] == "fm:entity_data")
    entry.pop("no_claims")
    entry["claims"] = [{"text": "Remplacer par essieu.", "kind": "omission"}]
    code, calls = ex.run(json.dumps(answer), json.dumps({"verdict": "refuted", "passage": passage, "stake": STAKE}),
                         fiche=_write_fiche(w, w.fm, w.fm["slug"]))
    assert code == 0 and json.loads(capsys.readouterr().out)["verdict"] == verdict
    payloads = [json.loads(c["prompt"][len(sre.REFUTATION_PROMPT):]) for c in calls if c["kind"] == "refutation"]
    assert [p["candidate"]["fiche_passage_segments"] for p in payloads] == [scope] * 6


@pytest.mark.parametrize("candidate", [
    {"kind": "omission", "claims": [2]},  # numérotation à partir de 1
    {"kind": "omission", "claims": [1, 9]},  # un seul indice faux suffit à retirer tous les liens
    {"kind": "omission", "claims": [-1]},
    {"kind": "affirmation", "claims": [1]},  # indice valide, mais il désigne une omission
    {"claims": [1]},
])
def test_misnumbered_claims_keep_the_pass_and_the_candidate_without_any_link(w, ex, capsys, candidate):
    code, calls = ex.run(_omission_detection(w, candidate), FICHE_VERDICT)
    assert code == 0 and [c["kind"] for c in calls].count("refutation") == 6
    run = _status(w)["runs"][0]
    assert run["error"] is None and run["confirmed_by_class"]["securite"] == 2
    recorded = json.loads(next((w.root / sr.REVIEW_DIR).rglob("*.json")).read_text(encoding="utf-8"))
    assert [c["claim_ids"] for c in recorded["candidates"]] == [[], []]
    # Une capture peut toujours réfuter le candidat.
    ex.run(_omission_detection(w, candidate), _verdict(w, "refuted"))
    assert sorted(r["verdict"] for r in _status(w)["runs"]) == ["FAIL", "PASS"]


def test_fenced_json_answer_is_read(w, ex, capsys):
    assert ex.run("```json\n" + _detection(w) + "\n```")[0] == 0
    assert _status(w)["status"] == "PASS"


@pytest.mark.parametrize("extra, message", [
    (["--passes", "1"], "ADR"), (["--refuters", "2"], "ADR"), (["--jobs", "0"], "--jobs"),
])
def test_executor_never_loosens_the_protocol(w, ex, capsys, extra, message):
    code, calls = ex.run(_detection(w), extra=extra)
    assert code == 2 and calls == [] and message in capsys.readouterr().err
    assert not (w.root / sr.REVIEW_DIR).exists()


# Même relecteur, qui reçoit la partie commune par un fichier. Il journalise aussi son début et sa fin.
FAKE_FILE_REVIEWER = """
import json, os, pathlib, sys, time
start = time.monotonic()
model, context = sys.argv[1], pathlib.Path(sys.argv[2])
shared, own = context.read_bytes().decode("utf-8"), sys.stdin.buffer.read().decode("utf-8")
kind = "detection" if shared.startswith("Relecture de sens — passe de détection") else "refutation"
scenario = json.loads(pathlib.Path(os.environ["FAKE_REVIEWER_SCENARIO"]).read_text(encoding="utf-8"))
time.sleep(0.05)
with open(os.environ["FAKE_REVIEWER_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps({"kind": kind, "model": model, "files": os.listdir("."), "context": str(context),
                          "shared": shared, "own": own, "start": start, "end": time.monotonic()}) + "\\n")
print(json.dumps({"type": "result", "is_error": False, "result": scenario[kind], "total_cost_usd": 0.5,
                  "usage": {"input_tokens": 3, "cache_read_input_tokens": 70, "cache_creation_input_tokens": 7,
                            "output_tokens": 11}}))
"""


@pytest.fixture
def file_command(tmp_path):
    reviewer = tmp_path / "fake_file_reviewer.py"
    reviewer.write_text(FAKE_FILE_REVIEWER, encoding="utf-8")
    return f"{shlex.quote(sys.executable)} {shlex.quote(str(reviewer))} {{model}} {{context_file}}"


def test_refutation_prompt_puts_the_shared_part_first_on_stdin(w, ex, capsys):
    other = {**SECURITY_GAP, "class": "sens", "statement": "Autre écart."}
    _, calls = ex.run(_detection(w, [SECURITY_GAP, other]), _verdict(w, "refuted"), extra=["--jobs", "4"])
    prompts = [c["prompt"] for c in calls if c["kind"] == "refutation"]
    fiche = [{"id": s["id"], "text": s["text"]} for s in sr.segments(w.fm, w.body)]
    shared = sre.refutation_shared(fiche, [{"path": CAPTURE_PATH, "cid": w.cid, "text": CAPTURE}])
    assert len(prompts) == 12 and len(set(prompts)) == 2
    assert shared.startswith(sre.REFUTATION_PROMPT) and all(p.startswith(shared) for p in prompts)
    assert all(list(json.loads(p[len(sre.REFUTATION_PROMPT):])) == ["fiche", "captures", "candidate"]
               for p in prompts)


def test_context_file_carries_the_shared_part_and_stdin_the_rest(w, ex, capsys, file_command):
    code, by_file = ex.run(_detection(w, [SECURITY_GAP]), _verdict(w, "refuted"), command=file_command)
    assert code == 0 and _status(w)["status"] == "PASS"
    assert all(c["files"] == [] and not Path(c["context"]).exists() for c in by_file)
    refutations = [c for c in by_file if c["kind"] == "refutation"]
    assert len({(c["context"], c["shared"]) for c in refutations}) == 1
    assert all(CAPTURE_PATH not in c["own"] for c in refutations)
    # Les deux formes remettent les mêmes octets au relecteur, détection comprise.
    _, by_stdin = ex.run(_detection(w, [SECURITY_GAP]), _verdict(w, "refuted"))
    assert sorted(c["shared"] + c["own"] for c in by_file) == sorted(c["prompt"] for c in by_stdin)


def test_first_call_of_each_model_ends_before_its_other_calls(w, ex, capsys, file_command):
    _, calls = ex.run(_detection(w, [SECURITY_GAP] * 3), _verdict(w, "refuted"), command=file_command,
                      extra=["--jobs", "4", "--passes", "4"])
    for kind in ("detection", "refutation"):
        for model in ("model-a", "model-b"):
            own = sorted((c for c in calls if (c["kind"], c["model"]) == (kind, model)), key=lambda c: c["start"])
            assert len(own) > 1 and all(c["start"] >= own[0]["end"] for c in own[1:])
    events = [(c["start"], 1) for c in calls] + [(c["end"], -1) for c in calls]
    running = [sum(step for at, step in events if at <= moment) for moment, _ in events]
    assert 1 < max(running) <= 4


def test_usage_is_written_outside_the_recorded_run(w, ex, capsys, tmp_path, file_command):
    usage_file = tmp_path / "usage.jsonl"
    extra = ["--usage-file", str(usage_file)]
    assert ex.run(_detection(w, [SECURITY_GAP]), _verdict(w, "refuted"), command=file_command, extra=extra)[0] == 0
    recorded = json.loads(capsys.readouterr().out)["recorded"]
    entries = [json.loads(line) for line in usage_file.read_text(encoding="utf-8").splitlines()]
    assert sorted(e["call"] for e in entries) == sorted(
        ["p0", "p1", *(f"c{c}-r{r}" for c in (1, 2) for r in range(3))])
    assert all(e["usage"] == {"input_tokens": 3, "cache_read_tokens": 70, "cache_write_tokens": 7,
                              "output_tokens": 11, "cost_usd": 0.5} for e in entries)
    assert "usage" not in (w.root / recorded).read_text(encoding="utf-8")
    # Une commande qui ne déclare rien laisse un usage nul, jamais inventé.
    assert ex.run(_detection(w), extra=extra)[0] == 0
    assert [json.loads(line)["usage"] for line in usage_file.read_text(encoding="utf-8").splitlines()] == [None, None]


def test_usage_file_inside_the_wiki_is_refused(w, ex, capsys):
    code, calls = ex.run(_detection(w), extra=["--usage-file", str(w.root / "_audit" / "usage.jsonl")])
    assert code == 2 and calls == [] and "--usage-file" in capsys.readouterr().err


def test_cli_envelopes_are_read_and_their_errors_are_failures():
    codex = "\n".join(json.dumps(e) for e in [
        {"type": "item.completed", "item": {"type": "agent_message", "text": "brouillon"}},
        {"type": "item.completed", "item": {"type": "agent_message", "text": '{"verdict": "refuted"}'}},
        {"type": "turn.completed", "usage": {"input_tokens": 100, "cached_input_tokens": 90,
                                             "cache_write_input_tokens": 0, "output_tokens": 5}}])
    assert sre._unwrap(codex) == ('{"verdict": "refuted"}', {
        "input_tokens": 10, "cache_read_tokens": 90, "cache_write_tokens": 0, "output_tokens": 5, "cost_usd": None})
    assert sre._unwrap('{"verdict": "refuted"}') == ('{"verdict": "refuted"}', None)
    for broken in ({"type": "result", "is_error": True, "result": "limite"}, {"type": "turn.completed"}):
        with pytest.raises(sre.ReviewerFailed):
            sre._unwrap(json.dumps(broken))


def test_executor_requires_the_model_in_its_command(w, ex, capsys):
    code, calls = ex.run(_detection(w), command=ex.base)
    assert code == 2 and calls == [] and "{model}" in capsys.readouterr().err


def test_executor_refuses_a_fiche_without_capture(w, ex, capsys):
    fiche = _write_fiche(w, {**w.fm, "source_refs": [{"kind": "external_url", "url": "https://example.invalid/a"}]},
                         "sans-capture")
    code, calls = ex.run(_detection(w), fiche=fiche)
    assert code == 2 and calls == [] and "no_capture" in capsys.readouterr().err


def _follow_detection(unit_ids, candidates=()):
    return json.dumps({"segments": [{"id": uid, "no_claims": True} for uid in unit_ids],
                       "candidates": list(candidates)})


def test_executor_runs_a_follow_up_on_changed_units_and_remarks(f, ex, capsys):
    _base(f)
    fiche = _write_fiche(f, f.fixed, "corrigee")
    unit = "fm:entity_data/editorial/guidance/content_md"
    code, calls = ex.run(_follow_detection([unit, f"base:{unit}"]), fiche=fiche, extra=("--follow-up", _key(f)),
                         recheck=json.dumps({"verdict": "refuted", "passage": {
                             "segment_id": "fm:entity_data", "quote": FIXED}}))
    evaluation = json.loads(capsys.readouterr().out)
    assert code == 0 and evaluation["verdict"] == "PASS", evaluation
    assert [c["kind"] for c in calls] == ["detection"] * 2 + ["recheck"] * 3
    packet = json.loads(calls[0]["prompt"].split("Paquet :\n", 1)[1])
    assert [u["id"] for u in packet["changed"]] == [unit] and len(packet["fiche"]) > 1
    remark = json.loads(calls[-1]["prompt"].split("Paquet :\n", 1)[1])["remark"]
    assert remark["omission"] is True and remark["fiche_passage_segments"] == ["fm:entity_data"]
    assert _status(f, fm=f.fixed)["pass"] is True


def test_executor_refuses_a_follow_up_without_an_admissible_base(f, ex, capsys):
    code, calls = ex.run(_follow_detection([]), fiche=_write_fiche(f, f.fixed, "corrigee"),
                         extra=("--follow-up", _key(f)))
    assert code == 2 and not calls and "relecture complète nécessaire" in capsys.readouterr().err


@pytest.mark.parametrize("stake", [None, {"geste": False}, {**STAKE, "risque": "non"}])
def test_missing_or_malformed_stake_is_an_error_never_a_vote(w, ex, capsys, stake):
    detection = _omission_detection(w, {"class": "sens", "kind": "omission", "claims": [1]})
    answer = {**json.loads(_verdict(w, "upheld")), **({"stake": stake} if stake else {})}
    code, _ = ex.run(detection, json.dumps(answer))
    assert code == 0 and json.loads(capsys.readouterr().out)["verdict"] == "ERROR"


def test_executor_asks_the_stake_of_a_sense_omission_only(w, ex, capsys):
    answer = json.dumps({**json.loads(_verdict(w, "upheld")), "stake": STAKE})
    for klass, verdict in (("sens", "PASS"), ("securite", "FAIL")):
        code, calls = ex.run(_omission_detection(w, {"class": klass, "kind": "omission", "claims": [1]}), answer)
        assert code == 0 and json.loads(capsys.readouterr().out)["verdict"] == verdict
        assert f'"stake_required": {str(klass == "sens").lower()}' in calls[-1]["prompt"]
        shutil.rmtree(w.root / sr.REVIEW_DIR)
        _git(w.root, "checkout", "-q", "--orphan", f"x-{klass}")
        _commit(w.root, "neuf")
