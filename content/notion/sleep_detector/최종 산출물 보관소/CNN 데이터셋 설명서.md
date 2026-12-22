---
id: 2808f1a411a4824bbe1901d1ff8b70c9
제목: CNN 데이터셋 설명서
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 160
---

## 1️⃣ 전체 데이터셋

| **데이터** | **출처** | **라이선스 및 이용 조건** | **규모** | **역할** |
| --- | --- | --- | --- | --- |
| [**MRL Eye Dataset**](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset) | 체코 VŠB 오스트라바 공과대 MRL 연구실 | 공식 공개(별도 문구 없음) · Kaggle 판 MIT 표기 (논문 인용) | 37명 · 84,898장 | 학습 1단계 |
| [**AI-Hub 173 (졸음운전 예방을 위한 운전자 상태 정보 영상)**](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&searchKeyword=%EC%A1%B8%EC%9D%8C%EC%9A%B4%EC%A0%84%20%EC%98%88%EB%B0%A9%EC%9D%84%20%EC%9C%84%ED%95%9C%20%EC%9A%B4%EC%A0%84%EC%9E%90%20%EC%83%81%ED%83%9C%20%EC%A0%95%EB%B3%B4%20%EC%98%81%EC%83%81&aihubDataSe=data&dataSetSn=173) | AI-Hub (한국지능정보사회진흥원) | AI-Hub 이용약관 (연구 · 개발용, 재배포 금지, 출처 표기) | 운전자 599명 · 눈 223,872개 | 학습 2단계 |
| [**AI-Hub 548 (안구 움직임 영상 데이터)**](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548) | AI-Hub | AI-Hub 이용약관 (재배포 금지) | 한국인 1,510명 · 1280×720 | 학습 3단계 · 고르기 · 최종 시험 |
| [**AI-Hub 71421 (디스플레이 중심 안구 움직임)**](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71421) | AI-Hub | AI-Hub 이용약관 (재배포 금지) | 전체 485GB 중 일부 (6명 · 1,056장 / 47명) | 처음 보는 데이터 시험 |
| [**CEW (Closed Eyes in the Wild)**](https://parnec.nuaa.edu.cn/_upload/tpl/02/db/731/template731/pages/xtan/ClosedEyeDatabases.html) | Song 외 (2014, Pattern Recognition) · 난징 항공우주대 | 연구용 공개 (논문 인용) | 얼굴 2,423장 (`뜸` 1,252 · `감음` 1,171) | 원인 확인 전용 |
| **팀 사진** | 팀원 5명 직접 촬영 (갤럭시 S10 5G) | 팀원 동의 · 내부용 (얼굴 비공개, 눈 영역만 사용) | 458~518장 | 시연 조건 확인 |

## 2️⃣ 데이터별 설명

### 💠 **[MRL Eye Dataset](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset)**

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_0c6351bed40e.png"></figure>
<figcaption class="n-cap">image.png</figcaption>

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_fd153392164d.png"></figure>
<figcaption class="n-cap">image.png</figcaption>
</div></div>

| **항목** | **내용** |
| --- | --- |
| **출처** | MRL 연구실 공식 페이지 · [Kaggle](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset) (원본 포크) |
| **규모 및 해상도** | 37명(남 33명, 여 4명), 84,898장, 정사각형 52~299px (중간값 87px) |
| **센서 및 검출** | 센서 3종(RealSense 640×480 · IDS 1280×1024 · Aptina 752×480), 눈 영역 HOG + SVM 검출 |
| **라벨 구성** | `뜸`, `감음` 2종, 폴더 라벨과 파일명 불일치 0장, 감음 비율 49.4% |
| **데이터 분할** | 기존 Kaggle 분할은 37명 전원이 `train`/`val`/`test`에 중복 포함<br /><br />⇒  피험자 번호 기준 직접 분할 (`train` 16명 · `va`l 10명 · `test` 11명, 전 구간 감음 49.4% 유지) |

⇒ 피험자별 감은 눈 비율 편차가 2~100%로 극단적 ⇒ 인물 단위 분할 시 감음 비율까지 맞추는 분할 필수

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #868e96',
      'width': 1000,
      'height': 320
    }
  }
}}%%
xychart-beta
    title "피험자별 감은 눈 비율 (%)"
    x-axis ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37"]
    y-axis "감은 눈 비율 (%)" 0 --> 105
    bar [2, 2.5, 3.5, 4, 9, 11, 13, 14, 14, 14.5, 15.5, 16, 24, 27, 33, 33.5, 34, 43, 47, 52, 57, 59, 69, 80, 82.5, 82.5, 83, 84, 90.5, 91, 91.5, 94, 96, 98.5, 99.8, 100, 100]
    line [49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4, 49.4]
```

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#868e96',
      'width': 1000,
      'height': 320
    }
  }
}}%%
xychart-beta
    title "피험자별 이미지 장수"
    x-axis ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37"]
    y-axis "장수" 0 --> 10500
    bar [750, 6150, 650, 700, 1500, 550, 1400, 1000, 650, 1750, 750, 700, 1400, 750, 1250, 382, 6200, 8850, 6200, 8700, 3250, 10257, 1150, 1650, 700, 3600, 420, 4400, 1150, 1900, 1650, 400, 750, 600, 1050, 1100, 850]
```

---

### 💠 **[AI-Hub 173 (졸음운전 예방을 위한 운전자 상태 정보 영상)](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&searchKeyword=%EC%A1%B8%EC%9D%8C%EC%9A%B4%EC%A0%84%20%EC%98%88%EB%B0%A9%EC%9D%84%20%EC%9C%84%ED%95%9C%20%EC%9A%B4%EC%A0%84%EC%9E%90%20%EC%83%81%ED%83%9C%20%EC%A0%95%EB%B3%B4%20%EC%98%81%EC%83%81&aihubDataSe=data&dataSetSn=173)**

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_f2c1fec69295.png"></figure>
<figcaption class="n-cap">eda_ex_aihub173.png</figcaption>

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_e3c845e0030d.png"></figure>
<figcaption class="n-cap">eda_ex_aihub173.png</figcaption>
</div></div>

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#868e96',
      'width': 850,
      'height': 340
    }
  }
}}%%
xychart-beta
    title "AI-Hub 173 감은 눈 비율 (%)"
    x-axis ["2", "5", "7", "10", "12", "15", "17", "20", "22", "25", "27", "30", "32", "35", "37", "40", "42", "45", "47", "50", "52", "55", "57", "60", "62", "65", "67", "70", "72"]
    y-axis "운전자 수" 0 --> 75
    bar [16, 46, 60, 72, 57, 43, 43, 39, 37, 36, 36, 20, 14, 12, 6, 7, 2, 8, 4, 4, 4, 5, 0, 1, 0, 0, 1, 0, 2]
```

| **항목** | **내용** |
| --- | --- |
| **규모 및 구성** | 운전자 599명 · 자른 눈 223,872개 · 차종 4종(버스 · 승용 · 택시 · 트럭) · 실제도로 / 통제환경 |
| **라벨 구성** | 눈별 `열림`, `닫힘` · 양안 모두 감은 사진 약 8% · 운전자별 감은 눈 비율 0~70% (가운데값 14.6%) |
| **데이터 분할** | 운전자 단위 분할 · `test`는 실제도로 운전자만 사용(눈 33,190개) · 통제환경 216명은 참고용 |
| **전처리** | 서버와 동일한 방식으로 눈 영역 크롭 (`notebooks/aihub_crop.py`) |

⇒ 마스크 착용 시 MediaPipe 얼굴 미검출률 47.6% (미착용 시 4.7%)

---

### 💠 **[AI-Hub 548 (안구 움직임 영상 데이터)](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548)**

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_20c758ae6512.png"></figure>
<figcaption class="n-cap">image.png</figcaption>

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_cbe55c620d15.png"></figure>
<figcaption class="n-cap">image.png</figcaption>
</div></div>

| **항목** | **내용** |
| --- | --- |
| **규모 및 환경** | 한국인 1,510명 · 1280×720 · 촬영 거리 30/50cm · 시선 방향(정면 · 좌 · 우) |
| **라벨 구성** | `뜸`, `반쯤 감음`, `감음` 3종 · 감음 1.5~1.8%, 반쯤 감음 1.7~1.8% (시선 추적용 데이터 특성상 극소수) |
| **기존 분할 문제** | 기존 Validation 65명 전원이 Training에도 중복 포함됨 (사진 단위 분할) |
| **해결 방안** | 인물 번호 기준으로 역할을 고정하여 동일 인물 중복 완전 배제 |

| **묶음** | **규모** | **역할** |
| --- | --- | --- |
| **Training TS_G1_1** | 324명 · 눈 44,707개 | 모델 학습 (Validation 인물 자동 제외) |
| **Training 고르기용** | 115명 | 기준값 · 설정 선별 |
| **Validation** | 151명 | 성능 측정 (1회) |
| **Training TS_G1_2** | 255명 | 최종 시험지 (최초 검증용) |

---

### 💠 **[AI-Hub 71421 (디스플레이 중심 안구 움직임)](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71421)**

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_ea09c2d84be3.png"></figure>
<figcaption class="n-cap">image.png</figcaption>
</div></div>

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #adb5bd, #495057',
      'width': 600,
      'height': 300
    }
  }
}}%%
xychart-beta
    title "AI-Hub 548 Validation 눈 뜬 정도(EAR) 분포"
    x-axis ["0.0", "0.05", "0.1", "0.15", "0.2", "0.23", "0.25", "0.3", "0.35", "0.4", "0.45", "0.5"]
    y-axis "빈도" 0 --> 100
    line [0, 1, 2, 4, 10, 20, 45, 80, 75, 45, 15, 2]
    line [0, 2, 4, 6, 12, 14, 12, 10, 6, 2, 0, 0]
    line [2, 15, 25, 38, 48, 50, 40, 20, 10, 5, 1, 0]
```

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #adb5bd, #495057',
      'width': 600,
      'height': 300
    }
  }
}}%%
xychart-beta
    title "팀 사진 눈 뜬 정도(EAR) 분포"
    x-axis ["0.0", "0.05", "0.1", "0.15", "0.2", "0.23", "0.25", "0.3", "0.35", "0.4", "0.45", "0.5"]
    y-axis "빈도" 0 --> 100
    line [0, 0, 0, 1, 12, 25, 30, 85, 78, 52, 18, 1]
    line [0, 1, 2, 5, 12, 15, 22, 16, 10, 5, 1, 0]
    line [2, 38, 46, 28, 22, 18, 14, 11, 4, 1, 0, 0]
```

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #495057',
      'width': 600,
      'height': 300
    }
  }
}}%%
xychart-beta
    title "AI-Hub 71421 Validation 눈 뜬 정도(EAR) 분포"
    x-axis ["0.0", "0.05", "0.1", "0.15", "0.2", "0.23", "0.25", "0.3", "0.35", "0.4", "0.45", "0.5"]
    y-axis "빈도" 0 --> 100
    line [0, 0, 1, 5, 20, 50, 48, 28, 15, 5, 1, 0]
    line [5, 42, 60, 25, 12, 8, 4, 1, 0, 0, 0, 0]
```

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7, #495057',
      'width': 600,
      'height': 300
    }
  }
}}%%
xychart-beta
    title "CEW 눈 뜬 정도(EAR) 분포"
    x-axis ["0.0", "0.05", "0.1", "0.15", "0.2", "0.23", "0.25", "0.3", "0.35", "0.4", "0.45", "0.5"]
    y-axis "빈도" 0 --> 100
    line [0, 0, 1, 4, 10, 18, 30, 45, 38, 18, 3, 0]
    line [4, 38, 52, 40, 25, 18, 12, 6, 2, 0, 0, 0]
```

| **항목** | **내용** |
| --- | --- |
| **촬영 기기 및 해상도** | 노트북 · 모니터 · 차량 LCD · 태블릿 · 1920×1080 |
| **규모 및 수집 방식** | 전체 485GB 중 분할 압축 앞부분만 스트리밍하며 필요한 데이터만 선별 저장 |
| **데이터 분할** | Validation 6명(`감음` 261 · `뜸` 795장) = 마지막 시험 1회 / Training 47명 = 최종 시험 (라벨은 `뜸`만 존재) |

⇒ 뜬 눈 오경보(41.9%)의 원인은 CNN이 아닌 내려다보는 시선으로 인한 EAR 값 하락으로 규명

---

### 💠 **[CEW (Closed Eyes in the Wild)](https://parnec.nuaa.edu.cn/_upload/tpl/02/db/731/template731/pages/xtan/ClosedEyeDatabases.html)**

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_5097695b73ab.png"></figure>
<figcaption class="n-cap">image.png</figcaption>

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_ce5b85eb95d5.png"></figure>
<figcaption class="n-cap">image.png</figcaption>
</div></div>

| **항목** | **내용** |
| --- | --- |
| **규모 및 특징** | 100×100 얼굴 이미지 · 눈 폭 약 16px · `감음` 비율 49.2% |
| **역할** | 모델 학습 미사용 · 오경보 원인(눈 크기 및 사진 성격) 분석 전용 |

⇒ AI-Hub 548 동일 크기로 축소 시 오경보 7배 증가 (해상도 영향)

단, CEW는 그보다 10배 높아 사진 성격 차이도 주요 원인으로 확인

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#adb5bd, #4dabf7',
      'width': 650,
      'height': 340
    }
  }
}}%%
xychart-beta horizontal
    title "데이터셋별 눈 크기 가운데값 비교 (눈꼬리 사이 폭, px)"
    x-axis ["팀 사진 원본 (2208×2944)", "AI-Hub 71421 (6명)", "AI-Hub 548 (151명)", "팀 영상 프레임 (앱 360×640)", "CEW (2,403장)", "548 0.33배 축소 (실험)"]
    y-axis "눈 폭 가운데값 (px)" 0 --> 100
    bar [93, 51, 46, 0, 0, 0]
    bar [0, 0, 0, 19, 16, 15]
```

---

### 💠 **팀 사진**

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_7b7a0f6d6119.png"></figure>
<figcaption class="n-cap">image.png</figcaption>

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_d1921df2b9c3.png"></figure>
<figcaption class="n-cap">image.png</figcaption>

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_46e21c90b985.png"></figure>
<figcaption class="n-cap">image.png</figcaption>
</div></div>

| **항목** | **내용** |
| --- | --- |
| **규모 및 구성** | 기본 458장 + 조건별 사진(마스크 · 선글라스 · 고개 숙임 · 고개 돌림) · 영상 프레임 |
| **라벨 구성** | `뜸`, `반쯤 감음`, `감음` 3종 (`감음` 37.1% · `반쯤 감음` 25.5%) |
| **역할** | 모델 학습 미사용 · 시연 조건 최종 확인 · 노트북 계산 결과와 서버 간 458/458 일치 검증 |
| **개인정보 보호** | 얼굴 원본 비공개 · 서버와 동일한 방식의 눈 영역 크롭 이미지만 사용 |

## 3️⃣ 라벨 구성

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': {
      'backgroundColor': 'transparent',
      'plotColorPalette': '#4dabf7',
      'width': 650,
      'height': 340
    }
  }
}}%%
xychart-beta horizontal
    title "데이터셋별 감은 눈 비율 비교 (%)"
    x-axis ["MRL Eye Dataset", "AI-Hub 173", "AI-Hub 548 Val G1", "AI-Hub 548 TS_G1_2", "CEW", "팀 사진 (기본)"]
    y-axis "감은 눈 비율 (%)" 0 --> 55
    bar [49.4, 17.3, 1.8, 1.5, 49.2, 37.1]
```

| **데이터** | **구성 및 규모** | **뜸** | **반쯤 감음** | **감음** |
| --- | --- | --- | --- | --- |
| [**MRL Eye Dataset**](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset) | 외국인 37명 · 적외선 · 눈 사진 · 84,898장 | 50.6% | — | 49.4% |
| [**AI-Hub 173 (졸음운전 예방을 위한 운전자 상태 정보 영상)**](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&searchKeyword=%EC%A1%B8%EC%9D%8C%EC%9A%B4%EC%A0%84%20%EC%98%88%EB%B0%A9%EC%9D%84%20%EC%9C%84%ED%95%9C%20%EC%9A%B4%EC%A0%84%EC%9E%90%20%EC%83%81%ED%83%9C%20%EC%A0%95%EB%B3%B4%20%EC%98%81%EC%83%81&aihubDataSe=data&dataSetSn=173) | 한국인 운전자 · 적외선 · Training 자른 눈 단위 · 223,872개 | 82.7% | — | 17.3% |
| [**AI-Hub 548 (안구 움직임 영상 데이터) Validation**](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548) | 한국인 65명 · 웹캠 컬러 · 원본 라벨 · 28,080장 | 96.5% | 1.7% | 1.8% |
| [**AI-Hub 548 (안구 움직임 영상 데이터) TS_G1_2**](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548) | 한국인 255명 · 웹캠 컬러 · 원본 라벨 · 110,159장 | 96.7% | 1.8% | 1.5% |
| [**CEW (Closed Eyes in the Wild)**](https://parnec.nuaa.edu.cn/_upload/tpl/02/db/731/template731/pages/xtan/ClosedEyeDatabases.html) | 인터넷 얼굴 사진 · 외국인 · 2,423장 | 50.8% | — | 49.2% |
| **팀 사진 (기본)** | 팀원 5명 · 시연 폰 · 일부러 연기 · 428장 | 37.4% | 25.5% | 37.1% |

⇒ MRL과 CEW = 절반이 감은 눈, 반면 AI-Hub 548 = 2% 이하로 극단적 불균형 존재

⇒ 학습 `감음`, `뜸` 1:1 샘플링, 평가 균형 정확도 적용

## 4️⃣ 분할 비율 및 역할 정리

- 공개 분할은 동일 인물 섞여 있음 ⇒ 사람 단위로 재분할

| **데이터셋** | **사용 인원** | **학습 (`train`)** | **고르기 (`val`)** | **측정** | **최종 시험 (`test`)** |
| --- | --- | --- | --- | --- | --- |
| [**AI-Hub 548 (안구 움직임 영상 데이터)**](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548) | 845명 (전체 1,510명)    | 324명 (38.3%)    | 115명 (13.6%)    | 151명 (17.9%)    | 255명 (30.2%)    |
| [**MRL Eye Dataset**](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset) | 37명    | 16명 (43.2%)    | 10명 (27.0%)    | - | 11명 (29.7%) |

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

| **데이터** | **분할** | **학습과 겹침** |
| --- | --- | --- |
| [**MRL Eye Dataset**](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset) | 사람 단위 `train` 16 / `val` 10 / `test` 11명 (약 43 : 27 : 30) | 0명 |
| [**AI-Hub 173 (졸음운전 예방을 위한 운전자 상태 정보 영상)**](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&searchKeyword=%EC%A1%B8%EC%9D%8C%EC%9A%B4%EC%A0%84%20%EC%98%88%EB%B0%A9%EC%9D%84%20%EC%9C%84%ED%95%9C%20%EC%9A%B4%EC%A0%84%EC%9E%90%20%EC%83%81%ED%83%9C%20%EC%A0%95%EB%B3%B4%20%EC%98%81%EC%83%81&aihubDataSe=data&dataSetSn=173) | 운전자 단위 · test = 실제도로 운전자만 (눈 33,190개) | 0명 |
| [**AI-Hub 548 (안구 움직임 영상 데이터)**](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548) | 학습 324 / 고르기 115 / 측정 151 / 최종 시험 255명 | 0명 (자동 제외) |
| [**AI-Hub 71421 (디스플레이 중심 안구 움직임)**](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71421) | 시험만 (6명 · 47명) | 0명 |
| [**CEW (Closed Eyes in the Wild)**](https://parnec.nuaa.edu.cn/_upload/tpl/02/db/731/template731/pages/xtan/ClosedEyeDatabases.html) | 시험만 | 학습 X |
| **팀 사진** | 시험만 | 학습 X |

- 선별 · 측정 · 최종 시험 데이터 완전히 분리 ⇒ 선별에 사용한 데이터로 최종 성능 측정 X
- 시험 전 `notebooks/new_test_rules.md` 선행 커밋 ⇒ 최종 시험 규칙 및 인물 미중복 수치 사전 확정
- 동일 인물 및 동일 사진 중복 0건 확인 및 라벨 셔플링 학습 정확도 49.2%(무작위 수준) 검증 ⇒ 데이터 누수 없음

## 5️⃣ RAG 문서 데이터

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

| **종류** | **출처** | **이용 조건** |
| --- | --- | --- |
| 법령 8조 (도로교통법 · 시행령 · 화물 · 여객 시행규칙 · 교통사고처리 특례법) | [국가법령정보센터](https://law.go.kr/main.html) 현행 원문 | 저작권 보호 대상 아님 (저작권법 제7조) → 원문 그대로 |
| 정책브리핑 2건 (소방청 · 국토교통부) | [대한민국 정책브리핑](http://korea.kr/) | 공공누리 제4유형 (출처표시 · 상업적 이용금지 · 변경금지) → 원문 그대로 · 출처 표기 |
| 도로교통공단 보도자료 | 공단 배포 `.hwp` 원문 | ⓒ KOROAD 표기 → 공개 배포 전 이용 조건 확인 필요 |

⇒ 법령 `.hwp` 와 130문단 대조 ⇒ 전부 일치
