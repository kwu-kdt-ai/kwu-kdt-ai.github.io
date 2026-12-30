---
id: 3b28f1a411a480af9ea4e93b758c10bd
제목: Baseline 코드 기본 모델 MLflow 업로드
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3288f1a411a48081a4b7000b01a12b4d
날짜: '2026-07-17'
담당자:
- 장수연
진행_상태: 완료
형식: html
---

<h2>진행 기록</h2>
<ul>
<li>기본 모델 실행 시간 확인 (RandomForest 약 12시간, GradientBoosting 10시간 이상)</li>
<li>튜닝 대상 모델 7종 정리 (LightGBM, XGBoost, RandomForest, GradientBoosting, Ridge, Lasso, ElasticNet)</li>
</ul>
<h2>결과물</h2>
<ul>
<li><code>ml/baseline.ipynb</code></li>
</ul>
<h2>할 일</h2>
<ul>
<li>베이스라인 8개 모델을 타깃 4개별로 학습해 MLflow <code>bike_demand_prediction_baseline</code> 실험에 업로드</li>
<li>실행 이름과 태그(<code>target</code>, <code>model</code>, <code>author</code>, <code>run_date</code>)를 팀 규칙대로 기록</li>
<li>피처 중요도 그래프와 모델 파일을 아티팩트로 저장</li>
</ul>
<h2>완료 기준</h2>
<ul class="n-todo">
<li>⬜ 8개 모델 × 4개 타깃 run이 MLflow에 기록됨</li>
<li>⬜ 각 run에 RMSLE, RMSE, MAE 기록</li>
<li>⬜ 피처 중요도 그래프와 모델 파일 업로드 확인</li>
</ul>
