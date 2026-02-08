# Medicare Big Data Analysis

## Présentation du projet
Ce projet a pour objectif d’explorer des données de paiement **Medicare** à l’aide de **Google BigQuery** et de **Python**.  
Il s’inscrit dans une démarche d’apprentissage des workflows data modernes, allant de l’authentification cloud jusqu’à l’analyse des résultats.

Le projet a été conçu comme un **projet personnel de data analysis**, destiné à être présenté dans un portfolio GitHub (Master / stage).

---

## Technologies utilisées
- Python
- Google BigQuery
- Pandas
- SQL
- Google Cloud Platform

---

## Organisation du projet

## Exécution du projet

L’analyse principale est lancée depuis le script suivant :

```bash
python3 -m src.analysis


## Résultats et interprétation

L’analyse des données Medicare met en évidence des disparités marquées entre les États américains en termes de paiements moyens pour les prestations hospitalières.

Les résultats montrent que certains États, notamment l’Alaska, le Maryland et la Californie, présentent des paiements moyens plus élevés que les autres États analysés. À l’inverse, plusieurs États affichent des montants moyens plus modérés, traduisant une hétérogénéité importante des coûts de prise en charge à l’échelle nationale.

Ces différences peuvent s’expliquer par plusieurs facteurs, parmi lesquels :
- des écarts de coût de la vie et de fonctionnement des établissements de santé,
- des pratiques médicales et administratives spécifiques à chaque État,
- des politiques locales de financement et de régulation du système de santé.

Les résultats de l’analyse sont exportés sous forme de fichier CSV afin de permettre une exploitation ultérieure.  
Une visualisation graphique a également été réalisée pour faciliter la comparaison entre les États et mettre en évidence les écarts de paiements moyens.

![](data/results/top_states_avg_payment.png)

