---
schema_version: 2.0.0
id: gamme:disque-de-frein
entity_type: gamme
slug: disque-de-frein
title: Disque de frein
aliases:
- disques de frein
- disque frein
- disque de frein ventilé
lang: fr
created_at: '2026-06-02'
updated_at: '2026-12-11'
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
- kind: raw
  path: sources/official-originals/ue-directive-2014-45-fr-jo-l127.xhtml
  cid: sha256:b3bf917d314d1681fb8e1c80e2360612c9dd56af5ff7cff6280a06f516ef8d9c
  captured_at: '2026-12-02'
  confidence: high
- kind: raw
  path: sources/auto-captures/disque-de-frein/bremboparts-com-wl-disque-de-frein-brembo-indications-rodage-7d2b1cca.md
  cid: sha256:b6d6b4e8881db384a182ac2853ac0fddcd5e772f176a51ee426f99c2d1e3809d
  captured_at: '2026-12-07'
  confidence: medium
- kind: raw
  path: sources/auto-captures/disque-de-frein/hella-com-wl-disque-de-frein-hella-epaisseur-minimale-202612-92c0c6d1.md
  cid: sha256:b1b43226d6352c226e9dc731bc4566e9a36e9b02edc8e8aa959bfa4c5817b0a1
  captured_at: '2026-12-07'
  confidence: medium
- kind: raw
  path: sources/web-research/disque-de-frein/direct-20261211-source-index.json
  cid: sha256:88efc339639a00015b3371d954e5680ed53cd76a55d98af8373f660c10eef921
  captured_at: '2026-12-11'
  confidence: medium
- kind: external_url
  url: https://www.hella.com/techworld/fr/ti/pdf/indication-sur-le-rodage-des-disques-de-frein/indication-sur-le-rodage-des-disques-de-frein.pdf
  captured_at: '2026-12-11'
- kind: external_url
  url: https://www.hella.com/techworld/fr/ti/pdf/disque-de-frein/disque-de-frein.pdf
  captured_at: '2026-12-11'
- kind: external_url
  url: https://service.tesla.com/docs/Public/diy/models/fr_ca/GUID-D49F81B4-8E10-4A24-871E-5EF2F30C8285.html
  captured_at: '2026-12-11'
- kind: external_url
  url: https://bremboparts.com/fr/media/page/documents/c896e687-b042-4d1e-adf9-87119fef4500
  captured_at: '2026-12-11'
provenance:
  ingested_by: skill:wiki-proposal-writer
  promoted_from: null
review_status: proposed
reviewed_by: null
reviewed_at: null
review_notes: 'Complément proposé le 2026-12-11 (session Claude Code sous le skill automecanik-digital-intelligence, pour le département 06) : remplacement à épaisseur inférieure ou égale à MIN TH (Brembo et HELLA), contrôle de l''épaisseur avant de monter des plaquettes neuves, disque fissuré ou profondément rayé, examen des autres organes avant remplacement, nettoyage et absence d''huile ou de graisse, serrage au couple et dans l''ordre prescrits (sans valeur), rodage et effets d''un rodage mal fait. Corrigé le soir même après relecture (HE-4) : les faits ajoutés ont deux groupes d''éditeurs distincts ; les précautions de sécurité à une seule source (rodage selon HELLA et Brembo, contrôles avant de reprendre la route, réserve professionnelle, graisse sur le moyeu, taches et usure excessive selon Brembo) restent avec leur portée et la mention « à confirmer », soumises au département 11 ; égalité avec MIN TH harmonisée dans le bloc editorial.faq ; conversion d''énergie réintroduite (HELLA, Brembo) ; la comparaison héritée « réduite de plus de moitié » est marquée valeur chiffrée à une source, soumise au 11 ; faits hérités listés à part avec leur statut (Provenance & qualité) ; deux captures déjà présentes dans RAW (Brembo indications et rodage, HELLA épaisseur minimale) sont ajoutées aux source_refs, leurs entrées du catalogue restent to_capture (activation = geste owner) ; la notice de rodage HELLA (PDF) n''est pas archivée et n''est citée que par URL, avec son passage dans automecanik-raw sources/web-research/disque-de-frein/direct-20261211-source-index.json (PR RAW #90, brouillon). Blocs entity_data.editorial inchangés. Aucune cote, couple ni intervalle chiffré ajouté. Faits de sécurité et consignes opératoires soumis à la qualification du département 11 ; drapeaux de sécurité inchangés, aucune promotion demandée. Révision HE-13 : carte réalignée sur le texte (égalité à MIN TH ancrée sur les pages HELLA et Brembo qui la portent, réserve professionnelle HELLA), lien vers la fiche plaquette de frein, dates retirées de la prose de Provenance (historique : log.md), confidence_score et content_hash recalculés par leurs méthodes. Notes antérieures : Réécrite 2026-10-11 : chaque affirmation repose sur l''une de deux
  pages archivées dans RAW (sources/auto-captures/disque-de-frein/, PR RAW #69) —
  une page d''atelier d''équipementier sur le broutement, rédigée en anglais et reformulée
  en français dans la fiche (la capture RAW reste dans sa langue d''origine), et un
  article d''encyclopédie en français sur le frein à disque, en corroboration seulement
  (confiance plafonnée à low). Les deux références external_url désignent les mêmes
  pages que les références raw (même document, pas une source indépendante). Retirés
  faute de preuve archivée ou par règle de sécurité : noms de marques et d''équipementiers,
  prix, cotes et tolérances chiffrées (variation d''épaisseur, voile, faux-rond, épaisseur
  minimale gravée), températures, fréquences, homologation des disques de rechange,
  couples de serrage, couronne ABS, VIN, revêtements anticorrosion, relation brake_noise_metallic
  et source bosch_fad_2020. Aucune valeur chiffrée n''est publiée. diagnostic_relations[]
  : deux hypothèses (brake_vibration_pedal, brake_noise_grinding), reviewed=false,
  diagnostic_safe=false. Complément 2026-10-21 : deux pages d''équipementiers archivées
  pour MIN TH et remplacement par paire. Les anciennes entrées manual_review ne sont
  pas levées. Droits des captures unknown. Mandat 09 du 2026-11-30 : les deux références
  external_url, copies des pages ZF et Wikipédia déjà archivées en RAW, sont retirées
  (même document). Corps inchangé ; décision humaine de sécurité attendue, drapeaux
  inchangés. Suite du 2026-12-02 : les 17 affirmations tirées de l''article d''encyclopédie
  sont réexaminées, 7 réattribuées à des pages Brembo et HELLA archivées (reformulées
  sur le passage), 10 retirées faute de preuve équipementier ; l''article n''est plus
  cité. Bloc decision_brief retiré (5 erreurs de schéma ; archivé dans _audit/wiki-13-propositions-20261130/suite-20261202/).
  Qualificatif « indépendants » retiré. content_hash recalculé. Décision humaine de
  sécurité toujours attendue, aucune affirmation n''est validée par cette édition.
  Mandat 09 du 2026-12-03 (lot RDW / EUR-Lex) : paragraphe « contrôle technique »
  ajouté dans Entretien et limite d’usure, ancré sur la directive 2014/45/UE, annexe
  I, point 1.1.14 (texte original FR archivé dans RAW, source eu_dir_2014_45_controle_technique
  to_capture). Contrôle visuel seulement : aucune cote, aucun seuil de réparation,
  aucune gravité. Corps antérieur inchangé, drapeaux de sécurité inchangés, décision
  humaine de sécurité toujours attendue. Le 2026-12-03, attribution visible de la
  directive ajoutée dans Provenance & qualité (© Union européenne, extraits reformulés).
  Mandat 09, gamme 82, du 2026-12-07 : FAQ « voilé ? » réécrite (une vibration ne suffit
  pas à conclure au voile ; variation d''épaisseur au micromètre en plusieurs points,
  distincte du voile au comparateur sur plusieurs tours, page ZF/TRW active) et question
  MIN TH ajoutée (pages Brembo et HELLA actives), entrées de carte ajoutées. Égalité avec
  MIN TH : le texte dit « égale ou inférieure » d''après deux archives RAW d''éditeurs distincts,
  HELLA (hella_epaisseur_minimale_20261207) et Brembo (brembo_indications_rodage_20261207),
  qui disent « inférieure ou égale » ; toutes deux to_capture au catalogue (activation = geste owner). Aucun
  chiffre ajouté, drapeaux de sécurité inchangés, décision humaine de sécurité toujours
  attendue. Suite du 2026-12-07 : pages HELLA (égalité avec la valeur de consigne)
  et Delphi (variation d''épaisseur et voile) capturées dans RAW, inscrites au catalogue
  en to_capture ; Delphi reste hors de la carte jusqu''à son activation ; HELLA y appuie l''égalité
  avec Brembo (voir plus haut), en attente d''activation. Rectification du même jour :
  la page Brembo « Indications et rodage » (capturée dans RAW, en to_capture) porte aussi
  l''égalité ; elle est documentée par deux fabricants distincts, HELLA et Brembo, et non
  par une seule source. Selon P10 du journal des principes,
  le verrou des fiches de sécurité est fermé et aucune relecture humaine n''en tient lieu.'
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
  part_role: 'hypothèse — broutement : vibrations au volant et pulsation de la pédale
    au freinage ; selon la page d''atelier, la cause principale du broutement à froid
    est la variation d''épaisseur du disque, souvent due à un faux-rond de montage
    (moyeu sale, voilé ou trop graissé)'
  evidence:
    confidence: medium
    source_policy: 1_high
    reviewed: false
    diagnostic_safe: false
  sources:
  - oem_zf_trw_brake_judder
- symptom_slug: brake_noise_grinding
  system_slug: freinage
  relation_to_part: possible_cause
  part_role: hypothèse indirecte — selon la page d'atelier, le broutement au freinage
    est en général accompagné d'un bruit sourd ; la page ne rattache ce bruit au disque
    qu'à travers le broutement (variation d'épaisseur, dépôt de matière, zones durcies)
  evidence:
    confidence: low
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
    educational_advice: Remplacer disques et plaquettes par essieu complet ; au montage,
      veiller à un moyeu propre, plan et sans excès de graisse ; en cas de broutement,
      faire rechercher la cause pas à pas plutôt que de changer seulement les disques
      et les plaquettes.
    related_pages:
    - plaquette-de-frein
  editorial:
    function:
      content_md: 'La pression hydraulique venue du maître-cylindre agit sur les pistons de l''étrier, qui
        poussent les plaquettes contre le disque. Le disque doit aussi dissiper la chaleur : quand il s''amincit,
        sa capacité de dissipation diminue et il peut se déformer.'
      source_ids:
      - oem:brembo_epaisseur_disque_20261021
      - oem:bremboparts_technologie_etriers
      truth_level: sourced
    failure_symptoms:
      content_md: '> Un symptôme seul ne désigne pas le disque de frein : le broutement a souvent plusieurs
        causes. La recherche de la cause relève de l''outil de diagnostic, pas de cette fiche.


        **Broutement au freinage** — le broutement désigne des vibrations de rotation du volant qui apparaissent
        au freinage, en général accompagnées d''un bruit sourd. Selon leur cause, on distingue le broutement
        thermique, qui apparaît en décélérant depuis une vitesse élevée, et le broutement à froid, qui peut
        apparaître à toute vitesse.


        **Broutement thermique** — il se manifeste par un bruit sourd, dont l''intensité peut varier pendant
        la décélération, par des vibrations dans le volant et par une pulsation dans la pédale de frein.
        Son intensité dépend de la force de freinage exercée sur la pédale. Il se reconnaît en général à
        des taches disposées en cercle sur les faces de friction du disque. Les pics de température locaux
        au freinage provoquent un dépôt de matière de la plaquette sur le disque, ou une modification durable
        de la structure du matériau du disque. La matière déposée part en général lors des freinages normaux.
        Les zones dont la structure a changé sont plus dures que le reste du disque et ne s''enlèvent que
        par usinage. Pour écarter tout risque, le mieux est de remplacer le disque.


        **Broutement à froid** — il survient lors des freinages normaux et se reconnaît à une pulsation
        dans la pédale de frein, à des à-coups de couple dans le volant ou à des vibrations des éléments
        d''essieu et de châssis. À la différence du broutement thermique, il peut survenir presque à chaque
        freinage, quelle que soit la température. Sa cause principale est la variation d''épaisseur du disque.
        Des pièces de roulement défectueuses et un balourd des roues peuvent aussi en accentuer l''effet.


        **D''où vient la variation d''épaisseur du disque ?**


        - Un faux-rond dû à un mauvais montage met la plaquette en contact local avec le disque à chaque
        tour de roue, même sans freiner : le disque perd de la matière à cet endroit, ce qui finit par provoquer
        le broutement.

        - Des plaquettes ou des pistons légèrement grippés, qui laissent la plaquette frotter en partie
        sur le disque, sont souvent en cause.

        - Autres causes : un montage incorrect (saleté, corrosion, serrage excessif à la clé à chocs), les
        conditions d''utilisation, le style de conduite et les conditions de circulation.

        - De longs trajets sur autoroute avec des freinages très légers peuvent créer une variation d''épaisseur
        ; sur la plupart des disques, quelques freinages plus appuyés permettent de la résorber.


        **Rechercher la cause pas à pas** — le broutement a le plus souvent plusieurs causes, ce qui rend
        difficile d''en isoler une seule. Il faut donc procéder par étapes :


        - déterminer d''abord si le broutement vient de l''essieu avant ou de l''essieu arrière ;

        - contrôler ensuite les éléments de freinage, de la pédale au servofrein, au maître-cylindre, aux
        conduites et aux flexibles de frein, jusqu''aux freins de roue ;

        - contrôler aussi l''équilibrage des roues, leur voile, leur faux-rond et l''état de la bande de
        roulement des pneus ;

        - vérifier enfin la géométrie des trains, les suspensions de roue et les éléments de direction,
        puis les régler ou les réparer si nécessaire.'
      source_ids:
      - oem:oem_zf_trw_brake_judder
      truth_level: sourced
    maintenance_interval:
      content_md: 'Le disque s’use lui aussi : l’usure des plaquettes ne suffit donc pas à évaluer l’état
        du freinage. La documentation technique précise que l’amincissement du disque réduit sa résistance
        mécanique et sa capacité à dissiper la chaleur.


        La mesure s’effectue en plusieurs points de la piste ; la plus faible épaisseur mesurée est comparée
        à la limite MIN TH indiquée sur le disque. Si elle est inférieure à cette limite, le disque doit
        être remplacé. Cette règle est décrite dans deux documents techniques d’équipementiers ; aucune
        valeur universelle en millimètres n’est déduite.


        Les deux documents demandent le remplacement des disques par paire sur le même essieu. Le guide
        de réparation réserve les interventions à un personnel qualifié, avec les consignes de sécurité
        et de maintenance du constructeur et les instructions propres au produit.'
      source_ids:
      - oem:brembo_epaisseur_disque_20261021
      - oem:hella_disques_frein_20261021
      truth_level: sourced
    selection_criteria:
      content_md: '- **Par essieu complet** — pour des raisons de sécurité, afin d''éviter un freinage inégal,
        les plaquettes et les disques de frein se remplacent toujours par essieu complet.

        - **Des tolérances propres au véhicule** — les suspensions modernes à bras multiples offrent plus
        de confort et une meilleure dynamique de conduite, mais n''admettent que des tolérances bien plus
        faibles sur chaque composant : la tolérance de voile latéral y a été réduite de plus de moitié par
        rapport aux anciens trains avant à triangles (comparaison chiffrée, une seule source : soumise
        au département 11). Hors cette comparaison, aucune cote ni valeur de tolérance n''est donnée :
        elles dépendent du véhicule.

        - **Des véhicules plus exigeants** — les véhicules sont de plus en plus puissants, donc plus rapides,
        et de plus en plus lourds avec la multiplication des équipements de sécurité et de confort : leurs
        systèmes de freinage doivent être de plus en plus résistants. Certains véhicules sont plus sujets
        au broutement en raison de la forte sollicitation de leur système de freinage.

        - **Même défaut, effets différents** — les effets d''une variation d''épaisseur du disque varient
        beaucoup d''un type de véhicule à l''autre, selon la capacité d''amortissement des pièces d''essieu,
        de direction et de châssis.'
      source_ids:
      - oem:oem_zf_trw_brake_judder
      truth_level: sourced
    replacement_guidance:
      content_md: '- **Moyeu propre et plan** — les surfaces d''appui et les portées doivent être propres
        et en parfait état. Un réglet posé sur la face d''appui du moyeu permet de la contrôler vite et
        simplement : si un jour de lumière apparaît, le moyeu doit être remplacé sans attendre. Le disque
        ne peut être monté sereinement que si la surface du moyeu est plane.

        - **Le moyeu peut causer le voile** — le moyeu peut lui aussi être responsable d''un voile excessif
        du disque ; il se mesure, et en cas d''écart trop important, le moyeu ou le roulement de roue doit
        être examiné et remplacé si nécessaire.

        - **Conséquences d''un moyeu voilé ou sale** — disque voilé, broutement, disque chargé d''un seul
        côté, répartition inégale de la température, usure accrue des rotules et des roulements de roue,
        risque de desserrage des boulons de roue.

        - **Pas d''excès de graisse** — si, après le remplacement des disques, on applique trop de graisse
        sur le moyeu nettoyé, le disque ne repose pas bien à plat sur la bride : un léger voile apparaît
        et s''accentue avec le temps, jusqu''à ce que le conducteur en ressente les symptômes.

        - **Contrôle du voile** — le voile du disque se contrôle frein monté, au comparateur, sur plusieurs
        tours de roue. Placer le disque sur le moyeu, par rapport aux trous de fixation, de façon à obtenir
        la valeur mesurée la plus faible ; si nécessaire, échanger ou combiner les pièces en cause (moyeu,
        disque, roulement).

        - **Idée reçue** — il est faux qu''un disque doive avoir un léger voile pour que les plaquettes
        s''en écartent après le freinage.

        - **Erreur fréquente** — souvent, seuls les disques et les plaquettes sont remplacés, alors que
        mesurer les composants, et les remplacer si besoin, permettrait dans une large mesure de localiser
        et de supprimer le défaut.'
      source_ids:
      - oem:oem_zf_trw_brake_judder
      truth_level: sourced
    faq:
      content_md: '**Le volant tremble au freinage : le disque est-il voilé ?** Pas forcément. Une vibration
        au freinage ne suffit pas à conclure que le disque est voilé : la cause principale du broutement
        à froid est la variation d''épaisseur du disque, et le broutement a le plus souvent plusieurs causes
        (dépôt de matière ou zones durcies dues à des pics de température au freinage, faux-rond dû au montage,
        pièces de roulement défectueuses, balourd des roues). Il faut rechercher la cause pas à pas. Ce
        sont deux mesures distinctes : la variation d''épaisseur se mesure au micromètre en plusieurs points
        de la circonférence du disque ; le voile, déplacement latéral de la face du disque, se contrôle
        frein monté, au comparateur, sur plusieurs tours de roue. Demandez à l''atelier quelle mesure a
        révélé un défaut avant de décider du remplacement.


        **Que signifie MIN TH sur un disque de frein ?** MIN TH (Minimum Thickness) désigne l''épaisseur
        minimale indiquée sur le disque lui-même : la limite est propre à ce disque. Demandez à l''atelier
        cette limite et la plus faible épaisseur mesurée en plusieurs points de la piste. Si cette mesure
        est égale ou inférieure à MIN TH, le disque doit être remplacé ; cette fiche ne donne aucune valeur universelle
        en millimètres.


        **Faut-il changer les deux disques d''un même essieu ?** Oui. Pour des raisons de sécurité, les
        plaquettes et les disques de frein se remplacent toujours par essieu complet.


        **Un disque doit-il avoir un léger voile pour que les plaquettes se dégagent ?** Non. C''est une
        idée reçue répandue, mais fausse.


        **Changer disques et plaquettes suffit-il à supprimer le broutement ?** Pas toujours. Souvent, seuls
        les disques et les plaquettes sont remplacés, alors que mesurer les composants, et les remplacer
        si besoin, permettrait de localiser et de supprimer le défaut.'
      source_ids:
      - oem:brembo_epaisseur_disque_20261021
      - oem:hella_disques_frein_20261021
      - oem:oem_zf_trw_brake_judder
      truth_level: sourced
content_hash: sha256:39746d68f92a3398e2fcb26042444182260606c7e886026274d9d27c1d2f64a6
---

## Définition

Le disque de frein est l'élément contre lequel l'étrier pousse les plaquettes pour ralentir ou arrêter le véhicule. Dans un étrier flottant, les pistons poussent directement une plaquette contre le disque et l'autre est poussée par le corps de l'étrier, qui glisse sur des guides ; dans un étrier fixe, deux pistons opposés ou plus actionnent les plaquettes.

## Rôle technique

La pression hydraulique venue du maître-cylindre agit sur les pistons de l'étrier, qui poussent les plaquettes contre le disque. Au freinage, la friction transforme le mouvement du véhicule en chaleur, que le disque doit dissiper ; un disque aminci la dissipe moins bien ([document technique HELLA sur le disque](https://www.hella.com/techworld/fr/ti/pdf/disque-de-frein/disque-de-frein.pdf), [épaisseur minimale du disque](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337)). *(Fait hérité :)* quand il s'amincit, sa capacité de dissipation diminue et il peut se déformer.

## Fonctionnement

- **Disque ventilé** — les disques modernes peuvent comporter une chambre de ventilation, qui sert à dissiper la chaleur.
- **Matériau** — la majorité des véhicules en circulation ont des disques en fonte ; ce mot couvre de nombreux alliages, dont la composition et les performances diffèrent.
- **Disque voilé** — des défauts de planéité de la surface de contact peuvent déformer et voiler le disque.

## Symptômes & diagnostic

> Un symptôme seul ne désigne pas le disque de frein : le broutement a souvent plusieurs causes. La recherche de la cause relève de l'outil de diagnostic, pas de cette fiche.

**Broutement au freinage** — le broutement désigne des vibrations de rotation du volant qui apparaissent au freinage, en général accompagnées d'un bruit sourd. Selon leur cause, on distingue le broutement thermique, qui apparaît en décélérant depuis une vitesse élevée, et le broutement à froid, qui peut apparaître à toute vitesse.

**Broutement thermique** — il se manifeste par un bruit sourd, dont l'intensité peut varier pendant la décélération, par des vibrations dans le volant et par une pulsation dans la pédale de frein. Son intensité dépend de la force de freinage exercée sur la pédale. Il se reconnaît en général à des taches disposées en cercle sur les faces de friction du disque. Les pics de température locaux au freinage provoquent un dépôt de matière de la plaquette sur le disque, ou une modification durable de la structure du matériau du disque. La matière déposée part en général lors des freinages normaux. Les zones dont la structure a changé sont plus dures que le reste du disque et ne s'enlèvent que par usinage. Pour écarter tout risque, le mieux est de remplacer le disque.

**Broutement à froid** — il survient lors des freinages normaux et se reconnaît à une pulsation dans la pédale de frein, à des à-coups de couple dans le volant ou à des vibrations des éléments d'essieu et de châssis. À la différence du broutement thermique, il peut survenir presque à chaque freinage, quelle que soit la température. Sa cause principale est la variation d'épaisseur du disque. Des pièces de roulement défectueuses et un balourd des roues peuvent aussi en accentuer l'effet.

**D'où vient la variation d'épaisseur du disque ?**

- Un faux-rond dû à un mauvais montage met la plaquette en contact local avec le disque à chaque tour de roue, même sans freiner : le disque perd de la matière à cet endroit, ce qui finit par provoquer le broutement.
- Des plaquettes ou des pistons légèrement grippés, qui laissent la plaquette frotter en partie sur le disque, sont souvent en cause.
- Autres causes : un montage incorrect (saleté, corrosion, serrage excessif à la clé à chocs), les conditions d'utilisation, le style de conduite et les conditions de circulation.
- De longs trajets sur autoroute avec des freinages très légers peuvent créer une variation d'épaisseur ; sur la plupart des disques, quelques freinages plus appuyés permettent de la résorber.

**Rechercher la cause pas à pas** — le broutement a le plus souvent plusieurs causes, ce qui rend difficile d'en isoler une seule. Il faut donc procéder par étapes :

- déterminer d'abord si le broutement vient de l'essieu avant ou de l'essieu arrière ;
- contrôler ensuite les éléments de freinage, de la pédale au servofrein, au maître-cylindre, aux conduites et aux flexibles de frein, jusqu'aux freins de roue ;
- contrôler aussi l'équilibrage des roues, leur voile, leur faux-rond et l'état de la bande de roulement des pneus ;
- vérifier enfin la géométrie des trains, les suspensions de roue et les éléments de direction, puis les régler ou les réparer si nécessaire.

## Critères de choix selon le véhicule

- **Par essieu complet** — pour des raisons de sécurité, afin d'éviter un freinage inégal, les plaquettes et les disques de frein se remplacent toujours par essieu complet.
- **Des tolérances propres au véhicule** — les suspensions modernes à bras multiples offrent plus de confort et une meilleure dynamique de conduite, mais n'admettent que des tolérances bien plus faibles sur chaque composant : la tolérance de voile latéral y a été réduite de plus de moitié par rapport aux anciens trains avant à triangles *(comparaison chiffrée héritée, une seule source, ZF : hors du périmètre admis, soumise au département 11 comme valeur chiffrée)*. Hors cette comparaison, la fiche ne donne aucune cote ni valeur de tolérance : elles dépendent du véhicule.
- **Des véhicules plus exigeants** — les véhicules sont de plus en plus puissants, donc plus rapides, et de plus en plus lourds avec la multiplication des équipements de sécurité et de confort : leurs systèmes de freinage doivent être de plus en plus résistants. Certains véhicules sont plus sujets au broutement en raison de la forte sollicitation de leur système de freinage.
- **Même défaut, effets différents** — les effets d'une variation d'épaisseur du disque varient beaucoup d'un type de véhicule à l'autre, selon la capacité d'amortissement des pièces d'essieu, de direction et de châssis.

## Montage & erreurs fréquentes

- **Moyeu propre et plan** — les surfaces d'appui et les portées doivent être propres et en parfait état. Un réglet posé sur la face d'appui du moyeu permet de la contrôler vite et simplement : si un jour de lumière apparaît, le moyeu doit être remplacé sans attendre. Le disque ne peut être monté sereinement que si la surface du moyeu est plane.
- **Le moyeu peut causer le voile** — le moyeu peut lui aussi être responsable d'un voile excessif du disque ; il se mesure, et en cas d'écart trop important, le moyeu ou le roulement de roue doit être examiné et remplacé si nécessaire.
- **Conséquences d'un moyeu voilé ou sale** — disque voilé, broutement, disque chargé d'un seul côté, répartition inégale de la température, usure accrue des rotules et des roulements de roue, risque de desserrage des boulons de roue.
- **Pas d'excès de graisse** — si, après le remplacement des disques, on applique trop de graisse sur le moyeu nettoyé, le disque ne repose pas bien à plat sur la bride : un léger voile apparaît et s'accentue avec le temps, jusqu'à ce que le conducteur en ressente les symptômes. *(Fait hérité, [page d’atelier sur le broutement](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/) seule : à confirmer.)* Par ailleurs, HELLA demande de ne pas graisser la surface du moyeu une fois nettoyée ([remplacement des disques et plaquettes](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/))  ; une seule source, à confirmer par le département 11.
- **Contrôle du voile** — le voile du disque se contrôle frein monté, au comparateur, sur plusieurs tours de roue. Placer le disque sur le moyeu, par rapport aux trous de fixation, de façon à obtenir la valeur mesurée la plus faible ; si nécessaire, échanger ou combiner les pièces en cause (moyeu, disque, roulement).
- **Examiner avant de remplacer** — avant de remplacer un disque, examiner les surfaces de freinage et les autres composants (étriers, plaquettes, roulements) pour déceler une anomalie, et la résoudre avant le remplacement ([indications de remplacement d’un équipementier](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374), [remplacement des disques et plaquettes](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Disque propre** — nettoyer le disque après avoir monté l’étrier ([remplacement des disques et plaquettes](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)) ; un disque encrassé d’huile ou de graisse est un défaut relevé au contrôle technique (directive 2014/45/UE).
- **Serrage** — serrer les vis à la clé dynamométrique, au couple préconisé et dans l’ordre de serrage indiqué ([épaisseur minimale du disque](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), [remplacement des disques et plaquettes](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)) ; un serrage excessif à la clé à chocs fait partie des montages incorrects qui créent une variation d’épaisseur ([page d’atelier sur le broutement](https://aftermarket.zf.com/us/aftermarket-portal/for-workshops/useful-tips/brakes/brake-judder/)). Aucune valeur de couple n’est donnée ici : elle dépend du véhicule.
- **Rodage** — disques et plaquettes neufs se rodent : pendant le rodage, les freinages volontaires sont brefs et doux, et l'on évite les freinages violents ou continus inutiles ([indications de remplacement d’un équipementier](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374), [notice de rodage](https://www.hella.com/techworld/fr/ti/pdf/indication-sur-le-rodage-des-disques-de-frein/indication-sur-le-rodage-des-disques-de-frein.pdf), [manuel de service Tesla](https://service.tesla.com/docs/Public/diy/models/fr_ca/GUID-D49F81B4-8E10-4A24-871E-5EF2F30C8285.html)). Ces consignes portent sur les freinages volontaires de rodage, pas sur un freinage nécessaire. *Une seule source, à confirmer par le département 11 :* HELLA demande de roder selon la directive du constructeur, lors d'un parcours d'essai ([remplacement des disques et plaquettes](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)), et seulement sur une route où ces manœuvres sont sans danger ([notice de rodage](https://www.hella.com/techworld/fr/ti/pdf/indication-sur-le-rodage-des-disques-de-frein/indication-sur-le-rodage-des-disques-de-frein.pdf)) ; selon HELLA, un rodage mal fait peut laisser des dépôts irréguliers sur les surfaces de friction, ce qui peut provoquer des vibrations ou des bruits ([notice de rodage](https://www.hella.com/techworld/fr/ti/pdf/indication-sur-le-rodage-des-disques-de-frein/indication-sur-le-rodage-des-disques-de-frein.pdf)) ; selon Brembo, des freinages trop brusques et violents peuvent faire surchauffer le matériau de friction des plaquettes et du disque ([indications de remplacement d’un équipementier](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374)).
- **Avant de reprendre la route** — *Une seule source, à confirmer par le département 11 :* HELLA demande d'actionner plusieurs fois la pédale de frein pour amener plaquettes et pistons en position de travail, sans l'enfoncer jusqu'en butée, une pression jusqu'en butée pouvant endommager le maître-cylindre ; de contrôler le niveau du liquide de frein au vase d'expansion ; et de contrôler impérativement le fonctionnement du système de freinage après la réparation ([remplacement des disques et plaquettes](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)). La fraction de course de pédale indiquée par HELLA n'est pas reprise.
- **Idée reçue** — il est faux qu'un disque doive avoir un léger voile pour que les plaquettes s'en écartent après le freinage.
- **Erreur fréquente** — souvent, seuls les disques et les plaquettes sont remplacés, alors que mesurer les composants, et les remplacer si besoin, permettrait dans une large mesure de localiser et de supprimer le défaut.

## FAQ

**Le volant tremble au freinage : le disque est-il voilé ?** Pas forcément. Une vibration au freinage ne suffit pas à conclure que le disque est voilé : la cause principale du broutement à froid est la variation d'épaisseur du disque, et le broutement a le plus souvent plusieurs causes (dépôt de matière ou zones durcies dues à des pics de température au freinage, faux-rond dû au montage, pièces de roulement défectueuses, balourd des roues). Il faut rechercher la cause pas à pas. Ce sont deux mesures distinctes : la variation d'épaisseur se mesure au micromètre en plusieurs points de la circonférence du disque ; le voile, déplacement latéral de la face du disque, se contrôle frein monté, au comparateur, sur plusieurs tours de roue. Demandez à l'atelier quelle mesure a révélé un défaut avant de décider du remplacement.

**Que signifie MIN TH sur un disque de frein ?** MIN TH (Minimum Thickness) désigne l'épaisseur minimale indiquée sur le disque lui-même : la limite est propre à ce disque. Demandez à l'atelier cette limite et la plus faible épaisseur mesurée en plusieurs points de la piste. Si cette mesure est égale ou inférieure à MIN TH, le disque doit être remplacé ([indications de remplacement d’un équipementier](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374), [contrôle de l’épaisseur minimale, second équipementier](https://www.hella.com/techworld/fr/ti/controler-l-epaisseur-minimale-du-disque-de-frein/)) ; cette fiche ne donne aucune valeur universelle en millimètres.

**Faut-il changer les deux disques d'un même essieu ?** Oui. Pour des raisons de sécurité, les plaquettes et les disques de frein se remplacent toujours par essieu complet.

**Un disque doit-il avoir un léger voile pour que les plaquettes se dégagent ?** Non. C'est une idée reçue répandue, mais fausse.

**Changer disques et plaquettes suffit-il à supprimer le broutement ?** Pas toujours. Souvent, seuls les disques et les plaquettes sont remplacés, alors que mesurer les composants, et les remplacer si besoin, permettrait de localiser et de supprimer le défaut.

## Entretien et limite d’usure

Le disque s’use lui aussi : l’usure des plaquettes ne suffit donc pas à évaluer l’état du freinage. La documentation technique précise que l’amincissement du disque réduit sa résistance mécanique et sa capacité à dissiper la chaleur. L’usure des plaquettes elles-mêmes est traitée dans la fiche [[plaquette-de-frein]].

La mesure s’effectue en plusieurs points de la piste ; la plus faible épaisseur mesurée est comparée à la limite MIN TH indiquée sur le disque. Si elle est inférieure ou égale à cette limite, le disque doit être remplacé ([indications de remplacement d’un équipementier](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374), [contrôle de l’épaisseur minimale, second équipementier](https://www.hella.com/techworld/fr/ti/controler-l-epaisseur-minimale-du-disque-de-frein/)). Des plaquettes neuves ne se montent donc que sur un disque qui reste au-dessus de cette valeur minimale : à la limite ou en dessous, il se remplace ([contrôle de l’épaisseur minimale, second équipementier](https://www.hella.com/techworld/fr/ti/controler-l-epaisseur-minimale-du-disque-de-frein/)) ; le disque s’use avec le temps sous l’effet du même frottement que les plaquettes ([épaisseur minimale du disque](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337)). Aucune valeur universelle en millimètres n’est déduite.

Un disque qui présente des fissures radiales ou des rayures circulaires profondes se remplace ([indications de remplacement d’un équipementier](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374)) ; la directive 2014/45/UE range aussi le disque fissuré ou excessivement rayé parmi les défauts du contrôle technique (voir ci-dessous). *Une seule source, à confirmer par le département 11 :* Brembo ajoute les taches sombres ou les points bleus à la surface du disque parmi les motifs de remplacement ([indications de remplacement d’un équipementier](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374), [guide Brembo](https://bremboparts.com/fr/media/page/documents/c896e687-b042-4d1e-adf9-87119fef4500)) et indique qu'un disque trop usé expose à des criques thermiques, à des vibrations et à des bruits, et à un allongement de la course de la pédale ([épaisseur minimale du disque](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337)).

Les deux documents demandent le remplacement des disques par paire sur le même essieu. Le guide de réparation HELLA réserve l'intervention sur les systèmes de freinage à un personnel spécialisé et qualifié, avec les consignes de sécurité et de maintenance du constructeur et les instructions propres au produit ([remplacement des disques et plaquettes](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/))  ; une seule source, à confirmer par le département 11.

Au contrôle technique périodique, la directive européenne 2014/45/UE prévoit un contrôle visuel des disques et tambours de frein (annexe I, point 1.1.14). Elle y range parmi les défauts un disque « excessivement usé, excessivement rayé, fissuré, mal fixé ou cassé », un disque encrassé par de l’huile ou de la graisse, et l’absence de disque. Un contrôle visuel consiste à examiner les éléments et, le cas échéant, à les manipuler ou à évaluer le bruit, sans équipement. Ce point de la directive ne donne aucune cote d’épaisseur.

## Provenance & qualité

Fiche réécrite, puis complétée et révisée par étapes (historique daté : `log.md` du WIKI). Chaque affirmation repose sur une page technique d'équipementier archivée dans RAW : une page d'atelier sur le broutement, deux pages sur l'épaisseur et le remplacement des disques, une page sur les étriers et une page sur les matériaux. Lors d'une révision, les passages qui ne reposaient que sur un article d'encyclopédie ont été réattribués à ces pages quand un passage exact le permettait, retirés sinon : fixation au moyeu, conversion d'énergie et couple de freinage, disque glacé, disque perforé, propriétés de la fonte. L'indépendance éditoriale des sources n'est pas mesurée. Aucune valeur chiffrée n'est publiée. `review_status: proposed`, exports désactivés ; relations diagnostic à l'état d'hypothèses, `reviewed: false`, `diagnostic_safe: false`. Un paragraphe sur le contrôle technique a ensuite été ajouté d’après le texte original de la directive 2014/45/UE (annexe I, point 1.1.14), archivé dans RAW ([texte officiel](https://eur-lex.europa.eu/eli/dir/2014/45/oj), © Union européenne ; extraits reformulés) ; cette source attend son activation. Puis la FAQ a distingué la variation d'épaisseur du voile et a ajouté une question sur MIN TH, d'après les pages déjà archivées (atelier sur le broutement, deux pages sur l'épaisseur) ; le remplacement à égalité avec MIN TH n'était pas encore affirmé. Le complément éditorial l'affirme, appuyé par deux pages d’équipementiers distincts archivées dans RAW et toujours en attente d'activation au catalogue, avec le contrôle de l'épaisseur avant des plaquettes neuves, le disque fissuré ou rayé, l'examen des autres organes, la propreté du disque, le serrage au couple (sans valeur) et le rodage ; la notice de rodage d’un équipementier n'est citée que par URL. Fiche de sécurité : aucune voie de promotion n'est ouverte aujourd'hui, et aucune relecture humaine n'en tient lieu.

Ce complément a été **corrigé le soir même après relecture** : remplacement à égalité avec MIN TH harmonisé dans le corps, la FAQ et le bloc editorial.faq ; conversion d'énergie et dissipation de la chaleur réintroduites avec deux sources (document technique HELLA, [page Brembo sur l'épaisseur minimale du disque](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337)) ; consignes de rodage bornées aux freinages volontaires ; contrôles avant de reprendre la route et réserve professionnelle de HELLA gardés avec leur portée. Les précautions de sécurité qui n'ont qu'une source restent dans la fiche avec la mention « une seule source, à confirmer par le département 11 » ; elles ne sont pas présentées comme corroborées. Une seule comparaison chiffrée subsiste, héritée (« réduite de plus de moitié », ZF) : elle est hors du périmètre admis et soumise au département 11 comme valeur chiffrée. Aucune cote, aucun couple, aucune distance de rodage.

**Faits hérités des révisions antérieures au complément** (conservés, non effacés ; preuve = page archivée dans RAW). Statut = celui de la table d'affirmations du complément :

| Fait hérité | Où dans la fiche | Preuve archivée | Statut dans la table d'affirmations |
|---|---|---|---|
| Étrier flottant, étrier fixe | Définition | [Brembo (étriers)](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), HELLA | non examiné |
| Pression hydraulique, pistons, plaquettes ; disque aminci qui peut se déformer | Rôle technique | Brembo ([étriers](https://www.bremboparts.com/europe/fr/support/approfondissements/technologie-et-fonction-des-%C3%A9triers-de-frein-324333), [épaisseur](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337)) | dissipation : retenue (D17) ; déformation : non examinée |
| Disque ventilé | Fonctionnement | [Brembo (matériaux)](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855) | à confirmer (D19, un seul groupe hors encyclopédie) |
| Matériau : fonte, nombreux alliages | Fonctionnement | [Brembo (matériaux)](https://www.bremboparts.com/europe/fr/support/comment-choisir-le-bon-produit/pi%C3%A8ces-de-rechange-comment-diff%C3%A9rencier-pi%C3%A8ces-d-origine-et-pi%C3%A8ces-%C3%A9quivalentes-en-10-points-219855) | non examiné |
| Broutement thermique et à froid, variation d'épaisseur, recherche pas à pas | Symptômes, FAQ, editorial.faq | ZF | causes du broutement retenues (D13 : Ferodo, Delphi, ZF, HELLA) ; mesure retenue (D14) ; détails (taches en cercle, zones durcies, trajets d'autoroute) non examinés, ZF seul |
| Tolérance de voile réduite de plus de moitié | Critères, editorial.selection_criteria | ZF | **valeur chiffrée à une source : à confirmer, soumise au 11** |
| Véhicules plus exigeants ; même défaut, effets différents | Critères | ZF | non examiné |
| Moyeu propre et plan, réglet, moyeu à remplacer, conséquences d'un moyeu voilé ou sale | Montage, editorial.replacement_guidance | ZF | nettoyage du moyeu retenu (D9 : HELLA, Delphi, [document de montage d'un équipementier](https://bremboparts.com/fr/media/page/documents/c896e687-b042-4d1e-adf9-87119fef4500)) ; réglet et conséquences détaillées non examinés, ZF seul |
| Excès de graisse sur le moyeu | Montage, editorial.replacement_guidance | ZF | à confirmer, une seule source (D10b) ; consigne HELLA de ne pas graisser : à confirmer, une seule source (D10) |
| Contrôle du voile au comparateur | Montage, FAQ | ZF | retenu (D14 : Delphi, ZF, HELLA) |
| Idée reçue du léger voile ; erreur fréquente | Montage, FAQ | ZF | non examiné |
| Remplacement par essieu complet | Critères, FAQ | ZF, [Brembo (épaisseur)](https://asia.bremboparts.com/europe/fr/support/car/entretien/l%27%C3%A9paisseur-minimale-du-disque-de-frein-212337), HELLA | retenu (D5) |
| Réserve professionnelle du guide de réparation | Entretien | HELLA | à confirmer, une seule source (D31) |
| Contrôle technique, directive 2014/45/UE | Entretien, montage | texte officiel UE | à confirmer (D26, une seule source réglementaire) ; disque fissuré et disque encrassé : retenus avec Brembo ([indications et rodage](https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374), [document de montage](https://bremboparts.com/fr/media/page/documents/c896e687-b042-4d1e-adf9-87119fef4500)) et HELLA (D6, D11) |

« Non examiné » : le fait n'a pas été repris dans la table d'affirmations du complément ; il reste avec sa preuve archivée et sa portée d'origine, sans être présenté comme corroboré. Sa corroboration ou sa qualification est à faire avant toute promotion qui le reprendrait.
