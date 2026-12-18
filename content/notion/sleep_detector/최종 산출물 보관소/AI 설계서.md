---
id: 06a8f1a411a4837e864c011cf234b1eb
제목: AI 설계서
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1571
---

<h2><b>1️⃣ </b>전체 흐름</h2>

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#868e96',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': {
    'wrappingWidth': 500
  }
}}%%
flowchart LR
    S1["<b>(1) 모바일 1차 판정</b><br/><small>Google ML Kit (눈 뜸 확률)<br/>⇒ 미세수면 · PERCLOS 의심</small>"]
    S2["<b>(2) 서버 2차 검증</b><br/><small>원본 입력 이미지 ⇒ MediaPipe ⇒ crop_eye() ⇒ prep_eye()<br/>CNN (감음 0.4) + EAR (0.23) ⇒ 둘 다 [뜸]일 때만 경고 취소</small>"]
    S3["<b>(3) 경고 확정 및 단계 분류</b><br/><small>사전 정의 규칙 기반 단계 결정<br/>1단계(주의) / 2단계(휴식 권고) / 3단계(위험)</small>"]
    S4["<b>(4) LLM 요약 생성</b><br/><small>gemini-3.5-flash-lite 모델 사용<br/>핵심 상황 요약 ⇒ 관리자 보고서 (Agent) 및 운행 정리</small>"]
    S5["<b>(5) RAG 규정 검색</b><br/><small>gemini-embedding-2 모델 + Chroma<br/>법령 8조 + 공식 자료 3건 ⇒ 보고서 및 규정 안내 챗봇 답변의 근거</small>"]
    CHAT["<b>규정 안내 챗봇</b><br/><small>휴식 시간 및 운행 관련 질의 전용<br/>질문 ⇒ 근거 번호([n]) 포함 답변 및 규정 카드 제공</small>"]

    S1 --> S2 --> S3 --> S4
    S5 -->|근거 규정| S4
    S5 --> CHAT

    classDef gray fill:#f8f9fa,stroke:#adb5bd,stroke-width:1.5px,color:#212529
    class S1,S2,S3,S4,S5,CHAT gray
```

<p>⇒ 판정 및 단계 흐름은 규칙에 따라 진행,<b> AI는 확인 및 설명 담당</b> (AI가 틀려도 경고 자체 변경 X)</p>

## 2️⃣ 데이터셋

<div class="n-tw"><table class="n-table"><tr><th><b>데이터</b></th><th><b>대상</b></th><th><b>촬영 방식</b></th><th><b>특징</b></th><th><b>역할</b></th></tr><tr><td><a href="https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset"><b>MRL Eye Dataset</b></a></td><td>외국인 (37명)</td><td>적외선</td><td>눈만 흑백</td><td>학습 1단계 (기본)</td></tr><tr><td>[<b>AI-Hub 173 (졸음운전 예방을 위한 운전자 상태 정보 영상)</b>](<a href="https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&amp;topMenu=100&amp;searchKeyword=(%EA%B0%80%EB%A6%BC)">https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&amp;topMenu=100&amp;searchKeyword=(가림)</a></td><td>한국인 실제 운전자</td><td>적외선</td><td>버스, 트럭 등 환경</td><td>학습 2단계 (미세조정)</td></tr><tr><td><a href="https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548"><b>AI-Hub 548 (안구 움직임 영상 데이터)</b></a></td><td>한국인</td><td>웹캠 컬러</td><td><span style="color:#787774;"><code>뜸</code></span>, <span style="color:#787774;"><code>반쯤 감음</code></span>, <span style="color:#787774;"><code>감음</code></span> 라벨</td><td>학습 3단계 (서버 모델 및 최종 시험지)</td></tr><tr><td><a href="https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&amp;topMenu=100&amp;aihubDataSe=data&amp;dataSetSn=71421"><b>AI-Hub 71421 (디스플레이 중심 안구 움직임)</b></a></td><td>한국인</td><td>컬러</td><td>화면 보는 영상</td><td>처음 보는 데이터 시험만</td></tr><tr><td><a href="https://parnec.nuaa.edu.cn/_upload/tpl/02/db/731/template731/pages/xtan/ClosedEyeDatabases.html"><b>CEW (Closed Eyes in the Wild)</b></a></td><td>외국인 인터넷 얼굴</td><td>—</td><td>눈 약 15px</td><td>원인 확인만 (학습 X)</td></tr><tr><td><b>팀 사진</b></td><td>팀원 5명</td><td>컬러</td><td>갤럭시 S10 5G 촬영</td><td>시연 조건 확인 (학습 X)</td></tr></table></div>

⇒ 앱(App)은 폰 컬러 카메라 및 한국인 운전자 대상, 적외선 및 외국인 데이터만으로는 부족하여 순서대로 3단계 학습

## 3️⃣ 모델 선택 이유

### 💠 CNN (ResNet18)

| **항목** | **내용** |
| --- | --- |
| **구조** | ResNet18 (ImageNet 사전학습 ⇒ 전이학습), 흑백 1채널 ⇒ 3채널 복사, 마지막 층 출력 1개 (감음 확률) |
| **입력** | 64×64 흑백 눈 사진 ⇒ 깊은 모델 불필요 ⇒ ResNet 중 가장 얕은 18층 |
| **속도 및 크기** | 서버 CPU 눈 1개 약 5 ~ 13ms, 파일 44.8MB (서버 GPU 없음) |
| **학습 환경** | Colab T4, 조기 종료 (val 손실 기준), 미세조정은 학습률 1/10 |

- EfficientNet-B0 · MobileNetV3 ⇒ 한국인 데이터 같은 수준 · 3개 앙상블 ⇒ CPU 3배 (65ms)
- 핸드폰 1차 판정 (ML Kit), 서버 2차 판정 (CNN) ⇒ 폰 경량 모델 (MobileNet) 필수 X

<div class="n-cols"><div class="n-col"><pre><code class="language-mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#adb5bd, #4dabf7',
      'width': 420
    }
  }
}}%%
xychart-beta
    title "적외선 실제도로 운전자 검증"
    x-axis ["MRL 단독 학습", "AI-Hub 173 미세조정"]
    y-axis "균형 정확도 (%)" 50 --&gt; 100
    bar [82.5, 0]
    bar [0, 93.8]
</code></pre>
<div class="n-tw"><table class="n-table"><tr><th><b>구분</b></th><th><b>모델 파일</b></th><th><b>균형 정확도</b></th><th><b>비고</b></th></tr><tr><td><b>MRL 단독 학습</b></td><td><code>eye_cnn.pt</code></td><td>82.5%</td><td>기본 학습</td></tr><tr><td><b>AI-Hub 173 미세조정</b></td><td><code>eye_cnn_aihub.pt</code></td><td><b>93.8%</b></td><td><b>+11.3%p 향상</b></td></tr></table></div></div><div class="n-col"><pre><code class="language-mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#adb5bd, #4dabf7',
      'width': 420
    }
  }
}}%%
xychart-beta
    title "웹캠 컬러 환경 검증"
    x-axis ["AI-Hub 173 미세조정", "AI-Hub 548 추가 학습"]
    y-axis "균형 정확도 (%)" 50 --&gt; 100
    bar [83.1, 0]
    bar [0, 99.4]
</code></pre>
<div class="n-tw"><table class="n-table"><tr><th><b>구분</b></th><th><b>모델 파일</b></th><th><b>균형 정확도</b></th><th><b>비고</b></th></tr><tr><td><b>AI-Hub 173 미세조정</b></td><td><code>eye_cnn_aihub.pt</code></td><td>83.1%</td><td>적외선 기준 모델</td></tr><tr><td><b>AI-Hub 548 추가 학습</b></td><td><code>eye_cnn_548.pt</code> (최종 모델)</td><td><b>99.4%</b></td><td><b>+16.3%p 향상</b></td></tr></table></div></div></div>

⇒ **정확도에 영향을 미친 것**은 모델 종류가 아닌 **데이터**

같은 ResNet18 모델 사용, MRL 단독(82.5%) → AI-Hub 173 미세조정(93.8%) → AI-Hub 548 추가 학습(99.4%)

---

<h3>💠 LLM (<span style="color:#787774;"><code>gemini-3.5-flash-lite</code></span>)</h3>

<div class="n-tw"><table class="n-table"><tr><th><b>응답 안정성 및 속도</b></th><td>테스트 호출 21회 모두 첫 시도 성공, 대부분 1~2초 이내 응답</td></tr><tr><th><b>제외 모델</b></th><td><span style="color:#787774;"><code>gemini-3.8-flash</code></span><br/>  • 503 오류 및 60초 시간 초과 반복 발생 ⇒ 실시간 경고 서비스에 부적합 판단</td></tr><tr><th><b>예비 모델 (Fallback)</b></th><td><span style="color:#787774;"><code>gemini-3.1-flash-lite</code></span><br/>  • 주 모델 호출 실패 시 자동 전환</td></tr><tr><th><b>호출 설정</b></th><td><code>temperature: 0.2</code>, <code>reasoning_effort: low</code> 적용 및 OpenAI 호환 엔드포인트(API)로 호출</td></tr><tr><th><b>호출 최적화</b></th><td>일일 무료 한도 (약 20회) ⇒ 1단계 (첫 졸음) LLM 호출 X, 숫자 템플릿만 출력 ⇒ 2단계부터 LLM 호출 설계</td></tr></table></div>

---

<h3>💠 임베딩 (<span style="color:#787774;"><code>gemini-embedding-2</code></span>)</h3>

<div class="n-tw"><table class="n-table"><tr><th><b>임베딩 모델 교체</b></th><td><span style="color:#787774;"><code>gemini-embedding-001</code></span> ⇒ <span style="color:#787774;"><code>gemini-embedding-2</code></span></td></tr><tr><th><b>검색 성능 개선</b></th><td><b>Top-3 정확도(정답 3위 이내)</b></td><td>16/16 유지</td></tr><tr><th><b>임베딩 단독 Top-1 정확도</b></th><td>14/16 ⇒ <b>15/16 향상</b></td></tr><tr><th><b>MRR</b></th><td>0.891 ⇒ <b>0.948 향상</b></td></tr><tr><th><b>입력 형식 적용</b></th><td><code>task_type</code> 파라미터 대신 공식 문서 가이드에 따라 텍스트 앞에 작업 구분(검색어/문서) 명시하는 방식 적용</td></tr><tr><th><b>벡터 저장소</b></th><td>Chroma 사용 (<code>sleep_detector_api/chroma_db/</code>)</td></tr></table></div>

## 4️⃣ 전처리

### 💠 눈 사진

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#868e96'
  },
  'flowchart': {
    'wrappingWidth': 500
  }
}}%%
flowchart LR
    S0["<b>원본 입력 이미지</b><br/><small>모바일 컬러 프레임<br/>(학습 = AI-Hub 원본)</small>"]
    S1["<b>(1) 눈꼬리 좌표 추출</b><br/><small>MediaPipe Face Landmarker<br/>눈꼬리 두 점 추출</small>"]
    S2["<b>(2) 눈 영역 크롭 (Crop)</b><br/><small>한 변 = 눈 폭 × 1.5 · 중심 = 눈 중심보다 0.03 위<br/>(MRL 평균 눈 사진 측정값)</small>"]
    S3["<b>(3) 흑백 변환 및 크기 통일</b><br/><small>적외선과 컬러 모두 같은 1채널로<br/>⇒ 3채널 복사</small>"]
    S4["<b>(4) 이미지별 정규화</b><br/><small>평균 0 · 표준편차 1<br/>밝기와 카메라 차이 제거 (5-fold 0.942 최고)</small>"]

    S0 --> S1 --> S2 --> S3 --> S4

    classDef gray fill:#f8f9fa,stroke:#adb5bd,stroke-width:1.5px,color:#212529
    class S0,S1,S2,S3,S4 gray
```

| **항목** | **원인 및 배경** | **적용 내용** | **결과 및 근거** |
| --- | --- | --- | --- |
| **크롭 크기** | 임의 설정 배제, 실측 기준 필요 | 눈 폭 × 1.5배 크롭 (Crop) | MRL 평균 눈 사진 측정값 적용 (눈 폭 66%, 중심 상단 53%) |
| **이미지별 정규화** | 적외선과 컬러 이미지 간의 밝기 차이 제거 | 사진마다 개별 정규화 | 정규화 4종 × 사람 단위 5-fold 비교 0.942 최고 (CLAHE 0.940, 평활화 0.938) |
| **데이터 증강** | — | 좌우 반전, 회전(±10°), 크기(±15%), 위치(±5%), 감마, 흐림, 잡음 | 현실에 없는 상하 반전 제외 |

⇒ 밝기 및 대비 증강은 이미지별 정규화 시 효과 X ⇒ 감마(곡선 변환)로 변경

<div class="n-cols"><div class="n-col"><pre><code class="language-mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #adb5bd',
      'width': 380
    }
  }
}}%%
xychart-beta
    title "AI-Hub 173 (적외선 · 한국인)"
    x-axis ["z (지금)", "clahe", "hist", "clahe_res"]
    y-axis "균형 정확도 (%)" 92 --&gt; 96
    bar [94.2, 0, 0, 0]
    bar [0, 94.0, 93.8, 93.6]
</code></pre>
<div class="n-tw"><table class="n-table"><tr><th><b>정규화 방식</b></th><th><b>5-fold 평균 (%)</b></th></tr><tr><td><b><code>z</code></b><b> (지금)</b></td><td><b>94.2</b></td></tr><tr><td><code>clahe</code></td><td>94.0</td></tr><tr><td><code>hist</code></td><td>93.8</td></tr><tr><td><code>clahe_res</code></td><td>93.6</td></tr></table></div></div><div class="n-col"><pre><code class="language-mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #adb5bd',
      'width': 380
    }
  }
}}%%
xychart-beta
    title "AI-Hub 548 (컬러 · 한국인)"
    x-axis ["z (지금)", "clahe", "hist", "clahe_res"]
    y-axis "균형 정확도 (%)" 97 --&gt; 100
    bar [98.7, 0, 0, 0]
    bar [0, 98.7, 98.5, 98.6]
</code></pre>
<div class="n-tw"><table class="n-table"><tr><th><b>정규화 방식</b></th><th><b>5-fold 평균 (%)</b></th></tr><tr><td><b><code>z</code></b><b> (지금)</b></td><td><b>98.7</b></td></tr><tr><td><code>clahe</code></td><td>98.7</td></tr><tr><td><code>hist</code></td><td>98.5</td></tr><tr><td><code>clahe_res</code></td><td>98.6</td></tr></table></div></div><div class="n-col"><pre><code class="language-mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #adb5bd',
      'width': 380
    }
  }
}}%%
xychart-beta
    title "MRL (적외선 · 외국인)"
    x-axis ["z (지금)", "clahe", "hist", "clahe_res"]
    y-axis "균형 정확도 (%)" 96 --&gt; 100
    bar [97.7, 0, 0, 0]
    bar [0, 97.8, 97.6, 97.2]
</code></pre>
<div class="n-tw"><table class="n-table"><tr><th><b>정규화 방식</b></th><th><b>5-fold 평균 (%)</b></th></tr><tr><td><b><code>z</code></b><b> (지금)</b></td><td><b>97.7</b></td></tr><tr><td><code>clahe</code></td><td>97.8</td></tr><tr><td><code>hist</code></td><td>97.6</td></tr><tr><td><code>clahe_res</code></td><td>97.2</td></tr></table></div></div></div>

---

### 💠 데이터 분할 및 균형

- 전체 데이터 인물 (운전자) 단위 분할 ⇒ **동일 인물 중복 완전히 배제 및 수치 검증 완료**
- 실제 데이터 내 \[감음\] 비율 2~17% ⇒ 불균형 보완을 위해 학습 시 \[감음\], \[뜸\] 데이터를 1:1 비율로 균등 추출 적용

<div class="n-cols"><div class="n-col"><pre><code class="language-mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'background': 'transparent',
    'pie1': '#4dabf7',
    'pie2': '#74c0fc',
    'pie3': '#d0ebff',
    'pie4': '#e7f5ff',
    'pieStrokeColor': '#ffffff',
    'pieStrokeWidth': '1.5px',
    'pieOuterStrokeColor': '#868e96',
    'pieOuterStrokeWidth': '2px'
  }
}}%%
pie showData
    title AI-Hub 548 (845명)
    "학습" : 324
    "고르기" : 115
    "측정" : 151
    "최종 시험" : 255
</code></pre>
<div class="n-tw"><table class="n-table"><tr><th><b>구분</b></th><th><b>인원수</b></th><th><b>비율</b></th></tr><tr><td>학습</td><td>324명</td><td>38.3%</td></tr><tr><td>고르기</td><td>115명</td><td>13.6%</td></tr><tr><td>측정</td><td>151명</td><td>17.9%</td></tr><tr><td>최종 시험</td><td>255명</td><td>30.2%</td></tr><tr><td><b>합계</b></td><td><b>845명</b></td><td><b>100.0%</b></td></tr></table></div></div><div class="n-col"><pre><code class="language-mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'background': 'transparent',
    'pie1': '#74c0fc',
    'pie2': '#a5d8ff',
    'pie3': '#e7f5ff',
    'pieStrokeColor': '#ffffff',
    'pieStrokeWidth': '1.5px',
    'pieOuterStrokeColor': '#868e96',
    'pieOuterStrokeWidth': '2px'
  }
}}%%
pie showData
    title MRL Eye Dataset (37명)
    "train" : 16
    "val" : 10
    "test" : 11
</code></pre>
<div class="n-tw"><table class="n-table"><tr><th><b>구분</b></th><th><b>인원수</b></th><th><b>비율</b></th></tr><tr><td>train</td><td>16명</td><td>43.2%</td></tr><tr><td>val</td><td>10명</td><td>27.0%</td></tr><tr><td>test</td><td>11명</td><td>29.7%</td></tr><tr><td><b>합계</b></td><td><b>37명</b></td><td><b>100.0%</b></td></tr></table></div></div></div>

---

### 💠 RAG 문서

<ul>
<li>1개의 조항을 1개의 문서로 구성, 첫 줄 머리말(<span style="color:#787774;"><code>법령명 | 조항 | 시행일 | 출처 URL</code></span>) 명시</li>
<li>항 · 호 단위로 분할하되, 목(<span style="color:#787774;"><code>가. </code></span>)과 세목(<span style="color:#787774;"><code>1) </code></span>)은 직전 호에 병합 ⇒ 문맥 유지</li>
<li>연혁 표기(<span style="color:#787774;"><code>[본조신설 …]</code></span>) 및 <span style="background:rgba(120,120,120,.12);"><code>※</code></span> 문단 색인 제외 ⇒ 빈 문단 발생 제거 (상위 5건 ⇒ 0건)</li>
<li>문서 종류(<code>law</code> / <code>guide</code>), 주제(<code>drowsy</code> · <code>rest</code> · <code>phone</code> · <code>penalty</code>), 차종(<span style="color:#787774;"><code>화물</code></span> / <span style="color:#787774;"><code>여객</code></span>) 항목 부여</li>
</ul>

## 5️⃣ 평가 지표

<div class="n-tw"><table class="n-table"><tr><th><b>지표</b></th><th><b>정의</b></th><th><b>평가 목적</b></th><th><b>적용 영역</b></th></tr><tr><td><b>균형 정확도</b></td><td>(감은 눈 정확도 + 뜬 눈 정확도) ÷ 2</td><td>감은 눈 비율이 2% 수준인 불균형 데이터에서도 성능 왜곡 방지</td><td>CNN 대표 지표</td></tr><tr><td><b>감음 재현율</b></td><td>실제 감은 눈 중 <span style="color:#787774;"><code>감음</code></span>으로 판정한 비율</td><td>졸음 미탐(놓침) 여부 확인</td><td>CNN</td></tr><tr><td><b>감음 정밀도</b></td><td><span style="color:#787774;"><code>감음</code></span> 판정 중 실제 감은 눈인 비율</td><td>오경보(틀린 경고) 발생 여부 확인</td><td>CNN</td></tr><tr><td><b>감은 눈 취소율</b></td><td>실제 감은 눈을 서버가 경고 취소 처리한 비율</td><td>가장 위험한 오류(졸음 경고 누락) 발생 확인</td><td>서버 규칙 (CNN + EAR)</td></tr><tr><td><b>뜬 눈 오경보율</b></td><td>실제 뜬 눈을 경고로 확정한 비율</td><td>불필요한 경고 발생 빈도 확인</td><td>서버 규칙 · 최종 시험</td></tr><tr><td><b>Top-3 적중률</b></td><td>정답 문단이 검색 결과 상위 3위 이내에 포함된 비율</td><td>검색 결과 내 정답 포함 여부 확인</td><td>RAG 검색</td></tr><tr><td><b>MRR</b></td><td>정답 순위 역수의 평균 (1위 = 1, 2위 = 0.5)</td><td>정답 문단의 상위 노출 정도 확인</td><td>RAG 검색</td></tr><tr><td><b>미근거 숫자 및 조문 수</b></td><td>근거 자료에 없는 숫자 및 조항을 생성한 건수</td><td>환각(근거 없는 정보 생성) 여부 확인</td><td>LLM + RAG 답변</td></tr><tr><td><b>거부율</b></td><td>자료 외 질문에 <span style="color:#787774;"><code>확인되지 않습니다</code></span>로 응답한 비율</td><td>범위 외 질문에 대한 오답 방지 여부 확인</td><td>LLM + RAG 답변</td></tr></table></div>

<ul>
<li>단순 정확도 사용 시 모든 데이터를 <span style="color:#787774;"><code>뜸</code></span>으로 예측해도 98% 산출 왜곡 발생 ⇒ <b>균형 정확도, 감음 재현율, 감음 정밀도</b> 기준으로 평가</li>
<li>최종 시험의 객관성 확보를 위해 시험 전 판정 규칙 선행 커밋 (<code>notebooks/new_test_rules.md</code>)</li>
<li><b>주요 검증 결과</b></li>
</ul>

<div class="n-tw"><table class="n-table"><tr><th><b>영역</b></th><th><b>평가 항목</b></th><th><b>결과</b></th></tr><tr><td><b>CNN (</b><b><code>eye_cnn_548.pt</code></b><b>)</b></td><td>AI-Hub 548 Validation 균형 정확도</td><td>99.4%</td></tr><tr><td>AI-Hub 71421 Validation 감은 눈 재현율</td><td>261/261 (100%)</td></tr><tr><td>감은 눈 취소율</td><td>0%</td></tr><tr><td><b>RAG</b></td><td>미근거 숫자 및 조문</td><td>0건</td></tr><tr><td>자료 외 질문 거부</td><td>4/4 (100%)</td></tr></table></div>

## 6️⃣ LLM 프롬프트

| **프롬프트** | **입력** | **출력** | **파일** |
| --- | --- | --- | --- |
| **상황 요약** | 원본 입력 이미지 1장, 판정 수치 | 1~2문장 요약 (-해요체 · 120자 이내) | `sleep_detector_api/services/llm_service.py` |
| **관리자 보고서 (Agent)** | `facts`, 도구 (최근 졸음 기록 및 규정 검색) | 4개 필드 구성 JSON | `sleep_detector_api/services/agent_service.py` |
| **운행 정리** | 당일 운행 통계(`stats`) | JSON (`summary` 80자 · `advice` 70자) | `sleep_detector_api/services/agent_service.py` |
| **규정 안내 챗** | 질문, 최근 대화 6건, 근거 자료 | 2~5문장 답변, 출처 번호(`[n]`) | `sleep_detector_api/services/chat_service.py` |

---

### 💠 상황 요약

<div class="n-tw"><table class="n-table"><tr><th><b>항목</b></th><th><b>규칙 내용</b></th></tr><tr><td><b>역할</b></td><td>운수회사 졸음운전 관제 시스템의 상황 요약 담당</td></tr><tr><td><b>근거 제한</b></td><td>사진 및 주어진 수치만 근거로 사용하며 원인, 건강, 감정 추측 금지</td></tr><tr><td><b>수치 표기</b></td><td>숫자 임의 변경 및 신규 생성 금지 (<span style="color:#787774;"><code>약 2초</code></span> 수준의 반올림만 허용)</td></tr><tr><td><b>용어 규칙</b></td><td>영어 용어 사용 금지 (<code>microsleep</code> → 미세수면, <code>PERCLOS</code> → 눈 감은 비율)</td></tr><tr><td><b>출력 형식</b></td><td>-해요체로 요약 문장만 출력 (Few-shot 예시 1건 포함)</td></tr></table></div>

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><h4><b>입력</b></h4>
<p>졸음 종류 미세수면, 연속 감김 2.1초, 최근 30초 눈 감은 비율 33%, 10분 안 2번째 졸음</p>
<hr/>
<h4><b>출력</b></h4>
<p>약 2초간 눈을 감은 미세수면 상태로 보여요. 10분 안에 두 번째 졸음이에요.</p>
</div></div>

---

### 💠 관리자 보고서 (Agent)

<div class="n-tw"><table class="n-table"><tr><th><b>항목</b></th><th><b>규칙 내용</b></th></tr><tr><td><b>경고 단계</b></td><td>사전 규칙으로 이미 결정된 경고 단계를 임의로 변경 금지</td></tr><tr><td><b>근거 규정 선택</b></td><td>연속 운전 기준 미만 시 도로교통법 제45조만 적용 / 기준 이상 시 휴게시간 규정 + 제45조 함께 적용</td></tr><tr><td><b>관리자 조치 범위</b></td><td>시스템 내 정의된 3가지 항목 내에서만 제시 ((1) 기사에게 전화 (2) 정차 · 휴식 확인 (3) <span style="color:#787774;"><code>조치완료</code></span>)</td></tr><tr><td><b>출력 형식</b></td><td>단일 JSON 객체 (<code>situation</code>, <code>stage_reason</code>, <code>regulation</code>, <code>recommended_action</code>)</td></tr></table></div>

---

### 💠 규정 안내 챗봇

<div class="n-tw"><table class="n-table"><tr><th><b>항목</b></th><th><b>규칙 내용</b></th></tr><tr><td><b>답변 범위 및 분량</b></td><td><span style="color:#787774;"><code>[근거]</code></span> 내용만 사용하여 2~5문장으로 작성</td></tr><tr><td><b>출처별 표현 구분</b></td><td>의무 및 금지는 법령 근거로만 서술 / 일반 자료는 권고 및 통계로만 서술</td></tr><tr><td><b>자료 간 차이 처리</b></td><td>법령과 일반 자료가 다를 경우 법령 및 적용 대상(화물 · 시외버스 등)을 함께 명시</td></tr><tr><td><b>처벌 관련 질의</b></td><td>졸음운전 처벌 질문 시 과로 운전 법령을 관련 근거로 안내하고 <span style="color:#787774;"><code>사안에 따라 다름</code></span> 명시</td></tr><tr><td><b>적용 대상 제한</b></td><td>근거에 없는 대상(예: 택시)에 적용된다고 서술 금지</td></tr><tr><td><b>범위 외 질의</b></td><td>전혀 관계없는 질문에만 <span style="color:#787774;"><code>제공된 자료에서 확인되지 않습니다</code></span>로 응답</td></tr></table></div>

---

### 💠 문제 해결 과정

<div class="n-tw"><table class="n-table"><tr><th><b>문제</b></th><th><b>해결</b></th><th><b>결과</b></th></tr><tr><td><span style="color:#787774;"><code>졸음운전 사고 처벌은?</code></span> → 근거엔 <span style="color:#787774;"><code>과로</code></span>만 → 5/5 거절</td><td>처벌 질문 안내 규칙 1문장 추가</td><td>제154조 · 특례법 근거 + 사안별</td></tr><tr><td><span style="color:#787774;"><code>밤새 운전</code></span> ↔ <span style="color:#787774;"><code>2시간 연속 운전</code></span> 다른 대상으로 보고 거절</td><td>가까운 규정은 적용 대상 밝혀 안내</td><td>관계없는 질문만 거절</td></tr><tr><td>관리자 글에 PERCLOS 0.45 같은 지표 · 소수</td><td>쉬운 말로 바꾸기 규칙과 예시</td><td><span style="color:#787774;"><code>최근 30초 중 45% 동안 눈을 감음</code></span></td></tr></table></div>

---

### 💠 코드 보증

<ul>
<li>답변 내 숫자를 근거 자료 및 <code>facts</code>의 수치와 대조 ⇒ 불일치 시 템플릿 문장으로 교체 (<code>is_real = false</code>)</li>
<li>답변 길이 및 한글 포함 여부 검사, 문장 앞의 불필요한 표현(<span style="color:#787774;"><code>[1]에 따르면</code></span>) 제거</li>
<li>단정적 표현 배제, 근거 제시 및 사안별 판단 안내 방식으로 유도</li>
<li>API 키 미설정 또는 호출 실패 시 템플릿 및 대표 규정 원문 3건 반환으로 앱 상시 동작 보장</li>
</ul>

## 7️⃣ RAG 문서 구성

<ul>
<li><code>sleep_detector_api/knowledge/</code> 저장 (<span style="color:#787774;"><code>.txt</code></span> 파일만 수정하면 별도 재학습 없이 색인 자동 재생성)</li>
<li>화물 · 버스 기사의 주요 질의(졸음운전 근거 · 휴게시간 · 휴대전화 · 처벌)에 답변할 수 있는 조문만 선별하여 조 전체 원문 수록</li>
</ul>

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #adb5bd',
      'width': 650,
      'height': 480
    }
  }
}}%%
xychart-beta horizontal
    title "RAG 문서 구성"
    x-axis ["화물 시행규칙 제21조 (휴게 보장)", "도로교통법 제49조 (휴대전화)", "화물 시행규칙 제22조 (운전자 준수)", "도로교통법 제154조 (벌칙)", "교통사고처리 특례법 제3조", "여객 시행규칙 제44조의6 (버스 휴식)", "도로교통법 제45조 (과로 운전 금지)", "도로교통법 시행령 제29조 (핸즈프리)", "도로교통공단 보도자료 (2025.4.11)", "국토교통부 졸음쉼터 (2026.8.11)", "소방청 정책브리핑 (2024.4.9)"]
    y-axis "문단 수" 0 --> 55
    bar [52, 34, 15, 15, 15, 6, 5, 2, 0, 0, 0]
    bar [0, 0, 0, 0, 0, 0, 0, 0, 11, 4, 3]
```

<div class="n-tw"><table class="n-table"><tr><th><b>문서명</b></th><th><b>주요 내용</b></th><th><b>활용 영역</b></th></tr><tr><td><a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20261013&amp;ancYnChk=0"><b>도로교통법 제45조</b></a></td><td>과로 · 질병 · 약물 등 운전 금지 (졸음운전 법적 근거)</td><td>경고 경로 최우선 적용</td></tr><tr><td><a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20261013&amp;ancYnChk=0"><b>도로교통법 제49조</b></a><b> · </b><a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=290387&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20261002&amp;ancYnChk=0"><b>시행령 제29조</b></a></td><td>운전 중 휴대전화 · 영상표시장치 사용 금지 및 핸즈프리 예외</td><td>음성 퀴즈 근거</td></tr><tr><td><a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20261013&amp;ancYnChk=0"><b>도로교통법 제154조</b></a></td><td>제45조 위반(과로 운전)에 대한 벌칙</td><td>처벌 관련 질의</td></tr><tr><td><a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=282123&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20260630&amp;ancYnChk=0"><b>화물자동차 운수사업법 시행규칙 제21조 · 제22조</b></a></td><td>2시간 운전 시 15분 휴게 보장 및 운전자 준수사항</td><td>휴게 알림 · 보고서</td></tr><tr><td><a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=289863&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20260915&amp;ancYnChk=0"><b>여객자동차 운수사업법 시행규칙 제44조의6</b></a></td><td>버스 운수종사자 휴식시간</td><td>버스 기사 안내</td></tr><tr><td><a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=268077"><b>교통사고처리 특례법 제3조</b></a></td><td>교통사고 처벌 특례</td><td>사고 시 처벌 관련 질의</td></tr><tr><td><a href="https://www.koroad.or.kr/main/board/6/302605/board_view.do"><b>도로교통공단 보도자료 (2025.4.11)</b></a></td><td>졸음운전 사고 통계 및 예방수칙</td><td>일반 자료</td></tr><tr><td><a href="https://www.korea.kr/news/policyNewsView.do?newsId=148928003"><b>소방청 정책브리핑 (2024.4.9)</b></a></td><td>졸음운전 예방수칙</td><td>일반 자료</td></tr><tr><td><a href="https://www.korea.kr/multi/visualNewsView.do?newsId=148969850"><b>국토교통부 정책브리핑 (2026.8.11)</b></a></td><td>졸음쉼터 이용 안내</td><td>일반 자료</td></tr></table></div>

<ul>
<li>도로교통법 전체 내용 약 2,000 문단 규모 ⇒ 무료 한도 기준 색인에 약 1시간 소요, 면허 · 주차 등 무관한 조문이 섞여 검색 정확도 저하 ⇒ 필요한 내용만 검출하여 사용</li>
<li>별표로 구성된 범칙금 및 과태료 금액 (<span style="color:#787774;"><code>.hwp</code></span> 원본 내 표 내용 누락) 제외 ⇒ 휴대전화 처벌 금액 질의 시 <span style="color:#787774;"><code>확인되지 않습니다</code></span> 응답</li>
</ul>

---

### 💠 검색 방식

<div class="n-tw"><table class="n-table"><tr><th><b>경고 보고서</b></th><td>주제 · 차종 필터 적용 ⇒ 법령 문서만 대상으로 상위 3건 검색 (<a href="https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&amp;chrClsCd=010202&amp;urlMode=lsInfoP&amp;efYd=20261013&amp;ancYnChk=0">도로교통법 제45조</a> 고정)</td></tr><tr><th><b>규정 안내 챗봇</b></th><td>법령 10건과 일반 자료 4건을 후보로 추출 ⇒ 질문 성격에 따라 라우팅 ⇒ 상위 3건 이상 전달</td></tr><tr><th><b>이어지는 질문 처리</b></th><td>8글자 이하 또는 <span style="color:#787774;"><code>그럼</code></span> · <span style="color:#787774;"><code>그건</code></span> 등 후속 질문에만 직전 질문을 결합하여 검색</td></tr></table></div>

| **문제** | **해결 방안** | **결과** |
| --- | --- | --- |
| 법령 · 보도자료 혼재로 법령 순위 밀림 | 문서 종류 구분 및 핵심 경로는 법령만 검색 | 법령 1위 **4/6 → 6/6** |
| 1 · 2위 점수 차 0.02 미만 (12건 중 7건) | 상위 3건 이상 전달 | 정답 누락 **0건** |
| 자료 외 질문도 유사도 높음 (0.66 vs 0.78 겹침) | 점수 기준선 대신 LLM이 거부 여부 판단 | 거부 **4/4** |
| 모든 질문에 직전 질문 결합 시 처벌 질문이 휴게 조문으로 편향 | 짧고 이어지는 질문에만 직전 질문 결합 | 제154조 · 특례법 근거 확보 |

<p></p>
