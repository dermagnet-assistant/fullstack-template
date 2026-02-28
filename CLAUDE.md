# CLAUDE.md — Project Specification

## Project Overview
**Project Name:** Fullstack Template
**Type:** IoT Monitoring / Data Visualization / Control System
**Stage:** Template / Boilerplate

## Tech Stack
- **Frontend:** Next.js 15 + TypeScript + Tailwind CSS + shadcn/ui + Recharts
- **Backend:** Python 3.12 + FastAPI + SQLAlchemy 2.0
- **Real-time:** WebSocket (FastAPI native)
- **Database:** SQLite (dev) / PostgreSQL (prod)
- **Deploy:** Docker Compose

## Directory Structure
- `frontend/` — Next.js App Router frontend
- `backend/` — FastAPI REST API + WebSocket
- `simulator/` — Demo data simulator (independent process)
- `docs/` — Documentation
- `scripts/` — Dev/setup utilities

## Coding Standards

### Frontend
- TypeScript strict mode
- Components: PascalCase (`StatusCard.tsx`)
- Hooks: camelCase (`useWebSocket.ts`)
- Styling: Tailwind CSS, mobile-first (`sm:` `md:` `lg:`)
- State: React hooks + context; zustand for complex state

### Backend
- Type hints on all functions (params + return)
- Naming: snake_case (files, functions, variables)
- Models in `models/`, Pydantic schemas in `schemas/`
- Routes: RESTful with `/api/v1/` prefix
- All I/O: async/await

## API Conventions
- Base path: `/api/v1/`
- Response envelope: `{"data": ..., "error": null}` or `{"data": null, "error": {"code": "...", "message": "..."}}`
- Pagination: `?page=1&size=20`, response includes `total`
- WebSocket: `ws://host/api/v1/ws/{client_id}`
- Errors: standard HTTP (400/404/422/500)

## WebSocket Message Format
```json
{
  "type": "sensor_data | device_status | command | error",
  "payload": { ... },
  "timestamp": "2026-01-01T00:00:00Z",
  "source": "device_id | server"
}
```

## Common Commands
```bash
# Start all services (dev)
docker compose up

# Frontend only
cd frontend && npm run dev

# Backend only
cd backend && uvicorn app.main:app --reload --port 8000

# Run simulator
cd simulator && python -m simulator.main

# Add shadcn component
cd frontend && npx shadcn@latest add button
```

## Key Rules
- Mobile-first: design phone view first
- Simulator is independent: communicates only via HTTP/WS API
- Secrets in `.env`, never hardcode
