import os
import uuid
import aiofiles
from datetime import datetime
from pathlib import Path
from typing import Optional, Tuple
from fastapi import UploadFile, HTTPException

from app.core.config import settings


class AudioService:
    """Service for handling audio file operations."""
    
    def __init__(self):
        self.recordings_dir = settings.RECORDINGS_DIR
        self._ensure_recordings_dir()
    
    def _ensure_recordings_dir(self):
        """Ensure recordings directory exists."""
        self.recordings_dir.mkdir(parents=True, exist_ok=True)
    
    def _generate_recording_id(self) -> str:
        """Generate a unique recording ID."""
        return str(uuid.uuid4())
    
    def _get_file_extension(self, filename: str) -> str:
        """Extract file extension from filename."""
        return Path(filename).suffix.lower()
    
    def _validate_file_extension(self, filename: str) -> bool:
        """Validate file extension is allowed."""
        ext = self._get_file_extension(filename)
        return ext in settings.ALLOWED_EXTENSIONS
    
    def _validate_mime_type(self, content_type: Optional[str]) -> bool:
        """Validate MIME type is allowed, ignoring codec parameters."""
        if not content_type:
            return False
        # Strip codec parameters (e.g., "audio/webm;codecs=opus" -> "audio/webm")
        base_type = content_type.split(";")[0].strip().lower()
        return base_type in settings.ALLOWED_MIME_TYPES
    
    async def save_recording(
        self, 
        file: UploadFile, 
        recording_id: Optional[str] = None
    ) -> Tuple[str, str, int, str]:
        """
        Save an uploaded audio file.
        
        Returns:
            Tuple of (recording_id, filename, file_size, file_path)
        """
        # Generate recording ID if not provided
        if not recording_id:
            recording_id = self._generate_recording_id()
        
        # Validate file extension
        if not self._validate_file_extension(file.filename):
            raise HTTPException(
                status_code=415,
                detail=f"Unsupported file type. Allowed: {', '.join(settings.ALLOWED_EXTENSIONS)}"
            )
        
        # Validate MIME type
        if not self._validate_mime_type(file.content_type):
            raise HTTPException(
                status_code=415,
                detail=f"Unsupported content type: {file.content_type}"
            )
        
        # Read file content
        content = await file.read()
        
        # Validate file size
        if len(content) > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(
                status_code=413,
                detail=f"File too large. Maximum size: {settings.MAX_UPLOAD_SIZE / (1024 * 1024):.0f}MB"
            )
        
        # Generate safe filename
        ext = self._get_file_extension(file.filename)
        safe_filename = f"{recording_id}{ext}"
        file_path = self.recordings_dir / safe_filename
        
        # Check if file already exists (should not happen with UUID)
        if file_path.exists():
            raise HTTPException(
                status_code=409,
                detail="Recording already exists"
            )
        
        # Save file asynchronously
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(content)
        
        return recording_id, safe_filename, len(content), str(file_path)
    
    def get_recording_path(self, recording_id: str) -> Optional[Path]:
        """Get the path to a recording file."""
        for ext in settings.ALLOWED_EXTENSIONS:
            path = self.recordings_dir / f"{recording_id}{ext}"
            if path.exists():
                return path
        return None
    
    def get_recording_metadata(self, recording_id: str) -> Optional[dict]:
        """Get metadata for a recording."""
        file_path = self.get_recording_path(recording_id)
        if not file_path:
            return None
        
        stat = file_path.stat()
        return {
            "id": recording_id,
            "filename": file_path.name,
            "file_type": file_path.suffix,
            "file_size": stat.st_size,
            "created_at": datetime.fromtimestamp(stat.st_ctime),
        }
    
    def delete_recording(self, recording_id: str) -> bool:
        """Delete a recording."""
        file_path = self.get_recording_path(recording_id)
        if not file_path:
            return False
        
        # Verify the file is in our recordings directory (prevent path traversal)
        if not file_path.resolve().is_relative_to(self.recordings_dir.resolve()):
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )
        
        file_path.unlink()
        return True


# Global instance
audio_service = AudioService()