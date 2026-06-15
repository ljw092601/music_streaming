from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from models.models import User
from extensions import db  # app 대신 extensions에서 가져오도록 수정
from flask_login import login_user, logout_user, login_required, current_user
from flask_cors import cross_origin

auth_routes = Blueprint('auth_routes', __name__)

@auth_routes.route('/signup', methods=['POST'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
def signup():
    data = request.get_json()
    username = data['username']
    password = generate_password_hash(data['password'], method='pbkdf2:sha256')

    if User.query.filter_by(username=username).first():
        return jsonify({'message': 'User already exists'}), 409

    new_user = User(username=username, password_hash=password)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'User created successfully'}), 201

@auth_routes.route('/login', methods=['POST'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    user = User.query.filter_by(username=username).first()
    if user and check_password_hash(user.password_hash, password):
        login_user(user)
        return jsonify({'message': 'Logged in successfully'}), 200
    else:
        return jsonify({'message': 'Invalid username or password'}), 401

@auth_routes.route('/logout', methods=['POST'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'Logged out successfully'}), 200

@auth_routes.route('/profile', methods=['GET'])
@cross_origin(origins="http://localhost:3000", supports_credentials=True)
@login_required
def profile():
    return jsonify({'username': current_user.username})
