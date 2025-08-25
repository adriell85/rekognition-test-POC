from fastapi import APIRouter, HTTPException
from ..schemas import CompareFacesRequest, CompareFacesResponse
from ..aws_client import rekognition_client
from ..utils.images import b64_to_bytes

router = APIRouter(prefix="/compare", tags=["compare"])

@router.post("", response_model=CompareFacesResponse)
def compare_faces(payload: CompareFacesRequest):
    rek = rekognition_client()
    try:
        source = b64_to_bytes(payload.source_image_base64)
        target = b64_to_bytes(payload.target_image_base64)

        resp = rek.compare_faces(
            SourceImage={"Bytes": source},
            TargetImage={"Bytes": target},
            SimilarityThreshold=payload.similarity_threshold
        )
        matches = [
            {
                "similarity": m["Similarity"],
                "bbox": m["Face"]["BoundingBox"]
            }
            for m in resp.get("FaceMatches", [])
        ]
        return CompareFacesResponse(matches=matches, unmatched=(len(matches) == 0))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
