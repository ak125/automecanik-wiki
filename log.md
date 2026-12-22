# Log

> Journal append-only de toutes les opérations sur ce repo. Pas de modifications rétroactives.

## \[2026-04-28\] init | Création repo `automecanik-wiki`

- Squelette initial créé : `inbox/`, `proposals/`, `wiki/`, `maps/`, `_meta/`, `exports/`
- Règles `CLAUDE.md` + principes raw → wiki posés
- Quality gates `_meta/quality-gates.md` initial
- `agent-exit-contract.md` hérité du monorepo
- Aucune fiche canonique encore — phase pilote à venir (Phase 4 ADR-031)

## 2026-04-28 — feat/phase-e-pilot-proposals (auto)

- **Branche** : `feat/phase-e-pilot-proposals`
- **Décision** : feat(phase-e): pilot proposals (4) + schema bug fix + validator _*.md skip
- **Sortie** : PR #3 | commits 9b61e5d

## 2026-04-28 — feat/phase-e-pilot-proposals (auto)

- **Branche** : `feat/phase-e-pilot-proposals`
- **Décision** : fix(phase-e): apply mdformat + skip _*.md in validator argv path (+2 other commits)
- **Sortie** : PR #3 | commits 1b42110 1d0092e 9b61e5d

## 2026-04-29 — feat/phase-f3-vehicles-batch (auto)

- **Branche** : `feat/phase-f3-vehicles-batch`
- **Décision** : feat(phase-f3): vehicles batch — 7 proposals + 1 skip + lada-granta cleanup
- **Sortie** : PR #6 | commits ab66984

## 2026-04-30 — feat/mvp-g2-g10-bootstrap (auto)

- **Branche** : `feat/mvp-g2-g10-bootstrap`
- **Décision** : fix(ci): exclude wiki/ + proposals/ from mdformat to preserve Obsidian syntax (+2 other commits)
- **Sortie** : PR #8 | commits 399c0eb 768abd9 baa5793

## 2026-05-01 — feat/p5-confidence-drift-gate (auto)

- **Branche** : `feat/p5-confidence-drift-gate`
- **Décision** : feat(p5): wire wiki-symptom-confidence pre-commit + mark field readOnly in schema
- **Sortie** : PR #12 | commits 61dfa38

## 2026-05-03 — fix/claude-md-adr-status-refresh (auto)

- **Branche** : `fix/claude-md-adr-status-refresh`
- **Décision** : docs(claude): refresh ADR refs (031 accepted, 022 conditional, 033 added)
- **Sortie** : PR aucune | commits 4ae9237

## 2026-06-12 — feat/proposals-enrich-tierA-wave1 (auto)

- **Branche** : `feat/proposals-enrich-tierA-wave1`
- **Décision** : feat(proposals): enrichissement sourcé filtre-a-air → TIER A + 2 proposals sœurs (ADR-083 wave 1)
- **Sortie** : PR #39 | commits da9c16d

## 2026-06-12 — feat/proposals-enrich-tierA-wave1 (auto)

- **Branche** : `feat/proposals-enrich-tierA-wave1`
- **Décision** : feat(proposals): boucle scraping wave 1 — 3/3 TIER A (filtre-a-carburant + filtre-d-habitacle rejoignent filtre-a-air) (+2 other commits)
- **Sortie** : PR #39 | commits 74ac0b3 f7db4d3 da9c16d

## 2026-06-13 — fix/promote-move-semantics (auto)

- **Branche** : `fix/promote-move-semantics`
- **Décision** : fix(wiki): promote.py move-semantics — supprime la proposal après écriture du canon
- **Sortie** : PR #41 | commits 2ca8d62

## 2026-06-17 — feat/gate-anti-inflation-phase0 (auto)

- **Branche** : `feat/gate-anti-inflation-phase0`
- **Décision** : feat(_scripts): anti-inflation advisory report (Phase 0, report-only)
- **Sortie** : PR #49 | commits e627438

## 2026-06-17 — feat/gate-anti-inflation-phase0 (auto)

- **Branche** : `feat/gate-anti-inflation-phase0`
- **Décision** : feat(_scripts): Phase 1 — conformance schéma autoritaire (report-only) (+2 other commits)
- **Sortie** : PR #49 | commits 4319aac 52679aa e627438

## 2026-06-17 — feat/gate-anti-inflation-phase0 (auto)

- **Branche** : `feat/gate-anti-inflation-phase0`
- **Décision** : fix(_scripts): anti-inflation report — robustesse report-only (no-crash fiche malformée) (+4 other commits)
- **Sortie** : PR #49 | commits 68b5247 c4a4eed 4319aac 52679aa e627438

## 2026-06-18 — feat/citation-readiness-phase1a (auto)

- **Branche** : `feat/citation-readiness-phase1a`
- **Décision** : feat(_scripts): citation-readiness-report — AI citation readiness (report-only, Phase 1a)
- **Sortie** : PR aucune | commits 0e00f33

## 2026-06-18 — feat/citation-readiness-phase1a (auto)

- **Branche** : `feat/citation-readiness-phase1a`
- **Décision** : refactor(_scripts): citation-readiness v2.0 — couche FORME citable, substance déléguée à shadow_score (no parallel (+2 other commits)
- **Sortie** : PR #51 | commits bcd7358 9545820 0e00f33

## 2026-06-18 — feat/citation-readiness-phase1a (auto)

- **Branche** : `feat/citation-readiness-phase1a`
- **Décision** : test(_scripts): citation-readiness — tests hermétiques au câblage shadow_score (+4 other commits)
- **Sortie** : PR #51 | commits a8b85c2 da22df2 bcd7358 9545820 0e00f33

## 2026-06-18 — feat/adr088-engineblock-schema (auto)

- **Branche** : `feat/adr088-engineblock-schema`
- **Décision** : feat(schema): ADR-088 — engineBlock factuel + related_gammes/commerce_intent (additif)
- **Sortie** : PR #50 | commits f9a65ed

## 2026-06-18 — feat/adr088-engineblock-schema (auto)

- **Branche** : `feat/adr088-engineblock-schema`
- **Décision** : feat(_scripts): ADR-088 Phase 3.2 — reality-manifest framework (generateur ops + reader 0-DB) (+2 other commits)
- **Sortie** : PR #50 | commits b11a156 684caba f9a65ed

## 2026-06-27 — fix/build-exports-seo-exportable-audience-gate (auto)

- **Branche** : `fix/build-exports-seo-exportable-audience-gate`
- **Décision** : fix(exports-seo): gate SEO export sur exportable.seo (mapping audience), pas truthy
- **Sortie** : PR #70 | commits 4b700c3

## 2026-10-21 — Réparation candidate de provenance éditoriale

- EGR, thermostat et support moteur : source publique capturée en RAW isolé, texte hors sujet et dimensions recyclées remplacés par des passages limités à la preuve.
- Six véhicules : associations de sources hors sujet retirées de la couverture ; les affirmations restent à qualifier.
- Aucun changement du décideur, des seuils, des exports ou des fiches canoniques. Aucun apply.
- Rapport : `_audit/candidates-repair-20261021/`.

## 2026-10-21 — Réparation candidate, lot 2

- Quinze affirmations sans preuve pertinente retirées de six fiches véhicules.
- Courroie : corps RAG remplacé par un passage technique HELLA archivé ; couverture créée.
- Disques : captures HELLA et Brembo liées aux passages d’entretien effectivement étayés.
- Seuils, décideur, statuts d’approbation, canon et exports inchangés.

### 2026-10-21 — second lot candidat, sans promotion

15 affirmations mal attribuees retirees des six vehicules ; courroie reecrite et couverture valide ; disque enrichi Hella/Brembo (3 editeurs) ; Scenic sans blocs moteur non prouves ; Dacia historique rapproche de la source officielle. 13 schemas valides ; 13 refus conserves ; aucune regle de promotion modifiee. Details : _audit/candidates-repair-20261021/lot2-native-dry-run.json.

## 2026-12-20 — Mandat HE, complément HE-19 : filtre à huile recalé sur les neuf sources actives, sans promotion

- `proposals/filtre-a-huile.md` : reprise de la révision de la PR #145 (tête 9995c66), partie filtre à huile seule, sur une branche neuve tirée de main. Les neuf pages RAW activées au catalogue (PR #147 et #149) entrent dans `source_refs` (`confidence: high`, `cid` recalculé sur main de RAW b792e22) ; les trois `external_url` qui doublaient les captures Filtron clapets, MAHLE conception et notice Renault Clio 5 sont retirées. Citations ajoutées là où un passage appuie la phrase ; aucune valeur chiffrée reprise ; précautions à un seul groupe d'éditeurs gardées « à confirmer » (département 11).
- `confidence_score` recalculé par `compute-confidence-score.py --fix` (0.87 → 0.92, égal au canon ; plus de `REVISION_REGRESSION`).
- Complément disque de frein de #145 non repris ici. Aucun seuil, garde, export, catalogue ni canon modifié.

## 2026-12-22 — Mandat KV, lot Freinage : disque de frein complété sur six pages ATE et Brembo, sans promotion

- `proposals/disque-de-frein.md` : reprise de la partie disque de la PR #145 (non fusionnée), sans ses appuis sur des domaines non admis, puis complément sur six pages capturées dans RAW le 2026-12-22 (ATE : montage, durée de vie, disque voilé ; Brembo : notice de remplacement, surchauffe, disques ventilés). Symptômes (surchauffe, disque voilé), critères de choix, montage, FAQ (8 questions) et entretien enrichis ; aucune valeur chiffrée reprise ; précautions portées par un seul équipementier gardées « à confirmer » (département 11).
- `_meta/source-catalog.yaml` : six entrées `to_capture` (captures sur la branche RAW `claude/kv-freinage-captures-20261222`) ; aucune activation.
- `proposals/_coverage/disque-de-frein.coverage.yaml` : une entrée retirée avec son texte (tolérance de voile, chiffre à une source), cinq ancres réalignées, 73 entrées ajoutées.
- `confidence_score` recalculé par `compute-confidence-score.py --fix`. Aucun seuil, garde, export ni canon modifié ; rien n'est écrit dans `wiki/`.
