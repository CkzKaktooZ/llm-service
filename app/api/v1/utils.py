from fastapi import APIRouter, Depends
from app.models.schemas import EncodeRequest, EncodeResponse, DecodeRequest, DecodeResponse
from app.services.llm_service import get_llm_engine, LLMEngine

router = APIRouter()

@router.post("/encode", response_model=EncodeResponse)
async def encode(request: EncodeRequest, engine: LLMEngine = Depends(get_llm_engine)):
    tokens = engine.encode(request.text)
    return EncodeResponse(tokens=tokens, length=len(tokens))

@router.post("/decode", response_model=DecodeResponse)
async def decode(request: DecodeRequest, engine: LLMEngine = Depends(get_llm_engine)):
    text = engine.decode(request.tokens)
    return DecodeResponse(text=text)