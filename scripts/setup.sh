#!/usr/bin/env bash
set -euo pipefail
echo "=== Fullstack Template Setup ==="

cp -n .env.example .env 2>/dev/null || true

echo "-> Installing backend dependencies..."
cd backend && pip install -e . && cd ..

echo "-> Installing frontend dependencies..."
cd frontend && npm install && cd ..

echo "-> Installing simulator dependencies..."
cd simulator && pip install -e . && cd ..

echo "✅ Setup complete! Run: bash scripts/dev.sh"
