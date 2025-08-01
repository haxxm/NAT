// static/js/calendar.js

document.addEventListener('DOMContentLoaded', () => {
    const today = new Date();
    let currentYear = today.getFullYear();
    let currentMonth = today.getMonth(); // 0부터 시작
    const daysGrid = document.getElementById('daysGrid');
    const yearDisplay = document.getElementById('year');
    const monthDisplay = document.getElementById('month');
    const schedulePopup = document.getElementById('schedulePopup');
    const scheduleOverlay = document.getElementById('scheduleOverlay');
    const saveScheduleBtn = document.getElementById('saveScheduleBtn');
    const scheduleTitleInput = document.getElementById('titleInput');
    const scheduleColorSelect = document.getElementById('colorSelect');
    const scheduleDateText = document.getElementById('popupDateText');
    const API_BASE_URL = 'http://localhost:5000/api/calendar';

    let selectedDate = null;
    let scheduleMap = {};

    // 캘린더 데이터 불러오기
    async function fetchSchedules() {
        try {
            const response = await fetch(`${API_BASE_URL}/json-data`);
            if (!response.ok) {
                throw new Error('Failed to fetch schedules');
            }
            const data = await response.json();
            
            // schedules 배열을 날짜별로 매핑
            scheduleMap = {};
            data.schedules.forEach(schedule => {
                const date = schedule.date_info.split('T')[0];
                if (!scheduleMap[date]) {
                    scheduleMap[date] = [];
                }
                scheduleMap[date].push(schedule);
            });
            console.log('Schedules fetched and mapped:', scheduleMap);
            renderCalendar();
        } catch (error) {
            console.error('Error fetching schedules:', error);
            alert('일정 데이터를 불러오는 데 실패했습니다.');
        }
    }

    // 일정 추가하기
    async function addSchedule(scheduleData) {
        try {
            // 이 부분은 API 구현이 필요합니다.
            // 예를 들어, 새로운 API 엔드포인트에 POST 요청을 보냅니다.
            // const response = await fetch(`${API_BASE_URL}/add-schedule`, {
            //     method: 'POST',
            //     headers: { 'Content-Type': 'application/json' },
            //     body: JSON.stringify(scheduleData)
            // });

            // if (!response.ok) {
            //     throw new Error('Failed to add schedule');
            // }

            // const newSchedule = await response.json();
            // console.log('일정 추가 성공:', newSchedule);
            // alert('일정이 성공적으로 추가되었습니다!');
            // fetchSchedules(); // 일정 다시 불러오기
            
            // 현재는 API가 없으므로 로컬에서 처리합니다.
            const date = new Date(scheduleData.date_info).toISOString().split('T')[0];
            if (!scheduleMap[date]) {
                scheduleMap[date] = [];
            }
            scheduleMap[date].push(scheduleData);
            alert('일정이 로컬에 추가되었습니다!');
            renderCalendar();

        } catch (error) {
            console.error('Error adding schedule:', error);
            alert('일정 추가에 실패했습니다.');
        }
    }

    // 캘린더 렌더링 함수
    function renderCalendar() {
        // ... (기존 캘린더 렌더링 로직)
        daysGrid.innerHTML = '';
        const firstDay = new Date(currentYear, currentMonth, 1).getDay();
        const daysInMonth = new Date(currentYear, currentMonth + 1, 0).getDate();

        yearDisplay.innerText = currentYear;
        monthDisplay.innerText = `${currentMonth + 1}`;

        for (let i = 0; i < firstDay; i++) {
            daysGrid.innerHTML += '<div></div>';
        }

        for (let day = 1; day <= daysInMonth; day++) {
            const dayCell = document.createElement('div');
            dayCell.className = 'day-cell';
            dayCell.innerText = day;
            
            const fullDate = `${currentYear}-${String(currentMonth + 1).padStart(2, '0')}-${String(day).padStart(2, '0')}`;
            
            if (scheduleMap[fullDate]) {
                const scheduleDot = document.createElement('div');
                scheduleDot.className = 'schedule-dot';
                dayCell.appendChild(scheduleDot);
            }
            
            dayCell.onclick = () => openSchedulePopup(day);
            daysGrid.appendChild(dayCell);
        }
    }

    // 월 변경 함수
    window.changeMonth = function(delta) {
        currentMonth += delta;
        if (currentMonth < 0) {
            currentMonth = 11;
            currentYear--;
        } else if (currentMonth > 11) {
            currentMonth = 0;
            currentYear++;
        }
        renderCalendar();
    };

    // 일정 팝업 열기
    window.openSchedulePopup = function(day) {
        selectedDate = new Date(currentYear, currentMonth, day);
        scheduleDateText.innerText = `${currentMonth + 1}월 ${day}일`;
        schedulePopup.style.display = 'flex';
        scheduleOverlay.style.display = 'block';
    };

    // 일정 팝업 닫기
    window.closeSchedulePopup = function() {
        schedulePopup.style.display = 'none';
        scheduleOverlay.style.display = 'none';
    };

    // 일정 저장 버튼 이벤트
    saveScheduleBtn.addEventListener('click', () => {
        const title = scheduleTitleInput.value;
        const color = scheduleColorSelect.value;
        
        if (!title) {
            alert('일정 제목을 입력해주세요.');
            return;
        }

        const newSchedule = {
            title: title,
            date_info: selectedDate,
            color_tag: color,
            is_all_day: false,
            memo: '',
            participants: []
        };
        
        // API를 통해 일정 추가
        addSchedule(newSchedule);
        
        closeSchedulePopup();
        scheduleTitleInput.value = '';
    });
    
    // 초기 캘린더 렌더링 및 데이터 로드
    fetchSchedules();
});

// 기타 팝업 함수들...
function openPicker() {
    document.getElementById('popup').style.display = 'block';
    document.getElementById('overlay').style.display = 'block';
}

function closePicker() {
    document.getElementById('popup').style.display = 'none';
    document.getElementById('overlay').style.display = 'none';
}

function applyPicker() {
    closePicker();
    // 실제 로직 추가 필요
}