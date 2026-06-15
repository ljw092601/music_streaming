import React, { useState } from 'react';
import axios from 'axios';

function Upload() {
  const [title, setTitle] = useState('');
  const [artist, setArtist] = useState('');
  const [album, setAlbum] = useState('');
  const [genre, setGenre] = useState('');
  const [mp3, setMp3] = useState(null);
  const [cover, setCover] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const formData = new FormData();
    formData.append('title', title);
    formData.append('artist', artist);
    formData.append('album', album);
    formData.append('genre', genre);
    formData.append('mp3', mp3);
    formData.append('cover', cover);

    try {
      await axios.post('http://localhost:5000/api/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        },
        withCredentials: true
      });
      alert('Song uploaded successfully');
    } catch (error) {
      console.error('There was an error uploading the song!', error);
    }
  };

  return (
    <div className="container">
      <h2>Upload Song</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Title:</label>
          <input type="text" className="form-control" value={title} onChange={(e) => setTitle(e.target.value)} required />
        </div>
        <div className="form-group">
          <label>Artist:</label>
          <input type="text" className="form-control" value={artist} onChange={(e) => setArtist(e.target.value)} required />
        </div>
        <div className="form-group">
          <label>Album:</label>
          <input type="text" className="form-control" value={album} onChange={(e) => setAlbum(e.target.value)} required />
        </div>
        <div className="form-group">
          <label>Genre:</label>
          <input type="text" className="form-control" value={genre} onChange={(e) => setGenre(e.target.value)} required />
        </div>
        <div className="form-group">
          <label>MP3 File:</label>
          <input type="file" className="form-control" onChange={(e) => setMp3(e.target.files[0])} required />
        </div>
        <div className="form-group">
          <label>Cover Image:</label>
          <input type="file" className="form-control" onChange={(e) => setCover(e.target.files[0])} required />
        </div>
        <button type="submit" className="btn btn-primary">Upload</button>
      </form>
    </div>
  );
}

export default Upload;
