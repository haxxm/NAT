# antogether/run.py

import os
from app.app import create_app

# Flask 애플리케이션 인스턴스 생성
app = create_app()

if __name__ == '__main__':
    # run.py가 위치한 디렉터리를 기준으로 실행
    # (즉, 프로젝트 루트에서 실행)
    print("=== 🚀 Flask 애플리케이션 시작 ===")
    app.run(host='0.0.0.0', port=5000, debug=True)

