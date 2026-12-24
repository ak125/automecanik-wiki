# Source Policy

> Politique de sources autorisées, provenance obligatoire et règles d'écriture wiki.
> Référence canon : [ADR-031](../../governance-vault/ledger/decisions/adr/ADR-031-four-layer-content-architecture.md) §D14-D23.

______________________________________________________________________

## §1 — Sources autorisées (par ordre de priorité)

1. **Sources internes validées** (`automecanik-raw/sources/`)

   - CSV Google Search Console / Google Ads
   - Catalogues fournisseurs
   - Documents internes vérifiés
   - `source_kind: raw`, `source_level: primary`, `trust_level: verified`

1. **Corpus recyclé déjà ingéré** (`automecanik-raw/recycled/`)

   - Corpus statique de l'ancien export `automecanik-rag/knowledge/` (~4650 fiches), **déjà ingéré** dans `automecanik-raw/recycled/rag-knowledge/` — cité comme **source raw normale** via `kind: raw` sur son path `recycled/…`.
   - Anciennes notes Markdown
   - `source_kind: raw` (path `recycled/…`), `source_level: secondary`, `trust_level: to_verify`.
   - ⚠️ `kind: recycled` (+ `origin_repo`) = **legacy retiré du schema** (v1.1.0, wiki #66 ; déprécié en 1.0.1) : le `source_kind` n'existe plus, le repo externe est retiré ; le réintroduire comme source = anti-pattern RAG-as-source interdit (ADR-031/046). **Ce n'est PAS le RAG live du chatbot** (ADR-046, Weaviate, *consommateur* only) — c'est un corpus d'amorçage statique.
   - **Règle no-RAG (P5.0)** : un artefact recyclé / `rag_candidate` ne peut **jamais** être la **seule** source d'un claim **nouveau**, est **interdit** en `title`/`h1`/`meta`, et n'est promu qu'après **re-sourçage ≥1 source N1–N3 + revue humaine**.

1. **Web clips** (`automecanik-wiki/inbox/web-clips/` ou `automecanik-raw/sources/web-clips/`)

   - Captures Obsidian Web Clipper
   - Statut `inbox` jusqu'à qualification humaine

______________________________________________________________________

## §2 — Sources rejetées par défaut

- Wikipedia EN/US sans opt-in explicite (cf. memory `feedback_wikipedia_en_fr_site.md`)
- Sites US/UK sans validation préalable (le site AutoMecanik est FR)
- Forums sans modération
- Données scrapées sans attribution claire
- Tout fichier dans `automecanik-raw/quarantine/`

______________________________________________________________________

## §3 — Provenance obligatoire (frontmatter)

Toute fiche `wiki/` ou `proposals/` doit pointer vers au moins 1 source vérifiable :

```yaml
source_refs:
  - kind: raw
    path: "recycled/rag-knowledge/gammes/plaquette-de-frein.md"
    confidence: medium
  - kind: external_url
    url: "https://www.constructeur.fr/manuel-utilisateur"
    captured_at: "2026-04-29"
    confidence: high
provenance:
  ingested_by: "skill:wiki-proposal-writer@v0.1"
  promoted_from: "proposals/plaquette-de-frein.md"
  promoted_at: "2026-04-29T15:00:00Z"
  extracted: 12       # nombre de faits extraits directement
  inferred: 3         # nombre de faits inférés
  ambiguous: 1        # nombre de zones ambiguës marquées
```

Schema canon : `_meta/schema/frontmatter.schema.json` §`source_refs`, §`provenance`.

______________________________________________________________________

## §4 — Anti-pattern : source LLM seule

**Interdiction stricte** de seed du contenu uniquement depuis LLM (cf. memory `feedback_rag_vault_always_first.md`, incident breezy-eagle 2026-04-18, 350 entrées rollback).

Toute fiche doit pointer vers une source vérifiable raw / external_url (le corpus recyclé est cité en `kind: raw` sur son path `recycled/…`, cf. §1), **jamais LLM-only**.

Le skill `wiki-proposal-writer` est aligné sur le pattern *skills-first* : 0-LLM pour la structure (template fill, frontmatter, source_refs), Anthropic seul pour le texte rédactionnel à partir des sources.

______________________________________________________________________

## §5 — Zone temporaire `wiki/inbox/` (non canonique)

> **Règle clé** — `wiki/inbox/` est **autorisé** comme zone temporaire non canonique pour captures Web Clipper, voice-notes ou notes manuelles avant qualification.
>
> **Rien dans `inbox/` n'est exportable vers `exports/`.** Le contenu doit être promu vers `proposals/` puis `wiki/<entity_type>/` avant tout export.

Sous-dossiers prévus :

- `inbox/web-clips/` — captures Obsidian Web Clipper
- `inbox/voice-notes/` — transcriptions voice-to-text
- `inbox/manual/` — notes humaines en cours

Frontmatter type `inbox` :

```yaml
status: inbox
trust_level: unverified
exportable: { rag: false, seo: false, support: false }
```

Aucune capture `inbox/` n'entre directement dans `wiki/`.

______________________________________________________________________

## §6 — Statut par défaut `exportable: false`

> **Règle non-négociable** — toute fiche, **même validée** (`auto_reviewed` ou `reviewed`), garde par défaut :
>
> ```yaml
> exportable:
>   rag: false
>   seo: false
>   support: false
> ```
>
> **Le wiki peut être propre sans être consommé.** Le passage à `true` est une décision de Partie 3, gated par `_scripts/wiki-readiness-check.py` = READY (cf. plan rev 6 §9, critères C1-C6).

Aucun export Partie 1+2 :

- ❌ `exports/rag/` reste vide
- ❌ `exports/seo/` reste vide
- ❌ `exports/support/` reste vide

______________________________________________________________________

## §7 — Niveaux de confiance source (`source_level`)

| Niveau      | Définition                                 | Exemple                                                                  |
| ----------- | ------------------------------------------ | ------------------------------------------------------------------------ |
| `primary`   | Source originale, non transformée          | CSV GSC brut, catalogue fournisseur PDF                                  |
| `secondary` | Source dérivée d'une autre source vérifiée | Corpus recyclé ingéré (`automecanik-raw/recycled/`), blog advice recyclé |
| `tertiary`  | Source dérivée non vérifiable directement  | Forum, Wikipedia EN sans validation                                      |

`tertiary` → généralement `automecanik-raw/quarantine/` jusqu'à validation humaine.

______________________________________________________________________

## §8 — Niveaux de vérification (`trust_level`)

| Niveau      | Définition                                      |
| ----------- | ----------------------------------------------- |
| `verified`  | Validé humainement, source reconnue             |
| `to_verify` | Reçu, en attente de validation                  |
| `disputed`  | Validation a échoué, contradictions connues     |
| `rejected`  | Décision humaine de rejet (motif dans manifest) |

Default à l'ajout : `to_verify`.

______________________________________________________________________

## §9 — Confidence par source (`source_refs[].confidence` + `diagnostic_relations[].evidence.confidence`)

Pour le calcul de `confidence_score` (cf. `quality-gates.md` §4) :

| Confidence | Numeric | Cas typique                                     |
| ---------- | ------- | ----------------------------------------------- |
| `high`     | 1.0     | OEM, fournisseur certifié, source officielle    |
| `medium`   | 0.6     | Recyclé vérifié, blog métier, web clip qualifié |
| `low`      | 0.3     | Tertiary, à corroborer, en attente validation   |

### §9.1 — `source_type` → max confidence + rôle éditorial (canon ADR-033)

> **Vue générée (S1d)** — la table ci-dessous est le **miroir prose** de DEUX maps machine de la même SoT `_meta/source-catalog.yaml` : `source_type_max_confidence` ET `source_type_editorial_role`, lues directement à l'exécution par `_scripts/quality-gates.py` (cutover S1d : plus de dict hardcodé, lecture unique). **Éditer le YAML**, jamais cette table seule ; `_scripts/tests/test_source_type_confidence_parity.py` (confidence) et `test_source_type_editorial_role_parity.py` (rôle + parité de clés) gardent les loaders contre la dérive.

**Deux axes ORTHOGONAUX** — ne pas les confondre :

- **`max_confidence`** (`low`/`medium`/`high`) = plafond de fiabilité déclarative de la source. Le champ `evidence.confidence` ne peut atteindre `high` que si le `source_type` le permet. Une brochure pédagogique (Bosch FAD, Valeo formation) ≠ source `high`, peu importe la marque.
- **`editorial_role`** (`proof`/`corroboration`) = la source peut-elle **FONDER** un claim éditorial (`proof`) ou seulement le **corroborer/contextualiser** (`corroboration`) ? `tecdoc_official` est `high` **mais** `corroboration` : TecDoc corrobore, ne prouve pas — la vérité catalogue (prix/stock/SKU/réf/compatibilité exacte) vient de la **DB Massdoc**, jamais de TecDoc (`gate_catalog_leak` exclut d'ailleurs ces faits du contenu éditorial).

| `source_type`          | Max `confidence` | `editorial_role` | Exemples                                                     |
| ---------------------- | ---------------- | ---------------- | ------------------------------------------------------------ |
| `oem_manual`           | `high`           | `proof`          | Manuel utilisateur constructeur, doc atelier officielle      |
| `oem_workshop`         | `high`           | `proof`          | Manuel d'atelier OEM, fiches techniques constructeur         |
| `tecdoc_official`      | `high`           | `corroboration`  | Fiches TecDoc officielles (corroborent, ne prouvent pas)     |
| `normative_standard`   | `high`           | `proof`          | NF, ISO, ECE-R                                               |
| `parts_feed_certified` | `high`           | `corroboration`  | Catalogue fournisseur certifié (donnée catalogue, corrobore) |
| `brochure`             | `medium` (max)   | `corroboration`  | Bosch FAD, Valeo formation, ATE pédagogique                  |
| `formation`            | `medium` (max)   | `corroboration`  | Manuel de formation, support pédagogique                     |
| `marketing`            | `medium` (max)   | `corroboration`  | Brochure marketing fabricant                                 |
| `blog_pro`             | `medium` (max)   | `corroboration`  | Blog atelier reconnu, retours pro vérifiés                   |
| `forum`                | `low` (max)      | `corroboration`  | Forum technique, groupe d'utilisateurs                       |
| `wiki_externe`         | `low` (max)      | `corroboration`  | Wikipedia, wikis tiers                                       |
| `blog_consumer`        | `low` (max)      | `corroboration`  | Blog grand public, retours d'utilisateur                     |

**Admissibilité éditoriale (dérivée du rôle)** : l'ensemble des `source_type` **autoritaires** (qui peuvent porter une page au niveau `1_high`/`captured` dans la coverage-map) est **dérivé** = `{editorial_role == proof ET max_confidence == high}` (`gen_coverage_map._authoritative_types`), plus aucune blocklist hardcodée. `tecdoc_official` en est exclu **par son rôle** (`corroboration`), pas par une exception à la main. `high` reste un plafond d'autorité ÉDITEUR : un type `proof`+`high` ne prouve un claim que si la page est réellement prouvée (`is_page_proven` : `raw_ref` + `text_anchor` + relation coverage).

**Application** :

- `evidence.confidence: high` + `source_type: brochure` → `blocked_reasons: [confidence_overclaimed]`
- Pour atteindre `confidence: high` sur un claim cité par une brochure, **corroborer avec ≥ 1 source `oem_manual` ou `tecdoc_official`** (i.e. `source_policy: 2_medium_concordant` minimum, idéalement `1_high` via OEM). ⚠️ Corroboration = axe *confidence* ; la **preuve éditoriale** d'un claim exige une source `editorial_role: proof` page-prouvée (TecDoc ne suffit jamais seul).

### §9.2 — Catalogue canon des slugs sources

Tout slug cité dans `diagnostic_relations[].sources[]` (et autres champs `sources[]` typés slug) DOIT exister dans **`_meta/source-catalog.yaml`** (registre canonique).

Règle d'enforcement : `_scripts/quality-gates.py` lit `source-catalog.yaml` et bloque (`blocked_reasons: [source_slug_unknown]`) toute citation d'un slug absent.

Ajout d'une nouvelle source : PR éditoriale avec entrée minimale (`slug`, `title`, `type`, `archived_at`, `license`).

______________________________________________________________________

### §9.3 — Sélection des faits selon l'usage

Décision utilisateur du 12 septembre 2026 : l'éditorial général n'a pas à résoudre les références, codes moteur et dimensions qui ne participent pas à son contenu. Cette séparation prolonge le rôle éditorial des sources et la frontière catalogue déjà définis en §9.1.

| Usage                                     | Faits retenus                                                                               | Référence et validation                                                                                     |
| ----------------------------------------- | ------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Article général                           | Fonction, fonctionnement, variantes générales, entretien, critères de choix compréhensibles | WIKI ; preuve du passage réellement utilisé, exactitude et absence de contradiction sur ces affirmations    |
| Choix d'une pièce pour un véhicule précis | Référence OE, code moteur, dimensions, correspondances, compatibilité                       | Catalogue métier Massdoc et contrats applicatifs ; aucune correspondance déduite d'un texte général         |
| Procédure ou conseil technique précis     | Couple, pression, tolérance, ordre de montage, diagnostic opérationnel                      | Documentation technique applicable au cas ; contrôles de contexte, unités, provenance et sécurité existants |

Les identifiants techniques servent aux jointures et à la sélection dans l'application. Le texte éditorial peut expliquer que le choix dépend du véhicule et orienter vers le sélecteur sans recopier ces identifiants. Un diamètre ne devient pas une preuve de compatibilité ; une référence n'est pas un sujet éditorial à traiter par défaut.

**Extraction depuis un document mixte :** conserver le RAW intact ; retenir les passages utiles à l'usage demandé ; relier chaque affirmation conservée à son passage source via les mécanismes de provenance/coverage existants. Les données catalogue non nécessaires restent hors du texte. Une contradiction locale non utilisée n'interdit pas une affirmation indépendante étayée ailleurs. En revanche, si elle affecte l'affirmation ou la fiabilité de sa preuve, ne pas publier cette affirmation.

La validation demeure automatique par le décideur existant. Aucun nouveau profil ne désactive les gates : une donnée technique précise effectivement présente dans le contenu reste contrôlée. Ce cadrage ne remplace pas la qualification des preuves, ne change pas le seuil et ne confond pas score éditorial et vérité métier.

**Exemple filtre à huile :** expliquer son rôle et les différences générales entre filtre vissé et élément remplaçable n'exige pas de résoudre l'association K9K / HU 711/51 x. Cette association reste une donnée catalogue contestée à traiter séparément. Elle ne doit ni entrer dans l'article ni servir à prouver son contenu.

Voir le [spécimen éditorial](../_audit/editorial-scope-filtre-a-huile-20260912.md), document de cadrage qui ne constitue pas une fiche promue.

### §9.4 — Sections de la page conseil (R3)

Valable pour toutes les gammes. Les champs sont ceux de `entity_data.editorial` (`_meta/schema/entity-data/gamme.schema.json`) ; leurs titres et leur forme sont dans `_scripts/editorial_sections.py`.

| Champ                    | Ce qu'il contient                                                                     | Forme                                     |
| ------------------------ | ------------------------------------------------------------------------------------- | ----------------------------------------- |
| `before_replacement`     | Types de montage, puis ce qu'on réunit avant de commencer                             | phrases, puis liste `- `                  |
| `safety_warnings`        | Les dangers de l'intervention et la conduite à tenir                                  | phrases, sans liste                       |
| `pre_install_checks`     | Ce qu'on vérifie sur la pièce reçue ; bref, avec un lien vers la page de la gamme     | liste `- `                                |
| `professional_help`      | Ce qui doit faire renoncer à intervenir soi-même, et quoi demander à l'atelier ; bref | phrases, puis liste `- `                  |
| `removal_procedure`      | Accès, puis démontage de l'ancienne pièce, dans l'ordre                               | `1. `, `2. `, …                           |
| `installation_procedure` | Remontage de la pièce neuve, dans l'ordre, jusqu'à la remise en service               | `1. `, `2. `, …                           |
| `common_mistakes`        | Une erreur, sa conséquence, le bon geste                                              | liste `- **Erreur** : risque → bon geste` |
| `post_install_checks`    | Ce qu'on vérifie une fois la pièce remontée, et ce qui impose d'arrêter               | liste `- `                                |

- **Une étape ou une idée par ligne**, sans ligne vide dans une liste. Ni titre, ni tableau, ni sous-liste, ni HTML : la page ne les affiche pas. `truth_level` vaut `sourced`. `_scripts/quality-gates.py` refuse la fiche sinon (`schema_invalid`, avec le champ et la ligne), car un seul champ mal formé écarte la page entière.
- **Une précaution de sécurité s'écrit deux fois** : dans `safety_warnings` et dans l'étape concernée. C'est la seule répétition admise ; tout autre fait n'est écrit que dans un champ.
- **Sans démontage ni remontage, `safety_warnings` n'est pas affiché** (état du site au 23 décembre 2026) : la précaution s'écrit alors aussi dans une section affichée, par exemple `maintenance_interval` ou `failure_symptoms`.
- **Aucun chiffre sans source.** Couple, cote, pression, température, délai et kilométrage citent leur source et le véhicule ou la référence concernés ; sinon, renvoyer à la notice.
- **Une source seule** : le journal des principes du monorepo (P52) s'applique. Un fait général ou un chiffre reste hors du texte ; une précaution de sécurité reste, attribuée à sa source.
- **Champ sans objet : ne pas l'écrire.** Un consommable, un faisceau ou un pneu peut n'avoir ni démontage ni remontage. Un champ absent n'affiche rien et ne bloque rien ; ne pas le remplir pour le score.
- `replacement_guidance`, l'ancienne section commune, reste acceptée. Une fiche nouvelle emploie les champs ci-dessus.

**Étapes par montage.** Quand une pièce existe en plusieurs montages (« Filtre vissé », « Cartouche »), `removal_procedure`, `installation_procedure` et `post_install_checks` acceptent en plus :

| Champ          | Ce qu'il contient                                | Forme                                                   |
| -------------- | ------------------------------------------------ | ------------------------------------------------------- |
| `mountings`    | Une entrée par montage que les sources décrivent | `name`, `hint` (facultatif), `content_md`, `source_ids` |
| `warning_md`   | Une consigne de sécurité sourcée, pour tous      | phrases, sans liste                                     |
| `checklist_md` | « Avant la remise en service », pour tous        | liste `- **Point** : contrôle`                          |

- Le `content_md` d'un montage est une seule liste, numérotée pour le démontage et le remontage, à puces pour les contrôles. Chaque ligne s'écrit `**Geste court** : explication`.
- `name` est unique dans le bloc et s'écrit pareil dans tous les blocs. Un montage peut manquer dans un bloc ; ne jamais créer d'entrée vide ni recopier les étapes d'un autre montage.
- Les `source_ids` d'un montage figurent aussi dans ceux du bloc. Une consigne de `warning_md` ou de `checklist_md` a sa source dans ceux du bloc.
- Le `content_md` du bloc reste obligatoire : c'est exactement le texte que rend `render_mountings_content_md` (`_scripts/editorial_sections.py`), que l'export refabrique. Tout écart est refusé.

**FAQ en paires.** `faq` accepte en plus `qa`, une liste ordonnée de paires : `question` (une ligne finie par « ? »), `answer_md` (réponse courte, sans titre, tableau ni HTML) et `source_ids` (au moins une source). Le site n'affiche une FAQ que sous cette forme.

- Le `content_md` du bloc reste obligatoire : c'est exactement le texte que rend `render_qa_content_md` (`_scripts/editorial_sections.py`). Tout écart est refusé.
- Les `source_ids` du bloc sont l'ensemble des sources des questions, ni plus ni moins.
- `qa` est refusé dans une autre section que `faq`.

## Références

- ADR-031 — Raw / Wiki / RAG / SEO Separation (vault)
- Plan rev 6 — *verifier-dans-existant-si-starry-feigenbaum* §5
- Memory : `feedback_wikipedia_en_fr_site.md`, `feedback_rag_vault_always_first.md`, `skills-first-architecture.md`
