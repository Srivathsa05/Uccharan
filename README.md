# Uccharan

Pronunciation & Accent Coaching for Indian English

## Overview

Uccharan is a web application designed to help Indian English speakers improve their pronunciation and accent through AI-powered analysis and feedback.

## Technology Stack

### Frontend
- React 18
- Vite
- TypeScript
- React Router
- Modern CSS

### Backend
- Python 3.10
- FastAPI
- Uvicorn
- Pydantic

### AI/ML (Day 0 Validated)
- PyTorch 2.11.0+cu128
- CUDA 12.8
- Whisper (speech recognition)
- Montreal Forced Aligner (phoneme alignment)
- Parselmouth (prosody analysis)

## Project Structure

```
Uccharan/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes/
│   │   ├── services/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── core/
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── hooks/
│   │   ├── types/
│   │   └── assets/
│   ├── public/
│   └── package.json
├── recordings/
├── datasets/
├── models/
├── validation/
├── tests/
├── docs/
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.10 (via Miniforge)
- Node.js 18+ and npm
- FFmpeg (already installed)
- NVIDIA GPU with CUDA 12.8 (for ML workloads)

## Backend Setup

### 1. Activate the existing conda environment

```bash
conda activate uccharan
```

### 2. Install backend dependencies

```bash
cd D:\Uccharan\backend
pip install -r requirements.txt
```

### 3. Run the backend server

```bash
cd D:\Uccharan\backend
uvicorn app.main:app --reload
```

The backend will be available at:
- API: http://127.0.0.1:8000
- Swagger Docs: http://127.0.0.1:8000/docs

## Frontend Setup

### 1. Install frontend dependencies

```bash
cd D:\Uccharan\frontend
npm install
```

### 2. Run the development server

```bash
cd D:\Uccharan\frontend
npm run dev
```

The frontend will be available at: http://localhost:5173

## API Endpoints

### Health & Info

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Application info |
| GET | `/health` | Health check |

### Recordings

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/recordings` | Upload a recording |
| GET | `/api/recordings/{id}` | Get recording metadata |
| DELETE | `/api/recordings/{id}` | Delete a recording |

## Development Status

### Completed

- ✅ Day 0: Technical validation
  - Audio → FFmpeg → Whisper → MFA → TextGrid
  - Parselmouth pitch validation
  - All ML tools validated and working

- ✅ Week 1: Application foundation
  - FastAPI backend with modular architecture
  - React frontend with Vite
  - Audio recording with MediaRecorder API
  - Recording upload to backend
  - Recording metadata retrieval and deletion
  - Basic error handling
  - Backend API tests

### In Progress

- 🔄 Week 2: Production Whisper integration

### Planned

- Week 3: MFA integration
- Week 4: India-specific pronunciation error detection
- Week 5: Prosody analysis
- Week 6: Database + progress dashboard
- Week 7: Testing, evaluation, deployment

## Running Tests

### Backend Tests

```bash
cd D:\Uccharan\backend
pytest tests/
```

### Frontend Manual Testing

1. Open http://localhost:5173
2. Navigate to Practice page
3. Click "Start Recording"
4. Grant microphone permission
5. Record audio
6. Click "Stop"
7. Listen to playback
8. Click "Submit"
9. Verify upload success

## Audio Processing Pipeline

```
Browser Recording
    ↓
FastAPI Upload
    ↓
Audio Service (validation, storage)
    ↓
Future: Whisper Service (transcription)
    ↓
Future: MFA Service (phoneme alignment)
    ↓
Future: Pronunciation Analysis
    ↓
Future: Feedback Generation
```

## Security Notes

- Filenames are sanitized server-side
- Server-generated UUIDs for recordings
- Path traversal protection
- Upload size limits (50MB max)
- Allowed file type validation
- No secrets in repository

## Next Milestone

**Week 2: Production Whisper Integration**
- Integrate Whisper for speech-to-text
- Display transcription results
- Basic accuracy metrics

## License

College Project - Educational Use