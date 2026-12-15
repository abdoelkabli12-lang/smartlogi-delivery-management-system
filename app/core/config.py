from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings (BaseSettings) :
  APP_NAME: str
  APP_ENV: str
  DATABASE_URL: str
  LLM_API_URL: str
  LLM_API_KEY: str
  DEBUG: bool
  model_config = SettingsConfigDict(
    env_file=".env",
    env_file_encoding="utf-8",
    case_sensitive=False,
    extra="ignore"
  )
  
settings = Settings()