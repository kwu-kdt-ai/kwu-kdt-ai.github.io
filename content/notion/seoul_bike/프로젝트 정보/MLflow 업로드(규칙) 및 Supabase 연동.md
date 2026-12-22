---
id: 3b28f1a411a48032a845e136ae90f33e
제목: MLflow 업로드(규칙) 및 Supabase 연동
아이콘: 📁
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3348f1a411a48010ae12000bd984b513
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>MLflow 실험(Experiment) 및 작성자 세팅</h3>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>구분</b></td><td><b>실험 이름(Experiment Name)</b></td><td><b>작성자(</b><span style="color:#d44c47;"><b>Author</b></span><b>)</b></td></tr><tr><td><b>베이스라인</b></td><td><code>bike_demand_prediction_baseline</code></td><td>본인 이름</td></tr><tr><td><b>모델 튜닝</b></td><td><code>bike_demand_prediction_tuning</code></td><td>본인 이름</td></tr><tr><td><b>앙상블 학습</b></td><td><code>bike_demand_prediction_ensemble</code></td><td>본인 이름</td></tr></tbody></table></div>
<hr/>
<h3>실행(Run) 네이밍 및 태그(Tag) 규칙</h3>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>구분</b></td><td></td><td><b>설명</b></td><td><b>예시</b></td></tr><tr><td><b>Run Name</b></td><td></td><td><code>{model_name}_{target_name}</code></td><td><code>LinearRegression_general_rent_cnt</code></td></tr><tr><td><b>Tag</b></td><td><b>target</b></td><td>예측하려는 타겟 변수명 기록</td><td><code>general_rent_cnt</code> , <code>sprout_rent_cnt<br/>general_rtn_cnt</code> , <code>sprout_rtn_cnt</code></td></tr><tr><td></td><td><b>model</b></td><td>사용된 개별 모델명 또는 앙상블 기법명 기록</td><td><code>MultiOutputRegressor</code><br/><code>LinearRegression</code> , <code>Ridge</code> <br/><code>Lasso</code> , <code>ElasticNet</code> <br/><code>RamdomForest</code> , <code>GradientBoosting</code> <br/><code>LightGBM </code>, <code>XGBoost</code></td></tr><tr><td></td><td><b> author</b></td><td>작성자 이름 기록</td><td><code>장수연</code></td></tr><tr><td></td><td><b>run_date</b></td><td>실행 시작한 날짜 및 시간 기록(<code>YYYY-MM-DD HH:MM</code>)</td><td><code>2026-01-01 00:00</code></td></tr></tbody></table></div>
<hr/>
<h3>파라미터(Parameter) 및 지표(Metric) 로깅 규칙</h3>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>구분</b></td><td><b>설명</b></td></tr><tr><td><b>파라미터 로깅</b></td><td>Optuna를 통해 찾아낸 최적의 하이퍼파라미터(<code>best_params</code>) 딕셔너리 값을 순회하며 모두 기록</td></tr><tr><td><b>평가 지표 로깅</b></td><td>사용자 정의 함수인 <code>evaluate_regr</code>를 통해 산출된 <code>rmsle</code>, <code>rmse</code>, <code>mae</code> 세 가지 주요 지표를 한 번에 기록</td></tr></tbody></table></div>
<hr/>
<h3>Supabase 아티팩트(Artifact) 저장 규칙</h3>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>구분</b></td><td><b>설명</b></td></tr><tr><td><b>모델 객체 저장</b></td><td>Scikit-learn API 형식에 맞춘 학습 완료 모델(피클 파일 형태) 업로드</td></tr><tr><td><b>시각화 이미지 생성</b></td><td>Matplotlib으로 분석한 피처 중요도 차트 등을 로컬 환경에 <code>.png</code> 확장자로 먼저 임시 저장</td></tr><tr><td><b>로컬 파일 정리</b></td><td>임시 이미지를 Supabase(MLflow Artifact)에 업로드한 직후, <code>os.remove</code> 코드를 사용해 로컬 임시 파일을 반드시 삭제하여 깔끔하게 관리</td></tr></tbody></table></div></div></div>
