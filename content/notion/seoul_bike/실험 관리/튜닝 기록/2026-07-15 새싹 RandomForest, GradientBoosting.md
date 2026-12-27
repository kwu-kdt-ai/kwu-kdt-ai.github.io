---
id: a138f1a411a48260938b01db217cd3ad
제목: 새싹 RandomForest, GradientBoosting
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
데이터베이스_id: 4428f1a411a4817a80e8000bfd4bb672
날짜: '2026-07-15'
담당자:
- 박은비
형식: html
---

<p><span style="background:rgba(120,120,120,.12);">⚠ 07.16 누수 수정 전 점수 (베이스라인 0.09대는 미래 데이터 누수 때문에 낮게 나온 수치)</span></p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>목표</b> 새싹 자전거 모델 성능을 베이스라인 대비 10% 이상 향상</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>모델</th><th>베이스라인 RMSLE</th><th>목표 RMSLE</th></tr></thead><tbody><tr><td><code>sprout_rent_cnt</code></td><td>RandomForest</td><td>0.0993</td><td>0.090 ~ 0.095</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><b>0.0987</b></td><td>0.090 ~ 0.095</td></tr><tr><td><code>sprout_rtn_cnt</code></td><td>RandomForest</td><td>0.0988</td><td>0.090 ~ 0.095</td></tr><tr><td></td><td><b>GradientBoosting</b></td><td><b>0.0987</b></td><td>0.090 ~ 0.095</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>모델 성능</b></p>
<ul>
<li>결과 표 없음, 튜닝 후 점수 변화와 원인 분석은 하위 문서에 정리</li>
</ul>
<p><a class="n-page" href="#seoul_bike/n/77c8f1a411a482a7bc4181a4c88178cd">[새싹 따릉이] 모델 점수 비교</a></p></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>하이퍼파라미터 탐색 설정</b></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20</li>
<li><b>RandomForest</b>
<ul>
<li>나무 개수(<code>n_estimators</code>): 50</li>
<li>나무 최대 깊이(<code>max_depth</code>): 10</li>
<li>분할 최소 데이터 수(<code>min_samples_split</code>): 2~5</li>
<li>말단 노드 최소 데이터 수(<code>min_samples_leaf</code>): 1~3</li>
</ul>
</li>
<li><b>GradientBoosting</b>
<ul>
<li>학습 단계 개수(<code>n_estimators</code>): 50~150</li>
<li>학습률(<code>learning_rate</code>): 0.01~0.1 (log)</li>
<li>나무 최대 깊이(<code>max_depth</code>): 3~7</li>
<li>분할 최소 데이터 수(<code>min_samples_split</code>): 2~5</li>
<li>말단 노드 최소 데이터 수(<code>min_samples_leaf</code>): 1~3</li>
<li>데이터 샘플링 비율(<code>subsample</code>): 0.7~1.0</li>
</ul>
</li>
</ul></div></div>
