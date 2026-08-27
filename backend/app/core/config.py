from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    
    PROJECT_NAME: str = "Uccharan"
    VERSION: str = "0.1.0"
    API_PREFIX: str = "/api"
    
    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]
    
    # Recording settings
    RECORDINGS_DIR: Path = Path("D:/Uccharan/recordings")
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS: List[str] = [".wav", ".mp3", ".m4a", ".webm", ".ogg", ".flac"]
    ALLOWED_MIME_TYPES: List[str] = [
        "audio/wav",
        "audio/wave",
        "audio/x-wav",
        "audio/mp3",
        "audio/mpeg",
        "audio/mp4",
        "audio/m4a",
        "audio/webm",
        "audio/ogg",
        "audio/flac",
    ]

    # Whisper settings
    WHISPER_MODEL: str = "base"


settings = Settings()