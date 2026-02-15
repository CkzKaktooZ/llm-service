from pydantic import BaseModel, Field
from typing import List

class GenerateRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1024, examples=["Once upon a time"])
    max_new_tokens: int = Field(default=20, ge=1, le=200, description="Tokens to generate")

class GenerateResponse(BaseModel):
    generated_text: str

class EncodeRequest(BaseModel):
    text: str

class EncodeResponse(BaseModel):
    tokens: List[int]
    length: int

class DecodeRequest(BaseModel):
    tokens: List[int]

class DecodeResponse(BaseModel):
    text: str