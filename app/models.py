# antogether/app/models.py

from .app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
import json

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(80), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    user_type = db.Column(db.String(20), default='user')  # admin, user
    phone = db.Column(db.String(20))
    profile = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    calendars = db.relationship('Calendar', backref='owner', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Calendar(db.Model):
    __tablename__ = 'calendars'
    id = db.Column(db.Integer, primary_key=True)
    calendar_code = db.Column(db.String(100), unique=True, nullable=False)
    calendar_name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    # 외래키
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    schedules = db.relationship('Schedule', backref='calendar', lazy=True)

class Schedule(db.Model):
    __tablename__ = 'schedules'
    id = db.Column(db.Integer, primary_key=True)
    schedule_id = db.Column(db.String(100), unique=True, nullable=False)
    date_info = db.Column(db.Date, nullable=False)
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    location = db.Column(db.Text)
    participants = db.Column(db.Text)
    is_all_day = db.Column(db.Boolean, default=False)
    tags = db.Column(db.Text)
    color_tag = db.Column(db.Integer, default=0)
    memo = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 외래키
    calendar_id = db.Column(db.Integer, db.ForeignKey('calendars.id'), nullable=False)
    
    # JSON 직렬화 헬퍼
    @property
    def participants_list(self):
        return json.loads(self.participants) if self.participants else []
    
    @property
    def tags_list(self):
        return json.loads(self.tags) if self.tags else []

# 개발 환경에서 DB 테이블 자동 생성
def init_db():
    print("Initializing database...")
    db.create_all()
    print("Database tables created.")