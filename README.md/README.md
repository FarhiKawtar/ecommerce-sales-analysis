# Analyse des ventes E-commerce

Ce projet consiste à analyser les données d'une boutique en ligne afin de mieux comprendre ses performances commerciales et d'en tirer des informations utiles.

J'ai réalisé ce projet pour mettre en pratique mes connaissances en Python, analyse de données et visualisation, tout en développant un tableau de bord interactif.

## À propos du projet

L'analyse repose sur un jeu de données contenant des transactions d'une entreprise de vente en ligne.

Le travail a été réalisé en plusieurs étapes :
- Exploration et compréhension des données.
- Nettoyage et préparation du dataset.
- Analyse des ventes et du chiffre d'affaires.
- Identification des produits et des pays les plus performants.
- Création d'un tableau de bord interactif.

## Technologies utilisées

- **Python** : langage utilisé pour le traitement et l'analyse des données.
- **Pandas & NumPy** : manipulation et préparation des données.
- **Matplotlib & Seaborn** : visualisation et exploration des données.
- **Plotly** : création de graphiques interactifs.
- **Streamlit** : développement du tableau de bord.
- **Jupyter Notebook** : réalisation de l'analyse exploratoire.

## Fonctionnalités du tableau de bord

Le dashboard permet de consulter plusieurs indicateurs et d'explorer les résultats selon différents critères.

- Chiffre d'affaires total.
- Quantité totale vendue.
- Nombre de commandes.
- Nombre de clients.
- Évolution mensuelle du chiffre d'affaires.
- Top 10 des pays par chiffre d'affaires.
- Top 10 des produits par chiffre d'affaires.
- Filtres par pays et par période.

## Structure du projet

```text
ecommerce-sales-analysis/
│
├── app.py
├── style.css
├── data/
├── notebooks/
│   └── 01_exploration.ipynb
├── .gitignore
├── README.md
│   └── README.md 
└── requirements.txt
```

## Dataset

Le projet utilise le dataset **Online Retail**, disponible sur le site UCI Machine Learning Repository.

Lien : https://archive.ics.uci.edu/dataset/352/online+retail

Le fichier `Online Retail.xlsx` doit être placé dans le dossier `data/`.

## Installation et lancement

1. Cloner le projet :

```bash
git clone https://github.com/FarhiKawtar/ecommerce-sales-analysis.git
```

2. Accéder au dossier du projet :

```bash
cd ecommerce-sales-analysis
```

3. Créer un environnement virtuel :

```bash
python -m venv .venv
```

4. Installer les dépendances :

```bash
pip install -r requirements.txt
```

5. Télécharger le dataset et le placer dans le dossier `data/`.

6. Lancer le dashboard :

```bash
python -m streamlit run app.py
```

## Auteur

**Kawtar Farhi**

GitHub : https://github.com/FarhiKawtar

