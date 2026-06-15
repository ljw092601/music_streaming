import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './MusicList.css';

const MusicList = () => {
  const [songs, setSongs] = useState([]);

  useEffect(() => {
    fetchSongs();
  }, []);

  const fetchSongs = async () => {
    try {
      const response = await axios.get('http://localhost:8000/api/songs/');
      setSongs(response.data);
    } catch (error) {
      console.error('Error fetching songs:', error);
    }
  };

  return (
    <div className="music-list">
      <h2>Music List</h2>
      <ul>
        {songs.map(song => (
          <li key={song.id}>
            <span>{song.name}</span>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default MusicList;
