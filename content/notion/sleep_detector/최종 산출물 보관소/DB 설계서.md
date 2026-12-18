---
id: 7fc8f1a411a48360808d815a8c422ba5
제목: DB 설계서
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1334
---

졸음 가드 서버(sleep\_detector\_api)의 `models/models.py` 기준이다. DB는 MySQL(`sleep_detector`, utf8mb4)이고, 표는 서버가 시작할 때 SQLAlchemy `create_all()` 로 자동으로 만든다. (main 브랜치 79f78d4 기준, 2026-11-24 확인)

## 한눈에 보기

| 표 | 역할 | 한 줄 단위 |
| --- | --- | --- |
| users | 기사 · 관리자 계정 | 사람 1명 |
| sleep\_events | 졸음 · 휴식 · 퀴즈 경고 기록 | 경고 1건 |
| employees | 회사 사번 명단 (앱 회원가입 때 확인) | 사번 1개 |

## ERD

```mermaid
erDiagram
    users |o--o{ sleep_events : "1 : N (user_id)"
    employees |o..o| users : "사번 일치 (논리 연결, FK 없음)"

    users {
        int id PK
        varchar(255) email UK "로그인 이메일"
        varchar(255) hashed_password "argon2 해시, 구글 계정은 NULL"
        varchar(50) name "이름"
        varchar(10) role "user / admin"
        varchar(20) provider "email / google"
        varchar(128) firebase_uid UK "구글 로그인 식별자, NULL 허용"
        varchar(255) photo_url "프로필 사진 파일명"
        varchar(20) phone "기사 연락처, 선택"
        varchar(20) vehicle_no "차량번호, 선택"
        varchar(20) emp_no UK "사번, NULL 허용"
        datetime created_at "기본값 now()"
    }

    sleep_events {
        int id PK
        int user_id FK "NULL 허용, 인덱스"
        int stage "1~3, 인덱스"
        float ear "서버가 계산한 EAR"
        float eye_closed_prob "CNN 감김 확률"
        varchar(10) method "ear / cnn / mlkit"
        varchar(20) reason "microsleep / perclos / rest_overdue / no_response"
        float perclos "앱이 계산한 PERCLOS, 0~1"
        varchar(255) summary "상황 요약"
        varchar(255) guidance "기사에게 전달한 안내"
        text report "관리자 보고서 JSON 문자열"
        varchar(255) photo_path "uploads/events/파일명"
        numeric latitude "NUMERIC(10,7)"
        numeric longitude "NUMERIC(10,7)"
        varchar(20) status "미확인 / 확인 / 조치완료 / 휴식완료"
        datetime created_at "인덱스, 기본값 now()"
    }

    employees {
        varchar(20) emp_no PK "사번"
        varchar(50) name "이름, NULL 허용"
        datetime created_at "기본값 now()"
    }
```

기사(users) 1명이 졸음 경고(sleep\_events) 여러 건을 가진다 (1 : N). `sleep_events.user_id` 는 DB 상 NULL 을 허용하지만 코드는 항상 기사 번호를 넣는다. `employees` 의 사번과 `users.emp_no` 는 같은 값으로 이어지는 논리 연결이고 외래키는 없다. 관리자 계정의 사번은 이 명단이 아니라 서버 설정(ADMIN\_EMPLOYEE\_NOS)으로 확인한다.

## 테이블 정의: users (기사 · 관리자 계정)

| 컬럼 | 타입 | NULL | 제약 | 설명 |
| --- | --- | --- | --- | --- |
| id | INT | N | PK, AUTO\_INCREMENT | 회원 번호 |
| email | VARCHAR(255) | N | UNIQUE (ix\_users\_email) | 로그인 이메일 |
| hashed\_password | VARCHAR(255) | Y |  | argon2 해시. 구글 계정은 NULL |
| name | VARCHAR(50) | N |  | 이름 |
| role | VARCHAR(10) | N | 기본값 user (코드에서 지정) | user / admin |
| provider | VARCHAR(20) | N | 기본값 email (코드에서 지정) | email / google |
| firebase\_uid | VARCHAR(128) | Y | UNIQUE | 구글(Firebase) 로그인 식별자 |
| photo\_url | VARCHAR(255) | Y |  | 프로필 사진 파일명 (uploads/profiles/) |
| phone | VARCHAR(20) | Y |  | 기사 연락처. 010-1234-5678 형식으로 저장 |
| vehicle\_no | VARCHAR(20) | Y |  | 차량번호. 12가 3456 · 서울 12가 3456 형식으로 저장 |
| emp\_no | VARCHAR(20) | Y | UNIQUE | 사번. 기사 앱 가입과 관리자 웹 가입에 쓴 사번 |
| created\_at | DATETIME | N | DEFAULT now() | 가입 시각 |

## 테이블 정의: sleep\_events (졸음 경고 1건)

| 컬럼 | 타입 | NULL | 제약 | 설명 |
| --- | --- | --- | --- | --- |
| id | INT | N | PK, AUTO\_INCREMENT | 경고 번호 |
| user\_id | INT | Y | FK → [users.id](http://users.id/), 인덱스 | 경고가 난 기사. 코드는 항상 기사 번호를 넣는다 |
| stage | INT | N | 인덱스 | 경고 단계 1~3 (0 정상은 기록하지 않는다) |
| ear | FLOAT | Y |  | 서버가 계산한 눈 비율 EAR. 얼굴이 없으면 NULL |
| eye\_closed\_prob | FLOAT | Y |  | CNN이 계산한 눈 감김 확률. CNN을 쓰지 않으면 NULL |
| method | VARCHAR(10) | Y |  | 판정 방식: ear / cnn / mlkit |
| reason | VARCHAR(20) | N | 인덱스 | 경고 이유: microsleep / perclos / rest\_overdue / no\_response |
| perclos | FLOAT | Y |  | 앱이 계산한 PERCLOS (눈 감김 비율, 0~1). 기록용 |
| summary | VARCHAR(255) | Y |  | 상황 요약. 처음에는 규칙 문장, 2단계 이상은 AI 요약으로 바뀔 수 있다 |
| guidance | VARCHAR(255) | Y |  | 기사에게 전달한 안내 (기사가 실제로 들은 문장) |
| report | TEXT | Y |  | 관리자 보고서 JSON 문자열 (아래 구조 참고) |
| photo\_path | VARCHAR(255) | Y |  | 졸음 확정 사진 경로 (uploads/events/…). 30일 뒤 NULL |
| latitude | NUMERIC(10,7) | Y |  | 위도 |
| longitude | NUMERIC(10,7) | Y |  | 경도 |
| status | VARCHAR(20) | N | 인덱스, 기본값 미확인 (코드에서 지정) | 처리 상태: 미확인 / 확인 / 조치완료 / 휴식완료 |
| created\_at | DATETIME | N | 인덱스, DEFAULT now() | 경고 시각 |

## 테이블 정의: employees (회사 사번 명단)

| 컬럼 | 타입 | NULL | 제약 | 설명 |
| --- | --- | --- | --- | --- |
| emp\_no | VARCHAR(20) | N | PK | 사번. 공백을 없애고 대문자로 맞춰 비교한다 |
| name | VARCHAR(50) | Y |  | 이름. 비어 있으면 이름은 확인하지 않는다 |
| created\_at | DATETIME | N | DEFAULT now() | 등록 시각 |

기사 앱 회원가입은 이 표에 있는 사번만 할 수 있고, 한 사번으로는 계정 1개만 만든다. 표가 비어 있을 때만 서버가 시작하면서 시연용 사번 20개(20260001 ~ 20260020)를 자동으로 넣는다.

## 코드값 정의

| 컬럼 | 값 | 뜻 |
| --- | --- | --- |
| stage | 1 | 주의: 10분 안 첫 번째 졸음. 10분 동안 졸음이 없으면 0단계로 자동 해제 |
| stage | 2 | 휴식 권고: 10분 안 두 번째 졸음. 음성 퀴즈를 낸다 |
| stage | 3 | 긴급: 10분 안 세 번째 졸음, 또는 음성 퀴즈 2번 실패. 관리자가 조치완료를 누를 때까지 풀리지 않는다 |
| status | 미확인 | 새로 생긴 경고 |
| status | 확인 | 관리자 웹이 경고 상세를 열면 자동으로 표시 |
| status | 조치완료 | 관리자가 처리해 단계를 푼 경고 (그 기사의 미처리 경고도 함께 바뀐다) |
| status | 휴식완료 | 2단계 경고에서 기사가 쉰 뒤 \[운행 재개\]를 누르면 자동으로 표시 |
| reason | microsleep | 순간 졸음: 눈을 연속으로 감음 |
| reason | perclos | 졸음 잦음: 최근 30초 동안 눈 감김 비율이 높음 (반쯤 감은 눈 확정 포함) |
| reason | rest\_overdue | 휴식 안 함: 연속 운전 휴게 알림 뒤 정해진 시간 안에 쉬지 않음 |
| reason | no\_response | 퀴즈 응답 없음: 음성 퀴즈에 2번 답하지 못함 |
| method | ear | 서버가 눈 비율(EAR)로 확인 |
| method | cnn | 서버가 CNN과 EAR로 확인 |
| method | mlkit | 서버가 확인하지 못해 폰의 판단대로 확정하거나, 규칙으로 만든 경고 (휴식 안 함 · 퀴즈 응답 없음) |

## report JSON 구조

report 칸에는 경고 1건의 상세를 JSON 문자열로 넣는다. 칸을 새로 만들지 않고 새 정보는 이 안에 넣는 것이 설계 원칙이다.

| 키 | 내용 | 들어 있는 경고 |
| --- | --- | --- |
| situation · stage\_reason · regulation · recommended\_action · location | 관리자 상세 화면의 'AI 분석 결과' 칸 (상황 · 단계 이유 · 규정 근거 · 권장 조치 · 위치) | 모든 경고 |
| eye | 눈 판정 숫자 (closed\_sec · perclos · eye\_open\_prob · ear · photo). 반쯤 감은 눈으로 확정되면 trigger · half\_ear · half\_baseline 이 붙는다 | 졸음 감지 경고 |
| facts | 판정 근거 (10분 졸음 횟수 · 마지막 감은 시간 · 연속 운전 분) | 졸음 감지 경고 |
| driving\_quiz | 음성 퀴즈 기록 (type · asked · heard · passed · answer\_sec · attempt) | 퀴즈를 낸 경고 |
| is\_real | 문장을 AI가 만들었으면 true, 규칙 문장이면 false (llm · rag · agent · driver\_voice) | 졸음 감지 · 휴식 안 함 경고 |
| regulations | 규정 근거 목록 (title · source) | 2단계 이상, AI 보고서가 채워진 뒤 |
| wake | 3단계 \[깨어 있어요\] 응답 (pressed · sec · at) | 3단계 경고 |
| rest | 휴식 기록 (started · resumed · minutes) | 휴식완료가 된 2단계 경고 |
| drive\_min | 연속 운전 분 | 휴식 안 함 경고 |
| from\_event\_id | 퀴즈를 내게 만든 원래 경고 번호 | 퀴즈 응답 없음 경고 |

아래는 시험 환경에서 받은 실제 응답의 report 이다 (AI 호출을 꺼 둔 환경이라 is\_real 이 모두 false 이고, driving\_quiz · regulations 는 1건만 남겼다).

```json
{
  "situation": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
  "stage_reason": "10분 안 졸음 횟수 기준 2단계",
  "regulation": "도로교통법 제45조(과로한 때 등의 운전 금지) 제1항",
  "recommended_action": "기사에게 연락해 휴식 여부 확인",
  "location": "37.50123, 127.03987",
  "eye": { "closed_sec": 2.0, "perclos": 0.2, "eye_open_prob": 0.05, "ear": 0.17, "photo": true },
  "driving_quiz": [
    { "type": "repeat", "asked": "안전 운전을 최우선으로 하겠습니다", "heard": "전혀 다른 말", "passed": false, "answer_sec": 2.5, "attempt": 1 }
  ],
  "facts": { "sleep_count_10min": 2, "last_closed_sec": 2.0, "drive_min": 0 },
  "is_real": { "llm": false, "rag": false, "agent": false, "driver_voice": false },
  "regulations": [
    { "title": "도로교통법 제45조(과로한 때 등의 운전 금지) 제1항", "source": "국가법령정보센터, 시행 2026. 10. 13." }
  ]
}
```

## 설계 메모

- 칸을 새로 만들지 않고 새 정보는 sleep\_events.report JSON 안에 넣는 것이 원칙이다. 예외는 users.phone · vehicle\_no (관리자가 경고를 보고 바로 전화하려고, 2026-10-29)와 users.emp\_no (사번 가입, 2026-11-17)이다.
- 표 이름과 칸 이름은 응답 모양(schema/response.py의 SleepEventResponse)과 같다. 바꾸면 앱과 관리자 웹까지 함께 바뀐다.
- create\_all()은 없는 표만 만들고, 이미 있는 표에 칸을 더해 주지 않는다. 그래서 users.emp\_no 는 서버가 시작할 때 employee\_service.ensure\_schema()가 없으면 ALTER TABLE로 붙인다. 이렇게 붙은 칸에는 UNIQUE 제약이 없을 수 있어서, 사번 중복은 서버 코드가 직접 확인한다.
- 경고 사진은 DB가 아니라 uploads/events/ 폴더에 저장하고 DB에는 경로(photo\_path)만 둔다. 30일이 지나면 photo\_cleanup.py가 파일을 지우고 photo\_path를 NULL로 비운다. 경고 기록은 지우지 않는다.
- 경고 단계(sleep\_state)와 연속 운전 시간(drive\_timer)은 서버 메모리에 있다. 서버를 다시 켜면 main.py가 DB의 경고 기록으로 단계와 10분 졸음 기록을 되살리고, 인증번호와 연속 운전 시간은 다시 시작한다.
- created\_at은 DB 서버의 시각(now())이다. 시간대는 DB 설정을 따르므로, 운행 종료 리포트는 시각 대신 운행을 시작할 때의 마지막 경고 번호로 이번 운행의 경고를 센다.
- sleep\_events.user\_id 외래키에는 ON DELETE 규칙이 없어 DB 기본 동작(삭제 거부)을 따른다. 경고가 있는 기사 행은 경고를 먼저 지워야 삭제할 수 있고, 현재 서비스에는 회원 탈퇴 기능이 없다.
- 인덱스: users.email(UNIQUE) · sleep\_events의 user\_id · stage · reason · status · created\_at. 관리자 웹이 단계와 처리 상태로 경고를 거르고 최신순으로 보여 주는 데 쓴다.
