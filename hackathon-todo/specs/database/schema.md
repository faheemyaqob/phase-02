# Database Schema

## Tables

### tasks
- `id` UUID PRIMARY KEY DEFAULT gen_random_uuid()
- `user_id` TEXT NOT NULL -- Better Auth user id
- `title` TEXT NOT NULL
- `description` TEXT
- `completed` BOOLEAN NOT NULL DEFAULT false
- `created_at` TIMESTAMPTZ NOT NULL DEFAULT now()
- `updated_at` TIMESTAMPTZ NOT NULL DEFAULT now()

Constraints & Indexes:
- `CONSTRAINT fk_user` on `user_id` referencing external `users` if desired
- `CREATE INDEX idx_tasks_user_id ON tasks(user_id);`
- `CREATE INDEX idx_tasks_user_created ON tasks(user_id, created_at DESC);`

## Notes
- Use `user_id` as text to match Better Auth's `sub` claim (UUID or string).
- `updated_at` should be updated via trigger or application logic.

## SQLModel model sketch (spec only)
- class Task(SQLModel, table=True):
    id: Optional[UUID] = Field(default_factory=uuid4, primary_key=True)
    user_id: str = Field(index=True)
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
