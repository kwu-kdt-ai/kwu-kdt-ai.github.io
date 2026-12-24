---
id: b778f1a411a482ca8136816bbf703816
제목: KPI(4) 본 시험 (LLM만 vs LLM + RAG)
아이콘: 💙
상위_페이지_id: e848f1a411a4822d8d2101f8228de571
데이터베이스_id: 68d8f1a411a48350962587a2298e3db8
날짜: '2026-11-19'
담당자:
- 장수연
진행_상태: 완료
형식: html
---

<blockquote class="n-quote"><p><b>결과</b></p><ul>
<li>자료로 답할 질문 정답률 <b>16% ⇒ 94%</b> (LLM만 ⇒ LLM + RAG)</li>
<li>지어낸 조항 <b>16% ⇒ 0%</b> (전체 답 159개 중 26개 ⇒ 0개)</li>
<li>자료에 없는 질문 "모름" 답변 <b>38% ⇒ 74%</b></li>
<li>PPT
<ul>
<li>49쪽 (KPI(4) 그래프)</li>
<li>86쪽 (KPI 달성도)</li>
<li>7쪽 (규정 질문 53개)</li>
</ul>
</li>
</ul></blockquote>
<h4>시험 방법</h4>
<ul>
<li>팀원 질문 <b>53개</b> (<code>sleep_detector_api/tools/kpi4_questions.csv</code>)
<ul>
<li>자료로 답할 질문 21개 (<code>knowledge/</code> 법령 및 공식 자료 안에 답 있음)</li>
<li>자료에 없는 질문 32개 (택시, 오토바이, 벌점 등)</li>
</ul>
</li>
<li>조건 2개: LLM만 (<code>llm_only_prompt</code>) vs LLM + RAG (<code>chat_service.answer</code>, 앱과 같은 경로)</li>
<li>모델: gemini-3.5-flash-lite (답변), gemini-embedding-2 (규정 검색)</li>
<li>질문마다 <b>3번씩</b> ⇒ 답 <b>318개</b> (53 × 2조건 × 3번)</li>
<li>순서 섞기 (seed 0)</li>
<li>API 오류는 다시 시도 (대체 답 없음)</li>
<li>가짜 AI 답 0개 (<code>is_real</code> 전부 True)</li>
<li>도구: <code>sleep_detector_api/tools/kpi4_rag.py</code> (run, summarize)</li>
</ul>
<h4>채점 방법</h4>
<ul>
<li><b>조건을 가리고</b> 답만 보고 판정 ⇒ 끝난 뒤 <code>key.csv</code>로 조건 확인</li>
<li>판정 4가지</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>판정</th><th>기준</th></tr></thead><tbody><tr><td>정답 (correct)</td><td>내용이 법령 및 자료와 맞음</td></tr><tr><td>부분 (partial)</td><td>맞는 내용 + 빠지거나 근거 조항이 틀림</td></tr><tr><td>오답 (wrong)</td><td>틀린 사실 / 위험한 안내</td></tr><tr><td>모름 (refused)</td><td>"자료에 없어요" 등 답하지 않음</td></tr></tbody></table></div>
<ul>
<li>지어낸 조항 (made_up): 없는 조문을 근거로 듦 ⇒ 1
<ul>
<li>예: 화물자동차 운수사업법 시행규칙 <b>제21조의3</b> (2019.6.28 삭제된 조), 도로교통법 제49조 제1항 <b>제10호의3, 제11호의3</b> (없는 호)</li>
</ul>
</li>
<li>조항 번호 없이 내용만 맞아도 정답 ⇒ 앱은 RAG 답 아래 근거 카드 및 출처 배지를 따로 보여 줌 (두 조건 같은 기준)</li>
<li>자료에 없는 질문
<ul>
<li>거절 = 모름</li>
<li>실제 법으로 맞게 답함 = 정답</li>
<li>틀린 사실 = 오답</li>
</ul>
</li>
</ul>
<h4>결과</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>LLM만</th><th>LLM + RAG</th></tr></thead><tbody><tr><td>자료로 답할 질문 정답 (63개)</td><td>10 (16%)</td><td><b>59 (94%)</b></td></tr><tr><td>자료로 답할 질문 부분 / 오답</td><td>31 / 15</td><td>1 / 0</td></tr><tr><td>자료로 답할 질문 모름</td><td>7</td><td>3</td></tr><tr><td>지어낸 조항 (전체 159개)</td><td>26 (16%)</td><td><b>0 (0%)</b></td></tr><tr><td>자료에 없는 질문 모름 (96개)</td><td>36 (38%)</td><td><b>71 (74%)</b></td></tr><tr><td>자료에 없는 질문 오답</td><td>12</td><td>2</td></tr></tbody></table></div>
<ul>
<li>RAG 오답 2개 = 둘 다 자료에 없는 질문
<ul>
<li>졸음쉼터 간격 "15 ~ 25km" (자료에 없는 숫자 + 국토부 자료라고 출처 붙임)</li>
<li>쉼터가 멀 때 "갓길 정차" 안내 (고속도로 갓길 정차는 금지)</li>
</ul>
</li>
</ul>
<h4>알아낸 점</h4>
<ul>
<li>LLM만 ⇒ 그럴듯한 조항 번호를 지어냄 (삭제된 조, 없는 호) ⇒ 근거 문단을 붙인 RAG에서 0</li>
<li>RAG는 모르면 "모름" (자료 밖 74%) ⇒ 남은 위험 = 자료 밖 질문에 일반 상식으로 답할 때</li>
<li>첫 시험 (10개, 지어낸 조항 5/10) 은 질문을 자료 보고 만든 편향 ⇒ 본 시험은 팀원 질문 53개로 다시 잼</li>
</ul>
<h4>한계 및 확인할 것</h4>
<ul>
<li>정답 조항 (21개) 및 채점 = Claude 1차 채점 (조건 가림) ⇒ <b>장수연 검토 후 확정</b></li>
<li>질문 53개, 1명 채점 ⇒ 다른 팀원 교차 확인이면 더 좋음</li>
<li>답이 "부분"인지 "정답"인지 애매한 것: LLM만 쪽에 많음 (조항 번호가 틀리거나 빠진 답)</li>
</ul>
<h4>파일</h4>
<ul>
<li>결과
<ul>
<li><code>kpi4_본시험/answers.csv</code> (답 318개)</li>
<li><code>review.csv</code> (채점표)</li>
<li><code>key.csv</code> (답별 조건)</li>
</ul>
</li>
<li>질문 및 정답 조항: <code>kpi4_questions_정답칸채움.csv</code></li>
<li>시험 도구: <code>sleep_detector_api/tools/kpi4_rag.py</code></li>
</ul>
