# app/config.py
import os
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    aws_region: str = Field(default=os.getenv("AWS_REGION", "us-east-1"))
    aws_access_key_id: str | None = Field(default=os.getenv("AWS_ACCESS_KEY_ID"))
    aws_secret_access_key: str | None = Field(default=os.getenv("AWS_SECRET_ACCESS_KEY"))
    default_collection_id: str = Field(default=os.getenv("REK_COLLECTION_ID", "faces-dev"))
    cors_origins: str = Field(default=os.getenv("CORS_ORIGINS", "*"))

settings = Settings()
