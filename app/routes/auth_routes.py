# antogether/app/routes/auth_routes.py

from flask import Blueprint, request, jsonify
from ..models import User, db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

# auth_bp라는 Blueprint 인스턴스 생성
auth_bp = Blueprint('auth', __name__)

# 회원가입 라우트
@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    user_id = data.get('user_id')
    password = data.get('password')
    name = data.get('name')
    email = data.get('email')

    if not all([user_id, password, name, email]):
        return jsonify({"msg": "모든 필드를 채워주세요."}), 400

    if User.query.filter_by(user_id=user_id).first() or User.query.filter_by(email=email).first():
        return jsonify({"msg": "이미 존재하는 사용자 ID 또는 이메일입니다."}), 409

    new_user = User(user_id=user_id, name=name, email=email)
    new_user.set_password(password)

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"msg": "사용자 등록 성공"}), 201

# 로그인 라우트
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user_id = data.get('user_id')
    password = data.get('password')

    user = User.query.filter_by(user_id=user_id).first()

    if user and user.check_password(password):
        access_token = create_access_token(identity=user.user_id)
        return jsonify(access_token=access_token, user_id=user.user_id, user_name=user.name), 200
    else:
        return jsonify({"msg": "잘못된 사용자 ID 또는 비밀번호입니다."}), 401

# 토큰 테스트용 라우트
@auth_bp.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    current_user_id = get_jwt_identity()
    return jsonify(logged_in_as=current_user_id), 200