---
schema_version: 2.0.0
id: gamme:disque-de-frein
entity_type: gamme
slug: disque-de-frein
title: Disque de frein
aliases:
- disques de frein
- disque frein
lang: fr
created_at: '2026-06-02'
updated_at: '2026-12-23'
truth_level: L2
source_refs:
- kind: raw
  path: sources/auto-captures/disque-de-frein/aftermarket-zf-com-wl-disque-de-frein-zf-broutement-c38b7a9a.md
  cid: sha256:46ef0642d8ac7f34b2930913a45db75b785acbcbc7b230ce3cbf0150ac81757a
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
  path: sources/auto-captures/disque-de-frein/hella-com-wl-hella-disques-20261021-eb410e50.md
  cid: sha256:665683c3441e6f45ae07ef85e393f48277fb5a7981ec94a5495539c55a51f7ca
  captured_at: '2026-10-20'
  confidence: medium
- kind: raw
  path: sources/auto-captures/disque-de-frein/asia-bremboparts-com-wl-brembo-epaisseur-20261021-119a1c97.md
  cid: sha256:04d85d5782f1cf454f0d8e58eddf3b7665f697c83f57639f3a53533c52212c1b
  captured_at: '2026-10-20'
  confidence: medium
- kind: external_url
  url: https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/
  captured_at: '2026-10-20'
- kind: external_url
  url: https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337
  captured_at: '2026-10-20'
provenance:
  ingested_by: skill:wiki-proposal-writer
  promoted_from: null
review_status: proposed
reviewed_by: null
reviewed_at: null
review_notes: Révision du 2026-12-23 (mandat KV, complément KV-1). Chaque phrase sourcée nomme son éditeur et reprend le passage
  de sa capture entre guillemets ; les passages de la page ZF, rédigée en anglais, sont traduits sans guillemets. Chaque phrase
  qui nomme un éditeur porte un lien vers la page capturée. Les valeurs chiffrées des captures ne sont pas reprises. Les divergences
  entre sources sont déclarées sans être tranchées (point « Divergences déclarées » de la section Montage) ; no_disputed_claims
  reste true sur cette base, à trancher par Marwane. Aucune phrase n'a été qualifiée par le département 11.
no_disputed_claims: true
confidence_score: 0.89
exportable:
  rag: false
  seo: false
  support: false
target_classes:
- KB_Knowledge
- KB_Catalog
diagnostic_relations:
- symptom_slug: brake_vibration_pedal
  system_slug: freinage
  relation_to_part: possible_cause
  part_role: hypothèse — selon ZF, le broutement désigne des vibrations de rotation du volant qui surviennent au freinage
    et s'accompagnent en général d'un bruit sourd ; selon ZF, la cause principale du broutement à froid est la variation d'épaisseur
    des disques de frein
  evidence:
    confidence: medium
    source_policy: 1_high
    reviewed: false
    diagnostic_safe: false
  sources:
  - oem_zf_trw_brake_judder
entity_data:
  pg_id: 82
  family: freinage
  related_parts:
  - plaquette-de-frein
  - etrier-de-frein
  intents:
  - diagnostic
  - achat
  - entretien
  - remplacement
  vlevel: V4
  kw_top: []
  references: []
  maintenance:
    educational_advice: Selon ZF, pour des raisons de sécurité (action de freinage inégale), les plaquettes et les disques
      de frein, les tambours et les mâchoires de frein doivent toujours être remplacés par jeux d'essieu complets.
    related_pages:
    - plaquette-de-frein
  editorial:
    function:
      content_md: 'Selon Brembo, la principale fonction des étriers de frein « est de transformer l’énergie hydraulique en
        force mécanique ».


        Selon Brembo, « Cette transformation se produit lorsque la pression hydraulique du maître-cylindre agit sur les pistons
        de l''étrier, générant la force nécessaire pour pousser les plaquettes contre les disques et ralentir ou arrêter le
        véhicule. »


        Selon Brembo, « On a en effet tendance, à tort, à croire que le disque de frein n''est pas sujet à l''usure. »


        Selon Brembo, « En fait, le phénomène qui provoque l''usure des plaquettes de frein entraîne également l''usure du
        disque de frein avec le temps. »


        Selon Brembo, « La réduction de l''épaisseur diminue la capacité de dissipation de la chaleur du disque et sa résistance
        mécanique ».'
      source_ids:
      - oem:bremboparts_technologie_etriers
      - oem:brembo_epaisseur_disque_20261021
      truth_level: sourced
    failure_symptoms:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11.


        ### Broutement au freinage, selon ZF


        Selon ZF, le broutement désigne des vibrations de rotation du volant qui surviennent au freinage et s''accompagnent
        en général d''un bruit sourd.


        Selon ZF, ces phénomènes se répartissent, selon leur cause, entre le broutement thermique, qui survient lors d''une
        décélération depuis une vitesse élevée, et le broutement à froid, qui peut survenir à toute vitesse.


        Selon ZF, ce phénomène peut avoir plusieurs causes ; il est donc nécessaire de contrôler soigneusement le véhicule
        et le système de freinage pour identifier le défaut et le corriger durablement.


        ### Broutement thermique, selon ZF


        Selon ZF, le broutement thermique s''accompagne d''un bruit sourd dont l''intensité peut varier pendant la décélération
        sans affecter le freinage.


        Selon ZF, il se manifeste aussi par des vibrations dans le volant et une pulsation dans la pédale de frein.


        Selon ZF, l''intensité du broutement pendant le freinage dépend de la force de freinage appliquée à ce moment (effort
        à la pédale).


        Selon ZF, les effets du broutement à chaud se reconnaissent en général à des taches disposées en cercle sur les surfaces
        de friction du disque de frein.


        Selon ZF, les pics locaux de température au freinage entraînent un transfert de matière de la plaquette vers le disque,
        une modification permanente de la structure de la fonte du disque, ou les deux.


        Selon ZF, la matière transférée est en général éliminée lors des freinages normaux.


        Selon ZF, les modifications locales de structure, appelées aussi formation de martensite, sont plus dures que la structure
        de base du matériau du disque et ne peuvent être enlevées que par usinage.


        Selon ZF, lors de la réparation d''un disque à taches martensitiques, il importe d''enlever entièrement les zones
        durcies sans atteindre l''épaisseur minimale du disque de frein ni passer en dessous.


        Selon ZF, pour prévenir les risques, le disque devrait toutefois idéalement être remplacé.


        ### Broutement à froid, selon ZF


        Selon ZF, le broutement à froid survient lors d''un freinage normal et se reconnaît à une pulsation de la pédale de
        frein, à des fluctuations de couple au volant, à des vibrations d''éléments de l''essieu et du châssis, ou à plusieurs
        de ces signes.


        Selon ZF, le broutement à froid peut survenir pratiquement à chaque freinage, quelle que soit la température.


        Selon ZF, les bruits du broutement à froid peuvent être plus ou moins forts selon la vitesse.


        Selon ZF, la cause principale du broutement à froid est la variation d''épaisseur des disques de frein.


        Selon ZF, des pièces de roulement défectueuses et un déséquilibre des roues peuvent aussi accentuer l''effet, comme
        pour le broutement thermique.


        Selon ZF, il est en outre recommandé de procéder à quelques contrôles de la même manière que dans la partie consacrée
        au broutement thermique.


        Selon ZF, ces contrôles portent sur l''état de fonctionnement du frein à disque, des roulements de roue, de la suspension
        des roues et des éléments de direction, ainsi que sur le réglage de l''essieu avant.


        Selon ZF, un défaut de faux-rond dû à un montage incorrect provoque, en roulant, un contact local entre la plaquette
        et le disque à chaque tour de roue, même sans actionner le frein.


        Selon ZF, bien que les forces de contact soient alors relativement faibles, une perte de matière (différence d''épaisseur)
        se produit à cet endroit du disque et mène au broutement à partir d''une certaine ampleur.


        Selon ZF, des variations d''épaisseur peuvent apparaître en roulant sous l''effet d''une usure localisée causée par
        des plaquettes de frein en contact partiel.


        Selon ZF, des plaquettes ou des pistons légèrement grippés en sont souvent la cause.


        Selon ZF, les autres causes sont un montage incorrect (saleté, corrosion, couple excessif d''une clé à chocs, etc.),
        les conditions d''utilisation, le style de conduite du conducteur et les conditions de circulation.


        Selon ZF, des variations d''épaisseur peuvent naître sur de longs trajets d''autoroute à freinages très légers, ce
        qui mène au broutement.


        Selon ZF, sur la plupart des disques de frein, cela peut se résorber par quelques cycles de freinage plus appuyés.


        Selon ZF, le conducteur perçoit une pulsation de la pédale de frein indépendante de la température (broutement à froid).


        ### Recherche de la cause, selon ZF


        Selon ZF, dans la plupart des cas, le broutement est causé par plusieurs facteurs, ce qui rend difficile d''en identifier
        clairement la cause première ; il est donc nécessaire de procéder pas à pas.


        - Selon ZF, déterminer d''abord si le broutement vient de l''essieu avant ou de l''essieu arrière.

        - Selon ZF, contrôler ensuite les composants de freinage, en commençant par la pédale de frein, puis le servofrein,
        le maître-cylindre, les conduites de frein et les flexibles de frein jusqu''aux freins de roue.

        - Selon ZF, pour des raisons de sécurité (action de freinage inégale), les plaquettes et les disques de frein, les
        tambours et les mâchoires de frein doivent toujours être remplacés par jeux d''essieu complets.

        - Selon ZF, il convient en outre de contrôler l''équilibrage des roues, leur voile axial, leur faux-rond radial et
        l''état de la bande de roulement des pneus.

        - Selon ZF, contrôler ensuite les réglages des essieux, la suspension des roues et les éléments de direction, et les
        régler ou les réparer si nécessaire.


        Selon ZF, les causes d''un faux-rond radial excessif, et donc de la naissance de variations d''épaisseur, ne sont
        pas très faciles à détecter.


        Selon ZF, souvent, seuls les disques et les plaquettes de frein sont remplacés sur les véhicules concernés, alors
        que mesurer les composants, et éventuellement les remplacer, pourrait localiser et supprimer le défaut dans une large
        mesure.'
      source_ids:
      - oem:oem_zf_trw_brake_judder
      truth_level: sourced
    selection_criteria:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11.


        Selon ZF, certains véhicules tendent à être plus sujets au broutement en raison de la forte sollicitation de leur
        système de freinage.


        Selon ZF, les systèmes de suspension modernes n''admettent que des tolérances bien plus faibles pour chaque composant.


        Selon ZF, les effets des variations d''épaisseur peuvent varier fortement d''un type de véhicule à l''autre et dépendent
        des facteurs de transmission des efforts décrits par la page et de la capacité d''amortissement des pièces d''essieu,
        de direction et de châssis.


        Selon HELLA, « Toujours remplacer les disques de frein par paires ».


        Selon Brembo, « il faut toujours remplacer les 2 disques de frein d''un même essieu, même si un seul disque a dépassé
        la tolérance d''usure ».


        Selon HELLA, « Utiliser des plaquettes de frein neuves uniquement si l''épaisseur des disques de frein n''est pas
        inférieure à la valeur minimale (MIN TH). »


        Selon Brembo, « À première vue, un disque de frein de qualité économie peut ressembler à une pièce d’origine, mais
        qu’en sera-t-il quelques mois plus tard ? »


        Selon Brembo, « Rien ne dit que le revêtement anticorrosion sera préservé après utilisation. »


        Selon Brembo, les produits de fabricants de composants standard « peuvent donc être soumis à des déformations de la
        piste de freinage (DTV) et à des oscillations du disque pendant la rotation (run out) ».


        Selon Brembo, « Pendant longtemps, il suffisait de regarder la surface et la finition d’un disque de frein pour savoir
        s''il était de bonne qualité. »


        Selon Brembo, « Ainsi, en Europe, l’homologation ECE R90, obligatoire pour commercialiser disques et plaquettes, figure
        systématiquement sur toutes les boites de disques et plaquettes Brembo. »'
      source_ids:
      - oem:oem_zf_trw_brake_judder
      - oem:hella_disques_frein_20261021
      - oem:brembo_epaisseur_disque_20261021
      - oem:bremboparts_oe_vs_equivalent
      truth_level: sourced
    replacement_guidance:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11. Ces consignes visent des
        situations différentes et ne se fondent pas en une seule conduite.


        ### Cadre posé par HELLA


        Selon HELLA, « Seul un personnel spécialisé et qualifié est autorisé à intervenir sur les systèmes de freinage. »


        Selon HELLA, « Pour toutes les réparations sur le système de freinage, veuillez respecter les consignes de sécurité
        et de maintenance indiquées par le constructeur ainsi que les instructions de montage spécifiques au produit. »


        Selon HELLA, « Toutes les informations mises à disposition sur ce site sont destinées à être exploitées uniquement
        par des professionnels dûment qualifiés. »


        Selon HELLA, « Cette page vous explique les opérations nécessaires pour la dépose et la pose de disques de frein,
        de plaquettes de frein et d''étiers de frein dans le cadre d''une réparation effectuée en bonne et due forme. »


        Selon HELLA, sa consigne de réparation est représentée à titre d''exemple sur un modèle de véhicule, mais « peut également
        être appliquée sur d''autres modèles de véhicules possédant des étriers de frein de construction identique ».


        Selon HELLA, « Les représentations schématiques, images et descriptions ne sont données qu’à titre d’explication et
        d’illustration du texte du document et ne peuvent pas être utilisées comme base pour la réparation. »


        Selon HELLA, « De nombreux détails doivent être pris en compte lors de leur remplacement pour que la sécurité soit
        garantie à l''issue de la réparation. »


        ### Remplacement du disque, dans l’ordre de la page HELLA


        - HELLA : « Avant la réparation, il est recommandé de vérifier l''absence de défauts sur tous les composants importants
        au niveau de l''essieu et du frein de roue, comme les pneus, le flexible de frein ou le bras de suspension. »

        - HELLA : « Les pièces défectueuses doivent obligatoirement être remplacées »

        - HELLA : « Veiller à ne pas tordre ou plier le flexible de frein »

        - HELLA : « Afin d''éviter tout endommagement, ne pas laisser l''étrier de frein accroché au flexible ! »

        - HELLA : « Contrôler la limite d''usure du disque de frein à l''aide d''un outil adapté. »

        - HELLA : « Placer la jauge de mesure à plusieurs points (A) sur l''anneau de friction et mesurer »

        - HELLA : « Comparer la valeur la plus faible à la valeur de consigne (épaisseur minimale) »

        - HELLA : « La valeur de consigne en millimètres est gravée sur le bord extérieur ou sur le corps du disque de frein.
        »

        - HELLA : « Si l''épaisseur est inférieure à la valeur de consigne, le disque de frein doit être remplacé »

        - HELLA : « Si le disque de frein est bloqué, taper avec précaution sur la base du corps de disque à l''aide d''un
        maillet en caoutchouc. »

        - HELLA : « Vérifier l''absence de corrosion et de dommages sur la surface »

        - HELLA : « Vérifier l''absence de dommages au niveau du filetage »

        - HELLA : « Éliminer les impuretés et les traces de corrosion à l''aide d''un outil adapté »

        - HELLA : « Des défauts de planéité au niveau de la surface de contact peuvent déformer le disque de frein et le voiler
        ! »

        - HELLA : « La surface de contact du moyeu de roue doit être intacte, exempte de rouille, propre et métalliquement
        à nu. »

        - HELLA : « Pour protéger la surface de contact de la corrosion, la pulvériser d''huile puis essuyer avec un chiffon
        non pelucheux. »

        - HELLA : « Ne pas graisser la surface du moyeu de roue après l''avoir nettoyée ! »

        - HELLA : « De la graisse peut être projetée sur le frein par rotation. »

        - HELLA : « Le couple de serrage des jantes n''est plus garanti. »

        - HELLA : « Monter le disque de frein puis le fixer à l''aide de la vis de fixation. »

        - HELLA : « Respecter le couple de serrage ! »

        - HELLA : « Nettoyer le disque de frein après avoir monté l''étrier. »

        - HELLA : « L''anneau de friction doit être exempt d''impuretés et de graisse »

        - HELLA : « Le corps du disque et les filetages doivent être propres et exempts de corps étrangers »

        - HELLA : « Nettoyer la surface de contact de la jante avant de monter la roue »

        - HELLA : « Respecter le couple de serrage des boulons de roue ! »

        - HELLA : « Le contrôle de la concentricité du disque de frein est une action importante à réaliser après avoir posé
        un disque de frein neuf. »


        ### Après le remontage, selon HELLA


        - Selon HELLA, la pédale de frein s''actionne à plusieurs reprises, sur une partie de sa course que HELLA chiffre,
        « afin que les plaquettes et les pistons de frein atteignent leur position de travail ».

        - HELLA : « Une pression de la pédale jusqu''en butée peut entraîner des endommagements du maître-cylindre de frein
        ! »

        - HELLA : « Contrôler le niveau du liquide de frein sur le vase d''expansion et le cas échéant, faire l''appoint jusqu''au
        repère » MAX.

        - HELLA : « Si nécessaire, remplacer le liquide de frein »

        - HELLA : « Utiliser uniquement un liquide de frein neuf et homologué pour le type de véhicule. »

        - HELLA : « Effectuer impérativement un contrôle de fonctionnement du système de freinage après la réparation. »

        - HELLA : « Roder le système de freinage conformément à la directive du constructeur lors d''un parcours d''essai
        »

        - HELLA : « Effectuer un contrôle de fonctionnement du système de freinage sur le banc d''essai de freinage »

        - HELLA : « Dans ce contexte, veuillez respecter les instructions générales de rodage des disques et plaquettes de
        frein neufs ! »


        ### Autres mises en garde de la même page HELLA (plaquettes, étrier, témoin d’usure)


        Les étapes de la page HELLA propres aux plaquettes, à l''étrier et au témoin d''usure ne sont pas toutes reprises
        dans cette fiche ; ses mises en garde le sont ci-dessous.


        - HELLA : « Le ressort de retenue est précontraint. Un relâchement brutal latéral peut provoquer des lésions. »

        - HELLA : « Vérifier l’absence de défauts sur le ressort de retenue et le remplacer le cas échéant »

        - Selon HELLA, à partir d''un âge du véhicule que HELLA chiffre, « il est recommandé de remplacer le ressort de retenue
        lors de la réparation des freins ».

        - HELLA : « Enduire les plaquettes de frein uniquement sur la tête de marteau (E), au niveau des surfaces de contact
        (F) de l''étrier de frein, d''une fine couche de pâte exempte de métal »

        - HELLA : « L''infiltration d''eau et d''impuretés entraîne la corrosion des goujons de guidage et donc un fonctionnement
        réduit de l''étrier de frein. »

        - HELLA : « Ceci entraîne alors un comportement de freinage unilatéral et une usure prématurée. »

        - HELLA : « Étant donné que le témoin d''usure perd sa capacité de rétention après avoir été déposé hors de la plaquette
        de frein, il doit être impérativement remplacé après le démontage ! »

        - HELLA : « Éviter impérativement tout endommagement mécanique des surfaces de guidage ! »

        - HELLA : « Le cas échéant, retirer avec précaution la corrosion sur les surfaces de guidage à l''aide d''une brosse
        métallique ou d''une lime »

        - HELLA : « Nettoyer le support à l''aide d''un nettoyant pour freins »

        - HELLA : « Nettoyer l''étrier de frein avec un nettoyant pour freins »

        - HELLA : « Le manchon anti-poussière du piston de frein, les bouchons de protection et les manchons d''amortissement
        du guidage d''étrier ne doivent pas entrer en contact avec des huiles ou des graisses à base minérale. »

        - HELLA : « Ces pièces peuvent être endommagées par le gonflement des élastomères. »

        - HELLA : « Faire attention au niveau du liquide de frein dans le vase d''expansion en repoussant le piston. »

        - HELLA : « Le cas échéant, vider préalablement le vase. »

        - HELLA : « Remplacer impérativement les vis endommagées »

        - HELLA : « Utiliser exclusivement des graisses à base de silicone dans cette zone. »

        - HELLA : « Vérifier si le flexible de frein n''est pas tordu et s''il est bien fixé dans le support. »

        - HELLA : « Après avoir remplacé la plaquette de frein et le témoin d''usure, l''affichage de maintenance conditionnelle
        doit être remis à zéro avec un appareil de diagnostic approprié conformément à la directive du constructeur. »


        ### Serrage


        Selon Brembo, « Le remplacement doit être effectué conformément aux spécifications du constructeur, en utilisant une
        clé dynamométrique pour serrer les vis au couple préconisé et en suivant la séquence de serrage indiquée. »


        ### Moyeu de roue et voile du disque, selon ZF


        Selon ZF, des moyeux de roue voilés et sales entraînent des disques de frein voilés, du broutement, un disque de frein
        chargé d''un seul côté, une répartition inégale de la température, une usure accrue des rotules et des roulements
        de roue et un risque de desserrage des boulons de roue.


        Selon ZF, une étape de contrôle consiste à vérifier la surface d''appui du moyeu de roue, rapidement et simplement,
        à l''aide d''un réglet.


        Selon ZF, si un jour de lumière est visible, le moyeu de roue est à remplacer immédiatement.


        Selon ZF, le disque de frein ne peut être monté sans crainte que si le moyeu de roue présente une surface plane.


        Selon ZF, le même effet se produit si, après le remplacement des disques de frein, trop de graisse est appliquée sur
        le moyeu de roue après son nettoyage.


        Selon ZF, le disque de frein ne repose alors pas uniformément sur la bride et un léger voile du disque apparaît, qui
        grandit avec le temps jusqu''à ce que le conducteur remarque les symptômes.


        Selon ZF, le voile axial des disques de frein se contrôle sur le frein monté, au comparateur, sur plusieurs tours
        de roue.


        Selon ZF, un résultat satisfaisant peut être obtenu en positionnant le disque de frein sur le moyeu, par rapport aux
        alésages de fixation, de façon à obtenir la valeur mesurée la plus faible.


        Selon ZF, si nécessaire, ce résultat doit être optimisé par l''échange ou la combinaison des composants qui l''influencent
        (moyeu, disque de frein, roulement).


        Selon ZF, un soin exceptionnel doit être porté à la propreté et à l''état irréprochable des surfaces de contact et
        des portées.


        Selon ZF, le moyeu peut lui aussi être responsable d''un voile excessif du disque et doit être mesuré quant à son
        faux-rond radial.


        Selon ZF, pour des écarts plus importants, le moyeu de roue ou le roulement de roue doit être examiné et remplacé
        si nécessaire.


        Selon ZF, la variation d''épaisseur de l''anneau de friction peut se mesurer à l''atelier, avec une précision suffisante,
        au moyen d''un micromètre de précision.


        ### Divergences déclarées


        Les sources de cette fiche ne disent pas toutes la même chose sur les points ci-dessous. La fiche les rapporte sans
        trancher.


        - Seuil de l''épaisseur minimale. HELLA écrit « Si l''épaisseur est inférieure à la valeur de consigne, le disque
        de frein doit être remplacé », puis « Utiliser des plaquettes de frein neuves uniquement si l''épaisseur des disques
        de frein est supérieure à la valeur minimale (MIN TH). » et, ailleurs, « uniquement si l''épaisseur des disques de
        frein n''est pas inférieure à la valeur minimale (MIN TH) » ; Brembo écrit « Si la mesure effectuée donne des valeurs
        inférieures à MIN TH, il faut remplacer le disque de frein. » Ces phrases ne traitent pas de la même façon une épaisseur
        égale à la valeur minimale.

        - Graisse sur le moyeu. HELLA écrit « Ne pas graisser la surface du moyeu de roue après l''avoir nettoyée ! » et demande,
        pour protéger la surface de contact de la corrosion, de « la pulvériser d''huile puis essuyer avec un chiffon non
        pelucheux » ; ZF met en cause l''application de trop de graisse sur le moyeu de roue après son nettoyage.

        - Moyeu défectueux. ZF demande le remplacement immédiat du moyeu de roue quand un jour de lumière est visible au réglet
        et, pour des écarts de faux-rond plus importants, l''examen du moyeu de roue ou du roulement de roue et son remplacement
        si nécessaire.

        - Serrage. Brembo demande d''opérer « en utilisant une clé dynamométrique pour serrer les vis au couple préconisé
        et en suivant la séquence de serrage indiquée » ; HELLA écrit « Respecter le couple de serrage ! » et « Respecter
        le couple de serrage des boulons de roue ! », sans nommer de clé dynamométrique ni d''ordre de serrage.

        - Points de mesure de l''épaisseur. HELLA demande de « Placer la jauge de mesure à plusieurs points (A) sur l''anneau
        de friction et mesurer » ; Brembo fixe un nombre minimal de points de mesure, non repris ici.

        - Étendue du remplacement. ZF demande le remplacement des plaquettes et des disques de frein, des tambours et des
        mâchoires de frein par jeux d''essieu complets ; Brembo écrit qu''« il faut toujours remplacer les 2 disques de frein
        d''un même essieu, même si un seul disque a dépassé la tolérance d''usure » ; HELLA écrit « Toujours remplacer les
        disques de frein par paires ».

        - Zones durcies du disque. ZF décrit leur enlèvement complet par usinage sans atteindre l''épaisseur minimale du disque,
        et indique que le disque devrait idéalement être remplacé pour prévenir les risques.'
      source_ids:
      - oem:hella_disques_frein_20261021
      - oem:brembo_epaisseur_disque_20261021
      - oem:oem_zf_trw_brake_judder
      truth_level: sourced
    faq:
      content_md: '**Le volant tremble au freinage : le disque est-il voilé ?** Selon ZF, la cause principale du broutement
        à froid est la variation d''épaisseur des disques de frein. Selon ZF, dans la plupart des cas, le broutement est causé
        par plusieurs facteurs, ce qui rend difficile d''en identifier clairement la cause première. Selon ZF, il est donc
        nécessaire de procéder pas à pas pour identifier la cause.


        **Que signifie MIN TH sur un disque de frein ?** HELLA écrit « MIN TH = Minimum Thickness (épaisseur minimale) ».
        Selon HELLA, « La valeur de consigne en millimètres est gravée sur le bord extérieur ou sur le corps du disque de
        frein. » Selon Brembo, « Si la mesure effectuée donne des valeurs inférieures à MIN TH, il faut remplacer le disque
        de frein. »


        **Faut-il changer les deux disques d''un même essieu ?** Selon Brembo, « il faut toujours remplacer les 2 disques
        de frein d''un même essieu, même si un seul disque a dépassé la tolérance d''usure ». Selon HELLA, « Toujours remplacer
        les disques de frein par paires ». Selon ZF, pour des raisons de sécurité (action de freinage inégale), les plaquettes
        et les disques de frein doivent toujours être remplacés par jeux d''essieu complets.


        **Un disque doit-il avoir un léger voile pour que les plaquettes se dégagent ?** Selon ZF, c''est une idée reçue répandue,
        et ce n''est absolument pas le cas.


        **Changer disques et plaquettes suffit-il à supprimer le broutement ?** Selon ZF, souvent, seuls les disques et les
        plaquettes de frein sont remplacés sur les véhicules concernés, alors que mesurer les composants, et éventuellement
        les remplacer, pourrait localiser et supprimer le défaut dans une large mesure.


        **Quand faut-il changer un disque de frein ?** Selon HELLA, « Si l''épaisseur est inférieure à la valeur de consigne,
        le disque de frein doit être remplacé ». Selon Brembo, « Si la mesure effectuée donne des valeurs inférieures à MIN
        TH, il faut remplacer le disque de frein. » Selon Brembo, « Toutes les pièces trouvées défectueuses à chaque inspection
        doivent être remplacées. » Cette fiche ne donne ni kilométrage ni valeur d''épaisseur.'
      source_ids:
      - oem:oem_zf_trw_brake_judder
      - oem:hella_disques_frein_20261021
      - oem:brembo_epaisseur_disque_20261021
      truth_level: sourced
    maintenance_interval:
      content_md: 'Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une
        consigne ou un constat porté par une seule source est à confirmer par le département 11.


        Selon Brembo, la limite d''usure du disque de frein est « un paramètre fondamental qui doit être pris en compte lors
        des contrôles périodiques ».


        Selon Brembo, « Pour bien mesurer l''épaisseur minimale du disque de frein, il est nécessaire d''utiliser une jauge.
        »


        Selon Brembo, « La valeur la plus basse doit être prise en compte pour l''ensemble du disque. »


        Selon Brembo, « Cette valeur doit être comparée à la valeur indiquée sur le disque et identifiée par l''abréviation
        MIN TH = (Minimum Thickness), suivie de la cote en millimètres. »


        Selon Brembo, « Si la mesure effectuée donne des valeurs inférieures à MIN TH, il faut remplacer le disque de frein.
        »


        Selon HELLA, « Comparer la valeur la plus faible à la valeur de consigne (épaisseur minimale) ».


        Selon Brembo, « Pour assurer la sécurité du conducteur et des passagers, il faut contrôler régulièrement l''ensemble
        du système de freinage. »


        Selon Brembo, « On a ainsi la certitude que les freins fonctionnent correctement et on évite les ruptures ou les dommages.
        »


        Selon Brembo, « Toutes les pièces trouvées défectueuses à chaque inspection doivent être remplacées. »


        Selon Brembo, « Il est également important d''effectuer un contrôle visuel de l''état des disques de frein lors de
        l''inspection, que celle-ci soit planifiée ou pas. »


        Cette fiche ne donne aucune valeur d''épaisseur en millimètres ni aucune périodicité.


        ### Disque trop usé


        Selon Brembo, « La limite d''usure du disque de frein peut être définie comme l''épaisseur en dessous de laquelle
        l''efficacité de l''action de freinage n''est pas garantie. »


        Selon Brembo, « La réduction de l''épaisseur diminue la capacité de dissipation de la chaleur du disque et sa résistance
        mécanique, ce qui entraîne une série de problèmes et de dysfonctionnements critiques ».


        - Brembo cite « la formation de criques thermiques sur la piste de freinage, dues à l''augmentation de la température
        et à la réduction de l''épaisseur ».

        - Brembo cite « la déformation du disque avec apparition de vibrations et de bruit ».

        - Brembo cite « l''allongement de la course de la pédale, dû à la réduction de l''épaisseur de la piste de freinage
        ».


        Selon Brembo, « Dans les cas extrêmes, l''usure du disque de frein peut également provoquer une fuite par le piston
        de l''étrier de frein, ainsi que la sortie des plaquettes de frein de leur emplacement dans l''étrier ou leur blocage.
        »


        Selon Brembo, « En plus des problèmes ci-dessus, l''utilisation d''un disque usé pourrait également entraîner l''apparition
        d''autres phénomènes très dangereux, notamment en cas de conduite du véhicule dans des conditions extrêmes, comme
        par exemple le vapor lock (ou bouchon de vapeur) ou le fading (ou patinage). »


        Selon Brembo, « La haute température du disque associée à un grand nombre de freinages - par exemple sur une route
        de montagne - peut entraîner une augmentation de la température du liquide contenu dans le système de freinage » au-delà
        d''une valeur que Brembo chiffre.


        Selon Brembo, « La surchauffe du liquide de frein se traduisant par la formation de bulles de vapeur à l''intérieur
        du circuit est appelée vapor lock (ou bouchon de vapeur). »


        Selon Brembo, « Ces bulles de vapeur étant compressibles, la pression de la pédale de frein, même à fond, ne provoque
        pas de décélération. »


        Selon Brembo, « Le phénomène de fading est lui-aussi lié à l''augmentation de la température due à la réduction de
        l''épaisseur du disque de frein et à l''utilisation intensive du véhicule. »


        Selon Brembo, « L''augmentation de la température entraîne une réduction du coefficient de friction entre la plaquette
        et le disque de frein et donc une augmentation de la distance de freinage. »'
      source_ids:
      - oem:brembo_epaisseur_disque_20261021
      - oem:hella_disques_frein_20261021
      truth_level: sourced
content_hash: sha256:f36e3001833f5d98c7c0413f6ea6c64c2b17bd919bc040ee67dec2d6e176a55e
---

## Définition

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Les plaquettes et les disques de frein comptent parmi les principales pièces d'usure des véhicules. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), la pression hydraulique du maître-cylindre agit sur les pistons de l'étrier, « générant la force nécessaire pour pousser les plaquettes contre les disques et ralentir ou arrêter le véhicule ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Historiquement, les disques de frein étaient fabriqués en fonte et, aujourd'hui encore, la majorité des véhicules en circulation utilisent ce matériau, à l'exception de supercars exclusives qui utilisent le carbone-céramique. »

## Rôle technique

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), la principale fonction des étriers de frein « est de transformer l’énergie hydraulique en force mécanique ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Cette transformation se produit lorsque la pression hydraulique du maître-cylindre agit sur les pistons de l'étrier, générant la force nécessaire pour pousser les plaquettes contre les disques et ralentir ou arrêter le véhicule. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « On a en effet tendance, à tort, à croire que le disque de frein n'est pas sujet à l'usure. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « En fait, le phénomène qui provoque l'usure des plaquettes de frein entraîne également l'usure du disque de frein avec le temps. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « La réduction de l'épaisseur diminue la capacité de dissipation de la chaleur du disque et sa résistance mécanique ».

## Fonctionnement

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), dans un étrier flottant, « Les pistons poussent directement l’une des plaquettes contre le disque, tandis que l’autre plaquette est poussée par le corps de l'étrier flottant, qui glisse sur des guides spéciaux. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), « Les étriers fixes se caractérisent par la rigidité de leur corps monobloc, qui est solidaire du système de suspension du véhicule. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), le corps d'étrier « doit résister aux contraintes, assurer l'assise des plaquettes sur le disque et accueillir les sièges des pistons ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), les joints d'étanchéité de l'étrier « ramènent le piston en position de travail si la déformation latérale du disque le pousse vers l'arrière (fonction knock-back) ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), le terme fonte « couvre de nombreux alliages qui se distinguent par leur composition chimique et donc par leurs performances ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), les disques modernes « contiennent par exemple une chambre de ventilation pour dissiper la chaleur le plus rapidement possible, ce qui est impossible à voir sans disséquer le disque ».

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), l'idée répandue selon laquelle un disque de frein doit présenter un léger voile pour que les plaquettes se dégagent du disque après le freinage est fausse.

## Symptômes & diagnostic

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11.

### Broutement au freinage, selon ZF

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le broutement désigne des vibrations de rotation du volant qui surviennent au freinage et s'accompagnent en général d'un bruit sourd.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), ces phénomènes se répartissent, selon leur cause, entre le broutement thermique, qui survient lors d'une décélération depuis une vitesse élevée, et le broutement à froid, qui peut survenir à toute vitesse.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), ce phénomène peut avoir plusieurs causes ; il est donc nécessaire de contrôler soigneusement le véhicule et le système de freinage pour identifier le défaut et le corriger durablement.

### Broutement thermique, selon ZF

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le broutement thermique s'accompagne d'un bruit sourd dont l'intensité peut varier pendant la décélération sans affecter le freinage.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), il se manifeste aussi par des vibrations dans le volant et une pulsation dans la pédale de frein.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), l'intensité du broutement pendant le freinage dépend de la force de freinage appliquée à ce moment (effort à la pédale).

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les effets du broutement à chaud se reconnaissent en général à des taches disposées en cercle sur les surfaces de friction du disque de frein.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les pics locaux de température au freinage entraînent un transfert de matière de la plaquette vers le disque, une modification permanente de la structure de la fonte du disque, ou les deux.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), la matière transférée est en général éliminée lors des freinages normaux.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les modifications locales de structure, appelées aussi formation de martensite, sont plus dures que la structure de base du matériau du disque et ne peuvent être enlevées que par usinage.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), lors de la réparation d'un disque à taches martensitiques, il importe d'enlever entièrement les zones durcies sans atteindre l'épaisseur minimale du disque de frein ni passer en dessous.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), pour prévenir les risques, le disque devrait toutefois idéalement être remplacé.

### Broutement à froid, selon ZF

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le broutement à froid survient lors d'un freinage normal et se reconnaît à une pulsation de la pédale de frein, à des fluctuations de couple au volant, à des vibrations d'éléments de l'essieu et du châssis, ou à plusieurs de ces signes.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le broutement à froid peut survenir pratiquement à chaque freinage, quelle que soit la température.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les bruits du broutement à froid peuvent être plus ou moins forts selon la vitesse.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), la cause principale du broutement à froid est la variation d'épaisseur des disques de frein.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), des pièces de roulement défectueuses et un déséquilibre des roues peuvent aussi accentuer l'effet, comme pour le broutement thermique.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), il est en outre recommandé de procéder à quelques contrôles de la même manière que dans la partie consacrée au broutement thermique.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), ces contrôles portent sur l'état de fonctionnement du frein à disque, des roulements de roue, de la suspension des roues et des éléments de direction, ainsi que sur le réglage de l'essieu avant.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), un défaut de faux-rond dû à un montage incorrect provoque, en roulant, un contact local entre la plaquette et le disque à chaque tour de roue, même sans actionner le frein.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), bien que les forces de contact soient alors relativement faibles, une perte de matière (différence d'épaisseur) se produit à cet endroit du disque et mène au broutement à partir d'une certaine ampleur.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), des variations d'épaisseur peuvent apparaître en roulant sous l'effet d'une usure localisée causée par des plaquettes de frein en contact partiel.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), des plaquettes ou des pistons légèrement grippés en sont souvent la cause.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les autres causes sont un montage incorrect (saleté, corrosion, couple excessif d'une clé à chocs, etc.), les conditions d'utilisation, le style de conduite du conducteur et les conditions de circulation.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), des variations d'épaisseur peuvent naître sur de longs trajets d'autoroute à freinages très légers, ce qui mène au broutement.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), sur la plupart des disques de frein, cela peut se résorber par quelques cycles de freinage plus appuyés.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le conducteur perçoit une pulsation de la pédale de frein indépendante de la température (broutement à froid).

### Recherche de la cause, selon ZF

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), dans la plupart des cas, le broutement est causé par plusieurs facteurs, ce qui rend difficile d'en identifier clairement la cause première ; il est donc nécessaire de procéder pas à pas.

- Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), déterminer d'abord si le broutement vient de l'essieu avant ou de l'essieu arrière.
- Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), contrôler ensuite les composants de freinage, en commençant par la pédale de frein, puis le servofrein, le maître-cylindre, les conduites de frein et les flexibles de frein jusqu'aux freins de roue.
- Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), pour des raisons de sécurité (action de freinage inégale), les plaquettes et les disques de frein, les tambours et les mâchoires de frein doivent toujours être remplacés par jeux d'essieu complets.
- Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), il convient en outre de contrôler l'équilibrage des roues, leur voile axial, leur faux-rond radial et l'état de la bande de roulement des pneus.
- Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), contrôler ensuite les réglages des essieux, la suspension des roues et les éléments de direction, et les régler ou les réparer si nécessaire.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les causes d'un faux-rond radial excessif, et donc de la naissance de variations d'épaisseur, ne sont pas très faciles à détecter.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), souvent, seuls les disques et les plaquettes de frein sont remplacés sur les véhicules concernés, alors que mesurer les composants, et éventuellement les remplacer, pourrait localiser et supprimer le défaut dans une large mesure.

## Critères de choix selon le véhicule

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), certains véhicules tendent à être plus sujets au broutement en raison de la forte sollicitation de leur système de freinage.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les systèmes de suspension modernes n'admettent que des tolérances bien plus faibles pour chaque composant.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), les effets des variations d'épaisseur peuvent varier fortement d'un type de véhicule à l'autre et dépendent des facteurs de transmission des efforts décrits par la page et de la capacité d'amortissement des pièces d'essieu, de direction et de châssis.

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Toujours remplacer les disques de frein par paires ».

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « il faut toujours remplacer les 2 disques de frein d'un même essieu, même si un seul disque a dépassé la tolérance d'usure ».

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Utiliser des plaquettes de frein neuves uniquement si l'épaisseur des disques de frein n'est pas inférieure à la valeur minimale (MIN TH). »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « À première vue, un disque de frein de qualité économie peut ressembler à une pièce d’origine, mais qu’en sera-t-il quelques mois plus tard ? »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Rien ne dit que le revêtement anticorrosion sera préservé après utilisation. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), les produits de fabricants de composants standard « peuvent donc être soumis à des déformations de la piste de freinage (DTV) et à des oscillations du disque pendant la rotation (run out) ».

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Pendant longtemps, il suffisait de regarder la surface et la finition d’un disque de frein pour savoir s'il était de bonne qualité. »

Selon [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855), « Ainsi, en Europe, l’homologation ECE R90, obligatoire pour commercialiser disques et plaquettes, figure systématiquement sur toutes les boites de disques et plaquettes [Brembo](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855). »

## Montage & erreurs fréquentes

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11. Ces consignes visent des situations différentes et ne se fondent pas en une seule conduite.

### Cadre posé par HELLA

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Seul un personnel spécialisé et qualifié est autorisé à intervenir sur les systèmes de freinage. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Pour toutes les réparations sur le système de freinage, veuillez respecter les consignes de sécurité et de maintenance indiquées par le constructeur ainsi que les instructions de montage spécifiques au produit. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Toutes les informations mises à disposition sur ce site sont destinées à être exploitées uniquement par des professionnels dûment qualifiés. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Cette page vous explique les opérations nécessaires pour la dépose et la pose de disques de frein, de plaquettes de frein et d'étiers de frein dans le cadre d'une réparation effectuée en bonne et due forme. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), sa consigne de réparation est représentée à titre d'exemple sur un modèle de véhicule, mais « peut également être appliquée sur d'autres modèles de véhicules possédant des étriers de frein de construction identique ».

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Les représentations schématiques, images et descriptions ne sont données qu’à titre d’explication et d’illustration du texte du document et ne peuvent pas être utilisées comme base pour la réparation. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « De nombreux détails doivent être pris en compte lors de leur remplacement pour que la sécurité soit garantie à l'issue de la réparation. »

### Remplacement du disque, dans l’ordre de la page HELLA

- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Avant la réparation, il est recommandé de vérifier l'absence de défauts sur tous les composants importants au niveau de l'essieu et du frein de roue, comme les pneus, le flexible de frein ou le bras de suspension. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Les pièces défectueuses doivent obligatoirement être remplacées »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Veiller à ne pas tordre ou plier le flexible de frein »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Afin d'éviter tout endommagement, ne pas laisser l'étrier de frein accroché au flexible ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Contrôler la limite d'usure du disque de frein à l'aide d'un outil adapté. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Placer la jauge de mesure à plusieurs points (A) sur l'anneau de friction et mesurer »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Comparer la valeur la plus faible à la valeur de consigne (épaisseur minimale) »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « La valeur de consigne en millimètres est gravée sur le bord extérieur ou sur le corps du disque de frein. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Si l'épaisseur est inférieure à la valeur de consigne, le disque de frein doit être remplacé »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Si le disque de frein est bloqué, taper avec précaution sur la base du corps de disque à l'aide d'un maillet en caoutchouc. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Vérifier l'absence de corrosion et de dommages sur la surface »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Vérifier l'absence de dommages au niveau du filetage »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Éliminer les impuretés et les traces de corrosion à l'aide d'un outil adapté »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Des défauts de planéité au niveau de la surface de contact peuvent déformer le disque de frein et le voiler ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « La surface de contact du moyeu de roue doit être intacte, exempte de rouille, propre et métalliquement à nu. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Pour protéger la surface de contact de la corrosion, la pulvériser d'huile puis essuyer avec un chiffon non pelucheux. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Ne pas graisser la surface du moyeu de roue après l'avoir nettoyée ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « De la graisse peut être projetée sur le frein par rotation. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le couple de serrage des jantes n'est plus garanti. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Monter le disque de frein puis le fixer à l'aide de la vis de fixation. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Respecter le couple de serrage ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Nettoyer le disque de frein après avoir monté l'étrier. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « L'anneau de friction doit être exempt d'impuretés et de graisse »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le corps du disque et les filetages doivent être propres et exempts de corps étrangers »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Nettoyer la surface de contact de la jante avant de monter la roue »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Respecter le couple de serrage des boulons de roue ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le contrôle de la concentricité du disque de frein est une action importante à réaliser après avoir posé un disque de frein neuf. »

### Après le remontage, selon HELLA

- Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), la pédale de frein s'actionne à plusieurs reprises, sur une partie de sa course que [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) chiffre, « afin que les plaquettes et les pistons de frein atteignent leur position de travail ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Une pression de la pédale jusqu'en butée peut entraîner des endommagements du maître-cylindre de frein ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Contrôler le niveau du liquide de frein sur le vase d'expansion et le cas échéant, faire l'appoint jusqu'au repère » MAX.
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Si nécessaire, remplacer le liquide de frein »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Utiliser uniquement un liquide de frein neuf et homologué pour le type de véhicule. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Effectuer impérativement un contrôle de fonctionnement du système de freinage après la réparation. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Roder le système de freinage conformément à la directive du constructeur lors d'un parcours d'essai »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Effectuer un contrôle de fonctionnement du système de freinage sur le banc d'essai de freinage »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Dans ce contexte, veuillez respecter les instructions générales de rodage des disques et plaquettes de frein neufs ! »

### Autres mises en garde de la même page HELLA (plaquettes, étrier, témoin d’usure)

Les étapes de la page [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) propres aux plaquettes, à l'étrier et au témoin d'usure ne sont pas toutes reprises dans cette fiche ; ses mises en garde le sont ci-dessous.

- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le ressort de retenue est précontraint. Un relâchement brutal latéral peut provoquer des lésions. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Vérifier l’absence de défauts sur le ressort de retenue et le remplacer le cas échéant »
- Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), à partir d'un âge du véhicule que [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) chiffre, « il est recommandé de remplacer le ressort de retenue lors de la réparation des freins ».
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Enduire les plaquettes de frein uniquement sur la tête de marteau (E), au niveau des surfaces de contact (F) de l'étrier de frein, d'une fine couche de pâte exempte de métal »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « L'infiltration d'eau et d'impuretés entraîne la corrosion des goujons de guidage et donc un fonctionnement réduit de l'étrier de frein. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Ceci entraîne alors un comportement de freinage unilatéral et une usure prématurée. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Étant donné que le témoin d'usure perd sa capacité de rétention après avoir été déposé hors de la plaquette de frein, il doit être impérativement remplacé après le démontage ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Éviter impérativement tout endommagement mécanique des surfaces de guidage ! »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le cas échéant, retirer avec précaution la corrosion sur les surfaces de guidage à l'aide d'une brosse métallique ou d'une lime »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Nettoyer le support à l'aide d'un nettoyant pour freins »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Nettoyer l'étrier de frein avec un nettoyant pour freins »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le manchon anti-poussière du piston de frein, les bouchons de protection et les manchons d'amortissement du guidage d'étrier ne doivent pas entrer en contact avec des huiles ou des graisses à base minérale. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Ces pièces peuvent être endommagées par le gonflement des élastomères. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Faire attention au niveau du liquide de frein dans le vase d'expansion en repoussant le piston. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Le cas échéant, vider préalablement le vase. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Remplacer impérativement les vis endommagées »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Utiliser exclusivement des graisses à base de silicone dans cette zone. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Vérifier si le flexible de frein n'est pas tordu et s'il est bien fixé dans le support. »
- [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) : « Après avoir remplacé la plaquette de frein et le témoin d'usure, l'affichage de maintenance conditionnelle doit être remis à zéro avec un appareil de diagnostic approprié conformément à la directive du constructeur. »

### Serrage

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Le remplacement doit être effectué conformément aux spécifications du constructeur, en utilisant une clé dynamométrique pour serrer les vis au couple préconisé et en suivant la séquence de serrage indiquée. »

### Moyeu de roue et voile du disque, selon ZF

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), des moyeux de roue voilés et sales entraînent des disques de frein voilés, du broutement, un disque de frein chargé d'un seul côté, une répartition inégale de la température, une usure accrue des rotules et des roulements de roue et un risque de desserrage des boulons de roue.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), une étape de contrôle consiste à vérifier la surface d'appui du moyeu de roue, rapidement et simplement, à l'aide d'un réglet.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), si un jour de lumière est visible, le moyeu de roue est à remplacer immédiatement.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le disque de frein ne peut être monté sans crainte que si le moyeu de roue présente une surface plane.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le même effet se produit si, après le remplacement des disques de frein, trop de graisse est appliquée sur le moyeu de roue après son nettoyage.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le disque de frein ne repose alors pas uniformément sur la bride et un léger voile du disque apparaît, qui grandit avec le temps jusqu'à ce que le conducteur remarque les symptômes.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le voile axial des disques de frein se contrôle sur le frein monté, au comparateur, sur plusieurs tours de roue.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), un résultat satisfaisant peut être obtenu en positionnant le disque de frein sur le moyeu, par rapport aux alésages de fixation, de façon à obtenir la valeur mesurée la plus faible.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), si nécessaire, ce résultat doit être optimisé par l'échange ou la combinaison des composants qui l'influencent (moyeu, disque de frein, roulement).

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), un soin exceptionnel doit être porté à la propreté et à l'état irréprochable des surfaces de contact et des portées.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), le moyeu peut lui aussi être responsable d'un voile excessif du disque et doit être mesuré quant à son faux-rond radial.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), pour des écarts plus importants, le moyeu de roue ou le roulement de roue doit être examiné et remplacé si nécessaire.

Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), la variation d'épaisseur de l'anneau de friction peut se mesurer à l'atelier, avec une précision suffisante, au moyen d'un micromètre de précision.

### Divergences déclarées

Les sources de cette fiche ne disent pas toutes la même chose sur les points ci-dessous. La fiche les rapporte sans trancher.

- Seuil de l'épaisseur minimale. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Si l'épaisseur est inférieure à la valeur de consigne, le disque de frein doit être remplacé », puis « Utiliser des plaquettes de frein neuves uniquement si l'épaisseur des disques de frein est supérieure à la valeur minimale (MIN TH). » et, ailleurs, « uniquement si l'épaisseur des disques de frein n'est pas inférieure à la valeur minimale (MIN TH) » ; [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) écrit « Si la mesure effectuée donne des valeurs inférieures à MIN TH, il faut remplacer le disque de frein. » Ces phrases ne traitent pas de la même façon une épaisseur égale à la valeur minimale.
- Graisse sur le moyeu. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Ne pas graisser la surface du moyeu de roue après l'avoir nettoyée ! » et demande, pour protéger la surface de contact de la corrosion, de « la pulvériser d'huile puis essuyer avec un chiffon non pelucheux » ; [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/) met en cause l'application de trop de graisse sur le moyeu de roue après son nettoyage.
- Moyeu défectueux. [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/) demande le remplacement immédiat du moyeu de roue quand un jour de lumière est visible au réglet et, pour des écarts de faux-rond plus importants, l'examen du moyeu de roue ou du roulement de roue et son remplacement si nécessaire.
- Serrage. [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) demande d'opérer « en utilisant une clé dynamométrique pour serrer les vis au couple préconisé et en suivant la séquence de serrage indiquée » ; [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Respecter le couple de serrage ! » et « Respecter le couple de serrage des boulons de roue ! », sans nommer de clé dynamométrique ni d'ordre de serrage.
- Points de mesure de l'épaisseur. [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) demande de « Placer la jauge de mesure à plusieurs points (A) sur l'anneau de friction et mesurer » ; [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) fixe un nombre minimal de points de mesure, non repris ici.
- Étendue du remplacement. [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/) demande le remplacement des plaquettes et des disques de frein, des tambours et des mâchoires de frein par jeux d'essieu complets ; [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) écrit qu'« il faut toujours remplacer les 2 disques de frein d'un même essieu, même si un seul disque a dépassé la tolérance d'usure » ; [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « Toujours remplacer les disques de frein par paires ».
- Zones durcies du disque. [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/) décrit leur enlèvement complet par usinage sans atteindre l'épaisseur minimale du disque, et indique que le disque devrait idéalement être remplacé pour prévenir les risques.

## FAQ

**Le volant tremble au freinage : le disque est-il voilé ?** Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), la cause principale du broutement à froid est la variation d'épaisseur des disques de frein. Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), dans la plupart des cas, le broutement est causé par plusieurs facteurs, ce qui rend difficile d'en identifier clairement la cause première. Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), il est donc nécessaire de procéder pas à pas pour identifier la cause.

**Que signifie MIN TH sur un disque de frein ?** [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/) écrit « MIN TH = Minimum Thickness (épaisseur minimale) ». Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « La valeur de consigne en millimètres est gravée sur le bord extérieur ou sur le corps du disque de frein. » Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Si la mesure effectuée donne des valeurs inférieures à MIN TH, il faut remplacer le disque de frein. »

**Faut-il changer les deux disques d'un même essieu ?** Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « il faut toujours remplacer les 2 disques de frein d'un même essieu, même si un seul disque a dépassé la tolérance d'usure ». Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Toujours remplacer les disques de frein par paires ». Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), pour des raisons de sécurité (action de freinage inégale), les plaquettes et les disques de frein doivent toujours être remplacés par jeux d'essieu complets.

**Un disque doit-il avoir un léger voile pour que les plaquettes se dégagent ?** Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), c'est une idée reçue répandue, et ce n'est absolument pas le cas.

**Changer disques et plaquettes suffit-il à supprimer le broutement ?** Selon [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), souvent, seuls les disques et les plaquettes de frein sont remplacés sur les véhicules concernés, alors que mesurer les composants, et éventuellement les remplacer, pourrait localiser et supprimer le défaut dans une large mesure.

**Quand faut-il changer un disque de frein ?** Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Si l'épaisseur est inférieure à la valeur de consigne, le disque de frein doit être remplacé ». Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Si la mesure effectuée donne des valeurs inférieures à MIN TH, il faut remplacer le disque de frein. » Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Toutes les pièces trouvées défectueuses à chaque inspection doivent être remplacées. » Cette fiche ne donne ni kilométrage ni valeur d'épaisseur.

## Entretien et limite d’usure

Les consignes et constats de cette section sont ceux de leurs sources, nommées dans chaque phrase. Une consigne ou un constat porté par une seule source est à confirmer par le département 11.

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), la limite d'usure du disque de frein est « un paramètre fondamental qui doit être pris en compte lors des contrôles périodiques ».

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Pour bien mesurer l'épaisseur minimale du disque de frein, il est nécessaire d'utiliser une jauge. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « La valeur la plus basse doit être prise en compte pour l'ensemble du disque. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Cette valeur doit être comparée à la valeur indiquée sur le disque et identifiée par l'abréviation MIN TH = (Minimum Thickness), suivie de la cote en millimètres. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Si la mesure effectuée donne des valeurs inférieures à MIN TH, il faut remplacer le disque de frein. »

Selon [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), « Comparer la valeur la plus faible à la valeur de consigne (épaisseur minimale) ».

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Pour assurer la sécurité du conducteur et des passagers, il faut contrôler régulièrement l'ensemble du système de freinage. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « On a ainsi la certitude que les freins fonctionnent correctement et on évite les ruptures ou les dommages. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Toutes les pièces trouvées défectueuses à chaque inspection doivent être remplacées. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Il est également important d'effectuer un contrôle visuel de l'état des disques de frein lors de l'inspection, que celle-ci soit planifiée ou pas. »

Cette fiche ne donne aucune valeur d'épaisseur en millimètres ni aucune périodicité.

### Disque trop usé

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « La limite d'usure du disque de frein peut être définie comme l'épaisseur en dessous de laquelle l'efficacité de l'action de freinage n'est pas garantie. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « La réduction de l'épaisseur diminue la capacité de dissipation de la chaleur du disque et sa résistance mécanique, ce qui entraîne une série de problèmes et de dysfonctionnements critiques ».

- [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) cite « la formation de criques thermiques sur la piste de freinage, dues à l'augmentation de la température et à la réduction de l'épaisseur ».
- [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) cite « la déformation du disque avec apparition de vibrations et de bruit ».
- [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) cite « l'allongement de la course de la pédale, dû à la réduction de l'épaisseur de la piste de freinage ».

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Dans les cas extrêmes, l'usure du disque de frein peut également provoquer une fuite par le piston de l'étrier de frein, ainsi que la sortie des plaquettes de frein de leur emplacement dans l'étrier ou leur blocage. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « En plus des problèmes ci-dessus, l'utilisation d'un disque usé pourrait également entraîner l'apparition d'autres phénomènes très dangereux, notamment en cas de conduite du véhicule dans des conditions extrêmes, comme par exemple le vapor lock (ou bouchon de vapeur) ou le fading (ou patinage). »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « La haute température du disque associée à un grand nombre de freinages - par exemple sur une route de montagne - peut entraîner une augmentation de la température du liquide contenu dans le système de freinage » au-delà d'une valeur que [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) chiffre.

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « La surchauffe du liquide de frein se traduisant par la formation de bulles de vapeur à l'intérieur du circuit est appelée vapor lock (ou bouchon de vapeur). »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Ces bulles de vapeur étant compressibles, la pression de la pédale de frein, même à fond, ne provoque pas de décélération. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « Le phénomène de fading est lui-aussi lié à l'augmentation de la température due à la réduction de l'épaisseur du disque de frein et à l'utilisation intensive du véhicule. »

Selon [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), « L'augmentation de la température entraîne une réduction du coefficient de friction entre la plaquette et le disque de frein et donc une augmentation de la distance de freinage. »

## Provenance & qualité

Cette fiche cite cinq captures : [la page d'atelier de ZF Aftermarket (TRW) sur le broutement](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/), rédigée en anglais ; trois pages de Brembo ([épaisseur minimale du disque de frein](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), [étriers de frein](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), [pièce d'origine et pièce équivalente](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855)) ; [la page de HELLA sur le remplacement des disques, des plaquettes et des étriers de frein](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/).

Les passages des pages en français sont recopiés entre guillemets. Ceux de la page [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/) sont traduits, sans guillemets.

Les valeurs chiffrées que donnent ces captures ne sont pas reprises, chacune n'ayant qu'une source : tolérances de voile et de variation d'épaisseur et plages de fréquence chez [ZF](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/) ; température, nombre de points de mesure et fréquence de remplacement des disques chez [Brembo](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337) ; âge du véhicule et course de pédale chez [HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/).

Aucune phrase de cette fiche n'a été qualifiée par le département 11.

Voir aussi : [[plaquette-de-frein]].
