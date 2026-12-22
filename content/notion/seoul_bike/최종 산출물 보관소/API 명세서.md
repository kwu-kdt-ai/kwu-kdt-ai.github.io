---
id: 43e8f1a411a481c9ba2bcd0ebbca3e4b
제목: API 명세서
아이콘: 🔌
상위_페이지_id: 43e8f1a411a4818ebdb3f32051980bf5
순서: 430
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p>FastAPI 기반 REST API · 전체 명세는 Swagger 문서([배포 주소]/docs)에서 확인 · 로그인 후 JWT 액세스 토큰으로 역할별 접근 제어</p></div></div>
<ul>
<li>Swagger 문서 <a href="https://seoul-bike.168-110-15-196.sslip.io/docs">seoul-bike.168-110-15-196.sslip.io/docs</a></li>
<li>라우터 코드 <a href="https://github.com/kwu-kdt-ai/seoul_bike/tree/main/routers">routers/</a></li>
</ul>
<h2>인증 <code>auth.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/auth/login</code></td><td>역할별 로그인, JWT 액세스 토큰 발급</td></tr><tr><td>POST</td><td><code>/auth/signup</code></td><td>일반 회원 가입</td></tr><tr><td>GET</td><td><code>/auth/me</code></td><td>내 계정 정보 조회</td></tr></tbody></table></div>
<h2>대여소 · 대여 · 반납 <code>station.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/station/public/summary</code></td><td>비로그인 공개 요약 (대여소 수, 총 자전거 수, 금일 대여량)</td></tr><tr><td>GET</td><td><code>/station/stations</code></td><td>대여소 목록 조회 (자치구 · 재고 상태 필터)</td></tr><tr><td>GET</td><td><code>/station/stations/{station_id}</code></td><td>대여소 상세 조회</td></tr><tr><td>GET</td><td><code>/station/districts</code></td><td>자치구별 목록 및 보유 대수</td></tr><tr><td>POST</td><td><code>/station/rentals</code></td><td>자전거 대여 (QR 스캔 또는 수동 입력)</td></tr><tr><td>PATCH</td><td><code>/station/rentals/{rental_id}/return</code></td><td>자전거 반납, 이동 거리 · 소요 시간 · 탄소 절감량 계산</td></tr><tr><td>GET</td><td><code>/station/rentals/active</code></td><td>현재 대여 중인 자전거 조회</td></tr><tr><td>GET</td><td><code>/station/rentals/me</code></td><td>내 대여 · 반납 이력 조회 (연 · 월 필터)</td></tr><tr><td>GET</td><td><code>/station/favorites</code></td><td>즐겨찾기 대여소 목록</td></tr><tr><td>POST</td><td><code>/station/favorites</code></td><td>즐겨찾기 추가</td></tr><tr><td>DELETE</td><td><code>/station/favorites/{station_id}</code></td><td>즐겨찾기 삭제</td></tr><tr><td>POST</td><td><code>/station/reports</code></td><td>고장 신고 등록</td></tr></tbody></table></div>
<h2>수요 예측 <code>predict.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/predict/stations/{station_id}</code></td><td>챔피언 모델로 해당 대여소의 다음 1시간 일반 · 새싹 대여 · 반납 건수 예측</td></tr></tbody></table></div>
<h2>일반 회원 <code>user.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>PATCH</td><td><code>/user/login-id</code></td><td>아이디 변경</td></tr><tr><td>PATCH</td><td><code>/user/password</code></td><td>비밀번호 변경</td></tr><tr><td>DELETE</td><td><code>/user/me</code></td><td>회원 탈퇴 (soft delete)</td></tr></tbody></table></div>
<h2>기사 <code>driver.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/driver/orders</code></td><td>내게 배정된 지시서 목록 조회 (상태 필터)</td></tr><tr><td>PATCH</td><td><code>/driver/orders/batch</code></td><td>같은 대여소 고장 수거 지시서 일괄 시작 · 완료</td></tr><tr><td>PATCH</td><td><code>/driver/orders/{order_id}</code></td><td>단일 지시서 시작 · 완료, 완료 시 대여소 재고 갱신</td></tr></tbody></table></div>
<h2>관리자 <code>admin.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/admin/drivers</code></td><td>기사 목록 조회 (자치구 필터)</td></tr><tr><td>GET</td><td><code>/admin/dispatch</code></td><td>재배치 지시서 목록 조회 (상태 · 자치구 필터)</td></tr><tr><td>POST</td><td><code>/admin/dispatch</code></td><td>재배치 지시서 생성 및 기사 지정</td></tr><tr><td>GET</td><td><code>/admin/reports</code></td><td>고장 신고 목록 조회 (연결된 지시서 상태 포함)</td></tr><tr><td>POST</td><td><code>/admin/reports/dispatch</code></td><td>대여소 단위 미배정 고장 신고를 하나의 수거 지시서로 묶어 발송</td></tr></tbody></table></div>
<h2>데이터 분석 <code>analytics.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/analytics/hourly-demand</code></td><td>실시간 거치대 스냅샷 기반 시간대별 추정 대여량</td></tr><tr><td>GET</td><td><code>/analytics/weekly-demand</code></td><td>요일별 추정 대여량</td></tr><tr><td>GET</td><td><code>/analytics/stock-distribution</code></td><td>과포화 · 고갈 · 부족 · 적정 대여소 분포</td></tr><tr><td>GET</td><td><code>/analytics/today-summary</code></td><td>금일 대여량, 긴급 지시서 수, 과포화 대여소 수 요약</td></tr><tr><td>GET</td><td><code>/analytics/weather-summary</code></td><td>헤더 날씨 팝업용 오늘 · 어제 평균 기온 · 강수량 · 미세먼지 비교</td></tr><tr><td>GET</td><td><code>/analytics/flow</code></td><td>대여소 간 이동 흐름 (Sankey)</td></tr><tr><td>GET</td><td><code>/analytics/weather-index</code></td><td>시간대별 자전거 이용 적합도 지수 (0 ~ 100)</td></tr><tr><td>GET</td><td><code>/analytics/feature-importance</code></td><td>챔피언 모델 피처 중요도 (의미 그룹별 집계)</td></tr><tr><td>GET</td><td><code>/analytics/model-monitoring</code></td><td>전일 실제 대여량과 모델 예측치 비교 (야간 배치 결과)</td></tr><tr><td>GET</td><td><code>/analytics/carbon-summary</code></td><td>누적 탄소 절감량 · 이동 거리 · 평균 이용 시간</td></tr><tr><td>GET</td><td><code>/analytics/dispatch-efficiency</code></td><td>지시서 평균 처리 시간, 긴급 · 일반 건수 등 배차 효율</td></tr><tr><td>GET</td><td><code>/analytics/district-ranking</code></td><td>자치구별 추정 대여량 랭킹</td></tr></tbody></table></div>
<h2>기타 <code>config.py</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/config/kakao-js-key</code></td><td>Kakao Map JS SDK 로드용 앱 키 제공</td></tr></tbody></table></div>
