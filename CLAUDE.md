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

# Database migrations (Alembic)
cd backend && alembic upgrade head
cd backend && alembic revision --autogenerate -m "description"
cd backend && alembic downgrade -1
cd backend && alembic history
```

## AI 图片生成（Nano Banana Pro）

项目支持通过 Gemini 3 Pro 生成 UI 素材和图标。

### 生成图片
```bash
uv run /home/ubuntu/.npm-global/lib/node_modules/openclaw/skills/nano-banana-pro/scripts/generate_image.py \
  --prompt "描述" --filename "output.png" --resolution 1K
```

### 编辑图片
```bash
uv run /home/ubuntu/.npm-global/lib/node_modules/openclaw/skills/nano-banana-pro/scripts/generate_image.py \
  --prompt "编辑说明" --filename "output.png" -i "input.png" --resolution 2K
```

需要设置 `GEMINI_API_KEY` 环境变量。

## Key Rules
- Mobile-first: design phone view first
- Simulator is independent: communicates only via HTTP/WS API
- Secrets in `.env`, never hardcode
