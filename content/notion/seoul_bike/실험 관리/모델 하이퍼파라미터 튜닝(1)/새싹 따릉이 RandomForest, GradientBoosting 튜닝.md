---
id: a138f1a411a48260938b01db217cd3ad
제목: 새싹 따릉이 RandomForest, GradientBoosting 튜닝
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a480958334c7453156858b
순서: 230
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span> 새싹 자전거 모델의 성능 baseline 대비 10% 이상 향상</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타겟 (Target)</b></td><td><b>모델 (Model)</b></td><td><b>베이스라인 (기본 점수) <br/>RMSLE 기준</b></td><td><b> 목표 (RMSLE)</b></td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>RandomForest</td><td>0.0993</td><td>0.090 ~ 0.095</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.0987</b></span></td><td>0.090 ~ 0.095</td></tr><tr><td><b><code>sprout_rtn_cnt</code></b></td><td>RandomForest</td><td>0.0988</td><td>0.090 ~ 0.095</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><span style="background:rgba(212,76,71,.13);"><b>0.0987</b></span></td><td>0.090 ~ 0.095</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>모델 성능</b></span></p>
<p><a class="n-page" href="#seoul_bike/n/77c8f1a411a482a7bc4181a4c88178cd">[새싹 따릉이] 모델 점수 비교</a></p></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(212,76,71,.13);"><b>하이퍼파라미터 최적화 설정</b></span></p>
<ul>
<li><b>탐색(</b><b><code>n_trials</code></b><b>)</b>: 20회</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>모델 (Model)</b></td><td><b>하이퍼파라미터 (Hyperparameters)</b></td></tr><tr><td><b>RandomForest</b></td><td><b>• </b>나무의 개수(<b><code>n_estimators</code></b>): 50<br/><b>• </b>나무의 최대 깊이(<b><code>max_depth</code></b>): 10<br/><b>• </b>분할 최소 데이터 수(<b><code>min_samples_split</code></b>): 2~5<br/><b>• </b>말단 노드 최소 데이터 수(<b><code>min_samples_leaf</code></b>): 1~3</td></tr><tr><td><b>GradientBoosting</b></td><td><b>• </b>학습 단계 개수(<b><code>_estimators</code></b>): 50~150<br/><b>• </b>학습률(<b><code>learning_rate</code></b>): 0.01~0.1(log)<br/><b>• </b>나무의 최대 깊이(<b><code>max_depth</code></b>): 3~7<br/><b>• </b>분할 최소 데이터 수(<b><code>min_samples_split</code></b>): 2~5<br/><b>• </b>말단 노드 최소 데이터 수(<b><code>min_samples_leaf</code></b>): 1~3<br/><b>• </b>데이터 샘플링 비율(<b><code>subsample</code></b>): 0.7~1.0</td></tr></tbody></table></div></div></div>
