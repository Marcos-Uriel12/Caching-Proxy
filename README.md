# Caching Proxy

HTTP proxy con caché en Redis. Hace fetch a URLs externas, guarda la respuesta en Redis por 5 minutos, y en peticiones subsecuentes devuelve el resultado cacheado sin volver a llamar al servidor original.

## Cómo correrlo

### Opción 1 — Docker Compose (recomendado)

Levanta la API y Redis juntos:

```bash
docker compose up --build
```

La API queda en `http://localhost:8002`.

### Opción 2 — Redis con Docker + uvicorn local

```bash
# Levantar Redis
docker run -d -p 6379:6379 redis:7

# Instalar dependencias
pip install -r requirements.txt

# Correr la API
uvicorn app.main:app --reload --port 8000
```

La API queda en `http://localhost:8000`.

## Endpoints

### `GET /proxy?url=<url>`

Hace fetch a `url` y devuelve su respuesta JSON. Si la URL ya fue solicitada en los últimos 5 minutos, devuelve el resultado desde caché.

**Ejemplo:**
```
GET /proxy?url=https://jsonplaceholder.typicode.com/todos/1
```

---

### `DELETE /cache?url=<url>`

Elimina la entrada cacheada para la URL indicada.

**Ejemplo:**
```
DELETE /cache?url=https://jsonplaceholder.typicode.com/todos/1
```

**Respuestas:**
- `{"message": "Cache cleared"}` — si existía entrada en caché.
- `{"message": "No cache found for this URL"}` — si no había nada cacheado.

## Header X-Cache

Todas las respuestas de `GET /proxy` incluyen el header `X-Cache`:

| Valor  | Significado |
|--------|-------------|
| `HIT`  | La respuesta fue servida desde Redis (sin llamar al servidor original). |
| `MISS` | No había caché; se hizo fetch a la URL y el resultado fue guardado en Redis. |
