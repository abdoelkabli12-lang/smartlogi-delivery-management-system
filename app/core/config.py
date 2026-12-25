from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings (BaseSettings) :
  APP_NAME: str
  APP_ENV: str
  DATABASE_URL: str
  LLM_API_URL: str
  LLM_API_KEY: str
  LLM_MODEL_NAME: str
  DEBUG: bool
  JWT_SECRET_KEY: SecretStr = Field(min_length=32)
  ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, gt=0)
  model_config = SettingsConfigDict(
    env_file=".env",
    env_file_encoding="utf-8",
    case_sensitive=False,
    extra="ignore"
  )
  
settings = Settings()