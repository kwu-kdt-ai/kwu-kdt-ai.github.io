---
id: 05a8f1a411a483b3922e0103258e0948
제목: 반납 LightGBM, XGBoost (1)
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
데이터베이스_id: 4428f1a411a4817a80e8000bfd4bb672
날짜: '2026-07-14'
담당자:
- 장수연
형식: html
---

<p><span style="background:rgba(120,120,120,.12);">⚠ 07.16 누수 수정 전 점수 (2차 튜닝 및 최종 결과와 직접 비교 불가)</span></p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>목표</b> 기본 모델 대비 10% ~ 20% 향상 (RMSLE 기준)</p></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>07.14 실행</b></p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 모델당 5회 (총 20회 학습)</li>
<li><b>LightGBM/XGBoost</b>
<ul>
<li><code>n_estimators</code>: 100~300</li>
<li><code>learning_rate</code>: 0.01~0.1</li>
<li><code>max_depth</code>: 5~10</li>
</ul>
</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/05a8f1a411a483b3922e0103258e0948_1f18f1a4.png"/></figure>
<ul>
<li>MLflow 최적값 (RMSLE가 가장 낮은 실행 기준)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>모델</th><th>RMSLE</th><th>RMSE</th><th>MAE</th></tr></thead><tbody><tr><td><code>general_rtn_cnt</code></td><td>LightGBM</td><td>0.6022</td><td>3.5843</td><td>2.0365</td></tr><tr><td></td><td><b>XGBoost</b></td><td><b>0.5603</b></td><td>3.2765</td><td>1.8616</td></tr><tr><td><code>sprout_rtn_cnt</code></td><td><b>LightGBM</b></td><td><b>0.1905</b></td><td>0.3452</td><td>0.1324</td></tr><tr><td></td><td>XGBoost</td><td>0.1914</td><td>0.3472</td><td>0.1337</td></tr></tbody></table></div></div></div>
