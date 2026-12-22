---
id: 06a8f1a411a4837e864c011cf234b1eb
제목: AI 설계서
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 100
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p><strong>우리가 쓰는 AI</strong> / <strong>전체 흐름</strong> / <strong>ML Kit</strong> / <strong>MediaPipe</strong> / <strong>CNN</strong>(모델 · 데이터셋 · 전처리 · 학습 결과) / <strong>LLM</strong>(모델 · 프롬프트) / <strong>RAG</strong>(임베딩 · 문서 · 검색) / <strong>평가 지표</strong></p>
</div></div>

## 1️⃣ 우리가 쓰는 AI

졸음 가드의 AI는 하는 일에 따라 **눈 판정 · 생성(LLM) · 검색(RAG)** 3가지로 구분되고, 모두 8개다.

| **구분** | **`AI`** | **모델** | **위치** | **하는 일** | **설명** |
| --- | --- | --- | --- | --- | --- |
| **눈 판정** | ML Kit 얼굴 인식 | Google ML Kit (구글 제공) | 폰 | 카메라 화면에서 눈 뜸 확률을 계속 계산해 졸음 의심 순간을 찾음 | 2️⃣ · 3️⃣ |
|  | MediaPipe 얼굴 랜드마크 | Face Landmarker (구글 제공) | 서버 | 사진에서 눈꼬리 좌표를 찾아 EAR 계산 · 눈 자르기 | 2️⃣ · 4️⃣ · 5️⃣ |
|  | 눈 감김 CNN | ResNet18 `eye_cnn_548.pt` (직접 학습) | 서버 | 잘라 낸 눈이 감겼을 확률 계산 ⇒ 폰의 졸음 의심을 확인하거나 취소 | 2️⃣ · 5️⃣ · 8️⃣ |
| **생성 (LLM)** | 상황 요약 | `gemini-3.5-flash-lite` | 서버 | 판정 숫자를 관리자가 읽을 한두 문장으로 요약 (2단계부터) | 6️⃣ |
|  | 관리자 보고서 (Agent) | 같은 LLM + 도구 호출 | 서버 | 최근 졸음 기록 · 규정을 스스로 찾아 보고서 4칸 작성 | 6️⃣ |
|  | 운행 정리 | 같은 LLM | 서버 | 운행 종료 때 오늘 운행 요약 · 다음 운행 조언 | 6️⃣ |
|  | 규정 안내 챗봇 | 같은 LLM + 규정 검색 | 서버 | 기사 질문에 찾은 규정 안에서만 답변 | 6️⃣ · 7️⃣ |
| **검색 (RAG)** | 규정 검색 | `gemini-embedding-2` 와 Chroma | 서버 | 법령 8개 · 공식 자료 3건에서 경고 · 질문에 맞는 조문을 찾음 | 7️⃣ |

### 💠 AI가 아닌 것

| **기능** | **정하는 방법** |
| --- | --- |
| **EAR** | MediaPipe가 찾은 눈꼬리 좌표로 계산하는 공식 |

⇒ 눈 판정 AI는 졸음을 **찾고**, LLM · RAG는 경고를 **설명**한다. 경고를 낼지와 단계는 규칙이 정한다

## 2️⃣ 전체 흐름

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
    S1["<b>① 모바일 1차 판정</b><br/><small>Google ML Kit (눈 뜸 확률)<br/>⇒ 미세수면(순간 졸음) · PERCLOS 의심</small>"]
    S2["<b>② 서버 2차 검증</b><br/><small>원본 입력 이미지 ⇒ MediaPipe ⇒ crop_eye() ⇒ prep_eye()<br/>CNN (감음 0.4) + EAR (0.23) ⇒ 둘 다 [뜸]일 때만 경고 취소</small>"]
    S3["<b>③ 경고 확정 및 단계 분류</b><br/><small>사전 정의 규칙 기반 단계 결정<br/>1단계(주의) / 2단계(휴식 권고) / 3단계(긴급)</small>"]
    S4["<b>④ LLM 요약 생성</b><br/><small>gemini-3.5-flash-lite 모델 사용<br/>핵심 상황 요약 ⇒ 관리자 보고서 (Agent) 및 운행 정리</small>"]
    S5["<b>⑤ RAG 규정 검색</b><br/><small>gemini-embedding-2 모델 + Chroma<br/>법령 8조 + 공식 자료 3건 ⇒ 보고서 및 규정 안내 챗봇 답변의 근거</small>"]
    CHAT["<b>규정 안내 챗봇</b><br/><small>휴식 시간 및 운행 관련 질의 전용<br/>질문 ⇒ 근거 번호([n]) 포함 답변 및 규정 카드 제공</small>"]

    S1 --> S2 --> S3 --> S4
    S5 -->|근거 규정| S4
    S5 --> CHAT

    classDef gray fill:#f8f9fa,stroke:#adb5bd,stroke-width:1.5px,color:#212529
    class S1,S2,S3,S4,S5,CHAT gray
```

⇒ 판정 및 단계 흐름은 규칙에 따라 진행, **AI는 확인 및 설명 담당** (AI가 틀려도 경고 자체 변경 X)

## 3️⃣ ML Kit (폰 1차 판정)

| **항목** | **내용** |
| --- | --- |
| **선택 이유** | 폰 안에서 바로 돌아 카메라 화면을 서버로 계속 보내지 않음 (졸음 의심 순간의 사진 1장만 전송) · 눈 뜸 확률을 바로 줌 |
| **설정** | 눈 뜸 확률 계산 켬 · 빠른 모드 · 최소 얼굴 크기 0.15 (조수석 · 뒷좌석 얼굴 무시) |
| **속도** | 시연 폰 한 화면 76ms · 초당 10.1장  |

| **판정** | **규칙** |
| --- | --- |
| **감김** | 두 눈 평균 눈 뜸 확률 0.4 미만 |
| **미세수면(순간 졸음) 의심** | 감김이 1.5초 이어짐 |
| **피로 누적 의심 (PERCLOS)** | 최근 30초 감김 비율 15% 이상 |
| **고개 숙임** | 평소 고개 각도보다 6° 이상 숙인 채 3초 ⇒ 미세수면 의심 (계기판 보기 1.0 ~ 2.3초와 구분) |
| **웃음** | 웃음 확률 0.8 이상이면 감김으로 세지 않음 (크게 웃으면 눈이 가늘어져 감김으로 오판) |
| **얼굴 없음** | 3초 이어지면 '카메라를 확인하세요' 안내 (감김으로 세지 않음) |
| **반쯤 감은 눈** | ML Kit은 뜸으로 보므로 10초마다 사진 1장을 보내 서버 EAR가 판정 |

⇒ ML Kit은 졸음을 **의심**만 하고, 확정은 서버가 한다

## 4️⃣ MediaPipe Face Landmarker (서버 눈 좌표)

| **항목** | **내용** |
| --- | --- |
| **선택 이유** | 얼굴 점 478개 중 눈꺼풀 · 눈꼬리 위치를 찾아 EAR 계산과 CNN 눈 자르기를 같은 좌표로 함 (학습 전처리도 같은 함수) |
| **모델** | `face_landmarker.task` (구글 공개 모델) |
| **쓰는 점** | 눈마다 6개, 모두 12개 (33 · 160 · 158 · 133 · 153 · 144 / 362 · 385 · 387 · 263 · 373 · 380) |
| **EAR 기준** | 기본 0.23. 출발 전 정면 사진 5장으로 개인 기준 (뜬 눈 EAR 중간값 × 0.7, 0.15 ~ 0.25) |
| **반쯤 감은 눈** | 출발 전 뜬 눈 EAR × 0.85 미만이 최근 4번 중 3번이면 피로 누적으로 확정 |
| **얼굴을 못 찾으면** | 경고 취소 (손으로 가림 · 폰이 돌아감). 서버 오류일 때만 폰 판단대로 확정 |

## 5️⃣ 눈 감김 CNN

### 💠 모델 선택 (ResNet18)

| **항목** | **내용** |
| --- | --- |
| **구조** | ResNet18 (ImageNet 사전학습 ⇒ 전이학습), 흑백 1채널 ⇒ 3채널 복사, 마지막 층 출력 1개 (감음 확률) |
| **입력** | 64×64 흑백 눈 사진 ⇒ 깊은 모델 불필요 ⇒ ResNet 중 가장 얕은 18층 |
| **속도 및 크기** | 서버 CPU 눈 1개 약 5 ~ 13ms, 파일 44.8MB (서버 GPU 없음) |
| **학습 환경** | Colab T4, 조기 종료 (val 손실 기준), 미세조정은 학습률 1/10 |

- EfficientNet-B0 · MobileNetV3 ⇒ 한국인 데이터 같은 수준 · 3개 앙상블 ⇒ CPU 3배 (65ms)
- 핸드폰 1차 판정 (ML Kit), 서버 2차 판정 (CNN)  ⇒  폰 경량 모델 (MobileNet) 필수 X

---

### 💠 데이터셋

| **데이터** | **대상** | **촬영 방식** | **특징** | **역할** |
| --- | --- | --- | --- | --- |
| [**MRL Eye Dataset**](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset) | 외국인 (37명) | 적외선 | 눈만 흑백 | 학습 1단계 (기본) |
| [**AI-Hub 173 (졸음운전 예방을 위한 운전자 상태 정보 영상)**](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&searchKeyword=%EC%A1%B8%EC%9D%8C%EC%9A%B4%EC%A0%84%20%EC%98%88%EB%B0%A9%EC%9D%84%20%EC%9C%84%ED%95%9C%20%EC%9A%B4%EC%A0%84%EC%9E%90%20%EC%83%81%ED%83%9C%20%EC%A0%95%EB%B3%B4%20%EC%98%81%EC%83%81&aihubDataSe=data&dataSetSn=173) | 한국인 실제 운전자 | 적외선 | 버스, 트럭 등 환경 | 학습 2단계 (미세조정) |
| [**AI-Hub 548 (안구 움직임 영상 데이터)**](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548) | 한국인 | 웹캠 컬러 | `뜸`, `반쯤 감음`, `감음` 라벨 | 학습 3단계 (서버 모델 및 최종 시험지) |
| [**AI-Hub 71421 (디스플레이 중심 안구 움직임)**](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71421) | 한국인 | 컬러 | 화면 보는 영상 | 처음 보는 데이터 시험만 |
| [**CEW (Closed Eyes in the Wild)**](https://parnec.nuaa.edu.cn/_upload/tpl/02/db/731/template731/pages/xtan/ClosedEyeDatabases.html) | 외국인 인터넷 얼굴 | — | 눈 약 15px | 원인 확인만 (학습 X) |
| **팀 사진** | 팀원 5명 | 컬러 | 갤럭시 S10 5G 촬영 | 시연 조건 확인 (학습 X) |

⇒ 앱(App)은 폰 컬러 카메라 및 한국인 운전자 대상, 적외선 및 외국인 데이터만으로는 부족하여 순서대로 3단계 학습

---

### 💠 전처리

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
    S1["<b>① 눈꼬리 좌표 추출</b><br/><small>MediaPipe Face Landmarker<br/>눈꼬리 두 점 추출</small>"]
    S2["<b>② 눈 영역 크롭 (Crop)</b><br/><small>한 변 = 눈 폭 × 1.5 · 중심 = 눈 중심보다 0.03 위<br/>(MRL 평균 눈 사진 측정값)</small>"]
    S3["<b>③ 흑백 변환 및 크기 통일</b><br/><small>적외선과 컬러 모두 같은 1채널로<br/>⇒ 3채널 복사</small>"]
    S4["<b>④ 이미지별 정규화</b><br/><small>평균 0 · 표준편차 1<br/>밝기와 카메라 차이 제거 (5-fold 0.942 최고)</small>"]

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

```mermaid
%%{init: {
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
    y-axis "균형 정확도 (%)" 92 --> 96
    bar [94.2, 0, 0, 0]
    bar [0, 94.0, 93.8, 93.6]
```

| **정규화 방식** | **5-fold 평균 (%)** |
| --- | --- |
| **`z` (지금)**    | **94.2**    |
| `clahe` | 94.0    |
| `hist` | 93.8    |
| `clahe_res` | 93.6    |

```mermaid
%%{init: {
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
    y-axis "균형 정확도 (%)" 97 --> 100
    bar [98.7, 0, 0, 0]
    bar [0, 98.7, 98.5, 98.6]
```

| **정규화 방식** | **5-fold 평균 (%)** |
| --- | --- |
| **`z` (지금)** | **98.7**    |
| `clahe` | 98.7    |
| `hist` | 98.5    |
| `clahe_res` | 98.6    |

```mermaid
%%{init: {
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
    y-axis "균형 정확도 (%)" 96 --> 100
    bar [97.7, 0, 0, 0]
    bar [0, 97.8, 97.6, 97.2]
```

| **정규화 방식** | **5-fold 평균 (%)** |
| --- | --- |
| **`z` (지금)** | **97.7**    |
| `clahe` | 97.8    |
| `hist` | 97.6    |
| `clahe_res` | 97.2 |

---

### 💠 데이터 분할 및 균형

- 전체 데이터 인물 (운전자) 단위 분할 ⇒ **동일 인물 중복 완전히 배제 및 수치 검증 완료**
- 실제 데이터 내 [감음] 비율 2~17% ⇒ 불균형 보완을 위해 학습 시 [감음], [뜸] 데이터를 1:1 비율로 균등 추출 적용

```mermaid
%%{init: {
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
```

| **구분** | **인원수** | **비율** |
| --- | --- | --- |
| 학습    | 324명    | 38.3% |
| 고르기    | 115명    | 13.6% |
| 측정    | 151명    | 17.9% |
| 최종 시험    | 255명    | 30.2% |
| **합계** | **845명**    | **100.0%** |

```mermaid
%%{init: {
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
```

| **구분** | **인원수** | **비율** |
| --- | --- | --- |
| train    | 16명    | 43.2% |
| val    | 10명    | 27.0% |
| test    | 11명    | 29.7% |
| **합계** | **37명**    | **100.0%** |

---

### 💠 학습 결과

```mermaid
%%{init: {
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
    y-axis "균형 정확도 (%)" 50 --> 100
    bar [82.5, 0]
    bar [0, 93.8]
```

| **구분** | **모델 파일** | **균형 정확도** | **비고** |
| --- | --- | --- | --- |
| **MRL 단독 학습** | `eye_cnn.pt` | 82.5% | 기본 학습 |
| **AI-Hub 173 미세조정** | `eye_cnn_aihub.pt` | **93.8%** | **+11.3%p 향상** |

```mermaid
%%{init: {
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
    y-axis "균형 정확도 (%)" 50 --> 100
    bar [83.1, 0]
    bar [0, 99.4]
```

| **구분** | **모델 파일** | **균형 정확도** | **비고** |
| --- | --- | --- | --- |
| **AI-Hub 173 미세조정** | `eye_cnn_aihub.pt` | 83.1% | 적외선 기준 모델 |
| **AI-Hub 548 추가 학습** | `eye_cnn_548.pt` (최종 모델) | **99.4%** | **+16.3%p 향상** |

⇒ **정확도에 영향을 미친 것**은 모델 종류가 아닌 **데이터**

같은 ResNet18 모델 사용, MRL 단독(82.5%) → AI-Hub 173 미세조정(93.8%) → AI-Hub 548 추가 학습(99.4%)

## 6️⃣ LLM (상황 요약 · 관리자 보고서 · 운행 정리 · 챗봇)

### 💠 모델 선택 (`gemini-3.5-flash-lite`)

| **응답 안정성 및 속도** | 테스트 호출 21회 모두 첫 시도 성공, 대부분 1~2초 이내 응답 |
| --- | --- |
| **제외 모델** | `gemini-3.8-flash`<br /><br />• 503 오류 및 60초 시간 초과 반복 발생 ⇒ 실시간 경고 서비스에 부적합 판단 |
| **예비 모델 (Fallback)** | `gemini-3.1-flash-lite`<br /><br />• 주 모델 호출 실패 시 자동 전환 |
| **호출 설정** | `temperature: 0.2`, `reasoning_effort: low` 적용 및 OpenAI 호환 엔드포인트(API)로 호출 |
| **호출 최적화** | 일일 무료 한도 (약 20회) ⇒ 1단계 (첫 졸음) LLM 호출 X, 숫자 템플릿만 출력 ⇒ 2단계부터 LLM 호출 설계 |

---

### 💠 프롬프트 4가지

| **프롬프트** | **입력** | **출력** | **파일** |
| --- | --- | --- | --- |
| **상황 요약** | 판정 수치 (얼굴 사진은 보내지 않음) | 1~2문장 요약 (-해요체 · 120자 이내) | `sleep_detector_api/services/llm_service.py` |
| **관리자 보고서 (Agent)** | `facts`, 도구 (최근 졸음 기록 및 규정 검색) | 4개 필드 구성 JSON | `sleep_detector_api/services/agent_service.py` |
| **운행 정리** | 당일 운행 통계(`stats`) | JSON (`summary` 80자 · `advice` 70자) | `sleep_detector_api/services/agent_service.py` |
| **규정 안내 챗** | 질문, 최근 대화 6건, 근거 자료 | 2~5문장 답변, 출처 번호(`[n]`) | `sleep_detector_api/services/chat_service.py` |

---

### 💠 상황 요약

| **항목** | **규칙 내용** |
| --- | --- |
| **역할** | 운수회사 졸음운전 관제 시스템의 상황 요약 담당 |
| **근거 제한** | 주어진 수치만 근거로 사용하며 원인, 건강, 감정 추측 금지 |
| **수치 표기** | 숫자 임의 변경 및 신규 생성 금지 (`약 2초` 수준의 반올림만 허용) |
| **용어 규칙** | 영어 용어 사용 금지 (`microsleep` → 미세수면(순간 졸음), `PERCLOS` → 눈 감은 비율) |
| **출력 형식** | -해요체로 요약 문장만 출력 (Few-shot 예시 1건 포함) |

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><h4><strong>입력</strong></h4>
<p>졸음 종류 순간 졸음, 연속 감김 2.1초, 최근 30초 눈 감은 비율 33%, 10분 안 2번째 졸음</p>
<hr>
<h4><strong>출력</strong></h4>
<p>약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.</p>
</div></div>

---

### 💠 관리자 보고서 (Agent)

| **항목** | **규칙 내용** |
| --- | --- |
| **경고 단계** | 사전 규칙으로 이미 결정된 경고 단계를 임의로 변경 금지 |
| **근거 규정 선택** | 연속 운전 기준 미만 시 도로교통법 제45조만 적용 / 기준 이상 시 휴게시간 규정 + 제45조 함께 적용 |
| **관리자 조치 범위** | 시스템 내 정의된 3가지 항목 내에서만 제시 (① 기사에게 전화 ② 정차 · 휴식 확인 ③ `조치완료`) |
| **출력 형식** | 단일 JSON 객체 (`situation`, `stage_reason`, `regulation`, `recommended_action`) |

⇒ 프롬프트 원문 · 도구 · 입출력 · 안전장치는 [Agent 안내 프롬프트](#sleep_detector/n/9b78f1a411a482d2a01a01e4334baa6f) 참고

---

### 💠 운행 정리

| **항목** | **규칙 내용** |
| --- | --- |
| **입력** | 서버가 센 오늘 운행 숫자 `stats` (운전 분 · 졸음 횟수 · 최고 단계 · 휴식 횟수 · 휴식 분 · 경고 시간표) |
| **근거 제한** | `stats`의 숫자만 사용, 새 숫자 금지 |
| **표현** | 해요체 · 영어 금지 · 부드럽게 |
| **출력 형식** | JSON (`summary` 오늘 운행 정리 2문장 이내 80자 · `advice` 다음 운행 조언 1 ~ 2문장 70자) |
| **응답 방식** | [운행 종료] 때 숫자 템플릿 문장을 먼저 보여 주고, AI 문장이 만들어지면 바꿔 끼움 |

---

### 💠 규정 안내 챗봇

| **항목** | **규칙 내용** |
| --- | --- |
| **답변 범위 및 분량** | `[근거]` 내용만 사용하여 2~5문장으로 작성 |
| **출처별 표현 구분** | 의무 및 금지는 법령 근거로만 서술 / 일반 자료는 권고 및 통계로만 서술 |
| **자료 간 차이 처리** | 법령과 일반 자료가 다를 경우 법령 및 적용 대상(화물 · 시외버스 등)을 함께 명시 |
| **처벌 관련 질의** | 졸음운전 처벌 질문 시 과로 운전 법령을 관련 근거로 안내하고 `사안에 따라 다름` 명시 |
| **적용 대상 제한** | 근거에 없는 대상(예: 택시)에 적용된다고 서술 금지 |
| **범위 외 질의** | 전혀 관계없는 질문에만 `제공된 자료에서 확인되지 않습니다`로 응답 |

---

### 💠 문제 해결 과정

| **문제** | **해결** | **결과** |
| --- | --- | --- |
| `졸음운전 사고 처벌은?` → 근거엔 `과로`만 → 5/5 거절 | 처벌 질문 안내 규칙 1문장 추가 | 제154조 · 특례법 근거 + 사안별 |
| `밤새 운전` ↔ `2시간 연속 운전` 다른 대상으로 보고 거절 | 가까운 규정은 적용 대상 밝혀 안내 | 관계없는 질문만 거절 |
| 관리자 글에 PERCLOS 0.45 같은 지표 · 소수 | 쉬운 말로 바꾸기 규칙과 예시 | `최근 30초 중 45% 동안 눈을 감음` |

---

### 💠 코드 보증

- 답변 내 숫자를 근거 자료 및 `facts`의 수치와 대조 ⇒ 불일치 시 템플릿 문장으로 교체 (`is_real = false`)
- 답변 길이 및 한글 포함 여부 검사, 문장 앞의 불필요한 표현(`[1]에 따르면`) 제거
- 단정적 표현 배제, 근거 제시 및 사안별 판단 안내 방식으로 유도
- API 키 미설정 또는 호출 실패 시 템플릿 및 대표 규정 원문 3건 반환으로 앱 상시 동작 보장

## 7️⃣ RAG (규정 검색)

### 💠 임베딩 모델 (`gemini-embedding-2`)

| **임베딩 모델 교체** | `gemini-embedding-001` ⇒ `gemini-embedding-2` |  |
| --- | --- | --- |
| **검색 성능 개선** | **Top-3 정확도(정답 3위 이내)** | 16/16 유지 |
|  | **임베딩 단독 Top-1 정확도** | 14/16 ⇒ **15/16 향상** |
|  | **MRR** | 0.891 ⇒ **0.948 향상** |
| **입력 형식 적용** | `task_type` 파라미터 대신 공식 문서 가이드에 따라 텍스트 앞에 작업 구분(검색어/문서) 명시하는 방식 적용 |  |
| **벡터 저장소** | Chroma 사용 (`sleep_detector_api/chroma_db/`) |  |

---

### 💠 문서 구성

- `sleep_detector_api/knowledge/` 저장 (`.txt` 파일만 수정하면 별도 재학습 없이 색인 자동 재생성)
- 화물 · 버스 기사의 주요 질의(졸음운전 근거 · 휴게시간 · 휴대전화 · 처벌)에 답변할 수 있는 조문만 선별하여 조 전체 원문 수록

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

| **문서명** | **주요 내용** | **활용 영역** |
| --- | --- | --- |
| [**도로교통법 제45조**](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&chrClsCd=010202&urlMode=lsInfoP&efYd=20261013&ancYnChk=0) | 과로 · 질병 · 약물 등 운전 금지 (졸음운전 법적 근거) | 경고 경로 최우선 적용 |
| **[도로교통법 제49조](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&chrClsCd=010202&urlMode=lsInfoP&efYd=20261013&ancYnChk=0) · [시행령 제29조](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=290387&chrClsCd=010202&urlMode=lsInfoP&efYd=20261002&ancYnChk=0)** | 운전 중 휴대전화 · 영상표시장치 사용 금지 및 핸즈프리 예외 | 음성 퀴즈 근거 |
| [**도로교통법 제154조**](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&chrClsCd=010202&urlMode=lsInfoP&efYd=20261013&ancYnChk=0) | 제45조 위반(과로 운전)에 대한 벌칙 | 처벌 관련 질의 |
| [**화물자동차 운수사업법 시행규칙 제21조 · 제22조**](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=282123&chrClsCd=010202&urlMode=lsInfoP&efYd=20260630&ancYnChk=0) | 2시간 운전 시 15분 휴게 보장 및 운전자 준수사항 | 휴게 알림 · 보고서 |
| [**여객자동차 운수사업법 시행규칙 제44조의6**](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=289863&chrClsCd=010202&urlMode=lsInfoP&efYd=20260915&ancYnChk=0) | 버스 운수종사자 휴식시간 | 버스 기사 안내 |
| [**교통사고처리 특례법 제3조**](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=268077) | 교통사고 처벌 특례 | 사고 시 처벌 관련 질의 |
| [**도로교통공단 보도자료 (2025.4.11)**](https://www.koroad.or.kr/main/board/6/302605/board_view.do) | 졸음운전 사고 통계 및 예방수칙 | 일반 자료 |
| [**소방청 정책브리핑 (2024.4.9)**](https://www.korea.kr/news/policyNewsView.do?newsId=148928003) | 졸음운전 예방수칙 | 일반 자료 |
| [**국토교통부 정책브리핑 (2026.8.11)**](https://www.korea.kr/multi/visualNewsView.do?newsId=148969850) | 졸음쉼터 이용 안내 | 일반 자료 |

- 도로교통법 전체 내용 약 2,000 문단 규모 ⇒ 무료 한도 기준 색인에 약 1시간 소요, 면허 · 주차 등 무관한 조문이 섞여 검색 정확도 저하 ⇒ 필요한 내용만 검출하여 사용
- 별표로 구성된 범칙금 및 과태료 금액 (`.hwp` 원본 내 표 내용 누락) 제외 ⇒ 휴대전화 처벌 금액 질의 시 `확인되지 않습니다` 응답

---

### 💠 문서 전처리

- 1개의 조항을 1개의 문서로 구성, 첫 줄 머리말(`법령명 | 조항 | 시행일 | 출처 URL`) 명시
- 항 · 호 단위로 분할하되, 목(`가.` )과 세목(`1)` )은 직전 호에 병합 ⇒ 문맥 유지
- 연혁 표기(`[본조신설 …]`) 및 `※` 문단 색인 제외 ⇒ 빈 문단 발생 제거 (상위 5건 ⇒ 0건)
- 문서 종류(`law` / `guide`), 주제(`drowsy` · `rest` · `phone` · `penalty`), 차종(`화물` / `여객`) 항목 부여

---

### 💠 검색 방식

| **경고 보고서** | 주제 · 차종 필터 적용 ⇒ 법령 문서만 대상으로 상위 3건 검색 ([도로교통법 제45조](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291133&chrClsCd=010202&urlMode=lsInfoP&efYd=20261013&ancYnChk=0) 고정) |
| --- | --- |
| **규정 안내 챗봇** | 법령 10건과 일반 자료 4건을 후보로 추출 ⇒ 질문 성격에 따라 라우팅 ⇒ 상위 3건 이상 전달 |
| **이어지는 질문 처리** | 8글자 이하 또는 `그럼` · `그건` 등 후속 질문에만 직전 질문을 결합하여 검색 |

| **문제** | **해결 방안** | **결과** |
| --- | --- | --- |
| 법령 · 보도자료 혼재로 법령 순위 밀림 | 문서 종류 구분 및 핵심 경로는 법령만 검색 | 법령 1위 **4/6 → 6/6** |
| 1 · 2위 점수 차 0.02 미만 (12건 중 7건) | 상위 3건 이상 전달 | 정답 누락 **0건** |
| 자료 외 질문도 유사도 높음 (0.66 vs 0.78 겹침) | 점수 기준선 대신 LLM이 거부 여부 판단 | 거부 **4/4** |
| 모든 질문에 직전 질문 결합 시 처벌 질문이 휴게 조문으로 편향 | 짧고 이어지는 질문에만 직전 질문 결합 | 제154조 · 특례법 근거 확보 |

## 8️⃣ 평가 지표

| **지표** | **정의** | **평가 목적** | **적용 영역** |
| --- | --- | --- | --- |
| **균형 정확도** | (감은 눈 정확도 + 뜬 눈 정확도) ÷ 2 | 감은 눈 비율이 2% 수준인 불균형 데이터에서도 성능 왜곡 방지 | CNN 대표 지표 |
| **감음 재현율** | 실제 감은 눈 중 `감음`으로 판정한 비율 | 졸음 미탐(놓침) 여부 확인 | CNN |
| **감음 정밀도** | `감음` 판정 중 실제 감은 눈인 비율 | 오경보(틀린 경고) 발생 여부 확인 | CNN |
| **감은 눈 취소율** | 실제 감은 눈을 서버가 경고 취소 처리한 비율 | 가장 위험한 오류(졸음 경고 누락) 발생 확인 | 서버 규칙 (CNN + EAR) |
| **뜬 눈 오경보율** | 실제 뜬 눈을 경고로 확정한 비율 | 불필요한 경고 발생 빈도 확인 | 서버 규칙 · 최종 시험 |
| **Top-3 적중률** | 정답 문단이 검색 결과 상위 3위 이내에 포함된 비율 | 검색 결과 내 정답 포함 여부 확인 | RAG 검색 |
| **MRR** | 정답 순위 역수의 평균 (1위 = 1, 2위 = 0.5) | 정답 문단의 상위 노출 정도 확인 | RAG 검색 |
| **미근거 숫자 및 조문 수** | 근거 자료에 없는 숫자 및 조항을 생성한 건수 | 환각(근거 없는 정보 생성) 여부 확인 | LLM + RAG 답변 |
| **거부율** | 자료 외 질문에 `확인되지 않습니다`로 응답한 비율 | 범위 외 질문에 대한 오답 방지 여부 확인 | LLM + RAG 답변 |

- 단순 정확도 사용 시 모든 데이터를 `뜸`으로 예측해도 98% 산출 왜곡 발생 ⇒ **균형 정확도, 감음 재현율, 감음 정밀도** 기준으로 평가
- 최종 시험의 객관성 확보를 위해 시험 전 판정 규칙 선행 커밋 (`notebooks/new_test_rules.md`)
- **주요 검증 결과**

    | **영역** | **평가 항목** | **결과** |
    | --- | --- | --- |
    | **CNN (`eye_cnn_548.pt`)** | AI-Hub 548 Validation 균형 정확도 | 99.4% |
    |  | AI-Hub 71421 Validation 감은 눈 재현율 | 261/261 (100%) |
    |  | 감은 눈 취소율 | 0% |
    | **RAG** | 미근거 숫자 및 조문 | 0건 |
    |  | 자료 외 질문 거부 | 4/4 (100%) |
