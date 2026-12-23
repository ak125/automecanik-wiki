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
    "pre_install_checks": ("## Vérifier la pièce avant la pose", "pre_install_checks"),
    "professional_help": ("## Quand confier l'intervention à un professionnel", "professional_help"),
    "removal_procedure": ("## Dépose de la pièce", "removal_procedure"),
    "installation_procedure": ("## Pose de la pièce", "installation_procedure"),
    "common_mistakes": ("## Erreurs à éviter", "common_mistakes"),
    "post_install_checks": ("## Contrôles après la pose", "post_install_checks"),
    "faq": ("## FAQ", "faq"),
}

# A section split out of an older one keeps the older H2 as home: a fiche written before the
# split still carries its claims there (gen_coverage_map), until the fiche itself is rewritten.
FORMER_SECTION: dict[str, str] = {"common_mistakes": "replacement_guidance"}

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
