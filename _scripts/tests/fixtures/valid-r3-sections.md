---
schema_version: 2.0.0
id: gamme:filtre-test-sections-r3
entity_type: gamme
slug: filtre-test-sections-r3
title: Filtre test sections R3
aliases: []
lang: fr
created_at: '2026-04-29'
updated_at: '2026-04-29'
truth_level: L2
source_refs:
  - kind: manual
    note: fixture
    author: test
provenance:
  ingested_by: 'human:fixture'
  promoted_from: null
review_status: draft
reviewed_by: null
reviewed_at: null
review_notes: ''
no_disputed_claims: true
exportable:
  rag: false
  seo: false
  support: false
target_classes: [KB_Knowledge]
entity_data:
  pg_id: 994
  family: filtration
  editorial:
    removal_procedure:
      content_md: |-
        1. Ouvrir le boîtier du filtre et repérer le sens de montage de l'ancien.
        2. Sortir l'ancien filtre sans faire tomber de poussière dans le conduit.
      source_ids: ['oem:notice-fixture']
      truth_level: sourced
    pre_install_checks:
      content_md: |-
        - Comparer la forme et les dimensions du filtre reçu avec celles de l'ancien.
        - Regarder que le joint est présent et que le média n'est pas déformé.
      source_ids: ['oem:notice-fixture']
      truth_level: sourced
---

# Test fixture — sections de la page R3, PASS

Passée par le hook `wiki-quality-gates` dans son propre environnement (`test_quality_gates_hook.py`).
