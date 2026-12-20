# ARCHITECTURE DES INSTRUCTIONS — SOURCE DE VÉRITÉ

## Objectif

Ce document définit le rôle de chaque point d'entrée et la manière de résoudre les doublons. Il évite qu'un agent traite plusieurs résumés comme des règles indépendantes ou choisisse arbitrairement la version qui lui convient.

## Hiérarchie de priorité

En cas de conflit, appliquer cet ordre :

1. Instructions système et règles de sécurité de l'environnement de l'agent.
2. Instruction explicite la plus récente du propriétaire pour la mission ou la production concernée, dans la limite du niveau 1.
3. AGENTS.md : gouvernance et procédure obligatoire de navigation dans le dépôt.
4. AI_SYSTEM/REGLES_PERMANENTES.md : règles permanentes de production et décisions validées.
5. Protocole spécialisé du domaine concerné (identité, CTA, ressources, mouvement, narration, export, MRI, etc.).
6. CORE_SYSTEM/MASTER_MOTION_DESIGNER_PROTOCOL.md : déroulement de bout en bout et responsabilité opérationnelle.
7. .agents/skills/motion-design-master/SKILL.md : interface compacte et exécutable du Skill, qui renvoie vers les sources canoniques.
8. MASTER_MOTION_DESIGNER_PROMPT.md : prompt de lancement destiné à l'agent ; il oriente vers les sources, sans créer une hiérarchie parallèle.
9. PROMPT_DEMARRAGE_UNIQUE.md : aide-mémoire de démarrage ; il ne redéfinit pas les règles.
10. README.md : documentation de navigation uniquement.

Une règle de niveau inférieur ne peut ni annuler ni affaiblir une règle de niveau supérieur. Une instruction utilisateur ponctuelle ne modifie pas durablement le référentiel.

## Matrice des responsabilités documentaires

| Fichier | Rôle canonique | Doit contenir | Ne doit pas devenir |
|---|---|---|---|
| AGENTS.md | Porte d'entrée et gouvernance | Ordre de lecture, règles de sécurité du dépôt, périmètres conditionnels, interdits Git | Une copie intégrale de tous les protocoles |
| AI_SYSTEM/REGLES_PERMANENTES.md | Politique permanente de production | Responsabilité unique, format par défaut, identité, CTA, qualité, expérience, évolution | Un manuel détaillé de chaque logiciel |
| CORE_SYSTEM/MASTER_MOTION_DESIGNER_PROTOCOL.md | Cycle opérationnel | Étapes de conception à livraison, honnêteté d'exécution, contrôle et rapport | Une seconde copie des règles spécialisées |
| .agents/skills/motion-design-master/SKILL.md | Interface du Skill pour agents compatibles | Métadonnées, déclencheurs, workflow résumé, gates et renvois canoniques | Un dépôt parallèle de règles contradictoires |
| MASTER_MOTION_DESIGNER_PROMPT.md | Prompt général à transmettre | Rôle, démarrage, comportement, renvois vers les protocoles | Une encyclopédie répétant chaque règle en détail |
| PROMPT_DEMARRAGE_UNIQUE.md | Démarrage court | Checklist de chargement, vérification d'accès, confirmation | Une deuxième version complète du prompt maître |
| README.md | Documentation humaine | Présentation, démarrage, liens, limites techniques | Une source normative indépendante |
| Protocoles spécialisés | Source de vérité de leur domaine | Exigences détaillées, procédures, critères et preuves attendues | Des règles globales hors de leur périmètre |

## Règles de maintenance

- Toute règle détaillée doit avoir une source canonique unique, identifiée par domaine.
- Les autres fichiers peuvent en donner un résumé, mais doivent renvoyer à cette source et ne pas inventer d'exception.
- Une modification de règle permanente doit mettre à jour sa source canonique, le registre d'évolution et, si nécessaire, les résumés dérivés.
- En cas de contradiction détectée, ne pas choisir silencieusement : appliquer la hiérarchie ci-dessus, signaler le conflit et proposer une correction.
- Les protocoles spécialisés complètent les règles permanentes ; ils ne peuvent pas les contredire.
- Le README et les prompts de démarrage ne constituent pas des autorisations d'action.
- Les agents externes doivent confirmer les fichiers réellement accessibles. Le dépôt ne garantit pas leur chargement automatique.

## Périmètre de cette consolidation

Cette architecture clarifie les responsabilités documentaires. Elle ne supprime aucun protocole spécialisé, ne déplace aucun média et ne modifie pas les décisions de production déjà validées.