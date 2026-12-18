#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")"

echo "Starting CampaignIQ..."

API_HOST="${API_HOST:-127.0.0.1}"
UI_HOST="${UI_HOST:-127.0.0.1}"

python -m uvicorn backend.main:app \
    --host "$API_HOST" \
    --port 8000 &

API_PID=$!

python -m streamlit run frontend/app.py \
    --server.address "$UI_HOST" \
    --server.port 8501 \
    --server.headless true &

UI_PID=$!

cleanup() {

    echo "Stopping CampaignIQ..."

    kill "$API_PID" "$UI_PID" 2>/dev/null || true

    wait "$API_PID" "$UI_PID" 2>/dev/null || true
}

trap cleanup EXIT

trap 'exit 130' INT
trap 'exit 143' TERM

echo "Application: http://localhost:8501"
echo "API Documentation: http://localhost:8000/docs"

wait -n "$API_PID" "$UI_PID"