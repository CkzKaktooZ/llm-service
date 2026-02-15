from fastapi import APIRouter
from app.api.v1.inference import router as inference_router
from app.api.v1.utils import router as utils_router

api_router = APIRouter()

api_router.include_router(inference_router, tags=["Inference"])
api_router.include_router(utils_router, tags=["Utilities"])