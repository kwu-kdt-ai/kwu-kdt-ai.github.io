---
id: 4ae8f1a411a4834eae4401a9e0f2c5f3
제목: 따릉이 대여 LightGBM, XGBoost 튜닝
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a480958334c7453156858b
순서: 200
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 기본 모델 대비 10% ~ 20% 향상</p>
<hr/>
<p><b>일반 대여 예측 (</b><b><code>general_rent_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.61</code> (LightGBM 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.50 ~ 0.55</code></b> 사이</li>
</ul></div>
<p><b>새싹 대여 예측 (</b><b><code>sprout_rent_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.19</code> (LightGBM 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.13 ~ 0.15</code></b> 사이</li>
</ul></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>2026-07-14 14:11</b></span></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20(모델 1개당 20번씩 탐색하여, 총 80번(20회 × 4개 모델)의 학습)</li>
<li><b>LightGBM: </b><code>num_leaves</code>: 31~128, <code>max_depth</code>: 5~15</li>
<li><b>XGBoost: </b><code>max_depth</code>: 5~10, <code>tree_method='hist'</code></li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4ae8f1a411a4834eae4401a9e0f2c5f3_11c8f1a4.png"/></figure>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td><b>LGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.5862</b></span></td><td>3.3349</td><td>1.9272</td></tr><tr><td></td><td>XGBoost</td><td>0.5933</td><td>3.4216</td><td>1.9612</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td><b>LGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.1951</b></span></td><td>0.4017</td><td>0.1334</td></tr><tr><td></td><td>XGBoost</td><td>0.1954</td><td>0.4017</td><td>0.1338</td></tr></tbody></table></div>
<hr/>
<p><span style="background:rgba(120,120,120,.12);"><b>2026-07-14 14:47</b></span></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20(모델 1개당 20번씩 탐색하여, 총 80번(20회 × 4개 모델)의 학습)</li>
<li><b>LightGBM: </b><code>num_leaves</code>: 31~128, <code>max_depth</code>: 5~15</li>
<li><b>XGBoost: </b><code>max_depth</code>: 5~10, <code>tree_method='hist'</code></li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4ae8f1a411a4834eae4401a9e0f2c5f3_e4e8f1a4.png"/></figure>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td><b>LightGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.5879</b></span></td><td>3.3684</td><td>1.9385</td></tr><tr><td></td><td>XGBoost</td><td>0.5958</td><td>3.3557</td><td>1.9474</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td><b>LightGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.1948</b></span></td><td>0.4011</td><td>0.1333</td></tr><tr><td></td><td>XGBoost</td><td>0.1953</td><td>0.4028</td><td>0.1346</td></tr></tbody></table></div>
<hr/>
<p><span style="background:rgba(120,120,120,.12);"><b>2026-07-15 12:10</b></span></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 50(모델 1개당 20번씩 탐색하여, 총 200번(50회 × 4개 모델)의 학습)</li>
<li><b>LightGBM: </b><code>num_leaves</code>: 31~128, <code>max_depth</code>: 5~15</li>
<li><b>XGBoost: </b><code>max_depth</code>: 5~10, <code>tree_method='hist'</code></li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4ae8f1a411a4834eae4401a9e0f2c5f3_36a8f1a4.png"/></figure>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td><b>LightGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.5822</b></span></td><td>3.3151</td><td>1.9125</td></tr><tr><td></td><td>XGBoost</td><td>0.5943</td><td>3.4523</td><td>1.9750</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td><b>LightGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.1946</b></span></td><td>0.4008</td><td>0.1316</td></tr><tr><td></td><td>XGBoost</td><td>0.1955</td><td>0.4033</td><td>0.1339</td></tr></tbody></table></div></div></div>
