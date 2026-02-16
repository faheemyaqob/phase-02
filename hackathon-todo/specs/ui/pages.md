# UI Pages Spec

- `/auth/login` — redirects to Better Auth; receives JWT and stores it.
- `/[user_id]/tasks` — main dashboard listing tasks, create button, filters.
- `/[user_id]/tasks/new` — create task page/modal.
- `/[user_id]/tasks/[id]` — view/edit task.

Routing rules:
- On route entry, verify token and `sub` matches `user_id`. If mismatch, redirect to `/auth/login`.
- Pages should be responsive and keyboard accessible.
