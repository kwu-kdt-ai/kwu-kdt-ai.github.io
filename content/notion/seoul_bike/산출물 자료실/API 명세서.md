---
id: 43e8f1a411a480cabdd7f718b440e3a2
제목: API 명세서
아이콘: /notion/icons/code_gray.svg
상위_페이지_id: 43e8f1a411a480fa9df9e95817d771b5
순서: 540
형식: html
---

<blockquote class="n-quote"><p>FastAPI 기반 v1.0 REST API 40개의 경로, 권한, 요청과 응답 정리</p></blockquote>
<h2>1️⃣ 공통 규칙</h2>
<ul>
<li>서버 실행 후 Swagger 문서(<code>/docs</code>)에서 전체 명세 확인</li>
<li>화면과 API가 같은 서버에서 제공되어 화면은 <code>/auth/login</code>처럼 경로만으로 호출</li>
<li>로그인 후 받은 JWT 액세스 토큰을 <code>Authorization: Bearer 토큰</code> 헤더로 전송</li>
<li>토큰은 HS256 서명, 유효 시간 60분, 사용자 번호와 역할 포함</li>
<li>요청과 응답은 JSON, 시간은 한국 시간 기준</li>
<li>라우터 코드: <a href="https://github.com/kwu-kdt-ai/seoul_bike/tree/v1.0/routers"><code>routers/</code></a>, 스키마: <a href="https://github.com/kwu-kdt-ai/seoul_bike/tree/v1.0/schema"><code>schema/</code></a></li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>권한 표기</th><th>의미</th></tr></thead><tbody><tr><td>공개</td><td>토큰 없이 호출 가능</td></tr><tr><td>로그인</td><td>역할과 상관없이 로그인한 활성 계정</td></tr><tr><td>일반 회원</td><td><code>role = user</code></td></tr><tr><td>기사</td><td><code>role = driver</code></td></tr><tr><td>관리자</td><td><code>role = admin</code></td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>상태 코드</th><th>상황</th></tr></thead><tbody><tr><td>400</td><td>요청 값은 맞지만 처리할 수 없는 경우 (담당 기사 미지정, 자전거 ID 불일치 등)</td></tr><tr><td>401</td><td>토큰 없음, 만료, 잘못된 토큰, 탈퇴 계정, 로그인 정보 불일치</td></tr><tr><td>403</td><td>역할 권한 없음</td></tr><tr><td>404</td><td>대여소, 대여 기록, 지시서를 찾을 수 없음</td></tr><tr><td>409</td><td>상태 충돌 (이미 대여 중, 재고 없음, 이미 반납됨, 미배정 신고 없음 등)</td></tr><tr><td>422</td><td>요청 형식 검증 실패 (Pydantic)</td></tr></tbody></table></div>
<h2>2️⃣ 라우터 구성</h2>
<pre class="mermaid">flowchart LR
    MAIN["main.py"] --&gt; AUTH["/auth&lt;br/&gt;인증 3개"]
    MAIN --&gt; CONF["/config&lt;br/&gt;설정 1개"]
    MAIN --&gt; PRED["/predict&lt;br/&gt;수요 예측 1개"]
    MAIN --&gt; ST["/station&lt;br/&gt;대여소, 대여 12개"]
    MAIN --&gt; USR["/user&lt;br/&gt;회원 3개"]
    MAIN --&gt; ADM["/admin&lt;br/&gt;관리자 5개"]
    MAIN --&gt; DRV["/driver&lt;br/&gt;기사 3개"]
    MAIN --&gt; ANA["/analytics&lt;br/&gt;데이터 분석 12개"]
    MAIN --&gt; STATIC["/static&lt;br/&gt;화면 파일"]</pre>
<h2>3️⃣ 인증 <code>/auth</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/auth/login</code></td><td>공개</td><td>아이디, 비밀번호, 역할로 로그인 후 액세스 토큰 발급</td></tr><tr><td>POST</td><td><code>/auth/signup</code></td><td>공개</td><td>일반 회원 가입</td></tr><tr><td>GET</td><td><code>/auth/me</code></td><td>로그인</td><td>내 계정 정보 조회</td></tr></tbody></table></div>
<details class="n-toggle"><summary>요청과 응답</summary><div class="n-tb"><pre><code class="language-json">// POST /auth/login 요청
{ "login_id": "아이디", "password": "(가림)", "role": "user" }

// 응답
{
  "access_token": "토큰",
  "token_type": "bearer",
  "user_id": 1,
  "role": "user",
  "name": "이름",
  "district_id": null,
  "district_name": null
}

// POST /auth/signup 요청
{
  "login_id": "아이디",
  "password": "(가림)",
  "password_confirm": "비밀번호",
  "name": "이름",
  "email": "이메일"
}</code></pre>
<ul>
<li>역할은 <code>admin</code>, <code>driver</code>, <code>user</code> 가운데 하나이며, 계정의 역할과 다르면 로그인 실패</li>
<li>비밀번호 규칙: 8 ~ 16자, 영문, 숫자, 특수문자 각각 포함, 확인 값 일치</li>
</ul></div></details>
<h2>4️⃣ 대여소, 대여, 반납 <code>/station</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/station/public/summary</code></td><td>공개</td><td>로그인 화면용 요약 (대여소 수, 총 자전거 수, 금일 대여량)</td></tr><tr><td>GET</td><td><code>/station/stations</code></td><td>로그인</td><td>대여소 목록과 재고 상태 (자치구, 재고 상태 필터)</td></tr><tr><td>GET</td><td><code>/station/stations/{station_id}</code></td><td>로그인</td><td>대여소 상세 (주소 포함)</td></tr><tr><td>GET</td><td><code>/station/districts</code></td><td>로그인</td><td>자치구 목록과 보유 자전거 수</td></tr><tr><td>POST</td><td><code>/station/rentals</code></td><td>일반 회원</td><td>자전거 대여 (QR 스캔 또는 ID 입력)</td></tr><tr><td>PATCH</td><td><code>/station/rentals/{rental_id}/return</code></td><td>일반 회원</td><td>자전거 반납, 이동 거리, 이용 시간, 탄소 절감량 계산</td></tr><tr><td>GET</td><td><code>/station/rentals/active</code></td><td>일반 회원</td><td>현재 대여 중인 자전거</td></tr><tr><td>GET</td><td><code>/station/rentals/me</code></td><td>일반 회원</td><td>내 대여 및 반납 이력 (연, 월 필터)</td></tr><tr><td>GET</td><td><code>/station/favorites</code></td><td>일반 회원</td><td>즐겨찾기 대여소 목록</td></tr><tr><td>POST</td><td><code>/station/favorites</code></td><td>일반 회원</td><td>즐겨찾기 추가</td></tr><tr><td>DELETE</td><td><code>/station/favorites/{station_id}</code></td><td>일반 회원</td><td>즐겨찾기 삭제</td></tr><tr><td>POST</td><td><code>/station/reports</code></td><td>일반 회원</td><td>고장 신고 등록</td></tr></tbody></table></div>
<details class="n-toggle"><summary>요청 값</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>API</th><th>쿼리 또는 본문</th></tr></thead><tbody><tr><td><code>GET /station/stations</code></td><td><code>district_id</code>(1 ~ 4), <code>stock_level</code>(고갈, 부족, 적정, 과포화, 쉼표로 여러 개)</td></tr><tr><td><code>GET /station/rentals/me</code></td><td><code>year</code>, <code>month</code></td></tr><tr><td><code>POST /station/rentals</code></td><td><code>station_id</code>, <code>bike_id</code>, <code>bike_type</code>(general, sprout)</td></tr><tr><td><code>PATCH .../return</code></td><td><code>return_station_id</code>, <code>bike_id</code></td></tr><tr><td><code>POST /station/favorites</code></td><td><code>station_id</code></td></tr><tr><td><code>POST /station/reports</code></td><td><code>bike_id</code>, <code>station_id</code>, <code>issue</code></td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary>대여소 응답 항목 (<code>StationOut</code>)</summary><div class="n-tb"><ul>
<li>식별: <code>station_id</code>, <code>name</code></li>
<li>위치: <code>district_id</code>, <code>district_name</code>, <code>neighborhood_name</code>, <code>lat</code>, <code>lon</code>, <code>map_x</code>, <code>map_y</code></li>
<li>재고: <code>capacity</code>, <code>general_bike_cnt</code>, <code>sprout_bike_cnt</code>, <code>broken_bike_cnt</code>, <code>total_bikes</code></li>
<li>상태: <code>stock_level</code> (고갈, 부족, 적정, 과포화)</li>
</ul></div></details>
<ul>
<li>대여: 한 회원당 동시에 한 대, 이미 대여 중인 자전거와 재고 0대 대여소는 409</li>
<li>대여 재고 감소는 "재고 1대 이상" 조건을 건 UPDATE로 처리해 동시 요청에도 음수 방지</li>
<li>반납: 대여 때와 다른 자전거 ID면 400, 이미 반납된 대여면 409</li>
<li>탄소 절감량: 두 대여소 사이 직선거리 × 0.21 kg</li>
</ul>
<h2>5️⃣ 수요 예측 <code>/predict</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/predict/stations/{station_id}</code></td><td>공개</td><td>챔피언 모델로 다음 1시간 일반, 새싹 대여 및 반납 건수 예측</td></tr></tbody></table></div>
<details class="n-toggle"><summary>응답</summary><div class="n-tb"><pre><code class="language-json">{
  "station_id": "대여소 ID",
  "target_datetime": "다음 정각 (예측 대상 시각)",
  "general_rent_cnt": 0,
  "sprout_rent_cnt": 0,
  "general_rtn_cnt": 0,
  "sprout_rtn_cnt": 0
}</code></pre>
<ul>
<li>예측값은 반올림 후 음수는 0으로 보정</li>
<li><code>station_loc</code> 또는 <code>infra_master</code>에 없는 대여소면 404</li>
</ul></div></details>
<p><span style="background:rgba(120,120,120,.12);">⚠ v1.0 화면에서는 이 API를 직접 호출하지 않음 (모델 결과는 </span><span style="background:rgba(120,120,120,.12);"><code>/analytics/model-monitoring</code></span><span style="background:rgba(120,120,120,.12);">으로 확인)</span></p>
<h2>6️⃣ 회원 <code>/user</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>PATCH</td><td><code>/user/login-id</code></td><td>로그인</td><td>아이디 변경 (본문 <code>new_login_id</code>)</td></tr><tr><td>PATCH</td><td><code>/user/password</code></td><td>로그인</td><td>비밀번호 변경 (본문 <code>current_password</code>, <code>new_password</code>)</td></tr><tr><td>DELETE</td><td><code>/user/me</code></td><td>일반 회원</td><td>회원 탈퇴 (soft delete, <code>is_active = false</code>)</td></tr></tbody></table></div>
<ul>
<li>아이디 변경 화면은 일반 회원에게만 표시</li>
</ul>
<h2>7️⃣ 기사 <code>/driver</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/driver/orders</code></td><td>기사</td><td>내게 배정된 지시서 목록 (상태 필터)</td></tr><tr><td>PATCH</td><td><code>/driver/orders/batch</code></td><td>기사</td><td>같은 대여소 고장 수거 지시서 일괄 시작 및 완료</td></tr><tr><td>PATCH</td><td><code>/driver/orders/{order_id}</code></td><td>기사</td><td>단일 지시서 시작 및 완료, 완료 시 대여소 재고 갱신</td></tr></tbody></table></div>
<details class="n-toggle"><summary>요청 값</summary><div class="n-tb"><pre><code class="language-json">// PATCH /driver/orders/{order_id}
{ "action": "start" }

// PATCH /driver/orders/batch
{ "order_ids": [1, 2], "action": "complete" }</code></pre>
<ul>
<li><code>action</code>: <code>start</code>(대기 ⇒ 진행중), <code>complete</code>(진행중 ⇒ 완료)</li>
<li>진행 중인 지시서가 이미 있으면 새 지시서 시작 불가</li>
<li>일괄 처리는 같은 대여소의 고장 수거 지시서끼리만 가능</li>
<li>완료 시 재배치는 수거 대여소 재고 감소, 배치 대여소 재고 증가 (정원 초과 불가), 고장 수거는 고장 자전거 수만 감소</li>
</ul></div></details>
<h2>8️⃣ 관리자 <code>/admin</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/admin/drivers</code></td><td>관리자</td><td>기사 목록 (자치구 필터)</td></tr><tr><td>GET</td><td><code>/admin/dispatch</code></td><td>관리자</td><td>재배치 지시서 목록 (상태, 자치구 필터)</td></tr><tr><td>POST</td><td><code>/admin/dispatch</code></td><td>관리자</td><td>재배치 지시서 생성 및 기사 지정</td></tr><tr><td>GET</td><td><code>/admin/reports</code></td><td>관리자</td><td>고장 신고 목록 (연결된 지시서 상태, 담당 기사 포함)</td></tr><tr><td>POST</td><td><code>/admin/reports/dispatch</code></td><td>관리자</td><td>대여소 단위 미배정 고장 신고를 하나의 수거 지시서로 묶어 발송</td></tr></tbody></table></div>
<details class="n-toggle"><summary>요청 값</summary><div class="n-tb"><pre><code class="language-json">// POST /admin/dispatch
{
  "from_station_id": "수거 대여소 ID",
  "to_station_id": "배치 대여소 ID",
  "general_qty": 3,
  "sprout_qty": 1,
  "driver_id": 2,
  "is_emergency": false
}

// POST /admin/reports/dispatch
{ "station_id": "고장 신고 대여소 ID", "driver_id": 2 }</code></pre>
<ul>
<li>담당 기사(<code>driver_id</code>)가 없으면 400</li>
<li>고장 수거 지시서는 수거, 배치 대여소가 같고 수량에 묶인 신고 건수 저장</li>
<li>묶을 미배정 신고가 없으면 409</li>
</ul></div></details>
<h2>9️⃣ 데이터 분석 <code>/analytics</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/analytics/today-summary</code></td><td>관리자</td><td>금일 대여량, 긴급 지시서 수, 과포화 대여소 수</td></tr><tr><td>GET</td><td><code>/analytics/hourly-demand</code></td><td>관리자</td><td>실시간 거치 스냅샷 기반 시간대별 추정 대여량</td></tr><tr><td>GET</td><td><code>/analytics/weekly-demand</code></td><td>관리자</td><td>요일별 추정 대여량</td></tr><tr><td>GET</td><td><code>/analytics/stock-distribution</code></td><td>관리자</td><td>적정, 부족, 고갈, 과포화 대여소 분포</td></tr><tr><td>GET</td><td><code>/analytics/flow</code></td><td>관리자</td><td>대여소 간 이동 흐름 (Sankey, 기본 상위 30개)</td></tr><tr><td>GET</td><td><code>/analytics/weather-index</code></td><td>관리자</td><td>시간대별 자전거 이용 적합도 지수 (0 ~ 100)</td></tr><tr><td>GET</td><td><code>/analytics/feature-importance</code></td><td>관리자</td><td>챔피언 모델 피처 중요도 (의미 그룹별 집계, 기본 타깃 일반 대여)</td></tr><tr><td>GET</td><td><code>/analytics/model-monitoring</code></td><td>관리자</td><td>전일 실제 대여량과 모델 예측치 비교 (야간 배치 결과)</td></tr><tr><td>GET</td><td><code>/analytics/carbon-summary</code></td><td>관리자</td><td>누적 탄소 절감량, 이동 거리, 평균 이용 시간, 완료 대여 수</td></tr><tr><td>GET</td><td><code>/analytics/dispatch-efficiency</code></td><td>관리자</td><td>평균 처리 시간, 긴급 및 일반 건수, 완료 및 대기 건수</td></tr><tr><td>GET</td><td><code>/analytics/district-ranking</code></td><td>관리자</td><td>자치구별 추정 대여량 랭킹</td></tr><tr><td>GET</td><td><code>/analytics/weather-summary</code></td><td>로그인</td><td>헤더 날씨 팝업용 오늘, 어제 평균 기온, 강수량, 미세먼지 비교</td></tr></tbody></table></div>
<ul>
<li>자치구 필터: 대부분 <code>district_id</code> 쿼리 사용 (없으면 서울시 전체)</li>
<li><code>flow</code>는 <code>limit</code>, <code>feature-importance</code>는 <code>target</code> 쿼리 추가</li>
</ul>
<h2>🔟 기타 <code>/config</code></h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>권한</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/config/kakao-js-key</code></td><td>공개</td><td>카카오맵 JS SDK 로드용 앱 키 전달</td></tr></tbody></table></div>
<ul>
<li>카카오맵 SDK 키는 브라우저에 노출되는 값이라 카카오 콘솔의 도메인 등록으로 보호</li>
</ul>
<h2>작업 기록</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>날짜</th><th>내용</th></tr></thead><tbody><tr><td>07.08</td><td>FastAPI 뼈대(auth, routers, schema) 첫 업로드</td></tr><tr><td>07.28</td><td>백엔드, 모델 서빙, 카카오맵 연동 완료, 통합 코드에 라우터 8개 포함</td></tr><tr><td>07.28</td><td>발표 정리 분담: 권덕윤 사용 API 정리, 엔드포인트 표와 다이어그램, 라우터 요청과 응답 구조, 키 관리와 출처</td></tr><tr><td>07.30</td><td>권덕윤 API와 DB 발표 자료(ERD 추가 v3) 공유, README 남은 항목에 API 주요 엔드포인트(Swagger 기준) 포함</td></tr><tr><td>08.01</td><td>실시간 대여소 흐름 서빙 추가, 분석 API 개편</td></tr><tr><td>08.02</td><td>README에 API 표 정리</td></tr></tbody></table></div>
<h2>관련 문서</h2>
<ul>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a4811c8caedc97edcd4195">시스템 아키텍처도</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a4817b9c72ff9c3161f820">DB 설계서</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a48113827be9798bca8985">화면 설계서</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a48197b4c2feebca24d532">기능 명세서</a></li>
</ul>
