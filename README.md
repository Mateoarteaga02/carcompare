<<<<<<< HEAD
# carcompare
=======
# CarCompare - SaaS scaffold

Servicios incluidos:

Instrucciones rápidas:
1. Levantar el stack:
docker-compose up -d --build
```bash
2. Crear un usuario y obtener `api_key`:

```bash
curl -s -X POST http://localhost:8000/users -H "Content-Type: application/json" -d '{"username":"tester","email":"tester@example.com"}' | jq
# guarda el valor de "api_key"
```

3. Encolar una búsqueda:

```bash
API_KEY="TU_API_KEY"
curl -s -X GET "http://localhost:8000/search?site=cochescom&query=seat%20ibiza" -H "X-API-Key: $API_KEY" | jq
# devuelve job_id
```

4. Consultar el estado del job:

```bash
curl -s http://localhost:8000/jobs/<JOB_ID> -H "X-API-Key: $API_KEY" | jq
```

5. Ver logs del worker:

```bash
docker-compose logs -f worker
```

6. Ejecutar tests (desde la raíz del repo):

```bash
docker-compose run --rm -v "$(pwd)/backend/tests:/app/tests" backend python -m pytest -q
```

Notas de despliegue y CI:
- Algunas pruebas usan Playwright; la instalación de navegadores en CI es opcional. En GitHub Actions puedes habilitar la instalación estableciendo la variable de entorno `PLAYWRIGHT=true`.
- Pendientes antes de producción: hardening de scrapers Playwright (retries, proxies), e2e que ejerza la cadena cola→DB, revisión de seguridad y límites/ratelimit.

docker-compose up --build
```

2. Backend: http://localhost:8000/docs
3. Frontend: http://localhost:3000

Notas:
- El endpoint `/search?model=...` actualmente usa datos mock. Reemplazar la parte de scraping por integradores reales.
>>>>>>> 2d62e4c (ci: fix requirements/docker; feat(scrapers): add several scrapers + e2e tests and fixtures)
