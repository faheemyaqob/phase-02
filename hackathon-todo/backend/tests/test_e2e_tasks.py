import os
import pytest
from httpx import AsyncClient
from jose import jwt
from datetime import datetime, timedelta


os.environ.setdefault("JWT_SECRET", "testsecret")
os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:///./test.db")


@pytest.mark.asyncio
async def test_user_isolation_and_crud():
    from app.main import app

    secret = os.environ["JWT_SECRET"]
    now = datetime.utcnow()
    token_a = jwt.encode({"sub": "userA", "exp": now + timedelta(hours=1)}, secret, algorithm="HS256")
    token_b = jwt.encode({"sub": "userB", "exp": now + timedelta(hours=1)}, secret, algorithm="HS256")

    async with AsyncClient(app=app, base_url="http://test") as ac:
        # userA creates a task
        r = await ac.post("/api/userA/tasks", headers={"Authorization": f"Bearer {token_a}"}, json={"title": "Task A1"})
        assert r.status_code == 201
        task_a = r.json()

        # userB creates a task
        r = await ac.post("/api/userB/tasks", headers={"Authorization": f"Bearer {token_b}"}, json={"title": "Task B1"})
        assert r.status_code == 201
        task_b = r.json()

        # userA can list only their tasks
        r = await ac.get("/api/userA/tasks", headers={"Authorization": f"Bearer {token_a}"})
        assert r.status_code == 200
        data = r.json()
        assert any(t["id"] == task_a["id"] for t in data)
        assert all(t["user_id"] == "userA" for t in data)

        # userB cannot access userA tasks (403)
        r = await ac.get("/api/userA/tasks", headers={"Authorization": f"Bearer {token_b}"})
        assert r.status_code == 403

        # userA cannot delete userB's task (403)
        r = await ac.delete(f"/api/userB/tasks/{task_b['id']}", headers={"Authorization": f"Bearer {token_a}"})
        assert r.status_code == 403

        # userB marks their task complete
        r = await ac.patch(f"/api/userB/tasks/{task_b['id']}/complete", headers={"Authorization": f"Bearer {token_b}"}, json={"completed": True})
        assert r.status_code == 200
        updated = r.json()
        assert updated["completed"] is True
