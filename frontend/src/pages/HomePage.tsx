import { Link } from 'react-router-dom';
import './HomePage.css';

export function HomePage() {
  return (
    <div className="home-page">
      <div className="hero">
        <h1 className="hero-title">UCCHARAN</h1>
        <p className="hero-subtitle">Pronunciation & Accent Coaching for Indian English</p>
        <p className="hero-description">
          Practice pronunciation, understand your speech, and improve step by step.
        </p>
        <Link to="/practice" className="hero-cta">
          Start Practice
        </Link>
      </div>
      
      <div className="features">
        <div className="feature">
          <div className="feature-icon">🎯</div>
          <h3>Precise Feedback</h3>
          <p>Get detailed analysis of your pronunciation with phoneme-level accuracy.</p>
        </div>
        <div className="feature">
          <div className="feature-icon">🎤</div>
          <h3>Real-time Practice</h3>
          <p>Record and analyze your speech instantly with our interactive tools.</p>
        </div>
        <div className="feature">
          <div className="feature-icon">📈</div>
          <h3>Track Progress</h3>
          <p>Monitor your improvement over time with detailed progress reports.</p>
        </div>
      </div>
    </div>
  );
}