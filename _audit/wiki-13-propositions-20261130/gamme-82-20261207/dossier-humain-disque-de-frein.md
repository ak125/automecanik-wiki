# Dossier humain : disque de frein, réponses FAQ vibration et MIN TH (7 décembre 2026)

**Avis humain : EN ATTENTE.** Mandat 09, gamme 82 seulement. Ce dossier remplace ses versions des commits `f3522f9` et `f857788` : le texte de la fiche a changé (commits `7a63fb8`, puis `4c245cc` pour la page Brembo « Indications et rodage »). Le dossier du lot du 3 décembre (`import-rdw-eurlex-20261203/dossier-humain-disque-de-frein.md`) ne vaut plus pour cette version ; ses questions restent posées (6 `manual_review`, paragraphe contrôle technique, attribution EUR-Lex).

> **Note du 2026-12-08 (candidat d'intégration).** Ce dossier est repris dans une branche limitée au disque 82. Le dossier du lot du 3 décembre n'y est pas : il reste sur la branche locale `claude/wiki-disque-r3-20261207`, avec le lot des 13 fiches. Les commits `f3522f9`, `f857788`, `7a63fb8`, `4c245cc`, `c4b8938`, `064a8ea`, `e4108ec`, `848ff12`, `1d1d85e` et `f1f62dc` sont ceux des branches locales d'origine, conservées sans être poussées. La correspondance avec les commits du candidat figure à la section « Candidat d'intégration limité au disque 82 », en fin de dossier.

| Élément                                | Lot du 3 (`064a8ea`)                                               | Cette version (WIKI `4c245cc43443ad2aa8af6c484df216bed9a58d1b`, RAW `848ff12f7167c3b9c4767a4af93dbfae36e7b4a0`) |
| -------------------------------------- | ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Fichier `proposals/disque-de-frein.md` | `6955aab95b370fb259e18462d6f0463042df48e4c8e83c7435778230f53866e2` | `7df3459ed8bbaf4fe0ae1ecd15dd298931771b60a6320941aa658bae56195d00`                                              |
| `content_hash` (corps)                 | `sha256:9335dc33…`                                                 | `sha256:889169eb40b2fb426ac2ee35bd6dc5d1509df748909fc8f94211879fb77b5e59`                                       |
| Texte évalué                           | `9d09ba9c1b7b57c87ba313b87099058b6e34993881d15613a08e7b8439041a2f` | `456776291cd0365fb7a46f9a0c5f2b960f639582eef042a85ff1811dd33ab4b8`                                              |
| Carte                                  | `36ea7dab…`, 72 entrées                                            | `1abb3d2e546e5d5cc83fe53608b19d29cae18cbdabef30c496d40293d91c1a88`, 83 entrées                                  |
| Catalogue des sources                  | —                                                                  | `13d7fc2b99d5bfe4396d12b1978e1e4eca0cdffa42c3bbc7be30bd17e5bfeb2b`                                              |
| Clé de revue sémantique                | `2e95d93a…`, ABSENT                                                | `ef28a6e2ba75f5209a95c117a8b271c2a541ee9684ccf93b11342826718d06e7`, ABSENT                                      |
| Décideur (seuil 0,85)                  | BLOCKED, C 0.65 ; COV, SAFETY, DIV, SCORE                          | BLOCKED, C 0.65 ; COV, SAFETY, DIV, SCORE (inchangé)                                                            |

Moteurs : décision `2cbf084a801c`, évaluation `63973e524bbe`. Sortie du décideur : `/tmp/disque-r3-20261207/decideur-20261207T2223Z.json` (SHA-256 `fcf6288ce8ef591d454c722faf408bdbec53d3ef32e3f74b259f0ac1fb018823`), hors dépôt.

## Ce qui a changé

1. Question « Le volant tremble au freinage : le disque est-il voilé ? », réécrite le 7 décembre :

   > Pas forcément. Une vibration au freinage ne suffit pas à conclure que le disque est voilé : la cause principale du broutement à froid est la variation d'épaisseur du disque, et le broutement a le plus souvent plusieurs causes (dépôt de matière ou zones durcies dues à des pics de température au freinage, faux-rond dû au montage, pièces de roulement défectueuses, balourd des roues). Il faut rechercher la cause pas à pas. Ce sont deux mesures distinctes : la variation d'épaisseur se mesure au micromètre en plusieurs points de la circonférence du disque ; le voile, déplacement latéral de la face du disque, se contrôle frein monté, au comparateur, sur plusieurs tours de roue. Demandez à l'atelier quelle mesure a révélé un défaut avant de décider du remplacement.

1. Question ajoutée « Que signifie MIN TH sur un disque de frein ? » :

   > MIN TH (Minimum Thickness) désigne l'épaisseur minimale indiquée sur le disque lui-même : la limite est propre à ce disque. Demandez à l'atelier cette limite et la plus faible épaisseur mesurée en plusieurs points de la piste. Si cette mesure est inférieure à MIN TH, le disque doit être remplacé ; cette fiche ne donne aucune valeur universelle en millimètres.

1. Commit `7a63fb8` : la phrase datée de « Provenance & qualité » dit maintenant que l'égalité avec MIN TH n'est pas affirmée parce que la seule page qui la couvre, chez le même équipementier qu'une des deux pages actives, est archivée dans RAW mais pas activée ; et qu'aucune voie de promotion n'est ouverte pour une fiche de sécurité, sans qu'une relecture humaine en tienne lieu. Note datée dans `review_notes`. Deux entrées `to_capture` ajoutées au catalogue (ci-dessous). Carte inchangée.

1. Commit `4c245cc` (rectification du 7 décembre) : la phrase de « Provenance & qualité » dit maintenant que l'égalité n'est pas affirmée alors que « deux équipementiers distincts le disent, dans deux pages archivées dans RAW mais pas encore activées ». La note de `review_notes` qui parlait d'une seule source est rectifiée. Entrée `to_capture` `brembo_indications_rodage_20261207` ajoutée au catalogue. Texte de la FAQ et carte inchangés.

**Écart avec les réponses du mandat.** La fiche ne reprend pas mot pour mot les deux réponses à vérifier : elle dit « Pas forcément » et non « Non », et « inférieure à MIN TH » et non « atteint la limite ou passe en dessous ». Ce choix suit les preuves actives : l'égalité est désormais documentée par deux fabricants, mais aucune de ces deux pages n'est active. Trancher cet écart ne relève pas de l'agent.

## Passages sources (captures RAW actives)

| Ancre                                                                 | Source (slug, capture)                                                           | Passage exact                                                                                                                                                                                                                                              |
| --------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| cause principale, variation d'épaisseur                               | `oem_zf_trw_brake_judder`, `aftermarket-zf-com-…-c38b7a9a.md` l.50               | « The main cause of cold juddering is the thickness variation in the brake discs »                                                                                                                                                                         |
| voile au comparateur, frein monté, plusieurs tours                    | idem l.61-62                                                                     | « Axial runout of brake discs is checked on the installed brakes and is carried out with a dial gage … measured over several wheel rotations »                                                                                                             |
| variation d'épaisseur au micromètre, plusieurs points                 | idem l.67                                                                        | « by means of a precision micrometer … measured on eight points on the circumference »                                                                                                                                                                     |
| mesurer avant de remplacer                                            | idem l.81                                                                        | « Often, only the brake discs and pads are replaced … even though measuring the components and possibly replacing them could localize and remove the fault »                                                                                               |
| MIN TH sur le disque, plus faible mesure, remplacement sous la limite | `brembo_epaisseur_disque_20261021`, `asia-bremboparts-com-…-119a1c97.md` l.34-35 | « La mesure doit être effectuée au moins en 4 points différents. La valeur la plus basse doit être prise en compte … valeur indiquée sur le disque … MIN TH … Si la mesure effectuée donne des valeurs inférieures à MIN TH, il faut remplacer le disque » |
| idem                                                                  | `hella_disques_frein_20261021`, `hella-com-…-eb410e50.md` l.89-95                | « Placer la jauge de mesure à plusieurs points (A) … Comparer la valeur la plus faible à la valeur de consigne … MIN TH … Si l'épaisseur est inférieure à la valeur de consigne, le disque de frein doit être remplacé »                                   |

## Captures RAW de ce lot, archivées mais pas activées

Faites avec le runner natif (`auto-capture-runner.py --item --url --commit --json`, gitleaks natif) : commit RAW `bd48da76c3bee412a0b9ffac9f5198bb093c051c` pour HELLA et Delphi, commit RAW `848ff12f7167c3b9c4767a4af93dbfae36e7b4a0` pour Brembo (robots relu le 7 décembre : `User-agent: *`, `Allow: /` ; item de worklist au commit `f1f62dc`). Inscrites au catalogue en `to_capture` (commits WIKI `7a63fb8` et `4c245cc`) : la carte ne les cite pas, car `to_capture` donne `page_not_archived` en mode strict. Aucune n'est active ; rien n'est exporté (fiche dans `proposals/`, non admise).

| Slug                                 | Capture                                                                                                                                                                                                     | Fichier (SHA-256)                                                  | Passage utile                                                                                                                                                                                                                                                           |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `hella_epaisseur_minimale_20261207`  | `hella-com-wl-disque-de-frein-hella-epaisseur-minimale-202612-92c0c6d1.md`                                                                                                                                  | `b1b43226…`                                                        | l.23 : « Si l'épaisseur est inférieure ou égale à la valeur de consigne, le disque de frein doit être remplacé. »                                                                                                                                                       |
| `delphi_disques_voiles_20261207`     | `delphiautoparts-com-wl-disque-de-frein-delphi-disques-voiles-a4bf56bb.md`                                                                                                                                  | `f953df11…`                                                        | l.26 : vibrations « pourraient être causés par la variation d'épaisseur du disque (DTV) ou le faux-rond » ; l.28 : « Une mesure de DTV élevée pourrait conduire à un diagnostic erroné courant de disque voilé » ; l.30 et l.36 : pied à coulisse, comparateur à cadran |
| `brembo_indications_rodage_20261207` | `bremboparts-com-wl-disque-de-frein-brembo-indications-rodage-7d2b1cca.md` (URL `https://www.bremboparts.com/europe/fr/support/car/entretien/indications-et-rodage-90374`, capturée `2026-12-07T22:20:53Z`) | `b6d6b4e8881db384a182ac2853ac0fddcd5e772f176a51ee426f99c2d1e3809d` | l.25 « Quand faut-il remplacer le disque de frein? » ; l.26 : « après avoir constaté que l'épaisseur du disque est inférieure ou égale à l'épaisseur minimale indiquée sur le disque (en anglais, MIN TH pour MINimum THickness) »                                      |

## Provenance des documents (RAW `1d1d85e`)

Notice `sources/web-research/disque-de-frein/documents-20261207-source-index.json`, selon la convention `source-index.json` de `sources/web-research/<gamme>/` : URL, empreinte, pages, passages, légendes, attribution, droits et état d'archive des trois documents. Aucun fichier n'est versé dans RAW : droits `unknown`, et aucune voie native n'accepte un PDF ou une image (`archive-official-original` exige `license.status: known` et un type JSON ou XHTML ; le runner ne capture que le HTML). Les copies sous `/tmp/disque-r3-20261207/` sont des copies de travail, pas RAW.

| Document                                                 | SHA-256                                                            | Archive                                                                                            |
| -------------------------------------------------------- | ------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- |
| PDF HELLA, 3 pages                                       | `af488f07aed2f1fe14eaa62c47e8ab510797f0ba1ecacce734880e95f24fe468` | texte de la même page en RAW (capture `92c0c6d1`) ; PDF non archivé                                |
| PDF Ferodo « Broutement des freins N°2 », page 1         | `e491c4be0dfc8abc40f751374676c79f2ac76db9103429b9d5c159ba4bc40484` | non archivé : `ferodo.com` hors allowlist, pas de voie PDF                                         |
| Schéma original « Lire deux mesures sur un même disque » | `dc26c773d529b17f0fcb6d65e4052acfa9afb757f8c3c71e373bf6016456a0fa` | non archivé en RAW ; visuel archivé dans le Space, dossier `page_3c84f892d5a8819197953c720f787b85` |

## Limites à examiner

- **Égalité avec MIN TH : rectification.** La version précédente de ce dossier (commit `f857788`) affirmait « une seule source, non indépendante » et une recherche « négative » d'un deuxième fabricant. C'était faux : la recherche était incomplète. L'égalité est documentée par **deux fabricants distincts** :

  - HELLA, page du 7 décembre, capture `92c0c6d1` l.23 : « inférieure ou égale à la valeur de consigne » ;
  - Brembo, fiche FR « Indications et rodage », capture `7d2b1cca` l.26 : « inférieure ou égale à l'épaisseur minimale indiquée sur le disque (… MIN TH …) ».

  Chaque éditeur a une divergence interne : HELLA dit « inférieure » le 21 octobre, Brembo « inférieures à MIN TH » sur la page du 21 octobre (`119a1c97` l.35). Statut réel : les deux pages qui portent l'égalité sont `to_capture`, ni actives, ni dans la carte, ni exportées ; les pages actives disent « inférieure ». La fiche garde donc « inférieure ».

- « Une vibration au freinage ne suffit pas à conclure que le disque est voilé » reformule la page ZF, qui ne le dit pas en ces termes. La capture Delphi, archivée mais pas activée, le dit plus directement (l.28).

- « déplacement latéral de la face du disque » traduit « axial runout ». À juger.

- « Demandez à l'atelier… » est un conseil éditorial ancré sur le passage ZF « measuring the components ». À juger.

- La page ZF est en anglais ; les ancres sont des reformulations françaises.

- Droits d'usage des captures Brembo, HELLA, ZF et Delphi : `unknown`. Aucune illustration tierce importée.

## Examen indépendant des faits déjà admis

1. **Divergences internes HELLA et Brembo sur l'égalité.** Chacun des deux éditeurs dit « inférieure » sur sa page active du 21 octobre et « inférieure ou égale » sur sa page capturée le 7 décembre. Ce n'est pas une contradiction entre éditeurs : deux fabricants distincts couvrent l'égalité (rectification de la version `f857788`, qui disait « Brembo ne couvre pas l'égalité »), mais par des pages non activées.
1. **Fait approuvé contraire à la réponse 2.** `wiki/diagnostic/signs.md` (`review_status: approved`, `reviewed_by: skill:adr-032-rg-1@claude`, « snapshot 1:1 du SIGNS_DATA hardcodé ») porte, pour « Vibration au volant » : « Au freinage = disques voilés ». Les pages ZF et Delphi contredisent ce raccourci. Exports de cette fiche : tous à false ; aucune occurrence dans `frontend/app` ni `backend/src` du monorepo au 2026-12-07. Correction hors du périmètre de ce lot : signalée seulement.
1. **R3 servie (legacy, hors WIKI).** Voir le relevé du 7 décembre plus bas.

## Relevé de la R3 servie en DEV (7 décembre 2026, après le travail de ce lot)

Lecture seule, sans interaction ni modification. Dossier `/tmp/disque-r3-20261207/apres-20261207T2217Z/`, hors dépôt :

- page `http://127.0.0.1:3000/blog-pieces-auto/conseils/disque-de-frein` relevée dans Chromium sans interface, HTTP 200 à `2026-12-07T22:17:08.874Z`, sans en-tête `x-r3-canary` :
  - capture `r3-navigateur.png` (SHA-256 `e70ed65f…`) ;
  - texte visible `r3-navigateur.json` ;
  - DOM ;
- API `GET /api/r3-guide/disque-de-frein` à `22:17:15Z` (`api-r3-guide.json`, SHA-256 `f25b4ef6…`) : `updatedAt` 2026-02-17.

Le texte de l'article est identique à celui du relevé « avant » de 20:57Z (SHA-256 `7ae48aa2…`), et la capture d'écran l'est aussi. La comparaison est dans `comparaison-reponses.json`.

**Réponse 1 (MIN TH).** Critères : MIN TH, limite inscrite sur le disque, plus faible mesure en plusieurs points, remplacement à la limite ou en dessous.

- Aucun critère n'est affiché, dans la page comme dans l'API.
- Seule la phrase « épaisseur sous minimum constructeur = remplacement immédiat » apparaît : elle ne dit ni MIN TH, ni la limite propre au disque, ni la mesure en plusieurs points, ni l'égalité.

**Réponse 2 (vibration).** Critères : « Non », une vibration ne suffit pas à conclure au voile, variation d'épaisseur, demander la mesure.

- Aucun critère n'est affiché : ni « Non », ni « variation d'épaisseur », ni « DTV ».
- Le tableau de diagnostic affiche « Vibrations au volant au freinage (surtout a vitesse élevée) » avec pour cause « Usure normale (60%) ».
- Il affiche aussi « Pulsation dans la pédale de frein » avec pour cause « Disque voile (20%) — déformation due a un échauffement excessif ».
- Ces textes sont sans source et contraires à la page ZF.

**Témoin.** Le titre « Changer un disque de frein : guide complet \[2026\] » et la phrase « Le disque de frein transforme l'énergie cinétique du véhicule en chaleur… » sont bien affichés.

**Conclusion.** Les deux réponses ne sont pas servies. Rien n'a été admis ni exporté, donc aucun « après » réel n'existe.

## Questions à l'avis

1. Les deux passages FAQ sont-ils fidèles aux passages cités, et dans leur portée (points « Limites ») ?
1. L'égalité est documentée par HELLA et Brembo, mais pas activée. Garder « inférieure » tant que les deux pages restent `to_capture` ? Passer à « inférieure ou égale » après activation des deux ? Ou retirer la question MIN TH ?
1. Les questions du lot du 3 décembre (6 `manual_review`, contrôle technique, attribution EUR-Lex).

Toute modification du texte ou de la carte change ces empreintes et rend ce dossier caduc.

## Décisions d'autorité (aucune n'a été prise par l'agent)

1. **Fusion** des PR RAW et WIKI, une fois ouvertes : owner (l'agent ne fusionne jamais).
1. **Activation des sources inconnues** avec `activate-sources.py` et la clé de l'owner, sur `main` propre et CI verte. L'autorité d'une source inconnue reste un acte humain au principe P10 du journal du monorepo. Sources concernées :
   - `eu_dir_2014_45_controle_technique` : le fichier `sources/official-originals/ue-directive-2014-45-fr-jo-l127.xhtml` est bien en RAW et lu par le décideur ; c'est son statut `to_capture` au catalogue qui produit les 5 `page_not_archived` du motif COV ;
   - `hella_epaisseur_minimale_20261207` ;
   - `delphi_disques_voiles_20261207` ;
   - `brembo_indications_rodage_20261207`.
   - Sinon, retirer le paragraphe sur le contrôle technique.
1. **Verrou des fiches de sécurité.** P10 (`.claude/governance/journal-des-principes.md`) : « Le verrou des fiches de sécurité est fermé : elles n'ont aujourd'hui aucune voie de promotion automatique », et aucune relecture humaine d'une fiche n'en est une condition.
   - Malgré son nom historique, le code `SAFETY_HUMAN_REVIEW` ne se lève donc pas par un avis.
   - L'ouverture d'une voie relève d'une décision de gouvernance : un principe au journal, par PR.
   - `SAFETY_AUTO_APPROVAL_ADR` reste vide (`not_ratified`).
1. **Six entrées `manual_review`.** Décision humaine sur chacune : `disque-chaleur-evite-deformation`, `disque-voile-planeite`, `disque-ventile-chambre`, `disque-fonte-materiau`, `disque-entretien-1-brembo-epaisseur-disque-20261021`, `disque-personnel-qualifie`. *Remplacé le 2026-12-08 : traitées sur preuve RAW par la règle du générateur, voir « Séquence owner ».*
1. **Ferodo** : ajout de `ferodo.com` à l'allowlist et voie PDF dans RAW. Décision owner.
1. **Schéma original** : auteur, droits et usage en page. Décision owner, puis circuit éditorial.
1. **`wiki/diagnostic/signs.md`** : correction hors périmètre, à mandater.

## Restent ensuite, indépendamment de ces décisions

Même si toutes ces décisions étaient prises, quatre motifs resteraient :

- `dim_C_floor` : shadow C 0, « aucun_bloc » ;
- `SOURCE_DIVERSITY` : un seul `kind` ;
- `SUBSTANCE_SCORE` : 0.65 \< 0.85 ;
- revue sémantique native absente pour la clé `ef28a6e2…`.

*Mis à jour le 2026-12-08 : `dim_C_floor` est levé (substance B) ; la clé de revue est désormais `50f75f13…`. Voir « Séquence owner ».*

L'exécuteur est `_scripts/semantic_review_executor.py`. Son exécution se dépose sous `_audit/semantic-review/disque-de-frein/` et passe par une PR WIKI.

## Revue sémantique : prérequis manquant

Elle n'a pas été produite dans ce lot.

- L'exécuteur ne fait pas que valider un artefact : il appelle réellement des modèles, au moins deux passes de détection et les réfutateurs du protocole, avec une commande `--command` contenant `{model}`.
- `_meta/semantic-review.md` exige des passes « sans aucun outil, aucun serveur MCP, aucune instruction ni mémoire locale ». Sa commande documentée passe par `claude --bare`, qui exige une clé d'API. Sonde du 7 décembre depuis un répertoire vide, `claude --bare -p --model claude-haiku-5-5 --tools '' --strict-mcp-config --no-session-persistence` : « Not logged in · Please run /login », code 1. Aucune clé n'est fournie au processus, et l'agent n'accède pas aux clés.
- Sans `--bare`, la CLI chargerait instructions et mémoire locales : la passe violerait le protocole et serait invalide.
- Aucune commande étalonnée (ADR-119 D4 e, « vérifie la commande retenue et la consigne dans sa PR ») n'est consignée pour ce dépôt.

Prérequis : une clé d'API mise par l'owner à la disposition du seul processus relecteur, ou une commande étalonnée consignée par PR, avec au moins deux modèles pour l'indépendance des passes. Même un PASS ne lèverait pas le verrou P10.

Ce lot ne modifie ni le seuil, ni le moteur, ni la politique.

Ce n'est qu'après `review_status: approved` sous `wiki/gamme/` avec `exportable.seo: true` que viennent, dans l'ordre :

1. l'export SEO natif ;
1. la projection sur un banc isolé ;
1. la vérification de la R3 par l'API et le navigateur.

Aucune signature, aucune ratification, aucune revue sémantique, aucune activation ni aucun export n'a été fait par l'agent, ni au nom de Marwane.

## Séquence owner (mandat du 2026-12-08)

Base : RAW `848ff12f7167c3b9c4767a4af93dbfae36e7b4a0` (branche `claude/raw-disque-r3-20261207`, 8 commits sur `origin/main` `bedfe81`) ; WIKI `e4108eceeee8d5a5761d4c1bad084b3ab445758f` (branche `claude/wiki-disque-r3-20261207`, 13 commits sur `origin/main` `a8368b6`). Rien n'est poussé.

### Correction de fond faite (commit WIKI `e4108ec`)

1. **Les 6 entrées `manual_review` étaient bloquantes, pas informatives.** Elles faisaient échouer la condition de sécurité `no_manual_review_policy` (`promotion_decision.py`, `_safety_local_conditions`). Elles venaient d'un agent (`c4b8938`), pas d'un override humain documenté, seul sens que le schéma de la carte donne à `manual_review`. Chacune est prouvée par une page de source OEM active et capturée. Elle passe en `1_high` selon la règle owner de `_scripts/gen_coverage_map.py` (l.17-23), avec la confiance `medium` inchangée.

   | Entrée                                                | Passage RAW (`848ff12`)                                              |
   | ----------------------------------------------------- | -------------------------------------------------------------------- |
   | `disque-chaleur-evite-deformation`                    | Brembo épaisseur `…brembo-epaisseur-20261021-119a1c97.md` l.25-27    |
   | `disque-voile-planeite`                               | HELLA `…hella-disques-20261021-eb410e50.md` l.110                    |
   | `disque-ventile-chambre`                              | Brembo `…plaquette-de-frein-brembo-origine-equival-ebb13203.md` l.42 |
   | `disque-fonte-materiau`                               | même page, l.30                                                      |
   | `disque-entretien-1-brembo-epaisseur-disque-20261021` | Brembo épaisseur l.22                                                |
   | `disque-personnel-qualifie`                           | HELLA l.34                                                           |

   Le passage exact figure en commentaire au-dessus de chaque entrée, dans `proposals/_coverage/disque-de-frein.coverage.yaml`.

1. **Blocs `entity_data.editorial`** : function, failure_symptoms, maintenance_interval, selection_criteria, replacement_guidance et faq.

   - Ils sont restructurés à partir du corps déjà cité, sans affirmation nouvelle, sur le précédent de plaquette (PR WIKI #55, `0aa5f3b`).
   - Le paragraphe sur le contrôle technique est exclu de `maintenance_interval`, car sa source n'est pas active.
   - Le corps et son `content_hash` sont inchangés.
   - Sans ces blocs, la fiche, même promue, n'aurait produit aucune section R3 requise et serait retombée sur le legacy.

### Effet mesuré (décideur `promote.py --dry-run`, sorties locales hors dépôt)

|                             | Avant (`decideur-20261207T2223Z.json`)                                                        | Après (`decideur-20261208-candidat.json`)           |
| --------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Statut                      | BLOCKED                                                                                       | BLOCKED                                             |
| Substance                   | C                                                                                             | **B**                                               |
| Score                       | 0,65                                                                                          | 0,65                                                |
| Conditions sécurité fausses | `coverage_strict_pass`, `dim_C_floor`, `no_manual_review_policy`, `semantic_auto_review_pass` | `coverage_strict_pass`, `semantic_auto_review_pass` |

- Codes restants : COVERAGE_STRICT_FAIL, SAFETY_HUMAN_REVIEW, SOURCE_DIVERSITY, SUBSTANCE_SCORE.
- Validations du candidat : validate-frontmatter, quality-gates `--warn-as-fail` (0 WARN), check-coverage-map `--strict` et check-activation-guard passent ; tests `_scripts` : 112 passés.
- Clé de revue sémantique : `ef28a6e2…` → `50f75f13…`, car le frontmatter publié a changé ; le texte du corps, lui, est inchangé. Le relevé R3 du 7 décembre reste valable pour la page servie, qui est la page legacy et n'a pas changé.

### Les 4 sources `to_capture` : impact réel

Le circuit (`activate-sources.py` + `activation_receipt.py`) contrôle l'empreinte : `manifest_id` + `expected_sha256` comparés à `manifests/source-inventory.csv`. Il ne dépend pas du format, et l'original EUR-Lex `.xhtml` est accepté comme les `.md`. Les 4 `raw_ref` sont présents dans l'inventaire du RAW candidat, avec un sha conforme. Aucune des 4 n'est sur `origin/main`, ni en RAW ni au catalogue WIKI.

| Slug                                 | Nécessaire ?                                                                                                                                         |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `eu_dir_2014_45_controle_technique`  | **Oui**, pour lever COVERAGE_STRICT_FAIL (5 `page_not_archived`). Seule autre voie : retirer le paragraphe sur le contrôle technique, contenu utile. |
| `hella_epaisseur_minimale_20261207`  | Seulement pour affirmer « inférieure **ou égale** » à MIN TH. Aucune entrée de carte, aucun blocage levé.                                            |
| `brembo_indications_rodage_20261207` | Idem.                                                                                                                                                |
| `delphi_disques_voiles_20261207`     | Optionnel (corroboration).                                                                                                                           |

Les deux réponses actuelles sont déjà portées par des sources actives : vibration par ZF ; MIN TH « inférieure » par HELLA et Brembo du 21 octobre.

### Ordre des opérations (owner, sauf mention)

> Les étapes 1 et 2 sont remplacées par les branches du candidat d'intégration (section finale). Les étapes 3 à 11 restent valables.

1. **PR RAW** depuis `claude/raw-disque-r3-20261207` @ `848ff12`, puis fusion owner.
1. **PR WIKI** depuis `claude/wiki-disque-r3-20261207` @ `e4108ec`, puis fusion owner.
   - Elle porte aussi le lot des 13 (C3, 206, support). Le périmètre est à arbitrer : la PR peut être scindée entre catalogue `to_capture` et fiche disque.
   - Aucune PR ouverte (WIKI #142…#34, RAW #85…#39) ne porte ces branches.
1. **Activation**, sur checkouts WIKI et RAW propres au SHA de `origin/main`, CI verte :
   `python3 _scripts/activate-sources.py --raw-root <checkout RAW main> --key <clé privée Ed25519 de l'owner> --slugs eu_dir_2014_45_controle_technique`
   - Ajouter `hella_epaisseur_minimale_20261207 brembo_indications_rodage_20261207` si l'égalité MIN TH est voulue ; Delphi est optionnel.
   - Ensuite : `check-activation-guard`, puis PR du catalogue et du reçu `_audit/source-activations/`.
1. **ADR-119 D4** :
   - (e) étalonnage de deux relectures indépendantes de plaquette-de-frein au commit `88f9f88` ;
   - (f) artefact D2 pour plaquette ;
   - `_audit/semantic-review/` est vide sur `main` `a8368b6`.
1. **Revue sémantique de la fiche disque sur sa clé finale**, versionnée par PR. Elle se lance après toute modification du texte, et donc après la décision MIN TH :
   `python3 _scripts/semantic_review_executor.py proposals/disque-de-frein.md --command '<commande étalonnée contenant {model}>' --model <modèle A> --model <modèle B> --raw-root <checkout RAW main>`
   Prérequis : clé d'API mise à la disposition du seul processus relecteur, ou commande étalonnée consignée par PR. Voir « Revue sémantique : prérequis manquant ».
1. **PR de gouvernance** `SAFETY_AUTO_APPROVAL_ADR = "ADR-119"` (`promotion_decision.py:668`), recevable seulement après (a) à (f). Décision owner, pas agent.
1. **SOURCE_DIVERSITY et SUBSTANCE_SCORE** : décision owner, sans gonflage.
   - Le schéma n'admet que `raw`, `external_url` et `manual`. Il n'y a donc pas aujourd'hui de second `kind` honnête ; un alias `external_url` est proscrit par `docs/document-proposals.md:54`.
   - Score : 0,3467 (confiances) + 0,30 (rubriques) + 0 (liens) + 0 (diversité) = 0,65.
   - Des liens `[[slug]]` seuls donneraient 0,8467, arrondi à 0,85 : ce serait un artefact d'arrondi, pas une correction.
1. **Décideur, promotion, puis export SEO natif** (`build_exports_seo.py`, workflow `wiki-exports-seo-generate.yml`).
   Aperçu en lecture seule de l'export : R3_CONSEILS function, failure_symptoms, maintenance_interval, replacement_guidance et faq ; R6 selection_criteria ; R4 related.
1. **Projection DEV, sur une base isolée seulement** : `POST /api/admin/seo-projection/feed/trigger-entity` avec le corps `{"entityType":"gamme","entityId":"disque-de-frein","projectionRole":"R3_CONSEILS"}`.
   - Route sous `AuthenticatedGuard` + `IsAdminGuard`.
   - Lit `<SEO_PROJECTION_EXPORTS_ROOT>/gamme/disque-de-frein.json`.
   - Le writer écrit `__seo_entity_facts` et `__seo_content_blocks`, puis rafraîchit les MV. Il n'a pas de mode d'essai, sauf `READ_ONLY`.
1. **Drapeaux** :
   - `SEO_PROJECTION_READ_V1=true` (`backend/src/config/feature-flags.service.ts:224`, OFF par défaut) ;
   - `SEO_PROJECTION_READ_CANARY` contenant `R3_CONSEILS@gamme:disque-de-frein` (`r3-projection-decision.service.ts:137-141`).
   - Le mapper exige function, maintenance_interval et failure_symptoms (`projection-r3.mapper.ts`, `R3_RENDER_CONTRACT`) ; sinon toute la projection retombe sur le legacy (`r3-projection-decision.service.ts:170-171`).
1. **Cache** : invalidation via `POST /api/r3-guide/disque-de-frein/cache/invalidate` (admin ; préfixe `r3-guide:v3:`, 24 h). Ensuite, vérifier l'API `r3-guide` et la page : FAQ S8 « Questions fréquentes », réponses vibration et MIN TH.

### Points techniques réellement bloquants à ce jour

- **Verrou sécurité** : P10 et ADR-119 D4 (e)/(f) non remplies.
- **Revue sémantique** : absente pour `50f75f13…` ; il manque une clé d'API ou une commande étalonnée.
- **COVERAGE_STRICT_FAIL** : `eu_dir_2014_45_controle_technique` n'est pas actif, et rien n'est encore sur `main`.
- **SOURCE_DIVERSITY** : pas de second `kind` honnête dans le schéma actuel.
- **SUBSTANCE_SCORE** : 0,65 \< 0,85.
- **Base DEV non isolée** : le projet Supabase est partagé, donc aucune projection ni écriture n'est possible côté DEV.

La filière DEV n'a donc pas été appliquée. Aucune activation, aucune signature, aucun push et aucune fusion n'ont été faits par l'agent.

## Candidat d'intégration limité au disque 82 (2026-12-08)

Deux branches locales, rebasées sur `origin/main` courant. Elles excluent les fiches C3, 206 et les 11 autres fiches du lot des 13, ainsi que les données du parc néerlandais (RDW). Les branches d'origine sont conservées intactes. Rien n'est poussé, aucune PR distante n'est ouverte.

### Refs prêtes

| Dépôt | Branche                                     | Base (`origin/main`)                       | Tête                                                 |
| ----- | ------------------------------------------- | ------------------------------------------ | ---------------------------------------------------- |
| RAW   | `claude/raw-disque82-integration-20261208`  | `bedfe81414ef055d53da66ceeb3dbd8a3da24d61` | `efa02c219eb2aa3de5f042321592d66ac92bbf08`           |
| WIKI  | `claude/wiki-disque82-integration-20261208` | `a8368b6d331f220ae1bae6e50a57a38c8cf527b0` | commit qui ajoute ce dossier, au-dessus de `f49c96d` |

Correspondance RAW (cherry-pick, fichiers identiques octet pour octet à `848ff12`) :

| Candidat             | Origine              | Contenu                                                                                                |
| -------------------- | -------------------- | ------------------------------------------------------------------------------------------------------ |
| `a26a806`            | `ff56247`            | prérequis commun : outil `archive-official-original.py`, son schéma, ses tests, `.gitattributes -text` |
| `9982688`            | `944c2a2`            | prérequis commun : filtres du périmètre et des données personnelles                                    |
| `26dda71`            | `0ece0be` (partiel)  | directive 2014/45/UE seule (original EUR-Lex et provenance), sans le parc RDW                          |
| `2072fb9`, `312b27e` | `696ea32`, `bd48da7` | HELLA épaisseur minimale, Delphi disques voilés                                                        |
| `f125e44`            | `1d1d85e`            | notices de provenance des PDF                                                                          |
| `f670939`, `efa02c2` | `f1f62dc`, `848ff12` | Brembo indications et rodage                                                                           |

Le prérequis commun (commits 1 et 2) vient de la branche locale `claude/raw-import-rdw-eurlex-20261203` (`0ece0be`), qui n'a ni branche distante ni PR. Il est isolé proprement : 8 fichiers d'outillage, sans aucune donnée. Le diff RAW complet compte 18 fichiers, et aucun ne touche RDW, C3 ou 206.

WIKI : `c983eb9` ajoute les seules 4 entrées `to_capture` au catalogue (+95 lignes, aucune suppression). `f49c96d` reprend la fiche, la carte et `suite-20261202/disque-decision-brief-retire.yaml` dans l'état de `e4108ec`. Le commit suivant ajoute ce dossier.

### Contrôles (2026-12-08)

- **RAW** :
  - `regen-manifests.py --check` OK (5022 fichiers) ;
  - `gates.py --all` passe, avec le même WARN gate A que `main` ;
  - `pytest _scripts/` : 809 passés ;
  - `pre-commit` non installé sur le DEV, donc mdformat et trailing-whitespace n'ont pas été relancés.
- **WIKI** (contre le RAW candidat) : validate-frontmatter, quality-gates `--warn-as-fail` (0 WARN), check-coverage-map `--strict` (83 entrées) et check-activation-guard passent.
- **Préqualification native, sans signature ni écriture.** Elle reprend l'étape de qualification de `activate-sources.py issue()` : `input_files`, `activate_catalog` en mémoire, instantané temporaire, puis `quality-gates.py --cross-repo`. Elle n'exécute ni `qualified_main` ni `sign_payload`.
  - Avec `eu_dir_2014_45_controle_technique`, `hella_epaisseur_minimale_20261207` et `brembo_indications_rodage_20261207` contre le RAW candidat : rc=0, « 0 FAIL — 0 WARN (25 entrées active vérifiées) ». Le worktree est inchangé et le catalogue garde le SHA-256 `13d7fc2b…`.
  - Contrôle négatif contre RAW `main` `bedfe81` : 3 FAIL `source_unresolved`. **La PR RAW doit donc être fusionnée avant l'activation.**
- **Décideur normal** (`promote.py --dry-run`) : BLOCKED, substance B, score 0,65. Codes : COVERAGE_STRICT_FAIL, SAFETY_HUMAN_REVIEW, SOURCE_DIVERSITY, SUBSTANCE_SCORE. Clé sémantique `50f75f13…`, ABSENT. Résultat identique à `e4108ec`. Sortie hors dépôt, SHA-256 `6e1f1d47…`.

### Action owner exécutable

1. Ouvrir et fusionner la PR RAW depuis `efa02c2`.
1. Ouvrir et fusionner la PR WIKI depuis la tête de `claude/wiki-disque82-integration-20261208`.
1. Activer, sur des checkouts propres de `main` avec CI verte :
   `activate-sources.py --slugs eu_dir_2014_45_controle_technique`. Ajouter les slugs HELLA et Brembo si l'égalité MIN TH est voulue.
1. Faire une PR du catalogue et du reçu.

Cette action lève COVERAGE_STRICT_FAIL. Elle ne lève ni le verrou sécurité, ni la diversité, ni le score, et n'exige aucun arbitrage sur les 13 fiches.

### Dépendances non levées

- **Verrou sécurité** (ADR-119 D4) :
  - (e) étalonnage et (f) artefact D2 : aucune PR, ni fusionnée ni en brouillon.
  - #131 (d) est fusionnée.
  - #134 (brouillon) étalonne le skill de qualification ADR-131 sur plaquette, via `claude -p` sans `--bare`. Ce n'est ni (e) ni (f).
  - #142 (brouillon) câble `technical_qualification_pass`.
  - Aucune PR ne lève `SAFETY_AUTO_APPROVAL_ADR`.
- **PR WIKI #135** (brouillon, filtre-a-huile, tête `d9dc30e`) :
  - L'artefact r10 (`da4e82c`) consigne les modèles, 2 passes, 3 réfutateurs et un FAIL (58 constats). Il ne consigne ni la commande, ni `--bare`, ni le mode d'authentification, ce que `_meta/semantic-review.md` n'exige pas.
  - Précondition d'authentification : `--bare` exige une clé d'API (`semantic-review.md`). L'authentification réellement utilisée n'est pas vérifiable.
  - **Elle n'est pas étalonnée** : aucune commande consignée par PR, aucun étalonnage D4 (e).
- **SOURCE_DIVERSITY** :
  - `external_url` honnête : il faut une page réellement distincte des 6 captures citées. Elle doit être archivée dans `sources/web-clips/`, voie **humaine** (Obsidian Web Clipper, schéma `web-clip-frontmatter`, Gate G), puis citée avec `archive_path` pour une affirmation qu'elle porte réellement. Aucune n'existe aujourd'hui (`web-clips/` est vide). Une capture agent (`sources/auto-captures/`) resterait de kind `raw`.
  - `manual` : `note` et `author` humains requis. Sa raison d'être, « absence d'autre source vérifiable », ne s'applique pas ici, puisque des sources vérifiables existent. L'agent ne peut pas la rédiger.
  - Les 5 fiches canon à 2 kinds ne fournissent pas de modèle sûr : les 6 `external_url` de plaquette-de-frein reprennent les URL de ses captures raw (des alias).
- **Lien interne vers plaquette-de-frein : non conseillé aujourd'hui.**
  - La fiche est au canon (`35d057b`, validation automatique) sans artefact D2.
  - L'écart de sécurité de la FAQ Q5 a été confirmé par deux relectures en FAIL au commit `88f9f88`. La fiche relève donc d'un retrait §10 tant que (e) et (f) ne sont pas faites.
  - Sa diversité repose sur des alias.
  - Le lien ne servirait ici que le score.
- **SUBSTANCE_SCORE** : 0,65 \< 0,85. Pas de changement pour le score seul.

### Runtime DEV (lecture seule, 2026-12-08 10:58 UTC)

- `GET /api/r3-guide/disque-de-frein` : 200, réponse identique octet pour octet à celle du 7 (SHA-256 `f25b4ef6…`), sans `projectionMeta` ni en-tête canary.
- Chromium 149 headless, page `/blog-pieces-auto/conseils/disque-de-frein` :
  - 200, `x-r3-canary` absent ;
  - texte visible identique (SHA-256 `ec67ce8d…`), titres et FAQ identiques ;
  - le DOM ne diffère que par 1 nonce CSP, 1 identifiant de panier anonyme et 9 horodatages.
- La page servie est le legacy, inchangé. Le changement de la fiche WIKI (frontmatter et blocs) n'est pas servi : rien n'est fusionné, exporté ni projeté.

### Isolement DEV : partagé (preuve non sensible)

- Le backend DEV (`node dist/main.js`, répertoire `backend/`) lit `backend/.env`. Son `SUPABASE_URL` vise le projet `cxpojprgwgubzjyqzmoq`, et la CSP DEV cite le même hôte.
- La CSP publique de www.automecanik.com cite le même projet.
- `.claude/rules/deployment.md` (l.81) parle de « DB partagée ».
- L'environnement du processus n'a pas été lu (accès refusé, non contourné).
- Conséquence : `trigger-entity`, qui écrit `__seo_entity_facts`, `__seo_content_blocks` et les MV, est **exclu côté DEV**.

Enchaînement de projection correct :

1. promotion ;
1. export SEO natif ;
1. sur une base isolée seulement, `trigger-entity` hors `READ_ONLY` ;
1. RPC `get_active_seo_projection` ;
1. `SEO_PROJECTION_READ_V1` et canary `R3_CONSEILS@gamme:disque-de-frein` ;
1. invalidation `r3-guide:v3:` ;
1. API, puis page.
