from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://insoc:change_me@db:5432/insoc"
    jwt_secret: str = "change_me"
    jwt_expire_minutes: int = 60


settings = Settings()
