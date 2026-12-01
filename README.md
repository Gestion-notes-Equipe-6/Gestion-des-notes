# gestion-notes

Outil CLI Python pour le calcul des moyennes, l'attribution des mentions, le classement et l'analyse statistique d'une promotion à partir d'un fichier CSV.

Projet réalisé dans le cadre du TP final du cours **« Versionning avec Git et GitHub »** (Bachelor 3, KEYCE).

🌐 **Site web du projet (GitHub Pages)** : [https://Gestion-notes-Equipe-6.github.io/Gestion-des-notes/](https://Gestion-notes-Equipe-6.github.io/Gestion-des-notes/)

---

## 📌 Prérequis

- **Python** $\ge$ 3.10 installé sur votre machine.
- **Git** installé et configuré.

---

## 🚀 Installation

Clonez le dépôt officiel :

```bash
git clone https://github.com/Gestion-notes-Equipe-6/Gestion-des-notes.git
cd Gestion-des-notes
```

### 1. Sous Windows

Avec **PowerShell** ou **CMD** :
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

Avec **Git Bash** :
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
```

### 2. Sous Linux et macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

---

## 💻 Utilisation

### Affichage simple du classement
```bash
python -m gestion_notes donnees/exemple.csv
```

**Exemple de sortie :**
```text
  1  Carine        17.00  Très bien   Admis
  2  Emmanuel      15.00  Bien        Admis
  3  Abena         13.00  Assez bien  Admis
  4  Bella         13.00  Assez bien  Admis
  5  Fanta         11.00  Passable    Admis
  6  Daouda         9.33  Ajourné     Ajourné
```

### Options de tri
- Trier par moyenne (par défaut) :
  ```bash
  python -m gestion_notes donnees/exemple.csv --tri moyenne
  ```
- Trier par ordre alphabétique des noms :
  ```bash
  python -m gestion_notes donnees/exemple.csv --tri nom
  ```

### Exportation des résultats
- Exporter en **CSV** :
  ```bash
  python -m gestion_notes donnees/exemple.csv --export classement.csv
  ```
- Exporter en **JSON** :
  ```bash
  python -m gestion_notes donnees/exemple.csv --json classement.json
  ```

---

## 🧪 Tests et Qualité de code

Lancer la suite de tests automatisés :
```bash
pytest
```

Vérifier la conformité du code avec le linter Ruff :
```bash
ruff check .
```

---

## 📁 Organisation du dépôt

| Dossier / Fichier | Contenu |
|---|---|
| `gestion_notes/` | Code source (calculs de moyennes, mentions, classements, statistiques, lecture et export). |
| `tests/` | Tests automatisés Pytest (couverture unitaire et cas limites). |
| `donnees/` | Exemples de fichiers CSV de notes. |
| `site/` | Modèle et ressources pour le déploiement GitHub Pages. |
| `outils/` | Scripts d'automatisation (création des issues GitHub, build du site web). |
| `EQUIPE.md` | Trombinoscope, rôles et logins GitHub des membres de l'équipe. |
| `CONTRIBUTING.md` | Guide des branches GitFlow, format Conventional Commits et règles de revue de code. |

---

## 👥 Équipe du projet

Consultez [EQUIPE.md](EQUIPE.md) pour retrouver la composition du groupe et les responsabilités de chaque membre.
