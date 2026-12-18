---
id: 3618f1a411a48231a07481c4436145d9
제목: KPI (1) 앱 기준 0.4 실험 기록 (11.03)
상위_페이지_id: 5758f1a411a483edb971017795de5808
데이터베이스_id: 8ae8f1a411a4820cbaf98715c50acea4
담당자:
- 김세호
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><h3>결과</h3>
<ul>
<li>앱 ML Kit 기준 0.25 → <b>0.4</b> : 반쯤 포함 균형 정확도 87.5 → 88.8% · 놓침 25.0 → 22.4%</li>
<li>완전히 감은 눈 놓침 0 · 뜬 눈 오탐 0 그대로</li>
</ul>
</div></div><h3>실험 설정</h3>
<ul>
<li>W&amp;B run: <code>a_kpi1_1103_final</code> (group kpi1)</li>
<li>10.29 실험과 같은 518장 · 앱 기준만 0.4</li>
<li>근거: 5명 개인 기준 (정면 5장 중간값 × 0.5) 이 모두 상한 0.4 → 하나로 통일</li>
</ul>
<h3>알아낸 점</h3>
<ul>
<li>ML Kit 확률은 0.99 / 0.01 양 끝에 몰림 ⇒ 앱 개인 기준 효과 없음</li>
<li>대가: 고개 돌림 오탐 0 → 1/20 (서버가 취소)</li>
</ul>
<embed source="https://forge.coreweave.com/wandb/ccanna95168-kwangwoon-university/eye-kpi1/runs/s1alcuxb">
a_kpi1_1103_final
</embed>
