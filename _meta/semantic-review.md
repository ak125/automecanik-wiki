# Auto-review de sens

> Norme : ADR-119 (vault, acceptée le 2026-10-30), D1 à D3 et D8. Condition `semantic_auto_review_pass` de la Safety Auto-Gate (`_meta/quality-gates.md` §7).
>
> Code : `_scripts/semantic_review.py` (découpage, clé, dépôt, verdict), `_scripts/semantic_review_executor.py` (exécuteur). Schéma : `_meta/schema/semantic-review-run.schema.json`.

______________________________________________________________________

## §1 — Objet et rôles

L'auto-review vérifie que chaque affirmation du texte publié d'une fiche dit ce que disent les captures RAW qu'elle cite, et qu'elle n'omet rien de ce qu'elles rattachent au même sujet. Elle remplace toute relecture humaine, familles de sécurité comprises (ADR-119 D1).

| Rôle                | Composant                       | Fait                                                                                                    | Ne fait jamais                                                                      |
| ------------------- | ------------------------------- | ------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| module déterministe | `semantic_review.py`            | découpe le texte publié, calcule la clé, produit le paquet, dépose une exécution, recalcule son verdict | appeler un modèle                                                                   |
| exécuteur           | `semantic_review_executor.py`   | lance les passes et les réfutateurs, assemble leurs réponses en une exécution et la dépose              | rendre un verdict, committer, écrire la fiche                                       |
| relecteurs          | modèles appelés par l'exécuteur | relèvent les écarts, puis les réfutent ou les confirment                                                | voir la proposition de travail, le raisonnement du producteur ou un autre relecteur |
| décideur            | `promotion_decision.py`         | lit les exécutions versionnées et calcule la condition                                                  | approuver sur la seule auto-review : la condition est nécessaire, jamais suffisante |

Pour une fiche sécurité, la condition bloque. Pour les autres, elle est calculée et tracée en report-only (`semantic_review.blocking: false` dans la décision) ; la rendre bloquante est un durcissement, par PR WIKI (ADR-119 D3).

______________________________________________________________________

## §2 — Texte relu, segments et clé

- **Texte publié** : le frontmatter de la fiche sans les cachets que la promotion ajoute (`promotion_decision._published_frontmatter`), sérialisé en YAML, puis le corps.
- **Segments** (`segments`, révision `segmenter` du protocole) : `fm:<champ>` pour chaque champ du frontmatter publié, dans l'ordre des clés, puis `body:<n>`, à partir de 1, pour chaque bloc du corps (paragraphe, titre, bloc de code, tableau, liste…). Toute ligne non blanche du corps appartient à un seul segment. Chaque segment porte le sha256 de son texte.
- **Captures citées** : les `source_refs` de kind `raw`, triées et dédoublonnées, chacune épinglée par son `cid` (`sha256:<64 hex>`) sous un chemin relatif sans `..`. Leurs octets sont relus et comparés au `cid`. Une capture sans `cid` ne lie pas la relecture à ses octets : la fiche est en `INVALID_INPUT`.
- **Clé** : sha256 du JSON canonique de `{text_sha256, captures, protocol_revision}`, où `protocol_revision` est le sha256 du JSON canonique de `PROTOCOL`. Un nouveau texte, une capture changée ou une nouvelle révision du protocole font une nouvelle clé ; les exécutions de l'ancienne clé deviennent périmées.
- **Racine RAW** : `--raw-root`, sinon `AUTOMECANIK_RAW_PATH`, sinon `automecanik-raw` à côté du WIKI, comme pour les autres contrôles du décideur.

Lire une capture citée pour contrôler une fiche n'est pas la lecture de RAW par un consommateur qu'interdit ADR-031 : c'est la lecture que fait déjà le contrôle de provenance. Aucun RAG n'entre dans la relecture (ADR-031, ADR-046).

______________________________________________________________________

## §3 — Protocole

| Clé de `PROTOCOL`        | Valeur                                               | Effet                                                                                                                                                                                                                                                                   |
| ------------------------ | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `detection_passes_min`   | 2                                                    | au moins deux passes de détection indépendantes ; chacune couvre tous les segments ; un candidat relevé par une seule passe suffit                                                                                                                                      |
| `refuters_min`           | 3                                                    | au moins trois réfutateurs distincts par candidat                                                                                                                                                                                                                       |
| `refutation`             | `unanimous_with_capture_passage`                     | un candidat n'est écarté que si tous ses réfutateurs le réfutent, chacun avec un passage retrouvé dans une capture citée                                                                                                                                                |
| `omission_refutation`    | `unanimous_with_capture_or_fiche_passage`            | seule exception : un candidat dont toutes les affirmations visées sont des omissions peut aussi être réfuté par un passage de la fiche, retrouvé dans le segment nommé ; l'unanimité reste exigée                                                                       |
| `fiche_passage_segments` | `body:`, `fm:diagnostic_relations`, `fm:entity_data` | préfixes des segments où ce passage peut être pris ; les autres champs (sources, provenance, notes de revue) ne portent pas le contenu lu                                                                                                                               |
| `own_segment_omissions`  | `securite` : `fm:entity_data`                        | classe, puis segments jugés seuls : un candidat de cette classe qui ne vise que des omissions de ce segment n'admet, comme passage de la fiche, qu'un passage de ce même segment                                                                                        |
| `classes`                | `valeur`, `securite`, `sens`, `formulation`          | valeur : chiffre, unité, intervalle, quantité ; sécurité : écart qui peut conduire à une action ou à une omission dangereuse ; sens : affirmation contredite, déformée ou sur-généralisée, divergence entre sources non déclarée ; formulation : sans effet sur le sens |
| `blocking_classes`       | `valeur`, `securite`, `sens`                         | un écart confirmé de ces classes rend FAIL ; la formulation est consignée sans bloquer                                                                                                                                                                                  |
| `no_stake_omissions`     | `sens` : `formulation`                               | classe, puis classe retenue pour une pure omission confirmée dont tous les réfutateurs, au moins trois, disent qu'elle ne change aucun point de `stake_criteria` ; un seul doute, et la classe d'origine reste. `valeur` et `securite` ne sont jamais concernées        |
| `stake_criteria`         | `geste`, `cas_vise`, `risque`, `attribution`         | les quatre points jugés, chacun par oui ou non                                                                                                                                                                                                                          |
| `follow_up`              | `changed_units_and_every_blocking_remark`            | étendue d'une relecture de suite (§4)                                                                                                                                                                                                                                   |
| `follow_up_units`        | 1                                                    | révision du découpage fin d'une relecture de suite                                                                                                                                                                                                                      |
| `segmenter`              | 1                                                    | révision du découpage en segments                                                                                                                                                                                                                                       |

Une omission compte comme une affirmation : la fiche laisse de côté une condition, une précaution ou une cause qu'une capture citée rattache au même sujet. Elle se juge sur la fiche entière, pas sur le segment, sauf dans le cas du paragraphe « Sécurité dans `entity_data` » : ce qu'un autre segment écrit avec la même condition, sur le même sujet et avec la même portée n'est pas omis ; une mention voisine, plus faible ou limitée à un autre cas ne suffit pas. Une phrase qui devient fausse ou dangereuse lue seule (résumé, FAQ) reste un écart de sens ou de sécurité, jamais une omission, même si sa condition est écrite ailleurs.

**Preuve par la fiche.** La fiche ne se prouve jamais elle-même : une valeur fausse, une affirmation déformée, sur-généralisée, mal attribuée ou non portée ne se réfute que par une capture. Un passage de la fiche ne montre qu'une chose, la présence de ce qu'on lui reproche d'omettre. Le décideur ne l'admet que si toutes les affirmations visées par le candidat sont de kind `omission` et qu'il y en a au moins une (`targets_only_omissions`). Cette exception élargit la preuve admise par ADR-119 D2, sans changer les passes, les réfutateurs, l'unanimité ni les classes.

**Sécurité dans `entity_data`.** Les pages ne reçoivent que `entity_data`, jamais le corps (`build_exports_seo.py`). Une précaution de sécurité qu'une capture citée rattache à un sujet que `entity_data` traite, et que ce segment n'écrit pas, est donc une omission de `fm:entity_data`, même si le corps la porte. Elle se relève une seule fois, dans ce segment, en classe `securite`. Le décideur ne l'écarte que sur un passage d'`entity_data` lui-même ou d'une capture (`fiche_passage_scope`). Un sujet que `entity_data` ne traite pas ne lui crée aucune omission. Les autres omissions, et une omission de sécurité relevée dans le corps, se jugent sur la fiche entière.

Une affirmation qu'aucune capture citée ne porte est un écart, de la classe que donne sa portée. La connaissance propre d'un modèle peut lever un candidat, jamais l'écarter.

Durcir le protocole (passes ou réfutateurs plus nombreux, classe bloquante ajoutée) se fait par PR WIKI ; l'assouplir exige un ADR (ADR-119 D2). Toute modification de `PROTOCOL` change la clé. L'exécuteur accepte plus de passes ou de réfutateurs que le protocole pour une exécution donnée, jamais moins.

**Enjeu d'une omission.** Pour une pure omission classée `sens` (`stake_applies`), chaque réfutateur dit aussi, quel que soit son vote, si ce que la fiche laisse de côté change le geste, le cas visé, le risque ou l'attribution (`stake`, quatre booléens ; vrai aussi en cas de doute). Le décideur ne la consigne en `formulation` que si ses trois réfutateurs au moins répondent quatre fois faux et citent chacun un passage retrouvé. Un avis absent, un doute ou un passage introuvable la laisse en `sens`, bloquante. Une valeur, une omission de sécurité, une affirmation fausse, déformée ou mal attribuée ne sont jamais concernées. `confirmed_without_stake` compte les omissions ainsi consignées.

**Décisions de Marwane** (2026-12-23), qui fondent les écarts de ce protocole avec ADR-119 D2 :

- question 34, « a » : un oubli se juge sur la fiche entière (`omission_refutation`) ;
- question 41, « A » : une précaution de sécurité doit se trouver dans la partie de la fiche que le site affiche, pour la sécurité seulement (`own_segment_omissions`) ;
- question 44, « A. Oui, seulement les corrections » : après une relecture complète et ses corrections, seuls les passages corrigés se relisent ; un oubli sans enjeu est noté sans bloquer si les trois relecteurs sont d'accord ; une valeur fausse ou un problème de sécurité bloque toujours (`follow_up`, `no_stake_omissions`).

______________________________________________________________________

## §4 — Exécution

Une exécution suit `_meta/schema/semantic-review-run.schema.json` : clé et entrées de la clé, modèles utilisés, segments relus avec leurs affirmations (`affirmation` ou `omission`) ou la mention `no_claims`, passes avec les segments qu'elles couvrent, candidats avec la passe qui les a levés et leurs réfutations (`refuted`, `upheld` ou `undecidable`, avec un passage de capture `{path, cid, quote}`, un passage de la fiche `{segment_id, quote}` ou `null`). Elle ne porte aucun verdict. Le champ `error` signale une exécution dont une passe ou un réfutateur a échoué. Un indice d'affirmation mal numéroté n'est pas un échec : le candidat reste, sans affirmation rattachée (`claim_ids` vide), donc réfutable par une capture seulement. Il en va de même d'un candidat dont les indices ne désignent que des omissions alors qu'il ne s'annonce pas comme `omission` : un décalage d'un rang ne peut pas ouvrir la preuve par la fiche.

Elle est déposée sous `_audit/semantic-review/<slug>/<clé>/<sha256 de ses octets>.json` (JSON à clés triées, indentation 2) par `semantic_review.py record` ou par l'exécuteur, après validation du schéma, des références internes (passes, segments, affirmations, modèles) et de la clé contre la fiche courante. Une exécution n'est jamais remplacée : son nom est l'empreinte de son contenu.

Elle porte aussi `published_text`, le texte relu, dont l'empreinte est `text_sha256` : sans lui, elle ne peut pas servir de base à une relecture de suite.

**Relecture de suite.** Une exécution qui porte `follow_up.base_key` relit une fiche corrigée à partir d'une clé déjà relue en entier et versionnée. Elle ne déclare que cette clé. `follow_up_context` recalcule tout le reste depuis toutes les exécutions de la base, pour l'exécuteur puis pour le décideur :

- **Unités changées** (`review_units`, `follow_up_changes`) : le texte de la base et le texte courant sont comparés clé terminale par clé terminale dans `entity_data` (`fm:entity_data/<clé>/<clé>`, une liste entière formant une unité), champ par champ dans le reste du frontmatter, bloc par bloc dans le corps. Un bloc se compare avec ce qui l'introduit : titres, en-tête de tableau, phrase d'introduction. `segments` porte alors les unités nouvelles ou modifiées et, sous l'id `base:<id>`, l'ancien texte de celles qui ont été retirées ou remplacées. Chaque passe les couvre toutes, avec la fiche entière et les captures sous les yeux ; un écart que la correction crée ailleurs se rattache au passage changé.
- **Remarques à lever** : chaque écart bloquant confirmé de la base, de toutes ses exécutions, passe devant trois réfutateurs (`rechecks`). Il est levé seulement s'ils sont unanimes, avec un passage retrouvé que la base n'avait pas : pour une omission, un passage nouveau de la fiche, dans les segments admis au §3 ; pour toute autre remarque, un passage de capture et le texte fautif (`replaced`), recopié du passage visé de la base et que la fiche n'écrit plus nulle part. Sinon il reste confirmé, dans sa classe.
- **Remarques qui reviennent** : une remarque écartée ou levée par un passage de la fiche est de nouveau à lever dès que ce passage disparaît, même plusieurs relectures plus loin. Le passage qui la lève peut alors être ancien, si la fiche écrit toujours ce que la remarque demande, mais jamais un passage que portait déjà une version où la remarque bloquait.
- **Le reste** garde le résultat de la base : son texte et les captures citées sont identiques, octet pour octet.

Une relecture complète est nécessaire (`BaseRejected`) si les captures citées, `PROTOCOL` ou le modèle de fiche (`entity_type`, `schema_version`, `slug`, liste des champs) ont changé ; si la base n'a pas d'exécution complète et sans erreur, si l'une de ses exécutions est illisible ou sans `published_text`, ou si l'historique de la fiche a un trou ; si aucun passage n'a changé ; si une exécution du même protocole, hors de la chaîne, est aussi récente que la première exécution complète de la base ou plus. Une base peut être elle-même une relecture de suite : la chaîne remonte toujours à une relecture complète versionnée, réévaluée à chaque fois.

______________________________________________________________________

## §5 — Verdict d'une exécution

Le décideur recalcule le verdict ; le relecteur ne déclare ni verdict ni complétude.

- **Candidat écarté** : au moins trois réfutations, toutes `refuted`, chacune avec un passage dont la citation (normalisée NFC, blancs réduits) se trouve dans le texte d'une capture citée, même chemin et même `cid`, ou, pour un candidat qui ne vise que des omissions, dans le segment de la fiche nommé par `segment_id`, s'il est admis pour ce candidat (§3). `dismissed_by_fiche_passage` compte les candidats écartés avec au moins un tel passage.
- **Candidat confirmé** : une réfutation `upheld` ou `undecidable`, ou un passage absent, introuvable ou non admis. Un candidat confirmé sans réfutation `upheld` ancrée dans une capture est « non tranché » : aucune capture ne le tranche.
- **Candidat en attente** : moins de trois réfutations, toutes `refuted` et ancrées.
- **Omission sans enjeu** : une pure omission `sens` confirmée, que trois réfutateurs au moins disent sans enjeu (§3), compte en `formulation`.
- **Relecture incomplète** : segment attendu absent, segment inconnu ou d'empreinte différente, moins de deux passes, passe qui ne couvre pas tous les segments, candidat en attente. Pour une relecture de suite, les segments attendus sont les unités changées, et s'ajoutent : base refusée, remarque de la base non vérifiée, inconnue ou en attente, modèle de la base non consigné.

| Verdict      | Condition, dans cet ordre                                                                      |
| ------------ | ---------------------------------------------------------------------------------------------- |
| `FAIL`       | un écart d'une classe bloquante est confirmé, même si la relecture est incomplète ou en erreur |
| `ERROR`      | l'exécution porte `error` : elle se relance                                                    |
| `INCOMPLETE` | la relecture est incomplète : elle se relance                                                  |
| `PASS`       | relecture complète, aucun écart bloquant confirmé                                              |

______________________________________________________________________

## §6 — État de la condition

`semantic_review.review_status` lit toutes les exécutions de la clé courante. La condition n'est vraie que sur `PASS`.

| État          | Signification                                                                                                                                                                                      |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `FAIL`        | une exécution de la clé rend FAIL. Aucun PASS ne la remplace sur la même clé, quel que soit le modèle : seul un nouveau texte, de nouvelles captures ou un nouveau protocole font une nouvelle clé |
| `HISTORY_GAP` | une exécution de la clé a été versionnée puis retirée de l'arbre, ou un fichier de la clé est hors version ou modifié. Supprimer un FAIL ne débloque donc jamais la fiche                          |
| `UNREADABLE`  | un fichier de la clé est hors convention, son nom diffère de l'empreinte de son contenu, ou son JSON, son schéma, ses références ou sa clé sont invalides                                          |
| `PASS`        | une exécution de la clé rend PASS, sans FAIL, trou d'historique ni fichier illisible sur cette clé                                                                                                 |
| `INCOMPLETE`  | aucune exécution de la clé ne rend PASS, au moins une est incomplète : la relecture se relance                                                                                                     |
| `ERROR`       | aucune exécution de la clé ne rend PASS ni INCOMPLETE, au moins une est en erreur : la relecture se relance                                                                                        |
| `STALE`       | seules des exécutions d'une autre clé existent pour le slug                                                                                                                                        |
| `ABSENT`      | aucune exécution pour le slug                                                                                                                                                                      |
| `NO_CAPTURE`  | la fiche ne cite aucune capture RAW : rien ne peut porter ses affirmations                                                                                                                         |

L'état de la fiche suit l'ordre du tableau. Le décideur ajoute trois états qui ne jugent pas le contenu : `UNAVAILABLE` (racine RAW ou capture absente, historique git du WIKI superficiel ou illisible), `INVALID_INPUT` (référence de capture malformée ou non épinglée, octets différents du `cid`, slug invalide) et `EVALUATOR_ERROR`. Le contrôle des trous d'historique exige un clone complet du WIKI : sur un clone superficiel, la condition est `UNAVAILABLE`.

Les fichiers de `_audit/semantic-review/<slug>/` et les captures citées entrent dans le manifeste de la décision : une exécution ajoutée ou retirée après la décision la rend `STALE_DECISION`.

La trace de la décision (`semantic_review`) porte la clé et ses entrées, l'état, l'exécution qui le fixe (`verdict_run`), et pour chaque exécution son verdict, les écarts confirmés par classe, les candidats écartés et en attente, la part des écarts confirmés qu'aucune capture ne tranche (`unsettled_share`) et les modèles (ADR-119 D8).

______________________________________________________________________

## §7 — Usage

```bash
# 1. Relire : chaque passe et chaque réfutateur tourne dans un processus neuf, dans un répertoire
#    vide, avec pour seule entrée son invite et le paquet. L'exécution est déposée, FAIL compris,
#    et son évaluation affichée.
python3 _scripts/semantic_review_executor.py wiki/gamme/<slug>.md \
  --command "claude --bare -p --model {model} --system-prompt-file {context_file} --output-format json --tools '' --strict-mcp-config --no-session-persistence" \
  --model <modèle> [--model <autre modèle>] [--jobs 4] [--usage-file <hors du WIKI>.jsonl]

# 2. Versionner l'exécution déposée par PR WIKI, quel que soit son verdict. Non versionnée, elle
#    met la condition en HISTORY_GAP.

# 2 bis. Fiche corrigée après un FAIL : relecture de suite, à partir de la clé relue et versionnée.
#    Même commande, avec : --follow-up <clé de la base>

# 3. Lire l'état de la condition sur l'arbre versionné (code 0 seulement si PASS).
python3 _scripts/semantic_review.py verdict wiki/gamme/<slug>.md
```

- `--command` est obligatoire et doit contenir `{model}` ; il n'existe ni commande ni modèle par défaut. Les modèles passés par `--model` sont répartis à tour de rôle entre les passes, puis entre les réfutateurs, et consignés dans l'exécution.
- **Forme de l'invite** : une réfutation est faite d'une partie commune (consigne, tous les segments de la fiche, puis captures), identique octet pour octet pour toutes les réfutations d'une exécution, suivie du candidat. Avec `{context_file}` dans `--command`, la partie commune passe par un fichier temporaire placé hors du répertoire du relecteur, et stdin ne porte que le candidat ; pour une passe de détection, le fichier porte la consigne et stdin le paquet. Sans ce marqueur, stdin porte tout, partie commune en premier : c'est la forme d'un fournisseur qui met en cache les débuts d'invite sans qu'on le lui demande, comme `codex exec`. Les deux formes remettent les mêmes octets, dans le même ordre.
- **Cache** : le premier appel de chaque modèle se termine avant le lancement de ses autres appels de la même étape, puis `--jobs` s'applique. Si ce premier appel échoue, les suivants partent quand même : l'économie peut être perdue, le protocole ne change pas.
- **Usage** : `--usage-file` écrit une ligne JSON par réponse (appel, modèle, tokens lus et écrits en cache, tokens d'entrée hors cache lu, tokens de sortie, coût si la commande le donne), hors du WIKI et hors de l'exécution. Il lit l'enveloppe de `claude --output-format json` et les événements de `codex exec --json` ; pour toute autre sortie, l'usage est `null`.
- La commande doit donner au relecteur son invite pour seule entrée (stdin, et le fichier de `{context_file}` s'il est demandé) : aucun outil, aucun serveur MCP, aucune instruction ni mémoire locale, aucune session conservée. Avec le CLI `claude`, `--bare` écarte les instructions et la mémoire locales mais exige une clé d'API. L'étalonnage (ADR-119 D4 e) vérifie la commande retenue et la consigne dans sa PR.
- `--passes` et `--refuters` valent par défaut le minimum du protocole ; une valeur plus basse est refusée. `--timeout` borne chaque appel ; `--jobs` règle le parallélisme.
- Sorties de l'exécuteur : 0 si l'exécution est déposée (verdict affiché, FAIL compris) ; 2 si rien n'est déposé (commande sans `{model}`, protocole assoupli, `--usage-file` dans le WIKI, fiche sans capture, entrée illisible, base de `--follow-up` refusée : une relecture complète est alors nécessaire).
- Sans exécuteur : `semantic_review.py packet FICHE` écrit le paquet remis aux relecteurs ; `semantic_review.py record FICHE RUN.json` dépose une exécution assemblée ailleurs, aux mêmes contrôles. Sorties de `semantic_review.py` : 0 succès, 1 état autre que PASS (`verdict`), 2 entrée invalide ou indisponible.

______________________________________________________________________

## §8 — Limites connues

- **Versionnement** : l'exécuteur dépose l'exécution dans l'arbre de travail. Une exécution supprimée avant son premier commit ne laisse aucune trace ; versionnée, elle ne peut plus disparaître sans `HISTORY_GAP`.
- **Pertinence du passage** : le décideur vérifie qu'un passage cité figure dans une capture citée ou, pour une omission, dans le segment nommé de la fiche ; il ne vérifie pas qu'il tranche le candidat, ni que la portée est la même. L'unanimité de trois réfutateurs et la confirmation de tout autre vote bornent ce risque.
- **Classe et segment déclarés par la détection** : la borne du §3 sur `entity_data` suit la classe et le segment que la passe a écrits. Exemple : `entity_data` décrit la vidange sans avertir du risque de brûlure, le corps le fait, et la passe relève cette omission en `sens`, ou la rattache à un segment du corps. Le décideur admet alors un passage du corps. La consigne de réfutation demande de juger une telle précaution sur `entity_data` seul, quelle que soit la classe ; seule l'unanimité des trois réfutateurs peut donc contourner la borne. Classée `formulation`, l'omission serait confirmée sans bloquer, comme tout écart de cette classe.
- **Enjeu mal jugé** : un oubli réel classé `sens`, que les trois réfutateurs disent à tort sans enjeu, est consigné sans bloquer. Leurs avis restent dans l'exécution. Le décideur vérifie leurs passages et leurs réponses, pas la justesse de l'avis.
- **PASS non garanti pour une fiche juste** : mesuré sur une fiche courte le 2026-12-23 (mandat LF). Une fiche corrigée au plus près des captures, relue une fois en entier puis trois fois de suite, est restée en `FAIL` : 27, 6, 10 puis 2 remarques bloquantes, chaque réécriture d'une longue clé d'`entity_data` étant relue en entier. L'avis d'enjeu n'a rien allégé : sur 9 omissions de sens, les réfutateurs ont chaque fois retenu au moins un critère, y compris pour 6 remarques bloquantes jugées sans enjeu à la lecture.
- **Défaut ancien manqué** : une relecture de suite ne cherche pas de nouveau les défauts du texte inchangé. Un défaut que les passes de la relecture complète ont manqué n'est plus cherché ; seule une nouvelle relecture complète, toujours permise, peut le trouver.
- **Texte fautif cité** : pour lever une affirmation fausse, le décideur vérifie que le texte cité comme fautif était dans le passage visé et n'est plus dans la fiche ; il ne vérifie pas que c'est bien ce texte que visait la remarque. Dans `fm:entity_data`, que la relecture complète vise en bloc, ce peut donc être le texte d'une autre clé. L'unanimité borne ce reste. Une affirmation relevée sur un passage retiré (`base:<id>`) ne se lève que par une relecture complète.
- **Contradiction à distance** : la correction d'un passage peut en contredire un autre, inchangé. Le code ne le détecte pas ; la passe a la fiche entière sous les yeux et doit le relever.
- **Étiquette de l'omission** : c'est la passe de détection qui étiquette une affirmation `omission`. Une phrase dangereuse lue seule, étiquetée à tort `omission`, ouvre la preuve par la fiche ; seuls les réfutateurs peuvent alors la refuser.
- **Indépendance** : elle est mécanique (processus et répertoire séparés, aucune sortie partagée). Deux passes du même modèle restent corrélées : plusieurs `--model` la renforcent.
- **Invites et commande** : les invites de l'exécuteur et la commande de lancement n'entrent pas dans la clé ; seuls les modèles sont consignés. Modifier les invites est une modification du code de l'exécuteur, par PR WIKI.
- **Fiche et captures dans l'invite système** : quand `{context_file}` alimente `--system-prompt-file`, le texte de la fiche, qui vient de son producteur, et celui des captures, qui vient de tiers, ont rang d'invite système et non plus de message. Une fiche ou une capture qui contiendrait une instruction pourrait peser davantage sur un vote ; sans outil ni session, le relecteur ne peut rien faire d'autre que voter. L'étalonnage doit le sonder ; la forme sans marqueur évite ce rang.
- **Relances** : une exécution `INCOMPLETE` ou `ERROR` se relance sur la même clé ; chaque relance reste visible dans l'historique.
- **`no_disputed_claims`** reste une déclaration du frontmatter. L'auto-review la complète : une divergence non déclarée entre sources est un écart de sens (ADR-119 D3).
