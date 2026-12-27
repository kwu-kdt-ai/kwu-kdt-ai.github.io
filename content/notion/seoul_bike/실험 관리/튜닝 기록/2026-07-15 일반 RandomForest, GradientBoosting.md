---
id: 8358f1a411a483b1a3d701d537a79f29
제목: 일반 RandomForest, GradientBoosting
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
데이터베이스_id: 4428f1a411a4817a80e8000bfd4bb672
날짜: '2026-07-15'
담당자:
- 박은비
형식: html
---

<p><span style="background:rgba(120,120,120,.12);">⚠ 07.16 누수 수정 전 점수 (2차 튜닝 및 최종 결과와 직접 비교 불가)</span></p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>목표</b> 일반 자전거 모델 성능을 베이스라인 대비 10% 이상 향상</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>모델</th><th>베이스라인 RMSLE</th><th>목표 RMSLE</th></tr></thead><tbody><tr><td><code>general_rent_cnt</code></td><td>RandomForest</td><td>0.5794</td><td>0.500 ~ 0.530</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><b>0.5712</b></td><td>0.500 ~ 0.530</td></tr><tr><td><code>general_rtn_cnt</code></td><td>RandomForest</td><td>0.5739</td><td>0.500 ~ 0.530</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><b>0.5681</b></td><td>0.500 ~ 0.530</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>모델 성능</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>모델</th><th>RMSLE</th><th>RMSE</th><th>MAE</th></tr></thead><tbody><tr><td><code>general_rent_cnt</code></td><td><b>RandomForest</b></td><td><b>0.5192</b></td><td>1.9806</td><td>1.2750</td></tr><tr><td></td><td>GradientBoosting</td><td>0.5250</td><td>1.9460</td><td>1.2881</td></tr><tr><td><code>general_rtn_cnt</code></td><td><b>RandomForest</b></td><td><b>0.5028</b></td><td>1.8691</td><td>1.2090</td></tr><tr><td></td><td>GradientBoosting</td><td>0.5037</td><td>1.8290</td><td>1.2140</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>하이퍼파라미터 탐색 설정</b></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20</li>
<li><b>RandomForest</b>
<ul>
<li>나무 개수(<code>n_estimators</code>): 100~300</li>
<li>나무 최대 깊이(<code>max_depth</code>): 5~20</li>
<li>분할 최소 데이터 수(<code>min_samples_split</code>): 2~10</li>
<li>말단 노드 최소 데이터 수(<code>min_samples_leaf</code>): 1~5</li>
</ul>
</li>
<li><b>GradientBoosting</b>
<ul>
<li>학습 단계 개수(<code>n_estimators</code>): 100~300</li>
<li>학습률(<code>learning_rate</code>): 0.01~0.1 (log)</li>
<li>나무 최대 깊이(<code>max_depth</code>): 3~8</li>
<li>데이터 샘플링 비율(<code>subsample</code>): 0.8~1.0 ⇒ 0.7~1.0</li>
</ul>
</li>
</ul></div></div>
