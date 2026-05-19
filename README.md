# FastIA - Template IA minimaliste

Ce projet fournit une architecture de base pour les futurs projets IA de FastIA.

Il contient :

- un frontend Streamlit ;
- une API backend FastAPI ;
- une validation des entrées avec Pydantic ;
- une fonction de calcul isolée dans `backend/modules/calcul.py` ;
- des logs avec Loguru ;
- des tests unitaires avec pytest ;
- un environnement Docker Compose ;
- une pipeline GitHub Actions.

## Structure du projet

```text
fastia-template/
├── frontend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── modules/
│   │   └── calcul.py
│   ├── tests/
│   │   └── test_calcul.py
│   └── Dockerfile
├── .github/
│   └── workflows/
│       └── test.yml
├── .vscode/
│   └── settings.json
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Prérequis

Pour utiliser ce projet dans VS Code, installez :

- Docker Desktop ;
- Git ;
- Visual Studio Code ;
- l’extension Python de VS Code ;
- l’extension Docker de VS Code, optionnelle mais recommandée.

## Lancement avec Docker Compose

Depuis la racine du projet :

```bash
docker compose up --build
```

Services disponibles :

- Frontend Streamlit : `http://localhost:8501`
- Backend FastAPI : `http://localhost:8000`
- Documentation Swagger : `http://localhost:8000/docs`

## Routes API

### `GET /`

Retourne un message d’accueil.

Exemple :

```json
{
  "message": "Bienvenue sur l'API FastIA"
}
```

### `GET /health`

Vérifie l’état de l’API.

Exemple :

```json
{
  "status": "ok"
}
```

### `POST /calcul`

Calcule le carré d’un entier.

Requête :

```json
{
  "nombre": 5
}
```

Réponse :

```json
{
  "nombre": 5,
  "resultat": 25
}
```

## Lancer les tests localement

Depuis la racine du projet :

```bash
cd backend
pip install -r requirements.txt
pytest
```

## Utilisation dans VS Code

1. Ouvrir le dossier `fastia-template` dans VS Code.
2. Ouvrir un terminal intégré.
3. Lancer :

```bash
docker compose up --build
```

4. Aller sur `http://localhost:8501` pour utiliser le frontend.

## GitHub Actions

Le fichier `.github/workflows/test.yml` lance automatiquement les tests backend à chaque `push` ou `pull_request`.

## Initialiser le dépôt Git

```bash
git init
git add .
git commit -m "Initial FastIA template"
```
