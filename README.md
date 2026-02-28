# Fullstack Template

A production-ready fullstack project template for IoT monitoring, data visualization, and control systems.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 15, TypeScript, Tailwind CSS, shadcn/ui, Recharts |
| Backend | Python 3.12, FastAPI, SQLAlchemy 2.0, WebSocket |
| Database | SQLite (dev) / PostgreSQL (prod) |
| Simulator | Python, async HTTP/WS client |
| Deploy | Docker Compose |

## Quick Start

```bash
git clone https://github.com/dermagnet-assistant/fullstack-template.git
cd fullstack-template

# Option 1: Docker (recommended)
cp .env.example .env
docker compose up

# Option 2: Manual
bash scripts/setup.sh
bash scripts/dev.sh
```

**URLs:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs
- Health check: http://localhost:8000/api/v1/health

## Project Structure

```
├── frontend/     # Next.js App Router
├── backend/      # FastAPI REST + WebSocket
├── simulator/    # Data simulator
├── scripts/      # Dev utilities
├── CLAUDE.md     # AI coding spec
└── docker-compose.yml
```

## Development

See [CLAUDE.md](./CLAUDE.md) for coding standards and conventions.

## AI Image Generation

This template supports generating UI assets via [Nano Banana Pro](https://github.com/openclaw/nano-banana-pro) (Gemini 3 Pro):

```bash
# Set your API key
export GEMINI_API_KEY=your-key

# Generate project assets
bash scripts/generate-assets.sh
```

See `CLAUDE.md` for more details on image generation commands.

## License

MIT
