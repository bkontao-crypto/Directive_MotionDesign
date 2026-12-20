# MISTERDESIGN — Ultimate Motion Intelligence Skill
## Plan directeur de construction et de validation

- Dépôt : bkontao-crypto/Directive_MotionDesign
- Branche de travail : feature/misterdesign-ultimate-skill-20261220
- Base : main, utilisée uniquement comme point de départ
- Niveau cible : ULTIMATE
- Autonomie : FULL — un agent unique responsable de bout en bout
- Évolution : VALIDATED — toute règle permanente est proposée, testée et soumise à validation humaine
- Statut : document de planification ; les phases d'implémentation et leurs tests restent à exécuter.

---

## 1. Vision et résultat attendu

Transformer le dépôt existant en un Skill Motion Design professionnel, portable, modulaire, vérifiable et évolutif. Un agent compatible doit pouvoir partir d'un thème, d'une idée, d'un brief ou de ressources fournies, puis prendre en charge la conception, la réalisation, le contrôle et la livraison d'une vidéo en appliquant l'identité et les préférences Mister Design.

L'agent doit :
1. charger les instructions réellement accessibles et signaler les limites de lecture ;
2. comprendre l'objectif, le public, le message et les contraintes ;
3. inventorier les ressources et protéger les originaux ;
4. élaborer une direction artistique distinctive ;
5. écrire le concept, le scénario et un storyboard intégral minuté ;
6. sélectionner les techniques et outils réellement disponibles ;
7. produire l'animation, le montage, le son et les exports ;
8. contrôler les fichiers exportés ;
9. livrer les fichiers demandés et un rapport honnête ;
10. documenter les expériences et proposer des améliorations sans modifier seul les règles officielles.

Le dépôt fournit des connaissances, procédures, critères et exemples. Il ne garantit pas à lui seul qu'un agent tiers chargera les fichiers, disposera des logiciels, générera une vidéo ou pourra exporter un rendu. Ces capacités doivent être vérifiées dans l'environnement d'exécution.

## 2. Décisions produit non négociables

### Identité et direction artistique
- Signature exacte : Mister Design, sans numéro ni coordonnée.
- Portrait réel validé et logo officiel Mister Design selon les protocoles existants, sauf dérogation explicite du propriétaire pour la production concernée.
- Préserver l'identité du portrait et l'intégrité du logo ; aucun substitut ne doit être présenté comme officiel.
- Ne jamais inventer le logo d'une marque tierce. Rechercher une source officielle et demander l'autorisation si aucun logo exploitable n'est disponible.
- Les ressources personnelles restent dans un espace privé. Aucun portrait, logo privé ou fichier personnel ne doit être ajouté au dépôt public sans autorisation explicite.
- Priorité à l'originalité, l'intention, la lisibilité, la composition, le rythme, la précision des mouvements et une signature visuelle mémorable.
- Accroche pertinente dès la première seconde ; aucun effet gratuit ou mouvement sans fonction narrative, émotionnelle ou informative.

### Production et livraison
- Un seul agent porte la responsabilité de bout en bout. Il peut utiliser plusieurs outils, mais ne crée pas une équipe d'agents secondaires et ne délègue pas la responsabilité.
- Format vidéo par défaut : TikTok vertical 9:16, 1080 × 1920, sauf demande explicite contraire pour la production concernée.
- Respecter les zones de sécurité mobile et vérifier les dimensions du fichier exporté réel.
- ElevenLabs peut être utilisé pour la voix lorsque demandé ; ne jamais prétendre disposer d'un compte, d'une clé ou d'un accès absent.
- Social Growth System : CTA final demandant de suivre/s'abonner à Mister Design sur Facebook et TikTok ET de partager la vidéo ; rappels environ toutes les 30 secondes pour les vidéos de plus de 30 secondes, sauf désactivation explicite pour cette vidéo.
- Le storyboard couvre toute la durée, avec timecodes, actions, textes, voix, musique, bruitages, transitions, ressources et critères de validation.
- La livraison n'est « vérifiée » que si les contrôles correspondants ont réellement été réalisés.

### Autonomie et limites d'autorité
FULL signifie que l'agent prend les décisions ordinaires de production et exécute toutes les étapes réalisables sans demander une validation à chaque étape. Cela ne l'autorise pas à inventer des faits ou des résultats, publier des ressources personnelles, engager des dépenses, écraser des originaux, effectuer des actions irréversibles, modifier les règles canoniques, fusionner une PR ou écrire sur main sans autorisation explicite.
En cas d'ambiguïté essentielle, poser la question minimale. Pour les choix artistiques non essentiels, décider de manière autonome et expliquer les arbitrages importants.

## 3. Diagnostic de départ — actifs déjà présents

Le dépôt possède déjà une base substantielle. Le chantier doit consolider, dédupliquer, relier et tester les ressources existantes, pas créer une architecture parallèle.

| Domaine | Actifs repérés sur main | Action prévue |
|---|---|---|
| Entrée agent | AGENTS.md, README, .agents/skills/motion-design-master/SKILL.md | Clarifier ordre de chargement et compatibilité |
| Prompt maître | MASTER_MOTION_DESIGNER_PROMPT.md et prompts de démarrage | Définir les sources canoniques et les renvois |
| Gouvernance | CORE_SYSTEM/ et AI_SYSTEM/ | Formaliser autonomie, limites et responsabilité |
| Identité | BRAND_ASSET_SYSTEM/, Les Logos/ et dossier portrait | Préserver les protocoles et protéger les ressources privées |
| Créativité | CREATIVE_ENGINE/ et STORYTELLING/ | Organiser les méthodes et critères de sélection |
| Animation | MOTION_ENGINE/ et Apprendre_MotionDesign.md | Structurer le cursus et les fiches techniques |
| Social | SOCIAL_GROWTH_SYSTEM/ | Vérifier cohérence des règles CTA |
| Ressources | RESOURCE_SYSTEM/ et REFERENCE_SYSTEM/ | Formaliser ingestion, provenance et droits |
| Références | MOTION_REFERENCE_INTELLIGENCE/ et MODEL_LIBRARY/ | Maintenir MRI et capitaliser les techniques |
| Qualité | QUALITY_SYSTEM/ et contrôles vidéo | Définir des portes de validation vérifiables |
| Expérience | EXPERIENCE_SYSTEM/ et AI_SYSTEM/MEMOIRE_EXPERIENCES.md | Séparer observations, leçons et règles validées |
| Évolution | EVOLUTION_SYSTEM/ | Renforcer propositions et approbation |

L'audit devra repérer : contradictions entre documents, répétitions qui divergent, liens cassés, chemins obsolètes, règles dont le statut n'est pas clair, exigences impossibles avec certains environnements et contrôles qui ne demandent aucune preuve observable.

## 4. Architecture cible

Conserver les dossiers existants qui remplissent déjà leur fonction. Les domaines cibles sont :

- .agents/skills/motion-design-master/ : point d'entrée SKILL.md, références progressives et modèles opérationnels.
- CORE_SYSTEM/ : gouvernance, responsabilité et limites d'autorité.
- BRAND_ASSET_SYSTEM/ : identité Mister Design, provenance et protection des ressources.
- CREATIVE_ENGINE/ : exploration, originalité et direction artistique.
- MOTION_ACADEMY/ : cursus et fiches techniques spécialisées.
- MOTION_ENGINE/ : timing, easing, trajectoires, caméra et dynamique.
- STORYTELLING/ : narration, rythme et rétention.
- SOUND_DESIGN/ : voix, musique, bruitages et mixage.
- PRODUCTION_SYSTEM/ : pipeline, brief et storyboard.
- RESOURCE_SYSTEM/ : ingestion, provenance et droits.
- MOTION_REFERENCE_INTELLIGENCE/ : analyse des références.
- MODEL_LIBRARY/ : rapports et techniques réutilisables.
- SOCIAL_GROWTH_SYSTEM/ : CTA et règles de diffusion.
- QUALITY_SYSTEM/ : portes de contrôle et preuves.
- EXPERIENCE_SYSTEM/ : retours d'expérience factuels.
- EVOLUTION_SYSTEM/ : propositions, validation et changelog.
- VALIDATION/ : scénarios, fixtures textuelles et rapports de test.

Règle anti-duplication : si un document existant remplit déjà le besoin, l'améliorer et le référencer au lieu de le copier. Le Skill principal reste bref et charge progressivement les références pertinentes.

## 5. Phases de construction

### Phase 0 — Audit de référence et protection
- Enregistrer le SHA de départ de main.
- Inventorier tous les fichiers et répertoires, y compris les binaires.
- Lire les points d'entrée et protocoles centraux.
- Examiner les branches et PR récentes.
- Construire une matrice : règle, source canonique, fichiers qui la reprennent, statut obligatoire/conditionnel/recommandé.
- Repérer les ressources personnelles et vérifier qu'elles ne sont pas exposées.
- Produire un rapport d'audit sans modifier les sources de référence.
**Porte de sortie :** les sources canoniques et les règles à préserver sont identifiées.

### Phase 1 — Contrat du Skill et compatibilité inter-agents
- Définir métadonnées, mission, déclencheurs, obligations et limites du Skill.
- Garder SKILL.md comme point d'entrée opérationnel concis.
- Organiser le chargement progressif : démarrage obligatoire, références systématiques et références conditionnelles.
- Documenter les adaptations pour AGENTS.md, Agent Skills, instructions de projet et chargement manuel.
- Prévoir une procédure de repli si GitHub ou certains fichiers sont inaccessibles.
- Exiger une confirmation honnête des fichiers réellement lus.
- Définir le contrat de livraison et la réponse de démarrage.
**Livrables :** Skill révisé, guide de compatibilité et tests de chargement.
**Porte de sortie :** un agent test comprend son rôle, ses obligations et les références sans contradiction.

### Phase 2 — Identité Mister Design et préférences
- Consolider signature, logo, portrait, intégrité et confidentialité.
- Documenter typographie, palette, composition, rythme et préférences confirmées.
- Distinguer préférence permanente, préférence contextuelle et choix propre à une vidéo.
- Définir la provenance des ressources officielles et les règles des logos tiers.
- Décrire des intégrations cinématiques variées sans imposer un placement identique.
- Documenter les ressources privées attendues et la procédure si elles sont absentes.
**Livrables :** profil de marque, matrice des préférences et manifeste des ressources.
**Porte de sortie :** aucune préférence supposée n'est présentée comme confirmée ; aucune ressource privée n'est exposée.

### Phase 3 — Motion Design Academy et bibliothèque technique
Structurer les domaines suivants :
1. fondamentaux : timing, spacing, anticipation, follow-through, arcs, squash & stretch, staging ;
2. 2D : shape animation, rigging, masques, tracés, morphing et animation d'interface ;
3. 3D : modélisation, matériaux, lumière, caméra, profondeur, rendu et compositing ;
4. typographie cinétique : hiérarchie, lisibilité, rythme et animation typographique ;
5. mouvement avancé : easing, courbes, inertie, overshoot, secondaire, simulations et particules ;
6. compositing : tracking, rotoscopie, keying, matte et intégration ;
7. transitions et montage : raccords, match cuts, transitions motivées et continuité ;
8. direction photo : cadrage, perspective, lumière, texture, couleur et atmosphère ;
9. storytelling : accroche, tension, progression, révélation et conclusion ;
10. son : voix, sound design, musique, mixage, synchronisation et silence ;
11. export : codecs, dimensions, fréquence, compression, sous-titres et zones de sécurité.

Chaque fiche technique contient : définition, cas d'usage, résultat visuel, procédure, paramètres importants, erreurs fréquentes, corrections, contraintes mobile, outils compatibles, niveau de difficulté, exercice reproductible et preuve de test ou mention « non testé ».
**Livrables :** cursus, index et fiches actionnables.
**Porte de sortie :** les fiches permettent l'exécution et ne sont pas de simples définitions encyclopédiques.

### Phase 4 — Moteur créatif et production autonome
- Définir un intake minimal et un brief adaptatif.
- Inventorier et qualifier médias, textes, voix et documents.
- Explorer plusieurs concepts distincts lorsque le brief le permet.
- Sélectionner une direction et expliquer les arbitrages importants.
- Produire un storyboard continu couvrant toute la durée.
- Planifier portrait, logo, CTA et sous-titres dès le storyboard.
- Choisir logiciels et techniques selon les besoins et les capacités réelles.
- Prévoir des solutions de repli si un outil est indisponible.
- Intégrer l'export et le contrôle du fichier réel au workflow.
**Livrables :** pipeline, modèles de brief/storyboard et règles de sélection des outils.
**Porte de sortie :** un scénario de test couvre toutes les étapes du brief à la livraison.

### Phase 5 — Quality Gates et validation objective
Contrôler : fidélité au brief, exactitude des textes, accroche, narration, durée, composition, lisibilité, contraste, zones de sécurité, fluidité, trajectoires, easing, continuité, portrait, logo, CTA, audio, ratio, résolution, fréquence, codec, lecture et accessibilité des livrables.
Chaque contrôle précise méthode, preuve attendue, statut PASS/FAIL/BLOCKED/NOT_TESTED et action corrective.
**Porte de sortie :** aucun score moyen ne masque un échec bloquant ; un contrôle non réalisé est NOT_TESTED.

### Phase 6 — Mémoire d'expérience et évolution validée
- Consigner une observation factuelle après chaque production.
- Distinguer découverte, difficulté, cause supposée, solution tentée et résultat observé.
- Ajouter preuve ou niveau de confiance.
- Proposer séparément toute amélioration des règles.
- Rechercher doublons et contradictions.
- Préparer une branche dédiée et une PR pour les évolutions.
- Soumettre les propositions au propriétaire.
- Intégrer aux règles canoniques uniquement les propositions acceptées.
Une expérience non vérifiée reste une hypothèse. Une observation isolée ne devient pas automatiquement une règle.
**Livrables :** modèles de retour d'expérience et de proposition, registre et changelog.
**Porte de sortie :** aucune évolution permanente sans validation explicite du propriétaire.

### Phase 7 — Tests de robustesse et proposition de publication
Scénarios minimum :
- thème seul, sans brief détaillé ;
- brief avec logo, portrait et voix off ;
- vidéo de référence ;
- demande explicite d'un format différent du défaut ;
- portrait ou logo obligatoire manquant ;
- outil de rendu indisponible ;
- vidéo de plus de 30 secondes avec CTA intermédiaires ;
- ambiguïté nécessitant une clarification ;
- technique nouvelle non testée ;
- agent sans accès au dépôt ;
- tentative de modification d'une règle sans validation.

**Porte de sortie :** les tests bloquants passent ou les échecs restants sont documentés et interdisent toute déclaration de conformité complète.

## 6. Contrôles automatisables

Prévoir des scripts ou contrôles reproductibles pour :
- vérifier les liens Markdown locaux ;
- vérifier les points d'entrée et fichiers obligatoires ;
- repérer les formulations contradictoires sur format, CTA, identité et signature ;
- détecter les ressources personnelles qui ne doivent pas être publiées ;
- vérifier les modèles de rapport et statuts de contrôle ;
- produire un rapport compréhensible.

Les contrôles automatisés ne remplacent pas le visionnage, l'écoute, la vérification de rendu ni le jugement artistique.

## 7. Gouvernance Git — protection absolue de main

1. Travailler uniquement sur feature/misterdesign-ultimate-skill-20261220.
2. Ne jamais committer, pousser ou modifier directement main.
3. Ne pas réutiliser une ancienne branche de fonctionnalité déjà fusionnée.
4. Préserver les contenus validés et préférer les changements ciblés.
5. Ne pas supprimer ou déplacer de dossiers sans justification et vérification des références.
6. Créer des commits logiques et documentés.
7. Exécuter les contrôles avant d'ouvrir une PR.
8. Ouvrir une PR vers main uniquement après audit, tests et rapport complet.
9. Ne jamais fusionner automatiquement : la décision appartient au propriétaire.
10. Si main évolue, comparer les changements et intégrer uniquement les mises à jour nécessaires sans écrasement.

Aucune modification de main n'est autorisée par ce plan.

## 8. Définition de terminé

- [ ] Audit initial documenté.
- [ ] Points d'entrée et ordre de chargement cohérents.
- [ ] Skill portable et progressif.
- [ ] Identité et préférences Mister Design explicites.
- [ ] Domaines techniques structurés en fiches actionnables.
- [ ] Workflow du brief à l'export réel documenté.
- [ ] Outils sélectionnés selon leur disponibilité réelle.
- [ ] Règles CTA, format et branding cohérentes.
- [ ] Contrôles qualité associés à des preuves et statuts.
- [ ] Évolution soumise à validation humaine.
- [ ] Liens, références et tests documentaires vérifiés.
- [ ] Limites et tests non réalisés rapportés.
- [ ] Aucune ressource personnelle publiée sans autorisation.
- [ ] Branche de travail distincte de main.
- [ ] PR de revue proposée sans fusion automatique.

## 9. Rapport final obligatoire

Le rapport de fin indique : branche et commit de départ ; fichiers créés, modifiés et préservés ; architecture finale ; protocoles consolidés ; tests et résultats ; contrôles non exécutés ; limites techniques ; ressources privées absentes ou protégées ; risques résiduels ; lien PR éventuel ; confirmation que main n'a pas été modifiée ; prochaines améliorations recommandées.

## 10. Ordre d'exécution recommandé

1. Audit et matrice de cohérence.
2. Consolidation des points d'entrée et du Skill.
3. Identité, préférences et sécurité des ressources.
4. Académie technique et références.
5. Workflow de production et moteur créatif.
6. Quality Gates et modèles de preuves.
7. Expérience et évolution validée.
8. Tests, corrections et PR.

Ne pas tout réécrire en une seule opération. Chaque phase se termine par un rapport, un contrôle des liens et une vérification de non-régression des règles déjà validées.
