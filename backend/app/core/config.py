from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    secret_key: str = "development-only-change-me"
    database_url: str = "sqlite:///./ai_interviewer.db"
    private_storage_dir: str = "./storage/resumes"
    groq_api_key: str = ""
    groq_model: str = "llama-3.3-70b-versatile"
    beyond_presence_api_key: str = ""
    max_upload_mb: int = 10
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def max_upload_bytes(self) -> int:
        return self.max_upload_mb * 1024 * 1024

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def storage_path(self) -> Path:
        path = Path(self.private_storage_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path


settings = Settings()
