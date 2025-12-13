#!/usr/bin/env bash
set -euo pipefail

# Usage: DEPLOY_USER=user DEPLOY_HOST=host DEPLOY_PATH=/opt/carcompare GHCR_OWNER=ghcr.io/owner ./scripts/deploy_to_server.sh

if [ -z "${DEPLOY_USER:-}" ] || [ -z "${DEPLOY_HOST:-}" ] || [ -z "${DEPLOY_PATH:-}" ] || [ -z "${GHCR_OWNER:-}" ]; then
  echo "Required env: DEPLOY_USER, DEPLOY_HOST, DEPLOY_PATH, GHCR_OWNER"
  exit 1
fi

TMP_DIR=$(mktemp -d)
echo "Preparing deploy in $TMP_DIR"

cp docker-compose.prod.yml "$TMP_DIR/docker-compose.yml"
scp "$TMP_DIR/docker-compose.yml" "${DEPLOY_USER}@${DEPLOY_HOST}:${DEPLOY_PATH}/docker-compose.yml"

ssh "${DEPLOY_USER}@${DEPLOY_HOST}" bash -c "'
  set -euo pipefail
  cd $DEPLOY_PATH
  export GHCR_OWNER=${GHCR_OWNER}
  docker compose pull
  docker compose up -d --remove-orphans
'"

echo "Deployment finished."
