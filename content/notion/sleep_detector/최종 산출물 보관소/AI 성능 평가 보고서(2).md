---
id: 3698f1a411a4830fbf2581efe16635ae
제목: AI 성능 평가 보고서(2)
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1920
형식: html
---

<p>기준 코드: 서버 <code>chat_service.py</code>, <code>agent_service.py</code>, <code>llm_service.py</code>, <code>rag_service.py</code> / 시험 도구 <code>tools/kpi4_rag.py</code> (GitHub <code>main</code>)</p>
<div class="n-callout" style="background:rgba(68,131,97,.14);"><div class="n-ci">✅</div><div class="n-cb"><p><b>핵심 요약</b></p>
<ul>
<li><b>평가 대상</b>: LLM 규정 챗봇, Agent 관리자 보고서, Agent 기사 보고서, RAG 규정 검색</li>
<li><b>결과</b>: 지어낸 조항 26 → 0, 정답률 16% → 94%, 검색 3위 이내 16/16</li>
<li><b>KPI 4 (요구사항 NFR-04) 달성</b></li>
</ul></div></div>
<h2>1⃣ 평가 대상과 방법</h2>
<h3>1-1. 평가 대상</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>AI</b></th><th><b>하는 일</b></th><th><b>측정 방법</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td><b>LLM</b></td><td>규정 챗봇</td><td>기사 질문에 찾은 규정 안에서만 답</td><td>팀원 질문 53개 × 2조건 × 3번 (KPI 4)</td><td>정답률 16% → 94%, 지어낸 조항 26 → 0</td></tr><tr><td><b>Agent</b></td><td>관리자 보고서</td><td>경고 뒤 상황 요약 → 졸음 기록과 규정을 스스로 찾아 보고서 4칸 작성 (2단계부터)</td><td>정답률 미측정, 숫자 대조, 시간 제한</td><td>미측정 (안전장치 3-1)</td></tr><tr><td></td><td>기사 보고서</td><td>운행 종료 때 오늘 운행 요약 및 다음 운행 조언</td><td>정답률 미측정, 숫자 대조</td><td>미측정 (안전장치 3-2)</td></tr><tr><td><b>RAG</b></td><td>규정 검색</td><td>법령 8개와 공식 자료 3건에서 맞는 조문 찾기</td><td>검색 시험 질문 16개</td><td>정답 3위 이내 16/16, MRR 0.948</td></tr></tbody></table></div>
<ul>
<li>모두 같은 LLM 사용, 프롬프트와 입력만 다름</li>
</ul>
<h3>1-2. 공통 모델</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>사용 모델</b></td><td><code>gemini-3.5-flash-lite</code>. 실패하면 예비 <code>gemini-3.1-flash-lite</code>로 자동 전환</td></tr><tr><td><b>temperature</b></td><td>0.2 (규정 챗봇, 관리자 보고서) / 0.3 (기사 보고서)</td></tr><tr><td><b>응답 안정성</b></td><td>시험 호출 21회 모두 첫 시도 성공, 대부분 1~2초</td></tr><tr><td><b>탈락 모델</b></td><td><code>gemini-3.8-flash</code>: 503 오류와 60초 시간 초과가 반복되어 실시간 경고 서비스에 부적합</td></tr><tr><td><b>시간 제한</b></td><td>규정 챗봇 20초, 상황 요약 5초, Agent 호출 1번 15초 (전체 30초) ⇒ 늦으면 템플릿 문장</td></tr><tr><td><b>호출 줄이기</b></td><td>무료 한도 하루 약 20회 ⇒ 1단계(첫 졸음)는 LLM을 부르지 않고 숫자 템플릿만, 2단계부터 호출</td></tr><tr><td><b>임베딩 (RAG)</b></td><td><code>gemini-embedding-2</code>, Chroma</td></tr></tbody></table></div>
<details class="n-toggle"><summary><h3>1-3. 용어와 지표</h3></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th><b>용어</b></th><th><b>뜻</b></th></tr></thead><tbody><tr><td><b>LLM</b></td><td>글을 쓰는 AI (구글 Gemini)</td></tr><tr><td><b>Agent</b></td><td>AI가 필요한 도구(졸음 기록 조회, 규정 검색)를 스스로 골라 쓰며 일을 끝내는 방식</td></tr><tr><td><b>RAG</b></td><td>법령 원문을 먼저 찾아, 찾은 문단을 근거로만 답하게 하는 방식</td></tr><tr><td><b>템플릿 문장</b></td><td>AI 없이 숫자만 채워 넣는 고정 문장. AI가 실패하거나 틀리면 이 문장 사용</td></tr><tr><td><b>정답률</b></td><td>정해 둔 기준으로 맞게 답한 비율 (조건을 가리고 채점)</td></tr><tr><td><b>지어낸 조항</b></td><td>존재하지 않는 법령 및 조항을 근거로 든 답 (국가법령정보센터로 확인)</td></tr><tr><td><b>모름 비율</b></td><td>자료에 없는 질문에 "확인되지 않습니다"로 답한 비율. 자료 밖 질문에는 안전한 답</td></tr><tr><td><b>정답 3위 이내</b></td><td>정답 문단이 검색 결과 상위 3개 안에 든 비율</td></tr><tr><td><b>MRR</b></td><td>정답 순위의 역수 평균 (1위 = 1, 2위 = 0.5). 1에 가까울수록 정답이 상위에 위치</td></tr><tr><td><b>사람 표기</b></td><td>a 김세호 팀원, b 장수연 팀원, c 전지혜 팀원, d 권덕윤 팀원, t 박은비 팀장</td></tr></tbody></table></div></div></details>
<hr/>
<h2>2⃣ LLM 규정 챗봇 (KPI 4 본 시험, 11/19)</h2>
<h3>2-1. 시험 방법</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>질문</b></td><td>팀원 질문 53개. 자료로 답할 질문 21개, 자료에 없는 질문 32개 (택시, 오토바이, 벌점 등)</td></tr><tr><td><b>조건 2개</b></td><td>LLM만 vs LLM + RAG (앱과 같은 경로). 같은 모델, 같은 온도, 같은 지시문으로, 차이는 근거 문서 유무 하나뿐</td></tr><tr><td><b>반복</b></td><td>질문마다 조건별 3번 → 답 318개 (53 × 2 × 3). 같은 질문도 답이 달라질 수 있기 때문</td></tr><tr><td><b>채점</b></td><td>조건을 가린 채 1차 채점 (내용이 맞으면 정답) → 직접 검토. 끝난 뒤 조건 확인</td></tr><tr><td><b>실제 AI 답</b></td><td>318개 모두 실제 AI 답 (대체 템플릿 답 0개)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>판정</b></th><th><b>기준</b></th></tr></thead><tbody><tr><td><b>정답</b></td><td>내용이 법령 및 자료와 맞음. 자료에 없는 질문을 실제 법으로 맞게 답해도 정답</td></tr><tr><td><b>부분</b></td><td>맞는 내용이지만 빠진 것이 있거나 근거 조항이 틀림</td></tr><tr><td><b>오답</b></td><td>틀린 사실, 위험한 안내</td></tr><tr><td><b>모름</b></td><td>"자료에 없어요" 등 답하지 않음</td></tr></tbody></table></div>
<ul>
<li><b>질문을 팀원이 작성한 이유</b>: 첫 시험(10개, 지어낸 조항 LLM만 5/10 vs RAG 0/10)은 자료를 보고 질문을 만들어 RAG에 유리했음. 본 시험은 팀원이 자료를 보지 않고 "기사라면 물어볼 질문"을 작성하도록 해 재측정</li>
</ul>
<h3>2-2. 결과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>LLM만</b></th><th><b>LLM + RAG</b></th></tr></thead><tbody><tr><td><b>자료로 답할 질문 정답 (63개)</b></td><td>10 (16%)</td><td><b>59 (94%)</b></td></tr><tr><td><b>자료로 답할 질문 부분 / 오답</b></td><td>31 / 15</td><td>1 / 0</td></tr><tr><td><b>자료로 답할 질문 모름</b></td><td>7</td><td>3</td></tr><tr><td><b>지어낸 조항 (전체 159개)</b></td><td>26 (16%)</td><td><b>0 (0%)</b></td></tr><tr><td><b>자료에 없는 질문 모름 (96개)</b></td><td>36 (38%)</td><td><b>71 (74%)</b></td></tr><tr><td><b>자료에 없는 질문 오답</b></td><td>12</td><td>2</td></tr></tbody></table></div>
<p>⇒ <b>KPI 4 (요구사항 NFR-04) 달성</b>: 지어낸 조항 <b>26개 → 0개</b>, 자료로 답할 질문 정답률 <b>16% → 94%</b></p>
<ul>
<li>LLM만 쓴 답은 그럴듯한 조항 번호를 지어냄. 예: 2019년에 삭제된 「화물자동차 운수사업법 시행규칙 제21조의3」, 도로교통법 제49조 제1항에 없는 호, 택시 "4시간마다 30분"</li>
<li>LLM + RAG는 함정 질문 ("개인택시도 2시간마다 15분?")에 속지 않음</li>
<li>근거 표시: LLM만은 출처가 없어 확인 불가, LLM + RAG는 근거 번호 [n], 규정 카드, 출처 배지로 원문 제시</li>
<li>RAG 오답 2개는 모두 자료에 없는 질문. 졸음쉼터 간격을 자료에 없는 숫자로 답했고, 쉼터가 멀 때 고속도로 갓길 정차를 안내 (고속도로 갓길 정차는 금지)</li>
</ul>
<h3>2-3. 일상어 질문 (11/18)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>수정 전</b></th><th><b>수정 후</b></th></tr></thead><tbody><tr><td><b>1차: 일상어 질문 10개 × 3번 정답</b></td><td>20/30 (66.7%)</td><td><b>29/30 (96.7%)</b></td></tr><tr><td><b>2차: 12개 × 3번 정답 (택시 처벌, 회사 가는 길 추가)</b></td><td>32/36 (88.9%)</td><td><b>35/36 (97.2%)</b></td></tr><tr><td><b>택시 처벌 질문</b></td><td>0/3</td><td><b>3/3</b></td></tr></tbody></table></div>
<ul>
<li><b>문제</b>: "버스 기사 몇 시간 쉬어?" 같은 말에는 법령 낱말이 없어 검색이 일반 자료로 향하고 답을 거절</li>
<li><b>해결</b>: 검색어에만 법령 낱말을 덧붙이고 (예: 버스 기사 → 여객자동차 운수종사자), 검색 결과에 법령이 없으면 법령만 다시 찾아 맨 앞에 배치. AI에는 원래 질문을 그대로 전달</li>
<li>자료에 없는 대상(택시, 오토바이)은 "택시 규정은 제가 가진 자료에 없어요"와 물어볼 수 있는 범위(화물차, 시외버스, 전세버스) 안내</li>
<li>KPI 4 본 시험과 다른 질문이며, 정해 둔 규칙으로 <b>자동 채점</b>. 남은 1번은 AI가 답을 거절한 경우</li>
</ul>
<h3>2-4. 수정한 문제</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>문제</b></th><th><b>해결</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td><b>"졸음운전 사고 처벌은?" → 근거에 '과로'만 있어 5/5 거절</b></td><td>처벌 질문 안내 규칙 1문장 추가</td><td>제154조 및 특례법 근거 + "사안에 따라 다를 수 있음"</td></tr><tr><td><b>'밤새 운전'과 '2시간 연속 운전'을 다른 대상으로 보고 거절</b></td><td>가까운 규정은 적용 대상을 밝혀 안내</td><td>전혀 관계없는 질문만 거절</td></tr><tr><td><b>이어지는 질문이 앞 질문에 끌려감</b></td><td>짧은 질문(8글자 이하)이나 "그럼", "그건"으로 시작하는 질문에만 직전 질문을 붙여 검색</td><td>처벌 질문 → 제154조 및 특례법 / "버스는요?" → 시외, 전세버스 2시간 15분</td></tr></tbody></table></div>
<h3>2-5. 안전장치</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>위험 요소</b></th><th><b>코드 안전장치</b></th><th><b>실패 시</b></th></tr></thead><tbody><tr><td><b>근거에 없는 숫자를 씀</b></td><td>답 속 숫자를 질문 및 근거 문단과 대조</td><td>기본 문장으로 교체</td></tr><tr><td><b>AI 답이 늦거나 실패함</b></td><td>20초 제한</td><td>검색한 규정 원문 4건과 [규정 원문으로 안내] 표시</td></tr><tr><td><b>자료에 없는 주제</b></td><td>근거 문단 안에서만 답하게 함</td><td>"제가 가진 자료에 없어요" 안내</td></tr></tbody></table></div>
<hr/>
<h2>3⃣ Agent 관리자 보고서 및 기사 보고서</h2>
<ul>
<li>두 보고서의 정답률은 <b>미측정</b></li>
<li>대신 AI가 틀리거나 늦어도 틀린 내용이 전달되지 않도록 코드로 차단</li>
<li>둘 다 경고가 나간 <b>뒤에</b> 글만 채우므로 경고 속도와 단계에는 영향 없음</li>
</ul>
<h3>3-1. 관리자 보고서</h3>
<pre class="mermaid">flowchart LR
  A["상황 요약 (LLM)"] --&gt; B["규정 검색 (RAG)"]
  B --&gt; C["Agent&lt;br/&gt;졸음 기록과 규정을 찾아 보고서 작성"]</pre>
<p>그림 3-1. 관리자 보고서 작성 흐름</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>위험 요소</b></th><th><b>코드 안전장치</b></th><th><b>실패 시</b></th></tr></thead><tbody><tr><td><b>상황 요약이 판정 숫자를 바꾸거나 새 숫자를 지어냄</b></td><td>답 속 숫자를 판정 숫자(<code>facts</code>)와 대조</td><td>숫자 템플릿 문장 (<code>is_real = false</code>)</td></tr><tr><td><b>원인 및 건강을 추측함, 영어 지표 이름을 씀</b></td><td>프롬프트에서 금지, 쉬운 말로 바꾸는 예시 (PERCLOS 0.45 → "최근 30초 중 45% 동안 눈을 감음")</td><td>—</td></tr><tr><td><b>경고 단계를 바꿈</b></td><td>단계는 규칙(<code>sleep_state</code>)만 정함 (11/16부터)</td><td>—</td></tr><tr><td><b>없는 규정을 댐</b></td><td>규정은 RAG 검색 결과 안에서만 고름 (연속 운전 기준 미만이면 도로교통법 제45조만)</td><td>—</td></tr><tr><td><b>오래 걸림</b></td><td>상황 요약 5초, Agent 호출 1번 15초, 전체 30초 제한</td><td>템플릿 보고서 그대로</td></tr><tr><td><b>관리자 조치를 지어냄</b></td><td>정해 둔 3가지 (기사에게 전화, 정차 및 휴식 확인, 조치완료) 안에서만</td><td>—</td></tr></tbody></table></div>
<h3>3-2. 기사 보고서 (운행 종료)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>위험 요소</b></th><th><b>코드 안전장치</b></th><th><b>실패 시</b></th></tr></thead><tbody><tr><td><b>오늘 운행 숫자를 바꿈</b></td><td>서버가 센 숫자(<code>stats</code>)만 사용, 새 숫자 금지</td><td>템플릿 문장</td></tr><tr><td><b>너무 길어짐</b></td><td>요약 80자, 조언 70자 제한</td><td>템플릿 문장</td></tr><tr><td><b>기다리게 함</b></td><td>템플릿 문장을 먼저 보여 주고, AI 문장이 오면 교체</td><td>—</td></tr></tbody></table></div>
<p>⇒ Agent의 <b>글 품질</b>은 미측정이나, <b>틀린 숫자, 틀린 단계, 늦은 경고</b>는 코드로 차단</p>
<hr/>
<h2>4⃣ RAG 규정 검색</h2>
<h3>4-1. 자료 검토</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>검토 결과</b></th></tr></thead><tbody><tr><td><b>RAG 문서</b></td><td>도로교통법, 화물 및 여객 시행규칙, 특례법 등 법령 8조 + 공식 자료 3건</td></tr><tr><td><b>원문 대조</b></td><td>국가법령정보센터 원문과 130문단 대조, 모두 일치</td></tr><tr><td><b>졸음운전 처벌 근거</b></td><td>명시 조문 없음 ⇒ 도로교통법 제45조 (과로, 질병 등), 제154조, 교통사고처리 특례법</td></tr><tr><td><b>2시간마다 15분 휴게 대상</b></td><td>화물차, 시외, 전세버스 한정 (시내버스 및 택시는 별도 기준)</td></tr></tbody></table></div>
<h3>4-2. 임베딩 모델 비교 (11/04)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>지표</b></th><th><b><code>gemini-embedding-001</code></b></th><th><b><code>gemini-embedding-2</code></b><b> (채택)</b></th></tr></thead><tbody><tr><td><b>정답 3위 이내</b></td><td>16/16</td><td><b>16/16</b></td></tr><tr><td><b>임베딩만으로 1위</b></td><td>14/16</td><td><b>15/16</b></td></tr><tr><td><b>MRR</b></td><td>0.891</td><td><b>0.948</b></td></tr></tbody></table></div>
<ul>
<li>임베딩만으로 1위 비율: 0.875 → 0.938</li>
</ul>
<h3>4-3. 검색 문제와 결과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>문제</b></th><th><b>해결</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td><b>법령과 보도자료가 섞여 법령 순위가 밀림</b></td><td>문서 종류 표시, 핵심 경로는 법령만 검색</td><td>법령 1위 4/6 → <b>6/6</b></td></tr><tr><td><b>1, 2위 점수 차가 0.02 미만 (12개 중 7개)</b></td><td>상위 3개 이상을 LLM에 전달</td><td>정답 누락 <b>0</b></td></tr><tr><td><b>"[본조신설 …]" 같은 빈 문단이 상위에 나옴</b></td><td>호 단위로 자르고 연혁 표기 제외</td><td>5건 → <b>0건</b></td></tr><tr><td><b>자료 밖 질문도 유사도가 높음 (0.66 vs 0.78 겹침)</b></td><td>점수 기준선 대신 LLM이 거절 판단</td><td>자료 밖 질문 거절 <b>4/4</b></td></tr></tbody></table></div>
<p>⇒ 정답을 <b>3개 안에</b> 넣고 LLM이 근거 안에서만 답하도록 해 지어낸 조항 0 유지</p>
<hr/>
<h2>5⃣ 한계</h2>
<ul>
<li>Agent 관리자 보고서 및 기사 보고서의 글 품질은 <b>미측정</b>. 숫자 대조와 템플릿으로 틀린 숫자가 나가는 것만 차단</li>
<li>KPI 4는 1차 채점 후 1명이 검토, 교차 채점은 미실시. "부분"과 "정답" 사이가 애매한 답은 LLM만 쪽에 다수</li>
<li>규정 검색 시험 질문 16개, 일상어 질문 10개와 12개로 적은 편</li>
<li>범칙금 및 과태료 금액은 원본 표가 빠져 자료에 없음. 해당 질문에는 "확인되지 않습니다"로 답변</li>
<li>자료 밖 질문에서 RAG도 오답 2개 발생, 일반 상식으로 답하는 경우를 완전히 막지는 못함</li>
</ul>
