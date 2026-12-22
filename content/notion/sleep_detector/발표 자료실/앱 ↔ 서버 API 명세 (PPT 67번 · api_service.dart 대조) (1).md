---
id: 8008f1a411a48250853f8100ceacfbb0
제목: 앱 ↔ 서버 API 명세 (PPT 67번 · api_service.dart 대조) (1)
아이콘: 💜
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1190
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🔌</div><div class="n-cb">
<h3>앱 ↔ 서버 API 명세 (PPT 67쪽 · <code>api_service.dart</code> 대조)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>기능</b></th><th><b>엔드포인트</b></th><th><b>앱 함수</b></th><th><b>주요 내용</b></th></tr></thead><tbody><tr><th><b>운행 시작</b></th><td>POST /drive/start</td><td><code>startDrive</code></td><td>운행 시작 (2 · 3단계 유지)</td></tr><tr><th><b>개인 기준</b></th><td>POST /drive/calibrate</td><td><code>sendCalibration</code></td><td>정면 사진 ⇒ 서버 EAR 기준</td></tr><tr><th><b>졸음 판정</b></th><td>POST /detect</td><td><code>sendDetect</code></td><td>사진 · 눈 값 · 위치 ⇒ 단계 · 음성 · 퀴즈</td></tr><tr><th><b>상태 확인</b></th><td>  • POST /drive/ping (30초)<br/>  • GET /drive/state</td><td>  • <code>sendPing</code><br/>  • <code>fetchDriveState</code></td><td>PERCLOS ⇒ 단계 · 휴게 알림 · 운전 시간</td></tr><tr><th><b>3단계 응답</b></th><td>POST /drive/wake</td><td><code>sendWake</code></td><td>[깨어 있어요] 선택 · 소요 시간(초)</td></tr><tr><th><b>음성 퀴즈</b></th><td>POST /quiz/answer</td><td><code>submitAnswer</code></td><td>음성 답 ⇒ 통과 · 다음 문제</td></tr><tr><th><b>휴식</b></th><td>  • POST /drive/rest<br/>  • POST /drive/resume</td><td>  • <code>startRest</code><br/>  • <code>resumeDrive</code></td><td>15분 · 재개 단계</td></tr><tr><th><b>운행 종료</b></th><td>  • POST /drive/end<br/>  • GET /drive/report/{id}</td><td>  • <code>endDrive</code><br/>  • <code>fetchDriveReport</code></td><td>AI 리포트</td></tr><tr><th><b>경고 목록</b></th><td>GET /events/my</td><td><code>fetchMyEvents</code></td><td>기록 · 알림 · 운행별 묶음 · MY 분석</td></tr><tr><th><b>경고 사진</b></th><td>GET /events/{id}/photo</td><td><code>fetchEventPhoto</code></td><td>AI 보고서 사진 (본인만 조회)</td></tr><tr><th><b>규정 질문</b></th><td>POST /chat</td><td><code>sendChat</code></td><td>질문 ⇒ 답변 · 근거</td></tr><tr><th><b>쉼터 거리</b></th><td>POST /rest-areas/road-distance</td><td><code>fetchRoadDistances</code></td><td>좌표 ⇒ 도로 거리 · 시간</td></tr></tbody></table></div>
<ul>
<li><b>초안 누락분 추가</b> · <code>startDrive</code> · <code>sendWake</code> · <code>fetchEventPhoto</code></li>
<li><b>로그인 · 회원가입 · 내 정보</b> · <code>lib/services/auth_service.dart</code> (/users/…)</li>
</ul></div></div>
<pre class="mermaid">flowchart LR
    subgraph BEFORE["운행 전"]
        A["/drive/start"] --&gt; B["/drive/calibrate"]
    end
    subgraph DURING["운행 중"]
        C["/detect"]
        D["/drive/ping · /drive/state"]
        E["/quiz/answer"]
        F["/drive/wake"]
        G["/drive/rest · /drive/resume"]
        H["/rest-areas/road-distance"]
    end
    subgraph AFTER["운행 후"]
        I["/drive/end"] --&gt; J["/drive/report/{id}"]
        K["/events/my · /events/{id}/photo"]
        L["/chat"]
    end
    B --&gt; C
    C --&gt; I

    classDef s fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    classDef d fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef e fill:#dcfce7,stroke:#16a34a,color:#14532d
    class A,B s
    class C,D,E,F,G,H d
    class I,J,K,L e</pre>
