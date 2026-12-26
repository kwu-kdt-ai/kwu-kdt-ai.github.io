---
id: 4428f1a411a48107b4d3c387e2c151c2
제목: GitHub 협업 및 ERD, 권한 설계
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 4428f1a411a481b8ba51000bcb5ee75c
날짜: '2026-07-20'
담당자:
- 권덕윤
- 김세호
- 박은비
- 장수연
형식: html
---

<h2>오늘의 목표</h2>
<blockquote class="n-quote"><p>GitHub 협업 환경 구축 및 ERD, 권한 설계</p></blockquote>
<h2>멤버별 스크럼</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>이름</th><th>어제 한 일</th><th>오늘 할 일</th><th>막힌 점</th></tr></thead><tbody><tr><th>권덕윤</th><td>-</td><td>  • MLflow 등록 모델 로딩 방식 확인<br/>  • 예측 API(<code>/predict</code>) 요청, 응답 스펙 초안<br/>  • 역할별 권한 검사 데코레이터(<code>@require_role</code>)</td><td>-</td></tr><tr><th>김세호</th><td>-</td><td>  • 관리자 외 담당 화면 선택</td><td>-</td></tr><tr><th>박은비</th><td>  • XGBoost 모델 MLflow 저장 오류 해결</td><td>  • GitHub 유의사항 노션 정리 및 브랜치 실습 안내<br/>  • <code>feature/district-admin</code> 브랜치 첫 커밋<br/>  • 피그마 화면 정리</td><td>-</td></tr><tr><th>장수연</th><td>  • 권덕윤 모델 데이터 누락 수정<br/>  • <code>baseline.ipynb</code> 수정</td><td>  • 베이스라인 학습 마무리<br/>  • ERD 초안(5개 테이블) 및 권한 설계<br/>  • 역할별 화면 기능 명세, README 첫 작성</td><td>  • LightGBM 코드 문제 ⇒ 재작성 필요(미해결)<br/>  • 모델 학습 중인 PC에서 클론 시 파일 꼬임 우려 ⇒ 다른 PC에서 GitHub 작업</td></tr><tr><th>전지혜</th><td>-</td><td>-</td><td>-</td></tr></tbody></table></div>
<h2>팀 공지</h2>
<ul>
<li>이날부터 GitHub 협업 시작, 담당 페이지별 <code>feature/...</code> 브랜치에서 작업</li>
<li>브랜치 작업 순서: main 이동 ⇒ pull ⇒ 본인 브랜치 생성 ⇒ 브랜치 확인</li>
<li>07.22(수) 오후 풀스택 중간 점검 예정</li>
<li>07.21(화)까지 화면 HTML 거의 완성, 오전부터 출석</li>
<li>최종 발표 8월 확정, 발표 당일 전원 출석 필요</li>
</ul>
