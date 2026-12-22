---
schema_version: 2.0.0
id: gamme:filtre-a-huile
entity_type: gamme
slug: filtre-a-huile
title: Filtre à huile
aliases:
- filtres à huile
- filtre huile
- cartouche de filtre à huile
lang: fr
created_at: '2026-05-27'
updated_at: '2026-12-22'
truth_level: L2
source_refs:
- kind: raw
  path: sources/auto-captures/filtre-a-huile/filtron-eu-wl-filtre-a-huile-clapets-b8431d6f.md
  cid: sha256:809c3efd864a3be850c5e63ba2d400064b61dcd4090342b171d45ceba11c0178
  captured_at: '2026-09-13'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/mahle-aftermarket-com-wl-filtre-a-huile-conception-media-fa488c04.md
  cid: sha256:8358e439faddebc32395175c9fb161ee7d9abce755ead940aeadb7b6ddc5f589
  captured_at: '2026-09-13'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/user-manual-renault-com-wl-filtre-a-huile-alerte-pression-re-a64b110a.md
  cid: sha256:fc3dc89072596e51a15b1520f44c9b74f8180379a0eeb957ebb5de0fa2349235
  captured_at: '2026-09-14'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/filtron-eu-wl-filtre-a-huile-remplacement-filtron-20261115-dd585111.md
  cid: sha256:e9affa25f0e08698bc6cc72d5d609769c44f9c1942ba9c704cd323ed60677e61
  captured_at: '2026-11-15'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/filtron-eu-wl-filtre-a-huile-voyant-filtron-20261115-0d3695aa.md
  cid: sha256:d625abd8d883cc3e553ee96d9c9904d34e6545a8bb0ed14781d5b2b87a2974e6
  captured_at: '2026-11-15'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/mpulse-mahle-com-wl-filtre-a-huile-joint-mahle-20261115-775d5e06.md
  cid: sha256:59e94cef5d548b4759a9e5b8834ee0431442466fcb04e30e268e42dca295bb41
  captured_at: '2026-11-15'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/user-manual-renault-com-wl-filtre-a-huile-niveau-captur2-ren-a1fff257.md
  cid: sha256:e49866bfd1729d3ccc2139853834cf69d84c10153780335f82fb632bc08f42c2
  captured_at: '2026-11-17'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/user-manual-renault-com-wl-filtre-a-huile-niveau-talisman-re-5c4ca1a2.md
  cid: sha256:a1cf9911981e258c9ea6bd3ece257659331ee053dc9fc26e0314cb14c9e8f9e2
  captured_at: '2026-11-17'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/nissan-fr-wl-filtre-a-huile-remplacement-nissan-20261117-df2a1e98.md
  cid: sha256:ecb223178180d4c89b5bdc959819852a6cc1ab37b1cb758c6ab1c80aba8cc509
  captured_at: '2026-11-17'
  confidence: high
- kind: raw
  path: sources/auto-captures/filtre-a-huile/ownersmanual-kia-com-wl-filtre-a-huile-entretien-kia-2026111-40cc5209.md
  cid: sha256:6b8396bcd55a180b5824023df8cd43c64290db245e7487d501a2161a4b7bab32
  captured_at: '2026-11-17'
  confidence: high
- kind: external_url
  url: https://filtron.eu/en/insights/filter-guide/spin-on-oil-filter-valves.html
  captured_at: '2026-09-13'
- kind: external_url
  url: https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/
  captured_at: '2026-09-13'
- kind: external_url
  url: https://www.user-manual.renault.com/fr/chapitre1-faites-connaissance-avec-votre-v%C3%A9hicule/temoins-lumineux
  captured_at: '2026-09-14'
provenance:
  ingested_by: skill:wiki-proposal-writer
  promoted_from: proposals/filtre-a-huile.md
  promoted_at: '2026-09-30T22:42:35+00:00'
review_status: proposed
review_notes: 'Révisée le 2026-12-22 (complément HE-29, session Claude Code autrice de la proposition, sous le skill automecanik-digital-intelligence, pour le département 06) après la troisième relecture de sens indépendante (LD, autre session, verdict FAIL). Méthode de ce tour : chaque phrase est ramenée au passage de sa capture archivée et activée dans RAW, ou retirée ; les procédures de Filtron, de la notice Nissan Juke et de MAHLE sont données séparément, dans leur ordre, au lieu d''une procédure fusionnée. Retirés : tout passage qui ne reposait que sur l''index de sources du 2026-12-11 (FRAM, ADEME, ministère de la Transition écologique, notice Kia sur la vidange), les forfaits Renault et Dacia, la règle de choix par le catalogue, la fragilisation du média. Les trois références external_url désignent les mêmes pages que trois références raw, comme dans le canon (même document, pas une source indépendante). Règle de comptage : Filtron et MAHLE sont deux fabricants de filtres ; Renault et Nissan forment un seul groupe (Alliance Renault-Nissan) ; une précaution portée par une seule source ou un seul groupe reste dans le texte, attribuée, « à confirmer par le département 11 » (P52). truth_level L2 conservé (canon L2) : le corps repose sur dix pages archivées et activées. no_disputed_claims reste true : les divergences entre sources sont déclarées et attribuées sans être tranchées (point « Divergences déclarées » de la section Entretien) ; à trancher par Marwane. Aucune valeur chiffrée nouvelle (rotation, couple, délai, intervalle, seuil). Aucune promotion n''est demandée ; une nouvelle relecture de sens par une autre session, de modèles différents de l''auteur, est attendue. Historique : révision du 2026-09-30 (trois pages archivées), proposition du 2026-12-11 (index de sources RAW), recalage du 2026-12-20 (neuf pages archivées et activées), révisions HE-27 et HE-28 du 2026-12-22.'
no_disputed_claims: true
confidence_score: 0.96
exportable:
  rag: false
  seo: true
  support: false
target_classes:
- KB_Knowledge
- KB_Catalog
diagnostic_relations:
- symptom_slug: voyant_huile
  system_slug: filtration
  relation_to_part: possible_cause
  part_role: 'cause possible non établie — selon Filtron, après remplacement, à niveau correct, un filtre inadapté ou insuffisant, ou rempli après péremption, figure parmi les causes d''un témoin resté allumé ; selon MAHLE (OC 593/3, /4), une bague collée peut causer fuites et témoin allumé.'
  evidence:
    confidence: low
    source_policy: manual_review
    reviewed: false
    diagnostic_safe: false
  sources:
  - filtron_oem_voyant_pression_huile
  - mahle_oem_joint_filtre_huile
entity_data:
  pg_id: 7
  family: filtration
  related_parts:
  - huile-moteur
  - joint-de-vidange-carter
  - filtre-a-air
  - filtre-a-carburant
  - filtre-d-habitacle
  - bouchon-de-vidange
  intents:
  - diagnostic
  - achat
  - entretien
  - compatibilite
  vlevel: V4
  kw_top: []
  references: []
  related_gammes:
  - huile-moteur
  - filtre-a-air
  - filtre-a-carburant
  - filtre-d-habitacle
  - bouchon-de-vidange
  commerce_intent:
  - entretien_preventif
  - remplacement_piece
  - diagnostic_avant_achat
  maintenance:
    educational_advice: Selon MAHLE, remplacer le filtre à huile aux échéances d'entretien
      fixées par le constructeur du véhicule ; un filtre de qualité ne peut fonctionner
      correctement que s'il a été monté correctement.
    related_pages:
    - huile-moteur
    - filtre-a-air
  decision_brief:
    function_oneliner: 'Selon MAHLE, ses filtres à huile empêchent de façon fiable les impuretés d''entrer dans le circuit de lubrification.'
    selection_criteria_top:
    - 'Selon MAHLE, filtre vissé (changé en entier) ou cartouche (seul l''élément filtrant est renouvelé).'
    - 'Selon MAHLE, même aspect ne veut pas dire même intérieur (clapets, filetage, média).'
    - 'Selon MAHLE, remplacement aux échéances d''entretien fixées par le constructeur du véhicule.'
    compatibility_summary: 'Selon MAHLE, beaucoup de filtres se ressemblent mais sont très différents à l''intérieur selon le moteur (clapet anti-retour, filetage, pression d''ouverture du by-pass, média, finesse de filtration).'
    source_kind: web_research_oe
    cross_check_status: SOURCED_OE
  editorial:
    function:
      content_md: 'Selon MAHLE, ses filtres à huile empêchent de façon fiable les impuretés d''entrer dans le circuit de lubrification et préservent la qualité de l''huile ainsi que les performances et le rendement du moteur.'
      source_ids:
      - oem:mahle_oem_conception_filtre_huile
      truth_level: sourced
    variants:
      content_md: 'MAHLE décrit deux formes. Filtre vissé : selon MAHLE, le boîtier et l''élément filtrant forment un seul bloc, qui se change en entier ; Filtron et la notice Nissan Juke décrivent eux aussi la dépose du filtre usagé et la pose d''un filtre neuf. Cartouche : selon MAHLE, au lieu de remplacer tout le filtre, on ne renouvelle que l''élément filtrant sale (un seul éditeur, à confirmer). Selon Filtron, on peut trouver trois types de clapets dans un filtre vissé, anti-retour, de dérivation (by-pass) et anti-siphon ; leur présence dépend de la conception du filtre, fixée par le constructeur du moteur ou du véhicule.'
      source_ids:
      - oem:mahle_oem_conception_filtre_huile
      - oem:filtron_oem_clapets_filtre_huile
      - oem:filtron_oem_remplacement_filtre_huile
      - oem:nissan_juke2024_remplacement_filtre_huile
      truth_level: sourced
    selection_criteria:
      content_md: 'Selon MAHLE, beaucoup de filtres se ressemblent mais sont très différents à l''intérieur selon le moteur : avec ou sans clapet anti-retour, filetage de raccordement différent, pression d''ouverture du by-pass, média filtrant, finesse de filtration ou surpression admissible. Selon le même fabricant, plus l''intervalle de remplacement est long, plus la qualité du filtre à huile compte.'
      source_ids:
      - oem:mahle_oem_conception_filtre_huile
      truth_level: sourced
    failure_symptoms:
      content_md: 'Un symptôme seul ne désigne pas le filtre à huile : le témoin de pression d''huile a plusieurs causes possibles. Les consignes ci-dessous sont celles de leurs sources ; elles visent des situations différentes. Notice Renault Clio 5 phase 1 : le témoin de pression d''huile s''allume à la mise sous contact ou au démarrage du moteur puis s''éteint après quelques secondes ; s''il s''allume sur route, accompagné du témoin d''arrêt impératif et d''un signal sonore, « arrêtez-vous impérativement et coupez le contact. Vérifiez le niveau d''huile. Si le niveau est normal, cela provient d''une autre cause. Faites appel à un Représentant de la marque. » Pour le témoin d''arrêt impératif, la même notice impose un arrêt impératif et immédiat compatible avec les conditions de circulation : « Arrêtez le moteur et ne le redémarrez pas. » Selon Filtron, après un remplacement du filtre, le témoin s''allume un bref instant parce que le filtre neuf est vide ; s''il ne s''éteint pas au bout d''un moment après le démarrage, couper le moteur immédiatement, contrôler le niveau d''huile et en ajouter si nécessaire ; s''il reste allumé à niveau correct, Filtron cite le capteur de pression, le câble entre le témoin et le capteur, une pompe à huile non remplie d''huile, une conduite obstruée entre la pompe et le carter, une forte usure du moteur, un filtre inadapté ou insuffisant, ou un filtre rempli après sa date de péremption. Selon MAHLE, pour ses filtres OC 593/3 et OC 593/4 (VW 1.2 et 1.4 TSI), une ancienne bague restée collée sur la portée peut faire fuir et allumer le témoin moteur tournant, même si le filtre neuf est correctement vissé. Conduites d''un seul éditeur chacune, à confirmer par le département 11.'
      source_ids:
      - oem:renault_clio5p1_alerte_pression_huile
      - oem:filtron_oem_voyant_pression_huile
      - oem:mahle_oem_joint_filtre_huile
      truth_level: sourced
    quality_tiers:
      content_md: 'MAHLE cite trois caractéristiques importantes de qualité de ses filtres à huile : son papier filtrant MICROSTAR, le clapet de dérivation (by-pass) et le clapet anti-retour. Selon le même fabricant, un filtre de qualité ne peut fonctionner correctement que s''il a été monté correctement.'
      source_ids:
      - oem:mahle_oem_conception_filtre_huile
      truth_level: sourced
    maintenance_interval:
      content_md: 'Selon MAHLE, les filtres sont remplacés aux échéances d''entretien fixées par les constructeurs automobiles. Selon Filtron, le remplacement d''un filtre vissé se fait toujours lors du remplacement de l''huile moteur. Le programme d''entretien du Kia ProCeed 2021 (calendrier pour l''Europe, sauf la Russie) traite l''huile moteur et le filtre à huile dans la même opération et prévoit un calendrier plus rapproché quand le véhicule est utilisé dans les conditions sévères qu''il énumère (une seule source, à confirmer par le département 11). Un filtre gardé trop longtemps peut se colmater : s''il comporte un clapet de dérivation, celui-ci s''ouvre pour continuer d''alimenter le moteur, avec une huile qui n''est plus filtrée (Filtron, MAHLE). Aucune durée ni aucun kilométrage valables pour tous les véhicules ne sont donnés.'
      source_ids:
      - oem:mahle_oem_conception_filtre_huile
      - oem:filtron_oem_remplacement_filtre_huile
      - oem:filtron_oem_clapets_filtre_huile
      - oem:kia_programme_entretien_huile_filtre
      truth_level: sourced
    replacement_guidance:
      content_md: 'Selon MAHLE, un filtre de qualité ne peut fonctionner correctement que s''il a été monté correctement : suivre les instructions du constructeur du véhicule et du fabricant du filtre. Les procédures ci-dessous sont celles de leurs sources, données séparément, pour un filtre vissé ; chacune est à confirmer par le département 11. Avant d''intervenir (un seul groupe d''éditeurs, Alliance Renault-Nissan) : selon la notice Nissan Juke, garer le véhicule sur une surface plane, serrer le frein de stationnement, arrêter le moteur ; selon les notices Renault Captur et Talisman, couper impérativement le contact avant toute intervention dans le compartiment moteur ; selon la notice Captur, le moteur peut être chaud, le motoventilateur peut démarrer à tout moment et la manette d''essuie-vitre doit être en position arrêt (risque de blessure) ; si l''on fait la vidange moteur chaud, attention à ne pas se brûler si l''huile déborde. Selon Filtron : dévisser le bouchon de remplissage ; dévisser les bouchons de vidange, contrôler leur étanchéité et les remplacer s''ils sont endommagés ; déposer le filtre, avec une clé spéciale si nécessaire ; nettoyer la surface d''appui en s''assurant que l''ancien joint a été retiré ; enduire le joint du filtre neuf d''une fine couche d''huile moteur propre, jamais de lubrifiant solide ; visser avec soin en veillant à bien engager le filetage ; sur un moteur turbocompressé, il peut être nécessaire de remplir le filtre d''huile propre avant de le visser (recommandations du constructeur) ; visser jusqu''au contact du joint, puis serrer selon les indications du filtre ou de son emballage, sans visser en force ni dépasser le nombre de tours recommandé ; verser l''huile jusqu''au niveau recommandé et serrer le bouchon de remplissage ; démarrer et s''assurer que le témoin s''est éteint ; arrêter le moteur, vérifier le niveau et compléter ; redémarrer et rechercher des fuites autour du joint du filtre ou des bouchons de vidange. Selon la notice Nissan Juke : vidanger l''huile ; desserrer le filtre avec une clé à filtre à huile, puis le dévisser à la main (selon le moteur, une clé spéciale à douille peut être nécessaire : contacter un concessionnaire ou un atelier qualifié pour plus d''informations) ; essuyer la surface de fixation en retirant toute trace de joint usagé ; appliquer de l''huile moteur neuve sur le joint du filtre neuf ; visser jusqu''à une légère résistance, puis serrer de la valeur que donne la notice ; remplir d''huile ; démarrer et vérifier qu''il n''y a aucune fuite au filtre, corriger si nécessaire ; arrêter le moteur, attendre quelques minutes et vérifier le niveau. Selon MAHLE, pour ses filtres OC 593/3 et OC 593/4 : toujours retirer l''ancienne bague de la portée, enduire les bagues neuves d''huile moteur propre, laisser le temps à l''huile de retourner au carter à la dépose, ne jamais serrer le filtre avec un outil de dépose. Filtron et la notice Nissan Juke donnent des valeurs de serrage différentes : aucune n''est reprise ici, suivre celles du constructeur du véhicule et du fabricant du filtre. Niveau d''huile (notices Renault Captur et Talisman) : utiliser un entonnoir ou protéger l''orifice de remplissage pour éviter tout écoulement sur une pièce chaude ou sensible (risque d''incendie) ; ne jamais dépasser le niveau maximum ; s''il est dépassé, ne pas démarrer le véhicule et faire appel à un représentant de la marque ; bien refermer le bouchon et remettre la jauge (risque d''incendie) ; ne jamais faire tourner le moteur dans un local fermé. Selon Filtron, le filtre et l''huile usagés vont dans des conteneurs spéciaux pour déchets dangereux, jamais dans les ordures ménagères ni en décharge.'
      source_ids:
      - oem:mahle_oem_conception_filtre_huile
      - oem:filtron_oem_remplacement_filtre_huile
      - oem:nissan_juke2024_remplacement_filtre_huile
      - oem:mahle_oem_joint_filtre_huile
      - oem:renault_captur2_niveau_vidange_huile
      - oem:renault_talisman_niveau_huile
      truth_level: sourced
    faq:
      content_md: 'Que remplace-t-on lors de l''entretien ? Un filtre vissé se change en entier ; avec une cartouche, seul l''élément filtrant est renouvelé (MAHLE, à confirmer). Quand remplacer le filtre à huile ? Selon MAHLE, aux échéances d''entretien fixées par le constructeur du véhicule ; selon Filtron, le filtre vissé à chaque remplacement de l''huile moteur ; selon le programme d''entretien du Kia ProCeed 2021, selon un calendrier plus rapproché en conditions d''utilisation sévères (à confirmer). Peut-on choisir un filtre à son apparence ? Selon MAHLE, beaucoup de filtres se ressemblent mais sont très différents à l''intérieur selon le moteur. Le témoin de pression d''huile vient-il du filtre ? Pas forcément : il a plusieurs causes possibles ; suivre la notice du véhicule. Notice Renault Clio 5 phase 1 : s''il s''allume sur route, accompagné du témoin d''arrêt impératif et d''un signal sonore, « arrêtez-vous impérativement et coupez le contact. Vérifiez le niveau d''huile. Si le niveau est normal, cela provient d''une autre cause. Faites appel à un Représentant de la marque. » ; pour le témoin d''arrêt impératif, « Arrêtez le moteur et ne le redémarrez pas. » Selon Filtron, après le remplacement du filtre, s''il ne s''éteint pas au bout d''un moment après le démarrage, couper le moteur immédiatement, contrôler le niveau et ajouter de l''huile si nécessaire ; à niveau correct, Filtron cite plusieurs causes possibles, du capteur à l''usure du moteur, dont un filtre inadapté ou insuffisant. Selon MAHLE, pour ses filtres OC 593/3 et OC 593/4, une ancienne bague restée sur la portée peut faire fuir et allumer le témoin (à confirmer).'
      source_ids:
      - oem:mahle_oem_conception_filtre_huile
      - oem:filtron_oem_remplacement_filtre_huile
      - oem:kia_programme_entretien_huile_filtre
      - oem:renault_clio5p1_alerte_pression_huile
      - oem:filtron_oem_voyant_pression_huile
      - oem:mahle_oem_joint_filtre_huile
      truth_level: sourced
  media:
  - slot: hero
    purpose: illustration gamme
    alt_text: Filtre à huile automobile
    source: db:pieces_gamme.pg_pic
    asset: filtre-a-huile.webp
    license: owned
    status: AVAILABLE
  - slot: function_diagram
    purpose: schéma circuit et clapets (anti-retour, by-pass)
    alt_text: Schéma de fonctionnement d'un filtre à huile
    source: null
    asset: null
    license: null
    status: DEFERRED
revision_of:
  path: wiki/gamme/filtre-a-huile.md
  sha256: 773367f7531a2c35118530fad506092d8567879ecc0e01f4eb9edf098d8e8561
---

## Définition

Le filtre à huile est la pièce du circuit de lubrification du moteur qui retient les impuretés contenues dans l'huile. MAHLE décrit deux formes ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)) :

- **Filtre vissé** — selon MAHLE, le boîtier et l'élément filtrant forment un seul bloc, qui se change en entier ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). Filtron et la notice Nissan Juke décrivent eux aussi la dépose du filtre usagé et la pose d'un filtre neuf ([Filtron, remplacement](https://filtron.eu/en/insights/filter-guide/how-to-change-spin-on-oil-filters.html), [notice Nissan Juke](https://www.nissan.fr/etre-proprietaire-d-une-nissan/manuels-utilisation/manuels/iom/juke/0f16/e0/2024/remplacement-du-filtre-huile-moteur-1.shtml)).
- **Cartouche** — selon MAHLE, au lieu de remplacer tout le filtre, on ne renouvelle que l'élément filtrant sale ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). *(Un seul éditeur archivé : à confirmer ; voir « Faits hérités » plus bas.)*

Voir aussi : [[filtre-a-air]], [[filtre-a-carburant]], [[filtre-d-habitacle]].

## Rôle technique

Selon MAHLE, ses filtres à huile empêchent de façon fiable les impuretés d'entrer dans le circuit de lubrification et préservent la qualité de l'huile ainsi que les performances et le rendement du moteur ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).

## En bref (facettes décisionnelles)

- **Fonction** : selon MAHLE, pour ses filtres, empêcher les impuretés d'entrer dans le circuit de lubrification.
- **Formes** : selon MAHLE, filtre vissé (changé en entier) ou cartouche (seul l'élément filtrant est changé ; à confirmer).
- **Choix** : selon MAHLE, beaucoup de filtres se ressemblent mais sont très différents à l'intérieur selon le moteur.
- **Entretien** : selon MAHLE, remplacer aux échéances d'entretien fixées par le constructeur du véhicule ; selon le programme d'entretien du Kia ProCeed 2021, selon un calendrier plus rapproché en conditions d'utilisation sévères (à confirmer).
- **Témoin de pression d'huile** : suivre la notice du véhicule. Selon la notice Renault Clio 5, s'il s'allume en roulant avec le témoin d'arrêt impératif et un signal sonore : s'arrêter impérativement et couper le contact. Selon Filtron, s'il ne s'éteint pas au bout d'un moment après le démarrage qui suit le remplacement du filtre : couper le moteur immédiatement et contrôler le niveau d'huile.

## Fonctionnement

Selon Filtron, on peut trouver trois types de clapets dans un filtre vissé ; leur présence dépend de la conception du filtre, fixée par le constructeur du moteur ou du véhicule ([Filtron](https://filtron.eu/en/insights/filter-guide/spin-on-oil-filter-valves.html)). MAHLE confirme que des filtres d'aspect identique peuvent différer à l'intérieur, par exemple avec ou sans clapet anti-retour ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). Les clapets décrits ci-dessous n'équipent donc pas tous les filtres.

- **Clapet anti-retour** — le plus souvent une membrane en caoutchouc collée à l'intérieur du couvercle du filtre. Il empêche l'huile de s'échapper du filtre quand le moteur est arrêté. Selon Filtron, il est requis dans un filtre vissé sur le côté ou sur le dessus du bloc moteur ; quand le couvercle du filtre est tourné vers le haut, la gravité remplit sa fonction ([Filtron](https://filtron.eu/en/insights/filter-guide/spin-on-oil-filter-valves.html)).
- **Clapet de dérivation (by-pass)** — quand le filtre en comporte un, il sert quand le filtre est colmaté, par exemple après un trop long délai entre deux remplacements, ou quand l'huile est froide et épaisse. Il s'ouvre sous l'effet de la montée de pression pour laisser passer l'huile : une huile sale vaut mieux pour le moteur que pas d'huile du tout, et un manque de lubrification peut endommager le moteur ([Filtron](https://filtron.eu/en/insights/filter-guide/spin-on-oil-filter-valves.html)). La pression à laquelle il s'ouvre peut différer d'un filtre à l'autre selon le moteur ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).
- **Clapet anti-siphon** — placé du côté de l'huile propre, il empêche lui aussi l'huile de quitter le filtre à l'arrêt. Le filtre reste plein : au démarrage, l'huile arrive vite au moteur, ce qui réduit fortement le frottement à sec ([Filtron](https://filtron.eu/en/insights/filter-guide/spin-on-oil-filter-valves.html)).

> _Aucune valeur de pression d'ouverture du by-pass n'est donnée ici : elle dépend du moteur._

## Symptômes & diagnostic

> Un symptôme seul ne désigne pas le filtre à huile. Le témoin de pression d'huile a plusieurs causes possibles, dont celles que citent les sources ci-dessous. Les consignes ci-dessous sont celles de leurs sources ; elles visent des situations différentes et ne se fondent pas en une seule conduite.

**Notice Renault Clio 5 phase 1** (selon la notice, l'affichage des informations dépend de l'équipement du véhicule et du pays). Témoin de pression d'huile : « Il s'allume à la mise sous contact ou au démarrage du moteur puis s'éteint après quelques secondes. S'il s'allume sur route, accompagné du témoin [d'arrêt impératif] et d'un signal sonore, arrêtez-vous impérativement et coupez le contact. Vérifiez le niveau d'huile. Si le niveau est normal, cela provient d'une autre cause. Faites appel à un Représentant de la marque. » Témoin d'arrêt impératif : « Le témoin [d'arrêt impératif] vous impose, pour votre sécurité, un arrêt impératif et immédiat compatible avec les conditions de circulation. Arrêtez le moteur et ne le redémarrez pas. Faites appel à un Représentant de la marque. » ([notice Renault Clio 5](https://www.user-manual.renault.com/fr/chapitre1-faites-connaissance-avec-votre-v%C3%A9hicule/temoins-lumineux)). Ces consignes sont celles de ce véhicule ; pour un autre véhicule, suivre sa propre notice. *À confirmer par le département 11 (une seule source).*

**Après un remplacement du filtre, selon Filtron.** Si le système fonctionne correctement, le témoin s'allume parce que le filtre neuf est vide un bref instant ; après quelques secondes, l'huile de la rampe de graissage atteint l'intérieur du filtre et le témoin s'éteint. Il peut y avoir un problème si, après le démarrage du moteur, le témoin de basse pression d'huile ne s'éteint pas au bout d'un moment. Dans ce cas, couper le moteur immédiatement et contrôler le niveau d'huile moteur ; ajouter de l'huile si nécessaire. Si le témoin ne s'éteint pas alors que le niveau d'huile est correct, Filtron cite ces causes possibles : capteur de pression d'huile défectueux ; câble endommagé entre le témoin et le capteur ; pompe à huile non remplie d'huile (elle peut avoir pris de l'air) ; obstruction de la conduite qui relie la pompe à huile au carter ; forte usure du moteur (bagues, paliers), donc pression trop basse dans la rampe de graissage. La cause peut aussi tenir à l'état du filtre : résistance à l'écoulement trop élevée due à la pose d'un filtre inadapté ou insuffisant (« incorrect or weak filter ») ; filtre rempli après sa date de péremption (« filling the filter after its expiry date ») ([Filtron, témoin de pression](https://filtron.eu/en/insights/filter-guide/oil-pressure-warning-light-meaning.html)). *À confirmer par le département 11 (une seule source).*

**Après un remplacement, selon MAHLE (filtres OC 593/3 et OC 593/4 des moteurs VW 1.2 et 1.4 TSI).** Pour ces filtres, MAHLE explique que l'ancienne bague d'étanchéité peut rester collée sur la portée ; comme l'huile usagée est noire, elle se voit mal. Des fuites peuvent alors se produire et le témoin de pression d'huile peut s'allumer moteur tournant, même si le filtre neuf est correctement vissé. D'où sa consigne : toujours retirer l'ancienne bague de la portée ([MAHLE, changement du filtre](https://mpulse.mahle.com/en/do-and-get/changing-the-filter.jsp)). *À confirmer par le département 11 (une seule source).*

## Critères de choix selon le véhicule

1. **Vissé ou cartouche** — selon MAHLE, un filtre vissé se change en entier, une cartouche ne remplace que l'élément filtrant ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).
2. **Ne pas se fier à l'apparence** — selon MAHLE, beaucoup de filtres se ressemblent mais sont très différents à l'intérieur selon le moteur : avec ou sans clapet anti-retour, filetage de raccordement différent, pression d'ouverture du by-pass, média filtrant, finesse de filtration ou surpression admissible ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).
3. **Qualité et intervalle** — selon MAHLE, plus l'intervalle de remplacement est long, plus la qualité du filtre à huile compte ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).

## Entretien & bonnes pratiques

- **Quand le remplacer** — selon MAHLE, les filtres sont remplacés aux échéances d'entretien fixées par les constructeurs automobiles ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). Selon Filtron, le remplacement d'un filtre vissé se fait toujours lors du remplacement de l'huile moteur ([Filtron, remplacement](https://filtron.eu/en/insights/filter-guide/how-to-change-spin-on-oil-filters.html)). Le programme d'entretien du Kia ProCeed 2021 (calendrier pour l'Europe, sauf la Russie) traite l'huile moteur et le filtre à huile dans la même opération ([programme d'entretien Kia ProCeed 2021](https://ownersmanual.kia.com/full_webhelp/CD_PROCEED/2021/fr_FR/topics/chapter8_4_1.html)). Cette fiche ne donne pas de durée ni de kilométrage valables pour tous les véhicules.
- **Conditions d'utilisation sévères** — *une seule source, à confirmer par le département 11 :* le programme d'entretien du Kia ProCeed 2021 prévoit, pour l'huile moteur et le filtre à huile, un calendrier plus rapproché quand le véhicule est utilisé dans l'une des conditions qu'il énumère : conduite fréquente sur de courtes distances (le programme fixe des distances selon la température) ; ralenti prolongé du moteur ou conduite à faible vitesse sur de longues distances ; conduite sur routes cahoteuses, poussiéreuses, boueuses, non asphaltées, recouvertes de gravier ou de sel ; conduite dans des zones utilisant du sel ou d'autres matériaux corrosifs ou par temps très froid ; conduite en conditions de poussière forte ; conduite dans une zone à forte circulation ; conduite répétée en côte, en descente ou sur des routes de montagne ; utilisation pour le remorquage ou le camping, et conduite avec chargement sur le toit ; utilisation comme voiture de patrouille, taxi ou autre usage commercial, ou pour le remorquage de véhicules ; conduite fréquente à haute vitesse ou accélération/décélération rapide ; conduite avec arrêts-démarrages fréquents ; utilisation d'une huile moteur qui n'est pas recommandée. Le même programme note : « Étant donné qu'il est normal que de l'huile moteur soit consommée pendant la conduite, le niveau d'huile moteur doit être contrôlé régulièrement » ; « Si l'huile moteur recommandée n'est pas utilisée, remplacez l'huile moteur conformément au calendrier d'entretien dans des conditions d'utilisation extrêmes ». Pour le moteur diesel : « Le niveau d'huile moteur doit être vérifié régulièrement et maintenu correctement. Le fonctionnement avec une quantité insuffisante d'huile peut endommager le moteur » ; son calendrier suppose un carburant conforme à la norme EN590 ou équivalent, sinon l'huile se remplace selon le planning d'utilisation rigoureuse ([programme d'entretien Kia ProCeed 2021](https://ownersmanual.kia.com/full_webhelp/CD_PROCEED/2021/fr_FR/topics/chapter8_4_1.html)). Les seuils et les intervalles chiffrés de ce programme valent pour ce modèle et ne sont pas repris ici.
- **Si l'échéance est dépassée** — un filtre gardé trop longtemps peut se colmater ; s'il comporte un clapet de dérivation, selon sa conception, le by-pass s'ouvre alors pour continuer d'alimenter le moteur, avec une huile qui n'est plus filtrée ([Filtron](https://filtron.eu/en/insights/filter-guide/spin-on-oil-filter-valves.html), [MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).
- **Ce que l'on remplace** — un filtre vissé se change en entier ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/), [Filtron, remplacement](https://filtron.eu/en/insights/filter-guide/how-to-change-spin-on-oil-filters.html)) ; avec une cartouche, seul l'élément filtrant est renouvelé ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).
- **Avant d'intervenir** — *à confirmer par le département 11, un seul groupe d'éditeurs (Alliance Renault-Nissan) :* selon la notice Nissan Juke, garer le véhicule sur une surface plane, serrer le frein de stationnement, arrêter le moteur ([notice Nissan Juke](https://www.nissan.fr/etre-proprietaire-d-une-nissan/manuels-utilisation/manuels/iom/juke/0f16/e0/2024/remplacement-du-filtre-huile-moteur-1.shtml)) ; selon les notices Renault Captur et Talisman, avant toute intervention dans le compartiment moteur, couper impérativement le contact ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change), [notice Renault Talisman](https://www.user-manual.renault.com/en/chapitre4-entretien/niveau-huile-moteur-generalites-0)). Selon la notice Renault Captur, lors d'une intervention à proximité du moteur, celui-ci peut être chaud et le motoventilateur peut démarrer à tout moment ; pendant une intervention dans le compartiment moteur, la manette d'essuie-vitre doit être en position arrêt : risque de blessure ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change)). *À confirmer par le département 11 (une seule source).*
- **Risque de brûlure** — selon la notice Renault Captur, si l'on fait la vidange moteur chaud, attention à ne pas se brûler si l'huile déborde ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change)). *À confirmer par le département 11 (une seule source).*
- **Outillage** — selon Filtron, déposer le filtre vissé à l'aide d'une clé spéciale si nécessaire ([Filtron, remplacement](https://filtron.eu/en/insights/filter-guide/how-to-change-spin-on-oil-filters.html)). Selon la notice Nissan Juke, desserrer le filtre à l'aide d'une clé à filtre à huile, puis le dévisser à la main ; selon le type de moteur, une clé spéciale à douille peut être nécessaire : contacter un concessionnaire NISSAN ou un atelier qualifié pour plus d'informations ([notice Nissan Juke](https://www.nissan.fr/etre-proprietaire-d-une-nissan/manuels-utilisation/manuels/iom/juke/0f16/e0/2024/remplacement-du-filtre-huile-moteur-1.shtml)).
- **Montage** — selon MAHLE, un filtre de qualité ne peut fonctionner correctement que s'il a été monté correctement ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). Suivre les instructions du constructeur du véhicule et du fabricant du filtre. Les procédures ci-dessous sont celles de leurs sources, données séparément et dans leur ordre ; elles valent pour un filtre vissé. Pour une cartouche, suivre la notice du véhicule et celle du fabricant du filtre.
  - **Selon Filtron (d'après le bulletin technique 93-3R1 du Filter Manufacturers Council)** — *précautions d'un seul éditeur, à confirmer par le département 11* : ouvrir le capot et dévisser le bouchon de remplissage d'huile ; le poser sur le couvercle du filtre à air ou sur une autre surface plane (il rappelle qu'aucune huile neuve n'a encore été versée). Dévisser le ou les bouchons de vidange ; contrôler l'état de leur étanchéité et les remplacer par des neufs s'ils sont endommagés. Déposer le filtre, avec une clé spéciale si nécessaire. Nettoyer la surface du filtre en appui sur le carter moteur en s'assurant que l'ancien joint a été retiré. Enduire la face supérieure du joint du filtre neuf d'une fine couche d'huile moteur propre ; ne jamais utiliser de lubrifiant solide pour cela. Visser avec soin le filtre neuf sur le moteur, en veillant particulièrement à bien engager le filetage. Sur un moteur turbocompressé, il peut être nécessaire de remplir le filtre d'huile propre avant de le visser : consulter à ce sujet les recommandations du constructeur. Visser jusqu'à ce que le joint touche le carter moteur, puis serrer selon les indications portées sur le filtre ou son emballage ; ne pas visser en force et ne pas dépasser le nombre de tours recommandé. Verser de l'huile propre jusqu'au niveau recommandé par le constructeur et serrer le bouchon de remplissage. Démarrer le moteur et s'assurer que le témoin de pression d'huile s'est éteint, ou que la pression a atteint son niveau normal au manomètre si le véhicule en est équipé. Arrêter le moteur et vérifier que le niveau d'huile se trouve dans la plage recommandée par le constructeur ; compléter jusqu'au niveau requis. Redémarrer le moteur et rechercher des fuites autour du joint du filtre ou des bouchons de vidange. Arrêter le moteur et refermer le capot ([Filtron, remplacement](https://filtron.eu/en/insights/filter-guide/how-to-change-spin-on-oil-filters.html)).
  - **Selon la notice Nissan Juke 2024** — *à confirmer par le département 11* : garer le véhicule sur une surface plane et serrer le frein de stationnement ; arrêter le moteur ; vidanger l'huile moteur selon la procédure appropriée ; desserrer le filtre avec une clé à filtre à huile, puis le dévisser à la main ; essuyer la surface de fixation avec un chiffon propre, en veillant à retirer toute trace de joint usagé ; appliquer de l'huile moteur neuve sur le joint du filtre neuf ; visser le filtre jusqu'à sentir une légère résistance, puis serrer de la valeur que donne la notice ; remplir d'huile moteur ; démarrer le moteur et vérifier qu'il n'y a aucune fuite au niveau du filtre, corriger le problème si nécessaire ; arrêter le moteur, attendre quelques minutes et vérifier le niveau d'huile selon la procédure appropriée ([notice Nissan Juke](https://www.nissan.fr/etre-proprietaire-d-une-nissan/manuels-utilisation/manuels/iom/juke/0f16/e0/2024/remplacement-du-filtre-huile-moteur-1.shtml)).
  - **Selon MAHLE, pour ses filtres OC 593/3 et OC 593/4 (VW 1.2 et 1.4 TSI)** — *à confirmer par le département 11* : changer le filtre, c'est changer les joints. Toujours retirer l'ancienne bague d'étanchéité de la portée, et enduire chaque fois les bagues neuves d'huile moteur propre avant de les monter. À la dépose, l'huile restée dans le filtre et la portée retourne au carter : cela prend du temps ; si l'on va trop vite, l'huile usagée peut déborder de la portée et salir. Ne jamais serrer le filtre avec un outil de dépose, qui ne sert qu'à le déposer : un serrage excessif peut endommager la surface et faire fuir le filtre ([MAHLE, changement du filtre](https://mpulse.mahle.com/en/do-and-get/changing-the-filter.jsp)).
- **Niveau d'huile, selon les notices Renault Captur et Talisman** — *un seul groupe d'éditeurs (Renault), à confirmer par le département 11* :
  - Appoint (Captur) : véhicule sur sol horizontal, moteur froid (par exemple avant le premier démarrage de la journée) ; après l'appoint, attendre le temps indiqué par la notice pour que l'huile s'écoule dans le moteur, puis contrôler le niveau à la jauge ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change)).
  - Lecture (Talisman) : sur sol horizontal et après un arrêt prolongé du moteur ; une fois le niveau lu, enfoncer la jauge jusqu'en butée ou visser complètement le bouchon-jauge ([notice Renault Talisman](https://www.user-manual.renault.com/en/chapitre4-entretien/niveau-huile-moteur-generalites-0)).
  - Utiliser un entonnoir ou protéger la zone de l'orifice de remplissage pour éviter tout écoulement d'huile moteur sur une pièce chaude du compartiment moteur ou sur une pièce sensible (composants électriques, par exemple) : risque d'incendie ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change), [notice Renault Talisman](https://www.user-manual.renault.com/en/chapitre4-entretien/niveau-huile-moteur-generalites-0)).
  - Ne jamais dépasser le niveau maximum : risque d'endommagement du moteur et du système antipollution (Captur) ou du catalyseur (Talisman). Si le niveau dépasse le maximum, ne pas démarrer le véhicule et faire appel à un représentant de la marque ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change), [notice Renault Talisman](https://www.user-manual.renault.com/en/chapitre4-entretien/niveau-huile-moteur-generalites-0)).
  - Ne pas oublier de bien refermer le bouchon et de remettre la jauge pour éviter les projections d'huile sur les pièces chaudes du moteur : risque d'incendie ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change)).
  - Consulter aussitôt un représentant de la marque en cas de baisse anormale ou répétée d'un niveau ; ne jamais faire tourner le moteur dans un local fermé : les gaz d'échappement sont toxiques ([notice Renault Captur](https://www.user-manual.renault.com/en/section-4-maintenance/engine-oil-level-topping-filling-oil-change)).
- **Huile et filtre usagés** — selon Filtron, le filtre déposé et l'huile usagée vont dans des conteneurs spéciaux pour déchets dangereux et s'éliminent dans le respect de l'environnement ; ni le filtre ni l'huile usagés ne vont dans les conteneurs à ordures ménagères ni en décharge ([Filtron, remplacement](https://filtron.eu/en/insights/filter-guide/how-to-change-spin-on-oil-filters.html)). *À confirmer par le département 11 (une seule source).*
- **Divergences déclarées** — les sources ne disent pas toutes la même chose ; la fiche les rapporte sans trancher. (1) Témoin de pression d'huile : la notice Renault Clio 5 traite un allumage en roulant, Filtron un témoin qui ne s'éteint pas après le remplacement du filtre ; ce sont deux situations et deux conduites distinctes (voir « Symptômes & diagnostic »). (2) Valeurs : Filtron (indications du filtre ou de l'emballage) et la notice Nissan Juke donnent des valeurs de serrage différentes ; la notice Renault Captur et la notice Nissan Juke donnent des temps d'attente différents avant la lecture du niveau ; aucune valeur n'est reprise ici, il faut suivre celles du constructeur du véhicule et du fabricant du filtre.

## Marques & qualité

MAHLE cite trois caractéristiques importantes de qualité de ses filtres à huile : son papier filtrant MICROSTAR, le clapet de dérivation (by-pass) et le clapet anti-retour ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). Selon le même fabricant, un filtre de qualité ne peut fonctionner correctement que s'il a été monté correctement ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).

## FAQ

**Que remplace-t-on lors de l'entretien ?** Un filtre vissé se change en entier ; selon MAHLE, son boîtier et son élément filtrant forment un seul bloc ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). Avec une cartouche, seul l'élément filtrant est renouvelé ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)) *(à confirmer)*.

**Quand remplacer le filtre à huile ?** Selon MAHLE, aux échéances d'entretien fixées par le constructeur du véhicule ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)). Selon Filtron, le filtre vissé se change toujours lors du remplacement de l'huile moteur ([Filtron, remplacement](https://filtron.eu/en/insights/filter-guide/how-to-change-spin-on-oil-filters.html)). Selon le programme d'entretien du Kia ProCeed 2021, selon un calendrier plus rapproché en conditions d'utilisation sévères ([programme d'entretien Kia ProCeed 2021](https://ownersmanual.kia.com/full_webhelp/CD_PROCEED/2021/fr_FR/topics/chapter8_4_1.html)) *(une seule source, à confirmer par le département 11)*.

**Peut-on choisir un filtre à son apparence ?** Selon MAHLE, beaucoup de filtres se ressemblent mais sont très différents à l'intérieur selon le moteur : avec ou sans clapet anti-retour, filetage de raccordement différent, pression d'ouverture du by-pass, média filtrant, finesse de filtration ou surpression admissible ([MAHLE](https://www.mahle-aftermarket.com/na/en/products-and-services/filters/oil-filters/)).

**Le témoin de pression d'huile vient-il du filtre ?** Pas forcément : il a plusieurs causes possibles. Suivre la notice du véhicule. Selon la notice Renault Clio 5 phase 1, si le témoin s'allume sur route, accompagné du témoin d'arrêt impératif et d'un signal sonore : « arrêtez-vous impérativement et coupez le contact. Vérifiez le niveau d'huile. Si le niveau est normal, cela provient d'une autre cause. Faites appel à un Représentant de la marque. » Pour le témoin d'arrêt impératif : « Arrêtez le moteur et ne le redémarrez pas. Faites appel à un Représentant de la marque. » ([notice Renault Clio 5](https://www.user-manual.renault.com/fr/chapitre1-faites-connaissance-avec-votre-v%C3%A9hicule/temoins-lumineux)). Selon Filtron, après le remplacement du filtre, le témoin reste normalement allumé quelques secondes, le temps que le filtre neuf se remplisse ; s'il ne s'éteint pas au bout d'un moment après le démarrage, couper le moteur immédiatement, contrôler le niveau et ajouter de l'huile si nécessaire ; si le niveau est correct, Filtron cite le capteur de pression, le câble entre le témoin et le capteur, une pompe à huile non remplie d'huile (prise d'air), une conduite obstruée entre la pompe et le carter, une forte usure du moteur, un filtre inadapté ou insuffisant, ou un filtre rempli après sa date de péremption ([Filtron, témoin de pression](https://filtron.eu/en/insights/filter-guide/oil-pressure-warning-light-meaning.html)). Selon MAHLE, pour ses filtres OC 593/3 et OC 593/4 (VW 1.2 et 1.4 TSI), une ancienne bague restée collée sur la portée peut faire fuir et allumer le témoin moteur tournant, même si le filtre neuf est correctement vissé ([MAHLE, changement du filtre](https://mpulse.mahle.com/en/do-and-get/changing-the-filter.jsp)) *(conduites d'un seul éditeur chacune, à confirmer)*.

## Provenance & qualité

Révision **proposée le 2026-12-22 (complément HE-29)**, sans promotion, après la troisième relecture de sens indépendante (LD, verdict FAIL). Méthode de ce tour : chaque phrase est ramenée au passage de sa capture archivée et activée dans RAW, ou retirée. Retirés : les passages qui ne reposaient que sur l'index de sources (FRAM, ADEME, ministère de la Transition écologique, notice Kia sur la vidange), les forfaits Renault et Dacia, la règle de choix par le catalogue, la fragilisation du média et la procédure de montage fusionnée, remplacée par les procédures de Filtron, de la notice Nissan Juke et de MAHLE, données séparément. Toujours aucune valeur de pression, de couple, de rotation, de délai ni d'intervalle chiffré. Les précautions à une seule source ou à un seul groupe d'éditeurs restent dans la fiche, attribuées à leur source, avec la mention « à confirmer par le département 11 ».

Historique. Révision du **2026-09-30** : trois pages archivées dans RAW (Filtron sur les clapets, MAHLE sur les filtres à huile, notice Renault Clio 5 phase 1) ; la règle « à chaque vidange » et les consignes de serrage avaient alors été retirées faute de preuve archivée. La page Filtron sur le remplacement, archivée depuis, porte la première et les gestes de montage, repris ici sans valeur. Proposition du **2026-12-11** : index de sources dans RAW, passages courts sans copie des pages. Recalage du **2026-12-20** : neuf pages archivées et activées au catalogue des sources. Révisions du **2026-12-22** (compléments HE-27 et HE-28) après les deux premières relectures de sens indépendantes.

**Faits hérités de la révision du 2026-09-30** (conservés, non effacés ; preuve = page archivée dans RAW `sources/auto-captures/filtre-a-huile/`). Statut au 2026-12-22 (complément HE-29) :

| Fait hérité | Où dans la fiche | Preuve archivée | Statut au 2026-12-22 |
|---|---|---|---|
| Rôle : retenir les impuretés | Rôle technique, facettes, editorial.function | MAHLE | attribué à MAHLE, pour ses filtres ; la mention de FRAM (index seul, page non archivée) est retirée |
| Filtre vissé : un seul bloc, changé en entier | Définition, facettes, critères 1, entretien, FAQ | MAHLE | « changé en entier » : MAHLE, avec la dépose et la pose décrites par Filtron et Nissan ; « un seul bloc » : MAHLE seul, attribué |
| Cartouche : seul l'élément filtrant est renouvelé | Définition, facettes, critères 1, entretien, FAQ | MAHLE | **à confirmer** : un seul éditeur archivé |
| Trois types de clapets possibles | Fonctionnement, editorial.variants | Filtron | décompte : Filtron seul, attribué ; présence selon la conception : Filtron et MAHLE (avec ou sans clapet anti-retour) |
| Clapet anti-retour : fonction et montage | Fonctionnement | Filtron | fonction retenue ; montage repris dans les termes de Filtron (« requis » sur le côté ou le dessus du bloc ; gravité si le couvercle est tourné vers le haut) ; « membrane collée au couvercle » : Filtron seul |
| Clapet de dérivation : ouverture si colmaté ou huile froide | Fonctionnement, entretien | Filtron, MAHLE | retenu, pour les filtres qui en comportent un |
| Clapet anti-siphon : fonction | Fonctionnement | Filtron | non examiné, un seul éditeur |
| Intérieur différent selon le moteur | Critères 2, FAQ, editorial.selection_criteria | MAHLE | MAHLE seul, attribué ; la règle « choisir à partir du véhicule dans le catalogue », portée par aucune capture, est **retirée le 2026-12-22** |
| Plus l'intervalle est long, plus la qualité compte | Critères 3, editorial.selection_criteria | MAHLE | non examiné, un seul éditeur, attribué |
| Remplacement aux échéances du constructeur | Entretien, FAQ | MAHLE | attribué à MAHLE ; Filtron (remplacement lors de la vidange) et le programme Kia cités à part ; FRAM (index seul) retiré |
| Témoin de pression d'huile, notice Renault Clio 5 | Symptômes, FAQ | notice Renault | conduite propre à cette notice, citée comme telle, avec ses conditions et la consigne du témoin d'arrêt impératif ; conduite de Filtron citée à part |
| Perte de puissance par by-pass ouvert | — | Filtron | **retiré le 2026-12-22** : la page Filtron décrit l'ouverture du clapet sous la montée de pression, pas une perte de puissance |
| Trois caractéristiques de qualité, montage correct | Marques & qualité | MAHLE | attribué à MAHLE, pour ses filtres (papier MICROSTAR) ; « montage aussi important » ramené à la phrase de MAHLE |

« Non examiné » : le fait n'a pas été repris dans une table d'affirmations ; il reste avec sa preuve archivée et sa portée d'origine, sans être présenté comme corroboré. Sa corroboration ou sa qualification est à faire avant toute promotion qui le reprendrait.
