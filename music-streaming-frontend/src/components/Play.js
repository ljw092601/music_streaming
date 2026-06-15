import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useParams } from 'react-router-dom';
import 'bootstrap/dist/css/bootstrap.min.css';

function Play() {
  const { id } = useParams();
  const [song, setSong] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchSong = async () => {
      try {
        const response = await axios.get(`http://localhost:5000/api/songs/play/${id}`, { withCredentials: true });
        setSong(response.data);
      } catch (error) {
        setError('There was an error fetching the song!');
        console.error('There was an error fetching the song!', error);
      }
    };

    fetchSong();
  }, [id]);

  if (error) {
    return <div>{error}</div>;
  }

  return (
    <div>
      {song ? (
        <div>
          <h2>{song.title} by {song.artist}</h2>
          <audio controls>
            <source src={`http://localhost:5000/api/songs/play/${id}`} type="audio/mpeg" />
            Your browser does not support the audio element.
          </audio>
        </div>
      ) : (
        <p>Loading...</p>
      )}
    </div>
  );
}

export default Play;
