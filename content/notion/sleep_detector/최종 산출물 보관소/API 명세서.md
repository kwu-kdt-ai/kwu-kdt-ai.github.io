---
id: f6b8f1a411a48207a2c0814719cc6989
제목: API 명세서
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 80
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p><strong>공통 규칙</strong> / <strong>전체 목록</strong>(46개) / <strong>계정 · 로그인</strong> / <strong>운행 · 감지</strong> / <strong>경고</strong> / <strong>관리자</strong> / <strong>규정 도우미 · 졸음쉼터 · 서버 상태</strong></p>
</div></div>

## 1️⃣ 공통 규칙

| **항목** | **내용** |
| --- | --- |
| **서버** | FastAPI · 배포 `https://sleepdetector-production.up.railway.app` |
| **자동 문서** | 서버 주소 뒤 `/docs` (Swagger UI)에서 바로 호출해 볼 수 있다 |
| **인증** | `Authorization: Bearer {access_token}` (로그인 응답의 JWT). 유효 12시간, `/drive/ping` 때 남은 시간이 6시간보다 적으면 새 토큰이 함께 온다 |
| **요청 형식** | JSON. 사진을 올리는 `/detect` · `/drive/calibrate` · `/quiz/no-response-photo` · `/users/me/photo`는 `multipart/form-data` |
| **시각** | ISO 8601 문자열 (예: `2026-11-24T08:43:17`), 서버 시각 기준 |
| **오류 형식** | `{"detail": "오류 문구"}`. 문구는 앱 화면에 그대로 보여 줄 수 있게 한국어로 적었다 |

### 💠 1-1. 공통 오류 코드

| **코드** | **상황** |
| --- | --- |
| **401** | 토큰이 없음 · 잘못됨 · 만료됨 |
| **403** | 관리자 전용 API를 관리자가 아닌 사용자가 호출 |
| **404** | 토큰의 사용자가 DB에 없음 (다시 로그인) |
| **422** | 요청 칸이 빠졌거나 형식이 틀림 (detail이 목록으로 온다) |

---

## 2️⃣ 전체 목록 (46개)

인증 칸의 **없음**은 로그인 없이, **필수**는 로그인한 사용자, **관리자**는 role이 admin인 사용자만 부를 수 있다는 뜻이다.

### 💠 2-1. 계정 · 로그인 (19개)

| **메서드** | **경로** | **설명** | **인증** |
| --- | --- | --- | --- |
| **POST** | /users/employee/check | 사번 확인 (앱 가입 1단계) | 없음 |
| **POST** | /users/phone/send | 전화번호 인증번호 받기 (시연용: 문자 대신 응답으로 번호를 준다) | 없음 |
| **POST** | /users/phone/verify | 전화번호 인증번호 확인 → phone_token | 없음 |
| **POST** | /users/email/send | 이메일 인증번호 받기 | 없음 |
| **POST** | /users/email/verify | 이메일 인증번호 확인 → email_token | 없음 |
| **POST** | /users/signup | 회원가입 | 없음 |
| **POST** | /users/login | 이메일 로그인 → JWT | 없음 |
| **POST** | /users/google | 구글 로그인 → JWT | 없음 |
| **GET** | /users/google/config | 관리자 웹 구글 로그인용 Firebase 웹 설정 | 없음 |
| **POST** | /users/find-email | 이메일 찾기 (전화번호 인증 뒤) | 없음 |
| **POST** | /users/password/reset | 비밀번호 찾기 (이메일 인증 뒤 새 비밀번호) | 없음 |
| **GET** | /users/me | 내 정보 | 필수 |
| **PATCH** | /users/me | 이름 · 전화번호 · 차량번호 · 사번 수정 | 필수 |
| **PUT** | /users/me/password | 비밀번호 변경 | 필수 |
| **POST** | /users/me/email/request | 이메일 변경 인증번호 받기 | 필수 |
| **POST** | /users/me/email/confirm | 이메일 변경 확인 | 필수 |
| **POST** | /users/me/photo | 프로필 사진 올리기 | 필수 |
| **GET** | /users/me/photo | 프로필 사진 받기 | 필수 |
| **DELETE** | /users/me/photo | 프로필 사진 지우기 | 필수 |

### 💠 2-2. 운행 · 감지 (12개)

| **메서드** | **경로** | **설명** | **인증** |
| --- | --- | --- | --- |
| **POST** | /drive/start | 운행 시작 | 필수 |
| **POST** | /drive/calibrate | 출발 전 눈 기준 측정 (사진 1장씩, 5장이 모이면 완성) | 필수 |
| **POST** | /detect | 졸음 의심 사진 확인 → 단계 · 안내 음성 · 경고 저장 | 필수 |
| **POST** | /quiz/answer | 운전 중 음성 퀴즈 채점 | 필수 |
| **POST** | /quiz/no-response-photo | 퀴즈 2번 실패 순간의 사진을 '퀴즈 응답 없음' 경고에 붙임 | 필수 |
| **POST** | /drive/ping | 30초마다 호출 (단계 · 연속 운전 시간 · 휴게 알림) | 필수 |
| **GET** | /drive/state | 앱을 껐다 켰을 때 이어 갈 운행 상태 | 필수 |
| **POST** | /drive/rest | [정차했어요] 휴식 시작 | 필수 |
| **POST** | /drive/resume | [운행 재개] 휴식 시간 확인 뒤 단계 조정 | 필수 |
| **POST** | /drive/wake | 3단계 [깨어 있어요] 응답 기록 | 필수 |
| **POST** | /drive/end | [운행 종료] 운행 리포트 | 필수 |
| **GET** | /drive/report/{report_id} | 운행 리포트의 AI 문장 (응답 뒤에 채워짐) | 필수 |

### 💠 2-3. 경고 (3개)

| **메서드** | **경로** | **설명** | **인증** |
| --- | --- | --- | --- |
| **GET** | /events/my | 내 경고 목록 (최신순) | 필수 |
| **GET** | /events/{event_id}/photo | 졸음 확정 사진 (그 경고의 기사 본인 또는 관리자) | 필수 |
| **PATCH** | /events/{event_id}/status | 경고 처리 상태 변경 | 관리자 |

### 💠 2-4. 관리자 (6개)

| **메서드** | **경로** | **설명** | **인증** |
| --- | --- | --- | --- |
| **GET** | /admin/events | 경고 목록 (단계 · 상태로 거르기) + 기사 연락처 · 도로명 주소 | 관리자 |
| **GET** | /admin/users | 기사 목록 (연락처 · 경고 수 · 주행 중 여부) | 관리자 |
| **GET** | /admin/stats/stage | 단계별 경고 수 | 관리자 |
| **GET** | /admin/stats/hourly | 시간대별 경고 수 (0 ~ 23시) | 관리자 |
| **POST** | /admin/signup/check | 관리자 가입 1단계: 사번 확인 | 없음 |
| **POST** | /admin/signup | 관리자 가입 2단계: 계정 만들기 | 없음 |

### 💠 2-5. 규정 도우미 · 졸음쉼터 · 서버 (6개)

| **메서드** | **경로** | **설명** | **인증** |
| --- | --- | --- | --- |
| **GET** | /chat/hello | 규정 도우미 첫 인사말 | 없음 |
| **POST** | /chat | 규정 도우미 질문 → 규정 근거 안에서만 답변 | 필수 |
| **POST** | /rest-areas/road-distance | 졸음쉼터까지 실제 도로 거리 · 시간 | 필수 |
| **GET** | /health | 서버 상태와 눈 판정 모델 상태 | 없음 |
| **GET** | / | 서버 안내 | 없음 |
| **GET** | /admin | 관리자 웹 로그인 화면으로 이동 | 없음 |

---

## 3️⃣ 계정 · 로그인

### 💠 3-1. 가입 인증 흐름 (사번 · 전화번호 · 이메일)

앱 회원가입은 아래 순서로 부른다. 전화번호 인증은 시연용이라 문자 대신 응답으로 인증번호(`demo_code`)를 준다. 이메일 인증은 서버에 메일 설정이 있으면 진짜 메일로 보내고, 없으면 `demo_code`로 준다. 인증번호는 5분, 인증 토큰(`phone_token` · `email_token`)은 30분 동안 유효하고, 5번 틀리면 새로 받아야 한다.

| **순서** | **API** | **요청** | **응답 · 오류** |
| --- | --- | --- | --- |
| **1** | POST /users/employee/check | `{ "emp_no": "20260001" }` | 200 `{ "ok": true, "emp_no": "20260001", "name": null }` · 404 등록되지 않은 사번이에요 · 409 이미 가입된 사번이에요 |
| **2** | POST /users/phone/send | `{ "phone": "010-1234-5678" }` | 200 `{ "sent": true, "demo": true, "demo_code": "622933", "expires_sec": 300 }` |
| **3** | POST /users/phone/verify | `{ "phone": "010-1234-5678", "code": "622933" }` | 200 `{ "verified": true, "phone": "010-1234-5678", "phone_token": "..." }` · 400 인증번호가 맞지 않아요 / 만료됐어요 / 여러 번 틀렸어요 |
| **4** | POST /users/email/send | `{ "email": "driver2@example.com" }` | 200 `{ "sent": true, "demo": false, "expires_sec": 300, "resend_after_sec": 60 }` · 429 같은 이메일 1분 간격 · 1시간 5번 초과 · 503 메일 서버 오류 |
| **5** | POST /users/email/verify | `{ "email": "driver2@example.com", "code": "462722" }` | 200 `{ "verified": true, "email": "driver2@example.com", "email_token": "..." }` · 400 인증번호 오류 |
| **6** | POST /users/signup | emp_no · phone_token · email_token을 함께 보낸다 | 201 (3-2 참고) |

### 💠 3-2. POST /users/signup

기사 앱 회원가입. 전화번호와 차량번호는 정해진 형식으로 바꿔 저장한다 (`01012345678` → `010-1234-5678`, `12가3456` → `12가 3456`). 비밀번호는 8자 이상, 영문 대문자 · 소문자 · 숫자 · 특수문자를 1개 이상씩 넣어야 한다.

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
  "phone_token": "...",
  "email_token": "..."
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

| **코드** | **상황** |
| --- | --- |
| **400** | 이메일 · 전화번호 인증을 먼저 해 주세요 · 사번과 이름이 맞지 않아요 |
| **404** | 등록되지 않은 사번이에요 |
| **409** | 이미 가입된 이메일이에요 · 이미 가입된 사번이에요 |
| **422** | 비밀번호 규칙 · 전화번호 · 차량번호 형식이 틀림, 또는 개인정보 동의(privacy_agreed)가 false |

### 💠 3-3. POST /users/login

요청

```json
{ "email": "driver2@example.com", "password": "Driver2026!" }
```

응답 200

```json
{
  "success": true,
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": { "id": 2, "email": "driver2@example.com", "name": "홍길동", "role": "user",
            "phone": "010-1234-5678", "vehicle_no": "12가 3456", "emp_no": "20260001" }
}
```

| **코드** | **상황** |
| --- | --- |
| **401** | 이메일 또는 비밀번호가 올바르지 않아요 (구글로 가입한 계정에 이메일 로그인을 시도한 경우도 같다) |
| **422** | 칸 누락 · 이메일 형식 오류 · 비밀번호 8자 미만 |

### 💠 3-4. POST /users/google

앱과 관리자 웹의 구글 로그인. Firebase 로그인을 마친 뒤 이메일 · 이름 · UID · 구글 인증 토큰(`id_token`)을 보낸다. 응답은 3-3 로그인과 같다.

요청

```json
{
  "email": "g1@example.com",
  "name": "구글기사",
  "firebase_uid": "uid-abc-123",
  "id_token": "(Firebase ID 토큰)",
  "admin_only": false
}
```

| **경우** | **동작** |
| --- | --- |
| **처음 보는 구글 계정 (앱)** | 기사 계정(role user)을 새로 만든다. 앱은 이어서 사번 · 전화번호 · 차량번호를 받아 PATCH /users/me로 저장한다 |
| **같은 메일로 이메일 가입한 계정이 있음** | 구글이 확인한 메일(id_token)이면 그 계정에 연결해 로그인한다. id_token이 없으면 409 |
| **관리자 웹 (admin_only true)** | 관리자 계정일 때만 로그인한다. 새 계정은 만들지 않고, 관리자가 아니면 403 |
| **관리자 계정** | id_token을 항상 검증한다 |

| **코드** | **상황** |
| --- | --- |
| **401** | 구글 인증을 확인할 수 없어요 (id_token이 없거나 구글이 서명한 것이 아님) |
| **403** | 관리자로 가입된 계정이 아니에요 ('사번으로 가입하기'에서 먼저 가입) |
| **409** | 이미 이메일로 가입된 계정입니다. 이메일 로그인을 이용해주세요 |
| **503** | 서버에 구글 로그인 설정이 없어요 |

`GET /users/google/config`는 관리자 웹이 구글 로그인 창을 띄우는 데 쓰는 Firebase 웹 설정을 돌려준다. 서버에 설정이 없으면 `{ "enabled": false, ... }`이다.

### 💠 3-5. 계정 찾기

| **API** | **요청** | **응답 · 오류** |
| --- | --- | --- |
| **POST /users/find-email** | `{ "phone": "010-2222-3333", "phone_token": "..." }` | 200 `{ "emails": [{ "email": "d2***@example.com", "provider": "email" }] }` (앞 2글자만 보인다) · 400 전화번호 인증을 먼저 해 주세요 · 404 이 전화번호로 가입한 계정이 없어요 |
| **POST /users/password/reset** | `{ "email": "d2@example.com", "email_token": "...", "new_password": "Driver2027!" }` | 200 `{ "success": true }` · 400 이메일 인증을 먼저 해 주세요 / 구글 계정은 구글로 계속하기로 로그인해 주세요 · 404 가입되지 않은 이메일이에요 |

### 💠 3-6. 내 정보 · 프로필

GET /users/me 응답 200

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
  "emp_no": "20260001",
  "created_at": "2026-11-24T08:43:17"
}
```

| **API** | **요청** | **응답 · 오류** |
| --- | --- | --- |
| **PATCH /users/me** | `{ "phone": "010-9999-8888" }` (name · phone · vehicle_no · emp_no 모두 선택. 안 보낸 칸은 그대로, 빈 글자는 지움. emp_no는 사번이 없는 계정만 한 번) | 200 GET /users/me와 같은 모양 · 400 사번은 바꿀 수 없어요 · 404 등록되지 않은 사번이에요 · 409 이미 가입된 사번이에요 · 422 형식 오류 |
| **PUT /users/me/password** | `{ "current_password": "...", "new_password": "..." }` | 200 `{ "success": true }` · 400 지금 비밀번호가 맞지 않아요 / 구글 계정은 비밀번호를 바꿀 수 없어요 · 422 비밀번호 규칙 |
| **POST /users/me/email/request** | `{ "new_email": "...", "current_password": "..." }` | 200 `{ "success": true, "expires_in": 600 }` · 400 지금 비밀번호가 맞지 않아요 / 지금과 같은 이메일이에요 / 구글 계정은 이메일을 바꿀 수 없어요 · 409 이미 가입된 이메일이에요 · 429 인증 메일을 방금 보냈어요 |
| **POST /users/me/email/confirm** | `{ "new_email": "...", "code": "123456" }` | 200 바뀐 내 정보 · 400 먼저 인증번호를 받아 주세요 / 만료됐어요 / 인증번호가 맞지 않아요 · 409 이미 가입된 이메일이에요 |
| **POST /users/me/photo** | `file` (.jpg · .jpeg · .png · .webp · .heic, 최대 5MB) | 200 `{ "success": true, "photo_url": "u2_26761db9fda8.png" }` · 400 이미지 파일만 올릴 수 있습니다 · 413 사진이 너무 큽니다 |
| **GET /users/me/photo** | 없음 | 200 이미지 파일 · 404 프로필 사진이 없습니다 |
| **DELETE /users/me/photo** | 없음 | 200 `{ "success": true }` |

---

## 4️⃣ 운행 · 감지

### 💠 4-1. POST /detect

앱이 졸음이 의심될 때만 보낸다. 서버가 사진을 EAR(와 CNN)로 다시 확인해 취소하거나 졸음으로 확정한다. 확정되면 단계 · 안내 음성 · 경고 기록을 만들고, 2단계에서는 음성 퀴즈 1문제를 함께 준다. 2단계부터 상황 요약 · 규정 근거 · 관리자 보고서는 응답을 보낸 뒤 AI가 채워 넣는다.

요청: `multipart/form-data`

| **칸** | **설명** |
| --- | --- |
| **file** | 이미지 (.jpg · .jpeg · .png · .webp, 최대 10MB). 고개를 떨궈 얼굴이 안 보일 때는 생략할 수 있다 (reason 필요) |
| **reason** | microsleep (연속 눈 감김) · perclos (피로 누적) · half (반쯤 감은 눈 확인, 최근 4번 중 3번일 때만 확정) |
| **closed_sec** | 연속으로 눈을 감은 시간(초) |
| **perclos** | 최근 30초 눈 감김 비율 (0 ~ 1) |
| **eye_open_prob** | 앱(ML Kit)이 본 눈 뜸 확률 |
| **latitude · longitude** | 현재 위치. 졸음이 확정된 경고에만 저장한다 |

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

서버가 졸음이 아니라고 확인하면 `is_sleep` false · `stage` 0 · `event_id` null로 응답하고 사진은 바로 지운다.

| **응답 칸** | **설명** |
| --- | --- |
| **is_sleep** | 서버가 졸음으로 확정했는지. false면 취소 |
| **method** | ear (서버 EAR) · cnn (서버 CNN + EAR) · mlkit (서버가 확인하지 못해 폰 판단대로 확정) |
| **stage · status** | 경고 단계 0 ~ 3 · 정상 / 주의 / 휴식 권고 / 긴급 |
| **guidance · driver_voice** | 경고 기록에 남기는 안내 문장 · 앱이 기사에게 읽어 줄 음성 문장 |
| **voice_quiz** | 2단계일 때만 퀴즈 1문제, 아니면 null |
| **event_id** | 저장된 경고 번호. 취소면 null |
| **regulations** | 응답 시점에는 빈 목록. 규정 근거는 뒤에서 경고 기록의 report에 채워진다 |

| **코드** | **상황** |
| --- | --- |
| **400** | 이미지 파일만 올릴 수 있습니다 · 빈 파일입니다 · 사진이 필요합니다 (사진도 reason도 없음) |
| **413** | 사진이 너무 큽니다 (최대 10MB) |

### 💠 4-2. POST /quiz/answer

2단계 음성 퀴즈의 답을 채점한다. 앱은 폰이 알아들은 글자(answer_text)와 답하기까지 걸린 초(answer_sec)를 보낸다. 무응답이면 answer_text는 빈 글자, answer_sec는 null이다.

요청

```json
{ "quiz_id": "q_21f44f", "answer_text": "전혀 다른 말", "answer_sec": 2.5 }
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
  "message": "한 번 더 물어볼게요.",
  "no_response_event_id": null
}
```

| **결과** | **passed** | **next_quiz** | **stage_up** | **no_response_event_id** | **message** |
| --- | --- | --- | --- | --- | --- |
| **통과** | true | null | false | null | 확인했어요. (단계에 맞춘 안내) |
| **첫 번째 실패** | false | 새 문제 | false | null | 한 번 더 물어볼게요. |
| **두 번째 실패** | false | null | true | 새 경고 번호 | 응답이 없어 관리자에게 알렸어요. 안전한 곳에 정차해 주세요. |

- 두 번째 실패면 단계가 1 올라가고, 이유가 no_response인 경고가 새로 저장되어 관리자에게 긴급으로 보인다.
- 퀴즈를 통과해도 단계는 내려가지 않는다.
- 없는 퀴즈이거나 남의 퀴즈면 404 (없는 퀴즈입니다).

### 💠 4-3. POST /quiz/no-response-photo

퀴즈를 두 번째로 못 맞힌 순간 앱이 찍은 사진을, 4-2에서 받은 `no_response_event_id` 경고의 사진으로 바꾼다. 관리자가 '퀴즈가 끝난 뒤' 얼굴을 볼 수 있게 하려는 것이다. 사진이 오기 전에는 퀴즈를 내게 만든 2단계 경고의 사진을 보여 준다.

요청: `multipart/form-data` · `event_id` (경고 번호) · `file` (이미지, 4-1과 같은 규칙)

| **코드** | **상황** |
| --- | --- |
| **200** | `{ "success": true, "event_id": 3 }` |
| **404** | 없는 경고입니다 (남의 경고이거나 퀴즈 응답 없음 경고가 아님) |
| **409** | 이미 사진이 있습니다 (경고마다 한 번만) |

### 💠 4-4. POST /drive/ping

앱이 운행 중 30초마다 부른다 (사진 없음). 단계 · 연속 운전 시간 · 휴게 알림을 돌려주고, 1단계 자동 해제와 관리자의 조치완료도 이 응답의 `stage`로 앱에 전해진다.

요청 (본문은 없어도 된다)

```json
{ "perclos": 0.12 }
```

응답 200

```json
{ "stage": 0, "status": "정상", "drive_min": 0, "rest_due": false, "rest_message": "" }
```

- 연속 운전이 2시간이 되면 `rest_due`가 true가 되고 `rest_message`에 휴게 안내문이 온다.
- 안내 뒤 15분 안에 쉬지 않으면 이유가 rest_overdue인 경고를 1건 저장한다 (단계는 그대로).
- 토큰의 남은 시간이 6시간보다 적으면 응답에 `access_token`이 더해진다.

### 💠 4-5. GET /drive/state

앱을 껐다 켰을 때 이어 갈 운행이 있는지 알려 준다 (홈 화면의 [이어서 운행]).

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

| **칸** | **설명** |
| --- | --- |
| **active** | 이어서 운행할 것이 있는지. 2 · 3단계이거나, 휴식 중이거나, 마지막 ping이 5분 안이면 true |
| **resting · rest_left_sec** | [정차했어요] 뒤 쉬는 중인지 · 남은 휴식 초 (0이면 [운행 재개] 가능) |
| **summary · guidance** | 지금 단계를 만든 가장 최근 경고의 요약 · 안내 문장 |

### 💠 4-6. 운행 흐름 API

| **API** | **동작** | **응답 예** |
| --- | --- | --- |
| **POST /drive/start** | 운행 시작. 0 · 1단계만 0으로 되돌리고, 2 · 3단계와 10분 졸음 기록은 그대로 둔다 (다시 시작해서 경고를 끌 수 없게) | `{ "success": true, "message": "운행을 시작합니다", "stage": 0, "status": "정상" }` |
| **POST /drive/calibrate** | `file`로 정면 사진을 1장씩 보낸다. 5장이 모이면 이 사람의 눈 기준(EAR)을 계산하고 사진은 바로 지운다 | `{ "success": true, "count": 5, "needed": 5, "done": true, "ear_threshold": 0.203 }` |
| **POST /drive/rest** | [정차했어요]. 휴식 시작 시각을 서버 시계로 기록한다. 이미 쉬는 중이면 남은 시간만 돌려준다 (앱을 껐다 켜도 15분이 다시 시작되지 않음) | `{ "success": true, "message": "15분 쉬고 출발하세요", "rest_sec": 900, "started": "17:43" }` |
| **POST /drive/resume** | [운행 재개]. 휴식 시간을 확인해 2단계면 1단계로 내리고 그 경고를 '휴식완료'로 바꾼다. 3단계는 관리자만 풀 수 있다. 400 정차 기록이 없습니다 · 409 아직 휴식 시간이 지나지 않았습니다 | `{ "success": true, "stage": 1, "status": "주의", "message": "주의 단계로 다시 출발합니다" }` |
| **POST /drive/wake** | 3단계 [깨어 있어요] 응답을 그 경고 기록에 덧붙인다. 10초 안에 누르지 않으면 앱이 `pressed` false를 보낸다 (관리자 웹에 '응답 없음'). 요청 `{ "pressed": true, "sec": 3.2 }` | `{ "success": true, "event_id": 3, "pressed": true }` |

### 💠 4-7. POST /drive/end

[운행 종료]. 진행 중인 운행을 끝내고 오늘 운행 리포트를 바로 돌려준다. 2 · 3단계는 그대로 이어지지만, [정차했어요]를 누르고 15분이 지났으면 휴식을 먼저 인정한다. AI 문장은 뒤에서 만들고, 앱은 `report_id`로 `GET /drive/report/{report_id}`를 몇 초마다 불러 바꿔 끼운다.

응답 200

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
      { "time": "09:41", "stage": 3, "reason": "퀴즈 응답 없음", "event_id": 3 }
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

GET /drive/report/{report_id}의 응답은 `{ "done", "summary", "advice", "is_real" }`이고, AI 문장이 아직이면 done이 false다. 리포트는 10분 뒤 지워지고, 없거나 남의 리포트면 404.

---

## 5️⃣ 경고

### 💠 5-1. GET /events/my

내 경고 목록을 최신순으로 돌려준다 (앱 운행 기록 · 홈의 최근 경고). 아래는 한 건이다.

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
    "report": { "situation": "…", "stage_reason": "10분 안 졸음 횟수 기준 2단계", "recommended_action": "…" },
    "photo_url": "/events/2/photo",
    "latitude": 37.50123,
    "longitude": 127.03987,
    "created_at": "2026-11-24T08:43:17"
  }
]
```

- report의 전체 구조는 「DB 설계서」 5장과 같다.
- `photo_url`은 파일 주소가 아니라 사진을 내주는 API 주소다. 토큰을 붙여 불러야 열리고, 그 경고의 기사 본인 또는 관리자만 볼 수 있다 (아니면 404).

### 💠 5-2. PATCH /events/{event_id}/status

관리자가 경고 처리 상태를 바꾼다. `조치완료`를 보내면 그 기사의 3단계가 풀리고, 같은 기사의 아직 처리 안 된 경고도 함께 조치완료가 된다 (`resolved_ids`). 앱은 다음 ping에서 0단계를 받는다.

요청

```json
{ "status": "조치완료" }
```

응답 200

```json
{ "success": true, "id": 3, "status": "조치완료", "stage_reset": true, "resolved_ids": [1, 2] }
```

| **코드** | **상황** |
| --- | --- |
| **404** | 없는 경고입니다 |
| **422** | status가 미확인 · 확인 · 조치완료 · 휴식완료가 아님 |

`확인`은 관리자 웹이 경고 상세를 열 때 자동으로 보내는 '열어 봄' 표시라서, 경고가 아직 미확인일 때만 바뀐다.

---

## 6️⃣ 관리자

### 💠 6-1. GET /admin/events

관리자 웹의 경고 목록. 쿼리 `stage` (1 ~ 3)와 `status`로 거를 수 있고 최신순이다. 응답 한 건은 5-1의 칸에 아래 칸이 더해진다.

| **칸** | **설명** |
| --- | --- |
| **user_name · user_email** | 경고가 난 기사 |
| **user_phone · user_vehicle_no** | 관리자가 바로 연락하려고 붙인다. 개인정보라 관리자 API에서만 내려가고 기사용 /events/my에는 없다 |
| **address** | 카카오 도로명 주소. 변환에 실패하면 빈 글자이고, 관리자 웹은 좌표만 보여 준다 |
| **urgent** | 3단계이거나 이유가 no_response이면 true. 관리자 웹에서 빨간 줄로 보인다 |

### 💠 6-2. GET /admin/users

기사 목록. 경고 수와 마지막 경고 시각, 지금 주행 중인지를 함께 돌려준다. 아래는 한 건이다.

```json
[
  {
    "id": 2,
    "email": "driver2@example.com",
    "name": "홍길동",
    "role": "user",
    "phone": "010-1234-5678",
    "vehicle_no": "12가 3456",
    "event_count": 3,
    "last_event_at": "2026-11-24T08:43:17",
    "driving": true,
    "drive_min": 0
  }
]
```

`driving`은 마지막 `/drive/ping`이 2분 안이면 true이고, 이때 `drive_min`에 연속 운전 분이 들어간다.

### 💠 6-3. GET /admin/stats/stage · /admin/stats/hourly

관리자 홈의 통계. 단계별은 1 ~ 3단계 3개, 시간대별은 0 ~ 23시 24개를 돌려준다.

```json
[ { "stage": 1, "label": "주의", "count": 1 }, { "stage": 2, "label": "휴식 권고", "count": 1 }, { "stage": 3, "label": "긴급", "count": 1 } ]
```

```json
[ { "hour": 0, "count": 0 }, { "hour": 1, "count": 0 } ]
```

### 💠 6-4. POST /admin/signup/check · /admin/signup

관리자 웹의 [사번으로 가입하기] 화면이 쓴다. 로그인 없이 부르고, 서버에 등록된 관리자 사번만 관리자 계정을 만들 수 있다 (사번 1개에 계정 1개). 1단계에서 사번을 확인하고, 2단계에서 계정을 만든다.

```json
{ "employee_no": "12345678" }
```

```json
{ "employee_no": "12345678", "name": "새 관리자", "email": "newadmin@example.com", "password": "Admin2026!" }
```

응답은 1단계 200, 2단계 201로 `{ "success": true }`이다.

| **코드** | **상황** |
| --- | --- |
| **400** | 사번은 숫자 4 ~ 12자리로 입력해 주세요 · 등록되지 않은 사번이에요 |
| **409** | 이미 가입에 쓰인 사번이에요 · 이미 가입된 이메일이에요 |
| **429** | 사번을 10분 안에 5번 틀림 |
| **503** | 관리자 가입이 아직 열려 있지 않아요 (서버에 관리자 사번 목록이 없음) |

---

## 7️⃣ 규정 도우미 · 졸음쉼터 · 서버 상태

### 💠 7-1. POST /chat

규정 도우미. 질문과 관련된 규정을 찾아(RAG) 그 근거 안에서만 답한다. 질문은 1 ~ 500자이고 `history`(이전 대화, 선택)를 함께 보낼 수 있다. `GET /chat/hello`는 첫 인사말 `{ "message": "..." }`를 돌려준다.

요청

```json
{
  "message": "졸음쉼터가 뭐야?",
  "history": [ { "role": "bot", "text": "안녕하세요, 졸음 가드 규정 도우미예요." } ]
}
```

| **응답 칸** | **설명** |
| --- | --- |
| **answer** | 규정 근거 안에서 만든 답. AI를 쓰지 못하면 "규정 원문을 아래에 보여 드릴게요" 안내 |
| **sources** | 근거 규정 목록 (title · source · content · is_real) |
| **is_real** | AI가 만든 답이면 true |

### 💠 7-2. POST /rest-areas/road-distance

앱이 직선 거리로 고른 가까운 졸음쉼터(최대 8곳)와 내 위치를 보내면, 서버가 카카오모빌리티 길찾기로 실제 도로 거리와 시간을 돌려준다. 카카오 키는 서버에만 둔다.

요청

```json
{
  "lat": 37.5,
  "lng": 127.1,
  "destinations": [ { "key": "태인 졸음쉼터|35.7|127.0", "lat": 35.7, "lng": 127.0 } ]
}
```

- 응답은 `{ "available": true, "results": { key: { "distance_m", "duration_s" } } }`이다.
- 못 구한 쉼터는 results에 없고, 앱은 그 쉼터를 직선 거리로 보여 준다.
- 위도 -90 ~ 90, 경도 -180 ~ 180을 벗어나면 422.

### 💠 7-3. GET /health

서버 상태와 눈 판정 모델 상태. 로그인 없이 부를 수 있어 배포 뒤 서버가 살아 있는지 확인하는 데 쓴다.

| **칸** | **설명** |
| --- | --- |
| **status** | 서버가 살아 있으면 ok |
| **demo_mode** | 시연 모드 여부 (true면 시간 기준이 짧아진다) |
| **firebase_verify** | 기사 앱 구글 로그인도 id_token을 검증하는지 (관리자는 항상 검증) |
| **eye** | 눈 판정 방식 · CNN 모델 이름 · 모델이 읽혔는지 · 기준값. 모델이 안 읽혔으면 CNN 없이 EAR만으로 판정한다 |
| **judged** | 서버를 켠 뒤 판정 방식별 건수 (cnn · ear · mlkit) |
| **rag_ready** | 규정 검색 색인이 준비됐는지 |
