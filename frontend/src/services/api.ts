import { Recording, RecordingMetadata, HealthResponse, RootResponse, TranscriptionResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000';

async function fetchJson<T>(url: string, options?: RequestInit): Promise<T> {
  const response = await fetch(url, options);
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
    throw new Error(error.detail || `HTTP ${response.status}`);
  }
  return response.json();
}

export async function getRoot(): Promise<RootResponse> {
  return fetchJson<RootResponse>(`${API_BASE_URL}/`);
}

export async function getHealth(): Promise<HealthResponse> {
  return fetchJson<HealthResponse>(`${API_BASE_URL}/health`);
}

export async function uploadRecording(file: File): Promise<Recording> {
  const formData = new FormData();
  formData.append('file', file);
  
  return fetchJson<Recording>(`${API_BASE_URL}/api/recordings`, {
    method: 'POST',
    body: formData,
  });
}

export async function getRecording(id: string): Promise<RecordingMetadata> {
  return fetchJson<RecordingMetadata>(`${API_BASE_URL}/api/recordings/${id}`);
}

export async function deleteRecording(id: string): Promise<{ status: string }> {
  return fetchJson<{ status: string }>(`${API_BASE_URL}/api/recordings/${id}`, {
    method: 'DELETE',
  });
}

export async function transcribeRecording(id: string): Promise<TranscriptionResponse> {
  return fetchJson<TranscriptionResponse>(`${API_BASE_URL}/api/transcribe/${id}`, {
    method: 'POST',
  });
}