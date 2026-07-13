# 🏗️ Pipeline ETL — Projet Kaggle

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?logo=pandas)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter)
![License](https://img.shields.io/badge/License-MIT-green.svg)

&gt; **Data Engineering** | Extraction, transformation et chargement de données Kaggle avec un pipeline Python automatisé.

---

## 📋 Table des matières
- [Contexte](#contexte)
- [Architecture](#architecture)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Fichiers](#fichiers)
- [Auteur](#auteur)

---

## 🎯 Contexte

Ce projet met en place un **pipeline ETL complet** sur un dataset Kaggle :
- **Extract** : ingestion de données brutes (CSV, ZIP)
- **Transform** : nettoyage, feature engineering, validation
- **Load** : structuration pour analyse ou modèle ML

---

## 🏛️ Architecture

├── etl.py              # Script ETL principal
├── file.ipynb          # Exploration & prototypage
├── file.py             # Modules utilitaires
├── requirement.txt     # Dépendances
├── input_file/         # Données brutes
└── Data.zip            # Dataset source (non versionné)


---

## 🚀 Installation

```bash
# 1. Cloner le repo
git clone https://github.com/TON-USERNAME/nom-repo.git
cd nom-repo

# 2. Créer l'environnement virtuel
python -m venv environnement_python

# 3. Activer l'environnement (Windows)
environnement_python\Scripts\activate

# 4. Installer les dépendances
pip install -r requirement.txt

▶️ Utilisation
bash
# Lancer le pipeline ETL
python etl.py

# Ou ouvrir le notebook d'exploration
jupyter notebook file.ipynb
