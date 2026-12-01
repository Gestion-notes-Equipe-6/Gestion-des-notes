# Guide d'Installation et d'Utilisation

Ce guide détaille la mise en place de l'environnement de développement pour exécuter et tester **Gestion-notes** sur différents systèmes d'exploitation.

---

## 📌 Prérequis système

- **Python $\ge$ 3.10**
- Gestionnaire de paquets **pip**
- **Git** configuré sur votre poste de travail

---

## 🛠️ Déploiement pas à pas

### 1. Clonage du dépôt officiel
```bash
git clone https://github.com/Gestion-notes-Equipe-6/Gestion-des-notes.git
cd Gestion-des-notes
```

---

### 2. Configuration sous Windows

#### Option A : PowerShell / Invite de commandes
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

#### Option B : Git Bash
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
```

---

### 3. Configuration sous Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

---

## ⚡ Exécution en ligne de commande

### Classement simple
```bash
python -m gestion_notes donnees/exemple.csv
```

### Options de tri
- Par moyenne (par défaut) :
  ```bash
  python -m gestion_notes donnees/exemple.csv --tri moyenne
  ```
- Par ordre alphabétique :
  ```bash
  python -m gestion_notes donnees/exemple.csv --tri nom
  ```

### Exportation
- Format CSV :
  ```bash
  python -m gestion_notes donnees/exemple.csv --export classement.csv
  ```
- Format JSON :
  ```bash
  python -m gestion_notes donnees/exemple.csv --json classement.json
  ```

---

## 🧪 Tests & Qualité logicielle
```bash
# Exécution de la suite de tests Pytest
pytest

# Analyse statique et respect du linting Ruff
ruff check .
```
