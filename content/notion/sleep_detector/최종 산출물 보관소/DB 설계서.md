---
id: 7fc8f1a411a48360808d815a8c422ba5
제목: DB 설계서
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1440
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p><b>표 3개</b>(users · sleep_events · employees) / <b>ERD</b> / <b>테이블 정의</b> / <b>코드값</b> / <b>report JSON</b> / <b>설계 원칙</b></p></div></div>
<h2>1️⃣ 한눈에 보기</h2>
<p>DB는 MySQL(<code>sleep_detector</code>, utf8mb4)이고, 서버(<code>models/models.py</code>)가 시작할 때 표를 자동으로 만든다.</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>표</b></th><th><b>역할</b></th><th><b>한 줄 단위</b></th></tr></thead><tbody><tr><td><b>users</b></td><td>기사 · 관리자 계정</td><td>사람 1명</td></tr><tr><td><b>sleep_events</b></td><td>졸음 · 휴식 · 퀴즈 경고 기록</td><td>경고 1건</td></tr><tr><td><b>employees</b></td><td>회사 사번 명단 (앱 회원가입 때 확인)</td><td>사번 1개</td></tr></tbody></table></div>
<hr/>
<h2>2️⃣ ERD</h2>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_5b52fc7f31a5.png"/><figcaption class="n-cap">그림 2-1. ERD</figcaption></figure>
<p>그림 2-1. ERD</p></div></div>
<ul>
<li>기사(users) 1명이 졸음 경고(sleep_events) 여러 건을 가진다 (1 : N).</li>
<li>employees의 사번과 users.emp_no는 같은 값으로 이어질 뿐 외래키는 없다. 관리자 사번은 이 명단이 아니라 서버 설정으로 확인한다.</li>
</ul>
<hr/>
<h2>3️⃣ 테이블 정의</h2>
<h3>💠 3-1. <code>users</code>(기사 · 관리자 계정)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>컬럼</b></th><th><b>타입</b></th><th><b>NULL</b></th><th><b>제약</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>id</b></td><td>INT</td><td>N</td><td>PK, AUTO_INCREMENT</td><td>회원 번호</td></tr><tr><td><b>email</b></td><td>VARCHAR(255)</td><td>N</td><td>UNIQUE</td><td>로그인 이메일</td></tr><tr><td><b>hashed_password</b></td><td>VARCHAR(255)</td><td>Y</td><td></td><td>argon2 해시. 구글 계정은 NULL</td></tr><tr><td><b>name</b></td><td>VARCHAR(50)</td><td>N</td><td></td><td>이름</td></tr><tr><td><b>role</b></td><td>VARCHAR(10)</td><td>N</td><td>기본값 user</td><td>user / admin</td></tr><tr><td><b>provider</b></td><td>VARCHAR(20)</td><td>N</td><td>기본값 email</td><td>email / google</td></tr><tr><td><b>firebase_uid</b></td><td>VARCHAR(128)</td><td>Y</td><td>UNIQUE</td><td>구글(Firebase) 로그인 식별자</td></tr><tr><td><b>photo_url</b></td><td>VARCHAR(255)</td><td>Y</td><td></td><td>프로필 사진 파일명 (uploads/profiles/)</td></tr><tr><td><b>phone</b></td><td>VARCHAR(20)</td><td>Y</td><td></td><td>기사 연락처 (010-1234-5678 형식)</td></tr><tr><td><b>vehicle_no</b></td><td>VARCHAR(20)</td><td>Y</td><td></td><td>차량번호 (12가 3456 · 서울 12가 3456 형식)</td></tr><tr><td><b>emp_no</b></td><td>VARCHAR(20)</td><td>Y</td><td>UNIQUE</td><td>사번. 기사 앱 · 관리자 웹 가입에 쓴 사번</td></tr><tr><td><b>created_at</b></td><td>DATETIME</td><td>N</td><td>DEFAULT now()</td><td>가입 시각</td></tr></tbody></table></div>
<h3>💠 3-2. <code>sleep_events</code> (졸음 경고 1건)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>컬럼</b></th><th><b>타입</b></th><th><b>NULL</b></th><th><b>제약</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>id</b></td><td>INT</td><td>N</td><td>PK, AUTO_INCREMENT</td><td>경고 번호</td></tr><tr><td><b>user_id</b></td><td>INT</td><td>Y</td><td>FK → <code>users.id</code>, 인덱스</td><td>경고가 난 기사 (코드는 항상 값을 넣는다)</td></tr><tr><td><b>stage</b></td><td>INT</td><td>N</td><td>인덱스</td><td>경고 단계 1 ~ 3 (0 정상은 기록하지 않음)</td></tr><tr><td><b>ear</b></td><td>FLOAT</td><td>Y</td><td></td><td>서버가 계산한 눈 비율 EAR. 얼굴이 없으면 NULL</td></tr><tr><td><b>eye_closed_prob</b></td><td>FLOAT</td><td>Y</td><td></td><td>CNN이 계산한 눈 감김 확률. CNN을 안 쓰면 NULL</td></tr><tr><td><b>method</b></td><td>VARCHAR(10)</td><td>Y</td><td></td><td>판정 방식 (4-4 참고)</td></tr><tr><td><b>reason</b></td><td>VARCHAR(20)</td><td>N</td><td>인덱스</td><td>경고 이유 (4-3 참고)</td></tr><tr><td><b>perclos</b></td><td>FLOAT</td><td>Y</td><td></td><td>앱이 계산한 눈 감김 비율 PERCLOS (0 ~ 1)</td></tr><tr><td><b>summary</b></td><td>VARCHAR(255)</td><td>Y</td><td></td><td>상황 요약. 처음엔 규칙 문장, 2단계부터 AI 요약으로 바뀔 수 있음</td></tr><tr><td><b>guidance</b></td><td>VARCHAR(255)</td><td>Y</td><td></td><td>기사가 실제로 들은 안내 문장</td></tr><tr><td><b>report</b></td><td>TEXT</td><td>Y</td><td></td><td>관리자 보고서 JSON 문자열 (5장 참고)</td></tr><tr><td><b>photo_path</b></td><td>VARCHAR(255)</td><td>Y</td><td></td><td>졸음 확정 사진 경로 (uploads/events/…). 30일 뒤 NULL</td></tr><tr><td><b>latitude</b></td><td>NUMERIC(10,7)</td><td>Y</td><td></td><td>위도</td></tr><tr><td><b>longitude</b></td><td>NUMERIC(10,7)</td><td>Y</td><td></td><td>경도</td></tr><tr><td><b>status</b></td><td>VARCHAR(20)</td><td>N</td><td>인덱스, 기본값 미확인</td><td>처리 상태 (4-2 참고)</td></tr><tr><td><b>created_at</b></td><td>DATETIME</td><td>N</td><td>인덱스, DEFAULT now()</td><td>경고 시각</td></tr></tbody></table></div>
<h3>💠 3-3. <code>employees</code>(회사 사번 명단)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>컬럼</b></th><th><b>타입</b></th><th><b>NULL</b></th><th><b>제약</b></th><th><b>설명</b></th></tr></thead><tbody><tr><td><b>emp_no</b></td><td>VARCHAR(20)</td><td>N</td><td>PK</td><td>사번 (공백을 없애고 대문자로 맞춰 비교)</td></tr><tr><td><b>name</b></td><td>VARCHAR(50)</td><td>Y</td><td></td><td>이름. 비어 있으면 이름은 확인하지 않음</td></tr><tr><td><b>created_at</b></td><td>DATETIME</td><td>N</td><td>DEFAULT now()</td><td>등록 시각</td></tr></tbody></table></div>
<ul>
<li>기사 앱 회원가입은 이 표에 있는 사번만 할 수 있고, 사번 1개로 계정 1개만 만든다.</li>
<li>표가 비어 있으면 서버가 시작할 때 시연용 사번 20개(20260001 ~ 20260020)를 넣는다.</li>
</ul>
<hr/>
<h2>4️⃣ <code>sleep_events</code> 테이블의  코드값 정의</h2>
<h3>💠 4-1. stage (경고 단계)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>값</b></th><th><b>뜻</b></th></tr></thead><tbody><tr><td><b>1 주의</b></td><td>10분 안 첫 번째 졸음. 10분 동안 졸음이 없으면 0단계로 자동 해제</td></tr><tr><td><b>2 휴식 권고</b></td><td>10분 안 두 번째 졸음. 음성 퀴즈를 낸다</td></tr><tr><td><b>3 긴급</b></td><td>10분 안 세 번째 졸음, 또는 음성 퀴즈 2번 실패. 관리자가 조치완료를 누를 때까지 유지</td></tr></tbody></table></div>
<h3>💠 4-2. status (처리 상태)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>값</b></th><th><b>뜻</b></th></tr></thead><tbody><tr><td><b>미확인</b></td><td>새로 생긴 경고</td></tr><tr><td><b>확인</b></td><td>관리자 웹에서 경고 상세를 열면 자동으로 바뀜</td></tr><tr><td><b>조치완료</b></td><td>관리자가 처리해 단계를 푼 경고 (그 기사의 미처리 경고도 함께 바뀜)</td></tr><tr><td><b>휴식완료</b></td><td>2단계 경고에서 기사가 쉰 뒤 [운행 재개]를 누르면 자동으로 바뀜</td></tr></tbody></table></div>
<h3>💠 4-3. reason (경고 이유)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>값</b></th><th><b>뜻</b></th></tr></thead><tbody><tr><td><b>microsleep</b></td><td>순간 졸음: 눈을 연속으로 감음</td></tr><tr><td><b>perclos</b></td><td>졸음 잦음: 최근 30초 동안 눈 감김 비율이 높음 (반쯤 감은 눈 확정 포함)</td></tr><tr><td><b>rest_overdue</b></td><td>휴식 안 함: 연속 운전 휴게 알림 뒤 정해진 시간 안에 쉬지 않음</td></tr><tr><td><b>no_response</b></td><td>퀴즈 응답 없음: 음성 퀴즈에 2번 답하지 못함</td></tr></tbody></table></div>
<h3>💠 4-4. method (판정 방식)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>값</b></th><th><b>뜻</b></th></tr></thead><tbody><tr><td><b>ear</b></td><td>서버가 눈 비율(EAR)로 확인</td></tr><tr><td><b>cnn</b></td><td>서버가 CNN과 EAR로 확인</td></tr><tr><td><b>mlkit</b></td><td>서버가 확인하지 못해 폰 판단대로 확정했거나, 규칙으로 만든 경고 (휴식 안 함 · 퀴즈 응답 없음)</td></tr></tbody></table></div>
<hr/>
<h2>5️⃣ report JSON 구조</h2>
<p>report 칸에는 경고 1건의 상세를 JSON 문자열로 넣는다.</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>키</b></th><th><b>내용</b></th><th><b>들어 있는 경고</b></th></tr></thead><tbody><tr><td><b>situation · stage_reason · regulation · recommended_action · location</b></td><td>관리자 상세 화면의 'AI 분석 결과' (상황 · 단계 이유 · 규정 근거 · 권장 조치 · 위치)</td><td>모든 경고 (퀴즈 응답 없음은 regulation · location 없음, 휴식 안 함은 location 없음)</td></tr><tr><td><b>eye</b></td><td>눈 판정 숫자 (closed_sec · perclos · eye_open_prob · ear · photo). 반쯤 감은 눈 확정이면 trigger · half_ear · half_baseline, 고개 숙임 때 사진을 붙였으면 photo_note 추가</td><td>졸음 감지</td></tr><tr><td><b>facts</b></td><td>판정 근거 (10분 졸음 횟수 · 마지막 감은 시간 · 연속 운전 분)</td><td>졸음 감지</td></tr><tr><td><b>driving_quiz</b></td><td>음성 퀴즈 기록 (type · asked · heard · passed · answer_sec · attempt)</td><td>퀴즈를 낸 경고</td></tr><tr><td><b>is_real</b></td><td>문장을 AI가 만들었으면 true, 규칙 문장이면 false (llm · rag · agent · driver_voice)</td><td>졸음 감지 · 휴식 안 함</td></tr><tr><td><b>regulations</b></td><td>규정 근거 목록 (title · source)</td><td>2단계 이상, AI 보고서가 채워진 뒤</td></tr><tr><td><b>wake</b></td><td>3단계 [깨어 있어요] 응답 (pressed · sec · at)</td><td>3단계</td></tr><tr><td><b>stopped</b></td><td>기사가 [정차했어요]를 누른 시각 (at). 관리자 AI 보고서의 '기사님이 한 일'</td><td>정차할 때 열려 있던 2 · 3단계</td></tr><tr><td><b>rest</b></td><td>휴식 기록 (started · resumed · minutes)</td><td>휴식완료가 된 2단계 · 정차한 3단계</td></tr><tr><td><b>drive_min</b></td><td>연속 운전 분</td><td>휴식 안 함</td></tr><tr><td><b>from_event_id</b></td><td>퀴즈를 내게 만든 원래 경고 번호</td><td>퀴즈 응답 없음</td></tr><tr><td><b>photo_at</b></td><td>퀴즈가 끝난 순간 사진으로 바뀌었으면 after_quiz</td><td>퀴즈 응답 없음</td></tr></tbody></table></div>
<p>예시 (시험 환경, AI 호출을 끈 상태라 is_real이 모두 false):</p>
<pre><code class="language-json">{
  "situation": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
  "stage_reason": "10분 안 졸음 횟수 기준 2단계",
  "regulation": "도로교통법 제45조(과로한 때 등의 운전 금지) 제1항",
  "recommended_action": "기사에게 연락해 휴식 여부 확인",
  "location": "37.50123, 127.03987",
  "eye": { "closed_sec": 2.0, "perclos": 0.2, "eye_open_prob": 0.05, "ear": 0.17, "photo": true },
  "facts": { "sleep_count_10min": 2, "last_closed_sec": 2.0, "drive_min": 0 },
  "is_real": { "llm": false, "rag": false, "agent": false, "driver_voice": false }
}</code></pre>
<hr/>
<h2>6️⃣ 설계 원칙</h2>
<ul>
<li><b>칸은 늘리지 않는다.</b> 새 정보는 <code>sleep_events.report</code> JSON 안에 넣는다. 예외는 <code>users.phone</code> · <code>vehicle_no</code>(관리자가 바로 전화하려고, 10/29)와 users.emp_no(사번 가입, 11/17) 3개뿐이다.</li>
<li><b>사진은 DB에 넣지 않는다.</b> 파일은 uploads/events/ 폴더에, DB에는 경로만 둔다. 30일이 지나면 파일을 지우고 경로를 비우며, 경고 기록은 남긴다.</li>
<li><b>경고 단계는 서버 메모리에 있다.</b> 서버를 다시 켜면 DB의 경고 기록으로 단계와 10분 졸음 기록을 되살린다.</li>
<li><b>사번 중복은 서버 코드가 직접 막는다.</b> 이미 있던 DB에 emp_no 칸을 나중에 붙이면 UNIQUE가 빠질 수 있어서다.</li>
<li><b>인덱스는 관리자 웹 조회용이다.</b> sleep_events의 stage · status · reason · created_at으로 경고를 거르고 최신순으로 보여 준다.</li>
</ul>
<p>⇒ 표는 3개로 단순하게 두고, 늘어나는 정보는 report JSON 하나에 모은다</p>
