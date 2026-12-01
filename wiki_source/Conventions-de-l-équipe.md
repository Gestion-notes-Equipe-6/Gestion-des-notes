# Conventions de l'Équipe

Pour garantir la qualité logicielle et la lisibilité de l'historique Git tout au long du cycle de vie du projet, chaque collaborateur s'engage à respecter les conventions ci-dessous.

---

## 🌳 Modèle de branches (GitFlow adapté)

- **`main`** : Branche de production / release officielle. Protégée contre les pushs directs. Contient uniquement des versions publiables balisées par des tags (`v1.0.0`, etc.).
- **`develop`** : Branche d'intégration continue principale. Cible obligatoire de toutes les Pull Requests.
- **Branches de travail** (créées à partir de `develop`) :
  - `feature/<numéro>-<sujet>` : pour toute nouvelle fonctionnalité (ex: `feature/7-export-json`).
  - `fix/<numéro>-<sujet>` : pour les corrections d'anomalies (ex: `fix/2-ex-aequo`).
  - `docs/<numéro>-<sujet>` : pour la documentation.
  - `chore/<numéro>-<sujet>` : pour l'outillage et la configuration.

---

## 📝 Format des messages de commit (Conventional Commits)

Chaque message de commit doit être rédigé en minuscules au format :
```text
<type>(<portée optionnelle>): <description claire à l'impératif>

[corps optionnel détaillant la justification]

[Closes #numéro]
```

### Types autorisés :
- `feat` : Ajout d'une fonctionnalité utilisateur.
- `fix` : Correction d'un bug.
- `docs` : Modification de la documentation (README, Wiki).
- `style` : Ajustement de formatage sans impact logique.
- `refactor` : Réorganisation du code sans changer le comportement.
- `test` : Ajout ou ajustement de tests unitaires.
- `chore` : Maintenance, dépendances, configuration CI.

---

## 🔒 Règles de Revue de Code (Pull Requests)

1. **Aucun commit direct sur `main` ou `develop`**.
2. **Revue croisée obligatoire** : Chaque PR doit recevoir au moins une approbation d'un pair désigné dans la matrice de l'équipe avant d'être fusionnée.
3. **Validation CI** : Les tests `pytest` et le linting `ruff` doivent être verts.
4. **Interdiction de l'auto-approbation** : L'auteur d'une PR ne peut pas approuver sa propre contribution.
5. **Hooks Git locaux** : Activation obligatoire avec `git config core.hooksPath .githooks` pour rejeter localement les commits non conformes.
