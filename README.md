

# Finance BI - Automated Financial Data Pipeline



## 1. Presentation du projet



Ce projet universitaire de Business Intelligence vise a automatiser

la collecte, la transformation, le stockage et la visualisation

des donnees financieres du Bitcoin (BTC-USD).



Les donnees sont extraites depuis Yahoo Finance, enrichies avec

des indicateurs techniques, stockees dans SQL Server et

visualisees dans Power BI en mode DirectQuery.



## 2. Objectifs



- Automatiser l'extraction des donnees financieres.

- Collecter les observations avec une granularite horaire.

- Calculer les indicateurs techniques RSI et MACD.

- Identifier les tendances du marche.

- Conserver l'historique des donnees.

- Eviter les doublons lors du chargement.

- Automatiser l'execution du pipeline ETL.

- Visualiser les donnees dans Power BI.



## 3. Architecture du projet



```mermaid

flowchart TD

&#x20;   A\[Yahoo Finance - BTC-USD] --> B\[Extraction Python]

&#x20;   B --> C\[Donnees brutes CSV]

&#x20;   C --> D\[Transformation Python]

&#x20;   D --> E\[Donnees enrichies CSV]

&#x20;   E --> F\[Chargement SQL MERGE]

&#x20;   F --> G\[SQL Server - Finance\_BI]

&#x20;   G --> H\[Power BI - DirectQuery]

&#x20;   I\[Windows Task Scheduler] --> J\[main.py]

&#x20;   J --> B

&#x20;   J --> D

&#x20;   J --> F

```



## 4. Technologies utilisees



| Technologie | Utilisation |

|---|---|

| Python 3.11 | Developpement du pipeline ETL |

| Yahoo Finance | Source des donnees financieres |

| yfinance | Extraction des donnees |

| pandas et numpy | Transformation et calcul |

| pyodbc | Connexion a SQL Server |

| python-dotenv | Configuration de la connexion |

| SQL Server | Stockage des donnees |

| SSMS | Administration de la base |

| Power BI | Visualisation des donnees |

| Windows Task Scheduler | Automatisation horaire |

| Git et GitHub | Gestion du code source |



## 5. Structure du projet



```text

Finance\_BI/

|

|-- scripts/

|   |-- extract\_data.py

|   |-- transform\_data.py

|   |-- load\_data.py

|   |-- main.py

|   |-- test\_connection.py

|

|-- sql/

|   |-- create\_database.sql

|

|-- powerbi/

|   |-- Finance\_BI\_Dashboard.pbix

|

|-- documentation/

|-- data/

|-- logs/

|-- .env.example

|-- .gitignore

|-- requirements.txt

|-- README.md

```



Les dossiers data et logs contiennent des fichiers generes

localement. Leurs contenus ne sont pas publies sur GitHub.



## 6. Fonctionnement du pipeline ETL



### Extraction



Le script extract\_data.py recupere les donnees BTC-USD

depuis Yahoo Finance avec un intervalle de 1 heure.



Les attributs collectes sont :



- Date

- Open

- High

- Low

- Close

- Volume



Les nouvelles observations sont combinees avec l'historique

existant.



### Transformation



Le script transform\_data.py enrichit les donnees avec :



- RSI : Relative Strength Index

- MACD : Moving Average Convergence Divergence

- MACD Signal

- MACD Histogram

- Trend : Bullish, Bearish, Neutral ou Unknown



### Chargement



Le script load\_data.py charge les donnees dans la table

dbo.Financial\_Data de la base Finance\_BI.



La commande SQL MERGE permet d'inserer les nouvelles

observations et de mettre a jour les observations existantes.



La cle primaire est composee de Symbol et Date.



### Orchestration



Le script main.py execute successivement les trois

etapes du pipeline ETL et enregistre les journaux

d'execution.



## 7. Installation et configuration



### Prerequis



- Windows

- Python 3.11

- SQL Server

- ODBC Driver 18 for SQL Server

- SQL Server Management Studio

- Power BI Desktop

- Git



### Creation de l'environnement virtuel



```powershell

python -m venv venv

```



### Installation des dependances



```powershell

.\\venv\\Scripts\\python.exe -m pip install -r requirements.txt

```



### Creation des dossiers locaux



```powershell

New-Item -ItemType Directory -Force -Path data,logs

```



### Creation de la base de donnees



Ouvrir le fichier sql/create\_database.sql dans SSMS

et executer le script.



### Configuration de la connexion



```powershell

Copy-Item .env.example .env

```



Modifier le fichier .env selon le serveur SQL local.



```ini

SQL\_SERVER=localhost\\SQLEXPRESS

SQL\_DATABASE=Finance\_BI

SQL\_DRIVER=ODBC Driver 18 for SQL Server

```



La connexion utilise l'authentification Windows.



### Test de connexion



```powershell

.\\venv\\Scripts\\python.exe .\\scripts\\test\_connection.py

```



### Execution du pipeline



```powershell

.\\venv\\Scripts\\python.exe .\\scripts\\main.py

```



## 8. Automatisation



Le pipeline ETL est configure pour etre execute toutes

les heures avec Windows Task Scheduler.



Programme :



```text

venv\\Scripts\\python.exe

```



Argument :



```text

scripts\\main.py

```



Utiliser le chemin absolu de python.exe dans la configuration

de la tache et definir le dossier racine du projet comme

repertoire de demarrage.



La tache planifiee doit etre creee sur chaque ordinateur.



## 9. Tableaux de bord Power BI



Le rapport contient deux pages principales.



### Page 1 : Market Overview



- Evolution du prix du Bitcoin

- Dernier prix

- Derniere valeur du RSI

- Tendance du marche

- Evolution du MACD

- Evolution du RSI

- Derniere mise a jour

- Filtrage par date



### Page 2 : Bitcoin Trading Volume



- Analyse du volume des transactions

- Evolution temporelle du volume



Power BI utilise le mode DirectQuery pour interroger

SQL Server.



Apres ouverture du fichier PBIX, adapter le serveur

dans les parametres de la source de donnees Power BI.



## 10. Resultats du test



Test effectue le 6 decembre 2026.



| Indicateur | Resultat |

|---|---|

| Observations stockees | 856 |

| Observations recuperees | 712 |

| Interruptions horaires detectees | 0 |

| Duree de l'extraction | 61.98 secondes |

| Duree de la transformation | 0.98 seconde |

| Duree du chargement | 2.24 secondes |

| Duree totale | 65.21 secondes |

| Statut du pipeline | Succes |



### Repartition des tendances



| Tendance | Nombre |

|---|---|

| Bearish | 360 |

| Neutral | 253 |

| Bullish | 210 |

| Unknown | 33 |

| Total | 856 |



## 11. Securite et portabilite



- Les parametres SQL sont externalises dans le fichier .env.

- Le fichier .env est exclu du depot GitHub.

- Le fichier .env.example fournit un modele de configuration.

- Les donnees CSV et les journaux sont exclus du depot.

- Les dependances Python sont listees dans requirements.txt.

- Aucun mot de passe SQL n'est necessaire avec

&#x20; l'authentification Windows configuree.



La configuration SQL utilise TrustServerCertificate=yes

pour un environnement local de developpement.



## 12. Limites



- Le pipeline depend de la disponibilite de Yahoo Finance.

- Une connexion Internet est necessaire pour l'extraction.

- SQL Server doit etre accessible lors du chargement.

- Les indicateurs techniques ne garantissent pas

&#x20; les performances futures du marche.

- DirectQuery ne garantit pas une actualisation automatique

&#x20; des visuels sans configuration supplementaire.

- GitHub heberge le code mais n'execute pas automatiquement

&#x20; le pipeline ETL local.



## 13. Conclusion



Ce projet met en oeuvre une architecture Business Intelligence

automatisee, depuis l'acquisition des donnees financieres

jusqu'a leur visualisation.



Il combine Python, SQL Server et Power BI afin de faciliter

l'analyse des donnees financieres et leur actualisation

periodique.

&#x20;

## 14. Captures des tableaux de bord

### Market Overview

![Market Overview](documentation/dashboard_market_overview.png)

### Bitcoin Trading Volume

![Bitcoin Trading Volume](documentation/dashboard_trading_volume.png)
