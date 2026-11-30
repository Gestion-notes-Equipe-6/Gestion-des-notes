# Guide de contribution

Ce document décrit comment l'équipe travaille sur **gestion-notes**. Il s'applique à tous les membres, sans exception.

## 1. Mise en route (une fois par machine)

```bash
git clone git@github.com:<organisation>/gestion-notes.git
cd gestion-notes

# Identité : votre propre compte GitHub, jamais celle d'un autre
git config user.name  "Prénom Nom"
git config user.email "adresse-associée-à-votre-compte-github"

# Hooks partagés (obligatoire)
git config core.hooksPath .githooks
chmod +x .githooks/commit-msg .githooks/pre-commit   # Linux / macOS / Git Bash

# Environnement Python
python -m venv .venv
source .venv/bin/activate        # Windows (Git Bash) : source .venv/Scripts/activate
pip install -e ".[dev]"
```

Les hooks refusent un message qui ne suit pas Conventional Commits, un fichier `.env`, une clé privée et tout fichier de plus de 5 Mo. Ils peuvent être contournés avec `--no-verify` : la CI refait la vérification des messages, donc **ne contournez pas**.

## 2. Organisation des branches (GitFlow)

| Branche | Rôle | Créée depuis | Fusionnée dans |
|---|---|---|---|
| `main` | versions publiées, chaque version porte un tag `vX.Y.Z` | | |
| `develop` | intégration des fonctionnalités | `main` | |
| `feature/<n°>-<sujet>` | une issue = une branche | `develop` | `develop` |
| `fix/<n°>-<sujet>` | correction de bug non urgent | `develop` | `develop` |
| `release/X.Y.Z` | préparation d'une version | `develop` | `main`, puis report dans `develop` |
| `hotfix/X.Y.Z` | bug en production | `main` | `main`, puis report dans `develop` |

**Interdit** : commit direct sur `main` ou `develop`, `git push --force` sur une branche partagée, secret dans le dépôt.

## 3. Messages de commit : Conventional Commits

Format : `type(portée): description` — impératif, minuscules, sans point final, 72 caractères maximum.

| Type | Usage |
|---|---|
| `feat` | nouvelle fonctionnalité |
| `fix` | correction de bug |
| `docs` | documentation uniquement |
| `test` | ajout ou modification de tests |
| `refactor` | réécriture sans changement de comportement |
| `style` | mise en forme (ruff, espaces) |
| `ci` / `chore` | automatisation, entretien |

Exemples : `feat(notes): moyenne pondérée`, `fix(classement): ordre alphabétique des ex aequo`.

Un commit = **une** modification logique (commit atomique).

## 4. Cycle d'une tâche

```bash
git switch develop && git pull
git switch -c feature/3-moyenne-ponderee      # n° de l'issue + sujet
# ... travail, commits atomiques ...
git fetch origin
git rebase -i origin/develop                   # nettoyer : pas de « wip », pas de « correction typo »
git push -u origin feature/3-moyenne-ponderee
gh pr create --base develop --fill             # puis compléter la description
```

Après un `rebase -i` sur une branche **déjà poussée et personnelle**, utilisez `git push --force-with-lease` (jamais `--force`, jamais sur `main`/`develop`).

## 4 bis. Règles pour les pull requests

1. La PR vise `develop` (ou `main` pour une release / un hotfix) et contient `Closes #<numéro>`.
2. Elle est **relue par un autre membre** : lecture du diff, commentaires utiles, puis approbation ou demande de changements.
3. La CI (`ci`) doit être verte.
4. Fusion par l'auteur après approbation. La branche est supprimée après fusion.
5. Si une IA a aidé à écrire du code, c'est indiqué dans la description de la PR (section « Usage d'une IA »).
6. Un bug de régression cite l'empreinte du commit fautif, trouvée avec `git bisect run`.

## 5. Revue de code

- Relire le diff ligne par ligne, lancer le code si le doute existe.
- Commenter pour de vrai : une question, un risque, une suggestion — pas seulement « LGTM ».
- Ne pas approuver sa propre PR (le ruleset l'interdit de toute façon).

## 6. Publier une version

```bash
git switch -c release/1.0.0 develop
# passer la version à 1.0.0 dans pyproject.toml et gestion_notes/__init__.py, commit, push
# PR vers main -> relue -> fusionnée
git switch main && git pull
git tag -a v1.0.0 -m "Version 1.0.0"
git push origin v1.0.0
# la release GitHub et le site se mettent à jour automatiquement ; puis reporter release/1.0.0 dans develop (PR)
```

Un bug en production se corrige dans `hotfix/<version>` créée depuis `main`, puis se reporte dans `develop`.
