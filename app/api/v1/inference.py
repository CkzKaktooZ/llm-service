from fastapi import APIRouter, Depends, HTTPException
from app.models.schemas import GenerateRequest, GenerateResponse
from app.services.llm_service import get_llm_engine, LLMEngine

router = APIRouter()

@router.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest, engine: LLMEngine = Depends(get_llm_engine)):
    try:
        result = engine.generate(request.text, request.max_new_tokens)
        return GenerateResponse(generated_text=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))