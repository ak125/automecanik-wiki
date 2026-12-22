---
schema_version: 2.0.0
id: gamme:filtre-de-boite-auto
entity_type: gamme
slug: filtre-de-boite-auto
title: Filtre de boîte automatique
aliases:
- filtre boîte automatique
- filtre de boîte de vitesses automatique
- filtre à huile de boîte automatique
- filtre boîte auto
lang: fr
created_at: '2026-12-22'
updated_at: '2026-12-22'
truth_level: L2
source_refs:
- kind: raw
  path: sources/auto-captures/filtre-de-boite-auto/mann-filter-com-wl-filtre-de-boite-auto-gamme-mann-20261222-21b8dca8.md
  cid: sha256:28437853f54dfc98d9131fdec6e183081dfa98169421aff45a928c7d44ebdb5f
  captured_at: '2026-12-22'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-de-boite-auto/aftermarket-zf-com-wl-filtre-de-boite-auto-kit-vidange-zf-20-c28d8fb7.md
  cid: sha256:7d9cf36621378c20edebbc4029d123ec5205ececb22830298f6d1e59cb7fbe82
  captured_at: '2026-12-22'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-de-boite-auto/workshop-heroes-mahle-com-wl-filtre-de-boite-auto-vidange-ma-1fa70a89.md
  cid: sha256:bf8b97f676586b5d5ef210c6886a48f5c865b05d22be5c2fb6bd1ac33b38082b
  captured_at: '2026-12-22'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-de-boite-auto/febi-com-wl-filtre-de-boite-auto-kit-service-febi-20261222-f913f2d4.md
  cid: sha256:ff921d464aeced149177211c84e59c18eccba9897503ccdf1b1919a37b29d432
  captured_at: '2026-12-22'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-de-boite-auto/febi-com-wl-filtre-de-boite-auto-filtration-febi-20261222-5aa1e57d.md
  cid: sha256:468b78b74aaa68216b7636bfb51fd72b455d0ecb7dccff26ab089ca8b2c64f37
  captured_at: '2026-12-22'
  confidence: medium
- kind: raw
  path: sources/auto-captures/filtre-de-boite-auto/user-manual-renault-com-wl-filtre-de-boite-auto-notice-renau-c278bdca.md
  cid: sha256:535d1b0b083b4221898dacaac785a6e12fa0dbf119e018a5a3b36f00347ad6f3
  captured_at: '2026-12-22'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-de-boite-auto/user-manual-renault-com-wl-filtre-de-boite-auto-notice-renau-eda6e3d8.md
  cid: sha256:f32bc4600e74ec1ea9eae0c6d4c1078dbe650fc7c74ce62b4e3a201e349bf1a7
  captured_at: '2026-12-22'
  confidence: high
- kind: external_url
  url: https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html
  captured_at: '2026-12-22'
- kind: external_url
  url: https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/
  captured_at: '2026-12-22'
- kind: external_url
  url: https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops
  captured_at: '2026-12-22'
- kind: external_url
  url: https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi
  captured_at: '2026-12-22'
- kind: external_url
  url: https://www.febi.com/car/filtration
  captured_at: '2026-12-22'
- kind: external_url
  url: https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14
  captured_at: '2026-12-22'
- kind: external_url
  url: https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1
  captured_at: '2026-12-22'
provenance:
  ingested_by: skill:wiki-proposal-writer
  promoted_from: null
review_status: proposed
review_notes: 'Fiche nouvelle (mandat KT, lot Filtres, 2026-12-22) : sept pages de cinq éditeurs (MANN-FILTER, ZF, MAHLE, febi pour deux pages, Renault pour deux notices), archivées par la PR RAW n° 95 non fusionnée ; entrées du catalogue en to_capture, activation par l''owner. Aucun intervalle chiffré, aucune procédure, aucune compatibilité véhicule. Les précautions à un seul éditeur (boîte hybride selon ZF, messages d''alerte et ajout d''huile selon les notices Renault) sont attribuées et à confirmer par le département 11. Aucune relation de diagnostic : pas de symptôme au référentiel pour des passages de rapports dégradés.'
no_disputed_claims: true
confidence_score: 0.87
exportable:
  rag: false
  seo: false
  support: false
target_classes:
- KB_Knowledge
- KB_Catalog
diagnostic_relations: []
entity_data:
  pg_id: 416
  family: filtration
  related_parts:
  - filtre-a-huile
  - filtre-a-air
  - filtre-a-carburant
  - filtre-d-habitacle
  intents:
  - entretien
  - remplacement
  - achat
  - diagnostic
  kw_top: []
  references: []
  related_gammes:
  - filtre-a-huile
  - filtre-a-air
  - filtre-a-carburant
  - filtre-d-habitacle
  commerce_intent:
  - entretien_preventif
  - remplacement_piece
  - diagnostic_avant_achat
  maintenance:
    educational_advice: 'Le filtre de boîte automatique se remplace avec l''huile de boîte, en atelier. Aucun intervalle commun n''est retenu : le document d''entretien du véhicule dit si la boîte demande un entretien périodique.'
    related_pages:
    - filtre-a-huile
  decision_brief:
    function_oneliner: Le filtre de boîte automatique garde propre l'huile de la boîte en retenant les particules d'usure.
    selection_criteria_top:
    - Filtre prévu pour le véhicule et son type de boîte.
    - Filtre seul ou kit de vidange (filtre, joints, visserie).
    - Huile accordée à la boîte, selon son fabricant.
    compatibility_summary: Choisir le filtre à partir du véhicule et du type de boîte ; le document d'entretien du véhicule fait foi. Cette fiche n'affirme aucune compatibilité véhicule.
    source_kind: web_research_oe
    cross_check_status: SOURCED_OE
  editorial:
    function:
      content_md: Le filtre de boîte automatique garde propre l'huile de la boîte en retenant les particules d'usure (MANN-FILTER, febi). Trois fabricants relient une huile de boîte encrassée à des passages de rapports dégradés (MANN-FILTER, febi, MAHLE).
      source_ids:
      - oem:mann_filter_filtres_huile_boite_gamme_20261222
      - oem:febi_filtration_gamme_20261222
      - oem:mahle_vidange_boite_automatique_atelier_20261222
      truth_level: sourced
    variants:
      content_md: 'Selon MANN-FILTER : filtre plat en métal ou en plastique, filtre à visser, élément filtrant plissé. Selon ZF : filtre séparé ou carter d''huile complet à filtre intégré, suivant le type de boîte. Descriptions portées par un seul fabricant chacune, à confirmer.'
      source_ids:
      - oem:mann_filter_filtres_huile_boite_gamme_20261222
      - oem:zf_kits_vidange_boite_automatique_20261222
      truth_level: sourced
    selection_criteria:
      content_md: Partir du véhicule et du type de boîte (MANN-FILTER, ZF, febi). Filtre seul ou kit de vidange avec joints ; le contenu du kit dépend de la boîte (ZF, MANN-FILTER). Aucune compatibilité véhicule n'est affirmée.
      source_ids:
      - oem:mann_filter_filtres_huile_boite_gamme_20261222
      - oem:zf_kits_vidange_boite_automatique_20261222
      - oem:febi_filtration_gamme_20261222
      - oem:febi_kits_entretien_boite_automatique_20261222
      truth_level: sourced
    failure_symptoms:
      content_md: 'Passages de rapports dégradés : rudes, lents ou avec des à-coups (MANN-FILTER, MAHLE, febi). Ce sont les signes d''une huile de boîte encrassée ; les pages archivées ne donnent pas de contrôle propre au filtre.'
      source_ids:
      - oem:mann_filter_filtres_huile_boite_gamme_20261222
      - oem:mahle_vidange_boite_automatique_atelier_20261222
      - oem:febi_filtration_gamme_20261222
      truth_level: sourced
    quality_tiers:
      content_md: 'La fiche ne classe pas les marques. ZF, febi et MANN-FILTER présentent leurs pièces comme de qualité d''origine : ce sont leurs propres présentations, pas un classement.'
      source_ids:
      - oem:zf_kits_vidange_boite_automatique_20261222
      - oem:febi_kits_entretien_boite_automatique_20261222
      - oem:mann_filter_filtres_huile_boite_gamme_20261222
      truth_level: sourced
    maintenance_interval:
      content_md: 'Aucun intervalle kilométrique n''est retenu : un seul éditeur en recommande un. Le filtre se remplace avec l''huile de boîte (ZF, MANN-FILTER, febi) ; le document d''entretien du véhicule dit si la boîte demande un entretien périodique (notices Renault).'
      source_ids:
      - oem:zf_kits_vidange_boite_automatique_20261222
      - oem:mann_filter_filtres_huile_boite_gamme_20261222
      - oem:febi_kits_entretien_boite_automatique_20261222
      - oem:renault_arkana_notice_boite_automatique_20261222
      - oem:renault_megane_sedan_notice_boite_automatique_20261222
      truth_level: sourced
    replacement_guidance:
      content_md: Opération d'atelier, que MAHLE et febi disent difficile. La fiche ne donne ni procédure, ni couple de serrage, ni volume d'huile. Sur une boîte hybride, la vidange revient à une personne formée à la haute tension, selon ZF (à confirmer par le département 11).
      source_ids:
      - oem:mahle_vidange_boite_automatique_atelier_20261222
      - oem:febi_kits_entretien_boite_automatique_20261222
      - oem:zf_kits_vidange_boite_automatique_20261222
      truth_level: sourced
    faq:
      content_md: 'Huit questions : quand le changer, pièce à vie ou non, signes d''encrassement, le changer soi-même, quelle huile, contenu d''un kit de vidange, filtre à chaque vidange, message d''alerte de la boîte.'
      source_ids:
      - oem:mann_filter_filtres_huile_boite_gamme_20261222
      - oem:zf_kits_vidange_boite_automatique_20261222
      - oem:mahle_vidange_boite_automatique_atelier_20261222
      - oem:febi_kits_entretien_boite_automatique_20261222
      - oem:febi_filtration_gamme_20261222
      - oem:renault_arkana_notice_boite_automatique_20261222
      - oem:renault_megane_sedan_notice_boite_automatique_20261222
      truth_level: sourced
reviewed_by: null
reviewed_at: null
---

## Définition

Le filtre de boîte automatique, aussi appelé filtre à huile de boîte automatique, est le filtre qui nettoie l'huile de la boîte de vitesses automatique ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, filtration](https://www.febi.com/car/filtration)). Il retient les particules que l'huile transporte, pour que l'huile reste propre ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, filtration](https://www.febi.com/car/filtration)). Il se remplace à l'occasion de la vidange de l'huile de boîte : les fabricants présentent les deux opérations ensemble ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)).

Les fabricants le vendent seul ou dans un kit de vidange, avec les joints ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). Chaque filtre est prévu pour un type de boîte donné ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [febi, filtration](https://www.febi.com/car/filtration)).

Cette fiche porte sur le filtre de la boîte automatique des voitures et des utilitaires légers. Elle ne donne ni compatibilité véhicule, ni référence, ni prix. Les pages archivées sont en anglais, sauf une notice Renault : elles parlent de « transmission oil filter ».

Voir aussi : [[filtre-a-huile]] (moteur), [[filtre-a-air]], [[filtre-a-carburant]], [[filtre-d-habitacle]].

## Rôle technique

**Garder l'huile propre.** Avec le temps, l'huile de la boîte se charge de particules d'usure. Selon MANN-FILTER, l'usure produit de fines particules métalliques qui contaminent l'huile ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)) ; selon febi, dans une boîte automatique, ces particules viennent des embrayages à friction et doivent être filtrées ([febi, filtration](https://www.febi.com/car/filtration)). MAHLE montre un filtre de boîte automatique chargé de résidus d'abrasion et de matières en suspension ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)). Le filtre retient ces particules ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, filtration](https://www.febi.com/car/filtration)).

**Préserver le passage des rapports.** Trois fabricants relient une huile de boîte encrassée à des passages de rapports dégradés : passages rudes pour MANN-FILTER, problèmes au passage des rapports pour febi, à-coups pour MAHLE ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, filtration](https://www.febi.com/car/filtration), [MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)). MAHLE en décrit le mécanisme : les particules empêchent une liaison par friction propre dans l'embrayage à lamelles ; le film d'huile entre les disques se rompt trop tard, et l'embrayage se ferme brusquement au lieu de se fermer en douceur ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)). Cette explication ne repose que sur MAHLE : elle est à confirmer par le département 11.

**Protéger la boîte dans la durée.** MANN-FILTER associe une huile sale à une usure prématurée ; febi relie la propreté de l'huile à la durabilité de la boîte ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, filtration](https://www.febi.com/car/filtration)). MANN-FILTER ajoute le risque d'une panne de boîte coûteuse ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)) : une seule source, à confirmer.

**Ce que fait l'huile.** Selon MANN-FILTER, l'huile de la boîte lubrifie et amortit ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)). Selon ZF, chaque huile est accordée, avec ses additifs, à la boîte à laquelle elle est destinée ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)). Ces deux points ne reposent chacun que sur une source.

## En bref (facettes décisionnelles)

- **Fonction** : garder propre l'huile de la boîte automatique en retenant les particules d'usure.
- **Emplacement** : sur certaines boîtes, le filtre est intégré au carter d'huile (ZF). Les pages archivées ne donnent pas l'emplacement véhicule par véhicule.
- **Signes** : passages de rapports dégradés (à-coups, passages rudes ou lents) ; ce sont les signes d'une huile de boîte encrassée.
- **Choix** : partir du véhicule et du type de boîte ; filtre seul ou kit de vidange.
- **Entretien** : le filtre se remplace avec l'huile de boîte ; aucun intervalle commun n'est retenu ; le document d'entretien du véhicule dit si la boîte demande un entretien périodique (Renault).
- **Sécurité** : opération d'atelier ; sur une boîte hybride, vidange par une personne formée à la haute tension (ZF, à confirmer) ; en cas de message d'alerte de la boîte, suivre la notice du véhicule (Renault, à confirmer).

## Fonctionnement

L'huile de la boîte passe par le filtre, qui retient les particules et laisse circuler une huile propre ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, filtration](https://www.febi.com/car/filtration)). Selon febi, le média filtrant est conçu pour maintenir le débit d'huile alors même que les débris d'usure s'accumulent, et l'efficacité de filtration est réglée sur les exigences de propreté de l'huile de chaque boîte ([febi, filtration](https://www.febi.com/car/filtration)). Ces deux précisions ne reposent que sur febi.

**Des filtres faits pour tenir à chaud et sous charge.** MANN-FILTER dit ses filtres conçus pour travailler sous fortes charges et à haute température ; febi dit tester la résistance du média filtrant face aux charges de débris les plus fortes, à température élevée ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, filtration](https://www.febi.com/car/filtration)).

**Formes de filtre.** Selon MANN-FILTER, il existe trois formes ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)) :

- le filtre plat, en métal ou en plastique, dont le média filtrant est en papier, en non-tissé ou en fibre de verre ;
- le filtre à visser, qui réunit le boîtier et l'élément filtrant en une seule pièce ;
- l'élément filtrant, plissé pour offrir une plus grande surface de filtration.

Selon ZF, suivant le type de boîte, le filtre est une pièce séparée ou fait partie d'un carter d'huile complet en plastique, à filtre intégré ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)). Ces descriptions ne reposent chacune que sur un fabricant : elles sont à confirmer.

**Aimants.** Les kits de vidange de ZF et de MANN-FILTER comprennent des aimants ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)). Les pages archivées n'en décrivent pas le rôle : cette fiche n'en dit pas plus.

**Types de boîte.** MANN-FILTER cite trois types de boîte pour ses filtres : automatique, à double embrayage et à variation continue ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)). ZF propose des kits de vidange pour ses propres boîtes automatiques et pour celles d'autres marques ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)).

## Symptômes & diagnostic

Les signes donnés par les pages archivées sont ceux d'une huile de boîte encrassée. MAHLE les rattache aussi à l'état du filtre, qu'il montre chargé de particules ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)).

**Passages de rapports dégradés.** C'est le seul signe cité par plusieurs fabricants :

- des passages rudes ou irréguliers, selon MANN-FILTER ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)) ;
- des à-coups, selon MAHLE, qui les explique par l'état de l'huile et du filtre ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)) ;
- des problèmes au passage des rapports, selon febi ([febi, filtration](https://www.febi.com/car/filtration)) ;
- des passages devenus lents, que MANN-FILTER donne comme une raison de contrôler le filtre ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)).

**Ce que ces signes ne disent pas.** Les pages archivées ne donnent pas de contrôle propre au filtre : elles relient ces signes à l'état de l'huile de la boîte. Pour le diagnostic, ZF dit offrir aux ateliers une expertise allant du diagnostic à la pose d'une boîte de remplacement ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)).

**Message d'alerte au tableau de bord.** Les notices archivées ne relient aucun message d'alerte de la boîte au filtre. La conduite à tenir figure dans la notice du véhicule : voir les précautions de la section Entretien.

## Critères de choix selon le véhicule

**Partir du véhicule et de sa boîte.** Chaque filtre est adapté à son type de boîte : forme, média filtrant et matériau du boîtier, selon MANN-FILTER ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)). ZF accorde ses kits de vidange au type de boîte ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)) ; febi dit que chacun de ses filtres de boîte répond aux exigences propres à son application ([febi, filtration](https://www.febi.com/car/filtration)). La référence se choisit donc à partir du véhicule et du type de boîte. Cette fiche n'affirme aucune compatibilité véhicule.

**Filtre seul ou kit de vidange.** Trois fabricants proposent des kits qui réunissent les pièces de l'opération ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). Leur contenu dépend de la boîte ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)) :

| Pièce du kit | ZF | MANN-FILTER | febi |
|---|---|---|---|
| Filtre | oui | oui | oui |
| Joints | joint de carter d'huile | joints et joints toriques | oui |
| Aimants | oui | oui | non cités |
| Visserie | vis en métal et en plastique | vis de fixation, bouchons de vidange | non citée |
| Carter d'huile | carter complet à filtre intégré, selon la boîte | cité parmi les pièces possibles | non cité |
| Huile | en option | non citée | quantité exacte comprise |

**Huile de boîte.** Selon ZF, l'huile se choisit d'après la boîte, dans la liste de lubrifiants du fabricant ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)). febi joint à ses kits la quantité exacte d'huile ([febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). Cette fiche ne donne aucune spécification d'huile ni aucun volume : les pages archivées n'en donnent pas qui vaille pour tous les véhicules.

**Kits propres à un véhicule.** MANN-FILTER décrit ses kits pour voitures comme propres à chaque véhicule et réservés à l'Europe ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)).

## Entretien & bonnes pratiques

**Quand le remplacer.** Le filtre se remplace avec l'huile de la boîte : ZF parle de vidange avec remplacement du filtre, MANN-FILTER de remplacement de l'huile et du filtre, febi d'entretien « huile et filtre » ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). Aucun intervalle kilométrique n'est retenu ici. Une seule page en recommande un, celle de MANN-FILTER, et cette fiche ne reproduit pas un chiffre porté par une seule source ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)).

**Pièce « à vie » ou entretien périodique.** Selon MANN-FILTER, les filtres de boîte des voitures sont souvent traités comme des pièces à vie, alors que le fabricant recommande de les contrôler ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)). Les notices Renault renvoient au document d'entretien du véhicule, ou à un représentant de la marque, pour savoir si la boîte automatique demande un entretien périodique ([Renault, notice Arkana](https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14), [Renault, notice Megane Sedan](https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1)). Le document d'entretien du véhicule fait donc foi.

**Signes qui avancent l'échéance.** MANN-FILTER recommande un contrôle dès que les passages de rapports deviennent lents ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)) ; pour MAHLE, des à-coups indiquent qu'il est temps de vidanger la boîte ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)).

**Une opération d'atelier.** Les pages archivées des fabricants s'adressent à des ateliers, et deux d'entre elles soulignent la difficulté de l'opération : selon MAHLE, la plupart des boîtes automatiques ne sont pas faciles à entretenir ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)) ; selon febi, beaucoup d'ateliers jugent cet entretien trop complexe, trop long ou difficile à organiser ([febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). Aucune page archivée ne décrit une méthode pour un particulier. Cette fiche ne donne donc ni procédure, ni couple de serrage, ni volume d'huile, ni température.

**Ce que décrit MAHLE.** MAHLE présente une station de service raccordée à la boîte par des adaptateurs, une fois les conduites débranchées. L'appareil reconnaît le sens de circulation de l'huile et guide l'opérateur étape par étape, moteur en marche. Vers la fin du rinçage, l'huile neuve et l'huile qui sort prennent la même couleur : pour MAHLE, c'est le signe que les impuretés ont été évacuées ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)). MAHLE cite les couples de serrage parmi les données qu'il fournit à l'atelier, sans en donner la valeur sur cette page. Cette description ne repose que sur MAHLE et vaut pour son appareil.

**Autres cas d'emploi d'un kit.** Selon ZF, ses kits servent aussi lors d'un défaut d'étanchéité du carter d'huile, du boîtier ou du refroidisseur d'huile, et lors du remplacement du convertisseur de couple ou de la mécatronique ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)).

**Précautions.** Elles reposent chacune sur un seul éditeur : elles sont à confirmer par le département 11.

- **Boîte hybride.** Selon ZF, sur les boîtes hybrides que son catalogue signale, la vidange ne doit être faite que par une personne formée à la haute tension ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)).
- **Message « Boîte vitesses à contrôler »** (« Check gearbox » dans la notice en anglais). Selon les notices Renault de l'Arkana et de la Megane Sedan, ce message signale une défaillance : il faut consulter au plus tôt un représentant de la marque ([Renault, notice Arkana](https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14), [Renault, notice Megane Sedan](https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1)).
- **Message « Boîte vitesses surchauffe »** (« Gearbox overheating »). Selon les mêmes notices, il faut s'arrêter dès que possible, laisser refroidir la boîte et attendre que le message disparaisse ([Renault, notice Arkana](https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14), [Renault, notice Megane Sedan](https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1)).
- **Pas d'ajout d'huile sans raison.** Selon les mêmes notices, si la boîte ne demande pas d'entretien périodique, il ne faut pas ajouter d'huile ([Renault, notice Arkana](https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14), [Renault, notice Megane Sedan](https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1)).

Les trois dernières consignes concernent la boîte de vitesses, pas le filtre : aucune page archivée ne relie ces messages au filtre. Elles valent pour les modèles Renault cités ; pour un autre véhicule, sa propre notice fait foi.

## Marques & qualité

Cette fiche ne classe pas les marques : aucune page archivée ne compare les fabricants entre eux.

**Ce que chaque fabricant dit de ses pièces.** ZF dit ses composants de qualité d'origine ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)) ; febi parle de filtres et de joints conformes à l'origine ([febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)) ; MANN-FILTER parle de filtres de qualité d'origine ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)). Ce sont les présentations des fabricants eux-mêmes, pas un classement.

**Gammes décrites par les pages archivées.**

- MANN-FILTER : éléments filtrants, filtres à visser, filtres plats et kits d'entretien pour les boîtes automatiques des voitures ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)).
- ZF : kits de vidange pour ses boîtes automatiques et pour des boîtes d'autres marques, huile de boîte ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)).
- febi : filtres de boîte, et kits qui réunissent filtre, joints et huile ([febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi), [febi, filtration](https://www.febi.com/car/filtration)).
- MAHLE : kit de filtre proposé avec sa station de vidange ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)).

**Le critère vérifiable.** La correspondance entre le filtre et la boîte du véhicule est le seul critère commun aux pages archivées ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [febi, filtration](https://www.febi.com/car/filtration)). febi ajoute que chaque filtre est prévu pour la durée de service de son application ([febi, filtration](https://www.febi.com/car/filtration)).

## FAQ

### Quand changer le filtre de boîte automatique ?

En même temps que l'huile de la boîte ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). Aucun intervalle commun à tous les véhicules n'est retenu : le document d'entretien du véhicule dit si la boîte demande un entretien périodique ([Renault, notice Arkana](https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14), [Renault, notice Megane Sedan](https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1)). MANN-FILTER recommande un contrôle à un kilométrage que cette fiche ne reproduit pas, faute d'une seconde source, ou dès que les passages de rapports deviennent lents ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)).

### Le filtre de boîte automatique est-il prévu pour durer toute la vie du véhicule ?

Selon MANN-FILTER, ces filtres sont souvent traités comme des pièces à vie sur les voitures, mais le fabricant recommande de les contrôler ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html)). Les notices Renault envisagent le cas d'une boîte qui ne demande pas d'entretien périodique, et renvoient au document d'entretien du véhicule pour le savoir ([Renault, notice Arkana](https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14), [Renault, notice Megane Sedan](https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1)).

### Comment savoir si le filtre de boîte automatique est encrassé ?

Les pages archivées ne donnent pas de contrôle propre au filtre. Les fabricants citent des passages de rapports dégradés : rudes, lents ou avec des à-coups ([MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops), [febi, filtration](https://www.febi.com/car/filtration)). Ce sont les signes d'une huile de boîte encrassée.

### Peut-on changer le filtre de boîte automatique soi-même ?

Les pages archivées décrivent une opération d'atelier, que MAHLE et febi disent difficile ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). Aucune ne donne de méthode pour un particulier, et cette fiche n'en donne pas. Sur une boîte hybride, ZF réserve la vidange à une personne formée à la haute tension ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)).

### Quelle huile utiliser lors du remplacement du filtre ?

Celle qui est prévue pour la boîte. Selon ZF, chaque huile est accordée à une boîte donnée et se choisit dans la liste de lubrifiants du fabricant ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)). Certains kits comprennent l'huile, en quantité exacte chez febi, en option chez ZF ([febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi), [ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/)). Cette fiche ne donne aucune spécification d'huile.

### Que contient un kit de vidange de boîte automatique ?

Le filtre et les joints dans les trois gammes décrites ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). S'y ajoutent, selon la boîte, des aimants et de la visserie chez ZF et MANN-FILTER, un carter d'huile, et parfois l'huile ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)).

### Faut-il remplacer le filtre à chaque vidange de la boîte ?

Les fabricants présentent les deux opérations ensemble : vidange avec remplacement du filtre chez ZF, remplacement de l'huile et du filtre chez MANN-FILTER, entretien « huile et filtre » chez febi ([ZF](https://aftermarket.zf.com/us/aftermarket-portal/our-portfolio/passenger-cars/products/oil-oil-change-kits/), [MANN-FILTER](https://www.mann-filter.com/en/parts/special-applications/transmission-oil-filters.html), [febi, kits](https://www.febi.com/info/news/a-service-often-overlooked-now-made-simple-with-febi)). MAHLE propose un kit de filtre avec son service de vidange ([MAHLE](https://workshop-heroes.mahle.com/en/article/transmission-oil-service-for-workshops)).

### Que faire si un message d'alerte de la boîte s'affiche au tableau de bord ?

Suivre la notice du véhicule. Les notices Renault de l'Arkana et de la Megane Sedan demandent de consulter au plus tôt un représentant de la marque pour le message « Boîte vitesses à contrôler », et de s'arrêter dès que possible pour laisser refroidir la boîte pour le message « Boîte vitesses surchauffe » ([Renault, notice Arkana](https://www.user-manual.renault.com/fr/content/xjlph2/chapitre-2-la-conduite/boite-de-vitesses-automatique-levier-mecanique-14), [Renault, notice Megane Sedan](https://www.user-manual.renault.com/en/gear-control/automatic-gearbox-1)). Ces messages concernent la boîte, pas le filtre ; ces consignes reposent sur un seul éditeur et sont à confirmer par le département 11.

## Provenance & qualité

**Historique.** Fiche nouvelle, proposée le **2026-12-22** (mandat KT, lot Filtres) : il n'existe pas de fiche promue pour cette gamme. Chaque affirmation est rattachée à une page archivée dans RAW : sept pages de cinq éditeurs (MANN-FILTER, ZF, MAHLE, febi pour deux pages, Renault pour deux notices), toutes sous `sources/auto-captures/filtre-de-boite-auto/`. Ces sept pages sont archivées par la PR RAW n° 95, non fusionnée à cette date ; leurs entrées au catalogue des sources sont en `to_capture` et leur activation relève de l'owner.

**Identité.** `pg_id: 416` (mandat KT et page servie `/pieces/filtre-de-boite-auto-416.html`), famille `filtration` : la page servie range la gamme dans la famille Filtres.

**Règle de décompte.** Un fait de diagnostic ou de sécurité est retenu quand deux éditeurs indépendants le portent. Les deux pages febi comptent pour un éditeur, les deux notices Renault aussi. Un fait porté par un seul éditeur est attribué (« selon … ») et marqué à confirmer ; un chiffre porté par un seul éditeur reste hors du texte.

**Affirmations des pages servies, statut au 2026-12-22.**

| Affirmation servie aujourd'hui (page pièces, page conseils) | Où dans la fiche | Preuve archivée | Statut au 2026-12-22 |
|---|---|---|---|
| Le filtre retient les impuretés de l'huile de la boîte | Définition, Rôle technique | MANN-FILTER, febi, MAHLE | retenu |
| Le filtre se remplace lors de la vidange de la boîte | Entretien | ZF, MANN-FILTER, febi | retenu ; « jamais seul » n'est pas repris |
| Intervalle de remplacement en kilomètres | — | MANN-FILTER seul, pour un contrôle | **retiré** : chiffre porté par une seule source |
| Fourchette de prix, budget, temps de main-d'œuvre | — | aucune | **retiré** |
| Passages de rapports brutaux | Symptômes | MANN-FILTER, MAHLE, febi | retenu, reformulé |
| Vibrations, patinage, huile brunie ou odeur de brûlé, alerte de température avec arrêt immédiat | — | aucune pour le filtre | **retiré** ; les messages d'alerte de la boîte sont traités d'après les notices Renault |
| Types de filtre : crépine métallique réutilisable, papier ou feutre, filtre intégré au carter | Fonctionnement | MANN-FILTER, ZF | **reformulé** et attribué ; « réutilisable » et « feutre » retirés |
| Emplacement dans le carter de la boîte, organes protégés nommés | En bref, Fonctionnement | ZF | **reformulé** : filtre intégré au carter d'huile sur certaines boîtes ; les organes nommés sont retirés |
| Procédure de dépose et de repose, couples de serrage, volumes, températures, contrôle du niveau | — | aucune | **retiré** : aucune page archivée ne décrit de méthode |
| Huiles et spécifications nommées | Critères de choix | ZF, pour le principe seul | **reformulé** : l'huile se choisit d'après la boîte ; aucun nom repris |
| Marques rangées par niveau de qualité | Marques & qualité | aucune | **retiré** : la fiche ne classe pas les marques |
| Opération déconseillée aux débutants | Entretien | MAHLE, febi | **reformulé** : opération d'atelier, jugée difficile |
| Outil de diagnostic nécessaire après la vidange, codes de défaut | — | aucune | **retiré** |
| Dommage irréversible de la boîte | Rôle technique | MANN-FILTER seul | **reformulé** : risque de panne coûteuse, attribué, à confirmer |
| Filtres à air, à carburant et à huile « souvent remplacés en même temps » | — | aucune | **retiré** ; les liens vers les fiches de la famille sont conservés |
| Type de volant moteur parmi les critères de choix | — | aucune | **retiré** : aucune page archivée ne lie ce critère au filtre |

**À confirmer par le département 11.**

- Le mécanisme des à-coups décrit par MAHLE (film d'huile, fermeture brusque de l'embrayage).
- Le risque de panne coûteuse et le statut de pièce « à vie », selon MANN-FILTER.
- Les formes de filtre selon MANN-FILTER et le filtre intégré au carter selon ZF.
- Les types de boîte cités par MANN-FILTER.
- La précaution de ZF sur la vidange des boîtes hybrides.
- Les trois consignes des notices Renault (deux messages d'alerte, ajout d'huile).

**Relation de diagnostic.** Aucune relation structurée n'est déclarée : la liste canonique des symptômes (`exports/diag-canon-slugs.json`) n'a pas d'entrée propre à la boîte automatique. Deux entrées voisines existent, `craquement_passage_vitesse` et `difficulte_passage_vitesses` ; cette fiche ne s'y rattache pas, parce qu'aucune page archivée ne parle de craquement et que la seconde entrée est rangée sous l'embrayage. Le choix (rattacher, créer une entrée, ou laisser sans relation) est remis au département 11.

**Questions des internautes sans réponse sourcée.**

- « quand changer filtre boîte automatique » (suggestion de saisie Google.fr relevée le 2026-11-23) : la réponse est donnée sans chiffre, aucun intervalle n'étant porté par deux éditeurs.
- Où se trouve le filtre sur un véhicule donné : aucune page archivée ne le dit.
- Quelle quantité d'huile, quelle spécification, quels couples de serrage : aucune valeur commune dans les pages archivées.

**Non repris.**

- Le kilométrage de contrôle recommandé par MANN-FILTER et le kilométrage du filtre montré par MAHLE : une seule source chacun.
- Les listes de boîtes et les exemples de véhicules de la page ZF : ce ne sont pas des compatibilités vérifiées.
- Le filtre hydraulique de coupleur décrit par febi : c'est une autre pièce.
- Les filtres pour essieux électriques cités par MANN-FILTER : hors de cette gamme.
- Les conditionnements d'huile de ZF.
- Le fichier recyclé de l'ancienne base de connaissances : il n'est pas une source.
