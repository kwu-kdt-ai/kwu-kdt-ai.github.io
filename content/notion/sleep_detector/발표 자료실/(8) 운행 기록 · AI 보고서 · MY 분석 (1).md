---
id: 0d38f1a411a483b7a0db818c0a0e9d4e
제목: (8) 운행 기록 · AI 보고서 · MY 분석 (1)
아이콘: 💜
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1520
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📊</div><div class="n-cb">
<h3>운행 기록 · AI 보고서 · MY 분석 구성</h3>
<ul>
<li><b>파일</b> · <code>lib/screens/history_screen.dart</code> (운행 기록) · <code>lib/screens/event_detail_screen.dart</code> (AI 보고서) · <code>lib/widgets/month_report.dart</code> (MY 이번 달 운행 분석)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>화면</b></th><th><b>구성</b></th></tr></thead><tbody><tr><th><b>운행 기록</b></th><td>  • 노랑 카드 [졸음 경고 n건 · 지난달 대비]<br/>  • 단계별 캐릭터 + 건수 · 비율<br/>  • 달력 (경고 발생일 표시)<br/>  • 단계 필터<br/>  • 날짜별 타임라인</td></tr><tr><th><b>AI 보고서</b></th><td>  • 해당 단계 색 카드 · 운행 회차<br/>  • 사진 · 실제 주소 (geocoding)<br/>  • AI 분석 (상황 · 단계 판정 이유 · 관련 법규 ⇒ 법령 원문 보기)<br/>  • 기사 대처</td></tr><tr><th><b>MY</b></th><td>  • 월 선택<br/>  • 운행 · 주의 · 휴식 권고 · 긴급 건수<br/>  • 졸음이 잦은 시간대 막대그래프<br/>  • 이번 달 정리</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🔧</div><div class="n-cb">
<h3>문제 ⇒ 해결</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>문제</b></th><th><b>해결</b></th></tr></thead><tbody><tr><th><b>AI 리포트 표시 지연</b></th><td>템플릿을 먼저 표시하고 AI 문장은 이후 교체 (11/18)</td></tr><tr><th><b>[위치]만 표시</b></th><td>실제 주소로 표시 (11/19)</td></tr><tr><th><b>기사에게 불필요한 괄호 설명</b> ([단계는 올리지 않고 …] · [(모의)])</th><td>제거 (11/19)</td></tr></tbody></table></div>
<ul>
<li><b>투명성</b> · MY [이번 달 정리]는 앱 규칙 기반 문장 (AI 생성 아님)</li>
</ul></div></div>
<hr/>
<h3>캡처</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0d38f1a411a483b7a0db818c0a0e9d4e_1.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0d38f1a411a483b7a0db818c0a0e9d4e_2.png"/></figure>
