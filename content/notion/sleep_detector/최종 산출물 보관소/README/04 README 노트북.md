---
id: 43c8f1a411a4810db172e3cbd3f87059
제목: 04 README 노트북
상위_페이지_id: 6758f1a411a4824eb11b01d3ed8aeff8
순서: 1860
형식: html
---

<blockquote class="n-quote"><p><b>서버 2차 확인용 CNN 학습, 미세조정, 검증 및 실험 기록 / KPI(1) 눈 판정 정확도 / KPI(5) 음성 퀴즈 인식률 / AI-Hub 데이터 준비 / 졸음쉼터 지도 데이터</b></p></blockquote>
<ul>
<li><b>관련 문서</b>
<ul>
<li><a href="01_README_%EC%A0%84%EC%B2%B4.md">전체 README</a></li>
<li><a href="02_README_%EC%84%9C%EB%B2%84.md">서버 README</a></li>
<li><a href="03_README_%EC%95%B1.md">앱 README</a></li>
</ul>
</li>
</ul>
<hr/>
<h1>결과 정리</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>결과</th></tr></thead><tbody><tr><td>서버 채택 모델</td><td><b><code>eye_cnn_548.pt</code></b> (ResNet18, MRL Eye Dataset ⇒ AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 ⇒ AI-Hub 안구 움직임 영상 데이터 단계별 미세조정), 기준 0.4</td></tr><tr><td>한국인 컬러 151명 균형 정확도</td><td>83.1% ⇒ <b>99.4%</b>, 감은 눈 오취소 9.2 ⇒ <b>0%</b></td></tr><tr><td>팀 사진 (KPI(1))</td><td>반쯤 감은 눈 포함 <b>94.2%</b>, 진짜 졸음 오취소 0/159</td></tr><tr><td>처음 보는 데이터 (AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상)</td><td>감은 눈 261/261, CNN 균형 97.3%</td></tr><tr><td>검증</td><td>  • 학습과 시험에 같은 사람 0명<br/>  • 라벨 섞기 49.2% (누수 없음)<br/>  • 노트북 vs 서버 458/458 일치</td></tr></tbody></table></div>
<hr/>
<h1>실행 환경</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>환경</th><th>용도</th></tr></thead><tbody><tr><td>Colab</td><td>Google Colab, T4 GPU</td><td>CNN 학습, 미세조정, Grad-CAM, W&amp;B 기록</td></tr><tr><td>PC</td><td>서버 venv (Python 3.11, mediapipe, opencv, torch)</td><td>  • AI-Hub 다운로드 (국내 IP만 가능)<br/>  • 눈 자르기<br/>  • 서버 판정 그대로 시험</td></tr><tr><td>저장 위치</td><td>본인 구글 드라이브, 저장소 밖 PC 폴더 (<code>D:\aihub173</code>, <code>D:\aihub548</code> 등)</td><td>원본 데이터, 자른 눈, 모델, 사진별 결과 CSV</td></tr><tr><td>실험 기록</td><td>Weights &amp; Biases (<code>eye-cnn</code>, <code>eye-kpi1</code>)</td><td>숫자, 표, 그래프, 설정값</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;1️⃣ PC 다운로드&lt;/b&gt;&lt;br/&gt;&lt;small&gt;AI-Hub API&lt;br/&gt;aihub_crop.py, aihub548.py&lt;/small&gt;"] --&gt; B["&lt;b&gt;2️⃣ PC 눈 자르기&lt;/b&gt;&lt;br/&gt;&lt;small&gt;서버와 같은 MediaPipe, crop_eye&lt;br/&gt;crops_*.npz&lt;/small&gt;"] --&gt; C["&lt;b&gt;3️⃣ 드라이브 업로드&lt;/b&gt;&lt;br/&gt;&lt;small&gt;본인 드라이브만&lt;/small&gt;"] --&gt; D["&lt;b&gt;4️⃣ Colab 학습&lt;/b&gt;&lt;br/&gt;&lt;small&gt;eye_cnn.ipynb&lt;br/&gt;T4, W&amp;B 기록&lt;/small&gt;"] --&gt; E["&lt;b&gt;5️⃣ PC 서버 판정 시험&lt;/b&gt;&lt;br/&gt;&lt;small&gt;aihub548.py eval, team, extra&lt;/small&gt;"] --&gt; F["&lt;b&gt;6️⃣ 서버 반영&lt;/b&gt;&lt;br/&gt;&lt;small&gt;ml_models/, config.py&lt;/small&gt;"]
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E gray
    class F blue</pre>
<blockquote class="n-quote"><p>전처리는 서버와 같은 파일 <code>sleep_detector_api/services/eye_preprocess.py</code> (<code>crop_eye</code>, <code>prep_eye</code>) 사용 ⇒ Colab <code>/content</code>에 업로드 후 사용 (저장소 비공개 시기, git clone 대신)<br/><br/>학습과 서버 전처리 동일 ⇒ 노트북 vs 실제 서버 결과 458 / 458 일치</p></blockquote>
<hr/>
<h1>파일 구성</h1>
<h2>1️⃣ 노트북 (Colab)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>노트북 (Colab)</th><th>담당</th><th>우선</th><th>내용</th><th>결과물</th></tr></thead><tbody><tr><td><code>eye_cnn.ipynb</code></td><td>장수연</td><td>P2</td><td>MRL Eye Dataset ⇒ AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 ⇒ AI-Hub 안구 움직임 영상 데이터 단계별 CNN 학습, 검증, 실험</td><td>  • <code>eye_cnn.pt</code><br/>  • <code>eye_cnn_aihub.pt</code><br/>  • <code>eye_cnn_548.pt</code></td></tr><tr><td><code>eye_personal.ipynb</code></td><td>장수연</td><td>—</td><td>내 뜬 눈 및 감은 눈 사진과 비교하는 개인 기준 모델 실험 (11/05)</td><td>효과 없음 ⇒ 미채택</td></tr><tr><td><code>kpi_eye_accuracy.ipynb</code></td><td>김세호</td><td>P0</td><td>KPI(1) ML Kit, 폰 EAR, 서버 EAR, CNN 판정 정확도 비교 ⇒ 기준값 및 서버 확인 방식 결정</td><td>앱 및 서버 기준값</td></tr></tbody></table></div>
<h2>2️⃣ PC 스크립트 및 기록</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>PC 스크립트 및 기록</th><th>담당</th><th>내용</th></tr></thead><tbody><tr><td><code>aihub_crop.py</code></td><td>장수연</td><td>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 다운로드 (filekey 6개), 라벨 JSON + MediaPipe 눈 점 ⇒ 흑백 96×96 눈 ⇒ <code>crops_*.npz</code></td></tr><tr><td><code>aihub548.py</code></td><td>장수연</td><td>AI-Hub 안구 움직임 영상 데이터 다운로드, 서버 판정 시험, 눈 자르기, 후보 고르기, 최종 비교 (하위 명령 20여 개)</td></tr><tr><td><code>personal_baseline_sim.py</code></td><td>장수연</td><td>숫자(CNN 확률, EAR) 기반 개인 기준 시뮬레이션 (11/05, 효과 없음)</td></tr><tr><td><code>rest_areas_json.py</code></td><td>장수연</td><td>공공데이터포털 「전국졸음쉼터표준데이터」 CSV ⇒ 앱 <code>assets/rest_areas.json</code></td></tr><tr><td><code>new_test_rules.md</code></td><td>장수연</td><td>새 시험지 규칙 (결과 보기 전 커밋), 11/07 최종 시험 결과</td></tr></tbody></table></div>
<hr/>
<h1>데이터 준비 (PC)</h1>
<h2>1️⃣ <code>aihub_crop.py</code></h2>
<blockquote class="n-quote"><p>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상</p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>데이터</td><td>AI-Hub 「졸음운전 예방을 위한 운전자 상태 정보 영상」 (dataSetSn=173), 실제도로 (버스, 승용, 택시, 트럭) + 통제환경, 적외선</td></tr><tr><td>PC에서 하는 이유</td><td>AI-Hub 해외 IP 다운로드 차단 (Colab에서 HTTP 502)</td></tr><tr><td><code>download</code></td><td>filekey 6개, aihubshell과 같은 주소, 헤더, 이어받기 ⇒ tar 풀기 ⇒ <code>.part</code> 합치기</td></tr><tr><td><code>crop</code></td><td>라벨 JSON (Leye, Reye Opened) ⇒ MediaPipe 눈 점 ⇒ <code>crop_eye</code> ⇒ 흑백 96×96 ⇒ <code>eye_npz/crops_*.npz</code>, <code>summary.json</code></td></tr><tr><td>제외 대상</td><td>  • 얼굴 미검출<br/>  • 보이지 않는 눈<br/>  • 눈 중심이 라벨 눈 상자 (50% 확장) 밖</td></tr></tbody></table></div>
<pre><code class="language-bash">sleep_detector_api\venv\Scripts\python.exe notebooks\aihub_crop.py download
sleep_detector_api\venv\Scripts\python.exe notebooks\aihub_crop.py crop --limit 300   # 시험
sleep_detector_api\venv\Scripts\python.exe notebooks\aihub_crop.py crop
# ⇒ D:\aihub173\eye_npz\ 폴더를 드라이브 sleep_detector/aihub_eye/ 에 업로드</code></pre>
<h2>2️⃣ <code>aihub548.py</code></h2>
<blockquote class="n-quote"><p>AI-Hub 안구 움직임 영상 데이터, 서버 판정 시험</p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>데이터</td><td>AI-Hub 「안구 움직임 영상 데이터」 (dataSetSn=548), 한국인 1,510명, 웹캠 RGB 1280×720, 30 / 50cm, 정면 / 좌 / 우, 라벨 open / half / closed</td></tr><tr><td>주의사항</td><td>  • 시선 데이터라 감은 눈이 적음 (Validation G1 28,080장 중 half 478, closed 505)<br/>  • 사람이 아닌 사진 단위 분할 (Validation G1 65명 전원이 Training G1 안에 있음) ⇒ 학습용 자르기에서 Validation 사람 151명 자동 제외</td></tr><tr><td>filekey</td><td>TL 55881, TS_G1_1 55882, TS_G1_2 55883, TS_G2_1 55884, TS_G2_2 55885, TS_U_1 55886, TS_U_2 55887, VL 55888, VS_G1 55889, VS_G2 55890, VS_U_1 55891</td></tr></tbody></table></div>
<pre><code class="language-bash">sleep_detector_api\venv\Scripts\python.exe notebooks\aihub548.py download --keys 55882
sleep_detector_api\venv\Scripts\python.exe notebooks\aihub548.py eval --set val --model eye_cnn_548.pt
sleep_detector_api\venv\Scripts\python.exe notebooks\aihub548.py crop
sleep_detector_api\venv\Scripts\python.exe notebooks\aihub548.py crop --color</code></pre>
<details class="n-toggle"><summary><h3><code>aihub548.py</code> 하위 명령 전체</h3></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>하위 명령</th><th>용도</th></tr></thead><tbody><tr><td><code>download --keys</code></td><td>파일 받기, 풀기, 합치기</td></tr><tr><td><code>eval --set</code> (<code>val_g1</code>, <code>val</code>, <code>train</code>, <code>trainval</code>)</td><td>서버 <code>face_service</code> 그대로 판정 ⇒ 사진별 결과 CSV (저장소 밖)</td></tr><tr><td><code>eval --model</code>, <code>--models</code>, <code>--tta</code>, <code>--scale</code></td><td>다른 모델, 앙상블, 좌우 반전 평균, 해상도 축소 시험</td></tr><tr><td><code>team</code></td><td>팀 사진 및 조건 사진 서버 판정 (묶음 × 라벨 요약)</td></tr><tr><td><code>extra</code></td><td>외부 사진 시험 (AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상, CEW)</td></tr><tr><td><code>crop</code>, <code>crop --color</code></td><td>추가 학습용 흑백 및 컬러 96×96 눈 (사람 단위 train / val 85 : 15, 시드 0)</td></tr><tr><td><code>wrong</code>, <code>curve</code>, <code>cond</code></td><td>틀린 눈 모아 보기, 기준값 곡선, 조건별 보고</td></tr><tr><td><code>pick</code>, <code>final</code>, <code>safety</code>, <code>compare</code></td><td>팀 확정 규칙대로 후보 고르기, 151명 최종, 팀 사진 안전 확인, 새 시험지 비교</td></tr><tr><td><code>wandb</code></td><td>결과 숫자와 묶음 표만 W&amp;B 기록 (<code>set PYTHONUTF8=1</code> 필요)</td></tr></tbody></table></div></div></details>
<h2>3️⃣ <code>rest_areas_json.py</code> (졸음쉼터 지도)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>입력</td><td>공공데이터포털 「전국졸음쉼터표준데이터」 CSV (공공누리)</td></tr><tr><td>출력</td><td><code>sleep_detector_app/assets/rest_areas.json</code> ⇒ <code>map_screen.dart</code>에서 사용 (인터넷 및 API 키 없이 동작)</td></tr><tr><td>추출 열</td><td>졸음쉼터명, 위도, 경도, 도로노선명, 도로노선방향, 소재지 주소, 주차, 화장실, 데이터기준일자</td></tr><tr><td>정리 규칙</td><td>  • 위도 및 경도 없음, 한국 밖 ⇒ 제외 (제외 건수 출력)<br/>  • 이름에 '쉼터'가 없으면 ' 졸음쉼터' 추가<br/>  • 'A기점 + B종점' ⇒ 'B방향'</td></tr><tr><td>갱신</td><td>새 CSV로 스크립트 재실행 ⇒ 파일만 교체, 파이썬 표준 라이브러리만 사용</td></tr></tbody></table></div>
<pre><code class="language-bash">python notebooks\rest_areas_json.py &lt;내려받은 CSV 경로&gt;</code></pre>
<hr/>
<h1><code>eye_cnn.ipynb</code></h1>
<blockquote class="n-quote"><p>CNN 학습</p></blockquote>
<h2>1️⃣ 사용 데이터</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>내용</th><th>사용 단계</th></tr></thead><tbody><tr><td>MRL Eye Dataset (Kaggle)</td><td>외국인 37명, 적외선, 눈만 잘린 흑백 84,898장</td><td>MRL 기본 학습</td></tr><tr><td>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상</td><td>한국인 실제 운전자, 적외선</td><td>1차 미세조정 및 시험</td></tr><tr><td>팀원 사진 및 영상 프레임</td><td>시연 폰 컬러 428장 (학습 미사용)</td><td>서버 값 확인</td></tr><tr><td>AI-Hub 안구 움직임 영상 데이터</td><td>한국인 웹캠 컬러 얼굴, 뜸 / 반쯤 / 감음</td><td>컬러 시험 및 2차 미세조정</td></tr><tr><td>AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상</td><td>한국인, 디스플레이 시청 컬러 영상</td><td>마지막 시험 (1번만)</td></tr><tr><td>CEW</td><td>외국인 인터넷 얼굴 사진 2,423장</td><td>원인 확인만 (판단 미사용)</td></tr></tbody></table></div>
<h2>2️⃣ 단계별 결과</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>MRL Eye Dataset test</th><th>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 (한국인 운전자)</th><th>팀 사진 (KPI(1))</th><th>AI-Hub 안구 움직임 영상 데이터 Validation 151명</th></tr></thead><tbody><tr><td>MRL Eye Dataset만 <code>eye_cnn.pt</code></td><td>95.9%</td><td>82.5% (뜬 눈 4개 중 1개 감음 오판)</td><td>완전히 감은 눈 100%</td><td>—</td></tr><tr><td>미세조정 <code>eye_cnn_aihub.pt</code> (10/28 채택 ⇒ 적외선용 보관)</td><td>96.2%</td><td><b>93.8%</b> (트럭 96.5%)</td><td>완전히 감은 눈 100%, 진짜 졸음 취소 0건</td><td>83.1%</td></tr><tr><td><b>안구 움직임 영상 데이터 미세조정 </b><b><code>eye_cnn_548.pt</code></b><b> (11/03 채택, 서버 사용)</b></td><td>80.8%</td><td>83.0% (적외선 성능 하락)</td><td>완전히 감은 눈 100%, 뜬 눈 오판 0, 반쯤 ⇒ 감음 78/109</td><td><b>99.4%</b> (감은 눈 99.7%, 뜬 눈 오판 0.8%)</td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 420 }
  }
}}%%
xychart-beta
    title "AI-Hub 안구 움직임 영상 데이터 Validation 151명 균형 정확도 (%)"
    x-axis ["eye_cnn_aihub", "eye_cnn_548"]
    y-axis "%" 50 --&gt; 100
    bar [83.1, 0]
    bar [0, 99.4]</pre>
<ul>
<li>지표: 균형 정확도 = (감음 재현율 + 뜸 재현율) ÷ 2</li>
<li>폰 컬러 카메라는 <code>eye_cnn_548.pt</code>, 적외선 카메라는 <code>eye_cnn_aihub.pt</code>로 카메라에 맞춰 모델 선택</li>
</ul>
<h3>실험 항목 구성</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th><th>실행</th></tr></thead><tbody><tr><td>MRL 데이터 확인</td><td>MRL Eye Dataset 장수, 라벨, 분할, 크기, 눈 위치 확인 및 사람 단위 분할</td><td>Colab</td></tr><tr><td>MRL 기본 학습</td><td>MRL Eye Dataset 학습 ⇒ <code>eye_cnn.pt</code></td><td>Colab T4</td></tr><tr><td>1차 미세조정</td><td>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 미세조정 ⇒ <code>eye_cnn_aihub.pt</code>, Grad-CAM</td><td>자르기 PC, 학습 Colab</td></tr><tr><td>서버 값 확인</td><td>팀 사진 CNN 확률과 서버 값 일치 확인</td><td>Colab 또는 PC</td></tr><tr><td>실험 기록</td><td>W&amp;B 기록 (<code>eye-cnn</code>), 시드 비교</td><td>Colab</td></tr><tr><td>컬러 시험</td><td>AI-Hub 안구 움직임 영상 데이터 컬러 사진 시험</td><td>PC</td></tr><tr><td>2차 미세조정</td><td>AI-Hub 안구 움직임 영상 데이터 미세조정 ⇒ <code>eye_cnn_548.pt</code></td><td>자르기 및 시험 PC, 학습 Colab</td></tr><tr><td>상황 증강 및 앙상블</td><td>상황별 증강 (색온도, 밤, 역광, 그림자, 안경 반사, 흔들림, 저해상도, JPEG) + 모델 3개 앙상블</td><td>Colab + PC</td></tr><tr><td>누수 및 원인 점검</td><td>의심 확인 (라벨 섞기, Grad-CAM), 좌우 반전 평균, 적외선 섞기, 틀린 사진</td><td>Colab + PC</td></tr><tr><td>PC 시험 정리</td><td>기준값 곡선, 보고 형식, 조건별, CEW 원인</td><td>PC 결과 CSV</td></tr><tr><td>정규화 5-fold</td><td>정규화 4가지 × 사람 단위 5-fold</td><td>Colab</td></tr><tr><td>세로 누르기 실험</td><td><code>vscale</code> 설정 5개 × MRL Eye Dataset ⇒ AI-Hub 졸음운전 ⇒ AI-Hub 안구 움직임 재학습</td><td>Colab + PC</td></tr><tr><td>반쯤 감은 눈 학습</td><td><code>half1</code>, <code>half05</code>, <code>focal</code>, <code>cw65</code>, <code>res96</code></td><td>Colab + PC</td></tr></tbody></table></div>
<h3>전처리 및 학습 설정</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>서버 (폰 얼굴 사진)</th><th>학습 (눈 사진)</th></tr></thead><tbody><tr><td>자르기 <code>crop_eye</code></td><td>MediaPipe 눈꼬리 점 (33, 133 / 362, 263) 폭 W ⇒ 한 변 1.5W 정사각형, 중심 0.03S 위</td><td>MRL Eye Dataset 없음 (이미 잘림), AI-Hub는 같은 함수</td></tr><tr><td><code>prep_eye</code></td><td>흑백 ⇒ 64×64 (<code>INTER_AREA</code>) ⇒ 사진별 평균 0, 표준편차 1</td><td>같음</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>모델</td><td>torchvision ResNet18, ImageNet 사전학습, 출력 1개 = 감음 확률 (라벨 감음 1 / 뜸 0)</td></tr><tr><td>기본 학습</td><td>AdamW (lr 3e-4, weight decay 1e-4), Cosine, 배치 256, 최대 12 에포크, 조기 종료</td></tr><tr><td>미세조정</td><td>lr 3e-5, 최대 5 에포크, val 손실 2번 연속 악화 시 종료, 감음 : 뜸 반반 뽑기 (<code>WeightedRandomSampler</code>)</td></tr><tr><td>증강 (train만)</td><td>크기 ±15%, 위치 ±5%, 회전 ±10°, 좌우 반전, 감마, 흐림, 잡음</td></tr><tr><td>이어 하기</td><td>매 에포크 <code>last.pt</code>, <code>best_state.pt</code> 드라이브 저장</td></tr><tr><td>저장 형식</td><td>torchvision 이름 그대로 <code>state_dict</code>, 44.8MB, <code>weights_only=True</code> 로딩 확인</td></tr><tr><td>속도</td><td>CPU 눈 1개 약 5ms (개발 PC) ~ 13ms (Colab)</td></tr></tbody></table></div>
<details class="n-toggle"><summary><h3>단계별 학습 상세</h3></summary><div class="n-tb"><p><b>MRL Eye Dataset 학습</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>값</th></tr></thead><tbody><tr><td>데이터 확인</td><td>84,898장, 라벨 불일치 0, Kaggle 기존 분할은 37명 전원 섞임 ⇒ 사람 단위 재분할</td></tr><tr><td>분할</td><td>train 16명 59,560 / val 10명 12,724 / test 11명 12,614, 세 구간 감음 49.4%</td></tr><tr><td>학습</td><td>4 에포크 조기 종료, 1 에포크 가중치 최고, val 손실 0.0986</td></tr><tr><td>test</td><td>정확도 95.9%, 감음 재현율 97.5%, 뜸 재현율 94.4%</td></tr></tbody></table></div>
<p><b>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 미세조정 (test = 실제 도로 운전자 눈 33,190개)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>균형 정확도</th><th>감음 재현율 / 뜸 재현율</th><th>감음 정밀도</th></tr></thead><tbody><tr><td>MRL Eye Dataset만</td><td>82.5%</td><td>91.7% / 73.2%</td><td>40.0%</td></tr><tr><td><b>미세조정</b></td><td><b>93.8%</b></td><td>91.7% / 95.9%</td><td>81.2%</td></tr><tr><td>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상만</td><td>93.4%</td><td>91.1% / 95.8%</td><td>80.8% (MRL Eye Dataset test 92.9%로 하락)</td></tr></tbody></table></div>
<ul>
<li>트럭 96.5%</li>
<li>마스크 착용 93.2% (영향 거의 없음)</li>
<li>안경 착용 91.3% (렌즈 반사로 약 4%p 낮음)</li>
<li>기준값 0.4 채택 (균형 94.1%)</li>
<li>같은 코드로 재학습한 MRL Eye Dataset 모델은 반대 방향으로 틀림 (감은 눈 3개 중 1개 놓침) ⇒ MRL Eye Dataset 단독 학습의 불안정성 확인</li>
</ul>
<p><b>AI-Hub 안구 움직임 영상 데이터 미세조정</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>기존 <code>eye_cnn_aihub.pt</code></th><th><b><code>eye_cnn_548.pt</code></b></th></tr></thead><tbody><tr><td>안구 움직임 영상 데이터 val 균형 (0.4)</td><td>76.1%</td><td><b>97.9%</b></td></tr><tr><td>Validation 151명 균형 (서버 판정)</td><td>83.1%</td><td><b>99.4%</b></td></tr><tr><td>151명 감은 눈 취소</td><td>9.2%</td><td><b>0.0%</b></td></tr><tr><td>151명 반쯤 감은 눈 취소</td><td>61.5%</td><td>43.6%</td></tr><tr><td>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 test 균형</td><td>94.1%</td><td>83.0% (하락)</td></tr></tbody></table></div>
<ul>
<li>컬러 시험에서 감은 눈을 59.5%만 감음으로 판정 (균형 79.7%) ⇒ 기준 90% 미만 ⇒ 추가 학습</li>
<li>반쯤 감은 눈은 학습 제외 (11/03 결정)</li>
</ul></div></details>
<h3>후보 비교 및 마지막 시험</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>151명 균형</th><th>151명 감은 눈 취소</th><th>151명 뜬 눈 오경보</th><th>졸음운전 영상 적외선</th><th>CPU ms</th></tr></thead><tbody><tr><td><b><code>eye_cnn_548</code></b><b> (현재)</b></td><td>99.4%</td><td>0.0%</td><td>3.2%</td><td>83.0%</td><td>21</td></tr><tr><td><code>resnet18</code> (상황 증강)</td><td>99.2%</td><td>0.2%</td><td>3.9%</td><td>83.3%</td><td>29</td></tr><tr><td><code>effb0</code></td><td>99.4%</td><td>0.6%</td><td>3.3%</td><td>76.6%</td><td>24</td></tr><tr><td>앙상블 3개</td><td>99.4%</td><td>0.2%</td><td>3.3%</td><td>78.8%</td><td>65</td></tr><tr><td><code>resnet18_ir</code> (+ 졸음운전 영상 30%)</td><td>99.3%</td><td>0.2%</td><td>3.5%</td><td>93.7%</td><td>21</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>마지막 시험 (AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상, 6명)</th><th>감은 눈 취소</th><th>뜬 눈 오경보</th><th>CNN 균형</th></tr></thead><tbody><tr><td><b><code>eye_cnn_548</code></b></td><td>0.0%</td><td>41.9%</td><td><b>97.3%</b></td></tr><tr><td><code>resnet18_ir</code></td><td>0.0%</td><td>48.8%</td><td>89.4%</td></tr></tbody></table></div>
<ul>
<li>판정: 현재 모델 유지 (11/03), 디스플레이 시청자 시선 및 안구 움직임 영상의 뜬 눈 오경보 대부분은 화면 내려다보기로 EAR이 작아진 영향</li>
</ul>
<p><b>디스플레이 시청자 시선 및 안구 움직임 영상 세부</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>뜬 눈 오경보 (서버)</th><th>CNN 단독 뜬 눈 ⇒ 감음</th><th>EAR 단독 (0.26 미만)</th></tr></thead><tbody><tr><td><b><code>eye_cnn_548</code></b></td><td>41.9%</td><td>5.4%</td><td>41.0%</td></tr><tr><td><code>resnet18_ir</code></td><td>48.8%</td><td>21.1%</td><td>41.0%</td></tr><tr><td><code>eye_cnn_aihub</code> (비교만)</td><td>41.5%</td><td>1.5%</td><td>41.0%</td></tr></tbody></table></div>
<ul>
<li>감은 눈 취소는 세 모델 모두 0/261</li>
<li>오경보 대부분은 EAR 영향 (화면을 눈만 내려 보면 눈꺼풀이 내려와 EAR 감소), 고개 각도로는 구분 불가 (11/07 확인)</li>
<li>사람 및 기기별 차이 큼
<ul>
<li>152번 69.6%, 155번 6.8%</li>
<li>차량 LCD 63.2%, 노트북 49.5%, 태블릿 10.2%</li>
</ul>
</li>
</ul>
<h3>누수 및 원인 점검, 팀 사진 조건별 결과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>점검</th><th>결과</th></tr></thead><tbody><tr><td>학습과 시험의 같은 사람 및 같은 사진</td><td>0명, 0장</td></tr><tr><td>사람 단위 부트스트랩 95% 범위</td><td>99.2 ~ 99.7%</td></tr><tr><td>라벨 섞기 학습</td><td>49.2% ⇒ 다른 단서로 새는 곳 없음</td></tr><tr><td>Grad-CAM</td><td>눈꺼풀과 눈동자 위주 판단 확인</td></tr><tr><td>틀린 사진 직접 검토</td><td>60장 중 57장이 라벨 오류</td></tr><tr><td>좌우 반전 평균</td><td>±0.3%p ⇒ 미사용</td></tr><tr><td>CEW 원인</td><td>눈 폭 16px (안구 움직임 영상 데이터 46px, 팀 사진 83px), 안구 움직임 영상 데이터를 같은 크기로 줄이면 CNN 오경보 0.9 ⇒ 6.3% ⇒ 해상도 영향 확인, 앱에서는 드문 조건 ⇒ 판단 데이터에서 제외</td></tr></tbody></table></div>
<p><b>팀 사진 조건별 결과 (</b><b><code>eye_cnn_548</code></b><b>, 518장)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>조건</th><th>감은 눈 취소</th><th>뜬 눈 오경보</th><th>판정 불가</th></tr></thead><tbody><tr><td>기본 (밝은 곳 + 어두운 곳)</td><td>0/159</td><td>1/160 (0.6%)</td><td>0</td></tr><tr><td>고개 돌림</td><td>—</td><td>0/20</td><td>0</td></tr><tr><td>고개 숙임</td><td>—</td><td>10/10 (100%)</td><td>0</td></tr><tr><td>마스크</td><td>0/19</td><td>4/19 (21.1%)</td><td>2</td></tr><tr><td>선글라스</td><td>0/10</td><td>6/10 (60.0%)</td><td>0</td></tr></tbody></table></div>
<ul>
<li>기본 사진 반쯤 감은 눈 취소: 기존 26.6% (29/109) ⇒ 안구 움직임 영상 데이터 미세조정 모델 22.9% (25/109)</li>
<li>고개 숙임은 CNN과 EAR 모두 실패 (10/10) ⇒ 앱 고개 숙임 규칙 (평소보다 6°, 3초)으로 대응</li>
<li>선글라스
<ul>
<li>폰 ML Kit가 뜬 눈을 0/10 의심 ⇒ 서버까지 전송 안 됨</li>
<li>감은 눈은 폰이 2/10만 의심 ⇒ 실제 한계는 놓침 쪽</li>
</ul>
</li>
<li>CNN 개인 기준: 운행 전 뜬 눈 CNN 최대 0.000 ~ 0.005 ⇒ 기준을 낮춘 것과 같은 효과 ⇒ 고정 0.4 유지</li>
</ul>
<h2>3️⃣ 추가 실험 및 최종 시험</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>실험</th><th>내용</th><th>결과</th></tr></thead><tbody><tr><td>정규화 비교</td><td><code>z</code> (현재), CLAHE, 히스토그램 평활화, CLAHE + 해상도 × 사람 단위 5-fold</td><td><code>z</code> 유지 (세 데이터 평균 0.9687, 다른 방식 모두 낮음)</td></tr><tr><td>세로 누르기</td><td><code>vscale</code> 설정 5개, 고르기 115명 ⇒ 151명 1번</td><td>115명 우위 (반쯤 취소 −3.1%p) ⇒ 151명 재현 X, 오경보 5.1% ⇒ 미채택</td></tr><tr><td>반쯤 감은 눈 학습</td><td><code>half1</code>, <code>half05</code>, <code>focal</code>, <code>cw65</code>, <code>res96</code></td><td>시드 0 / 1 모두 <code>half1</code> 반쯤 취소 24% ⇒ 최종 후보 (t 0.48)</td></tr><tr><td>최종 시험 (<code>new_test_rules.md</code>)</td><td>N3 안구 움직임 영상 데이터 TS_G1_2 255명, N2 디스플레이 시청자 시선 및 안구 움직임 영상 Training 47명</td><td><code>half1</code> 오경보 3.4 ⇒ 6.2%, 29.1 ⇒ 37.5% ⇒ 탈락 ⇒ <b><code>eye_cnn_548</code></b><b>, 기준 0.4 유지</b></td></tr></tbody></table></div>
<ul>
<li>같은 모델도 시드에 따라 한국인 감음 재현율 79 ~ 92% ⇒ 시드 0 / 1 모두 통과한 후보만 인정</li>
<li>fold 간 표준편차 0.007 ~ 0.011 ⇒ 1%p 안쪽 차이는 사람이 바뀌면 뒤집힐 수 있는 크기</li>
</ul>
<details class="n-toggle"><summary><h3>고르기 결과 (안구 움직임 영상 데이터 학습용 val 115명)</h3></summary><div class="n-tb"><p><b>세로 누르기</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>설정</th><th>시드 0 (t, 오경보, 반쯤 취소)</th><th>시드 1</th><th>반쯤 평균</th></tr></thead><tbody><tr><td><b>k085_100</b></td><td>0.11, 2.5%, 29.6%</td><td>0.11, 2.5%, 29.6%</td><td>29.6%</td></tr><tr><td>k080_080</td><td>0.13, 2.5%, 27.7%</td><td>0.11, 2.2%, 32.8%</td><td>30.2%</td></tr><tr><td>k100_100 (기준)</td><td>0.12, 2.8%, 31.2%</td><td>0.11, 2.0%, 34.2%</td><td>32.7%</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>151명 최종 (1번)</th><th>뜬 눈 오경보</th><th>감은 눈 취소</th><th>반쯤 감은 눈 취소</th></tr></thead><tbody><tr><td>k085_100, 0.11</td><td>5.1%</td><td>0.0%</td><td>34.9%</td></tr><tr><td>k100_100, 0.12</td><td>4.5%</td><td>0.0%</td><td>33.6%</td></tr><tr><td><code>eye_cnn_548</code>, 0.4 (참고)</td><td>3.2%</td><td>0.0%</td><td>43.6%</td></tr></tbody></table></div>
<ul>
<li>151명에서 우위 재현 X (95% 범위 겹침)</li>
<li>반쯤 취소 감소는 대부분 t를 낮춘 효과</li>
<li>팀 사진 뜬 눈 오경보 0.6 ⇒ 5.6% ⇒ 미채택</li>
<li>t가 범위 하한 (0.11)에 걸림 ⇒ 반쯤 감은 눈 학습부터 t 하한 0.20으로 수정</li>
</ul>
<p><b>반쯤 감은 눈 학습</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>설정</th><th>시드 0 (t, 오경보, 반쯤 취소)</th><th>시드 1</th><th>감은 눈 취소 (s0 / s1)</th><th>후보</th></tr></thead><tbody><tr><td><b><code>half1</code></b></td><td>0.48, 2.9%, 24.3%</td><td>0.46, 3.0%, 23.8%</td><td>0 / 0</td><td><b>채택</b></td></tr><tr><td><code>focal</code></td><td>0.20, 2.8%, 24.7%</td><td>0.20, 2.9%, 25.2%</td><td>0 / 0</td><td>O</td></tr><tr><td><code>half05</code></td><td>0.26, 2.9%, 25.4%</td><td>—</td><td>0</td><td>O</td></tr><tr><td><code>k100_100</code> (기준)</td><td>0.20, 1.3%, 35.4%</td><td>0.20, 1.1%, 40.3%</td><td>0 / 1</td><td>X</td></tr><tr><td><code>cw65</code></td><td>0.20, 1.3%, 36.9%</td><td>—</td><td>0</td><td>O</td></tr><tr><td><code>res96</code></td><td>0.20, 1.2%, 39.2%</td><td>—</td><td>0</td><td>O</td></tr></tbody></table></div>
<ul>
<li>같은 오경보 (3%) 비교 시 반쯤 학습 쪽이 5 ~ 7%p 낮음</li>
<li><code>half1</code> 적외선 하락 (MRL Eye Dataset test 65.7%, AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 test 81.2%)</li>
</ul></div></details>
<details class="n-toggle"><summary><h3>최종 시험 상세 (<code>new_test_rules.md</code>)</h3></summary><div class="n-tb"><p><b>시험지</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>이름</th><th>데이터</th><th>규모</th><th>용도</th></tr></thead><tbody><tr><td>N3</td><td>AI-Hub 안구 움직임 영상 데이터 TS_G1_2</td><td>G1 255명, 감음 1,620, 반쯤 2,025</td><td>채택 판단 (컬러)</td></tr><tr><td>N2</td><td>AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상 Training</td><td>47명 (사람당 최대 50장)</td><td>채택 판단 (컬러)</td></tr><tr><td>N1</td><td>AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상 Training 통제환경</td><td>216명, 적외선</td><td>참고만</td></tr></tbody></table></div>
<p><b>채택 규칙 (시험 전 커밋)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>시험지</th><th>조건 (모두 만족)</th></tr></thead><tbody><tr><td>N3</td><td>  • 반쯤 취소 2%p 넘게 감소<br/>  • 같은 사람끼리 차이 95% 범위 0 미만<br/>  • 감은 눈 취소 증가 X<br/>  • 뜬 눈 오경보 증가 1%p 이하</td></tr><tr><td>N2</td><td>  • 감은 눈 취소 증가 X<br/>  • 뜬 눈 오경보 증가 1%p 이하</td></tr></tbody></table></div>
<p><b>결과</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>시험지</th><th>뜬 눈 오경보</th><th>감은 눈 취소</th><th>반쯤 감은 사진 취소</th><th>판정</th></tr></thead><tbody><tr><td>N3 (255명)</td><td>3.4% ⇒ 6.2% (+2.9%p)</td><td>0.3% ⇒ 0.1%</td><td>47.6% ⇒ 33.2% (−14.4%p)</td><td>X (오경보)</td></tr><tr><td>N2 (47명)</td><td>29.1% ⇒ 37.5% (+8.4%p)</td><td>0 ⇒ 0</td><td>라벨 없음</td><td>X (오경보)</td></tr><tr><td>N1 (참고)</td><td>60.3% ⇒ 65.9%</td><td>34 ⇒ 6 / 14,401</td><td>—</td><td>참고</td></tr></tbody></table></div>
<ul>
<li>결론: <code>half1</code> 탈락 ⇒ <b>서버 </b><b><code>eye_cnn_548</code></b><b> + 0.4 유지</b></li>
<li>팀 사진 안전 확인
<ul>
<li>뜬 눈 오경보 0.6 ⇒ 1.9%</li>
<li>감은 눈 취소 0 ⇒ 0</li>
<li>반쯤 취소 22.9 ⇒ 11.9%</li>
</ul>
</li>
</ul>
<p><b>추가 확인 (11/07)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>실험</th><th>결과</th></tr></thead><tbody><tr><td>서버 재확인 사진 1장 ⇒ 3장 (팀 영상 58묶음)</td><td><code>eye_cnn_548</code>: 감은 눈 취소 0 ⇒ 0, 뜬 눈 오경보 1.7 ⇒ 0%, 반쯤 취소 33.3 ⇒ 31.6% (소폭 감소), 연기한 눈이라 효과가 작게 나옴</td></tr><tr><td>디스플레이 시청자 시선 및 안구 움직임 영상 아래 보기 때 EAR 조건 제외</td><td>15° 이상 숙인 뜬 눈 11장뿐 ⇒ 오경보 333/795 그대로, 원인은 고개가 아니라 눈만 내려 보기</td></tr></tbody></table></div></div></details>
<hr/>
<h1><code>eye_personal.ipynb</code></h1>
<blockquote class="n-quote"><p>개인 기준 실험</p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>배경</td><td>처음 보는 사람의 눈 1장 판단 ⇒ 원래 가는 눈과 반쯤 감은 눈 혼동, 숫자 개인 기준 (<code>personal_baseline_sim.py</code>) 효과 0.5 ~ 2%p</td></tr><tr><td>아이디어</td><td>운행 전 내 뜬 눈 5장 + 감은 눈 2장 ⇒ 현재 눈을 기준 사진과 비교</td></tr><tr><td>모델</td><td><code>none</code> (현재 눈만), <code>open</code> (+ 뜬 눈 5장), <code>open_closed</code> (+ 감은 눈 2장), 같은 데이터와 학습 및 시드</td></tr><tr><td>채점</td><td>안구 움직임 영상 데이터 학습용 val 중 83명, 같은 오경보 (1, 2, 3, 5%)에서 반쯤 감은 눈과 감은 눈을 감음으로 판정하지 못한 비율</td></tr><tr><td>판정 규칙</td><td><code>open_closed</code>가 오경보 3%에서 <code>none</code>보다 2%p 넘게 낮을 때만 효과 인정 (결과 전 확정)</td></tr><tr><td>결과</td><td><code>none</code> 21.8% vs <code>open_closed</code> 24.1% (오히려 +2.3%p) ⇒ <b>효과 없음, 미채택</b></td></tr></tbody></table></div>
<hr/>
<h1><code>kpi_eye_accuracy.ipynb</code></h1>
<blockquote class="n-quote"><p>KPI(1) 눈 판정 정확도</p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>방법</th><th>완전히 감음 균형</th><th>반쯤 포함 균형</th><th>반쯤 포함 놓친 비율</th></tr></thead><tbody><tr><td>폰 EAR</td><td>71.1%</td><td>64.9%</td><td>70.1%</td></tr><tr><td>앱 ML Kit 확률 (0.4)</td><td>100%</td><td>88.8%</td><td>22.4%</td></tr><tr><td>서버 EAR (0.23)</td><td>100%</td><td>89.6%</td><td>20.9%</td></tr><tr><td>CNN (MRL Eye Dataset)</td><td>100%</td><td>90.1%</td><td>19.8%</td></tr><tr><td>CNN (졸음운전 예방을 위한 운전자 상태 정보 영상 미세조정)</td><td>100%</td><td>89.0%</td><td>22.0%</td></tr><tr><td><b>CNN 안구 움직임 영상 데이터 (채택)</b></td><td><b>100%</b></td><td><b>94.2%</b></td><td><b>11.6%</b></td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>서버 2차 확인 조합</th><th>진짜 졸음 오취소</th><th>반쯤 감음 취소</th><th>뜬 눈 걸러 냄</th></tr></thead><tbody><tr><td>서버 EAR만</td><td>0/159</td><td>34.9%</td><td>100%</td></tr><tr><td>CNN 미세조정만</td><td>0/159</td><td>48.6%</td><td>100%</td></tr><tr><td>CNN 미세조정 + EAR</td><td>0/159</td><td>26.6%</td><td>100%</td></tr><tr><td><b>CNN 안구 움직임 영상 데이터 + EAR (채택)</b></td><td><b>0/159</b></td><td><b>22.9%</b></td><td>159/160</td></tr></tbody></table></div>
<blockquote class="n-quote"><p>앱은 ML Kit 확률 0.4, 서버는 EAR 0.23 + CNN (AI-Hub 안구 움직임 영상 데이터) 이중 확인 (둘 다 확실히 뜸일 때만 취소)</p></blockquote>
<h2>측정 설계 및 노트북 구간</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>데이터</td><td>팀원 5명, 시연 폰 전면 카메라, 거치대 위치, 밝은 곳 / 어두운 곳, open / half / closed</td></tr><tr><td>규모</td><td>기본 428장 (뜸 160, 반쯤 109, 감음 159) + 조건 90장 (고개 30, 마스크 40, 선글라스 20)</td></tr><tr><td>영상 프레임</td><td><code>tools/kpi_frames.py</code>로 앱 카메라 크기 640×480에 맞춤</td></tr><tr><td>비교 방법</td><td>  • ML Kit 눈 뜸 확률<br/>  • 폰 EAR (ML Kit 윤곽)<br/>  • 서버 EAR (MediaPipe, 고정 / 개인 기준)<br/>  • CNN (MRL Eye Dataset / 졸음운전 미세조정 / 안구 움직임)</td></tr><tr><td>입력 CSV</td><td>폰 <code>eye_measure.csv</code> (<code>lib/tools/eye_measure_main.dart</code>), 서버 <code>result_*.csv</code> (<code>face_service.py</code>)</td></tr><tr><td>파일 이름 규칙</td><td><code>사람_조명_[조건_]상태_출처번호.jpg</code> (조건 = mask, sun, turn, down)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>채점</th><th>감음으로 볼 사진</th><th>목적</th></tr></thead><tbody><tr><td>A. 완전히 감음</td><td>closed</td><td>미세수면 (1.5초 연속 감김) 판정</td></tr><tr><td>B. 반쯤 감음 포함</td><td>closed + half</td><td>반쯤 감긴 졸음 판정</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>노트북 구간</th><th>내용</th></tr></thead><tbody><tr><td>0 ~ 2</td><td>준비, 폰 / 서버 CSV 합치기, 방법별 값 분포</td></tr><tr><td>3 ~ 4</td><td>현재 기준값 채점, 기준값 변경 시험, 추천 기준값 (놓친 비율 5% 이하 중 균형 최고)</td></tr><tr><td>5</td><td>서버 확인 단계 (진짜 졸음 취소, 반쯤 감음 취소, 오탐 걸러 냄, 얼굴 없음)</td></tr><tr><td>6</td><td>개인 기준 (정면 5장, 평가에서 제외)</td></tr><tr><td>7 ~ 8</td><td>조명별, 출처별, 사람별, 눈 크기별</td></tr><tr><td>9 ~ 10</td><td>config 결정값 정리, 조건 사진 (마스크, 선글라스, 고개)</td></tr><tr><td>11</td><td>W&amp;B 기록 (<code>eye-kpi1</code>)</td></tr></tbody></table></div>
<hr/>
<h1>KPI(5) 음성 인식 (<code>stt_test_main.dart</code>, <code>stt_score.py</code>)</h1>
<blockquote class="n-quote"><p>KPI(5) 음성 인식</p></blockquote>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>측정</td><td>팀원 5명, 깨어 있는 상태, 실기기, 따라 말하기 및 덧셈 2유형 × 10회, 조용한 곳 / 주행 소음 재생</td></tr><tr><td>도구</td><td>앱 <code>sleep_detector_app/lib/tools/stt_test_main.dart</code> (실기기 측정, CSV 기록) ⇒ 서버 <code>sleep_detector_api/tools/stt_score.py</code> (서버와 같은 코드로 채점)</td></tr><tr><td>입력</td><td>앱 STT 시험 도구 기록 CSV (문제, 인식 글자, 통과, 걸린 시간)</td></tr><tr><td>분석</td><td>유형 및 환경별 통과율 ⇒ 통과 기준값과 듣기 시간 결정</td></tr><tr><td>목표</td><td>깨어 있는 사람 90% 이상 통과</td></tr><tr><td>결과</td><td>조용한 곳 <b>95%</b>, 주행 소음 64 ⇒ 66 ⇒ <b>67%</b> (목표 미달)</td></tr><tr><td>반영</td><td>  • 유사도 기준 0.8 ⇒ 0.7<br/>  • 듣기 7 ⇒ 10초<br/>  • 오류 시 다시 듣기<br/>  • 덧셈 제외 (따라 말하기만)</td></tr></tbody></table></div>
<hr/>
<h1>실험 및 업로드 규칙</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>역할</th></tr></thead><tbody><tr><td>안구 움직임 영상 데이터 학습용 val (사람 단위 15%)</td><td>고르기 (기준값, 조기 종료, 모델 비교)</td></tr><tr><td>안구 움직임 영상 데이터 Validation 151명</td><td>성능 측정 (최종 숫자)</td></tr><tr><td>팀 사진</td><td>시연 확인 (우리 폰과 조명)</td></tr><tr><td>AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상, AI-Hub 안구 움직임 영상 데이터 TS_G1_2</td><td>마지막 1번 (교체 판단)</td></tr><tr><td>CEW</td><td>참고 (원인 확인만)</td></tr></tbody></table></div>
<ul>
<li>합격선과 판정 규칙은 결과 보기 전 커밋 (<code>new_test_rules.md</code>) ⇒ 결과를 본 뒤 변경 X</li>
<li>서버 판정 규칙 그대로 시험: 감음 = CNN ≥ 0.4, 취소 = CNN 0.3 미만 그리고 EAR ≥ 0.26</li>
<li>보고 형식 고정: 전체 / 판정됨 / 판정 불가 / 취소 및 오경보 / 비율 / 95% 범위 (사람 단위 부트스트랩)</li>
<li>시드 0 / 1 모두 통과한 후보만 최종 시험</li>
</ul>
<p><span style="background:rgba(120,120,120,.12);">⚠️ </span><span style="background:rgba(120,120,120,.12);"><b>업로드 및 보안 규칙</b></span></p>
<ul>
<li>학습 데이터 (MRL Eye Dataset, AI-Hub), 자른 눈, 팀 얼굴 사진, 사진별 결과 CSV는 저장소, 단톡, 공유 드라이브 업로드 금지 (AI-Hub 데이터 재배포 금지, 본인 드라이브만)</li>
<li>모델 파일(<code>.pt</code>)은 드라이브 ⇒ 서버 <code>ml_models/</code> (서버 사용 모델 <code>eye_cnn_548.pt</code>만 저장소 포함)</li>
<li>노트북은 Colab ⇒ 수정 ⇒ 모든 출력 지운 후 업로드</li>
<li>W&amp;B에는 숫자, 표, 그래프, 설정값만 기록 (<code>wandb.Image</code> 및 사진별 표 금지, 사람은 a, b, c, d, t 글자로 표기)</li>
<li>API 키 (Kaggle, AI-Hub, W&amp;B)는 Colab 보안 비밀 및 <code>notebooks/.env</code> (.gitignore)에만 보관, 노트북과 출력에 기록 금지</li>
</ul>
<p><b>출처</b>: MRL Eye Dataset, AI-Hub 졸음운전 예방을 위한 운전자 상태 정보 영상, AI-Hub 안구 움직임 영상 데이터, AI-Hub 디스플레이 시청자 시선 및 안구 움직임 영상, 공공데이터포털 전국졸음쉼터표준데이터</p>
