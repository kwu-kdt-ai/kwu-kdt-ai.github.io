---
id: 8008f1a411a482d89cbc814b5c7231c7
제목: 시연 폰 상태별 ML Kit · 평소 자세 실험 기록 (11.09)
상위_페이지_id: 5758f1a411a483edb971017795de5808
데이터베이스_id: 8ae8f1a411a4820cbaf98715c50acea4
담당자:
- 김세호
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><h3>결과</h3>
<ul>
<li>실눈 0.4 미만 비율 a 100% · C 95.5% · T 2.4% ⇒ 사람마다 정반대 → 기준 0.4 유지 · 반쯤은 따로 확인</li>
<li>평소 자세 5분: 본 앱 경고 0 · 시험 앱 숙임 1 (계기판 3.6초)</li>
<li>fps 6.4 ~ 9.7 (폰이 데워지면 느려짐)</li>
</ul>
</div></div><h3>실험 설정</h3>
<ul>
<li>W&amp;B run: <code>a_states_1109</code> (group phone)</li>
<li>측정 1: 3명 × 5상태 (정면 뜸 · 실눈 · 감음 · 시선만 아래 · 숙이고 뜸) 각 10초</li>
<li>측정 2: 1명 · 평소 운전 자세 5분 (고개 돌림 · 내비 · 계기판)</li>
<li>파일: <code>eye_live_main.dart</code> (사람 · 상태 버튼) · <code>sleep_detector_api/tools/eye_replay.py states</code></li>
</ul>
<h3>알아낸 점</h3>
<ul>
<li>시선만 아래는 오경보 거의 없음 (0 ~ 1.2%) · 실눈은 기준값으로 해결 안 됨</li>
</ul>
<embed source="https://forge.coreweave.com/wandb/ccanna95168-kwangwoon-university/eye-kpi1/runs/eu10kj5o">
a_states_1109
</embed>
