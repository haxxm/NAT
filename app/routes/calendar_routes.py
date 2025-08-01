# antogether/app/routes/calendar_routes.py

from flask import Blueprint, jsonify, request
from ..models import User, Calendar, Schedule, db
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

# calendar_bp라는 Blueprint 인스턴스 생성
calendar_bp = Blueprint('calendar', __name__)

# JSON 데이터 전체 반환 라우트
@calendar_bp.route('/json-data', methods=['GET'])
@jwt_required()
def get_all_data():
    current_user_id = get_jwt_identity()
    user = User.query.filter_by(user_id=current_user_id).first_or_404()

    # 현재 사용자의 캘린더와 일정만 가져오기
    user_calendars = Calendar.query.filter_by(user_id=user.id).all()
    
    schedules_list = []
    for calendar in user_calendars:
        for schedule in calendar.schedules:
            schedules_list.append({
                "id": schedule.id,
                "schedule_id": schedule.schedule_id,
                "date_info": schedule.date_info.isoformat(),
                "start_time": str(schedule.start_time),
                "end_time": str(schedule.end_time),
                "title": schedule.title,
                "description": schedule.description,
                "location": schedule.location,
                "is_all_day": schedule.is_all_day,
                "tags": schedule.tags,
                "color_tag": schedule.color_tag,
                "memo": schedule.memo,
                "calendar_id": calendar.id,
                "calendar_name": calendar.calendar_name
            })
    
    return jsonify({
        "schedules": schedules_list,
        "calendars": [{"id": c.id, "calendar_name": c.calendar_name, "user_id": c.user_id} for c in user_calendars]
    })

# 일정 추가 라우트
@calendar_bp.route('/schedules', methods=['POST'])
@jwt_required()
def add_schedule():
    current_user_id = get_jwt_identity()
    user = User.query.filter_by(user_id=current_user_id).first_or_404()
    
    data = request.get_json()
    title = data.get('title')
    date_info_str = data.get('date_info')
    calendar_name = data.get('calendar_name', 'Default') # 캘린더 이름을 받아서 사용

    if not all([title, date_info_str]):
        return jsonify({"msg": "제목과 날짜는 필수입니다."}), 400

    # 캘린더를 찾거나 새로 생성
    calendar = Calendar.query.filter_by(calendar_name=calendar_name, user_id=user.id).first()
    if not calendar:
        calendar = Calendar(
            calendar_code=f"cal_{user.user_id}_{calendar_name}",
            calendar_name=calendar_name,
            user_id=user.id
        )
        db.session.add(calendar)
        db.session.commit()

    new_schedule = Schedule(
        schedule_id=f"sch_{user.user_id}_{datetime.now().timestamp()}",
        title=title,
        date_info=datetime.strptime(date_info_str, '%Y-%m-%d').date(),
        start_time=datetime.strptime(data.get('start_time', '00:00:00'), '%H:%M:%S').time(),
        end_time=datetime.strptime(data.get('end_time', '23:59:59'), '%H:%M:%S').time(),
        description=data.get('description'),
        location=data.get('location'),
        is_all_day=data.get('is_all_day', False),
        tags=data.get('tags'),
        color_tag=data.get('color_tag', 0),
        memo=data.get('memo'),
        calendar_id=calendar.id
    )
    
    db.session.add(new_schedule)
    db.session.commit()
    
    return jsonify({"msg": "일정 추가 성공", "schedule_id": new_schedule.schedule_id}), 201

# DB 상태 확인 라우트
@calendar_bp.route('/db/status', methods=['GET'])
def db_status():
    try:
        db.session.execute(db.text('SELECT 1'))
        return jsonify({"status": "ok", "message": "Database connection successful."}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500