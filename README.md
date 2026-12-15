# BinScale Visualization

Ce dépôt contient le backend de visualisation des expériences du contrôleur BinScale. L’API FastAPI permet d’importer des mesures dans DuckDB, de les filtrer par service et de consulter leur évolution dans le temps.

## Démarrage

Suivez le [guide du backend](backend/README.md) pour installer les dépendances, importer l’exemple, lancer le serveur et exécuter les tests.

- [backend/](backend/) contient le code Python et les tests.
- [data_sample/](data_sample/) contient le fichier JSON d’exemple, géré par Git LFS.

## Dépôts associés

- [Déploiement des expériences](https://github.com/benneuville/binscale-deployment)
- [Code des expériences](https://github.com/benneuville/binscale-experience)
