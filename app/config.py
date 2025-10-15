from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@db:5432/favbooks"
    REDIS_URL: str = "redis://redis:6379/0"
    BRASILAPI_URL: str = "https://brasilapi.com.br/api/isbn/v1"
    SECRET_KEY: str = "change-me-for-prod"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"

settings = Settings()
