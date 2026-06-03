from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Mission Labs Member Analytics API"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://missionlabs:missionlabs@localhost:5432/mission_labs_analytics"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
