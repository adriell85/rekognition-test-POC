from fastapi import APIRouter, HTTPException, Query
from ..schemas import LivenessSessionCreateRequest, LivenessSessionCreateResponse, LivenessSessionResultResponse
from ..aws_client import rekognition_client

router = APIRouter(prefix="/liveness", tags=["liveness"])

@router.post("/session", response_model=LivenessSessionCreateResponse)
def create_session(payload: LivenessSessionCreateRequest):
    rek = rekognition_client()
    try:
        resp = rek.create_face_liveness_session(
            ClientRequestToken=payload.client_request_token or None,
            Settings={"AuditImagesLimit": 0}
        )
        return LivenessSessionCreateResponse(session_id=resp["SessionId"], session_arn=resp["SessionArn"])
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/result", response_model=LivenessSessionResultResponse)
def get_result(session_id: str = Query(...)):
    rek = rekognition_client()
    try:
        res = rek.get_face_liveness_session_results(SessionId=session_id)
        status = res.get("Status", "UNKNOWN")
        conf = res.get("Confidence")
        passed = status == "SUCCEEDED" and (conf or 0) >= 0.9
        return LivenessSessionResultResponse(status=status, confidence=conf, passed=passed)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
