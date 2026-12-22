---
id: 3988f1a411a483158f8301114249a730
제목: CNN 채택 회의(10.28)
아이콘: 📋
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1330
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🎯</div><div class="n-cb">
<h3>회의 목적</h3>
<ul>
<li><b>결정 사항</b> · 서버 확인 단계의 CNN 사용 여부(<code>config.USE_CNN</code>), 사용 시 모델 · 기준값(<code>CNN_MODEL_PATH</code> / <code>CNN_CLOSED_PROB</code>) 결정</li>
<li><b>근거</b>
<ol>
<li>AI-Hub test (실제 도로 운전자)</li>
<li>팀 사진 및 영상 프레임 KPI ① (10/28 결과)</li>
</ol>
</li>
<li><b>결정 기준</b> · AI-Hub는 적외선 영상으로 휴대폰 카메라와 다름 ⇒ <span style="background:rgba(203,145,47,.15);"><b>채택은 팀 사진(KPI ①) 점수 기준 권장</b></span> (<code>eye_cnn.ipynb</code> 3-7 한계)</li>
</ul>
<pre class="mermaid">flowchart LR
    A["AI-Hub test&lt;br/&gt;실제 도로 운전자 33,190개 눈"] --&gt; C{"CNN 채택 결정"}
    B["팀 사진 · 영상 KPI ①&lt;br/&gt;458장"] --&gt; C
    C --&gt; D["CNN 채택 여부"]
    C --&gt; E["모델 선택"]
    C --&gt; F["기준값"]</pre></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🧪</div><div class="n-cb">
<h3>AI-Hub test 비교</h3>
<ul>
<li><b>시행일</b> · 10/27</li>
<li><b>파일</b> · <code>eye_cnn.ipynb</code> 3-7번</li>
<li><b>시험 자료</b> · 실제 도로 운전자만, 눈 33,190개</li>
<li><b>기준</b> · 0.5</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델</b></th><th><b>MRL test 정확도</b></th><th><b>AI-Hub 정확도</b></th><th><b>AI-Hub 균형 정확도</b></th><th><b>감음 재현율 / 뜸 재현율</b></th><th><b>감음 정밀도</b></th></tr></thead><tbody><tr><th><b>MRL만</b><br/>(<code>eye_cnn.pt</code>)</th><td>95.9%</td><td>76.2%</td><td>82.5%</td><td>91.7% / 73.2%</td><td>40.0%</td></tr><tr><th><b>미세조정</b><br/>(<code>eye_cnn_aihub.pt</code>)</th><td>96.2%</td><td>95.2%</td><td><b>93.8%</b></td><td>91.7% / <b>95.9%</b></td><td><b>81.2%</b></td></tr><tr><th><b>AI-Hub만</b><br/>(<code>eye_cnn_aihub_only.pt</code>)</th><td>92.9%</td><td>95.0%</td><td>93.4%</td><td>91.1% / 95.8%</td><td>80.8%</td></tr></tbody></table></div>
<ul>
<li><b>MRL 데이터만</b> ⇒ 한국인 운전자의 뜬 눈 4개 중 1개 이상을 [감음]으로 판정 ⇒ <span style="background:rgba(212,76,71,.13);"><b>불필요한 졸음 경고</b></span></li>
<li><b>미세조정</b> ⇒ 균형 정확도 <b>82.5% ⇒ 93.8%</b>, 뜸 재현율 73.2% ⇒ 95.9%, 감음 재현율 91.7% 유지, MRL test 성능 저하 없음</li>
<li><b>트럭 운전자 균형 정확도</b> ⇒ MRL만 86.0% ⇒ <b>미세조정 96.5%</b></li>
</ul>
<hr/>
<h4>1️⃣ 기준별 미세조정 결과</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>기준</b></th><th><b>감음 재현율</b></th><th><b>뜸 재현율</b></th><th><b>균형 정확도</b></th><th><b>감음 정밀도</b></th></tr></thead><tbody><tr><th><b>0.4</b></th><td>93.2%</td><td>95.1%</td><td><b>94.1%</b></td><td>78.6%</td></tr><tr><th><b>0.5</b></th><td>91.7%</td><td>95.9%</td><td>93.8%</td><td>81.2%</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📸</div><div class="n-cb">
<h3>팀 사진 및 영상 프레임 (KPI ①, 10/28 결과)</h3>
<ul>
<li><b>자료</b> · <code>images/</code> <b>458장</b>
<ul>
<li>영상 프레임 178장</li>
<li>기본 사진 250장</li>
<li>조건 사진 30장 (팀원 5명, 라벨 확인 후 모호한 프레임 2장 제외)</li>
</ul>
</li>
<li><b>계산 경로</b> · 서버 <code>face_service</code> ⇒ <code>result_mrl.csv</code> · <code>result_aihub.csv</code> ⇒ 김세호의 <code>kpi_eye_accuracy.ipynb</code></li>
<li><b>장수연 확인 (10/28)</b> · <code>eye_cnn.ipynb</code> 4번 구간으로 같은 458장을 재계산 ⇒ <b>두 모델 모두 458/458장 서버 값과 일치</b> (차이 0.001 이하, CNN 미산출 0장) ⇒ 서버 CNN 계산이 학습 시와 같은 방식으로 동작</li>
<li><b>채점 기준 2가지</b> · <span style="background:rgba(51,126,169,.13);"><b>A. 완전히 감음</b></span><span style="background:rgba(51,126,169,.13);"> (감음 vs 뜸)</span> / <span style="background:rgba(217,115,13,.13);"><b>B. 반쯤 감음 포함</b></span><span style="background:rgba(217,115,13,.13);"> (감음 + 반쯤 vs 뜸)</span></li>
</ul>
<hr/>
<h4>1️⃣ 영상 프레임 178장 (기준값 결정용 · 앱 카메라 크기 360×640)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법 (기준)</b></th><th><span style="background:rgba(51,126,169,.13);"><b>A. 놓친 비율</b></span></th><th><span style="background:rgba(51,126,169,.13);"><b>A. 균형 정확도</b></span></th><th><span style="background:rgba(217,115,13,.13);"><b>B. 놓친 비율</b></span></th><th><span style="background:rgba(217,115,13,.13);"><b>B. 균형 정확도</b></span></th><th><b>오탐률</b></th></tr></thead><tbody><tr><th><b>ML Kit 뜸 확률 (&lt; 0.2)</b></th><td>1.7%</td><td>99.2%</td><td>41.5%</td><td>79.2%</td><td>0%</td></tr><tr><th><b>ML Kit 뜸 확률 (&lt; 0.25)</b></th><td>0%</td><td>100%</td><td>39.0%</td><td>80.5%</td><td>0%</td></tr><tr><th><b>서버 EAR (&lt; 0.20)</b></th><td>0%</td><td>100%</td><td>39.8%</td><td>80.1%</td><td>0%</td></tr><tr><th><b>서버 EAR (&lt; 0.23)</b></th><td>0%</td><td>100%</td><td>32.2%</td><td>83.9%</td><td>0%</td></tr><tr><th><b>CNN MRL만 (≥ 0.5)</b></th><td>0%</td><td>100%</td><td>30.5%</td><td>84.7%</td><td>0%</td></tr><tr><th><b>CNN MRL만 (≥ 0.4)</b></th><td>0%</td><td>100%</td><td><b>28.0%</b></td><td><b>86.0%</b></td><td>0%</td></tr><tr><th><b>CNN 미세조정 (≥ 0.5)</b></th><td>0%</td><td>100%</td><td>34.7%</td><td>82.6%</td><td>0%</td></tr><tr><th><b>CNN 미세조정 (≥ 0.4)</b></th><td>0%</td><td>100%</td><td>33.1%</td><td>83.5%</td><td>0%</td></tr></tbody></table></div>
<hr/>
<h4>2️⃣ 전체 428장 (기본 사진 + 영상)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법 (기준)</b></th><th><span style="background:rgba(51,126,169,.13);"><b>A. 균형 정확도</b></span></th><th><span style="background:rgba(217,115,13,.13);"><b>B. 균형 정확도</b></span></th><th><b>오탐률</b></th></tr></thead><tbody><tr><th><b>ML Kit (&lt; 0.2 / &lt; 0.25)</b></th><td>99.7% / 100%</td><td>86.9% / 87.5%</td><td>0%</td></tr><tr><th><b>서버 EAR (&lt; 0.20 / &lt; 0.23)</b></th><td>99.4% / 100%</td><td>87.1% / 89.6%</td><td>0%</td></tr><tr><th><b>CNN MRL만 (≥ 0.5 / ≥ 0.4)</b></th><td>100% / 100%</td><td>89.6% / 90.1%</td><td>0%</td></tr><tr><th><b>CNN 미세조정 (≥ 0.5 / ≥ 0.4)</b></th><td>100% / 100%</td><td>88.6% / 89.0%</td><td>0%</td></tr></tbody></table></div>
<ul>
<li>사진 250장만 보면 CNN 4가지 모두 B 93.3%로 동일 ⇒ 모델 간 차이는 <b>영상의 반쯤 감은 눈</b>에서만 발생</li>
</ul>
<hr/>
<h4>3️⃣ 영상 프레임 · 라벨별 감음 확률 중앙값</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>라벨</b></th><th><b>ML Kit 뜸 확률</b></th><th><b>서버 EAR</b></th><th><b>CNN MRL만</b></th><th><b>CNN 미세조정</b></th></tr></thead><tbody><tr><th><b>closed</b></th><td>0.019</td><td>0.059</td><td>0.997</td><td>0.998</td></tr><tr><th><b>half</b></th><td>0.757</td><td>0.247</td><td>0.252</td><td><b>0.178</b></td></tr><tr><th><b>open</b></th><td>0.995</td><td>0.354</td><td>0.001</td><td>0.001</td></tr></tbody></table></div>
<hr/>
<h4>4️⃣ 조건 사진 (모두 눈 뜸) · 감음으로 오판한 장수</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법 (기준)</b></th><th><b>고개 숙임 (10)</b></th><th><b>고개 돌림 (20)</b></th></tr></thead><tbody><tr><th><b>ML Kit (&lt; 0.2 / &lt; 0.25)</b></th><td>10 / 10</td><td>0 / 0</td></tr><tr><th><b>서버 EAR (&lt; 0.20 / &lt; 0.23)</b></th><td>8 / 9</td><td>0 / 0</td></tr><tr><th><b>CNN MRL만 (≥ 0.5 / ≥ 0.4)</b></th><td>7 / 7</td><td>0 / <b>1</b></td></tr><tr><th><b>CNN 미세조정 (≥ 0.5 / ≥ 0.4)</b></th><td>8 / 8</td><td>0 / 0</td></tr></tbody></table></div>
<hr/>
<h4>5️⃣ 결과 해석</h4>
<ol>
<li><b>완전히 감은 눈</b> · <b>CNN 두 모델 · 두 기준 모두 100%, 오탐 0%</b> ⇒ 서버 확인용으로 충분히 신뢰 가능 (실제 졸음을 취소한 경우 0건)</li>
<li><b>반쯤 감은 눈(영상)</b>
<ul>
<li>모든 방법이 30~40%를 놓침 ⇒ CNN이 ML Kit · EAR보다 우수 (MRL만 0.4가 86.0%로 최고)</li>
<li>미세조정 모델은 반쯤 감은 눈을 더 [뜸] 쪽으로 판단 (중앙값 0.178 vs 0.252) ⇒ 반쯤 감음 기준에서 MRL만보다 2~2.5%p 낮음</li>
<li>AI-Hub 라벨은 [뜸 / 감음] 2가지뿐이라 반쯤 감은 눈을 대부분 [뜸]으로 학습한 것으로 추정</li>
</ul>
</li>
<li><b>0.4 vs 0.5</b> · 완전히 감음은 동일, 0.4가 놓친 비율을 0.8~2.5%p 감소 (반쯤 감음 포함), 미세조정은 0.4로 낮춰도 <b>오탐 0, 조건 사진 오판 증가 0</b> (MRL만 0.4는 고개 돌림 1장 오판)</li>
<li><b>고개 숙임은 모든 방법이 [감음]으로 판단</b> (CNN도 7~8/10) ⇒ CNN으로 해결 불가, 김세호의 고개 규칙(숙임 + 얼굴 미검출 ⇒ 졸음 의심)으로 대응</li>
<li><b>한계</b> · 팀원 5명 · 영상 178장 · 반쯤 감음 59장 ⇒ 2%p 차이는 1~2장 차이, 뜬 눈이 매우 뚜렷해(확률 0.001) 오탐률은 모두 0% ⇒ 팀 자료로는 오탐 차이 확인 불가, <b>오탐은 AI-Hub (MRL만 40% ⇒ 미세조정 81% 정밀도)</b> 기준으로 판단</li>
</ol>
<details class="n-toggle"><summary><b>참고 · 김세호 추천 앱 · 서버 기준값 (박은비와 결정, CNN 회의와 별개)</b></summary><div class="n-tb"><ul>
<li>앱 <code>eyeClosedProb</code> 0.2 ⇒ <b>0.25</b>, 서버 <code>EAR_THRESHOLD</code> 0.2 ⇒ <b>0.23</b> (현재 값에서 놓친 1~2장을 없애는 소폭 조정)</li>
<li>휴대폰 EAR(<code>useContourEar</code>)은 비활성화 유지 · 전체 균형 정확도 71.1%, 앱 크기 프레임에서 눈 폭 약 17px ⇒ 120장은 값 미산출, 노트북 추천 <code>earClosed</code> 0.35는 오탐률 69% ⇒ 미반영</li>
</ul></div></details></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">✅</div><div class="n-cb">
<h3>결정 사항</h3>
<h4>1️⃣ CNN 채택</h4>
<ul class="n-todo">
<li>✅ 예</li>
<li>⬜ 아니오 (⇒ 아니오일 경우 서버는 EAR로 확인)</li>
</ul>
<ul>
<li><b>권장 · 예</b> · 완전히 감은 눈 100% · 오탐 0% · 졸음 취소 0건, 반쯤 감은 눈도 EAR보다 우수</li>
</ul>
<hr/>
<h4>2️⃣ 모델</h4>
<ul class="n-todo">
<li>✅ <code>eye_cnn_aihub.pt</code> (미세조정)</li>
<li>⬜ <code>eye_cnn.pt</code> (MRL만)</li>
</ul>
<ul>
<li><b>권장 · 미세조정</b> · 팀 자료에서는 완전히 감음 동률, 반쯤 감음은 MRL만이 2~2.5%p 높음 (59장 중 1~2장), 다만 팀 자료로는 오탐 차이를 확인할 수 없고 실제 운전자 3만여 개에서 MRL만은 뜬 눈 27%를 감음으로 판단 (불필요한 경고) ⇒ 오탐 측면의 근거가 훨씬 큼</li>
<li>🗣 논의 · 반쯤 감은 눈을 서버가 [감음]으로 확정해야 하는지 (앱이 의심한 뒤의 서버 확인 단계이므로 반쯤 감음을 놓치면 경고 취소)</li>
</ul>
<hr/>
<h4>3️⃣ 기준값 (<code>CNN_CLOSED_PROB</code>)</h4>
<ul class="n-todo">
<li>✅ 0.4</li>
<li>⬜ 0.5</li>
</ul>
<ul>
<li><b>제안 · 0.4</b> · 미세조정 0.4는 팀 자료에서 오탐 · 조건 사진 오판 증가 없이 영상 놓친 비율 34.7% ⇒ 33.1%, AI-Hub에서도 균형 정확도 최고 (94.1%, 정밀도 81.2% ⇒ 78.6%)</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">⚠️</div><div class="n-cb">
<h3>참고 · 한계</h3>
<ul>
<li>AI-Hub도 적외선 영상 ⇒ [외국인 ⇒ 한국인] 차이는 해결, [적외선 ⇒ 휴대폰 카메라] 차이는 KPI ①로 확인 (완전히 감음 100%)</li>
<li>팀 사진 · 영상은 CNN 학습 미사용 (평가 전용)</li>
<li>팀 자료는 5명 · 458장 ⇒ 수 %p 차이는 1~2장 차이</li>
<li>웹캠 테스트(<code>webcam_eye_cnn.py</code>)는 보조 근거 · 사진 결과의 서버 EAR · CNN 확률과 유사한지만 확인</li>
<li>출처 · AI-Hub [졸음운전 예방을 위한 운전자 상태 정보 영상] (한국지능정보사회진흥원)</li>
</ul></div></div>
