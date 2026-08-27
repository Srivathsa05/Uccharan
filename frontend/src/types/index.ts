export interface Recording {
  id: string;
  filename: string;
  path: string;
  file_type: string;
  file_size: number;
  status: string;
  created_at?: string;
}

export interface RecordingMetadata {
  id: string;
  filename: string;
  file_type: string;
  file_size: number;
  created_at: string;
}

export interface HealthResponse {
  status: string;
}

export interface RootResponse {
  application: string;
  status: string;
  version: string;
}

export type RecordingState = 
  | 'idle'
  | 'recording'
  | 'recorded'
  | 'uploading'
  | 'uploaded'
  | 'transcribing'
  | 'transcribed'
  | 'error';

export interface TranscriptSegment {
  id: number;
  start: number;
  end: number;
  text: string;
}

export interface TranscriptionResponse {
  recording_id: string;
  text: string;
  language: string;
  segments: TranscriptSegment[];
  model: string;
  device: string;
}