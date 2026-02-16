import os
import pytest
from httpx import AsyncClient
from jose import jwt
from datetime import datetime, timedelta


os.environ.setdefault("JWT_SECRET", "testsecret")
os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:///./test.db")


@pytest.mark.asyncio
async def test_missing_token_returns_401():
    from app.main import app
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/api/someuser/tasks")
        assert r.status_code == 401


@pytest.mark.asyncio
async def test_invalid_token_returns_401():
    from app.main import app
    headers = {"Authorization": "Bearer invalid.token.here"}
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/api/someuser/tasks", headers=headers)
        assert r.status_code == 401


@pytest.mark.asyncio
async def test_user_mismatch_returns_403():
    from app.main import app
    secret = os.environ["JWT_SECRET"]
    token = jwt.encode({"sub": "userA", "exp": datetime.utcnow() + timedelta(hours=1)}, secret, algorithm="HS256")
    headers = {"Authorization": f"Bearer {token}"}
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/api/userB/tasks", headers=headers)
        assert r.status_code == 403
