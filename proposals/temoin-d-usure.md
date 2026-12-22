---
schema_version: 2.0.0
id: gamme:temoin-d-usure
entity_type: gamme
slug: temoin-d-usure
title: Témoin d'usure
aliases:
- témoin d'usure
- témoins d'usure
- témoin d'usure de plaquette de frein
- témoin de plaquette de frein
- capteur d'usure de plaquette
- indicateur d'usure
lang: fr
created_at: '2026-12-22'
updated_at: '2026-12-22'
truth_level: L2
source_refs:
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/delphiautoparts-com-wl-plaquette-de-frein-delphi-temoins-usu-a57fe2c9.md
  cid: sha256:76b90102bc27f734d5c849b0443a3cc5c0816291831ada22dce5c6be427725bd
  captured_at: '2026-10-10'
  confidence: high
- kind: raw
  path: sources/auto-captures/temoin-d-usure/bremboparts-com-wl-kv-temoin-brembo-plaquettes-usees-2026122-c900b0b9.md
  cid: sha256:6939f5418d56debf5116846de3df466f9666bfbecbf029918339749868adcb80
  captured_at: '2026-12-22'
  confidence: high
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/aftermarket-zf-com-wl-plaquette-de-frein-zf-installation-565c00d2.md
  cid: sha256:6f4636a477d2bd398b789a80ca0443b5c8361de3c697dc3cd9b4a85cefa4eb37
  captured_at: '2026-10-10'
  confidence: high
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/ate-freinage-fr-wl-kv-plaquette-ate-produits-20261222-daf4fa8a.md
  cid: sha256:377baaee0d4e0fc8879b07e0f4f3ddad93ac0c0b902448ab5fbaa487b14ab94a
  captured_at: '2026-12-22'
  confidence: medium
- kind: raw
  path: sources/auto-captures/disque-de-frein/hella-com-wl-hella-disques-20261021-eb410e50.md
  cid: sha256:665683c3441e6f45ae07ef85e393f48277fb5a7981ec94a5495539c55a51f7ca
  captured_at: '2026-10-20'
  confidence: high
- kind: raw
  path: sources/auto-captures/plaquette-de-frein/bremboparts-com-wl-kv-plaquette-brembo-instructions-20261222-6d5a1a3d.md
  cid: sha256:a67b4ffbce927f16f65261270a4d7e9a2a0365b89f27ac5423728fa7855c158f
  captured_at: '2026-12-22'
  confidence: high
- kind: external_url
  url: https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458
  captured_at: '2026-12-22'
- kind: external_url
  url: https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/
  captured_at: '2026-10-10'
- kind: external_url
  url: https://www.ate-freinage.fr/produits/plaquettes-de-frein/
  captured_at: '2026-12-22'
- kind: external_url
  url: https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/
  captured_at: '2026-10-20'
- kind: external_url
  url: https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496
  captured_at: '2026-12-22'
provenance:
  ingested_by: skill:wiki-proposal-writer
  promoted_from: null
review_status: proposed
reviewed_by: null
reviewed_at: null
review_notes: 'Fiche nouvelle du 2026-12-22 (mandat KV, lot Freinage). Sources : article Delphi sur les témoins d''usure et
  page HELLA du remplacement des disques, plaquettes et étriers, déjà actives ; page ZF du montage des plaquettes, déjà active
  ; page Brembo sur les plaquettes usées, page ATE des plaquettes et notice Brembo des plaquettes, capturées pour le lot.
  Groupes d''éditeurs indépendants : Delphi, HELLA, ZF, Brembo, ATE (Continental). Le détail électrique du témoin, les témoins
  à deux niveaux, l''intégration au matériau de friction, l''endommagement du câblage et la remise à zéro de l''affichage
  de maintenance n''ont qu''une source : hors du texte. Aucun chiffre. Une relation de diagnostic, portée par deux groupes
  (ZF, Delphi).'
no_disputed_claims: true
confidence_score: 0.91
exportable:
  rag: false
  seo: false
  support: false
target_classes:
- KB_Knowledge
- KB_Catalog
diagnostic_relations:
- symptom_slug: brake_noise_metallic
  system_slug: freinage
  relation_to_part: possible_cause
  part_role: 'hypothèse — témoin mécanique au contact du disque de frein quand les plaquettes sont usées : signal sonore au
    freinage'
  evidence:
    confidence: medium
    source_policy: 2_medium_concordant
    reviewed: false
    diagnostic_safe: false
  sources:
  - zf_installation_plaquettes
  - delphi_temoins_usure
entity_data:
  pg_id: 407
  family: freinage
  related_parts:
  - plaquette-de-frein
  - disque-de-frein
  - etrier-de-frein
  intents:
  - diagnostic
  - achat
  - entretien
  - remplacement
  kw_top: []
  references: []
  maintenance:
    educational_advice: Faire remplacer les plaquettes de frein quand le témoin d'usure donne l'alerte ; faire poser un témoin
      neuf à chaque changement de plaquettes ; faire contrôler les plaquettes à chaque entretien ; confier l'intervention
      à un professionnel qualifié.
    related_pages:
    - plaquette-de-frein
    - disque-de-frein
  editorial:
    function:
      content_md: 'Le témoin d''usure avertit le conducteur que les plaquettes de frein sont usées et doivent être remplacées
        (Delphi, Brembo, ZF Aftermarket, ATE).


        Il en existe deux familles : le témoin mécanique et le témoin électrique (ZF Aftermarket, Delphi, ATE).


        - **Témoin mécanique** — quand la plaquette est usée, le témoin mécanique entre en contact avec le disque de frein
        et émet un signal sonore (ZF Aftermarket, Delphi, ATE).

        - **Témoin électrique** — le témoin électrique est un capteur qui déclenche une alerte au tableau de bord quand les
        plaquettes sont à remplacer (Delphi, Brembo, ATE).

        - **Emplacement** — le témoin est porté par la plaquette de frein, en règle générale celle placée côté piston (ZF
        Aftermarket, HELLA).

        - **Nombre de témoins** — toutes les plaquettes d''un jeu ne portent pas un témoin : leur nombre dépend de la conception
        du système de freinage (ZF Aftermarket, Delphi).

        - **Liaison électrique** — le témoin électrique est relié au véhicule par un câble et un connecteur (HELLA, Brembo,
        Delphi).'
      source_ids:
      - oem:delphi_temoins_usure
      - oem:brembo_plaquettes_usees_20261222
      - oem:zf_installation_plaquettes
      - oem:ate_plaquettes_frein_20261222
      - oem:hella_disques_frein_20261021
      - oem:brembo_notice_plaquettes_20261222
      truth_level: sourced
    failure_symptoms:
      content_md: '> Un symptôme seul ne désigne pas le témoin d''usure. La recherche de la cause relève de l''outil de diagnostic,
        pas de cette fiche.


        - **Alerte au tableau de bord** — l''alerte du témoin électrique au tableau de bord indique que les plaquettes de
        frein sont à remplacer (Delphi, Brembo, ATE).

        - **Signal sonore au freinage** — le signal sonore du témoin mécanique indique des plaquettes de frein usées (ZF Aftermarket,
        Delphi, ATE).

        - **Contrôle de l''épaisseur** — la mesure de l''épaisseur de garniture restante renseigne directement sur l''état
        des plaquettes (ATE, Brembo).

        - **Rouler avec des plaquettes usées** — continuer à rouler avec des plaquettes usées allonge la distance de freinage
        et peut endommager les disques de frein (Brembo, ATE).'
      source_ids:
      - oem:delphi_temoins_usure
      - oem:brembo_plaquettes_usees_20261222
      - oem:ate_plaquettes_frein_20261222
      - oem:zf_installation_plaquettes
      truth_level: sourced
    selection_criteria:
      content_md: '- **Type de témoin** — le témoin est mécanique ou électrique selon l''équipement du véhicule et de ses
        plaquettes (ZF Aftermarket, Delphi, Brembo).

        - **Intégré ou rapporté** — selon le montage, le témoin fait partie de la plaquette ou forme une pièce rapportée,
        montée sur la plaquette (Delphi, ZF Aftermarket, HELLA).

        - **Instructions du produit** — les instructions de montage propres au produit sont à consulter (ZF Aftermarket, HELLA).

        - **Pièces adaptées au véhicule** — *Une seule source, à confirmer par le département 11 :* selon Brembo, avant de
        commencer l''installation, s''assurer que le produit et toutes les autres pièces et matériaux utilisés sont adaptés
        à la marque et au modèle du véhicule (Brembo).'
      source_ids:
      - oem:zf_installation_plaquettes
      - oem:delphi_temoins_usure
      - oem:brembo_plaquettes_usees_20261222
      - oem:hella_disques_frein_20261021
      - oem:brembo_notice_plaquettes_20261222
      truth_level: sourced
    replacement_guidance:
      content_md: '- **Personnel qualifié** — l''intervention sur le système de freinage revient à un personnel qualifié (HELLA,
        Brembo).

        - **Consignes du constructeur** — les consignes du constructeur du véhicule sont à respecter (HELLA, Brembo).

        - **Connecteur débranché** — le connecteur du témoin se débranche avant la dépose des plaquettes (Brembo, HELLA).

        - **Témoin neuf** — le témoin se remplace par un neuf quand les plaquettes sont changées (Delphi, HELLA).

        - **Raccordement au remontage** — au remontage, le témoin est raccordé de nouveau (Brembo, HELLA).

        - **Fixation dans la plaquette** — *Une seule source, à confirmer par le département 11 :* selon HELLA, veiller à
        la bonne fixation du témoin neuf dans la plaquette de frein (HELLA).

        - **Câble dans son support** — *Une seule source, à confirmer par le département 11 :* selon HELLA, raccrocher le
        câble du témoin dans son support et enclipser de nouveau le câblage (HELLA).

        - **Contacts électriques** — *Une seule source, à confirmer par le département 11 :* selon Brembo, toujours s''assurer,
        après l''installation, que les contacts électriques sont correctement raccordés (Brembo).

        - **Composants électriques** — *Une seule source, à confirmer par le département 11 :* selon Brembo, ne pas soumettre
        les composants électriques à des charges électrostatiques ni à des chocs susceptibles d''endommager les pièces en
        plastique (Brembo).

        - **Humidité** — *Une seule source, à confirmer par le département 11 :* selon Brembo, protéger de l''humidité les
        composants électriques démontés (Brembo).'
      source_ids:
      - oem:hella_disques_frein_20261021
      - oem:brembo_notice_plaquettes_20261222
      - oem:delphi_temoins_usure
      truth_level: sourced
    maintenance_interval:
      content_md: '- **Remplacement avec les plaquettes** — le témoin se remplace à chaque changement de plaquettes (Delphi,
        HELLA).

        - **Contrôle des plaquettes** — les plaquettes de frein se contrôlent à chaque entretien (Brembo, ATE).

        - **Contrôle des témoins** — *Une seule source, à confirmer par le département 11 :* selon Delphi, inspecter régulièrement
        les témoins entre deux changements de plaquettes et les remplacer si nécessaire (Delphi).'
      source_ids:
      - oem:delphi_temoins_usure
      - oem:hella_disques_frein_20261021
      - oem:brembo_plaquettes_usees_20261222
      - oem:ate_plaquettes_frein_20261222
      truth_level: sourced
    faq:
      content_md: '**À quoi sert le témoin d''usure des plaquettes de frein ?** Il avertit le conducteur que les plaquettes
        de frein sont usées et doivent être remplacées (Delphi, Brembo, ZF Aftermarket, ATE).


        **Comment fonctionne le témoin d''usure des plaquettes de frein ?** Le témoin mécanique émet un signal sonore en touchant
        le disque de frein quand la plaquette est usée ; le témoin électrique est un capteur qui déclenche une alerte au tableau
        de bord (ZF Aftermarket, Delphi, ATE, Brembo).


        **Que faire quand le témoin d''usure s''allume ?** L''alerte signifie que les plaquettes de frein sont à remplacer
        ; continuer à rouler avec des plaquettes usées allonge la distance de freinage et peut endommager les disques de frein
        (Delphi, Brembo, ATE).


        **Faut-il changer le témoin d''usure à chaque changement de plaquettes ?** Oui : le témoin se remplace par un neuf
        quand les plaquettes sont changées (Delphi, HELLA).


        **Où se trouve le témoin d''usure ?** Il est porté par la plaquette de frein, en règle générale celle placée côté
        piston ; toutes les plaquettes d''un jeu n''en portent pas (ZF Aftermarket, HELLA, Delphi).


        **Plaquettes de frein avec ou sans témoin d''usure ?** Cela dépend de l''équipement du véhicule : le témoin est mécanique
        ou électrique et, selon le montage, il fait partie de la plaquette ou forme une pièce rapportée (ZF Aftermarket, Delphi,
        Brembo, HELLA).


        **Comment changer un témoin d''usure ?** Le connecteur du témoin est débranché avant la dépose des plaquettes, puis
        un témoin neuf est posé et raccordé au remontage ; l''intervention sur le système de freinage revient à un personnel
        qualifié (Brembo, HELLA, Delphi).'
      source_ids:
      - oem:delphi_temoins_usure
      - oem:brembo_plaquettes_usees_20261222
      - oem:zf_installation_plaquettes
      - oem:ate_plaquettes_frein_20261222
      - oem:hella_disques_frein_20261021
      - oem:brembo_notice_plaquettes_20261222
      truth_level: sourced
content_hash: sha256:d7da382794f4eaf1954c00c23bcb93ce635b3891418993e6cb02d4f8ccea949a
---

## Définition

Le témoin d'usure avertit le conducteur que les plaquettes de frein sont usées et doivent être remplacées ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).

Il en existe deux familles : le témoin mécanique et le témoin électrique ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).

## Rôle technique

- **Témoin mécanique** — quand la plaquette est usée, le témoin mécanique entre en contact avec le disque de frein et émet un signal sonore ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).
- **Témoin électrique** — le témoin électrique est un capteur qui déclenche une alerte au tableau de bord quand les plaquettes sont à remplacer ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).
- **Emplacement** — le témoin est porté par la plaquette de frein, en règle générale celle placée côté piston ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Nombre de témoins** — toutes les plaquettes d'un jeu ne portent pas un témoin : leur nombre dépend de la conception du système de freinage ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein)).
- **Liaison électrique** — le témoin électrique est relié au véhicule par un câble et un connecteur ([remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), [notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein)).

## Symptômes & diagnostic

> Un symptôme seul ne désigne pas le témoin d'usure. La recherche de la cause relève de l'outil de diagnostic, pas de cette fiche.

- **Alerte au tableau de bord** — l'alerte du témoin électrique au tableau de bord indique que les plaquettes de frein sont à remplacer ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).
- **Signal sonore au freinage** — le signal sonore du témoin mécanique indique des plaquettes de frein usées ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).
- **Contrôle de l'épaisseur** — la mesure de l'épaisseur de garniture restante renseigne directement sur l'état des plaquettes ([plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458)).
- **Rouler avec des plaquettes usées** — continuer à rouler avec des plaquettes usées allonge la distance de freinage et peut endommager les disques de frein ([plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).

## Critères de choix selon le véhicule

- **Type de témoin** — le témoin est mécanique ou électrique selon l'équipement du véhicule et de ses plaquettes ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458)).
- **Intégré ou rapporté** — selon le montage, le témoin fait partie de la plaquette ou forme une pièce rapportée, montée sur la plaquette ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Instructions du produit** — les instructions de montage propres au produit sont à consulter ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Pièces adaptées au véhicule** — *Une seule source, à confirmer par le département 11 :* selon Brembo, avant de commencer l'installation, s'assurer que le produit et toutes les autres pièces et matériaux utilisés sont adaptés à la marque et au modèle du véhicule ([notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496)).

## Montage & erreurs fréquentes

- **Personnel qualifié** — l'intervention sur le système de freinage revient à un personnel qualifié ([remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), [notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496)).
- **Consignes du constructeur** — les consignes du constructeur du véhicule sont à respecter ([remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), [notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496)).
- **Connecteur débranché** — le connecteur du témoin se débranche avant la dépose des plaquettes ([notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Témoin neuf** — le témoin se remplace par un neuf quand les plaquettes sont changées ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Raccordement au remontage** — au remontage, le témoin est raccordé de nouveau ([notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Fixation dans la plaquette** — *Une seule source, à confirmer par le département 11 :* selon HELLA, veiller à la bonne fixation du témoin neuf dans la plaquette de frein ([remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Câble dans son support** — *Une seule source, à confirmer par le département 11 :* selon HELLA, raccrocher le câble du témoin dans son support et enclipser de nouveau le câblage ([remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Contacts électriques** — *Une seule source, à confirmer par le département 11 :* selon Brembo, toujours s'assurer, après l'installation, que les contacts électriques sont correctement raccordés ([notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496)).
- **Composants électriques** — *Une seule source, à confirmer par le département 11 :* selon Brembo, ne pas soumettre les composants électriques à des charges électrostatiques ni à des chocs susceptibles d'endommager les pièces en plastique ([notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496)).
- **Humidité** — *Une seule source, à confirmer par le département 11 :* selon Brembo, protéger de l'humidité les composants électriques démontés ([notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496)).

## Entretien & bonnes pratiques

- **Remplacement avec les plaquettes** — le témoin se remplace à chaque changement de plaquettes ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).
- **Contrôle des plaquettes** — les plaquettes de frein se contrôlent à chaque entretien ([plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).
- **Contrôle des témoins** — *Une seule source, à confirmer par le département 11 :* selon Delphi, inspecter régulièrement les témoins entre deux changements de plaquettes et les remplacer si nécessaire ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein)).

Les plaquettes de frein sont traitées dans la fiche [[plaquette-de-frein]].

## FAQ

**À quoi sert le témoin d'usure des plaquettes de frein ?** Il avertit le conducteur que les plaquettes de frein sont usées et doivent être remplacées ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).

**Comment fonctionne le témoin d'usure des plaquettes de frein ?** Le témoin mécanique émet un signal sonore en touchant le disque de frein quand la plaquette est usée ; le témoin électrique est un capteur qui déclenche une alerte au tableau de bord ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458)).

**Que faire quand le témoin d'usure s'allume ?** L'alerte signifie que les plaquettes de frein sont à remplacer ; continuer à rouler avec des plaquettes usées allonge la distance de freinage et peut endommager les disques de frein ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/)).

**Faut-il changer le témoin d'usure à chaque changement de plaquettes ?** Oui : le témoin se remplace par un neuf quand les plaquettes sont changées ([témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).

**Où se trouve le témoin d'usure ?** Il est porté par la plaquette de frein, en règle générale celle placée côté piston ; toutes les plaquettes d'un jeu n'en portent pas ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein)).

**Plaquettes de frein avec ou sans témoin d'usure ?** Cela dépend de l'équipement du véhicule : le témoin est mécanique ou électrique et, selon le montage, il fait partie de la plaquette ou forme une pièce rapportée ([installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/)).

**Comment changer un témoin d'usure ?** Le connecteur du témoin est débranché avant la dépose des plaquettes, puis un témoin neuf est posé et raccordé au remontage ; l'intervention sur le système de freinage revient à un personnel qualifié ([notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein)).

## Provenance & qualité

- **Sources** — cette fiche s'appuie sur 6 pages d'équipementiers archivées dans RAW : [témoins d'usure des plaquettes, Delphi](https://www.delphiautoparts.com/fra/fr/article/ce-quil-faut-savoir-sur-les-temoins-dusure-des-plaquettes-de-frein), [plaquettes de frein usées, Brembo](https://www.bremboparts.com/europe/fr/support/car/entretien/comment-puis-je-savoir-si-mes-plaquettes-de-frein-sont-us%C3%A9es-335458), [installation des plaquettes, ZF Aftermarket](https://aftermarket.zf.com/fr/portail-aftermarket/pour-les-ateliers/conseils-utiles/freins/installation-correcte-des-plaquettes-de-frein/), [plaquettes de frein, ATE](https://www.ate-freinage.fr/produits/plaquettes-de-frein/), [remplacer disques, plaquettes et étriers, HELLA](https://www.hella.com/techworld/be-fr/technique/frein-de-vehicule/disques-de-frein-et-etriers-de-frein/), [notice de démontage et de montage des plaquettes, Brembo](https://www.bremboparts.com/europe/fr/support/car/montage-auto/instructions-pour-le-d%C3%A9montage-et-l'installation-des-plaquettes-de-frein-pour-voitures-et-utilitaires-280496).
- **Statut des sources** — 3 de ces pages sont inscrites au catalogue en attente d'activation ; leur activation revient au propriétaire, après fusion de la PR RAW qui porte les captures.
- **Règle de preuve** — un fait général figure ici quand deux équipementiers indépendants le portent ; une précaution portée par un seul équipementier est écrite « à confirmer », attribuée à sa source, et remise au département 11.
- **Valeurs chiffrées** — cette fiche ne publie aucune cote, aucun couple de serrage, aucune pression, aucun intervalle kilométrique : ces valeurs se lisent dans la documentation du constructeur du véhicule.
- **Laissé hors du texte** — le détail électrique du témoin (boucle de fil parcourue par un courant, ouverture du circuit) : un seul équipementier le décrit.
- **Laissé hors du texte** — les témoins à deux niveaux et l'estimation de la distance restante avant le remplacement des plaquettes : un seul équipementier.
- **Laissé hors du texte** — les témoins intégrés au matériau de friction, non amovibles : un seul équipementier.
- **Laissé hors du texte** — l'endommagement du câblage et des clips par la chaleur ou lors d'autres interventions : un seul équipementier.
- **Laissé hors du texte** — la raison donnée au remplacement d'un témoin déposé (perte de sa capacité de rétention dans la plaquette) : une seule notice.
- **Laissé hors du texte** — la remise à zéro de l'affichage de maintenance après le remplacement des plaquettes et du témoin : une seule notice, propre à un véhicule.
- **Laissé hors du texte** — le détail du débranchement (boîtier de connexion dans le passage de roue, fiche de raccordement) : étapes d'une seule notice, propre à un véhicule.
- **Laissé hors du texte** — la surveillance du disque de frein par un témoin d'usure : aucune source admise lue n'en parle.
- **Laissé hors du texte** — les épaisseurs de garniture, les kilométrages et les autres chiffres des équipementiers.
