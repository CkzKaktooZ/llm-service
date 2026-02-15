from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging

from app.api.router import api_router
from app.core import config
from app.services.llm_service import get_llm_engine

logger = logging.getLogger(__name__)

# --- The Modern Lifespan Handler ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Load the model
    logger.info("Startup: Loading LLM Engine...")
    get_llm_engine()
    yield
    # Shutdown: Clean up resources (if you had a DB connection, you'd close it here)
    logger.info("Shutdown: Clearing resources...")

# Pass the lifespan to the app
app = FastAPI(
    title=config.PROJECT_NAME, 
    version=config.VERSION,
    lifespan=lifespan
)

# Global Error Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"error": "Internal Server Error", "detail": "An unexpected error occurred."}
    )

app.include_router(api_router, prefix="/api/v1")

@app.get("/health", tags=["Monitoring"])
async def health():
    return {"status": "healthy", "version": config.VERSION}