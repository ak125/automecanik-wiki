---
schema_version: 1.0.0
id: diagnostic:signs
entity_type: diagnostic
slug: signs
title: Diagnostic — 10 signes avant-coureurs
aliases:
  - signs
  - signes panne
lang: fr
created_at: '2026-04-29'
updated_at: '2026-12-17'
truth_level: L4
source_refs:
  - kind: raw
    path: sources/diagnostic/signs.md
    captured_at: '2026-04-29'
provenance:
  ingested_by: skill:adr-032-rg-1@claude
revision_of:
  path: wiki/diagnostic/signs.md
  sha256: 40be85576307102821ef2529dab9b5d13c04339dd63da8a3c78dfd9e34b06c53
review_status: in_review
review_notes: "Révision proposée le 2026-12-17, sans promotion : une seule phrase change, le détail du signe « Voyant moteur allumé (check engine) ». Le texte en vigueur invite à entrer un code OBD dans l'outil, qui ne lit pas les codes défaut ; le délai « dans les 48h », sans source, est retiré de cette phrase. Tous les autres signes sont repris à l'identique, y compris les chiffres et délais soumis à une revue de sens séparée. Validation : département 11."
no_disputed_claims: true
exportable:
  rag: false
  seo: false
  support: false
target_classes: []
entity_data:
  signs:
    - title: Bruit inhabituel au freinage
      cluster: freinage
      cluster_label: Freinage
      detail: Sifflement aigu = plaquettes usées. Grincement métallique = disques atteints ou étrier. Organe de sécurité — à traiter en priorité.
    - title: Voyant moteur allumé (check engine)
      cluster: electricite
      cluster_label: Électricité
      detail: "Un code défaut est enregistré dans le calculateur. Faites-le lire avec un scanner OBD ou par un professionnel : notre outil ne lit pas les codes défaut."
    - title: Vibration au volant
      cluster: suspension
      cluster_label: Suspension
      detail: À vitesse constante = pneumatiques ou géométrie. Au freinage = disques voilés. Basse vitesse = rotule ou biellette de suspension.
    - title: Démarrage difficile ou raté
      cluster: electricite
      cluster_label: Électricité
      detail: Lent = batterie faible. Clic unique = relais de démarrage. Silence total = démarreur ou sécurité moteur. Vérifiez aussi les bougies.
    - title: Surconsommation soudaine
      cluster: moteur
      cluster_label: Moteur
      detail: Augmentation > 15% sans changement de conduite. Causes — injecteurs, bougie défaillante, thermostat bloqué ouvert, fuite circuit d'air.
    - title: Fumée à l'échappement
      cluster: moteur
      cluster_label: Moteur
      detail: Blanche dense = liquide de refroidissement (joint de culasse). Noire = mélange trop riche. Bleue = huile brûlée (segments, joints spi).
    - title: Perte de puissance
      cluster: moteur
      cluster_label: Moteur
      detail: FAP obstrué (diesel, trajets courts), turbo défaillant, injecteurs encrassés ou problème de gestion moteur. Scanner OBD recommandé.
    - title: Odeur de brûlé
      cluster: embrayage
      cluster_label: Embrayage
      detail: Caoutchouc = courroie en contact. Plastique = fusible ou faisceau. Œuf pourri = catalyseur. Âcre = embrayage en patinage.
    - title: Pédale de frein molle ou spongieuse
      cluster: freinage
      cluster_label: Freinage
      detail: Air dans le circuit ou fuite de liquide de frein. Perte de freinage possible. Arrêt immédiat si la pédale touche le plancher.
    - title: Voyant ABS ou ESP allumé
      cluster: electricite
      cluster_label: Électricité
      detail: ABS orange = capteur de roue défaillant dans 60% des cas. Le freinage reste actif mais sans assistance. Contrôle sous 7 jours.
confidence_score: 0.24
---

# Diagnostic — 10 signes avant-coureurs

Contenu UI servi à `diagnostic-auto._index.tsx` (page hub `/diagnostic-auto`, section "Signes avant-coureurs") via `DiagnosticContentService.getSigns()` (ADR-032 PR-6).

10 entrées éditoriales mises en avant pour orienter le visiteur vers le cluster pertinent (mappé sur `__diag_system.slug`).
