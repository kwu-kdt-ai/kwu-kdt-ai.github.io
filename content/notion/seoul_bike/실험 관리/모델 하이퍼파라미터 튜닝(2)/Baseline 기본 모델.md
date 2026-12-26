---
id: 8488f1a411a4826a8ea78192f0a0b3fe
제목: Baseline 기본 모델
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a4800b85bafde3d2f2d707
순서: 240
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h2>일반 자전거 대여</h2>
<p><span style="background:rgba(120,120,120,.12);"><b>타깃(target)</b></span><b> general_rent_cnt</b></p>
<p><span style="background:rgba(120,120,120,.12);"><b>평균</b></span> 0.566345</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td><b>XGBoost</b></td><td><b>0.512570</b></td></tr><tr><td>LightGBM</td><td>0.513185</td></tr><tr><td>GradientBoosting</td><td>0.513778</td></tr><tr><td>RandomForest</td><td>0.525359</td></tr><tr><td>ElasticNet</td><td>0.606238</td></tr><tr><td>LinearRegression</td><td>0.616537</td></tr><tr><td>Ridge</td><td>0.616542</td></tr><tr><td>Lasso</td><td>0.626548</td></tr></tbody></table></div>
<hr/>
<h2>일반 자전거 반납</h2>
<p><span style="background:rgba(120,120,120,.12);"><b>타깃(target)</b></span><b> general_rtn_cnt</b></p>
<p><span style="background:rgba(120,120,120,.12);"><b>평균</b></span> 0.536535</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td><b>LightGBM</b></td><td><b>0.482881</b></td></tr><tr><td>GradientBoosting</td><td>0.484950</td></tr><tr><td>XGBoost</td><td>0.486508</td></tr><tr><td>RandomForest</td><td>0.495397</td></tr><tr><td>ElasticNet</td><td>0.579038</td></tr><tr><td>LinearRegression</td><td>0.583560</td></tr><tr><td>Ridge</td><td>0.583563</td></tr><tr><td>Lasso</td><td>0.596312</td></tr></tbody></table></div>
<hr/>
<h2>새싹 자전거 대여</h2>
<p><span style="background:rgba(120,120,120,.12);"><b>타깃(target)</b></span><b> sprout_rent_cnt</b></p>
<p><span style="background:rgba(120,120,120,.12);"><b>평균</b></span> 0.197701</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td><b>XGBoost</b></td><td><b>0.191813</b></td></tr><tr><td>LightGBM</td><td>0.192204</td></tr><tr><td>GradientBoosting</td><td>0.192220</td></tr><tr><td>RandomForest</td><td>0.194509</td></tr><tr><td>Ridge</td><td>0.195365</td></tr><tr><td>LinearRegression</td><td>0.195365</td></tr><tr><td>ElasticNet</td><td>0.208492</td></tr><tr><td>Lasso</td><td>0.211639</td></tr></tbody></table></div>
<hr/>
<h2>새싹 자전거 반납</h2>
<p><span style="background:rgba(120,120,120,.12);"><b>타깃(target)</b></span><b> sprout_rtn_cnt</b></p>
<p><span style="background:rgba(120,120,120,.12);"><b>평균</b></span> 0.197439</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td><b>GradientBoosting</b></td><td><b>0.193404</b></td></tr><tr><td>LightGBM</td><td>0.193523</td></tr><tr><td>XGBoost</td><td>0.194018</td></tr><tr><td>RandomForest</td><td>0.194191</td></tr><tr><td>Ridge</td><td>0.196627</td></tr><tr><td>LinearRegression</td><td>0.196627</td></tr><tr><td>ElasticNet</td><td>0.204533</td></tr><tr><td>Lasso</td><td>0.206596</td></tr></tbody></table></div></div></div>
