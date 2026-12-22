---
id: 81e8f1a411a4828081ea818cf0b6e284
제목: 이메일 인증 · 구글 SMTP
아이콘: 💛
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1230
형식: html
---

<p><b>슬라이드 제목</b>: 이메일 인증 · 구글 SMTP 보안 구조</p>
<p><b>발표 한 문장 (초안)</b>: "유료인 SES · SendGrid 대신 무료 구글 SMTP 를 쓰되, 앱이 아니라 우리 서버가 중간에서 메일을 보내고 계정은 서버 안에만 두어 보안과 안정성을 높였습니다."</p>
<p><b>문제 → 해결</b></p>
<ul>
<li>SES · SendGrid 는 유료 · 한도가 걸려 있음 → 무료 구글 SMTP 를 쓰되, 그대로 쓰면 약한 보안 · 안정성을 우리 서버가 중간에서 보강</li>
<li>인증번호를 화면에 그대로 보여 줌 (시연용) → 서버가 구글 SMTP 로 진짜 메일 발송</li>
<li>앱에 구글 계정을 넣으면 앱 파일을 풀어 털림 → 스팸 악용 → 구글이 계정 정지 → 앱 → 서버 → 구글 구조 (계정 · 앱 비밀번호는 서버 <code>.env</code> 에만)</li>
<li>로그인 없이 부르는 API 가 스팸 발사대가 될 수 있음 → 같은 주소 1분 간격 · 1시간 5번 · 서버 하루 100통 (개인 구글 계정 한도 500통 앞에서 멈춤)</li>
<li>안정성: 구글 정지를 막는 횟수 제한 · 메일 서버 오류는 503 + 횟수 환불 + 받지 못한 번호 폐기 · 동시 200명이 몰려도 한도에서 정확히 멈춤 · 시험 158개 통과</li>
<li>관리자 웹 가입 · 이메일 변경이 모의 서버에만 있음 → 진짜 서버에 구현 (화면은 그대로)</li>
</ul>
<p><b>원인 → 결과 (시험으로 발견 · 고침)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>증상</th><th>원인</th><th>해결</th></tr></thead><tbody><tr><td>틀린 앱 비밀번호면 로그에 원인 안내가 안 나옴 (<code>SMTPServerDisconnected</code>)</td><td>구글이 첫 로그인 실패 뒤 연결을 끊어 두 번째 로그인 방법 시도가 다른 오류가 됨 (가짜 SMTP 시험은 통과했었음)</td><td>로그인 방법을 PLAIN 하나로 고정 → '구글 로그인 거절 (535)' 안내</td></tr><tr><td>하루 한도 뒤 두드리면 경고 로그가 요청마다 찍힘 (5000번 → 4900줄)</td><td>한도 경고를 요청마다 출력</td><td>10분에 한 번만 → 5000번에 1줄</td></tr><tr><td>인증번호가 예측 가능한 난수</td><td>시연용 코드 그대로</td><td><code>secrets</code> 로 교체</td></tr></tbody></table></div>
<p><b>알아낸 점 · 깨달은 점</b></p>
<ul>
<li>가짜 SMTP 시험만으로는 못 찾는 것이 있음: 구글이 실제로 보이는 동작(틀린 비밀번호 뒤 연결 끊기)은 진짜로 붙어 봐야 나옴</li>
<li>보안은 '비밀을 안 두는 것'이 먼저, '남용을 막는 것'이 다음 (앱에 계정 없음 → 서버 <code>.env</code> → 횟수 제한)</li>
<li>팀장 지적 (11/19): Railway 에서는 모든 접속이 같은 주소로 보여 관리자 가입 사번 잠금이 한 명 때문에 모두 걸림 → <code>X-Real-IP</code> 로 구분 (Railway 에서만 켜짐)</li>
<li>주의: Railway 요금제는 Trial 이라 (11/23 대시보드 확인 · 11/19 에 Hobby 로 적은 것은 틀렸음) SMTP 포트(465 · 587)가 막혀 있을 가능성 (커뮤니티 보고 · 공식 문서로 확인 못 함 · 배포 서버에서 직접 못 해 봄) → 시연은 PC 서버, 배포 때 메일 끄기 · Gmail API · Pro 중 결정</li>
</ul>
<p><b>숫자</b></p>
<ul>
<li>시험 158개 항목 전부 통과 (단위 · 엔드포인트 · 임시 DB · 진짜 구글)</li>
<li>진짜 구글: 메일 5통 전부 수락(250) · 한 통 평균 2.57초 (연결 + 암호화 + 로그인 + 전송) · TLS 1.3 · 인증서 검증 · 주소가 다르면 연결 거절</li>
<li>동시 200명이 몰려도 정확히 50통에서 멈춤 · 5000번 두드려도 기록 100개 · 경고 로그 1줄</li>
<li>저장소 파일 402개 · git 커밋 414개 검사 → 앱 비밀번호 0건 · 앱 · 관리자 웹 화면 코드에 <code>smtp</code> 글자 0개</li>
</ul>
<p><b>파일</b></p>
<ul>
<li><code>sleep_detector_api/services/mail_service.py</code> (메일 발송 · 횟수 제한)</li>
<li><code>sleep_detector_api/routers/user.py</code> (<code>/users/email/send</code> · 이메일 변경) · <code>routers/admin.py</code> (관리자 가입)</li>
<li><code>sleep_detector_api/config.py</code> (<code>SMTP_*</code> · <code>MAIL_*</code> · <code>ADMIN_EMPLOYEE_NOS</code> · <code>TRUST_X_REAL_IP</code>) · <code>tools/send_test_mail.py</code></li>
</ul>
<p><b>캡처 (완료 · 저장 위치 </b><b><code>발표/캡처/</code></b><b>)</b></p>
<ul>
<li>현재 화면 7장 (11/23 촬영 · 현재 디자인 · 16:9 3840×2160) — 아래 '캡처 이미지' 에 올라가 있음
<ul>
<li>관리자 가입 → <code>SMTP_관리자가입_사번확인_11-23_16x9.png</code> · <code>SMTP_관리자가입_완료_11-23_16x9.png</code> (mock 서버 가짜 값 · 메일은 보내지 않음)</li>
<li>이메일 변경 → <code>SMTP_이메일변경_입력_11-23_16x9.png</code> (mock) · <code>SMTP_이메일변경_인증번호발송_11-23_16x9.png</code> (진짜 메일 1통)</li>
<li>API 문서 → <code>SMTP_API문서_관리자가입_11-23_16x9.png</code> · <code>SMTP_API문서_가입이메일인증_11-23_16x9.png</code> · <code>SMTP_API문서_이메일변경_11-23_16x9.png</code> (진짜 라우터 기준)</li>
<li>인증번호발송 · API 문서 4장: 진짜 라우터 + 임시 SQLite 서버 · 진짜 구글 SMTP 로 메일 1통 발송 · 받는 곳은 전용 계정의 +demo 별칭이고 화면에서는 가림</li>
</ul>
</li>
<li>11/19 촬영본 (<code>SMTP_관리자가입_*.jpg</code> · <code>SMTP_이메일변경_*.jpg</code> · <code>SMTP_API문서_*.jpg</code>) 은 옛 로고 · 800px 폭이라 노션에서 내리고 위 현재 화면으로 교체함 (로컬 파일은 그대로 둠)</li>
<li>받은 인증 메일 (Gmail 화면) → <code>SMTP_인증메일_수신.png</code> · 잘못된 주소 반송 → <code>SMTP_잘못된주소_반송.png</code> — 11/19 촬영본이라 옛 화면 (노션에는 받은 메일 1장만 있음)</li>
<li>아직 새로 못 찍은 것: 받은 메일 (Gmail 화면 — Gmail 에 로그인해야 해서 직접 캡처 필요 · 보낸 사람 주소가 보이므로 슬라이드에 넣을 때 가리기)</li>
<li>앱 회원가입 화면에서 진짜 메일을 받는 캡처는 아직 없음</li>
</ul>
<p><b>캡처 이미지 — 현재 화면 (2026-11-23 · 현재 디자인 · 16:9 3840×2160 · 아래 3장은 mock 서버 가짜 값 · 메일은 보내지 않음)</b></p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_1.png"/><figcaption class="n-cap">관리자 가입 — 사번 확인 통과 · 이름 · 이메일 · 비밀번호 입력 (새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_2.png"/><figcaption class="n-cap">가입 완료 — 로그인 화면의 '가입이 완료됐어요' 안내 (새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_3.png"/><figcaption class="n-cap">내 정보 → 이메일 변경 — 새 이메일 · 지금 비밀번호 입력, 아직 인증번호 받기 전 (새 화면)</figcaption></figure>
<p><b>아래 4장: 진짜 라우터 + 임시 SQLite 서버 · 진짜 구글 메일 1통 발송 (받는 주소는 화면에서 가림 · 2026-11-23)</b></p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_4.png"/><figcaption class="n-cap">이메일 변경 — '인증번호를 보냈어요' (진짜 메일 · 인증번호 칸 · 남은 시간 · 모의 서버 문구 없음 · 새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_5.png"/><figcaption class="n-cap">API 문서 — POST /admin/signup (관리자 가입 2단계 · 새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_6.png"/><figcaption class="n-cap">API 문서 — POST /users/email/send (이메일 인증번호 받기 · .env 에 SMTP 값이 있으면 진짜 메일만 · 새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_7.png"/><figcaption class="n-cap">API 문서 — POST /users/me/email/request (이메일 변경 1단계 · 새 화면)</figcaption></figure>
<p><b>캡처 이미지 — 받은 메일 (옛 화면 · 2026-11-19 촬영 · 아직 새로 못 찍음 · 보낸 사람 주소가 보이니 슬라이드에 넣을 때 가리기)</b></p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_8.png"/><figcaption class="n-cap">받은 인증 메일 (시험 도구가 보낸 예시 번호)</figcaption></figure>
<p><b>근거 · 시험 자료</b></p>
<ul>
<li>시험 7종 · 결과 · 발견한 문제 상세 → 작업 정리 페이지 <a class="n-link" href="#sleep_detector/n/41d2b2db6c8781ad99abd68de75e6040">Untitled</a> 의 탭 [SMTP] 시험 · 결과 (시험 결과 txt · 스크립트 zip 첨부)</li>
<li>예상 질문은 「발표 예상 질문 - D파트」 의 ⑥ 이메일 인증 · SMTP 예상 질문</li>
<li>발표 메모: <code>발표/발표메모_2026-11-19.md</code></li>
</ul>
<p><b>보강 (2026-11-23) — main 병합 · 시험 숫자 정리 · 요금제 정정</b></p>
<ul>
<li>병합 상태: 11/19 커밋 셋이 모두 origin/main 에 들어감 — <code>18946e4</code> (메일 · 가입 · 이메일 변경) · <code>da3c315</code> (X-Real-IP 사번 잠금) · <code>f668d2c</code> (로그인 PLAIN 고정 · 한도 로그) → 팀장 <code>828b700</code> (11/22) · 위 '<code>da3c315</code> · <code>f668d2c</code> 는 아직 병합 전' 은 해소</li>
<li>시험 숫자 정리: 위 '진짜 구글 메일 5통 · 평균 2.57초' 는 발송 시험 (G4) 만의 숫자 · 종단 흐름 (앱 가입 1통 + 관리자 이메일 변경 1통) 까지 합치면 진짜 메일 7통을 구글이 모두 수락 (250) · 틀린 앱 비밀번호 로그인 1회는 따로 · 원본: <code>발표/SMTP_시험자료/시험결과_2026-11-19.txt</code></li>
<li>요금제 정정: Railway 는 Hobby 가 아니라 Trial (11/23 대시보드 확인) → SMTP 포트 (587 · 465) 가 막혀 있을 가능성은 그대로 (공식 문서로 최종 확인 안 함 · 배포 서버에서 직접 못 해 봄)</li>
<li>배포 서버는 아직 11/04 판 → <code>/users/email/*</code> · <code>/admin/signup</code> 이 404 (11/20 확인) · <code>SMTP_USER</code> · <code>SMTP_PASSWORD</code> · <code>ADMIN_EMPLOYEE_NOS</code> 변수도 없음 → 지금 배포 서버에서는 메일 · 관리자 가입이 동작하지 않음 · 시연은 PC 서버 (점검 상세: ⑤ 의 '보강 (2026-11-23)')</li>
<li>남은 일: 앱 회원가입 화면에서 진짜 메일을 받는 캡처 (11/23 현재 없음) · Railway 배포 때 메일을 끌지 · Gmail API (HTTPS) 로 바꿀지 · Pro 로 올릴지 결정 + Variables 입력 (앱 비밀번호는 내가 직접) + 재배포하면 경고 사진이 사라짐 · 발표 슬라이드 ⑥ 반영</li>
<li>비밀값 재검사 (11/23): 앱 비밀번호가 저장소에 들어갔는지 다시 확인 — 커밋 이력 430개 · 작업 폴더 파일 495개 (.env · venv · 빌드 폴더 제외) 에서 0건 (값은 출력하지 않고 건수만 봄 · 위 11/19 숫자 '파일 402개 · 커밋 414개' 는 그때 기준이라 세는 범위가 다름)</li>
</ul>
