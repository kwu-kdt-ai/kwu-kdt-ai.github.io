---
id: 08a8f1a411a483f3a7498169058da6b8
제목: AI 성능 평가 보고서(1)
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1910
형식: html
---

<p>기준 코드: 앱 <code>eye_monitor.dart</code> / 서버 <code>face_service.py</code> (MediaPipe 및 CNN) / 평가 노트북 <code>notebooks/kpi_eye_accuracy.ipynb</code> (GitHub <code>main</code>)</p>
<div class="n-callout" style="background:rgba(68,131,97,.14);"><div class="n-ci">✅</div><div class="n-cb"><p><b>핵심 요약</b></p>
<ul>
<li><b>평가 대상</b>: ML Kit, MediaPipe, CNN 548 (+ LLM 및 RAG 요약)</li>
<li><b>결과</b>: CNN 548 반쯤 포함 균형 정확도 94.2%, 진짜 졸음 잘못 취소 0/159</li>
<li><b>KPI 1 충족</b>: 판정 방식 6가지를 같은 사진으로 비교, 진짜 졸음 잘못 취소 0/159</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">⚠️</div><div class="n-cb"><p>팀원 5명 대상 측정으로, 시연 확인용 결과</p></div></div>
<h2>1⃣ 평가 방법</h2>
<h3>1-1. 평가 대상</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>AI</b></th><th><b>위치</b></th><th><b>측정 자료</b></th></tr></thead><tbody><tr><td><b>눈 판정</b></td><td>ML Kit 얼굴 인식 (눈 뜸 확률)</td><td>폰</td><td>팀 사진 428장</td></tr><tr><td></td><td>MediaPipe 얼굴 랜드마크 (EAR)</td><td>서버</td><td>팀 사진 428장</td></tr><tr><td></td><td>눈 감김 CNN 548</td><td>서버</td><td>팀 사진 428장, AI-Hub 검증 사진</td></tr><tr><td><b>LLM</b></td><td>규정 챗봇</td><td>서버</td><td>팀원 질문 53개 × 2조건 × 3번 (KPI 4)</td></tr><tr><td><b>Agent</b></td><td>관리자 보고서 및 기사 보고서</td><td>서버</td><td>정답률 미측정 (코드 안전장치로 대응)</td></tr><tr><td><b>검색 (RAG)</b></td><td>규정 검색</td><td>서버</td><td>검색 시험 질문 16개</td></tr></tbody></table></div>
<ul>
<li>이 문서의 중심은 <b>눈 판정 AI 3개</b>. LLM 및 RAG의 평가 방법과 결과는 <a href="04_AI_%EC%84%B1%EB%8A%A5_%ED%8F%89%EA%B0%80_%EB%B3%B4%EA%B3%A0%EC%84%9C_2.md">AI 성능 평가 보고서(2)</a> 참고</li>
<li>관련 KPI: <b>KPI 1</b> (요구사항 NFR-01) 판정 방식별 정확도를 비교하고, 진짜 졸음을 잘못 취소하지 않는다</li>
</ul>
<h3>1-2. 평가 데이터</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>묶음</b></th><th><b>장수</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>기본</b></td><td>428장</td><td>팀원 5명 (a, b, c, d, t). 뜬 눈 160, 반쯤 감음 109, 완전히 감음 159</td></tr><tr><td><b>조건</b></td><td>90장</td><td>마스크 40, 선글라스 20, 고개 숙임 10, 고개 돌림 20</td></tr><tr><td><b>합계</b></td><td>518장</td><td>모두 팀원 동의를 받아 촬영. 원본은 구글 드라이브에만, GitHub에는 숫자만 보관</td></tr></tbody></table></div>
<details class="n-toggle"><summary><b>사람별 장수 (기본 428장)</b></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th><b>사람</b></th><th><b>완전히 감음</b></th><th><b>반쯤 감음</b></th><th><b>뜬 눈</b></th><th><b>합계</b></th></tr></thead><tbody><tr><td><b>a</b></td><td>31</td><td>21</td><td>32</td><td>84</td></tr><tr><td><b>b</b></td><td>32</td><td>22</td><td>32</td><td>86</td></tr><tr><td><b>c</b></td><td>32</td><td>22</td><td>32</td><td>86</td></tr><tr><td><b>d</b></td><td>32</td><td>22</td><td>32</td><td>86</td></tr><tr><td><b>t</b></td><td>32</td><td>22</td><td>32</td><td>86</td></tr><tr><td><b>합계</b></td><td>159</td><td>109</td><td>160</td><td>428</td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary><b>촬영 방식별 장수</b></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th><b>촬영</b></th><th><b>조명</b></th><th><b>완전히 감음</b></th><th><b>반쯤 감음</b></th><th><b>뜬 눈</b></th><th><b>합계</b></th></tr></thead><tbody><tr><td><b>사진</b></td><td>밝음</td><td>50</td><td>25</td><td>50</td><td>125</td></tr><tr><td><b>사진</b></td><td>어두움</td><td>50</td><td>25</td><td>50</td><td>125</td></tr><tr><td><b>영상 프레임</b></td><td>밝음</td><td>29</td><td>29</td><td>30</td><td>88</td></tr><tr><td><b>영상 프레임</b></td><td>어두움</td><td>30</td><td>30</td><td>30</td><td>90</td></tr></tbody></table></div></div></details>
<ul>
<li>사람 표기: a 김세호 팀원, b 장수연 팀원, c 전지혜 팀원, d 권덕윤 팀원, t 박은비 팀장</li>
<li>라벨: 촬영 시 정한 상태 (뜸, 반쯤, 감음), 일부러 지은 표정</li>
<li>영상 프레임은 시연 폰 앱에서 찍히는 크기(눈 폭 약 19px)에 맞춰 사진보다 실제 운행 환경에 가까움</li>
<li>기록: W&amp;B <code>eye-kpi1</code> (숫자, 표, 그래프만, 사진 없음), 노트북 <code>notebooks/kpi_eye_accuracy.ipynb</code></li>
</ul>
<h3>1-3. 평가 지표</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>지표</b></th><th><b>뜻</b></th></tr></thead><tbody><tr><td><b>놓친 비율</b></td><td>감은 눈 (반쯤 포함) 중 '뜸'으로 본 비율. 졸음을 놓치는 쪽이 더 위험해 가장 중요하게 본 지표</td></tr><tr><td><b>오탐률</b></td><td>뜬 눈 중 '감음'으로 본 비율</td></tr><tr><td><b>균형 정확도</b></td><td>(감음 재현율 + 뜸 재현율) ÷ 2. 뜸과 감음 장수가 달라도 공정하게 비교 가능</td></tr><tr><td><b>잘못 취소</b></td><td>서버 2차 확인이 진짜 감은 눈을 '뜸'으로 보고 경고를 취소한 비율</td></tr><tr><td><b>반쯤 감음 취소</b></td><td>서버 2차 확인이 반쯤 감은 눈을 취소한 비율</td></tr></tbody></table></div>
<h3>1-4. 비교 조건</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>채점 두 가지</b></td><td>완전히 감음 = 뜬 눈과 완전히 감은 눈만 (319장) / 반쯤 포함 = 반쯤 감은 눈을 감음 쪽에 넣음 (428장)</td></tr><tr><td><b>비교한 방법 6가지</b></td><td>  • 폰 EAR (ML Kit 윤곽 점)<br/>  • 앱 ML Kit 눈 뜸 확률<br/>  • 서버 EAR (MediaPipe)<br/>  • CNN MRL만<br/>  • CNN 미세조정<br/>  • CNN 548</td></tr><tr><td><b>서버 2차 확인 조합 5가지</b></td><td>  • 서버 EAR만<br/>  • CNN MRL만<br/>  • CNN 미세조정만<br/>  • CNN 미세조정 + EAR<br/>  • CNN 548 + EAR</td></tr><tr><td><b>2차 확인 규칙</b></td><td>CNN 감음 확률 0.3 미만 <b>그리고</b> EAR 0.26 이상일 때만 취소 (둘 다 '확실히 뜸'일 때만)</td></tr><tr><td><b>기준값</b></td><td>서버 EAR 기준을 0.10~0.30으로 바꿔 가며 놓침과 오탐 측정</td></tr></tbody></table></div>
<hr/>
<h2>2⃣ 평가 결과</h2>
<h3>2-1. AI별 결과 요약</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>AI</b></th><th><b>대표 결과</b></th><th><b>상세</b></th></tr></thead><tbody><tr><td><b>ML Kit 얼굴 인식</b></td><td>완전히 감음 100%, 반쯤 포함 88.8%</td><td>2-3</td></tr><tr><td><b>MediaPipe 얼굴 랜드마크 (EAR)</b></td><td>완전히 감음 100%, 반쯤 포함 89.6%</td><td>2-3</td></tr><tr><td><b>눈 감김 CNN 548</b></td><td>반쯤 포함 94.2%, 진짜 졸음 잘못 취소 0/159</td><td>2-3, 2-5</td></tr><tr><td><b>LLM 규정 챗봇</b></td><td>지어낸 조항 26 → 0, 정답률 16% → 94%</td><td><a href="04_AI_%EC%84%B1%EB%8A%A5_%ED%8F%89%EA%B0%80_%EB%B3%B4%EA%B3%A0%EC%84%9C_2.md">AI 성능 평가 보고서(2)</a></td></tr><tr><td><b>Agent 관리자 보고서 및 기사 보고서</b></td><td>정답률 미측정</td><td><a href="04_AI_%EC%84%B1%EB%8A%A5_%ED%8F%89%EA%B0%80_%EB%B3%B4%EA%B3%A0%EC%84%9C_2.md">AI 성능 평가 보고서(2)</a></td></tr><tr><td><b>규정 검색 (RAG)</b></td><td>정답 3위 이내 16/16, MRR 0.948</td><td><a href="04_AI_%EC%84%B1%EB%8A%A5_%ED%8F%89%EA%B0%80_%EB%B3%B4%EA%B3%A0%EC%84%9C_2.md">AI 성능 평가 보고서(2)</a></td></tr></tbody></table></div>
<p>⇒ <b>KPI 1 충족</b>: 판정 방식 6가지를 같은 사진으로 비교, 진짜 졸음 잘못 취소 0/159</p>
<h3>2-2. 값 분포</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>값</b></th><th><b>뜬 눈 (중간값, 범위)</b></th><th><b>반쯤 감음</b></th><th><b>완전히 감음</b></th></tr></thead><tbody><tr><td><b>ML Kit 눈 뜸 확률</b></td><td>0.995 (0.947~0.999)</td><td>0.512 (0.010~0.995)</td><td>0.016 (0.001~0.232)</td></tr><tr><td><b>서버 EAR (MediaPipe)</b></td><td>0.336 (0.263~0.396)</td><td>0.231 (0.109~0.347)</td><td>0.053 (0.013~0.221)</td></tr></tbody></table></div>
<ul>
<li>서버 EAR은 감은 눈 최대 0.221, 뜬 눈 최소 0.263으로 겹치지 않음. 기준 0.23에서 놓침 0/159, 오탐 0/160, 0.26을 넘으면 오탐 발생 시작 (W&amp;B <code>eye-kpi1 / a_kpi1_1103_final548</code> 기준값 곡선, 최종 발표 자료 24쪽)</li>
<li>반쯤 감은 눈은 두 값 모두 전 범위에 분포. ML Kit은 같은 반쯤 감은 눈을 0.01로도, 0.99로도 판단</li>
</ul>
<p>⇒ 완전히 감은 눈은 어느 방법으로도 구분되고, 방법별 차이는 <b>반쯤 감은 눈</b>에서만 발생</p>
<h3>2-3. 방법별 결과 (기본 428장)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>기준</b></th><th><b>완전히 감음 균형 정확도</b></th><th><b>반쯤 포함 균형 정확도</b></th><th><b>반쯤 포함 놓친 비율</b></th><th><b>반쯤 감은 눈만 잡음 (109장)</b></th></tr></thead><tbody><tr><td><b>폰 EAR (ML Kit 윤곽 점)</b></td><td>0.20</td><td>71.1%</td><td>64.9%</td><td>70.1%</td><td>-</td></tr><tr><td><b>앱 ML Kit 눈 뜸 확률</b></td><td>0.4 미만</td><td>100%</td><td>88.8%</td><td>22.4%</td><td>49/109 (45.0%)</td></tr><tr><td><b>서버 EAR (MediaPipe)</b></td><td>0.23 미만</td><td>100%</td><td>89.6%</td><td>20.9%</td><td>53/109 (48.6%)</td></tr><tr><td><b>CNN MRL만</b></td><td>0.4 이상</td><td>100%</td><td>90.1%</td><td>19.8%</td><td>56/109 (51.4%)</td></tr><tr><td><b>CNN 미세조정</b></td><td>0.4 이상</td><td>100%</td><td>89.0%</td><td>22.0%</td><td>50/109 (45.9%)</td></tr><tr><td><b>CNN 548</b></td><td>0.4 이상</td><td>100%</td><td><b>94.2%</b></td><td><b>11.6%</b> (31/268, 95% 범위 8.3~16.0%)</td><td><b>78/109 (71.6%)</b></td></tr></tbody></table></div>
<p>⇒ 반쯤 감은 눈을 다른 방법은 절반 정도 감지, <b>CNN 548만 70% 초과</b></p>
<ul>
<li>폰 EAR은 428장 중 120장에서 값이 나오지 않음 (값이 안 나온 사진의 눈 폭 평균 17.6px, 나온 사진 78.4px). 완전히 감은 눈도 57.9% 놓침</li>
<li>그림: <code>kpi1_miss_rate.png</code> (방법별 놓친 비율, 최종 발표 자료 27쪽)</li>
</ul>
<h3>2-4. CNN 548 혼동 행렬 (반쯤 포함, 428장)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>실제 \ 판정</b></th><th><b>감음</b></th><th><b>뜸</b></th></tr></thead><tbody><tr><td><b>감음 (반쯤 포함 268장)</b></td><td>237</td><td>31 (모두 반쯤 감은 눈)</td></tr><tr><td><b>뜸 (160장)</b></td><td>0</td><td>160</td></tr></tbody></table></div>
<ul>
<li>처음 보는 데이터(AI-Hub 검증 사진)로 측정한 CNN 성능: 균형 정확도 99.4%, 감은 눈 261/261 (<a href="../02_%EC%84%A4%EA%B3%84/04_AI_%EC%84%A4%EA%B3%84%EC%84%9C.md">AI 설계서</a> 5장, <a href="../03_%EA%B0%9C%EB%B0%9C/05_CNN_%EB%8D%B0%EC%9D%B4%ED%84%B0%EC%85%8B_%EC%84%A4%EB%AA%85%EC%84%9C.md">CNN 데이터셋 설명서</a>)</li>
</ul>
<h3>2-5. 서버 2차 확인 조합</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>조합</b></th><th><b>진짜 졸음 잘못 취소</b></th><th><b>반쯤 감음 취소</b></th><th><b>뜬 눈 걸러 냄</b></th></tr></thead><tbody><tr><td><b>서버 EAR만</b></td><td>0/159</td><td>34.9%</td><td>100%</td></tr><tr><td><b>CNN MRL만</b></td><td>0/159</td><td>46.8%</td><td>100%</td></tr><tr><td><b>CNN 미세조정만</b></td><td>0/159</td><td>48.6%</td><td>100%</td></tr><tr><td><b>CNN 미세조정 + EAR</b></td><td>0/159</td><td>26.6%</td><td>100%</td></tr><tr><td><b>CNN 548 + EAR</b></td><td><b>0/159</b> (95% 범위 0~2.4%)</td><td><b>22.9%</b> (25/109)</td><td>159/160</td></tr></tbody></table></div>
<p>⇒ 진짜 졸음 잘못 취소는 모든 조합에서 0, 반쯤 감은 눈 취소는 <b>CNN 548 + EAR</b>이 가장 낮음</p>
<ul>
<li>AI-Hub 검증 사진에서도 감은 눈 잘못 취소 0/900</li>
</ul>
<h3>2-6. 조건 및 오류 사례</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>사례</b></th><th><b>결과</b></th><th><b>원인</b></th></tr></thead><tbody><tr><td><b>고개 숙인 뜬 눈</b></td><td>ML Kit 10/10 감음 (서버 EAR 9/10, CNN 8/10)</td><td>눈이 아닌 각도 문제</td></tr><tr><td><b>고개 돌림</b></td><td>1/20 감음 (앱 0.4)</td><td>옆얼굴 눈 확률 흔들림</td></tr><tr><td><b>웃는 얼굴</b></td><td>앱 24/96, CNN 548 44/96을 감음으로 판단</td><td>볼이 올라가 눈이 가늘어짐</td></tr><tr><td><b>마스크</b></td><td>앱 판정 불가 8/40, 서버 얼굴 미검출 47.6% (AI-Hub, b 측정)</td><td>얼굴 아래가 가려짐</td></tr><tr><td><b>선글라스 + 감은 눈</b></td><td>앱 의심 2/10 (뜬 눈 오탐 0/10)</td><td>눈이 보이지 않는데도 앱이 숫자를 냄</td></tr><tr><td><b>계기판 내려다보기</b></td><td>서버 사진도 감은 눈 (EAR 0.203, CNN 0.998)</td><td>눈꺼풀이 실제로 내려옴</td></tr><tr><td><b>외국인 인터넷 사진 (CEW)</b></td><td>뜬 눈 68% 감음 (EAR도 32% 오판)</td><td>해상도, 촬영 환경 차이</td></tr></tbody></table></div>
<ul>
<li>각 사례에 대한 앱의 대응: <a href="01_%EC%A1%B8%EC%9D%8C_%EA%B0%90%EC%A7%80_%EC%A0%95%ED%99%95%EB%8F%84_%ED%85%8C%EC%8A%A4%ED%8A%B8.md">졸음 감지 정확도 테스트</a> 5, 6장 참고</li>
</ul>
<h3>2-7. 추가로 시험한 방법</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td><b>ML Kit 0.9로 반쯤 감은 눈 감지</b></td><td>사진 82/109를 잡았지만, 실제 폰에서 평소 경고 증가</td></tr><tr><td><b>반쯤 감은 눈을 PERCLOS로 감지</b></td><td>시연 폰 실눈의 0.4 미만 비율 a 100%, c 95.5%, t 2.4% (0.5로 올려도 t 11%)</td></tr><tr><td><b>서버 감김 기준을 사람마다 다르게</b></td><td>반쯤 포함 균형 정확도 89.6% → 88.8% (<a href="02_EAR_%EA%B0%9C%EC%9D%B8_%EA%B8%B0%EC%A4%80_%ED%85%8C%EC%8A%A4%ED%8A%B8.md">EAR 개인 기준 테스트</a> 4-2)</td></tr></tbody></table></div>
<hr/>
<h2>3⃣ 결론</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>위치</b></th><th><b>채택</b></th><th><b>근거 (2장)</b></th></tr></thead><tbody><tr><td><b>앱 1차</b></td><td>ML Kit 눈 뜸 확률 0.4 미만</td><td>완전히 감은 눈 100% (2-3)</td></tr><tr><td><b>서버 EAR</b></td><td>MediaPipe EAR 0.23 미만, 취소 기준 0.26</td><td>뜬 눈과 감은 눈 값이 겹치지 않는 구간 (2-2)</td></tr><tr><td><b>서버 2차 확인</b></td><td>CNN 548 + EAR</td><td>반쯤 포함 94.2%, 잘못 취소 0/159, 반쯤 감음 취소 22.9%로 가장 낮음 (2-3, 2-5)</td></tr><tr><td><b>쓰지 않음</b></td><td>  • 폰 EAR<br/>  • ML Kit 0.9<br/>  • PERCLOS 반쯤 판정<br/>  • 사람별 감김 기준</td><td>2-3, 2-7</td></tr></tbody></table></div>
<hr/>
<h2>4⃣ 한계</h2>
<ul>
<li>기준값을 고른 사진으로 다시 채점. 처음 보는 사람, 차 안, 밤에 대한 성능은 <b>미측정</b></li>
<li>감은 눈은 일부러 꽉 감은 상태로, 실제로 조는 눈은 더 애매할 가능성</li>
<li>사진 수가 적어 95% 범위가 넓음. 놓친 비율 11.6%는 실제로 8.3~16.0% 사이일 가능성</li>
<li>같은 기준이라도 사람마다 여유가 다름. t는 완전히 감아도 ML Kit 중간값이 0.35로 기준 0.4에 근접</li>
<li>선글라스와 계기판 내려다보기는 눈 사진만으로 구분 불가</li>
</ul>
