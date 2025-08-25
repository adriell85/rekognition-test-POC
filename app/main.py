from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes.compare import router as compare_router
from .routes.collection import router as collection_router
from .routes.liveness import router as liveness_router
from .config import settings

app = FastAPI(title="Rekognition API", version="1.0.0")

origins = [o.strip() for o in settings.cors_origins.split(",")] if settings.cors_origins else ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(compare_router)
app.include_router(collection_router)
app.include_router(liveness_router)

@app.get("/healthz")
def healthz():
    return {"status": "ok"}
