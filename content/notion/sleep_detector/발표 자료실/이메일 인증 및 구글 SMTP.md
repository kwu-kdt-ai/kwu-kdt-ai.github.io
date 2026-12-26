---
id: 81e8f1a411a4828081ea818cf0b6e284
제목: 이메일 인증 및 구글 SMTP
아이콘: 💛
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1580
형식: html
---

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_7.png"/><figcaption class="n-cap">API 문서 — POST /users/me/email/request (이메일 변경 1단계, 새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_6.png"/><figcaption class="n-cap">API 문서 — POST /users/email/send (이메일 인증번호 받기, .env 에 SMTP 값이 있으면 진짜 메일만, 새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_5.png"/><figcaption class="n-cap">API 문서 — POST /admin/signup (관리자 가입 2단계, 새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_4.png"/><figcaption class="n-cap">이메일 변경 — '인증번호를 보냈어요' (진짜 메일, 인증번호 칸, 남은 시간, 모의 서버 문구 없음, 새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_3.png"/><figcaption class="n-cap">내 정보 ⇒ 이메일 변경 — 새 이메일과 지금 비밀번호 입력, 아직 인증번호 받기 전 (새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_2.png"/><figcaption class="n-cap">가입 완료 — 로그인 화면의 '가입이 완료됐어요' 안내 (새 화면)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_1.png"/><figcaption class="n-cap">관리자 가입 — 사번 확인 통과, 이름, 이메일, 비밀번호 입력 (새 화면)</figcaption></figure>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>이메일 인증 및 구글 SMTP 보안 구조 요약</h3>
<ul>
<li><b>슬라이드 제목</b>: 이메일 인증 및 구글 SMTP 보안 구조</li>
<li><b>발표 한 문장 (초안)</b>: [유료인 SES, SendGrid 대신 무료 구글 SMTP를 쓰되, 앱이 아니라 우리 서버가 중간에서 메일을 보내고 계정은 서버 안에만 두어 보안과 안정성을 높였습니다.]</li>
<li>시험 158개 항목 전부 통과, 실제 구글 메일 수락 (250), 앱 비밀번호 유출 0건</li>
</ul>
<pre class="mermaid">flowchart LR
    A["앱 및 관리자 웹&lt;br/&gt;(계정 정보 없음)"] --&gt; B["자체 서버&lt;br/&gt;계정과 앱 비밀번호는 .env에만"]
    B --&gt; C{"횟수 제한&lt;br/&gt;주소당 1분, 1시간 5회&lt;br/&gt;서버 하루 100통"}
    C --&gt;|"통과"| D["구글 SMTP&lt;br/&gt;TLS 1.3, PLAIN 로그인"]
    C --&gt;|"초과"| E["발송 차단"]
    D --&gt; F["사용자 메일함"]
    D -.-&gt;|"메일 서버 오류"| G["503 + 횟수 환불&lt;br/&gt;+ 미수신 번호 폐기"]

    classDef client fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    classDef server fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef ok fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef stop fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    class A client
    class B,C server
    class D,F ok
    class E,G stop</pre></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>문제 ⇒ 해결</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>문제</b></th><th><b>해결</b></th></tr></thead><tbody><tr><th><b>SES, SendGrid는 유료 및 한도 존재</b></th><td>무료 구글 SMTP 사용, 단독 사용 시 취약한 보안 및 안정성을 자체 서버가 중간에서 보강</td></tr><tr><th><b>인증번호를 화면에 그대로 표시 (시연용)</b></th><td>서버가 구글 SMTP로 실제 메일 발송</td></tr><tr><th><b>앱에 구글 계정 포함 시 앱 파일 분해로 계정 유출 ⇒ 스팸 악용 ⇒ 구글 계정 정지</b></th><td>앱 ⇒ 서버 ⇒ 구글 구조 (계정과 앱 비밀번호는 서버 <code>.env</code>에만 보관)</td></tr><tr><th><b>로그인 없이 호출하는 API가 스팸 발송 경로로 악용될 위험</b></th><td>같은 주소 1분 간격, 1시간 5회, 서버 하루 100통 (개인 구글 계정 한도 500통 이전에 중단)</td></tr><tr><th><b>안정성</b></th><td>  • 구글 정지를 막는 횟수 제한<br/>  • 메일 서버 오류 시 503 + 횟수 환불 + 미수신 번호 폐기<br/>  • 동시 200명 요청에도 한도에서 정확히 중단<br/>  • 시험 158개 통과</td></tr><tr><th><b>관리자 웹 가입과 이메일 변경이 모의 서버에만 존재</b></th><td>실제 서버에 구현 (화면은 변경 없음)</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>원인 ⇒ 결과 (시험으로 발견 및 수정)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>증상</b></th><th><b>원인</b></th><th><b>해결</b></th></tr></thead><tbody><tr><th><b>잘못된 앱 비밀번호일 때 로그에 원인 안내 누락</b> (<code>SMTPServerDisconnected</code>)</th><td>구글이 첫 로그인 실패 후 연결을 끊어 두 번째 로그인 방식 시도가 다른 오류로 변환 (모의 SMTP 시험은 통과했었음)</td><td>로그인 방식을 PLAIN 하나로 고정 ⇒ [구글 로그인 거절 (535)] 안내</td></tr><tr><th><b>하루 한도 초과 후 반복 요청 시 요청마다 경고 로그 출력</b> (5000회 ⇒ 4900줄)</th><td>한도 경고를 요청마다 출력</td><td>10분에 1회만 출력 ⇒ 5000회에 1줄</td></tr><tr><th><b>예측 가능한 인증번호 난수</b></th><td>시연용 코드 그대로 사용</td><td><code>secrets</code>로 교체</td></tr></tbody></table></div>
<h4>발견 사항</h4>
<ul>
<li>모의 SMTP 시험만으로는 찾을 수 없는 문제 존재, 구글의 실제 동작 (잘못된 비밀번호 후 연결 끊기)은 실제 연결로만 확인 가능</li>
<li>보안은 [비밀을 두지 않는 것]이 우선, [남용 방지]가 그다음 (앱에 계정 없음 ⇒ 서버 <code>.env</code> ⇒ 횟수 제한)</li>
<li><b>박은비 지적 (11/19)</b>
<ul>
<li>Railway에서는 모든 접속이 같은 주소로 표시되어 관리자 가입 사번 잠금이 한 명 때문에 전원에게 적용</li>
<li>⇒ <code>X-Real-IP</code>로 구분 (Railway에서만 활성화)</li>
</ul>
</li>
<li><b>주의</b>
<ul>
<li>Railway 요금제가 Trial이라 (11/23 대시보드 확인, 11/19 Hobby로 기재한 것은 오류) SMTP 포트 (465, 587) 차단 가능성 (커뮤니티 보고, 공식 문서 미확인, 배포 서버 직접 시험 불가)</li>
<li>⇒ 시연은 PC 서버</li>
<li>배포 시 메일 끄기, Gmail API, Pro 중 결정</li>
</ul>
</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>수치 및 파일</h3>
<h4>1️⃣ 수치</h4>
<ul>
<li>시험 158개 항목 전부 통과 (단위, 엔드포인트, 임시 DB, 실제 구글)</li>
<li><b>실제 구글</b>
<ul>
<li>메일 5통 전부 수락 (250)</li>
<li>한 통 평균 2.57초 (연결 + 암호화 + 로그인 + 전송)</li>
<li>TLS 1.3</li>
<li>인증서 검증</li>
<li>주소가 다르면 연결 거절</li>
</ul>
</li>
<li>동시 200명 요청에도 정확히 50통에서 중단</li>
<li>5000회 반복 요청에도 기록 100개 및 경고 로그 1줄</li>
<li>저장소 파일 402개, git 커밋 414개 검사
<ul>
<li>앱 비밀번호 0건</li>
<li>앱 및 관리자 웹 화면 코드에 <code>smtp</code> 문자열 0개</li>
</ul>
</li>
</ul>
<h4>2️⃣ 파일</h4>
<ul>
<li><code>sleep_detector_api/services/mail_service.py</code> (메일 발송 및 횟수 제한)</li>
<li><code>sleep_detector_api/routers/user.py</code> (<code>/users/email/send</code>, 이메일 변경)</li>
<li><code>routers/admin.py</code> (관리자 가입)</li>
<li><code>sleep_detector_api/config.py</code> (<code>SMTP_*</code>, <code>MAIL_*</code>, <code>ADMIN_EMPLOYEE_NOS</code>, <code>TRUST_X_REAL_IP</code>)</li>
<li><code>tools/send_test_mail.py</code></li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>캡처 (완료, 저장 위치 <code>발표/캡처/</code>)</h3>
<h4>1️⃣ 현재 화면 7장 (11/23 촬영, 현재 디자인, 16:9 3840×2160, 하단 [캡처 이미지]에 수록)</h4>
<ul>
<li><b>관리자 가입</b> (mock 서버 모의 값, 메일 미발송)
<ul>
<li><code>SMTP_관리자가입_사번확인_11-23_16x9.png</code></li>
<li><code>SMTP_관리자가입_완료_11-23_16x9.png</code></li>
</ul>
</li>
<li><b>이메일 변경</b>
<ul>
<li><code>SMTP_이메일변경_입력_11-23_16x9.png</code> (mock)</li>
<li><code>SMTP_이메일변경_인증번호발송_11-23_16x9.png</code> (실제 메일 1통)</li>
</ul>
</li>
<li><b>API 문서</b> (실제 라우터 기준)
<ul>
<li><code>SMTP_API문서_관리자가입_11-23_16x9.png</code></li>
<li><code>SMTP_API문서_가입이메일인증_11-23_16x9.png</code></li>
<li><code>SMTP_API문서_이메일변경_11-23_16x9.png</code></li>
</ul>
</li>
<li>인증번호 발송과 API 문서 4장
<ul>
<li>실제 라우터 + 임시 SQLite 서버</li>
<li>실제 구글 SMTP로 메일 1통 발송</li>
<li>수신 주소는 전용 계정의 +demo 별칭이며 화면에서 가림</li>
</ul>
</li>
</ul>
<h4>2️⃣ 이전 촬영본 및 미촬영</h4>
<ul>
<li>11/19 촬영본은 이전 로고와 800px 폭이라 노션에서 내리고 위 현재 화면으로 교체 (로컬 파일은 보존)
<ul>
<li><code>SMTP_관리자가입_*.jpg</code></li>
<li><code>SMTP_이메일변경_*.jpg</code></li>
<li><code>SMTP_API문서_*.jpg</code></li>
</ul>
</li>
<li>11/19 촬영본이라 이전 화면 (노션에는 받은 메일 1장만 수록)
<ul>
<li>받은 인증 메일 (Gmail 화면) ⇒ <code>SMTP_인증메일_수신.png</code></li>
<li>잘못된 주소 반송 ⇒ <code>SMTP_잘못된주소_반송.png</code></li>
</ul>
</li>
<li><b>미촬영</b>: 받은 메일 (Gmail 화면)
<ul>
<li>Gmail 로그인이 필요해 직접 캡처 필요</li>
<li>보낸 사람 주소가 보이므로 슬라이드 삽입 시 가림 처리</li>
</ul>
</li>
<li>앱 회원가입 화면에서 실제 메일을 받는 캡처는 아직 없음</li>
</ul></div></div>
<h3>캡처 이미지: 현재 화면 (2026-11-23, 현재 디자인, 16:9 3840×2160)</h3>
<ul>
<li>아래 3장 = mock 서버 모의 값, 메일 미발송</li>
<li>아래 4장 = 실제 라우터 + 임시 SQLite 서버, 실제 구글 메일 1통 발송 (수신 주소는 화면에서 가림, 2026-11-23)</li>
</ul>
<h3>캡처 이미지: 받은 메일 (이전 화면, 2026-11-19 촬영)</h3>
<ul>
<li>미재촬영, 보낸 사람 주소가 보이므로 슬라이드 삽입 시 가림 처리</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/81e8f1a411a4828081ea818cf0b6e284_8.png"/><figcaption class="n-cap">받은 인증 메일 (시험 도구가 보낸 예시 번호)</figcaption></figure>
<hr/>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>근거 및 시험 자료</h3>
<ul>
<li>시험 7종, 결과, 발견한 문제 상세 ⇒ 작업 정리 페이지 <a class="n-link" href="#sleep_detector/n/41d2b2db6c8781ad99abd68de75e6040">Untitled</a>의 탭 SMTP 시험 및 결과 (시험 결과 txt 및 스크립트 zip 첨부)</li>
<li>「발표 예상 질문 - 권덕윤 파트」의 6️⃣ 이메일 인증 및 SMTP 예상 질문</li>
<li>발표 메모: <code>발표/발표메모_2026-11-19.md</code></li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>보강 (2026-11-23): main 병합, 시험 수치 정리, 요금제 정정</h3>
<ul>
<li>11/19 커밋 3개 모두 origin/main에 반영
<ul>
<li><code>18946e4</code> (메일, 가입, 이메일 변경)</li>
<li><code>da3c315</code> (X-Real-IP 사번 잠금)</li>
<li><code>f668d2c</code> (로그인 PLAIN 고정 및 한도 로그)</li>
<li>⇒ 박은비 <code>828b700</code> (11/22), 기존 [<code>da3c315</code>, <code>f668d2c</code>는 병합 전] 상태 해소</li>
</ul>
</li>
<li>위 [실제 구글 메일 5통, 평균 2.57초]는 발송 시험 (G4)만의 수치
<ul>
<li>종단 흐름 (앱 가입 1통 + 관리자 이메일 변경 1통)까지 합치면 실제 메일 7통 모두 구글 수락 (250)</li>
<li>잘못된 앱 비밀번호 로그인 1회는 별도</li>
<li>원본 <code>발표/SMTP_시험자료/시험결과_2026-11-19.txt</code></li>
</ul>
</li>
<li>Railway는 Hobby가 아닌 Trial (11/23 대시보드 확인) ⇒ SMTP 포트 (587, 465) 차단 가능성은 유지 (공식 문서 최종 확인 미실시, 배포 서버 직접 시험 불가)</li>
<li>배포 서버는 아직 11/04판
<ul>
<li><code>/users/email/*</code>, <code>/admin/signup</code> 404 (11/20 확인)</li>
<li><code>SMTP_USER</code>, <code>SMTP_PASSWORD</code>, <code>ADMIN_EMPLOYEE_NOS</code> 변수 없음</li>
<li>⇒ 현재 배포 서버에서는 메일 및 관리자 가입 미동작, 시연은 PC 서버 (점검 상세: [개인정보 보호 및 서버 배포]의 [보강, 2026-11-23])</li>
</ul>
</li>
<li><b>남은 일</b>
<ul>
<li>앱 회원가입 화면에서 실제 메일 수신 캡처 (11/23 현재 없음)</li>
<li>Railway 배포 시
<ul>
<li>메일 끄기, Gmail API (HTTPS) 전환, Pro 업그레이드 중 결정</li>
<li>Variables 입력 (앱 비밀번호는 권덕윤 직접 입력)</li>
<li>재배포 시 경고 사진 소실</li>
</ul>
</li>
<li>발표 슬라이드 6️⃣ 반영</li>
</ul>
</li>
<li>앱 비밀번호의 저장소 포함 여부 재확인 (11/23)
<ul>
<li>커밋 이력 430개 및 작업 폴더 파일 495개 (.env, venv, 빌드 폴더 제외)에서 0건</li>
<li>값은 출력하지 않고 건수만 확인</li>
<li>위 11/19 수치 [파일 402개, 커밋 414개]는 당시 기준이라 집계 범위가 다름</li>
</ul>
</li>
</ul></div></div>
