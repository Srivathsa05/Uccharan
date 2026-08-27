import { useState } from 'react';
import { useAudioRecorder } from '../hooks/useAudioRecorder';
import { uploadRecording } from '../services/api';
import './RecordingCard.css';

const PRACTICE_PROMPT = "The quick brown fox jumps over the lazy dog.";

export function RecordingCard() {
  const {
    state,
    audioBlob,
    duration,
    error,
    startRecording,
    stopRecording,
    play,
    pause,
    reset,
    clearError,
  } = useAudioRecorder();
  
  const [uploadStatus, setUploadStatus] = useState<'idle' | 'uploading' | 'uploaded' | 'error'>('idle');
  const [uploadError, setUploadError] = useState<string | null>(null);
  const [recordingId, setRecordingId] = useState<string | null>(null);

  const formatDuration = (seconds: number): string => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  const handleSubmit = async () => {
    if (!audioBlob) return;
    
    setUploadStatus('uploading');
    setUploadError(null);
    
    try {
      const file = new File([audioBlob], `recording-${Date.now()}.webm`, {
        type: audioBlob.type,
      });
      
      const response = await uploadRecording(file);
      setRecordingId(response.id);
      setUploadStatus('uploaded');
    } catch (err) {
      setUploadError(err instanceof Error ? err.message : 'Upload failed. Please try again.');
      setUploadStatus('error');
    }
  };

  const handleReRecord = () => {
    reset();
    setUploadStatus('idle');
    setUploadError(null);
    setRecordingId(null);
  };

  return (
    <div className="recording-card">
      <div className="recording-prompt">
        <h3>Practice Prompt</h3>
        <p className="prompt-text">{PRACTICE_PROMPT}</p>
      </div>
      
      <div className="recording-controls">
        {state === 'idle' && uploadStatus === 'idle' && (
          <button 
            className="btn btn-record"
            onClick={startRecording}
          >
            Start Recording
          </button>
        )}
        
        {state === 'recording' && (
          <div className="recording-active">
            <div className="recording-indicator">
              <span className="recording-dot"></span>
              Recording
            </div>
            <div className="recording-timer">{formatDuration(duration)}</div>
            <button 
              className="btn btn-stop"
              onClick={stopRecording}
            >
              Stop
            </button>
          </div>
        )}
        
        {state === 'recorded' && uploadStatus === 'idle' && (
          <div className="recording-playback">
            <div className="playback-controls">
              <button 
                className="btn btn-play"
                onClick={play}
              >
                Play
              </button>
              <button 
                className="btn btn-secondary"
                onClick={pause}
              >
                Pause
              </button>
            </div>
            <div className="action-controls">
              <button 
                className="btn btn-secondary"
                onClick={handleReRecord}
              >
                Re-record
              </button>
              <button 
                className="btn btn-primary"
                onClick={handleSubmit}
              >
                Submit
              </button>
            </div>
          </div>
        )}
        
        {uploadStatus === 'uploading' && (
          <div className="uploading">
            <div className="spinner"></div>
            Uploading...
          </div>
        )}
        
        {uploadStatus === 'uploaded' && (
          <div className="upload-success">
            <div className="success-icon">✓</div>
            <p>Recording uploaded successfully!</p>
            {recordingId && (
              <p className="recording-id">Recording ID: {recordingId}</p>
            )}
            <button 
              className="btn btn-secondary"
              onClick={handleReRecord}
            >
              Record Another
            </button>
          </div>
        )}
        
        {(state === 'error' || uploadStatus === 'error') && (
          <div className="error-message">
            <p>{error || uploadError}</p>
            <button 
              className="btn btn-secondary"
              onClick={error ? clearError : handleReRecord}
            >
              Try Again
            </button>
          </div>
        )}
      </div>
    </div>
  );
}