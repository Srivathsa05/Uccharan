import { Link, useLocation } from 'react-router-dom';
import './Navbar.css';

export function Navbar() {
  const location = useLocation();
  
  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-brand">
          UCCHARAN
        </Link>
        <div className="navbar-links">
          <Link 
            to="/" 
            className={`navbar-link ${location.pathname === '/' ? 'active' : ''}`}
          >
            Home
          </Link>
          <Link 
            to="/practice" 
            className={`navbar-link ${location.pathname === '/practice' ? 'active' : ''}`}
          >
            Practice
          </Link>
          <Link 
            to="/results" 
            className={`navbar-link ${location.pathname === '/results' ? 'active' : ''}`}
          >
            Results
          </Link>
        </div>
      </div>
    </nav>
  );
}