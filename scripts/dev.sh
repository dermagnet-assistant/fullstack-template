#!/usr/bin/env bash
set -euo pipefail
echo "=== Starting Dev Environment ==="
echo "Backend:   http://localhost:8000"
echo "Frontend:  http://localhost:3000"
echo "API Docs:  http://localhost:8000/docs"
echo ""

trap 'kill 0' EXIT

(cd backend && uvicorn app.main:app --reload --port 8000) &
(cd frontend && npm run dev) &
(sleep 3 && cd simulator && python -m simulator.main) &

wait
