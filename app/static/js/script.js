// static/js/auth_script.js

document.addEventListener('DOMContentLoaded', () => {
    // API 주소 설정
    const API_BASE_URL = 'http://localhost:5000/api/auth';

    // 로그인 버튼 이벤트 리스너
    const loginBtn = document.getElementById('loginBtn');
    if (loginBtn) {
        loginBtn.addEventListener('click', async () => {
            const loginId = document.getElementById('loginId').value;
            const loginPassword = document.getElementById('loginPassword').value;

            try {
                const response = await fetch(`${API_BASE_URL}/login`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ user_id: loginId, password: loginPassword })
                });

                const result = await response.json();
                if (response.ok) {
                    console.log('로그인 성공:', result);
                    localStorage.setItem('token', result.access_token);
                    alert('로그인 성공!');
                    window.location.href = '/calendar'; // 캘린더 페이지로 이동
                } else {
                    console.error('로그인 실패:', result.msg);
                    alert(`로그인 실패: ${result.msg}`);
                }
            } catch (error) {
                console.error('네트워크 오류:', error);
                alert('로그인 중 오류가 발생했습니다.');
            }
        });
    }

    // 회원가입 버튼 이벤트 리스너
    const signupBtn = document.getElementById('signupBtn');
    if (signupBtn) {
        signupBtn.addEventListener('click', async () => {
            const signupName = document.getElementById('signupName').value;
            const signupId = document.getElementById('signupId').value;
            const signupEmail = document.getElementById('signupEmail').value;
            const signupPassword = document.getElementById('signupPassword').value;

            try {
                const response = await fetch(`${API_BASE_URL}/register`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        user_id: signupId,
                        password: signupPassword,
                        name: signupName,
                        email: signupEmail
                    })
                });

                const result = await response.json();
                if (response.ok) {
                    console.log('회원가입 성공:', result);
                    alert('회원가입 성공! 로그인 페이지로 이동합니다.');
                    window.location.href = '/login'; // 로그인 페이지로 이동
                } else {
                    console.error('회원가입 실패:', result.msg);
                    alert(`회원가입 실패: ${result.msg}`);
                }
            } catch (error) {
                console.error('네트워크 오류:', error);
                alert('회원가입 중 오류가 발생했습니다.');
            }
        });
    }
});