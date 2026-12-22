---
id: ae88f1a411a48233821a01002b7b9aee
제목: '[Base 모델] LightGBM'
아이콘: 📁
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 7538f1a411a4826a90c0876085e43dde
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<ul>
<li>LightGBM = 중심(Leaf-wise)으로 트리를 깊게 뻗어나가는 성질
<p>⇒ <span style="background:rgba(120,120,120,.12);"><b>핵심</b></span> 과적합(Overfitting) 제어 파라미터 튜닝</p>
</li>
</ul>
<hr/>
<p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 잎(Leaf)이 깊어지는 성질 억제 및 과적합 방지 ⇒ 복잡도 제어</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>의미</b></td><td><b>튜닝 방향성</b></td></tr><tr><td><b><code>learning_rate</code></b></td><td>학습 속도</td><td>낮게 설정 (보통 0.01 ~ 0.1)</td></tr><tr><td><b><code>n_estimators</code></b></td><td>생성할 트리 개수</td><td>크게 설정 (<code>learning_rate</code>와 반비례)</td></tr><tr><td><b><code>num_leaves</code></b></td><td>최대 잎의 개수</td><td>낮춰서 과적합 방지 (LightGBM 복잡도 핵심)</td></tr><tr><td><b><code>max_depth</code></b></td><td>트리의 깊이 제한</td><td>얕게 설정 (<code>num_leaves</code>와 함께 억제)</td></tr><tr><td><b><code>min_child_samples</code></b></td><td>잎 노드에 필요한 최소 데이터 수</td><td>값을 키워 특정 노드에 소수의 데이터만 남는 것 방지 (<code>num_leaves</code>와 같이 튜닝)</td></tr><tr><td><b><code>subsample</code></b></td><td>데이터 샘플링 비율</td><td>1보다 작게 설정하여 앙상블 다양성 확보</td></tr><tr><td><b><code>colsample_bytree</code></b></td><td>피처(컬럼) 샘플링 비율</td><td>1보다 작게 설정하여 과적합 억제</td></tr><tr><td><b><code>reg_alpha</code></b><b>/</b><b><code>lambda</code></b></td><td>L1 / L2 규제 강도</td><td>값을 키워 모델 가중치 축소<br/><br/></td></tr></tbody></table></div></div></div>
