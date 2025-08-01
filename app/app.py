# antogether/app/app.py

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from .config import Config
from datetime import timedelta

# SQLAlchemy 인스턴스 생성
db = SQLAlchemy()
# JWTManager 인스턴스 생성
jwt = JWTManager()

def create_app():
    """Flask 애플리케이션 인스턴스를 생성하고 초기화하는 팩토리 함수."""
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    
    # 설정 로드
    app.config.from_object(Config)

    # CORS 설정: 모든 도메인에서의 요청을 허용
    CORS(app)

    # 확장 기능 초기화
    db.init_app(app)
    jwt.init_app(app)

    # 엑세스 토큰 만료 시간 설정
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)

    # JWT 로더 함수: 토큰에서 사용자 정보를 로드할 때 사용
    @jwt.user_identity_loader
    def user_identity_lookup(user):
        return user

    # 라우트 블루프린트 등록
    from .routes.auth_routes import auth_bp
    from .routes.calendar_routes import calendar_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(calendar_bp, url_prefix='/api/calendar')

    # 간단한 라우트 등록 (개발용)
    @app.route('/')
    def home():
        return "Welcome to Antogether API!"

    return app

