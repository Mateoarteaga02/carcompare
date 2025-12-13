#!/usr/bin/env bash
set -euo pipefail

# Quick dev share script:
# - builds and starts docker-compose services
# - starts ngrok tunnels for backend (8000) and frontend (3000)
# - builds frontend pointing to backend public URL and serves it locally
# - prints public URLs

ROOT_DIR=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT_DIR"

command -v docker >/dev/null 2>&1 || { echo "docker not found; install Docker."; exit 1; }
command -v docker-compose >/dev/null 2>&1 || command -v docker >/dev/null 2>&1 || { echo "docker-compose plugin not found; ensure Docker Compose is available."; }
command -v ngrok >/dev/null 2>&1 || { echo "ngrok not found; install ngrok (https://ngrok.com/download) and authenticate it with your account."; exit 1; }
command -v jq >/dev/null 2>&1 || { echo "jq not found; please install jq (e.g., brew install jq or apt install jq)."; exit 1; }

echo "Starting docker-compose (DB, Redis, backend, worker, frontend)..."
docker-compose up -d --build

echo "Waiting for services to start..."
sleep 6

NGROK_LOG_DIR=$(mktemp -d)

echo "Starting ngrok tunnel for backend (8000)..."
ngrok http 8000 --log=stdout > "$NGROK_LOG_DIR/ngrok_backend.log" 2>&1 &
NGROK_BACK_PID=$!

echo "Starting ngrok tunnel for frontend (3000)..."
ngrok http 3000 --log=stdout > "$NGROK_LOG_DIR/ngrok_frontend.log" 2>&1 &
NGROK_FRONT_PID=$!

echo "Waiting for ngrok tunnels to initialize..."
sleep 2

get_tunnels() {
  curl -s http://127.0.0.1:4040/api/tunnels || true
}

BACK_URL=""
FRONT_URL=""
for i in {1..20}; do
  TUNNELS_JSON=$(get_tunnels)
  BACK_URL=$(echo "$TUNNELS_JSON" | jq -r '.tunnels[] | select(.proto=="https") | select(.config.addr=="http://localhost:8000" or .name|test("http.*8000")) | .public_url' 2>/dev/null || true)
  FRONT_URL=$(echo "$TUNNELS_JSON" | jq -r '.tunnels[] | select(.proto=="https") | select(.config.addr=="http://localhost:3000" or .name|test("http.*3000")) | .public_url' 2>/dev/null || true)
  if [[ -n "$BACK_URL" && -n "$FRONT_URL" && "$BACK_URL" != "null" && "$FRONT_URL" != "null" ]]; then
    break
  fi
  sleep 1
done

if [[ -z "$BACK_URL" || "$BACK_URL" == "null" ]]; then
  echo "Could not detect backend ngrok URL. Check $NGROK_LOG_DIR/ngrok_backend.log" >&2
  exit 1
fi
if [[ -z "$FRONT_URL" || "$FRONT_URL" == "null" ]]; then
  echo "Could not detect frontend ngrok URL. Check $NGROK_LOG_DIR/ngrok_frontend.log" >&2
  exit 1
fi

echo "Detected backend public URL: $BACK_URL"
echo "Detected frontend public URL: $FRONT_URL"

echo "Building frontend (production) pointing to backend $BACK_URL..."
cd frontend
rm -rf build
REACT_APP_API_URL="$BACK_URL" npm install --silent
REACT_APP_API_URL="$BACK_URL" npm run build --silent

echo "Serving frontend build locally on port 3000..."
if ! command -v npx >/dev/null 2>&1; then
  echo "npx not found; install Node.js and npm to serve the frontend."; exit 1
fi
npx serve -s build -l 3000 >/dev/null 2>&1 &
SERVE_PID=$!
cd "$ROOT_DIR"

echo
echo "Your SaaS is now available to external testers (temporary)"
echo "Frontend: $FRONT_URL"
echo "Backend API (public): $BACK_URL"
echo
echo "To stop the demo, run:" 
echo "  kill $NGROK_BACK_PID $NGROK_FRONT_PID $SERVE_PID || true"
echo "  docker-compose down"
