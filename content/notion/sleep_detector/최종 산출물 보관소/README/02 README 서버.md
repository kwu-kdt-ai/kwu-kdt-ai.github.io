---
id: 43c8f1a411a4813aa9a3dfa848804b26
제목: 02 README 서버
상위_페이지_id: 6758f1a411a4824eb11b01d3ed8aeff8
순서: 1500
형식: html
---

<blockquote class="n-quote"><p><b>졸음 의심 사진 2차 확인 · 경고 단계 결정 · AI 관리자 보고서 생성 · 관리자 웹 · 규정 도우미 챗봇 · 음성 퀴즈 채점 · 졸음쉼터 도로 거리 · 이메일 인증</b></p></blockquote>
<ul>
<li><b>배포 주소</b>: <a href="https://sleepdetector-production-aecd7971.up.railway.app/">https://sleepdetector-production-aecd7971.up.railway.app</a></li>
<li><b>API 문서(Swagger)</b>: <a href="https://sleepdetector-production-aecd7971.up.railway.app/docs">https://sleepdetector-production-aecd7971.up.railway.app/docs</a></li>
<li><b>관련 문서</b>: <a href="01_README_%EC%A0%84%EC%B2%B4.md">전체 README</a> · <a href="03_README_%EC%95%B1.md">앱 README</a> · <a href="04_README_%EB%85%B8%ED%8A%B8%EB%B6%81.md">노트북 README</a></li>
</ul>
<hr/>
<h1>실행 환경</h1>
<h2>1️⃣ 사전 요구사항</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>Python</td><td>3.11 (<code>.python-version</code>)</td></tr><tr><td>DB</td><td>MySQL 8.x</td></tr><tr><td>API 키</td><td>Gemini (LLM · 임베딩) · 카카오 REST · Firebase</td></tr><tr><td>메일</td><td>메일 전용 구글 계정 + 앱 비밀번호 (Gmail SMTP)</td></tr><tr><td>모델 파일</td><td><code>ml_models/eye_cnn_548.pt</code> · <code>face_landmarker.task</code> (저장소 포함 · CNN 모델 없으면 EAR만으로 판정)</td></tr></tbody></table></div>
<h2>2️⃣ 설치 및 실행</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;① 가상환경&lt;/b&gt;&lt;br/&gt;&lt;small&gt;py -3.11 -m venv venv&lt;/small&gt;"]
    B["&lt;b&gt;② 패키지 설치&lt;/b&gt;&lt;br/&gt;&lt;small&gt;requirements.txt&lt;br/&gt;(torch CPU 포함)&lt;/small&gt;"]
    C["&lt;b&gt;③ 환경 변수&lt;/b&gt;&lt;br/&gt;&lt;small&gt;.env.example ⇒ .env&lt;/small&gt;"]
    D["&lt;b&gt;④ DB 생성&lt;/b&gt;&lt;br/&gt;&lt;small&gt;빈 DB sleep_detector&lt;/small&gt;"]
    E["&lt;b&gt;⑤ 서버 실행&lt;/b&gt;&lt;br/&gt;&lt;small&gt;python main.py&lt;/small&gt;"]
    A --&gt; B --&gt; C --&gt; D --&gt; E
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E gray</pre>
<pre><code class="language-bash">cd sleep_detector_api
py -3.11 -m venv venv
venv\Scripts\activate                     # macOS · Linux: source venv/bin/activate
pip install -r requirements.txt           # 버전 고정 · 임의 변경 금지 (torch · torchvision CPU 포함)
copy .env.example .env                    # 값 입력
python main.py</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>주소</th><th>내용</th></tr></thead><tbody><tr><td><code>http://127.0.0.1:8000/docs</code></td><td>Swagger API 문서</td></tr><tr><td><code>http://127.0.0.1:8000/admin</code></td><td>관리자 웹</td></tr><tr><td><code>http://127.0.0.1:8000/health</code></td><td>서버 상태 · 시연 모드 · <code>firebase_verify</code> · 눈 판정 모델 상태 (<code>eye.loaded</code> · <code>judged</code>)</td></tr></tbody></table></div>
<ul>
<li>서버 시작 시: 눈 판정 모델 · RAG 색인 미리 준비 · 졸음 확정 사진 30일 정리 (시작 때 1번 + 24시간마다)</li>
</ul>
<h3>주요 패키지 (<code>requirements.txt</code>)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>패키지</th></tr></thead><tbody><tr><td>웹 프레임워크</td><td><code>fastapi==0.115.12</code> · <code>uvicorn[standard]==0.34.3</code> · <code>gunicorn==26.2.0</code></td></tr><tr><td>DB</td><td><code>sqlalchemy==2.0.41</code> · <code>pymysql==1.1.1</code> · <code>cryptography==44.0.2</code> (MySQL 8 로그인 방식)</td></tr><tr><td>인증</td><td><code>pwdlib[argon2]==0.3.0</code> · <code>PyJWT==2.13.0</code> · <code>email-validator==2.2.0</code></td></tr><tr><td>얼굴 · 눈 판정</td><td><code>mediapipe==1.1.0</code> (Face Landmarker 방식) · <code>opencv-python-headless==5.0.0.93</code> · <code>numpy==2.4.6</code></td></tr><tr><td>CNN</td><td><code>torch==2.14.1+cpu</code> · <code>torchvision==0.29.1+cpu</code> (CPU 판 · 배포 용량 절약)</td></tr><tr><td>LLM · RAG</td><td><code>openai==3.29.0</code> · <code>langchain-core</code> · <code>langchain-openai</code> · <code>langchain-chroma</code> · <code>langchain-text-splitters</code></td></tr><tr><td>기타</td><td><code>python-dotenv</code> · <code>requests</code> (카카오) · <code>python-multipart</code> · <code>itsdangerous</code></td></tr></tbody></table></div>
<ul>
<li>버전 = 팀장 PC 실제 설치 · 실행 버전 고정 · 새 패키지는 <code>==</code>로 고정 추가</li>
<li>음성 퀴즈 채점 = 파이썬 기본 <code>difflib</code> (추가 설치 없음)</li>
<li>torch 미설치 ⇒ 오류 없이 EAR만 사용 (<code>/health</code>의 <code>eye.loaded: false</code>)</li>
</ul>
<h3>환경 변수 (<code>.env</code>)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>변수</th><th>필수</th><th>설명</th></tr></thead><tbody><tr><td><code>DB_HOST</code> · <code>DB_PORT</code> · <code>DB_USER</code> · <code>DB_PASSWORD</code> · <code>DB_NAME</code></td><td>✅</td><td>MySQL 접속 정보 (DB 이름 <code>sleep_detector</code>)</td></tr><tr><td><code>SECRET_KEY</code></td><td>✅</td><td>JWT 서명 키 (비어 있으면 로그인 오류)</td></tr><tr><td><code>GEMINI_API_KEY</code> · <code>GEMINI_BASE_URL</code></td><td>✅</td><td>Gemini 키 · OpenAI 호환 주소</td></tr><tr><td><code>GEMINI_MODEL</code></td><td></td><td>LLM 모델 (기본 <code>gemini-3.5-flash-lite</code>)</td></tr><tr><td><code>GEMINI_EMBEDDING_MODEL</code></td><td></td><td>임베딩 모델 (기본 <code>gemini-embedding-2</code> · 바꾸면 <code>chroma_db</code> 재생성)</td></tr><tr><td><code>KAKAO_API_KEY</code> · <code>KAKAO_JS_KEY</code></td><td></td><td>주소 변환 · 졸음쉼터 도로 거리 · 관리자 웹 지도</td></tr><tr><td><code>FIREBASE_VERIFY</code></td><td></td><td><code>true</code> = 기사 앱 구글 로그인도 id_token 검증 (관리자는 항상 검증)</td></tr><tr><td><code>FIREBASE_PROJECT_ID</code> · <code>FIREBASE_API_KEY</code> · <code>FIREBASE_APP_ID</code></td><td></td><td>관리자 웹 구글 로그인</td></tr><tr><td><code>SMTP_HOST</code> · <code>SMTP_PORT</code> · <code>SMTP_USER</code> · <code>SMTP_PASSWORD</code> · <code>SMTP_FROM_NAME</code></td><td></td><td>이메일 인증번호 발송 (Gmail · 587 STARTTLS)</td></tr><tr><td><code>MAIL_DAILY_LIMIT</code></td><td></td><td>서버 전체 하루 메일 한도 (기본 100)</td></tr><tr><td><code>ADMIN_EMPLOYEE_NOS</code></td><td></td><td>관리자로 가입할 수 있는 사번 목록 (쉼표 구분)</td></tr><tr><td><code>DEMO_MODE</code></td><td></td><td><code>true</code> = 시연용 시간 단축 (졸음 횟수 창 10분 ⇒ 3분 · 휴식 인정 15분 ⇒ 10초 · 휴게 유예 15분 ⇒ 1분 · 연속 운전 2시간 ⇒ 2분)</td></tr><tr><td><code>PRE_WARN_ON</code> · <code>REST_WAIT_SEC</code> · <code>TRUST_X_REAL_IP</code></td><td></td><td>예비 경고 · 휴식 대기 시간 · Railway 접속 주소 구분 (Railway면 자동)</td></tr></tbody></table></div>
<ul>
<li><code>SECRET_KEY</code> 생성: <code>python -c "import secrets; print(secrets.token_urlsafe(48))"</code></li>
<li>메일 발송 시험: <code>python tools/send_test_mail.py</code></li>
<li><code>.env</code> = GitHub 업로드 금지 · <code>.env.example</code>에는 변수 이름만</li>
<li><code>SMTP_USER</code> · <code>SMTP_PASSWORD</code> 둘 다 비어 있음 ⇒ 메일 미발송 · 인증번호를 응답 (<code>demo_code</code>)으로 반환하는 시연 모드</li>
<li>메일 계정 준비: 메일 전용 구글 계정 ⇒ 2단계 인증 ⇒ 앱 비밀번호 16자리 발급 (계정 실제 비밀번호 X · 띄어쓰기 자동 제거)</li>
<li><code>ADMIN_EMPLOYEE_NOS</code> 비어 있음 ⇒ 관리자 가입 닫힘 · 배포 서버는 알아맞히기 어려운 번호 사용 (사번 = 관리자 초대 코드)</li>
<li><code>REST_WAIT_SEC</code> = 휴식 인정 시간만 따로 줄이는 값 (기본 15분 · 시연 모드 10초)</li>
<li>카카오 도로 거리 = 카카오 개발자 콘솔 '카카오모빌리티 자동차 길찾기' 권한 필요 (없으면 앱은 직선 거리)</li>
<li>관리자 웹 구글 로그인 = Firebase 콘솔 ⇒ Authentication ⇒ 승인된 도메인에 관리자 웹 주소 추가</li>
</ul>
<hr/>
<h1>데이터베이스</h1>
<pre><code class="language-sql">CREATE DATABASE sleep_detector CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;</code></pre>
<ul>
<li>빈 DB만 생성 ⇒ 테이블은 서버 시작 시 자동 생성 (SQLAlchemy) · 시연 데이터 <code>python tools/seed_demo.py</code></li>
</ul>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'primaryColor': '#e8eefb',
    'primaryTextColor': '#1e293b',
    'primaryBorderColor': '#5b76b8',
    'edgeLabelBackground': '#ffffff'
  }
}}%%
erDiagram
    users ||--o{ sleep_events : "경고 기록"
    employees ||..o| users : "사번 확인"
    users {
        int id PK
        string email
        string hashed_password
        string name
        string role "user / admin"
        string provider "email / google"
        string firebase_uid
        string photo_url
        string phone
        string vehicle_no
        string emp_no
        datetime created_at
    }
    sleep_events {
        int id PK
        int user_id FK
        int stage "1~3"
        float ear
        float eye_closed_prob
        string method "ear / cnn / mlkit"
        string reason
        float perclos
        text summary "LLM 요약"
        text guidance "기사가 들은 문장"
        text report "Agent 보고서 JSON"
        string photo_path
        float latitude
        float longitude
        string status
        datetime created_at
    }
    employees {
        string emp_no PK
        string name
        datetime created_at
    }</pre>
<h2>테이블 상세</h2>
<p><b><code>users</code></b><b> — 기사 · 관리자 계정</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>설명</th></tr></thead><tbody><tr><td><code>role</code></td><td><code>user</code> (기사) / <code>admin</code> (관리자)</td></tr><tr><td><code>provider</code></td><td><code>email</code> / <code>google</code> 가입 방식</td></tr><tr><td><code>phone</code> · <code>vehicle_no</code> · <code>emp_no</code></td><td>전화번호 · 차량 번호 · 사번 (구글 첫 로그인 기사는 입력 필수)</td></tr><tr><td><code>hashed_password</code></td><td>argon2 해시 (구글 가입은 비어 있음 ⇒ 비밀번호 변경 · 찾기 거절)</td></tr></tbody></table></div>
<p><b><code>sleep_events</code></b><b> — 졸음 경고 기록</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>설명</th></tr></thead><tbody><tr><td><code>stage</code></td><td>경고 단계 1 ~ 3</td></tr><tr><td><code>reason</code></td><td><code>microsleep</code> 순간 졸음 · <code>perclos</code> 졸음 잦음 · <code>rest_overdue</code> 휴식 안 함 · <code>no_response</code> 퀴즈 응답 없음</td></tr><tr><td><code>method</code></td><td>판정 방법 <code>ear</code> / <code>cnn</code> / <code>mlkit</code> (사진 없이 온 경우)</td></tr><tr><td><code>ear</code> · <code>eye_closed_prob</code> · <code>perclos</code></td><td>서버 EAR · CNN 감음 확률 · 앱 PERCLOS</td></tr><tr><td><code>summary</code> · <code>guidance</code> · <code>report</code></td><td>LLM 상황 요약 · 기사가 실제로 들은 문장 · Agent 관리자 보고서 (JSON)</td></tr><tr><td><code>photo_path</code> · <code>latitude</code> · <code>longitude</code></td><td>졸음 확정 사진 · 위치</td></tr><tr><td><code>status</code></td><td><code>미확인</code> · <code>확인</code> · <code>조치완료</code> · <code>휴식완료</code></td></tr></tbody></table></div>
<p><b><code>employees</code></b><b> — 가입 가능한 사번 목록</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>설명</th></tr></thead><tbody><tr><td><code>emp_no</code></td><td>사번 (PK)</td></tr><tr><td><code>name</code></td><td>비워 두면 이름 확인 생략</td></tr></tbody></table></div>
<ul>
<li><code>users</code> <b>1 : N</b> <code>sleep_events</code></li>
<li>운행 중 상태 (단계 · 10분 졸음 기록 · 개인 기준 EAR · 휴식 시각 · 퀴즈 실패 횟수) = 서버 메모리</li>
<li>서버 재시작 시 DB 경고 기록으로 단계 · 10분 졸음 기록 복원 (조치완료 · 휴식완료 이전 기록 제외)</li>
</ul>
<hr/>
<h1>API 명세</h1>
<blockquote class="n-quote"><p>🔒 = JWT 토큰 필요 (12시간 · 운행 중 남은 시간 6시간 미만이면 <code>/drive/ping</code>이 새 토큰 발급) · 전체 형식은 <code>/docs</code></p></blockquote>
<h2>1️⃣ 핵심 API · <code>POST /detect</code></h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    IN["&lt;b&gt;앱 요청&lt;/b&gt;&lt;br/&gt;&lt;small&gt;사진 1장 + reason · closed_sec&lt;br/&gt;perclos · eye_open_prob · 위치&lt;/small&gt;"]
    REST["&lt;b&gt;휴식 중 여부 확인&lt;/b&gt;"]
    FACE["&lt;b&gt;① 2차 확인&lt;/b&gt;&lt;br/&gt;&lt;small&gt;face_service&lt;br/&gt;EAR + CNN&lt;/small&gt;"]
    CANCEL["&lt;b&gt;취소&lt;/b&gt;&lt;br/&gt;&lt;small&gt;둘 다 확실히 뜸&lt;br/&gt;사진 삭제&lt;/small&gt;"]
    STAGE["&lt;b&gt;② 단계 결정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;sleep_state&lt;br/&gt;10분 안 졸음 횟수&lt;/small&gt;"]
    SAVE["&lt;b&gt;③ DB 저장&lt;/b&gt;&lt;br/&gt;&lt;small&gt;사진 · 위치&lt;br/&gt;기사가 들은 문장&lt;/small&gt;"]
    RES["&lt;b&gt;④ 응답 (0.1초 미만)&lt;/b&gt;&lt;br/&gt;&lt;small&gt;stage · 음성 문장&lt;br/&gt;2단계 퀴즈&lt;/small&gt;"]
    BG["&lt;b&gt;⑤ 백그라운드&lt;/b&gt;&lt;br/&gt;&lt;small&gt;LLM 요약 · RAG 검색&lt;br/&gt;Agent 보고서 (2단계부터)&lt;/small&gt;"]
    IN --&gt; REST
    REST --&gt;|예| SKIP["&lt;b&gt;기록 안 함&lt;/b&gt;"]
    REST --&gt;|아니오| FACE
    FACE --&gt;|확실히 뜸| CANCEL
    FACE --&gt;|졸음 확정| STAGE --&gt; SAVE --&gt; RES
    SAVE --&gt; BG
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class IN,REST,CANCEL,STAGE,SAVE,RES,BG,SKIP gray
    class FACE blue</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>요청 항목 (multipart/form-data)</th><th>설명</th></tr></thead><tbody><tr><td><code>file</code></td><td>졸음 의심 순간 사진 1장 (감긴 프레임을 메모리에 들고 있다가 전송 · 고개를 떨궈 얼굴이 없으면 사진 없이)</td></tr><tr><td><code>reason</code></td><td><code>microsleep</code> / <code>perclos</code> 등 감지 이유 (비어 있으면 '사진 1장 테스트' ⇒ 서버 EAR만)</td></tr><tr><td><code>closed_sec</code></td><td>연속 감김 시간 (초)</td></tr><tr><td><code>perclos</code></td><td>최근 30초 눈 감은 비율 (0 ~ 1)</td></tr><tr><td><code>eye_open_prob</code></td><td>ML Kit 눈 뜸 확률</td></tr><tr><td><code>latitude</code> · <code>longitude</code></td><td>위치</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>응답 칸</th><th>내용</th></tr></thead><tbody><tr><td><code>is_sleep</code></td><td>졸음 확정 여부 (<code>false</code> = 서버 취소 · 휴식 중 무시)</td></tr><tr><td><code>stage</code> · <code>status</code></td><td>단계 0 ~ 3 · 단계 이름 (정상 · 주의 · 휴식 권고 · 긴급)</td></tr><tr><td><code>reason</code></td><td><code>microsleep</code> · <code>perclos</code> · <code>half</code> · <code>pre_warning</code> (예비 경고 · 기본 꺼짐)</td></tr><tr><td><code>face_found</code> · <code>ear</code> · <code>eye_closed_prob</code> · <code>eye_open_prob</code> · <code>method</code> · <code>ear_threshold</code></td><td>서버 판정 숫자 (얼굴 · EAR · CNN 감음 확률 · 앱 확률 · 판정 방법 · 개인 기준)</td></tr><tr><td><code>summary</code> · <code>guidance</code> · <code>driver_voice</code></td><td>상황 요약 · 기사가 들은 안내 · TTS 문장 ('○○님, 사실 하나 + 행동 하나' · 약 4초)</td></tr><tr><td><code>sleep_count_10min</code></td><td>10분 안 졸음 횟수</td></tr><tr><td><code>voice_quiz</code></td><td>2단계일 때만 <code>{quiz_id, type, speak, display, listen_sec}</code> (정답은 서버에만)</td></tr><tr><td><code>regulations</code></td><td>근거 규정 <code>[{title, source, content}]</code> (앱 [규정 보기])</td></tr><tr><td><code>event_id</code></td><td>저장된 경고 번호</td></tr></tbody></table></div>
<h2>2️⃣ 전체 엔드포인트</h2>
<h3>🔓 기본 · 회원 가입 · 로그인</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/</code></td><td>서버 안내</td></tr><tr><td>GET</td><td><code>/health</code></td><td>서버 · 눈 판정 모델 · <code>firebase_verify</code> 상태</td></tr><tr><td>GET</td><td><code>/admin</code></td><td>관리자 웹 페이지</td></tr><tr><td>POST</td><td><code>/users/employee/check</code></td><td>가입 1단계: 사번이 명단에 있고 아직 가입 안 했는지</td></tr><tr><td>POST</td><td><code>/users/phone/send</code> · <code>/users/phone/verify</code></td><td>전화번호 인증 (시연용 · 문자 대신 응답에 번호) ⇒ <code>phone_token</code> (30분)</td></tr><tr><td>POST</td><td><code>/users/email/send</code> · <code>/users/email/verify</code></td><td>이메일 인증번호 (5분) ⇒ <code>email_token</code> (30분)</td></tr><tr><td>POST</td><td><code>/users/signup</code></td><td>회원가입 (개인정보 동의 포함)</td></tr><tr><td>POST</td><td><code>/users/login</code></td><td>이메일 로그인 ⇒ JWT</td></tr><tr><td>POST</td><td><code>/users/google</code></td><td>구글 로그인 (관리자는 id_token 검증 필수 · 사번으로 가입한 관리자만 · 이메일로 가입한 Gmail 기사는 그 계정에 연결)</td></tr><tr><td>GET</td><td><code>/users/google/config</code></td><td>관리자 웹용 Firebase 공개 설정</td></tr><tr><td>POST</td><td><code>/users/find-email</code></td><td>이메일 찾기 (전화 인증 뒤 가린 이메일)</td></tr><tr><td>POST</td><td><code>/users/password/reset</code></td><td>비밀번호 찾기 (이메일 인증 뒤 새 비밀번호 · 구글 계정 거절)</td></tr></tbody></table></div>
<h3>🔒 내 정보</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET · PATCH</td><td><code>/users/me</code></td><td>내 정보 조회 · 이름 · 전화번호 · 차량번호 수정</td></tr><tr><td>PUT</td><td><code>/users/me/password</code></td><td>비밀번호 변경 (지금 비밀번호 확인)</td></tr><tr><td>POST</td><td><code>/users/me/email/request</code> · <code>/users/me/email/confirm</code></td><td>이메일 변경 (비밀번호 확인 ⇒ 새 이메일 인증)</td></tr><tr><td>POST · GET · DELETE</td><td><code>/users/me/photo</code></td><td>프로필 사진</td></tr></tbody></table></div>
<h3>🔒 운행 · 감지 (<code>routers/detect.py</code>)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/drive/start</code></td><td>운행 시작 (0 · 1단계만 초기화 · 2 · 3단계 유지 · 정차 뒤 15분 지났으면 휴식 먼저 인정 ⇒ 0단계 새 운행)</td></tr><tr><td>POST</td><td><code>/drive/calibrate</code></td><td>눈 기준 측정 사진 1장씩 (5장 중 얼굴 3장 이상 ⇒ 개인 기준 EAR · 계산은 별도 스레드라 다른 요청 안 막음)</td></tr><tr><td>POST</td><td><code>/drive/ping</code></td><td>30초마다 ⇒ stage · drive_min · rest_due · rest_message · (필요 시) 새 토큰</td></tr><tr><td>GET</td><td><code>/drive/state</code></td><td>앱을 다시 켰을 때 진행 중인 운행 · 단계 · 휴식 남은 시간</td></tr><tr><td>POST</td><td><code>/detect</code></td><td>졸음 의심 사진 확인 ⇒ 경고 단계 결정</td></tr><tr><td>POST</td><td><code>/drive/wake</code></td><td>3단계 [깨어 있어요] 응답 (10초 안 눌렀는지) 기록</td></tr><tr><td>POST</td><td><code>/drive/rest</code></td><td>[정차했어요] ⇒ 휴식 시작 (서버 시각) · 이미 쉬는 중이면 남은 시간</td></tr><tr><td>POST</td><td><code>/drive/resume</code></td><td>[운행 재개] ⇒ 15분 검사 ⇒ 2단계면 1단계 · 경고 '휴식완료'</td></tr><tr><td>POST</td><td><code>/drive/end</code></td><td>[운행 종료] ⇒ 운행만 종료 (2 · 3단계 유지) · AI 운행 리포트 (백그라운드)</td></tr><tr><td>GET</td><td><code>/drive/report/{report_id}</code></td><td>운행 리포트 AI 문장 (준비 전이면 <code>done=false</code>)</td></tr></tbody></table></div>
<h3>🔒 음성 퀴즈 · 경고 기록 · 규정 도우미 · 졸음쉼터</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/quiz/answer</code></td><td>운전 중 음성 퀴즈 답 채점</td></tr><tr><td>POST</td><td><code>/quiz/no-response-photo</code></td><td>2번째 퀴즈가 끝난 순간 사진 ⇒ '퀴즈 응답 없음' 경고 사진으로 교체 (경고마다 1번)</td></tr><tr><td>GET</td><td><code>/events/my</code></td><td>내 경고 목록 (최신순)</td></tr><tr><td>GET</td><td><code>/events/{event_id}/photo</code></td><td>경고 사진 (본인 · 관리자만 · 아니면 404)</td></tr><tr><td>PATCH</td><td><code>/events/{event_id}/status</code></td><td>처리 상태 변경 (조치완료 ⇒ 그 기사 3단계 해제 · 미처리 경고 일괄 조치완료)</td></tr><tr><td>GET</td><td><code>/chat/hello</code></td><td>규정 도우미 첫 인사말</td></tr><tr><td>POST</td><td><code>/chat</code></td><td>규정 도우미 (질문 ⇒ RAG ⇒ 근거 안에서만 답변 · AI 실패 시 규정 원문)</td></tr><tr><td>POST</td><td><code>/rest-areas/road-distance</code></td><td>졸음쉼터까지 자동차 도로 거리 · 시간 (실패 시 빈 결과 ⇒ 앱은 직선 거리)</td></tr></tbody></table></div>
<h3>🔒 관리자 (<code>routers/admin.py</code>)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/admin/signup/check</code></td><td>관리자 가입 1단계: 등록 사번 (<code>ADMIN_EMPLOYEE_NOS</code>) · 미가입 확인</td></tr><tr><td>POST</td><td><code>/admin/signup</code></td><td>관리자 가입 2단계: <code>role=admin</code> 계정 생성 (같은 접속 주소 5번 틀리면 10분 잠금)</td></tr><tr><td>GET</td><td><code>/admin/events</code></td><td>전체 경고 목록</td></tr><tr><td>GET</td><td><code>/admin/users</code></td><td>기사 목록</td></tr><tr><td>GET</td><td><code>/admin/stats/stage</code></td><td>단계별 통계</td></tr><tr><td>GET</td><td><code>/admin/stats/hourly</code></td><td>시간대별 통계</td></tr></tbody></table></div>
<h3>응답 형식 · 검증 규칙 · 오류 코드</h3>
<blockquote class="n-quote"><p>응답 칸 이름 = 앱 <code>sleep_response.dart</code> · <code>drive_status.dart</code> · <code>sleep_event.dart</code> · <code>mock_server.py</code>와 팀 약속 (변경 금지) · 숫자는 서버에서 int / float 확정 후 전송</p></blockquote>
<p><b>운행 API 응답</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>API</th><th>응답 칸</th></tr></thead><tbody><tr><td><code>POST /drive/start</code></td><td><code>success</code> · <code>message</code> · <code>stage</code> · <code>status</code></td></tr><tr><td><code>POST /drive/calibrate</code></td><td><code>count</code> · <code>needed</code> (5) · <code>done</code> · <code>ear_threshold</code> (5장 완료 시)</td></tr><tr><td><code>POST /drive/ping</code></td><td><code>stage</code> · <code>status</code> · <code>drive_min</code> · <code>rest_due</code> · <code>rest_message</code> ('○○님, 2시간 연속 운전했어요. 15분 이상 쉬어 가세요.') · <code>access_token</code> (갱신 시만)</td></tr><tr><td><code>GET /drive/state</code></td><td><code>active</code> · <code>stage</code> · <code>status</code> · <code>resting</code> · <code>rest_left_sec</code> · <code>drive_min</code> · <code>summary</code> · <code>guidance</code></td></tr><tr><td><code>POST /drive/wake</code></td><td><code>success</code> · <code>event_id</code> · <code>pressed</code> (10초 안 [깨어 있어요]) ⇒ 보고서 <code>wake</code> 칸 기록</td></tr><tr><td><code>POST /quiz/answer</code></td><td><code>success</code> · <code>passed</code> · <code>next_quiz</code> (1번 실패 시) · <code>stage_up</code> · <code>stage</code> · <code>status</code> · <code>message</code> · <code>no_response_event_id</code> (2번 실패 시)</td></tr><tr><td><code>POST /chat</code></td><td><code>success</code> · <code>answer</code> · <code>sources</code> <code>[{title, source, content, is_real}]</code> · <code>is_real</code></td></tr><tr><td><code>POST /rest-areas/road-distance</code></td><td><code>available</code> (서버 키 여부) · <code>results</code> <code>{key: {distance_m, duration_s}}</code> (못 구한 쉼터 제외)</td></tr></tbody></table></div>
<p><b>경고 기록 (</b><b><code>GET /events/my</code></b><b> · </b><b><code>GET /admin/events</code></b><b>)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>칸</th><th>내용</th></tr></thead><tbody><tr><td><code>id</code> · <code>user_id</code> · <code>stage</code> · <code>stage_label</code> · <code>status</code> · <code>reason</code></td><td>기본 정보</td></tr><tr><td><code>ear</code> · <code>eye_closed_prob</code> · <code>method</code> · <code>perclos</code></td><td>판정 숫자</td></tr><tr><td><code>summary</code> · <code>guidance</code> · <code>report</code></td><td>요약 · 안내 · 보고서 (<code>situation</code> · <code>stage_reason</code> · <code>regulation</code> · <code>recommended_action</code> · <code>location</code> · <code>eye</code> · <code>driving_quiz</code> · <code>rest</code> · <code>wake</code> · <code>is_real</code>)</td></tr><tr><td><code>photo_url</code> · <code>latitude</code> · <code>longitude</code> · <code>created_at</code></td><td>사진 주소 (<code>/events/{id}/photo</code> · 토큰 필요) · 위치 · 시각</td></tr><tr><td>관리자 전용 추가 칸</td><td><code>user_name</code> · <code>user_email</code> · <code>user_phone</code> · <code>user_vehicle_no</code> · <code>address</code> (카카오 도로명) · <code>urgent</code> (3단계 · 퀴즈 응답 없음)</td></tr><tr><td><code>GET /admin/users</code> 추가 칸</td><td><code>event_count</code> · <code>last_event_at</code> · <code>driving</code> (마지막 ping 2분 안) · <code>drive_min</code></td></tr></tbody></table></div>
<p><b>요청 검증 규칙</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>규칙</th></tr></thead><tbody><tr><td>비밀번호</td><td>8자리 이상 · 대문자 · 소문자 · 숫자 · 특수문자 각 1개 이상 (가입 · 변경 · 찾기 공통 · 한국어 오류 문구)</td></tr><tr><td>가입 동의</td><td><code>privacy_agreed=false</code> ⇒ 422 · 동의 여부는 DB 미저장</td></tr><tr><td>관리자 사번</td><td>숫자 4 ~ 12자리 · 한 사번 = 한 계정</td></tr><tr><td>업로드 사진</td><td>이미지 확장자만 · 빈 파일 거절 · 최대 10MB (413)</td></tr><tr><td>채팅</td><td>질문 1 ~ 500자 · 이전 대화 1개 2,000자 이하</td></tr><tr><td>인증번호</td><td>6자리 · 전화 5분 · 이메일 5 ~ 10분 · 인증 표 (<code>phone_token</code> · <code>email_token</code>) 30분 · 1번 사용 후 삭제</td></tr></tbody></table></div>
<p><b>주요 오류 응답</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>코드</th><th>상황</th></tr></thead><tbody><tr><td>400</td><td>사진 없는 사진 1장 테스트 · 정차 기록 없는 [운행 재개] · 인증번호 불일치 · 만료 · 구글 계정 비밀번호 / 이메일 변경 · 등록되지 않은 사번</td></tr><tr><td>401</td><td>토큰 없음 · 만료 · 구글 인증 실패 (id_token 검증)</td></tr><tr><td>403</td><td>기사 계정의 관리자 API 호출 · 사번 가입이 아닌 관리자 구글 로그인</td></tr><tr><td>404</td><td>없는 퀴즈 (채점 완료 · 서버 재시작) · 없는 경고 · 권한 없는 사진 · 가입되지 않은 이메일</td></tr><tr><td>409</td><td>15분 전 [운행 재개] (남은 초 안내) · 이미 가입된 이메일 · 사번 · 퀴즈 사진 중복</td></tr><tr><td>413</td><td>10MB 초과 사진</td></tr><tr><td>422</td><td>요청 형식 오류 · 비밀번호 규칙 · 개인정보 미동의</td></tr><tr><td>429</td><td>메일 요청 횟수 초과 · 관리자 사번 5번 틀림 (10분 잠금)</td></tr><tr><td>503</td><td>관리자 가입 닫힘 (<code>ADMIN_EMPLOYEE_NOS</code> 비어 있음) · 메일 하루 한도 초과</td></tr></tbody></table></div>
<h2>3️⃣ 회원 가입 · 로그인 흐름</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;① 사번 확인&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/users/employee/check&lt;br/&gt;employees 명단 · 미가입&lt;/small&gt;"] --&gt; B["&lt;b&gt;② 전화 인증&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/users/phone/send · verify&lt;br/&gt;시연용 demo_code&lt;/small&gt;"] --&gt; C["&lt;b&gt;③ 이메일 인증&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/users/email/send · verify&lt;br/&gt;Gmail SMTP&lt;/small&gt;"] --&gt; D["&lt;b&gt;④ 회원가입&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/users/signup&lt;br/&gt;개인정보 동의 필수&lt;/small&gt;"] --&gt; E["&lt;b&gt;⑤ 로그인&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/users/login · /users/google&lt;br/&gt;JWT 12시간&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E gray</pre>
<ul>
<li>로그인 응답: <code>{success, access_token, token_type, user}</code> (모의 서버와 같은 모양)</li>
<li>이메일로 가입한 Gmail 기사의 구글 로그인 ⇒ 그 계정에 연결 (이 경우 id_token 항상 검증)</li>
<li>구글 첫 로그인 기사 = 사번 · 전화번호 · 차량번호 입력 필수</li>
<li>전화 인증 = 시연용 (문자 대신 응답에 번호) ⇒ 실제 문자는 <code>send_code</code>에 문자 서비스 (예: 네이버 클라우드 SENS) 연결</li>
<li>인증 기록 · 메일 횟수 = 서버 메모리 (재시작 시 초기화)</li>
</ul>
<h2>4️⃣ Swagger (<code>/docs</code>)</h2>
<blockquote class="n-quote"><p>배포 서버 <code>/docs</code> 직접 캡처 (2026.12.04)</p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/swagger_list.png"/><figcaption class="n-cap">Swagger 목록</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/swagger_detail.png"/><figcaption class="n-cap">Swagger 상세</figcaption></figure>
<hr/>
<h1>관리자 웹 (<code>/admin</code>)</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>메뉴</th><th>내용</th></tr></thead><tbody><tr><td>로그인 · 가입</td><td>이메일 · 구글 로그인 (사번 가입 관리자만) · 등록 사번 확인 뒤 관리자 계정 생성</td></tr><tr><td>홈</td><td>긴급 (3단계) 카드 맨 위 · 운행 중 기사 · 오늘 경고 · 휴식 미준수 · 새 긴급 경고 알림 [바로 보기]</td></tr><tr><td>졸음 경고</td><td>달력 · 월 합계 도넛 · 단계 필터 · 경고 상세 (사진 · 주소 · AI 분석 · [전화 연결] · [조치완료])</td></tr><tr><td>통계</td><td>시간대별 경고 · 기사 상태 · 주간 경고 추이 · 경고 분석</td></tr><tr><td>기사 관리</td><td>운행 중 / 운행 안 함 목록 · 기사별 달력 · 경고 이력</td></tr><tr><td>내 정보</td><td>프로필 사진 · 이름 · 전화번호 · 이메일 변경 (인증번호)</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;① 앱 3단계&lt;/b&gt;"] --&gt; B["&lt;b&gt;② 알림 띠 · 알림음&lt;/b&gt;&lt;br/&gt;&lt;small&gt;최대 10초 안&lt;/small&gt;"] --&gt; C["&lt;b&gt;③ 경고 상세&lt;/b&gt;&lt;br/&gt;&lt;small&gt;위치 · 보고서 · 연락처&lt;/small&gt;"] --&gt; D["&lt;b&gt;④ 기사 전화 · [조치완료]&lt;/b&gt;"] --&gt; E["&lt;b&gt;⑤ 앱 0단계&lt;/b&gt;&lt;br/&gt;&lt;small&gt;2초 안 반영&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef red fill:#f9e6e6,stroke:#c95b5b,stroke-width:1.5px,color:#1e293b
    class B,C,D,E gray
    class A red</pre>
<ul>
<li>공통: 10초 자동 갱신 · 새 3단계 · 퀴즈 응답 없음 시 알림 띠 · 알림음 (삐 3번) · 탭 제목 깜빡임</li>
<li>경고 상세를 열면 미확인 ⇒ 확인 자동 변경 · 긴급 경고 먼저 정렬</li>
</ul>
<blockquote class="n-quote"><p><b>로그인 · 관리자 가입</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_login.png"/><figcaption class="n-cap">로그인 · 가입</figcaption></figure>
<blockquote class="n-quote"><p><b>홈 · 긴급 알림</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_home.png"/><figcaption class="n-cap">홈</figcaption></figure>
<blockquote class="n-quote"><p><b>졸음 경고 · AI 분석</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_detail.png"/><figcaption class="n-cap">경고 상세</figcaption></figure>
<blockquote class="n-quote"><p><b>통계 · 기사 관리 · 내 정보</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_stats.png"/><figcaption class="n-cap">통계</figcaption></figure>
<hr/>
<h1>졸음 판정 및 경고</h1>
<h2>1️⃣ 서버 2차 확인 규칙</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>조건</th><th>처리</th></tr></thead><tbody><tr><td>CNN 감음 확률 0.3 미만 <b>그리고</b> EAR 0.26 이상 (기준 0.23 + 0.03)</td><td>앱 의심 취소 (사진 삭제 · AI 호출 X)</td></tr><tr><td>사진 없음 · 서버 오류 · PERCLOS 의심</td><td>바로 졸음 확정</td></tr><tr><td>그 밖의 경우</td><td>졸음 확정</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;앱 의심 사진&lt;/b&gt;&lt;br/&gt;&lt;small&gt;POST /detect&lt;/small&gt;"] --&gt; B["&lt;b&gt;MediaPipe&lt;/b&gt;&lt;br/&gt;&lt;small&gt;얼굴 점 478개&lt;/small&gt;"] --&gt; C["&lt;b&gt;눈 점 12개&lt;/b&gt;&lt;br/&gt;&lt;small&gt;좌 6 · 우 6&lt;/small&gt;"]
    C --&gt; D["&lt;b&gt;EAR&lt;/b&gt;&lt;br/&gt;&lt;small&gt;눈 세로 ÷ 가로 · 평균 &lt; 0.23 = 감김&lt;/small&gt;"]
    C --&gt; E["&lt;b&gt;CNN&lt;/b&gt;&lt;br/&gt;&lt;small&gt;눈 크롭 ⇒ ResNet18 · 감음 확률&lt;/small&gt;"]
    D &amp; E --&gt; F["&lt;b&gt;둘 다 확실히 뜸?&lt;/b&gt;"]
    F --&gt;|예| G["&lt;b&gt;경고 취소&lt;/b&gt;&lt;br/&gt;&lt;small&gt;사진 즉시 삭제&lt;/small&gt;"]
    F --&gt;|아니오| H["&lt;b&gt;졸음 확정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;단계 결정 · 사진 30일 보관&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class A,B,C,G,H gray
    class D,E,F blue</pre>
<ul>
<li>두 방법 <b>모두</b> '확실히 뜸'일 때만 취소 ⇒ 진짜 졸음을 놓치지 않는 쪽 우선</li>
<li>반쯤 감은 눈: 평소 뜬 눈 EAR × 0.85 미만이 최근 4번 중 3번 ⇒ 확정</li>
<li>평가 결과: 진짜 졸음 잘못 취소 <b>0/159</b> · 뜬 눈 걸러 냄 159/160 · AI-Hub 안구 움직임 영상 데이터 감은 눈 잘못 취소 0/900</li>
</ul>
<h3>기준값 · 반쯤 감은 눈 취소율</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>EAR 기준 0.23</td><td>감은 눈 159장 · 뜬 눈 160장 비교 · 0.26 초과 시 오경보 급증</td></tr><tr><td>개인 기준</td><td>평소 EAR × 0.7 (0.15 ~ 0.25)</td></tr><tr><td>CNN 구간</td><td>0 ~ 0.3 취소 가능 · 0.3 ~ 0.4 애매 ⇒ 경고 쪽 · 0.4 이상 감김</td></tr><tr><td>얼굴 없음</td><td>취소 ⇒ 앱이 6초 뒤 사진 없이 재전송 ⇒ 확정</td></tr><tr><td>작은 눈</td><td>8px 미만 ⇒ CNN 없이 EAR만</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 420 }
  }
}}%%
xychart-beta horizontal
    title "반쯤 감은 눈 잘못 취소율 (팀 사진 109장, %)"
    x-axis ["CNN 단독", "CNN(미세조정) + EAR", "CNN(AI-Hub 안구 움직임) + EAR"]
    y-axis "%" 0 --&gt; 50
    bar [48.6, 26.6, 0]
    bar [0, 0, 22.9]</pre>
<h2>2️⃣ 눈 사진 전처리 (<code>services/eye_preprocess.py</code>)</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    S0["&lt;b&gt;원본 사진&lt;/b&gt;&lt;br/&gt;&lt;small&gt;앱 컬러 프레임&lt;/small&gt;"]
    S1["&lt;b&gt;① 눈꼬리 좌표&lt;/b&gt;&lt;br/&gt;&lt;small&gt;MediaPipe&lt;br/&gt;Face Landmarker&lt;/small&gt;"]
    S2["&lt;b&gt;② 눈 영역 크롭&lt;/b&gt;&lt;br/&gt;&lt;small&gt;눈 폭 × 1.5&lt;br/&gt;중심 0.03 위&lt;/small&gt;"]
    S3["&lt;b&gt;③ 흑백 · 64×64&lt;/b&gt;&lt;br/&gt;&lt;small&gt;1채널 ⇒ 3채널 복사&lt;/small&gt;"]
    S4["&lt;b&gt;④ 이미지별 정규화&lt;/b&gt;&lt;br/&gt;&lt;small&gt;평균 0 · 표준편차 1&lt;/small&gt;"]
    S5["&lt;b&gt;⑤ CNN&lt;/b&gt;&lt;br/&gt;&lt;small&gt;ResNet18&lt;br/&gt;감음 확률&lt;/small&gt;"]
    S0 --&gt; S1 --&gt; S2 --&gt; S3 --&gt; S4 --&gt; S5
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class S0,S1,S2,S3,S4,S5 gray</pre>
<ul>
<li>서버 CPU 눈 1개 약 5 ~ 13ms · 모델 파일 44.8MB</li>
<li>같은 MediaPipe 결과로 EAR (눈 세로 ÷ 가로 비율) 함께 계산</li>
</ul>
<h2>3️⃣ 경고 단계 규칙</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>조건</th><th>서버 처리</th></tr></thead><tbody><tr><td>🟡 1단계 주의</td><td>10분 안 졸음 1회</td><td>기록만 · AI 호출 X · 고정 문장</td></tr><tr><td>🟠 2단계 휴식 권고</td><td>10분 안 졸음 2회</td><td>음성 퀴즈 출제 (2단계에 들어갈 때마다) · Agent 보고서</td></tr><tr><td>🔴 3단계 긴급</td><td>3회 이상 · 2단계 퀴즈 중 졸음 확정 · 퀴즈 2번 실패</td><td>관리자 긴급 알림 · [깨어 있어요] 응답 기록</td></tr></tbody></table></div>
<ul>
<li>단계는 올라가기만 (<code>set_stage</code> = 지금 단계와 새 단계 중 큰 값 · <code>AGENT_MAX_STEP_UP = 0</code>)</li>
<li>AI 처리 중 관리자가 조치완료 ⇒ 단계 다시 올리지 않음 (<code>reset_count</code> 비교)</li>
<li>휴식 중 들어온 <code>/detect</code> = 기록 안 함</li>
<li>휴게 알림 뒤 15분 안에 안 쉬면 <code>rest_overdue</code> (휴식 안 함) 기록</li>
<li>정차 뒤 [운행 종료]해도 15분이 지나면 휴식 자동 인정</li>
</ul>
<h2>4️⃣ 운전 중 음성 퀴즈 (<code>services/voice_quiz_service.py</code>)</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;2단계 진입&lt;/b&gt;"] --&gt; B["&lt;b&gt;문장 읽기&lt;/b&gt;&lt;br/&gt;&lt;small&gt;TTS · '크게 말하세요'&lt;/small&gt;"]
    B --&gt; C["&lt;b&gt;따라 말하기 듣기&lt;/b&gt;&lt;br/&gt;&lt;small&gt;STT 10초&lt;/small&gt;"]
    C --&gt; D["&lt;b&gt;서버 채점&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/quiz/answer&lt;/small&gt;"]
    D --&gt;|통과| E["&lt;b&gt;2단계 버튼&lt;/b&gt;&lt;br/&gt;&lt;small&gt;[쉼터 안내] · [정차했어요]&lt;/small&gt;"]
    D --&gt;|실패| F["&lt;b&gt;다시 한번&lt;/b&gt;&lt;br/&gt;&lt;small&gt;기회 2번&lt;/small&gt;"]
    F --&gt; C
    F --&gt;|2번 실패| G["&lt;b&gt;3단계&lt;/b&gt;&lt;br/&gt;&lt;small&gt;퀴즈 응답 없음 · 관리자 알림&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E,F,G gray</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>유형</td><td><b>따라 말하기만</b> (<code>VOICE_QUIZ_TYPES = ("repeat",)</code>) · 10 ~ 15글자 안전 다짐 문장 100개</td></tr><tr><td>채점</td><td>공백 · 문장부호 제거 후 1 − 편집 거리 ÷ 글자 수 ≥ <b>0.7</b> (들은 말 중 가장 비슷한 부분)</td></tr><tr><td>시간 · 기회</td><td>듣기 10초 · 기회 2번</td></tr><tr><td>덧셈 제외 이유</td><td>숫자를 기억해 계산하느라 폰 화면을 보게 됨 (11/19 시연에서 발견)</td></tr><tr><td>인식률 (KPI 5️⃣)</td><td>조용한 곳 95% · 주행 소음 64 ⇒ 66 ⇒ 67% (목표 90% 미달)</td></tr></tbody></table></div>
<ul>
<li>근거: 도로교통법 제49조 + 시행령 제29조 (손 안 쓰는 장치 예외) ⇒ 음성 방식</li>
<li>정답은 서버에만 · 채점한 문제 삭제 (재전송 방지) · 같은 문장 연달아 출제 X</li>
<li>100문장 × 99 = 9,900짝 전수 채점 ⇒ 다른 문장으로 통과되는 짝 36 ⇒ 0</li>
<li>퀴즈 통과해도 단계 유지 (회복은 휴식으로만) · 퀴즈 중에도 졸음 감지 계속</li>
<li>문장 틀이 같은 짝 (유사도 0.92) ⇒ 22문장 재작성 · 참고 연구 Takayama &amp; Nass (2008) · Zhang 외 (2025)</li>
</ul>
<hr/>
<h1>눈 판정 모델 (CNN)</h1>
<h2>1️⃣ 데이터셋</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>용도</th><th>데이터</th><th>대상 · 규모</th></tr></thead><tbody><tr><td>기본 학습</td><td>MRL Eye Dataset</td><td>외국인 · 적외선 · 37명 · 8.5만 장</td></tr><tr><td>미세 학습</td><td>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상</td><td>한국인 · 적외선 · 599명</td></tr><tr><td>미세 학습</td><td>AI-Hub 안구 움직임 영상 데이터 (TS_G1_1)</td><td>한국인 · 컬러 · 324명</td></tr><tr><td>측정</td><td>AI-Hub 안구 움직임 영상 데이터 (Validation)</td><td>한국인 · 컬러 · 151명</td></tr><tr><td>최종 시험</td><td>AI-Hub 안구 움직임 영상 데이터 (TS_G1_2) · AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상</td><td>한국인 · 컬러 · 255명 / 컬러 영상 47명</td></tr><tr><td>확인 · 비교</td><td>팀 사진 · CEW</td><td>5명 458장 / 외국인 인터넷 사진 2,423장 (학습 미사용)</td></tr></tbody></table></div>
<ul>
<li>클래스 불균형: [뜸]만 답해도 정확도 98% ⇒ 학습 1:1 균등 추출 · 평가 = 균형 정확도</li>
<li>피험자 중복: MRL Eye Dataset 피험자 기준 재분할 · AI-Hub 안구 움직임 영상 데이터 Validation과 겹치는 피험자 학습 제외</li>
<li>학습 사진 GitHub 미업로드 (AI-Hub 데이터 재배포 금지) · 학습 노트북 = <a href="04_README_%EB%85%B8%ED%8A%B8%EB%B6%81.md"><code>notebooks/</code></a></li>
</ul>
<h2>2️⃣ 모델 사양</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>모델</td><td>ResNet18 · ImageNet 사전학습 · <code>ml_models/eye_cnn_548.pt</code> (44.8MB)</td></tr><tr><td>입력</td><td>눈 폭 × 1.5 크롭 ⇒ 흑백 64×64 ⇒ 사진별 정규화 (<code>eye_preprocess.py</code> 학습 · 서버 공용)</td></tr><tr><td>학습</td><td>AdamW (lr 3e-4 · weight decay 1e-4) · Cosine · 배치 256 · 최대 12 에포크 (조기 종료)</td></tr><tr><td>미세조정</td><td>lr 3e-5 · 5 에포크 · BCE · 감음 : 뜸 = 1 : 1</td></tr><tr><td>속도</td><td>서버 CPU 눈 1개 5 ~ 13ms</td></tr><tr><td>선정 이유</td><td>EfficientNet-B0 · MobileNetV3와 한국인 정확도 동일 · 적외선 성능 유지 · 서버 코드 그대로</td></tr></tbody></table></div>
<h2>3️⃣ 개선 과정</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>학습 데이터</th><th>결과</th></tr></thead><tbody><tr><td>베이스라인</td><td>MRL Eye Dataset (외국인)</td><td>공개 95.9% ≠ 한국인 82.5%</td></tr><tr><td>미세조정</td><td>MRL Eye Dataset ⇒ AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상</td><td>93.8% (트럭 96.5%) · 적외선용 보관</td></tr><tr><td><b>최종 채택</b></td><td>MRL Eye Dataset ⇒ AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 ⇒ AI-Hub 안구 움직임 영상 데이터 TS_G1_1</td><td>151명 83.1 ⇒ <b>99.4%</b> · 감은 눈 취소 9.2 ⇒ 0%</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 420 }
  }
}}%%
xychart-beta
    title "한국인 균형 정확도 (%)"
    x-axis ["MRL Eye", "+ AI-Hub 졸음운전", "+ AI-Hub 안구 움직임"]
    y-axis "%" 50 --&gt; 100
    bar [82.5, 93.8, 0]
    bar [0, 0, 99.4]</pre>
<blockquote class="n-quote"><p>정확도를 바꾼 것 = 모델 종류가 아닌 <b>한국인 · 컬러 데이터</b></p></blockquote>
<h3>실험 관리 · 후보 선정 · 최종 검증</h3>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;① 가설 · 합격선&lt;/b&gt;&lt;br/&gt;&lt;small&gt;결과 전 커밋&lt;/small&gt;"] --&gt; B["&lt;b&gt;② Colab 학습&lt;/b&gt;&lt;br/&gt;&lt;small&gt;T4 · 시드 0 / 1&lt;/small&gt;"] --&gt; C["&lt;b&gt;③ W&amp;B 기록&lt;/b&gt;&lt;br/&gt;&lt;small&gt;eye-cnn 29개 run&lt;/small&gt;"] --&gt; D["&lt;b&gt;④ 후보 1개 선택&lt;/b&gt;&lt;br/&gt;&lt;small&gt;두 시드 모두 감은 눈 취소 0&lt;br/&gt;오경보 3% 이하&lt;/small&gt;"] --&gt; E["&lt;b&gt;⑤ 새 시험지 1번&lt;/b&gt;&lt;br/&gt;&lt;small&gt;처음 쓰는 사람&lt;/small&gt;"] --&gt; F["&lt;b&gt;⑥ 채택 / 탈락&lt;/b&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E gray
    class F blue</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>후보</th><th>반쯤 감은 눈 취소 (시드 0 / 1 평균)</th><th>감은 눈 취소</th><th>결과</th></tr></thead><tbody><tr><td>half1</td><td>24.0%</td><td>0 / 0</td><td>최종 시험 후보 ⇒ 탈락</td></tr><tr><td>focal</td><td>25.0%</td><td>0 / 0</td><td>후보</td></tr><tr><td>기존 설정</td><td>37.9%</td><td>0 / 1</td><td>탈락</td></tr><tr><td><b>eye_cnn_548</b></td><td>—</td><td>0</td><td><b>서버 채택</b></td></tr></tbody></table></div>
<ul>
<li>같은 모델도 시드만 바꾸면 한국인 감음 재현율 79 ~ 92% ⇒ 공개 데이터 점수로 선택 X</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>검증</th><th>결과</th></tr></thead><tbody><tr><td>학습 · 시험 같은 피험자</td><td>0명 · 0장</td></tr><tr><td>균형 정확도 (부트스트랩)</td><td>99.4% (99.2 ~ 99.7%) · 라벨 무작위 섞기 49.2% ⇒ 누수 없음</td></tr><tr><td>틀린 사진 직접 검토</td><td>60장 중 57장 = 라벨 오류</td></tr><tr><td>노트북 vs 실제 서버</td><td>458 / 458 일치</td></tr><tr><td>처음 보는 데이터 (AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상 · 6명)</td><td>감은 눈 261 / 261 · 균형 97.3%</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>탈락한 시도</th><th>이유</th></tr></thead><tbody><tr><td>반쯤 감은 눈 = 감음 학습</td><td>최종 시험 (255명) 오경보 3.4 ⇒ 6.2% (+2.9%p)</td></tr><tr><td>half1</td><td>최종 시험 (AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상 · 47명) 오경보 29.1 ⇒ 37.5% (+8.4%p)</td></tr><tr><td>세로 누르기 증강</td><td>측정용 데이터에서 효과 재현 X</td></tr></tbody></table></div>
<hr/>
<h1>AI 구성</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>구성</th><th>파일</th><th>역할</th></tr></thead><tbody><tr><td>눈 판정</td><td><code>services/face_service.py</code> · <code>eye_preprocess.py</code></td><td>MediaPipe EAR · CNN 2차 확인 · 눈 크롭 전처리</td></tr><tr><td>단계 상태</td><td><code>services/sleep_state.py</code></td><td>기사별 단계 · 10분 졸음 기록 · 개인 기준 · 반쯤 감은 눈</td></tr><tr><td>운행 타이머</td><td><code>services/drive_timer.py</code></td><td>연속 운전 시간 · 휴게 알림 · 휴식 안 함</td></tr><tr><td>LLM</td><td><code>services/llm_service.py</code></td><td>상황 요약 (판정 숫자만 입력 · 1 ~ 2문장)</td></tr><tr><td>RAG</td><td><code>services/rag_service.py</code></td><td><code>knowledge/</code> 규정 문서 임베딩 · 검색 (Chroma)</td></tr><tr><td>Agent</td><td><code>services/agent_service.py</code></td><td>관리자 보고서 · 운행 정리 (Function Calling)</td></tr><tr><td>규정 챗봇</td><td><code>services/chat_service.py</code></td><td>질문 ⇒ 근거 번호 [n] 포함 해요체 답변</td></tr><tr><td>음성 퀴즈</td><td><code>services/voice_quiz_service.py</code></td><td>출제 · 채점</td></tr><tr><td>쉼터 거리</td><td><code>services/route_distance_service.py</code></td><td>카카오 길찾기 도로 거리 · 시간</td></tr><tr><td>메일</td><td><code>services/mail_service.py</code></td><td>인증번호 메일 (1분 간격 · 1시간 5통 · 하루 한도)</td></tr><tr><td>사번</td><td><code>services/employee_service.py</code></td><td>기사 · 관리자 사번 확인</td></tr><tr><td>구글 검증</td><td><code>services/firebase_verify.py</code></td><td>Firebase id_token 검증</td></tr><tr><td>사진 정리</td><td><code>services/photo_cleanup.py</code></td><td>오래된 경고 사진 삭제</td></tr></tbody></table></div>
<h2>1️⃣ 관리자 보고서 (Agent)</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    T["&lt;b&gt;템플릿 보고서 먼저 저장&lt;/b&gt;&lt;br/&gt;&lt;small&gt;경고와 동시 · 숫자만 채움&lt;/small&gt;"] --&gt; AG["&lt;b&gt;Agent&lt;/b&gt;&lt;br/&gt;&lt;small&gt;졸음 기록 조회 · 규정 검색&lt;/small&gt;"]
    AG --&gt; CK["&lt;b&gt;코드 검사&lt;/b&gt;&lt;br/&gt;&lt;small&gt;숫자 일치 여부&lt;/small&gt;"]
    CK --&gt;|예| AI["&lt;b&gt;AI 보고서로 교체&lt;/b&gt;"]
    CK --&gt;|아니오| TP["&lt;b&gt;템플릿 유지&lt;/b&gt;"]
    AI &amp; TP --&gt; OUT["&lt;b&gt;관리자 웹 · 앱 운행 리포트&lt;/b&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class T,CK,TP,OUT gray
    class AG,AI blue</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>도구</td><td>최근 졸음 기록 조회 · 규정 검색 (Function Calling)</td></tr><tr><td>출력</td><td>JSON (<code>situation</code> · <code>stage_reason</code> · <code>regulation</code> · <code>recommended_action</code>) + 위치</td></tr><tr><td>관리자 웹 표시</td><td>위 4칸 + <b>기사님이 한 일</b> (퀴즈 결과 · [깨어 있어요] · [정차했어요] · 휴식을 일어난 순서대로) + 휴식 기록</td></tr><tr><td>규칙</td><td>결정된 단계 변경 금지 · 조치는 정해진 범위 안에서만 (기사에게 전화 · 정차 · 휴식 확인 · 조치완료)</td></tr><tr><td>근거 규정</td><td>연속 운전 기준 미만 ⇒ 도로교통법 제45조 / 이상 ⇒ 휴게시간 규정 + 제45조</td></tr><tr><td>안정성</td><td>AI 실패 · 시간 초과에도 보고서가 비지 않도록 템플릿 우선 저장 (Agent 제한 30초)</td></tr></tbody></table></div>
<h2>2️⃣ 규정 도우미 (RAG)</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    Q1["&lt;b&gt;① 규정 질문&lt;/b&gt;&lt;br/&gt;&lt;small&gt;채팅 · 경고 상황&lt;/small&gt;"] --&gt; Q2["&lt;b&gt;② 후속 질문 처리&lt;/b&gt;&lt;br/&gt;&lt;small&gt;짧은 질문만 직전 질문 결합&lt;/small&gt;"] --&gt; Q3["&lt;b&gt;③ 라우팅&lt;/b&gt;&lt;br/&gt;&lt;small&gt;법령 · 일반 자료 구분&lt;/small&gt;"] --&gt; Q4["&lt;b&gt;④ 검색&lt;/b&gt;&lt;br/&gt;&lt;small&gt;gemini-embedding-2&lt;/small&gt;"]
    Q4 &lt;--&gt; CH[("&lt;b&gt;Chroma&lt;/b&gt;&lt;br/&gt;&lt;small&gt;chroma_db/&lt;/small&gt;")]
    KN["&lt;b&gt;knowledge/&lt;/b&gt;&lt;br/&gt;&lt;small&gt;법령 8조 · 공식 자료 3건&lt;/small&gt;"] --&gt;|처음 1번 색인| CH
    Q4 --&gt; L1["&lt;b&gt;⑤ LLM 답변&lt;/b&gt;&lt;br/&gt;&lt;small&gt;gemini-3.5-flash-lite&lt;/small&gt;"] --&gt; L2["&lt;b&gt;⑥ 코드 검사&lt;/b&gt;&lt;br/&gt;&lt;small&gt;숫자 불일치 시 템플릿&lt;/small&gt;"] --&gt; L3["&lt;b&gt;⑦ 답 + 근거 카드&lt;/b&gt;&lt;br/&gt;&lt;small&gt;출처 배지 · 원문&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    classDef yellow fill:#faf3dc,stroke:#d9b85c,stroke-width:1.5px,color:#1e293b
    class Q1,Q2,Q3,L2,L3 gray
    class Q4,L1 blue
    class CH,KN yellow</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>문서</td><td>도로교통법 · 화물 · 여객 시행규칙 · 교통사고처리 특례법 등 법령 8조 + 공식 자료 3건</td></tr><tr><td>자동 재생성</td><td><code>.txt</code> 문서 · 임베딩 모델 변경 시 <code>chroma_db</code> 다시 만듦</td></tr><tr><td>AI 실패</td><td>검색한 규정 원문 4건 + [규정 원문으로 안내]</td></tr><tr><td>자료 밖 주제</td><td>[제가 가진 자료에 없어요]</td></tr><tr><td>졸음운전 처벌 질문</td><td>명시 조문 없음 ⇒ 제45조 (과로) · 제154조 · 특례법 근거 안내</td></tr><tr><td>2시간 · 15분 휴게 대상</td><td>화물차 · 시외 · 전세버스만 (시내버스 · 택시 별도)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>검색 개선</th><th>결과</th></tr></thead><tbody><tr><td>임베딩 교체 (001 ⇒ 2)</td><td>MRR 0.891 ⇒ 0.948 · 1위 정답 0.875 ⇒ 0.938</td></tr><tr><td>일상어 질문에 법령 낱말 덧붙이기</td><td>정답률 66.7 ⇒ 96.7% (2차 88.9 ⇒ 97.2%)</td></tr><tr><td>문서 종류 구분 · 핵심 경로 법령만</td><td>법령 1위 4/6 ⇒ 6/6</td></tr></tbody></table></div>
<h3>RAG 문서 (<code>knowledge/</code> 11개)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>파일</th><th>내용</th><th>쓰는 곳</th></tr></thead><tbody><tr><td><code>law_road_traffic_act_art45.txt</code></td><td>도로교통법 제45조 — 과로 · 질병 · 약물 등 상태 운전 금지 (졸음운전 법적 근거)</td><td>경고 안내 · 보고서 근거 (경고 경로 1순위)</td></tr><tr><td><code>law_road_traffic_act_art49.txt</code></td><td>도로교통법 제49조 — 운전 중 휴대전화 · 영상표시장치</td><td>핸즈프리 예외 (음성 퀴즈)</td></tr><tr><td><code>law_road_traffic_act_art154.txt</code></td><td>도로교통법 제154조 — 제45조 위반 30만원 이하 벌금 · 구류</td><td>규정 도우미 처벌 질문</td></tr><tr><td><code>law_road_traffic_decree_art29.txt</code></td><td>도로교통법 시행령 제29조 — 손으로 잡지 않고 쓰는 장치</td><td>핸즈프리 예외</td></tr><tr><td><code>law_freight_transport_rule_art21.txt</code></td><td>화물자동차 운수사업법 시행규칙 제21조 — 휴게시간 보장 (2시간 ⇒ 15분)</td><td>휴게 알림 · 관리자 보고서</td></tr><tr><td><code>law_freight_transport_rule_art22.txt</code></td><td>같은 규칙 제22조 — 운전자 휴게 · 휴대전화 준수사항</td><td>휴게 알림</td></tr><tr><td><code>law_passenger_transport_rule_art44_6.txt</code></td><td>여객자동차 운수사업법 시행규칙 제44조의6 — 버스 휴식시간</td><td>버스 기사 안내</td></tr><tr><td><code>law_traffic_accident_act_art3.txt</code></td><td>교통사고처리 특례법 제3조 — 처벌의 특례</td><td>사고 처벌 질문</td></tr><tr><td><code>guide_drowsy_driving_koroad_20250411.txt</code></td><td>한국도로교통공단 보도자료 — 졸음운전 통계 · 예방수칙</td><td>쉬는 방법 · 통계</td></tr><tr><td><code>guide_drowsy_driving_nfa_20240409.txt</code></td><td>정책브리핑 (소방청) — 졸음운전 예방수칙</td><td>쉬는 방법 · 통계</td></tr><tr><td><code>guide_rest_area_molit_20260811.txt</code></td><td>정책브리핑 (국토교통부) — 졸음쉼터 이용 안내</td><td>졸음쉼터 안내</td></tr></tbody></table></div>
<ul>
<li>문서 형식: 파일 1개 = 조 1개 · 첫 줄 머리말 4칸 (법령명 · 조항 · 시행일 · 출처 URL) · 조항에 '해당 없음' = 일반 자료 · '벌칙' · '처벌' = 처벌 주제 분류</li>
<li>파일 이름: <code>law_</code> = 법령 · <code>guide_</code> = 일반 자료 · <code>law_freight</code> = 화물차 규정</li>
<li>색인: 문서 변경 시 다음 검색 때 <code>chroma_db/</code> 재생성 · 문단 100개 초과 시 90개씩 1분 간격 (임베딩 무료 한도 분당 100)</li>
<li>법령 원문 = 국가법령정보센터 HWP와 130문단 전부 대조 완료 · 정책브리핑 자료 = 공공누리 제4유형 (변경 금지 · 출처 표기)</li>
<li>미포함: 범칙금 · 과태료 액수 (법령 별표 내용 없음) ⇒ 휴대전화 처벌 질문은 금지 · 예외까지만 답변</li>
</ul>
<h2>3️⃣ LLM · 프롬프트</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>결과</th></tr></thead><tbody><tr><td><b>gemini-3.5-flash-lite</b></td><td>채택 · 21회 시도 전부 성공 · 1 ~ 2초</td></tr><tr><td>gemini-3.8-flash</td><td>탈락 · 503 · 60초 초과 반복</td></tr><tr><td>gemini-3.1-flash-lite</td><td>예비 · 실패 시 자동 전환</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>프롬프트 설정</th><th>내용</th></tr></thead><tbody><tr><td>temperature</td><td>0.2 (규정 도우미 · 경고 보고서) · 0.3 (운행 종료 리포트)</td></tr><tr><td>근거 · 범위</td><td>근거 문단만 사용 · 가까운 규정은 대상 밝혀 안내 · 관계없는 질문만 거절</td></tr><tr><td>말투</td><td>-해요체 · 법령은 단정 X · 사안별 안내</td></tr><tr><td>시간 제한</td><td>규정 도우미 20초 · 경고 요약 5초 · Agent 30초 ⇒ 늦으면 기본 문장</td></tr><tr><td>호출 최적화</td><td>1단계는 LLM 호출 X (템플릿)</td></tr></tbody></table></div>
<p><b>안정성 · 개인정보 장치</b></p>
<ul>
<li>얼굴 사진은 Gemini로 보내지 않음 ⇒ 판정 숫자 글자만 전송 (11/26)</li>
<li><code>USE_REAL_AI</code> · <code>FALLBACK_ON_ERROR</code>: 호출 실패 시 템플릿 문장 · 대표 규정 원문 3건 반환</li>
<li>주 모델 실패 시 <code>gemini-3.1-flash-lite</code>로 자동 전환</li>
<li>답변 속 숫자를 근거 · <code>facts</code>와 대조 ⇒ 불일치 시 템플릿 교체 (<code>is_real = false</code>)</li>
</ul>
<hr/>
<h1>보안 · 개인정보</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>보관</th><th>처리 위치</th></tr></thead><tbody><tr><td>출발 전 얼굴 사진 (5장)</td><td>개인 기준 EAR 계산 직후 삭제</td><td><code>/drive/calibrate</code></td></tr><tr><td>졸음 의심 사진 (취소)</td><td>확인 직후 삭제</td><td><code>/detect</code> (<code>uploads/tmp/</code>)</td></tr><tr><td>인증번호</td><td>5 ~ 10분</td><td>메일 · 전화 인증</td></tr><tr><td>로그인 토큰</td><td>12시간 (운행 중 ping으로 갱신)</td><td>JWT</td></tr><tr><td>졸음 확정 사진 · 기록</td><td>30일 뒤 자동 삭제</td><td><code>services/photo_cleanup.py</code></td></tr></tbody></table></div>
<ul>
<li>외부 전송: Gemini (졸음 판정 수치 · 규정 도우미 질문 · 얼굴 사진 X) · Firebase · 구글 SMTP · Kakao (확정 위치 좌표 · 쉼터 길찾기 출발 위치)</li>
<li>미수집: 주행 영상 · 음성 녹음 · 가짜 얼굴 사진</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>접근 통제</th><th>내용</th></tr></thead><tbody><tr><td>동의</td><td>가입 시 사진 · 위치 수집 및 외부 전송 · 보관 동의 필수 (미동의 422)</td></tr><tr><td>권한 분리</td><td>기사 계정의 관리자 API 호출 403 · 연락처는 관리자 전용 API</td></tr><tr><td>사진 열람</td><td>본인 · 관리자만 · 권한 없음 · 미존재 모두 404 · 캐싱 비활성화</td></tr><tr><td>암호화</td><td>비밀번호 Argon2 단방향 해시 · 비밀 키 <code>.env</code> 분리</td></tr><tr><td>관리자 가입</td><td>등록 사번만 (<code>ADMIN_EMPLOYEE_NOS</code>) · 같은 접속 주소 5번 틀리면 10분 잠금</td></tr><tr><td>구글 로그인</td><td>관리자는 id_token 항상 검증 · 기사는 <code>FIREBASE_VERIFY</code></td></tr></tbody></table></div>
<h2>메일 인증 구조 · 요청 제한</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;앱 · 관리자 웹&lt;/b&gt;&lt;br/&gt;&lt;small&gt;메일 계정 없음&lt;/small&gt;"] --&gt; B["&lt;b&gt;우리 서버&lt;/b&gt;&lt;br/&gt;&lt;small&gt;.env 계정 · 횟수 확인&lt;/small&gt;"] --&gt; C["&lt;b&gt;구글 SMTP&lt;/b&gt;&lt;br/&gt;&lt;small&gt;TLS · 인증서 검증&lt;/small&gt;"] --&gt; D["&lt;b&gt;받은 메일함&lt;/b&gt;&lt;br/&gt;&lt;small&gt;6자리 인증번호&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class A,C,D gray
    class B blue</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>요청 제한</th><th>값</th></tr></thead><tbody><tr><td>같은 이메일 재요청</td><td>1분에 1번 (<code>MAIL_COOLDOWN_SEC</code>)</td></tr><tr><td>같은 이메일 시간당</td><td>1시간에 5번 (<code>MAIL_PER_EMAIL_HOURLY</code>)</td></tr><tr><td>서버 전체 하루</td><td>100통 (<code>MAIL_DAILY_LIMIT</code>)</td></tr></tbody></table></div>
<hr/>
<h1>설정값 (<code>config.py</code>)</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>설정</th><th>값</th><th>설명</th></tr></thead><tbody><tr><td><code>EAR_THRESHOLD</code></td><td>0.23</td><td>기본 EAR 기준 (10/28 KPI 1️⃣ 0.20 ⇒ 0.23)</td></tr><tr><td><code>CONFIRM_OPEN_MARGIN</code></td><td>0.03</td><td>EAR ≥ 기준 + 이 값 ⇒ 확실히 뜸</td></tr><tr><td><code>CNN_CLOSED_PROB</code></td><td>0.4</td><td>CNN 감음 기준 (<code>eye_cnn_548.pt</code>)</td></tr><tr><td><code>CALIB_FRAMES</code> · <code>CALIB_RATIO</code></td><td>5장 · 0.7</td><td>개인 기준 = 뜬 눈 EAR 중간값 × 0.7 (0.15 ~ 0.25)</td></tr><tr><td><code>WINDOW_MIN</code></td><td>10분 (시연 3분)</td><td>졸음 횟수 구간 · 1단계 자동 해제</td></tr><tr><td><code>DRIVE_LIMIT_MIN</code></td><td>120분 (시연 2분)</td><td>연속 운전 휴게 알림</td></tr><tr><td><code>REST_MIN</code> · <code>REST_GRACE_MIN</code></td><td>15분 · 15분</td><td>휴식 인정 시간 · 알림 뒤 휴식 유예</td></tr><tr><td><code>PING_SEC</code></td><td>30초</td><td>앱 상태 전송 간격 (앱 <code>pingSec</code>과 동일)</td></tr><tr><td><code>TOKEN_EXPIRE_MIN</code></td><td>12시간</td><td>운행 중 로그인 끊김 방지</td></tr><tr><td><code>VOICE_QUIZ_MAX_TRIES</code> · <code>LISTEN_SEC</code></td><td>2번 · 10초</td><td>퀴즈 기회 · 듣는 시간</td></tr><tr><td><code>REPEAT_MIN_SCORE</code></td><td>0.7</td><td>따라 말하기 통과 기준 (KPI 5️⃣ 0.8 ⇒ 0.7)</td></tr><tr><td><code>ADMIN_SIGNUP_MAX_FAILS</code> · <code>LOCK_MIN</code></td><td>5번 · 10분</td><td>관리자 사번 알아맞히기 방지</td></tr></tbody></table></div>
<hr/>
<h1>모듈별 상세</h1>
<blockquote class="n-quote"><p>각 파일 맨 위 주석 = 담당 · 우선순위 · 하는 일 · 이름 약속 (다른 파일이 부르는 함수 이름 · JSON 칸 이름은 변경 금지)</p></blockquote>
<h2>라우터 (<code>routers/</code>) · <code>/detect</code> 처리 순서</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파일</th><th>담당</th><th>우선</th><th>내용</th></tr></thead><tbody><tr><td><code>detect.py</code></td><td>박은비</td><td>P0</td><td><code>/detect</code> 졸음 확인 + 운행 API 전체 (start · calibrate · ping · state · wake · rest · resume · end · report)</td></tr><tr><td><code>quiz.py</code></td><td>박은비</td><td>P1</td><td>음성 퀴즈 채점 · 2번 실패 시 단계 +1 · <code>no_response</code> 경고 저장 · 퀴즈 종료 사진</td></tr><tr><td><code>event.py</code></td><td>권덕윤</td><td>P0</td><td>내 경고 목록 · 사진 (본인 · 관리자만) · 처리 상태 변경</td></tr><tr><td><code>admin.py</code></td><td>권덕윤</td><td>P0</td><td>관리자 경고 · 기사 목록 · 통계 · 사번 가입 · <code>require_admin</code> · 카카오 주소 변환</td></tr><tr><td><code>user.py</code></td><td>공통</td><td>P0</td><td>가입 · 로그인 · 구글 로그인 · 사번 · 전화 · 이메일 인증 · 내 정보 · 프로필 사진</td></tr><tr><td><code>chat.py</code></td><td>장수연</td><td>P2</td><td>규정 도우미 인사말 · 답변</td></tr><tr><td><code>rest_area.py</code></td><td>장수연</td><td>P2</td><td>졸음쉼터 도로 거리 · 시간</td></tr></tbody></table></div>
<p><b><code>/detect</code></b><b> 처리 순서 (</b><b><code>detect.py</code></b><b>)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>순서</th><th>처리</th></tr></thead><tbody><tr><td>①</td><td>로그인 · 사진 임시 저장 (<code>uploads/tmp/</code>) · 휴식 중이면 무시 · 반쯤 감은 눈 (<code>half</code>)은 최근 4번 중 3번일 때만 확정</td></tr><tr><td>②</td><td><code>face_service</code> 2차 확인 (CNN + EAR) ⇒ 취소면 사진 삭제 후 바로 응답 (AI 호출 X)</td></tr><tr><td>③</td><td><code>sleep_state</code>에 졸음 1회 ⇒ 규칙 단계 · facts (10분 졸음 횟수 · 감은 시간 · 운전 시간)</td></tr><tr><td>④</td><td>단계 · 기사 음성 · 요약 = 규칙 템플릿 (<code>template_summary</code> · <code>rule_response</code>)</td></tr><tr><td>⑤</td><td>확정 사진 <code>uploads/events/</code> · DB 1줄 (<code>guidance</code> = 기사가 실제로 들은 문장)</td></tr><tr><td>⑥</td><td>2단계 = 음성 퀴즈 1문제 (quiz_id ↔ event_id 연결) · 3단계 = [깨어 있어요] 버튼</td></tr><tr><td>⑦</td><td>2단계부터 <code>BackgroundTasks</code>로 AI 보고서 예약 ⇒ 응답</td></tr><tr><td>응답 뒤</td><td>LLM 요약 ⇒ RAG 규정 ⇒ Agent 보고서 ⇒ 같은 경고의 <code>summary</code> · <code>report</code> 채움 (약 3 ~ 6초 · 단계 · <code>guidance</code> 변경 X)</td></tr></tbody></table></div>
<ul>
<li>1단계 = AI 미호출 (첫 졸음 · 무료 한도 보호)</li>
<li><code>reason</code> 없음 = 사진 1장 테스트 ⇒ 서버 EAR만 판정 (사진 필수)</li>
<li>사진 없이 온 의심 (고개를 떨궈 얼굴을 놓침) ⇒ 앱 판단대로 확정 (<code>method = mlkit</code>)</li>
<li>휴식 중 ([정차했어요] ~ [운행 재개]) <code>/detect</code> 미기록 ⇒ 휴식 화면 아래 카메라로 단계가 오르던 문제 해결 (11/03)</li>
</ul>
<h2>서비스 (<code>services/</code>)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파일</th><th>담당</th><th>주요 함수</th><th>상세</th></tr></thead><tbody><tr><td><code>face_service.py</code></td><td>김세호</td><td><code>check_eyes</code> · <code>calibrate</code> · <code>calibrate_detail</code> · <code>check_half</code> · <code>cnn_status</code></td><td>눈 점 12개 (사진 왼쪽 33 · 160 · 158 · 133 · 153 · 144 / 오른쪽 362 · 385 · 387 · 263 · 373 · 380) ⇒ EAR · CNN · 판정 실패 = 얼굴 없음과 같이 앱 판단대로 · torch · 모델 없으면 EAR만</td></tr><tr><td><code>eye_preprocess.py</code></td><td>김세호 (<code>crop_eye</code>) · 장수연 (<code>prep_eye</code>)</td><td><code>crop_eye</code> · <code>prep_eye</code> · <code>vscale</code></td><td>학습 노트북 · 서버 공용 전처리 (<code>vscale</code>은 학습 실험 전용)</td></tr><tr><td><code>sleep_state.py</code></td><td>김세호</td><td><code>start_drive</code> · <code>add_sleep</code> · <code>set_stage</code> · <code>reset</code> · <code>facts</code> · <code>start_rest</code> · <code>add_half</code> · <code>set_open_ear</code></td><td>기사별 단계 · 10분 졸음 기록 · 개인 기준 · 휴식 시각 · 퀴즈 실패 · 반쯤 감은 눈 4번 중 3번 (서버 메모리)</td></tr><tr><td><code>drive_timer.py</code></td><td>박은비</td><td><code>start</code> · <code>ping</code> · <code>rest_done</code> · <code>drive_min</code> · <code>end</code> · <code>last_ping_age</code></td><td>연속 운전 = 운행 시작 뒤 ping이 이어진 시간 · ping 15분 끊김 = 앱 끄고 쉰 것으로 보고 0부터 · 2시간 알림 1번 · 15분 미휴식 <code>rest_overdue</code></td></tr><tr><td><code>llm_service.py</code></td><td>장수연</td><td><code>interpret_situation</code> · <code>template_summary</code></td><td>숫자만 입력 (사진 X · 11/26) · 1 ~ 2문장 · 요약 속 숫자가 입력과 다르면 템플릿 교체 · 주 모델 1회 + 대체 모델 1회</td></tr><tr><td><code>rag_service.py</code></td><td>장수연</td><td><code>search_regulations</code> · <code>search_by_text</code></td><td>처음 1번 색인 (호 단위 · gemini-embedding-2 · 3072차원) · 경고 = 제45조 고정 + 휴게 규정 2개 · 채팅 = 법령 / 일반 자료 구분 검색 · 실패 시 대표 규정 3개</td></tr><tr><td><code>agent_service.py</code></td><td>박은비</td><td><code>generate_response</code> · <code>rule_response</code> · <code>drive_report_template</code></td><td>운행 종료 리포트 문장 (숫자 검사 · 실패 시 템플릿) · 도구 2개 (최근 졸음 기록 · 규정 검색) · 관리자 보고서 5칸 · 단계 바닥 = 천장 = 규칙 단계 (<code>AGENT_MAX_STEP_UP = 0</code>)</td></tr><tr><td><code>chat_service.py</code></td><td>장수연</td><td><code>hello</code> · <code>answer</code></td><td>근거 안에서만 답변 · 자료 밖 질문 안내 + 근거 카드 숨김 · 짧은 후속 질문 = 직전 질문 결합 · 일상어 질문 법령 낱말 덧붙임 (<code>QUERY_WORDS</code>) · 법령 없으면 법령만 재검색 · 출처 번호 문장 끝만 · 20초 제한</td></tr><tr><td><code>voice_quiz_service.py</code></td><td>장수연</td><td><code>make_quiz</code> · <code>check_answer</code> · <code>get_quiz</code></td><td>따라 말하기 출제 (<code>repeat_sentences.txt</code> 100문장) · 공백 · 문장부호 제거 후 유사도 채점 · 채점 문제 삭제 · 덧셈 코드 보존 (미사용)</td></tr><tr><td><code>route_distance_service.py</code></td><td>장수연</td><td><code>road_distances</code> · <code>available</code></td><td>카카오모빌리티 자동차 길찾기 · 여러 쉼터 동시 요청 (스레드) · 전체 시간 제한 · 같은 출발점 (약 100m) 결과 캐시</td></tr><tr><td><code>mail_service.py</code></td><td>권덕윤</td><td><code>reserve</code> · <code>release</code> · <code>send_verification_code</code> · <code>send_mail</code></td><td>표준 <code>smtplib</code> · STARTTLS 필수 · 1분 간격 · 1시간 5번 · 하루 100통 · Railway 저가 요금제 SMTP 포트 차단 주의</td></tr><tr><td><code>employee_service.py</code></td><td>전지혜</td><td><code>ensure_schema</code> · <code>check_employee</code> · <code>send_code</code> · <code>verify_code</code> · <code>use_phone_token</code></td><td>사번 명단 · 시연용 사번 자동 입력 · 전화 · 이메일 인증번호 기억 · 인증 표 1회용</td></tr><tr><td><code>firebase_verify.py</code></td><td>권덕윤</td><td>id_token 검증</td><td>구글 공개 인증서 RS256 서명 · aud (프로젝트) · iss · 만료 · 이메일 / uid 일치 확인 · 추가 패키지 없음</td></tr><tr><td><code>photo_cleanup.py</code></td><td>권덕윤</td><td><code>cleanup_old_photos</code> · <code>daily_loop</code></td><td>30일 지난 경고 사진 삭제 · <code>photo_path</code> 비움 · 서버 시작 1번 + 24시간마다</td></tr></tbody></table></div>
<h2>인증 · DB · 모의 서버 · 메모리 상태</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파일</th><th>내용</th></tr></thead><tbody><tr><td><code>auth/jwt.py</code></td><td><code>create_access_token</code> · <code>decode_access_token</code> · <code>get_current_user</code> (토큰 없음 · 만료 401 · 지워진 사용자 404)</td></tr><tr><td><code>auth/password.py</code></td><td><code>hash_password</code> · <code>verify_password</code> (Argon2)</td></tr><tr><td><code>database/db_connection.py</code> · <code>orm.py</code></td><td>MySQL 연결 (<code>pool_pre_ping</code>) · <code>Base</code> · <code>get_db</code></td></tr><tr><td><code>models/models.py</code></td><td><code>User</code> · <code>SleepEvent</code> · <code>Employee</code> 테이블 정의</td></tr><tr><td><code>schema/request.py</code> · <code>response.py</code></td><td>Pydantic 요청 · 응답 형식 · 비밀번호 규칙</td></tr><tr><td><code>main.py</code></td><td>라우터 등록 · 눈 판정 모델 · RAG 미리 준비 · 사진 정리 작업 · <code>/admin.html</code> 캐시 끄기 · <code>/health</code></td></tr><tr><td><code>static/</code></td><td><code>admin.html</code> · <code>admin_login.html</code> · <code>admin_signup.html</code> · <code>js/api.js</code> (공통 요청 함수) · 로고 · 파비콘</td></tr></tbody></table></div>
<p><b>모의 서버 (</b><b><code>mock_server.py</code></b><b>)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>목적</td><td>DB · AI 없이 앱 화면 개발 (진짜 서버와 같은 주소 · JSON 칸 이름)</td></tr><tr><td>진짜처럼 동작</td><td>10분 졸음 횟수 ⇒ 규칙 단계 · 올리기만 · 1단계 자동 해제 · 휴식 뒤 재개 · 관리자 조치완료 · 퀴즈 출제 · 채점 · 2번 실패 단계 +1</td></tr><tr><td>가짜</td><td>눈 판정 · LLM · RAG · Agent (단계별 고정 문장) · JWT 미검사 · DB 대신 메모리</td></tr><tr><td>시간 단축</td><td>휴식 15분 ⇒ 10초 · 1단계 해제 10분 ⇒ 60초</td></tr><tr><td>개발용 API</td><td><code>POST /dev/scenario</code> (<code>auto</code> · <code>normal</code> · <code>stage1</code> ~ <code>stage3</code> · <code>rest_due</code>) · <code>GET /dev/state</code> · <code>POST /dev/reset</code></td></tr><tr><td>실행</td><td><code>python mock_server.py</code> ⇒ <code>http://127.0.0.1:8000/docs</code></td></tr></tbody></table></div>
<p><b>서버 메모리 상태 (재시작 시 초기화)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>상태</th><th>위치</th><th>재시작 시</th></tr></thead><tbody><tr><td>단계 · 10분 졸음 기록</td><td><code>sleep_state</code></td><td>DB 경고 기록으로 복원 (조치완료 · 휴식완료 이전 제외)</td></tr><tr><td>개인 기준 EAR · 평소 뜬 눈 EAR</td><td><code>sleep_state</code></td><td>다음 운행 눈 기준 측정으로 재설정</td></tr><tr><td>연속 운전 시간 · 휴식 시각</td><td><code>drive_timer</code> · <code>sleep_state</code></td><td>0부터</td></tr><tr><td>출제한 퀴즈</td><td><code>voice_quiz_service</code></td><td>삭제 ⇒ 앱 404 ⇒ 퀴즈만 종료</td></tr><tr><td>인증번호 · 메일 횟수</td><td><code>employee_service</code> · <code>mail_service</code></td><td>다시 인증</td></tr></tbody></table></div>
<hr/>
<h1>도구 · 배포 · 문제 해결</h1>
<h2>1️⃣ 도구 목록</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>도구</th><th>용도</th></tr></thead><tbody><tr><td><code>mock_server.py</code></td><td>DB · AI 없이 앱 화면 개발용 모의 서버 (진짜 서버와 같은 응답 모양)</td></tr><tr><td><code>tools/seed_demo.py</code></td><td>시연 데이터 입력</td></tr><tr><td><code>tools/send_test_mail.py</code></td><td>SMTP 메일 발송 시험</td></tr><tr><td><code>tools/kpi3_scenarios.py</code></td><td>KPI 3️⃣ 단계 전환 시나리오 자동 시험 (임시 SQLite · 가짜 AI)</td></tr><tr><td><code>tools/kpi4_rag.py</code></td><td>KPI 4️⃣ RAG 효과 비교 (질문 CSV는 드라이브)</td></tr><tr><td><code>tools/stt_score.py</code></td><td>KPI 5️⃣ STT 채점</td></tr><tr><td><code>tools/check_cnn.py</code> · <code>webcam_eye_cnn.py</code></td><td>CNN 모델 확인 · 웹캠 실시간 확인</td></tr><tr><td><code>tools/eye_replay.py</code> · <code>kpi_frames.py</code> · <code>phone_drive_wandb.py</code></td><td>영상 재생 · 프레임 정리 (앱 카메라 크기 640×480) · 시연 폰 운행 W&amp;B 기록</td></tr><tr><td><code>tools/requirements-cnn.txt</code></td><td>CNN 도구용 torch 설치 목록</td></tr><tr><td><code>services/photo_cleanup.py --days 7</code></td><td>사진 정리 기준 일수 바꿔 수동 실행 (시연 · 시험용)</td></tr></tbody></table></div>
<h2>2️⃣ 배포 (Railway)</h2>
<ul>
<li><code>Procfile</code>: <code>uvicorn main:app --host 0.0.0.0 --port $PORT</code></li>
<li><code>railpack.json</code>: OpenCV · MediaPipe 실행용 시스템 패키지 (libgl1 · libglib2.0-0 등)</li>
<li>눈 판정 모델 2개 저장소 포함 · torch CPU 버전으로 용량 절약</li>
<li>배포 환경에 <code>.env</code>와 같은 환경 변수 등록 · <code>TRUST_X_REAL_IP</code> 자동 (접속 주소 구분)</li>
</ul>
<h3>자주 나는 오류</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>오류</th><th>원인 · 해결</th></tr></thead><tbody><tr><td><code>HMAC key must not be empty</code></td><td><code>SECRET_KEY</code> 비어 있음 ⇒ 키 생성 후 입력</td></tr><tr><td><code>Unknown database 'sleep_detector'</code></td><td>DB 미생성 ⇒ <code>CREATE DATABASE</code></td></tr><tr><td><code>cryptography package is required</code></td><td>MySQL 8 로그인 방식 ⇒ <code>cryptography</code> 설치 확인</td></tr><tr><td><code>MySQL server has gone away</code></td><td>오래 쉰 연결 ⇒ <code>pool_pre_ping</code> 적용됨 · 서버 재시작</td></tr><tr><td><code>/health</code>의 <code>eye.loaded: false</code></td><td>모델 파일 없음 ⇒ <code>ml_models/README.md</code> 참고</td></tr><tr><td>인증 메일 안 감</td><td>앱 비밀번호 틀림 · 한도 초과 ⇒ 서버 로그의 원인 안내 확인 · <code>send_test_mail.py</code></td></tr><tr><td>졸음쉼터 거리가 직선 거리</td><td>카카오 '자동차 길찾기' 권한 없음</td></tr></tbody></table></div>
<h3>개발 중 해결한 문제</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>문제</th><th>해결</th></tr></thead><tbody><tr><td>LLM · RAG · Agent를 모두 거친 뒤 경고 ⇒ 경고 지연</td><td>단계는 규칙으로 즉시 결정 · AI는 응답 뒤 백그라운드</td></tr><tr><td>7초 제한으로 보고서 끊김</td><td>Agent 30초 · 템플릿 보고서 먼저 저장</td></tr><tr><td>감은 눈에서만 CNN 미작동</td><td>눈 높이 기준 크롭 ⇒ 눈 폭 기준으로 변경</td></tr><tr><td>서버가 반쯤 감은 눈을 취소</td><td>CNN · EAR 둘 다 [뜸]일 때만 취소 (48.6 ⇒ 22.9%)</td></tr><tr><td>시드에 따라 모델 결과 흔들림</td><td>합격선 먼저 정함 · 두 시드 모두 검증</td></tr><tr><td>일상어 질문 법령 검색 실패</td><td>검색어에 법령 낱말 추가 (96.7%)</td></tr><tr><td>퀴즈에서 틀린 문장도 통과</td><td>9,900짝 전수 검사 · 22문장 재작성 (36 ⇒ 0짝)</td></tr><tr><td>서버 재시작 시 3단계 초기화</td><td>DB 경고 기록으로 단계 복원 · 토큰 갱신</td></tr><tr><td>배포 환경에서 감지 기능 누락</td><td>필수 시스템 라이브러리 추가 (<code>railpack.json</code>)</td></tr><tr><td>실제 메일 연동에서만 오류</td><td>인증 방식 고정 · 로그 폭주 방지</td></tr><tr><td>사진 주소만 알면 누구나 열람</td><td>로그인 필수 · 본인 / 관리자만 · 나머지 404</td></tr></tbody></table></div>
<hr/>
<h1>폴더 구조</h1>
<pre><code>sleep_detector_api/
├── main.py              서버 시작점 (라우터 등록 · 관리자 웹 · /health)
├── config.py            기준값 · 스위치
├── auth/                JWT · 비밀번호 해시
├── database/            MySQL 연결 · ORM
├── models/              테이블 정의
├── schema/              요청 · 응답 형식 (Pydantic)
├── routers/             API (user · detect · quiz · event · chat · rest_area · admin)
├── services/            판정 · 단계 · 타이머 · AI · 퀴즈 · 메일 · 인증
├── knowledge/           RAG 규정 문서 11개 · 퀴즈 문장 100개 · README.md (문서 목록 · 형식 규칙)
├── ml_models/           eye_cnn_548.pt · face_landmarker.task · README.md (모델 목록)
├── static/              관리자 웹 (admin · 로그인 · 가입 · api.js)
├── uploads/             경고 · 프로필 사진 (GitHub 미포함)
├── tools/               KPI · 시연 스크립트
├── Procfile · railpack.json   Railway 배포
└── mock_server.py       앱 개발용 모의 서버</code></pre>
