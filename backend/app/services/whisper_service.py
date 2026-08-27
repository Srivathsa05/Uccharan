from pathlib import Path
from typing import Optional
import os
import sys
import whisper
import torch

from app.core.config import settings

# Ensure FFmpeg is on PATH for Whisper's internal subprocess calls
_ffmpeg_dir = Path(sys.prefix) / "Library" / "bin"
if _ffmpeg_dir.exists() and str(_ffmpeg_dir) not in os.environ.get("PATH", ""):
    os.environ["PATH"] = str(_ffmpeg_dir) + os.pathsep + os.environ.get("PATH", "")


class WhisperService:
    """Service for Whisper speech-to-text transcription."""

    def __init__(self):
        self._model: Optional[whisper.Whisper] = None
        self._device: str = "cuda" if torch.cuda.is_available() else "cpu"
        self._model_name: str = settings.WHISPER_MODEL

    def _load_model(self) -> whisper.Whisper:
        """Lazy-load the Whisper model on first use."""
        if self._model is None:
            self._model = whisper.load_model(
                self._model_name,
                device=self._device,
            )
        return self._model

    @property
    def device(self) -> str:
        return self._device

    @property
    def model_name(self) -> str:
        return self._model_name

    def transcribe(
        self,
        audio_path: str | Path,
        language: str = "en",
    ) -> dict:
        """
        Transcribe an audio file.

        Args:
            audio_path: Path to the audio file.
            language: Language code (default: English).

        Returns:
            Dict with keys: text, language, segments, duration.
        """
        audio_path = Path(audio_path)
        if not audio_path.exists():
            raise FileNotFoundError(f"Audio file not found: {audio_path}")

        model = self._load_model()

        result = model.transcribe(
            str(audio_path),
            language=language,
            fp16=(self._device == "cuda"),
        )

        segments = []
        for seg in result.get("segments", []):
            segments.append({
                "id": seg["id"],
                "start": round(seg["start"], 2),
                "end": round(seg["end"], 2),
                "text": seg["text"].strip(),
            })

        return {
            "text": result["text"].strip(),
            "language": result.get("language", language),
            "segments": segments,
        }


whisper_service = WhisperService()
