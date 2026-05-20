from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./item.db"
    DEBUG: bool = False
    model_config = {"env_file": ".env", "extra": "ignore"}

settings = Settings()