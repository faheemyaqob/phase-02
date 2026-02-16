# REST API Endpoints (Contract)

All endpoints are under `/api/{user_id}/tasks` and require `Authorization: Bearer <token>`.

Common Errors:
- 401 Unauthorized: missing/invalid/expired token
- 403 Forbidden: token `sub` does not match path `user_id`
- 404 Not Found: resource missing
- 400 Bad Request: validation errors

Endpoints:

GET /api/{user_id}/tasks
- Description: List tasks for `user_id`.
- Auth: required.
- Query: `?limit=50&offset=0`
- Response 200: JSON array of tasks.

POST /api/{user_id}/tasks
- Description: Create a new task for `user_id`.
- Body: {"title": string, "description": string?}
- Response 201: created task JSON.

GET /api/{user_id}/tasks/{id}
- Description: Get specific task.
- Response 200: task JSON, 404 if not found.

PUT /api/{user_id}/tasks/{id}
- Description: Replace/update task fields.
- Body: {"title": string, "description": string?, "completed": boolean?}
- Response 200: updated task JSON.

DELETE /api/{user_id}/tasks/{id}
- Description: Delete task.
- Response 204: no content.

PATCH /api/{user_id}/tasks/{id}/complete
- Description: Toggle or set `completed` state. Accepts {"completed": boolean}.
- Response 200: updated task JSON.

Security rules per endpoint:
- Verify JWT, ensure `sub` == `user_id` before performing any DB operation.
- All responses must not leak other users' data.
