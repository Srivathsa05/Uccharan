import { RecordingCard } from '../components/RecordingCard';
import './PracticePage.css';

export function PracticePage() {
  return (
    <div className="practice-page">
      <div className="practice-header">
        <h1>Practice</h1>
        <p>Read the prompt below and record yourself speaking it clearly.</p>
      </div>
      
      <RecordingCard />
      
      <div className="practice-tips">
        <h3>Tips for Better Practice</h3>
        <ul>
          <li>Find a quiet environment for recording</li>
          <li>Speak clearly and at a natural pace</li>
          <li>Listen to your recording to check pronunciation</li>
          <li>Practice multiple times for best results</li>
        </ul>
      </div>
    </div>
  );
}