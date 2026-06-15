import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import 'bootstrap/dist/css/bootstrap.min.css';

function Home() {
  const { isAuthenticated, logout } = useAuth();

  return (
    <div className="container mt-5">
      <h2>Welcome to Music Streaming</h2>
      <p>Select an option below:</p>
      <nav>
        <ul>
          {isAuthenticated ? (
            <>
              <li><Link to="/upload">Upload Song</Link></li>
              <li><Link to="/search">Search Songs</Link></li>
              <li><Link to="/favorite-genre">Favorite Genre</Link></li>
              <li><button onClick={logout}>Logout</button></li>
            </>
          ) : (
            <>
              <li><Link to="/signup">Sign Up</Link></li>
              <li><Link to="/login">Login</Link></li>
            </>
          )}
        </ul>
      </nav>
    </div>
  );
}

export default Home;
