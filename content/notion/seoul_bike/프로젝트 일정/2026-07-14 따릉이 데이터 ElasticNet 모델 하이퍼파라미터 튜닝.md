---
id: 3b28f1a411a48047bff3f0ec3fb7a6c1
제목: 따릉이 데이터 ElasticNet 모델 하이퍼파라미터 튜닝
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3288f1a411a48081a4b7000b01a12b4d
날짜: '2026-07-14'
종료일: '2026-07-15'
담당자:
- 장수연
진행_상태: 완료
형식: html
---

<h2>진행 흐름</h2>
<ul>
<li>07.14 시작, 07.15까지 같은 담당자가 이어서 진행해 마무리</li>
</ul>
<h2>진행 기록</h2>
<ul>
<li>07.14
<ul>
<li>튜닝 팀 편성에서 Ridge, Lasso, ElasticNet 튜닝을 선형-비선형 Blending과 묶어 배정</li>
<li>MLflow 기록 표준 가이드 공유 (태그 author, model_group, target / 파라미터 model_params, tuning_method / 지표 rmsle, rmse, mae)</li>
<li>목표치를 정해 두고 튜닝하다 점수가 정체되거나 다시 오르는 시점을 기록한 뒤 앙상블로 넘어가는 기준 공유</li>
</ul>
</li>
<li>07.15
<ul>
<li>오전에 Ridge, Lasso와 함께 ElasticNet 튜닝 완료</li>
<li>이어지는 LinearRegression 튜닝과 MLflow 업로드는 권덕윤에게 넘김</li>
<li>실험은 최소 2회, 각자 이름(AUTHOR)으로 업로드하는 규칙 공유</li>
</ul>
</li>
</ul>
<h2>결과물</h2>
<ul>
<li>노션 문서 "미션 및 MLflow 기록 표준 가이드"</li>
<li>README 튜닝 결과 표의 ElasticNet 항목 (RMSLE 0.60624 ⇒ 0.61820)</li>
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
