---
id: 3b28f1a411a48098965dd35acb1794e2
제목: 따릉이 데이터 ElasticNet 모델 하이퍼파라미터 튜닝
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3288f1a411a48081a4b7000b01a12b4d
날짜: '2026-07-15'
담당자:
- 장수연
진행_상태: 완료
형식: html
---

<h2>진행 흐름</h2>
<ul>
<li>07.14 시작, 07.15까지 같은 담당자가 이어서 진행해 마무리</li>
<li>이전 작업: <a class="n-link" href="#seoul_bike/n/3b28f1a411a48047bff3f0ec3fb7a6c1">따릉이 데이터 ElasticNet 모델 하이퍼파라미터 튜닝</a> (07.14)</li>
</ul>
<h2>할 일</h2>
<ul>
<li>타깃 4개에 ElasticNet 1차 튜닝</li>
<li>Optuna로 <code>alpha</code>, <code>l1_ratio</code> 탐색</li>
<li>결과를 MLflow <code>bike_demand_prediction_tuning</code> 실험에 기록</li>
</ul>
<h2>완료 기준</h2>
<ul class="n-todo">
<li>⬜ 타깃 4개 튜닝 run 기록</li>
<li>⬜ 최적 파라미터와 RMSLE 정리</li>
<li>⬜ Ridge, Lasso 결과와 비교해 모델 하이퍼파라미터 튜닝(1)에 정리</li>
</ul>
