---
id: 4428f1a411a48153a471ced13adfd0ea
제목: ML 설계서
아이콘: /notion/icons/science_gray.svg
상위_페이지_id: 43e8f1a411a480fa9df9e95817d771b5
순서: 520
형식: html
---

<blockquote class="n-quote"><p>대여소별 다음 1시간 대여, 반납 수요를 예측하는 머신러닝 설계 (문제 정의부터 피처, 모델 선정, 실험 관리, 서빙까지)</p></blockquote>
<h2>1️⃣ 문제 정의</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>예측 단위</td><td>시간(<code>datetime_hr</code>) × 대여소(<code>station_id</code>)</td></tr><tr><td>타깃</td><td>  • 일반 대여 <code>general_rent_cnt</code><br/>  • 일반 반납 <code>general_rtn_cnt</code><br/>  • 새싹 대여 <code>sprout_rent_cnt</code><br/>  • 새싹 반납 <code>sprout_rtn_cnt</code></td></tr><tr><td>학습 데이터</td><td><code>demand_prediction_master_2024</code> 약 441만 행</td></tr><tr><td>최종 피처</td><td>  • 81개<br/>  • 기본 25, 파생 20, 시계열 28, 타깃 간 4, 타깃 인코딩 4</td></tr><tr><td>데이터 분할</td><td>  • 시간순 Train 60%, Val 20%, Test 20%<br/>  • Test 882,241행</td></tr><tr><td>주 지표</td><td>RMSLE (보조 지표 RMSE, MAE)</td></tr><tr><td>최종 산출물</td><td>타깃별 챔피언 모델 4개 (MLflow 기록, Supabase 저장)</td></tr></tbody></table></div>
<ul>
<li>반납이 대여보다 많으면 자전거가 쌓여 회수가 필요하고, 대여가 반납보다 많으면 부족해 공급이 필요하다는 판단으로 대여와 반납을 나눠 예측 (07.13)</li>
<li>일반과 새싹 자전거의 수요 규모 차이를 반영해 타깃 4개를 분리하고 타깃별로 모델 학습</li>
<li>데이터 분할 기준과 전처리는 팀 전체가 같게 맞추고, 모델은 팀원마다 다르게 실험해 앙상블 다양성 확보 (07.13)</li>
<li>상세 데이터 구성은 <a class="n-link" href="#seoul_bike/n/4428f1a411a4818aa80cf39bc01732fb">데이터셋 설명서</a> 참고</li>
</ul>
<h2>2️⃣ 학습 파이프라인</h2>
<pre class="mermaid">flowchart LR
    A[("demand_prediction_master_2024")] --&gt; B["1️⃣ 전처리&lt;br/&gt;청크 읽기, 자료형 축소"]
    B --&gt; C["2️⃣ 피처 엔지니어링&lt;br/&gt;lag, 이동평균, 타깃 인코딩"]
    C --&gt; D["3️⃣ 베이스라인&lt;br/&gt;8개 알고리즘"]
    D --&gt; E["4️⃣ Optuna 튜닝&lt;br/&gt;6개 모델"]
    E --&gt; F["5️⃣ 앙상블&lt;br/&gt;Voting, Manual Stacking"]
    F --&gt; G["6️⃣ 챔피언 선정&lt;br/&gt;Val RMSLE 최저"]
    G --&gt; H["7️⃣ Test 1회 평가"]
    H --&gt; I[("MLflow, Supabase")]</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>파일</th><th>역할</th></tr></thead><tbody><tr><td><code>ml/baseline.ipynb</code></td><td>  • 원천 테이블 로드와 전처리<br/>  • 파생 변수, 타깃 인코딩 생성<br/>  • 6:2:2 분할 후 pkl 저장<br/>  • 베이스라인 8개 학습과 MLflow 기록</td></tr><tr><td><code>tuning.ipynb</code></td><td>  • 07.18 팀 공통 파일로 배포, 팀원별 담당 모델 튜닝<br/>  • v1.0 저장소에는 포함되지 않음</td></tr><tr><td><code>ml/ensemble.ipynb</code></td><td>  • 저장한 분할 데이터와 튜닝 <code>best_params</code>로 Voting, Stacking 학습<br/>  • 단일 후보 재평가, 챔피언 선정, Test 평가</td></tr></tbody></table></div>
<h2>3️⃣ 전처리</h2>
<ul>
<li>대여 이력은 <code>read_sql_table(chunksize=100000)</code>으로 10만 행씩 나눠 읽은 뒤 병합 (메모리 초과 방지)</li>
<li>커스텀 함수 <code>downcast_numeric</code>으로 64-bit 자료형을 32-bit로 낮추고, 단계마다 <code>del</code>과 <code>gc.collect()</code>로 메모리 정리</li>
<li>전체를 한 번에 병합한 뒤 정제하지 않고, 개별 파일과 중간 병합 단계마다 이상치와 결측치를 바로 정제</li>
<li>기상 데이터
<ul>
<li>지역별 1시간 단위 평균으로 리샘플링</li>
<li>비정상 측정값(-9)을 결측치로 바꾼 뒤 지역별 선형 보간과 앞값 채우기</li>
<li>남은 결측치는 기온과 미세먼지는 전체 평균, 강수량과 적설량은 0으로 대체</li>
</ul>
</li>
<li>좌표가 잘못 기록된 대여소 14곳은 위경도를 직접 보정한 뒤 피처 생성</li>
</ul>
<h2>4️⃣ 피처 설계</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처 그룹</th><th>주요 피처</th><th>만든 이유</th></tr></thead><tbody><tr><td>시간 주기</td><td>  • <code>hour_sin</code>, <code>hour_cos</code><br/>  • <code>month_sin</code>, <code>month_cos</code></td><td>23시 ⇒ 0시, 12월 ⇒ 1월의 연속성 반영</td></tr><tr><td>도메인 플래그</td><td>  • <code>is_rush_hour</code>, <code>is_bad_weather</code><br/>  • <code>is_extreme_temp</code>, <code>is_season_change</code><br/>  • <code>is_long_weekend</code>, <code>day_type</code></td><td>출퇴근, 악천후, 환절기, 연휴 수요 차이</td></tr><tr><td>시계열</td><td>  • <code>{target}_lag1h</code>, <code>lag24h</code>, <code>lag168h</code><br/>  • <code>roll3h_mean</code>, <code>rolling_std_3h</code><br/>  • <code>roll24h_mean</code>, <code>roll24h_std</code></td><td>직전 수요 흐름과 출렁임, 1주일 반복 패턴</td></tr><tr><td>인프라 시너지</td><td>  • <code>subway_last_mile_synergy</code><br/>  • <code>synergy_biz_weekday</code><br/>  • <code>synergy_leisure_weekend</code><br/>  • <code>is_riverside_park</code></td><td>심야 막차 귀가, 평일 통근, 주말 레저 수요</td></tr><tr><td>인구 변화</td><td>  • <code>pop_spike_ratio</code><br/>  • <code>population_dynamic_flux</code><br/>  • <code>flow_to_living_ratio</code></td><td>일시적 인구 밀집과 시간대별 인구 변화</td></tr><tr><td>타깃 인코딩</td><td><code>{target}_station_dow_hour_mean</code></td><td>대여소 × 요일 × 시간대 평균 수요</td></tr><tr><td>타깃 간 피처</td><td>  • <code>{type}_rtn_to_rent_ratio_1h</code><br/>  • <code>{type}_net_diff_1h</code></td><td>1시간 전 대여와 반납 회전율, 순증감</td></tr></tbody></table></div>
<details class="n-toggle"><summary>파생 변수 계산식</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>계산</th></tr></thead><tbody><tr><td><code>subway_last_mile_synergy</code></td><td>심야(23 ~ 01시) 여부 × 반경 300m 지하철역 수</td></tr><tr><td><code>pop_spike_ratio</code></td><td>현재 유동인구 ÷ 직전 24시간 평균 유동인구</td></tr><tr><td><code>population_dynamic_flux</code></td><td>1시간 전 대비 생활인구 변화량 (이동 흐름이 아닌 단순 차분)</td></tr><tr><td><code>flow_to_living_ratio</code></td><td>유동인구 ÷ 생활인구</td></tr><tr><td><code>infra_density_score</code></td><td>반경 내 지하철, 직장, 학교, 공원, 하천 수 합계</td></tr><tr><td><code>is_riverside_park</code></td><td>반경 500m 공원과 반경 1km 하천이 모두 있으면 1</td></tr><tr><td><code>is_rush_hour</code></td><td>7 ~ 9시, 18 ~ 20시면 1</td></tr><tr><td><code>is_bad_weather</code></td><td>강수, 강설이 있거나 미세먼지 등급 3(나쁨) 이상이면 1</td></tr><tr><td><code>is_extreme_temp</code></td><td>기온 0도 이하 또는 30도 이상이면 1</td></tr><tr><td><code>is_season_change</code></td><td>3월, 5월, 9월, 11월이면 1</td></tr><tr><td><code>is_long_weekend</code></td><td>공휴일과 주말이 겹치면 1</td></tr><tr><td><code>day_type</code></td><td>평일 0, 주말 1, 공휴일 2</td></tr><tr><td><code>synergy_biz_weekday</code></td><td>평일 업무 시간(9 ~ 18시) 여부 × 반경 300m 직장 수</td></tr><tr><td><code>synergy_leisure_weekend</code></td><td>주말 여부 × (반경 내 공원 수 + 하천 수)</td></tr><tr><td><code>{target}_roll3h_mean</code></td><td>1 ~ 3시간 전 값의 평균 (표준편차는 <code>rolling_std_3h</code>)</td></tr><tr><td><code>{target}_roll24h_mean</code></td><td>대여소별로 1시간 밀어 낸 뒤 24시간 평균 (표준편차는 <code>roll24h_std</code>)</td></tr><tr><td><code>{type}_rtn_to_rent_ratio_1h</code></td><td>1시간 전 반납 ÷ (1시간 전 대여 + 1)</td></tr><tr><td><code>{type}_net_diff_1h</code></td><td>1시간 전 반납 − 1시간 전 대여</td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary>최종 피처 구성 (81개)</summary><div class="n-tb"><pre><code class="language-python">FEATURE_COLUMNS = (
    BASE_FEATURES          # 25개: 위경도, 인프라, 기상, 연령대별 인구, 요일, 월, 시
    + V1_V4_FEATURES       # 11개: 시간 주기, 출퇴근, 악천후, 인구 비율, 인프라 밀집도 등
    + V3_FEATURES          # 1개: is_riverside_park
    + V2_FEATURES          # 4개: 극한 기온, 환절기, 연휴, day_type
    + V5_FEATURES          # 4개: 업무 시간, 직장 시너지, 여가 인프라, 주말 레저 시너지
    + TS_FEATURE_COLS      # 28개: 타깃 4개 × (lag 1, 24, 168시간 + 3시간, 24시간 이동평균과 표준편차)
    + INTERACTION_FEATURES # 4개: 일반, 새싹별 1시간 전 회전율과 순증감
    + ENCODED_FEATURE_NAMES  # 4개: 타깃별 대여소 × 요일 × 시간 평균
)</code></pre>
<ul>
<li>v1 ~ v5는 팀원별 파생 변수 실험 버전 (MLflow run 이름 접두사로 구분)</li>
<li>버전별 추가 과정은 <a class="n-link" href="#seoul_bike/n/43e8f1a411a480a68558de9a9d4b73cd">트러블 슈팅(1)</a>의 v1 ~ v5 기록 참고</li>
</ul></div></details>
<h3>피처 정리 기준</h3>
<ul>
<li>8개 알고리즘의 피처 중요도를 정규화해 평균 낸 뒤 0.01 미만 변수 제거</li>
<li>파생 변수 추가 후 피처가 71개까지 늘며 성능이 떨어진 경험 (07.16) ⇒ 중요도가 반복해서 낮게 나온 원본 변수는 파생 변수 생성 뒤 삭제
<ul>
<li><code>biz_cnt_300m</code>, <code>park_cnt_500m</code>, <code>snowfall</code></li>
<li><code>is_holiday</code>, <code>is_weekend</code>, <code>pm10_grade</code></li>
</ul>
</li>
</ul>
<h3>누수 방지</h3>
<p><span style="background:rgba(120,120,120,.12);">⚠ lag와 이동평균은 대여소별로 묶고 시간순 정렬 후 계산, 24시간 이동평균은 1시간 밀어 낸 값으로 계산</span></p>
<p><span style="background:rgba(120,120,120,.12);">⚠ 타깃 인코딩은 Train 구간(앞 60%)에서만 평균을 구해 전체에 매핑, 빈 값은 대여소 × 시간 평균 ⇒ 전체 평균 순서로 채움</span></p>
<p><span style="background:rgba(120,120,120,.12);">⚠ 같은 시각의 반납량으로 대여를 예측하면 미래 정보가 섞이므로 타깃 간 피처는 1시간 전 값만 사용</span></p>
<h2>5️⃣ 타깃 변환과 평가 지표</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>지표</th><th>의미</th><th>쓰임</th></tr></thead><tbody><tr><td>RMSLE</td><td>로그 변환 후 RMSE</td><td>값의 범위가 넓은 수요 데이터에서 상대 오차를 공평하게 평가 (주 지표)</td></tr><tr><td>RMSE</td><td>평균 제곱근 오차</td><td>실제 대수 단위의 절대 오차</td></tr><tr><td>MAE</td><td>평균 절대 오차</td><td>이상치에 덜 민감한 평균 오차</td></tr></tbody></table></div>
<ul>
<li>학습 시 <code>TransformedTargetRegressor</code>로 타깃에 <code>np.log1p</code> 적용</li>
<li>예측 후 <code>np.expm1</code> 복원 시 음수가 나오지 않도록 0 하한을 둔 커스텀 역변환 함수 <code>inverse_log_clip</code> 적용</li>
<li>평가 함수 이름과 계산식은 베이스라인, 튜닝, 앙상블 노트북에서 동일하게 유지해 실험 간 비교</li>
</ul>
<pre><code class="language-python">def rmsle(y_true_raw, pred_raw):
    log_y = np.log1p(np.maximum(y_true_raw, 0))
    log_pred = np.log1p(np.maximum(pred_raw, 0))
    return np.sqrt(np.mean((log_y - log_pred) ** 2))

def inverse_log_clip(x):
    return np.clip(np.expm1(x), 0, None)

model = TransformedTargetRegressor(
    regressor=core_model, func=np.log1p, inverse_func=inverse_log_clip
)</code></pre>
<h2>6️⃣ 모델 선정 전략</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>내용</th></tr></thead><tbody><tr><td>베이스라인</td><td>  • RandomForest, LightGBM, XGBoost, GradientBoosting<br/>  • Ridge, LinearRegression, Lasso, ElasticNet<br/>  • 8개 모델 × 4개 타깃 비교</td></tr><tr><td>튜닝</td><td>  • XGBoost, LightGBM, RandomForest, Lasso, Ridge, ElasticNet 6개 Optuna 튜닝<br/>  • 모델별 탐색 전략 3 ~ 4개, trial 30 ~ 80회로 나눠 탐색<br/>  • 결과는 <code>best_params.json</code>으로 저장</td></tr><tr><td>앙상블</td><td>  • LightGBM + XGBoost <code>VotingRegressor</code>를 비교 기준선으로 사용<br/>  • <code>TimeSeriesSplit(n_splits=5)</code> 폴드를 직접 돌며 OOF 예측을 만드는 <code>ManualStackingRegressor</code>, 메타 모델 Ridge</td></tr><tr><td>챔피언 선정</td><td>  • Voting, Stacking과 튜닝된 단일 LightGBM, XGBoost, RandomForest를 같은 Val로 비교<br/>  • 타깃별 Val RMSLE 최저 모델 선정</td></tr><tr><td>최종 평가</td><td>  • 챔피언 구성을 Train으로 다시 학습<br/>  • 학습에 쓰지 않은 마지막 20% Test 구간으로 한 번만 평가</td></tr></tbody></table></div>
<pre class="mermaid">flowchart LR
    V["Voting&lt;br/&gt;LightGBM + XGBoost"] --&gt; C{"타깃별&lt;br/&gt;Val RMSLE 최저"}
    S["Stacking&lt;br/&gt;OOF + Ridge"] --&gt; C
    O["단일 후보&lt;br/&gt;LightGBM, XGBoost, RandomForest"] --&gt; C
    C --&gt; R["Train 재학습"]
    R --&gt; T["Test 1회 평가"]
    T --&gt; M[("FinalTest run 저장")]</pre>
<ul>
<li>앙상블 기본 모델은 팀 규칙대로 LightGBM, XGBoost만 사용 ⇒ 튜닝 결과에서 새싹 반납은 RandomForest가 단일 최고라 단일 후보에 RandomForest 추가</li>
<li>튜닝 담당
<ul>
<li>권덕윤: RandomForest</li>
<li>김세호: Ridge, Lasso, ElasticNet</li>
<li>박은비: XGBoost</li>
<li>장수연: LightGBM</li>
</ul>
</li>
</ul>
<p><span style="background:rgba(120,120,120,.12);">⚠ 기본 </span><span style="background:rgba(120,120,120,.12);"><code>StackingRegressor</code></span><span style="background:rgba(120,120,120,.12);">는 </span><span style="background:rgba(120,120,120,.12);"><code>TimeSeriesSplit</code></span><span style="background:rgba(120,120,120,.12);">과 함께 쓰면 첫 구간에 OOF 예측이 없어 동작하지 않고 미래 데이터가 섞일 위험 ⇒ 폴드를 직접 돌며 OOF를 만들고, OOF가 없는 첫 구간은 메타 모델 학습에서 제외</span></p>
<details class="n-toggle"><summary>ManualStackingRegressor 핵심 코드</summary><div class="n-tb"><pre><code class="language-python">class ManualStackingRegressor(BaseEstimator, RegressorMixin):
    def fit(self, X, y):
        oof_preds = {name: np.full(len(X), np.nan) for name in self.base_model_names}
        for name in self.base_model_names:
            for train_idx, test_idx in self.cv.split(X):       # TimeSeriesSplit(n_splits=5)
                fold_model = build_base_model(name, self.target_name)
                fold_model.fit(X.iloc[train_idx], y[train_idx])
                oof_preds[name][test_idx] = fold_model.predict(X.iloc[test_idx])

        oof_df = pd.DataFrame(oof_preds)
        valid_mask = oof_df.notna().all(axis=1)                # OOF가 없는 첫 구간 제외
        self.final_estimator_ = clone(self.final_estimator).fit(oof_df[valid_mask], y[valid_mask.values])

        self.final_base_models_ = {                            # 예측용 기본 모델은 전체 Train으로 재학습
            name: build_base_model(name, self.target_name).fit(X, y)
            for name in self.base_model_names
        }
        return self</code></pre></div></details>
<h2>7️⃣ 실험 관리</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>실험</th><th>기간</th><th>run 수</th><th>저장 내용</th></tr></thead><tbody><tr><td><code>bike_demand_prediction_baseline</code></td><td>07.17 ~ 07.20</td><td>42</td><td>  • 8개 모델 × 4개 타깃 피처 중요도 그래프<br/>  • 모델 파일</td></tr><tr><td><code>bike_demand_prediction_tuning</code></td><td>07.18 ~ 07.27</td><td>135</td><td>  • 모델 × 타깃별 <code>best_params.json</code><br/>  • 피처 중요도 그래프</td></tr><tr><td><code>bike_demand_prediction_ensemble</code></td><td>07.25 ~ 07.26</td><td>-</td><td>  • Voting, Stacking 결과<br/>  • <code>Champion_Summary</code><br/>  • 타깃별 <code>FinalTest</code> 모델</td></tr></tbody></table></div>
<h3>기록 규칙</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>규칙</th></tr></thead><tbody><tr><td>태그</td><td>  • <code>author</code>, <code>model</code>, <code>target</code>, <code>run_date</code><br/>  • 최종 테스트 run은 <code>stage=final_test</code> 추가</td></tr><tr><td>지표</td><td><code>rmsle</code>, <code>rmse</code>, <code>mae</code></td></tr><tr><td>하이퍼파라미터</td><td>태그 대신 <code>log_dict</code>로 <code>_best_params.json</code> 파일 저장 (07.18)</td></tr><tr><td>run 이름</td><td>  • 예: <code>LGBM_Tuning_general_rent_cnt_20260714_1415</code><br/>  • 여러 개를 동시에 돌릴 때는 끝에 숫자 부여</td></tr><tr><td>모델 파일 이름</td><td>예: <code>lgbm_general_rent_cnt_20260714_1415.pkl</code></td></tr><tr><td>업로드 기준</td><td>  • 가장 성능이 좋은 결과만 업로드<br/>  • 테스트 실행 기록은 run ID로 불러오므로 삭제하지 않고 유지</td></tr></tbody></table></div>
<ul>
<li>앙상블 노트북은 하이퍼파라미터를 직접 입력하지 않고, 튜닝 실험에서 모델과 타깃 태그가 일치하는 최신 run의 <code>_best_params.json</code>을 MLflow API로 불러와 사용</li>
<li>커스텀 역변환 함수가 들어간 파이프라인을 불러올 수 있도록 <code>serialization_format="cloudpickle"</code>로 저장</li>
<li><code>Champion_Summary</code> run에 타깃별 챔피언 모델 이름과 Val RMSLE 기록</li>
<li>모델 파일과 그래프는 Supabase Storage <code>mlflow-artifacts</code> 버킷에 <code>experiment_id/run_id/artifacts</code> 경로로 저장</li>
</ul>
<details class="n-toggle"><summary>MLflow 구조 변경 과정 (07.18)</summary><div class="n-tb"><ul>
<li>기존: 실험 하나에 태그와 run 이름으로만 단계를 구분 ⇒ 단계별 RMSLE 비교가 어려움</li>
<li>변경: baseline, tuning, ensemble 3개 실험으로 분리</li>
<li>산출물 저장소를 Supabase Storage로 옮겨 앙상블 단계에서 API로 모델을 바로 불러오도록 구성</li>
<li>학습 시 피처 중요도 그래프를 함께 자동 저장</li>
<li>팀 MLflow 서버는 학교 특정 PC에서만 열 수 있어, 야간 학습은 원격 데스크톱으로 진행</li>
</ul></div></details>
<h2>8️⃣ 서빙 설계</h2>
<pre class="mermaid">flowchart LR
    A["1️⃣ MLflow 환경 설정"] --&gt; B["2️⃣ 챔피언 모델 4개 로드&lt;br/&gt;FinalTest run 기준"]
    B --&gt; C["3️⃣ 타깃 인코딩 캐시 생성&lt;br/&gt;학습 앞 60% 기준"]
    C --&gt; D["4️⃣ 스케줄러 시작&lt;br/&gt;실시간 수집, 모니터링"]</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>구성</th><th>내용</th></tr></thead><tbody><tr><td>모델 로드</td><td>  • 서버 시작 시 ensemble 실험에서 타깃별 최신 <code>FinalTest_{target}</code> run 조회<br/>  • 등록된 모델을 <code>models:/{model_id}</code>로 불러와 메모리에 보관</td></tr><tr><td>예측 API</td><td>  • <code>GET /predict/stations/{station_id}</code><br/>  • 다음 정각 1시간의 타깃 4개 예측, 음수는 0으로 처리</td></tr><tr><td>피처 생성</td><td>  • 학습 노트북의 피처 계산을 그대로 옮긴 <code>build_feature_row</code>로 81개 피처 1행 생성<br/>  • 공휴일은 <code>holidays</code> 라이브러리로 직접 계산</td></tr><tr><td>실시간 입력</td><td>  • 날씨, 미세먼지는 최신 실시간 관측값<br/>  • 인구는 해당 대여소의 가장 최근 실측값으로 근사<br/>  • lag와 이동평균은 대여 이력에서 계산</td></tr><tr><td>실시간 수집</td><td>  • 30분 간격으로 <code>rt_weather</code>, <code>rt_air</code>, <code>rt_bike_status</code> 적재<br/>  • 대여소 재고(<code>station_stock</code>)는 건드리지 않음</td></tr><tr><td>모델 모니터링</td><td>  • 매일 새벽 1시 10분 실행<br/>  • 자치구별 실제 대여 상위 8개 대여소를 24시간 다시 예측<br/>  • 실측 비율로 자치구 전체 예측치를 근사해 <code>demand_prediction_forecast</code>에 저장</td></tr></tbody></table></div>
<p><span style="background:rgba(120,120,120,.12);">⚠ 서빙 피처의 열 순서가 학습 때와 다르면 오류 없이 잘못된 값으로 예측 ⇒ </span><span style="background:rgba(120,120,120,.12);"><code>serving/constant.py</code></span><span style="background:rgba(120,120,120,.12);">의 피처 목록을 학습 노트북과 함께 관리</span></p>
<p><span style="background:rgba(120,120,120,.12);">⚠ 모니터링의 실제 대여량은 30분 간격 거치 대수 스냅샷의 감소량으로 추정한 값이라 재배치로 옮겨진 자전거까지 포함된 근사치</span></p>
<h2>9️⃣ 중간 점검 반영</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>피드백</th><th>반영</th></tr></thead><tbody><tr><td>1️⃣ <code>log1p</code> 학습 후 <code>expm1</code> 복원</td><td><code>TransformedTargetRegressor</code>와 <code>inverse_log_clip</code> 적용</td></tr><tr><td>2️⃣ <code>TimeSeriesSplit</code>으로 여러 구간 검증</td><td>튜닝과 앙상블 모두 <code>n_splits=5</code>로 통일</td></tr><tr><td>3️⃣ Voting 기준선, Stacking 확장, 메타 모델 Ridge</td><td>LightGBM + XGBoost 기반 Voting과 Stacking 비교</td></tr><tr><td>4️⃣ Stacking 누수 차단</td><td><code>ManualStackingRegressor</code>로 OOF 예측 직접 생성</td></tr><tr><td>5️⃣ 시계열 피처 점검과 확장</td><td>  • 168시간 lag, 24시간 이동평균과 표준편차 추가<br/>  • 대여소 × 요일 × 시간 타깃 인코딩<br/>  • 대여소별 그룹화와 시간순 정렬 선행</td></tr><tr><td>6️⃣ 타깃 간 높은 상관</td><td>  • <code>MultiOutputRegressor</code> 실험<br/>  • 1시간 전 값만 쓰는 타깃 간 피처 4개 추가</td></tr></tbody></table></div>
<ul>
<li>원문은 <a class="n-link" href="#seoul_bike/n/43e8f1a411a48037bad8e9741e2d7390">중간 점검(1)</a> 참고</li>
</ul>
<h2>🔟 관련 문서</h2>
<ul>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a4818aa80cf39bc01732fb">데이터셋 설명서</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a48185acc4f77dc6ed1d39">모델 성능 평가 보고서</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a480a68558de9a9d4b73cd">트러블 슈팅(1)</a></li>
</ul>
