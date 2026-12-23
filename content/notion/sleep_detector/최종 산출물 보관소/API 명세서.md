---
id: f6b8f1a411a48207a2c0814719cc6989
제목: API 명세서
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1760
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p><b>공통 규칙</b> / <b>전체 목록</b>(46개) / <b>계정 및 로그인</b> / <b>운행 및 감지</b> / <b>경고</b> / <b>관리자</b> / <b>규정 도우미, 졸음쉼터, 서버 상태</b></p></div></div>
<h2>1⃣ 공통 규칙</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>서버</b></td><td>FastAPI, 배포 주소 <code>https://sleepdetector-production.up.railway.app</code></td></tr><tr><td><b>자동 문서</b></td><td>서버 주소 뒤 <code>/docs</code> (Swagger UI)에서 직접 호출 가능</td></tr><tr><td><b>인증</b></td><td>  • <code>Authorization: Bearer {access_token}</code> (로그인 응답의 JWT)<br/>  • 유효 기간 12시간<br/>  • <code>/drive/ping</code> 호출 시 남은 시간이 6시간 미만이면 새 토큰 함께 전달</td></tr><tr><td><b>요청 형식</b></td><td>  • JSON<br/>  • 사진을 올리는 <code>/detect</code>, <code>/drive/calibrate</code>, <code>/quiz/no-response-photo</code>, <code>/users/me/photo</code>는 <code>multipart/form-data</code></td></tr><tr><td><b>시각</b></td><td>ISO 8601 문자열 (예: <code>2026-11-24T08:43:17</code>), 서버 시각 기준</td></tr><tr><td><b>오류 형식</b></td><td><code>{"detail": "오류 문구"}</code>, 앱 화면에 그대로 표시할 수 있도록 한국어 문구 사용</td></tr></tbody></table></div>
<h3>1-1. 공통 오류 코드</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>401</b></td><td>토큰 없음, 잘못된 토큰 또는 만료된 토큰</td></tr><tr><td><b>403</b></td><td>관리자가 아닌 사용자의 관리자 전용 API 호출</td></tr><tr><td><b>404</b></td><td>토큰의 사용자가 DB에 없음 (재로그인 필요)</td></tr><tr><td><b>422</b></td><td>요청 칸 누락 또는 형식 오류 (detail은 목록 형태)</td></tr></tbody></table></div>
<hr/>
<h2>2⃣ 전체 목록 (46개)</h2>
<p>인증 칸의 의미</p>
<ul>
<li><b>없음</b>: 로그인 없이 호출 가능</li>
<li><b>필수</b>: 로그인한 사용자만 호출 가능</li>
<li><b>관리자</b>: role이 admin인 사용자만 호출 가능</li>
</ul>
<h3>2-1. 계정 및 로그인 (19개)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>메서드</b></th><th><b>경로</b></th><th><b>설명</b></th><th><b>인증</b></th></tr></thead><tbody><tr><td><b>POST</b></td><td>/users/employee/check</td><td>사번 확인 (앱 가입 1단계)</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/phone/send</td><td>전화번호 인증번호 발송 (시연용: 문자 대신 응답에 번호 포함)</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/phone/verify</td><td>전화번호 인증번호 확인 → phone_token</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/email/send</td><td>이메일 인증번호 발송</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/email/verify</td><td>이메일 인증번호 확인 → email_token</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/signup</td><td>회원가입</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/login</td><td>이메일 로그인 → JWT</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/google</td><td>구글 로그인 → JWT</td><td>없음</td></tr><tr><td><b>GET</b></td><td>/users/google/config</td><td>관리자 웹 구글 로그인용 Firebase 웹 설정</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/find-email</td><td>이메일 찾기 (전화번호 인증 후)</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/users/password/reset</td><td>비밀번호 찾기 (이메일 인증 후 새 비밀번호 설정)</td><td>없음</td></tr><tr><td><b>GET</b></td><td>/users/me</td><td>내 정보 조회</td><td>필수</td></tr><tr><td><b>PATCH</b></td><td>/users/me</td><td>이름, 전화번호, 차량번호, 사번 수정</td><td>필수</td></tr><tr><td><b>PUT</b></td><td>/users/me/password</td><td>비밀번호 변경</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/users/me/email/request</td><td>이메일 변경 인증번호 발송</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/users/me/email/confirm</td><td>이메일 변경 확인</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/users/me/photo</td><td>프로필 사진 업로드</td><td>필수</td></tr><tr><td><b>GET</b></td><td>/users/me/photo</td><td>프로필 사진 조회</td><td>필수</td></tr><tr><td><b>DELETE</b></td><td>/users/me/photo</td><td>프로필 사진 삭제</td><td>필수</td></tr></tbody></table></div>
<h3>2-2. 운행 및 감지 (12개)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>메서드</b></th><th><b>경로</b></th><th><b>설명</b></th><th><b>인증</b></th></tr></thead><tbody><tr><td><b>POST</b></td><td>/drive/start</td><td>운행 시작</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/drive/calibrate</td><td>출발 전 눈 기준 측정 (사진 1장씩 전송, 5장이 모이면 완성)</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/detect</td><td>졸음 의심 사진 확인 → 단계, 안내 음성, 경고 저장</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/quiz/answer</td><td>운전 중 음성 퀴즈 채점</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/quiz/no-response-photo</td><td>퀴즈 2번 실패 순간의 사진을 '퀴즈 응답 없음' 경고에 첨부</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/drive/ping</td><td>30초마다 호출 (단계, 연속 운전 시간, 휴게 알림)</td><td>필수</td></tr><tr><td><b>GET</b></td><td>/drive/state</td><td>앱 재실행 시 이어 갈 운행 상태</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/drive/rest</td><td>[정차했어요] 휴식 시작</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/drive/resume</td><td>[운행 재개] 휴식 시간 확인 후 단계 조정</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/drive/wake</td><td>3단계 [깨어 있어요] 응답 기록</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/drive/end</td><td>[운행 종료] 운행 리포트</td><td>필수</td></tr><tr><td><b>GET</b></td><td>/drive/report/{report_id}</td><td>운행 리포트의 AI 문장 (응답 이후 작성)</td><td>필수</td></tr></tbody></table></div>
<h3>2-3. 경고 (3개)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>메서드</b></th><th><b>경로</b></th><th><b>설명</b></th><th><b>인증</b></th></tr></thead><tbody><tr><td><b>GET</b></td><td>/events/my</td><td>내 경고 목록 (최신순)</td><td>필수</td></tr><tr><td><b>GET</b></td><td>/events/{event_id}/photo</td><td>졸음 확정 사진 (해당 경고의 기사 본인 또는 관리자)</td><td>필수</td></tr><tr><td><b>PATCH</b></td><td>/events/{event_id}/status</td><td>경고 처리 상태 변경</td><td>관리자</td></tr></tbody></table></div>
<h3>2-4. 관리자 (6개)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>메서드</b></th><th><b>경로</b></th><th><b>설명</b></th><th><b>인증</b></th></tr></thead><tbody><tr><td><b>GET</b></td><td>/admin/events</td><td>경고 목록 (단계 및 상태로 필터링) + 기사 연락처, 도로명 주소</td><td>관리자</td></tr><tr><td><b>GET</b></td><td>/admin/users</td><td>기사 목록 (연락처, 경고 수, 주행 중 여부)</td><td>관리자</td></tr><tr><td><b>GET</b></td><td>/admin/stats/stage</td><td>단계별 경고 수</td><td>관리자</td></tr><tr><td><b>GET</b></td><td>/admin/stats/hourly</td><td>시간대별 경고 수 (0 ~ 23시)</td><td>관리자</td></tr><tr><td><b>POST</b></td><td>/admin/signup/check</td><td>관리자 가입 1단계: 사번 확인</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/admin/signup</td><td>관리자 가입 2단계: 계정 생성</td><td>없음</td></tr></tbody></table></div>
<h3>2-5. 규정 도우미, 졸음쉼터, 서버 (6개)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>메서드</b></th><th><b>경로</b></th><th><b>설명</b></th><th><b>인증</b></th></tr></thead><tbody><tr><td><b>GET</b></td><td>/chat/hello</td><td>규정 도우미 첫 인사말</td><td>없음</td></tr><tr><td><b>POST</b></td><td>/chat</td><td>규정 도우미 질문 → 규정 근거 안에서만 답변</td><td>필수</td></tr><tr><td><b>POST</b></td><td>/rest-areas/road-distance</td><td>졸음쉼터까지 실제 도로 거리와 시간</td><td>필수</td></tr><tr><td><b>GET</b></td><td>/health</td><td>서버 상태와 눈 판정 모델 상태</td><td>없음</td></tr><tr><td><b>GET</b></td><td>/</td><td>서버 안내</td><td>없음</td></tr><tr><td><b>GET</b></td><td>/admin</td><td>관리자 웹 로그인 화면으로 이동</td><td>없음</td></tr></tbody></table></div>
<hr/>
<h2>3⃣ 계정 및 로그인</h2>
<h3>3-1. 가입 인증 흐름 (사번, 전화번호, 이메일)</h3>
<pre class="mermaid">flowchart LR
    A["1⃣ 사번 확인"] --&gt; B["2⃣ 전화번호&lt;br/&gt;인증번호 발송"] --&gt; C["3⃣ 전화번호&lt;br/&gt;인증번호 확인"] --&gt; D["4⃣ 이메일&lt;br/&gt;인증번호 발송"] --&gt; E["5⃣ 이메일&lt;br/&gt;인증번호 확인"] --&gt; F["6⃣ 회원가입"]</pre>
<ul>
<li>앱 회원가입 시 위 순서로 호출</li>
<li>전화번호 인증은 시연용으로, 문자 대신 응답에 인증번호(<code>demo_code</code>) 포함</li>
<li>이메일 인증은 서버에 메일 설정이 있으면 실제 메일 발송, 없으면 <code>demo_code</code>로 전달</li>
<li>인증번호 유효 시간 5분, 인증 토큰(<code>phone_token</code>, <code>email_token</code>) 유효 시간 30분</li>
<li>5번 틀리면 인증번호 재발급 필요</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>순서</b></th><th><b>API</b></th><th><b>요청</b></th><th><b>응답 및 오류</b></th></tr></thead><tbody><tr><td><b>1</b></td><td>POST /users/employee/check</td><td><code>{ "emp_no": "20260001" }</code></td><td>  • 200 <code>{ "ok": true, "emp_no": "20260001", "name": null }</code><br/>  • 404 등록되지 않은 사번이에요<br/>  • 409 이미 가입된 사번이에요</td></tr><tr><td><b>2</b></td><td>POST /users/phone/send</td><td><code>{ "phone": "010-1234-5678" }</code></td><td>200 <code>{ "sent": true, "demo": true, "demo_code": "622933", "expires_sec": 300 }</code></td></tr><tr><td><b>3</b></td><td>POST /users/phone/verify</td><td><code>{ "phone": "010-1234-5678", "code": "622933" }</code></td><td>  • 200 <code>{ "verified": true, "phone": "010-1234-5678", "phone_token": "..." }</code><br/>  • 400 인증번호가 맞지 않아요 / 만료됐어요 / 여러 번 틀렸어요</td></tr><tr><td><b>4</b></td><td>POST /users/email/send</td><td><code>{ "email": "driver2@example.com" }</code></td><td>  • 200 <code>{ "sent": true, "demo": false, "expires_sec": 300, "resend_after_sec": 60 }</code><br/>  • 429 같은 이메일 1분 간격 또는 1시간 5번 초과<br/>  • 503 메일 서버 오류</td></tr><tr><td><b>5</b></td><td>POST /users/email/verify</td><td><code>{ "email": "driver2@example.com", "code": "462722" }</code></td><td>  • 200 <code>{ "verified": true, "email": "driver2@example.com", "email_token": "..." }</code><br/>  • 400 인증번호 오류</td></tr><tr><td><b>6</b></td><td>POST /users/signup</td><td>emp_no, phone_token, email_token 함께 전송</td><td>201 (3-2 참고)</td></tr></tbody></table></div>
<h3>3-2. POST /users/signup</h3>
<ul>
<li>기사 앱 회원가입</li>
<li>전화번호와 차량번호는 정해진 형식으로 변환해 저장 (<code>01012345678</code> → <code>010-1234-5678</code>, <code>12가3456</code> → <code>12가 3456</code>)</li>
<li>비밀번호 규칙: 8자 이상, 영문 대문자, 소문자, 숫자, 특수문자 각 1개 이상 포함</li>
</ul>
<p><b>요청</b></p>
<pre><code class="language-json">{
  "email": "driver2@example.com",
  "password": "Driver2026!",
  "name": "홍길동",
  "phone": "01012345678",
  "vehicle_no": "12가3456",
  "privacy_agreed": true,
  "emp_no": "20260001",
  "phone_token": "...",
  "email_token": "..."
}</code></pre>
<p><b>응답 201</b></p>
<pre><code class="language-json">{
  "id": 2,
  "email": "driver2@example.com",
  "name": "홍길동",
  "role": "user",
  "phone": "010-1234-5678",
  "vehicle_no": "12가 3456",
  "emp_no": "20260001"
}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>400</b></td><td>  • 이메일, 전화번호 인증을 먼저 해 주세요<br/>  • 사번과 이름이 맞지 않아요</td></tr><tr><td><b>404</b></td><td>등록되지 않은 사번이에요</td></tr><tr><td><b>409</b></td><td>  • 이미 가입된 이메일이에요<br/>  • 이미 가입된 사번이에요</td></tr><tr><td><b>422</b></td><td>  • 비밀번호 규칙, 전화번호 또는 차량번호 형식 오류<br/>  • 개인정보 동의(privacy_agreed)가 false</td></tr></tbody></table></div>
<h3>3-3. POST /users/login</h3>
<p><b>요청</b></p>
<pre><code class="language-json">{ "email": "driver2@example.com", "password": "Driver2026!" }</code></pre>
<p><b>응답 200</b></p>
<pre><code class="language-json">{
  "success": true,
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": { "id": 2, "email": "driver2@example.com", "name": "홍길동", "role": "user",
            "phone": "010-1234-5678", "vehicle_no": "12가 3456", "emp_no": "20260001" }
}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>401</b></td><td>이메일 또는 비밀번호가 올바르지 않아요 (구글로 가입한 계정에 이메일 로그인을 시도한 경우 포함)</td></tr><tr><td><b>422</b></td><td>칸 누락, 이메일 형식 오류 또는 비밀번호 8자 미만</td></tr></tbody></table></div>
<h3>3-4. POST /users/google</h3>
<ul>
<li>앱과 관리자 웹의 구글 로그인</li>
<li>Firebase 로그인 완료 후 이메일, 이름, UID, 구글 인증 토큰(<code>id_token</code>) 전송</li>
<li>응답은 3-3 로그인과 동일</li>
</ul>
<p><b>요청</b></p>
<pre><code class="language-json">{
  "email": "g1@example.com",
  "name": "구글기사",
  "firebase_uid": "uid-abc-123",
  "id_token": "(Firebase ID 토큰)",
  "admin_only": false
}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>경우</b></th><th><b>동작</b></th></tr></thead><tbody><tr><td><b>처음 보는 구글 계정 (앱)</b></td><td>  • 기사 계정(role user) 신규 생성<br/>  • 이후 앱에서 사번, 전화번호, 차량번호를 입력받아 PATCH /users/me로 저장</td></tr><tr><td><b>같은 메일로 이메일 가입한 계정 존재</b></td><td>  • 구글이 확인한 메일(id_token)이면 기존 계정에 연결해 로그인<br/>  • id_token이 없으면 409</td></tr><tr><td><b>관리자 웹 (admin_only true)</b></td><td>  • 관리자 계정일 때만 로그인<br/>  • 새 계정은 생성하지 않음, 관리자가 아니면 403</td></tr><tr><td><b>관리자 계정</b></td><td>id_token 항상 검증</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>401</b></td><td>구글 인증을 확인할 수 없어요 (id_token이 없거나 구글이 서명한 토큰이 아님)</td></tr><tr><td><b>403</b></td><td>관리자로 가입된 계정이 아니에요 ('사번으로 가입하기'에서 먼저 가입)</td></tr><tr><td><b>409</b></td><td>이미 이메일로 가입된 계정입니다. 이메일 로그인을 이용해주세요</td></tr><tr><td><b>503</b></td><td>서버에 구글 로그인 설정이 없어요</td></tr></tbody></table></div>
<ul>
<li><code>GET /users/google/config</code>: 관리자 웹의 구글 로그인 창에 필요한 Firebase 웹 설정 반환, 서버에 설정이 없으면 <code>{ "enabled": false, ... }</code></li>
</ul>
<h3>3-5. 계정 찾기</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>API</b></th><th><b>요청</b></th><th><b>응답 및 오류</b></th></tr></thead><tbody><tr><td><b>POST /users/find-email</b></td><td><code>{ "phone": "010-2222-3333", "phone_token": "..." }</code></td><td>  • 200 <code>{ "emails": [{ "email": "d2***@example.com", "provider": "email" }] }</code> (앞 2글자만 표시)<br/>  • 400 전화번호 인증을 먼저 해 주세요<br/>  • 404 이 전화번호로 가입한 계정이 없어요</td></tr><tr><td><b>POST /users/password/reset</b></td><td><code>{ "email": "d2@example.com", "email_token": "...", "new_password": "Driver2027!" }</code></td><td>  • 200 <code>{ "success": true }</code><br/>  • 400 이메일 인증을 먼저 해 주세요 / 구글 계정은 구글로 계속하기로 로그인해 주세요<br/>  • 404 가입되지 않은 이메일이에요</td></tr></tbody></table></div>
<h3>3-6. 내 정보 및 프로필</h3>
<p><b>GET /users/me 응답 200</b></p>
<pre><code class="language-json">{
  "id": 2,
  "email": "driver2@example.com",
  "name": "홍길동",
  "role": "user",
  "provider": "email",
  "photo_url": null,
  "phone": "010-1234-5678",
  "vehicle_no": "12가 3456",
  "emp_no": "20260001",
  "created_at": "2026-11-24T08:43:17"
}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>API</b></th><th><b>요청</b></th><th><b>응답 및 오류</b></th></tr></thead><tbody><tr><td><b>PATCH /users/me</b></td><td><code>{ "phone": "010-9999-8888" }</code><br/>  • name, phone, vehicle_no, emp_no 모두 선택 사항<br/>  • 보내지 않은 칸은 유지, 빈 글자는 삭제<br/>  • emp_no는 사번이 없는 계정에 한해 1회</td><td>  • 200 GET /users/me와 같은 형태<br/>  • 400 사번은 바꿀 수 없어요<br/>  • 404 등록되지 않은 사번이에요<br/>  • 409 이미 가입된 사번이에요<br/>  • 422 형식 오류</td></tr><tr><td><b>PUT /users/me/password</b></td><td><code>{ "current_password": "...", "new_password": "..." }</code></td><td>  • 200 <code>{ "success": true }</code><br/>  • 400 지금 비밀번호가 맞지 않아요 / 구글 계정은 비밀번호를 바꿀 수 없어요<br/>  • 422 비밀번호 규칙</td></tr><tr><td><b>POST /users/me/email/request</b></td><td><code>{ "new_email": "...", "current_password": "..." }</code></td><td>  • 200 <code>{ "success": true, "expires_in": 600 }</code><br/>  • 400 지금 비밀번호가 맞지 않아요 / 지금과 같은 이메일이에요 / 구글 계정은 이메일을 바꿀 수 없어요<br/>  • 409 이미 가입된 이메일이에요<br/>  • 429 인증 메일을 방금 보냈어요</td></tr><tr><td><b>POST /users/me/email/confirm</b></td><td><code>{ "new_email": "...", "code": "123456" }</code></td><td>  • 200 변경된 내 정보<br/>  • 400 먼저 인증번호를 받아 주세요 / 만료됐어요 / 인증번호가 맞지 않아요<br/>  • 409 이미 가입된 이메일이에요</td></tr><tr><td><b>POST /users/me/photo</b></td><td><code>file</code> (.jpg, .jpeg, .png, .webp, .heic, 최대 5MB)</td><td>  • 200 <code>{ "success": true, "photo_url": "u2_26761db9fda8.png" }</code><br/>  • 400 이미지 파일만 올릴 수 있습니다<br/>  • 413 사진이 너무 큽니다</td></tr><tr><td><b>GET /users/me/photo</b></td><td>없음</td><td>  • 200 이미지 파일<br/>  • 404 프로필 사진이 없습니다</td></tr><tr><td><b>DELETE /users/me/photo</b></td><td>없음</td><td>200 <code>{ "success": true }</code></td></tr></tbody></table></div>
<hr/>
<h2>4⃣ 운행 및 감지</h2>
<h3>4-1. POST /detect</h3>
<ul>
<li>앱에서 졸음이 의심될 때만 전송</li>
<li>서버가 사진을 EAR(와 CNN)로 재확인해 취소 또는 졸음 확정</li>
<li>확정 시 단계, 안내 음성, 경고 기록 생성 (2단계에서는 음성 퀴즈 1문제 함께 전달)</li>
<li>2단계부터 상황 요약, 규정 근거, 관리자 보고서는 응답 전송 후 AI가 작성</li>
</ul>
<p><b>요청</b> (<code>multipart/form-data</code>)</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>file</b></td><td>  • 이미지 (.jpg, .jpeg, .png, .webp, 최대 10MB)<br/>  • 고개를 떨궈 얼굴이 보이지 않을 때는 생략 가능 (reason 필요)</td></tr><tr><td><b>reason</b></td><td>  • microsleep (연속 눈 감김)<br/>  • perclos (피로 누적)<br/>  • half (반쯤 감은 눈 확인, 최근 4번 중 3번일 때만 확정)</td></tr><tr><td><b>closed_sec</b></td><td>연속으로 눈을 감은 시간(초)</td></tr><tr><td><b>perclos</b></td><td>최근 30초 눈 감김 비율 (0 ~ 1)</td></tr><tr><td><b>eye_open_prob</b></td><td>앱(ML Kit)이 판단한 눈 뜸 확률</td></tr><tr><td><b>latitude, longitude</b></td><td>현재 위치 (졸음이 확정된 경고에만 저장)</td></tr></tbody></table></div>
<p><b>응답 200: 졸음 확정 (2단계)</b></p>
<pre><code class="language-json">{
  "success": true,
  "face_found": true,
  "ear": 0.17,
  "eye_closed_prob": 0.9,
  "eye_open_prob": 0.05,
  "method": "cnn",
  "perclos": 0.2,
  "ear_threshold": 0.23,
  "is_sleep": true,
  "reason": "microsleep",
  "stage": 2,
  "status": "휴식 권고",
  "summary": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
  "guidance": "쉼터에서 쉬어 가세요.",
  "driver_voice": "홍길동님, 쉼터에서 쉬어 가세요.",
  "sleep_count_10min": 2,
  "voice_quiz": {
    "quiz_id": "q_21f44f",
    "type": "repeat",
    "speak": "크게 말하세요. 안전 운전을 최우선으로 하겠습니다.",
    "display": "안전 운전을 최우선으로 하겠습니다",
    "listen_sec": 10
  },
  "regulations": [],
  "event_id": 2
}</code></pre>
<ul>
<li>서버에서 졸음이 아니라고 확인하면 <code>is_sleep</code> false, <code>stage</code> 0, <code>event_id</code> null로 응답하고 사진 즉시 삭제</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>응답 칸</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>is_sleep</b></td><td>서버의 졸음 확정 여부 (false면 취소)</td></tr><tr><td><b>method</b></td><td>  • ear (서버 EAR)<br/>  • cnn (서버 CNN + EAR)<br/>  • mlkit (서버가 확인하지 못해 폰 판단대로 확정)</td></tr><tr><td><b>stage, status</b></td><td>경고 단계와 이름: 0단계 (정상), 1단계 (주의), 2단계 (휴식 권고), 3단계 (긴급)</td></tr><tr><td><b>guidance, driver_voice</b></td><td>  • guidance: 경고 기록에 남기는 안내 문장<br/>  • driver_voice: 앱이 기사에게 읽어 줄 음성 문장</td></tr><tr><td><b>voice_quiz</b></td><td>2단계일 때만 퀴즈 1문제, 그 외 null</td></tr><tr><td><b>event_id</b></td><td>저장된 경고 번호 (취소 시 null)</td></tr><tr><td><b>regulations</b></td><td>응답 시점에는 빈 목록 (규정 근거는 이후 경고 기록의 report에 추가)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>400</b></td><td>  • 이미지 파일만 올릴 수 있습니다<br/>  • 빈 파일입니다<br/>  • 사진이 필요합니다 (사진과 reason 모두 없음)</td></tr><tr><td><b>413</b></td><td>사진이 너무 큽니다 (최대 10MB)</td></tr></tbody></table></div>
<h3>4-2. POST /quiz/answer</h3>
<ul>
<li>2단계 음성 퀴즈 답안 채점</li>
<li>앱에서 폰이 인식한 글자(answer_text)와 답하기까지 걸린 시간(초, answer_sec) 전송</li>
<li>무응답이면 answer_text는 빈 글자, answer_sec는 null</li>
</ul>
<p><b>요청</b></p>
<pre><code class="language-json">{ "quiz_id": "q_21f44f", "answer_text": "전혀 다른 말", "answer_sec": 2.5 }</code></pre>
<p><b>응답 200: 첫 번째 실패 (같은 유형의 새 문제 전달)</b></p>
<pre><code class="language-json">{
  "success": true,
  "passed": false,
  "next_quiz": {
    "quiz_id": "q_1d93fa",
    "type": "repeat",
    "speak": "크게 말하세요. 관리자에게 피로를 알리겠습니다.",
    "display": "관리자에게 피로를 알리겠습니다",
    "listen_sec": 10
  },
  "stage_up": false,
  "stage": 2,
  "status": "휴식 권고",
  "message": "한 번 더 물어볼게요.",
  "no_response_event_id": null
}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>결과</b></th><th><b>passed</b></th><th><b>next_quiz</b></th><th><b>stage_up</b></th><th><b>no_response_event_id</b></th><th><b>message</b></th></tr></thead><tbody><tr><td><b>통과</b></td><td>true</td><td>null</td><td>false</td><td>null</td><td>확인했어요. (단계에 맞춘 안내)</td></tr><tr><td><b>첫 번째 실패</b></td><td>false</td><td>새 문제</td><td>false</td><td>null</td><td>한 번 더 물어볼게요.</td></tr><tr><td><b>두 번째 실패</b></td><td>false</td><td>null</td><td>true</td><td>새 경고 번호</td><td>응답이 없어 관리자에게 알렸어요. 안전한 곳에 정차해 주세요.</td></tr></tbody></table></div>
<ul>
<li>두 번째 실패 시 단계 1 상승, 이유가 no_response인 경고를 새로 저장해 관리자에게 긴급으로 표시</li>
<li>퀴즈를 통과해도 단계는 낮아지지 않음</li>
<li>없는 퀴즈 또는 다른 사람의 퀴즈면 404 (없는 퀴즈입니다)</li>
</ul>
<h3>4-3. POST /quiz/no-response-photo</h3>
<ul>
<li>퀴즈 두 번째 실패 순간 앱이 촬영한 사진을, 4-2에서 받은 <code>no_response_event_id</code> 경고의 사진으로 교체</li>
<li>관리자가 퀴즈가 끝난 뒤의 얼굴을 확인하기 위한 기능</li>
<li>사진 도착 전에는 퀴즈를 낸 2단계 경고의 사진 표시</li>
</ul>
<p><b>요청</b> (<code>multipart/form-data</code>): <code>event_id</code> (경고 번호), <code>file</code> (이미지, 4-1과 같은 규칙)</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>200</b></td><td><code>{ "success": true, "event_id": 3 }</code></td></tr><tr><td><b>404</b></td><td>없는 경고입니다 (다른 사람의 경고이거나 퀴즈 응답 없음 경고가 아님)</td></tr><tr><td><b>409</b></td><td>이미 사진이 있습니다 (경고당 1회)</td></tr></tbody></table></div>
<h3>4-4. POST /drive/ping</h3>
<ul>
<li>운행 중 앱에서 30초마다 호출 (사진 없음)</li>
<li>단계, 연속 운전 시간, 휴게 알림 반환</li>
<li>1단계 자동 해제와 관리자의 조치완료도 이 응답의 <code>stage</code>로 앱에 전달</li>
</ul>
<p><b>요청</b> (본문 생략 가능)</p>
<pre><code class="language-json">{ "perclos": 0.12 }</code></pre>
<p><b>응답 200</b></p>
<pre><code class="language-json">{ "stage": 0, "status": "정상", "drive_min": 0, "rest_due": false, "rest_message": "" }</code></pre>
<ul>
<li>연속 운전 2시간 도달 시 <code>rest_due</code> true, <code>rest_message</code>에 휴게 안내문 포함</li>
<li>안내 후 15분 안에 쉬지 않으면 이유가 rest_overdue인 경고 1건 저장 (단계 유지)</li>
<li>토큰의 남은 시간이 6시간 미만이면 응답에 <code>access_token</code> 추가</li>
</ul>
<h3>4-5. GET /drive/state</h3>
<ul>
<li>앱 재실행 시 이어 갈 운행 여부 확인 (홈 화면의 [이어서 운행])</li>
</ul>
<p><b>응답 200</b></p>
<pre><code class="language-json">{
  "active": true,
  "stage": 3,
  "status": "긴급",
  "resting": false,
  "rest_left_sec": 0,
  "drive_min": 0,
  "summary": "운전 중 음성 퀴즈에 2번 답하지 못했습니다.",
  "guidance": "응답이 없어 관리자에게 알렸어요. 안전한 곳에 정차해 주세요."
}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>active</b></td><td>이어서 운행할 항목 여부 (2단계 또는 3단계이거나, 휴식 중이거나, 마지막 ping이 5분 이내면 true)</td></tr><tr><td><b>resting, rest_left_sec</b></td><td>  • resting: [정차했어요] 이후 휴식 중인지 여부<br/>  • rest_left_sec: 남은 휴식 시간(초), 0이면 [운행 재개] 가능</td></tr><tr><td><b>summary, guidance</b></td><td>현재 단계를 만든 가장 최근 경고의 요약과 안내 문장</td></tr></tbody></table></div>
<h3>4-6. 운행 흐름 API</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>API</b></th><th><b>동작</b></th><th><b>응답 예</b></th></tr></thead><tbody><tr><td><b>POST /drive/start</b></td><td>  • 운행 시작<br/>  • 0, 1단계만 0단계로 되돌리고 2, 3단계와 10분 졸음 기록은 유지 (재시작으로 경고를 끌 수 없도록)</td><td><code>{ "success": true, "message": "운행을 시작합니다", "stage": 0, "status": "정상" }</code></td></tr><tr><td><b>POST /drive/calibrate</b></td><td>  • <code>file</code>로 정면 사진을 1장씩 전송<br/>  • 5장이 모이면 개인별 눈 기준(EAR) 계산 후 사진 즉시 삭제</td><td><code>{ "success": true, "count": 5, "needed": 5, "done": true, "ear_threshold": 0.203 }</code></td></tr><tr><td><b>POST /drive/rest</b></td><td>  • [정차했어요]<br/>  • 휴식 시작 시각을 서버 시계로 기록<br/>  • 이미 휴식 중이면 남은 시간만 반환 (앱을 다시 켜도 15분이 새로 시작되지 않음)</td><td><code>{ "success": true, "message": "15분 쉬고 출발하세요", "rest_sec": 900, "started": "17:43" }</code></td></tr><tr><td><b>POST /drive/resume</b></td><td>  • [운행 재개]<br/>  • 휴식 시간 확인 후 2단계면 1단계로 낮추고 해당 경고를 '휴식완료'로 변경<br/>  • 3단계는 관리자만 해제 가능<br/>  • 400 정차 기록이 없습니다<br/>  • 409 아직 휴식 시간이 지나지 않았습니다</td><td><code>{ "success": true, "stage": 1, "status": "주의", "message": "주의 단계로 다시 출발합니다" }</code></td></tr><tr><td><b>POST /drive/wake</b></td><td>  • 3단계 [깨어 있어요] 응답을 해당 경고 기록에 추가<br/>  • 10초 안에 누르지 않으면 앱이 <code>pressed</code> false 전송 (관리자 웹에 '응답 없음' 표시)<br/>  • 요청 <code>{ "pressed": true, "sec": 3.2 }</code></td><td><code>{ "success": true, "event_id": 3, "pressed": true }</code></td></tr></tbody></table></div>
<h3>4-7. POST /drive/end</h3>
<ul>
<li>[운행 종료]: 진행 중인 운행을 끝내고 오늘의 운행 리포트 즉시 반환</li>
<li>2, 3단계는 그대로 유지, 단 [정차했어요]를 누르고 15분이 지났으면 휴식을 먼저 인정</li>
<li>AI 문장은 응답 이후 작성, 앱은 <code>report_id</code>로 <code>GET /drive/report/{report_id}</code>를 몇 초마다 호출해 교체</li>
</ul>
<p><b>응답 200</b></p>
<pre><code class="language-json">{
  "success": true,
  "report": {
    "drive_min": 38,
    "sleep_count": 3,
    "max_stage": 3,
    "rest_count": 0,
    "rest_min": 0,
    "timeline": [
      { "time": "09:21", "stage": 1, "reason": "순간 졸음", "event_id": 1 },
      { "time": "09:33", "stage": 2, "reason": "순간 졸음", "event_id": 2 },
      { "time": "09:41", "stage": 3, "reason": "퀴즈 응답 없음", "event_id": 3 }
    ],
    "name": "홍길동 기사님",
    "started": "09:10",
    "ended": "09:48",
    "summary": "오늘 운행 중 3번 졸음이 감지됐어요. 긴급 단계까지 올라갔어요.",
    "advice": "다음 운행 전에는 충분히 자고 출발하세요.",
    "is_real": false,
    "report_id": "06d06678e94145d380c0b02dbef49310",
    "ai_pending": true
  }
}</code></pre>
<ul>
<li>GET /drive/report/{report_id} 응답: <code>{ "done", "summary", "advice", "is_real" }</code> (AI 문장이 아직 없으면 done false)</li>
<li>리포트는 10분 후 삭제, 없거나 다른 사람의 리포트면 404</li>
</ul>
<hr/>
<h2>5⃣ 경고</h2>
<h3>5-1. GET /events/my</h3>
<ul>
<li>내 경고 목록을 최신순으로 반환 (앱 운행 기록, 홈의 최근 경고)</li>
<li>아래는 1건 예시</li>
</ul>
<pre><code class="language-json">[
  {
    "id": 2,
    "user_id": 2,
    "stage": 2,
    "stage_label": "휴식 권고",
    "status": "미확인",
    "reason": "microsleep",
    "ear": 0.17,
    "eye_closed_prob": 0.9,
    "method": "cnn",
    "perclos": 0.2,
    "summary": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
    "guidance": "쉼터에서 쉬어 가세요.",
    "report": { "situation": "…", "stage_reason": "10분 안 졸음 횟수 기준 2단계", "recommended_action": "…" },
    "photo_url": "/events/2/photo",
    "latitude": 37.50123,
    "longitude": 127.03987,
    "created_at": "2026-11-24T08:43:17"
  }
]</code></pre>
<ul>
<li>report의 전체 구조는 「DB 설계서」 5장과 동일</li>
<li><code>photo_url</code>은 파일 주소가 아닌 사진 제공 API 주소 (토큰을 붙여 호출해야 열리며, 해당 경고의 기사 본인 또는 관리자만 열람 가능, 그 외 404)</li>
</ul>
<h3>5-2. PATCH /events/{event_id}/status</h3>
<ul>
<li>관리자의 경고 처리 상태 변경</li>
<li><code>조치완료</code> 전송 시 해당 기사의 3단계 해제, 같은 기사의 미처리 경고도 함께 조치완료 처리 (<code>resolved_ids</code>)</li>
<li>앱은 다음 ping에서 0단계 수신</li>
</ul>
<p><b>요청</b></p>
<pre><code class="language-json">{ "status": "조치완료" }</code></pre>
<p><b>응답 200</b></p>
<pre><code class="language-json">{ "success": true, "id": 3, "status": "조치완료", "stage_reset": true, "resolved_ids": [1, 2] }</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>404</b></td><td>없는 경고입니다</td></tr><tr><td><b>422</b></td><td>status가 미확인, 확인, 조치완료, 휴식완료 중 하나가 아님</td></tr></tbody></table></div>
<ul>
<li><code>확인</code>: 관리자 웹에서 경고 상세를 열 때 자동으로 보내는 '열람' 표시로, 경고가 아직 미확인일 때만 변경</li>
</ul>
<hr/>
<h2>6⃣ 관리자</h2>
<h3>6-1. GET /admin/events</h3>
<ul>
<li>관리자 웹의 경고 목록 (최신순)</li>
<li>쿼리 <code>stage</code> (1 ~ 3)와 <code>status</code>로 필터링</li>
<li>응답 1건은 5-1의 칸에 아래 칸 추가</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>user_name, user_email</b></td><td>경고가 발생한 기사</td></tr><tr><td><b>user_phone, user_vehicle_no</b></td><td>관리자의 즉시 연락용 (개인정보라 관리자 API에서만 제공, 기사용 /events/my에는 없음)</td></tr><tr><td><b>address</b></td><td>카카오 도로명 주소 (변환 실패 시 빈 글자, 관리자 웹은 좌표만 표시)</td></tr><tr><td><b>urgent</b></td><td>3단계이거나 이유가 no_response이면 true (관리자 웹에서 빨간 줄로 표시)</td></tr></tbody></table></div>
<h3>6-2. GET /admin/users</h3>
<ul>
<li>기사 목록과 경고 수, 마지막 경고 시각, 현재 주행 여부 반환</li>
<li>아래는 1건 예시</li>
</ul>
<pre><code class="language-json">[
  {
    "id": 2,
    "email": "driver2@example.com",
    "name": "홍길동",
    "role": "user",
    "phone": "010-1234-5678",
    "vehicle_no": "12가 3456",
    "event_count": 3,
    "last_event_at": "2026-11-24T08:43:17",
    "driving": true,
    "drive_min": 0
  }
]</code></pre>
<ul>
<li><code>driving</code>: 마지막 <code>/drive/ping</code>이 2분 이내면 true, 이때 <code>drive_min</code>에 연속 운전 시간(분) 포함</li>
</ul>
<h3>6-3. GET /admin/stats/stage, /admin/stats/hourly</h3>
<ul>
<li>관리자 홈의 통계</li>
<li>단계별 1 ~ 3단계 3개, 시간대별 0 ~ 23시 24개 반환</li>
</ul>
<p><b>단계별</b></p>
<pre><code class="language-json">[ { "stage": 1, "label": "주의", "count": 1 }, { "stage": 2, "label": "휴식 권고", "count": 1 }, { "stage": 3, "label": "긴급", "count": 1 } ]</code></pre>
<p><b>시간대별</b></p>
<pre><code class="language-json">[ { "hour": 0, "count": 0 }, { "hour": 1, "count": 0 } ]</code></pre>
<h3>6-4. POST /admin/signup/check, /admin/signup</h3>
<ul>
<li>관리자 웹의 [사번으로 가입하기] 화면에서 사용</li>
<li>로그인 없이 호출, 서버에 등록된 관리자 사번만 관리자 계정 생성 가능 (사번 1개당 계정 1개)</li>
<li>1단계 사번 확인 ⇒ 2단계 계정 생성</li>
</ul>
<p><b>1단계 요청</b></p>
<pre><code class="language-json">{ "employee_no": "12345678" }</code></pre>
<p><b>2단계 요청</b></p>
<pre><code class="language-json">{ "employee_no": "12345678", "name": "새 관리자", "email": "newadmin@example.com", "password": "Admin2026!" }</code></pre>
<ul>
<li>응답: 1단계 200, 2단계 201, <code>{ "success": true }</code></li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>코드</b></th><th><b>상황</b></th></tr></thead><tbody><tr><td><b>400</b></td><td>  • 사번은 숫자 4 ~ 12자리로 입력해 주세요<br/>  • 등록되지 않은 사번이에요</td></tr><tr><td><b>409</b></td><td>  • 이미 가입에 쓰인 사번이에요<br/>  • 이미 가입된 이메일이에요</td></tr><tr><td><b>429</b></td><td>사번을 10분 안에 5번 틀림</td></tr><tr><td><b>503</b></td><td>관리자 가입이 아직 열려 있지 않아요 (서버에 관리자 사번 목록이 없음)</td></tr></tbody></table></div>
<hr/>
<h2>7⃣ 규정 도우미, 졸음쉼터, 서버 상태</h2>
<h3>7-1. POST /chat</h3>
<ul>
<li>규정 도우미: 질문과 관련된 규정을 검색(RAG)해 그 근거 안에서만 답변</li>
<li>질문 1 ~ 500자, <code>history</code>(이전 대화, 선택) 함께 전송 가능</li>
<li><code>GET /chat/hello</code>: 첫 인사말 <code>{ "message": "..." }</code> 반환</li>
</ul>
<p><b>요청</b></p>
<pre><code class="language-json">{
  "message": "졸음쉼터가 뭐야?",
  "history": [ { "role": "bot", "text": "안녕하세요, 졸음 가드 규정 도우미예요." } ]
}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>응답 칸</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>answer</b></td><td>규정 근거 안에서 생성한 답 (AI를 사용할 수 없으면 "규정 원문을 아래에 보여 드릴게요" 안내)</td></tr><tr><td><b>sources</b></td><td>근거 규정 목록 (title, source, content, is_real)</td></tr><tr><td><b>is_real</b></td><td>AI가 생성한 답이면 true</td></tr></tbody></table></div>
<h3>7-2. POST /rest-areas/road-distance</h3>
<ul>
<li>앱이 직선 거리로 고른 가까운 졸음쉼터(최대 8곳)와 현재 위치를 보내면, 서버가 카카오모빌리티 길찾기로 실제 도로 거리와 시간 반환</li>
<li>카카오 키는 서버에만 보관</li>
</ul>
<p><b>요청</b></p>
<pre><code class="language-json">{
  "lat": 37.5,
  "lng": 127.1,
  "destinations": [ { "key": "태인 졸음쉼터|35.7|127.0", "lat": 35.7, "lng": 127.0 } ]
}</code></pre>
<ul>
<li>응답: <code>{ "available": true, "results": { key: { "distance_m", "duration_s" } } }</code></li>
<li>거리를 구하지 못한 쉼터는 results에서 제외, 앱은 해당 쉼터를 직선 거리로 표시</li>
<li>위도 -90 ~ 90, 경도 -180 ~ 180 범위를 벗어나면 422</li>
</ul>
<h3>7-3. GET /health</h3>
<ul>
<li>서버 상태와 눈 판정 모델 상태</li>
<li>로그인 없이 호출 가능해 배포 후 서버 동작 확인에 사용</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>status</b></td><td>서버가 동작 중이면 ok</td></tr><tr><td><b>demo_mode</b></td><td>시연 모드 여부 (true면 시간 기준 단축)</td></tr><tr><td><b>firebase_verify</b></td><td>기사 앱 구글 로그인의 id_token 검증 여부 (관리자는 항상 검증)</td></tr><tr><td><b>eye</b></td><td>  • 눈 판정 방식<br/>  • CNN 모델 이름<br/>  • 모델 로드 여부<br/>  • 기준값<br/>(모델이 로드되지 않으면 CNN 없이 EAR만으로 판정)</td></tr><tr><td><b>judged</b></td><td>서버 시작 후 판정 방식별 건수 (cnn, ear, mlkit)</td></tr><tr><td><b>rag_ready</b></td><td>규정 검색 색인 준비 여부</td></tr></tbody></table></div>
