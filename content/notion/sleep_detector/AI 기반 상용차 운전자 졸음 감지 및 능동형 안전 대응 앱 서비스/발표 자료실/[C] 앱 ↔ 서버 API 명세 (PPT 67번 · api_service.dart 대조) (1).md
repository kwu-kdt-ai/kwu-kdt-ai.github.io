---
id: 8008f1a411a48250853f8100ceacfbb0
제목: '[C] 앱 ↔ 서버 API 명세 (PPT 67번 · api_service.dart 대조) (1)'
아이콘: 💜
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1150
형식: html
---

<ul>
<li>운행 시작 · POST /drive/start · startDrive · 운행 시작 (2 · 3단계 유지)</li>
<li>개인 기준 · POST /drive/calibrate · sendCalibration · 정면 사진 → 서버 EAR 기준</li>
<li>졸음 판정 · POST /detect · sendDetect · 사진 · 눈 값 · 위치 → 단계 · 음성 · 퀴즈</li>
<li>상태 확인 · POST /drive/ping (30초) · GET /drive/state · sendPing · fetchDriveState · PERCLOS → 단계 · 휴게 알림 · 운전 시간</li>
<li>3단계 응답 · POST /drive/wake · sendWake · [깨어 있어요] 누름 · 걸린 초</li>
<li>음성 퀴즈 · POST /quiz/answer · submitAnswer · 말한 답 → 통과 · 다음 문제</li>
<li>휴식 · POST /drive/rest · /drive/resume · startRest · resumeDrive · 15분 · 재개 단계</li>
<li>운행 종료 · POST /drive/end · GET /drive/report/{id} · endDrive · fetchDriveReport · AI 리포트</li>
<li>경고 목록 · GET /events/my · fetchMyEvents · 기록 · 알림 · 운행별 묶음 · MY 분석</li>
<li>경고 사진 · GET /events/{id}/photo · fetchEventPhoto · AI 보고서 사진 (본인만)</li>
<li>규정 질문 · POST /chat · sendChat · 질문 → 답 · 근거</li>
<li>쉼터 거리 · POST /rest-areas/road-distance · fetchRoadDistances · 좌표 → 도로 거리 · 시간</li>
<li>초안에서 빠졌던 것 추가: startDrive · sendWake · fetchEventPhoto</li>
<li>로그인 · 회원가입 · 내 정보: lib/services/auth_service.dart (/users/…)</li>
</ul>
