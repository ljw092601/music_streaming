import React, { useState, useEffect } from 'react';
import axios from 'axios';

function App() {
  const [songs, setSongs] = useState([]);

  useEffect(() => {
    async function fetchSongs() {
      const response = await axios.get('http://localhost:8000/api/songs/');
      setSongs(response.data);
    }
    fetchSongs();
  }, []);

  return (
    <div>
      <h1>Music Player</h1>
      <ul>
        {songs.map(song => (
          <li key={song.id}>{song.title} - {song.artist}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;
