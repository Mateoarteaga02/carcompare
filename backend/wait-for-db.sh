#!/bin/sh
set -e
echo "Waiting for DB at ${DATABASE_URL:-unknown}"
DB_HOST=$(echo "$DATABASE_URL" | sed -E 's#.*://[^:]+:([^@]+)@([^:/]+):([0-9]+).*#\2#' || true)
DB_PORT=$(echo "$DATABASE_URL" | sed -E 's#.*://[^:]+:([^@]+)@([^:/]+):([0-9]+).*#\3#' | awk '{print $0+0}' || true)
if [ -z "$DB_HOST" ] || [ -z "$DB_PORT" ]; then
    # fallback: try host 'db' and port 5432
    DB_HOST=db
    DB_PORT=5432
fi

while ! python - <<PY >/dev/null 2>&1
import socket, sys, os
host = os.environ.get('DB_HOST', '$DB_HOST')
port = int(os.environ.get('DB_PORT', '$DB_PORT'))
try:
        s = socket.create_connection((host, port), timeout=2)
        s.close()
        sys.exit(0)
except Exception:
        sys.exit(1)
PY
do
    echo "DB not ready at $DB_HOST:$DB_PORT, sleeping 1s"
    sleep 1
done

echo "DB reachable at $DB_HOST:$DB_PORT, starting app"
    exec python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
