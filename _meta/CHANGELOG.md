# CHANGELOG `_meta/schema`

> Versionnage du schema canonique frontmatter + exports + entity-data.
> Bump majeur (X.0) = breaking change. Bump mineur (X.Y) = ajout rétrocompatible. Bump patch (X.Y.Z) = clarification.

## Titres affichés — 2026-12-24

Un seul vocabulaire pour le client, « démontage » et « remontage » (mandat NE). Ni champ, ni clé, ni export ne change, donc aucune version ne change.

- `_scripts/editorial_sections.py` : « Démontage de la pièce », « Remontage de la pièce », « Vérifier la pièce avant le remontage », « Contrôles après le remontage ». Une fiche qui porte encore l'ancien titre reste lue sous ce titre (`FORMER_TITLE`).

## \[1.7.0\] — 2026-12-24

FAQ en paires question et réponse (mandat MO-7). Ajout rétrocompatible : sans `qa`, une fiche donne exactement le même export.

- `entity-data/gamme.schema.json` v2.7.0 : `faq` accepte `qa`, liste ordonnée de `question`, `answer_md` et `source_ids`. Admis dans `faq` seulement.
- `exports-seo.schema.json` et `_scripts/build_exports_seo.py` : `qa` est recopié à côté de `content_md`. Une FAQ fautive arrête l'export.
- `_scripts/editorial_sections.py` et `quality-gates.py` : question finie par « ? » et posée une seule fois ; réponse sans titre, tableau ni HTML ; `source_ids` du bloc égal à l'ensemble des sources des questions ; `content_md` égal au texte fabriqué à partir des paires (`render_qa_content_md`). Les versions écrites dans les exports ne changent pas.

## \[1.6.0\] — 2026-12-24

Dates de la fiche dans l'export SEO (mandat MO-5). Ajout rétrocompatible : une fiche sans ces dates donne exactement le même export.

- `exports-seo.schema.json` et `_scripts/build_exports_seo.py` : `updated_at` (dernière modification) et `reviewed_at` (relecture faite), facultatifs, recopiés tels quels du frontmatter. Une date absente ou nulle reste absente ; aucune n'est déduite de l'autre, du commit ou du jour. Une date sans guillemets est refusée. Les versions écrites dans les exports ne changent pas.

## \[1.5.0\] — 2026-12-23

Étapes séparées par montage (mandat ML). Ajout rétrocompatible : sans ces champs, une fiche donne exactement le même export.

- `entity-data/gamme.schema.json` v2.6.0 : `removal_procedure`, `installation_procedure` et `post_install_checks` acceptent `mountings`, `warning_md` et `checklist_md`. `content_md`, `source_ids` et `truth_level` restent obligatoires.
- `exports-seo.schema.json` et `_scripts/build_exports_seo.py` : ces champs sont recopiés mot pour mot dans le bloc, et `content_md` est fabriqué à partir d'eux. Les versions écrites dans les exports ne changent pas.
- `_scripts/editorial_sections.py` : contrôle des montages et texte fabriqué. `_scripts/quality-gates.py` (`schema_invalid`) et l'export refusent une forme fautive avec le même message, qui nomme le montage.
- Règle de rédaction : `_meta/source-policy.md` §9.4, « Étapes par montage ».

## \[1.4.0\] — 2026-12-23

Sections de la page conseil R3 (mandat LU). Ajout rétrocompatible : tous les champs sont optionnels, aucune fiche existante ne change, aucun export existant ne change.

- `entity-data/gamme.schema.json` v2.5.0 : `editorial` accepte `before_replacement`, `safety_warnings`, `removal_procedure`, `installation_procedure`, `common_mistakes` et `post_install_checks`, avec texte et source obligatoires comme les autres sections. `replacement_guidance` reste accepté.
- `_scripts/build_exports_seo.py` : ces sections partent en rôle `R3_CONSEILS`. `_scripts/editorial_sections.py` : leurs titres et leur forme.
- `_scripts/quality-gates.py` : `schema_invalid` refuse aussi une de ces sections mal formée, en nommant le champ et la ligne. Les sections antérieures ne sont pas concernées.
- `_scripts/author_from_raw.py` : les aspects RAW `common_mistakes` et `selection_anti_mistakes` vont dans `common_mistakes`, et non plus dans `replacement_guidance`. `_scripts/gen_coverage_map.py` garde leurs faits sous l'ancien titre pour une fiche qui l'utilise encore.
- Règle de rédaction : `_meta/source-policy.md` §9.4.
- `pre_install_checks` et `professional_help` : mêmes règles, pour les blocs « choix avant montage » et « en atelier ».
- Hook `wiki-quality-gates` : installe `jsonschema`, nécessaire dès qu'une fiche remplit un de ces champs. `_scripts/tests/test_quality_gates_hook.py` y passe une fiche d'essai.

## \[1.3.0\] — 2026-10-16

ADR-116 (relations hors sécurité relues par une règle de preuve), mise en œuvre report-only. Ajout rétrocompatible : les deux champs sont optionnels, aucune fiche existante ne change, et le décideur n'en écrit aucun tant que `RELATION_REVIEW_ADR` est vide (ADR-116 D4).

- `diagnostic_relations[].evidence` : `reviewed_by` (`rule:ADR-116@<révision du décideur>`, 64 hex) et `reviewed_at` (horodatage UTC `…+00:00`), présents ensemble ou absents ensemble ; `reviewed_by` exige `reviewed: true`. Description de `reviewed` alignée sur ADR-033 D1 amendé.
- `claim_evidence` (`diagnostic.quick_checks[]`, `safety_rules[]`) : `reviewed_by` / `reviewed_at` refusés, la règle ne relit que des relations (ADR-116 D1).
- `_scripts/promotion_decision.py` : conditions d'ADR-116 D2 calculées par relation (`evaluate_tier` → `relation_review`), trace `would_review` dans la décision (`relation_review`), écriture D3 gardée par la constante `RELATION_REVIEW_ADR` (vide). La garde `REVIEW_AUTHORITY_CLAIMED` refuse aussi une proposition qui porte `reviewed_by` ou `reviewed_at` (`review_stamp_present`).
- `_scripts/quality-gates.py --cross-repo` vérifie les ancres des citations de toutes les fiches du canon ; `_scripts/check-activation-guard.py` traite le changement du `raw_ref` d'une source déjà `active` comme une activation (ADR-116 D4, précondition d).

## \[1.2.0\] — 2026-10-05

Amendements d'ADR-033 portés par ADR-112 (base diagnostic experte, D13 phase 0) et ADR-113 (couverture des relations). Ajout rétrocompatible : tous les champs sont optionnels, aucune fiche existante ne change.

- `diagnostic_relations[]` : `cause_slug` (la cause nommée, pas la pièce), `evidence.strength` (`souvent` | `parfois` | `rarement` | `non_precisee`, absent = `non_precisee` ; jamais un pourcentage), `vehicle_scope` (carburant seul, vocabulaire de `entity-data/vehicle.schema.json` ; séries moteur fermées tant que la table de correspondance d'ADR-113 n'existe pas), `citations[]` (source, `start`, `end`, `quote_sha256`).
- `diagnostic.quick_checks[]` (fiche gamme) : chaque contrôle rapide pointe un `cause_slug` déclaré dans les relations de la même fiche. L'ancien bloc `diagnostic.symptoms` reste refusé.
- `safety_rules[]` : chemin unique `wiki/diagnostic/regles-securite.md` (`id` `diagnostic:regles-securite`), `rule_slug` unique.
- `diagnostic_not_applicable` (fiche gamme) : constat relu « aucune relation », exclusif de `diagnostic_relations[]`.
- `_scripts/quality-gates.py` : nouveaux codes `citation_span_invalid`, `citation_source_not_in_sources`, `citation_source_not_raw_proven`, `diagnostic_not_applicable_with_relations`, `quick_check_cause_unlinked`, `safety_rules_path_invalid`, `safety_rule_slug_duplicate`. Les libellés existants des relations sont inchangés.
- Ancres RAW vérifiées à la promotion (`gate_citation_anchors`, appelé par la preuve de provenance de `promotion_decision.py`) : extrait recalculé sur l'archive épinglée par `raw_ref.expected_sha256`, unité points de code Unicode (convention de `document_authoring.py`). Les archives citées entrent dans le manifeste de décision : un changement après décision donne `STALE_DECISION`.
- Tests : `_scripts/tests/test_diagnostic_claims_contract.py`, 6 fiches de test (`_scripts/tests/fixtures/*claims*`, `invalid-citation-*`, `invalid-quick-check-*`, `invalid-not-applicable-*`, `invalid-safety-rule-*`), cas de promotion dans `_scripts/test_promotion_decision.py`.

## \[1.1.0\] — 2026-06-26

Retrait du `source_kind: recycled` (déprécié en 1.0.1, wiki #66). Le corpus recyclé `automecanik-raw/recycled/rag-knowledge/` est désormais cité comme source `raw` normale (`kind: raw`). **0 fiche concernée** (toutes repointées en #66 ; 0 `kind: recycled` résiduel). Aligné ADR-031/046 (le repo externe `automecanik-rag` n'est pas une source ; le RAG live = consommateur chatbot only). Surfaces : `frontmatter.schema.json` (branche `oneOf` retirée), `enums.yaml source_kinds`, `ingestion-contract.md`. Le `type` d'export `recycled` (`exports-seo.schema.json`) et le mapping défensif `build_exports_seo.py` restent (enum séparé, latent — `exports/seo/` vide).

## \[1.0.0\] — 2026-04-28 (Phase B.2)

Premier schema canonique livré. État de référence pour migration des 4650 fiches existantes (95.7% sans `source_refs`) en mode `schema_version: "0.legacy"` puis bump vers `1.0.0` après validation.

**Schemas JSON livrés** :

- `_meta/schema/frontmatter.schema.json` — schema racine, 5 blocs (core / traceability / quality / export-gates / entity_data)
  - `id` URN-style `<entity_type>:<slug>`
  - `truth_level` enum L1-L4 (PAS L0, aligné `rag_config.yml` weights)
  - `source_refs` typés (kind: raw | external_url | manual | recycled)
  - `lineage_id` UUIDv7 + `content_hash` SHA-256 body-only
  - `exportable.{rag,seo,support}` gates par audience
  - Conditional rules : truth_level L1-L3 ⇒ source_refs minItems=1 ; exportable=true ⇒ review_status=approved + reviewed_by + no_disputed_claims=true
- `_meta/schema/entity-data/gamme.schema.json` — pg_id, family, intents, vlevel, kw_top
- `_meta/schema/entity-data/vehicle.schema.json` — make, model, generation, type_id, motorizations, low_profile_canary
- `_meta/schema/entity-data/constructeur.schema.json` — name, country, founded, brand_aliases, models, tier
- `_meta/schema/entity-data/support.schema.json` — category, audience, faq_questions, legal_reviewed_by
- `_meta/schema/entity-data/diagnostic.schema.json` — system, symptoms, probable_causes, severity
- `_meta/schema/exports/rag.schema.json` — manifest contrat `wiki_ingester.py`
- `_meta/schema/exports/seo.schema.json` — JSON-LD Schema.org typés
- `_meta/schema/exports/support.schema.json` — chatbot client filtré

**Enums centralisés** : `_meta/enums.yaml`

- truth_levels, review_status, entity_types, target_classes (Weaviate)
- families (22 catégories métier), intents, vlevels, support_categories, diagnostic_systems
- source_kinds

**Templates Obsidian** : `_templates/new-{gamme,vehicle,constructeur,support,diagnostic,proposal}.md`

- Templater-compatible (`<% tp.file.title %>`, `<% tp.date.now() %>`)
- Frontmatter pré-rempli avec valeurs sûres (`review_status: draft`, `exportable.*: false`, `truth_level: L4`)
- Checklist de review intégrée

**Versions futures prévues** :

- v1.1 : extension `target_classes` si `namespace_guard.py` rag/ ajoute `KB_Constructeur` (PR rag/ pending)
- v1.0.1+ : clarifications / typos
- v2.0 : breaking change (ex: refactor `provenance` ou `lineage_id` format)

## \[0.0.1\] — 2026-04-28 (Phase 1+3)

- Squelette initial pushed (commit `e57218f9`)
- Structure layout v1 (4 layers raw → wiki → exports → consumers)
- `_meta/quality-gates.md`, `source-policy.md`, `ingestion-contract.md`, `entity-registry.json`, `agent-exit-contract.md`

## Politique de bump

- Avant publication d'une nouvelle version : entrée dans ce changelog avec date + détail
- Toute fiche existante doit indiquer son `schema_version` dans le frontmatter
- Migration majeure : script `_scripts/migrate-schema-vX-to-vY.mjs` obligatoire
- Version `0.legacy` réservée aux 4650 fiches importées de `automecanik-rag/knowledge/` (95.7% sans `source_refs`)
