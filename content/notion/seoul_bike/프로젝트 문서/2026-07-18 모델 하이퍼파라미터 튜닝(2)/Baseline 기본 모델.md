---
id: 3a38f1a411a48053b919c1b9de56602d
제목: Baseline 기본 모델
아이콘: 📁
상위_페이지_id: 3a18f1a411a480e4879ed39c35b9172d
순서: 50
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><h2>일반 자전거 대여</h2>
<p><b><span style="background:rgba(120,120,120,.12);">타깃(target)</span></b><b> general_rent_cnt</b></p>
<p><b><span style="background:rgba(120,120,120,.12);">평균</span></b> 0.566345</p>
<div class="n-tw"><table class="n-table"><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td style="color:#d44c47;"><b>XGBoost</b></td><td style="color:#d44c47;"><b>0.512570</b></td></tr><tr><td>LightGBM</td><td>0.513185</td></tr><tr><td>GradientBoosting</td><td>0.513778</td></tr><tr><td>RandomForest</td><td>0.525359</td></tr><tr><td>ElasticNet</td><td>0.606238</td></tr><tr><td>LinearRegression</td><td>0.616537</td></tr><tr><td>Ridge</td><td>0.616542</td></tr><tr><td>Lasso</td><td>0.626548</td></tr></table></div><hr/>
<h2>일반 자전거 반납</h2>
<p><b><span style="background:rgba(120,120,120,.12);">타깃(target)</span></b><b> general_rtn_cnt</b></p>
<p><b><span style="background:rgba(120,120,120,.12);">평균</span></b> 0.536535</p>
<div class="n-tw"><table class="n-table"><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td style="color:#d44c47;"><b>LightGBM</b></td><td style="color:#d44c47;"><b>0.482881</b></td></tr><tr><td>GradientBoosting</td><td>0.484950</td></tr><tr><td>XGBoost</td><td>0.486508</td></tr><tr><td>RandomForest</td><td>0.495397</td></tr><tr><td>ElasticNet</td><td>0.579038</td></tr><tr><td>LinearRegression</td><td>0.583560</td></tr><tr><td>Ridge</td><td>0.583563</td></tr><tr><td>Lasso</td><td>0.596312</td></tr></table></div><hr/>
<h2>새싹 자전거 대여</h2>
<p><b><span style="background:rgba(120,120,120,.12);">타깃(target)</span></b><b> sprout_rent_cnt</b></p>
<p><b><span style="background:rgba(120,120,120,.12);">평균</span></b> 0.197701</p>
<div class="n-tw"><table class="n-table"><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td><b>XGBoost</b></td><td><b>0.191813</b></td></tr><tr><td>LightGBM</td><td>0.192204</td></tr><tr><td>GradientBoosting</td><td>0.192220</td></tr><tr><td>RandomForest</td><td>0.194509</td></tr><tr><td>Ridge</td><td>0.195365</td></tr><tr><td>LinearRegression</td><td>0.195365</td></tr><tr><td>ElasticNet</td><td>0.208492</td></tr><tr><td>Lasso</td><td>0.211639</td></tr></table></div><hr/>
<h2>새싹 자전거 반납</h2>
<p><b><span style="background:rgba(120,120,120,.12);">타깃(target)</span></b><b> sprout_rtn_cnt</b></p>
<p><b><span style="background:rgba(120,120,120,.12);">평균</span></b> 0.197439</p>
<div class="n-tw"><table class="n-table"><tr><td><b>모델 (Model)</b></td><td><b>rmsle</b></td></tr><tr><td style="color:#d44c47;"><b>GradientBoosting</b></td><td style="color:#d44c47;"><b>0.193404</b></td></tr><tr><td>LightGBM</td><td>0.193523</td></tr><tr><td>XGBoost</td><td>0.194018</td></tr><tr><td>RandomForest</td><td>0.194191</td></tr><tr><td>Ridge</td><td>0.196627</td></tr><tr><td>LinearRegression</td><td>0.196627</td></tr><tr><td>ElasticNet</td><td>0.204533</td></tr><tr><td>Lasso</td><td>0.206596</td></tr></table></div></div></div>
