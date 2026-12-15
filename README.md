# Directive_MotionDesign

Référentiel réutilisable pour guider des agents IA dans la conception, la reproduction, le montage, l'amélioration et la livraison de vidéos Motion Design.

## Contenu

- [`GUIDE_OPTIMISATION_TOKENS_MOTION_DESIGN.md`](GUIDE_OPTIMISATION_TOKENS_MOTION_DESIGN.md) — méthode complète, exigences de qualité et optimisation des tokens.
- [`PROMPT_MAITRE_UNIVERSEL.md`](PROMPT_MAITRE_UNIVERSEL.md) — instruction prête à copier dans un agent IA.
- [`templates/BRIEF_PROJET.md`](templates/BRIEF_PROJET.md) — fiche à compléter pour chaque production.
- [`examples/EXEMPLE_PRODUCTION.md`](examples/EXEMPLE_PRODUCTION.md) — exemple générique de déroulement et de contrôle.

### Document déjà présent dans le dépôt (conservé tel quel)

- [`Master-Prompt-Direction-Artistique de production .md`](Master-Prompt-Direction-Artistique%20de%20production%20.md) — master prompt de direction artistique, de reproduction fidèle et de production Motion Design premium.

### Extension V2 — système autonome

- [`PROMPT_DEMARRAGE_UNIQUE.md`](PROMPT_DEMARRAGE_UNIQUE.md) — unique instruction à donner à un nouvel agent.
- [`AI_SYSTEM/REGLES_PERMANENTES.md`](AI_SYSTEM/REGLES_PERMANENTES.md) — règles applicables à toutes les productions.
- [`AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md`](AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md) — déroulement standard d'une mission.
- [`AI_SYSTEM/MEMOIRE_EXPERIENCES.md`](AI_SYSTEM/MEMOIRE_EXPERIENCES.md) — mémoire d'expérience partagée entre agents.
- [`templates/BRIEF_PROJET_FACULTATIF.md`](templates/BRIEF_PROJET_FACULTATIF.md) — brief court et facultatif.
- [`workspace/PROJETS/README.md`](workspace/PROJETS/README.md) — organisation de la mémoire de projet.
- [`README_AJOUT_AU_DEPOT.md`](README_AJOUT_AU_DEPOT.md) — note d'accompagnement de l'extension.

Le brief complet [`templates/BRIEF_PROJET.md`](templates/BRIEF_PROJET.md) reste inchangé : la version courte de l'extension V2 est ajoutée à côté, sous un autre nom, afin de ne remplacer aucun document.

## Principe directeur

Respecter le brief, les ressources et les références fournis. Optimiser les tokens et le temps d'exécution sans supprimer les contrôles essentiels, sans inventer de validations et sans dénaturer une référence.

## Ordre de priorité

1. Instructions explicites de l'utilisateur.
2. Brief, textes, transcription et ressources fournis.
3. Référence désignée comme modèle.
4. Contraintes techniques de la plateforme et du format.
5. Choix créatifs de l'agent dans les espaces non spécifiés.

## Utilisation

1. Donner à l'agent IA le `PROMPT_MAITRE_UNIVERSEL.md`.
2. Joindre le brief rempli à partir du modèle.
3. Fournir les médias, textes, pistes audio et références nécessaires.
4. Demander une production suivie d'un contrôle intégral du fichier exporté.
5. Valider le résultat avant toute publication.

Les fichiers déjà présents dans le dépôt d'origine doivent être conservés. Ce pack ne demande aucune fusion automatique de documents existants.

## Signature de production

Par défaut, ajouter à chaque production la signature de producteur exacte : **MisterDesign 70 76 84 94**. Elle n'est omise que si l'utilisateur demande de la retirer ou si le brief prévoit une autre signature.

## Système autonome de production (extension V2)

L'extension V2 fait du dépôt un système de directives permanent. Au lieu de recoller les consignes à chaque projet, l'agent charge les règles du dépôt une seule fois ; il suffit ensuite d'envoyer la demande et les médias.

### Fonctionnement

1. **Démarrage** : donner à l'agent l'accès au dépôt et, s'il ne peut pas le lire directement, le contenu de [`PROMPT_DEMARRAGE_UNIQUE.md`](PROMPT_DEMARRAGE_UNIQUE.md).
2. **Chargement** : l'agent lit [`AI_SYSTEM/REGLES_PERMANENTES.md`](AI_SYSTEM/REGLES_PERMANENTES.md), puis le guide et le prompt maître, et consulte la mémoire du projet concerné. Il répond : « Directives Motion Design chargées. »
3. **Demande** : un message libre accompagné des médias suffit. Le brief est facultatif.
4. **Production** : l'agent suit [`AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md`](AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md) : comprendre la demande, clarifier seulement si nécessaire, préparer, produire, puis contrôler et livrer.
5. **Mémoire de projet** : un sous-dossier par projet dans [`workspace/PROJETS/`](workspace/PROJETS/README.md) (brief, décisions, sources, livraison).
6. **Capitalisation** : après la livraison, l'agent ajoute une entrée courte et vérifiée au journal [`AI_SYSTEM/MEMOIRE_EXPERIENCES.md`](AI_SYSTEM/MEMOIRE_EXPERIENCES.md) ; les agents suivants le lisent au démarrage.

### Principes appliqués par l'agent

- Aucun brief obligatoire ; une seule question à la fois, et seulement si elle est indispensable. Sinon, une hypothèse raisonnable, signalée brièvement.
- Fidélité à la référence lorsqu'elle est désignée comme modèle ; création libre dans le cas contraire.
- Contrôle complet du fichier exporté ; aucune réussite déclarée sans preuve vérifiable.
- Signature `MisterDesign 70 76 84 94` ajoutée par défaut ; omise seulement si l'utilisateur demande de la retirer ou si le brief prévoit une autre signature.
- Fichiers originaux jamais écrasés ; confirmation demandée avant toute action irréversible ou publication externe.

L'ordre de priorité décrit plus haut s'applique aussi aux règles permanentes (section 1).

### Limites à connaître

- Un dépôt GitHub conserve les règles mais ne force pas l'agent à les charger : il doit avoir accès au dépôt et être instruit de lire le prompt de démarrage.
- La mémoire entre sessions dépend de l'outil utilisé. Sans persistance, joindre le dossier du projet lors de la reprise d'une mission.
- Le journal d'expérience n'est alimenté que par les agents qui ont accès en écriture au dépôt ; sinon, l'utilisateur ajoute l'entrée remise par l'agent. Il ne doit contenir ni secret ni donnée personnelle, car le contenu d'un dépôt peut être public.

### Cohabitation avec les documents existants

Les documents du dépôt d'origine (Master Prompt, guide, prompt maître, brief complet, exemple) sont conservés tels quels. Ils ne sont pas fusionnés avec l'extension V2.
