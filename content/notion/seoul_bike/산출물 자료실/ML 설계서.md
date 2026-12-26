---
id: 4428f1a411a48153a471ced13adfd0ea
제목: ML 설계서
아이콘: 🖤
상위_페이지_id: 43e8f1a411a480fa9df9e95817d771b5
순서: 540
형식: html
---

<h2>1️⃣ 개요</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>예측 단위</td><td>시간(<code>datetime_hr</code>) × 대여소(<code>station_id</code>)</td></tr><tr><td>타깃</td><td>  • 일반 대여 <code>general_rent_cnt</code><br/>  • 일반 반납 <code>general_rtn_cnt</code><br/>  • 새싹 대여 <code>sprout_rent_cnt</code><br/>  • 새싹 반납 <code>sprout_rtn_cnt</code></td></tr><tr><td>학습 데이터</td><td><code>demand_prediction_master_2024</code> 약 441만 행</td></tr><tr><td>데이터 분할</td><td>시간순 Train 60%, Val 20%, Test 20% (Test 882,241행)</td></tr><tr><td>주 지표</td><td>RMSLE (보조 지표 RMSE, MAE)</td></tr><tr><td>최종 산출물</td><td>타깃별 챔피언 모델 4개 (MLflow 기록, Supabase 저장)</td></tr></tbody></table></div>
<h2>2️⃣ 학습 파이프라인</h2>
<pre class="mermaid">flowchart LR
    A[("demand_prediction_master_2024")] --&gt; B["1️⃣ 전처리&lt;br/&gt;청크 읽기, 자료형 축소"]
    B --&gt; C["2️⃣ 피처 엔지니어링&lt;br/&gt;lag, 이동평균, 타깃 인코딩"]
    C --&gt; D["3️⃣ Baseline&lt;br/&gt;8개 알고리즘"]
    D --&gt; E["4️⃣ Optuna 튜닝&lt;br/&gt;6개 모델"]
    E --&gt; F["5️⃣ 앙상블&lt;br/&gt;Voting, Manual Stacking"]
    F --&gt; G["6️⃣ Test 1회 평가&lt;br/&gt;타깃별 챔피언"]
    G --&gt; H[("MLflow, Supabase")]</pre>
<h2>3️⃣ 전처리</h2>
<ul>
<li>대여 이력은 <code>read_sql_table(chunksize=100000)</code>으로 10만 행씩 나눠 읽은 뒤 병합 (메모리 초과 방지)</li>
<li>커스텀 함수 <code>downcast_numeric</code>으로 64-bit 자료형을 32-bit로 낮춰 메모리 절감</li>
<li>기상 비정상 측정값(-9)을 결측치로 바꾼 뒤 지역별 선형 보간</li>
<li>보간 후 남은 결측치는 기온과 미세먼지는 전체 평균, 강수량과 적설량은 0으로 대체</li>
</ul>
<h2>4️⃣ 피처 설계</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처 그룹</th><th>주요 피처</th><th>만든 이유</th></tr></thead><tbody><tr><td>시간 주기</td><td>  • <code>hour_sin</code>, <code>hour_cos</code><br/>  • <code>month_sin</code>, <code>month_cos</code></td><td>23시 ⇒ 0시, 12월 ⇒ 1월의 연속성 반영</td></tr><tr><td>도메인 플래그</td><td>  • <code>is_rush_hour</code>, <code>is_bad_weather</code><br/>  • <code>is_extreme_temp</code>, <code>is_season_change</code><br/>  • <code>is_long_weekend</code>, <code>day_type</code></td><td>출퇴근, 악천후, 환절기, 연휴 수요 차이</td></tr><tr><td>시계열</td><td>  • <code>{target}_lag1h</code>, <code>lag24h</code>, <code>lag168h</code><br/>  • <code>roll3h_mean</code>, <code>rolling_std_3h</code><br/>  • <code>roll24h_mean</code>, <code>roll24h_std</code></td><td>직전 수요 흐름과 출렁임, 1주일 반복 패턴</td></tr><tr><td>인프라 시너지</td><td>  • <code>subway_last_mile_synergy</code><br/>  • <code>synergy_biz_weekday</code><br/>  • <code>synergy_leisure_weekend</code><br/>  • <code>is_riverside_park</code></td><td>심야 막차 귀가, 평일 통근, 주말 레저 수요</td></tr><tr><td>인구 변화</td><td>  • <code>pop_spike_ratio</code><br/>  • <code>population_dynamic_flux</code><br/>  • <code>flow_to_living_ratio</code></td><td>일시적 인구 밀집, 유입과 유출</td></tr><tr><td>타깃 인코딩</td><td><code>{target}_station_dow_hour_mean</code></td><td>대여소 × 요일 × 시간대 평균 수요</td></tr><tr><td>타깃 간 피처</td><td>  • <code>{type}_rtn_to_rent_ratio_1h</code><br/>  • <code>{type}_net_diff_1h</code></td><td>1시간 전 대여와 반납 회전율, 순증감</td></tr></tbody></table></div>
<p><span style="background:rgba(120,120,120,.12);">⚠️ lag와 이동평균은 대여소별로 묶고 시간순 정렬 후 계산, 타깃 인코딩은 Train 구간에서만 계산 후 전체에 매핑 (미래 정보 누수 방지)</span></p>
<ul>
<li>8개 알고리즘의 피처 중요도를 정규화해 평균 낸 뒤 0.01 미만 변수 제거</li>
<li>피처별 추가 과정은 트러블 슈팅(1)의 v1 ~ v5 기록 참고</li>
</ul>
<h2>5️⃣ 타깃 변환과 평가 지표</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>지표</th><th>의미</th><th>쓰임</th></tr></thead><tbody><tr><td>RMSLE</td><td>로그 변환 후 RMSE</td><td>수요 편차가 큰 데이터에서 상대 오차를 공평하게 평가 (주 지표)</td></tr><tr><td>RMSE</td><td>평균 제곱근 오차</td><td>실제 대수 단위의 절대 오차</td></tr><tr><td>MAE</td><td>평균 절대 오차</td><td>이상치에 덜 민감한 평균 오차</td></tr></tbody></table></div>
<ul>
<li>학습 시 <code>TransformedTargetRegressor</code>로 타깃에 <code>np.log1p</code> 적용</li>
<li>예측 후 <code>np.expm1</code> 복원 시 음수가 나오지 않도록 0 하한을 둔 커스텀 역변환 함수 <code>inverse_log_clip</code> 적용</li>
</ul>
<h2>6️⃣ 모델 선정 전략</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>내용</th></tr></thead><tbody><tr><td>Baseline</td><td>  • RandomForest, LightGBM, XGBoost, GradientBoosting<br/>  • Ridge, LinearRegression, Lasso, ElasticNet<br/>  • 8개 모델 × 4개 타깃 비교</td></tr><tr><td>튜닝</td><td>  • XGBoost, LightGBM, RandomForest, Lasso, Ridge, ElasticNet 6개 Optuna 튜닝<br/>  • 모델별 탐색 전략 3 ~ 4개, trial 30 ~ 80회로 나눠 탐색<br/>  • 결과는 <code>best_params.json</code>으로 저장</td></tr><tr><td>앙상블</td><td>  • LightGBM + XGBoost <code>VotingRegressor</code>를 비교 기준선으로 사용<br/>  • <code>TimeSeriesSplit(n_splits=5)</code> 폴드를 직접 돌며 OOF 예측을 만드는 <code>ManualStackingRegressor</code>, 메타 모델 Ridge</td></tr><tr><td>최종 선정</td><td>  • Val 기준 타깃별 챔피언 선정<br/>  • 학습에 쓰지 않은 마지막 20% Test 구간으로 한 번만 평가</td></tr></tbody></table></div>
<p><span style="background:rgba(120,120,120,.12);">⚠️ 기본 </span><span style="background:rgba(120,120,120,.12);"><code>StackingRegressor</code></span><span style="background:rgba(120,120,120,.12);">를 </span><span style="background:rgba(120,120,120,.12);"><code>TimeSeriesSplit</code></span><span style="background:rgba(120,120,120,.12);">과 결합하면 미래 데이터가 과거 폴드에 섞여 누수 발생 ⇒ OOF를 직접 만드는 방식으로 차단</span></p>
<h2>7️⃣ 실험 관리</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>실험</th><th>기간</th><th>run 수</th><th>저장 내용</th></tr></thead><tbody><tr><td><code>bike_demand_prediction_baseline</code></td><td>07.17 ~ 07.20</td><td>42</td><td>  • 8개 모델 × 4개 타깃 피처 중요도 그래프<br/>  • 모델 파일</td></tr><tr><td><code>bike_demand_prediction_tuning</code></td><td>07.18 ~ 07.27</td><td>135</td><td>  • 모델 × 타깃별 <code>best_params.json</code><br/>  • 피처 중요도 그래프</td></tr><tr><td><code>bike_demand_prediction_ensemble</code></td><td>07.25 ~ 07.26</td><td>-</td><td>Voting, Stacking, 챔피언 모델 파일</td></tr></tbody></table></div>
<ul>
<li>Optuna 탐색 파라미터와 RMSLE, RMSE, MAE 자동 기록</li>
<li>커스텀 역변환 함수가 들어간 파이프라인을 불러올 수 있도록 <code>serialization_format="cloudpickle"</code>로 저장</li>
<li>타깃별 챔피언은 <code>Champion_Summary</code> run으로 따로 기록해 서빙에서 바로 식별</li>
<li>모델 파일과 그래프는 Supabase Storage <code>mlflow-artifacts</code> 버킷에 저장</li>
</ul>
<h2>8️⃣ 서빙 설계</h2>
<ul>
<li>서버 시작 시 챔피언 모델 4개 로드 (<code>MLFLOW_TRACKING_URI</code>가 없으면 <code>serving/constant.py</code>에 고정한 모델을 Supabase에서 받아 캐시)</li>
<li><code>GET /predict/stations/{station_id}</code>로 다음 1시간 타깃 4개 예측</li>
<li>실시간 기상, 최근 인구, 대여 이력 lag로 예측용 피처 1행 생성</li>
<li>매일 새벽 1시 10분 모델 모니터링 배치로 전일 실제 대여량 추정치와 예측치 비교</li>
</ul>
