from flask import Blueprint, request, jsonify, send_from_directory
from flask_login import current_user, login_required
from werkzeug.utils import secure_filename
from models.models import Song, PlayHistory
from extensions import db
import os
from flask_cors import cross_origin

song_routes = Blueprint('song_routes', __name__)

@song_routes.route('/songs', methods=['GET'])
@cross_origin(origins='http://localhost:3000', supports_credentials=True)
def get_songs():
    songs = Song.query.all()
    return jsonify([{'id': song.id, 'title': song.title, 'artist': song.artist} for song in songs])

@song_routes.route('/upload', methods=['POST'])
@cross_origin(origins='http://localhost:3000', supports_credentials=True)
@login_required
def upload_song():
    if 'mp3' not in request.files or 'cover' not in request.files:
        return jsonify({'message': 'Missing files'}), 400

    title = request.form['title']
    artist = request.form['artist']
    album = request.form['album']
    genre = request.form['genre']
    mp3_file = request.files['mp3']
    cover_file = request.files['cover']

    if not os.path.exists('uploads'):
        os.makedirs('uploads')

    if mp3_file and cover_file:
        mp3_filename = secure_filename(mp3_file.filename)
        cover_filename = secure_filename(cover_file.filename)
        mp3_path = os.path.join('uploads', mp3_filename)
        cover_path = os.path.join('uploads', cover_filename)
        mp3_file.save(mp3_path)
        cover_file.save(cover_path)
        
        new_song = Song(title=title, artist=artist, album=album, genre=genre, mp3_file=mp3_path, cover_file=cover_path)
        db.session.add(new_song)
        db.session.commit()
        
        return jsonify({'message': 'File uploaded successfully'}), 201
    else:
        return jsonify({'message': 'Missing files'}), 400
    
@song_routes.route('/songs/play/<int:song_id>', methods=['GET'])
@login_required
@cross_origin(origins='http://localhost:3000', supports_credentials=True)
def play_song(song_id):
    song = db.session.get(Song, song_id)
    if song:
        file_path = os.path.join(os.getcwd(), song.mp3_file)
        if os.path.exists(file_path):
            try:
                if current_user.is_authenticated:
                    play_history = PlayHistory(user_id=current_user.id, song_id=song.id)
                    db.session.add(play_history)
                    db.session.commit()

                return send_from_directory(os.path.dirname(file_path), os.path.basename(file_path), as_attachment=False)
            except Exception as e:
                print(f"Error saving play history: {e}")
                return jsonify({'message': 'Error saving play history'}), 500
        else:
            return jsonify({'message': 'File not found'}), 404
    else:
        return jsonify({'message': 'Song not found'}), 404

@song_routes.route('/songs/search', methods=['GET'])
@cross_origin(origins='http://localhost:3000', supports_credentials=True)
def search_songs():
    query = request.args.get('query', '')
    if not query:
        return jsonify({'message': 'No search query provided'}), 400

    search_result = Song.query.filter(
        (Song.title.ilike(f'%{query}%')) |
        (Song.artist.ilike(f'%{query}%')) |
        (Song.album.ilike(f'%{query}%'))
    ).all()

    return jsonify([{
        'id': song.id,
        'title': song.title,
        'artist': song.artist,
        'album': song.album,
        'genre': song.genre
    } for song in search_result])

@song_routes.route('/songs/<int:song_id>', methods=['DELETE'])
@cross_origin(origins='http://localhost:3000', supports_credentials=True)
@login_required
def delete_song(song_id):
    song = db.session.get(Song, song_id)
    if song:
        db.session.delete(song)
        db.session.commit()
        return jsonify({'message': 'Song deleted successfully'}), 200
    else:
        return jsonify({'message': 'Song not found'}), 404

@song_routes.route('/user/favorite-genre', methods=['GET'])
@login_required
@cross_origin(origins='http://localhost:3000', supports_credentials=True)
def favorite_genre():
    favorite_genre = db.session.query(
        Song.genre,
        db.func.count(PlayHistory.id).label('play_count')
    ).join(PlayHistory).filter(PlayHistory.user_id == current_user.id).group_by(Song.genre).order_by(db.desc('play_count')).first()

    if favorite_genre:
        return jsonify({'favorite_genre': favorite_genre.genre, 'play_count': favorite_genre.play_count})
    else:
        return jsonify({'message': 'No play history found'}), 404
