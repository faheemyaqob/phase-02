# Evolution of Todo — Phase II

This repository contains Phase II of the "Evolution of Todo" project: a multi-user full-stack Todo web app with JWT auth, FastAPI backend (SQLModel), Neon Postgres support, and a Next.js + TypeScript + Tailwind frontend.

Quick local run

- Backend:

```bash
cd hackathon-todo/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export JWT_SECRET=change-me
# optional: export NEON_DATABASE_URL="postgresql+asyncpg://..."
uvicorn app.main:app --reload --port 8000
```

- Frontend:

```bash
cd hackathon-todo/frontend
npm install
npm run dev
```

Running tests

```bash
cd hackathon-todo
pip install -r backend/requirements.txt
pytest -q backend
```

Neon Postgres setup

1. Create a Neon project and database. Obtain the connection string (asyncpg compatible). Set `NEON_DATABASE_URL` in backend `.env` or environment.
2. Run the provided SQL init script:

```bash
psql "$NEON_DATABASE_URL" -f backend/sql/init.sql
```

Better Auth (JWT mode) setup (overview)

- Configure Better Auth to issue JWTs signed with the same secret or provide public key to the backend.
- Backend expects `Authorization: Bearer <token>` and verifies `sub` claim as the user id.
- Token expiry should be configured to a reasonable duration (default 1 hour).

Environment variables
- `JWT_SECRET` (required)
- `JWT_ALGORITHM` (default: HS256)
- `NEON_DATABASE_URL` (optional; overrides `DATABASE_URL`)
- `DATABASE_URL` (fallback, default: sqlite dev DB)
- `NEXT_PUBLIC_BACKEND_URL` (frontend)

Spec and architecture

All specs and design docs live in `hackathon-todo/specs/` and must be followed strictly.
