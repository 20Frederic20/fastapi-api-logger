# FastAPI API Logger

Un middleware FastAPI pour logger toutes les requêtes et réponses dans la console.

## Installation

```bash
pip install fastapi-api-logger
```

## Utilisation

### Méthode simple (recommandée)

```python
from fastapi import FastAPI
from fastapi_api_logger import add_api_logger

app = FastAPI()

# Ajouter le middleware de logging
add_api_logger(app)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/users")
async def create_user(user: dict):
    return {"user": user, "id": 1}
```

### Méthode manuelle

```python
from fastapi import FastAPI
from fastapi_api_logger import ApiLoggerMiddleware
import logging

app = FastAPI()

# Ajouter le middleware avec configuration personnalisée
app.add_middleware(
    ApiLoggerMiddleware,
    logger_name="my_api_logger",
    log_level=logging.INFO
)
```

## Fonctionnalités

- ✅ Log toutes les requêtes HTTP (méthode, URL, headers, query params)
- ✅ Capture le body des requêtes POST, PUT, PATCH
- ✅ Log toutes les réponses (status code, headers, body)
- ✅ Affiche le temps de traitement de chaque requête
- ✅ Support du JSON et du texte brut
- ✅ Configuration flexible du logger
- ✅ Gestion des erreurs silencieuse

## Exemple de sortie console

```
2024-01-15 10:30:45 - api_logger - INFO - 🔵 REQUEST: POST http://localhost:8000/users
2024-01-15 10:30:45 - api_logger - INFO -    Headers: {
  "host": "localhost:8000",
  "user-agent": "curl/7.68.0",
  "content-type": "application/json",
  "content-length": "45"
}
2024-01-15 10:30:45 - api_logger - INFO -    Body: {
  "name": "John Doe",
  "email": "john@example.com"
}
2024-01-15 10:30:45 - api_logger - INFO - 🟢 RESPONSE: 200 (0.023s)
2024-01-15 10:30:45 - api_logger - INFO -    Headers: {
  "content-type": "application/json",
  "content-length": "67",
  "x-process-time": "0.023"
}
2024-01-15 10:30:45 - api_logger - INFO -    Body: {
  "user": {
    "name": "John Doe",
    "email": "john@example.com"
  },
  "id": 1
}
```

## Configuration

### Personnaliser le logger

```python
import logging

# Configurer un logger personnalisé
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Utiliser avec le middleware
add_api_logger(app, logger_name="custom_logger", log_level=logging.DEBUG)
```

### Options du middleware

- `logger_name`: Nom du logger (défaut: "api_logger")
- `log_level`: Niveau de log (défaut: logging.INFO)

## License

MIT License