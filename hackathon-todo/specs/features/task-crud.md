# Feature: Task CRUD

## Summary
Allow authenticated users to create, read, update, delete, and mark complete tasks.

## User Stories
- As a user, I can create a new task so I remember work.
- As a user, I can view my tasks so I see my todo list.
- As a user, I can update task title/description.
- As a user, I can delete a task.
- As a user, I can toggle a task complete.

## Acceptance Criteria
- All operations require authentication and are scoped by user.
- Creating returns 201 with created resource.
- Listing returns only tasks belonging to the authenticated user.
- Update returns 200 with updated resource; delete returns 204.
- Mark complete via PATCH returns 200 with updated `completed` status.

## Edge Cases
- Attempting to access another user's task -> 403 Forbidden.
- Update with empty title -> 400 Bad Request.
- Deleting a non-existing id -> 404 Not Found.
- Concurrent updates -> optimistic locking is optional; at minimum last-write-wins.

## Validation Rules
- `title`: non-empty, max 255 chars
- `description`: optional, max 2000 chars
- `completed`: boolean

## Security Rules
- Enforce JWT verification and `sub` == `user_id` path param.
- Parameterize DB queries to prevent injection.
- Do not return internal error details to clients.
