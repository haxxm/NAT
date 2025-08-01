# antogether/app/config.py

import os
from dotenv import load_dotenv

# 프로젝트 루트에 있는 .env 파일 로드
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env'))

class Config:
    # Flask 애플리케이션 비밀키
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'default-secret-key'
    
    # JWT (JSON Web Token) 비밀키
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'default-jwt-secret-key'

    # 데이터베이스 연결 URI. 환경 변수가 없으면 로컬 개발용으로 폴백
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'mysql+pymysql://user:password@localhost:3306/antogether_db'
    
    # SQLAlchemy 이벤트 시스템 추적 비활성화 (리소스 절약)
    SQLALCHEMY_TRACK_MODIFICATIONS = False