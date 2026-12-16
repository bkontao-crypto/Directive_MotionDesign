# Directive_MotionDesign

Référentiel réutilisable pour guider des agents IA dans la conception, la reproduction, le montage, l'amélioration et la livraison de vidéos Motion Design.

## Démarrage obligatoire des agents

Tout agent IA affecté à une mission Motion Design doit commencer par lire le fichier [AGENTS.md](AGENTS.md) à la racine, puis suivre [PROMPT_DEMARRAGE_UNIQUE.md](PROMPT_DEMARRAGE_UNIQUE.md). Pour transmettre la consigne à un agent, utilisez [PROMPT_AFFECTATION_AGENT.md](PROMPT_AFFECTATION_AGENT.md).

**Important :** un dépôt GitHub ne force pas techniquement un agent à lire ses fichiers. L'utilisateur ou l'environnement de l'agent doit lui donner accès au dépôt et lui demander explicitement de respecter \`AGENTS.md\`. L'agent doit déclarer les documents réellement lus et signaler tout accès impossible.

## Contenu principal

- [\`AGENTS.md\`](AGENTS.md) — point d'entrée des agents et règles de démarrage.
- [\`PROMPT_AFFECTATION_AGENT.md\`](PROMPT_AFFECTATION_AGENT.md) — message court à copier dans tout agent.
- [\`PROMPT_DEMARRAGE_UNIQUE.md\`](PROMPT_DEMARRAGE_UNIQUE.md) — procédure de chargement et de lancement.
- [\`AI_SYSTEM/REGLES_PERMANENTES.md\`](AI_SYSTEM/REGLES_PERMANENTES.md) — règles applicables aux productions.
- [\`AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md\`](AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md) — déroulement standard d'une mission.
- [\`AI_SYSTEM/MEMOIRE_EXPERIENCES.md\`](AI_SYSTEM/MEMOIRE_EXPERIENCES.md) — mémoire d'expérience partagée.
- [\`GUIDE_OPTIMISATION_TOKENS_MOTION_DESIGN.md\`](GUIDE_OPTIMISATION_TOKENS_MOTION_DESIGN.md) — méthode, qualité et optimisation des tokens.
- [\`PROMPT_MAITRE_UNIVERSEL.md\`](PROMPT_MAITRE_UNIVERSEL.md) — instruction de production.
- [\`templates/BRIEF_PROJET.md\`](templates/BRIEF_PROJET.md) — modèle de brief complet.
- [\`examples/EXEMPLE_PRODUCTION.md\`](examples/EXEMPLE_PRODUCTION.md) — exemple de déroulement et de contrôle.

Les autres documents et ressources du dépôt sont conservés. Aucun document existant n'est supprimé par ce mécanisme.

## Principes directeurs

1. Respecter les instructions explicites et validations de l'utilisateur.
2. Respecter le brief, les ressources et les références fournies.
3. Adapter le format et le rythme à la destination.
4. Contrôler le fichier exporté et déclarer honnêtement les limites de vérification.
5. Préserver les fichiers originaux et protéger les données.

Les directives du dépôt ne remplacent jamais les instructions système, les règles de sécurité ou les instructions explicites de l'utilisateur.

## Utilisation

1. Donner à l'agent accès au dépôt.
2. Lui transmettre le [prompt d'affectation](PROMPT_AFFECTATION_AGENT.md).
3. Vérifier qu'il confirme les fichiers réellement consultés.
4. Envoyer le projet, les médias et les éventuelles références.
5. Valider le résultat avant toute publication.

## Signature de production

La signature par défaut existante est **MisterDesign 70 76 84 94**. Elle est conservée sans modification par cette intégration ; toute adaptation doit suivre les règles permanentes et les instructions de l'utilisateur.

## Limites techniques

Le dépôt centralise des directives, mais ne peut pas garantir leur chargement automatique dans un agent tiers. Cette garantie dépend de l'accès au dépôt et du prompt ou des règles de l'environnement de l'agent. La mémoire entre sessions dépend également de l'outil utilisé.