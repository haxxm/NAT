# antogether/app/scripts/create_sample_data.py

import os
import sys
from datetime import datetime, timedelta, date, time
import uuid

# 프로젝트 루트를 Python path에 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from app.app import app, db
from app.models import User, Calendar, Schedule
from sqlalchemy.exc import IntegrityError

def create_sample_data():
    """샘플 데이터를 생성하고 데이터베이스에 추가합니다."""
    with app.app_context():
        # 기존 데이터 삭제 (테스트용)
        # db.session.query(Schedule).delete()
        # db.session.query(Calendar).delete()
        # db.session.query(User).delete()
        # db.session.commit()

        print("--- 샘플 데이터 생성 시작 ---")

        try:
            # 1. 사용자 생성
            user1 = User(user_id='testuser1', name='홍길동', email='test1@example.com')
            user1.set_password('password')
            db.session.add(user1)
            
            user2 = User(user_id='testuser2', name='김철수', email='test2@example.com')
            user2.set_password('password')
            db.session.add(user2)
            db.session.commit()
            print("✅ 사용자 2명 생성 완료.")

            # 2. 캘린더 생성
            calendar1 = Calendar(calendar_code=str(uuid.uuid4()), calendar_name='개인 일정', user_id=user1.id)
            calendar2 = Calendar(calendar_code=str(uuid.uuid4()), calendar_name='팀 프로젝트', user_id=user1.id)
            db.session.add_all([calendar1, calendar2])
            db.session.commit()
            print(f"✅ 캘린더 2개 생성 완료 (유저 {user1.name} 소유).")
            
            # 3. 일정 생성
            schedule1 = Schedule(
                schedule_id=str(uuid.uuid4()),
                title='중요한 회의',
                date_info=date(2025, 8, 10),
                start_time=time(9, 0),
                end_time=time(10, 0),
                description='프로젝트 진행 상황 논의',
                calendar_id=calendar1.id
            )
            
            schedule2 = Schedule(
                schedule_id=str(uuid.uuid4()),
                title='점심 약속',
                date_info=date(2025, 8, 12),
                start_time=time(12, 30),
                end_time=time(13, 30),
                description='강남역에서 만나요',
                calendar_id=calendar1.id
            )
            
            db.session.add_all([schedule1, schedule2])
            db.session.commit()
            print("✅ 샘플 일정 2개 생성 완료.")

            print("--- 샘플 데이터 생성 성공 ---")
        except IntegrityError:
            db.session.rollback()
            print("❗ 샘플 데이터가 이미 존재하거나 고유성 제약 조건 위반. 스킵합니다.")
        except Exception as e:
            db.session.rollback()
            print(f"❌ 샘플 데이터 생성 중 오류 발생: {e}")

if __name__ == '__main__':
    create_sample_data()