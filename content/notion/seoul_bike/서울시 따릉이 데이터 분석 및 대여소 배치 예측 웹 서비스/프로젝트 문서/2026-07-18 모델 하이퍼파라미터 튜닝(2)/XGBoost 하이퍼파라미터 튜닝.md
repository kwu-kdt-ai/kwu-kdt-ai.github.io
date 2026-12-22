---
id: 3a18f1a411a48036be98f9fd5763af7f
제목: XGBoost 하이퍼파라미터 튜닝
아이콘: 📁
상위_페이지_id: 3a18f1a411a480e4879ed39c35b9172d
순서: 190
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3><span style="background:rgba(120,120,120,.12);"><b>Run Name</b></span><b> </b><b><code>XGBoost_{target}</code></b></h3>
<p><span style="background:rgba(212,76,71,.13);"><b>목적</b></span> 기본</p>
<ul>
<li>특별한 제약 없이 가장 일반적인 튜닝 범위</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>탐색 범위</b></td></tr><tr><td><b><code>n_trials</code></b></td><td>50</td></tr><tr><td><b><code>n_estimators</code></b></td><td>100 ~ 500</td></tr><tr><td><b><code>learning_rate</code></b></td><td>0.01 ~ 0.1</td></tr><tr><td><b><code>max_depth</code></b></td><td>5 ~ 12</td></tr><tr><td><b><code>min_child_weight</code></b></td><td>1 ~ 10</td></tr><tr><td><b><code>subsample</code></b></td><td>0.6 ~ 1.0</td></tr><tr><td><b><code>colsample_bytree</code></b></td><td>0.6 ~ 1.0</td></tr><tr><td><b><code>tree_method</code></b></td><td>hist (고정)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>0.5059</td><td>3.0459</td><td>1.7464</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>0.1907</td><td>0.3846</td><td>0.1102</td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td>0.4809</td><td>2.8843</td><td>1.6510</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td>0.1931</td><td>0.3388</td><td>0.1147</td></tr></tbody></table></div>
<hr/>
<h3><span style="background:rgba(120,120,120,.12);"><b>Run Name</b></span><b> </b><b><code>XGBoost_{target}_2</code></b></h3>
<p><span style="background:rgba(212,76,71,.13);"><b>목적</b></span> 안정성 중심</p>
<ul>
<li>트리의 깊이 얕게 제한 ⇒ 과적합 방지</li>
<li>트리 개수 증가 ⇒ 안정적, 보편적 패턴 찾기</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>탐색 범위</b></td></tr><tr><td><b><code>n_trials</code></b></td><td>50</td></tr><tr><td><b><code>n_estimators</code></b></td><td>400 ~ 800</td></tr><tr><td><b><code>learning_rate</code></b></td><td>0.01 ~ 0.1</td></tr><tr><td><b><code>max_depth</code></b></td><td>4 ~ 7</td></tr><tr><td><b><code>min_child_weight</code></b></td><td>1 ~ 5</td></tr><tr><td><b><code>subsample</code></b></td><td>0.7 ~ 1.0</td></tr><tr><td><b><code>colsample_bytree</code></b></td><td>0.7 ~ 1.0</td></tr><tr><td><b><code>tree_method</code></b></td><td>hist (고정)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>0.5062</td><td>3.0443</td><td>1.7451</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>0.1910</td><td>0.3853</td><td>0.1097</td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td>0.4822</td><td>2.8688</td><td>1.6475</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td>0.1933</td><td>0.3394</td><td>0.1148</td></tr></tbody></table></div>
<hr/>
<h3><span style="background:rgba(120,120,120,.12);"><b>Run Name</b></span><b> </b><b><code>XGBoost_{target}_3</code></b></h3>
<p><span style="background:rgba(212,76,71,.13);"><b>목적</b></span> 밸런스</p>
<ul>
<li>가장 무난하게 높은 성능을 낼 확률이 높은 구간</li>
<li>성능과 학습 시간의 밸런스를 맞춤</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>탐색 범위</b></td></tr><tr><td><b><code>n_trials</code></b></td><td>50</td></tr><tr><td><b><code>n_estimators</code></b></td><td>200 ~ 500</td></tr><tr><td><b><code>learning_rate</code></b></td><td>0.005 ~ 0.05</td></tr><tr><td><b><code>max_depth</code></b></td><td>8 ~ 11</td></tr><tr><td><b><code>min_child_weight</code></b></td><td>3 ~ 10</td></tr><tr><td><b><code>subsample</code></b></td><td>0.6 ~ 0.9</td></tr><tr><td><b><code>colsample_bytree</code></b></td><td>0.6 ~ 0.9</td></tr><tr><td><b><code>tree_method</code></b></td><td>hist (고정)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>0.5050</td><td>3.0423</td><td>1.7433</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>0.1908</td><td>0.3840</td><td>0.1101</td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td>0.4780</td><td>2.8418</td><td>1.6375</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td>0.1932</td><td>0.3379</td><td>0.1151</td></tr></tbody></table></div></div></div>
<p></p>
