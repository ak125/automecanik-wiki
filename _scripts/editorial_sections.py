"""Shared gamme authoring titles and explicit structural scoring aliases.

An alias counts a section's structure, never the truth or coverage of its facts.
Each heading belongs to at most one scoring criterion.
"""
import re

# Preserve the authoring order and exact emitted titles (ADR-086 section keys).
SECTION_SPEC: dict[str, tuple[str, str]] = {
    "function": ("## Rôle technique", "function"),
    "failure_symptoms": ("## Symptômes & diagnostic", "failure_symptoms"),
    "maintenance_interval": ("## Entretien & bonnes pratiques", "maintenance_interval"),
    "variants": ("## Compatibilité & versions", "variants"),
    "selection_criteria": ("## Critères de choix selon le véhicule", "selection_criteria"),
    "quality_tiers": ("## Marques & qualité", "quality_tiers"),
    "standards_norms": ("## Normes & conformité", "standards_norms"),
    "replacement_guidance": ("## Montage & erreurs fréquentes", "replacement_guidance"),
    "before_replacement": ("## Avant de remplacer la pièce", "before_replacement"),
    "safety_warnings": ("## Précautions de sécurité", "safety_warnings"),
    "pre_install_checks": ("## Vérifier la pièce avant le remontage", "pre_install_checks"),
    "professional_help": ("## Quand confier l'intervention à un professionnel", "professional_help"),
    "removal_procedure": ("## Démontage de la pièce", "removal_procedure"),
    "installation_procedure": ("## Remontage de la pièce", "installation_procedure"),
    "common_mistakes": ("## Erreurs à éviter", "common_mistakes"),
    "post_install_checks": ("## Contrôles après le remontage", "post_install_checks"),
    "faq": ("## FAQ", "faq"),
}

# A section split out of an older one keeps the older H2 as home: a fiche written before the
# split still carries its claims there (gen_coverage_map), until the fiche itself is rewritten.
FORMER_SECTION: dict[str, str] = {"common_mistakes": "replacement_guidance"}

# Titres employés avant le 24 décembre 2026 : une fiche qui les porte encore reste lue sous son titre.
FORMER_TITLE: dict[str, str] = {
    "pre_install_checks": "## Vérifier la pièce avant la pose",
    "removal_procedure": "## Dépose de la pièce",
    "installation_procedure": "## Pose de la pièce",
    "post_install_checks": "## Contrôles après la pose",
}


def written_title(section: str, headings: set[str]) -> str:
    """Titre sous lequel la fiche porte cette section : l'actuel, sinon son ancien titre, sinon celui
    de sa section d'origine. Aucun des trois dans la fiche : le titre actuel."""
    title = SECTION_SPEC[section][0]
    older = [FORMER_TITLE.get(section)]
    if section in FORMER_SECTION:
        older.append(SECTION_SPEC[FORMER_SECTION[section]][0])
    return next((t for t in (title, *older) if t in headings), title)

# Written form of the R3 page sections, as the site renders them (_meta/source-policy.md §9.4).
# Older sections are absent on purpose: their form is not constrained.
SECTION_FORMAT: dict[str, str] = {
    "before_replacement": "text_and_points",
    "safety_warnings": "text",
    "pre_install_checks": "points",
    "professional_help": "text_and_points",
    "removal_procedure": "steps",
    "installation_procedure": "steps",
    "common_mistakes": "points",
    "post_install_checks": "points",
}
_STEP = re.compile(r"(\d+)\. \S")
_LIST_LINE = re.compile(r"\s*(?:[-*+]|\d+[.)])\s")
_NOT_RENDERED = (
    (re.compile(r"\s*#"), "titre"),
    (re.compile(r"\s*\|"), "tableau"),
    (re.compile(r"\s+\S"), "ligne en retrait"),
    (re.compile(r".*</?[a-zA-Z][^>]*>"), "balise HTML"),
)


def format_issues(section: str, content: str) -> list[str]:
    """« ligne N : défaut » pour chaque ligne que la page R3 n'affiche pas comme écrite."""
    form = SECTION_FORMAT.get(section)
    if form is None:
        return []
    issues, step = [], 0
    for number, line in enumerate(content.rstrip("\n").split("\n"), 1):
        defect = next((name for pattern, name in _NOT_RENDERED if pattern.match(line)), None)
        if defect:
            pass
        elif not line.strip():
            defect = "ligne vide" if form in ("steps", "points") else None
        elif form == "steps":
            step += 1
            found = _STEP.match(line)
            if not found or int(found.group(1)) != step:
                defect = f"« {step}. » attendu en début de ligne"
        elif form == "points" and not re.match(r"- \S", line):
            defect = "« - » attendu en début de ligne"
        elif form == "text" and _LIST_LINE.match(line):
            defect = "liste interdite, écrire en phrases"
        elif form == "text_and_points" and _LIST_LINE.match(line) and not re.match(r"- \S", line):
            defect = "seules les listes « - » sont admises"
        if defect:
            issues.append(f"ligne {number} : {defect} ({line.strip()[:60]!r})")
    return issues



# Sections dont les étapes peuvent être séparées par montage (« Filtre vissé », « Cartouche »).
MOUNTING_SECTIONS = ("removal_procedure", "installation_procedure", "post_install_checks")
MOUNTING_FIELDS = ("mountings", "warning_md", "checklist_md")
_SHORT_TITLE = re.compile(r"(?:\d+\.|-) \*\*[^*]+\*\* : \S")


def _filled(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _titled_list_issues(section: str, content: str) -> list[str]:
    """Une seule liste, dans la forme de la section, chaque ligne « **Geste court** : explication »."""
    lines = content.rstrip("\n").split("\n")
    return format_issues(section, content) or [
        f"ligne {number} : « **Geste court** : explication » attendu ({line.strip()[:60]!r})"
        for number, line in enumerate(lines, 1) if not _SHORT_TITLE.match(line)]


def render_mountings_content_md(block: dict) -> str:
    """Texte complet d'un bloc à montages : consigne, étapes de chaque montage, puis liste finale.

    Seul rendu admis du `content_md` de ce bloc : les lecteurs sans montages gardent tout le texte."""
    parts = [block["warning_md"].strip()] if "warning_md" in block else []
    for mounting in block["mountings"]:
        title = f"**{mounting['name']}**" + (f" : {mounting['hint']}" if "hint" in mounting else "")
        parts += [title, mounting["content_md"].strip()]
    if "checklist_md" in block:
        parts += ["**Avant la remise en service**", block["checklist_md"].strip()]
    return "\n\n".join(parts)


# Une réponse est un texte court : ni titre, ni tableau, ni HTML, que le site afficherait mal sous une question.
_ANSWER_FORBIDDEN = re.compile(r"^\s*(?:#{1,6}\s|\|)|</?[A-Za-z][^>]*>", re.MULTILINE)
_QA_KEYS = {"question", "answer_md", "source_ids"}


def render_qa_content_md(qa: list[dict]) -> str:
    """Texte complet d'une FAQ en paires : chaque question en titre, puis sa réponse.

    Seul rendu admis du `content_md` de ce bloc : les lecteurs sans `qa` gardent tout le texte."""
    return "\n\n".join(f"## {pair['question'].strip()}\n\n{pair['answer_md'].strip()}" for pair in qa)


def _qa_block_issues(block: dict) -> list[str]:
    qa = block["qa"]
    if not isinstance(qa, list) or not qa:
        return ["qa : au moins une question attendue"]
    issues: list[str] = []
    asked: set[str] = set()
    used: list[str] = []
    for number, pair in enumerate(qa, 1):
        label = f"question {number}"
        if not isinstance(pair, dict):
            issues.append(f"{label} : question, answer_md et source_ids attendus")
            continue
        unknown = sorted(str(key) for key in set(pair) - _QA_KEYS)
        if unknown:
            issues.append(f"{label} : champ inconnu {', '.join(unknown)}")
        question, answer, sources = (pair.get(key) for key in ("question", "answer_md", "source_ids"))
        if not _filled(question) or "\n" in question.strip() or not question.strip().endswith("?"):
            issues.append(f"{label} : une ligne finie par « ? » attendue")
        else:
            key = " ".join(question.split()).casefold()
            if key in asked:
                issues.append(f"{label} : question déjà posée")
            asked.add(key)
        if not _filled(answer):
            issues.append(f"{label} : réponse vide")
        elif _ANSWER_FORBIDDEN.search(answer):
            issues.append(f"{label} : titre, tableau ou HTML dans la réponse")
        if not isinstance(sources, list) or not sources:
            issues.append(f"{label} : aucune source")
        else:
            used += [str(source) for source in sources]
    block_sources = block["source_ids"] if isinstance(block.get("source_ids"), list) else []
    if not issues and set(used) != set(block_sources):
        issues.append("source_ids du bloc différent de l'ensemble des sources des questions")
    if not issues and block.get("content_md") != render_qa_content_md(qa):
        issues.append("content_md différent du texte fabriqué à partir de qa (render_qa_content_md)")
    return issues


def qa_issues(editorial: dict) -> list[str]:
    """Défauts de la FAQ en paires (`faq.qa`), question fautive numérotée. Admis dans `faq` seulement."""
    issues: list[str] = []
    for section, block in editorial.items():
        if not isinstance(block, dict) or "qa" not in block:
            continue
        found = _qa_block_issues(block) if section == "faq" else ["qa interdit ici, admis seulement dans faq"]
        issues += [f"entity_data.editorial.{section} : {issue}" for issue in found]
    return issues


def _block_mounting_issues(section: str, block: dict) -> list[str]:
    if section not in MOUNTING_SECTIONS:
        found = ", ".join(f for f in MOUNTING_FIELDS if f in block)
        return [f"{found} interdit ici, admis seulement dans {', '.join(MOUNTING_SECTIONS)}"]
    issues = []
    for field, form in (("warning_md", "safety_warnings"), ("checklist_md", "post_install_checks")):
        if field not in block:
            continue
        if "mountings" not in block:
            issues.append(f"{field} présent sans mountings")
        if not _filled(block[field]):
            issues.append(f"{field} vide")
        else:
            check = format_issues if field == "warning_md" else _titled_list_issues
            issues += [f"{field}, {defect}" for defect in check(form, block[field])]
    if "mountings" not in block:
        return issues
    mountings = block["mountings"]
    if not isinstance(mountings, list) or not mountings:
        return [*issues, "mountings : au moins un montage attendu"]
    block_sources = block["source_ids"] if isinstance(block.get("source_ids"), list) else []
    seen: set[str] = set()
    for number, mounting in enumerate(mountings, 1):
        mounting = mounting if isinstance(mounting, dict) else {}
        name, label = mounting.get("name"), f"montage {number}"
        if _filled(name):
            label += f" (« {name} »)"
            key = name.strip().casefold()
            if key in seen:
                issues.append(f"{label} : nom déjà utilisé dans ce bloc")
            seen.add(key)
        else:
            issues.append(f"{label} : nom absent")
        if "hint" in mounting and not _filled(mounting["hint"]):
            issues.append(f"{label} : hint vide")
        if _filled(mounting.get("content_md")):
            issues += [f"{label} : {d}" for d in _titled_list_issues(section, mounting["content_md"])]
        else:
            issues.append(f"{label} : étapes absentes")
        sources = mounting.get("source_ids")
        if not isinstance(sources, list) or not sources:
            issues.append(f"{label} : aucune source")
        else:
            issues += [f"{label} : source {s} absente du bloc" for s in sources if s not in block_sources]
    if not issues and block.get("content_md") != render_mountings_content_md(block):
        issues.append("content_md différent du texte fabriqué à partir des montages (render_mountings_content_md)")
    return issues


def mounting_issues(editorial: dict) -> list[str]:
    """Défauts des champs de montage de `entity_data.editorial`, montage fautif nommé.

    Un montage peut manquer dans un bloc (étape sans source), mais un nom écrit autrement couperait
    le lien entre les blocs : l'un d'eux doit donc porter tous les noms employés dans les autres."""
    issues: list[str] = []
    names: dict[str, list[str]] = {}
    for section, block in editorial.items():
        if not isinstance(block, dict) or not any(f in block for f in MOUNTING_FIELDS):
            continue
        found = _block_mounting_issues(section, block)
        issues += [f"entity_data.editorial.{section} : {issue}" for issue in found]
        if not found:
            names[section] = [m["name"] for m in block["mountings"]]
    if names:
        reference = max(names, key=lambda section: len(names[section]))
        issues += [f"entity_data.editorial.{section} : montage « {name} » absent de {reference} "
                   f"({', '.join(names[reference])}) ; un montage s'écrit pareil dans tous les blocs"
                   for section, block_names in names.items() for name in block_names
                   if name not in names[reference]]
    return issues


def format_facts(section: str, sentences: list[str]) -> str:
    """Phrases sourcées → texte de la section, dans la forme contrôlée par `format_issues`."""
    form = SECTION_FORMAT.get(section)
    if form == "steps":
        return "\n".join(f"{i}. {s}" for i, s in enumerate(sentences, 1))
    if form in ("points", "text_and_points"):
        return "\n".join(f"- {s}" for s in sentences)
    return " ".join(sentences)


# The five legacy criteria and their weights remain unchanged. In particular,
# "function" is NOT also a definition, and optional roles create no extra points.
GAMME_SCORING_ALIASES = {
    "Fonctionnement": (SECTION_SPEC["function"][0][3:], "Fonction"),
    "Symptômes d'usure": (
        SECTION_SPEC["failure_symptoms"][0][3:],
        "Symptômes système auxquels cette pièce peut contribuer",
    ),
    "Choix selon véhicule": (SECTION_SPEC["selection_criteria"][0][3:],),
}
