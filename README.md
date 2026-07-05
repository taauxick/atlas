# Atlas

**Enterprise Website Intelligence & OSINT Investigation Platform**

Atlas is a unified investigation workspace that collects, correlates, analyzes, and visualizes OSINT and technical intelligence about any website, domain, IP address, or URL.

## Architecture

```
Atlas/
├── apps/
│   ├── web/          # Next.js 15 frontend
│   └── api/          # FastAPI backend + Celery workers
├── packages/
│   ├── shared/       # Shared Zod schemas & types
│   └── database/     # Prisma schema (Supabase PostgreSQL)
└── docker-compose.yml
```

### Core Principles

- Every investigation belongs to a **Case**
- Every artifact becomes **Evidence** (timestamped + SHA256)
- Every collector is a **plugin** registered via `CollectorRegistry`
- All collection runs **asynchronously** via Celery
- Graph relationships stored in **Neo4j**
- Full-text search via **OpenSearch**

## Quick Start

### Prerequisites

- Node.js 20+
- Python 3.12+
- Docker (for Redis, Neo4j, OpenSearch)

### 1. Environment

```bash
cp .env.example .env
```

### 2. Infrastructure

```bash
docker compose up -d redis neo4j opensearch
```

### 3. Backend

```bash
cd apps/api
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn atlas.main:app --reload --port 8000
```

### 4. Frontend

```bash
cd apps/web
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000)

## Plugin Architecture

Add a new OSINT collector by implementing the `Collector` protocol:

```python
# apps/api/atlas/modules/collectors/my_collector.py
class MyCollector:
    id = "my_collector"
    name = "My Collector"
    description = "..."
    category = "infrastructure"
    version = "1.0.0"
    target_types = [TargetType.DOMAIN]

    async def collect(self, context: CollectorContext) -> CollectorResult:
        ...
```

Register in `registry.py`:

```python
registry.register(MyCollector())
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/api/v1/cases` | List cases |
| POST | `/api/v1/cases` | Create case |
| GET | `/api/v1/investigations` | List investigations |
| POST | `/api/v1/investigations` | Start investigation |
| GET | `/api/v1/investigations/{id}/evidence` | Get evidence |
| GET | `/api/v1/dashboard/stats` | Dashboard metrics |
| GET | `/api/v1/dashboard/collectors` | List collectors |

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 15, React, TypeScript, TailwindCSS, Framer Motion |
| Backend | FastAPI, Celery, Python |
| Database | Supabase PostgreSQL + Prisma |
| Graph | Neo4j |
| Search | OpenSearch |
| Cache/Queue | Redis |

## License

Proprietary — All rights reserved.
