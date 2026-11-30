# Guide de contribution — Gestion-notes

## Workflow GitFlow
- main : code en production, stable et taggue.
- develop : branche principale d'integration.
- feature/<numero>-<sujet> : nouvelles fonctionnalites depuis develop.
- fix/<numero>-<sujet> : corrections de bugs depuis develop.
- hotfix/<version> : urgences depuis main.

## Regles de contribution
- Aucun commit direct sur main ni sur develop.
- Commits atomiques respectant Conventional Commits :
  - feat(...): nouvelle fonctionnalite
  - fix(...): correction de bug
  - docs(...): documentation
  - chore(...): maintenance et organisation
- Rebase interactif propre avant la revue (git rebase -i develop).
- PR obligatoire vers develop avec approbation d'un equipier.

## Hooks Git partages
Activez les hooks partages avec :
git config core.hooksPath .githooks
