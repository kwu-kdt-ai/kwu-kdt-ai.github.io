---
id: 5d78f1a411a483ee9ffc81ad29ce4cf3
제목: '[Base 모델] XGBoost'
아이콘: 📁
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 7538f1a411a4826a90c0876085e43dde
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>핵심</b></span> 층(Level)별로 균형 잡힌 트리 생성 ⇒ LightGBM보다 무겁지만 예측 성능 안정적</p>
<hr/>
<p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 층(Level)별 균형을 유지하며 안정적인 성능 확보 ⇒ 탄탄한 뼈대 구축</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>의미</b></td><td><b>튜닝 방향성</b></td></tr><tr><td><b><code>learning_rate</code></b></td><td>학습 속도</td><td>낮게 설정 (LightGBM과 동일)</td></tr><tr><td><b><code>n_estimators</code></b></td><td>생성할 트리 개수</td><td>크게 설정 (LightGBM과 동일)</td></tr><tr><td><b><code>max_depth</code></b></td><td>트리의 최대 깊이</td><td>3~10 사이 탐색 (XGBoost 복잡도 핵심)</td></tr><tr><td><b><code>gamma</code></b></td><td>노드 분할에 필요한 최소 손실 감소량</td><td>값을 키워 불필요한 가지 분할 억제(Pruning).<br/>과적합이 심할 때 매우 효과적</td></tr><tr><td><b><code>min_child_weight</code></b></td><td>노드 분할을 위한 최소 가중치</td><td>값을 키워 보수적인(단순한) 분할 유도</td></tr><tr><td><b><code>scale_pos_weight</code></b></td><td>양성(Positive) 클래스 가중치</td><td>타겟 데이터가 불균형할 때 사용 (보통 음성 데이터 수 / 양성 데이터 수 비율로 설정)</td></tr><tr><td><b><code>subsample</code></b></td><td>데이터 샘플링 비율</td><td>다양성 확보를 위해 일부만 사용</td></tr><tr><td><b><code>colsample_bytree</code></b></td><td>피처(컬럼) 샘플링 비율</td><td>트리마다 다른 피처를 보게 하여 과적합 방지</td></tr><tr><td><b><code>alpha</code></b><b> / </b><b><code>lambda</code></b></td><td>L1 / L2 규제 강도</td><td>값을 키워 복잡한 트리에 페널티 부여</td></tr></tbody></table></div></div></div>
