# UI Components Spec

Components:
- `AuthProvider` — manages auth flows, token storage, exposes `useAuth()` hook.
- `TaskList` — lists `TaskItem`s, handles pagination.
- `TaskItem` — shows title, description, created date, controls for edit/delete/complete.
- `TaskForm` — create/edit form with client-side validation.
- `Layout/Nav` — top nav with user profile and logout.

Behavior:
- `TaskForm` validates `title` (required, 1-255 chars) and `description` (<=2000 chars).
- `TaskItem` shows loading states for in-flight updates.
- All API errors surfaced to users as toast notifications.
