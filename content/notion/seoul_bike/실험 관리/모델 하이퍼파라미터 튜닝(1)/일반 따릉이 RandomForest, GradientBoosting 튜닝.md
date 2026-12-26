---
id: 8358f1a411a483b1a3d701d537a79f29
제목: 일반 따릉이 RandomForest, GradientBoosting 튜닝
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a480958334c7453156858b
순서: 230
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 일반 자전거 모델의 성능 baseline 대비 10% 이상 향상</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타겟 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>베이스라인 (기본 점수) <br/>RMSLE 기준</b></td><td><b>목표치 (RMSLE)</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>RandomForest</td><td>0.5794</td><td>0.500 ~ 0.530</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.5712</b></span></td><td>0.500 ~ 0.530</td></tr><tr><td><b><code>general_rtn_cnt</code></b></td><td>RandomForest</td><td>0.5739</td><td>0.500 ~ 0.530</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.5681</b></span></td><td>0.500 ~ 0.530</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>모델 성능</b></span></p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타겟 (Target)</b></td><td><b>모델 (model)</b></td><td><b>RMSLE</b></td><td><b>RMSE</b></td><td><b>MAE</b></td></tr><tr><td><code>general_rent_cnt</code></td><td>RandomForest</td><td>0.5192</td><td>1.9806</td><td>1.2750</td></tr><tr><td></td><td>GradientBoosting</td><td>0.5250</td><td>1.9460</td><td>1.2881</td></tr><tr><td><code>general_rtn_cnt</code></td><td>RandomForest</td><td>0.5028</td><td>1.8691</td><td>1.2090</td></tr><tr><td></td><td>GradientBoosting</td><td>0.5037</td><td>1.8290</td><td>1.214</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>하이퍼파라미터 최적화 설정</b></span></p>
<ul>
<li><b>탐색(</b><b><code>n_trials</code></b><b>)</b>: 20회</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>모델 (Model)</b></td><td><b>하이퍼파라미터 (Hyperparameters)</b></td></tr><tr><td><b>RandomForest</b></td><td><b>• </b>나무의 개수(<b><code>n_estimators</code></b>): 100~300<br/><b>• </b>나무의 최대 깊이(<b><code>max_depth</code></b>): 5~20<br/><b>• </b>분할 최소 데이터 수(<b><code>min_samples_split</code></b>): 2~10<br/><b>• </b>말단 노드 최소 데이터 수(<b><code>min_samples_leaf</code></b>): 1~5</td></tr><tr><td><b>GradientBoosting</b></td><td><b>• </b>학습 단계 개수(<b><code>_estimators</code></b>): 100~300<br/><b>• </b>학습률(<b><code>learning_rate</code></b>): 0.01~0.1(log)<br/><b>• </b>나무의 최대 깊이(<b><code>max_depth</code></b>): 3~8<br/><b>• </b>데이터 샘플링 비율(<b><code>subsample</code></b>): 0.8~1.0 ⇒ 0.7~1.0</td></tr></tbody></table></div></div></div>
