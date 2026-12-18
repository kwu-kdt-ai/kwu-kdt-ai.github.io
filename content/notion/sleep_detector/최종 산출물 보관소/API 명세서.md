---
id: f6b8f1a411a48207a2c0814719cc6989
제목: API 명세서
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1452
---

졸음 가드 서버(FastAPI)의 API 명세다. 전체 목록은 표로, 핵심 API는 요청 · 응답 예시까지 적었다. 예시 응답은 main 브랜치 79f78d4의 서버 코드를 임시 DB로 직접 실행해 받은 실제 응답이고, 이름 · 이메일 · 좌표는 시험용 값이다. 서버를 켜면 `/docs` (Swagger UI)에서 같은 API를 바로 호출해 볼 수 있다.

## 공통 규칙

<ul>
<li>Base URL: 로컬 <code><a href="http://127.0.0.1:8000">http://127.0.0.1:8000</a></code> · 안드로이드 에뮬레이터 <code><a href="http://10.0.2.2:8000">http://10.0.2.2:8000</a></code> · 시연 폰 <code>http://(PC 주소):8000</code> · 배포 <code><a href="https://sleepdetector-production.up.railway.app">https://sleepdetector-production.up.railway.app</a></code></li>
<li>자동 문서: <code>/docs</code> (Swagger UI), <code>/openapi.json</code></li>
<li>인증: <code>Authorization: Bearer {access_token}</code> (로그인 응답의 JWT). 유효 시간은 12시간이고, <code>/drive/ping</code> 을 부를 때 남은 시간이 6시간보다 적으면 응답에 새 <code>access_token</code> 이 함께 온다.</li>
<li>요청 형식: JSON. 사진을 올리는 <code>/detect</code> · <code>/drive/calibrate</code> · <code>/users/me/photo</code> 는 <code>multipart/form-data</code></li>
<li>시각: ISO 8601 문자열 (예: <code>2026-11-24T08:43:17</code>). DB 서버 시각 기준이고 시간대 표기는 없다.</li>
<li>오류 형식: <code>{"detail": "오류 문구"}</code>. 문구는 앱 화면에 그대로 보여 줘도 되게 한국어로 적었다. 입력 검사에 걸리면 422와 함께 detail 이 목록으로 온다 (아래 POST /users/signup 예시).</li>
</ul>

## 공통 오류 코드

| 코드 | 상황 |
| --- | --- |
| 401 | 토큰이 없음 (로그인이 필요합니다) · 토큰이 잘못됨 (Invalid token) · 토큰이 만료됨 (Token expired) |
| 403 | 관리자 전용 API를 관리자가 아닌 사용자가 호출 (관리자만 사용할 수 있습니다) |
| 404 | 토큰의 사용자가 DB에 없음 (사용자를 찾을 수 없습니다. 다시 로그인해주세요) |
| 422 | 요청 JSON의 칸이 빠졌거나 형식이 틀림 |

## 전체 목록 (45개)

### 기본

| 메서드 | 경로 | 설명 | 인증 |
| --- | --- | --- | --- |
| GET | / | 서버 안내 (docs · admin 주소) | 없음 |
| GET | /health | 서버 상태와 눈 판정 모델 상태 | 없음 |
| GET | /admin | 관리자 웹 로그인 화면(/static/admin\_login.html)으로 이동 (307) | 없음 |

### 계정 · 로그인

| 메서드 | 경로 | 설명 | 인증 |
| --- | --- | --- | --- |
| POST | /users/signup | 회원가입 (기사 앱 · 스크립트) | 없음 |
| POST | /users/login | 이메일 로그인 → JWT | 없음 |
| POST | /users/google | 구글 로그인 → JWT (관리자 계정은 Firebase id\_token 검증 필수) | 없음 |
| GET | /users/google/config | 관리자 웹 구글 로그인용 Firebase 웹 설정 | 없음 |
| POST | /users/employee/check | 사번 확인 (앱 가입 1단계) | 없음 |
| POST | /users/phone/send | 전화번호 인증번호 받기 (시연용: 문자 대신 응답으로 번호를 준다) | 없음 |
| POST | /users/phone/verify | 전화번호 인증번호 확인 → phone\_token | 없음 |
| POST | /users/email/send | 이메일 인증번호 받기 (메일 설정이 켜진 서버는 진짜 메일, 아니면 응답으로 번호를 준다) | 없음 |
| POST | /users/email/verify | 이메일 인증번호 확인 → email\_token | 없음 |
| POST | /users/find-email | 이메일 찾기 (전화번호 인증 뒤, 가려서 알려 준다) | 없음 |
| POST | /users/password/reset | 비밀번호 찾기 (이메일 인증 뒤 새 비밀번호) | 없음 |
| GET | /users/me | 내 정보 | 필수 |
| PATCH | /users/me | 이름 · 전화번호 · 차량번호 수정 | 필수 |
| PUT | /users/me/password | 비밀번호 변경 | 필수 |
| POST | /users/me/email/request | 이메일 변경 인증번호 받기 | 필수 |
| POST | /users/me/email/confirm | 이메일 변경 확인 | 필수 |
| POST | /users/me/photo | 프로필 사진 올리기 | 필수 |
| GET | /users/me/photo | 프로필 사진 받기 | 필수 |
| DELETE | /users/me/photo | 프로필 사진 지우기 | 필수 |

### 운행 · 감지

| 메서드 | 경로 | 설명 | 인증 |
| --- | --- | --- | --- |
| POST | /drive/start | 운행 시작 | 필수 |
| POST | /drive/calibrate | 출발 전 눈 기준 측정 (사진 1장씩, 5장이 모이면 완성) | 필수 |
| POST | /detect | 졸음 의심 사진 확인 → 단계 · 안내 음성 · 경고 저장 | 필수 |
| POST | /drive/ping | 30초마다 호출 (단계 · 연속 운전 시간 · 휴게 알림) | 필수 |
| GET | /drive/state | 앱을 껐다 켰을 때 이어 갈 운행 상태 | 필수 |
| POST | /drive/rest | \[정차했어요\] 휴식 시작 | 필수 |
| POST | /drive/resume | \[운행 재개\] 휴식 시간을 확인한 뒤 단계 조정 | 필수 |
| POST | /drive/wake | 3단계 \[깨어 있어요\] 버튼 응답 기록 | 필수 |
| POST | /drive/end | \[운행 종료\] 운행 리포트 | 필수 |
| GET | /drive/report/{report\_id} | 운행 리포트의 AI 문장 (응답 뒤에 채워짐) | 필수 |
| POST | /quiz/answer | 운전 중 음성 퀴즈 채점 | 필수 |

### 경고

| 메서드 | 경로 | 설명 | 인증 |
| --- | --- | --- | --- |
| GET | /events/my | 내 경고 목록 (최신순) | 필수 |
| GET | /events/{event\_id}/photo | 졸음 확정 사진 (그 경고의 기사 본인 또는 관리자) | 필수 |
| PATCH | /events/{event\_id}/status | 경고 처리 상태 변경 | 관리자 |

### 관리자

| 메서드 | 경로 | 설명 | 인증 |
| --- | --- | --- | --- |
| GET | /admin/events | 경고 목록 (단계 · 상태로 거르기) + 기사 · 연락처 · 도로명 주소 | 관리자 |
| GET | /admin/users | 기사 목록 (연락처 · 경고 수 · 주행 중 여부) | 관리자 |
| GET | /admin/stats/stage | 단계별 경고 수 | 관리자 |
| GET | /admin/stats/hourly | 시간대별 경고 수 (0~23시) | 관리자 |
| POST | /admin/signup/check | 관리자 가입 1단계: 인증된 사번 확인 | 없음 |
| POST | /admin/signup | 관리자 가입 2단계: 관리자 계정 만들기 | 없음 |

### 규정 도우미 · 졸음쉼터

| 메서드 | 경로 | 설명 | 인증 |
| --- | --- | --- | --- |
| GET | /chat/hello | 규정 도우미 첫 인사말 | 없음 |
| POST | /chat | 규정 도우미 질문 → 규정 근거 안에서만 답변 | 필수 |
| POST | /rest-areas/road-distance | 졸음쉼터까지 실제 도로 거리 · 시간 | 필수 |

인증 열의 '없음'은 로그인 없이 부를 수 있다는 뜻이고, '필수'는 로그인한 사용자, '관리자'는 role 이 admin 인 사용자만 부를 수 있다는 뜻이다. 아래에는 앱과 관리자 웹이 가장 많이 쓰는 API의 요청 · 응답 예시를 적었다.

## POST /users/signup

기사 앱 회원가입이다. 앱은 사번 확인 → 전화번호 인증 → 이메일 인증을 마친 뒤 `emp_no` 와 두 인증 표(`phone_token` · `email_token`)를 함께 보낸다. 스크립트나 시험에서는 `emp_no` 없이도 가입할 수 있다. 전화번호와 차량번호는 정해진 형식으로 바꿔서 저장한다 (`01012345678` → `010-1234-5678`, `12가3456` → `12가 3456`). 비밀번호는 8자 이상이고 영문 대문자 · 소문자 · 숫자 · 특수문자를 각각 1개 이상 넣어야 한다.

요청

```json
{
  "email": "driver2@example.com",
  "password": "Driver2026!",
  "name": "홍길동",
  "phone": "01012345678",
  "vehicle_no": "12가3456",
  "privacy_agreed": true,
  "emp_no": "20260001",
  "phone_token": "Mw8SSp52LQLTysq0WsWuMg",
  "email_token": "yBh0_PiMK5lQ0KYGnSKi7g"
}
```

응답 201

```json
{
  "id": 2,
  "email": "driver2@example.com",
  "name": "홍길동",
  "role": "user",
  "phone": "010-1234-5678",
  "vehicle_no": "12가 3456",
  "emp_no": "20260001"
}
```

| 코드 | 상황 |
| --- | --- |
| 400 | 이메일 인증을 먼저 해 주세요 · 전화번호 인증을 먼저 해 주세요 (emp\_no 를 보냈는데 인증 표가 없거나 틀림) · 사번과 이름이 맞지 않아요 |
| 404 | 등록되지 않은 사번이에요 |
| 409 | 이미 가입된 이메일이에요 · 이미 가입된 사번이에요 |
| 422 | 비밀번호 규칙 · 전화번호 · 차량번호 형식이 틀림, 또는 privacy\_agreed 가 false |

422 응답 예 (privacy\_agreed 를 false 로 보냄)

```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "privacy_agreed"],
      "msg": "Value error, 개인정보 수집 · 이용에 동의해야 가입할 수 있어요.",
      "input": false,
      "ctx": { "error": {} }
    }
  ]
}
```

## POST /users/login

요청

```json
{
  "email": "driver2@example.com",
  "password": "Driver2026!"
}
```

응답 200

```json
{
  "success": true,
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 2,
    "email": "driver2@example.com",
    "name": "홍길동",
    "role": "user",
    "phone": "010-1234-5678",
    "vehicle_no": "12가 3456",
    "emp_no": "20260001"
  }
}
```

| 코드 | 상황 |
| --- | --- |
| 401 | 이메일 · 비밀번호가 맞지 않음 (이메일 로그인을 구글로 가입한 계정에 시도한 경우도 같다) |
| 422 | 필드 누락 · 이메일 형식 오류 · 비밀번호 8자 미만 |

## POST /detect

앱이 졸음이 의심될 때만 보낸다. 서버가 사진을 EAR(와 CNN)로 다시 확인해 취소하거나 졸음으로 확정한다. 확정되면 단계 · 안내 음성 · 경고 기록을 만들고, 2단계에서는 음성 퀴즈 1문제를 함께 준다. 2단계부터 상황 요약 · 규정 근거 · 관리자 보고서는 응답을 보낸 뒤 뒤에서 AI가 채워 넣는다.

요청: `multipart/form-data`

| 필드 | 설명 |
| --- | --- |
| file | 이미지 (.jpg · .jpeg · .png · .webp, 최대 10MB). 고개를 떨궈 얼굴이 안 보일 때는 생략할 수 있다 (reason 필요) |
| reason | microsleep (연속 눈 감김) · perclos (피로 누적) · half (반쯤 감은 눈 확인. 최근 4번 중 3번일 때만 확정) · 빈 값 (사진 1장 시험) |
| closed\_sec | 연속으로 눈을 감은 시간(초) |
| perclos | 최근 30초 눈 감김 비율 (0~1) |
| eye\_open\_prob | 앱(ML Kit)이 본 눈 뜸 확률 |
| latitude · longitude | 현재 위치. 졸음이 확정된 경고에만 저장한다 |

응답 200: 졸음 확정 (2단계)

```json
{
  "success": true,
  "face_found": true,
  "ear": 0.17,
  "eye_closed_prob": 0.9,
  "eye_open_prob": 0.05,
  "method": "cnn",
  "perclos": 0.2,
  "ear_threshold": 0.23,
  "is_sleep": true,
  "reason": "microsleep",
  "stage": 2,
  "status": "휴식 권고",
  "summary": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
  "guidance": "쉼터에서 쉬어 가세요.",
  "driver_voice": "홍길동님, 쉼터에서 쉬어 가세요.",
  "sleep_count_10min": 2,
  "voice_quiz": {
    "quiz_id": "q_21f44f",
    "type": "repeat",
    "speak": "크게 말하세요. 안전 운전을 최우선으로 하겠습니다.",
    "display": "안전 운전을 최우선으로 하겠습니다",
    "listen_sec": 10
  },
  "regulations": [],
  "event_id": 2
}
```

응답 200: 서버가 졸음이 아니라고 확인해 취소 (사진은 바로 삭제)

```json
{
  "success": true,
  "face_found": true,
  "ear": 0.29,
  "eye_closed_prob": 0.1,
  "eye_open_prob": 0.9,
  "method": "cnn",
  "perclos": 0.1,
  "ear_threshold": 0.23,
  "is_sleep": false,
  "reason": "",
  "stage": 0,
  "status": "정상",
  "summary": "",
  "guidance": "",
  "driver_voice": "",
  "sleep_count_10min": 0,
  "voice_quiz": null,
  "regulations": [],
  "event_id": null
}
```

| 응답 칸 | 설명 |
| --- | --- |
| is\_sleep | 서버가 졸음으로 확정했는지. false 면 취소 |
| method | ear (서버 EAR) · cnn (서버 CNN + EAR) · mlkit (서버가 확인하지 못해 폰 판단대로 확정) |
| stage · status | 경고 단계 0~3 · 정상 / 주의 / 휴식 권고 / 긴급 |
| guidance · driver\_voice | 경고 기록에 남기는 안내 문장 · 앱이 기사에게 읽어 줄 음성 문장 |
| voice\_quiz | 2단계일 때만 퀴즈 1문제 (quiz\_id · type · speak · display · listen\_sec), 아니면 null |
| event\_id | 저장된 경고 번호. 취소면 null |
| regulations | 응답 시점에는 빈 목록. 규정 근거는 뒤에서 경고 기록의 report 에 채워진다 |

| 코드 | 상황 |
| --- | --- |
| 400 | 이미지가 아닌 파일 (이미지 파일만 올릴 수 있습니다) · 빈 파일 · 사진도 reason 도 없음 (사진이 필요합니다) |
| 413 | 사진이 10MB 를 넘음 |
| 200 (무시) | 휴식 중에는 졸음 의심을 세지 않는다. is\_sleep false 와 summary '휴식 중' 으로 응답 |

## POST /quiz/answer

2단계에서 받은 음성 퀴즈의 답을 채점한다. 앱은 폰이 알아들은 글자(answer\_text)와 답하기까지 걸린 초(answer\_sec)를 보낸다. 무응답이면 answer\_text 는 빈 글자, answer\_sec 는 null 이다.

요청

```json
{
  "quiz_id": "q_21f44f",
  "answer_text": "전혀 다른 말",
  "answer_sec": 2.5
}
```

응답 200: 첫 번째 실패 (같은 유형의 새 문제를 준다)

```json
{
  "success": true,
  "passed": false,
  "next_quiz": {
    "quiz_id": "q_1d93fa",
    "type": "repeat",
    "speak": "크게 말하세요. 관리자에게 피로를 알리겠습니다.",
    "display": "관리자에게 피로를 알리겠습니다",
    "listen_sec": 10
  },
  "stage_up": false,
  "stage": 2,
  "status": "휴식 권고",
  "message": "한 번 더 물어볼게요."
}
```

| 결과 | passed | next\_quiz | stage\_up | message |
| --- | --- | --- | --- | --- |
| 통과 | true | null | false | 확인했어요. (단계에 맞춘 안내 문장) |
| 첫 번째 실패 | false | 새 문제 | false | 한 번 더 물어볼게요. |
| 두 번째 실패 | false | null | true | 응답이 없어 관리자에게 알렸어요. 안전한 곳에 정차해 주세요. |

두 번째 실패에서는 단계가 1 올라가고, 이유가 no\_response 인 경고가 새로 저장되어 관리자에게 긴급으로 보인다. 없는 퀴즈 번호이거나 남의 퀴즈면 404 (없는 퀴즈입니다) 를 돌려준다. 퀴즈를 통과해도 단계는 내려가지 않는다 (1단계는 10분 동안 졸음이 없으면 자동 해제, 2단계는 휴식 뒤 \[운행 재개\]에서 1단계로, 3단계는 관리자의 조치완료로만 풀린다).

## POST /drive/ping

앱이 운행 중 30초마다 부른다 (사진 없음). 본문은 선택이고 `perclos` 는 기록용이다. 단계 · 연속 운전 시간 · 휴게 알림을 돌려주고, 1단계 자동 해제와 관리자의 조치완료도 이 응답의 `stage` 로 앱에 전해진다.

요청 (본문은 없어도 된다)

```json
{ "perclos": 0.12 }
```

응답 200

```json
{
  "stage": 0,
  "status": "정상",
  "drive_min": 0,
  "rest_due": false,
  "rest_message": ""
}
```

연속 운전이 2시간(시연 모드는 2분)이 되면 `rest_due` 가 true 가 되고 `rest_message` 에 휴게 안내문이 온다. 안내 뒤 15분 안에 쉬지 않으면 서버가 reason 이 rest\_overdue 인 경고를 1줄 저장한다 (단계는 그대로). 로그인 토큰의 남은 시간이 6시간보다 적으면 응답에 `access_token` 칸이 더해지고, 앱은 이 값을 저장해 다음 요청부터 쓴다.

## GET /drive/state

앱을 껐다 켰을 때 이어 갈 운행이 있는지 알려 준다 (홈 화면의 \[이어서 운행\] 배너 · 운행 화면 이어받기).

응답 200

```json
{
  "active": true,
  "stage": 3,
  "status": "긴급",
  "resting": false,
  "rest_left_sec": 0,
  "drive_min": 0,
  "summary": "운전 중 음성 퀴즈에 2번 답하지 못했습니다.",
  "guidance": "응답이 없어 관리자에게 알렸어요. 안전한 곳에 정차해 주세요."
}
```

| 칸 | 설명 |
| --- | --- |
| active | 이어서 운행할 것이 있는지. 2 · 3단계이거나, 휴식 중이거나, 마지막 ping 이 5분 안이면 true |
| resting · rest\_left\_sec | \[정차했어요\] 뒤 쉬는 중인지 · 남은 휴식 초 (0 이면 \[운행 재개\] 가능) |
| summary · guidance | 지금 단계를 만든 가장 최근 경고의 요약 · 안내 문장 |

## 운행 흐름 API

운행을 시작해서 끝낼 때까지 부르는 나머지 API다.

POST /drive/start: 운행을 시작한다. 0 · 1단계만 0으로 되돌리고, 2 · 3단계와 10분 졸음 기록은 그대로 둔다 (다시 시작해서 경고를 끌 수 없게).

```json
{ "success": true, "message": "운행을 시작합니다", "stage": 0, "status": "정상" }
```

POST /drive/calibrate: `multipart/form-data` 의 `file` 로 출발 전 정면 사진을 1장씩 보낸다. 5장이 모이면 서버가 이 사람의 눈 기준(EAR)을 계산하고 사진은 바로 지운다.

```json
{ "success": true, "count": 1, "needed": 5, "done": false, "ear_threshold": null }
```

```json
{ "success": true, "count": 5, "needed": 5, "done": true, "ear_threshold": 0.203 }
```

POST /drive/rest: \[정차했어요\]. 휴식 시작 시각을 서버 시계로 기록한다. 이미 쉬는 중이면 시작 시각은 그대로 두고 남은 시간만 돌려준다 (앱을 껐다 켜도 15분이 처음부터 다시 시작되지 않는다).

```json
{ "success": true, "message": "15분 쉬고 출발하세요", "rest_sec": 900, "started": "17:43" }
```

POST /drive/resume: \[운행 재개\]. 서버 시계로 휴식 시간을 확인한다. 2단계였으면 1단계로 내리고 그 경고를 '휴식완료'로 바꾼다. 3단계는 그대로이고 관리자만 풀 수 있다. 성공하면 `{ "success", "stage", "status", "message" }` 를 돌려준다.

| 코드 | 상황 |
| --- | --- |
| 400 | 정차 기록이 없습니다. \[정차했어요\] 를 먼저 눌러 주세요 |
| 409 | 아직 휴식 시간이 지나지 않았습니다 (남은 초 표시) |

POST /drive/wake: 3단계 \[깨어 있어요\] 응답. 3단계 경고는 들어오는 순간 이미 관리자에게 긴급으로 가고, 이 API는 그 경고 기록에 응답만 덧붙인다. 10초 안에 누르지 않으면 앱이 `pressed` 를 false 로 보낸다 (관리자 웹에 '응답 없음').

```json
{ "pressed": true, "sec": 3.2 }
```

```json
{ "success": true, "event_id": 3, "pressed": true }
```

## POST /drive/end

\[운행 종료\]. 단계는 그대로 두고(2 · 3단계는 이어진다) 진행 중인 운행만 끝낸다. 오늘 운행 리포트의 템플릿 문장을 바로 돌려주고, AI 문장은 뒤에서 만든다. 앱은 `report_id` 로 `GET /drive/report/{report_id}` 를 몇 초마다 불러 AI 문장으로 바꿔 끼운다.

응답 200 (값은 예시)

```json
{
  "success": true,
  "report": {
    "drive_min": 38,
    "sleep_count": 3,
    "max_stage": 3,
    "rest_count": 0,
    "rest_min": 0,
    "timeline": [
      { "time": "09:21", "stage": 1, "reason": "순간 졸음", "event_id": 1 },
      { "time": "09:33", "stage": 2, "reason": "순간 졸음", "event_id": 2 },
      { "time": "09:41", "stage": 3, "reason": "퀴즈 응답 없음", "event_id": 3, "wake": { "pressed": true, "sec": 3.2, "at": "2026-11-24T09:41:30" } }
    ],
    "name": "홍길동 기사님",
    "started": "09:10",
    "ended": "09:48",
    "summary": "오늘 운행 중 3번 졸음이 감지됐어요. 긴급 단계까지 올라갔어요.",
    "advice": "다음 운행 전에는 충분히 자고 출발하세요.",
    "is_real": false,
    "report_id": "06d06678e94145d380c0b02dbef49310",
    "ai_pending": true
  }
}
```

GET /drive/report/{report\_id} 의 응답은 `{ "done", "summary", "advice", "is_real" }` 이고, AI 문장이 아직이면 done 이 false 다. 리포트는 10분 뒤에 지워지고, 없거나 남의 리포트면 404 (리포트가 없어요) 를 돌려준다.

## GET /events/my

내 경고 목록을 최신순으로 돌려준다 (앱 운행 기록 · 홈의 최근 경고). 아래는 한 건만 보여 준다.

응답 200

```json
[
  {
    "id": 2,
    "user_id": 2,
    "stage": 2,
    "stage_label": "휴식 권고",
    "status": "미확인",
    "reason": "microsleep",
    "ear": 0.17,
    "eye_closed_prob": 0.9,
    "method": "cnn",
    "perclos": 0.2,
    "summary": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
    "guidance": "쉼터에서 쉬어 가세요.",
    "report": {
      "situation": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
      "stage_reason": "10분 안 졸음 횟수 기준 2단계",
      "recommended_action": "기사에게 연락해 휴식 여부 확인"
    },
    "photo_url": "/events/2/photo",
    "latitude": 37.50123,
    "longitude": 127.03987,
    "created_at": "2026-11-24T08:43:17"
  }
]
```

report 의 나머지 칸(eye · facts · driving\_quiz · is\_real 등)은 「DB 설계서」의 report JSON 구조와 같고 여기서는 일부만 적었다. `photo_url` 은 파일 주소가 아니라 사진을 내주는 API 주소이고, 로그인 토큰을 붙여 불러야 열린다 (`GET /events/{event_id}/photo`, 그 경고의 기사 본인 또는 관리자만. 아니면 404 사진이 없습니다).

## PATCH /events/{event\_id}/status

관리자가 경고 처리 상태를 바꾼다. `조치완료` 를 보내면 그 기사의 3단계가 풀리고, 같은 기사의 아직 처리 안 된 경고도 함께 조치완료가 된다 (`resolved_ids`). 앱은 다음 ping 에서 0단계를 받는다.

요청

```json
{ "status": "조치완료" }
```

응답 200

```json
{
  "success": true,
  "id": 3,
  "status": "조치완료",
  "stage_reset": true,
  "resolved_ids": [1, 2]
}
```

| 코드 | 상황 |
| --- | --- |
| 401 · 403 | 로그인 없음 · 관리자가 아님 |
| 404 | 없는 경고입니다 |
| 422 | status 가 미확인 · 확인 · 조치완료 · 휴식완료 가 아님 |

`확인` 은 관리자 웹이 경고 상세를 열 때 자동으로 보내는 '열어 봄' 표시라서, 경고가 아직 미확인일 때만 바뀐다. 이미 조치완료 · 휴식완료가 된 경고를 늦게 도착한 `확인` 이 되돌리지 않는다 (이때 `stage_reset` 은 false 로 응답한다).

## GET /admin/events

관리자 웹의 경고 목록이다. 쿼리 `stage` (1~3)와 `status` (미확인 · 확인 · 조치완료 · 휴식완료)로 거를 수 있고 최신순으로 돌려준다. 경고 한 건에 기사 · 연락처 · 도로명 주소가 붙는다. 아래는 한 건만 보여 준다 (report 는 일부만).

응답 200

```json
[
  {
    "id": 2,
    "user_id": 2,
    "stage": 2,
    "stage_label": "휴식 권고",
    "status": "미확인",
    "reason": "microsleep",
    "ear": 0.17,
    "eye_closed_prob": 0.9,
    "method": "cnn",
    "perclos": 0.2,
    "summary": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
    "guidance": "쉼터에서 쉬어 가세요.",
    "report": {
      "situation": "약 2초간 눈을 감은 순간 졸음 상태로 보여요. 10분 안에 두 번째 졸음이에요.",
      "stage_reason": "10분 안 졸음 횟수 기준 2단계",
      "recommended_action": "기사에게 연락해 휴식 여부 확인"
    },
    "photo_url": "/events/2/photo",
    "latitude": 37.50123,
    "longitude": 127.03987,
    "created_at": "2026-11-24T08:43:17",
    "user_name": "홍길동",
    "user_email": "driver2@example.com",
    "user_phone": "010-1234-5678",
    "user_vehicle_no": "12가 3456",
    "address": "",
    "urgent": false
  }
]
```

| 칸 | 설명 |
| --- | --- |
| user\_phone · user\_vehicle\_no | 관리자가 경고를 보고 기사에게 바로 연락하려고 붙인다. 개인정보라 관리자 API 에서만 내려가고, 기사용 /events/my 에는 없다 |
| address | 카카오 도로명 주소. 서버에 KAKAO\_API\_KEY 가 없거나 변환에 실패하면 빈 글자이고, 이때 관리자 웹은 좌표만 보여 준다 |
| urgent | 3단계이거나 reason 이 no\_response 이면 true. 관리자 웹에서 빨간 줄로 보인다 |

## GET /admin/users

기사 목록이다. 경고 수와 마지막 경고 시각, 지금 주행 중인지를 함께 돌려준다.

응답 200

```json
[
  {
    "id": 2,
    "email": "driver2@example.com",
    "name": "홍길동",
    "role": "user",
    "phone": "010-1234-5678",
    "vehicle_no": "12가 3456",
    "emp_no": null,
    "event_count": 3,
    "last_event_at": "2026-11-24T08:43:17",
    "driving": true,
    "drive_min": 0
  },
  {
    "id": 3,
    "email": "admin1@example.com",
    "name": "관리자",
    "role": "admin",
    "phone": null,
    "vehicle_no": null,
    "emp_no": null,
    "event_count": 0,
    "last_event_at": null,
    "driving": false,
    "drive_min": 0
  }
]
```

`driving` 은 마지막 `/drive/ping` 이 2분 안이면 true 이고, 이때 `drive_min` 에 연속 운전 분이 들어간다. `emp_no` 칸은 응답 모양에 있지만 현재 서버가 이 목록에서는 채우지 않아 항상 null 이다.

## GET /admin/stats/stage · GET /admin/stats/hourly

관리자 홈의 통계다. 단계별은 1~3단계 3개, 시간대별은 0~23시 24개를 돌려준다 (시각은 DB 서버 시각 기준).

```json
[
  { "stage": 1, "label": "주의", "count": 1 },
  { "stage": 2, "label": "휴식 권고", "count": 1 },
  { "stage": 3, "label": "긴급", "count": 1 }
]
```

```json
[
  { "hour": 0, "count": 0 },
  { "hour": 1, "count": 0 }
]
```

시간대별 응답은 24개 중 앞 2개만 적었다.

## POST /admin/signup/check · POST /admin/signup

관리자 웹의 \[사번으로 가입하기\] 화면(static/admin\_signup.html)이 쓴다. 로그인 없이 부른다. 서버 설정(ADMIN\_EMPLOYEE\_NOS)에 있는 사번만 관리자 계정(role 이 admin)을 만들 수 있고, 한 사번으로는 계정 1개만 만든다. 1단계에서 사번을 확인하고, 2단계에서 사번을 한 번 더 확인한 뒤 계정을 만든다.

요청 (1단계)

```json
{ "employee_no": "12345678" }
```

요청 (2단계)

```json
{
  "employee_no": "12345678",
  "name": "새 관리자",
  "email": "newadmin@example.com",
  "password": "Admin2026!"
}
```

응답: 1단계 200 `{ "success": true }`, 2단계 201 `{ "success": true }`. 가입 뒤에는 이메일 · 비밀번호로 로그인한다.

| 코드 | 상황 |
| --- | --- |
| 400 | 사번은 숫자 4~12자리로 입력해 주세요 · 등록되지 않은 사번이에요 |
| 409 | 이미 가입에 쓰인 사번이에요 · 이미 가입된 이메일이에요 · 이미 가입된 이메일 또는 사번이에요 |
| 429 | 같은 접속 주소에서 사번을 10분 안에 5번 틀림 (Retry-After 초). 배포 서버는 X-Real-IP 헤더로 접속 주소를 구분한다 |
| 503 | 관리자 가입이 아직 열려 있지 않아요 (서버 설정에 인증된 사번 목록이 없음) |

## 가입 인증 흐름 (사번 · 전화번호 · 이메일)

앱 회원가입은 아래 순서로 부른다. 전화번호 인증은 시연용이라 문자를 보내지 않고 응답으로 인증번호(`demo_code`)를 준다. 이메일 인증은 서버에 구글 SMTP 설정이 있으면 진짜 메일로 보내고(번호는 응답에 싣지 않는다) 없으면 `demo_code` 로 준다. 인증번호는 5분, 인증 표(`phone_token` · `email_token`)는 30분 동안 유효하고, 인증번호를 5번 틀리면 새로 받아야 한다. 인증 기록은 서버 메모리에만 있어서 서버를 다시 켜면 다시 받아야 한다.

<table>
<thead>
<tr>
<th>순서</th>
<th>API</th>
<th>요청</th>
<th>응답 · 오류</th>
</tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td>POST /users/employee/check</td>
<td><code>{ "emp_no": "20260001" }</code></td>
<td>200 <code>{ "ok": true, "emp_no": "20260001", "name": null }</code> · 404 등록되지 않은 사번이에요 · 409 이미 가입된 사번이에요</td>
</tr>
<tr>
<td>2</td>
<td>POST /users/phone/send</td>
<td><code>{ "phone": "010-1234-5678" }</code></td>
<td>200 <code>{ "sent": true, "demo": true, "demo_code": "622933", "expires_sec": 300 }</code></td>
</tr>
<tr>
<td>3</td>
<td>POST /users/phone/verify</td>
<td><code>{ "phone": "010-1234-5678", "code": "622933" }</code></td>
<td>200 <code>{ "verified": true, "phone": "010-1234-5678", "phone_token": "Mw8SSp52LQLTysq0WsWuMg" }</code> · 400 인증번호가 맞지 않아요 / 만료됐어요 / 여러 번 틀렸어요</td>
</tr>
<tr>
<td>4</td>
<td>POST /users/email/send</td>
<td><code>{ "email": "<a href="mailto:driver2@example.com">driver2@example.com</a>" }</code></td>
<td>시연용 200 <code>{ "sent": true, "demo": true, "demo_code": "462722", "expires_sec": 300 }</code> · 메일 켜짐 200 <code>{ "sent": true, "demo": false, "expires_sec": 300, "resend_after_sec": 60 }</code> · 429 같은 이메일 1분 간격 · 1시간 5번 · 서버 하루 100통 초과 (Retry-After 초) · 503 메일 서버 오류</td>
</tr>
<tr>
<td>5</td>
<td>POST /users/email/verify</td>
<td><code>{ "email": "<a href="mailto:driver2@example.com">driver2@example.com</a>", "code": "462722" }</code></td>
<td>200 <code>{ "verified": true, "email": "<a href="mailto:driver2@example.com">driver2@example.com</a>", "email_token": "yBh0_PiMK5lQ0KYGnSKi7g" }</code> · 400 인증번호 오류</td>
</tr>
<tr>
<td>6</td>
<td>POST /users/signup</td>
<td>emp_no · phone_token · email_token 을 함께 보낸다</td>
<td>201 (위 POST /users/signup 참고)</td>
</tr>
</tbody>
</table>

계정을 찾을 때는 아래 두 API를 쓴다.

<table>
<thead>
<tr>
<th>API</th>
<th>요청</th>
<th>응답 · 오류</th>
</tr>
</thead>
<tbody>
<tr>
<td>POST /users/find-email</td>
<td><code>{ "phone": "010-2222-3333", "phone_token": "..." }</code></td>
<td>200 <code>{ "emails": [{ "email": "d2***@example.com", "provider": "email" }] }</code> (앞 2글자만 보인다) · 400 전화번호 인증을 먼저 해 주세요 · 404 이 전화번호로 가입한 계정이 없어요</td>
</tr>
<tr>
<td>POST /users/password/reset</td>
<td><code>{ "email": "<a href="mailto:d2@example.com">d2@example.com</a>", "email_token": "...", "new_password": "Driver2027!" }</code></td>
<td>200 <code>{ "success": true }</code> · 400 이메일 인증을 먼저 해 주세요 / 구글 계정은 구글로 계속하기로 로그인해 주세요 · 404 가입되지 않은 이메일이에요</td>
</tr>
</tbody>
</table>

## POST /users/google

앱과 관리자 웹의 구글 로그인이다. Firebase 로그인을 마친 앱이 이메일 · 이름 · UID 를 보낸다. 처음이면 일반 계정(role 이 user)이 만들어지고, 응답은 `POST /users/login` 과 같다.

요청

```json
{
  "email": "g1@example.com",
  "name": "구글기사",
  "firebase_uid": "uid-abc-123",
  "id_token": "(Firebase ID 토큰, 관리자 계정은 필수)"
}
```

| 코드 | 상황 |
| --- | --- |
| 401 | 관리자 계정의 id\_token 이 없거나 구글이 서명한 것이 아님 (구글 인증을 확인할 수 없어요) |
| 409 | 이미 이메일로 가입된 계정입니다. 이메일 로그인을 이용해주세요 |
| 503 | 서버에 구글 로그인 설정(FIREBASE\_PROJECT\_ID)이 없어요 |

관리자 계정은 이 검증을 항상 거치고, 서버 설정 `FIREBASE_VERIFY` 를 true 로 켜면 기사 앱의 구글 로그인도 id\_token 을 검증한다 (기본은 꺼짐). `GET /users/google/config` 는 관리자 웹이 구글 창을 띄우는 데 쓰는 Firebase 웹 설정을 돌려주고, 서버에 설정이 없으면 `{ "enabled": false, ... }` 를 돌려준다.

## 내 정보 · 프로필 (로그인 필요)

GET /users/me

```json
{
  "id": 2,
  "email": "driver2@example.com",
  "name": "홍길동",
  "role": "user",
  "provider": "email",
  "photo_url": null,
  "phone": "010-1234-5678",
  "vehicle_no": "12가 3456",
  "created_at": "2026-11-24T08:43:17"
}
```

| API | 요청 | 응답 · 오류 |
| --- | --- | --- |
| PATCH /users/me | `{ "phone": "010-9999-8888" }` (name · phone · vehicle\_no 모두 선택. 안 보낸 칸은 그대로, 빈 글자는 지움) | 200 GET /users/me 와 같은 모양 · 422 전화번호 · 차량번호 형식이 올바르지 않아요 / 이름을 입력해 주세요 |
| PUT /users/me/password | `{ "current_password": "...", "new_password": "..." }` | 200 `{ "success": true }` · 400 지금 비밀번호가 맞지 않아요 / 구글 계정은 비밀번호를 바꿀 수 없어요 · 422 비밀번호 규칙 |
| POST /users/me/email/request | `{ "new_email": "...", "current_password": "..." }` | 200 `{ "success": true, "expires_in": 600 }` (메일 설정이 없는 시연용 서버는 dev\_code 가 함께 온다) · 400 지금 비밀번호가 맞지 않아요 / 지금과 같은 이메일이에요 / 구글 계정은 이메일을 바꿀 수 없어요 · 409 이미 가입된 이메일이에요 · 429 인증 메일을 방금 보냈어요 |
| POST /users/me/email/confirm | `{ "new_email": "...", "code": "123456" }` | 200 바뀐 내 정보 · 400 먼저 인증번호를 받아 주세요 / 만료됐어요 / 인증번호가 맞지 않아요 (남은 횟수 N번, 5번 틀리면 새로 받기) · 409 이미 가입된 이메일이에요 |
| POST /users/me/photo | `multipart/form-data` 의 `file` (.jpg · .jpeg · .png · .webp · .heic, 최대 5MB) | 200 `{ "success": true, "photo_url": "u2_26761db9fda8.png" }` · 400 이미지 파일만 올릴 수 있습니다 / 빈 파일입니다 · 413 사진이 너무 큽니다 (최대 5MB) |
| GET /users/me/photo | 없음 | 200 이미지 파일 · 404 프로필 사진이 없습니다 |
| DELETE /users/me/photo | 없음 | 200 `{ "success": true }` |

## POST /chat

규정 도우미다. 질문과 관련된 규정을 찾아(RAG) 그 근거 안에서만 답한다. 질문은 1~500자이고 `history` (이전 대화, 선택)는 `{ "role": "user" 또는 "bot", "text": "..." }` 의 목록이다. `GET /chat/hello` 는 첫 인사말 `{ "message": "..." }` 를 돌려준다.

요청

```json
{
  "message": "졸음쉼터가 뭐야?",
  "history": [ { "role": "bot", "text": "안녕하세요, 졸음 가드 규정 도우미예요." } ]
}
```

아래는 AI 호출이 꺼진 시험 환경에서 받은 응답이다. AI가 켜져 있으면 answer 에 규정 근거 안에서 만든 답이 오고 is\_real 이 true 가 된다. AI를 쓰지 못하면 이 응답처럼 규정 원문만 보여 준다 (sources 는 1건만 남겼다).

```json
{
  "success": true,
  "answer": "지금은 AI 답변을 만들 수 없어요. 질문과 관련된 규정 원문을 아래에 보여 드릴게요.",
  "sources": [
    {
      "title": "도로교통법 제45조(과로한 때 등의 운전 금지) 제1항",
      "source": "국가법령정보센터, 시행 2026. 10. 13.",
      "content": "자동차등(개인형 이동장치는 제외한다. 이하 이 조에서 같다) 또는 노면전차의 운전자는 ...",
      "is_real": false
    }
  ],
  "is_real": false
}
```

## POST /rest-areas/road-distance

앱이 직선 거리로 고른 가까운 졸음쉼터 몇 곳(최대 8곳, 앱은 5곳)과 내 위치를 보내면, 서버가 카카오모빌리티 자동차 길찾기로 실제 도로 거리와 시간을 돌려준다. 카카오 키는 서버에만 둔다.

요청

```json
{
  "lat": 37.5,
  "lng": 127.1,
  "destinations": [
    { "key": "태인 졸음쉼터|35.7|127.0", "lat": 35.7, "lng": 127.0 }
  ]
}
```

서버에 `KAKAO_API_KEY` 가 있으면 `available` 이 true 이고 `results[key]` 에 `{ "distance_m": 거리(m), "duration_s": 시간(초) }` 가 온다. 키가 없거나 못 구한 쉼터는 results 에 없고, 앱은 그 쉼터를 직선 거리로 보여 준다. 아래는 키가 없는 서버의 응답이다.

```json
{ "available": false, "results": {} }
```

위도는 -90~90, 경도는 -180~180 을 벗어나면 422 를 돌려준다.

## GET /health

서버 상태와 눈 판정 모델 상태를 보여 준다. 로그인 없이 부를 수 있어 배포 뒤 서버가 살아 있는지 확인하는 데 쓴다. 아래는 배포 서버(Railway)의 2026-11-24 응답이다.

```json
{
  "status": "ok",
  "demo_mode": false,
  "eye": {
    "mode": "real",
    "use_cnn": true,
    "model": "eye_cnn_548.pt",
    "loaded": false,
    "error": "ModuleNotFoundError",
    "closed_prob": 0.4,
    "ear_threshold": 0.23
  },
  "judged": { "cnn": 0, "ear": 0, "mlkit": 0 }
}
```

| 칸 | 설명 |
| --- | --- |
| demo\_mode | 시연 모드 여부 (true 면 시간 기준이 짧아진다) |
| eye.mode · eye.loaded | 눈 판정이 진짜인지 가짜인지 · CNN 모델이 읽혀 있는지. loaded 가 false 이면 CNN 없이 EAR 만으로 판정한다 (배포 서버는 모델 파일과 torch 가 없어 이 상태) |
| judged | 서버를 켠 뒤 판정 방식별 건수 (cnn · ear · mlkit). cnn 이 아니면 폴백이 난 것이다 |
| rag\_ready | 규정 검색 색인이 준비됐는지 (최신 main 의 응답에 더해진다) |
