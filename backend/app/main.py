from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.routes import health, recordings, transcribe

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Pronunciation & Accent Coaching for Indian English",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["Health"])
app.include_router(recordings.router, prefix=settings.API_PREFIX, tags=["Recordings"])
app.include_router(transcribe.router, prefix=settings.API_PREFIX, tags=["Transcription"])