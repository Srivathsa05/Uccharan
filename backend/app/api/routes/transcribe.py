from fastapi import APIRouter, HTTPException

from app.schemas.responses import TranscriptionResponse, TranscriptSegment, ErrorResponse
from app.services.audio_service import audio_service
from app.services.whisper_service import whisper_service

router = APIRouter()


@router.post(
    "/transcribe/{recording_id}",
    response_model=TranscriptionResponse,
    responses={
        404: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
    },
    summary="Transcribe a recording",
    description="Run Whisper transcription on an uploaded recording.",
)
async def transcribe_recording(recording_id: str):
    """Transcribe an uploaded recording using Whisper."""
    # Find the recording
    file_path = audio_service.get_recording_path(recording_id)
    if not file_path:
        raise HTTPException(status_code=404, detail="Recording not found")

    try:
        result = whisper_service.transcribe(file_path)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Transcription failed: {str(e)}",
        )

    segments = [TranscriptSegment(**seg) for seg in result["segments"]]

    return TranscriptionResponse(
        recording_id=recording_id,
        text=result["text"],
        language=result["language"],
        segments=segments,
        model=whisper_service.model_name,
        device=whisper_service.device,
    )
