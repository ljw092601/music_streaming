import React, { useState } from 'react';
import axios from 'axios';
import { Link } from 'react-router-dom';
import 'bootstrap/dist/css/bootstrap.min.css';

function Search() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [error, setError] = useState('');

  const handleSearch = async (e) => {
    e.preventDefault();
    try {
      const response = await axios.get(`http://localhost:5000/api/songs/search?query=${query}`, {
        headers: {
          'Content-Type': 'application/json'
        },
        withCredentials: true
      });
      setResults(response.data);
      setError('');
    } catch (error) {
      console.error('There was an error searching for songs!', error);
      setError('There was an error searching for songs!');
    }
  };

  const handleDelete = async (id) => {
    try {
      const response = await axios.delete(`http://localhost:5000/api/songs/${id}`, {
        headers: {
          'Content-Type': 'application/json'
        },
        withCredentials: true
      });
      if (response.status === 200) {
        setResults(results.filter(song => song.id !== id));
        alert('Song deleted successfully');
      } else {
        alert('Failed to delete song');
      }
    } catch (error) {
      console.error('There was an error deleting the song!', error);
      alert('An error occurred while deleting the song');
    }
  };

  return (
    <div className="container mt-4">
      <h2>Search Songs</h2>
      <form onSubmit={handleSearch} className="form-inline mb-4">
        <input type="text" className="form-control mr-2" value={query} onChange={(e) => setQuery(e.target.value)} required />
        <button type="submit" className="btn btn-primary">Search</button>
      </form>
      <div className="row">
        {results.map((song) => (
          <div className="col-md-4 mb-4" key={song.id}>
            <div className="card">
              <div className="card-body">
                <h5 className="card-title">{song.title}</h5>
                <h6 className="card-subtitle mb-2 text-muted">{song.artist}</h6>
                <p className="card-text">Album: {song.album}</p>
                <Link to={`/play/${song.id}`} className="btn btn-primary mr-2">Play</Link>
                <button onClick={() => handleDelete(song.id)} className="btn btn-danger">Delete</button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Search;
