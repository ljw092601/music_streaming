import unittest
from app import create_app, db
from models.models import Song
from flask import json
from io import BytesIO
import os

class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()

        if not os.path.exists('uploads'):
            os.makedirs('uploads')

        # 테스트 파일 생성
        test_mp3_path = os.path.join('uploads', 'test_song.mp3')
        test_cover_path = os.path.join('uploads', 'test_cover.jpg')
        with open(test_mp3_path, 'wb') as f:
            f.write(b"Dummy mp3 data")
        with open(test_cover_path, 'wb') as f:
            f.write(b"Dummy cover data")
        
        if not os.path.isfile(test_mp3_path):
            with open(test_mp3_path, 'wb') as f:
                f.write(b"Dummy mp3 data")
        print(f"File created at {test_mp3_path}, exists: {os.path.exists(test_mp3_path)}")

        db.create_all()
        new_song = Song(title="Test Song", artist="Test Artist", album="Test Album",
                        genre="Test Genre", mp3_file=test_mp3_path, cover_file=test_cover_path)
        db.session.add(new_song)
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_song_exists(self):
        song = Song.query.first()
        self.assertIsNotNone(song)

    def test_song_upload(self):
        response = self.client.post('/upload', data={
            'title': 'New Song',
            'artist': 'New Artist',
            'album': 'New Album',
            'genre': 'Pop',
            'mp3': (BytesIO(b"fake mp3 data"), 'song.mp3'),
            'cover': (BytesIO(b"fake cover data"), 'cover.jpg')
        }, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 201)

    def test_song_playback(self):
        song = Song.query.first()
        if song:
            response = self.client.get(f'/songs/play/{song.id}')
            self.assertEqual(response.status_code, 200)
        else:
            self.fail("No song available for playback test.")

    def test_song_search(self):
        response = self.client.get('/songs/search?query=Test')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
