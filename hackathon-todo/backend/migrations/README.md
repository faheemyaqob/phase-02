Migrations and Neon

Options to set up the database schema:

1) Quick start (recommended for this repo): run the provided SQL init script against your Neon/Postgres database:

```bash
psql "$NEON_DATABASE_URL" -f backend/sql/init.sql
```


2) Using Alembic with SQLModel (optional):
- Install alembic: `pip install alembic` (also provided in `backend/requirements.txt`).
- The repository includes an Alembic setup under `backend/alembic` and an initial migration `0001_create_tasks.py`.
- Configure `backend/alembic.ini` or set `NEON_DATABASE_URL` in your environment. Example:

```bash
export NEON_DATABASE_URL="postgresql+asyncpg://user:pass@host:port/dbname"
alembic -c backend/alembic.ini upgrade head
```

Notes:
- Alembic uses the `app.models` SQLModel metadata to autogenerate migrations when configured; this setup includes a hand-authored initial migration matching `backend/sql/init.sql`.
- If your Neon database does not allow `pgcrypto`, change the UUID default to server-side generation in your app or remove the extension call.


Notes:
- The project includes `backend/sql/init.sql` which creates the `tasks` table and indexes.
- `pgcrypto` extension is used for `gen_random_uuid()`; ensure your Neon DB allows extensions or adapt the UUID default.
