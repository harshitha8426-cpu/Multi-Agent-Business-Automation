from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Multi-Agent Business Workflow Automation"
    environment: str = "development"
    secret_key: str = "replace-this-secret-before-deploying"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/automation"
    redis_url: str = "redis://localhost:6379/0"
    frontend_origin: str = "http://localhost:5173"
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
