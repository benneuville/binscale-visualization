# Overview

# Binscale Visualization : frontend

Interface web du projet tuteuré **Binscale Visualization** (Master MIAGE). Elle permet d'importer des expériences, d'afficher leurs mesures sous forme de graphiques interactifs, puis de comparer plusieurs expériences.

Ce dossier met en œuvre les propositions du document « Conception frontend »

> **Branche de travail :** `conception_frontend`

## Technologies

| Rôle | Outil |
|---|---|
| Langage | TypeScript |
| Framework | Vue 3 (Composition API) |
| Outil de build | Vite |
| Routage | Vue Router |
| État partagé | Pinia |
| Graphiques | Apache ECharts avec `vue-echarts` |
| Cache des requêtes | TanStack Query (installé, pas encore utilisé) |
| Tests | Vitest (installé, aucun test écrit pour l'instant) |
| Qualité du code | ESLint et Prettier |

## Lancer le projet

**Prérequis :** Node.js en version LTS. Pour vérifier : `node -v`.

```bash
git fetch
git checkout conception_frontend
cd frontend
npm install
npm run dev
```

Ouvrir ensuite l'adresse affichée dans le terminal (en général `http://localhost:5173`).


## Pages disponibles

| Adresse | Page | Contenu |
|---|---|---|
| `/importer` | Importer | Zone de dépôt, nom de l'expérience, états d'import, liste « Mes expériences » |
| `/visualiser/1` | Visualiser | Choix des mesures, graphiques, période, zoom |
| `/comparer` | Comparer | Titre seulement pour l'instant |

Le `1` dans `/visualiser/1` est l'identifiant de l'expérience.

## Commandes utiles

À lancer depuis le dossier `frontend` (la liste complète est dans `package.json`).

| Commande | Rôle |
|---|---|
| `npm run dev` | Lance le serveur de développement |
| `npm run build` | Construit la version finale dans `dist/` |
| `npm run test:unit` | Lance les tests Vitest |
| `npm run lint` | Cherche les erreurs et les mauvaises pratiques |
| `npm run format` | Reformate le code avec Prettier |

Avant chaque commit, lancer `npm run format`.

## Organisation du code

```
frontend/
└── src/
    ├── assets/main.css        Couleurs et styles globaux
    ├── components/
    │   ├── charts/            ChartPanel : un graphique avec ses boutons de zoom
    │   └── import/            FileDropzone, ImportStatus, ExperienceList
    ├── data/                  demo.ts (mesures) et sample.json (données extraites)
    ├── router/                Liste des pages et de leurs adresses
    ├── stores/                charts.ts : graphiques et mesures cochées (Pinia)
    ├── types/                 experiment.ts : types TypeScript partagés
    ├── utils/                 time.ts : lecture et affichage des heures
    └── views/                 ImportView, VisualizeView, CompareView
```

Les composants affichent et émettent des événements. L'état partagé vit dans les stores. Des fichiers d'exemple générés par Vue (`HelloWorld.vue`, `TheWelcome.vue`, etc.) restent à nettoyer.

## État d'avancement

**Réalisé**

- Structure du projet et barre de navigation.
- Page Importer : zone de dépôt (clic ou glisser-déposer), nom de l'expérience, pastilles d'état, tableau des expériences.
- Page Visualiser :
  - cases à cocher des mesures sur le graphique actif ;
  - ajout et suppression de graphiques ;
  - choix de la période, avec vérification du format et de l'ordre des heures ;
  - zoom horizontal et vertical, séparés pour chaque graphique ;
  - infobulle avec la valeur et l'unité ;
  - affichage des données fictifs pour la simulation.


