---
id: e3b8f1a411a482478aba012bfe4175a6
제목: RAG · LLM · 음성 퀴즈 서비스 구현 및 MRL 데이터 검증
아이콘: 💙
상위_페이지_id: e848f1a411a4822d8d2101f8228de571
데이터베이스_id: 68d8f1a411a48350962587a2298e3db8
날짜: '2026-10-14'
담당자:
- 장수연
진행_상태: 완료
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">✅</div><div class="n-cb">
<h3>작업 내용 요약</h3>
<ul>
<li>규정 문서 9개 저장소 반영 + <code>rag_service.py</code> 구현 ⇒ 1번째 규정 = 도로교통법 제45조 고정, 차종 4가지 모두 <span style="background:rgba(68,131,97,.14);"><b>정상</b></span></li>
<li><code>llm_service.py</code> 상황 요약 ⇒ 입력에 없는 숫자 거부 · 템플릿 대체, 실제 호출 <span style="background:rgba(68,131,97,.14);"><b>첫 시도 성공</b></span> (약 3초)</li>
<li><code>voice_quiz_service.py</code> 출제 · 채점 ⇒ 받아올림 없는 덧셈 · 한글 숫자 읽기, 시험 <span style="background:rgba(68,131,97,.14);"><b>54 / 54 통과</b></span></li>
<li>MRL Eye Dataset 확인 (84,898장 · 37명) ⇒ 사람 단위 분할 · 눈 자르기 범위 <span style="background:rgba(203,145,47,.15);"><b>S = 1.5W, 중심 0.03S 위</b></span> 확정</li>
<li><code>eye_preprocess.prep_eye</code> 작성 (학습 · 서버 공통 전처리) · 일반 자료 원문 대조 · 말하기 각성 근거 조사</li>
</ul></div></div>
<div class="n-tabs"><div class="n-tabbar"><button class="on">[RAG] 규정 문서</button><button class="">[RAG] 검색 함수</button><button class="">[LLM] 상황 요약</button><button class="">[퀴즈] 출제 · 채점</button><button class="">[CNN] MRL 데이터 확인</button><button class="">[CNN] 눈 자르기 범위</button><button class="">[전처리] prep_eye</button><button class="">[조사] 원문 대조</button><button class="">[조사] 각성 근거 · 인용</button></div><div class="n-tab on"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li><code>sleep_detector_api/knowledge/</code> 에 규정 문서 9개 반영 (법령 6 · 일반 자료 요약본 3)</li>
<li>파일 이름 한글 → 영문, 원본과 md5 <span style="background:rgba(68,131,97,.14);"><b>전부 일치</b></span></li>
<li>9개 전부 넣고 쓰는 곳별로 검색 범위를 코드에서 제한하기로 결정</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>팀장 지시 ⇒ 9개 그대로 또는 핵심 위주 (B 자유)</li>
<li>파일 이름 한글 ⇒ README 규칙 [영문 · 숫자] 와 맞지 않음</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>10.13 검색 품질 저하 원인 = 문서 수가 아니라 법령 · 일반 자료 혼재</li>
<li>1주차 원문 확인본 (<code>D:\scratch\knowledge_draft</code>) 이 한글 이름 그대로</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>새 파일 이름</b></th><th><b>원본</b></th><th><b>종류</b></th></tr></thead><tbody><tr><td><code>law_road_traffic_act_art45.txt</code></td><td>도로교통법 제45조 <span style="background:rgba(120,120,120,.12);">과로 · 질병 · 약물 운전 금지</span></td><td>법령</td></tr><tr><td><code>law_road_traffic_act_art49_1_10_11.txt</code></td><td>도로교통법 제49조 제1항 제10 · 11 · 11의2호 <span style="background:rgba(120,120,120,.12);">휴대전화 · 영상표시장치</span></td><td>법령</td></tr><tr><td><code>law_road_traffic_decree_art29.txt</code></td><td>도로교통법 시행령 제29조 <span style="background:rgba(120,120,120,.12);">손으로 잡지 않는 장치</span></td><td>법령</td></tr><tr><td><code>law_freight_transport_rule_art21_23.txt</code></td><td>화물 시행규칙 제21조 제23호 <span style="background:rgba(120,120,120,.12);">사업자 휴게 보장</span></td><td>법령</td></tr><tr><td><code>law_freight_transport_rule_art22_6_7.txt</code></td><td>화물 시행규칙 제22조 제6 · 7호 <span style="background:rgba(120,120,120,.12);">운전자 휴게 · 휴대전화</span></td><td>법령</td></tr><tr><td><code>law_passenger_transport_rule_art44_6.txt</code></td><td>여객 시행규칙 제44조의6 <span style="background:rgba(120,120,120,.12);">버스 휴식시간</span></td><td>법령</td></tr><tr><td><code>guide_drowsy_driving_koroad_20250411.txt</code></td><td>도로교통공단 보도자료</td><td>일반 자료 (요약본)</td></tr><tr><td><code>guide_drowsy_driving_nfa_20240409.txt</code></td><td>정책브리핑 소방청</td><td>일반 자료 (요약본)</td></tr><tr><td><code>guide_rest_area_molit_20260811.txt</code></td><td>정책브리핑 국토교통부</td><td>일반 자료 (요약본)</td></tr></tbody></table></div>
<ul>
<li><code>law_</code> = 법령 · <code>guide_</code> = 일반 자료 (사람이 보기 위한 구분)</li>
<li>실제 분류 기준 = 파일 이름 X ⇒ <b>첫 줄 머리말 4칸</b> (법령명/자료명 · 조항 · 시행일/발행일 · 출처 URL), 조항 칸 [해당 없음] → 일반 자료</li>
<li><code>knowledge/README.md</code> 재작성 ⇒ 파일 목록 · 머리말 형식 · 주의사항 (2시간 / 15분 적용 범위, 제45조 = 졸음운전 근거, 요약본 이용 조건)</li>
</ul>
<hr/>
<h3>(1) 분할 재현</h3>
<ul>
<li>새 폴더 기준 문서 9 (법령 6) · 조각 27 (법령 16) ⇒ 10.13 보고 수치와 <span style="background:rgba(68,131,97,.14);"><b>같음</b></span></li>
<li>전체 27조각 · 약 5,000자 ⇒ 문서 수가 품질 문제 아님</li>
</ul>
<h3>(2) 9개 전부 vs 핵심만</h3>
<ul>
<li>빼면 쓸 곳이 사라짐
<ul>
<li>제49조 · 시행령 제29조 ⇒ 음성 퀴즈 핸즈프리 근거</li>
<li>통계 · 졸음쉼터 자료 ⇒ 채팅 · 지도 (P2)</li>
</ul>
</li>
<li>혼재 문제는 법령 필터로 이미 해결 (10.13 「[RAG 문제 해결] 자료 혼재」)<br/>⇒ <span style="background:rgba(203,145,47,.15);"><b>파일은 9개 전부 + 쓰는 곳별 검색 범위 제한</b></span></li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>쓰는 곳</b></th><th><b>검색 범위</b></th><th><b>방식</b></th></tr></thead><tbody><tr><td><code>/detect</code> → Agent · 앱 [규정 보기]</td><td>법령 중 졸음 · 휴게 관련만</td><td>제45조 1개 고정 + 휴게 규정 2개 검색</td></tr><tr><td>규정 도우미 채팅 · Agent 도구</td><td>9개 전부</td><td>질문 단어로 법령 / 일반 자료 고르기, 애매하면 법령 3 + 일반 1</td></tr></tbody></table></div>
<h3>고려사항</h3>
<ul>
<li>일반 자료 3개는 요약본 유지 ⇒ 「[조사] 원문 대조」 탭</li>
<li>커밋 <code>07cfe19</code></li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>법령은 필요한 호만 발췌, 조 전체 원문 아님</li>
<li>이후 변경: 11.02 법령 조 전체 원문 · 일반 자료 원문 · 벌칙 조문 추가 → 11개, 11.04 임베딩 <code>gemini-embedding-2</code> 교체</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li><code>services/rag_service.py</code> 구현 ⇒ <code>search_regulations</code> · <code>search_by_text</code> · <code>build_index</code></li>
<li>1번째 규정 = 항상 도로교통법 제45조 ① ⇒ 10.13 [제45조 누락] 문제 <span style="background:rgba(68,131,97,.14);"><b>해결</b></span></li>
<li>차종 없으면 화물 · 여객 규정 1개씩 (팀장 확인)</li>
<li>항목마다 <code>is_real</code> 추가, 색인 첫 생성 약 5초 · 검색 1회 약 0.5초</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>고정 질의 검색만 쓰면 졸음운전 직접 근거 (제45조) 가 순위 밖으로 밀림</li>
<li>비슷한 휴게 조문 여러 개 ⇒ 한 법령에서만 2 ~ 3개 나옴</li>
<li>채팅 질문은 법령 / 일반 자료 중 무엇을 원하는지 다름</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>제45조는 [과로, 질병 또는 약물] 표현 ⇒ [휴게시간] 질의와 표현이 멂</li>
<li>화물 제21조 제23호 · 제22조 제6호 · 여객 제44조의6 ③2호 모두 [2시간 운전 후 15분 휴식]</li>
<li>임베딩 유사도는 문서 권위(법령인지) 를 반영 X</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>함수</b></th><th><b>부르는 곳</b></th><th><b>동작</b></th></tr></thead><tbody><tr><td><code>search_regulations(summary="", vehicle=None, k=3)</code></td><td><code>/detect</code> ⑤ → Agent</td><td>1번째 = 제45조 ①, 나머지 = 법령 · 휴게 주제에서 검색</td></tr><tr><td><code>search_by_text(query, k=4)</code></td><td>채팅 · Agent 도구</td><td>단어 라우팅 → 법령 / 일반 / 둘 다</td></tr><tr><td><code>build_index(force=False)</code></td><td>첫 검색 때 자동</td><td>knowledge → Chroma, 문서 바뀌면 재구축</td></tr></tbody></table></div>
<ul>
<li>결과 형식 = 수업 21차시 그대로 <code>[{title, source, content, is_real}]</code>, 3층 구조 (스위치 → real / mock → 폴백) · <code>_normalize</code></li>
<li>조각 메타데이터
<ul>
<li><code>doc_type</code> = law / guide</li>
<li><code>topic</code> = drowsy / rest / phone / other / guide</li>
<li><code>vehicle</code> = freight / bus_intercity / bus_city / bus / all</li>
</ul>
</li>
<li>호 단위 제목 ⇒ 기존 [제22조 제6호, 제7호] (파일 단위) → [화물자동차 운수사업법 시행규칙 제22조(운수종사자의 준수사항) 제6호], [11의2.] → [제11호의2]</li>
<li>색인 = Chroma 영구 저장 <code>chroma_db/</code> (<code>.gitignore</code> 확인), 코사인
<ul>
<li><code>fingerprint.txt</code> = sha1(분할 버전 + 임베딩 모델 + 파일 이름 · 내용) ⇒ 다르면 지우고 재구축, <code>threading.Lock</code></li>
</ul>
</li>
<li>임베딩 = LangChain <code>OpenAIEmbeddings</code> + Gemini 호환 주소, <code>gemini-embedding-001</code> (3072차원)
<ul>
<li>timeout 15초 · max_retries 1 · chunk_size 100</li>
</ul>
</li>
<li>설정 = <code>_cfg()</code> ⇒ <code>config.py</code> → .env → 기본값 (당시 <code>config.py</code> 가 주석뿐)</li>
<li>대표 규정 (mock) 3개 = 원문 ⇒ 제45조 ① · 화물 제22조 제6호 · 여객 제44조의6 ③2호</li>
</ul>
<hr/>
<h3>(1) 핵심 경로 순서</h3>
<ol>
<li>제45조 drowsy 조각 1개 = 메타데이터 조회 (임베딩 호출 없음)</li>
<li>검색어 [졸음운전 휴게시간 휴식 규정 + LLM 요약] ⇒ law · rest (+ 차종) 상위 10개</li>
<li>법령명별 1개씩 (차종 모름 → 화물 1 + 버스 1), 모자라면 파일별 1개로 채움</li>
</ol>
<h3>(2) 차종별 검색 결과</h3>
<ul>
<li>실제 Gemini 임베딩, 채팅 한도 사용 0</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>vehicle</b></th><th><b>1번째</b></th><th><b>2번째</b></th><th><b>3번째</b></th></tr></thead><tbody><tr><td>freight</td><td>제45조 ①</td><td>화물 제22조 제6호</td><td>화물 제21조 제23호</td></tr><tr><td>bus_intercity</td><td>제45조 ①</td><td>여객 ③2호</td><td>여객 ③1호</td></tr><tr><td>bus_city</td><td>제45조 ①</td><td>여객 ①항</td><td>여객 ②항</td></tr><tr><td>None</td><td>제45조 ①</td><td>여객 ③2호</td><td>화물 제22조 제6호</td></tr></tbody></table></div>
<h3>(3) 채팅 경로</h3>
<ul>
<li>법령 단어 10개 [규정 · 법 · 의무 · 허용 · 금지 · 근거 …] · 일반 단어 9개 [통계 · 치사율 · 예방 · 방법 · 주기 …], 조문당 최대 2개</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>질의</b></th><th><b>1위</b></th></tr></thead><tbody><tr><td>[핸즈프리]</td><td>제49조 제10호 · 시행령 제29조 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr><tr><td>[환기 주기]</td><td>예방 자료 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr><tr><td>[시내버스 휴식]</td><td>여객 제44조의6 ①항 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr></tbody></table></div>
<h3>(4) 실패 경로</h3>
<ul>
<li>결과 형식 assert 통과</li>
<li>가짜 모드 · 키 없음 ⇒ 대표 규정 3개 (<code>is_real</code> False)</li>
<li>FALLBACK 끔 ⇒ 예외 그대로</li>
</ul>
<h3>(5) 팀장 확인 후 수정</h3>
<ul>
<li>팀 결정 [화물차] ⇒ 기본 차종 freight 고정 (<code>9ecebcd</code>)</li>
<li>팀장 답변 [/detect 에 차종 받을 곳 없음 → 없으면 화물 · 여객 둘 다] ⇒ 되돌림 (<code>9def4b1</code>)</li>
<li>팀장 요청 <code>is_real</code> ⇒ <b>항목마다</b> 추가 (검색 결과 True / 대표 규정 False)
<ul>
<li>리스트 모양 유지 → 앱 [규정 보기] 영향 없음, 보고서에는 <code>결과[0]["is_real"]</code></li>
<li>mock 원본 dict 는 복사해서 붙임 (오염 없음)</li>
</ul>
</li>
</ul>
<hr/>
<div class="n-cols"><div class="n-col"><h3><span style="background:rgba(68,131,97,.14);">잘 된 점</span></h3>
<ul>
<li><b>제45조 고정</b> ⇒ 임베딩 없이 메타데이터로 조회, 순위와 무관</li>
<li><b>법령명별 1개</b> ⇒ 같은 내용 휴게 조문 중복 방지</li>
<li><b>문서 바뀌면 자동 재구축</b> ⇒ 지문 비교</li>
</ul></div><div class="n-col"><h3><span style="background:rgba(212,76,71,.13);">문제점</span></h3>
<ul>
<li><b>차종 오분류</b> ⇒ 제44조의6 ④ 본문에 [시내버스] 단어가 있어 bus_city 로 분류<br/>⇒ [노선 여객자동차] 를 먼저 보게 순서 수정</li>
<li><b>임베딩 오류</b> ⇒ <code>check_embedding_ctx_length=True</code> 면 OpenAI 토큰 번호 전송 → Gemini 불가<br/>⇒ False 필수</li>
</ul></div></div>
<h3>고려사항</h3>
<ul>
<li>차종 판별 순서 ⇒ 화물 파일 → freight / [노선 여객자동차] → bus / [시외버스] → bus_intercity / [시내버스 · 마을버스] → bus_city / 그 외 all</li>
<li>커밋 <code>60b0ecf</code> · <code>9ecebcd</code> · <code>9def4b1</code></li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>차종 4가지 · 채팅 질의 3개 소규모 확인</li>
<li>채팅 라우팅 단어 = 10.13 질의를 보고 정한 것 ⇒ 새 표현에도 맞는지 미확인</li>
<li>이후 변경: 11.04 임베딩 <code>gemini-embedding-2</code> 교체</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li><code>services/llm_service.py</code> ⇒ <code>interpret_situation(image_path, eye)</code> → <code>{summary, model, is_real}</code></li>
<li>입력에 없는 숫자 · 영어만 · 빈 답 ⇒ 거부 후 템플릿 문장 <span style="background:rgba(68,131,97,.14);"><b>정상</b></span></li>
<li>실제 호출 1회 ⇒ <code>gemini-3.5-flash-lite</code> 첫 시도 성공, 약 3초</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>10.13 요약 문장 = 숫자 나열 [EAR 0.13 수치와 함께 …]</li>
<li>영어 [microsleep] 혼용</li>
<li>AI 가 숫자를 바꾸거나 지어낼 위험</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>입력을 영어 이름 · 원래 수치 그대로 전달</li>
<li>프롬프트만으로는 숫자 보증 불가 ⇒ [프롬프트는 부탁, 코드는 보증]</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>입력</td><td><code>eye</code> 칸 = <code>reason</code> · <code>closed_sec</code> · <code>perclos</code> · <code>eye_open_prob</code> · <code>ear</code> · <code>sleep_count_10min</code> (기획안 9-1 · 9-4 이름, 없는 칸 생략 가능)</td></tr><tr><td>입력 정리</td><td>졸음 종류 한글 (microsleep → 미세수면, perclos → 피로 누적), PERCLOS → [최근 30초 눈 감은 비율 33%]</td></tr><tr><td>사진</td><td>base64 data URL <code>image_url</code>, 없거나 못 읽으면 숫자만</td></tr><tr><td>모델</td><td><code>gemini-3.5-flash-lite</code> → 실패 시 <code>gemini-3.1-flash-lite</code> <b>1회만</b></td></tr><tr><td>호출 설정</td><td>SDK <code>max_retries=0</code> · timeout 15초 · temperature 0.2 · reasoning_effort low</td></tr><tr><td>프롬프트</td><td>역할 = 운수회사 관제 시스템 요약 담당 / 지시 = 한국어 1 ~ 2문장 · 사진 · 숫자만 · 원인 · 건강 · 감정 추측 금지 · 숫자 바꾸기 · 새 숫자 금지 / 예시 = 기획안 6-1 출력 예 / 형식 = 요약 문장만</td></tr><tr><td>코드 보증</td><td><code>_normalize</code> ⇒ 코드펜스 · [요약:] · 따옴표 제거, 한글 없음 거부, 120자 초과 시 [다.] / [요.] 경계에서 자르기, <b>입력에 없는 숫자 거부</b></td></tr></tbody></table></div>
<ul>
<li>모델 설정 이유 ⇒ 무료 한도 모델당 하루 약 20회 · 실패한 호출도 한도 포함 · <code>gemini-3.8-flash</code> 는 503 (서버 과부하) · 60초 초과 반복 (10.13)</li>
<li>허용 숫자 = 입력값 + 반올림 + 소수 1 · 2자리 + perclos × 100 + 기준 숫자 10 · 30</li>
</ul>
<hr/>
<h3>(1) 템플릿 문장</h3>
<ul>
<li>가짜 모드 · 실패 · 거부 시 사용</li>
<li>미세수면 ⇒ [운전자가 약 2초간 눈을 감은 미세수면 상태로 보입니다. 10분 안에 두 번째 졸음입니다.]</li>
<li>피로 누적 ⇒ [최근 30초 중 41% 동안 눈을 감아 피로가 누적된 상태로 보입니다. …]</li>
<li>숫자 없음 ⇒ [운전자의 졸음이 감지되었습니다.]</li>
<li>서수 한글 (첫 · 두 · 세 · 네 · 다섯), 그 이상은 [N번째]</li>
<li><code>is_real</code> False + <code>model</code> = <code>mock</code> / <code>fallback</code> / <code>모델이름(rejected)</code> ⇒ 조용한 가짜 전환 구분</li>
</ul>
<h3>(2) 정리 함수 시험</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>입력</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td>정상 문장</td><td>그대로 통과 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr><tr><td>코드펜스 + [요약:] + 따옴표</td><td>벗겨서 통과 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr><tr><td>[약 5초간] (입력은 2.1초)</td><td>거부 → 템플릿 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr><tr><td>영어만 · 빈 답</td><td>거부 → 템플릿 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr><tr><td>같은 문장 10번 반복</td><td>문장 끝에서 잘림 <span style="background:rgba(68,131,97,.14);">적절</span></td></tr><tr><td>가짜 모드 · 키 없음</td><td>템플릿 + <code>is_real</code> False <span style="background:rgba(68,131,97,.14);">적절</span></td></tr></tbody></table></div>
<h3>(3) 실제 호출</h3>
<ul>
<li>코드로 그린 눈 감은 얼굴 그림 + 숫자 (2.1초 감김 · 10분 안 두 번째)</li>
<li><code>gemini-3.5-flash-lite</code> 첫 시도 성공 · 약 3초</li>
</ul>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p>운전자가 약 2초간 눈을 감은 미세수면 상태입니다. 10분 안에 두 번째 졸음입니다.</p></div></div>
<ul>
<li>숫자 나열 X · 영어 X · 추측 X ⇒ <span style="background:rgba(68,131,97,.14);"><b>10.13 문제 해결</b></span></li>
</ul>
<h3>고려사항</h3>
<ul>
<li>팀장 <code>detect.py</code> ④ 에서 <code>llm_service.interpret_situation(사진경로, eye)["summary"]</code> 로 사용</li>
<li>보고서 JSON <code>is_real: {llm, rag, agent, driver_voice}</code> (팀장 확정)</li>
<li>커밋 <code>cdc4e19</code></li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>실제 호출 1회 · 그린 그림 사진, 실제 운전자 사진 미확인</li>
<li>숫자 검사는 아라비아 숫자만 ⇒ [두 초] 같은 한글 숫자는 검사 X</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li><code>services/voice_quiz_service.py</code> ⇒ <code>make_quiz</code> · <code>check_answer</code> · <code>get_quiz</code></li>
<li>따라 말하기 문장 10개 → <b>20개</b> (<code>knowledge/voice_quiz/repeat_sentences.txt</code>)</li>
<li>덧셈 = 받아올림 없음, 답 22 ~ 99 / 따라 말하기 = 유사도 0.8 이상</li>
<li>시험 <span style="background:rgba(68,131,97,.14);"><b>54 / 54 통과</b></span></li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>STT 가 숫자를 [2시간] · [두 시간] 등 제각각으로 적음</li>
<li>덧셈 답에 조사가 붙음 [육십팔이요]</li>
<li>운전 중 퀴즈가 너무 어려우면 오히려 부담</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>한국어 숫자 = 아라비아 · 한자어 · 고유어 세 가지</li>
<li>[이요] 의 [이] 가 숫자 2 로 읽힘</li>
<li>작업기억 과제는 속도 저하 · 피로 증가 (Oron-Gilad 외 2008)</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>함수</b></th><th><b>동작</b></th></tr></thead><tbody><tr><td><code>make_quiz(user_id, qtype=None, event_id=None)</code></td><td>문제 1개 → <code>{quiz_id, type, speak, display, listen_sec}</code>, 정답 · event_id 는 서버 메모리에만</td></tr><tr><td><code>check_answer(quiz_id, answer_text)</code></td><td>통과 여부 bool, 채점한 문제 삭제, 없는 문제 → KeyError (<code>quiz.py</code> 404)</td></tr><tr><td><code>get_quiz(quiz_id)</code> <span style="color:#787774;">신규</span></td><td>채점 전 정보 (정답 제외) ⇒ user_id · type · event_id · attempt · display, 없으면 None</td></tr></tbody></table></div>
<ul>
<li>약속된 이름 · 인자 유지, <code>event_id</code> = 기본값 있는 추가 인자 (기획안 9-6 [문제 낼 때 event_id 함께 기억])</li>
<li><code>get_quiz</code> 추가 이유 ⇒ <code>quiz.py</code> 의 404 · 같은 유형 다음 문제 · 결과를 붙일 경고 결정</li>
</ul>
<hr/>
<h3>(1) 따라 말하기 문장</h3>
<ul>
<li>20개 전부 10 ~ 14글자 (띄어쓰기 제외) · 중복 0, 코드로 검사</li>
<li>기준
<ul>
<li><b>숫자 없음</b> ⇒ STT 가 [두 시간] 을 [2시간] 으로 적으면 깨어 있는 기사도 오답</li>
<li>영어 없음 · 흔한 낱말 · 표기 흔들리는 낱말 제외 <span style="background:rgba(120,120,120,.12);"><b>예</b></span> 깜빡이 / 깜박이</li>
<li>안전 다짐 문장 ⇒ 퀴즈 중 스스로 [쉬어 가겠다] 를 소리 내어 말함</li>
</ul>
</li>
<li><span style="background:rgba(120,120,120,.12);"><b>예</b></span> [졸리면 쉬어 가겠습니다] · [졸음쉼터에서 잠깐 쉬겠습니다] · [눈이 감기면 바로 쉬겠습니다] · [안전하게 집으로 돌아가겠습니다]</li>
</ul>
<h3>(2) 출제 규칙</h3>
<ul>
<li>유형 = <code>repeat</code> (따라 말하기) / <code>add</code> (덧셈) 랜덤, qtype 주면 같은 유형 (두 번째 기회 → attempt 2)</li>
<li>덧셈 = 십의 자리 1 ~ 8 · 합 ≤ 9, 일의 자리 1 ~ 8 · 합 ≤ 9 ⇒ <span style="background:rgba(203,145,47,.15);"><b>받아올림 없음</b></span>, 답 22 ~ 99, [이십 더하기 삼십] 같은 쉬운 문제 없음 (5,000문제 검증)</li>
<li>읽을 문장 = 숫자를 <b>한자어 글자</b>로 [이십삼 더하기 사십오. 답을 말해 주세요.]
<ul>
<li>TTS 가 [23] 을 [스물셋] 으로 읽는 혼동 방지, 조사 없이 (기획안 8-3)</li>
</ul>
</li>
<li>첫 문제만 [잠을 깨워 볼게요.] 를 앞에 붙임</li>
<li>같은 기사에게 같은 문장 연달아 금지 ⇒ 200번 출제 시 연속 중복 0 · 20문장 전부 사용</li>
<li>quiz_id = <code>q_</code> + 6자리 16진수, 10분 지난 문제 자동 정리, 서버 재시작 시 사라짐 → 404</li>
<li>화면 방식 (<code>QUIZ_MODE="screen"</code>) ⇒ 덧셈만 + 보기 4개 (정답 · ±1 · ±10 · 자리 바꿈)</li>
</ul>
<h3>(3) 채점 규칙</h3>
<ul>
<li>따라 말하기 ⇒ 공백 · 문장부호 제거 후 <b>1 − 편집 거리 ÷ 제시 문장 글자 수 ≥ 0.8</b>
<ul>
<li>기획안 8-4 공식 직접 계산 (difflib 기본 점수는 공식과 달라서 안 씀, 추가 설치 0)</li>
<li>군말 허용 ⇒ 정답 문장이 답 안에 통째로 있으면 1.0 <span style="background:rgba(120,120,120,.12);"><b>예</b></span> [네, 졸리면 쉬어 가겠습니다]</li>
</ul>
</li>
<li>덧셈 숫자 읽기 ⇒ 아라비아 · 한자어 (일 ~ 구 · 십 · 백) · 고유어 (열 ~ 아흔 · 하나 ~ 아홉) 모두 정수로
<ul>
<li>[68] · [육십팔] · [육십 팔] · [예순여덟] · [60팔] · [육십8] → 68</li>
<li><b>두 자리 이상 수 중 마지막 것</b>만 답 (답은 항상 22 이상) ⇒ [육십팔이요] 의 [이] 무시</li>
<li>문제를 따라 읽어도 정답만 ⇒ [이십삼 더하기 사십오는 육십팔] → 68 / [이십삼 더하기 사십오] → 45 (오답)</li>
</ul>
</li>
<li>무응답 [] → 실패</li>
</ul>
<h3>(4) 시험</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>개수</b></th></tr></thead><tbody><tr><td>한자어 읽기</td><td>7</td></tr><tr><td>숫자 꺼내기</td><td>22</td></tr><tr><td>유사도</td><td>5</td></tr><tr><td>덧셈 조건</td><td>3</td></tr><tr><td>출제 → 채점 흐름</td><td>11</td></tr><tr><td>문장 반복 · 화면 방식 · 기타</td><td>6</td></tr><tr><td><b>합계</b></td><td><span style="background:rgba(68,131,97,.14);"><b>54 / 54</b></span></td></tr></tbody></table></div>
<hr/>
<h3>고려사항</h3>
<ul>
<li><code>quiz.py</code> 사용 순서</li>
</ul>
<pre><code class="language-python">q = voice_quiz_service.get_quiz(body.quiz_id)        # None 이면 404
passed = voice_quiz_service.check_answer(body.quiz_id, body.answer_text)
if not passed and q["attempt"] == 1:
    next_quiz = voice_quiz_service.make_quiz(q["user_id"], q["type"], event_id=q["event_id"])
# 결과는 q["event_id"] 경고의 report.driving_quiz 에</code></pre>
<ul>
<li>커밋 <code>555e09b</code> (문장) · <code>dcb78e9</code> (서비스)</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>당시 <code>config.py</code> 가 주석뿐 ⇒ 기본값 (7초 · 0.8) 으로 시험, main config 값과 같음</li>
<li>실제 STT 결과로는 미확인 (손으로 쓴 답 문장으로 시험)</li>
<li>이후 변경: 10.29 팀장 채점 수정 (<code>_best_window_distance</code> · 숫자 끊어 읽기) · 듣기 시간 7 → 10초</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>MRL Eye Dataset 84,898장 · 37명 · 이름 불통과 0 · 중복 0 · 폴더 라벨 불일치 <span style="background:rgba(68,131,97,.14);"><b>0장</b></span></li>
<li>Kaggle 기존 분할 ⇒ <span style="background:rgba(212,76,71,.13);"><b>37명 전원</b></span>이 train · val · test 에 섞임 → 사용 안 함</li>
<li>사람 단위 분할 + 균형 ⇒ train 16명 · val 10명 · test 11명, 세 구간 감음 <span style="background:rgba(68,131,97,.14);"><b>49.4%</b></span></li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>학습 전 데이터 구성 · 라벨 · 분할 상태 모름</li>
<li>사람별 감음 비율 0.02 ~ 1.00 극단적 (s0007 98% · s0035 3%)</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>Kaggle 분할 = 사진 단위 ⇒ 같은 사람이 train · test 에 동시 존재</li>
<li>사람별 비율 차이 ⇒ [눈] 이 아니라 [누구인지] 로 맞힐 위험</li>
</ul></div></div>
<h3>구현</h3>
<ul>
<li><code>notebooks/eye_cnn.ipynb</code> [1. MRL 데이터 확인] 구간</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>확인 항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>내려받기</td><td>드라이브 연결 · <code>kaggle.json</code> 복사 (내용 출력 X) · Colab 로컬에 약 330MB</td></tr><tr><td>파일 이름 · 라벨</td><td>이름 규칙 · 장수 · 중복 / 폴더 라벨 = 이름 눈 상태 <b>전수</b></td></tr><tr><td>분할 · 피험자</td><td>Kaggle 분할의 사람 섞임 <b>전수</b> / 피험자별 장수 · 클래스 · 안경 · 센서</td></tr><tr><td>사진 형태</td><td>크기 · 흑백 · 가로세로 비 (전수), 눈으로 보기 격자 10종</td></tr><tr><td>밝기 · 자르기</td><td>64×64 밝기 (정규화 후보) · 평균 눈 사진 측정 ⇒ 「[CNN] 눈 자르기 범위」 탭</td></tr><tr><td>분할</td><td>사람 단위 분할 + 균형, 결과표 · 전처리 제안</td></tr></tbody></table></div>
<ul>
<li>사전 검증 ⇒ 같은 이름 규칙 · 폴더 구조의 가짜 MRL 991장으로 셀 전체 실행
<ul>
<li>Windows 경로 분리 → <code>Path(p).parts</code>, pandas 버전 차이 <code>groupby.apply</code> → <code>sample + head(100)</code></li>
</ul>
</li>
</ul>
<hr/>
<h3>(1) 데이터 구성</h3>
<ul>
<li>감음 (sleepy) 41,946 / 뜸 (awake) 42,952</li>
<li>감음만 있는 사람 ⇒ s0004 · s0008</li>
<li>전부 흑백 (L) · 정사각형 · 52 ~ 299px (중간값 87)</li>
<li>센서 01 이 83%, 센서별 크기 84 / 126 / 73px · 밝기 차이</li>
<li>감은 눈 사진이 더 큼 ⇒ 중간값 91 vs 82px</li>
<li>64×64 밝기 평균 0.3426 · 표준편차 0.1024</li>
</ul>
<h3>(2) 사람 단위 분할</h3>
<ul>
<li>1차 ⇒ 장수 큰 사람부터 70 / 15 / 15 목표에 가장 모자란 쪽 배정 → test 감음 <span style="background:rgba(212,76,71,.13);"><b>60.2%</b></span> 치우침</li>
<li>2차 ⇒ 피험자 2명 맞바꾸기, 장수 비율 · 감음 비율이 목표에 가까워지면 교환, 더 안 좋아질 때까지 반복 (결정적)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구간</b></th><th><b>사람</b></th><th><b>장수</b></th><th><b>감음 비율</b></th></tr></thead><tbody><tr><td>train</td><td>16명</td><td>59,560</td><td>49.4%</td></tr><tr><td>val</td><td>10명</td><td>12,724</td><td>49.4%</td></tr><tr><td>test</td><td>11명</td><td>12,614</td><td>49.4%</td></tr></tbody></table></div>
<ul>
<li>저장 ⇒ 드라이브 <code>mrl_check/mrl_person_split.json</code></li>
</ul>
<hr/>
<h3>고려사항</h3>
<ul>
<li>학습은 이 분할로만, Kaggle 분할 사용 X</li>
<li>사진마다 밝기 · 크기 차이 큼 ⇒ 사진마다 정규화 (「[전처리] prep_eye」 탭)</li>
<li>커밋 <code>3840b40</code>, 출력 전부 지우고 올림 (MRL 사진 미포함)</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>MRL = 적외선 흑백 ↔ 서버 = 폰 컬러 ⇒ 데이터 확인만으로는 실제 차이 측정 불가</li>
<li>공식 설명 37명 (남 33 · 여 4) ↔ 파일 이름 집계 (남 32 · 여 5) 불일치</li>
<li>감은 눈 사진이 더 큼 ⇒ 눈 모양 대신 크기를 배울 가능성</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>MRL 평균 눈 사진 측정 ⇒ 뜬 눈 중심 위 53% · 왼쪽 50%, 눈 폭 66%, 눈썹 띠 23%</li>
<li><span style="background:rgba(203,145,47,.15);"><b>한 변 S = 눈꼬리 폭 W × 1.5 정사각형, 중심은 눈 중심보다 0.03S 위</b></span> 확정</li>
<li>서버 <code>crop_eye</code> (A) 와 공유</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>서버가 MRL 과 다른 범위로 눈을 자르면 정확도 급락</li>
<li>첫 측정 ⇒ 세로 위치 <span style="background:rgba(212,76,71,.13);"><b>0%</b></span>, 가로 53% 는 사실상 우연</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>MRL = HOG + SVM 으로 잘라낸 눈 ⇒ 자르기 범위 제각각</li>
<li>첫 측정 방식이 사진 가장자리 비네팅 (어두운 테두리) 을 눈으로 잡음</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>눈으로 보기</td><td>눈 폭 사진 가로의 약 55 ~ 70%, 눈은 가운데보다 약간 아래, 눈썹 포함 사진 많음</td></tr><tr><td>눈 중심</td><td>안쪽 70% 의 가장 어두운 점 (5×5 평균)</td></tr><tr><td>눈 폭</td><td>눈 띠에서 절반 · 20% 깊이 폭 측정</td></tr><tr><td>방식 검증</td><td>정답을 아는 가짜 눈 사진 (정답 53% · 가운데 · 28%)</td></tr></tbody></table></div>
<hr/>
<h3>(1) 측정 방식 검증</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방식</b></th><th><b>가짜 눈 사진 결과</b></th></tr></thead><tbody><tr><td>처음 방식</td><td>눈썹 25% 를 잡음 <span style="background:rgba(212,76,71,.13);">부적절</span></td></tr><tr><td>새 방식</td><td>53% · 50% · 27% (정답 53% · 50% · 28%) <span style="background:rgba(68,131,97,.14);">적절</span></td></tr></tbody></table></div>
<h3>(2) MRL 측정 결과</h3>
<ul>
<li>뜬 눈 중심 ⇒ 위에서 53% · 왼쪽에서 50%</li>
<li>눈 폭 ⇒ 20% 깊이 66% · 절반 깊이 47%</li>
<li>눈썹 띠 ⇒ 23%</li>
</ul>
<h3>(3) 자르기 범위</h3>
<ul>
<li>눈꼬리 폭 W ≈ 사진의 66% ⇒ 사진 한 변 ≈ 1.5W</li>
<li>눈 중심이 사진 가운데보다 3% 아래 ⇒ 자르기 중심을 0.03S 위로<br/>⇒ <span style="background:rgba(203,145,47,.15);"><b>S = 1.5W, 중심 0.03S 위</b></span></li>
</ul>
<h3>고려사항</h3>
<ul>
<li>사진 밖은 가장자리 색으로 채움</li>
<li>그림 선 사라짐 ⇒ 선 굵기 0.4 → 0.8</li>
<li>커밋 <code>1e2ecfa</code> (평균 눈 측정 수정) · <code>126427c</code> (범위 확정)</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>평균 눈 사진 기준 ⇒ 사람 · 센서별 편차는 반영 X</li>
<li>이후 변경: 11.03 AI-Hub 548 컬러 눈 자르기도 같은 범위 사용</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li><code>sleep_detector_api/services/eye_preprocess.py</code> 새 파일 ⇒ 학습 · 서버 공통 전처리</li>
<li><code>prep_eye(eye_img, size=64)</code> (B) 작성 완료, <code>crop_eye(image, eye_points)</code> (A) 입출력 약속만</li>
<li>입력 7종 모두 (64, 64) float32 · 평균 0 · 표준편차 1 <span style="background:rgba(68,131,97,.14);"><b>통과</b></span></li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>학습 (노트북) 과 서버 (<code>face_service.py</code>) 전처리가 하나라도 다르면 정확도 급락 (팀장 지시)</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>노트북 · 서버에 전처리를 따로 쓰면 크기 · 정규화 방식이 어긋나기 쉬움</li>
<li>MRL 적외선 흑백 ↔ 폰 컬러 ⇒ 전체 밝기 차이 큼</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td>파일 규칙</td><td>cv2 · numpy 만 ⇒ FastAPI · MediaPipe · <code>config.py</code> import 금지 (Colab 에 파일만 올려도 동작)</td></tr><tr><td>크기</td><td>인자 (서버 <code>config.CNN_INPUT_SIZE</code> · 노트북 64)</td></tr><tr><td>정규화</td><td>이 파일에서만 (노트북에서 따로 /255 금지)</td></tr><tr><td>증강</td><td>미포함 (학습 때만 → 노트북)</td></tr><tr><td><code>prep_eye</code> 순서</td><td>흑백 → size×size (줄이기 INTER_AREA · 키우기 INTER_LINEAR) → /255 → <b>사진마다 평균 0 · 표준편차 1</b> → float32</td></tr><tr><td>단색 사진</td><td><code>MIN_STD</code> 1e-3 ⇒ 0 나누기 방지</td></tr></tbody></table></div>
<ul>
<li>입력 = 흑백 (H×W) · BGR · BGRA · 1채널, uint8</li>
<li>키우기도 필요한 이유 ⇒ MRL 52px 사진</li>
<li>데이터 전체 값 (0.3426 · 0.1024) 은 주석으로만 남김</li>
<li>Colab 사용 ⇒ 파일 탭 업로드 → <code>from eye_preprocess import prep_eye</code> (비공개 저장소라 clone 대신)</li>
</ul>
<p><b>crop_eye 약속 (A 구현)</b></p>
<ul>
<li>눈 점 = EAR 순서 p1 ~ p6, p1 · p4 = 눈꼬리
<ul>
<li>오른눈 33 · 160 · 158 · 133 · 153 · 144 / 왼눈 362 · 385 · 387 · 263 · 373 · 380</li>
</ul>
</li>
<li>W = 눈꼬리 거리 · S = 1.5W · 중심 0.03S 위 · 사진 밖은 가장자리 색 · 반환 = 정사각형 눈 사진</li>
</ul>
<hr/>
<h3>(1) 시험</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>입력</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td>흑백 · BGR · BGRA · 1채널</td><td>(64, 64) float32 · 평균 0 · 표준편차 1 <span style="background:rgba(68,131,97,.14);">통과</span></td></tr><tr><td>52px · 299px</td><td>같음 <span style="background:rgba(68,131,97,.14);">통과</span></td></tr><tr><td>단색</td><td>전부 0 (오류 없음) <span style="background:rgba(68,131,97,.14);">통과</span></td></tr><tr><td>흑백 vs BGR 같은 사진</td><td>결과 같음 <span style="background:rgba(68,131,97,.14);">통과</span></td></tr><tr><td>import 확인</td><td>cv2 · numpy 만 <span style="background:rgba(68,131,97,.14);">통과</span></td></tr></tbody></table></div>
<h3>고려사항</h3>
<ul>
<li>서버 환경 ⇒ <code>opencv-python-headless</code> 5.0.0.93 (requirements 고정 버전)</li>
<li>커밋 <code>9b4bf18</code></li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>사진마다 정규화 ⇒ 밝기 · 대비 차이는 없애지만 색 · 적외선 질감 차이는 남음</li>
<li>이후 변경: <code>crop_eye</code> 는 A 가 이후 구현</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>일반 자료 3개 = 요약본 유지 결정 (원문 이용 조건 · 검색 품질)</li>
<li>요약본 숫자 · 사실 ⇒ 원문 세 페이지 직접 대조 <span style="background:rgba(68,131,97,.14);"><b>전부 일치</b></span>, 파일 수정 없음</li>
</ul></div></div>
<div class="n-cols"><div class="n-col"><h3>문제</h3>
<ul>
<li>일반 자료만 원문이 아닌 요약본</li>
<li>요약하면서 숫자가 틀렸을 가능성</li>
</ul></div><div class="n-col"><h3>원인</h3>
<ul>
<li>원문 저작권 · 이용 조건 제한</li>
<li>1주차 요약본 작성 후 원문 재대조 안 함</li>
</ul></div></div>
<h3>구현</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>자료</b></th><th><b>원문 이용 조건</b></th></tr></thead><tbody><tr><td>도로교통공단 보도자료</td><td>[ⓒ 2026 KOROAD. All rights reserved.], 공공누리 없음 ⇒ 원문 전재는 허락 필요</td></tr><tr><td>정책브리핑 소방청 · 국토교통부</td><td>텍스트 한정 공공누리 제4유형 (출처표시 · 상업 금지 · 변경 금지)</td></tr></tbody></table></div>
<ul>
<li>숫자 · 사실은 저작권 대상 X ⇒ 사실만 뽑은 요약본이 가장 안전</li>
<li>검색 품질 ⇒ 요약본은 [통계] · [예방수칙] 처럼 주제별로 잘려 조각이 깔끔, 원문은 연락처 · 인사말 섞임</li>
<li>영향 범위 ⇒ 일반 자료는 <code>/detect</code> 핵심 경로에 안 쓰임 (법령만), 채팅 (P2) 전용</li>
</ul>
<hr/>
<h3>(1) 원문 대조</h3>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h4>도로교통공단</h4>
<ul>
<li>2021 ~ 2023년 5,688건 · 하루 약 5.2건 · 12 ~ 18시</li>
<li>치사율 2.7 vs 1.4</li>
<li>3초 = 60km/h 50m · 100km/h 83m</li>
<li>수면 7 ~ 8시간 · 30 ~ 40분 환기 · 2시간마다 휴식 · 졸음운전 알림이, 원자료 경찰청</li>
</ul>
<hr/>
<h4>소방청</h4>
<ul>
<li>2019 ~ 2023년 10,765건 · 100건당 2.9명 (음주 1.5) · 봄철 하루 7건</li>
<li>치사율 2.6 vs 1.4</li>
<li>2시간에 한 번 15분 · 30 ~ 40분 환기 · 이산화탄소 설명</li>
</ul>
<hr/>
<h4>국토교통부</h4>
<ul>
<li>8월 위험 · 졸음쉼터 정의 · 시설 4 · ROAD PLUS · 내비 검색 · 쉬는 요령 4</li>
</ul></div></div>
<ul>
<li>[2.9명과 2.6명 공존] = 원문 그대로 (요약 실수 X, 원문에도 기준 설명 없음)
<p>⇒ <span style="background:rgba(68,131,97,.14);"><b>전부 일치</b></span></p>
</li>
</ul>
<h3>고려사항</h3>
<ul>
<li>통계 인용 시 집계 기간 병기 (10.13 고려사항과 같음)</li>
<li>국토교통부 카드뉴스도 텍스트 본문 있음 (처음 [그림뿐] 으로 잘못 판단)</li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>숫자 · 핵심 사실만 대조, 문장 단위 대조 X</li>
<li>이후 변경: 11.02 일반 자료 3개 모두 원문으로 교체</li>
</ul></div></details></div><div class="n-tab"><div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3><b>결과</b></h3>
<ul>
<li>말하기 과제가 졸린 운전자를 깨운다는 연구 근거 확보 (PubMed 초록 직접 확인)</li>
<li>핵심 = Takayama &amp; Nass (2008) ⇒ [따라 말하기] 와 거의 같은 실험</li>
<li>MRL 출처 표기 = 공식 페이지의 논문 인용 문구</li>
</ul></div></div>
<h3>(1) 말하기 각성 효과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>연구</b></th><th><b>내용</b></th><th><b>우리 설계 근거</b></th></tr></thead><tbody><tr><td>Takayama &amp; Nass (2008, Human Factors, 79명)</td><td>듣기만 vs <b>소리 내어 따라 말하기</b> ⇒ 졸린 운전자는 따라 말할 때 더 안전 · 선호, 안 졸린 운전자 해 없음</td><td><span style="background:rgba(68,131,97,.14);">따라 말하기</span></td></tr><tr><td>Atchley &amp; Chan (2011) · Atchley 외 (2014)</td><td>경계심 최저일 때 말하기 과제 ⇒ 차선 유지 · 뇌파 각성 개선, [필요할 때만 켜는 장치] 제안</td><td>졸음 감지 때만 퀴즈</td></tr><tr><td>Oron-Gilad 외 (2008, 트럭 기사 12명)</td><td>퀴즈 효과 있음, <b>작업기억 과제는 속도 저하 · 피로 증가</b></td><td>받아올림 없는 덧셈</td></tr><tr><td>Gershon 외 (2009)</td><td>효과는 과제가 켜져 있는 동안만</td><td>퀴즈 통과해도 단계 안 내림</td></tr></tbody></table></div>
<ul>
<li><span style="background:rgba(217,115,13,.13);"><b>반대 근거</b></span> 핸즈프리도 인지 부담 (AAA · Strayer)<br/>⇒ 짧은 듣기 시간 · 최대 2문제</li>
<li>정리 페이지: <a class="n-link" href="#sleep_detector/n/76c8f1a411a4828ca8bc017097986f5d">운전 중 음성 퀴즈의 각성 효과(10.14)</a> </li>
</ul>
<h3>(2) MRL 인용 문구</h3>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p>Fusek, R. (2018). Pupil localization using geodesic distance. <i>Advances in Visual Computing (ISVC 2018)</i>, LNCS 11241, pp. 433–444. doi:10.1007/978-3-030-03801-4_38</p></div></div>
<ul>
<li>공식 페이지 = [공개] 만, 라이선스 문구 없음 ⇒ 논문 인용으로 출처 표기</li>
<li>공식 설명으로 확인 ⇒ 적외선 · 37명 · 센서 RealSense / IDS / Aptina · HOG + SVM 으로 잘라낸 눈 사진 (자르기 범위 제각각인 이유)</li>
<li>정리 페이지: <a class="n-link" href="#sleep_detector/n/cd38f1a411a482e597a101f6487025ac">MRL Eye Dataset 인용 문구 및 공식 설명 확인(10.14)</a> </li>
</ul>
<details class="n-toggle"><summary><span style="background:rgba(212,76,71,.13);"><b>한계</b></span></summary><div class="n-tb"><ul>
<li>초록 기준 확인, 논문 전문은 미확인</li>
<li>연구 대부분 운전 시뮬레이터 · 소규모</li>
</ul></div></details></div></div>
