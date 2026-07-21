# RedSpectre AI

An AI-assisted workspace for **authorised** security assessments. RedSpectre organises
reconnaissance data, analyses findings with a language model, visualises attack surface,
and produces professional assessment reports.

> **Scope.** This tool is decision support and documentation only. It does not exploit
> targets and does not automate attacks. Use it only against systems you have written
> permission to test.

## Stack

| Layer    | Technology                                                       |
| -------- | ---------------------------------------------------------------- |
| Backend  | Python 3.12, FastAPI, SQLAlchemy 2.0, Alembic, Pydantic v2        |
| Frontend | React 18, TypeScript, Vite, Tailwind CSS, TanStack Query          |
| Database | PostgreSQL 16 (SQLite supported for quick local runs)             |
| AI       | Provider abstraction over Ollama and the OpenAI API               |

## Prerequisites

- Windows 11
- Python 3.12+
- Node.js 20+
- Docker Desktop (for PostgreSQL) — optional if using SQLite
- Git

## Setup

### 1. Database

```powershell
docker compose up -d db
```

To use SQLite instead, set `DATABASE_URL=sqlite:///./redspectre.db` in `backend/.env`.

### 2. Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
Copy-Item .env.example .env
alembic upgrade head
uvicorn app.main:app --reload
```

API: <http://127.0.0.1:8000> · Docs: <http://127.0.0.1:8000/docs>

### 3. Frontend

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

UI: <http://localhost:5173>

## Testing

```powershell
cd backend
pytest --cov=app
ruff check .
mypy app
```

## Architecture

Strict one-way layering on the backend: `api` → `services` → `models`/`database`.
Routes handle HTTP only; services hold all behaviour and never import FastAPI, which
keeps them callable from tests and from the background job system introduced in
Milestone 3.

Design decisions worth noting:

- **Sync SQLAlchemy.** FastAPI runs `def` endpoints in a threadpool, so sync database
  access does not block the event loop. Async ORM complexity was not justified for a
  single-user application whose concurrency requirement lives in the job queue.
- **UUID primary keys.** Identifiers appear in URLs and exported reports; sequential
  integers would leak record counts.
- **Explicit constraint naming convention.** Guarantees Alembic can drop and alter
  constraints it did not create.
- **One error envelope.** Every failure returns `{ error: { code, message, details } }`,
  so the frontend needs a single error-handling path.

## Roadmap

- [x] M1 — Foundation, configuration, migrations, CI, end-to-end health slice
- [ ] M2 — Local authentication, assessments, targets, scope authorisation records
- [ ] M3 — Background job system, reconnaissance collectors, normalised findings
- [ ] M4 — AI provider abstraction, structured analysis, caching, cost tracking
- [ ] M5 — Attack surface graph, dashboard statistics
- [ ] M6 — MITRE ATT&CK mapping, notes, evidence, PDF reports
- [ ] M7 — Test coverage, performance, documentation, polish

## Licence

For educational and authorised testing use.