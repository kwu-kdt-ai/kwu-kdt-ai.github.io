---
id: 84a8f1a411a482098a0d81f0e70dede4
제목: 따릉이 전체 Ridge, Lasso, ElasticNet 튜닝
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a480958334c7453156858b
순서: 320
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 기본 모델 대비 10% ~ 20% 향상</p>
<ul>
<li>규제 선형 모델(Ridge, Lasso, ElasticNet 등)의 수학적 계산 방식 ⇒ 피처 상태에 민감성을 가짐</li>
</ul>
<hr/>
<p><b>일반 대여 예측 (</b><b><code>general_rent_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.835</code> (Ridge 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.668 ~ 0.75</code></b><code>1</code> 사이</li>
</ul></div>
<p><b>새싹 대여 예측 (</b><b><code>sprout_rent_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.203</code> (Lasso 기준)</li>
<li><b>최종 목표 점수: </b><b><code>0.162 ~ 0.182</code></b> 사이</li>
</ul></div>
<p><b>일반 반납 예측 (</b><b><code>general_rtn_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.827</code> (Ridge 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.662 ~ 0.744</code></b> 사이</li>
</ul></div>
<p><b>새싹 반납 예측 (</b><b><code>sprout_rtn_cnt</code></b><b>)</b></p>
<div style="margin-left:1.5em"><ul>
<li><b>기본 점수:</b> 약 <code>0.198</code> (Lasso 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.158 ~ 0.178</code></b> 사이</li>
</ul></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>2026-07-15 10:00</b></span></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20회</li>
<li><b>Ridge: </b><code>alpha</code>: 0.01 ~ 100.0</li>
<li><b>Lasso: </b><code>alpha</code>: 0.001 ~ 100.0</li>
<li><b>ElasticNet: </b><code>alpha</code>: 0.001 ~ 100.0, <code>l1_ratio</code>: 0.1 ~ 0.9</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>Ridge</td><td>0.8338</td><td>5.2179</td><td>3.0007</td></tr><tr><td></td><td><b>Lasso</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.8037</b></span></td><td>5.3229</td><td>2.8723</td></tr><tr><td></td><td>ElasticNet</td><td>0.8040</td><td>5.3224</td><td>2.8734</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>Ridge</td><td>0.2075</td><td>0.4287</td><td>0.1608</td></tr><tr><td></td><td>Lasso</td><td>0.2026</td><td>0.4291</td><td>0.1323</td></tr><tr><td></td><td><b>ElasticNet</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.2026</b></span></td><td>0.4291</td><td>0.1323</td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td><b>Ridge</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.8267</b></span></td><td>5.2065</td><td>2.9903</td></tr><tr><td></td><td>Lasso</td><td>0.8033</td><td>5.3274</td><td>2.8833</td></tr><tr><td></td><td>ElasticNet</td><td>0.8076</td><td>5.3225</td><td>2.9016</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td>Ridge</td><td>0.2020</td><td>0.3731</td><td>0.1594</td></tr><tr><td></td><td><b>Lasso</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.1975</b></span></td><td>0.3731</td><td>0.1325</td></tr><tr><td></td><td>ElasticNet</td><td>0.1975</td><td>0.3732</td><td>0.1322</td></tr></tbody></table></div>
<hr/>
<p><span style="background:rgba(120,120,120,.12);"><b>2026-07-15 12:10</b></span></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20(총 80)</li>
<li><b>Ridge: </b><code>alpha</code>: 1e-5 ~ 1000.0</li>
<li><b>Lasso: </b><code>alpha</code>: 1e-5 ~ 1000.0</li>
<li><b>ElasticNet: </b><code>alpha</code>: 1e-5 ~ 1000.0, <code>l1_ratio</code>: 0.1 ~ 0.9</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>Ridge</td><td>0.8336</td><td>5.2198</td><td>3.0006</td></tr><tr><td></td><td><b>Lasso</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.8039</b></span></td><td>5.3224</td><td>2.8734</td></tr><tr><td></td><td>ElasticNet</td><td>0.8046</td><td>5.3214</td><td>2.8758</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>Ridge</td><td>0.2074</td><td>0.4287</td><td>0.1606</td></tr><tr><td></td><td>Lasso</td><td>0.2025</td><td>0.4290</td><td>0.1322</td></tr><tr><td></td><td><b>ElasticNet</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.2025</b></span></td><td>0.4289</td><td>0.1321</td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td>Ridge</td><td>0.8266</td><td>5.2071</td><td>2.9902</td></tr><tr><td></td><td><b>Lasso</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.8031</b></span></td><td>5.3276</td><td>2.8825</td></tr><tr><td></td><td>ElasticNet</td><td>0.8041</td><td>5.3261</td><td>2.8871</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td>Ridge</td><td>0.2019</td><td>0.3731</td><td>0.1593</td></tr><tr><td></td><td><b>Lasso</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.1974</b></span></td><td>0.3731</td><td>0.1321</td></tr><tr><td></td><td>ElasticNet</td><td>0.1974</td><td>0.3730</td><td>0.1326</td></tr></tbody></table></div></div></div>
<p>⇒ <b><code>sprout</code></b> 타깃에는 <code>alpha</code>: 1e-5 ~ 1000.0가 최적, <b><code>general</code></b> 타깃에는 <code>alpha</code>: 0.01 ~ 100.0가 최적</p>
