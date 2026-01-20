from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "Retail Analytics Platform"
    API_V1_STR: str = "/api/v1"

    # DB connection string example (local postgres / azure / mssql etc)
    SQLALCHEMY_DATABASE_URI: str = Field(..., validation_alias="SQLALCHEMY_DATABASE_URI")

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    class Config:
        env_file = ".env"


settings = Settings()
