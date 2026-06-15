import React, { useState, useEffect, createContext, useContext } from 'react';
import { BrowserRouter as Router, Route, Routes, Link, Navigate, useNavigate } from 'react-router-dom';
import Signup from './components/Signup';
import Login from './components/Login';
import Upload from './components/Upload';
import Search from './components/Search';
import FavoriteGenre from './components/FavoriteGenre';
import Play from './components/Play';
import axios from 'axios';

const AuthContext = createContext();

export const useAuth = () => useContext(AuthContext);

const PrivateRoute = ({ element }) => {
  const { isAuthenticated } = useAuth();
  return isAuthenticated ? element : <Navigate to="/login" />;
};

const AuthProvider = ({ children }) => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    const checkAuth = async () => {
      try {
        const response = await axios.get('http://localhost:5000/api/profile', { withCredentials: true });
        if (response.status === 200) {
          setIsAuthenticated(true);
        }
      } catch (error) {
        setIsAuthenticated(false);
      }
    };

    checkAuth();
  }, []);

  const handleLogout = async () => {
    try {
      await axios.post('http://localhost:5000/api/logout', {}, { withCredentials: true });
      setIsAuthenticated(false);
      navigate('/login');
    } catch (error) {
      console.error('There was an error logging out!', error);
    }
  };

  return (
    <AuthContext.Provider value={{ isAuthenticated, setIsAuthenticated, handleLogout }}>
      {children}
    </AuthContext.Provider>
  );
};

function App() {
  return (
    <Router>
      <AuthProvider>
        <nav className="navbar navbar-expand-lg navbar-light bg-light">
          <Link className="navbar-brand" to="/">Music Streaming</Link>
          <button className="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
            <span className="navbar-toggler-icon"></span>
          </button>
          <div className="collapse navbar-collapse" id="navbarNav">
            <ul className="navbar-nav">
              <AuthContext.Consumer>
                {({ isAuthenticated, handleLogout }) => (
                  !isAuthenticated ? (
                    <>
                      <li className="nav-item">
                        <Link className="nav-link" to="/login">Login</Link>
                      </li>
                      <li className="nav-item">
                        <Link className="nav-link" to="/signup">Sign Up</Link>
                      </li>
                    </>
                  ) : (
                    <>
                      <li className="nav-item">
                        <Link className="nav-link" to="/upload">Upload Song</Link>
                      </li>
                      <li className="nav-item">
                        <Link className="nav-link" to="/search">Search Songs</Link>
                      </li>
                      <li className="nav-item">
                        <Link className="nav-link" to="/favorite-genre">Favorite Genre</Link>
                      </li>
                      <li className="nav-item">
                        <button className="btn btn-link nav-link" onClick={handleLogout}>Logout</button>
                      </li>
                    </>
                  )
                )}
              </AuthContext.Consumer>
            </ul>
          </div>
        </nav>
        <Routes>
          <Route path="/" element={<Navigate to="/login" />} />
          <Route path="/signup" element={<Signup />} />
          <Route path="/login" element={<Login />} />
          <Route path="/upload" element={<PrivateRoute element={<Upload />} />} />
          <Route path="/search" element={<PrivateRoute element={<Search />} />} />
          <Route path="/favorite-genre" element={<PrivateRoute element={<FavoriteGenre />} />} />
          <Route path="/play/:id" element={<PrivateRoute element={<Play />} />} />
        </Routes>
      </AuthProvider>
    </Router>
  );
}

export default App;
