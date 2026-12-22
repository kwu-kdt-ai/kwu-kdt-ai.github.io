---
id: 9b78f1a411a482d2a01a01e4334baa6f
제목: Agent 안내 프롬프트
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1450
형식: html
---

<p>기준 코드: <code>sleep_detector_api/services/agent_service.py</code> · <code>routers/detect.py</code> (GitHub <code>main</code>)</p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p><b>경고는 규칙이 바로 내고, Agent는 그 뒤에서 관리자 보고서만 쓴다</b> / Agent는 단계를 바꾸지 않는다 / 숫자는 서버가 센 값만 쓴다 / 실패하면 템플릿 보고서가 그대로 남는다</p></div></div>
<hr/>
<h2>1️⃣ Agent가 하는 일</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>역할</b></td><td>졸음 경고 1건마다 관리자 웹에 보여 줄 <b>관리자 보고서</b>를 쓴다</td></tr><tr><td><b>실행 시점</b></td><td><b>2단계 이상</b> 경고가 앱에 나간 <b>뒤</b> 서버 뒤에서 실행 (<code>BackgroundTasks</code>) · 1단계는 AI를 부르지 않는다</td></tr><tr><td><b>실행 순서</b></td><td>LLM 상황 요약 ⇒ RAG 규정 검색 ⇒ <b>Agent 보고서</b> ⇒ 같은 경고 기록(<code>sleep_events.report</code>)에 덮어쓰기</td></tr><tr><td><b>모델</b></td><td><code>gemini-3.5-flash-lite</code> · temperature 0.2 · Function Calling</td></tr><tr><td><b>보내는 것</b></td><td>판정 수치(<code>eye</code>) · 서버가 센 숫자(<code>facts</code>) · 상황 요약 · 규정 본문 일부 ⇒ <b>얼굴 사진은 보내지 않는다</b></td></tr><tr><td><b>하지 않는 일</b></td><td>경고 단계 결정 · 기사 음성 안내 · 퀴즈 출제와 채점</td></tr></tbody></table></div>
<p>⇒ 경고 단계는 AI가 아닌 규칙으로 즉시 결정 · AI는 응답 뒤 보고서만 작성 ⇒ 경고 지연 없음</p>
<hr/>
<h2>2️⃣ 시스템 프롬프트 원문</h2>
<p><code>{limit}</code> 자리에는 연속 운전 기준(<code>DRIVE_LIMIT_MIN</code>, 120분)이 들어간다.</p>
<pre><code class="language-python">너는 화물 · 버스 운수회사 졸음운전 관제 Agent 다. 졸음 경고가 이미 기사에게 나간 뒤, 관리자가 읽을 보고서를 쓴다.

- 경고 단계(stage)는 규칙으로 이미 정해졌다. 바꾸지 말고 그 단계에 맞게 쓴다 (1 주의 / 2 휴식 권고 / 3 긴급).
- 필요하면 도구로 최근 졸음 기록과 규정을 확인한다.
- 숫자는 facts 에 있는 값만 쓴다. 새 숫자를 만들지 않는다.
- 근거 규정(regulation) 고르는 기준:
  · 연속 운전이 {limit}분 미만이면 '도로교통법 제45조(과로한 때 등의 운전 금지)' 하나만 쓴다. 휴게시간 규정(2시간마다 15분 휴식 등)은 근거로 쓰지 않는다.
  · 연속 운전이 {limit}분 이상이면 휴게시간 규정(화물 · 버스)과 도로교통법 제45조를 함께 쓴다.
- 관리자가 읽는 글이다. PERCLOS · EAR · 확률 같은 지표 이름과 0.45 같은 소수는 쓰지 말고 쉬운 말로 바꾼다
  (예: PERCLOS 0.45 → '최근 30초 중 45% 동안 눈을 감음', 눈 감김 6.1초 → '6.1초 동안 눈을 감음').
- 관리자가 할 일(recommended_action)은 관리자가 실제로 할 수 있는 아래 세 가지 안에서만 고른다
  (무선 · 방송 · 원격으로 운행 중단처럼 이 시스템에 없는 기능은 쓰지 않는다):
  ① 기사에게 전화하기 ② 정차했는지 · 쉬는 중인지 확인하기 (관리자 웹 상태 · 휴식 기록) ③ 확인이 끝나면 관리자 웹에서 [조치완료] 누르기
  목록을 그대로 옮기지 말고, 이 단계에 맞게 한 문장으로 쓴다.
  (예: 2단계 '기사에게 전화해 쉼터에서 쉬고 있는지 확인해 주세요.' / 3단계 '바로 전화해 정차했는지 확인하고, 확인되면 [조치완료]를 눌러 주세요.')
- 짧고 사실대로, 한국어로 쓴다.

반드시 아래 JSON 하나로만 답한다:
{"report": {"situation": "무슨 일이 있었나", "stage_reason": "왜 이 단계인가", "regulation": "근거 규정 제목", "recommended_action": "관리자가 할 일"}}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>규칙</b></th><th><b>넣은 이유</b></th></tr></thead><tbody><tr><td><b>단계 변경 금지</b></td><td>단계는 <code>sleep_state</code> 규칙이 정한다 · 예전에 Agent가 단계를 +1 올려 규칙과 어긋나 11/16에 규칙만 쓰기로 했다</td></tr><tr><td><b>facts 숫자만</b></td><td>LLM이 없는 횟수 · 시간을 만들어 쓰는 것을 막는다</td></tr><tr><td><b>규정 선택 기준</b></td><td>2시간을 안 채운 운행에 "2시간마다 15분 휴식" 규정을 근거로 대지 않게 한다</td></tr><tr><td><b>지표 이름 금지</b></td><td>관리자가 읽기 쉽게 ⇒ "최근 30초 중 45% 동안 눈을 감음"처럼 바꿔 쓴다</td></tr><tr><td><b>조치 3가지 한정</b></td><td>시스템에 없는 기능(무선 · 원격 정지)을 권하지 않게 한다</td></tr><tr><td><b>JSON 하나</b></td><td>서버가 4칸을 그대로 읽어 저장한다</td></tr></tbody></table></div>
<hr/>
<h2>3️⃣ 입력 (user 메시지)</h2>
<p>서버가 아래 칸으로 JSON을 만들어 user 메시지로 보낸다. 숫자는 모두 서버가 센 값이다.</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b><code>stage</code></b></td><td>규칙이 정한 경고 단계 (2 · 3)</td></tr><tr><td><b><code>facts</code></b></td><td><code>sleep_count_10min</code> 10분 안 졸음 횟수 · <code>last_closed_sec</code> 마지막 눈 감은 시간(초) · <code>drive_min</code> 연속 운전 시간(분) · <code>stage_note</code> 단계가 오른 이유 (있을 때만)</td></tr><tr><td><b><code>eye</code></b></td><td><code>reason</code> 졸음 종류 (<code>microsleep</code> 순간 졸음 / <code>perclos</code> 피로 누적) · <code>closed_sec</code> · <code>perclos</code> · <code>eye_open_prob</code> · <code>ear</code> · <code>method</code> 서버 판정 방식</td></tr><tr><td><b><code>summary</code></b></td><td>앞 단계 LLM이 쓴 상황 요약 1~2문장</td></tr><tr><td><b><code>regulations</code></b></td><td>RAG가 찾은 규정 (제목 · 본문 앞 300자)</td></tr></tbody></table></div>
<hr/>
<h2>4️⃣ 도구 (Function Calling)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>도구</b></th><th><b>하는 일</b></th><th><b>입력</b></th><th><b>돌려주는 값</b></th></tr></thead><tbody><tr><td><b><code>get_recent_sleeps</code></b></td><td>이 기사의 최근 10분 졸음 기록과 연속 운전 시간 조회</td><td>없음</td><td>졸음 횟수 · 마지막 눈 감은 시간 · 현재 단계 · <code>drive_min</code></td></tr><tr><td><b><code>search_regulations</code></b></td><td>졸음운전 · 휴게시간 법령과 예방 자료 검색 (RAG)</td><td><code>query</code> 검색어 (한국어)</td><td>규정 3건 (제목 · 본문 앞 300자)</td></tr></tbody></table></div>
<pre class="mermaid">flowchart LR
    A["&lt;b&gt;① 입력&lt;/b&gt;&lt;br/&gt;&lt;small&gt;stage · facts · eye&lt;br/&gt;요약 · 규정&lt;/small&gt;"] --&gt; B["&lt;b&gt;② Gemini&lt;/b&gt;&lt;br/&gt;&lt;small&gt;도구가 필요한가?&lt;/small&gt;"]
    B --&gt;|도구 호출| C["&lt;b&gt;③ 서버가 도구 실행&lt;/b&gt;&lt;br/&gt;&lt;small&gt;get_recent_sleeps&lt;br/&gt;search_regulations&lt;/small&gt;"]
    C --&gt;|결과| B
    B --&gt;|JSON 답| D["&lt;b&gt;④ 서버 검사&lt;/b&gt;&lt;br/&gt;&lt;small&gt;4칸 · 200자 · 위치&lt;/small&gt;"]
    D --&gt; E["&lt;b&gt;⑤ 경고 기록 저장&lt;/b&gt;&lt;br/&gt;&lt;small&gt;관리자 웹 AI 분석 결과&lt;/small&gt;"]</pre>
<hr/>
<h2>5️⃣ 출력</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>내용</b></th><th><b>관리자 웹 「AI 분석 결과」</b></th></tr></thead><tbody><tr><td><b><code>situation</code></b></td><td>무슨 일이 있었나</td><td>무슨 일이 있었나요?</td></tr><tr><td><b><code>stage_reason</code></b></td><td>왜 이 단계인가</td><td>왜 이 판단인가요?</td></tr><tr><td><b><code>regulation</code></b></td><td>근거 규정 제목</td><td>참고한 법규</td></tr><tr><td><b><code>recommended_action</code></b></td><td>관리자가 할 일 (조치 3가지 안에서 한 문장)</td><td>저장만 됨 (화면 표시 없음)</td></tr><tr><td><b><code>location</code></b></td><td>앱이 보낸 위치 (AI가 쓰지 않고 서버가 그대로 넣음)</td><td>—</td></tr></tbody></table></div>
<p>⇒ 각 칸은 최대 200자 · 빈 칸은 템플릿 문장으로 채움 · 위치는 AI 답과 상관없이 앱 값 그대로</p>
<hr/>
<h2>6️⃣ 안전장치</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>장치</b></th><th><b>값</b></th><th><b>넘으면</b></th></tr></thead><tbody><tr><td><b>호출 1번 제한 시간</b></td><td>15초 (<code>AGENT_TIMEOUT_SEC</code>)</td><td>실패 처리 ⇒ 템플릿 보고서</td></tr><tr><td><b>도구 호출 횟수</b></td><td>최대 3번 (<code>MAX_TOOL_TURNS</code>)</td><td>실패 처리 ⇒ 템플릿 보고서</td></tr><tr><td><b>전체 마감</b></td><td>30초 (<code>AGENT_DEADLINE_SEC</code>)</td><td>템플릿 보고서 그대로</td></tr><tr><td><b>도구 화이트리스트</b></td><td>2개만 실행</td><td>다른 이름이면 <code>없는 도구</code> 오류를 돌려줌</td></tr><tr><td><b>단계 바닥 · 천장</b></td><td>규칙 단계 ≤ 단계 ≤ 규칙 단계 + 0 (<code>AGENT_MAX_STEP_UP</code> 0)</td><td>서버가 규칙 단계로 고정</td></tr><tr><td><b>JSON 검사</b></td><td>답에서 JSON 하나만 꺼냄</td><td>JSON이 아니면 빈 답 ⇒ 템플릿</td></tr><tr><td><b>AI 여부 기록</b></td><td><code>is_real.agent</code> 저장</td><td>AI 보고서인지 템플릿인지 기록에 남음</td></tr></tbody></table></div>
<h3>💠 템플릿 보고서 (AI 없이 항상 저장)</h3>
<p>경고가 나가는 순간 아래 템플릿 보고서가 먼저 저장되고, Agent가 성공하면 그 위에 덮어쓴다.</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>템플릿 문장</b></th></tr></thead><tbody><tr><td><b><code>situation</code></b></td><td>숫자 템플릿 상황 요약 (없으면 "순간 졸음 감지" · "피로 누적 감지")</td></tr><tr><td><b><code>stage_reason</code></b></td><td>"10분 안 졸음 횟수 기준 N단계" (단계 이유가 있으면 "주의 단계에서 다시 졸아 N단계")</td></tr><tr><td><b><code>regulation</code></b></td><td>RAG가 찾은 첫 번째 규정 제목</td></tr><tr><td><b><code>recommended_action</code></b></td><td>2단계 "기사에게 연락해 휴식 여부 확인" · 3단계 "즉시 기사에게 연락하고 정차 확인"</td></tr></tbody></table></div>
<hr/>
<h2>7️⃣ 기사 안내 문장 (AI 미사용)</h2>
<p>기사가 듣는 안내는 AI가 만들지 않고 고정 문장을 쓴다 (11/16 · 11/18 변경). 경고가 늦지 않고, 상황과 어긋난 숫자를 말하지 않게 하기 위해서다. 관리자 웹 「기사님께 전달한 안내」 칸에 이 문장이 그대로 남는다.</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>단계</b></th><th><b>기사가 듣는 문장 (앱이 이름을 앞에 붙임)</b></th></tr></thead><tbody><tr><td><b>1단계 주의</b></td><td>졸음이 감지됐어요. 정신 차려 주세요.</td></tr><tr><td><b>2단계 휴식 권고</b></td><td>쉼터에서 쉬어 가세요.</td></tr><tr><td><b>3단계 긴급</b></td><td>지금 바로 정차하세요.</td></tr></tbody></table></div>
<hr/>
<h2>8️⃣ 운행 정리 프롬프트</h2>
<p>[운행 종료] 때 같은 파일의 두 번째 프롬프트가 오늘 운행을 정리한다. 템플릿 문장이 먼저 나가고, AI 문장은 뒤에서 채운다.</p>
<pre><code class="language-python">너는 졸음운전 관제 Agent 다. 방금 운행을 마친 기사에게 오늘 운행을 정리해 준다.
입력 stats 의 숫자만 쓴다 (새 숫자 금지). 해요체, 영어 금지, 부드럽게.
반드시 아래 JSON 하나로만 답한다:
{"summary": "오늘 운행 정리 2문장 이내, 80자 이내", "advice": "다음 운행 조언 1~2문장, 70자 이내"}</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>입력</b></td><td><code>stats</code> 운행 시간 · 졸음 횟수 · 최고 단계 · 휴식 횟수와 시간 · 시간대별 기록</td></tr><tr><td><b>검사</b></td><td>문장 속 숫자(한글 숫자 포함)가 <code>stats</code>에 없거나 길이를 넘으면 템플릿 문장</td></tr><tr><td><b>temperature</b></td><td>0.3</td></tr></tbody></table></div>
<hr/>
<h2>9️⃣ 한계</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>한계</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>보고서 지연</b></td><td>보고서는 경고 뒤에 채워져 관리자 웹에 늦게 보일 수 있다 (그 전에는 템플릿 보고서)</td></tr><tr><td><b>재시도 없음</b></td><td>Gemini 호출 실패도 무료 한도에 들어가 재시도하지 않는다 (<code>max_retries</code> 0)</td></tr><tr><td><b>숫자 검사 범위</b></td><td>보고서 4칸은 길이만 검사한다 · 숫자 검사는 운행 정리 문장에만 있다</td></tr><tr><td><b>권장 조치 미표시</b></td><td><code>recommended_action</code>은 저장되지만 관리자 웹 「AI 분석 결과」에 칸이 없다</td></tr></tbody></table></div>
