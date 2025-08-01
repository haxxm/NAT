# 파이썬 3.11 버전의 경량 이미지 사용
FROM python:3.11-slim

# 컨테이너 내에서 작업할 디렉터리 설정
# 이 디렉터리는 컨테이너가 시작될 때의 기본 위치가 됩니다.
WORKDIR /app

# 빌드 컨텍스트(new_back/)에 있는 requirements.txt를 컨테이너의 /app 디렉터리로 복사
COPY requirements.txt .

# 복사된 requirements.txt를 사용하여 의존성 설치
RUN pip install --no-cache-dir -r requirements.txt

# 빌드 컨텍스트에 있는 나머지 모든 파일/폴더를 컨테이너의 /app 디렉터리로 복사
# 여기에는 app/ 디렉터리와 run.py가 포함됩니다.
COPY . .

# Flask 애플리케이션이 실행될 포트 노출
EXPOSE 5000

# 컨테이너 시작 시 실행될 명령어
# WORKDIR이 /app으로 설정되어 있으므로, /app/run.py를 실행합니다.
CMD ["python", "run.py"]

