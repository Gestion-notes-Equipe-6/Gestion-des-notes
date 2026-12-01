# Journal des Incidents

Ce journal documente de façon chronologique, factuelle et rigoureuse tous les incidents techniques, régressions détectées et anomalies rencontrées au cours du projet, ainsi que les démarches de diagnostic et les correctifs appliqués.

---

## 📋 Modèle de consignation d'incident

Pour chaque nouvel incident constaté, compléter le format standard suivant :

| Champ | Description |
|---|---|
| **Date & Heure** | Date et heure de détection de l'incident |
| **Problème constaté** | Symptôme visible, message d'erreur ou divergence de résultat |
| **Impact** | Gravité (Bloquant, Majeur, Mineur) et fonctionnalités touchées |
| **Diagnostic** | Analyse technique de la cause racine et méthode d'investigation (`git bisect`, traces d'erreur...) |
| **Commandes Git utilisées** | Commandes exécutées pour localiser, isoler et corriger le défaut |
| **Correctif apporté** | Description de la modification de code apportée et tests de non-régression ajoutés |
| **Version publiée** | Tag de version intégrant le correctif (ex: `v1.0.1`) |

---

## 🔍 Incident #1 : Régression du tri alphabétique sur les ex aequo (Résolu)

- **Date & Heure :** 30 Novembre 2026 - 19:30
- **Problème constaté :** Dans la liste des étudiants à égalité de moyenne (13.00), Bella apparaissait avant Abena alors que le cahier des charges impose un ordre alphabétique en cas d'égalité.
- **Impact :** Majeur — altération de l'équité du classement de la promotion.
- **Diagnostic :** Utilisation de `git bisect run`. Le commit fautif identifié est `a311c00e6518a25810746a82a1b29fb731c3db3f` (*refactor: tri plus lisible du classement*). L'usage de `reverse=True` sur le tuple `(moyenne, nom)` inversait simultanément la moyenne et les noms des étudiants.
- **Commandes Git utilisées :**
  ```bash
  git bisect start
  git bisect bad develop
  git bisect good a78fd44
  git bisect run python -c "import sys; from gestion_notes.classement import classer; res = classer({'Abena': [13], 'Bella': [13]}); sys.exit(0 if (res[0][1]=='Abena' and res[1][1]=='Bella') else 1)"
  git bisect reset
  ```
- **Correctif apporté :** Dans `gestion_notes/classement.py`, adaptation de la clé de tri par `lignes.sort(key=lambda ligne: (-ligne[1], ligne[0]))`. Ajout du test unitaire de non-régression `test_ex_aequo_ordre_alphabetique` dans `tests/test_classement.py`.
- **Version publiée :** Intégré sur `develop` via la branche `fix/2-ex-aequo` (PR #2).

---

## 🛠️ Incident #2 : Incident évalué / Hotfix (Emplacement réservé v1.0.1)

| Champ | Données de l'incident |
|---|---|
| **Date & Heure** | *À renseigner lors de l'injection de l'incident de l'enseignant* |
| **Problème constaté** | *(Description du bug rencontré)* |
| **Impact** | *(Impact sur le système)* |
| **Diagnostic** | *(Analyse de la cause)* |
| **Commandes Git utilisées** | `git checkout -b hotfix/... main`, `git commit ...`, `git push ...` |
| **Correctif apporté** | *(Détail de la correction et des tests)* |
| **Version publiée** | Tag `v1.0.1` |
