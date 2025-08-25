import os
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    aws_region: str = Field(default=os.getenv("AWS_REGION", "us-east-1"))
    aws_access_key_id: str | None = Field(default=os.getenv("AWS_ACCESS_KEY_ID"))
    aws_secret_access_key: str | None = Field(default=os.getenv("AWS_SECRET_ACCESS_KEY"))
    # coleção padrão (pode sobrescrever via payload)
    default_collection_id: str = Field(default=os.getenv("REK_COLLECTION_ID", "faces-dev"))
    # CORS
    cors_origins: str = Field(default=os.getenv("CORS_ORIGINS", "*"))
    # Liveness: não precisa bucket; o vídeo/UX é do lado cliente
settings = Settings()
