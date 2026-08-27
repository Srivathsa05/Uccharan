from fastapi import APIRouter

from app.schemas.responses import HealthResponse, RootResponse
from app.core.config import settings

router = APIRouter()


@router.get("/", response_model=RootResponse)
async def root():
    """Root endpoint with application info."""
    return RootResponse(
        application=settings.PROJECT_NAME,
        status="running",
        version=settings.VERSION,
    )


@router.get("/health", response_model=HealthResponse)
async def health():
    """Health check endpoint."""
    return HealthResponse(status="healthy")