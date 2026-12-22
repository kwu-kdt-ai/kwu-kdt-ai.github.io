---
id: 7fc8f1a411a48360808d815a8c422ba5
제목: DB 설계서
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 90
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p><strong>표 3개</strong>(users · sleep_events · employees) / <strong>ERD</strong> / <strong>테이블 정의</strong> / <strong>코드값</strong> / <strong>report JSON</strong> / <strong>설계 원칙</strong></p>
</div></div>

## 1️⃣ 한눈에 보기

DB는 MySQL(`sleep_detector`, utf8mb4)이고, 서버(`models/models.py`)가 시작할 때 표를 자동으로 만든다.

| **표** | **역할** | **한 줄 단위** |
| --- | --- | --- |
| **users** | 기사 · 관리자 계정 | 사람 1명 |
| **sleep_events** | 졸음 · 휴식 · 퀴즈 경고 기록 | 경고 1건 |
| **employees** | 회사 사번 명단 (앱 회원가입 때 확인) | 사번 1개 |

---

## 2️⃣ ERD

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/v11/v11_5b52fc7f31a5.png"></figure>
<figcaption class="n-cap">그림 2-1. ERD</figcaption>

<p>그림 2-1. ERD</p>
</div></div>

- 기사(users) 1명이 졸음 경고(sleep_events) 여러 건을 가진다 (1 : N).
- employees의 사번과 users.emp_no는 같은 값으로 이어질 뿐 외래키는 없다. 관리자 사번은 이 명단이 아니라 서버 설정으로 확인한다.

---

## 3️⃣ 테이블 정의

### 💠 3-1. `users`(기사 · 관리자 계정)

| **컬럼** | **타입** | **NULL** | **제약** | **설명** |
| --- | --- | --- | --- | --- |
| **id** | INT | N | PK, AUTO_INCREMENT | 회원 번호 |
| **email** | VARCHAR(255) | N | UNIQUE | 로그인 이메일 |
| **hashed_password** | VARCHAR(255) | Y |  | argon2 해시. 구글 계정은 NULL |
| **name** | VARCHAR(50) | N |  | 이름 |
| **role** | VARCHAR(10) | N | 기본값 user | user / admin |
| **provider** | VARCHAR(20) | N | 기본값 email | email / google |
| **firebase_uid** | VARCHAR(128) | Y | UNIQUE | 구글(Firebase) 로그인 식별자 |
| **photo_url** | VARCHAR(255) | Y |  | 프로필 사진 파일명 (uploads/profiles/) |
| **phone** | VARCHAR(20) | Y |  | 기사 연락처 (010-1234-5678 형식) |
| **vehicle_no** | VARCHAR(20) | Y |  | 차량번호 (12가 3456 · 서울 12가 3456 형식) |
| **emp_no** | VARCHAR(20) | Y | UNIQUE | 사번. 기사 앱 · 관리자 웹 가입에 쓴 사번 |
| **created_at** | DATETIME | N | DEFAULT now() | 가입 시각 |

### 💠 3-2. `sleep_events` (졸음 경고 1건)

| **컬럼** | **타입** | **NULL** | **제약** | **설명** |
| --- | --- | --- | --- | --- |
| **id** | INT | N | PK, AUTO_INCREMENT | 경고 번호 |
| **user_id** | INT | Y | FK → `users.id`, 인덱스 | 경고가 난 기사 (코드는 항상 값을 넣는다) |
| **stage** | INT | N | 인덱스 | 경고 단계 1 ~ 3 (0 정상은 기록하지 않음) |
| **ear** | FLOAT | Y |  | 서버가 계산한 눈 비율 EAR. 얼굴이 없으면 NULL |
| **eye_closed_prob** | FLOAT | Y |  | CNN이 계산한 눈 감김 확률. CNN을 안 쓰면 NULL |
| **method** | VARCHAR(10) | Y |  | 판정 방식 (4-4 참고) |
| **reason** | VARCHAR(20) | N | 인덱스 | 경고 이유 (4-3 참고) |
| **perclos** | FLOAT | Y |  | 앱이 계산한 눈 감김 비율 PERCLOS (0 ~ 1) |
| **summary** | VARCHAR(255) | Y |  | 상황 요약. 처음엔 규칙 문장, 2단계부터 AI 요약으로 바뀔 수 있음 |
| **guidance** | VARCHAR(255) | Y |  | 기사가 실제로 들은 안내 문장 |
| **report** | TEXT | Y |  | 관리자 보고서 JSON 문자열 (5장 참고) |
| **photo_path** | VARCHAR(255) | Y |  | 졸음 확정 사진 경로 (uploads/events/…). 30일 뒤 NULL |
| **latitude** | NUMERIC(10,7) | Y |  | 위도 |
| **longitude** | NUMERIC(10,7) | Y |  | 경도 |
| **status** | VARCHAR(20) | N | 인덱스, 기본값 미확인 | 처리 상태 (4-2 참고) |
| **created_at** | DATETIME | N | 인덱스, DEFAULT now() | 경고 시각 |

### 💠 3-3. `employees`(회사 사번 명단)

| **컬럼** | **타입** | **NULL** | **제약** | **설명** |
| --- | --- | --- | --- | --- |
| **emp_no** | VARCHAR(20) | N | PK | 사번 (공백을 없애고 대문자로 맞춰 비교) |
| **name** | VARCHAR(50) | Y |  | 이름. 비어 있으면 이름은 확인하지 않음 |
| **created_at** | DATETIME | N | DEFAULT now() | 등록 시각 |

- 기사 앱 회원가입은 이 표에 있는 사번만 할 수 있고, 사번 1개로 계정 1개만 만든다.
- 표가 비어 있으면 서버가 시작할 때 시연용 사번 20개(20260001 ~ 20260020)를 넣는다.

---

## 4️⃣ `sleep_events` 테이블의  코드값 정의

### 💠 4-1. stage (경고 단계)

| **값** | **뜻** |
| --- | --- |
| **1 주의** | 10분 안 첫 번째 졸음. 10분 동안 졸음이 없으면 0단계로 자동 해제 |
| **2 휴식 권고** | 10분 안 두 번째 졸음. 음성 퀴즈를 낸다 |
| **3 긴급** | 10분 안 세 번째 졸음, 또는 음성 퀴즈 2번 실패. 관리자가 조치완료를 누를 때까지 유지 |

### 💠 4-2. status (처리 상태)

| **값** | **뜻** |
| --- | --- |
| **미확인** | 새로 생긴 경고 |
| **확인** | 관리자 웹에서 경고 상세를 열면 자동으로 바뀜 |
| **조치완료** | 관리자가 처리해 단계를 푼 경고 (그 기사의 미처리 경고도 함께 바뀜) |
| **휴식완료** | 2단계 경고에서 기사가 쉰 뒤 [운행 재개]를 누르면 자동으로 바뀜 |

### 💠 4-3. reason (경고 이유)

| **값** | **뜻** |
| --- | --- |
| **microsleep** | 순간 졸음: 눈을 연속으로 감음 |
| **perclos** | 졸음 잦음: 최근 30초 동안 눈 감김 비율이 높음 (반쯤 감은 눈 확정 포함) |
| **rest_overdue** | 휴식 안 함: 연속 운전 휴게 알림 뒤 정해진 시간 안에 쉬지 않음 |
| **no_response** | 퀴즈 응답 없음: 음성 퀴즈에 2번 답하지 못함 |

### 💠 4-4. method (판정 방식)

| **값** | **뜻** |
| --- | --- |
| **ear** | 서버가 눈 비율(EAR)로 확인 |
| **cnn** | 서버가 CNN과 EAR로 확인 |
| **mlkit** | 서버가 확인하지 못해 폰 판단대로 확정했거나, 규칙으로 만든 경고 (휴식 안 함 · 퀴즈 응답 없음) |

---

## 5️⃣ report JSON 구조

report 칸에는 경고 1건의 상세를 JSON 문자열로 넣는다.

| **키** | **내용** | **들어 있는 경고** |
| --- | --- | --- |
| **situation · stage_reason · regulation · recommended_action · location** | 관리자 상세 화면의 'AI 분석 결과' (상황 · 단계 이유 · 규정 근거 · 권장 조치 · 위치) | 모든 경고 (퀴즈 응답 없음은 regulation · location 없음, 휴식 안 함은 location 없음) |
| **eye** | 눈 판정 숫자 (closed_sec · perclos · eye_open_prob · ear · photo). 반쯤 감은 눈 확정이면 trigger · half_ear · half_baseline, 고개 숙임 때 사진을 붙였으면 photo_note 추가 | 졸음 감지 |
| **facts** | 판정 근거 (10분 졸음 횟수 · 마지막 감은 시간 · 연속 운전 분) | 졸음 감지 |
| **driving_quiz** | 음성 퀴즈 기록 (type · asked · heard · passed · answer_sec · attempt) | 퀴즈를 낸 경고 |
| **is_real** | 문장을 AI가 만들었으면 true, 규칙 문장이면 false (llm · rag · agent · driver_voice) | 졸음 감지 · 휴식 안 함 |
| **regulations** | 규정 근거 목록 (title · source) | 2단계 이상, AI 보고서가 채워진 뒤 |
| **wake** | 3단계 [깨어 있어요] 응답 (pressed · sec · at) | 3단계 |
| **stopped** | 기사가 [정차했어요]를 누른 시각 (at). 관리자 AI 보고서의 '기사님이 한 일' | 정차할 때 열려 있던 2 · 3단계 |
| **rest** | 휴식 기록 (started · resumed · minutes) | 휴식완료가 된 2단계 · 정차한 3단계 |
| **drive_min** | 연속 운전 분 | 휴식 안 함 |
| **from_event_id** | 퀴즈를 내게 만든 원래 경고 번호 | 퀴즈 응답 없음 |
| **photo_at** | 퀴즈가 끝난 순간 사진으로 바뀌었으면 after_quiz | 퀴즈 응답 없음 |

예시 (시험 환경, AI 호출을 끈 상태라 is_real이 모두 false):

```json
{
  "situation": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
  "stage_reason": "10분 안 졸음 횟수 기준 2단계",
  "regulation": "도로교통법 제45조(과로한 때 등의 운전 금지) 제1항",
  "recommended_action": "기사에게 연락해 휴식 여부 확인",
  "location": "37.50123, 127.03987",
  "eye": { "closed_sec": 2.0, "perclos": 0.2, "eye_open_prob": 0.05, "ear": 0.17, "photo": true },
  "facts": { "sleep_count_10min": 2, "last_closed_sec": 2.0, "drive_min": 0 },
  "is_real": { "llm": false, "rag": false, "agent": false, "driver_voice": false }
}
```

---

## 6️⃣ 설계 원칙

- **칸은 늘리지 않는다.** 새 정보는 `sleep_events.report` JSON 안에 넣는다. 예외는 `users.phone` · `vehicle_no`(관리자가 바로 전화하려고, 10/29)와 users.emp_no(사번 가입, 11/17) 3개뿐이다.
- **사진은 DB에 넣지 않는다.** 파일은 uploads/events/ 폴더에, DB에는 경로만 둔다. 30일이 지나면 파일을 지우고 경로를 비우며, 경고 기록은 남긴다.
- **경고 단계는 서버 메모리에 있다.** 서버를 다시 켜면 DB의 경고 기록으로 단계와 10분 졸음 기록을 되살린다.
- **사번 중복은 서버 코드가 직접 막는다.** 이미 있던 DB에 emp_no 칸을 나중에 붙이면 UNIQUE가 빠질 수 있어서다.
- **인덱스는 관리자 웹 조회용이다.** sleep_events의 stage · status · reason · created_at으로 경고를 거르고 최신순으로 보여 준다.

⇒ 표는 3개로 단순하게 두고, 늘어나는 정보는 report JSON 하나에 모은다
