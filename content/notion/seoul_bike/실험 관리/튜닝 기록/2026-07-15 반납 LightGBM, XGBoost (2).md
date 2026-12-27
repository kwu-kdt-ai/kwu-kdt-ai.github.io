---
id: 5df8f1a411a4834083348124d78a7bdd
제목: 반납 LightGBM, XGBoost (2)
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
데이터베이스_id: 4428f1a411a4817a80e8000bfd4bb672
날짜: '2026-07-15'
담당자:
- 전지혜
형식: html
---

<p><span style="background:rgba(120,120,120,.12);">⚠ 07.16 누수 수정 전 점수 (2차 튜닝 및 최종 결과와 직접 비교 불가)</span></p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>목표</b> 기본 모델 대비 10% ~ 20% 향상</p>
<hr/>
<p><b>일반 반납 예측 (</b><b><code>general_rtn_cnt</code></b><b>)</b></p>
<ul>
<li><b>기본 점수:</b> 약 <code>0.61</code> (XGBoost 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.50 ~ 0.55</code></b> 사이</li>
</ul>
<p><b>새싹 반납 예측 (</b><b><code>sprout_rtn_cnt</code></b><b>)</b></p>
<ul>
<li><b>기본 점수:</b> 약 <code>0.19</code> (XGBoost 기준)</li>
<li><b>최종 목표 점수:</b> <b><code>0.13 ~ 0.15</code></b> 사이</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>07.15 10:00 실행</b></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20 (모델당 20회, 4개 모델 총 80회 학습)</li>
<li><b>LightGBM/XGBoost</b>
<ul>
<li><code>n_estimators</code>: 100~300</li>
<li><code>learning_rate</code>: 0.01~0.1</li>
<li><code>max_depth</code>: 5~10</li>
<li><code>tree_method='hist'</code></li>
</ul>
</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>모델</th><th>RMSLE</th><th>RMSE</th><th>MAE</th></tr></thead><tbody><tr><td><code>general_rtn_cnt</code></td><td>LightGBM</td><td>0.5851</td><td>3.3895</td><td>1.9558</td></tr><tr><td></td><td><b>XGBoost</b></td><td><b>0.5485</b></td><td>3.1387</td><td>1.7886</td></tr><tr><td><code>sprout_rtn_cnt</code></td><td><b>LightGBM</b></td><td><b>0.1905</b></td><td>0.3452</td><td>0.1324</td></tr><tr><td></td><td>XGBoost</td><td>0.1915</td><td>0.3485</td><td>0.1340</td></tr></tbody></table></div>
<hr/>
<p><b>07.15 11:00 실행</b></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 20 (모델당 20회, 4개 모델 총 80회 학습)</li>
<li><b>LightGBM/XGBoost</b>
<ul>
<li><code>n_estimators</code>: 100~300</li>
<li><code>learning_rate</code>: 0.01~0.1</li>
<li><code>max_depth</code>: 5~10</li>
<li><code>tree_method='hist'</code></li>
</ul>
</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>모델</th><th>RMSLE</th><th>RMSE</th><th>MAE</th></tr></thead><tbody><tr><td><code>general_rtn_cnt</code></td><td>LightGBM</td><td>0.6013</td><td>3.5726</td><td>2.0333</td></tr><tr><td></td><td><b>XGBoost</b></td><td><b>0.5518</b></td><td>3.1655</td><td>1.8057</td></tr><tr><td><code>sprout_rtn_cnt</code></td><td><b>LightGBM</b></td><td><b>0.1905</b></td><td>0.3459</td><td>0.1305</td></tr><tr><td></td><td>XGBoost</td><td>0.1913</td><td>0.3487</td><td>0.1315</td></tr></tbody></table></div></div></div>
