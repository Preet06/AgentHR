from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    # App Settings
    APP_NAME: str = "AgentHR API"
    DEBUG: bool = False
    
    # Azure Settings
    AZURE_POSTGRES_USER: str = "admin"
    AZURE_POSTGRES_PASSWORD: str = "password"
    AZURE_POSTGRES_HOST: str = "localhost"
    AZURE_POSTGRES_PORT: int = 5432
    AZURE_POSTGRES_DB: str = "agenthr"
    
    @property
    def DATABASE_URL(self) -> str:
        # Constructing an async database URL for asyncpg
        return f"postgresql+asyncpg://{self.AZURE_POSTGRES_USER}:{self.AZURE_POSTGRES_PASSWORD}@{self.AZURE_POSTGRES_HOST}:{self.AZURE_POSTGRES_PORT}/{self.AZURE_POSTGRES_DB}"

    # Telephony Settings (Placeholders for now)
    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_PHONE_NUMBER: str = ""

    model_config = SettingsConfigDict(env_file=".env")

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()
