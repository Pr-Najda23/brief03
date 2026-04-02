# 📊 Dashboard Data Visualization - Superstore

## 📌 Contexte du projet

Après avoir nettoyé, structuré et stocké les données dans PostgreSQL, l’objectif est de créer un **dashboard interactif** permettant aux équipes métiers d’analyser la performance commerciale.

Ce projet s’inscrit dans une démarche de **Data Visualization & Data Storytelling** afin de faciliter la prise de décision.

---

## 🎯 Objectifs

* Se connecter à une base de données PostgreSQL via Python
* Extraire les données avec SQL
* Calculer des **KPIs métier**
* Réaliser des **statistiques descriptives**
* Créer des **visualisations (matplotlib, seaborn)**
* Développer un **dashboard interactif avec Streamlit**

---

## 🛠️ Technologies utilisées

* Python 3.x
* Pandas
* SQLAlchemy
* PostgreSQL
* Streamlit
* Matplotlib
* Seaborn

---

## 🗂️ Structure du projet

```
📁 project/
│
├── main.py                # Dashboard Streamlit
├── superstore_dash.ipynb                # Fichiers de données (optionnel)
├── .env                  # Variables d’environnement (non versionné)

└── README.md             # Documentation
```

---

## 🔌 Connexion à la base de données

Créer un fichier `.env` :

```
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_NAME=your name base de données
```

---

## ▶️ Lancer le projet
 Lancer le dashboard :

```
streamlit run main.py
```

---

## 📊 KPIs calculés

* 💰 Total Sales
* 📈 Total Profit
* 📊 Profit Margin
* 📦 Quantité vendue

---

## 📈 Visualisations

* Bar charts (ventes par catégorie / région)
* Line charts (évolution dans le temps)
* Pie charts (répartition des ventes)
* Heatmaps (corrélations)

---

## 🎛️ Filtres interactifs

Le dashboard permet de filtrer les données par :

* Région
* Catégorie
* Période (année, mois)

---

## 📦 Fonctionnalités principales

* Dashboard interactif
* Analyse dynamique des ventes
* Visualisation claire des performances
* Exploration des données en temps réel

---





