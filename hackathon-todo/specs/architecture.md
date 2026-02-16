# Architecture Spec

## Overview
- Monorepo: `frontend/`, `backend/`, `specs/` (this folder)
- Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS, client-side auth integration with Better Auth in JWT mode.
- Backend: FastAPI with SQLModel, dependency injection, and modular routers. JWT verification middleware enforces authentication and user isolation.
- Database: Neon serverless PostgreSQL; `users` managed by Better Auth, `tasks` owned by this app.

## Frontend Architecture
- App Router layout with `app/layout.tsx` and route groups.
- Pages: `/auth/*`, `/[user_id]/tasks`, task detail/edit UI.
- Components: `TaskList`, `TaskItem`, `TaskForm`, `Nav`, `AuthProvider`.
- Data access via an API client wrapper that attaches `Authorization: Bearer <token>` header.
- Token storage: `httpOnly` cookie is preferred when using a backend session; since Better Auth returns JWT to client, store in `secure` sameSite cookie where possible, else in `localStorage` with clear security notes.

## Backend Architecture
- FastAPI app with `routers/tasks.py` mounted under `/api` prefix.
- SQLModel models for `Task` and pydantic schemas for request/response DTOs.
- Dependency injection: DB session (`async_session`), current user extractor (verifies JWT), settings via `pydantic.BaseSettings`.
- JWT verification middleware/fast dependency: verifies signature, expiry, and `sub` (user id).

## Auth Flow
- User authenticates via Better Auth (frontend directs user to Better Auth flow). Better Auth returns a JWT (JWT mode).
- Frontend stores the JWT and attaches it to all API requests in `Authorization: Bearer <token>` header.
- Backend receives requests, validates JWT signature and `sub` claim, and makes `current_user` available to route handlers.
- All routes require `current_user` and enforce that `user_id` path parameter == `current_user.id`.

## JWT Flow
- Header: `Authorization: Bearer <token>`
- Token format: standard JWT (HS256) signed with shared secret (or RS256 with public key) — specs assume HS256 via shared secret env var `JWT_SECRET`.
- Claims: `sub` (user id), `iat`, `exp`, `iss` (optional), `aud` (optional).
- Verification: signature, `exp` not expired, `sub` present.

## DB Schema (high level)
- `users`: managed externally by Better Auth (store `user_id` as text/UUID in `Task.user_id` FK).
- `tasks`:
  - `id` (UUID, PK)
  - `user_id` (text, indexed, FK to Better Auth user id)
  - `title` (text, required)
  - `description` (text, optional)
  - `completed` (boolean, default false)
  - `created_at` (timestamptz, default now())
  - `updated_at` (timestamptz, default now(), updated on modification)

Indexes:
- `idx_tasks_user_id (user_id)` for fast per-user queries
- `idx_tasks_user_created (user_id, created_at)` for listing ordering

## Request lifecycle
1. Frontend sends HTTP request with `Authorization` header.
2. API gateway / backend receives request.
3. JWT middleware runs: parse header -> verify token signature & expiry -> extract `sub` as `current_user.id`.
4. Route dependency checks path `user_id` matches `current_user.id` (if path param provided).
5. DB session dependency is injected; operations executed within transaction.
6. Response returned (200/201/204) or error (401/403/404/400/500).

## Error handling
- Missing token -> 401 Unauthorized (JSON: {"detail":"Missing authorization token"})
- Invalid signature / expired -> 401 Unauthorized (JSON: {"detail":"Invalid or expired token"})
- Mismatched user -> 403 Forbidden (JSON: {"detail":"User id mismatch"})
- Resource not found -> 404 Not Found (JSON: {"detail":"Task not found"})
- Validation error -> 400 Bad Request with details.
- Internal server errors -> 500 with minimal info.

## Environment variables
- `JWT_SECRET` - shared secret for HS256 JWT verification
- `JWT_ALGORITHM` - e.g., HS256
- `JWT_AUDIENCE` (optional)
- `NEON_DATABASE_URL` - full connection URL for Neon Postgres
- `DATABASE_MAX_CONNECTIONS` (optional)
- `BACKEND_HOST` / `BACKEND_PORT`
- `FRONTEND_URL` - allowed origin
- `NODE_ENV` / `ENV`

## Security and Operational Notes
- Never trust `user_id` in URL without verifying token `sub`.
- All write operations must check ownership before applying changes.
- Rotate `JWT_SECRET` via proper Key Rotation strategy with short-lived tokens on client.
- Use TLS for all network traffic; prefer storing tokens in secure cookies for production.
