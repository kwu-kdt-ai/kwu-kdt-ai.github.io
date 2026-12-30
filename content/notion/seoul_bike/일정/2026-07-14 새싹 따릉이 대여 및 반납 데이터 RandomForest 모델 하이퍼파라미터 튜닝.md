---
id: 3b28f1a411a48018b81fce822ad4bebe
제목: 새싹 따릉이 대여 및 반납 데이터 RandomForest 모델 하이퍼파라미터 튜닝
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3288f1a411a48081a4b7000b01a12b4d
날짜: '2026-07-14'
종료일: '2026-07-15'
담당자:
- 박은비
진행_상태: 진행 중
형식: html
---

<h2>진행 흐름</h2>
<ul>
<li>07.14 시작, 07.15까지 같은 담당자가 이어서 진행</li>
</ul>
<h2>진행 기록</h2>
<ul>
<li>07.14
<ul>
<li>김세호와 한 팀으로 RandomForest, GradientBoosting 튜닝과 트리 모델 간 Stacking 담당</li>
<li>학습 모델 7종 정의 공유 (LinearRegression, Ridge, Lasso, RandomForest, GradientBoosting, LightGBM, XGBoost)</li>
</ul>
</li>
<li>07.15
<ul>
<li>RandomForest, GradientBoosting 튜닝 진행 (1회 20번 탐색에 시간이 오래 걸림)</li>
<li>새싹 따릉이는 과적합이 심해 트리 수를 30개로 조정</li>
<li>트리 모델 새싹 따릉이 결과를 노션에 정리해 공유</li>
</ul>
</li>
</ul>
<h2>결과물</h2>
<ul>
<li>노션 문서 "트리 모델 새싹 따릉이 정리"</li>
</ul>
<h2>할 일</h2>
<ul>
<li>새싹 따릉이 대여 및 반납 타깃에 RandomForest 1차 튜닝</li>
<li>Optuna로 <code>n_estimators</code>, <code>max_depth</code>, <code>min_samples_split</code> 등 탐색</li>
<li>결과를 MLflow <code>bike_demand_prediction_tuning</code> 실험에 기록</li>
</ul>
<h2>완료 기준</h2>
<ul class="n-todo">
<li>⬜ 새싹 대여, 새싹 반납 튜닝 run 기록</li>
<li>⬜ 최적 파라미터와 RMSLE 정리</li>
<li>⬜ GradientBoosting 결과와 비교해 새싹 따릉이 모델 점수 비교에 정리</li>
</ul>
