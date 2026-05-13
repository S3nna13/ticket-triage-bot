"""Configuration."""
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ANTHROPIC_API_KEY: str
    MODEL: str = "claude-sonnet-4-20250514"
    MAX_TOKENS: int = 1024
    class Config:
        env_file = ".env"

settings = Settings()
