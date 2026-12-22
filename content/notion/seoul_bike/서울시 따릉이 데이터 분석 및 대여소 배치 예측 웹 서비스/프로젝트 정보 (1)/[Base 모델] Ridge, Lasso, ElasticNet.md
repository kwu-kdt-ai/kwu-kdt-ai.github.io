---
id: 8118f1a411a48294a8590185f32e1a72
제목: '[Base 모델] Ridge, Lasso, ElasticNet'
아이콘: 📁
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 7538f1a411a4826a90c0876085e43dde
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>핵심</b></span> 트리 모델과 전혀 다른 원리 ⇒ 앙상블에서 예측의 다양성 증가</p>
<hr/>
<p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 트리 모델과 다른 방식으로 예측</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>의미 (역할)</b></td><td><b>실전 튜닝 방향</b></td></tr><tr><td><b><code>alpha</code></b></td><td>규제(정규화) 강도</td><td>값을 키워 회귀 계수들을 0에 가깝게 억제</td></tr><tr><td><b><code>l1_ratio</code></b></td><td>L1과 L2 규제 혼합 비율</td><td>(ElasticNet 전용) 최적의 규제 조합 탐색</td></tr><tr><td><b><code>max_iter</code></b></td><td>학습 최대 반복 횟수</td><td>학습이 수렴하지 않는다는 경고(Convergence Warning) 뜰 때 값을 늘려줌</td></tr><tr><td><b><code>tol</code></b></td><td>학습 종료를 위한 허용 오차</td><td>값 증가시 학습 속도가 빨라지나 정밀도 하락(시간 단축이 필요할 때 조정)</td></tr></tbody></table></div></div></div>
<p></p>
