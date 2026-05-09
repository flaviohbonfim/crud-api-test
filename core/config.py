from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./users.db"
    PROJECT_NAME: str = "User CRUD API"

    class Config:
        env_file = ".env"

settings = Settings()
