# carcompare
# CarCompare - SaaS scaffold

Servicios incluidos:
- Backend: FastAPI (puerto 8000)
- Frontend: React (puerto 3000)
- Base de datos: Postgres (puerto 5432)

Instrucciones rápidas:

1. Levantar el stack:

```bash
docker-compose up --build
```

2. Backend: http://localhost:8000/docs
3. Frontend: http://localhost:3000

Publicar imágenes Docker
------------------------

Hemos añadido un workflow de GitHub Actions que construye y publica las imágenes `backend` y `frontend` en GitHub Container Registry (GHCR) cuando se hace push a `main` o mediante `workflow_dispatch`.

Requisitos/Notas:
- El workflow usa `GITHUB_TOKEN` (no requiere secretos adicionales para GHCR push). Si prefieres Docker Hub, añade `DOCKERHUB_USERNAME` y `DOCKERHUB_TOKEN` como `secrets` y modifica el workflow.
- Imágenes resultantes:
	- `ghcr.io/<OWNER>/carcompare-backend:{{sha}}` + `:latest`
	- `ghcr.io/<OWNER>/carcompare-frontend:{{sha}}` + `:latest`

Cómo disparar manualmente (desde Actions → Publish Docker images → Run workflow) o empujando a `main`.

Notas:
- El endpoint `/search?model=...` actualmente usa datos mock. Reemplazar la parte de scraping por integradores reales.
 2d62e4c (ci: fix requirements/docker; feat(scrapers): add several scrapers + e2e tests and fixtures)
