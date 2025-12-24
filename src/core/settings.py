from pathlib import Path
from typing import Optional, Literal
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    # Implement your settings here
    # MAX_CONCURRENT_REQUESTS: int
    # AZURE_OPENAI_ENDPOINT: str
    # AZURE_OPENAI_API_KEY: str
    # AZURE_OPENAI_API_VERSION: str
    # AZURE_OPENAI_DEPLOYMENT: str
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = Field(default="INFO")

    # AZURE_STORAGE_CONNECTION_STRING: str

    APP_NAME: str = Field(default="Name of Your Application")
    APP_VERSION: str = Field(default="1.0.0")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True
    )

APP_SETTINGS = Settings()
