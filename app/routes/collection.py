from fastapi import APIRouter, HTTPException
from ..schemas import CreateCollectionRequest, IndexFaceRequest, SearchByImageRequest
from ..aws_client import rekognition_client
from ..config import settings
from ..utils.images import b64_to_bytes

router = APIRouter(prefix="/collection", tags=["collection"])

@router.post("/create")
def create_collection(payload: CreateCollectionRequest):
    rek = rekognition_client()
    try:
        resp = rek.create_collection(CollectionId=payload.collection_id)
        return {"status": "OK", "collectionArn": resp.get("CollectionArn")}
    except rek.exceptions.ResourceAlreadyExistsException:
        return {"status": "EXISTS", "message": "Collection already exists"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/index")
def index_face(payload: IndexFaceRequest):
    rek = rekognition_client()
    collection_id = payload.collection_id or settings.default_collection_id
    try:
        img = b64_to_bytes(payload.image_base64)
        resp = rek.index_faces(
            CollectionId=collection_id,
            Image={"Bytes": img},
            ExternalImageId=payload.external_id,
            DetectionAttributes=[],
            QualityFilter="AUTO"
        )
        faces = [
            {"faceId": rec["Face"]["FaceId"], "imageId": rec["Face"]["ImageId"]}
            for rec in resp.get("FaceRecords", [])
        ]
        return {"status": "OK", "collectionId": collection_id, "faces": faces}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/search")
def search_by_image(payload: SearchByImageRequest):
    rek = rekognition_client()
    collection_id = payload.collection_id or settings.default_collection_id
    try:
        img = b64_to_bytes(payload.image_base64)
        resp = rek.search_faces_by_image(
            CollectionId=collection_id,
            Image={"Bytes": img},
            MaxFaces=payload.max_faces,
            FaceMatchThreshold=payload.face_match_threshold
        )
        results = [
            {
                "faceId": m["Face"]["FaceId"],
                "similarity": m["Similarity"],
                "externalId": m["Face"].get("ExternalImageId")
            }
            for m in resp.get("FaceMatches", [])
        ]
        return {"status": "OK", "collectionId": collection_id, "results": results}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
