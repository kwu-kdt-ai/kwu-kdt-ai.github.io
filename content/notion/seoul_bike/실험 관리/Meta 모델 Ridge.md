---
id: 43e8f1a411a48083ba6dfaa13e678ec4
제목: Meta 모델 Ridge
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
순서: 430
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>핵심</b></span> 무조건 단순화</p>
<hr/>
<p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> Base 모델들의 결과를 모아 최종 판단</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>의미</b></td><td><b>튜닝 방향성</b></td></tr><tr><td><b><code>alpha</code></b></td><td>메타 모델의 규제 강도</td><td>특정 Base 모델의 예측값에 가중치가 쏠리지 않도록 조절 (보통 조금 크게 잡음)</td></tr><tr><td><b><code>positive</code></b></td><td>가중치를 양수로만 제한할지 여부</td><td><code>True</code> ⇒  Base 모델들의 기여도(가중치)가 음수로 튀는 것 제어 ⇒ 안정적이고 직관적인 앙상블 결과 도출 가능</td></tr></tbody></table></div></div></div>
<p>⇒ Baseline 기본 모델 쓰는 것으로 확정</p>
