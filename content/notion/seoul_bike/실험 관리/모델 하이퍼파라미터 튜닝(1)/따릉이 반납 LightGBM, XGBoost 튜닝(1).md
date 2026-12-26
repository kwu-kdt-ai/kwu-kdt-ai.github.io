---
id: 05a8f1a411a483b3922e0103258e0948
제목: 따릉이 반납 LightGBM, XGBoost 튜닝(1)
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a480958334c7453156858b
순서: 210
형식: html
---

<h2><b>자전거 반납 LightGBM, XGBoost 튜닝</b></h2>
<ul>
<li><b>날짜:</b> 2026년 7월 14일</li>
<li><b>작성자:</b> 전지혜</li>
</ul>
<p><b>1. 목표</b></p>
<ul>
<li>기본 모델 대비 10% ~ 20% 성능 향상 (RMSLE 기준)</li>
</ul>
<p><b>2. 실험 환경</b></p>
<ul>
<li><b>탐색 횟수:</b> 모델당 5회 (총 20회 학습)</li>
<li><b>하이퍼파라미터 범위:</b>
<ul>
<li><code>n_estimators</code>: 100~300</li>
<li><code>learning_rate</code>: 0.01~0.1</li>
<li><code>max_depth</code>: 5~10</li>
</ul>
</li>
</ul>
<p><b>3. 실험 결과(MLflow 최적값)  </b>기준은 rmsle가 가장 낮은값</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/05a8f1a411a483b3922e0103258e0948_1f18f1a4.png"/></figure>
<div class="n-tw"><table class="n-table"><tbody><tr><td>타겟</td><td>모델</td><td>rmsle</td><td>mae</td><td>rmse</td></tr><tr><td>general_rtn_cnt</td><td>lgbm</td><td>0.60222171782853222</td><td><br/>2.0365314383675073</td><td><br/>3.5842608760778933</td></tr><tr><td>general_rtn_cnt</td><td>XGBoost</td><td>0.5603064851629401</td><td><br/>1.861562967300415</td><td><br/>3.276538772751774</td></tr><tr><td>sprout_rtn_cnt</td><td>lgbm</td><td>0.19051202241672033</td><td><br/>0.13241201255667062</td><td><br/>0.34523394815395253</td></tr><tr><td>sprout_rtn_cnt</td><td>XGBoost</td><td>0.19142887100629047</td><td><br/>0.13373902440071106</td><td><br/>0.34719296994436943</td></tr></tbody></table></div>
