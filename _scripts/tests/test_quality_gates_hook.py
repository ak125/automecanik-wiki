"""Le hook pre-commit `wiki-quality-gates` se suffit à lui-même.

Tant qu'aucune fiche ne remplit un champ R3 récent, quality-gates.py ne charge pas jsonschema et le
hook reste vert même s'il lui manque. La fiche d'essai passe ici par le hook réel, dans un
environnement neuf, avec un Python ambiant sans aucune dépendance.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
FICHE = ROOT / "_scripts/tests/fixtures/valid-r3-sections.md"


@pytest.fixture(scope="module")
def run_hook(tmp_path_factory):
    work = tmp_path_factory.mktemp("hook")
    repo, bare = work / "wiki", work / "python-nu"
    repo.mkdir()
    for name in ("_scripts", "_meta"):
        shutil.copytree(ROOT / name, repo / name, ignore=shutil.ignore_patterns("tests", "__pycache__"))
    # Seuls les hooks du dépôt : les autres demanderaient de cloner leurs dépôts.
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8"))
    config["repos"] = [r for r in config["repos"] if r["repo"] == "local"]
    (repo / ".pre-commit-config.yaml").write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
    (repo / "proposals").mkdir()
    subprocess.run([sys.executable, "-m", "venv", "--without-pip", str(bare)], check=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "PYTHON", "PRE_COMMIT"))}
    env.update(PATH=f"{bare / 'bin'}{os.pathsep}{env['PATH']}", PRE_COMMIT_HOME=str(work / "cache"))
    pre_commit = shutil.which("pre-commit")
    assert pre_commit, "pre-commit absent : pip install -r _scripts/tests/requirements-dev.txt"
    subprocess.run(["git", "init", "-q", str(repo)], check=True, env=env)
    subprocess.run(["git", "add", ".pre-commit-config.yaml"], check=True, env=env, cwd=repo)

    def run(content: str) -> subprocess.CompletedProcess:
        (repo / "proposals/filtre-test-sections-r3.md").write_text(content, encoding="utf-8")
        return subprocess.run(
            [pre_commit, "run", "wiki-quality-gates", "--verbose", "--color", "never",
             "--files", "proposals/filtre-test-sections-r3.md"],
            cwd=repo, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    return run


def test_hook_accepts_a_fiche_with_new_sections(run_hook) -> None:
    result = run_hook(FICHE.read_text(encoding="utf-8"))
    assert result.returncode == 0 and "1/1 PASS" in result.stdout, result.stdout


def test_hook_refuses_a_malformed_new_section(run_hook) -> None:
    content = FICHE.read_text(encoding="utf-8")
    result = run_hook(content.replace("        2. ", "        3. ", 1))
    assert result.returncode == 1, result.stdout
    assert "entity_data.editorial.removal_procedure.content_md, ligne 2" in result.stdout, result.stdout
