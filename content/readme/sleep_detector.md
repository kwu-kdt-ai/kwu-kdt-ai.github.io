<div align="center">
<img alt="졸음 가드 배너" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/b-llm/docs/images/banner.jpg" width="100%"/>
<h1>AI 기반 상용차 운전자 졸음 감지 및 능동형 안전 대응 서비스</h1>
<blockquote>
<p>스마트폰 카메라 1차 분석 + 서버 AI 2차 판정으로 <strong>운전자의 졸음 감지</strong><br/><br/>
단계별 경고 · 음성 퀴즈 · 휴게 안내 · 관리자 긴급 대응으로 <strong>졸음운전 사고 예방</strong><br/></p>
</blockquote>
<p><img alt="Flutter" loading="lazy" src="https://img.shields.io/badge/Flutter-3.44-555555?style=flat-square&amp;logo=flutter&amp;logoColor=white&amp;labelColor=02569B"/><br/>
<img alt="Python" loading="lazy" src="https://img.shields.io/badge/Python-3.11-555555?style=flat-square&amp;logo=python&amp;logoColor=white&amp;labelColor=3776AB"/><br/>
<img alt="FastAPI" loading="lazy" src="https://img.shields.io/badge/FastAPI-0.115-555555?style=flat-square&amp;logo=fastapi&amp;logoColor=white&amp;labelColor=009688"/><br/>
<img alt="MySQL" loading="lazy" src="https://img.shields.io/badge/MySQL-8-555555?style=flat-square&amp;logo=mysql&amp;logoColor=white&amp;labelColor=4479A1"/><br/>
<br/><br/>
<img alt="PyTorch" loading="lazy" src="https://img.shields.io/badge/PyTorch-ResNet18-555555?style=flat-square&amp;logo=pytorch&amp;logoColor=white&amp;labelColor=EE4C2C"/><br/>
<img alt="Gemini" loading="lazy" src="https://img.shields.io/badge/Gemini-RAG%20%C2%B7%20Agent-555555?style=flat-square&amp;logo=googlegemini&amp;logoColor=white&amp;labelColor=4264D2"/><br/>
<img alt="Firebase" loading="lazy" src="https://img.shields.io/badge/Firebase-Auth-555555?style=flat-square&amp;logo=firebase&amp;logoColor=black&amp;labelColor=FFCA28"/><br/>
<img alt="Railway" loading="lazy" src="https://img.shields.io/badge/Railway-Deploy-555555?style=flat-square&amp;logo=railway&amp;logoColor=white&amp;labelColor=222222"/></p>
<p><a href="https://sleepdetector-production-aecd7971.up.railway.app">배포 사이트</a> · <a href="https://sleepdetector-production-aecd7971.up.railway.app/docs">API 문서</a> · <a href="https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/sleep_detector_api/README.md">서버 README</a> · <a href="https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/sleep_detector_app/README.md">앱 README</a> · <a href="https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/notebooks/README.md">노트북 README</a></p>
</div>

| 항목 | 내용 |
| --- | --- |
| 개발 기간 | 2026.10.12 ~ 2026.11.26 (6주) |
| 과정 | 메가스터디 교육 그룹 · 빅데이터 기반 AI 활용 앱 &amp; 웹 개발자 (풀스택) |

## ℹ️ 프로젝트 소개

### 1️⃣ 기획 배경

| 문제 | 근거 |
| --- | --- |
| 졸음운전은 가장 치명적인 사고 원인 | 사고 100건당 사망자 13.4명 ⇒ 과속의 **1.9배** |
| 사업용 화물차의 높은 위험 | 1만 대당 사망자 3.64명 ⇒ 자가용의 **2.8배** |
| 휴게 규정 확인 수단 부재 | 2시간 운전 후 15분 휴식 규정 존재 · 15분 미만 휴게 응답 **52.3%** · DTG 제출률 50% 미만 |

<details>
<summary><b>📁 화물차 사고 치사율 및 DTG 제출률 추이</b></summary>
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
    bar [0, 11.4, 7.1, 6.3]
</pre>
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
    bar [0, 3.64]
</pre>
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
    bar [43.1, 46.8, 49.1, 47.9]
</pre>
</details>

### 2️⃣ 기존 서비스와의 차이

| 구분 | 졸음 발생 전 | 졸음 발생 시 | 졸음 발생 후 |
| --- | --- | --- | --- |
| 현재 국내 화물차 | 운행기록장치 (DTG) | 차로이탈 경고 | 대응 없음 |
| **졸음 가드** | 개인 눈 기준 측정 · 2시간 휴게 알림 · 휴게 현황 관리자 공유 | 폰 ML Kit 1차 · 서버 CNN + EAR 2차 · 규칙 단계 즉시 경고 | 음성 퀴즈 · 졸음쉼터 안내 · 15분 휴식 · Agent 보고서 · 관리자 조치완료 |

## ℹ️ 주요 기능

| 대상 | 기능 | 설명 |
| --- | --- | --- |
| 기사 앱 | 1차 졸음 감지 | 폰 ML Kit 실시간 눈 감김 · 고개 숙임 판정 · 의심 순간만 사진 1장 전송 |
|  | 단계별 경고 | 10분 안 졸음 횟수 ⇒ 1 ~ 3단계 화면 · 경고음 · 음성 안내 |
|  | 음성 퀴즈 | 2단계 진입 시 따라 말하기로 각성 확인 · 2번 실패 시 단계 상승 |
|  | 휴게 관리 | 2시간 연속 운전 휴게 알림 · 졸음쉼터 지도 · 15분 휴식 타이머 |
|  | 기록 · 도우미 | 운행 리포트 · 운행 기록 달력 · RAG 규정 도우미 챗봇 |
| 서버 | 2차 판정 | MediaPipe EAR + CNN 재확인 · 확실히 뜬 눈만 경고 취소 |
|  | AI 보고서 | LLM 상황 요약 · RAG 근거 규정 · Agent 관리자 보고서 |
| 관리자 웹 | 긴급 관제 | 3단계 알림 띠 · 알림음 · 경고 상세 · \[조치완료\]로 앱 단계 해제 |
|  | 기사 관리 · 통계 | 운행 중 기사 · 누적 경고 · 시간대별 · 주간 추이 |

## ℹ️ 대표 화면

### 1️⃣ 기사 앱

<p><img alt="기사 앱" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/b-llm/docs/images/app_main.png"/></p>

### 2️⃣ 관리자 웹

<div align="center">
<img alt="관리자 웹" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/b-llm/docs/images/web_main.png" width="90%"/><br/>
<sub>실시간 관제 대시보드 · 3단계 긴급 알림 · 기사별 운행 및 경고 이력 관리</sub>
</div>

## ℹ️ 시스템 구성

### 1️⃣ 아키텍처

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
        A1["&lt;b&gt;(1) 졸음 감지&lt;/b&gt;&lt;br/&gt;&lt;small&gt;카메라 · ML Kit 1차 판정 · 개인 기준&lt;/small&gt;"]
        A2["&lt;b&gt;(2) 운행 관리&lt;/b&gt;&lt;br/&gt;&lt;small&gt;운행 시작 · 종료 · 연속 운전 시간&lt;/small&gt;"]
        A3["&lt;b&gt;(3) 음성 응답&lt;/b&gt;&lt;br/&gt;&lt;small&gt;STT 퀴즈 정답 · 기사 음성 보고&lt;/small&gt;"]
        A4["&lt;b&gt;(4) 단계별 경고&lt;/b&gt;&lt;br/&gt;&lt;small&gt;경고 단계별 화면 · TTS 안내&lt;/small&gt;"]
        A5["&lt;b&gt;(5) 부가 기능&lt;/b&gt;&lt;br/&gt;&lt;small&gt;졸음쉼터 지도 · 규정 도우미 채팅&lt;/small&gt;"]
    end
    subgraph API["API 서버 (FastAPI · Railway)"]
        R["&lt;b&gt;라우터&lt;/b&gt;&lt;br/&gt;&lt;small&gt;/detect · /drive · /quiz · /chat · /admin&lt;br/&gt;/events · /users · /rest-areas&lt;/small&gt;"]
        S1["&lt;b&gt;(1) 판정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;face_service&lt;br/&gt;EAR + CNN · 눈 자르기&lt;/small&gt;"]
        S2["&lt;b&gt;(2) 단계 관리&lt;/b&gt;&lt;br/&gt;&lt;small&gt;sleep_state&lt;br/&gt;단계 · 운전 시간&lt;/small&gt;"]
        S3["&lt;b&gt;(3) AI 판단&lt;/b&gt;&lt;br/&gt;&lt;small&gt;llm · rag · agent&lt;br/&gt;요약 · 규정 · 결정&lt;/small&gt;"]
        S4["&lt;b&gt;(4) 부가 기능&lt;/b&gt;&lt;br/&gt;&lt;small&gt;voice_quiz · chat&lt;br/&gt;퀴즈 채점 · 규정 안내&lt;/small&gt;"]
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
    class ADM yellow
</pre>

### 2️⃣ 졸음 감지 및 경고 흐름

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
    A["&lt;b&gt;(1) 앱 1차 판정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;ML Kit 실시간&lt;br/&gt;감김 1.5초 · PERCLOS 15% · 숙임 3초&lt;/small&gt;"]
    B["&lt;b&gt;(2) 서버 2차 판정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;EAR + CNN&lt;br/&gt;둘 다 확실히 뜸 ⇒ 취소&lt;/small&gt;"]
    C["&lt;b&gt;(3) 규칙 단계 결정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;10분 안 졸음 횟수&lt;br/&gt;⇒ 1 ~ 3단계 (0.1초 미만 응답)&lt;/small&gt;"]
    D["&lt;b&gt;(4) 앱 경고&lt;/b&gt;&lt;br/&gt;&lt;small&gt;화면 · 음성&lt;br/&gt;2단계 퀴즈 · 3단계 잠금&lt;/small&gt;"]
    E["&lt;b&gt;(5) AI 보고서&lt;/b&gt;&lt;br/&gt;&lt;small&gt;2단계부터 백그라운드&lt;br/&gt;LLM · RAG · Agent&lt;/small&gt;"]
    F["&lt;b&gt;(6) 관리자 웹&lt;/b&gt;&lt;br/&gt;&lt;small&gt;긴급 알림 · 보고서&lt;br/&gt;[조치완료] ⇒ 0단계&lt;/small&gt;"]
    A --&gt;|의심 사진 1장| B --&gt;|졸음 확정| C --&gt; D
    C --&gt; E --&gt; F
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class A,D,F gray
    class B,C,E blue
</pre>

> 경고 단계는 AI가 아닌 **규칙**으로 즉시 결정 · AI는 응답 뒤 보고서만 작성 ⇒ 경고 지연 방지

### 3️⃣ 경고 단계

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
    class S3 red
</pre>

## ℹ️ 기술 스택

<table>
<thead>
<tr>
<th>구분</th>
<th>기술</th>
</tr>
</thead>
<tbody>
<tr>
<td>기사 앱</td>
<td><img alt="Flutter" loading="lazy" src="https://img.shields.io/badge/Flutter-3.44-555555?style=flat-square&amp;logo=flutter&amp;logoColor=white&amp;labelColor=02569B"/> <img alt="Dart" loading="lazy" src="https://img.shields.io/badge/Dart-SDK-555555?style=flat-square&amp;logo=dart&amp;logoColor=white&amp;labelColor=0175C2"/> <img alt="ML Kit" loading="lazy" src="https://img.shields.io/badge/ML%20Kit-Face%20Detection-555555?style=flat-square&amp;logo=google&amp;logoColor=white&amp;labelColor=4285F4"/> <img alt="flutter_tts" loading="lazy" src="https://img.shields.io/badge/flutter__tts-TTS-555555?style=flat-square&amp;logo=flutter&amp;logoColor=white&amp;labelColor=0277BD"/> <img alt="speech_to_text" loading="lazy" src="https://img.shields.io/badge/speech__to__text-STT-555555?style=flat-square&amp;logo=dart&amp;logoColor=white&amp;labelColor=1565C0"/> <img alt="Kakao Map" loading="lazy" src="https://img.shields.io/badge/Kakao%20Map-WebView-555555?style=flat-square&amp;logo=kakao&amp;logoColor=black&amp;labelColor=FFCD00"/></td>
</tr>
<tr>
<td>API 서버</td>
<td><img alt="Python" loading="lazy" src="https://img.shields.io/badge/Python-3.11-555555?style=flat-square&amp;logo=python&amp;logoColor=white&amp;labelColor=3776AB"/> <img alt="FastAPI" loading="lazy" src="https://img.shields.io/badge/FastAPI-0.115-555555?style=flat-square&amp;logo=fastapi&amp;logoColor=white&amp;labelColor=009688"/> <img alt="OpenCV" loading="lazy" src="https://img.shields.io/badge/OpenCV-Vision-555555?style=flat-square&amp;logo=opencv&amp;logoColor=white&amp;labelColor=5C3EE8"/> <img alt="MediaPipe" loading="lazy" src="https://img.shields.io/badge/MediaPipe-Face%20Landmarker-555555?style=flat-square&amp;logo=google&amp;logoColor=white&amp;labelColor=0097A7"/> <img alt="JWT" loading="lazy" src="https://img.shields.io/badge/JWT-Auth-555555?style=flat-square&amp;logo=jsonwebtokens&amp;logoColor=white&amp;labelColor=222222"/></td>
</tr>
<tr>
<td>인증</td>
<td><img alt="Firebase" loading="lazy" src="https://img.shields.io/badge/Firebase-Auth-555555?style=flat-square&amp;logo=firebase&amp;logoColor=black&amp;labelColor=FFCA28"/> <img alt="Google" loading="lazy" src="https://img.shields.io/badge/Google-OAuth%20%2F%20id__token-555555?style=flat-square&amp;logo=google&amp;logoColor=white&amp;labelColor=4285F4"/> <img alt="Argon2" loading="lazy" src="https://img.shields.io/badge/Argon2-Password%20Hash-555555?style=flat-square&amp;logo=jsonwebtokens&amp;logoColor=white&amp;labelColor=2B2D42"/> <img alt="Gmail SMTP" loading="lazy" src="https://img.shields.io/badge/Gmail-SMTP-555555?style=flat-square&amp;logo=gmail&amp;logoColor=white&amp;labelColor=EA4335"/></td>
</tr>
<tr>
<td>데이터베이스</td>
<td><img alt="MySQL" loading="lazy" src="https://img.shields.io/badge/MySQL-8-555555?style=flat-square&amp;logo=mysql&amp;logoColor=white&amp;labelColor=4479A1"/> <img alt="ChromaDB" loading="lazy" src="https://img.shields.io/badge/ChromaDB-Vector%20DB-555555?style=flat-square&amp;logo=googlegemini&amp;logoColor=white&amp;labelColor=4264D2"/></td>
</tr>
<tr>
<td>AI 모델</td>
<td><img alt="PyTorch" loading="lazy" src="https://img.shields.io/badge/PyTorch-ResNet18-555555?style=flat-square&amp;logo=pytorch&amp;logoColor=white&amp;labelColor=EE4C2C"/> <img alt="Gemini" loading="lazy" src="https://img.shields.io/badge/Gemini-RAG%20%C2%B7%20Agent-555555?style=flat-square&amp;logo=googlegemini&amp;logoColor=white&amp;labelColor=4264D2"/> <img alt="Colab" loading="lazy" src="https://img.shields.io/badge/Colab-T4-555555?style=flat-square&amp;logo=googlecolab&amp;logoColor=black&amp;labelColor=F9AB00"/> <img alt="Gemini 3.5 flash-lite" loading="lazy" src="https://img.shields.io/badge/Gemini%203.5-flash--lite-555555?style=flat-square&amp;logo=googlegemini&amp;logoColor=white&amp;labelColor=0288D1"/> <img alt="gemini-embedding-2" loading="lazy" src="https://img.shields.io/badge/gemini--embedding--2-Embedding-555555?style=flat-square&amp;logo=googlegemini&amp;logoColor=white&amp;labelColor=00897B"/></td>
</tr>
<tr>
<td>관리자 웹</td>
<td><img alt="HTML5" loading="lazy" src="https://img.shields.io/badge/HTML5-Web-555555?style=flat-square&amp;logo=html5&amp;logoColor=white&amp;labelColor=E34F26"/> <img alt="JavaScript" loading="lazy" src="https://img.shields.io/badge/JavaScript-ES6-555555?style=flat-square&amp;logo=javascript&amp;logoColor=black&amp;labelColor=F7DF1E"/> (<code>admin.html</code> · <code>api.js</code>)</td>
</tr>
<tr>
<td>외부 API · 데이터</td>
<td><img alt="Kakao Mobility" loading="lazy" src="https://img.shields.io/badge/Kakao%20Mobility-%EA%B8%B8%EC%B0%BE%EA%B8%B0%20API-555555?style=flat-square&amp;logo=kakao&amp;logoColor=black&amp;labelColor=FFCD00"/> <img alt="공공데이터포털" loading="lazy" src="https://img.shields.io/badge/%EA%B3%B5%EA%B3%B5%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%A1%B8%EC%9D%8C%EC%89%BC%ED%84%B0-555555?style=flat-square&amp;logo=google&amp;logoColor=white&amp;labelColor=0052A4"/> <img alt="AI-Hub" loading="lazy" src="https://img.shields.io/badge/AI--Hub-Dataset-555555?style=flat-square&amp;logo=google&amp;logoColor=white&amp;labelColor=1E40AF"/> <img alt="MRL" loading="lazy" src="https://img.shields.io/badge/MRL-Eye%20Dataset-555555?style=flat-square&amp;logo=google&amp;logoColor=white&amp;labelColor=334155"/> <img alt="국가법령정보센터" loading="lazy" src="https://img.shields.io/badge/%EA%B5%AD%EA%B0%80%EB%B2%95%EB%A0%B9%EC%A0%95%EB%B3%B4%EC%84%BC%ED%84%B0-%EB%B2%95%EB%A0%B9%20%EB%8D%B0%EC%9D%B4%ED%84%B0-555555?style=flat-square&amp;logo=google&amp;logoColor=white&amp;labelColor=0F766E"/></td>
</tr>
<tr>
<td>협업 · 배포</td>
<td><img alt="GitHub" loading="lazy" src="https://img.shields.io/badge/GitHub-Repo-555555?style=flat-square&amp;logo=github&amp;logoColor=white&amp;labelColor=181717"/> <img alt="Railway" loading="lazy" src="https://img.shields.io/badge/Railway-Deploy-555555?style=flat-square&amp;logo=railway&amp;logoColor=white&amp;labelColor=222222"/> <img alt="Weights &amp; Biases" loading="lazy" src="https://img.shields.io/badge/W%26B-Experiment-555555?style=flat-square&amp;logo=weightsandbiases&amp;logoColor=black&amp;labelColor=FFBE00"/> <img alt="Notion" loading="lazy" src="https://img.shields.io/badge/Notion-Docs-555555?style=flat-square&amp;logo=notion&amp;logoColor=white&amp;labelColor=111111"/> <img alt="Slack" loading="lazy" src="https://img.shields.io/badge/Slack-Chat-555555?style=flat-square&amp;logo=slack&amp;logoColor=white&amp;labelColor=4264D2"/></td>
</tr>
</tbody>
</table>

## ℹ️ 성능 평가 (KPI)

| KPI | 목표 | 결과 | 판정 |
| --- | --- | --- | --- |
| 1️⃣ 눈 판정 정확도 | 판정 방식 비교 후 채택 · 진짜 졸음 오취소 0건 | CNN (AI-Hub 안구 움직임 영상 데이터) 반쯤 감은 눈 포함 **94.2%** · 오취소 0/159 | ✅ 달성 |
| 2️⃣ 경고 지연 시간 | 졸음 의심 ⇒ 경고 0.5초 이내 | 평균 **0.21초** · 최대 0.26초 (20/20) | ✅ 달성 |
| 3️⃣ 단계 전환 정확도 | 필수 시나리오 12개 전부 통과 | **12/12** (+ 추가 16개 통과) | ✅ 달성 |
| 4️⃣ RAG 도입 효과 | 지어낸 조문 0건 · 정답률 향상 | 정답률 16% ⇒ **94%** · 지어낸 조항 26 ⇒ **0** | ✅ 달성 |
| 5️⃣ 음성 인식 | 주행 소음 속 90% 이상 | 조용한 곳 **95%** · 주행 소음 **67%** | ⚠️ 일부 미달 |
| 6️⃣ 서버 전송량 | 1초마다 전송 대비 90% 감소 | 1,800장 ⇒ 180장 · 81.4MB ⇒ 8.1MB (**90% ↓**) | ✅ 달성 |

<details>
<summary><b>1️⃣ 눈 판정 정확도</b></summary>
<table>
<thead>
<tr>
<th>판정 방식</th>
<th>완전히 감음</th>
<th>반쯤 감은 눈 포함</th>
</tr>
</thead>
<tbody>
<tr>
<td>앱 EAR (0.2 미만)</td>
<td>71.1%</td>
<td>64.9%</td>
</tr>
<tr>
<td>앱 ML Kit (0.4 미만)</td>
<td>100%</td>
<td>88.8%</td>
</tr>
<tr>
<td>서버 EAR (0.23 미만)</td>
<td>100%</td>
<td>89.6%</td>
</tr>
<tr>
<td>CNN (MRL Eye Dataset)</td>
<td>100%</td>
<td>90.1%</td>
</tr>
<tr>
<td><strong>CNN (AI-Hub 안구 움직임 영상 데이터) · 채택</strong></td>
<td><strong>100%</strong></td>
<td><strong>94.2%</strong></td>
</tr>
</tbody>
</table>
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
    bar [0, 0, 0, 0, 0, 11.6]
</pre>
<ul>
<li>측정 데이터: 팀 사진 · 영상 428장 (학습 미사용)</li>
<li>지표: 균형 정확도 = (감음 재현율 + 뜸 재현율) ÷ 2</li>
<li>결과 반영: 앱 = ML Kit 확률 · 서버 = EAR + CNN (AI-Hub 안구 움직임 영상 데이터) 이중 확인</li>
<li>서버 취소 규칙 안정성: 감은 눈 잘못 취소 <strong>0/159</strong> · AI-Hub 안구 움직임 영상 데이터 감은 눈 잘못 취소 0/900</li>
</ul>
<table>
<thead>
<tr>
<th>조건</th>
<th>결과</th>
<th>대응</th>
</tr>
</thead>
<tbody>
<tr>
<td>고개 숙임</td>
<td>뜬 눈 10장 감음 오판</td>
<td>앱 고개 숙임 규칙 (평소보다 6° · 3초)</td>
</tr>
<tr>
<td>고개 돌림</td>
<td>20장 중 1장 오판</td>
<td>서버 2차 판정에서 취소</td>
</tr>
<tr>
<td>선글라스 + 감은 눈</td>
<td>10장 중 2장만 의심</td>
<td>남은 한계</td>
</tr>
<tr>
<td>마스크</td>
<td>40장 중 8장 판정 불가</td>
<td>3초 카메라 안내 · 6초 재전송</td>
</tr>
</tbody>
</table>
</details>

<details>
<summary><b>2️⃣ 경고 지연 시간</b></summary>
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
    bar [0, 0, 0.1, 0.07, 0.05]
</pre>
<ul>
<li>측정: 실제 서버 · 갤럭시 S10 · 20회 · 폰 밀리초 자동 기록 (1차 판정 제외)</li>
<li>결과: 평균 0.21초 · 최대 0.26초 · 20/20 통과</li>
<li>가장 긴 구간: 사진 변환 (카메라 프레임 ⇒ jpg)</li>
</ul>
</details>

<details>
<summary><b>3️⃣ 단계 전환 정확도</b></summary>
<table>
<thead>
<tr>
<th>구분</th>
<th>필수 시나리오 (12개)</th>
</tr>
</thead>
<tbody>
<tr>
<td>단계 올라가기</td>
<td>졸음 1번 ⇒ 1단계 · 10분 내 2번 ⇒ 2단계 · 10분 안 3번 ⇒ 3단계</td>
</tr>
<tr>
<td>단계 내려가기</td>
<td>10분 졸음 없음 1단계 ⇒ 0단계 · 15분 휴식 2단계 ⇒ 1단계 · 15분 전 출발 ⇒ 거절 · 관리자 조치 3단계 ⇒ 0단계</td>
</tr>
<tr>
<td>운전 시간 · 퀴즈</td>
<td>2시간 운전 ⇒ 휴식 알림 · 퀴즈 통과 ⇒ 단계 유지 · 퀴즈 2번 실패 ⇒ 한 단계 상승</td>
</tr>
<tr>
<td>잘못된 경고 막기</td>
<td>짧은 깜빡임 ⇒ 취소 · 얼굴 없는 사진 ⇒ 취소</td>
</tr>
</tbody>
</table>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;(1) 채점 기준 정의&lt;/b&gt;&lt;br/&gt;&lt;small&gt;시나리오별 정답 단계&lt;/small&gt;"] --&gt; B["&lt;b&gt;(2) 가상 기사 생성&lt;/b&gt;&lt;br/&gt;&lt;small&gt;독립 테스트 계정&lt;/small&gt;"] --&gt; C["&lt;b&gt;(3) 시나리오 전송&lt;/b&gt;&lt;br/&gt;&lt;small&gt;졸음 · 정차 · 퀴즈 요청&lt;/small&gt;"] --&gt; D["&lt;b&gt;(4) 응답 수신&lt;/b&gt;&lt;br/&gt;&lt;small&gt;단계 · 출발 거절 · 로그 건수&lt;/small&gt;"] --&gt; E["&lt;b&gt;(5) 자동 대조&lt;/b&gt;&lt;br/&gt;&lt;small&gt;정답과 100% 일치 시 통과&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E gray
</pre>
<ul>
<li>시험 도구: <code>tools/kpi3_scenarios.py</code> (임시 SQLite · 가짜 AI) · 결과 12/12 통과</li>
</ul>
</details>

<details>
<summary><b>4️⃣ RAG 도입 효과</b></summary>
<table>
<thead>
<tr>
<th>비교</th>
<th>LLM만</th>
<th>LLM + RAG</th>
</tr>
</thead>
<tbody>
<tr>
<td>지어낸 조항 (답 159개 중)</td>
<td>26개</td>
<td><strong>0개</strong></td>
</tr>
<tr>
<td>자료로 답할 질문 정답률</td>
<td>16%</td>
<td><strong>94%</strong></td>
</tr>
<tr>
<td>범위 외 질문 [모름] 응답</td>
<td>38%</td>
<td>74%</td>
</tr>
<tr>
<td>자료 밖 질문 오답</td>
<td>12개</td>
<td>2개</td>
</tr>
<tr>
<td>근거 표시</td>
<td>출처 없음</td>
<td>근거 번호 [n] · 규정 카드 · 출처 배지</td>
</tr>
</tbody>
</table>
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
    bar [0, 94]
</pre>
<ul>
<li>시험: 53문항 (자료 안 21 · 밖 32) × 2조건 × 3번 · 조건 가린 채 채점 후 직접 검토</li>
<li>LLM만 사용 시 예: 삭제된 「시행규칙 제21조의3」 인용 · 택시 [4시간마다 30분] 같은 없는 규정 생성</li>
</ul>
</details>

<details>
<summary><b>5️⃣ 음성 인식</b></summary>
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
    bar [64, 66, 67]
</pre>
<table>
<thead>
<tr>
<th>항목</th>
<th>내용</th>
</tr>
</thead>
<tbody>
<tr>
<td>채점</td>
<td>폰이 들은 글자와 정답 문장 비교 · 70% 이상 같으면 통과</td>
</tr>
<tr>
<td>조용한 곳</td>
<td><strong>95%</strong> (달성)</td>
</tr>
<tr>
<td>주행 소음</td>
<td><strong>67%</strong> (목표 90% 미달)</td>
</tr>
<tr>
<td>적용한 대책</td>
<td>듣는 시간 7초 ⇒ 10초 · 오류 시 다시 듣기 · 기준 80% ⇒ 70% · 덧셈 문제 제외</td>
</tr>
</tbody>
</table>
<ul>
<li>미달 영향: 깨어 있어도 인식 실패 시 퀴즈 실패 ⇒ 단계 상승 가능 · 소음 환경 추가 시험 필요</li>
</ul>
</details>

<details>
<summary><b>6️⃣ 서버 전송량</b></summary>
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
    bar [0, 180]
</pre>
<ul>
<li>측정: mock 서버 · 30분 운행</li>
<li>방식: 의심 순간 1장 + 반쯤 감은 눈 확인용 10초마다 1장</li>
<li>결과: 180장 · 8.1MB (비교 81.4MB) ⇒ <strong>90% 감소</strong></li>
</ul>
</details>

## ℹ️ 시작하기

```bash
git clone https://github.com/eunbipark0223-max/sleep_detector.git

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
flutter run
```

| 준비물 | 내용 |
| --- | --- |
| MySQL | 빈 DB `sleep_detector` (utf8mb4) · 테이블은 서버 시작 시 자동 생성 |
| 눈 판정 모델 | `eye_cnn_548.pt` · `face_landmarker.task` = 저장소 포함 |
| `google-services.json` | GitHub 미포함 · 팀 드라이브 공유 |
| 실기기 실행 | `flutter run --dart-define=API_BASE_URL=http://(PC IP):8000` (에뮬레이터 기본 `10.0.2.2:8000`) |
| 구글 로그인 | Firebase에 내 PC SHA-1 등록 (Gradle `signingReport`) |

> ML Kit · STT는 에뮬레이터에서 부정확 ⇒ 안드로이드 실기기 시험 필수 · 환경 변수 · 오류 해결은 [서버 README](https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/sleep_detector_api/README.md) · [앱 README](https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/sleep_detector_app/README.md)

## ℹ️ 프로젝트 구조

```txt
sleep_detector/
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
└── notebooks/               CNN 학습 · KPI 노트북 (Colab) · 데이터 준비 스크립트 (PC)
```

| 문서 | 내용 |
| --- | --- |
| [`sleep_detector_api/README.md`](https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/sleep_detector_api/README.md) | 실행 환경 · DB · API 명세 · 관리자 웹 · 졸음 판정 · CNN · AI · 보안 · 모듈 상세 |
| [`sleep_detector_app/README.md`](https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/sleep_detector_app/README.md) | 실행 환경 · 화면 · 단계별 경고 · 눈 판정 · 서버 통신 · 음성 · 코드 구성 |
| [`notebooks/README.md`](https://github.com/eunbipark0223-max/sleep_detector/blob/b-llm/notebooks/README.md) | CNN 학습 · 실험 · KPI 노트북 · AI-Hub 데이터 준비 · 졸음쉼터 데이터 |
| `sleep_detector_api/ml_models/README.md` | 서버 모델 파일 · 담당 · 사용 여부 |
| `sleep_detector_api/knowledge/README.md` | RAG 문서 11개 · 형식 규칙 · 이용 조건 |

> `.env` · `kaggle.json` · `google-services.json` · `uploads/` (얼굴 사진) · 팀 촬영 사진 · 학습 데이터 · 자른 눈 묶음 (`*.npz`) = 보안 · 데이터 이용 약관 (AI-Hub 데이터 재배포 금지) 문제로 GitHub 미업로드

## ℹ️ 개발 과정

### 1️⃣ 요구사항

| ID | 영역 | 기능 요구사항 | 우선 |
| --- | --- | --- | --- |
| FR-01 | 인증 | 사번 회원가입 · 로그인 | P0 |
| FR-02 | 개인화 | 출발 전 개인 눈 기준 측정 (5초) | P1 |
| FR-03 | 1차 판정 | 연속 감김 1.5초 · PERCLOS 15% · 고개 숙임 3초 | P0 |
| FR-04 | 2차 판정 | CNN + EAR 재판정 · 확실히 뜬 눈은 취소 | P0 |
| FR-05 | 단계 경고 | 10분 내 졸음 횟수 ⇒ 0 ~ 3단계 화면 · 음성 | P0 |
| FR-06 | 각성 확인 | 2단계 음성 퀴즈 · 2회 실패 시 단계 상승 | P1 |
| FR-07 | 해제 | 정차 ⇒ 15분 휴식 ⇒ 1단계 / 조치완료 ⇒ 0단계 | P0 |
| FR-08 | 예방 | 2시간 연속 운전 휴게 알림 · 미준수 기록 | P1 |
| FR-09 | 관제 | 실시간 경고 · 긴급 알림 · AI 보고서 | P0 |
| FR-10 | 부가 | 졸음쉼터 안내 · 규정 도우미 · 운행 기록 · 통계 | P2 |

- P0 필수 · P1 차별점 · P2 부가 ⇒ **전부 구현**
- 비기능 요구사항: 정확성 · 성능 · 신뢰성 · 사용성 · 효율성 ⇒ KPI 1️⃣ ~ 6️⃣으로 검증 · 보안 (사진 즉시 삭제 · JWT · 해시) · 가용성 (AI 장애 시 템플릿 대체) ⇒ 설계 반영

### 2️⃣ 주요 결정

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
    class T1,T2,T3,T4,T5,T6,T7 gray
</pre>

### 3️⃣ 브랜치 전략 · 배포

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
    class RW blue
</pre>

<details>
<summary><b>📁 협업 규칙</b></summary>
<table>
<thead>
<tr>
<th>항목</th>
<th>규칙</th>
</tr>
</thead>
<tbody>
<tr>
<td>파일 머리 주석</td>
<td>모든 파일 맨 위 = 담당 · 우선순위 (P0 필수 · P1 차별점 · P2 부가) · 하는 일 · 이름 약속</td>
</tr>
<tr>
<td>이름 약속</td>
<td>다른 파일이 부르는 함수 이름 · JSON 칸 이름 변경 금지 (서버 schema ⇔ 앱 models ⇔ 모의 서버)</td>
</tr>
<tr>
<td>담당 표기</td>
<td>주석의 A = 김세호 · B = 장수연 · C = 전지혜 · D = 권덕윤 · 팀장 = 박은비</td>
</tr>
<tr>
<td>패키지 버전</td>
<td>서버 <code>requirements.txt</code> = 실제 설치 · 실행 버전 <code>==</code> 고정 · 새 패키지는 팀장과 정한 뒤 추가</td>
</tr>
<tr>
<td>모의 서버</td>
<td><code>mock_server.py</code> = 진짜 서버와 같은 주소 · 응답 모양 ⇒ 앱은 주소만 바꿔 전환</td>
</tr>
<tr>
<td>실험</td>
<td>합격선 · 판정 규칙을 결과 보기 전 커밋 ⇒ 결과 보고 기준 변경 X</td>
</tr>
<tr>
<td>기록</td>
<td>일정 · 회의 · 결정 = Notion · 실험 숫자 = W&amp;B (사진 X) · 소통 = Slack</td>
</tr>
</tbody>
</table>
</details>

## ℹ️ 팀원

<table>
<thead>
<tr>
<th>프로필</th>
<th>이름</th>
<th>브랜치</th>
<th>담당 업무</th>
</tr>
</thead>
<tbody>
<tr>
<td><a href="https://github.com/eunbipark0223-max"><img loading="lazy" src="https://github.com/eunbipark0223-max.png" width="50"/></a></td>
<td><a href="https://github.com/eunbipark0223-max"><strong>박은비</strong></a> (PM)</td>
<td><code>main</code></td>
<td>서버 전체 흐름 (/detect ⇒ AI ⇒ Agent) · 운행 · 퀴즈 API · TTS · STT · 배포 · 병합</td>
</tr>
<tr>
<td><a href="https://github.com/ccanna95168-hash"><img loading="lazy" src="https://github.com/ccanna95168-hash.png" width="50"/></a></td>
<td><a href="https://github.com/ccanna95168-hash"><strong>김세호</strong></a></td>
<td><code>a-face</code></td>
<td>앱 ML Kit 판정 · 서버 EAR · CNN 확인 및 정확도 측정 · 졸음 단계 규칙</td>
</tr>
<tr>
<td><a href="https://github.com/syeonris72"><img loading="lazy" src="https://github.com/syeonris72.png" width="50"/></a></td>
<td><a href="https://github.com/syeonris72"><strong>장수연</strong></a></td>
<td><code>b-llm</code></td>
<td>EDA · CNN 학습 및 실험 · LLM · RAG · 규정 안내 챗봇 · 음성 퀴즈 출제 및 채점 · 졸음쉼터 지도</td>
</tr>
<tr>
<td><a href="https://github.com/jihye-jeon2"><img loading="lazy" src="https://github.com/jihye-jeon2.png" width="50"/></a></td>
<td><a href="https://github.com/jihye-jeon2"><strong>전지혜</strong></a></td>
<td><code>c-app</code></td>
<td>앱 UI/UX · 디자인 시스템 · 운행 · 경고 · 로그인 화면 · 서버 통신</td>
</tr>
<tr>
<td><a href="https://github.com/dukyoon13"><img loading="lazy" src="https://github.com/dukyoon13.png" width="50"/></a></td>
<td><a href="https://github.com/dukyoon13"><strong>권덕윤</strong></a></td>
<td><code>d-admin</code></td>
<td>DB API · 관리자 웹 · 메일 인증 · 개인정보 보호 · 앱 개발용 모의 서버</td>
</tr>
</tbody>
</table>

## ℹ️ 한계 및 향후 개선

| 영역 | 한계 | 현재 대응 | 향후 개선 |
| --- | --- | --- | --- |
| 감지 | 시선만 아래 · 선글라스 | 고개 숙임 규칙 일부 보완 · 선글라스 미해결 | 외장 IR 카메라 선택 사양 연동 |
|  | 야간 · 역광 (적외선 없음) | 야간 미검증 | 야간 · 저조도 컬러 영상 수집 후 재학습 |
|  | 정면 위주 감지 | 카메라 확인 음성 안내 | 실제 차량 거치 각도 반영 |
|  | 반쯤 감은 눈 | 10초마다 1장 서버 판정 | 뜸 · 반쯤 · 감음 3분류 학습 |
| 검증 | 실제 차량 촬영 · 시험 불가 | 팀원 실제 사진 · 영상 활용 | 실차 촬영 ⇒ 학습 ⇒ 시연 |
| 운영 | 정차 GPS 미확인 | 기사 확인 + 서버 시각 검사 | GPS 속도 0 확인 뒤 휴식 인정 |
| 음성 | 주행 소음 인식 67% | 기준 70% · 다시 듣기 · 따라 말하기만 | 소음 환경 추가 시험 · 기준 재설계 |
