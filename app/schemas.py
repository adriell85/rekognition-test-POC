from pydantic import BaseModel, Field
from typing import Optional

class CompareFacesRequest(BaseModel):
    source_image_base64: str = Field(..., description="Imagem base64 (JPEG/PNG)")
    target_image_base64: str = Field(..., description="Imagem base64 (JPEG/PNG)")
    similarity_threshold: float = Field(80.0, ge=0, le=100)

class CompareFacesResponse(BaseModel):
    matches: list[dict]
    unmatched: bool = False

class CreateCollectionRequest(BaseModel):
    collection_id: str

class IndexFaceRequest(BaseModel):
    collection_id: Optional[str] = None
    image_base64: str
    external_id: str

class SearchByImageRequest(BaseModel):
    collection_id: Optional[str] = None
    image_base64: str
    max_faces: int = 5
    face_match_threshold: float = Field(85.0, ge=0, le=100)

class LivenessSessionCreateRequest(BaseModel):
    client_request_token: Optional[str] = None

class LivenessSessionCreateResponse(BaseModel):
    session_id: str
    session_arn: str

class LivenessSessionResultResponse(BaseModel):
    status: str
    confidence: float | None = None
    passed: bool
