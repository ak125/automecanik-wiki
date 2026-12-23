---
schema_version: 2.0.0
id: gamme:plaquette-de-frein
entity_type: gamme
slug: plaquette-de-frein
title: Plaquette de frein
aliases:
- plaquettes de frein
lang: fr
created_at: '2026-04-28'
updated_at: '2026-12-23'
truth_level: L2
source_refs:
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/aftermarket-zf-com-wl-plaquette-de-frein-zf-installation-565c00d2.md
  cid: sha256:6f4636a477d2bd398b789a80ca0443b5c8361de3c697dc3cd9b4a85cefa4eb37
  captured_at: '2026-10-10'
  confidence: high
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/bremboparts-com-wl-plaquette-de-frein-brembo-etriers-c18ae549.md
  cid: sha256:05d748bc57eb1c952bb36141cc707b443b21bc4d0777356905e9a71b6aceb5a8
  captured_at: '2026-10-10'
  confidence: high
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/bremboparts-com-wl-plaquette-de-frein-brembo-origine-equival-ebb13203.md
  cid: sha256:87deee38f48156b2fe7cffbf2080117358c4de7235b5b7883b78f9fa6bdeef1e
  captured_at: '2026-10-10'
  confidence: high
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/bremboparts-com-wl-plaquette-de-frein-brembo-remplacement-51e9790a.md
  cid: sha256:ac179373a261661bc14b66b251c0e719803b5f045e4136da92d1260b8f51d738
  captured_at: '2026-10-10'
  confidence: high
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/delphiautoparts-com-wl-plaquette-de-frein-delphi-temoins-usu-a57fe2c9.md
  cid: sha256:76b90102bc27f734d5c849b0443a3cc5c0816291831ada22dce5c6be427725bd
  captured_at: '2026-10-10'
  confidence: high
- kind: raw
  path: sources/auto-captures/disque-de-frein/hella-com-wl-hella-disques-20261021-eb410e50.md
  cid: sha256:665683c3441e6f45ae07ef85e393f48277fb5a7981ec94a5495539c55a51f7ca
  captured_at: '2026-10-20'
  confidence: high
- kind: external_url
  url: https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/
  captured_at: '2026-10-20'
provenance:
  ingested_by: skill:wiki-proposal-writer
  promoted_from: proposals/plaquette-de-frein.md
  promoted_at: '2026-10-21T06:01:13+00:00'
review_status: proposed
reviewed_by: null
reviewed_at: null
review_notes: Révision du 2026-12-23 (mandat KV, complément KV-1). Chaque phrase sourcée nomme son éditeur et reprend le passage
  de sa capture entre guillemets. Chaque phrase qui nomme un éditeur porte un lien vers la page capturée. Les valeurs chiffrées
  des captures ne sont pas reprises ; les dénombrements de pièces sont cités mot pour mot. Les divergences entre sources sont
  déclarées sans être tranchées (point « Divergences déclarées » de la section Montage) ; no_disputed_claims reste true sur
  cette base, à trancher par Marwane. Les alias « garniture de frein » et « garnitures de frein » sont retirés, aucune capture
  citée ne donnant ce mot pour la plaquette entière. Aucune phrase n'a été qualifiée par le département 11.
no_disputed_claims: true
confidence_score: 0.92
exportable:
  rag: false
  seo: true
  support: false
target_classes:
- KB_Knowledge
- KB_Catalog
diagnostic_relations:
- symptom_slug: brake_noise_metallic
  system_slug: freinage
  relation_to_part: possible_cause
  part_role: hypothèse — selon Delphi, les languettes métalliques de nombreux systèmes de freinage plus anciens émettent un
    son strident fort en frottant contre les disques ; selon ZF, des plaquettes ou accessoires mal montés causent dans la
    plupart des cas des bruits de freinage
  evidence:
    confidence: medium
    source_policy: 1_high
    reviewed: false
    diagnostic_safe: false
  sources:
  - delphi_temoins_usure
  - zf_installation_plaquettes
entity_data:
  pg_id: 402
  family: freinage
  intents:
  - diagnostic
  - achat
  - entretien
  - remplacement
  vlevel: V2
  related_parts:
  - disque-de-frein
  - etrier-de-frein
  - kit-de-frein-arriere
  kw_top: []
  related_gammes:
  - disque-de-frein
  - etrier-de-frein
  - kit-de-freins-arriere
  - liquide-de-frein
  commerce_intent:
  - remplacement_piece
  - entretien_preventif
  - diagnostic_avant_achat
  maintenance:
    educational_advice: Selon Brembo, « Les plaquettes de frein s'usent et elles doivent, donc, être contrôlées à intervalles
      réguliers. » Selon Brembo, « Les plaquettes de frein doivent être remplacées par essieu. » Selon ZF, « Les prescriptions
      et indications du fabricant du véhicule s'appliquent en principe avant toutes autres ! »
    related_pages:
    - disque-de-frein
    - etrier-de-frein
  editorial:
    function:
      content_md: 'Selon Brembo, la principale fonction des étriers de frein « est de transformer l’énergie hydraulique en
        force mécanique ».


        Selon Brembo, « Cette transformation se produit lorsque la pression hydraulique du maître-cylindre agit sur les pistons
        de l''étrier, générant la force nécessaire pour pousser les plaquettes contre les disques et ralentir ou arrêter le
        véhicule. »


        Selon Brembo, les pistons de l''étrier « transforment la pression hydraulique en force mécanique, qui est directement
        appliquée aux plaquettes ».


        Selon Brembo, ces pistons « sont fabriqués dans une matière caractérisée par ses propriétés d’isolation thermique
        afin de limiter la transmission de la chaleur de la plaquette au liquide de frein ».


        Selon Brembo, les ressorts de plaquettes de frein « ramènent les plaquettes dans leur position de repos après le freinage
        ».


        Selon Brembo, « Les ressorts maintiennent également les plaquettes collées à leurs pistons respectifs. »


        Selon Brembo, le corps d''étrier « doit résister aux contraintes, assurer l''assise des plaquettes sur le disque et
        accueillir les sièges des pistons ».


        ### Éléments d''une plaquette, selon ZF


        - Selon ZF, le shim est un « élément d''amortissement fixé sur la plaque arrière de la plaquette ».

        - Selon ZF, le chanfrein est un « biseau pratiqué dans le matériau de la plaquette (sur une ou deux faces) ».

        - Selon ZF, la rainure « garantit une évacuation rapide de l''eau, de la saleté et de la poussière ».

        - Selon ZF, la tôle de guidage de la plaquette « maintient la plaquette en position, empêchant ainsi les cliquetis
        et garantit le retour en position initiale de la plaquette lorsque les freins sont relâchés ».

        - Selon ZF, le ressort de piston « maintient la plaquette en position, côté piston ».

        - Selon ZF, l''échancrure en quart-de-rond « induit sur la plaquette une surface de frottement non parallèle à la
        surface de frottement du disque, luttant ainsi contre l''usure en biais ».

        - Selon ZF, la masse d''amortissement « sert de contrepoids en vue de réduire les vibrations et bruits ».

        - Selon ZF, l''indicateur d''usure mécanique « émet un signal sonore en entrant en contact avec le disque de frein
        lorsque les plaquettes sont usées ».


        ### Témoins d''usure, selon Delphi


        Selon Delphi, « Les témoins de plaquettes de frein actuels représentent une évolution par rapport aux languettes métalliques
        traditionnelles que l''on retrouve dans de nombreux systèmes de freinage plus anciens. »


        Selon Delphi, « Les témoins d’usure électroniques éliminent les languettes en utilisant un petit capteur : une boucle
        de fil électrique traversée par un faible courant. »


        Selon Delphi, « Au fur et à mesure qu''une plaquette s''use, la boucle est exposée et établit des contacts avec le
        rotor ou le disque, créant un circuit ouvert. »


        Selon Delphi, « Cela allume le voyant du tableau de bord, indiquant qu’il est temps de remplacer les plaquettes de
        frein. »


        Selon Delphi, les témoins les plus récents, « En plus de signaler aux conducteurs que les plaquettes sont usées, ils
        peuvent également évaluer le kilométrage restant. »


        ### Types d''étriers


        Selon Brembo, « Les étriers flottants sont actionnés par des pistons (généralement un ou deux) situés d''un côté de
        l''étrier. »


        Selon Brembo, « Les pistons poussent directement l’une des plaquettes contre le disque, tandis que l’autre plaquette
        est poussée par le corps de l''étrier flottant, qui glisse sur des guides spéciaux. »


        Selon Brembo, « Les étriers flottants sont les plus répandus sur les véhicules d’entrée et de milieu de gamme ainsi
        que sur les véhicules utilitaires légers (VUL). »


        Selon Brembo, « Les étriers fixes se caractérisent par la rigidité de leur corps monobloc, qui est solidaire du système
        de suspension du véhicule. »


        Selon Brembo, « Ils contiennent deux pistons opposés ou plus permettant l’actionnement des plaquettes de frein. »'
      source_ids:
      - oem:bremboparts_technologie_etriers
      - oem:zf_installation_plaquettes
      - oem:delphi_temoins_usure
      truth_level: sourced
    variants:
      content_md: 'Selon Brembo, « Les étriers flottants sont actionnés par des pistons (généralement un ou deux) situés d''un
        côté de l''étrier. »


        Selon Brembo, « Les pistons poussent directement l’une des plaquettes contre le disque, tandis que l’autre plaquette
        est poussée par le corps de l''étrier flottant, qui glisse sur des guides spéciaux. »


        Selon Brembo, « Les étriers flottants sont les plus répandus sur les véhicules d’entrée et de milieu de gamme ainsi
        que sur les véhicules utilitaires légers (VUL). »


        Selon Brembo, « Les étriers fixes se caractérisent par la rigidité de leur corps monobloc, qui est solidaire du système
        de suspension du véhicule. »


        Selon Brembo, « Ils contiennent deux pistons opposés ou plus permettant l’actionnement des plaquettes de frein. »'
      source_ids:
      - oem:bremboparts_technologie_etriers
      truth_level: sourced
    failure_symptoms:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11.


        Selon ZF, « Si les plaquettes de frein ou accessoires sont mal montés, cela causera inévitablement des problèmes –
        dans la plupart des cas, des bruits de freinage ou une performance réduite des freins. »


        Selon ZF, l''indicateur d''usure mécanique « émet un signal sonore en entrant en contact avec le disque de frein lorsque
        les plaquettes sont usées ».


        Selon Delphi, les languettes métalliques traditionnelles se retrouvent « dans de nombreux systèmes de freinage plus
        anciens ».


        Selon Delphi, « En frottant contre les disques, celles-ci émettent un son strident fort, indiquant au conducteur que
        les plaquettes ont atteint leur niveau d''usure maximal. »


        Selon Brembo, les plaquettes de frein se remplacent par essieu si « l’usure dépasse les limites, s’il y a une usure
        différenciée, si la surface présente des fissures ou de profondes rayures ».


        Selon Brembo, lorsque le matériau de friction atteint une épaisseur que Brembo chiffre « ou lorsque le témoin de l’indicateur
        d’usure s’allume, il faut impérativement remplacer les plaquettes ».


        Selon Brembo, les plaquettes de frein directionnelles sont des plaquettes « dont le montage du mauvais côté augmente
        le niveau de bruit au freinage et l’usure des plaquettes, et réduit les performances du système de freinage dans son
        ensemble ».'
      source_ids:
      - oem:zf_installation_plaquettes
      - oem:delphi_temoins_usure
      - oem:bremboparts_remplacement_kit
      - oem:bremboparts_oe_vs_equivalent
      truth_level: sourced
    selection_criteria:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11.


        Selon ZF, « Important ! Les prescriptions et indications du fabricant du véhicule s''appliquent en principe avant
        toutes autres ! »


        Selon ZF, « En raison de nombreux types de plaquettes et accessoires disponibles, la procédure de montage correcte
        ou encore la bonne position des plaquettes dans l''étrier peuvent ne pas être claires. »


        Selon Brembo, avant de commencer la procédure de remplacement, il faut « s’assurer que la pièce de rechange est adaptée
        à la marque et au modèle du véhicule ».


        Selon Brembo, « Les disques Brembo Kit EV et les plaquettes Brembo Kit EV doivent toujours être montés ensemble. »


        Selon Brembo, « À chaque remplacement des disques, remplacer aussi leurs plaquettes. »


        Selon HELLA, « Utiliser des plaquettes de frein neuves uniquement si l''épaisseur des disques de frein est supérieure
        à la valeur minimale (MIN TH). »


        Selon Delphi, « Bien que de nombreux systèmes d’usure des plaquettes de frein comportent un capteur situé à l’intérieur
        du véhicule, ce nombre peut varier - entre un et quatre - en fonction de la conception du système de freinage. »


        Selon Delphi, « La position du capteur peut également varier. »


        Selon Delphi, « Les témoins d’usure électroniques les plus courants sont directement intégrés dans le matériau des
        plaquettes de frein et ne sont donc pas amovibles. »


        Selon Delphi, « D''autres sont montés sur la plaquette de frein elle-même. »'
      source_ids:
      - oem:zf_installation_plaquettes
      - oem:bremboparts_remplacement_kit
      - oem:hella_disques_frein_20261021
      - oem:delphi_temoins_usure
      truth_level: sourced
    replacement_guidance:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11. Ces consignes visent des
        situations différentes et ne se fondent pas en une seule conduite.


        ### Cadre posé par HELLA


        Selon HELLA, « Seul un personnel spécialisé et qualifié est autorisé à intervenir sur les systèmes de freinage. »


        Selon HELLA, « Pour toutes les réparations sur le système de freinage, veuillez respecter les consignes de sécurité
        et de maintenance indiquées par le constructeur ainsi que les instructions de montage spécifiques au produit. »


        Selon HELLA, ses informations sont « destinées à être exploitées uniquement par des professionnels dûment qualifiés
        ».


        Selon HELLA, « Les représentations schématiques, images et descriptions ne sont données qu’à titre d’explication et
        d’illustration du texte du document et ne peuvent pas être utilisées comme base pour la réparation. »


        Selon HELLA, « De nombreux détails doivent être pris en compte lors de leur remplacement pour que la sécurité soit
        garantie à l''issue de la réparation. »


        Selon HELLA, sa consigne de réparation est représentée à titre d''exemple sur un modèle de véhicule, mais « peut également
        être appliquée sur d''autres modèles de véhicules possédant des étriers de frein de construction identique ».


        ### Cadre posé par la notice d''un kit de disques et de plaquettes


        Les consignes attribuées ci-dessous à la notice du kit viennent de la notice de remplacement que Brembo publie pour
        son kit de disques et de plaquettes Kit EV.


        Selon Brembo, « Les disques Brembo Kit EV et les plaquettes Brembo Kit EV doivent toujours être montés ensemble. »


        Selon Brembo, « Leur association avec d’autres produits compromet le bon fonctionnement du KIT ».


        Selon Brembo, « Les plaquettes ne doivent être remplacées que par un personnel compétent. »


        Selon Brembo, « Un travail mal exécuté risque de rendre le système de freinage totalement inefficace. »


        Selon Brembo, « Avant de commencer à opérer sur le système de freinage, placer sur le volant du véhicule un panneau
        d’avertissement indiquant que la voiture est en réparation, soulever le véhicule et garantir sa stabilité. »


        ### Règles de position, selon ZF


        Selon ZF, « Important ! Les prescriptions et indications du fabricant du véhicule s''appliquent en principe avant
        toutes autres ! »


        Selon ZF, « Cette astuce pratique ne permet pas de décrire toutes les mesures liées à la conception et modèles. »


        - ZF : « Si une flèche apparaît sur le Shim ou la plaque arrière de la plaquette, la plaquette de frein doit être
        monté de manière à ce que le sens de la flèche coïncide avec le sens de sortie du disque. »

        - Selon ZF, la sortie du disque est la « direction dans laquelle le disque quitte l''étrier de frein en marche avant
        (flèche) ».

        - ZF : « La plaquette de frein dotée d''une échancrure doit être placée sur le côté piston (étriers à griffe et flottants).
        »

        - ZF : « Dans le cas des étriers fixes, les quatre plaquettes d''un jeu peuvent également être toutes dotées d''une
        échancrure en quart-de-rond. »

        - ZF : « La position du côté biseauté d''une plaquette de frein est déterminée par une analyse complète des bruits.
        »

        - ZF : « Dans la plupart des cas, la face biseautée se situe au niveau de l''entrée du disque. »

        - ZF : « Dans le cas des plaquettes présentant des chanfreins de tailles différentes, ceci vaut pour le plus grand
        chanfrein. »

        - Selon ZF, l''entrée du disque est la « direction dans laquelle le disque pénètre dans l''étrier de frein en marche
        avant (flèche) ».

        - ZF : « La plaquette de frein dotée d''un ressort de piston riveté doit être placée sur le côté piston (étriers à
        griffe et flottants). »

        - ZF : « Remarque : Il existe une série de plaquettes à ressorts devant également être ancrée sur le côté de la griffe
        du boîtier de l''étrier de frein ! »

        - ZF : « Normalement, seules deux des quatre plaquettes composant un jeu de plaquettes sont dotées d''un indicateur
        d''usure mécanique ou électrique. »

        - ZF : « Ceux-ci sont montés sur le côté piston des plaquettes symétriques car c''est là que l''usure la plus importante
        est à craindre. »

        - ZF : « Le design d''un grand nombre de tôles de guidage de plaquettes rend la détermination de la position de montage
        impossible. »

        - ZF : « Il faut ici impérativement se reporter aux documents correspondants. »

        - Brembo : « Avec les plaquettes asymétriques, la flèche est orientée dans le sens de rotation du disque en marche
        avant. »


        ### Dépose, selon HELLA


        - HELLA : « Le ressort de retenue est précontraint. Un relâchement brutal latéral peut provoquer des lésions. »

        - HELLA : « Enlever l''étrier de frein par l''arrière. Retirer ensuite la plaquette de frein extérieure hors de l''étrier
        de frein. »

        - HELLA : « Comme la plaquette de frein côté piston possède un ressort de retenue de plaquette dans le piston, tirer
        celui vers l''avant lors de la dépose. »

        - HELLA : « Extraire le témoin d''usure hors de la plaquette. »

        - HELLA : « Étant donné que le témoin d''usure perd sa capacité de rétention après avoir été déposé hors de la plaquette
        de frein, il doit être impérativement remplacé après le démontage ! »

        - HELLA : « Veiller à ne pas tordre ou plier le flexible de frein ».

        - HELLA : « Afin d''éviter tout endommagement, ne pas laisser l''étrier de frein accroché au flexible ! »

        - HELLA : « Les pièces défectueuses doivent obligatoirement être remplacées ».


        ### Nettoyage et contrôle, selon HELLA


        - HELLA : « Nettoyer le support à l''aide d''un nettoyant pour freins ».

        - HELLA : « Le cas échéant, retirer avec précaution la corrosion sur les surfaces de guidage à l''aide d''une brosse
        métallique ou d''une lime ».

        - HELLA : « Éviter impérativement tout endommagement mécanique des surfaces de guidage ! »

        - HELLA : « Nettoyer l''étrier de frein avec un nettoyant pour freins ».

        - HELLA : « Le manchon anti-poussière du piston de frein, les bouchons de protection et les manchons d''amortissement
        du guidage d''étrier ne doivent pas entrer en contact avec des huiles ou des graisses à base minérale. »

        - HELLA : « Ces pièces peuvent être endommagées par le gonflement des élastomères. »

        - HELLA : « Contrôler l''état du manchon anti-poussière du piston ».

        - HELLA : « Vérifier l’absence de défauts sur le ressort de retenue et le remplacer le cas échéant ».

        - Selon HELLA, à partir d''un âge du véhicule que HELLA chiffre, « il est recommandé de remplacer le ressort de retenue
        lors de la réparation des freins ».

        - HELLA : « L''infiltration d''eau et d''impuretés entraîne la corrosion des goujons de guidage et donc un fonctionnement
        réduit de l''étrier de frein. »

        - HELLA : « Ceci entraîne alors un comportement de freinage unilatéral et une usure prématurée. »

        - HELLA : « Contrôler les filetages ».

        - HELLA : « Remplacer impérativement les vis endommagées ».


        ### Repose, selon HELLA


        - HELLA : « Utiliser des plaquettes de frein neuves uniquement si l''épaisseur des disques de frein est supérieure
        à la valeur minimale (MIN TH). »

        - HELLA : « Repousser le piston de frein jusqu''en butée à l''aide de l''outil de rappel. »

        - HELLA : « Faire attention au niveau du liquide de frein dans le vase d''expansion en repoussant le piston. »

        - HELLA : « Le cas échéant, vider préalablement le vase. »

        - HELLA : « Enduire les surfaces de contact nettoyées du support ( figure 2 ) d''étrier d''une fine couche de pâte
        non conductrice et exempte de métal. »

        - HELLA : « Enduire la surface de contact (A) du piston de frein d''une fine couche de pâte. »

        - HELLA : « Enduire les plaquettes de frein uniquement sur la tête de marteau (E), au niveau des surfaces de contact
        (F) de l''étrier de frein, d''une fine couche de pâte exempte de métal ».

        - HELLA : « Placer la plaquette de frein extérieure dans le support d''étrier ».

        - HELLA : « Placer la plaquette côté piston dans l''étrier de frein ».

        - HELLA : « Après l''opération de nettoyage, enduire les surfaces de glissement des vis de positionnement d''une fine
        couche de graisse. »

        - HELLA : « Utiliser exclusivement des graisses à base de silicone dans cette zone. »

        - HELLA : « Poser l''étrier de frein puis le fixer à l''aide des vis de positionnement. »

        - HELLA : « Respecter le couple de serrage ! »

        - HELLA : « Raccrocher le flexible de frein et le câble du témoin d''usure dans le support ».

        - HELLA : « Vérifier si le flexible de frein n''est pas tordu et s''il est bien fixé dans le support. »

        - HELLA : « Mettre en place le ressort de retenue ».

        - HELLA : « Poser et raccorder le témoin d''usure neuf ».

        - HELLA : « Veiller à la bonne fixation du témoin d''usure dans la plaquette de frein ».


        ### Après la repose, selon HELLA


        - Selon HELLA, la pédale de frein s''actionne à plusieurs reprises, sur une partie de sa course que HELLA chiffre,
        « afin que les plaquettes et les pistons de frein atteignent leur position de travail ».

        - HELLA : « Une pression de la pédale jusqu''en butée peut entraîner des endommagements du maître-cylindre de frein
        ! »

        - HELLA : « Contrôler le niveau du liquide de frein sur le vase d''expansion et le cas échéant, faire l''appoint jusqu''au
        repère » MAX.

        - HELLA : « Si nécessaire, remplacer le liquide de frein ».

        - HELLA : « Utiliser uniquement un liquide de frein neuf et homologué pour le type de véhicule. »

        - HELLA : « Effectuer impérativement un contrôle de fonctionnement du système de freinage après la réparation. »

        - HELLA : « Roder le système de freinage conformément à la directive du constructeur lors d''un parcours d''essai
        ».

        - HELLA : « Effectuer un contrôle de fonctionnement du système de freinage sur le banc d''essai de freinage ».

        - HELLA : « Dans ce contexte, veuillez respecter les instructions générales de rodage des disques et plaquettes de
        frein neufs ! »

        - HELLA : « Après avoir remplacé la plaquette de frein et le témoin d''usure, l''affichage de maintenance conditionnelle
        doit être remis à zéro avec un appareil de diagnostic approprié conformément à la directive du constructeur. »


        ### Dépose, selon la notice du kit


        - Brembo : « Les ressorts qui retiennent les plaquettes sont sous contrainte. »

        - Brembo : « Les relâcher d’une façon contrôlée et les maintenir en place en utilisant le corps d’étrier. »

        - Brembo : « Ne pas actionner le frein après la dépose des plaquettes. »

        - Brembo : « Éviter toute fuite du liquide de frein contenu dans le réservoir et en retirer un peu si nécessaire.
        »

        - Brembo : « S’il est utilisé de façon impropre, le liquide de frein peut provoquer des dommages sérieux ou la corrosion
        des matériaux. »

        - Brembo : « Respecter attentivement les prescriptions des fabricants du liquide de frein. »

        - Brembo : « Utiliser un outil spécifique pour faire reculer les plaquettes, si nécessaire. »

        - Brembo : « Avec les étriers flottants, commencer par le démontage des plaquettes de frein du côté du piston, puis
        faire coulisser l’étrier jusqu’à ce que les autres plaquettes puissent être déposées de l’axe (s’il est de ce type).
        »

        - Brembo : « Déposer les tôles, si présentes, et les remplacer si elles sont endommagées. »

        - Brembo : « Ne démonter aucun type d’accessoire fixé au piston. »

        - Brembo : « Ceux-ci doivent être réparés professionnellement par un atelier agréé, en suivant les instructions du
        constructeur du véhicule. »

        - Brembo : « Ne pas débrancher le tuyau d''alimentation de fluide de l’étrier. »

        - Brembo : « Accrocher l’étrier de façon que le tuyau d''alimentation ne soit pas soumis à une traction. »

        - Brembo : « Ne pas débrancher les tuyaux de frein. »

        - Brembo : « Placer le corps d’étrier de façon à ne pas créer de tension sur les tuyaux de frein. »


        ### Nettoyage et contrôle, selon la notice du kit


        - Brembo : « Nettoyer le support, le corps d’étrier et les guides avec des détergents qui ne sont pas à base d’huiles
        minérales. »

        - Brembo : « Remplacer les soufflets craquelés ou endommagés. »

        - Brembo : « Ne pas nettoyer les composants du système de freinage avec de l''air comprimé, une brosse dure ou équivalents.
        »

        - Brembo : « Ne pas soulever de poussières dont l’inhalation peut être nocive pour la santé. »

        - Brembo : « Porter un masque lorsque l’on travaille dans une zone où l’aspiration est faible. »

        - Brembo : « Ne pas dégraisser les guides et les ressorts qui requièrent des graisses spécifiques pour un bon fonctionnement.
        »

        - Brembo : « Lorsque l’étrier coulisse difficilement, graisser légèrement les zones de coulissement avec de la graisse
        spéciale en suivant les instructions du constructeur du véhicule ou de l’étrier. »

        - Brembo : « Le matériau de friction des plaquettes et les disques ne doivent pas entrer en contact avec les graisses
        utilisées parce que cela risque de compromettre le frein. »

        - Brembo : « Si cela devait se produire, dégraisser les disques et utiliser d’autres plaquettes. »

        - Brembo : « Remplacer les guides corrodées. »

        - Brembo : « Vérifier l’épaisseur des plaquettes de frein et les remplacer par essieu si : l’usure dépasse les limites,
        s’il y a une usure différenciée, si la surface présente des fissures ou de profondes rayures. »

        - Brembo : « Éliminer toute zone de corrosion sur le bord extérieur et intérieur de la surface de freinage du disque.
        »


        ### Repose, selon la notice du kit


        - Brembo : « Pour insérer les plaquettes neuves, faire reculer le piston. »

        - Selon Brembo, avec certains étriers fixes ou à corps fermé, que Brembo désigne par leur nombre de pistons, il faut
        « insérer des épaisseurs afin d’éviter le déplacement en dehors des autres pistons, pendant que l’on en fait reculer
        un ».

        - Brembo : « Avec les étriers associés au système mécanique du frein de stationnement et au système correspondant
        de rattrapage du jeu, le piston doit être reculé jusqu’à la position initiale en le tournant ou en agissant sur la
        vis de réglage, selon le type d’étrier. »

        - Brembo : « Les nouvelles plaquettes de frein doivent se déplacer librement ».

        - Brembo : « Les surfaces de contact du support métallique plaquette/guides de l’étirer, tout comme celles support
        métallique/piston, doivent être légèrement graissées avec un produit spécial, en suivant les instructions du constructeur
        du véhicule. »

        - Brembo : « Le cas échéant, appliquer de la graisse à l’arrière et sur les côtés des plaquettes. »

        - Brembo : « Les tôles qui ne sont pas corrodées, courbées ou renflées peuvent être remises en place. »

        - Brembo : « Dans le cas contraire, elles doivent être remplacées par des neuves. »

        - Brembo : « Si un indicateur d’usure est prévu, rebrancher le nouveau capteur ou celui existant, s’il n’est pas endommagé.
        »

        - Brembo : « Insérer les goupilles de retenue, les ressorts et les colliers de retenue dans leur position avant le
        démontage. »

        - Brembo : « Si les plaquettes sont dotées d’indicateurs d''usure, rebrancher les prises et les fiches. »

        - Brembo : « Serrer les vis de fixation ou les axes de guidage. »

        - Brembo : « Les vis autobloquantes doivent être remplacées par des neuves, du même type. »

        - Brembo : « Respecter le couple de serrage conseillé par le constructeur du véhicule. »

        - Brembo : « Un couple de serrage erroné risque d’endommager le système de freinage. »

        - Brembo : « Les freins comprenant le mécanisme du frein à main et le système de rattrapage automatique du jeu doivent
        présenter le jeu exact (retour) après la répétition de quelques freinages. »

        - Brembo : « Remplacer de la même façon les plaquettes de l’autre côté de l’essieu. »


        ### Après la repose, selon la notice du kit


        - Brembo : « Contrôler le niveau du liquide de frein dans le réservoir, et faire éventuellement l''appoint jusqu’au
        repère max. »

        - Brembo : « Utiliser exclusivement du liquide de frein neuf, de la classe requise pour ce type particulier de véhicule.
        »

        - Brembo : « S’il n’est pas manipulé correctement, le liquide de frein peut provoquer de graves dommages. »

        - Brembo : « Pour obtenir la pleine efficacité des freins, après avoir abaissé le véhicule, actionner la pédale de
        frein pour permettre aux plaquettes de se positionner correctement. »

        - Selon Brembo, cette opération se répète jusqu''à ce que la course de la pédale se stabilise à une part de la course
        totale que Brembo chiffre.

        - Brembo : « La course de la pédale ne doit pas changer lorsque l’on applique une force constante, même après une
        période prolongée. »

        - Brembo : « Si la pression et sa stabilité ne sont pas obtenues, contrôler à nouveau tout le système de freinage.
        »

        - Brembo : « Dans de telles conditions, le frein n’est pas utilisable. »

        - Brembo : « Recontrôler si le système de freinage présente des fuites. »

        - Brembo : « Effectuer des essais de freinage à vitesse réduite, en tenant compte du fait que lors des premiers freinages,
        l’efficacité du frein peut être inférieure. »

        - Brembo : « Ne pas freiner avec une force excessive ou de façon continue pour essayer d''obtenir un rodage rapide
        de la plaquette au disque de frein. »

        - Brembo : « Toujours respecter les instructions de rodage du constructeur du véhicule. »

        - Brembo : « Lors des essais de freinage, respecter les règles du code de la route. »

        - Selon Brembo, durant l''essai sur route, il faut éviter de freiner brusquement et pendant plus d''une durée que
        Brembo chiffre.

        - Brembo : « L’essai sert à vérifier l’absence de bruits et de vibrations provenant des freins. »

        - Selon Brembo, le rodage à conseiller à l''utilisateur final consiste à parcourir une distance que Brembo chiffre,
        « en effectuant des freinages doux et courts, sans faire intervenir l’ABS ».

        - Brembo : « Un mauvais rodage risque de compromettre l’efficacité du système de freinage. »


        ### Protection de l''intervenant et des pièces, selon la notice du kit


        - Brembo : « Toujours porter des gants lors des opérations de démontage et de remontage des composants présentant
        des arêtes coupantes. »

        - Brembo : « Éviter le contact direct de la peau avec le matériau de friction des plaquettes et mâchoires parce que
        cela risque de provoquer des abrasions. »

        - Brembo : « Éviter le contact de graisse et autres lubrifiants avec les surfaces de freinage du disque et des plaquettes
        parce que cela risque de rendre le système de freinage inefficace. »

        - Brembo : « Ne pas mettre en contact le matériau de friction des plaquettes, les disques, les étriers ou les tuyaux
        de frein avec des graisses, huiles, autres lubrifiants ou produits dégraissants à base d’huile minérale parce que
        cela peut endommager le frein. »

        - Brembo : « Remplacer ces pièces en cas de contamination, si nécessaire. »

        - Brembo : « Les plaquettes de frein doivent être remplacées par essieu. »

        - Brembo : « Ne pas utiliser d''outils pointus parce qu’une utilisation impropre risque de provoquer des dommages.
        »

        - Brembo : « Si l’on remarque des dommages lors de l’intervention sur le système de freinage, il faut les réparer.
        »


        ### Divergences déclarées


        Les sources de cette fiche ne disent pas toutes la même chose sur les points ci-dessous. La fiche les rapporte sans
        trancher.


        - Témoin d''usure à la repose. Delphi écrit des témoins d''usure qu''« il convient de les remplacer chaque fois que
        de nouvelles plaquettes sont installées » ; HELLA écrit que le témoin d''usure déposé « doit être impérativement remplacé
        après le démontage » ; Brembo écrit « rebrancher le nouveau capteur ou celui existant, s’il n’est pas endommagé ».
        Les deux premières sources demandent un témoin neuf, la troisième admet le capteur existant.

        - Graisse des guides et des vis. HELLA écrit, pour les vis de positionnement, « Utiliser exclusivement des graisses
        à base de silicone dans cette zone. » ; Brembo écrit de « graisser légèrement les zones de coulissement avec de la
        graisse spéciale en suivant les instructions du constructeur du véhicule ou de l’étrier ». Les deux sources ne nomment
        pas la même graisse.

        - Produit appliqué sur la plaquette. HELLA écrit « Enduire les plaquettes de frein uniquement sur la tête de marteau
        (E), au niveau des surfaces de contact (F) de l''étrier de frein, d''une fine couche de pâte exempte de métal » ;
        Brembo écrit « Le cas échéant, appliquer de la graisse à l’arrière et sur les côtés des plaquettes. » Les zones et
        les produits nommés diffèrent.

        - Brosse. HELLA écrit « Le cas échéant, retirer avec précaution la corrosion sur les surfaces de guidage à l''aide
        d''une brosse métallique ou d''une lime » ; Brembo écrit « Ne pas nettoyer les composants du système de freinage avec
        de l''air comprimé, une brosse dure ou équivalents. »

        - Ressorts et tôles. HELLA écrit « Vérifier l’absence de défauts sur le ressort de retenue et le remplacer le cas
        échéant » et recommande son remplacement à partir d''un âge du véhicule que HELLA chiffre ; Brembo écrit « Insérer
        les goupilles de retenue, les ressorts et les colliers de retenue dans leur position avant le démontage. » et ne fixe
        pas d''âge.

        - Recul du piston. HELLA écrit « Repousser le piston de frein jusqu''en butée à l''aide de l''outil de rappel. » ;
        Brembo demande, sur certains étriers à plusieurs pistons, d''« insérer des épaisseurs afin d’éviter le déplacement
        en dehors des autres pistons, pendant que l’on en fait reculer un », et écrit, avec un frein de stationnement mécanique,
        que « le piston doit être reculé jusqu’à la position initiale en le tournant ou en agissant sur la vis de réglage,
        selon le type d’étrier ». Ces consignes visent des étriers différents.

        - Disque souillé par une graisse. Brembo écrit « Si cela devait se produire, dégraisser les disques et utiliser d’autres
        plaquettes. » et, ailleurs dans la même notice, « Remplacer ces pièces en cas de contamination, si nécessaire. » La
        même notice ne traite pas partout de la même façon le disque souillé.

        - Course de la pédale après la repose. HELLA fait actionner la pédale sur une partie de sa course que HELLA chiffre
        et écrit « Une pression de la pédale jusqu''en butée peut entraîner des endommagements du maître-cylindre de frein
        ! » ; Brembo fait répéter l''opération jusqu''à ce que la course se stabilise à une part de la course totale que Brembo
        chiffre. Les deux chiffres diffèrent et ne mesurent pas la même chose.

        - Rodage. HELLA écrit « Roder le système de freinage conformément à la directive du constructeur lors d''un parcours
        d''essai » ; Brembo écrit « Toujours respecter les instructions de rodage du constructeur du véhicule. » et chiffre
        par ailleurs une distance de rodage à conseiller à l''utilisateur final. Seule la notice du kit chiffre une distance.

        - Épaisseur du disque à la pose de plaquettes neuves. HELLA écrit « Utiliser des plaquettes de frein neuves uniquement
        si l''épaisseur des disques de frein est supérieure à la valeur minimale (MIN TH). » et, ailleurs, « uniquement si
        l''épaisseur des disques de frein n''est pas inférieure à la valeur minimale (MIN TH) ». Ces deux phrases ne traitent
        pas de la même façon une épaisseur égale à la valeur minimale.'
      source_ids:
      - oem:hella_disques_frein_20261021
      - oem:bremboparts_remplacement_kit
      - oem:zf_installation_plaquettes
      - oem:delphi_temoins_usure
      truth_level: sourced
    maintenance_interval:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11.


        Selon Brembo, « Les plaquettes de frein s’usent et elles doivent, donc, être contrôlées à intervalles réguliers. »


        Selon Brembo, lorsque le matériau de friction atteint une épaisseur que Brembo chiffre « ou lorsque le témoin de l’indicateur
        d’usure s’allume, il faut impérativement remplacer les plaquettes ».


        Selon Brembo, « Les plaquettes de frein doivent être remplacées par essieu. »


        Selon Delphi, « Cependant, le temps nécessaire pour ce faire peut varier considérablement. »


        Selon Delphi, « Les conditions de la route, le style de conduite, la vitesse, la charge (du véhicule ?) et le type
        de plaquettes et de disques ont une incidence sur la rapidité à laquelle cela se produit, ce qui empêche les conducteurs
        et les techniciens de déterminer à quel moment l’entretien est nécessaire. »


        Selon Delphi, « Les témoins d’usure étant conçus pour rompre, il convient de les remplacer chaque fois que de nouvelles
        plaquettes sont installées. »


        Selon Delphi, « Il est également conseillé d’inspecter régulièrement les capteurs, entre les changements de plaquettes,
        et de les remplacer si nécessaire. »


        Selon Delphi, « Au fil du temps, la chaleur dégagée par les freins peut endommager le câblage et les clips. »


        Selon Delphi, « Ils peuvent également être endommagés lors d''autres interventions sur le véhicule, telles que l''installation
        de nouveaux disques de frein. »


        Le remplacement du témoin d''usure fait l''objet d''une divergence déclarée dans la section Montage. Cette fiche ne
        donne ni kilométrage ni valeur d''épaisseur.'
      source_ids:
      - oem:bremboparts_remplacement_kit
      - oem:delphi_temoins_usure
      truth_level: sourced
    quality_tiers:
      content_md: 'Les constats de cette section sont ceux que Brembo fait sur ses propres produits. Chacun n''a qu''une source
        et reste à confirmer par le département 11.


        Selon Brembo, « Les boîtes de plaquettes, de disques et d’étriers de frein rénovés, de mâchoires et de tambours Brembo
        comportent toutes en effet le logo OE supplier. »


        Selon Brembo, « Les plaquettes de frein Brembo sont soumises à un traitement thermique de surface (scorching), qui
        garantit une efficacité maximale même aux températures les plus élevées. »


        Selon Brembo, « Généralement inexistant sur les plaquettes de qualité économique, le scorching permet l''élimination
        préventive des gaz susceptibles de provoquer une réduction significative du coefficient de friction entre le disque
        et la plaquette de frein à des températures élevées. »


        Selon Brembo, « On limite ainsi la perte d’efficacité au freinage (phénomène de fading ou patinage) et la performance
        au freinage reste donc constante. »


        Selon Brembo, ses plaquettes de première monte assurent un haut niveau de confort au freinage « en partie grâce aux
        différentes couches en caoutchouc, acier et caoutchouc de la cale antibruit (anti-noise shim) ».


        Selon Brembo, le montage des plaquettes « est facilité par une vaste gamme d’accessoires et kits de montage, contenus
        dans la boîte et par des instructions téléchargeables depuis le site Brembo ».


        Cette fiche ne classe pas les marques.


        ### Homologation


        Selon Brembo, « Ainsi, en Europe, l’homologation ECE R90, obligatoire pour commercialiser disques et plaquettes, figure
        systématiquement sur toutes les boites de disques et plaquettes Brembo. »'
      source_ids:
      - oem:bremboparts_oe_vs_equivalent
      truth_level: sourced
    standards_norms:
      content_md: Selon Brembo, « Ainsi, en Europe, l’homologation ECE R90, obligatoire pour commercialiser disques et plaquettes,
        figure systématiquement sur toutes les boites de disques et plaquettes Brembo. »
      source_ids:
      - oem:bremboparts_oe_vs_equivalent
      truth_level: sourced
    faq:
      content_md: '**Quand faut-il remplacer les plaquettes de frein ?** Selon Brembo, lorsque le matériau de friction atteint
        une épaisseur que Brembo chiffre « ou lorsque le témoin de l’indicateur d’usure s’allume, il faut impérativement remplacer
        les plaquettes ». Selon Brembo, les plaquettes de frein se remplacent par essieu si « l’usure dépasse les limites,
        s’il y a une usure différenciée, si la surface présente des fissures ou de profondes rayures ». Cette fiche ne donne
        ni kilométrage ni valeur d''épaisseur.


        **Faut-il changer les plaquettes des deux côtés ?** Selon Brembo, « Les plaquettes de frein doivent être remplacées
        par essieu. » Selon Brembo, « Remplacer de la même façon les plaquettes de l’autre côté de l’essieu. »


        **Pourquoi une plaquette usée fait-elle un son strident ?** Selon Delphi, les languettes métalliques traditionnelles
        se retrouvent « dans de nombreux systèmes de freinage plus anciens ». Selon Delphi, « En frottant contre les disques,
        celles-ci émettent un son strident fort, indiquant au conducteur que les plaquettes ont atteint leur niveau d''usure
        maximal. » Selon ZF, l''indicateur d''usure mécanique « émet un signal sonore en entrant en contact avec le disque
        de frein lorsque les plaquettes sont usées ».


        **Faut-il remplacer le témoin d''usure avec les plaquettes ?** Selon Delphi, « Les témoins d’usure étant conçus pour
        rompre, il convient de les remplacer chaque fois que de nouvelles plaquettes sont installées. » Selon HELLA, « Étant
        donné que le témoin d''usure perd sa capacité de rétention après avoir été déposé hors de la plaquette de frein, il
        doit être impérativement remplacé après le démontage ! » Selon Brembo, « Si un indicateur d’usure est prévu, rebrancher
        le nouveau capteur ou celui existant, s’il n’est pas endommagé. » Ces trois sources ne donnent pas la même consigne,
        et la fiche ne tranche pas.


        **Pourquoi le freinage semble-t-il moins efficace juste après le remplacement ?** Selon Brembo, « Effectuer des essais
        de freinage à vitesse réduite, en tenant compte du fait que lors des premiers freinages, l’efficacité du frein peut
        être inférieure. » Selon Brembo, « Pour obtenir la pleine efficacité des freins, après avoir abaissé le véhicule,
        actionner la pédale de frein pour permettre aux plaquettes de se positionner correctement. » Selon Brembo, « Toujours
        respecter les instructions de rodage du constructeur du véhicule. » Selon HELLA, « Roder le système de freinage conformément
        à la directive du constructeur lors d''un parcours d''essai ».


        **Dans quel sens monter une plaquette qui porte une flèche ?** Selon ZF, « Si une flèche apparaît sur le Shim ou la
        plaque arrière de la plaquette, la plaquette de frein doit être monté de manière à ce que le sens de la flèche coïncide
        avec le sens de sortie du disque. » Selon ZF, la sortie du disque est la « direction dans laquelle le disque quitte
        l''étrier de frein en marche avant (flèche) ». Selon Brembo, « Avec les plaquettes asymétriques, la flèche est orientée
        dans le sens de rotation du disque en marche avant. »


        **Qui peut remplacer des plaquettes de frein ?** Selon HELLA, « Seul un personnel spécialisé et qualifié est autorisé
        à intervenir sur les systèmes de freinage. » Selon Brembo, « Les plaquettes ne doivent être remplacées que par un
        personnel compétent. » Selon ZF, « Les prescriptions et indications du fabricant du véhicule s''appliquent en principe
        avant toutes autres ! »'
      source_ids:
      - oem:bremboparts_remplacement_kit
      - oem:delphi_temoins_usure
      - oem:zf_installation_plaquettes
      - oem:hella_disques_frein_20261021
      truth_level: sourced
revision_of:
  path: wiki/gamme/plaquette-de-frein.md
  sha256: 64642c141f7ac36e6fad8bf1a7c8836568c70e17bda6329e92cdcada3aa62f01
content_hash: sha256:f55d1c8dbf80b6e7c740f2a204c5535b0f48d26d4debfa4461d305c41cc59b3a
---

## Définition

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Les plaquettes et les disques de frein comptent parmi les principales pièces d'usure des véhicules. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), la pression hydraulique du maître-cylindre agit sur les pistons de l'étrier, « générant la force nécessaire pour pousser les plaquettes contre les disques et ralentir ou arrêter le véhicule ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Étant donné que les plaquettes font partie du système de freinage et qu’elles représentent des composants de sécurité, toutes les opérations doivent être effectuées très soigneusement. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Les plaquettes de frein s'usent au fil du temps. »

## Rôle technique

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), la principale fonction des étriers de frein « est de transformer l’énergie hydraulique en force mécanique ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Cette transformation se produit lorsque la pression hydraulique du maître-cylindre agit sur les pistons de l'étrier, générant la force nécessaire pour pousser les plaquettes contre les disques et ralentir ou arrêter le véhicule. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), les pistons de l'étrier « transforment la pression hydraulique en force mécanique, qui est directement appliquée aux plaquettes ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), ces pistons « sont fabriqués dans une matière caractérisée par ses propriétés d’isolation thermique afin de limiter la transmission de la chaleur de la plaquette au liquide de frein ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), les ressorts de plaquettes de frein « ramènent les plaquettes dans leur position de repos après le freinage ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Les ressorts maintiennent également les plaquettes collées à leurs pistons respectifs. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), le corps d'étrier « doit résister aux contraintes, assurer l'assise des plaquettes sur le disque et accueillir les sièges des pistons ».

### Éléments d'une plaquette, selon ZF

- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), le shim est un « élément d'amortissement fixé sur la plaque arrière de la plaquette ».
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), le chanfrein est un « biseau pratiqué dans le matériau de la plaquette (sur une ou deux faces) ».
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), la rainure « garantit une évacuation rapide de l'eau, de la saleté et de la poussière ».
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), la tôle de guidage de la plaquette « maintient la plaquette en position, empêchant ainsi les cliquetis et garantit le retour en position initiale de la plaquette lorsque les freins sont relâchés ».
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), le ressort de piston « maintient la plaquette en position, côté piston ».
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), l'échancrure en quart-de-rond « induit sur la plaquette une surface de frottement non parallèle à la surface de frottement du disque, luttant ainsi contre l'usure en biais ».
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), la masse d'amortissement « sert de contrepoids en vue de réduire les vibrations et bruits ».
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), l'indicateur d'usure mécanique « émet un signal sonore en entrant en contact avec le disque de frein lorsque les plaquettes sont usées ».

### Témoins d'usure, selon Delphi

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Les témoins de plaquettes de frein actuels représentent une évolution par rapport aux languettes métalliques traditionnelles que l'on retrouve dans de nombreux systèmes de freinage plus anciens. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Les témoins d’usure électroniques éliminent les languettes en utilisant un petit capteur : une boucle de fil électrique traversée par un faible courant. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Au fur et à mesure qu'une plaquette s'use, la boucle est exposée et établit des contacts avec le rotor ou le disque, créant un circuit ouvert. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Cela allume le voyant du tableau de bord, indiquant qu’il est temps de remplacer les plaquettes de frein. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), les témoins les plus récents, « En plus de signaler aux conducteurs que les plaquettes sont usées, ils peuvent également évaluer le kilométrage restant. »

### Types d'étriers

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Les étriers flottants sont actionnés par des pistons (généralement un ou deux) situés d'un côté de l'étrier. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Les pistons poussent directement l’une des plaquettes contre le disque, tandis que l’autre plaquette est poussée par le corps de l'étrier flottant, qui glisse sur des guides spéciaux. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Les étriers flottants sont les plus répandus sur les véhicules d’entrée et de milieu de gamme ainsi que sur les véhicules utilitaires légers (VUL). »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Les étriers fixes se caractérisent par la rigidité de leur corps monobloc, qui est solidaire du système de suspension du véhicule. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Ils contiennent deux pistons opposés ou plus permettant l’actionnement des plaquettes de frein. »

## Symptômes & diagnostic

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11.

Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), « Si les plaquettes de frein ou accessoires sont mal montés, cela causera inévitablement des problèmes – dans la plupart des cas, des bruits de freinage ou une performance réduite des freins. »

Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), l'indicateur d'usure mécanique « émet un signal sonore en entrant en contact avec le disque de frein lorsque les plaquettes sont usées ».

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), les languettes métalliques traditionnelles se retrouvent « dans de nombreux systèmes de freinage plus anciens ».

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « En frottant contre les disques, celles-ci émettent un son strident fort, indiquant au conducteur que les plaquettes ont atteint leur niveau d'usure maximal. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), les plaquettes de frein se remplacent par essieu si « l’usure dépasse les limites, s’il y a une usure différenciée, si la surface présente des fissures ou de profondes rayures ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), lorsque le matériau de friction atteint une épaisseur que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) chiffre « ou lorsque le témoin de l’indicateur d’usure s’allume, il faut impérativement remplacer les plaquettes ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), les plaquettes de frein directionnelles sont des plaquettes « dont le montage du mauvais côté augmente le niveau de bruit au freinage et l’usure des plaquettes, et réduit les performances du système de freinage dans son ensemble ».

## Critères de choix selon le véhicule

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11.

Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), « Important ! Les prescriptions et indications du fabricant du véhicule s'appliquent en principe avant toutes autres ! »

Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), « En raison de nombreux types de plaquettes et accessoires disponibles, la procédure de montage correcte ou encore la bonne position des plaquettes dans l'étrier peuvent ne pas être claires. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), avant de commencer la procédure de remplacement, il faut « s’assurer que la pièce de rechange est adaptée à la marque et au modèle du véhicule ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Les disques [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) Kit EV et les plaquettes [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) Kit EV doivent toujours être montés ensemble. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « À chaque remplacement des disques, remplacer aussi leurs plaquettes. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Utiliser des plaquettes de frein neuves uniquement si l'épaisseur des disques de frein est supérieure à la valeur minimale (MIN TH). »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Bien que de nombreux systèmes d’usure des plaquettes de frein comportent un capteur situé à l’intérieur du véhicule, ce nombre peut varier - entre un et quatre - en fonction de la conception du système de freinage. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « La position du capteur peut également varier. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Les témoins d’usure électroniques les plus courants sont directement intégrés dans le matériau des plaquettes de frein et ne sont donc pas amovibles. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « D'autres sont montés sur la plaquette de frein elle-même. »

## Montage & erreurs fréquentes

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11. Ces consignes visent des situations différentes et ne se fondent pas en une seule conduite.

### Cadre posé par HELLA

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Seul un personnel spécialisé et qualifié est autorisé à intervenir sur les systèmes de freinage. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Pour toutes les réparations sur le système de freinage, veuillez respecter les consignes de sécurité et de maintenance indiquées par le constructeur ainsi que les instructions de montage spécifiques au produit. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), ses informations sont « destinées à être exploitées uniquement par des professionnels dûment qualifiés ».

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Les représentations schématiques, images et descriptions ne sont données qu’à titre d’explication et d’illustration du texte du document et ne peuvent pas être utilisées comme base pour la réparation. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « De nombreux détails doivent être pris en compte lors de leur remplacement pour que la sécurité soit garantie à l'issue de la réparation. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), sa consigne de réparation est représentée à titre d'exemple sur un modèle de véhicule, mais « peut également être appliquée sur d'autres modèles de véhicules possédant des étriers de frein de construction identique ».

### Cadre posé par la notice d'un kit de disques et de plaquettes

Les consignes attribuées ci-dessous à la notice du kit viennent de la notice de remplacement que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) publie pour son kit de disques et de plaquettes Kit EV.

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Les disques [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) Kit EV et les plaquettes [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) Kit EV doivent toujours être montés ensemble. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Leur association avec d’autres produits compromet le bon fonctionnement du KIT ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Les plaquettes ne doivent être remplacées que par un personnel compétent. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Un travail mal exécuté risque de rendre le système de freinage totalement inefficace. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Avant de commencer à opérer sur le système de freinage, placer sur le volant du véhicule un panneau d’avertissement indiquant que la voiture est en réparation, soulever le véhicule et garantir sa stabilité. »

### Règles de position, selon ZF

Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), « Important ! Les prescriptions et indications du fabricant du véhicule s'appliquent en principe avant toutes autres ! »

Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), « Cette astuce pratique ne permet pas de décrire toutes les mesures liées à la conception et modèles. »

- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Si une flèche apparaît sur le Shim ou la plaque arrière de la plaquette, la plaquette de frein doit être monté de manière à ce que le sens de la flèche coïncide avec le sens de sortie du disque. »
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), la sortie du disque est la « direction dans laquelle le disque quitte l'étrier de frein en marche avant (flèche) ».
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « La plaquette de frein dotée d'une échancrure doit être placée sur le côté piston (étriers à griffe et flottants). »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Dans le cas des étriers fixes, les quatre plaquettes d'un jeu peuvent également être toutes dotées d'une échancrure en quart-de-rond. »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « La position du côté biseauté d'une plaquette de frein est déterminée par une analyse complète des bruits. »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Dans la plupart des cas, la face biseautée se situe au niveau de l'entrée du disque. »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Dans le cas des plaquettes présentant des chanfreins de tailles différentes, ceci vaut pour le plus grand chanfrein. »
- Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), l'entrée du disque est la « direction dans laquelle le disque pénètre dans l'étrier de frein en marche avant (flèche) ».
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « La plaquette de frein dotée d'un ressort de piston riveté doit être placée sur le côté piston (étriers à griffe et flottants). »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Remarque : Il existe une série de plaquettes à ressorts devant également être ancrée sur le côté de la griffe du boîtier de l'étrier de frein ! »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Normalement, seules deux des quatre plaquettes composant un jeu de plaquettes sont dotées d'un indicateur d'usure mécanique ou électrique. »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Ceux-ci sont montés sur le côté piston des plaquettes symétriques car c'est là que l'usure la plus importante est à craindre. »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Le design d'un grand nombre de tôles de guidage de plaquettes rend la détermination de la position de montage impossible. »
- [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) : « Il faut ici impérativement se reporter aux documents correspondants. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Avec les plaquettes asymétriques, la flèche est orientée dans le sens de rotation du disque en marche avant. »

### Dépose, selon HELLA

- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le ressort de retenue est précontraint. Un relâchement brutal latéral peut provoquer des lésions. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Enlever l'étrier de frein par l'arrière. Retirer ensuite la plaquette de frein extérieure hors de l'étrier de frein. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Comme la plaquette de frein côté piston possède un ressort de retenue de plaquette dans le piston, tirer celui vers l'avant lors de la dépose. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Extraire le témoin d'usure hors de la plaquette. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Étant donné que le témoin d'usure perd sa capacité de rétention après avoir été déposé hors de la plaquette de frein, il doit être impérativement remplacé après le démontage ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Veiller à ne pas tordre ou plier le flexible de frein ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Afin d'éviter tout endommagement, ne pas laisser l'étrier de frein accroché au flexible ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Les pièces défectueuses doivent obligatoirement être remplacées ».

### Nettoyage et contrôle, selon HELLA

- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Nettoyer le support à l'aide d'un nettoyant pour freins ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le cas échéant, retirer avec précaution la corrosion sur les surfaces de guidage à l'aide d'une brosse métallique ou d'une lime ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Éviter impérativement tout endommagement mécanique des surfaces de guidage ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Nettoyer l'étrier de frein avec un nettoyant pour freins ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le manchon anti-poussière du piston de frein, les bouchons de protection et les manchons d'amortissement du guidage d'étrier ne doivent pas entrer en contact avec des huiles ou des graisses à base minérale. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Ces pièces peuvent être endommagées par le gonflement des élastomères. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Contrôler l'état du manchon anti-poussière du piston ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Vérifier l’absence de défauts sur le ressort de retenue et le remplacer le cas échéant ».
- Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), à partir d'un âge du véhicule que [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) chiffre, « il est recommandé de remplacer le ressort de retenue lors de la réparation des freins ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « L'infiltration d'eau et d'impuretés entraîne la corrosion des goujons de guidage et donc un fonctionnement réduit de l'étrier de frein. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Ceci entraîne alors un comportement de freinage unilatéral et une usure prématurée. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Contrôler les filetages ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Remplacer impérativement les vis endommagées ».

### Repose, selon HELLA

- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Utiliser des plaquettes de frein neuves uniquement si l'épaisseur des disques de frein est supérieure à la valeur minimale (MIN TH). »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Repousser le piston de frein jusqu'en butée à l'aide de l'outil de rappel. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Faire attention au niveau du liquide de frein dans le vase d'expansion en repoussant le piston. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le cas échéant, vider préalablement le vase. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Enduire les surfaces de contact nettoyées du support ( figure 2 ) d'étrier d'une fine couche de pâte non conductrice et exempte de métal. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Enduire la surface de contact (A) du piston de frein d'une fine couche de pâte. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Enduire les plaquettes de frein uniquement sur la tête de marteau (E), au niveau des surfaces de contact (F) de l'étrier de frein, d'une fine couche de pâte exempte de métal ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Placer la plaquette de frein extérieure dans le support d'étrier ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Placer la plaquette côté piston dans l'étrier de frein ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Après l'opération de nettoyage, enduire les surfaces de glissement des vis de positionnement d'une fine couche de graisse. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Utiliser exclusivement des graisses à base de silicone dans cette zone. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Poser l'étrier de frein puis le fixer à l'aide des vis de positionnement. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Respecter le couple de serrage ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Raccrocher le flexible de frein et le câble du témoin d'usure dans le support ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Vérifier si le flexible de frein n'est pas tordu et s'il est bien fixé dans le support. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Mettre en place le ressort de retenue ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Poser et raccorder le témoin d'usure neuf ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Veiller à la bonne fixation du témoin d'usure dans la plaquette de frein ».

### Après la repose, selon HELLA

- Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), la pédale de frein s'actionne à plusieurs reprises, sur une partie de sa course que [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) chiffre, « afin que les plaquettes et les pistons de frein atteignent leur position de travail ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Une pression de la pédale jusqu'en butée peut entraîner des endommagements du maître-cylindre de frein ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Contrôler le niveau du liquide de frein sur le vase d'expansion et le cas échéant, faire l'appoint jusqu'au repère » MAX.
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Si nécessaire, remplacer le liquide de frein ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Utiliser uniquement un liquide de frein neuf et homologué pour le type de véhicule. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Effectuer impérativement un contrôle de fonctionnement du système de freinage après la réparation. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Roder le système de freinage conformément à la directive du constructeur lors d'un parcours d'essai ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Effectuer un contrôle de fonctionnement du système de freinage sur le banc d'essai de freinage ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Dans ce contexte, veuillez respecter les instructions générales de rodage des disques et plaquettes de frein neufs ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Après avoir remplacé la plaquette de frein et le témoin d'usure, l'affichage de maintenance conditionnelle doit être remis à zéro avec un appareil de diagnostic approprié conformément à la directive du constructeur. »

### Dépose, selon la notice du kit

- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les ressorts qui retiennent les plaquettes sont sous contrainte. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les relâcher d’une façon contrôlée et les maintenir en place en utilisant le corps d’étrier. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas actionner le frein après la dépose des plaquettes. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Éviter toute fuite du liquide de frein contenu dans le réservoir et en retirer un peu si nécessaire. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « S’il est utilisé de façon impropre, le liquide de frein peut provoquer des dommages sérieux ou la corrosion des matériaux. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Respecter attentivement les prescriptions des fabricants du liquide de frein. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Utiliser un outil spécifique pour faire reculer les plaquettes, si nécessaire. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Avec les étriers flottants, commencer par le démontage des plaquettes de frein du côté du piston, puis faire coulisser l’étrier jusqu’à ce que les autres plaquettes puissent être déposées de l’axe (s’il est de ce type). »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Déposer les tôles, si présentes, et les remplacer si elles sont endommagées. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne démonter aucun type d’accessoire fixé au piston. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ceux-ci doivent être réparés professionnellement par un atelier agréé, en suivant les instructions du constructeur du véhicule. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas débrancher le tuyau d'alimentation de fluide de l’étrier. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Accrocher l’étrier de façon que le tuyau d'alimentation ne soit pas soumis à une traction. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas débrancher les tuyaux de frein. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Placer le corps d’étrier de façon à ne pas créer de tension sur les tuyaux de frein. »

### Nettoyage et contrôle, selon la notice du kit

- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Nettoyer le support, le corps d’étrier et les guides avec des détergents qui ne sont pas à base d’huiles minérales. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Remplacer les soufflets craquelés ou endommagés. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas nettoyer les composants du système de freinage avec de l'air comprimé, une brosse dure ou équivalents. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas soulever de poussières dont l’inhalation peut être nocive pour la santé. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Porter un masque lorsque l’on travaille dans une zone où l’aspiration est faible. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas dégraisser les guides et les ressorts qui requièrent des graisses spécifiques pour un bon fonctionnement. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Lorsque l’étrier coulisse difficilement, graisser légèrement les zones de coulissement avec de la graisse spéciale en suivant les instructions du constructeur du véhicule ou de l’étrier. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Le matériau de friction des plaquettes et les disques ne doivent pas entrer en contact avec les graisses utilisées parce que cela risque de compromettre le frein. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Si cela devait se produire, dégraisser les disques et utiliser d’autres plaquettes. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Remplacer les guides corrodées. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Vérifier l’épaisseur des plaquettes de frein et les remplacer par essieu si : l’usure dépasse les limites, s’il y a une usure différenciée, si la surface présente des fissures ou de profondes rayures. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Éliminer toute zone de corrosion sur le bord extérieur et intérieur de la surface de freinage du disque. »

### Repose, selon la notice du kit

- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Pour insérer les plaquettes neuves, faire reculer le piston. »
- Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), avec certains étriers fixes ou à corps fermé, que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) désigne par leur nombre de pistons, il faut « insérer des épaisseurs afin d’éviter le déplacement en dehors des autres pistons, pendant que l’on en fait reculer un ».
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Avec les étriers associés au système mécanique du frein de stationnement et au système correspondant de rattrapage du jeu, le piston doit être reculé jusqu’à la position initiale en le tournant ou en agissant sur la vis de réglage, selon le type d’étrier. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les nouvelles plaquettes de frein doivent se déplacer librement ».
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les surfaces de contact du support métallique plaquette/guides de l’étirer, tout comme celles support métallique/piston, doivent être légèrement graissées avec un produit spécial, en suivant les instructions du constructeur du véhicule. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Le cas échéant, appliquer de la graisse à l’arrière et sur les côtés des plaquettes. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les tôles qui ne sont pas corrodées, courbées ou renflées peuvent être remises en place. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Dans le cas contraire, elles doivent être remplacées par des neuves. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Si un indicateur d’usure est prévu, rebrancher le nouveau capteur ou celui existant, s’il n’est pas endommagé. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Insérer les goupilles de retenue, les ressorts et les colliers de retenue dans leur position avant le démontage. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Si les plaquettes sont dotées d’indicateurs d'usure, rebrancher les prises et les fiches. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Serrer les vis de fixation ou les axes de guidage. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les vis autobloquantes doivent être remplacées par des neuves, du même type. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Respecter le couple de serrage conseillé par le constructeur du véhicule. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Un couple de serrage erroné risque d’endommager le système de freinage. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les freins comprenant le mécanisme du frein à main et le système de rattrapage automatique du jeu doivent présenter le jeu exact (retour) après la répétition de quelques freinages. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Remplacer de la même façon les plaquettes de l’autre côté de l’essieu. »

### Après la repose, selon la notice du kit

- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Contrôler le niveau du liquide de frein dans le réservoir, et faire éventuellement l'appoint jusqu’au repère max. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Utiliser exclusivement du liquide de frein neuf, de la classe requise pour ce type particulier de véhicule. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « S’il n’est pas manipulé correctement, le liquide de frein peut provoquer de graves dommages. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Pour obtenir la pleine efficacité des freins, après avoir abaissé le véhicule, actionner la pédale de frein pour permettre aux plaquettes de se positionner correctement. »
- Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), cette opération se répète jusqu'à ce que la course de la pédale se stabilise à une part de la course totale que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) chiffre.
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « La course de la pédale ne doit pas changer lorsque l’on applique une force constante, même après une période prolongée. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Si la pression et sa stabilité ne sont pas obtenues, contrôler à nouveau tout le système de freinage. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Dans de telles conditions, le frein n’est pas utilisable. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Recontrôler si le système de freinage présente des fuites. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Effectuer des essais de freinage à vitesse réduite, en tenant compte du fait que lors des premiers freinages, l’efficacité du frein peut être inférieure. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas freiner avec une force excessive ou de façon continue pour essayer d'obtenir un rodage rapide de la plaquette au disque de frein. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Toujours respecter les instructions de rodage du constructeur du véhicule. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Lors des essais de freinage, respecter les règles du code de la route. »
- Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), durant l'essai sur route, il faut éviter de freiner brusquement et pendant plus d'une durée que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) chiffre.
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « L’essai sert à vérifier l’absence de bruits et de vibrations provenant des freins. »
- Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), le rodage à conseiller à l'utilisateur final consiste à parcourir une distance que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) chiffre, « en effectuant des freinages doux et courts, sans faire intervenir l’ABS ».
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Un mauvais rodage risque de compromettre l’efficacité du système de freinage. »

### Protection de l'intervenant et des pièces, selon la notice du kit

- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Toujours porter des gants lors des opérations de démontage et de remontage des composants présentant des arêtes coupantes. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Éviter le contact direct de la peau avec le matériau de friction des plaquettes et mâchoires parce que cela risque de provoquer des abrasions. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Éviter le contact de graisse et autres lubrifiants avec les surfaces de freinage du disque et des plaquettes parce que cela risque de rendre le système de freinage inefficace. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas mettre en contact le matériau de friction des plaquettes, les disques, les étriers ou les tuyaux de frein avec des graisses, huiles, autres lubrifiants ou produits dégraissants à base d’huile minérale parce que cela peut endommager le frein. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Remplacer ces pièces en cas de contamination, si nécessaire. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Les plaquettes de frein doivent être remplacées par essieu. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Ne pas utiliser d'outils pointus parce qu’une utilisation impropre risque de provoquer des dommages. »
- [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) : « Si l’on remarque des dommages lors de l’intervention sur le système de freinage, il faut les réparer. »

### Divergences déclarées

Les sources de cette fiche ne disent pas toutes la même chose sur les points ci-dessous. La fiche les rapporte sans trancher.

- Témoin d'usure à la repose. [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein) écrit des témoins d'usure qu'« il convient de les remplacer chaque fois que de nouvelles plaquettes sont installées » ; [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit que le témoin d'usure déposé « doit être impérativement remplacé après le démontage » ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) écrit « rebrancher le nouveau capteur ou celui existant, s’il n’est pas endommagé ». Les deux premières sources demandent un témoin neuf, la troisième admet le capteur existant.
- Graisse des guides et des vis. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit, pour les vis de positionnement, « Utiliser exclusivement des graisses à base de silicone dans cette zone. » ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) écrit de « graisser légèrement les zones de coulissement avec de la graisse spéciale en suivant les instructions du constructeur du véhicule ou de l’étrier ». Les deux sources ne nomment pas la même graisse.
- Produit appliqué sur la plaquette. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Enduire les plaquettes de frein uniquement sur la tête de marteau (E), au niveau des surfaces de contact (F) de l'étrier de frein, d'une fine couche de pâte exempte de métal » ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) écrit « Le cas échéant, appliquer de la graisse à l’arrière et sur les côtés des plaquettes. » Les zones et les produits nommés diffèrent.
- Brosse. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Le cas échéant, retirer avec précaution la corrosion sur les surfaces de guidage à l'aide d'une brosse métallique ou d'une lime » ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) écrit « Ne pas nettoyer les composants du système de freinage avec de l'air comprimé, une brosse dure ou équivalents. »
- Ressorts et tôles. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Vérifier l’absence de défauts sur le ressort de retenue et le remplacer le cas échéant » et recommande son remplacement à partir d'un âge du véhicule que [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) chiffre ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) écrit « Insérer les goupilles de retenue, les ressorts et les colliers de retenue dans leur position avant le démontage. » et ne fixe pas d'âge.
- Recul du piston. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Repousser le piston de frein jusqu'en butée à l'aide de l'outil de rappel. » ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) demande, sur certains étriers à plusieurs pistons, d'« insérer des épaisseurs afin d’éviter le déplacement en dehors des autres pistons, pendant que l’on en fait reculer un », et écrit, avec un frein de stationnement mécanique, que « le piston doit être reculé jusqu’à la position initiale en le tournant ou en agissant sur la vis de réglage, selon le type d’étrier ». Ces consignes visent des étriers différents.
- Disque souillé par une graisse. [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) écrit « Si cela devait se produire, dégraisser les disques et utiliser d’autres plaquettes. » et, ailleurs dans la même notice, « Remplacer ces pièces en cas de contamination, si nécessaire. » La même notice ne traite pas partout de la même façon le disque souillé.
- Course de la pédale après la repose. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) fait actionner la pédale sur une partie de sa course que [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) chiffre et écrit « Une pression de la pédale jusqu'en butée peut entraîner des endommagements du maître-cylindre de frein ! » ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) fait répéter l'opération jusqu'à ce que la course se stabilise à une part de la course totale que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) chiffre. Les deux chiffres diffèrent et ne mesurent pas la même chose.
- Rodage. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Roder le système de freinage conformément à la directive du constructeur lors d'un parcours d'essai » ; [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) écrit « Toujours respecter les instructions de rodage du constructeur du véhicule. » et chiffre par ailleurs une distance de rodage à conseiller à l'utilisateur final. Seule la notice du kit chiffre une distance.
- Épaisseur du disque à la pose de plaquettes neuves. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Utiliser des plaquettes de frein neuves uniquement si l'épaisseur des disques de frein est supérieure à la valeur minimale (MIN TH). » et, ailleurs, « uniquement si l'épaisseur des disques de frein n'est pas inférieure à la valeur minimale (MIN TH) ». Ces deux phrases ne traitent pas de la même façon une épaisseur égale à la valeur minimale.

## Entretien & bonnes pratiques

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11.

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Les plaquettes de frein s’usent et elles doivent, donc, être contrôlées à intervalles réguliers. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), lorsque le matériau de friction atteint une épaisseur que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) chiffre « ou lorsque le témoin de l’indicateur d’usure s’allume, il faut impérativement remplacer les plaquettes ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Les plaquettes de frein doivent être remplacées par essieu. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Cependant, le temps nécessaire pour ce faire peut varier considérablement. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Les conditions de la route, le style de conduite, la vitesse, la charge (du véhicule ?) et le type de plaquettes et de disques ont une incidence sur la rapidité à laquelle cela se produit, ce qui empêche les conducteurs et les techniciens de déterminer à quel moment l’entretien est nécessaire. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Les témoins d’usure étant conçus pour rompre, il convient de les remplacer chaque fois que de nouvelles plaquettes sont installées. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Il est également conseillé d’inspecter régulièrement les capteurs, entre les changements de plaquettes, et de les remplacer si nécessaire. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Au fil du temps, la chaleur dégagée par les freins peut endommager le câblage et les clips. »

Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Ils peuvent également être endommagés lors d'autres interventions sur le véhicule, telles que l'installation de nouveaux disques de frein. »

Le remplacement du témoin d'usure fait l'objet d'une divergence déclarée dans la section Montage. Cette fiche ne donne ni kilométrage ni valeur d'épaisseur.

## Marques & qualité

Les constats de cette section sont ceux que [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855) fait sur ses propres produits. Chacun n'a qu'une source et reste à confirmer par le département 11.

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Les boîtes de plaquettes, de disques et d’étriers de frein rénovés, de mâchoires et de tambours [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855) comportent toutes en effet le logo OE supplier. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Les plaquettes de frein [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855) sont soumises à un traitement thermique de surface (scorching), qui garantit une efficacité maximale même aux températures les plus élevées. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Généralement inexistant sur les plaquettes de qualité économique, le scorching permet l'élimination préventive des gaz susceptibles de provoquer une réduction significative du coefficient de friction entre le disque et la plaquette de frein à des températures élevées. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « On limite ainsi la perte d’efficacité au freinage (phénomène de fading ou patinage) et la performance au freinage reste donc constante. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), ses plaquettes de première monte assurent un haut niveau de confort au freinage « en partie grâce aux différentes couches en caoutchouc, acier et caoutchouc de la cale antibruit (anti-noise shim) ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), le montage des plaquettes « est facilité par une vaste gamme d’accessoires et kits de montage, contenus dans la boîte et par des instructions téléchargeables depuis le site [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855) ».

Cette fiche ne classe pas les marques.

### Homologation

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Ainsi, en Europe, l’homologation ECE R90, obligatoire pour commercialiser disques et plaquettes, figure systématiquement sur toutes les boites de disques et plaquettes [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855). »

## FAQ

**Quand faut-il remplacer les plaquettes de frein ?** Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), lorsque le matériau de friction atteint une épaisseur que [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501) chiffre « ou lorsque le témoin de l’indicateur d’usure s’allume, il faut impérativement remplacer les plaquettes ». Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), les plaquettes de frein se remplacent par essieu si « l’usure dépasse les limites, s’il y a une usure différenciée, si la surface présente des fissures ou de profondes rayures ». Cette fiche ne donne ni kilométrage ni valeur d'épaisseur.

**Faut-il changer les plaquettes des deux côtés ?** Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Les plaquettes de frein doivent être remplacées par essieu. » Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Remplacer de la même façon les plaquettes de l’autre côté de l’essieu. »

**Pourquoi une plaquette usée fait-elle un son strident ?** Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), les languettes métalliques traditionnelles se retrouvent « dans de nombreux systèmes de freinage plus anciens ». Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « En frottant contre les disques, celles-ci émettent un son strident fort, indiquant au conducteur que les plaquettes ont atteint leur niveau d'usure maximal. » Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), l'indicateur d'usure mécanique « émet un signal sonore en entrant en contact avec le disque de frein lorsque les plaquettes sont usées ».

**Faut-il remplacer le témoin d'usure avec les plaquettes ?** Selon [Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), « Les témoins d’usure étant conçus pour rompre, il convient de les remplacer chaque fois que de nouvelles plaquettes sont installées. » Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Étant donné que le témoin d'usure perd sa capacité de rétention après avoir été déposé hors de la plaquette de frein, il doit être impérativement remplacé après le démontage ! » Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Si un indicateur d’usure est prévu, rebrancher le nouveau capteur ou celui existant, s’il n’est pas endommagé. » Ces trois sources ne donnent pas la même consigne, et la fiche ne tranche pas.

**Pourquoi le freinage semble-t-il moins efficace juste après le remplacement ?** Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Effectuer des essais de freinage à vitesse réduite, en tenant compte du fait que lors des premiers freinages, l’efficacité du frein peut être inférieure. » Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Pour obtenir la pleine efficacité des freins, après avoir abaissé le véhicule, actionner la pédale de frein pour permettre aux plaquettes de se positionner correctement. » Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Toujours respecter les instructions de rodage du constructeur du véhicule. » Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Roder le système de freinage conformément à la directive du constructeur lors d'un parcours d'essai ».

**Dans quel sens monter une plaquette qui porte une flèche ?** Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), « Si une flèche apparaît sur le Shim ou la plaque arrière de la plaquette, la plaquette de frein doit être monté de manière à ce que le sens de la flèche coïncide avec le sens de sortie du disque. » Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), la sortie du disque est la « direction dans laquelle le disque quitte l'étrier de frein en marche avant (flèche) ». Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Avec les plaquettes asymétriques, la flèche est orientée dans le sens de rotation du disque en marche avant. »

**Qui peut remplacer des plaquettes de frein ?** Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Seul un personnel spécialisé et qualifié est autorisé à intervenir sur les systèmes de freinage. » Selon [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501), « Les plaquettes ne doivent être remplacées que par un personnel compétent. » Selon [ZF](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), « Les prescriptions et indications du fabricant du véhicule s'appliquent en principe avant toutes autres ! »

## Provenance & qualité

Cette fiche cite six captures : [la page d'atelier de ZF Aftermarket sur le montage des plaquettes de frein](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/) ; trois pages de Brembo ([étriers de frein](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), [pièce d'origine et pièce équivalente](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), [notice de remplacement des disques et des plaquettes du Kit EV](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501)) ; [la page de Delphi sur les témoins d'usure des plaquettes de frein](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein) ; [la page de HELLA sur le remplacement des disques, des plaquettes et des étriers de frein](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/).

Ces pages sont en français et leurs passages sont recopiés entre guillemets.

Les valeurs chiffrées que donnent ces captures ne sont pas reprises : âge du véhicule et course de pédale chez [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) ; épaisseur du matériau de friction, course de pédale, durée de freinage et distance de rodage chez [Brembo](https://www.bremboparts.com/europe/fr/support/montage-auto/instructions-pour-remplacer-les-disques-et-les-plaquettes-kit-ev-280501). Les dénombrements de pièces sont cités mot pour mot.

Aucune phrase de cette fiche n'a été qualifiée par le département 11.

Pour situer un bruit au freinage parmi les signes d'alerte du véhicule, voir [[signs]].
