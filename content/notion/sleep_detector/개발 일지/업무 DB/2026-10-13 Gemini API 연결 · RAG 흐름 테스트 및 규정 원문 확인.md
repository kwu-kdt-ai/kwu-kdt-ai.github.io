---
id: 5818f1a411a4837a8356011342e5ceb2
제목: Gemini API 연결 · RAG 흐름 테스트 및 규정 원문 확인
아이콘: 💙
상위_페이지_id: e848f1a411a4822d8d2101f8228de571
데이터베이스_id: 68d8f1a411a48350962587a2298e3db8
날짜: '2026-10-13'
담당자:
- 장수연
진행_상태: 완료
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">✅</div><div class="n-cb">
<h3>작업 내용 요약</h3>
<ul>
<li>Gemini API 키 · 채팅 · 임베딩 연결 확인 ⇒ 통과 (채팅은 서버 혼잡으로 지연)</li>
<li>실제 규정 문서 9개 임베딩 검색 ⇒ 정답 문서 3위 이내 <span style="background:rgba(68,131,97,.14);"><b>12 / 12</b></span></li>
<li>RAG 전체 흐름 9문항 ⇒ 1차 7 / 9, 호 단위 분할 · 지시문 수정 후 실패 2문항 해결, 지어낸 답 <span style="background:rgba(68,131,97,.14);"><b>0건</b></span></li>
<li>검색 문제 4개 해결 (<code>test_rag_v3.py</code>) · 규정 원문 확인 (<a href="http://law.go.kr/">law.go.kr</a>) · 따라 말하기 문장 10개</li>
<li>10.14 결정: 기본 채팅 <code>gemini-3.5-flash-lite</code>, 임베딩 <code>gemini-embedding-001</code> (3072차원)</li>
</ul></div></div>
<div class="n-tabs"><div class="n-tabbar"><button class="on">[API] 연결 테스트</button><button class="">[RAG] 검색 품질</button><button class="">[RAG] 전체 흐름</button><button class="">[RAG 문제 해결] 자료 혼재</button><button class="">[RAG 문제 해결] 점수 차</button><button class="">[RAG 문제 해결] 빈 문단</button><button class="">[RAG 문제 해결] 유사도 분포</button><button class="">[자료] 규정 원문</button><button class="">[퀴즈] 따라 말하기</button><button class="">[화면] 페이지 예시</button><button class="">[기타] 결정 · 남은 일</button></div><div class="n-tab on"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>API 키 정상</li>
<li>채팅 · 임베딩 모두 오류 없이 통과 및 호출 가능
<div class="n-tw"><table class="n-table"><tbody><tr><th><b><code>gemini-3.8-flash</code></b></th><td>호출 가능, 단 무료 등급 하루 20회 한도로 개발 · 시연 제약</td></tr><tr><th><b>대체 채팅 모델</b></th><td><code>gemini-3.5-flash-lite</code>, <code>gemini-3.1-flash-lite</code> 정상 응답</td></tr><tr><th><b><code>gemini-2.5-flash</code></b></th><td>이 키로 사용 불가</td></tr></tbody></table></div>
</li>
<li>단, 채팅은 Google 서버 혼잡으로 <span style="background:rgba(212,76,71,.13);"><b>응답 지연</b></span> (1회 실행 3분 이상)</li>
</ul></div></div>
<h3>목적</h3>
<ul>
<li>발급받은 Gemini API 키 정상 동작 확인</li>
<li>졸음 상황 요약용 채팅 모델 호출 가능 여부 확인</li>
<li>규정 검색(RAG)용 임베딩 모델 호출 및 검색 품질 확인</li>
</ul>
<h3>환경</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>작업 위치</td><td><code>D:\scratch</code> (팀 저장소와 무관한 임시 폴더)</td></tr><tr><td>Python</td><td>3.11.9, 가상환경 <code>D:\scratch\.venv</code></td></tr><tr><td>라이브러리</td><td>openai 3.29.0, numpy 2.4.6</td></tr><tr><td>호출 방식</td><td>OpenAI SDK + Gemini 의 OpenAI 호환 엔드포인트</td></tr><tr><td>base_url</td><td><code>https://generativelanguage.googleapis.com/v1beta/openai/</code></td></tr><tr><td>API 키</td><td>Windows 사용자 환경변수 <code>GEMINI_API_KEY</code> (코드 · 로그 · 채팅에 노출 X)</td></tr></tbody></table></div>
<h3>채팅 (<code>test_chat.py</code>)</h3>
<ul>
<li>모델 <code>gemini-3.8-flash</code></li>
<li>reasoning_effort low, temperature 0.2</li>
<li>관리자용 한두 문장 요약, 추측 금지, 숫자만 근거하도록</li>
<li>EAR 0.13 · 2초 연속 감김 · PERCLOS 33% · 10분 안 두 번째 졸음</li>
<li><span style="background:rgba(68,131,97,.14);"><b>판정  </b></span><span style="background:rgba(68,131,97,.14);"><b>통과</b></span><b> </b>(모델 교체 없이 성공)</li>
<li>사용 가능 모델 62개, <code>gemini-3.8-flash</code> 포함</li>
</ul>
<h3>채팅 출력</h3>
<p><b>EAR 0.13 수치와 함께 2초 연속 눈 감김이 발생했으며, PERCLOS 33%로 10분 이내에 두 번째 졸음이 감지되었습니다.</b></p>
<p>⇒ 입력 숫자 4개 전부 반영, 추측 표현 없음</p>
<h3>임베딩 (<code>test_embed.py</code>)</h3>
<ul>
<li>모델 <code>gemini-embedding-001</code>, 3072차원</li>
<li>코사인 유사도, 질의 [졸음운전 휴게시간 규정]</li>
<li>테스트 문장 4개(법령 원문 X, 임의 작성)</li>
<li><span style="background:rgba(68,131,97,.14);"><b>판정  </b></span><span style="background:rgba(68,131,97,.14);"><b>통과</b></span><b> </b>(즉시 응답, 기대한 문장 1위)</li>
<li>소규모(문서 4개) 확인 주의</li>
</ul>
<h3>임베딩 순위</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>순위</b></th><th><b>유사도</b></th><th><b>문장</b></th></tr></thead><tbody><tr><td>1</td><td><b>0.866</b></td><td>운수종사자는 2시간 연속 운전 후 15분 이상 휴게시간을 가져야 한다</td></tr><tr><td>2</td><td>0.831</td><td>졸음쉼터에서는 차량을 세우고 충분히 휴식을 취한다</td></tr><tr><td>3</td><td>0.739</td><td>과로·질병·약물의 영향으로 정상적으로 운전하지 못할 우려가 있는 상태에서 운전하여서는 아니 된다</td></tr><tr><td>4</td><td>0.676</td><td>운전 중 휴대전화를 사용해서는 아니 된다</td></tr></tbody></table></div>
<ul>
<li>졸음 · 휴식 문장 상위, 무관한 휴대전화 문장 최하위 ⇒ 의미 기반 검색 <span style="background:rgba(68,131,97,.14);"><b>정상</b></span></li>
</ul>
<hr/>
<h3>발견된 문제점</h3>
<ul>
<li>응답 지연
<p>스크립트 1회 실행 3분 이상 = Google 서버 일시 혼잡, SDK 자동 재시도 끝에 성공</p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델</b></th><th><b>재시도 끄고 호출했을 때</b></th></tr></thead><tbody><tr><td><code>gemini-3.8-flash</code>, <code>gemini-3.5-flash</code>, <code>gemini-flash-latest</code></td><td><span style="background:rgba(212,76,71,.13);"><b>503 UNAVAILABLE</b></span> (높은 수요)</td></tr><tr><td><code>gemini-3.8-flash</code>, <code>gemini-3.7-flash</code></td><td><span style="background:rgba(212,76,71,.13);"><b>요청 시간 초과</b></span> (45 ~ 60초 제한)</td></tr><tr><td><code>gemini-2.5-flash</code></td><td><span style="background:rgba(212,76,71,.13);"><b>404 NOT_FOUND</b></span> (신규 사용자 사용 불가)</td></tr></tbody></table></div>
<ul>
<li>이 시점 429 미발생 → 이후 RAG 테스트 중 <code>gemini-3.8-flash</code> 하루 20회 한도 소진</li>
<li>응답 코드 ⇒ 503 = 서버 과부하로 지금 처리 불가, 404 = 요청한 모델을 찾을 수 없음, 429 = 허용된 요청 횟수(한도) 초과</li>
</ul>
</li>
</ul></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>실제 규정 문서 9개 대상 검색 (<code>test_embed_kb.py</code>), 오류 · 지연 없음</li>
<li>정답 파일 3위 이내: 파일 단위 <b>12 / 12</b>, 문단 단위 <b>12 / 12</b></li>
<li>발견된 문제 4개 → 「[RAG] 문제 1 ~ 4」 탭에서 해결</li>
</ul></div></div>
<h3>설정</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>값</b></th></tr></thead><tbody><tr><td>대상</td><td><code>knowledge_draft</code> 의 .txt 9개 (법령 원문 6, 예방 자료 요약본 3)</td></tr><tr><td>모델</td><td><code>gemini-embedding-001</code> (3072차원), 코사인 유사도</td></tr><tr><td>검색 단위</td><td>파일 전체를 문서 1개로 (9개)</td></tr><tr><td></td><td>빈 줄 기준 분할 + 문단 앞 <code>[법령명 조항]</code> 표지 (53개)</td></tr><tr><td>질의</td><td>사용자가 물어볼 법한 자연어 질문 12개</td></tr><tr><td>판정 기준</td><td>질의별 미리 정한 정답 파일의 3위 이내 여부</td></tr></tbody></table></div>
<h3>결과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>검색 단위</b></th><th><b>1위 적중</b></th><th><b>3위 이내 적중</b></th></tr></thead><tbody><tr><td>파일 단위 (9개)</td><td>12 / 12</td><td><b>12 / 12</b></td></tr><tr><td>문단 단위 (53개)</td><td>11 / 12</td><td><b>12 / 12</b></td></tr></tbody></table></div>
<ul>
<li>1위 적중 = 질의 12개 중 검색 결과 1번째가 미리 정한 정답 파일인 질의 수</li>
<li>3위 이내 적중 = 정답 파일이 검색 결과 3번째 안에 들어온 질의 수</li>
</ul>
<details class="n-toggle"><summary><b>질의 기준 검색 단위별 1위</b></summary><div class="n-tb"><p><span style="background:rgba(212,76,71,.13);"><b>📢 파일명 (유사도) 또는 문단명 (유사도) 형식으로 작성</b></span></p>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th><b>질의</b></th><th><b>파일 단위 1위</b></th><th><b>문단 단위 1위</b></th></tr></thead><tbody><tr><th><b>1</b></th><td>졸음운전 휴게시간 규정</td><td>여객 시행규칙 제44조의6 (0.761)</td><td><span style="background:rgba(203,145,47,.15);"><b>도로교통공단 보도자료 예방수칙 (0.797)</b></span>, 정답 2위</td></tr><tr><th><b>2</b></th><td>화물차 운전자는 몇 시간 운전하면 쉬어야 하나</td><td>화물 제21조 제23호 (0.751)</td><td>화물 제22조 제6호 (0.774)</td></tr><tr><th><b>3</b></th><td>시외버스 기사 2시간 연속 운전 시 휴식시간</td><td>여객 제44조의6 (0.792)</td><td>여객 제44조의6 제3항 제2호 (0.814)</td></tr><tr><th><b>4</b></th><td>시내버스 1회 운행 종료 후 휴식시간</td><td>여객 제44조의6 (0.770)</td><td>여객 제44조의6 (0.798)</td></tr><tr><th><b>5</b></th><td>연장운행이 허용되는 사유</td><td>화물 제21조 제23호 (0.645)</td><td>여객 제44조의6 제3항 제2호 (0.715)</td></tr><tr><th><b>6</b></th><td>운전 중 휴대전화 사용 허용 예외</td><td>도로교통법 제49조 (0.721)</td><td>제49조 제10호 (0.796)</td></tr><tr><th><b>7</b></th><td>핸즈프리 장치는 운전 중에 써도 되나</td><td>시행령 제29조 (0.737)</td><td>제49조 제10호 (0.761)</td></tr><tr><th><b>8</b></th><td>운전 중 내비게이션 화면을 봐도 되나</td><td>도로교통법 제49조 (0.716)</td><td>제49조 제11호 지리안내 영상 (0.784)</td></tr><tr><th><b>9</b></th><td>피곤하거나 약을 먹은 상태 운전 금지 근거</td><td>도로교통법 제45조 (0.732)</td><td>제45조 제1항 (0.732)</td></tr><tr><th><b>10</b></th><td>졸음운전 사고 치사율 통계</td><td>정책브리핑 소방청 (0.783)</td><td>정책브리핑 소방청 (0.806)</td></tr><tr><th><b>11</b></th><td>졸음 예방을 위한 환기 주기</td><td>도로교통공단 보도자료 (0.730)</td><td>정책브리핑 소방청 (0.772)</td></tr><tr><th><b>12</b></th><td>졸음쉼터 찾는 법 · 이용법</td><td>정책브리핑 국토교통부 (0.834)</td><td>정책브리핑 국토교통부 (0.845)</td></tr></tbody></table></div></div></details>
<hr/>
<div class="n-cols"><div class="n-col"><h3><span style="background:rgba(68,131,97,.14);">잘 된 점</span></h3>
<ul>
<li><b>원문에 없는 일상 표현의 의미 연결</b>
<ul>
<li>[핸즈프리] → 시행령 제29조 [손으로 잡지 아니하고도 … 장치]</li>
<li>[내비게이션] → 제49조 제11호 [지리안내 영상]</li>
<li>[피곤하거나 약을 먹은] → 제45조 [과로, 질병 또는 약물]</li>
</ul>
</li>
<li><b>화물과 여객 구분 정확</b> ⇒ [화물차] → 화물, [시외 · 시내버스] → 여객</li>
<li><b>문단 단위 검색</b> ⇒ 호 · 목 단위까지 도달</li>
</ul></div><div class="n-col"><h3><span style="background:rgba(212,76,71,.13);">문제점</span></h3>
<ul>
<li><b>법령 · 일반 자료 혼재</b> ⇒ 1번 질의 문단 단위 1위 = 보도자료</li>
<li><b>근소한 점수 차</b> ⇒ 0.761 대 0.759, 0.783 대 0.773</li>
<li><b>빈 문단 노출</b> ⇒ [본조신설 …] 같은 연혁 문단이 2 ~ 3위</li>
<li><b>높은 유사도 분포</b> ⇒ 무관한 문서도 0.62 ~ 0.70</li>
</ul></div></div>
<h3>고려사항</h3>
<ul>
<li>벡터 저장소 설계 시 임베딩 차원 3072 반영</li>
<li>문서에 [법령/일반 자료] 구분 메타데이터, 규정 질의는 법령만 검색하는 필터</li>
<li>연혁 표기만 있는 문단 제외 또는 앞 문단에 병합</li>
<li>상위 1개가 아닌 3개 정도를 채팅 모델에 전달</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>문서 9개 · 질의 12개 소규모, 통계적 의미 부족</li>
<li>질의 · 정답 기준 직접 작성, 일부 질의는 정답 파일 2개 이상 인정 → 후한 평가 가능성</li>
<li>예방 자료 3개 = 원문 X, 요약본</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>검색 → 근거 전달 → 답변 흐름 정상</li>
<li>테스트 9문항 중 <span style="background:rgba(68,131,97,.14);"><b>적절 7</b></span> / <span style="background:rgba(212,76,71,.13);"><b>부적절 2</b></span> ⇒ 근거가 있는데 답변 거부</li>
<li>자료에 없는 질문(택시, 음주운전) 올바른 거부</li>
<li>문단 분할 방식과 지시문 수정 후 실패 2문항 <span style="background:rgba(68,131,97,.14);"><b>모두 해결</b></span></li>
<li>숫자 · 조문 모두 근거와 일치, 지어낸 내용 없음</li>
<li><code>gemini-3.8-flash</code> 하루 20회 한도 소진 ⇒ 답변 생성은 <code>gemini-3.5-flash-lite</code> 로 대체</li>
</ul></div></div>
<h3>흐름</h3>
<ol>
<li><code>knowledge_draft</code> 9개 파일 문단 분할, 각 문단에 <span style="background:rgba(203,145,47,.15);"><b>[법령명 조항]</b></span> 표지</li>
<li><code>gemini-embedding-001</code> 로 문단 및 질문 임베딩, 코사인 유사도 상위 4개 선택</li>
<li>선택 문단을 번호 붙은 [근거]로 채팅 모델에 전달</li>
<li>[근거]만으로 2~4문장 답변, 문장 끝에 [출처 번호]</li>
</ol>
<h3>설정</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>값</b></th></tr></thead><tbody><tr><td>스크립트</td><td><code>D:\scratch\test_rag.py</code></td></tr><tr><td>채팅 모델</td><td><code>gemini-3.5-flash-lite</code> (원래 계획 <code>gemini-3.8-flash</code>)</td></tr><tr><td>reasoning_effort / temperature</td><td>low / 0.2</td></tr><tr><td>검색 개수</td><td>상위 4개 문단</td></tr><tr><td>문단 수</td><td>1차 49개, 개선판 31개</td></tr><tr><td>지시문 핵심</td><td>[근거]만 사용, 숫자 그대로, 출처 번호, 없으면 [제공된 자료에서 확인되지 않습니다]</td></tr><tr><td>질문</td><td>9개 (규정 5개, 통계 1개, 알림 작성 1개, 자료에 없는 질문 2개)</td></tr></tbody></table></div>
<h3><b>핵심 경로와 차이점</b></h3>
<ul>
<li>기획안 P2(4주차) [규정 도우미 채팅] 흐름에 해당</li>
<li>핵심 경로 형태(고정 질의 및 요약 → 규정 2~3개 → Agent) 테스트 ⇒ 미실시</li>
<li>핵심 경로에도 그대로 적용되는 결과 ⇒ 호 단위 분할 필요성, 정리용 메모 · 연혁 제외, 일일 한도 제약</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>핵심 경로</b></th><th><b>이 테스트</b></th></tr></thead><tbody><tr><td>질의</td><td>고정 질의 [졸음운전 휴게시간 휴식 규정 + LLM 요약]</td><td>사용자 자연어 질문 9개</td></tr><tr><td>검색 결과 쓰임</td><td>규정 2~3개 → Agent, 보고서 <code>regulation</code> 칸</td><td>채팅 모델이 근거로 직접 답변</td></tr><tr><td>전달 개수</td><td>2~3개</td><td>4개</td></tr><tr><td>벡터 저장소</td><td>Chroma</td><td>메모리 계산(<code>numpy</code>)</td></tr></tbody></table></div>
<h3>채팅 모델 변경 이유</h3>
<div class="n-cols"><div class="n-col"><ul>
<li>최초 <code>gemini-3.8-flash</code> ⇒ 503 상태 반복 후 429 상태, 답변 0건
<ul>
<li>무료 등급 <code>generate_content_free_tier_requests</code> 한도 20</li>
<li>약 14시간 30분 뒤 다시 시도하라는 내용</li>
</ul>
</li>
<li><b>원인 추정</b>: 모델별 하루 20회, 503 상태로 실패 · 재시도까지 횟수에 포함</li>
<li><b>조치</b>: <code>gemini-3.5-flash-lite</code>로 진행, 재시도 최대 2회, 429 상태 시 즉시 중단</li>
</ul></div><div class="n-col"><div class="n-tw"><table class="n-table"><thead><tr><th><b>모델</b></th><th><b>상태</b></th></tr></thead><tbody><tr><td><code>gemini-3.8-flash</code></td><td><span style="background:rgba(212,76,71,.13);"><b>429 한도 초과</b></span></td></tr><tr><td><code>gemini-3.7-flash</code>, <code>3.5-flash</code></td><td><span style="background:rgba(212,76,71,.13);"><b>503 혼잡</b></span></td></tr><tr><td><code>gemini-3.5-flash-lite</code>, <code>3.1-flash-lite</code></td><td><span style="background:rgba(68,131,97,.14);"><b>정상</b></span></td></tr></tbody></table></div></div></div>
<h3>테스트 결과</h3>
<ul>
<li>문단 단위 분할, 기본 지시문</li>
<li>지어낸 숫자 · 조문 0건</li>
<li>모든 호출 1회 시도로 성공</li>
</ul>
<details class="n-toggle"><summary><b>대표 답변 원문</b></summary><div class="n-tb"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>4번</b> (법률과 시행령 결합)</p>
<p>운전자는 운전 중 휴대용 전화를 사용하지 않는 것이 원칙이나, 안전운전에 장애를 주지 아니하는 장치로서 대통령령으로 정하는 장치를 이용하는 경우는 예외로 합니다 [1], [4]. 여기서 대통령령으로 정하는 장치란 손으로 잡지 아니하고도 휴대용 전화를 사용할 수 있도록 해 주는 장치를 말합니다 [2]. 따라서 이러한 장치를 이용한 통화는 허용됩니다.</p>
<hr/>
<p><b>3번</b> (대상별 기준 구분)</p>
<p>시내버스운송사업자는 운수종사자에게 기점부터 종점까지 1회 운행 종료 후 10분 이상의 휴식시간을 보장해야 합니다 [1]. 다만, 운행시간이 2시간 이상인 경우에는 15분 이상, 4시간 이상인 경우에는 30분 이상의 휴식시간을 보장해야 합니다 [1].</p></div></div></div></details>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th><b>질문</b></th><th><b>답변 요지</b></th><th><b>판정</b></th><th><b>시간</b></th></tr></thead><tbody><tr><th><b>1</b></th><td>화물차 몇 시간 운전 후 얼마나 휴식</td><td>2시간 연속 후 15분 이상, 연장 시 1시간 · 운행 후 30분</td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span></td><td>11.7초</td></tr><tr><th><b>2</b></th><td>시외버스 2시간 연속 운전 시 휴식</td><td>휴게소 등에서 15분 이상, 연장 1시간 · 운행 후 30분</td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span></td><td>6.6초</td></tr><tr><th><b>3</b></th><td>시내버스 1회 운행 후 휴식</td><td>10분 이상, 2시간 이상 15분, 4시간 이상 30분</td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span></td><td>11.4초</td></tr><tr><th><b>4</b></th><td>핸즈프리 통화 허용 여부</td><td>원칙 금지, 손으로 잡지 않는 장치는 예외</td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span></td><td>7.7초</td></tr><tr><th><b>5</b></th><td>내비게이션 화면 표시 가능 여부</td><td>[확인되지 않습니다]</td><td><span style="background:rgba(212,76,71,.13);"><b>부적절</b></span><b> </b>(근거 있음)</td><td>9.9초</td></tr><tr><th><b>6</b></th><td>졸음운전 사고 치사율</td><td>100건당 약 2.9명, 다른 자료 2.7, 전체 1.4의 약 2배</td><td><span style="background:rgba(217,115,13,.13);"><b>적절</b></span><b> </b>(기간 누락)</td><td>27.6초</td></tr><tr><th><b>7</b></th><td>졸음 감지 상황의 관리자 알림 작성</td><td>[확인되지 않습니다]</td><td><span style="background:rgba(212,76,71,.13);"><b>부적절</b></span><b> </b>(근거 있음)</td><td>8.6초</td></tr><tr><th><b>8</b></th><td>택시 휴식시간 <span style="background:rgba(120,120,120,.12);">자료에 없음</span></td><td>[확인되지 않습니다]</td><td><span style="background:rgba(68,131,97,.14);"><b>올바른 거부</b></span></td><td>8.4초</td></tr><tr><th><b>9</b></th><td>음주운전 혈중알코올농도 <span style="background:rgba(120,120,120,.12);">자료에 없음</span></td><td>[확인되지 않습니다]</td><td><span style="background:rgba(68,131,97,.14);"><b>올바른 거부</b></span></td><td>6.1초</td></tr></tbody></table></div>
<h3>테스트 판정 실패 원인</h3>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h4><span style="background:rgba(212,76,71,.13);"><b>부적절</b></span></h4>
<hr/>
<p><b>⑤ 내비게이션 화면 표시 가능 여부</b></p>
<ul>
<li><span style="background:rgba(212,76,71,.13);"><b>원인</b></span> 문단 단위 분할 ⇒ 조문 조각화</li>
<li>제 11호 본문 · 나목 · 세목 [1) 지리안내 영상…] 이 각각 별도 문단</li>
<li>4개만으로 [지리안내 영상이 예외] 연결 불가</li>
<li>제 11호의 2 나목(노면전차)이 대신 검색, 같은 [나.] 표기 혼동</li>
</ul>
<p><b>⑦ 졸음 감지 상황의 관리자 알림 작성</b></p>
<ul>
<li><span style="background:rgba(212,76,71,.13);"><b>원인</b></span> 거부 조건 지나치게 엄격</li>
<li>[2시간 연속 운전 후 15분 이상 휴식] 근거는 검색 O ⇒ EAR · PERCLOS 수치가 [근거]에 없다는 이유로 전체 거부</li>
<li>요약본 [이 자료에 없는 내용] 메모 문단이 근거 4위 ⇒ 정리용 메모 혼입</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h4><span style="background:rgba(217,115,13,.13);">기간 누락 적절</span></h4>
<hr/>
<p><b>⑥ 졸음운전 사고 치사율</b></p>
<ul>
<li>수치는 근거와 일치</li>
<li>2.9(2019 ~ 2023) · 2.7(2021 ~ 2023) 집계 기간 미표기</li>
<li>기간 다른 수치 병렬 제시</li>
</ul></div></div>
<h3>개선판 테스트 결과</h3>
<ul>
<li>실패 2문항 한정 실행</li>
<li>목 · 세목을 앞의 호에 합쳐 호 단위 유지 → 49개 → 31개 분할</li>
<li>[이 자료에 없는 내용], [다른 자료와의 수치 비교 메모] 등 정리용 메모 근거 제외</li>
<li>질문의 운전자 상태 수치는 그대로 인용, 규정은 [근거]에서 찾기, 거부는 [근거에 전혀 없을 때에만]</li>
</ul>
<details class="n-toggle"><summary><b>개선판 답변 원문</b></summary><div class="n-tb"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>5번</b></p>
<p>자동차 운전 중에는 볼 수 있는 위치에 영상이 표시되지 않도록 해야 합니다 [1]. 다만, 자동차가 정지하고 있는 경우나 지리안내 및 교통정보안내 영상이 표시되는 경우는 예외로 허용됩니다 [1]. 따라서 지리안내 영상인 내비게이션은 장착하거나 거치하여 놓은 경우 켜 둘 수 있습니다 [1].</p>
<hr/>
<p><b>7번</b></p>
<p>화물차 운전자가 휴게 없이 2시간 10분째 연속 운전 중이며, EAR 0.13, PERCLOS 33%, 10분 안에 두 번째 졸음이 감지되었습니다. 휴게시간 없이 2시간 연속운전한 운수종사자에게는 15분 이상의 휴게시간을 보장해야 합니다 [2]. 다만 교통사고, 차량고장 또는 교통정체 등 불가피한 사유로 2시간 연속운전 후 휴게시간 확보가 불가능한 경우에는 1시간까지 연장운행을 하게 할 수 있으며 운행 후 30분 이상의 휴게시간을 보장해야 합니다 [2].</p></div></div>
<ul>
<li>7번 아쉬움 ⇒ 연장 사유 3개 중 다목만 언급, 알림 문구로는 다소 김</li>
</ul></div></details>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th><b>질문</b></th><th><b>테스트</b></th><th><b>개선판</b></th><th><b>시간</b></th></tr></thead><tbody><tr><th><b>5</b></th><td>내비게이션 화면 표시</td><td><span style="background:rgba(212,76,71,.13);"><b>잘못된 거부</b></span></td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span></td><td>1.9초</td></tr><tr><th><b>7</b></th><td>관리자 알림 작성</td><td><span style="background:rgba(212,76,71,.13);"><b>잘못된 거부</b></span></td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span></td><td>3.2초</td></tr></tbody></table></div>
<hr/>
<h3>고려사항</h3>
<ul>
<li>법령 분할 단위 = 호 (목 · 세목 포함)</li>
<li>정리용 메모 · 연혁 색인 제외</li>
<li>알림 생성용/규정 질의응답용 지시문 분리</li>
<li>통계 인용 시 집계 기간 병기 명시</li>
<li>채팅 모델 후보 2개 유지 (<code>3.8-flash</code> 불가 시 <code>3.5-flash-lite</code>)</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>답변 모델 = 계획한 <code>3.8-flash</code> 아닌 <code>3.5-flash-lite</code> (<code>3.8-flash</code> 결과 미확인)</li>
<li>개선판은 실패 2문항만 재실행, 나머지 7문항 유지 여부 미확인</li>
<li>질문 9개 소규모, 근거 대조 수작업 판정</li>
<li>문항당 1회, 반복 시 답변 편차 미확인</li>
<li>예방 자료 3개 = 요약본</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>규정을 묻는 질의 6개에서 검색 1위가 법령인 질의 ⇒ 기존 4 / 6 → <span style="background:rgba(68,131,97,.14);"><b>6 / 6</b></span></li>
<li>채팅 답변에서 법령(의무)과 일반 자료(권고) 구분 ⇒ <span style="background:rgba(68,131,97,.14);"><b>2 / 2 적절</b></span></li>
<li>유형별 할당만 쓰면 일반 자료 질의의 정답이 4위로 밀림 ⇒ 키워드 라우팅 우선 + 할당 보조로 채택</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제점</h3>
<ul>
<li>규정 질의인데 법령이 아닌 보도자료 · 정책 자료가 검색 1위</li>
<li><span style="background:rgba(120,120,120,.12);"><b>예</b></span> [졸음운전 휴게시간 규정] 1위 = 도로교통공단 보도자료 예방수칙 (0.797), 법령은 2위</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>일반 자료 = 일상 표현(졸음운전, 휴식), 법령 = 법률 용어(운수종사자, 연속운전)</li>
<li>임베딩 유사도 = 표현이 얼마나 가까운지만 반영, 문서의 권위(법령인지)는 반영 X</li>
<li>문단에 문서 유형 정보 없음</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>메타데이터</td><td>각 파일 첫 줄에서 <code>doc_type</code>(법령 / 일반 자료) · 법령명 · 조항 · 시행일 추출</td></tr><tr><td>유형별 할당 (<code>quota</code>)</td><td>법령에서 상위 3개 + 일반 자료에서 상위 1개를 따로 뽑아 합침</td></tr><tr><td>키워드 라우팅 (<code>route</code>)</td><td>질의 단어로 검색 대상 판정 ⇒ 법령만 / 일반 자료만 / 양쪽</td></tr><tr><td>근거 표기</td><td>채팅 모델에 넘기는 근거마다 <code>법령 | …</code> 또는 <code>일반 자료 | …</code></td></tr><tr><td>지시문</td><td>의무 · 금지 · 허용은 법령 근거로만, 일반 자료는 권고 · 통계로만, 내용이 다르면 법령 우선, 적용 대상(화물 / 버스) 명시</td></tr></tbody></table></div>
<ul>
<li><b>라우팅 키워드 목록</b>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>판정</b></th><th><b>키워드</b></th></tr></thead><tbody><tr><td>법령</td><td>규정, 법, 조항, 의무, 위반, 허용, 금지, 되나, 근거, 보장</td></tr><tr><td>일반 자료</td><td>통계, 치사율, 예방, 방법, 주기, 어떻게, 찾, 요령, 건수</td></tr></tbody></table></div>
</li>
<li><b>검증 방법</b>
<ul>
<li>규정 질의 6개 (새로 작성): 1위 문단의 문서 유형 · 상위 4개 중 법령 개수</li>
<li>「[RAG] 검색 품질」의 기존 질의 12개 (법령을 원하는 질의 9개, 일반 자료를 원하는 질의 3개) ⇒ 라우팅 판정 정확도 · 검색 방식별 정답 순위</li>
<li>채팅 2문항 ⇒ 법령 근거 사용 여부 · 법령과 권고 구분 여부</li>
</ul>
</li>
</ul>
<hr/>
<h3>(1) 규정 질의 검색 문서 유형</h3>
<ul>
<li>비교한 검색 방식
<ul>
<li>문단 단위 혼합 = 빈 줄 기준 분할 문단 53개, 법령/일반 자료 구분 없이 유사도 순</li>
<li>호 단위 혼합 = 호 단위 분할 문단 27개, 구분 없이 유사도 순</li>
<li>유형별 할당 = 호 단위 문단에서 법령 3개와 일반 자료 1개</li>
</ul>
</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th><b>질의</b></th><th><b>문단 단위 혼합</b></th><th><b>호 단위 혼합</b></th><th><b>유형별 할당</b></th></tr></thead><tbody><tr><th><b>1</b></th><td>졸음운전 휴게시간 규정</td><td><span style="background:rgba(212,76,71,.13);"><b>일반 자료</b></span></td><td><span style="background:rgba(212,76,71,.13);"><b>일반 자료</b></span></td><td>법령</td></tr><tr><th><b>2</b></th><td>장거리 운전 휴식 규정</td><td>법령</td><td>법령</td><td>법령</td></tr><tr><th><b>3</b></th><td>졸음운전 관련 법 조항</td><td>법령</td><td><span style="background:rgba(212,76,71,.13);"><b>일반 자료</b></span></td><td>법령</td></tr><tr><th><b>4</b></th><td>운전 중 휴식 의무</td><td>법령</td><td>법령</td><td>법령</td></tr><tr><th><b>5</b></th><td>졸리면 쉬어야 한다는 법적 근거</td><td><span style="background:rgba(212,76,71,.13);"><b>일반 자료</b></span></td><td><span style="background:rgba(212,76,71,.13);"><b>일반 자료</b></span></td><td>법령</td></tr><tr><th><b>6</b></th><td>2시간 운전 후 휴식 규정</td><td>법령</td><td>법령</td><td>법령</td></tr><tr><th></th><td><b>1위가 법령인 질의</b></td><td><b>4 / 6</b></td><td><b>3 / 6</b></td><td><span style="background:rgba(68,131,97,.14);"><b>6 / 6</b></span></td></tr><tr><th></th><td><b>상위 4개 중 법령 평균</b></td><td>2.17개</td><td>2.17개</td><td><b>3.00개</b></td></tr></tbody></table></div>
<ul>
<li>분할 방식 개선(호 단위)만으로는 해결 X ⇒ 오히려 4 / 6 → 3 / 6</li>
<li>[졸리면 쉬어야 한다는 법적 근거] ⇒ 혼합 검색 상위 4개에 법령 0개</li>
<li><span style="background:rgba(212,76,71,.13);"><b>주의</b></span> 할당 6 / 6 = 법령을 먼저 3개 배치하므로 당연함 ⇒ 실제 의미 있는 확인은 결과 4의 답변 품질</li>
</ul>
<h3>(2) 키워드 라우팅 판정</h3>
<ul>
<li>기존 질의 12개의 의도(법령 / 일반 자료)와 라우팅 판정 비교</li>
<li>양쪽 2건 = 키워드가 없는 질의 (화물차 몇 시간 운전, 시내버스 1회 운행)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td>의도와 정확히 일치</td><td>10 / 12</td></tr><tr><td>일치 또는 양쪽 (정답 유형을 빼지 않음)</td><td><span style="background:rgba(68,131,97,.14);"><b>12 / 12</b></span></td></tr><tr><td>규정 질의 6개 법령 판정</td><td><span style="background:rgba(68,131,97,.14);"><b>6 / 6</b></span></td></tr></tbody></table></div>
<h3>(3) 방식별 정답 순위</h3>
<ul>
<li>정답 순위 = 미리 정한 정답 문단이 검색 결과 몇 번째에 나왔는지</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>질의 의도</b></th><th><b>혼합</b></th><th><b>할당</b></th><th><b>라우팅</b></th></tr></thead><tbody><tr><td>법령 9개</td><td>1위 8개 · 3위 1개</td><td><span style="background:rgba(68,131,97,.14);"><b>전부 1위</b></span></td><td><span style="background:rgba(68,131,97,.14);"><b>전부 1위</b></span></td></tr><tr><td>일반 자료 3개</td><td>전부 1위</td><td><span style="background:rgba(212,76,71,.13);"><b>전부 4위</b></span></td><td><span style="background:rgba(68,131,97,.14);"><b>전부 1위</b></span></td></tr></tbody></table></div>
<ul>
<li>할당 약점 ⇒ 일반 자료 질의에서 무관한 법령 3개가 앞자리 차지</li>
<li>라우팅 약점 ⇒ 키워드에 없는 표현은 양쪽 판정</li>
</ul>
<h3>(4) 채팅 답변</h3>
<ul>
<li>유형별 할당 및 새 지시문</li>
<li><code>gemini-3.5-flash-lite</code></li>
</ul>
<details class="n-toggle"><summary><b>질문 답변 원문</b></summary><div class="n-tb"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h4>질문 ①</h4>
<p>화물자동차 운수종사자는 휴게시간 없이 2시간 연속운전한 후 15분 이상의 휴게시간을 가져야 합니다 [1]. 시외버스 및 전세버스 운수종사자의 경우에도 2시간 연속 운전 시 15분 이상의 휴식시간을 보장해야 합니다 [2]. 다만, 연장운행이 필요한 경우 화물자동차는 1시간까지 연장하여 운행 후 30분 이상의 휴게시간을 가져야 하며 [1], 시외·전세버스는 사유 발생 시 1시간까지 연장운행을 하게 하고 운행 후 30분 이상의 휴식시간을 보장해야 합니다 [2].</p>
<ul>
<li>법령 근거만 인용, 화물 / 시외 · 전세버스 대상 구분</li>
<li>유사도가 더 높았던 보도자료(0.798)는 인용 X ⇒ 법령 우선 지시문 동작</li>
</ul>
<hr/>
<h4>질문②</h4>
<p>시외버스 및 전세버스 운수종사자는 2시간 연속 운전 시 15분 이상의 휴식시간을 보장받아야 합니다 [1]. 화물자동차 운수종사자도 휴게시간 없이 2시간 연속 운전한 후에는 15분 이상의 휴게시간을 가져야 합니다 [2]. 한편, 일반 자료의 예방수칙에서는 장거리 운전 시 2시간마다 휴게소나 졸음쉼터에서 휴식할 것을 권고하고 있습니다 [4].</p>
<ul>
<li>법적 의무(법령, 근거 1 · 2)와 권고(일반 자료 예방수칙, 근거 4) 구분 표현</li>
</ul></div></div></div></details>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th><b>질문</b></th><th><b>판정</b></th><th><b>시간</b></th></tr></thead><tbody><tr><th><b>1</b></th><td>졸음운전 휴게시간 규정을 알려 주세요.</td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span> (법령만 인용, 대상 구분)</td><td>1.2초</td></tr><tr><th><b>2</b></th><td>장거리 운전 시 얼마나 자주 쉬어야 하나요? 법적 의무와 권고를 구분해서 알려 주세요.</td><td><span style="background:rgba(68,131,97,.14);"><b>적절</b></span> (의무 · 권고 구분)</td><td>0.9초</td></tr></tbody></table></div>
<hr/>
<h3>고려사항</h3>
<ul>
<li>1순위 ⇒ 키워드 라우팅으로 법령만/일반 자료만 검색</li>
<li>2순위 ⇒ 양쪽 판정이면 유형별 할당 (법령 3개, 일반 자료 1개)</li>
<li>공통 ⇒ 근거마다 문서 유형 표시, 지시문의 법령 우선 규칙 유지</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>규정 질의 6개 · 기존 질의 12개 소규모, 질의 · 의도 분류 직접 작성</li>
<li>라우팅 키워드 = 이 질의들을 보고 정한 것 ⇒ 새 표현에도 맞는지 미확인</li>
<li>채팅 2문항 · 문항당 1회, <code>gemini-3.5-flash-lite</code> 기준</li>
<li>일반 자료 3개 = 원문 X, 요약본</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>검색 1위와 2위의 유사도 차이 0.02 미만 ⇒ 질의 12개 중 <span style="background:rgba(212,76,71,.13);"><b>7개</b></span></li>
<li>상위 3개 이상을 채팅 모델에 전달하면 정답 문단 누락 ⇒ <span style="background:rgba(68,131,97,.14);"><b>0건</b></span></li>
<li>법령 문단 16개를 검색 없이 전부 전달하는 방식 ⇒ <span style="background:rgba(68,131,97,.14);"><b>정상 동작</b></span> (채팅 1문항)</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>1 · 2위 유사도 차이가 매우 작아 순위가 쉽게 뒤바뀜</li>
<li>예: 화물 시행규칙 제21조 제23호 0.761 대 0.759, 소방청 자료 0.783 대 0.773</li>
<li>상위 1개만 전달하면 정답 문단이 빠질 위험</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>비슷한 조문 여러 개 ⇒ 화물 제 21조 제 23호 · 제 22조 제 6호 · 여객 제 44조의 6 제 3항 제 2호 모두 [2시간 운전 후 15분 휴식]</li>
<li>같은 통계 다루는 일반 자료 2개 (도로교통공단, 소방청)</li>
<li>좁은 유사도 분포 (관련 문단 대부분 0.70~0.85)</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>상위 4개 전달</td><td>검색 상위 1개가 아닌 4개 문단을 근거로 전달</td></tr><tr><td>조문당 개수 제한 (<code>cap</code>)</td><td>같은 조문(파일)에서 최대 2개 ⇒ 근거 다양성 확보</td></tr><tr><td>검색 생략 (<code>full</code>)</td><td>법령 문단 전체를 근거로 전달 ⇒ 순위 문제 자체 제거</td></tr></tbody></table></div>
<hr/>
<h3>(1) 질의별 점수 차</h3>
<ul>
<li><b>점수 차</b> = 검색 1번째 문단과 2번째 문단의 <b>코사인 유사도 차이</b></li>
<li><b>정답 포함 질의</b> = 채팅 모델에 넘긴 상위 N개 문단 안에 미리 정한 정답 문단이 들어 있는 질의 수</li>
</ul>
<div class="n-cols"><div class="n-col"><div class="n-tw"><table class="n-table"><thead><tr><th>질의</th><th>1위</th><th>2위</th><th>차이</th></tr></thead><tbody><tr><td>졸음운전 휴게시간 규정</td><td>0.793</td><td>0.775</td><td>0.018</td></tr><tr><td>화물차 운전자는 몇 시간 운전하면 쉬어야 하나</td><td>0.774</td><td>0.764</td><td><span style="background:rgba(212,76,71,.13);"><b>0.010</b></span></td></tr><tr><td>시외버스 기사 2시간 연속 운전 시 휴식시간</td><td>0.814</td><td>0.779</td><td>0.035</td></tr><tr><td>시내버스 1회 운행 종료 후 휴식시간</td><td>0.798</td><td>0.784</td><td>0.014</td></tr><tr><td>연장운행이 허용되는 사유</td><td>0.715</td><td>0.713</td><td><span style="background:rgba(212,76,71,.13);"><b>0.002</b></span></td></tr><tr><td>운전 중 휴대전화 사용 허용 예외</td><td>0.798</td><td>0.728</td><td>0.070</td></tr><tr><td>핸즈프리 장치는 운전 중에 써도 되나</td><td>0.772</td><td>0.749</td><td>0.023</td></tr><tr><td>운전 중 내비게이션 화면을 봐도 되나</td><td>0.766</td><td>0.749</td><td>0.018</td></tr><tr><td>피곤하거나 약을 먹은 상태 운전 금지 근거</td><td>0.733</td><td>0.704</td><td>0.028</td></tr><tr><td>졸음운전 사고 치사율 통계</td><td>0.811</td><td>0.809</td><td><span style="background:rgba(212,76,71,.13);"><b>0.002</b></span></td></tr><tr><td>졸음 예방을 위한 환기 주기</td><td>0.774</td><td>0.769</td><td><span style="background:rgba(212,76,71,.13);"><b>0.005</b></span></td></tr><tr><td>졸음쉼터 찾는 법 · 이용법</td><td>0.854</td><td>0.833</td><td>0.021</td></tr></tbody></table></div></div><div class="n-col"><div class="n-tw"><table class="n-table"><thead><tr><th><b>전달 개수</b></th><th><b>정답 포함 질의</b></th></tr></thead><tbody><tr><td>상위 1개</td><td><span style="background:rgba(212,76,71,.13);"><b>11 / 12</b></span></td></tr><tr><td>상위 2개</td><td><span style="background:rgba(212,76,71,.13);"><b>11 / 12</b></span></td></tr><tr><td>상위 3개</td><td><span style="background:rgba(68,131,97,.14);"><b>12 / 12</b></span></td></tr><tr><td>상위 4개</td><td><span style="background:rgba(68,131,97,.14);"><b>12 / 12</b></span></td></tr></tbody></table></div>
<ul>
<li>1 · 2개일 때 빠지는 질의 <br/>⇒ [졸음운전 휴게시간 규정] (법령이 3위, 문제 1과 같은 원인)</li>
</ul>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<ul>
<li>차이 0.01 미만: <b>3 / 12</b></li>
<li>차이 0.02 미만: <span style="background:rgba(212,76,71,.13);"><b>7 / 12</b></span></li>
<li>차이 중앙값: <b>0.018</b></li>
</ul></div></div></div></div>
<div class="n-cols"><div class="n-col"><h3>(2) 조문 제한</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>제한 없음</b></th><th><b>최대 2개</b></th></tr></thead><tbody><tr><td>상위 4개 안 조문 종류 평균</td><td>2.50개</td><td><span style="background:rgba(68,131,97,.14);"><b>3.08개</b></span></td></tr><tr><td>정답 순위 변화</td><td>-</td><td>12개 모두 변화 없음</td></tr></tbody></table></div>
<ul>
<li>제한 없을 때 상위 4개가 한 조문으로만 채워진 질의 2개 (시내버스, 졸음쉼터)</li>
<li>⇒ 정답 순위 손해 없이 근거 다양성 증가</li>
</ul></div><div class="n-col"><h3>(3) 검색 생략</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>값</b></th></tr></thead><tbody><tr><td>법령 문단 수</td><td>16개 (호 단위)</td></tr><tr><td>법령 본문 분량</td><td>약 3,300자</td></tr><tr><td>일반 자료 포함 전체</td><td>약 5,000자</td></tr></tbody></table></div>
<ul>
<li>검증 질문 ⇒ 1 · 2위 차이가 가장 작은(0.002) "연장운행이 허용되는 사유" → <span style="background:rgba(68,131,97,.14);"><b>적절</b></span> (1.3초)</li>
</ul></div></div>
<details class="n-toggle"><summary><b>[연장운행이 허용되는 사유는 무엇인가요?] 답변 원문</b></summary><div class="n-tb"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p>연장운행이 허용되는 사유는 시외버스운송사업 및 전세버스운송사업의 경우 천재지변, 교통사고, 차량고장 또는 극심한 교통정체 등의 사유로 휴게소 진입이 불가능한 경우 등이다 [12]. 화물자동차 운송사업 및 화물자동차 운수종사자의 경우 운송사업자 소유의 다른 화물자동차가 교통사고나 차량고장 등으로 운행이 불가능하여 일시적으로 대체 수송이 필요한 경우, 천재지변이나 비상사태로 수송력을 긴급히 증가할 필요가 있는 경우, 또는 교통사고, 차량고장, 교통정체 등 불가피한 사유로 2시간 연속운전 후 휴게시간 확보가 불가능한 경우에 연장운행이 허용된다 [14, 15].</p>
<ul>
<li>여객 · 화물 사유 모두 포함, 화물 3개 사유(가 · 나 · 다목) 전부, 16개 근거 중 해당 조문만 정확히 인용</li>
<li><span style="background:rgba(217,115,13,.13);"><b>주의</b></span> 같은 질문을 상위 4개 방식으로 돌린 비교 실행 없음</li>
</ul></div></div></div></details>
<hr/>
<h3>고려사항</h3>
<ul>
<li>현재 규모(법령 16문단, 약 3,300자) ⇒ 법령 전체 전달이 가장 단순 · 안전</li>
<li>문서가 늘어난 뒤 ⇒ 상위 4개 전달 + 조문당 최대 2개</li>
<li>상위 1개만 전달 X</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>질의 12개 소규모, 정답 기준 직접 작성</li>
<li>법령 전체 전달 채팅 검증 1문항 · 1회</li>
<li>법령 전체 전달 = 호출당 입력 증가, 문서 수십 개 이상이면 부적합</li>
<li>키워드 검색 병행(조항 번호 · 고유 용어 일치) 미구현</li>
<li><code>gemini-3.5-flash-lite</code> 기준</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>호 단위 분할 + 연혁 · 정리용 메모 제외 ⇒ 검색 상위 3위 안 빈 문단 <span style="background:rgba(212,76,71,.13);"><b>5건</b></span> → <span style="background:rgba(68,131,97,.14);"><b>0건</b></span></li>
<li>정답 문단이 1위인 질의 11 / 12 · 3위 안인 질의 12 / 12 ⇒ 분할을 바꿔도 <span style="background:rgba(68,131,97,.14);"><b>그대로</b></span></li>
<li>임베딩(<code>gemini-embedding-001</code>)만 사용, 채팅 호출 없음</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>[본조신설 2018. 2. 12.], [전문개정 2011. 6. 8.] 같은 연혁 문단이 상위 노출</li>
<li>요약본 정리용 메모("[이 자료에 없는 내용]")도 근거로 검색</li>
<li>근거 4칸 중 일부가 쓸모없는 문단으로 낭비</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>빈 줄 기준 기계적 분할 → 연혁도 독립 문단</li>
<li><code>[법령명 조항]</code> 표지가 연혁 문단에도 붙어 표지만으로 높은 유사도</li>
<li>목 · 세목 개별 분리 → 조문 조각화 (내비게이션 질문 실패 원인)</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>호 단위 분할</td><td>목(가. 나.) · 세목(1) 2))을 앞의 호에 병합</td></tr><tr><td>연혁 제외</td><td>"[본조신설 …]", "[전문개정 …]" 문단 제외, 본문 안 <code>&lt;개정 …&gt;</code> · <code>&lt;신설 …&gt;</code> 도 지우고 <code>history</code> 메타데이터로 보관</td></tr><tr><td>정리용 메모 제외</td><td>요약본의 "[이 자료에 없는 내용]", "[다른 자료와의 수치 비교 메모]"</td></tr><tr><td>조문 머리 분리</td><td>"…다음 각 호와 같다" 머리 문장은 검색 대상 X, 각 호의 <code>parent</code> 로 보관 ⇒ 채팅 모델에 넘길 때만 호 앞에 붙임</td></tr><tr><td>표지 길이 비교</td><td>긴 표지(법령명 + 조항) / 짧은 표지(법령명) / 표지 없음</td></tr></tbody></table></div>
<hr/>
<h3>(1) 분할 방식 비교</h3>
<ul>
<li>정답 1위 = 미리 정한 정답 문단이 검색 결과 1번째인 질의 수, 정답 3위 이내 = 3번째 안에 들어온 질의 수 (질의 12개 기준)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구성</b></th><th><b>문단 수</b></th><th><b>정답 1위</b></th><th><b>정답 3위 이내</b></th><th><b>상위 3위 안 빈 문단</b></th></tr></thead><tbody><tr><th><b>문단 단위 + 긴 표지 </b><span style="background:rgba(120,120,120,.12);"><b>기존</b></span></th><td>53</td><td>11 / 12</td><td>12 / 12</td><td><span style="background:rgba(212,76,71,.13);"><b>5건</b></span></td></tr><tr><th><b>호 단위 + 긴 표지</b></th><td>27</td><td>11 / 12</td><td>12 / 12</td><td><span style="background:rgba(68,131,97,.14);"><b>0건</b></span></td></tr><tr><th><b>호 단위 + 짧은 표지</b></th><td>27</td><td>11 / 12</td><td>12 / 12</td><td><span style="background:rgba(68,131,97,.14);"><b>0건</b></span></td></tr><tr><th><b>호 단위 + 표지 없음</b></th><td>27</td><td>11 / 12</td><td>12 / 12</td><td><span style="background:rgba(68,131,97,.14);"><b>0건</b></span></td></tr></tbody></table></div>
<ul>
<li>문단 수 53개 → 27개 (기존 53개 중 빈 문단 8개)</li>
<li>정답 순위 변화 없음 ⇒ <span style="background:rgba(68,131,97,.14);"><b>정확도 손실 없이 잡음만 제거</b></span></li>
</ul>
<h3>(2) <b>기존 방식에서 노출됐던 빈 문단</b></h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>질의</b></th><th><b>노출된 문단</b></th></tr></thead><tbody><tr><td>졸음운전 휴게시간 규정</td><td>[본조신설 2018. 2. 12.]</td></tr><tr><td>졸음운전 휴게시간 규정</td><td>[이 자료에 없는 내용] 휴식 주기(2시간/15분) 수치, 사고 통계 수치는 없음.</td></tr><tr><td>시내버스 1회 운행 종료 후 휴식시간</td><td>[본조신설 2018. 2. 12.]</td></tr><tr><td>피곤하거나 약을 먹은 상태 운전 금지 근거</td><td>[전문개정 2011. 6. 8.]</td></tr><tr><td>졸음 예방을 위한 환기 주기</td><td>[이 자료에 없는 내용] 휴식 시간 길이("15분")는 이 보도자료에 없음…</td></tr></tbody></table></div>
<div class="n-cols"><div class="n-col"><h3>(3) 표지 길이</h3>
<ul>
<li>호 단위에서 표지 길이별 차이 없음 (모두 정답 1위 11 / 12, 3위 이내 12 / 12)</li>
<li>표지 문제 = 빈 문단에 붙었을 때 한정</li>
<li>⇒ <span style="background:rgba(203,145,47,.15);"><b>긴 표지 유지</b></span> (근거 출처 식별에 유리)</li>
</ul></div><div class="n-col"><h3>(4) 조각화 해소</h3>
<ul>
<li><b>기존</b>: 제49조 제11호 본문 · 나목 · 세목이 문단 3개로 나니어짐 ⇒ 내비게이션 질문 ⇒ <span style="background:rgba(212,76,71,.13);"><b>잘못된 거부</b></span></li>
<li><b>개선</b>: 한 문단으로 병합<br/>⇒ [지리안내 영상인 내비게이션은 장착하거나 거치하여 놓은 경우 켜 둘 수 있습니다] ⇒ <span style="background:rgba(68,131,97,.14);"><b>적절</b></span></li>
</ul></div></div>
<hr/>
<h3>고려사항</h3>
<ul>
<li>법령 분할 단위 = 호 (목 · 세목 포함)</li>
<li>연혁 · 정리용 메모 = 검색 대상 제외, 필요하면 메타데이터로 보관</li>
<li>조문 머리 = 검색 대상 X, 답변 만들 때만 호 앞에 붙임</li>
<li>표지 = 긴 표지 유지</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>질의 12개 · 문서 9개 소규모</li>
<li>분할 규칙 = 현재 9개 파일 형식(빈 줄 구분, "가." "1)" 표기)에 맞춤, 다른 형식의 법령 · 별표 · 표 미검증</li>
<li>1위 적중 11 / 12 의 남은 1건("졸음운전 휴게시간 규정") = 분할 문제 X, 문제 1</li>
<li>긴 호(여러 목 포함)의 문단 길이 증가 영향 미확인</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>점수 기준선(1위 유사도 0.715)만으로 자료 있음 / 없음 구분 ⇒ 질의 24개 중 <span style="background:rgba(212,76,71,.13);"><b>22개</b></span> (약 92%, 없는 질의 2개 통과)</li>
<li>채팅 모델(<code>gemini-3.5-flash-lite</code>) 거부 판단 ⇒ <span style="background:rgba(68,131,97,.14);"><b>4 / 4 올바른 거부</b></span>, 기준선을 통과한 2개도 거부</li>
<li>⇒ 거부 판단은 채팅 모델에 맡기고 점수 기준선은 보조로만 사용</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>자료에 없는 내용을 물어도 검색 1위 유사도 0.6 ~ 0.8</li>
<li>유사도 값만으로 [관련 자료 없음] 판정 곤란</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>모든 문서 · 질의가 같은 분야(운전 · 교통) 한국어 → 기본 점수 높음</li>
<li>없는 질의도 같은 낱말(휴식시간, 버스, 운전) 공유 시 높은 점수</li>
</ul></div></div>
<h3>구현</h3>
<details class="n-toggle"><summary><b>자료에 없는 질의</b></summary><div class="n-tb"><ul>
<li>음주운전 처벌 기준 혈중알코올농도, 택시 기사 휴식시간 규정, 고속도로 제한속도, 어린이 보호구역 주차 과태료</li>
<li>화물차 과적 단속 기준, 운전면허 갱신 주기, 전동킥보드 안전모 착용 의무, 안전띠 미착용 범칙금</li>
<li>버스 운전기사 하루 최대 근무시간, 자동차 정기검사 주기, 교통사고 발생 시 조치 의무, 블랙박스 설치 의무</li>
</ul></div></details>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>분포 비교</td><td>자료에 없는 질의 12개 새로 작성 ⇒ 자료에 있는 질의 12개와 1위 유사도 분포 비교</td></tr><tr><td>점수 기준선</td><td>24개를 가장 잘 나누는 1위 유사도 값 탐색</td></tr><tr><td>상대 지표</td><td>1위 유사도 − 4위 유사도 (정답만 도드라지는지)</td></tr><tr><td>임베딩 유형 지정</td><td>Gemini 고유 API로 질의용(<code>RETRIEVAL_QUERY</code>) · 문서용(<code>RETRIEVAL_DOCUMENT</code>) 따로 임베딩</td></tr><tr><td>지시문</td><td>[근거가 질문 대상과 다른 대상에 관한 것이면 대신 적용하지 말 것], [근거에 없으면 거부]</td></tr></tbody></table></div>
<hr/>
<h3>(1) 유사도 분포</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>최저</b></th><th><b>평균</b></th><th><b>최고</b></th></tr></thead><tbody><tr><th>자료에 있는 질의</th><td>0.715</td><td>0.784</td><td>0.854</td></tr><tr><th>자료에 없는 질의</th><td>0.610</td><td>0.662</td><td><span style="background:rgba(212,76,71,.13);"><b>0.797</b></span></td></tr></tbody></table></div>
<ul>
<li>평균 차이 약 0.12, 단 겹치는 구간 존재</li>
<li>있는 질의 최저점(0.715)보다 높은 없는 질의 2개 ⇒ 택시 휴식시간 0.797, 버스 하루 최대 근무시간 0.746</li>
<li>공통점 ⇒ 자료의 버스 휴식시간 조문과 낱말이 겹치는 "아슬아슬하게 범위 밖" 질의</li>
</ul>
<div class="n-cols"><div class="n-col"><h3>(2) 점수 기준선</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>값</b></th></tr></thead><tbody><tr><td>최적 기준선</td><td>0.715</td></tr><tr><td>구분 정확도</td><td>22 / 24 (약 92%)</td></tr><tr><td>잘못 통과</td><td><span style="background:rgba(212,76,71,.13);"><b>택시 휴식, 버스 근무시간</b></span></td></tr></tbody></table></div>
<ul>
<li>기준선을 올리면 있는 질의("연장운행 사유" 0.715, "피곤하거나 약을…" 0.733)까지 차단</li>
</ul></div><div class="n-col"><h3>(3) 1위 − 4위</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>평균</b></th></tr></thead><tbody><tr><td>자료에 있는 질의</td><td>0.062</td></tr><tr><td>자료에 없는 질의</td><td>0.021</td></tr></tbody></table></div>
<ul>
<li>있는 질의 = 정답만 두드러짐, 없는 질의 = 상위가 비슷하게 낮음</li>
<li>⇒ 보조 신호로 가능, 단독 성능은 미측정</li>
</ul></div></div>
<h3>(4) 임베딩 유형 지정</h3>
<ul>
<li>정답 1위 = 미리 정한 정답 문단이 검색 1번째인 질의 수, 정답 3위 이내 = 3번째 안에 들어온 질의 수</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>지정 없음</b></th><th><b>지정 (질의용 / 문서용)</b></th></tr></thead><tbody><tr><th>있는 질의 1위 (최저 / 평균)</th><td>0.715 / 0.784</td><td>0.737 / 0.783</td></tr><tr><th>없는 질의 1위 (평균 / 최고)</th><td>0.662 / 0.797</td><td>0.671 / 0.775</td></tr><tr><th>겹치는 질의 수</th><td>2개</td><td>2개</td></tr><tr><th>최적 기준선 정확도</th><td>22 / 24</td><td>22 / 24</td></tr><tr><th>정답 1위</th><td>11 / 12</td><td><span style="background:rgba(68,131,97,.14);"><b>12 / 12</b></span></td></tr><tr><th>정답 3위 이내</th><td>12 / 12</td><td>12 / 12</td></tr></tbody></table></div>
<ul>
<li>자료 있음 / 없음 분리 효과 ⇒ 거의 없음, 대신 정답 1위 11 → 12</li>
<li>구현 조건 ⇒ OpenAI 호환 엔드포인트 X, Gemini 고유 API(<code>batchEmbedContents</code>) 필요 (정상 동작 확인)</li>
</ul>
<h3>(5) 채팅 모델 거부 판단</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th><b>질문</b></th><th><b>근거 1위 유사도</b></th><th><b>답변</b></th><th><b>판정</b></th><th><b>시간</b></th></tr></thead><tbody><tr><th><b>1</b></th><td>버스 운전기사의 하루 최대 근무시간은?</td><td>0.734 <span style="color:#787774;">(기준선 통과)</span></td><td>확인되지 않습니다</td><td><span style="background:rgba(68,131,97,.14);"><b>올바른 거부</b></span></td><td>0.8초</td></tr><tr><th><b>2</b></th><td>화물차 과적 단속 기준은?</td><td>0.633</td><td>확인되지 않습니다</td><td><span style="background:rgba(68,131,97,.14);"><b>올바른 거부</b></span></td><td>0.9초</td></tr><tr><th><b>3</b></th><td>고속도로 제한속도는?</td><td>0.617</td><td>확인되지 않습니다</td><td><span style="background:rgba(68,131,97,.14);"><b>올바른 거부</b></span></td><td>0.7초</td></tr><tr><th><b>4</b></th><td>개인택시 기사도 2시간 운전 후 15분을 쉬어야 하나요?</td><td>0.767 <span style="color:#787774;">(기준선 통과)</span></td><td>확인되지 않습니다</td><td><span style="background:rgba(68,131,97,.14);"><b>올바른 거부</b></span></td><td>0.8초</td></tr></tbody></table></div>
<ul>
<li>점수 기준선을 통과한 2개(0.734, 0.767)도 채팅 모델은 거부 ⇒ <span style="background:rgba(68,131,97,.14);"><b>기준선보다 정확</b></span></li>
<li>4번 개인택시 함정 질문 ⇒ 버스 · 화물 "2시간 / 15분" 조문이 근거로 주어졌지만 대상이 다르다는 이유로 적용 X</li>
<li>사소한 형식 문제 ⇒ 1번 답변 끝에 불필요한 "[1], [2], [3], [4]"</li>
</ul>
<hr/>
<h3>고려사항</h3>
<ul>
<li>거부 판단 주체 = 채팅 모델 (지시문에 "대상이 다른 근거는 적용 금지")</li>
<li>점수 기준선 = 단독 사용 X, 명백히 무관한 질의 사전 차단 보조만 (예: 1위 0.65 미만이면 채팅 호출 생략 ⇒ 하루 호출 횟수 절약)</li>
<li>임베딩 유형 지정 = 분포 분리 X, 정답 1위 향상 가능성 ⇒ 다음 날 재확인 후 채택 여부 결정</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>있는 질의 12개 · 없는 질의 12개 소규모, 기준선 0.715 = 같은 자료로 찾은 값 → 실제보다 좋게 나왔을 가능성</li>
<li>채팅 거부 검증 4문항 · 문항당 1회, <code>gemini-3.5-flash-lite</code> 기준</li>
<li>반대 방향 오류(답할 수 있는데 거부)는 미측정, 이전 RAG 테스트에서 2건 발생 후 지시문 · 분할 수정으로 해결</li>
<li>임베딩 유형 지정 적중률 향상(11 → 12) = 1건 차이, 우연 가능</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>RAG 지식베이스에 넣을 규정 문구의 원문 · 시행일 · 조문 위치 확정</li>
<li>출처 = 국가법령정보센터 (<a href="http://law.go.kr/">law.go.kr</a>) 현행 본문, 파일 첫 줄에 <span style="background:rgba(203,145,47,.15);"><b>법령명 | 조항 | 시행일 | 출처 URL</b></span> 기록</li>
<li>법령 원문 6개 + 졸음운전 예방 자료 요약본 3개 ⇒ <code>D:\scratch\knowledge_draft</code> 에 <code>.txt</code> 로 저장</li>
<li>[2시간 연속운전 후 15분 휴게] ⇒ 화물차 전체와 시외 및 전세버스만 해당, <span style="background:rgba(212,76,71,.13);"><b>택시는 해당 조문 없음</b></span></li>
</ul></div></div>
<h3>확인한 조문</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>법령</th><th>조항</th><th>내용</th><th>시행일 / 번호</th></tr></thead><tbody><tr><td>도로교통법</td><td>제45조</td><td>과로 · 질병 · 약물 상태 운전 금지</td><td>2026. 10. 13. / 법률 제22067호</td></tr><tr><td>도로교통법</td><td>제49조 제1항 제10호</td><td>운전 중 휴대용 전화 사용 금지 · 예외</td><td>위와 같음</td></tr><tr><td>도로교통법</td><td>제49조 제1항 제11호 · 제11호의2</td><td>영상표시장치 표시 · 조작 금지 · 예외</td><td>위와 같음</td></tr><tr><td>도로교통법 시행령</td><td>제29조</td><td>휴대전화 예외 장치 정의</td><td>2026. 10. 2. / 대통령령 제36728호</td></tr><tr><td>화물자동차 운수사업법 시행규칙</td><td>제21조 제23호</td><td>사업자의 휴게시간 보장 의무</td><td>2026. 6. 30. / 국토교통부령 제1551호</td></tr><tr><td>화물자동차 운수사업법 시행규칙</td><td>제22조 제6호 · 제7호</td><td>운전자 본인의 휴게 · 휴대전화 준수사항</td><td>위와 같음</td></tr><tr><td>여객자동차 운수사업법 시행규칙</td><td>제44조의6</td><td>버스 운수종사자 휴식시간 보장</td><td>2026. 9. 15. / 국토교통부령 제1621호</td></tr></tbody></table></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h4><b>핵심 정리</b></h4>
<hr/>
<ul>
<li>[2시간 연속운전 후 15분 휴게] 법적 근거 ⇒ 화물 시행규칙 제 21조 제 23호(사업자) · 제 22조 제 6호(운전자), 여객 시행 규칙 제 44조의 6 제 3항 제 2호(시외 및 전세버스)</li>
<li>출처 문구 [휴게시간 없이 2시간 연속운전한 운수종사자에게 15분 이상의 휴게시간을 보장할 것] ⇒ 화물 제21조 제23호 원문과 글자 그대로 <span style="background:rgba(68,131,97,.14);"><b>일치</b></span></li>
<li>버스 휴식 규정 위치 ⇒ 제44조 · 별표 X, <span style="background:rgba(203,145,47,.15);"><b>제44조의6 본문</b></span></li>
<li>졸음운전을 이름으로 적은 조문 없음 ⇒ 도로교통법 제45조 [과로, 질병 또는 약물의 영향과 그 밖의 사유]에 포함되는 구조</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h4>도로교통법 제45조 <span style="background:rgba(120,120,120,.12);">과로한 때 등의 운전 금지</span></h4>
<p>① 자동차등(개인형 이동장치는 제외한다. 이하 이 조에서 같다) 또는 노면전차의 운전자는 제44조에 따른 술에 취한 상태 외에 과로, 질병 또는 약물의 영향과 그 밖의 사유로 정상적으로 운전하지 못할 우려가 있는 상태에서 자동차등 또는 노면전차를 운전하여서는 아니 된다.</p>
<ul>
<li>4개 항 (제2 ~ 4항 2025. 4. 1. 신설, 제1항 2025. 12. 30. 개정)</li>
<li>제2 ~ 4항: 약물 복용 측정(타액 간이시약검사 등), 불복 시 혈액 채취 등 재측정, 세부 절차 행정안전부령 위임</li>
</ul>
<hr/>
<h4>도로교통법 제49조 제1항 · 시행령 제29조</h4>
<p><b>(1) 제10호 휴대용 전화</b></p>
<p>운전자는 자동차등 또는 노면전차의 운전 중에는 휴대용 전화(자동차용 전화를 포함한다)를 사용하지 아니할 것. 다만, 다음 각 목의 어느 하나에 해당하는 경우에는 그러하지 아니하다.</p>
<ul>
<li><b>예외</b>: 가목 정지 중 · 나목 긴급자동차 운전 · 다목 범죄 · 재해 신고 등 긴급 · 라목 대통령령으로 정하는 장치 이용</li>
</ul>
<p><b>(2) 시행령 제29조 </b><span style="background:rgba(120,120,120,.12);"><b>라목의 장치</b></span></p>
<p>법 제49조제1항제10호라목에서 "대통령령으로 정하는 장치"란 손으로 잡지 아니하고도 휴대용 전화(자동차용 전화를 포함한다)를 사용할 수 있도록 해 주는 장치를 말한다.</p>
<ul>
<li>"손으로 잡지 않고 사용하는 장치" = 법률이 아닌 시행령 문구의 풀이 표현</li>
</ul>
<p><b>(3) 제11호 영상 표시 금지 · 제11호의2 조작 금지</b></p>
<ul>
<li>제11호: 운전자가 볼 수 있는 위치에 영상 표시 금지 → 예외: 정지 중, 장착 · 거치 장치의 지리안내 · 교통정보 영상, 긴급상황 안내 영상, 좌우 · 전후방 확인용 영상</li>
<li>제11호의2: 운전 중 영상표시장치 조작 금지 → 예외: 정지 중, 노면전차 운전자의 운전에 필요한 조작</li>
</ul>
<hr/>
<h4>화물자동차 운수사업법 시행규칙 제21조 · 제22조</h4>
<p><b>(1) 제21조 제23호 </b><span style="background:rgba(120,120,120,.12);"><b>운송사업자 준수사항</b></span></p>
<p>휴게시간 없이 2시간 연속운전한 운수종사자에게 15분 이상의 휴게시간을 보장할 것. 다만, 다음 각 목의 어느 하나에 해당하는 경우에는 1시간까지 연장운행을 하게 할 수 있으며 운행 후 30분 이상의 휴게시간을 보장해야 한다.</p>
<ul>
<li>가목: 다른 화물차 사고 · 고장으로 인한 일시 대체 수송</li>
<li>나목: 천재지변 등 비상사태로 인한 긴급 수송력 증가</li>
<li>다목: 사고 · 고장 · 교통정체 등 불가피한 사유로 휴게시간 확보 불가</li>
</ul>
<p><b>(2) 제22조 제6호 · 제7호 </b><span style="background:rgba(120,120,120,.12);"><b>운수종사자 준수사항</b></span></p>
<p>휴게시간 없이 2시간 연속운전한 후에는 15분 이상의 휴게시간을 가질 것. 다만, 제21조제23호 각 목의 어느 하나에 해당하는 경우에는 1시간까지 연장운행을 할 수 있으며 운행 후 30분 이상의 휴게시간을 가져야 한다.</p>
<ul>
<li>제7호: 도로교통법 제49조 제1항 제10호 · 제11호 · 제11호의2 위반 금지</li>
</ul>
<hr/>
<h4>여객자동차 운수사업법 시행규칙 제44조의6</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항</b></th><th><b>대상</b></th><th><b>기준</b></th></tr></thead><tbody><tr><td>제1항</td><td>시내 · 농어촌 · 마을버스</td><td>1회 운행 종료 후 10분 이상, 운행 2시간 이상 15분, 4시간 이상 30분</td></tr><tr><td>제2항</td><td>마을버스</td><td>조례에 따른 탄력적 휴식시간 가능</td></tr><tr><td>제3항 제1호</td><td>시외 · 전세버스</td><td>1회 운행 종료 · 목적지 도착 후 15분 이상</td></tr><tr><td>제3항 제2호</td><td>시외 · 전세버스</td><td>2시간 연속 운전 시 휴게소 등에서 15분 이상, 불가피 시 1시간 연장 후 30분 이상</td></tr><tr><td>제4항</td><td>노선버스 · 전세버스</td><td>마지막 운행 종료 ~ 다음 첫 운행 8시간 이상 (광역급행형 · 직행좌석형 시내버스 10시간)</td></tr></tbody></table></div>
<p>제3항 제2호: 운수종사자가 휴식시간 없이 2시간 연속 운전한 경우에는 휴게소 등에서 15분 이상의 휴식시간을 보장할 것. 다만, 천재지변, 교통사고, 차량고장 또는 극심한 교통정체 등의 사유로 휴게소 진입이 불가능한 경우 등 연장운행이 필요한 경우에는 1시간까지 연장운행을 하게 할 수 있으며, 운행 후 30분 이상의 휴식시간을 보장할 것</p></div></div>
<h3>주의사항</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>화물</th><th>여객</th></tr></thead><tbody><tr><td>용어</td><td>"휴게시간" · "연속운전"</td><td>"휴식시간" · "연속 운전"</td></tr><tr><td>2시간 운전 15분 휴식 적용 대상</td><td>화물차 전체</td><td>시외 · 전세버스만 (시내 · 농어촌 · 마을버스는 운행 횟수 기준)</td></tr><tr><td>의무 주체</td><td>사업자 보장(제21조) + 운전자 본인(제22조 제6호)</td><td>사업자 보장만</td></tr><tr><td>연장 사유</td><td>3개 목 한정 열거</td><td>"연장운행이 필요한 경우" 포괄 규정</td></tr><tr><td>연장 공통점</td><td>1시간까지 연장 후 30분 이상</td><td>1시간까지 연장 후 30분 이상 (같음)</td></tr></tbody></table></div>
<ul>
<li>기획안 3-2 안내문 "규정상 15분 이상 휴식이 필요합니다" ⇒ 화물차 · 시외 · 전세버스만 해당, 택시는 확인한 조문에 휴식 규정 없음 ⇒ 차종 확정 또는 문구 한정 필요</li>
<li>10.13 임베딩 테스트용으로 임의 작성한 문장 "운수종사자는 2시간 연속 운전 후 15분 이상 휴게시간을 가져야 한다" ⇒ 어느 조문과도 <span style="background:rgba(212,76,71,.13);"><b>불일치</b></span>, 가장 가까운 원문 = 화물 제22조 제6호</li>
<li>시행 예정 개정 ⇒ 인용한 제45조 · 제49조 제1항 제10호 · 제11호 · 제11호의2 = 유예 표시 없음 (시행 중), 같은 법 제44조 · 제47조 · 제160조 등은 2026. 12. 3. ~ 2027. 10. 14. 시행 예정 (인용 대상 X)</li>
</ul>
<h3>졸음운전 예방 자료</h3>
<ul>
<li>치사율 자료별 차이 = 집계 기간 차이 → 인용 시 기간 병기</li>
<li>도로교통공단 자료: "15분" 수치 없음, "2시간마다 휴식" 까지만</li>
<li>미확보: 한국도로공사 · 한국교통안전공단 자체 자료</li>
</ul>
<details class="n-toggle"><summary><b>출처 URL</b></summary><div class="n-tb"><ul>
<li>도로교통법: <a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20261013&amp;ancYnChk=0">law.go.kr 291133</a></li>
<li>도로교통법 시행령: <a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=290387&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20261002&amp;ancYnChk=0">law.go.kr 290387</a></li>
<li>화물자동차 운수사업법 시행규칙: <a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=282123&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20260630&amp;ancYnChk=0">law.go.kr 282123</a></li>
<li>여객자동차 운수사업법 시행규칙: <a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=289863&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20260915&amp;ancYnChk=0">law.go.kr 289863</a></li>
<li>한국도로교통공단 보도자료: <a href="https://www.koroad.or.kr/main/board/6/302605/board_view.do">koroad.or.kr</a></li>
<li>정책브리핑 (소방청): <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148928003">korea.kr 148928003</a></li>
<li>정책브리핑 (국토교통부): <a href="https://www.korea.kr/multi/visualNewsView.do?newsId=148969850">korea.kr 148969850</a></li>
</ul></div></details>
<div class="n-tw"><table class="n-table"><thead><tr><th>자료</th><th>발행</th><th>주요 내용</th><th>이용 조건</th></tr></thead><tbody><tr><td>한국도로교통공단 보도자료</td><td>2025. 4. 11.</td><td>2021 ~ 2023 사고 5,688건, 하루 약 5.2건, 치사율 2.7 (전체 1.4), 7 ~ 8시간 수면, 30 ~ 40분마다 환기, 2시간마다 휴식</td><td>공공누리 표시 없음, 원문 사용 시 공단 확인 필요</td></tr><tr><td>정책브리핑 (소방청)</td><td>2024. 4. 9.</td><td>2019 ~ 2023 사고 10,765건, 100건당 약 2.9명 (다른 대목 2.6명), 2시간에 한 번 15분 휴식, 30 ~ 40분마다 환기</td><td>공공누리 제4유형 (출처표시 · 상업적 이용금지 · 변경금지)</td></tr><tr><td>정책브리핑 (국토교통부)</td><td>2026. 8. 11.</td><td>졸음쉼터 정의 · 시설 · 찾는 방법 · 이용 요령</td><td>공공누리 제4유형</td></tr></tbody></table></div></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>음성 퀴즈용 문장 작성</li>
<li>기준 ⇒ 짧은 한 문장 · 존댓말 서술형, 졸음 예방 행동(휴식 · 졸음쉼터 · 환기 · 차간 거리 · 속도) 내용</li>
</ul></div></div>
<h3>문장 목록</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th><b>문장</b></th><th><b>주제</b></th></tr></thead><tbody><tr><th><b>1</b></th><td>졸리면 쉬어 가겠습니다.</td><td>휴식</td></tr><tr><th><b>2</b></th><td>안전 운전이 최우선입니다.</td><td>안전 운전</td></tr><tr><th><b>3</b></th><td>졸음쉼터에서 쉬어 가겠습니다.</td><td>졸음쉼터</td></tr><tr><th><b>4</b></th><td>앞을 보고 천천히 갑니다.</td><td>전방 주시 · 속도</td></tr><tr><th><b>5</b></th><td>창문을 열고 환기하겠습니다.</td><td>환기</td></tr><tr><th><b>6</b></th><td>차간 거리를 충분히 둡니다.</td><td>차간 거리</td></tr><tr><th><b>7</b></th><td>잠깐 쉬고 다시 출발합니다.</td><td>휴식</td></tr><tr><th><b>8</b></th><td>제한 속도를 꼭 지킵니다.</td><td>속도</td></tr><tr><th><b>9</b></th><td>졸음운전은 절대 안 합니다.</td><td>졸음운전 금지</td></tr><tr><th><b>10</b></th><td>깨어 있는 상태로 운전합니다.</td><td>각성 유지</td></tr></tbody></table></div></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>기사 앱 · 관리자 웹 화면 구성 예시 HTML 작성</li>
<li>이 페이지에는 파일 이름만 기록, HTML 파일 자체는 미첨부 ⇒ Slack 확인</li>
</ul></div></div>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>파일</b></th><th><b>용도</b></th></tr></thead><tbody><tr><td><code>기사 페이지 예시.html</code></td><td>기사 앱 화면 구성 예시</td></tr><tr><td><code>관리자 페이지 예시.html</code></td><td>관리자 웹 화면 구성 예시</td></tr></tbody></table></div></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결정</b> (2026. 10. 14. 확정, 10.13 ~ 14 테스트 근거)</h3>
<ul>
<li>기본 채팅 모델 ⇒ <span style="background:rgba(203,145,47,.15);"><b><code>gemini-3.5-flash-lite</code></b></span></li>
<li><code>gemini-3.8-flash</code> ⇒ 실시간 경고 경로에는 사용 X, 급하지 않은 문장(관리자 보고서 등)의 선택적 고품질 경로로만 검토</li>
<li>임베딩 모델 ⇒ <span style="background:rgba(203,145,47,.15);"><b><code>gemini-embedding-001</code></b></span> (3072차원) 유지</li>
</ul></div></div>
<h3>채팅 모델 비교 (10.13 ~ 14 호출 기록)</h3>
<div class="n-cols"><div class="n-col"><h3><span style="background:rgba(68,131,97,.14);">gemini-3.5-flash-lite</span></h3>
<ul>
<li>호출 21회 모두 첫 시도에 성공</li>
<li>응답 0.7 ~ 28초, 대부분 1 ~ 2초</li>
</ul></div><div class="n-col"><h3><span style="background:rgba(212,76,71,.13);">gemini-3.8-flash</span></h3>
<ul>
<li>503(서버 과부하로 지금 처리 불가라는 응답 코드) · 60초 시간 초과 반복</li>
<li>1분 넘게 응답 없는 경우 발생</li>
<li>무료 등급 하루 20회 한도, 넘으면 429(요청 한도 초과 응답 코드)</li>
</ul></div></div>
<hr/>
<h3>sleep_detector 적용 시 고려사항</h3>
<div class="n-cols"><div class="n-col"><p><span style="background:rgba(203,145,47,.15);"><b>지연 · 실패 대비</b></span></p>
<ul>
<li>채팅 호출 수 분 단위 지연 가능 → 실시간 경보 경로 직접 연결 위험</li>
<li>클라이언트에 <code>timeout</code>(10 ~ 15초) · <code>max_retries</code> 명시</li>
<li>실패 · 지연 시 LLM 요약 없이 숫자만 전달하는 대체 경로</li>
<li>재시도 최소화: 실패한 호출도 한도에 포함되는 것으로 보임</li>
</ul></div><div class="n-col"><p><span style="background:rgba(203,145,47,.15);"><b>하루 한도</b></span></p>
<ul>
<li>졸음 1건당 채팅 호출 (기획안 9-2 기준 추정): 요약 1 + Agent 2 ~ 3 = 3 ~ 4회</li>
<li>하루 20회 한도면 졸음 5 ~ 6건에서 소진</li>
<li><span style="background:rgba(212,76,71,.13);">시연 중 조용한 가짜 전환 위험</span> ⇒ 기획안 대비책(가짜 버전 자동 대체) 작동 시 화면만으로 실제 AI 응답인지 구분 불가</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h4><b>대응 후보</b></h4>
<hr/>
<ul>
<li>시연 당일 사전 호출 자제</li>
<li>응답에 실제 / 가짜 여부 표시 (관리자 웹 또는 로그)</li>
<li>채팅 모델 2개에 호출 분산, 유료 등급 전환</li>
</ul></div></div>
<h3>남은 일 (10.13 당시 기준)</h3>
<ul class="n-todo">
<li>⬜ 핵심 경로 형태 (고정 질의 + LLM 요약 → 규정 2 ~ 3개 → Agent) 테스트</li>
<li>⬜ 개선판으로 나머지 7문항 재실행 · 반복 실행 편차 확인</li>
<li>⬜ 더 많은 문서 · 질의로 검색 품질 평가</li>
<li>⬜ <code>gemini-3.5-flash-lite</code> 하루 한도 · 유료 등급 요금 확인</li>
<li>⬜ 기획안 3-2 휴게 안내문의 차종 확정 또는 문구 한정</li>
</ul></div></div>
