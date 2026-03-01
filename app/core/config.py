from pydantic_settings import BaseSettings
from pydantic import ConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str  # postgres://postgres:User1810@db:5432/ticket_db
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    redis_url :str= "redis://redis:6379"
    kafka_bootstrap_servers: str = "kafka:9092"

    model_config = ConfigDict(
        extra="allow",
        env_file=".env.docker",
        env_file_encoding="utf-8")

    

settings = Settings()