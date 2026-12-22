---
schema_version: 2.0.0
id: gamme:filtre-d-habitacle
entity_type: gamme
slug: filtre-d-habitacle
title: Filtre d'habitacle
aliases:
- filtre habitacle
- filtre de climatisation
- filtre à pollen
lang: fr
created_at: '2026-06-12'
updated_at: '2026-12-22'
truth_level: L2
source_refs:
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/mann-filter-com-wl-filtre-d-habitacle-mann-produit-20261115-fcfcfed6.md
  cid: sha256:8453ef2d408f8945b629347b6b05389d6b25ffaaf8fd28100c9e43d756ec514a
  captured_at: '2026-11-15'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/valeo-com-wl-filtre-d-habitacle-valeo-20261115-f4cdf2fe.md
  cid: sha256:6dbf79cd6700c60b742c5635ab95f0de0653861f34d0eae6721175f51e6a5fb1
  captured_at: '2026-11-15'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/workshop-heroes-mahle-com-wl-filtre-d-habitacle-remplacement-7970a0bc.md
  cid: sha256:13973487b128d807f38b93d76b73015d0772b1bbb8f32fc21444dcd21953ddf3
  captured_at: '2026-12-22'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/carglass-fr-wl-filtre-d-habitacle-carglass-7fc8b2af.md
  cid: sha256:8102bfc929c52e13adee852fd832041a7f4717b6e774032c014ee21333dbd3ce
  captured_at: '2026-10-10'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/renault-fr-wl-filtre-d-habitacle-renault-climatisation-20261-3618c53c.md
  cid: sha256:97661f476e78769b9452b83dcab26307231dfecc6601661128dac1a3c6de52de
  captured_at: '2026-11-15'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/renault-fr-wl-filtre-d-habitacle-renault-mag-clim-20261115-2059fa62.md
  cid: sha256:7b962ebb7e33dab68e250720a1f1e9df246ad473fddbb43324d4d7ede081876c
  captured_at: '2026-11-15'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/hella-com-wl-filtre-d-habitacle-gamme-hella-20261222-d395b426.md
  cid: sha256:3e0016b194aa04a79af417d923f04003f384a454301ef65f7114f47796506c98
  captured_at: '2026-12-22'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-d-habitacle/filtron-eu-wl-filtre-d-habitacle-pourquoi-remplacer-filtron--b49670e0.md
  cid: sha256:b1f200431152b1ddd0713045a2fecbccdf7047b4ca90c6c8d56fa171fd2f0988
  captured_at: '2026-12-22'
  confidence: medium
- kind: external_url
  url: https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html
  captured_at: '2026-11-15'
- kind: external_url
  url: https://www.valeo.com/en/cabin-filters/
  captured_at: '2026-11-15'
- kind: external_url
  url: https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air
  captured_at: '2026-12-22'
- kind: external_url
  url: https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.renault.fr/entretien/climatisation.html
  captured_at: '2026-11-15'
- kind: external_url
  url: https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html
  captured_at: '2026-11-15'
- kind: external_url
  url: https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/
  captured_at: '2026-12-22'
- kind: external_url
  url: https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html
  captured_at: '2026-12-22'
provenance:
  ingested_by: skill:wiki-proposal-writer
  promoted_from: proposals/filtre-d-habitacle.md
  promoted_at: '2026-06-13T08:16:22+00:00'
review_status: proposed
review_notes: 'Révision proposée le 2026-12-22 (mandat KT, lot Filtres). Chaque affirmation est rattachée à une capture RAW : huit pages de six éditeurs (Carglass ; MANN-FILTER et Filtron, comptés pour un seul éditeur d''après le catalogue des sources ; Renault, deux pages ; Valeo ; MAHLE ; HELLA). Trois captures (MAHLE, HELLA, Filtron) viennent de la PR RAW n° 95, non fusionnée à cette date. Points pour le relecteur indépendant et l''owner (P54) : (1) identité — la fiche promue n''a pas d''entity_data ; pg_id 424 et family filtration sont ajoutés, ainsi que l''alias « filtre à pollen » ; (2) chiffres — les pourcentages de la fiche promue sont retirés ; les seuls chiffres retenus sont des intervalles de remplacement portés par au moins deux éditeurs, exposés source par source ; (3) divergences d''intervalle (une fois par an ou 15 000 km ; 15 000 à 20 000 km ; jusqu''à deux ans) exposées sans trancher ; no_disputed_claims reste à true parce que le schéma l''impose quand exportable.seo vaut
  true ; (4) précautions de sécurité reprises en entier, dont la mise en garde de Renault sur le circuit de climatisation, portée par un seul éditeur et marquée à confirmer par le département 11 ; (5) signes et affirmations à un seul éditeur attribués et marqués à confirmer ; (6) faits de la fiche promue retirés faute de source admise (type de filtre recommandé selon l''usage, ne pas rouler sans filtre, emplacement sous le pare-brise, durée de l''opération, remplacement sans outil, pourcentages) ; (7) typage prudent : les pages de gamme et la page de forfaits Renault sont typées marketing, l''article du magazine Renault blog_pro, seul l''article MAHLE oem_manual ; le symptôme « ventilation bruyante » n''a pas de slug dans le canon de diagnostic. Les huit références external_url sont les adresses publiques des huit pages capturées (mêmes pages, aucune source en plus), déclarées comme dans la fiche filtre à huile ; le contrôle SOURCE_DIVERSITY compte des genres de référence, pas des éditeurs.
  Les sept sources nouvelles sont au catalogue en to_capture ; aucune activation ni promotion n''est demandée par la session.'
no_disputed_claims: true
confidence_score: 0.85
exportable:
  rag: false
  seo: true
  support: false
target_classes:
- KB_Knowledge
- KB_Catalog
diagnostic_relations:
- symptom_slug: odeur_habitacle
  system_slug: filtration
  relation_to_part: possible_cause
  part_role: 'cause possible parmi d''autres — filtre d''habitacle encrassé : mauvaises odeurs persistantes dans l''habitacle (Carglass, MANN-FILTER, MAHLE). Autre signe cité : bruit de ventilation croissant (Carglass, MANN-FILTER). Aucun signe ne désigne le filtre à lui seul.'
  evidence:
    confidence: medium
    source_policy: manual_review
    reviewed: false
    diagnostic_safe: false
  sources:
  - web_carglass_filtre_habitacle_20260612
  - mann_filter_filtre_habitacle_gamme_20261115
  - mahle_filtre_habitacle_remplacement_20261222
- symptom_slug: odeur_clim
  system_slug: climatisation
  relation_to_part: possible_cause
  part_role: 'cause possible parmi d''autres, non établie — filtre d''habitacle encrassé : odeur de moisi à la mise en marche de la climatisation (HELLA) ; moisissures et bactéries sur les impuretés retenues par le filtre (MAHLE, Renault).'
  evidence:
    confidence: low
    source_policy: manual_review
    reviewed: false
    diagnostic_safe: false
  sources:
  - hella_techworld_filtres_habitacle_gamme_20261222
  - mahle_filtre_habitacle_remplacement_20261222
  - renault_mag_climatisation_entretien_20261115
entity_data:
  pg_id: 424
  family: filtration
  related_parts:
  - filtre-a-air
  - filtre-a-huile
  - filtre-a-carburant
  intents:
  - entretien
  - achat
  - remplacement
  - diagnostic
  kw_top: []
  references: []
  related_gammes:
  - filtre-a-air
  - filtre-a-huile
  - filtre-a-carburant
  commerce_intent:
  - entretien_preventif
  - remplacement_piece
  - diagnostic_avant_achat
  maintenance:
    educational_advice: 'Remplacer le filtre d''habitacle aux échéances du plan d''entretien du constructeur ; repère de plusieurs fabricants : une fois par an ou tous les 15 000 km, plus souvent en ville ou en zone poussiéreuse.'
    related_pages:
    - filtre-a-air
    - filtre-a-huile
  decision_brief:
    function_oneliner: 'Le filtre d''habitacle nettoie l''air qui entre dans l''habitacle par la ventilation : poussières, pollens, suies.'
    selection_criteria_top:
    - Filtre prévu pour le véhicule, ajusté à son logement.
    - Filtre à particules ou filtre à charbon actif (odeurs et gaz).
    - Sens de montage et notice du fabricant à respecter.
    compatibility_summary: Choisir le filtre à partir du véhicule ; le plan d'entretien du constructeur fait foi pour l'échéance. Cette fiche n'affirme aucune compatibilité véhicule.
    source_kind: web_research_oe
    cross_check_status: SOURCED_OE
  editorial:
    function:
      content_md: Le filtre d'habitacle, aussi appelé filtre à pollen, nettoie l'air qui entre dans l'habitacle par le système de ventilation. Il retient les poussières, les pollens et les suies ; les modèles à charbon actif retiennent en plus des odeurs et des gaz. Placé en amont du chauffage ou de la climatisation, il protège aussi ces organes des impuretés de l'air.
      source_ids:
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      - oem:hella_techworld_filtres_habitacle_gamme_20261222
      - oem:valeo_filtres_habitacle_20261115
      - oem:mahle_filtre_habitacle_remplacement_20261222
      truth_level: sourced
    variants:
      content_md: 'MANN-FILTER, Valeo et HELLA distinguent chacun trois niveaux : le filtre à particules, le filtre à charbon actif, qui retient aussi des odeurs et des gaz, et un filtre à traitement supplémentaire (polyphénol chez Valeo et MANN-FILTER, technologie dite biofonctionnelle chez HELLA). MAHLE distingue les filtres à particules (LA) et les filtres combinés à couche de charbon actif (LAK).'
      source_ids:
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      - oem:valeo_filtres_habitacle_20261115
      - oem:hella_techworld_filtres_habitacle_gamme_20261222
      - oem:mahle_filtre_habitacle_remplacement_20261222
      truth_level: sourced
    selection_criteria:
      content_md: Le choix part du véhicule. Selon Valeo, le choix des matériaux filtrants suit le cahier des charges du constructeur et les conditions de montage ; selon MAHLE, le filtre doit être ajusté exactement à son logement, avec un média filtrant aux plis réguliers et stables (affirmations à un seul éditeur, à confirmer). Le filtre à charbon actif retient en plus des odeurs et des gaz.
      source_ids:
      - oem:valeo_filtres_habitacle_20261115
      - oem:mahle_filtre_habitacle_remplacement_20261222
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      truth_level: sourced
    failure_symptoms:
      content_md: 'Signes cités par au moins deux éditeurs : mauvaises odeurs dans l''habitacle, débit d''air réduit, vitres qui s''embuent, ventilation de plus en plus bruyante, chauffage ou climatisation moins performants. Aucun de ces signes ne désigne le filtre d''habitacle à lui seul : chacun peut avoir d''autres causes.'
      source_ids:
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      - oem:mahle_filtre_habitacle_remplacement_20261222
      - oem:hella_techworld_filtres_habitacle_gamme_20261222
      - oem:filtron_pourquoi_remplacer_filtre_habitacle_20261222
      - oem:renault_mag_climatisation_entretien_20261115
      truth_level: sourced
    quality_tiers:
      content_md: Cette fiche ne classe pas les marques. MANN-FILTER nomme trois niveaux (CU, CUK, FP), MAHLE deux familles (LA, LAK), Valeo trois familles de filtres ; HELLA dit ses filtres fabriqués selon les standards de la première monte (affirmation du fabricant, à confirmer).
      source_ids:
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      - oem:mahle_filtre_habitacle_remplacement_20261222
      - oem:valeo_filtres_habitacle_20261115
      - oem:hella_techworld_filtres_habitacle_gamme_20261222
      truth_level: sourced
    maintenance_interval:
      content_md: 'Le plan d''entretien du constructeur fait foi. Repères des sources : une fois par an ou tous les 15 000 km (MANN-FILTER, Valeo, MAHLE) ; tous les 15 000 à 20 000 km ou une fois par an (Renault, Carglass) ; jusqu''à deux ans selon le constructeur (MAHLE, Renault). Le filtre se contrôle plus souvent en ville ou en zone poussiéreuse.'
      source_ids:
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      - oem:valeo_filtres_habitacle_20261115
      - oem:mahle_filtre_habitacle_remplacement_20261222
      - oem:renault_climatisation_entretien_20261115
      - oem:renault_mag_climatisation_entretien_20261115
      - oem:hella_techworld_filtres_habitacle_gamme_20261222
      truth_level: sourced
    replacement_guidance:
      content_md: Suivre la notice de montage jointe au filtre et respecter le sens de montage (selon MAHLE, à confirmer). Ne pas intervenir sur le circuit de climatisation, qui est sous pression (selon Renault, à confirmer par le département 11). HELLA situe le filtre derrière la boîte à gants ou sous la planche de bord (seule source, à confirmer). Cette fiche ne donne pas de pas-à-pas.
      source_ids:
      - oem:mahle_filtre_habitacle_remplacement_20261222
      - oem:renault_mag_climatisation_entretien_20261115
      - oem:hella_techworld_filtres_habitacle_gamme_20261222
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      truth_level: sourced
    faq:
      content_md: 'Quand changer le filtre d''habitacle ? Selon le plan d''entretien du constructeur ; plusieurs fabricants donnent le même repère : une fois par an ou tous les 15 000 km. Comment savoir s''il faut le changer ? Mauvaises odeurs, débit d''air réduit, vitres qui s''embuent, sans que ces signes désignent le filtre à eux seuls. Filtre à pollen et filtre d''habitacle, est-ce la même pièce ? Oui : « filtre à pollen » est un autre nom du filtre d''habitacle.'
      source_ids:
      - oem:mann_filter_filtre_habitacle_gamme_20261115
      - oem:valeo_filtres_habitacle_20261115
      - oem:mahle_filtre_habitacle_remplacement_20261222
      truth_level: sourced
revision_of:
  path: wiki/gamme/filtre-d-habitacle.md
  sha256: 28915d6cde4c6c3f88d21fd5c91541933befd2b75c37dc45bdda3447ccf66572
---

## Définition

Le filtre d'habitacle, aussi appelé filtre à pollen, est l'élément filtrant qui nettoie l'air entrant dans l'habitacle par le système de ventilation ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Il fait partie du système de chauffage, de ventilation et de climatisation du véhicule ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)) ; la plupart de ces systèmes en comportent un, qui nettoie l'air aspiré de l'extérieur ([Valeo](https://www.valeo.com/en/cabin-filters/)), et Carglass le dit omniprésent sur les véhicules récents ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)).

Il retient les poussières, les pollens et les suies de l'air entrant ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Les modèles à charbon actif retiennent en plus des odeurs et des gaz ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)).

Il est généralement monté à côté du système de ventilation ou de climatisation ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)), en amont du chauffage ou de la climatisation ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). L'emplacement exact est donné par la documentation du véhicule.

Voir aussi : [[filtre-a-air]], [[filtre-a-huile]], [[filtre-a-carburant]].

## Rôle technique

**Nettoyer l'air que respirent les occupants.** Le filtre purifie l'air que respirent le conducteur et les passagers ([Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)). Il réduit les poussières, les allergènes et les fumées qui circulent dans le système de climatisation ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)) et abaisse la concentration de polluants dans l'espace clos de l'habitacle ([Valeo](https://www.valeo.com/en/cabin-filters/)). Selon Carglass, l'air entrant chargé de pollen ou de particules devient vicié s'il n'est pas purifié ; le filtre retient le plus possible de cette pollution, dont les gaz d'échappement sont une source importante ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)). MAHLE énumère ce que l'air aspiré peut contenir : pollens, poussières, suie, fumée, poussières d'abrasion des pneus et des freins, ozone, gaz, composés du benzène et du soufre ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Renault ajoute que le filtre arrête aussi les pollens et les autres éléments allergènes ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)).

**Protéger le chauffage et la climatisation.** Monté en amont, le filtre protège aussi ces organes des impuretés de l'air ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Il empêche les saletés de s'accumuler dans le système de climatisation et en prolonge la durée de vie ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Selon MANN-FILTER, l'entretien et le remplacement régulier du filtre améliorent le fonctionnement de la climatisation ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)) ; Valeo recommande de le changer régulièrement pour que la ventilation fonctionne correctement ([Valeo](https://www.valeo.com/en/cabin-filters/)).

**Garder des vitres claires.** MAHLE associe un air propre et des vitres claires à la santé, au bien-être et à la capacité de concentration du conducteur ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Selon HELLA, ses filtres aident à éviter la condensation sur les vitres et réduisent l'humidité dans l'habitacle, ce qui contribue à une conduite plus sûre ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Renault rappelle que la climatisation participe à la sécurité, en hiver par un désembuage rapide et efficace du pare-brise et des vitres ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)).

## En bref (facettes décisionnelles)

- **Fonction** : nettoyer l'air qui entre dans l'habitacle (poussières, pollens, suies ; odeurs et gaz pour les filtres à charbon actif) et protéger le chauffage et la climatisation.
- **Emplacement** : sur l'arrivée d'air, à côté du système de ventilation ou de climatisation ; l'emplacement exact est donné par la documentation du véhicule.
- **Signes d'encrassement** : mauvaises odeurs, débit d'air réduit, vitres qui s'embuent, ventilation plus bruyante ; aucun de ces signes ne désigne le filtre à lui seul.
- **Choix** : partir du véhicule, puis choisir entre filtre à particules, filtre à charbon actif et filtre à traitement anti-allergènes.
- **Entretien** : suivre le programme d'entretien du véhicule ; repère donné par plusieurs fabricants : une fois par an ou tous les 15 000 km.
- **Sécurité** : un filtre colmaté favorise la buée sur les vitres ; ne pas intervenir sur le circuit de climatisation, qui est sous pression (Renault).

## Fonctionnement

**Trajet de l'air.** L'air extérieur est aspiré dans le système par le moteur de soufflerie ; il traverse le filtre, qui retient poussières, pollens, allergènes, suie et gaz ; seul l'air filtré atteint l'habitacle ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Carglass décrit des échanges réguliers entre l'air extérieur et celui de l'habitacle, par le système de ventilation ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)).

**Média filtrant.** Tous les filtres d'habitacle de MANN-FILTER utilisent des non-tissés plissés pour retenir les particules ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)). Valeo décrit un filtre fait de plusieurs couches : une couche support, qui donne rigidité et stabilité ; une couche adsorbante en non-tissé, qui contient des particules de charbon actif ; un papier filtrant plissé et poreux, qui retient les particules de tailles variées ([Valeo](https://www.valeo.com/en/cabin-filters/)).

**Sens de passage.** Selon MAHLE, un filtre correctement monté retient d'abord les grosses particules, puis les plus fines ; c'est pourquoi le sens de montage est déterminant ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). *(Un seul éditeur : à confirmer.)*

**Encrassement.** Avec le temps, tout filtre d'habitacle s'encrasse ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle), [Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)). Poussières, suies et pollens s'accumulent ; le filtre se colmate et l'air ne passe plus ([Valeo](https://www.valeo.com/en/cabin-filters/)). À mesure que l'encrassement augmente, la résistance du filtre au passage de l'air augmente aussi, ce qui entraîne de la buée sur les vitres et une charge accrue du moteur du ventilateur ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Selon HELLA, un filtre bouché réduit le débit d'air et force le système à travailler davantage, ce qui peut user avant l'heure des composants comme le moteur de soufflerie et ses résistances ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Selon MAHLE, un filtre colmaté n'a plus qu'une faible capacité de rétention ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).

**Humidité, moisissures et bactéries.** Les impuretés retenues forment un terrain favorable aux moisissures et aux bactéries ; il en résulte des odeurs et des risques pour la santé ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Renault écrit de même qu'un filtre trop ancien risque de provoquer la formation de champignons, de bactéries et de mauvaises odeurs ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)). Selon Filtron, l'humidité se dépose sur les impuretés retenues par un filtre usé, puis entre dans l'habitacle et embue les vitres ([Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)).

**Vitesse d'encrassement.** Elle dépend des conditions de roulage : en ville ou en zone rurale, le filtre s'encrasse plus ou moins vite ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)) ; il s'encrasse plus vite dans les régions poussiéreuses, polluées ou très humides ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Renault vise la conduite fréquente en ville ou en zone poussiéreuse ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)), Valeo l'environnement de conduite ([Valeo](https://www.valeo.com/en/cabin-filters/)).

## Symptômes & diagnostic

> Aucun des signes ci-dessous ne désigne le filtre d'habitacle à lui seul : chacun peut avoir d'autres causes.

**Signes retenus par plusieurs éditeurs.**

- **Mauvaises odeurs dans l'habitacle** — odeurs persistantes à l'intérieur de la voiture selon Carglass, odeurs désagréables selon MANN-FILTER et MAHLE, odeur de moisi, surtout à la mise en marche de la climatisation, selon HELLA ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle), [MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Renault les relie à un filtre trop ancien ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)).
- **Débit d'air réduit** — une mauvaise circulation de l'air est le signe d'un filtre d'habitacle obstrué selon MANN-FILTER ; un filtre bouché réduit le débit d'air selon HELLA ; le volume d'air envoyé dans l'habitacle baisse nettement selon Filtron ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/), [Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)).
- **Vitres qui s'embuent** — vitres qui s'embuent fréquemment selon MANN-FILTER, buée sur les vitres selon MAHLE et Filtron ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)).
- **Ventilation de plus en plus bruyante** — un système de ventilation qui a tendance à faire de plus en plus de bruit selon Carglass ; des bruits étranges, qui peuvent venir de dépôts à l'intérieur du filtre, selon MANN-FILTER ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle), [MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)).
- **Chauffage ou climatisation moins performants** — chauffage moins performant en hiver et pertes de performance du chauffage et de la climatisation selon MAHLE ; climatisation ou soufflerie moins performante selon Filtron ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)).

**Signes cités par un seul éditeur.**

- MAHLE : vitres givrées en hiver ; pour le chauffage et la climatisation, jusqu'à la panne complète ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).
- Filtron : irritation des yeux, éternuements ou nez bouché à bord d'un véhicule dont le filtre est encrassé ([Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)).
- MANN-FILTER : vitres difficiles à nettoyer ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)).

*Un seul éditeur pour chacun de ces signes : à confirmer par le département 11.*

**Contrôle du filtre.** MANN-FILTER conseille de vérifier le filtre d'habitacle chaque année ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)), Renault de le vérifier et de le remplacer aux mêmes échéances ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)). Selon MAHLE, rien ne plaide mieux pour un filtre neuf que l'ancien : une fois vu, on n'oublie plus de le faire remplacer ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).

**Ce qui ne relève pas du filtre.** Selon Renault, un niveau de fluide réfrigérant trop bas empêche la climatisation de produire de l'air frais ; ce contrôle demande un matériel spécifique et revient au concessionnaire ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)). *(Un seul éditeur : à confirmer.)*

## Critères de choix selon le véhicule

**Partir du véhicule.** Le filtre se choisit d'après le véhicule. Selon Valeo, le choix des matériaux filtrants suit toujours le cahier des charges du constructeur et les conditions de montage ([Valeo](https://www.valeo.com/en/cabin-filters/)). MAHLE pose comme conditions d'une filtration efficace un élément filtrant ajusté exactement à son logement, un média filtrant de qualité, aux plis réguliers et stables, et un faible niveau d'encrassement ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). HELLA annonce un ajustement précis pour un large éventail de véhicules ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)).

**Trois familles de filtres.** MANN-FILTER, Valeo et HELLA distinguent chacun trois niveaux ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)).

- **Filtre à particules** (dit aussi simple ou standard) — il retient les particules : poussières, pollens, suies ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).
- **Filtre à charbon actif** (dit aussi combiné) — en plus des particules, une couche de charbon actif retient des odeurs et des gaz : oxydes d'azote et ozone ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)), toluène et dioxyde de soufre ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/)). Carglass le dit le plus efficace des deux, parce qu'il filtre les pollens mais aussi la pollution, les particules et les mauvaises odeurs ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)) ; MANN-FILTER le présente comme plus performant que son filtre à particules ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)).
- **Filtre à traitement supplémentaire** — Valeo décrit un filtre combiné dont le média reçoit un traitement de surface au polyphénol, qui neutralise les allergènes transmis par les pollens ([Valeo](https://www.valeo.com/en/cabin-filters/)). Le filtre haut de gamme de MANN-FILTER porte un revêtement de polyphénol et un revêtement antimicrobien, qui empêche la propagation de moisissures et de bactéries à la surface du filtre ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)). HELLA parle de technologie biofonctionnelle ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)) ; Renault peut installer un filtre anti-allergènes qui, en plus de filtrer les particules, neutralise ou bloque les allergènes ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)).

**Ce que les pages ne disent pas.** Aucune page archivée ne dit quel type convient à quel usage, à quel conducteur ou à quelle région : elles décrivent ce que chaque type retient. Cette fiche ne donne ni référence, ni dimensions, ni prix.

## Entretien & bonnes pratiques

**Quand le remplacer.** Le programme d'entretien du véhicule fait foi. Le remplacement du filtre d'habitacle est souvent fait dans le cadre de l'entretien régulier ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)) ; Renault l'inscrit dans l'entretien de la climatisation ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)). HELLA recommande de suivre le plan d'entretien du constructeur ou de remplacer le filtre chaque année ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)).

Les repères donnés par les pages archivées :

- **Une fois par an ou tous les 15 000 km** — MANN-FILTER ; Filtron (au moins) ; Valeo (en moyenne, selon l'environnement de conduite) ; MAHLE (au moins une fois par an et après 15 000 km) ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Carglass rapporte la même recommandation de Bosch ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)).
- **Tous les 15 000 à 20 000 km ou une fois par an** — Renault, surtout pour une conduite fréquente en ville ou en zone poussiéreuse ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)) ; Carglass, en règle générale ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)).
- **Jusqu'à deux ans selon le constructeur** — selon MAHLE, les intervalles prévus par les constructeurs vont parfois jusqu'à 24 mois ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)) ; Renault conseille de changer le filtre au minimum une fois tous les deux ans et si possible tous les ans, en fonction des préconisations d'entretien du véhicule ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)).

Ces repères ne sont pas identiques d'une source à l'autre : la fiche les expose par source, sans trancher.

**Plus souvent selon les conditions.** En ville, en zone poussiéreuse, polluée ou très humide, le filtre s'encrasse plus vite et se contrôle plus souvent ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle), [Renault, climatisation](https://www.renault.fr/entretien/climatisation.html), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Selon Carglass, la fréquence dépend aussi de la qualité du filtre ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)).

**Saison, selon MAHLE.** Le printemps et l'automne sont en général les moments les plus indiqués pour remplacer le filtre d'habitacle : les pollens et les polluants déposés dans le filtre pendant les mois chauds et secs se manifestent l'hiver ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). *(Un seul éditeur : à confirmer.)*

**Qui fait l'intervention.** Les pages archivées ne disent pas qui doit faire le remplacement. HELLA décrit un filtre facile d'accès, placé derrière la boîte à gants ou sous la planche de bord, et des filtres faciles à monter ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). *(Un seul éditeur pour l'emplacement : à confirmer ; la documentation du véhicule fait foi.)* MANN-FILTER et MAHLE joignent une notice de montage à leurs filtres ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Renault propose le remplacement en atelier, avec l'entretien de la climatisation ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)).

**Précautions de sécurité.** Elles sont reprises en entier, chacune avec sa source.

- **Circuit de climatisation.** Renault : dans tous les cas, ne pas essayer d'intervenir sur le circuit de climatisation ; il est sous pression, et une mauvaise manipulation peut libérer un gaz nocif pour la santé et pour l'environnement s'il n'est pas récupéré dans les règles ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)). Renault formule cette mise en garde à propos du contrôle du niveau et de la pression de gaz, qu'il confie au concessionnaire. *(Un seul éditeur : à confirmer par le département 11.)*
- **Buée et visibilité.** Filtron : avec un filtre colmaté et un mauvais débit d'air, la sécurité de conduite diminue et le risque d'accident augmente ([Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)). HELLA relie de même l'absence de condensation sur les vitres à une conduite plus sûre ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)).
- **Moisissures et bactéries.** MAHLE : les impuretés retenues par le filtre favorisent les moisissures et les bactéries, avec des odeurs et des risques pour la santé ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)) ; Renault : un filtre trop ancien risque de provoquer la formation de champignons et de bactéries ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)).
- **Fatigue du conducteur.** Filtron : un air pollué dans l'habitacle cause inconfort et fatigue ; la fatigue réduit nettement la concentration du conducteur et augmente le risque d'accident ([Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)). HELLA dit qu'un air propre réduit la fatigue et l'inconfort sur les longs trajets ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). *(Le lien avec le risque d'accident vient de Filtron seul : à confirmer par le département 11.)*
- **Sens de montage.** MAHLE : le sens de montage est déterminant pour que le filtre retienne le plus de saletés possible ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). *(Un seul éditeur : à confirmer par le département 11.)*
- **Produits désinfectants.** Renault : il existe des produits qui désinfectent et assainissent le circuit d'air, en général des bombes aérosol à utiliser à travers les aérateurs de la planche de bord ou directement dans le logement du filtre ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)). La page ne donne pas de mode d'emploi ; la fiche n'en donne pas non plus. *(Un seul éditeur : à confirmer par le département 11.)*

**Bonnes pratiques de remplacement.**

- Suivre la notice de montage fournie avec le filtre : MANN-FILTER joint à tous ses filtres des instructions de montage claires et détaillées ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)) ; MAHLE imprime des instructions détaillées à l'intérieur de l'emballage ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).
- Respecter le sens de montage ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).
- Regarder l'ancien filtre au moment de le déposer ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).
- Faire nettoyer le circuit d'air : selon Renault, un nettoyage régulier élimine les bactéries, les moisissures et les allergènes, améliore la qualité de l'air intérieur et prévient les odeurs désagréables ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)).

Cette fiche ne décrit pas la dépose pas à pas : aucune page archivée ne la décrit, et l'accès au filtre dépend du véhicule.

## Marques & qualité

Les fabricants dont une page est archivée désignent ainsi leurs filtres d'habitacle :

- **MANN-FILTER** — trois niveaux : filtre à particules de base (CU), filtre à charbon actif (CUK), filtre biofonctionnel haut de gamme (FP) ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)).
- **MAHLE** — filtres à particules (LA) et filtres combinés à couche de charbon actif (LAK), sous les marques MAHLE Original et Knecht ; ils sont conçus pour tenir les intervalles de remplacement prévus par les constructeurs ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).
- **Valeo** — filtres à particules, filtres combinés, filtres combinés à fonctions supplémentaires ([Valeo](https://www.valeo.com/en/cabin-filters/)).
- **HELLA** — technologies standard, à charbon actif et biofonctionnelle ; HELLA dit ses filtres fabriqués selon les standards de la première monte ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)).
- **Filtron** — filtres d'habitacle ([Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)).
- **Renault** — filtre anti-allergènes posé en atelier ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html)).

Ces désignations sont celles des fabricants. Le catalogue des sources rattache MANN-FILTER et Filtron au même groupe (MANN+HUMMEL) : ils comptent ici pour un seul éditeur. La fiche ne classe pas les marques et ne reprend pas leurs pourcentages d'efficacité, donnés chacun par un seul éditeur.

## FAQ

### Quand changer le filtre d'habitacle ?

Aux échéances du programme d'entretien du véhicule. À défaut, plusieurs fabricants donnent le même repère : une fois par an ou tous les 15 000 km ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Renault et Carglass indiquent 15 000 à 20 000 km ou une fois par an ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html), [Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)). Certains constructeurs prévoient jusqu'à deux ans ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)). En ville ou en zone poussiéreuse, le filtre se contrôle plus souvent ([Renault, climatisation](https://www.renault.fr/entretien/climatisation.html), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)).

### Comment savoir s'il faut changer le filtre d'habitacle ?

Les signes cités par plusieurs éditeurs sont de mauvaises odeurs dans l'habitacle, un débit d'air réduit, des vitres qui s'embuent et une ventilation de plus en plus bruyante ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle), [MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/), [Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html)). Aucun ne désigne le filtre à lui seul. Le plus sûr est de le faire vérifier chaque année ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)).

### À quoi sert le filtre d'habitacle ?

Il nettoie l'air qui entre dans l'habitacle : il retient poussières, pollens et suies, et, s'il est à charbon actif, des odeurs et des gaz ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). Monté en amont du chauffage et de la climatisation, il protège aussi ces organes ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)).

### Pourquoi changer le filtre d'habitacle ?

Parce qu'il s'encrasse : il laisse alors passer moins d'air, les vitres s'embuent plus facilement, et les impuretés qu'il retient favorisent moisissures, bactéries et mauvaises odeurs ([Valeo](https://www.valeo.com/en/cabin-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [Filtron](https://filtron.eu/en/insights/filter-guide/why-replace-cabin-air-filter.html), [Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)). Un filtre bouché fait aussi travailler davantage la soufflerie ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air), [HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)).

### Comment changer le filtre d'habitacle ?

Cette fiche ne donne pas de pas-à-pas : l'accès dépend du véhicule. Les filtres de MANN-FILTER et de MAHLE sont livrés avec une notice de montage ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Selon MAHLE, le sens de montage est déterminant ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Selon Renault, il ne faut pas intervenir sur le circuit de climatisation, qui est sous pression ([Renault, magazine](https://www.renault.fr/renault-mag/thematique-conseils/climatisation-auto-comment-bien-l-entretenir.html)).

### Où se trouve le filtre d'habitacle ?

À côté du système de ventilation ou de climatisation ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)), en amont du chauffage ([MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). HELLA le situe derrière la boîte à gants ou sous la planche de bord ([HELLA](https://www.hella.com/techworld/en/car-parts/filters/cabin-air-filters/)). L'emplacement exact est donné par la documentation du véhicule.

### Filtre à pollen et filtre d'habitacle, est-ce la même pièce ?

Oui : « filtre à pollen » est un autre nom du filtre d'habitacle ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle), [MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html)).

### Filtre simple ou filtre à charbon actif ?

Le filtre simple retient les particules. Le filtre à charbon actif retient en plus des odeurs et des gaz, comme les oxydes d'azote et l'ozone ([MANN-FILTER](https://www.mann-filter.com/fr-fr/produits/filtre-habitacle.html), [Valeo](https://www.valeo.com/en/cabin-filters/), [MAHLE](https://workshop-heroes.mahle.com/en/article/fresh-filter-fresh-air)). Carglass le dit le plus efficace des deux ([Carglass](https://www.carglass.fr/faq/answers/5929/quand-changer-le-filtre-d-habitacle)). Les pages archivées ne lient pas un type à un usage précis.

## Provenance & qualité

**Historique.** Fiche promue le 2026-06-13, alors fondée sur un fichier recyclé de l'ancienne base de connaissances et sur deux reformulations de pages web (Carglass et ByMyCar). Révision proposée le **2026-12-22** (mandat KT) : chaque affirmation est rattachée à une page archivée dans RAW, huit pages de six éditeurs (MANN-FILTER et Filtron comptés pour un seul, Valeo, MAHLE, HELLA, Renault pour deux pages, Carglass). Toutes sont sous `sources/auto-captures/filtre-d-habitacle/`. Trois de ces pages (MAHLE, HELLA, Filtron) sont archivées par la PR RAW n° 95, non fusionnée à cette date. La page ByMyCar n'est plus citée : son domaine n'est pas dans la liste des sources admises. Le fichier recyclé n'est plus cité non plus.

**Identité.** La fiche promue n'a pas de bloc `entity_data`. La révision déclare `pg_id: 424` (mandat KT et page servie `/pieces/filtre-d-habitacle-424.html`) et la famille `filtration`. Cet ajout compte comme changement d'identité et relève de l'owner (P54). L'alias « filtre à pollen » est ajouté (Carglass, MANN-FILTER).

**Faits de la fiche promue, statut au 2026-12-22.**

| Fait de la fiche promue | Où dans la révision | Preuve archivée | Statut au 2026-12-22 |
|---|---|---|---|
| Le filtre nettoie l'air entrant dans l'habitacle (pollens, poussières, polluants) | Définition, Rôle technique | MANN-FILTER, Valeo, HELLA, MAHLE, Carglass | retenu |
| Pièce d'entretien périodique de la ventilation et de la climatisation | Entretien | MANN-FILTER, Renault, HELLA | retenu |
| Pièce distincte du filtre à air du moteur | Définition (lien) | aucune | **retiré comme affirmation** ; le lien vers la fiche filtre à air est conservé |
| L'air extérieur aspiré par la ventilation traverse le filtre avant l'habitacle | Fonctionnement | HELLA, Valeo, Carglass | retenu |
| Deux familles : filtre classique et filtre à charbon actif (odeurs, oxydes d'azote, ozone) | Critères de choix | MANN-FILTER, Valeo, MAHLE, Carglass | retenu ; une troisième famille est ajoutée (traitement anti-allergènes) |
| Charbon actif recommandé en zone urbaine ou aux personnes sensibles aux odeurs | — | aucune | **retiré** : aucune page archivée ne lie un type à un usage |
| Un filtre saturé réduit le débit d'air et laisse passer odeurs et humidité | Fonctionnement, Symptômes | MANN-FILTER, HELLA, Filtron, MAHLE | retenu |
| Buée persistante sur le pare-brise | Symptômes | MANN-FILTER, MAHLE, Filtron | **reformulé** : vitres qui s'embuent ; « persistante » et « pare-brise » retirés |
| Mauvaises odeurs à la mise en route de la ventilation | Symptômes | Carglass, MANN-FILTER, MAHLE, HELLA | **reformulé** : mauvaises odeurs ; la mise en marche de la climatisation est attribuée à HELLA |
| Débit d'air faible, même à la vitesse la plus forte | Symptômes | MANN-FILTER, HELLA, Filtron | **reformulé** : débit d'air réduit ; la précision sur la vitesse est retirée |
| Ventilation anormalement bruyante, par débit forcé à travers le filtre | Symptômes | Carglass, MANN-FILTER | **reformulé** : ventilation de plus en plus bruyante ; l'explication par le débit forcé est retirée (MANN-FILTER parle de dépôts dans le filtre) |
| Climatisation moins efficace | Symptômes | MAHLE, Filtron | retenu |
| Critères : marque, modèle et année du véhicule, par le sélecteur du site | Critères de choix | Valeo, MAHLE, HELLA | **reformulé** : partir du véhicule ; la mention du sélecteur du site est retirée |
| Pourcentage d'allergènes retenus par le charbon actif | — | aucune à deux sources | **retiré** |
| Pourcentage de particules allergisantes retenues par le polyphénol | Critères de choix (sans chiffre) | MANN-FILTER, Valeo | **reformulé** : le traitement au polyphénol est retenu, le pourcentage est retiré |
| Remplacement tous les 15 000 à 20 000 km ou une fois par an | Entretien, FAQ | Renault, Carglass | retenu, parmi les autres repères |
| Plus souvent en ville | Entretien | Carglass, Renault, HELLA | retenu |
| Idéalement au printemps | Entretien (saison) | MAHLE | **reformulé** : printemps et automne selon MAHLE ; un seul éditeur, à confirmer |
| Zone rurale et filtre de meilleure qualité allongent l'intervalle | Entretien | Carglass | **reformulé**, attribué à Carglass : la fréquence dépend de l'utilisation et de la qualité du filtre |
| Ne pas monter le filtre à l'envers, sens du flux indiqué | Fonctionnement, Entretien | MAHLE | retenu, attribué, à confirmer ; « sens du flux indiqué » sur le filtre est retiré |
| Ne pas rouler sans filtre | — | aucune | **retiré** : aucune page archivée |
| Vérifier la bonne mise en place du filtre dans son logement | Critères de choix | MAHLE | **reformulé** : élément ajusté exactement à son logement, selon MAHLE |
| Allergies en voiture comme signe | Symptômes | Filtron | attribué à Filtron, à confirmer |
| Remplacement par soi-même : accès très facile, derrière la boîte à gants ou sous le pare-brise, durée en minutes, sans outil | Entretien, FAQ | HELLA | **reformulé** : facile d'accès, derrière la boîte à gants ou sous la planche de bord selon HELLA ; l'emplacement sous le pare-brise, la durée et la mention sans outil sont retirés |

**Questions des internautes sans réponse sourcée.** Les pages archivées ne permettent pas de répondre à : l'emplacement et la dépose du filtre par modèle de véhicule ; la durée de l'intervention ; le prix d'un remplacement ; le nettoyage du filtre au lieu de son remplacement ; la présence de plusieurs filtres sur un même véhicule. Ces questions restent ouvertes pour une prochaine collecte, par les notices des constructeurs.

**Non repris.** Les pourcentages d'efficacité (MANN-FILTER, Renault, Filtron, HELLA), les tailles de particules (Valeo, MANN-FILTER), les volumes d'air traversant le filtre (MANN-FILTER et MAHLE, qui ne les rapportent pas au même type de véhicule), les comparaisons chiffrées entre l'air de l'habitacle et l'air extérieur (Valeo, MANN-FILTER, MAHLE : formulations différentes), le nombre de couches du filtre (Valeo, MAHLE), la fréquence d'emploi des produits désinfectants (Renault seul), les prix des forfaits (Renault), les maladies citées par Filtron et par MAHLE, les technologies de marque de Filtron, la gamme de MANN-FILTER pour les engins hors route, les conseils d'utilisation et les pressions du circuit de climatisation (Renault, hors du sujet de la pièce) et les avis de clients affichés par Carglass.
