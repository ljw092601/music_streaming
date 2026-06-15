import React, { useEffect, useState } from 'react';
import axios from 'axios';

function FavoriteGenre() {
  const [favoriteGenre, setFavoriteGenre] = useState('');
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchFavoriteGenre = async () => {
      try {
        const response = await axios.get('http://localhost:5000/api/user/favorite-genre', {
          withCredentials: true
        });
        if (response.data.favorite_genre) {
          setFavoriteGenre(response.data.favorite_genre);
          setError('');
        } else {
          setFavoriteGenre('');
          setError('No play history found');
        }
      } catch (error) {
        console.error('There was an error fetching the favorite genre!', error);
        setError('There was an error fetching the favorite genre!');
      }
    };

    fetchFavoriteGenre();
  }, []);

  return (
    <div>
      <h2>Favorite Genre</h2>
      {error && <div className="alert alert-danger" role="alert">{error}</div>}
      {favoriteGenre && <p>Your favorite genre is: {favoriteGenre}</p>}
    </div>
  );
}

export default FavoriteGenre;
