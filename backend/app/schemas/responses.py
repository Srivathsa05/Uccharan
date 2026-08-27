from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class HealthResponse(BaseModel):
    status: str


class RootResponse(BaseModel):
    application: str
    status: str
    version: str


class RecordingResponse(BaseModel):
    id: str
    filename: str
    path: str
    file_type: str
    file_size: int
    status: str
    created_at: Optional[datetime] = None


class RecordingMetadata(BaseModel):
    id: str
    filename: str
    file_type: str
    file_size: int
    created_at: datetime


class ErrorResponse(BaseModel):
    detail: str


class TranscriptSegment(BaseModel):
    id: int
    start: float
    end: float
    text: str


class TranscriptionResponse(BaseModel):
    recording_id: str
    text: str
    language: str
    segments: List[TranscriptSegment]
    model: str
    device: str