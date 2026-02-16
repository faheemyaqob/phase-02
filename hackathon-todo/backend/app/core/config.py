from pydantic import BaseSettings


class Settings(BaseSettings):
    # Prefer Neon-provided DATABASE URL if present
    NEON_DATABASE_URL: Optional[str] = None
    DATABASE_URL: str = "sqlite+aiosqlite:///./dev.db"
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRY_SECONDS: int = 3600
    BACKEND_HOST: str = "127.0.0.1"
    BACKEND_PORT: int = 8000

    class Config:
        env_file = ".env"


settings = Settings()
# If NEON_DATABASE_URL is provided, override DATABASE_URL
if settings.NEON_DATABASE_URL:
    settings.DATABASE_URL = settings.NEON_DATABASE_URL

