---
id: 8208f1a411a483e3ba8b012605ad896d
제목: LLM 및 RAG 규정 안내(11.18)
아이콘: 💙
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1060
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3>결과</h3>
<ul>
<li>법령 원문 근거로 답 ⇒ 지어낸 숫자 · 조문 <b>0건</b></li>
<li>자료 밖 질문 "확인되지 않습니다" <b>4/4</b></li>
<li>모델: gemini-3.5-flash-lite (답변) · gemini-embedding-2 (규정 검색)</li>
<li><span style="background:rgba(51,126,169,.13);">11/18 추가</span> 가까운 규정은 적용 대상 밝혀 안내 (프롬프트 수정) · 예비 모델 · 설정값 · 1단계 템플릿 (15번)</li>
</ul></div></div>
<h3>12. 왜 RAG가 필요한가</h3>
<ul>
<li>[문제] LLM만 → 그럴듯한 규정 지어냄 (예: 없는 「시행규칙 제21조의3」 · 택시 "4시간마다 30분")</li>
<li>[해결] 법령 원문에서 찾은 문단을 근거로 붙여 답</li>
<li>[결과] 지어낸 숫자 · 조문 0건 · 자료 밖 질문 거부 4/4</li>
<li>함정 질문 통과: "개인택시도 2시간마다 15분?" → 버스 · 화물 조문이지만 대상이 달라 적용 안 함</li>
<li>[알아낸 점] 졸음운전을 이름으로 적은 조문 없음 ⇒ 도로교통법 제45조 (과로 · 질병 등) 안에 포함</li>
<li>[알아낸 점] 2시간 · 15분 = 화물차 · 시외 · 전세버스만 (시내버스 · 택시는 다름)</li>
<li>첫 시험 참고: 지어낸 조항 LLM만 5/10 vs RAG 0/10 (⚠️ 질문을 자료 보고 만든 편향 → 참고만)</li>
<li>그림 → Claude: LLM만 vs RAG 답 비교 카드</li>
</ul>
<h3>13. 규정 문서 — 법령 원문 + 공식 자료</h3>
<ul>
<li>폴더: <code>sleep_detector_api/knowledge/</code> (txt만 바꾸면 색인 자동 재생성 · 재학습 없음)</li>
<li>법령: 도로교통법 제45조 · 제49조 · 제154조 · 시행령 제29조 / 화물자동차 운수사업법 시행규칙 제21조 · 제22조 / 여객자동차 운수사업법 시행규칙 제44조의6 / 교통사고처리 특례법 제3조</li>
<li>공식 자료: 도로교통공단 보도자료 (2025.4.11 · 졸음운전 사고 통계) · 소방청 (2024.4.9) · 국토교통부 졸음쉼터 (2026.8.11)</li>
<li>국가법령정보센터 HWP로 130문단 대조 → 전부 일치</li>
<li>도로교통법 전체 안 넣은 이유: 약 2천 문단 → 무료 한도로 색인 1시간 + 면허 · 주차 조문이 섞여 검색 흐려짐</li>
<li>그림 → Claude: 문서 구성도 (법령 / 일반 자료)</li>
</ul>
<h3>14. 검색 만들면서 부딪힌 문제 → 해결</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>문제</th><th>해결</th><th>결과</th></tr></thead><tbody><tr><td>법령 · 보도자료 섞임 → 법령 밀림</td><td>문서 종류 표시 + 핵심 경로는 법령만</td><td>법령 1위 4/6 → <b>6/6</b></td></tr><tr><td>1 · 2위 점수 차 0.02 미만 (12개 중 7개)</td><td>상위 3개 이상 전달</td><td>정답 누락 0</td></tr><tr><td>"[본조신설 …]" 같은 빈 문단 상위</td><td>호 단위 자르기 + 연혁 표기 제외</td><td>5건 → <b>0건</b></td></tr><tr><td>자료 밖 질문도 유사도 높음 (0.66 vs 0.78 겹침)</td><td>점수 기준선 대신 LLM이 거부 판단</td><td>거부 4/4</td></tr><tr><td>'방법'의 '법' → 법령으로만 검색</td><td>방법 낱말 목록으로 제외 (11/05)</td><td>예방 · 쉼터 질문 → 일반 자료</td></tr><tr><td>"졸음운전 사고 처벌은?" → "확인되지 않습니다"</td><td>원인: 근거엔 '과로'만 → 졸음 ≠ 과로로 보고 거절 → 지시문 수정</td><td>관련 근거 안내 + "사안에 따라 다를 수 있음"</td></tr><tr><td>'밤새 운전' ↔ '2시간 연속 운전' 을 다른 대상으로 보고 거절</td><td>가까운 규정은 적용 대상 밝혀 안내 (11/18 지시문 수정)</td><td>관계없는 질문만 거절</td></tr></tbody></table></div>
<ul>
<li>파일: <code>sleep_detector_api/services/rag_service.py</code> (규정 검색 · 라우팅)</li>
<li>[알아낸 점] 프롬프트 한 줄 ⇒ '안전한 거절' vs '근거 있는 답'을 가름</li>
<li>[알아낸 점] 법률 안내는 단정 ❌ · 관련 근거 + 사안별 ✅</li>
</ul>
<h3>15. 모델 선택 · 설계 원칙</h3>
<ul>
<li>LLM: <b>gemini-3.5-flash-lite</b> → 시험 호출 21회 모두 첫 시도 성공 · 대부분 1 ~ 2초</li>
<li>탈락: gemini-3.8-flash → 503 · 60초 시간 초과 반복 ⇒ 실시간 경고에 부적합</li>
<li>예비: gemini-3.1-flash-lite (첫 모델 실패 시 자동 전환) · 설정 temperature 0.2 · reasoning_effort low (11/18 정리)</li>
<li>임베딩: gemini-embedding-001 → <b>gemini-embedding-2</b> (11/04) → 정답 3위 이내 16/16 유지 · 임베딩만 1위 14 → 15/16 · MRR 0.891 → 0.948</li>
<li>"프롬프트는 부탁, 코드는 보증" ⇒ 답 속 숫자가 근거와 다르면 코드가 템플릿 문장으로 교체</li>
<li>가짜 ↔ 진짜 스위치 + 실패하면 대표 규정 3개 ⇒ API 키 없어도 앱 동작 · is_real 표시로 구분</li>
<li>무료 한도 하루 약 20회 ⇒ 눈 뜬 상태에선 호출 안 함 · 졸음 확정 때만 · 1단계 (첫 졸음) 는 숫자 템플릿 · 2단계부터 LLM 호출</li>
<li>파일: <code>sleep_detector_api/services/llm_service.py</code> (상황 요약) · <code>sleep_detector_api/services/chat_service.py</code> (규정 도우미 답변)</li>
</ul>
<h3>16. 규정 도우미 채팅 화면</h3>
<ul>
<li>파일: <code>sleep_detector_app/lib/screens/chat_screen.dart</code> (규정 도우미 화면) · <code>sleep_detector_api/routers/chat.py</code> (채팅 API)</li>
<li>답 아래 근거 규정 카드 (제목 · 출처 배지 · 누르면 원문)</li>
<li>AI 실패 → "AI 답변 아님 — 규정 원문" 표시</li>
<li>[문제 → 해결] "버스는요?" 같은 이어지는 질문 → 근거 못 찾음 → 직전 질문 붙여 검색 → 시외 · 시내버스 나눠 답함</li>
<li>채팅 = 쉬는 시간 · 운행 전용 (운전 중 화면 조작은 도로교통법 제49조) ⇒ 운전 중엔 음성 퀴즈만</li>
<li>KPI ④ 규정 검색 효과 시험: <code>sleep_detector_api/tools/kpi4_rag.py</code> (LLM만 vs LLM + RAG) · <code>sleep_detector_api/tools/kpi4_questions.csv</code> (팀원 질문) → 결과: <span style="color:#d9730d;">(본 시험 돌렸으면 숫자)</span></li>
<li>캡처 → Claude: 채팅 화면 (질문 → 답 → 근거 카드)</li>
</ul>
<hr/>
<h3>16-2. 이어지는 질문 처리 고침 (11/09 · 커밋 623a7de · 에뮬레이터 캡처 중 발견)</h3>
<ul>
<li>[문제] "화물차는 몇 시간 운전하면 쉬어야 해?" 다음 "졸음운전으로 사고 나면 처벌은?" → <b>"제공된 자료에서 확인되지 않습니다"</b> · 근거도 휴게 조문만</li>
<li>[원인] "버스는요?" 같은 이어지는 질문을 위해 <b>모든 질문</b>에 직전 질문을 붙여 검색 → 혼자서도 완전한 질문까지 앞 질문(휴게)에 끌려감</li>
<li>[해결] 짧은 질문 (8글자 이하) · "그럼 / 그건 …" 으로 시작하는 질문만 직전 질문을 붙임</li>
<li>[결과] 처벌 질문 → 도로교통법 제154조 · 교통사고처리 특례법 제3조 근거 + "사안에 따라 다름" / "버스는요?" → 시외 · 전세버스 2시간 15분 그대로</li>
<li>[알아낸 점] 한 질문씩 시험할 땐 안 보이는 문제 → 실제 화면에서 이어서 물어봐야 보임</li>
<li>파일: <code>sleep_detector_api/services/chat_service.py</code> (_is_follow_up · _search_query)</li>
</ul>
<h4>캡처 (에뮬레이터 Pixel 7 · 로컬 서버 · gemini-3.5-flash-lite · 11/09)</h4>
<div class="n-cols"><div class="n-col"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/8208f1a411a483e3ba8b012605ad896d_1.png"/><figcaption class="n-cap">화물차 휴게 질문 — 2시간 · 15분 + 근거 규정 카드</figcaption></figure></div><div class="n-col"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/8208f1a411a483e3ba8b012605ad896d_2.png"/><figcaption class="n-cap">고치기 전 — 처벌 질문에 '확인되지 않습니다' · 휴게 조문만</figcaption></figure></div><div class="n-col"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/8208f1a411a483e3ba8b012605ad896d_3.png"/><figcaption class="n-cap">고친 뒤 — 제154조 · 교통사고처리 특례법 근거</figcaption></figure></div></div>
<hr/>
<h3>16-3. 일상어 질문 · 자료에 없는 대상 (11/18 · b-llm 커밋 d646b7c · 1caf869 · 팀장 점검)</h3>
<ul>
<li>[문제] "버스 기사 몇 시간 쉬어?" 같은 일상어 → 법령 낱말이 없어 검색이 일반 자료로 · 거절</li>
<li>[해결] 검색어에만 법령 낱말 덧붙이기 (QUERY_WORDS · 버스 기사 → 여객자동차 운수종사자) · AI 에는 원래 질문</li>
<li>[해결] 검색 결과에 법령이 없으면 법령만 다시 찾아 맨 앞에 (<code>rag_service.search_by_text</code> doc_type)</li>
<li>[해결] 지시문: "다른 대상이면 적용 X" → 가까운 규정은 적용 대상을 밝혀 안내 · 전혀 관계없는 질문만 거절</li>
<li>자료에 없는 대상 (택시 · 오토바이) → "택시 규정은 제가 가진 자료에 없어요" + 물어볼 수 있는 범위 (화물차 · 시외버스 · 전세버스) · 근거 카드 숨김</li>
<li>기다리는 시간 20초 (보고서 5초와 따로 · 팀장 11/18) · 휴식 화면 [관련 규정 보기] (2단계 [규정 보기] → 휴식 화면)</li>
<li>[결과] 일상어 질문 10개 × 3번 정답 <b>67% → </b><span style="background:rgba(68,131,97,.14);"><b>97%</b></span> (30번 중 1번 AI 거절) · 파일 <code>sleep_detector_api/tools/kpi4_rag.py</code> (daily · daily-compare)</li>
<li>⚠️ b-llm 브랜치 · main 합치기 전 (팀장 merge 대기)</li>
<li>PPT: 틀 60쪽 · 테마본 58쪽 「음성 퀴즈 · 규정 도우미 — 11/16~18 바뀐 점」 · 프롬프트 설계 = 틀 58쪽 · 테마본 56쪽</li>
</ul>
