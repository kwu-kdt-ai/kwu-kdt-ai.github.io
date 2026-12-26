---
id: 5df8f1a411a4834083348124d78a7bdd
제목: 따릉이 반납 LightGBM, XGBoost 튜닝(2)
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a480958334c7453156858b
순서: 280
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 기본 모델 대비 10% ~ 20% 향상</p>
<hr/>
<p><b>일반 반납 예측 (</b><b><code>general_rtn_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.61</code> (XGBoost 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.50 ~ 0.55</code></b> 사이</li>
</ul></div>
<p><b>새싹 반 예측 (</b><b><code>sprout_rtn_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.19</code> (XGBoost 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.13 ~ 0.15</code></b> 사이</li>
</ul></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>2026-07-15 10:00</b></span></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20(모델 1개당 20번씩 탐색하여, 총 80번(20회 × 4개 모델)의 학습)</li>
<li><b>LightGBM/XGBoost</b>
<ul>
<li><code>n_estimators</code>: 100~300</li>
<li><code>learning_rate</code>: 0.01~0.1</li>
<li><code>max_depth</code>: 5~10</li>
<li><code>tree_method='hist'</code></li>
</ul>
</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td>LGBM</td><td>0.5851</td><td>3.3895</td><td>1.9558</td></tr><tr><td></td><td><b>XGBoost</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.5485</b></span></td><td>3.1387</td><td>1.7886</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td><b>LGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.1905</b></span></td><td>0.3452</td><td>0.1324</td></tr><tr><td></td><td>XGBoost</td><td>0.1915</td><td>0.3485</td><td>0.1340</td></tr></tbody></table></div>
<hr/>
<p><span style="background:rgba(120,120,120,.12);"><b>2026-07-15 11:00</b></span></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20(모델 1개당 20번씩 탐색하여, 총 80번(20회 × 4개 모델)의 학습)</li>
<li><b>LightGBM/XGBoost</b>
<ul>
<li><code>n_estimators</code>: 100~300</li>
<li><code>learning_rate</code>: 0.01~0.1</li>
<li><code>max_depth</code>: 5~10</li>
<li><code>tree_method='hist'</code></li>
</ul>
</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td>LightGBM</td><td>0.6013</td><td>3.5726</td><td>2.0333</td></tr><tr><td></td><td><b>XGBoost</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.5518</b></span></td><td>3.1655</td><td>1.8057</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td><b>LightGBM</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.1905</b></span></td><td>0.3459</td><td>0.1305</td></tr><tr><td></td><td>XGBoost</td><td>0.1913</td><td>0.3487</td><td>0.1315</td></tr></tbody></table></div></div></div>
