# Backend — Evolution of Todo

Run locally:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```


Environment variables (see `app/core/config.py`):
- `JWT_SECRET` (required)
- `DATABASE_URL` (defaults to sqlite dev DB)
- `NEON_DATABASE_URL` (if using Neon Postgres; when set it overrides `DATABASE_URL`)

Neon setup notes:
- Create a Neon database and set `NEON_DATABASE_URL` to the provided async connection string.
- Run the SQL init script to create the `tasks` table and indexes:

```bash
psql "$NEON_DATABASE_URL" -f backend/sql/init.sql
```


The API routes are mounted under `/api/{user_id}/tasks` and require `Authorization: Bearer <token>`.
