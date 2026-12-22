---
id: 8208f1a411a483e3ba8b012605ad896d
제목: LLM 및 RAG 규정 안내(11.18)
아이콘: 💙
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1050
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3>결과 요약</h3>
<ul>
<li>법령 원문을 근거로 답변 ⇒ 지어낸 수치 · 조문 <b>0건</b></li>
<li>자료 밖 질문 [확인되지 않습니다] 응답 <b>4/4</b></li>
<li><b>모델</b> · gemini-3.5-flash-lite (답변) · gemini-embedding-2 (규정 검색)</li>
<li><span style="background:rgba(51,126,169,.13);">11/18 추가</span> 가까운 규정은 적용 대상을 밝혀 안내 (프롬프트 수정) · 예비 모델 · 설정값 · 1단계 템플릿 ([모델 선택 · 설계 원칙])</li>
</ul>
<pre class="mermaid">flowchart LR
    Q["사용자 질문"] --&gt; S["규정 검색&lt;br/&gt;gemini-embedding-2"]
    S --&gt; K[("knowledge/&lt;br/&gt;법령 원문 + 공식 자료")]
    K --&gt; C["근거 문단&lt;br/&gt;상위 3개 이상"]
    C --&gt; L["답변 생성&lt;br/&gt;gemini-3.5-flash-lite"]
    L --&gt; V{"답 속 수치가&lt;br/&gt;근거와 일치?"}
    V --&gt;|"예"| A["답변 + 근거 규정 카드"]
    V --&gt;|"아니오"| T["템플릿 문장으로 교체"]

    classDef io fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    classDef core fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef out fill:#dcfce7,stroke:#16a34a,color:#14532d
    class Q,K io
    class S,C,L,V core
    class A,T out</pre></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">1️⃣</div><div class="n-cb">
<h3>RAG 도입 배경</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>내용</b></th></tr></thead><tbody><tr><th><b>문제</b></th><td>LLM 단독 ⇒ 그럴듯한 규정 생성<br/>  • 존재하지 않는 「시행규칙 제21조의3」<br/>  • 택시 [4시간마다 30분]</td></tr><tr><th><b>해결</b></th><td>법령 원문에서 찾은 문단을 근거로 첨부해 답변</td></tr><tr><th><b>결과</b></th><td>지어낸 수치 · 조문 0건 · 자료 밖 질문 거부 4/4</td></tr></tbody></table></div>
<ul>
<li><b>함정 질문 통과</b> · [개인택시도 2시간마다 15분?] ⇒ 버스 · 화물 조문이지만 대상이 달라 적용하지 않음</li>
<li><b>발견 사항</b>
<ul>
<li>졸음운전을 명시한 조문 없음 ⇒ 도로교통법 제45조 (과로 · 질병 등)에 포함</li>
<li>2시간 · 15분 규정 = 화물차 · 시외버스 · 전세버스에만 해당 (시내버스 · 택시는 다름)</li>
</ul>
</li>
<li><b>첫 시험 참고</b> · 지어낸 조항 LLM 단독 5/10 vs RAG 0/10 (⚠️ 자료를 보고 질문을 만든 편향 ⇒ 참고용)</li>
<li><b>그림 계획</b> · LLM 단독 vs RAG 답변 비교 카드</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">2️⃣</div><div class="n-cb">
<h3>규정 문서 · 법령 원문 + 공식 자료</h3>
<ul>
<li><b>폴더</b> · <code>sleep_detector_api/knowledge/</code> (txt만 교체하면 색인 자동 재생성 · 재학습 불필요)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>문서</b></th></tr></thead><tbody><tr><th><b>법령</b></th><td>  • 도로교통법 제45조 · 제49조 · 제154조 · 시행령 제29조<br/>  • 화물자동차 운수사업법 시행규칙 제21조 · 제22조<br/>  • 여객자동차 운수사업법 시행규칙 제44조의6<br/>  • 교통사고처리 특례법 제3조</td></tr><tr><th><b>공식 자료</b></th><td>  • 도로교통공단 보도자료 (2025.4.11 · 졸음운전 사고 통계)<br/>  • 소방청 (2024.4.9)<br/>  • 국토교통부 졸음쉼터 (2026.8.11)</td></tr></tbody></table></div>
<ul>
<li><b>검증</b> · 국가법령정보센터 HWP와 130문단 대조 ⇒ 전부 일치</li>
<li><b>도로교통법 전체를 넣지 않은 이유</b> · 약 2천 문단 ⇒ 무료 한도 기준 색인 1시간 + 면허 · 주차 조문이 섞여 검색 정확도 저하</li>
<li><b>그림 계획</b> · 문서 구성도 (법령 / 일반 자료)</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">3️⃣</div><div class="n-cb">
<h3>검색 구축 과정의 문제와 해결</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>문제</b></th><th><b>해결</b></th><th><b>결과</b></th></tr></thead><tbody><tr><th><b>법령 · 보도자료 혼재 ⇒ 법령 순위 하락</b></th><td>문서 종류 표시 + 핵심 경로는 법령만 검색</td><td>법령 1위 4/6 ⇒ <b>6/6</b></td></tr><tr><th><b>1 · 2위 점수 차 0.02 미만</b> (12개 중 7개)</th><td>상위 3개 이상 전달</td><td>정답 누락 0</td></tr><tr><th><b>[본조신설 …] 같은 빈 문단이 상위 노출</b></th><td>호 단위 분할 + 연혁 표기 제외</td><td>5건 ⇒ <b>0건</b></td></tr><tr><th><b>자료 밖 질문도 유사도 높음</b> (0.66 vs 0.78 겹침)</th><td>점수 기준선 대신 LLM이 거부 판단</td><td>거부 4/4</td></tr><tr><th><b>[방법]의 [법] ⇒ 법령으로만 검색</b></th><td>[방법] 낱말 목록으로 제외 (11/05)</td><td>예방 · 쉼터 질문 ⇒ 일반 자료</td></tr><tr><th><b>[졸음운전 사고 처벌은?] ⇒ [확인되지 않습니다]</b></th><td>원인 = 근거에 [과로]만 존재 ⇒ 졸음 ≠ 과로로 판단해 거절 ⇒ 지시문 수정</td><td>관련 근거 안내 + [사안에 따라 다를 수 있음]</td></tr><tr><th><b>[밤새 운전] ↔ [2시간 연속 운전]을 다른 대상으로 보고 거절</b></th><td>가까운 규정은 적용 대상을 밝혀 안내 (11/18 지시문 수정)</td><td>관계없는 질문만 거절</td></tr></tbody></table></div>
<ul>
<li><b>파일</b> · <code>sleep_detector_api/services/rag_service.py</code> (규정 검색 · 라우팅)</li>
<li><b>발견 사항</b>
<ul>
<li>프롬프트 한 줄 ⇒ [안전한 거절]과 [근거 있는 답변]이 갈림</li>
<li>법률 안내는 단정 ❌ · 관련 근거 + 사안별 판단 안내 ✅</li>
</ul>
</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">4️⃣</div><div class="n-cb">
<h3>모델 선택 · 설계 원칙</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>모델</b></th><th><b>근거</b></th></tr></thead><tbody><tr><th><b>LLM (채택)</b></th><td><b>gemini-3.5-flash-lite</b></td><td>시험 호출 21회 모두 첫 시도 성공 · 대부분 1 ~ 2초</td></tr><tr><th><b>LLM (탈락)</b></th><td>gemini-3.8-flash</td><td>503 · 60초 시간 초과 반복 ⇒ 실시간 경고에 부적합</td></tr><tr><th><b>LLM (예비)</b></th><td>gemini-3.1-flash-lite</td><td>첫 모델 실패 시 자동 전환 · temperature 0.2 · reasoning_effort low (11/18 정리)</td></tr><tr><th><b>임베딩</b></th><td>gemini-embedding-001 ⇒ <b>gemini-embedding-2</b> (11/04)</td><td>  • 정답 3위 이내 16/16 유지<br/>  • 임베딩 단독 1위 14 ⇒ 15/16<br/>  • MRR 0.891 ⇒ 0.948</td></tr></tbody></table></div>
<h4>설계 원칙</h4>
<ul>
<li><b>수치와 판정은 코드가 담당</b> ⇒ 답 속 수치가 근거와 다르면 코드가 템플릿 문장으로 교체</li>
<li><b>모의 ↔ 실제 스위치</b> + 실패 시 대표 규정 3개 ⇒ API 키 없이도 앱 동작 · is_real 표시로 구분</li>
<li><b>호출 최소화</b> · 무료 한도 하루 약 20회 ⇒ 눈을 뜬 상태에서는 호출 없음 · 졸음 확정 시에만 호출</li>
<li><b>단계별 처리</b> · 1단계 (주의 · 첫 졸음) = 수치 템플릿 / 2단계 (휴식 권고)부터 LLM 호출</li>
<li><b>파일</b> · <code>sleep_detector_api/services/llm_service.py</code> (상황 요약) · <code>sleep_detector_api/services/chat_service.py</code> (규정 도우미 답변)</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">5️⃣</div><div class="n-cb">
<h3>규정 도우미 채팅 화면</h3>
<ul>
<li><b>파일</b> · <code>sleep_detector_app/lib/screens/chat_screen.dart</code> (규정 도우미 화면) · <code>sleep_detector_api/routers/chat.py</code> (채팅 API)</li>
<li>답변 아래 근거 규정 카드 (제목 · 출처 배지 · 누르면 원문)</li>
<li>AI 실패 시 [AI 답변 아님 · 규정 원문] 표시</li>
<li><b>문제 ⇒ 해결</b> · [버스는요?] 같은 이어지는 질문 ⇒ 근거 검색 실패 ⇒ 직전 질문을 붙여 검색 ⇒ 시외 · 시내버스로 나눠 답변</li>
<li><b>사용 범위</b> · 채팅 = 휴식 시간 · 운행 전 전용 (운전 중 화면 조작은 도로교통법 제49조) ⇒ 운전 중에는 음성 퀴즈만</li>
<li><b>KPI ④ 규정 검색 효과 시험</b> · <code>sleep_detector_api/tools/kpi4_rag.py</code> (LLM 단독 vs LLM + RAG) · <code>sleep_detector_api/tools/kpi4_questions.csv</code> (팀원 질문) ⇒ 결과 <span style="color:#d9730d;">(본 시험 수치 기입 예정)</span></li>
<li><b>캡처 계획</b> · 채팅 화면 (질문 ⇒ 답변 ⇒ 근거 카드)</li>
</ul></div></div>
<hr/>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🔧</div><div class="n-cb">
<h3>이어지는 질문 처리 개선 (11/09 · 커밋 623a7de · 에뮬레이터 캡처 중 발견)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>내용</b></th></tr></thead><tbody><tr><th><b>문제</b></th><td>[화물차는 몇 시간 운전하면 쉬어야 해?] 다음 [졸음운전으로 사고 나면 처벌은?] ⇒ <b>[제공된 자료에서 확인되지 않습니다]</b> · 근거도 휴게 조문만 표시</td></tr><tr><th><b>원인</b></th><td>[버스는요?] 같은 이어지는 질문을 위해 <b>모든 질문</b>에 직전 질문을 붙여 검색 ⇒ 단독으로 완결된 질문까지 앞 질문(휴게)에 끌려감</td></tr><tr><th><b>해결</b></th><td>짧은 질문 (8글자 이하) · [그럼 / 그건 …]으로 시작하는 질문에만 직전 질문 결합</td></tr><tr><th><b>결과</b></th><td>  • 처벌 질문 ⇒ 도로교통법 제154조 · 교통사고처리 특례법 제3조 근거 + [사안에 따라 다름]<br/>  • [버스는요?] ⇒ 시외 · 전세버스 2시간 15분 유지</td></tr></tbody></table></div>
<ul>
<li><b>발견 사항</b> · 질문을 하나씩 시험할 때는 드러나지 않는 문제 ⇒ 실제 화면에서 이어서 질문해야 확인 가능</li>
<li><b>파일</b> · <code>sleep_detector_api/services/chat_service.py</code> (_is_follow_up · _search_query)</li>
</ul>
<h4>캡처 (에뮬레이터 Pixel 7 · 로컬 서버 · gemini-3.5-flash-lite · 11/09)</h4>
<div class="n-cols"><div class="n-col"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/8208f1a411a483e3ba8b012605ad896d_1.png"/><figcaption class="n-cap">화물차 휴게 질문 — 2시간 · 15분 + 근거 규정 카드</figcaption></figure></div><div class="n-col"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/8208f1a411a483e3ba8b012605ad896d_2.png"/><figcaption class="n-cap">고치기 전 — 처벌 질문에 '확인되지 않습니다' · 휴게 조문만</figcaption></figure></div><div class="n-col"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/8208f1a411a483e3ba8b012605ad896d_3.png"/><figcaption class="n-cap">고친 뒤 — 제154조 · 교통사고처리 특례법 근거</figcaption></figure></div></div></div></div>
<hr/>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">💬</div><div class="n-cb">
<h3>일상어 질문 · 자료에 없는 대상 (11/18 · b-llm 커밋 d646b7c · 1caf869 · 팀장 점검)</h3>
<ul>
<li><b>문제</b> · [버스 기사 몇 시간 쉬어?] 같은 일상어 ⇒ 법령 낱말이 없어 일반 자료로 검색 ⇒ 거절</li>
</ul>
<h4>1️⃣ 해결</h4>
<ul>
<li>검색어에만 법령 낱말 보강 (QUERY_WORDS · 버스 기사 ⇒ 여객자동차 운수종사자) · AI에는 원래 질문 전달</li>
<li>검색 결과에 법령이 없으면 법령만 재검색해 맨 앞에 배치 (<code>rag_service.search_by_text</code> doc_type)</li>
<li>지시문 [다른 대상이면 적용 X] ⇒ 가까운 규정은 적용 대상을 밝혀 안내 · 전혀 관계없는 질문만 거절</li>
<li>자료에 없는 대상 (택시 · 오토바이) ⇒ [택시 규정은 제가 가진 자료에 없어요] + 질문 가능 범위 (화물차 · 시외버스 · 전세버스) 안내 · 근거 카드 숨김</li>
<li>대기 시간 20초 (보고서 5초와 별도 · 팀장 11/18) · 휴식 화면 [관련 규정 보기] (2단계 [규정 보기] ⇒ 휴식 화면)</li>
</ul>
<h4>2️⃣ 결과</h4>
<ul>
<li>일상어 질문 10개 × 3회 정답률 <b>67% ⇒ </b><span style="background:rgba(68,131,97,.14);"><b>97%</b></span> (30회 중 1회 AI 거절)</li>
<li><b>파일</b> · <code>sleep_detector_api/tools/kpi4_rag.py</code> (daily · daily-compare)</li>
</ul>
<h4>3️⃣ 참고</h4>
<ul>
<li>⚠️ b-llm 브랜치 · main 병합 전 (팀장 병합 대기)</li>
<li><b>PPT</b> · 틀 60쪽 · 테마본 58쪽 「음성 퀴즈 · 규정 도우미 · 11/16 ~ 18 변경 사항」 · 프롬프트 설계 = 틀 58쪽 · 테마본 56쪽</li>
</ul></div></div>
