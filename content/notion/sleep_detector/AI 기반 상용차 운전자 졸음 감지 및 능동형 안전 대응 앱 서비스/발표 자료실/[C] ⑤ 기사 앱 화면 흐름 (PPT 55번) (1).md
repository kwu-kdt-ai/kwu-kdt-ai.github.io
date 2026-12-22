---
id: 4e98f1a411a48390aaae01d0ac092e76
제목: '[C] ⑤ 기사 앱 화면 흐름 (PPT 55번) (1)'
아이콘: 💜
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1100
형식: html
---

<ul>
<li>시작 (splash_screen.dart) → 로그인 (login_screen.dart) → 홈 (home_screen.dart) → [운행 시작] → 권한 안내 (처음 한 번만) → 눈 기준 측정 (calibration_screen.dart) → 운행 (drive_screen.dart)</li>
<li>1단계 주의: 경고 화면 없음 · 알람 + 음성 한 문장 · 운행 화면 카드 노랑</li>
<li>2단계 휴식 권고: 경고 화면 없음 · 카드 주황 + 알람 + 음성 → 음성 퀴즈 (필수) → [쉼터 안내] · [정차했어요] → 확인 창 → 휴식 15분 (rest_screen.dart) → [운행 재개]</li>
<li>3단계 위험: 경고 화면 (warning_screen.dart) · 30초마다 알람 + 정차 음성 · [깨어 있어요] 10초 · 관리자 [조치완료] 전까지 못 나감</li>
<li>[운행 종료] → 오늘 운행 리포트 (drive_report_screen.dart) → 줄마다 AI 보고서 (event_detail_screen.dart)</li>
<li>아래 탭 5개: 홈 · 운행 기록 · 졸음쉼터 · 규정 도우미 · MY</li>
</ul>
<h2>11/17 → 11/19 이름 바뀐 것</h2>
<ul>
<li>≡ 메뉴 → MY 탭 (내 정보 · 이번 달 운행 분석 · 사용 가이드 · 로그아웃)</li>
<li>1 · 2단계 경고 화면 → 없앰 (운행 화면 하나로)</li>
<li>경고 기록 상세 → AI 보고서</li>
</ul>
<h2>캡처 (Claude)</h2>
<p>[스플래시] [로그인]   → 회원가입은 나중에.. 찍을게용..</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4e98f1a411a48390aaae01d0ac092e76_1.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4e98f1a411a48390aaae01d0ac092e76_2.png"/></figure>
<p></p>
<p></p>
<p></p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4e98f1a411a48390aaae01d0ac092e76_3.png"/></figure>
<p></p>
<p></p>
<p></p>
<p></p>
<p></p>
<p>[my에서 리포트].. [운행기록]리포트 나중에… </p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4e98f1a411a48390aaae01d0ac092e76_4.png"/></figure>
<p>[사용가이드]</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4e98f1a411a48390aaae01d0ac092e76_5.png"/></figure>
