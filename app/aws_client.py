import boto3
from .config import settings

def rekognition_client():
    # Usa credenciais do ambiente (~/.aws/credentials ou variáveis)
    session = boto3.Session(
        aws_access_key_id=settings.aws_access_key_id,
        aws_secret_access_key=settings.aws_secret_access_key,
        region_name=settings.aws_region,
    )
    return session.client("rekognition")
