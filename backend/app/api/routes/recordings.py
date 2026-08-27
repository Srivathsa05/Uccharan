from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List

from app.schemas.responses import RecordingResponse, RecordingMetadata, ErrorResponse
from app.services.audio_service import audio_service

router = APIRouter()


@router.post(
    "/recordings",
    response_model=RecordingResponse,
    responses={
        400: {"model": ErrorResponse},
        413: {"model": ErrorResponse},
        415: {"model": ErrorResponse},
    },
    summary="Upload a recording",
    description="Upload an audio recording file.",
)
async def upload_recording(file: UploadFile = File(...)):
    """Upload an audio recording."""
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    try:
        recording_id, filename, file_size, file_path = await audio_service.save_recording(file)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save recording: {str(e)}")
    
    return RecordingResponse(
        id=recording_id,
        filename=filename,
        path=f"recordings/{filename}",
        file_type=file.filename.split(".")[-1] if "." in file.filename else "unknown",
        file_size=file_size,
        status="uploaded",
    )


@router.get(
    "/recordings/{recording_id}",
    response_model=RecordingMetadata,
    responses={
        404: {"model": ErrorResponse},
    },
    summary="Get recording metadata",
    description="Get metadata for a specific recording.",
)
async def get_recording(recording_id: str):
    """Get recording metadata."""
    metadata = audio_service.get_recording_metadata(recording_id)
    if not metadata:
        raise HTTPException(status_code=404, detail="Recording not found")
    
    return RecordingMetadata(**metadata)


@router.delete(
    "/recordings/{recording_id}",
    responses={
        404: {"model": ErrorResponse},
    },
    summary="Delete a recording",
    description="Delete a specific recording.",
)
async def delete_recording(recording_id: str):
    """Delete a recording."""
    if not audio_service.delete_recording(recording_id):
        raise HTTPException(status_code=404, detail="Recording not found")
    
    return {"status": "deleted"}