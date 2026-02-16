# Implementation Plan — Evolution of Todo Phase II

## Objective
Implement Phase II according to the specs in this repo: multi-user full-stack Todo app with JWT auth, Neon Postgres, FastAPI backend (SQLModel), Next.js frontend (App Router + TypeScript + Tailwind), and Better Auth (JWT mode).

## High-level Milestones
1. Backend scaffold, models, JWT middleware, routes (API contract exactness)
2. Neon DB integration and migrations
3. Frontend scaffold, Better Auth integration, API client
4. Implement pages & components
5. End-to-end validation and security testing
6. README + deployment docs

## Deliverables per milestone
- Backend: working FastAPI app exposing required endpoints; tests for auth and user isolation
- Frontend: Next.js app with login flow, task pages, and API client
- Docs: `README.md`, `.env` template, CLAUDE notes, Neon and Better Auth setup

## Backend Tasks (detailed)
1. Scaffold project
   - Create `backend/pyproject.toml` or `requirements.txt` (FastAPI, SQLModel, asyncpg, python-jose, pydantic)
   - Create `backend/app/main.py` and `backend/app/core/config.py` (BaseSettings reading envs)
2. Database layer
   - Implement `backend/app/db/session.py` using `sqlmodel.ext.asyncio` sessions
   - Add migration note (use Alembic with SQLModel or simple SQL init scripts)
3. Models & Schemas
   - `models.py`: SQLModel `Task` table per DB spec
   - `schemas.py`: Pydantic request/response DTOs
4. Auth dependency / JWT middleware
   - `auth.py`: `verify_jwt(token)` using `python-jose` HS256, raise HTTPException(401) for missing/invalid
   - `deps.py`: `get_current_user` dependency that extracts `sub` -> `User` (lightweight dict)
   - Enforce header format `Authorization: Bearer <token>` and `JWT_SECRET`/`JWT_ALGORITHM` env usage
5. Routers / API
   - `routers/tasks.py` implementing exact contract:
     - GET /api/{user_id}/tasks
     - POST /api/{user_id}/tasks
     - GET /api/{user_id}/tasks/{id}
     - PUT /api/{user_id}/tasks/{id}
     - DELETE /api/{user_id}/tasks/{id}
     - PATCH /api/{user_id}/tasks/{id}/complete
   - Each handler must call `get_current_user`, verify `current_user.id == path user_id`, and operate only on tasks filtered by `user_id`.
6. Tests
   - Unit tests for JWT verification, ownership checks, and each endpoint (use `httpx.AsyncClient` + FastAPI test client)
7. CI
   - Add GitHub Actions workflow to run lint, tests, and optionally build container image

## Frontend Tasks (detailed)
1. Scaffold project
   - `frontend/` Next.js 16+ app initialized with TypeScript and Tailwind
   - `package.json` scripts: `dev`, `build`, `start`, `lint`
2. Auth integration (Better Auth)
   - Implement `AuthProvider` and `useAuth()` hook to orchestrate login and capture JWT
   - Token storage: use `secure` sameSite cookie where possible; fallback `localStorage` with clear security caveat in docs
   - On login success, redirect to `/[user_id]/tasks`
3. API client
   - `lib/api.ts`: wrapper around `fetch` that injects `Authorization: Bearer <token>` and handles 401/403 global flows
4. Pages & Components
   - `/app/[user_id]/tasks/page.tsx` — TaskList page (calls GET)
   - `/app/[user_id]/tasks/[id]/page.tsx` — Task detail/edit
   - Components: `TaskList`, `TaskItem`, `TaskForm`, `Nav`, `Toast` for errors
   - Client-side validation per UI spec
5. Security checks
   - On page load, verify token present and `sub` matches `user_id` param. If mismatch, clear auth and redirect to `/auth/login`.
6. Tests
   - Basic integration tests for API client and critical flows (optional Playwright/Cypress)

## DB / Neon Tasks
- Provide SQL init script to create `tasks` table and indexes (as in DB spec)
- Document `NEON_DATABASE_URL` setup in README
- If using migrations, include Alembic config and initial migration

## Environment & Secrets
- Required env vars (backend): `NEON_DATABASE_URL`, `JWT_SECRET`, `JWT_ALGORITHM` (HS256), `JWT_EXPIRY_SECONDS`, `BACKEND_HOST`, `BACKEND_PORT`
- Frontend: `NEXT_PUBLIC_BACKEND_URL`, `NEXT_PUBLIC_BETTER_AUTH_CLIENT_ID` (if applicable)

## Security and Verification Tasks
- Implement and test the following cases:
  - Missing token -> 401
  - Invalid token signature -> 401
  - Expired token -> 401
  - `user_id` path mismatch -> 403
  - User A cannot access User B tasks (E2E test)

## Validation & Acceptance Tests
- End-to-end: run server + frontend locally, create two users (or simulate tokens with different `sub`), and verify isolation and CRUD operations
- Token expiry test: create token with short expiry and confirm backend rejects after expiry

## CI / Deployment
- Add `backend/Dockerfile` and `frontend/Dockerfile` for containerized deployment
- Provide `docker-compose` development example (optional)
- Document Neon deployment steps and environment var management

## Timeline & Order of Work
1. Backend scaffold + JWT dependency + DB model (2 days)
2. Implement endpoints + unit tests (2 days)
3. Neon integration + migrations (1 day)
4. Frontend scaffold + auth flow + API client (2 days)
5. Implement pages/components + styling (2 days)
6. Integration tests, docs, and polish (1-2 days)

## Notes / Constraints
- Must not trust `user_id` path param; always compare with JWT `sub`.
- Use `SQLModel` and dependency injection per spec.
- Keep API contract exact to `specs/api/rest-endpoints.md`.

## Next immediate actions (this sprint)
- Create backend scaffold files and CI workflow (start work item id 9)
- Create frontend scaffold with Next.js and Tailwind (start work item id 13)

