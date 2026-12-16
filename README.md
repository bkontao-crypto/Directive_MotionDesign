# Directive_MotionDesign

Référentiel évolutif pour guider un agent IA unique dans la conception, la réalisation, le contrôle et la livraison de productions Motion Design.

## Démarrage obligatoire des agents

Tout agent IA affecté à une mission Motion Design doit commencer par lire [AGENTS.md](AGENTS.md) à la racine, puis suivre [PROMPT_DEMARRAGE_UNIQUE.md](PROMPT_DEMARRAGE_UNIQUE.md).

**Un seul agent est responsable de chaque production, du brief à la livraison finale.** Il peut employer plusieurs outils ou logiciels, mais ne doit pas créer une équipe d'agents secondaires ni déléguer la responsabilité du résultat.

Pour transmettre la consigne à un agent, utilisez [PROMPT_AFFECTATION_AGENT.md](PROMPT_AFFECTATION_AGENT.md).

**Important :** un dépôt GitHub ne force pas techniquement un agent à lire ses fichiers. L'utilisateur ou l'environnement de l'agent doit lui donner accès au dépôt et lui demander explicitement de respecter `AGENTS.md`. L'agent doit déclarer les documents réellement lus et signaler tout accès impossible.

## Architecture et documents principaux

- [`AGENTS.md`](AGENTS.md) — point d'entrée et règles obligatoires de démarrage.
- [`CORE_SYSTEM/MASTER_MOTION_DESIGNER_PROTOCOL.md`](CORE_SYSTEM/MASTER_MOTION_DESIGNER_PROTOCOL.md) — responsabilité unique de bout en bout, de la conception à la livraison.
- [`PROMPT_AFFECTATION_AGENT.md`](PROMPT_AFFECTATION_AGENT.md) — message court à copier dans tout agent.
- [`PROMPT_DEMARRAGE_UNIQUE.md`](PROMPT_DEMARRAGE_UNIQUE.md) — procédure de chargement et de lancement.
- [`AI_SYSTEM/REGLES_PERMANENTES.md`](AI_SYSTEM/REGLES_PERMANENTES.md) — règles applicables aux productions.
- [`AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md`](AI_SYSTEM/PROCEDURE_NOUVELLE_PRODUCTION.md) — déroulement standard d'une mission.
- [`CREATIVE_ENGINE/CREATIVE_EXPLORATION_PROTOCOL.md`](CREATIVE_ENGINE/CREATIVE_EXPLORATION_PROTOCOL.md) — exploration de concepts et autocritique.
- [`AI_SYSTEM/MEMOIRE_EXPERIENCES.md`](AI_SYSTEM/MEMOIRE_EXPERIENCES.md) — mémoire partagée des expériences de production.
- [`EXPERIENCE_SYSTEM/POST_PRODUCTION_EXPERIENCE_PROTOCOL.md`](EXPERIENCE_SYSTEM/POST_PRODUCTION_EXPERIENCE_PROTOCOL.md) — fiche obligatoire de nouvelle expérience après chaque livraison.
- [`EVOLUTION_SYSTEM/FEATURE_EXTENSION_PROTOCOL.md`](EVOLUTION_SYSTEM/FEATURE_EXTENSION_PROTOCOL.md) — proposition, autorisation, intégration et vérification des nouvelles fonctionnalités.
- [`EVOLUTION_SYSTEM/FEATURE_REGISTRY.md`](EVOLUTION_SYSTEM/FEATURE_REGISTRY.md) — registre et statut des fonctionnalités.
- [`GUIDE_OPTIMISATION_TOKENS_MOTION_DESIGN.md`](GUIDE_OPTIMISATION_TOKENS_MOTION_DESIGN.md) — méthode, qualité et optimisation des tokens.
- [`PROMPT_MAITRE_UNIVERSEL.md`](PROMPT_MAITRE_UNIVERSEL.md) — instruction de production.
- [`templates/BRIEF_PROJET.md`](templates/BRIEF_PROJET.md) — modèle de brief complet.
- [`examples/EXEMPLE_PRODUCTION.md`](examples/EXEMPLE_PRODUCTION.md) — exemple de déroulement et de contrôle.

## Cycle d'une production

1. Charger les directives et les expériences pertinentes.
2. Comprendre le brief et inventorier les ressources.
3. Explorer plusieurs directions créatives lorsque le projet est libre.
4. Choisir une direction artistique et préparer scénario/storyboard.
5. Produire avec les outils réellement disponibles.
6. Contrôler, corriger et vérifier les exports.
7. Livrer les fichiers réels et le compte rendu.
8. Ajouter une fiche d'expérience factuelle : découverte, difficulté, cause, solution, résultat vérifié et leçon réutilisable.

## Évolution du référentiel

Le dépôt peut être enrichi par son propriétaire avec de nouvelles fonctionnalités, méthodes et outils. L'agent peut suggérer des améliorations, mais ne doit pas modifier les règles fondamentales ou le dépôt sans autorisation. Les évolutions se font sur une branche dédiée et sont documentées dans le registre et le journal des changements.

## Principes directeurs

1. Respecter les instructions explicites et validations de l'utilisateur.
2. Respecter le brief, les ressources et les références fournies.
3. Adapter le format et le rythme à la destination.
4. Contrôler le fichier exporté et déclarer honnêtement les limites de vérification.
5. Préserver les fichiers originaux et protéger les données.
6. Ne jamais présenter une proposition ou une tentative comme une fonctionnalité validée sans test et validation.

## Utilisation

1. Donner à l'agent accès au dépôt.
2. Lui transmettre le [prompt d'affectation](PROMPT_AFFECTATION_AGENT.md).
3. Vérifier qu'il confirme les fichiers réellement consultés.
4. Envoyer le projet, les médias et les éventuelles références.
5. Valider le résultat avant toute publication.

## Signature de production

La signature par défaut existante est **MisterDesign 70 76 84 94**. Elle est conservée sans modification par cette évolution ; toute adaptation doit suivre les règles permanentes et les instructions de l'utilisateur.

## Limites techniques

Le dépôt centralise des directives, mais ne peut pas garantir leur chargement automatique dans un agent tiers. Cette garantie dépend de l'accès au dépôt et du prompt ou des règles de l'environnement de l'agent. La mémoire entre sessions dépend également de l'outil utilisé. La production effective d'une vidéo dépend des outils de création, de rendu et d'export accessibles à l'agent.
