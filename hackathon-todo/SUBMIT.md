Submission checklist — Evolution of Todo Phase II

This project implements Phase II per the Spec-Kit Plus docs.

Files of interest:
- Specs: specs/
- Backend: backend/ (FastAPI, SQLModel, JWT deps, Alembic migrations)
- Frontend: frontend/ (Next.js App Router, TypeScript, Tailwind)

Quick verification steps:
1. Start local services using Docker Compose:

```bash
docker-compose up --build
```

2. Backend available at `http://localhost:8000` and frontend at `http://localhost:3000`.
3. Run backend tests locally:

```bash
pip install -r backend/requirements.txt
pytest -q backend
```

Notes:
- JWT handling: backend expects `Authorization: Bearer <token>` and verifies `sub` claim.
- Use Neon/Postgres in production — see `backend/sql/init.sql` and `backend/migrations/README.md`.
