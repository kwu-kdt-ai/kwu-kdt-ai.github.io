---
id: 43c8f1a411a4810fbfc3f8fbb50cd523
제목: 01 README 전체
아이콘: 🖤
상위_페이지_id: 6758f1a411a4824eb11b01d3ed8aeff8
순서: 1250
형식: html
---

<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/banner.jpg"/><figcaption class="n-cap">졸음 가드 배너</figcaption></figure>
<blockquote class="n-quote"><p><b>스마트폰 카메라 1차 분석 + 서버 AI 2차 판정으로 운전자의 졸음을 감지하고, 단계별 경고 · 음성 퀴즈 · 휴게 안내 · 관리자 긴급 대응으로 졸음운전 사고를 예방하는 서비스</b></p></blockquote>
<ul>
<li><b>배포 주소</b>: <a href="https://sleepdetector-production-aecd7971.up.railway.app/">https://sleepdetector-production-aecd7971.up.railway.app</a></li>
<li><b>API 문서(Swagger)</b>: <a href="https://sleepdetector-production-aecd7971.up.railway.app/docs">https://sleepdetector-production-aecd7971.up.railway.app/docs</a></li>
<li><b>개발 기간</b>: 2026.10.12 ~ 2026.11.26 (6주)</li>
<li><b>상세 문서</b>: <a href="02_README_%EC%84%9C%EB%B2%84.md">서버 README</a> · <a href="03_README_%EC%95%B1.md">앱 README</a> · <a href="04_README_%EB%85%B8%ED%8A%B8%EB%B6%81.md">노트북 README</a></li>
</ul>
<hr/>
<h1>프로젝트 개요</h1>
<h2>1️⃣ 기획 배경</h2>
<h3>주제 선정 배경</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>문제</th><th>근거</th></tr></thead><tbody><tr><td>졸음운전은 가장 치명적인 사고 원인</td><td>사고 100건당 사망자 13.4명 ⇒ 과속의 <b>1.9배</b></td></tr><tr><td>사업용 화물차의 높은 위험</td><td>1만 대당 사망자 3.64명 ⇒ 자가용의 <b>2.8배</b></td></tr><tr><td>휴게 규정 확인 수단 부재</td><td>2시간 운전 후 15분 휴식 규정 존재 · 15분 미만 휴게 응답 <b>52.3%</b> · DTG 제출률 50% 미만</td></tr></tbody></table></div>
<p>⇒ 졸음을 <b>감지하는 데서 끝나지 않고</b> 경고 · 각성 확인 · 휴게 안내 · 관리자 대응까지 이어지는 서비스 필요</p>
<h3>화물차 사고 치사율 및 DTG 제출률 추이</h3>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#5b76b8, #d5def2', 'width': 420 }
  }
}}%%
xychart-beta horizontal
    title "사고 100건당 사망자 (명)"
    x-axis ["졸음운전", "주시태만", "과속", "안전거리"]
    y-axis "명" 0 --&gt; 15
    bar [13.4, 0, 0, 0]
    bar [0, 11.4, 7.1, 6.3]</pre>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 330 }
  }
}}%%
xychart-beta
    title "화물차 1만 대당 사망자 (명)"
    x-axis ["자가용", "사업용"]
    y-axis "명" 0 --&gt; 4
    bar [1.3, 0]
    bar [0, 3.64]</pre>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#5b76b8', 'width': 330 }
  }
}}%%
xychart-beta
    title "화물차 DTG 제출률 (%)"
    x-axis ["2023", "2024", "2025", "2026.8"]
    y-axis "%" 0 --&gt; 60
    bar [43.1, 46.8, 49.1, 47.9]</pre>
<h3>기존 서비스와의 차이</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>졸음 발생 전</th><th>졸음 발생 시</th><th>졸음 발생 후</th></tr></thead><tbody><tr><td>현재 국내 화물차</td><td>운행기록장치 (DTG)</td><td>차로이탈 경고</td><td>대응 없음</td></tr><tr><td><b>졸음 가드</b></td><td>개인 눈 기준 측정 · 2시간 휴게 알림 · 휴게 현황 관리자 공유</td><td>폰 ML Kit 1차 · 서버 CNN + EAR 2차 · 규칙 단계 즉시 경고</td><td>음성 퀴즈 · 졸음쉼터 안내 · 15분 휴식 · Agent 보고서 · 관리자 조치완료</td></tr></tbody></table></div>
<h2>2️⃣ 주요 기능</h2>
<p>폰 ML Kit가 1차로 졸음을 감지하고 서버 EAR + CNN이 2차로 확인한 뒤, 규칙으로 경고 단계를 즉시 결정. 이를 기반으로 <b>기사 앱, 서버, 관리자 웹</b> 세 부분의 기능 제공</p>
<h3>🚚 기사 앱</h3>
<blockquote class="n-quote"><p><b>1차 졸음 감지</b></p></blockquote>
<ul>
<li>폰 ML Kit 실시간 눈 감김 · 고개 숙임 판정</li>
<li>의심 순간만 사진 1장 전송</li>
</ul>
<blockquote class="n-quote"><p><b>단계별 경고</b></p></blockquote>
<ul>
<li>10분 안 졸음 횟수 ⇒ 1 ~ 3단계 화면 · 경고음 · 음성 안내</li>
</ul>
<blockquote class="n-quote"><p><b>음성 퀴즈</b></p></blockquote>
<ul>
<li>2단계 진입 시 따라 말하기로 각성 확인</li>
<li>2번 실패 시 단계 상승</li>
</ul>
<blockquote class="n-quote"><p><b>휴게 관리</b></p></blockquote>
<ul>
<li>2시간 연속 운전 휴게 알림</li>
<li>졸음쉼터 지도</li>
<li>15분 휴식 타이머</li>
</ul>
<blockquote class="n-quote"><p><b>기록 · 도우미</b></p></blockquote>
<ul>
<li>운행 리포트</li>
<li>운행 기록 달력</li>
<li>RAG 규정 도우미 챗봇</li>
</ul>
<h3>🖥️ 서버</h3>
<blockquote class="n-quote"><p><b>2차 판정</b></p></blockquote>
<ul>
<li>MediaPipe EAR + CNN 재확인</li>
<li>확실히 뜬 눈만 경고 취소</li>
</ul>
<blockquote class="n-quote"><p><b>AI 보고서</b></p></blockquote>
<ul>
<li>LLM 상황 요약</li>
<li>RAG 근거 규정</li>
<li>Agent 관리자 보고서</li>
</ul>
<h3>🧑‍💻 관리자 웹</h3>
<blockquote class="n-quote"><p><b>긴급 관제</b></p></blockquote>
<ul>
<li>3단계 알림 띠 · 알림음</li>
<li>경고 상세</li>
<li>[조치완료]로 앱 단계 해제</li>
</ul>
<blockquote class="n-quote"><p><b>기사 관리 · 통계</b></p></blockquote>
<ul>
<li>운행 중 기사</li>
<li>누적 경고</li>
<li>시간대별 · 주간 추이</li>
</ul>
<h2>3️⃣ 팀원 및 역할</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>이름</th><th>역할</th><th>브랜치</th><th>담당 업무</th></tr></thead><tbody><tr><td><a href="https://github.com/eunbipark0223-max"><b>박은비</b></a></td><td>팀장</td><td><code>main</code></td><td>  • 서버 전체 흐름 (/detect ⇒ AI ⇒ Agent)<br/>  • 운행 · 퀴즈 API<br/>  • TTS · STT<br/>  • 배포 · 병합</td></tr><tr><td><a href="https://github.com/ccanna95168-hash"><b>김세호</b></a></td><td>팀원</td><td><code>a-face</code></td><td>  • 앱 ML Kit 판정<br/>  • 서버 EAR · CNN 확인 및 정확도 측정<br/>  • 졸음 단계 규칙</td></tr><tr><td><a href="https://github.com/syeonris72"><b>장수연</b></a></td><td>팀원</td><td><code>b-llm</code></td><td>  • EDA<br/>  • CNN 학습 및 실험<br/>  • LLM · RAG<br/>  • 규정 안내 챗봇<br/>  • 음성 퀴즈 출제 및 채점<br/>  • 졸음쉼터 지도</td></tr><tr><td><a href="https://github.com/jihye-jeon2"><b>전지혜</b></a></td><td>팀원</td><td><code>c-app</code></td><td>  • 앱 UI/UX · 디자인 시스템<br/>  • 운행 · 경고 · 로그인 화면<br/>  • 서버 통신</td></tr><tr><td><a href="https://github.com/dukyoon13"><b>권덕윤</b></a></td><td>팀원</td><td><code>d-admin</code></td><td>  • DB API<br/>  • 관리자 웹<br/>  • 메일 인증 · 개인정보 보호<br/>  • 앱 개발용 모의 서버</td></tr></tbody></table></div>
<h2>4️⃣ 기술 스택</h2>
<h3><b>기사 앱(Mobile)</b></h3>
<ul>
<li><code>Flutter</code> <code>Dart</code> — 운전자 앱</li>
<li><code>ML Kit</code> — 1차 졸음 판정 (눈 감김 · 고개 숙임)</li>
<li><code>flutter_tts</code> <code>speech_to_text</code> — 음성 안내 · 음성 퀴즈</li>
<li><code>Kakao Map</code> — 졸음쉼터 지도</li>
</ul>
<h3><b>API 서버(Backend)</b></h3>
<ul>
<li><code>Python</code> <code>FastAPI</code> — REST API 서버</li>
<li><code>OpenCV</code> <code>MediaPipe</code> — 서버 2차 판정 (EAR · 눈 자르기)</li>
<li><code>JWT</code> — 인증 토큰</li>
</ul>
<h3><b>인증</b></h3>
<ul>
<li><code>Firebase</code> <code>Google</code> — 구글 로그인 · id_token 검증</li>
<li><code>Argon2</code> — 비밀번호 해시</li>
<li><code>Gmail SMTP</code> — 메일 인증</li>
</ul>
<h3><b>데이터베이스</b></h3>
<ul>
<li><code>MySQL</code> — 계정 · 졸음 경고 · 인증 사번</li>
<li><code>ChromaDB</code> — RAG 규정 벡터 DB</li>
</ul>
<h3><b>AI 모델</b></h3>
<ul>
<li><code>PyTorch</code> <code>Colab</code> — 눈 판정 CNN 학습</li>
<li><code>Gemini</code> <code>Gemini 3.5 flash-lite</code> — LLM 상황 요약 · RAG 답변 · Agent 보고서</li>
<li><code>gemini-embedding-2</code> — RAG 임베딩</li>
</ul>
<h3><b>관리자 웹(Frontend)</b></h3>
<ul>
<li><code>HTML5</code> <code>JavaScript</code> — 관리자 웹 (<code>admin.html</code> · <code>api.js</code>)</li>
</ul>
<h3><b>외부 API 및 데이터</b></h3>
<ul>
<li><code>Kakao Mobility</code> — 졸음쉼터까지 도로 거리 · 시간</li>
<li><code>공공데이터포털</code> — 졸음쉼터 위치</li>
<li><code>AI-Hub</code> <code>MRL</code> — 눈 판정 학습 데이터</li>
<li><code>국가법령정보센터</code> — RAG 규정 문서</li>
</ul>
<h3><b>협업 및 배포</b></h3>
<ul>
<li><code>GitHub</code> — 브랜치별 개발 · 병합</li>
<li><code>Railway</code> — 자동 빌드 · 배포</li>
<li><code>Weights &amp; Biases</code> — 실험 숫자 기록</li>
<li><code>Notion</code> — 일정 · 회의 · 결정 기록</li>
<li><code>Slack</code> — 소통</li>
</ul>
<hr/>
<h1>API 설계 및 데이터베이스</h1>
<h2>1️⃣ 시스템 아키텍처</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff',
    'clusterBkg': '#f8fafc',
    'clusterBorder': '#cbd5e1'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    subgraph APP["운전자 앱 (Flutter)"]
        A1["&lt;b&gt;① 졸음 감지&lt;/b&gt;&lt;br/&gt;&lt;small&gt;카메라 · ML Kit 1차 판정 · 개인 기준&lt;/small&gt;"]
        A2["&lt;b&gt;② 운행 관리&lt;/b&gt;&lt;br/&gt;&lt;small&gt;운행 시작 · 종료 · 연속 운전 시간&lt;/small&gt;"]
        A3["&lt;b&gt;③ 음성 응답&lt;/b&gt;&lt;br/&gt;&lt;small&gt;STT 퀴즈 정답 · 기사 음성 보고&lt;/small&gt;"]
        A4["&lt;b&gt;④ 단계별 경고&lt;/b&gt;&lt;br/&gt;&lt;small&gt;경고 단계별 화면 · TTS 안내&lt;/small&gt;"]
        A5["&lt;b&gt;⑤ 부가 기능&lt;/b&gt;&lt;br/&gt;&lt;small&gt;졸음쉼터 지도 · 규정 도우미 채팅&lt;/small&gt;"]
    end
    subgraph API["API 서버 (FastAPI · Railway)"]
        R["&lt;b&gt;라우터&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/detect · /drive · /quiz · /chat · /admin&lt;br/&gt;/events · /users · /rest-areas&lt;/small&gt;"]
        S1["&lt;b&gt;① 판정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;face_service&lt;br/&gt;EAR + CNN · 눈 자르기&lt;/small&gt;"]
        S2["&lt;b&gt;② 단계 관리&lt;/b&gt;&lt;br/&gt;&lt;small&gt;sleep_state&lt;br/&gt;단계 · 운전 시간&lt;/small&gt;"]
        S3["&lt;b&gt;③ AI 판단&lt;/b&gt;&lt;br/&gt;&lt;small&gt;llm · rag · agent&lt;br/&gt;요약 · 규정 · 결정&lt;/small&gt;"]
        S4["&lt;b&gt;④ 부가 기능&lt;/b&gt;&lt;br/&gt;&lt;small&gt;voice_quiz · chat&lt;br/&gt;퀴즈 채점 · 규정 안내&lt;/small&gt;"]
        R --&gt; S1 &amp; S2 &amp; S3 &amp; S4
    end
    A1 --&gt;|의심 사진| R
    A2 --&gt;|30초 ping| R
    A3 --&gt;|퀴즈 답| R
    R --&gt;|경고 · 퀴즈| A4
    A5 --&gt;|규정 질문| R
    S3 --&gt;|요약 · 검색| GM["&lt;b&gt;Gemini&lt;/b&gt;&lt;br/&gt;&lt;small&gt;LLM · 임베딩&lt;/small&gt;"]
    S4 --&gt;|쉼터 순위| KK["&lt;b&gt;카카오모빌리티&lt;/b&gt;&lt;br/&gt;&lt;small&gt;도로 거리 · 시간&lt;/small&gt;"]
    R --&gt;|저장 · 복원| DB[("&lt;b&gt;MySQL&lt;/b&gt;&lt;br/&gt;&lt;small&gt;계정 · 졸음 경고 · 인증 사번&lt;/small&gt;")]
    DB --&gt;|조회 · 조치| ADM["&lt;b&gt;관리자 웹&lt;/b&gt;&lt;br/&gt;&lt;small&gt;admin.html&lt;/small&gt;"]
    FB["&lt;b&gt;Firebase&lt;/b&gt;&lt;br/&gt;&lt;small&gt;Authentication · 구글 로그인&lt;/small&gt;"]
    APP --&gt;|구글 로그인| FB
    ADM --&gt;|구글 로그인| FB
    R --&gt;|id_token 검증| FB
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    classDef yellow fill:#faf3dc,stroke:#d9b85c,stroke-width:1.5px,color:#1e293b
    class A1,A2,A3,A4,A5,GM,KK,DB,FB gray
    class R,S1,S2,S3,S4 blue
    class ADM yellow</pre>
<h3><b>시스템 전체 흐름</b></h3>
<blockquote class="n-quote"><p><b>앱 1차 판정 → 서버 2차 판정 → 규칙 단계 결정 → 앱 경고 → AI 보고서 → 관리자 웹</b></p></blockquote>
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
    A["&lt;b&gt;① 앱 1차 판정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;ML Kit 실시간&lt;br/&gt;감김 1.5초 · PERCLOS 15% · 숙임 3초&lt;/small&gt;"]
    B["&lt;b&gt;② 서버 2차 판정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;EAR + CNN&lt;br/&gt;둘 다 확실히 뜸 ⇒ 취소&lt;/small&gt;"]
    C["&lt;b&gt;③ 규칙 단계 결정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;10분 안 졸음 횟수&lt;br/&gt;⇒ 1 ~ 3단계 (0.1초 미만 응답)&lt;/small&gt;"]
    D["&lt;b&gt;④ 앱 경고&lt;/b&gt;&lt;br/&gt;&lt;small&gt;화면 · 음성&lt;br/&gt;2단계 퀴즈 · 3단계 잠금&lt;/small&gt;"]
    E["&lt;b&gt;⑤ AI 보고서&lt;/b&gt;&lt;br/&gt;&lt;small&gt;2단계부터 백그라운드&lt;br/&gt;LLM · RAG · Agent&lt;/small&gt;"]
    F["&lt;b&gt;⑥ 관리자 웹&lt;/b&gt;&lt;br/&gt;&lt;small&gt;긴급 알림 · 보고서&lt;br/&gt;[조치완료] ⇒ 0단계&lt;/small&gt;"]
    A --&gt;|의심 사진 1장| B --&gt;|졸음 확정| C --&gt; D
    C --&gt; E --&gt; F
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class A,D,F gray
    class B,C,E blue</pre>
<ol>
<li><b>앱 1차 판정</b>: ML Kit 실시간 판정 (감김 1.5초 · PERCLOS 15% · 숙임 3초) ⇒ 의심 사진 1장 전송</li>
<li><b>서버 2차 판정</b>: EAR + CNN ⇒ 둘 다 확실히 뜸이면 취소 · 아니면 졸음 확정</li>
<li><b>규칙 단계 결정</b>: 10분 안 졸음 횟수 ⇒ 1 ~ 3단계 (0.1초 미만 응답)</li>
<li><b>앱 경고</b>: 화면 · 음성 · 2단계 퀴즈 · 3단계 잠금</li>
<li><b>AI 보고서</b>: 2단계부터 백그라운드에서 LLM · RAG · Agent</li>
<li><b>관리자 웹</b>: 긴급 알림 · 보고서 · [조치완료] ⇒ 0단계</li>
</ol>
<blockquote class="n-quote"><p>경고 단계는 AI가 아닌 <b>규칙</b>으로 즉시 결정 · AI는 응답 뒤 보고서만 작성 ⇒ 경고 지연 방지</p></blockquote>
<h3><b>경고 단계</b></h3>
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
    S0["&lt;b&gt;0단계&lt;/b&gt;&lt;br/&gt;&lt;small&gt;정상&lt;/small&gt;"]
    S1["&lt;b&gt;1단계 주의&lt;/b&gt;&lt;br/&gt;&lt;small&gt;알림 + 음성&lt;/small&gt;"]
    S2["&lt;b&gt;2단계 휴식 권고&lt;/b&gt;&lt;br/&gt;&lt;small&gt;음성 퀴즈 · 쉼터 안내&lt;/small&gt;"]
    S3["&lt;b&gt;3단계 긴급&lt;/b&gt;&lt;br/&gt;&lt;small&gt;잠금 경고 화면 · 관리자 알림&lt;/small&gt;"]
    S0 --&gt;|10분 내 1회| S1 --&gt;|10분 내 2회| S2 --&gt;|3회 · 퀴즈 2번 실패| S3
    S1 -.-&gt;|10분 졸음 없음| S0
    S2 -.-&gt;|휴식 15분| S1
    S3 -.-&gt;|관리자 조치완료| S0
    classDef green fill:#e7f4ec,stroke:#529e6c,stroke-width:1.5px,color:#1e293b
    classDef yellow fill:#faf3dc,stroke:#d9b85c,stroke-width:1.5px,color:#1e293b
    classDef orange fill:#faece0,stroke:#d98a4e,stroke-width:1.5px,color:#1e293b
    classDef red fill:#f9e6e6,stroke:#c95b5b,stroke-width:1.5px,color:#1e293b
    class S0 green
    class S1 yellow
    class S2 orange
    class S3 red</pre>
<h2>2️⃣ ERD(Entity-Relationship Diagram)</h2>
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
<h3><b>주요 핵심 테이블</b></h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>테이블</th><th>설명</th><th>주요 컬럼</th></tr></thead><tbody><tr><td><code>users</code></td><td>기사 · 관리자 계정</td><td><code>id</code>, <code>email</code>, <code>role</code>(user / admin), <code>provider</code>(email / google), <code>phone</code>, <code>vehicle_no</code>, <code>emp_no</code></td></tr><tr><td><code>sleep_events</code></td><td>졸음 경고 기록</td><td><code>id</code>, <code>user_id</code>(FK), <code>stage</code>(1 ~ 3), <code>method</code>(ear / cnn / mlkit), <code>reason</code>, <code>summary</code>, <code>report</code>, <code>status</code></td></tr><tr><td><code>employees</code></td><td>가입 가능한 사번 목록</td><td><code>emp_no</code>(PK), <code>name</code></td></tr></tbody></table></div>
<h3><b>주요 테이블 관계</b></h3>
<ul>
<li><code>users</code> <b>1 : N</b> <code>sleep_events</code> (한 기사에게 여러 졸음 경고 기록)</li>
<li><code>employees</code> <b>1 : 0..1</b> <code>users</code> (사번 확인 후 가입)</li>
<li>운행 중 상태 (단계 · 10분 졸음 기록 · 개인 기준 EAR · 휴식 시각 · 퀴즈 실패 횟수) = 서버 메모리 · 서버 재시작 시 DB 경고 기록으로 복원</li>
</ul>
<h2>3️⃣ API 문서</h2>
<p><b><code>/docs</code></b> 에서 전체 확인 가능 · 🔒 = JWT 토큰 필요 · 응답 형식 · 오류 코드는 <a href="02_README_%EC%84%9C%EB%B2%84.md">서버 README</a></p>
<h3>주요 엔드포인트</h3>
<blockquote class="n-quote"><p><b>🔓 기본 · 회원 가입 · 로그인 (</b><b><code>routers/user.py</code></b><b>)</b></p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET</td><td><code>/</code></td><td>서버 안내</td></tr><tr><td>GET</td><td><code>/health</code></td><td>서버 · 눈 판정 모델 · <code>firebase_verify</code> 상태</td></tr><tr><td>GET</td><td><code>/admin</code></td><td>관리자 웹 페이지</td></tr><tr><td>POST</td><td><code>/users/employee/check</code></td><td>가입 1단계: 사번이 명단에 있고 아직 가입 안 했는지</td></tr><tr><td>POST</td><td><code>/users/phone/send</code> · <code>/users/phone/verify</code></td><td>전화번호 인증 (시연용 · 문자 대신 응답에 번호) ⇒ <code>phone_token</code> (30분)</td></tr><tr><td>POST</td><td><code>/users/email/send</code> · <code>/users/email/verify</code></td><td>이메일 인증번호 (5분) ⇒ <code>email_token</code> (30분)</td></tr><tr><td>POST</td><td><code>/users/signup</code></td><td>회원가입 (개인정보 동의 포함)</td></tr><tr><td>POST</td><td><code>/users/login</code></td><td>이메일 로그인 ⇒ JWT</td></tr><tr><td>POST</td><td><code>/users/google</code></td><td>구글 로그인 (관리자는 id_token 검증 필수 · 사번으로 가입한 관리자만 · 이메일로 가입한 Gmail 기사는 그 계정에 연결)</td></tr><tr><td>GET</td><td><code>/users/google/config</code></td><td>관리자 웹용 Firebase 공개 설정</td></tr><tr><td>POST</td><td><code>/users/find-email</code></td><td>이메일 찾기 (전화 인증 뒤 가린 이메일)</td></tr><tr><td>POST</td><td><code>/users/password/reset</code></td><td>비밀번호 찾기 (이메일 인증 뒤 새 비밀번호 · 구글 계정 거절)</td></tr></tbody></table></div>
<blockquote class="n-quote"><p><b>🔒 내 정보</b></p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>GET · PATCH</td><td><code>/users/me</code></td><td>내 정보 조회 · 이름 · 전화번호 · 차량번호 수정</td></tr><tr><td>PUT</td><td><code>/users/me/password</code></td><td>비밀번호 변경 (지금 비밀번호 확인)</td></tr><tr><td>POST</td><td><code>/users/me/email/request</code> · <code>/users/me/email/confirm</code></td><td>이메일 변경 (비밀번호 확인 ⇒ 새 이메일 인증)</td></tr><tr><td>POST · GET · DELETE</td><td><code>/users/me/photo</code></td><td>프로필 사진</td></tr></tbody></table></div>
<blockquote class="n-quote"><p><b>🔒 운행 · 감지 (</b><b><code>routers/detect.py</code></b><b>)</b></p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/drive/start</code></td><td>운행 시작 (0 · 1단계만 초기화 · 2 · 3단계 유지 · 정차 뒤 15분 지났으면 휴식 먼저 인정 ⇒ 0단계 새 운행)</td></tr><tr><td>POST</td><td><code>/drive/calibrate</code></td><td>눈 기준 측정 사진 1장씩 (5장 중 얼굴 3장 이상 ⇒ 개인 기준 EAR · 계산은 별도 스레드라 다른 요청 안 막음)</td></tr><tr><td>POST</td><td><code>/drive/ping</code></td><td>30초마다 ⇒ stage · drive_min · rest_due · rest_message · (필요 시) 새 토큰</td></tr><tr><td>GET</td><td><code>/drive/state</code></td><td>앱을 다시 켰을 때 진행 중인 운행 · 단계 · 휴식 남은 시간</td></tr><tr><td>POST</td><td><code>/detect</code></td><td>졸음 의심 사진 확인 ⇒ 경고 단계 결정</td></tr><tr><td>POST</td><td><code>/drive/wake</code></td><td>3단계 [깨어 있어요] 응답 (10초 안 눌렀는지) 기록</td></tr><tr><td>POST</td><td><code>/drive/rest</code></td><td>[정차했어요] ⇒ 휴식 시작 (서버 시각) · 이미 쉬는 중이면 남은 시간</td></tr><tr><td>POST</td><td><code>/drive/resume</code></td><td>[운행 재개] ⇒ 15분 검사 ⇒ 2단계면 1단계 · 경고 '휴식완료'</td></tr><tr><td>POST</td><td><code>/drive/end</code></td><td>[운행 종료] ⇒ 운행만 종료 (2 · 3단계 유지) · AI 운행 리포트 (백그라운드)</td></tr><tr><td>GET</td><td><code>/drive/report/{report_id}</code></td><td>운행 리포트 AI 문장 (준비 전이면 <code>done=false</code>)</td></tr></tbody></table></div>
<blockquote class="n-quote"><p><b>🔒 음성 퀴즈 · 경고 기록 · 규정 도우미 · 졸음쉼터</b></p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/quiz/answer</code></td><td>운전 중 음성 퀴즈 답 채점</td></tr><tr><td>POST</td><td><code>/quiz/no-response-photo</code></td><td>2번째 퀴즈가 끝난 순간 사진 ⇒ '퀴즈 응답 없음' 경고 사진으로 교체 (경고마다 1번)</td></tr><tr><td>GET</td><td><code>/events/my</code></td><td>내 경고 목록 (최신순)</td></tr><tr><td>GET</td><td><code>/events/{event_id}/photo</code></td><td>경고 사진 (본인 · 관리자만 · 아니면 404)</td></tr><tr><td>PATCH</td><td><code>/events/{event_id}/status</code></td><td>처리 상태 변경 (조치완료 ⇒ 그 기사 3단계 해제 · 미처리 경고 일괄 조치완료)</td></tr><tr><td>GET</td><td><code>/chat/hello</code></td><td>규정 도우미 첫 인사말</td></tr><tr><td>POST</td><td><code>/chat</code></td><td>규정 도우미 (질문 ⇒ RAG ⇒ 근거 안에서만 답변 · AI 실패 시 규정 원문)</td></tr><tr><td>POST</td><td><code>/rest-areas/road-distance</code></td><td>졸음쉼터까지 자동차 도로 거리 · 시간 (실패 시 빈 결과 ⇒ 앱은 직선 거리)</td></tr></tbody></table></div>
<blockquote class="n-quote"><p><b>🔒 관리자 (</b><b><code>routers/admin.py</code></b><b>)</b></p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>메서드</th><th>경로</th><th>설명</th></tr></thead><tbody><tr><td>POST</td><td><code>/admin/signup/check</code></td><td>관리자 가입 1단계: 등록 사번 (<code>ADMIN_EMPLOYEE_NOS</code>) · 미가입 확인</td></tr><tr><td>POST</td><td><code>/admin/signup</code></td><td>관리자 가입 2단계: <code>role=admin</code> 계정 생성 (같은 접속 주소 5번 틀리면 10분 잠금)</td></tr><tr><td>GET</td><td><code>/admin/events</code></td><td>전체 경고 목록</td></tr><tr><td>GET</td><td><code>/admin/users</code></td><td>기사 목록</td></tr><tr><td>GET</td><td><code>/admin/stats/stage</code></td><td>단계별 통계</td></tr><tr><td>GET</td><td><code>/admin/stats/hourly</code></td><td>시간대별 통계</td></tr></tbody></table></div>
<hr/>
<h1>AI 모델 및 성능 평가</h1>
<h2>1️⃣ 성능 평가 (KPI)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>KPI</th><th>목표</th><th>결과</th><th>판정</th></tr></thead><tbody><tr><td>1️⃣ 눈 판정 정확도</td><td>판정 방식 비교 후 채택 · 진짜 졸음 오취소 0건</td><td>CNN (AI-Hub 안구 움직임 영상 데이터) 반쯤 감은 눈 포함 <b>94.2%</b> · 오취소 0/159</td><td>✅ 달성</td></tr><tr><td>2️⃣ 경고 지연 시간</td><td>졸음 의심 ⇒ 경고 0.5초 이내</td><td>평균 <b>0.21초</b> · 최대 0.26초 (20/20)</td><td>✅ 달성</td></tr><tr><td>3️⃣ 단계 전환 정확도</td><td>필수 시나리오 12개 전부 통과</td><td><b>12/12</b> (+ 추가 16개 통과)</td><td>✅ 달성</td></tr><tr><td>4️⃣ RAG 도입 효과</td><td>지어낸 조문 0건 · 정답률 향상</td><td>정답률 16% ⇒ <b>94%</b> · 지어낸 조항 26 ⇒ <b>0</b></td><td>✅ 달성</td></tr><tr><td>5️⃣ 음성 인식</td><td>주행 소음 속 90% 이상</td><td>조용한 곳 <b>95%</b> · 주행 소음 <b>67%</b></td><td>⚠️ 일부 미달</td></tr><tr><td>6️⃣ 서버 전송량</td><td>1초마다 전송 대비 90% 감소</td><td>1,800장 ⇒ 180장 · 81.4MB ⇒ 8.1MB (<b>90% ↓</b>)</td><td>✅ 달성</td></tr></tbody></table></div>
<h2>2️⃣ 눈 판정 정확도</h2>
<h3>판정 방식 비교</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>판정 방식</th><th>완전히 감음</th><th>반쯤 감은 눈 포함</th></tr></thead><tbody><tr><td>앱 EAR (0.2 미만)</td><td>71.1%</td><td>64.9%</td></tr><tr><td>앱 ML Kit (0.4 미만)</td><td>100%</td><td>88.8%</td></tr><tr><td>서버 EAR (0.23 미만)</td><td>100%</td><td>89.6%</td></tr><tr><td>CNN (MRL Eye Dataset)</td><td>100%</td><td>90.1%</td></tr><tr><td><b>CNN (AI-Hub 안구 움직임 영상 데이터) · 채택</b></td><td><b>100%</b></td><td><b>94.2%</b></td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 420 }
  }
}}%%
xychart-beta horizontal
    title "졸음 놓친 비율 (%)"
    x-axis ["앱 EAR", "앱 ML Kit", "CNN(미세조정)", "서버 EAR", "CNN(MRL Eye)", "CNN(AI-Hub 안구 움직임)"]
    y-axis "%" 0 --&gt; 80
    bar [70.1, 22.4, 22, 20.9, 19.8, 0]
    bar [0, 0, 0, 0, 0, 11.6]</pre>
<ul>
<li>측정 데이터: 팀 사진 · 영상 428장 (학습 미사용)</li>
<li>지표: 균형 정확도 = (감음 재현율 + 뜸 재현율) ÷ 2</li>
<li>결과 반영: 앱 = ML Kit 확률 · 서버 = EAR + CNN (AI-Hub 안구 움직임 영상 데이터) 이중 확인</li>
<li>서버 취소 규칙 안정성: 감은 눈 잘못 취소 <b>0/159</b> · AI-Hub 안구 움직임 영상 데이터 감은 눈 잘못 취소 0/900</li>
</ul>
<h3>조건별 결과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>조건</th><th>결과</th><th>대응</th></tr></thead><tbody><tr><td>고개 숙임</td><td>뜬 눈 10장 감음 오판</td><td>앱 고개 숙임 규칙 (평소보다 6° · 3초)</td></tr><tr><td>고개 돌림</td><td>20장 중 1장 오판</td><td>서버 2차 판정에서 취소</td></tr><tr><td>선글라스 + 감은 눈</td><td>10장 중 2장만 의심</td><td>남은 한계</td></tr><tr><td>마스크</td><td>40장 중 8장 판정 불가</td><td>3초 카메라 안내 · 6초 재전송</td></tr></tbody></table></div>
<h2>3️⃣ 경고 지연 시간</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#5b76b8, #d5def2', 'width': 420 }
  }
}}%%
xychart-beta horizontal
    title "경고 지연 시간 (초)"
    x-axis ["목표", "실제 평균", "사진 변환", "서버 왕복", "화면"]
    y-axis "초" 0 --&gt; 0.5
    bar [0.5, 0.21, 0, 0, 0]
    bar [0, 0, 0.1, 0.07, 0.05]</pre>
<ul>
<li>측정: 실제 서버 · 갤럭시 S10 · 20회 · 폰 밀리초 자동 기록 (1차 판정 제외)</li>
<li>결과: 평균 0.21초 · 최대 0.26초 · 20/20 통과</li>
<li>가장 긴 구간: 사진 변환 (카메라 프레임 ⇒ jpg)</li>
</ul>
<h2>4️⃣ 단계 전환 정확도</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>필수 시나리오 (12개)</th></tr></thead><tbody><tr><td>단계 올라가기</td><td>졸음 1번 ⇒ 1단계 · 10분 내 2번 ⇒ 2단계 · 10분 안 3번 ⇒ 3단계</td></tr><tr><td>단계 내려가기</td><td>10분 졸음 없음 1단계 ⇒ 0단계 · 15분 휴식 2단계 ⇒ 1단계 · 15분 전 출발 ⇒ 거절 · 관리자 조치 3단계 ⇒ 0단계</td></tr><tr><td>운전 시간 · 퀴즈</td><td>2시간 운전 ⇒ 휴식 알림 · 퀴즈 통과 ⇒ 단계 유지 · 퀴즈 2번 실패 ⇒ 한 단계 상승</td></tr><tr><td>잘못된 경고 막기</td><td>짧은 깜빡임 ⇒ 취소 · 얼굴 없는 사진 ⇒ 취소</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;① 채점 기준 정의&lt;/b&gt;&lt;br/&gt;&lt;small&gt;시나리오별 정답 단계&lt;/small&gt;"] --&gt; B["&lt;b&gt;② 가상 기사 생성&lt;/b&gt;&lt;br/&gt;&lt;small&gt;독립 테스트 계정&lt;/small&gt;"] --&gt; C["&lt;b&gt;③ 시나리오 전송&lt;/b&gt;&lt;br/&gt;&lt;small&gt;졸음 · 정차 · 퀴즈 요청&lt;/small&gt;"] --&gt; D["&lt;b&gt;④ 응답 수신&lt;/b&gt;&lt;br/&gt;&lt;small&gt;단계 · 출발 거절 · 로그 건수&lt;/small&gt;"] --&gt; E["&lt;b&gt;⑤ 자동 대조&lt;/b&gt;&lt;br/&gt;&lt;small&gt;정답과 100% 일치 시 통과&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E gray</pre>
<ul>
<li>시험 도구: <code>tools/kpi3_scenarios.py</code> (임시 SQLite · 가짜 AI) · 결과 12/12 통과</li>
</ul>
<h2>5️⃣ RAG 도입 효과</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>비교</th><th>LLM만</th><th>LLM + RAG</th></tr></thead><tbody><tr><td>지어낸 조항 (답 159개 중)</td><td>26개</td><td><b>0개</b></td></tr><tr><td>자료로 답할 질문 정답률</td><td>16%</td><td><b>94%</b></td></tr><tr><td>범위 외 질문 [모름] 응답</td><td>38%</td><td>74%</td></tr><tr><td>자료 밖 질문 오답</td><td>12개</td><td>2개</td></tr><tr><td>근거 표시</td><td>출처 없음</td><td>근거 번호 [n] · 규정 카드 · 출처 배지</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 400 }
  }
}}%%
xychart-beta
    title "자료로 답할 질문 정답률 (%)"
    x-axis ["LLM만", "LLM + RAG"]
    y-axis "%" 0 --&gt; 100
    bar [16, 0]
    bar [0, 94]</pre>
<ul>
<li>시험: 53문항 (자료 안 21 · 밖 32) × 2조건 × 3번 · 조건 가린 채 채점 후 직접 검토</li>
<li>LLM만 사용 시 예: 삭제된 「시행규칙 제21조의3」 인용 · 택시 [4시간마다 30분] 같은 없는 규정 생성</li>
</ul>
<h2>6️⃣ 음성 인식</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#5b76b8', 'width': 420 }
  }
}}%%
xychart-beta
    title "주행 소음 속 통과율 (%)"
    x-axis ["첫 시험", "대책 적용", "덧셈 제외"]
    y-axis "%" 0 --&gt; 100
    bar [64, 66, 67]</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>채점</td><td>폰이 들은 글자와 정답 문장 비교 · 70% 이상 같으면 통과</td></tr><tr><td>조용한 곳</td><td><b>95%</b> (달성)</td></tr><tr><td>주행 소음</td><td><b>67%</b> (목표 90% 미달)</td></tr><tr><td>적용한 대책</td><td>듣는 시간 7초 ⇒ 10초 · 오류 시 다시 듣기 · 기준 80% ⇒ 70% · 덧셈 문제 제외</td></tr></tbody></table></div>
<ul>
<li>미달 영향: 깨어 있어도 인식 실패 시 퀴즈 실패 ⇒ 단계 상승 가능 · 소음 환경 추가 시험 필요</li>
</ul>
<h2>7️⃣ 서버 전송량</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 420 }
  }
}}%%
xychart-beta horizontal
    title "30분 운행 사진 수 (장)"
    x-axis ["1초마다 전송", "졸음 가드"]
    y-axis "장" 0 --&gt; 2000
    bar [1800, 0]
    bar [0, 180]</pre>
<ul>
<li>측정: mock 서버 · 30분 운행</li>
<li>방식: 의심 순간 1장 + 반쯤 감은 눈 확인용 10초마다 1장</li>
<li>결과: 180장 · 8.1MB (비교 81.4MB) ⇒ <b>90% 감소</b></li>
</ul>
<hr/>
<h2>화면 구현</h2>
<h3>🚚 기사 앱</h3>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_main.png"/><figcaption class="n-cap">기사 앱</figcaption></figure>
<blockquote class="n-quote"><p><b>홈 · 운행 준비</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_home.png"/><figcaption class="n-cap">홈 · 운행 준비</figcaption></figure>
<blockquote class="n-quote"><p><b>단계별 경고</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_stage.png"/><figcaption class="n-cap">단계별 경고</figcaption></figure>
<blockquote class="n-quote"><p><b>휴식 · 리포트</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_rest.png"/><figcaption class="n-cap">휴식 · 리포트</figcaption></figure>
<blockquote class="n-quote"><p><b>기록 · 쉼터 · 도우미</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_etc.png"/><figcaption class="n-cap">기록 · 쉼터 · 도우미</figcaption></figure>
<h3>🧑‍💻 관리자 웹</h3>
<blockquote class="n-quote"><p><b>실시간 관제 대시보드 · 3단계 긴급 알림 · 기사별 운행 및 경고 이력 관리</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_main.png"/><figcaption class="n-cap">관리자 웹</figcaption></figure>
<blockquote class="n-quote"><p><b>로그인 · 관리자 가입</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_login.png"/><figcaption class="n-cap">로그인 · 관리자 가입</figcaption></figure>
<blockquote class="n-quote"><p><b>홈 · 긴급 알림</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_home.png"/><figcaption class="n-cap">홈 · 긴급 알림</figcaption></figure>
<blockquote class="n-quote"><p><b>졸음 경고 · AI 분석</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_detail.png"/><figcaption class="n-cap">졸음 경고 · AI 분석</figcaption></figure>
<blockquote class="n-quote"><p><b>통계 · 기사 관리 · 내 정보</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/web_stats.png"/><figcaption class="n-cap">통계 · 기사 관리 · 내 정보</figcaption></figure>
<h3>📄 API 문서 (Swagger)</h3>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/swagger_list.png"/><figcaption class="n-cap">Swagger 목록</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/swagger_detail.png"/><figcaption class="n-cap">Swagger 상세</figcaption></figure>
<hr/>
<h2>설치 및 실행</h2>
<pre><code class="language-bash">git clone https://github.com/eunbipark0223-max/sleep_detector.git

# 서버
cd sleep_detector/sleep_detector_api
py -3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt      # torch CPU 포함
copy .env.example .env               # DB · SECRET_KEY · GEMINI_API_KEY · SMTP 등 입력
python main.py                       # http://127.0.0.1:8000/docs

# 앱
cd ../sleep_detector_app
flutter pub get
flutter run</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>준비물</th><th>내용</th></tr></thead><tbody><tr><td>MySQL</td><td>빈 DB <code>sleep_detector</code> (utf8mb4) · 테이블은 서버 시작 시 자동 생성</td></tr><tr><td>눈 판정 모델</td><td><code>eye_cnn_548.pt</code> · <code>face_landmarker.task</code> = 저장소 포함</td></tr><tr><td><code>google-services.json</code></td><td>GitHub 미포함 · 팀 드라이브 공유</td></tr><tr><td>실기기 실행</td><td><code>flutter run --dart-define=API_BASE_URL=http://(PC IP):8000</code> (에뮬레이터 기본 <code>10.0.2.2:8000</code>)</td></tr><tr><td>구글 로그인</td><td>Firebase에 내 PC SHA-1 등록 (Gradle <code>signingReport</code>)</td></tr></tbody></table></div>
<blockquote class="n-quote"><p>ML Kit · STT는 에뮬레이터에서 부정확 ⇒ 안드로이드 실기기 시험 필수 · 환경 변수 · 오류 해결은 <a href="02_README_%EC%84%9C%EB%B2%84.md">서버 README</a> · <a href="03_README_%EC%95%B1.md">앱 README</a></p></blockquote>
<h2>배포 환경 및 설정</h2>
<ul>
<li><b>서버 환경</b>: Railway — <code>main</code>에 병합되면 자동 빌드 · 배포 (<a href="#%EB%B8%8C%EB%9E%9C%EC%B9%98-%EC%A0%84%EB%9E%B5--%EB%B0%B0%ED%8F%AC">브랜치 전략 · 배포</a> 참고)</li>
<li><b>실행 명령</b>: <code>Procfile</code> = <code>uvicorn main:app --host 0.0.0.0 --port $PORT</code></li>
<li><b>시스템 패키지</b>: <code>railpack.json</code> = OpenCV · MediaPipe 실행용 (libgl1 · libglib2.0-0 등)</li>
<li><b>모델 파일</b>: 눈 판정 모델 2개 저장소 포함 · torch CPU 버전으로 용량 절약</li>
<li><b>환경 변수</b>: 배포 환경에 <code>.env</code>와 같은 환경 변수 등록 · <code>TRUST_X_REAL_IP</code> 자동 (접속 주소 구분)</li>
</ul>
<hr/>
<h2>개발 과정</h2>
<h3>요구사항</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>ID</th><th>영역</th><th>기능 요구사항</th><th>우선</th></tr></thead><tbody><tr><td>FR-01</td><td>인증</td><td>사번 회원가입 · 로그인</td><td>P0</td></tr><tr><td>FR-02</td><td>개인화</td><td>출발 전 개인 눈 기준 측정 (5초)</td><td>P1</td></tr><tr><td>FR-03</td><td>1차 판정</td><td>연속 감김 1.5초 · PERCLOS 15% · 고개 숙임 3초</td><td>P0</td></tr><tr><td>FR-04</td><td>2차 판정</td><td>CNN + EAR 재판정 · 확실히 뜬 눈은 취소</td><td>P0</td></tr><tr><td>FR-05</td><td>단계 경고</td><td>10분 내 졸음 횟수 ⇒ 0 ~ 3단계 화면 · 음성</td><td>P0</td></tr><tr><td>FR-06</td><td>각성 확인</td><td>2단계 음성 퀴즈 · 2회 실패 시 단계 상승</td><td>P1</td></tr><tr><td>FR-07</td><td>해제</td><td>정차 ⇒ 15분 휴식 ⇒ 1단계 / 조치완료 ⇒ 0단계</td><td>P0</td></tr><tr><td>FR-08</td><td>예방</td><td>2시간 연속 운전 휴게 알림 · 미준수 기록</td><td>P1</td></tr><tr><td>FR-09</td><td>관제</td><td>실시간 경고 · 긴급 알림 · AI 보고서</td><td>P0</td></tr><tr><td>FR-10</td><td>부가</td><td>졸음쉼터 안내 · 규정 도우미 · 운행 기록 · 통계</td><td>P2</td></tr></tbody></table></div>
<ul>
<li>P0 필수 · P1 차별점 · P2 부가 ⇒ <b>전부 구현</b></li>
<li>비기능 요구사항: 정확성 · 성능 · 신뢰성 · 사용성 · 효율성 ⇒ KPI 1️⃣ ~ 6️⃣으로 검증 · 보안 (사진 즉시 삭제 · JWT · 해시) · 가용성 (AI 장애 시 템플릿 대체) ⇒ 설계 반영</li>
</ul>
<h3>주요 결정</h3>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    T1["&lt;b&gt;10/13&lt;/b&gt;&lt;br/&gt;&lt;small&gt;폰 ML Kit 사용 확정&lt;/small&gt;"] --&gt; T2["&lt;b&gt;10/28&lt;/b&gt;&lt;br/&gt;&lt;small&gt;CNN 서버 채택&lt;/small&gt;"] --&gt; T3["&lt;b&gt;10/29&lt;/b&gt;&lt;br/&gt;&lt;small&gt;운전 중 음성 퀴즈&lt;/small&gt;"] --&gt; T4["&lt;b&gt;11/03&lt;/b&gt;&lt;br/&gt;&lt;small&gt;컬러 사진 CNN 교체&lt;/small&gt;"] --&gt; T5["&lt;b&gt;11/04&lt;/b&gt;&lt;br/&gt;&lt;small&gt;RAG 임베딩 교체&lt;/small&gt;"] --&gt; T6["&lt;b&gt;11/16&lt;/b&gt;&lt;br/&gt;&lt;small&gt;규칙 경고 · AI 보고 분리&lt;/small&gt;"] --&gt; T7["&lt;b&gt;11/19&lt;/b&gt;&lt;br/&gt;&lt;small&gt;따라 말하기 퀴즈 한정&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class T1,T2,T3,T4,T5,T6,T7 gray</pre>
<h3>브랜치 전략 · 배포</h3>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;a-face&lt;/b&gt;&lt;br/&gt;&lt;small&gt;김세호&lt;/small&gt;"]
    B["&lt;b&gt;b-llm&lt;/b&gt;&lt;br/&gt;&lt;small&gt;장수연&lt;/small&gt;"]
    C["&lt;b&gt;c-app&lt;/b&gt;&lt;br/&gt;&lt;small&gt;전지혜&lt;/small&gt;"]
    D["&lt;b&gt;d-admin&lt;/b&gt;&lt;br/&gt;&lt;small&gt;권덕윤&lt;/small&gt;"]
    M["&lt;b&gt;main&lt;/b&gt;&lt;br/&gt;&lt;small&gt;박은비 병합&lt;/small&gt;"]
    RW["&lt;b&gt;Railway&lt;/b&gt;&lt;br/&gt;&lt;small&gt;자동 빌드 · 배포&lt;/small&gt;"]
    A &amp; B &amp; C &amp; D --&gt; M --&gt; RW
    classDef mint fill:#e7f4ec,stroke:#529e6c,stroke-width:1.5px,color:#1e293b
    classDef sky fill:#e6f0fa,stroke:#5786b8,stroke-width:1.5px,color:#1e293b
    classDef lavender fill:#efeaf7,stroke:#7f66a8,stroke-width:1.5px,color:#1e293b
    classDef sand fill:#faf3dc,stroke:#d9b85c,stroke-width:1.5px,color:#1e293b
    classDef pink fill:#f9e8ef,stroke:#c4668c,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class A mint
    class B sky
    class C lavender
    class D sand
    class M pink
    class RW blue</pre>
<h3>협업 규칙</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>규칙</th></tr></thead><tbody><tr><td>파일 머리 주석</td><td>모든 파일 맨 위 = 담당 · 우선순위 (P0 필수 · P1 차별점 · P2 부가) · 하는 일 · 이름 약속</td></tr><tr><td>이름 약속</td><td>다른 파일이 부르는 함수 이름 · JSON 칸 이름 변경 금지 (서버 schema ⇔ 앱 models ⇔ 모의 서버)</td></tr><tr><td>담당 표기</td><td>주석의 A = 김세호 · B = 장수연 · C = 전지혜 · D = 권덕윤 · 팀장 = 박은비</td></tr><tr><td>패키지 버전</td><td>서버 <code>requirements.txt</code> = 실제 설치 · 실행 버전 <code>==</code> 고정 · 새 패키지는 팀장과 정한 뒤 추가</td></tr><tr><td>모의 서버</td><td><code>mock_server.py</code> = 진짜 서버와 같은 주소 · 응답 모양 ⇒ 앱은 주소만 바꿔 전환</td></tr><tr><td>실험</td><td>합격선 · 판정 규칙을 결과 보기 전 커밋 ⇒ 결과 보고 기준 변경 X</td></tr><tr><td>기록</td><td>일정 · 회의 · 결정 = Notion · 실험 숫자 = W&amp;B (사진 X) · 소통 = Slack</td></tr></tbody></table></div>
<h2>프로젝트 정리</h2>
<h3>개선사항</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>영역</th><th>한계</th><th>현재 대응</th><th>향후 개선</th></tr></thead><tbody><tr><td>감지</td><td>시선만 아래 · 선글라스</td><td>고개 숙임 규칙 일부 보완 · 선글라스 미해결</td><td>외장 IR 카메라 선택 사양 연동</td></tr><tr><td></td><td>야간 · 역광 (적외선 없음)</td><td>야간 미검증</td><td>야간 · 저조도 컬러 영상 수집 후 재학습</td></tr><tr><td></td><td>정면 위주 감지</td><td>카메라 확인 음성 안내</td><td>실제 차량 거치 각도 반영</td></tr><tr><td></td><td>반쯤 감은 눈</td><td>10초마다 1장 서버 판정</td><td>뜸 · 반쯤 · 감음 3분류 학습</td></tr><tr><td>검증</td><td>실제 차량 촬영 · 시험 불가</td><td>팀원 실제 사진 · 영상 활용</td><td>실차 촬영 ⇒ 학습 ⇒ 시연</td></tr><tr><td>운영</td><td>정차 GPS 미확인</td><td>기사 확인 + 서버 시각 검사</td><td>GPS 속도 0 확인 뒤 휴식 인정</td></tr><tr><td>음성</td><td>주행 소음 인식 67%</td><td>기준 70% · 다시 듣기 · 따라 말하기만</td><td>소음 환경 추가 시험 · 기준 재설계</td></tr></tbody></table></div>
<h3>트러블슈팅</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>문제</th><th>해결</th></tr></thead><tbody><tr><td>LLM · RAG · Agent를 모두 거친 뒤 경고 ⇒ 경고 지연</td><td>단계는 규칙으로 즉시 결정 · AI는 응답 뒤 백그라운드</td></tr><tr><td>7초 제한으로 보고서 끊김</td><td>Agent 30초 · 템플릿 보고서 먼저 저장</td></tr><tr><td>감은 눈에서만 CNN 미작동</td><td>눈 높이 기준 크롭 ⇒ 눈 폭 기준으로 변경</td></tr><tr><td>서버가 반쯤 감은 눈을 취소</td><td>CNN · EAR 둘 다 [뜸]일 때만 취소 (48.6 ⇒ 22.9%)</td></tr><tr><td>시드에 따라 모델 결과 흔들림</td><td>합격선 먼저 정함 · 두 시드 모두 검증</td></tr><tr><td>일상어 질문 법령 검색 실패</td><td>검색어에 법령 낱말 추가 (96.7%)</td></tr><tr><td>퀴즈에서 틀린 문장도 통과</td><td>9,900짝 전수 검사 · 22문장 재작성 (36 ⇒ 0짝)</td></tr><tr><td>서버 재시작 시 3단계 초기화</td><td>DB 경고 기록으로 단계 복원 · 토큰 갱신</td></tr><tr><td>배포 환경에서 감지 기능 누락</td><td>필수 시스템 라이브러리 추가 (<code>railpack.json</code>)</td></tr><tr><td>실제 메일 연동에서만 오류</td><td>인증 방식 고정 · 로그 폭주 방지</td></tr><tr><td>사진 주소만 알면 누구나 열람</td><td>로그인 필수 · 본인 / 관리자만 · 나머지 404</td></tr></tbody></table></div>
<hr/>
<h2>프로젝트 구조</h2>
<pre><code>sleep_detector/
├── sleep_detector_api/      서버 (FastAPI + MySQL)
│   ├── main.py · config.py  서버 시작점 · 기준값
│   ├── routers/             API (user · detect · quiz · event · chat · rest_area · admin)
│   ├── services/            눈 판정 · 단계 · 타이머 · LLM · RAG · Agent · 퀴즈 · 메일
│   ├── database/ models/    MySQL 연결 · 테이블 정의
│   ├── knowledge/           RAG 규정 문서 · 퀴즈 문장
│   ├── ml_models/           눈 판정 모델 (CNN 548 · Face Landmarker)
│   ├── static/              관리자 웹
│   └── tools/               KPI · 시연 스크립트
├── sleep_detector_app/      운전자 앱 (Flutter)
│   └── lib/                 screens · services · models · widgets · tools
└── notebooks/               CNN 학습 · KPI 노트북 (Colab) · 데이터 준비 스크립트 (PC)</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>문서</th><th>내용</th></tr></thead><tbody><tr><td><a href="02_README_%EC%84%9C%EB%B2%84.md"><code>sleep_detector_api/README.md</code></a></td><td>실행 환경 · DB · API 명세 · 관리자 웹 · 졸음 판정 · CNN · AI · 보안 · 모듈 상세</td></tr><tr><td><a href="03_README_%EC%95%B1.md"><code>sleep_detector_app/README.md</code></a></td><td>실행 환경 · 화면 · 단계별 경고 · 눈 판정 · 서버 통신 · 음성 · 코드 구성</td></tr><tr><td><a href="04_README_%EB%85%B8%ED%8A%B8%EB%B6%81.md"><code>notebooks/README.md</code></a></td><td>CNN 학습 · 실험 · KPI 노트북 · AI-Hub 데이터 준비 · 졸음쉼터 데이터</td></tr><tr><td><code>sleep_detector_api/ml_models/README.md</code></td><td>서버 모델 파일 · 담당 · 사용 여부</td></tr><tr><td><code>sleep_detector_api/knowledge/README.md</code></td><td>RAG 문서 11개 · 형식 규칙 · 이용 조건</td></tr></tbody></table></div>
<blockquote class="n-quote"><p><code>.env</code> · <code>kaggle.json</code> · <code>google-services.json</code> · <code>uploads/</code> (얼굴 사진) · 팀 촬영 사진 · 학습 데이터 · 자른 눈 묶음 (<code>*.npz</code>) = 보안 · 데이터 이용 약관 (AI-Hub 데이터 재배포 금지) 문제로 GitHub 미업로드</p></blockquote>
