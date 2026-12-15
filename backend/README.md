# BinScale Visualization - Backend

Le backend importe les résultats des expériences BinScale depuis des fichiers JSON, les stocke dans DuckDB et les rend accessibles via une API FastAPI.

## Téléchargement et installation

Prérequis sous Windows : Python 3.13, Git et Git LFS. Les commandes suivantes utilisent PowerShell.

Clonez le dépôt et récupérez les données d’exemple avec Git LFS.

```powershell
git lfs install
git clone https://github.com/benneuville/binscale-visualization.git
Set-Location binscale-visualization
git lfs pull
Set-Location backend
```

Depuis le dossier `backend`, vérifiez que `python --version` affiche Python 3.13.x, puis créez l’environnement virtuel et installez les dépendances.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Rôle des fichiers

| Fichier | Rôle |
| --- | --- |
| [main.py](main.py) | Démarre le serveur Uvicorn. |
| [api.py](api.py) | Définit les routes d’import et de consultation des expériences, services, métriques et séries temporelles. |
| [import_duckdb.py](import_duckdb.py) | Crée les tables DuckDB et y enregistre les mesures extraites du JSON. |
| [test_importer.py](test_importer.py) | Importe l’expérience d’exemple dans la base locale et affiche un aperçu des mesures. |
| [explorer.py](explorer.py) | Affiche la structure du JSON d’exemple sans modifier la base. |
| [tests/test_api.py](tests/test_api.py) | Vérifie la recherche de métriques, la pagination et la présence des routes dans la documentation de l’API. |
| [requirements.txt](requirements.txt) | Liste les dépendances Python et leurs versions. |
| [27-10-sample-example.json](../data_sample/27-10-sample-example.json) | Contient les résultats de l’expérience fournie avec le dépôt. |
| `binscale.duckdb` | Base locale créée lors du premier import et exclue du dépôt Git. |

## Exécution

Exécutez les commandes suivantes depuis `backend`. Les modules `api.py` et `import_duckdb.py` sont chargés automatiquement.

### Importer l’exemple à la première utilisation

L’import des 929 035 mesures de l’exemple peut dépasser dix minutes selon la machine. Après le message de démarrage, le script reste silencieux jusqu’au message « Import terminé ».

```powershell
.\.venv\Scripts\python.exe test_importer.py
```

Attendez la fin de l’import avant de lancer le serveur. Les données restent enregistrées dans `binscale.duckdb`. Une nouvelle exécution de ce script remplace les mesures de l’expérience d’exemple.

### Démarrer l’API

```powershell
.\.venv\Scripts\python.exe main.py
```

Ouvrez la [documentation interactive](http://127.0.0.1:8000/docs) pour consulter les routes de l’API ou affichez directement la [liste des expériences](http://127.0.0.1:8000/api/v1/experiments).

### Examiner le JSON d’exemple (facultatif)

```powershell
.\.venv\Scripts\python.exe explorer.py
```

### Lancer les tests (facultatif)

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Les tests utilisent une base temporaire et fonctionnent même lorsque le serveur est arrêté.
