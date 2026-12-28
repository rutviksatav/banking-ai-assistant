from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "banking-ai-assistant"
    app_version: str = "0.1.0"
    environment: str = "development"
    api_v1_prefix: str = "/api/v1"

    database_url: str = ""

    groq_api_key: str = ""
    groq_model_id: str = "openai/gpt-oss-20b"

    banking_api_url: str = "http://127.0.0.1:8000/api/v1"
    accounts_mcp_url: str = "http://127.0.0.1:8001/mcp"

    jwt_secret_key: str = ""
    jwt_issuer: str = "banking-ai-assistant"
    jwt_audience: str = "banking-api"
    access_token_expire_minutes: int = Field(default=15, gt=0)


settings = Settings()
