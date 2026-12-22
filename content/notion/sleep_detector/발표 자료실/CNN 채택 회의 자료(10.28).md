---
id: 3988f1a411a483158f8301114249a730
제목: CNN 채택 회의 자료(10.28)
아이콘: 📋
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 138
---

- **채택 내용:** 서버 확인 단계에 CNN 을 쓸지 (`config.USE_CNN`), 쓴다면 어떤 모델/기준값 (`CNN_MODEL_PATH`/`CNN_CLOSED_PROB`) 결정
- **근거**

<ol><li><p>AI-Hub test (실제 도로 운전자)</p>
</li><li><p>팀 사진 및 영상 프레임 KPI (1) (10/28 결과)</p>
</li></ol>

<ul>
<li><b>결정 기준:</b> AI-Hub 는 적외선 영상이라 폰 카메라와 다름 ⇒ <b><span style="background:rgba(203,145,47,.15);">채택은 팀 사진(KPI (1)) 점수로 정하는 것 추천</span></b> (<code>eye_cnn.ipynb</code> 3-7 한계)</li>
</ul>

---

# **AI-Hub test 비교**

<ul>
<li><b>시행 날짜:</b> 10/27</li>
<li><b>파일 명: </b><code>eye_cnn.ipynb</code> 3-7번</li>
<li><b>테스트 자료</b>: 실제 도로 운전자만, 눈 33,190개</li>
<li><b>기준</b>: 0.5</li>
</ul>

<div class="n-tw"><table class="n-table"><tr><th><b>모델</b></th><th><b>MRL test 정확도</b></th><th><b>AI-Hub 정확도</b></th><th><b>AI-Hub 균형 정확도</b></th><th><b>감음 재현율 / 뜸 재현율</b></th><th><b>감음 정밀도</b></th></tr><tr><td>MRL만<br/>(<code>eye_cnn.pt</code>)</td><td>95.9%</td><td>76.2%</td><td>82.5%</td><td>91.7% / 73.2%</td><td>40.0%</td></tr><tr><td style="background:rgba(212,76,71,.13);"><b>미세조정<br/></b>(<code>eye_cnn_aihub.pt</code>)</td><td style="background:rgba(212,76,71,.13);">96.2%</td><td style="background:rgba(212,76,71,.13);">95.2%</td><td style="background:rgba(212,76,71,.13);"><b>93.8%</b></td><td style="background:rgba(212,76,71,.13);">91.7% / <b>95.9%</b></td><td style="background:rgba(212,76,71,.13);"><b>81.2%</b></td></tr><tr><td>AI-Hub만<br/>(<code>eye_cnn_aihub_only.pt</code>)</td><td>92.9%</td><td>95.0%</td><td>93.4%</td><td>91.1% / 95.8%</td><td>80.8%</td></tr></table></div>

<ul>
<li><b>MRL 데이터만</b> ⇒ 한국인 운전자의 뜬 눈 4개 중 1개 이상을 <b>'감음'</b>으로 봄 → <b><span style="background:rgba(212,76,71,.13);">괜한 졸음 경고</span></b></li>
<li><b>미세조정</b> ⇒ 균형 정확도 <b>82.5% → 93.8%</b>, 뜸 재현율 73.2% → 95.9%, 감음 재현율 91.7% 유지, MRL test 도 떨어지지 않음</li>
<li><b>트럭 운전자 균형 정확도</b> ⇒ MRL만 86.0% → <b><span style="color:#d44c47;">미세조정 96.5%</span></b></li>
</ul>

#### **기준별 미세조정**

| **기준** | **감음 재현율** | **뜸 재현율** | **균형 정확도** | **감음 정밀도** |
| --- | --- | --- | --- | --- |
| 0.4 | 93.2% | 95.1% | **94.1%** | 78.6% |
| 0.5 | 91.7% | 95.9% | 93.8% | 81.2% |

---

# **팀 사진 및 영상 프레임 (KPI (1), 10/28 결과)**

<ul>
<li><b>자료</b>: <code>images/</code> <b>458장</b>
<ul>
<li>영상 프레임 178장</li>
<li>기본 사진 250장</li>
<li>조건 사진 30장 (팀원 5명, 라벨 확인 후 애매한 프레임 2장 지움)</li>
</ul>
</li>
<li><b>계산</b>: 서버 <code>face_service</code> → <code>result_mrl.csv</code> · <code>result_aihub.csv</code> → A의 <code>kpi_eye_accuracy.ipynb</code></li>
<li><b>B 확인 (10/28):</b> <code>eye_cnn.ipynb</code> 4번 구간으로 같은 458장을 다시 계산 → <b>두 모델 모두 458/458장 서버 값과 일치</b> (차이 0.001 이하, CNN 없음 0장) → 서버 CNN 계산이 학습 때와 같은 방식으로 돌고 있음</li>
<li>채점 두 가지: <b><span style="background:rgba(51,126,169,.13);">A. 완전히 감음</span></b><span style="background:rgba(51,126,169,.13);"> (감음 vs 뜸)</span> / <b><span style="background:rgba(217,115,13,.13);">B. 반쯤 감음 포함</span></b><span style="background:rgba(217,115,13,.13);"> (감음 + 반쯤 vs 뜸)</span></li>
</ul>

### **1. 영상 프레임 178장 (기준값 결정용/앱 카메라 크기 360×640)**

<div class="n-tw"><table class="n-table"><tr><th><b>방법 (기준)</b></th><th><b><span style="background:rgba(51,126,169,.13);">A. 놓친 비율</span></b></th><th><b><span style="background:rgba(51,126,169,.13);">A. 균형 정확도</span></b></th><th><b><span style="background:rgba(217,115,13,.13);">B. 놓친 비율</span></b></th><th><b><span style="background:rgba(217,115,13,.13);">B. 균형 정확도</span></b></th><th><b>오탐률</b></th></tr><tr><td>ML Kit 뜸 확률 (&lt; 0.2)</td><td>1.7%</td><td>99.2%</td><td>41.5%</td><td>79.2%</td><td>0%</td></tr><tr><td>ML Kit 뜸 확률 (&lt; 0.25)</td><td>0%</td><td>100%</td><td>39.0%</td><td>80.5%</td><td>0%</td></tr><tr><td>서버 EAR (&lt; 0.20)</td><td>0%</td><td>100%</td><td>39.8%</td><td>80.1%</td><td>0%</td></tr><tr><td>서버 EAR (&lt; 0.23)</td><td>0%</td><td>100%</td><td>32.2%</td><td>83.9%</td><td>0%</td></tr><tr><td>CNN MRL만 (≥ 0.5)</td><td>0%</td><td>100%</td><td>30.5%</td><td>84.7%</td><td>0%</td></tr><tr><td style="background:rgba(212,76,71,.13);">CNN MRL만 (≥ 0.4)</td><td style="background:rgba(212,76,71,.13);">0%</td><td style="background:rgba(212,76,71,.13);">100%</td><td style="background:rgba(212,76,71,.13);"><b>28.0%</b></td><td style="background:rgba(212,76,71,.13);"><b>86.0%</b></td><td style="background:rgba(212,76,71,.13);">0%</td></tr><tr><td><b>CNN 미세조정 (≥ 0.5)</b></td><td>0%</td><td>100%</td><td>34.7%</td><td>82.6%</td><td>0%</td></tr><tr><td><b>CNN 미세조정 (≥ 0.4)</b></td><td>0%</td><td>100%</td><td>33.1%</td><td>83.5%</td><td>0%</td></tr></table></div>

### **2. 전체 428장 (기본 사진 + 영상)**

<table>
<thead>
<tr>
<th><b>방법 (기준)</b></th>
<th><b><span style="background:rgba(51,126,169,.13);">A. 균형 정확도</span></b></th>
<th><b><span style="background:rgba(217,115,13,.13);">B. 균형 정확도</span></b></th>
<th><b>오탐률</b></th>
</tr>
</thead>
<tbody>
<tr>
<td>ML Kit (&lt; 0.2 / &lt; 0.25)</td>
<td>99.7% / 100%</td>
<td>86.9% / 87.5%</td>
<td>0%</td>
</tr>
<tr>
<td>서버 EAR (&lt; 0.20 / &lt; 0.23)</td>
<td>99.4% / 100%</td>
<td>87.1% / 89.6%</td>
<td>0%</td>
</tr>
<tr>
<td>CNN MRL만 (≥ 0.5 / ≥ 0.4)</td>
<td>100% / 100%</td>
<td>89.6% / 90.1%</td>
<td>0%</td>
</tr>
<tr>
<td>CNN 미세조정 (≥ 0.5 / ≥ 0.4)</td>
<td>100% / 100%</td>
<td>88.6% / 89.0%</td>
<td>0%</td>
</tr>
</tbody>
</table>

- 사진 250장만 보면 CNN 네 가지 모두 B 93.3% 로 같음 → 모델 차이는 **영상의 반쯤 감은 눈**에서만 생김

### **3. 영상 프레임 (라벨별 감음 확률 중간값)**

| **라벨** | **ML Kit 뜸 확률** | **서버 EAR** | **CNN MRL만** | **CNN 미세조정** |
| --- | --- | --- | --- | --- |
| closed | 0.019 | 0.059 | 0.997 | 0.998 |
| half | 0.757 | 0.247 | 0.252 | **0.178** |
| open | 0.995 | 0.354 | 0.001 | 0.001 |

### **4. 조건 사진(모두 눈 뜸) — 감음으로 잘못 본 장수**

| **방법 (기준)** | **고개 숙임 (10)** | **고개 돌림 (20)** |
| --- | --- | --- |
| ML Kit (&lt; 0.2 / &lt; 0.25) | 10 / 10 | 0 / 0 |
| 서버 EAR (&lt; 0.20 / &lt; 0.23) | 8 / 9 | 0 / 0 |
| CNN MRL만 (≥ 0.5 / ≥ 0.4) | 7 / 7 | 0 / **1** |
| CNN 미세조정 (≥ 0.5 / ≥ 0.4) | 8 / 8 | 0 / 0 |

### **읽는 법**

<ol>
<li><b>완전히 감은 눈</b>
<ul>
<li><b>CNN 두 모델/두 기준 모두 100%, 오탐 0%<br/></b>→ CNN 은 서버 확인용으로 충분히 믿을 만함 (진짜 졸음을 취소한 경우 0건)</li>
</ul>
</li>
<li><b>반쯤 감은 눈(영상)</b>
<ul>
<li>어느 방법이든 30~40% 를 놓침 ⇒ CNN 이 ML Kit · EAR 보다는 나음 (MRL만 0.4 가 86.0% 로 가장 높음)</li>
<li>미세조정 모델은 반쯤 감은 눈을 더 '뜸' 쪽으로 봄 (중간값 0.178 vs 0.252) → 반쯤 감음 기준에서 MRL만보다 2~2.5%p 낮음</li>
<li>AI-Hub 라벨은 '뜸 / 감음' 둘뿐이라 반쯤 감은 눈은 대개 '뜸' 으로 배운 것으로 보임 (추정)</li>
</ul>
</li>
<li><b>0.4 vs 0.5:</b> 완전히 감음은 같고, 0.4 가 놓친 비율을 0.8~2.5%p 줄임 (반쯤 감음 포함). 미세조정은 0.4 로 낮춰도 <b>오탐 0, 조건 사진 오판 증가 0</b> (MRL만 0.4 는 고개 돌림 1장 오판)</li>
<li><b>고개 숙임은 모든 방법이 '감음' 으로 봄</b> (CNN 도 7~8/10) → CNN 으로 해결 안 됨, A 의 고개 규칙 (숙임 + 얼굴 놓침 → 졸음 의심) 쪽 문제</li>
<li><b>한계:</b> 팀원 5명 · 영상 178장 · 반쯤 감음 59장 → 2%p 차이는 1~2장 차이. 뜬 눈이 너무 뚜렷해서 (확률 0.001) 오탐률은 모두 0% → 오탐 차이는 팀 자료로는 안 보임, <b>오탐은 AI-Hub (MRL만 40% → 미세조정 81% 정밀도)</b> 로 판단</li>
</ol>

**참고: A 추천 앱 · 서버 기준값 (팀장과 결정, CNN 회의와 별개)**

- 앱 `eyeClosedProb` 0.2 → **0.25**, 서버 `EAR_THRESHOLD` 0.2 → **0.23** (지금 값에서 1~2장 놓친 것을 없애는 작은 조정)
- 폰 EAR (`useContourEar`) 은 끔 유지: 전체 균형 정확도 71.1%, 앱 크기 프레임에서 눈 폭 약 17px → 120장은 값이 안 나옴. 노트북 추천 `earClosed` 0.35 는 오탐률 69% → 무시

---

# **결정**

<ul>
<li><b>CNN 채택</b>
<ul>
<li>[x] 예</li>
<li>[ ] 아니오 (→ 아니오면 서버는 EAR 로 확인)
<ul>
<li><b>추천: 예</b> — 완전히 감은 눈 100% · 오탐 0% · 졸음 취소 0건, 반쯤 감은 눈도 EAR 보다 나음</li>
</ul>
</li>
</ul>
</li>
<li><b>모델</b>
<ul>
<li>[x] <code>eye_cnn_aihub.pt</code> (미세조정)</li>
<li>[ ] <code>eye_cnn.pt</code> (MRL만)
<ul>
<li><b>추천: 미세조정</b> — 팀 자료에서는 완전히 감음 동률, 반쯤 감음은 MRL만이 2~2.5%p 높음 (59장 중 1~2장). 대신 팀 자료로는 오탐 차이를 볼 수 없고, 실제 운전자 3만여 개에서 MRL만은 뜬 눈 27% 를 감음으로 봄 (괜한 경고) → 오탐 쪽 근거가 훨씬 큼</li>
<li>🗣 논의: 반쯤 감은 눈을 서버가 '감음' 으로 확정해야 하는지 (앱이 의심한 뒤 서버 확인 단계라서 반쯤 감음을 놓치면 경고 취소)</li>
</ul>
</li>
</ul>
</li>
<li><b>기준값(</b><b><code>CNN_CLOSED_PROB</code></b><b>)</b>
<ul>
<li>
<p>[x] 0.4</p>
</li>
<li>
<p>[ ] 0.5</p>
</li>
<li>
<p><b>제안: 0.4</b> 미세조정 0.4 는 팀 자료에서 오탐 · 조건 사진 오판 증가 없이 영상 놓친 비율 34.7% → 33.1%, AI-Hub 에서도 균형 정확도 최고 (94.1%, 정밀도 81.2% → 78.6%)</p>
</li>
</ul>
</li>
</ul>

# **참고 · 한계**

- AI-Hub 도 적외선 영상 → "외국인 → 한국인" 은 해결, "적외선 → 폰 카메라" 차이는 KPI (1) 로 확인 (완전히 감음 100%)
- 팀 사진 · 영상은 CNN 학습에 쓰지 않음 (평가만)
- 팀 자료는 5명 · 458장 → 몇 %p 차이는 1~2장 차이
- 웹캠 테스트(`webcam_eye_cnn.py`)는 근거 보조용 — 사진 결과의 서버 EAR · CNN 확률과 비슷한지 확인만
- 출처: AI-Hub 「졸음운전 예방을 위한 운전자 상태 정보 영상」 (한국지능정보사회진흥원)
