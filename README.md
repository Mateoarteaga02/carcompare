<<<<<<< HEAD
# carcompare
=======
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

Notas:
- El endpoint `/search?model=...` actualmente usa datos mock. Reemplazar la parte de scraping por integradores reales.
>>>>>>> 2d62e4c (ci: fix requirements/docker; feat(scrapers): add several scrapers + e2e tests and fixtures)
