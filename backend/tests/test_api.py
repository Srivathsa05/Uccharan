import pytest
from fastapi.testclient import TestClient
from io import BytesIO

from app.main import app

client = TestClient(app)


def test_root():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["application"] == "Uccharan"
    assert data["status"] == "running"
    assert data["version"] == "0.1.0"


def test_health():
    """Test health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_upload_recording():
    """Test uploading a valid audio file."""
    # Create a minimal WAV file for testing
    wav_content = (
        b'RIFF$\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00'
        b'\x80>\x00\x00\x80>\x00\x00\x01\x00\x10\x00data\x00\x00\x00\x00'
    )
    
    files = {"file": ("test.wav", BytesIO(wav_content), "audio/wav")}
    response = client.post("/api/recordings", files=files)
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "uploaded"
    assert "id" in data
    assert data["filename"].endswith(".wav")
    
    return data["id"]


def test_upload_no_file():
    """Test uploading without a file."""
    response = client.post("/api/recordings")
    assert response.status_code == 422  # Unprocessable Entity


def test_upload_invalid_file_type():
    """Test uploading an invalid file type."""
    files = {"file": ("test.txt", BytesIO(b"test content"), "text/plain")}
    response = client.post("/api/recordings", files=files)
    assert response.status_code == 415


def test_get_recording():
    """Test retrieving recording metadata."""
    # First upload a recording
    wav_content = (
        b'RIFF$\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00'
        b'\x80>\x00\x00\x80>\x00\x00\x01\x00\x10\x00data\x00\x00\x00\x00'
    )
    
    files = {"file": ("test.wav", BytesIO(wav_content), "audio/wav")}
    upload_response = client.post("/api/recordings", files=files)
    recording_id = upload_response.json()["id"]
    
    # Then retrieve it
    response = client.get(f"/api/recordings/{recording_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == recording_id
    assert "filename" in data
    assert "file_size" in data


def test_get_nonexistent_recording():
    """Test retrieving a non-existent recording."""
    response = client.get("/api/recordings/nonexistent-id")
    assert response.status_code == 404


def test_delete_recording():
    """Test deleting a recording."""
    # First upload a recording
    wav_content = (
        b'RIFF$\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00'
        b'\x80>\x00\x00\x80>\x00\x00\x01\x00\x10\x00data\x00\x00\x00\x00'
    )
    
    files = {"file": ("test.wav", BytesIO(wav_content), "audio/wav")}
    upload_response = client.post("/api/recordings", files=files)
    recording_id = upload_response.json()["id"]
    
    # Then delete it
    response = client.delete(f"/api/recordings/{recording_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "deleted"
    
    # Verify it's gone
    get_response = client.get(f"/api/recordings/{recording_id}")
    assert get_response.status_code == 404


def test_delete_nonexistent_recording():
    """Test deleting a non-existent recording."""
    response = client.delete("/api/recordings/nonexistent-id")
    assert response.status_code == 404