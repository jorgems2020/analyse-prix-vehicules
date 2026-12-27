**Français** | [English](README.en.md) | [Português](README.pt.md)

# Analyse des prix de véhicules d'occasion

**Question :** qu'est-ce qui fait varier le prix affiché d'un véhicule d'occasion?

Analyse exploratoire de **51 525 annonces** publiées entre mai 2018 et avril 2019, accompagnée d'une application web interactive.

**[Ouvrir l'application](https://analise-dados-veiculos.onrender.com/?lang=fr)** (hébergement gratuit : le premier chargement peut prendre quelques minutes)

## Résultats

### 1. Le compteur pèse lourd sur le prix
Le prix médian passe de 20 500 $ (0 à 50 000 au compteur) à 4 500 $ (plus de 200 000).

![Prix médian selon la valeur du compteur](images/price_by_odometer_fr.png)

### 2. Les truck et pickup sont les plus chers
Leur prix médian est de 15 300 $ et 14 400 $, contre environ 6 000 $ pour une berline (sedan).

![Prix médian par type de véhicule](images/price_by_type_fr.png)

### 3. Les 4x4 sont affichés plus cher
L'écart de prix médian est de 116 % pour les pickup, 72 % pour les truck et 22 % pour les SUV.

![Prix médian des 4x4 et des autres véhicules](images/price_by_4wd_fr.png)

## Préparation des données

| Problème | Décision |
|---|---|
| 798 annonces à 1 $, surtout des véhicules récents | Prix fictif probable : seuls les prix de 500 $ à 100 000 $ sont gardés dans les graphiques ci-dessus (1 086 annonces retirées, soit 2,1 %) |
| `is_4wd` contient seulement 1 ou une valeur vide | Vide interprété comme « non 4x4 » |
| `model_year` et `cylinders` manquants | Médiane par modèle |
| `odometer` manquant | Notebook : médiane par modèle et année. Graphiques ci-dessus : annonces sans compteur exclues du premier graphique |
| `paint_color` manquant | Catégorie `unknown` |

## Limites

- Il s'agit de prix demandés, pas de prix de vente.
- Les écarts montrent une association, pas une cause. L'âge et l'état des véhicules jouent aussi.
- Le fichier ne précise ni la devise ni l'unité du compteur.

## Outils

Python, pandas, Plotly Express, Matplotlib, Streamlit, Jupyter Notebook

## Structure

```
app.py                       Application Streamlit
notebooks/EDA.ipynb          Nettoyage et analyse exploratoire (en portugais)
scripts/generate_charts.py   Graphiques de cette page
vehicles.csv                 Données
```

## Exécution

```bash
pip install -r requirements.txt matplotlib
streamlit run app.py
python scripts/generate_charts.py
```

---
Projet réalisé par Jorge Manoel Serafim dans le cadre de la formation en analyse de données de TripleTen.
