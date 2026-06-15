from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
from flask_sqlalchemy import SQLAlchemy
import os
from flask_login import LoginManager
from models.models import User
from extensions import db  # 'db'는 extensions에서 가져옵니다
from flask_cors import CORS  # 추가

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'  # 고유하고 비밀스러운 키를 설정하세요
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///music_streaming.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads/'

CORS(app, supports_credentials=True)  # 모든 라우트에 대해 CORS 허용, credentials 지원 추가

login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_app(config_name=None):
    if config_name:
        app.config.from_object(config_name)

    db.init_app(app)

    with app.app_context():
        db.create_all()  # 데이터베이스 테이블 생성

    from models.models import User, Song
    from api.song_routes import song_routes
    from api.auth_routes import auth_routes  # auth_routes를 임포트하고 등록합니다
    
    app.register_blueprint(song_routes, url_prefix='/api')  # 모든 엔드포인트에 '/api'를 접두사로 추가
    app.register_blueprint(auth_routes, url_prefix='/api')  # auth_routes를 블루프린트로 등록합니다

    return app

app = create_app()

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return 'No file part', 400
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
    if file:
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return jsonify({'message': 'File uploaded successfully', 'filename': filename}), 201

from models.models import *
from api.song_routes import *
from api.auth_routes import *

if __name__ == '__main__':
    with app.app_context():  # 애플리케이션 컨텍스트 내에서 create_all() 호출
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
