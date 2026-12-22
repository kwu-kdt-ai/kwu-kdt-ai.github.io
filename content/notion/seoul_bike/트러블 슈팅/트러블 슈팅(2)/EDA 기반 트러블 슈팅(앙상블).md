---
id: d3a8f1a411a4836abd2a81172a1392d9
제목: EDA 기반 트러블 슈팅(앙상블)
아이콘: 📁
상위_페이지_id: 43e8f1a411a48098b583e0c551768727
순서: 740
형식: html
---

<blockquote class="n-quote"><p>더 정교한 방법이 항상 더 좋은 성능은 아님, 테스트 데이터는 마지막에 한 번만 평가</p></blockquote>
<h2>한눈에 보기</h2>
<pre class="mermaid">flowchart LR
  SP["시계열 순서 분할&lt;br&gt;Train 60 · Val 20 · Test 20"] --&gt; TU["Optuna 튜닝&lt;br&gt;best_params를 MLflow에 기록"]
  TU --&gt; VO["Voting&lt;br&gt;LightGBM + XGBoost"]
  TU --&gt; ST["Stacking&lt;br&gt;Ridge 메타모델"]
  TU --&gt; SI["단일 모델 3종&lt;br&gt;LightGBM · XGBoost · RandomForest"]
  VO --&gt; CH["타깃별 챔피언&lt;br&gt;검증 RMSLE 최저"]
  ST --&gt; CH
  SI --&gt; CH
  CH --&gt; RE["X_train으로 재학습"]
  RE --&gt; FT["X_test 1회 평가&lt;br&gt;FinalTest_target"]</pre>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/d3a8f1a411a4836abd2a81172a1392d9_9f28f1a4.png"/></figure>
<h3>RMSLE 비교</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>Voting (검증)</th><th>Stacking (검증)</th><th>최종 테스트</th></tr></thead><tbody><tr><th>일반 대여</th><td>0.506</td><td>0.503</td><td>0.489</td></tr><tr><th>일반 반납</th><td>0.480</td><td>0.478</td><td>0.471</td></tr><tr><th>새싹 대여</th><td>0.190</td><td>0.190</td><td>0.135</td></tr><tr><th>새싹 반납</th><td>0.193</td><td>0.193</td><td>0.136</td></tr></tbody></table></div>
<hr/>
<h2>1. Voting 앙상블</h2>
<h3>문제 상황</h3>
<ul>
<li>baseline 단계 8개 모델 비교에서 트리 모델이 선형 모델보다 확실히 우세 ⇒ 가장 좋은 단일 모델 하나면 충분하다고 가정</li>
<li>모델별 오차를 뜯어보니 LightGBM과 XGBoost가 잘 맞히는 구간이 서로 다름</li>
<li>단일 모델은 특정 상황의 약점이 예측 전체를 흔들 수 있음</li>
</ul>
<h3>해결</h3>
<ul>
<li>서로 다르게 틀리는 두 모델을 섞어 오차를 상쇄하는 <code>VotingRegressor</code> 채택 (팀 규칙상 기준선으로 반드시 제출)</li>
<li><code>TransformedTargetRegressor</code>로 감싸 <code>log1p</code> 학습 ⇒ <code>expm1</code> 복원 자동화, 복원값이 음수가 되지 않도록 0 아래는 잘라 냄</li>
<li>하이퍼파라미터는 직접 입력하지 않고 튜닝 실험에서 MLflow API로 <code>best_params</code>를 불러와 재사용</li>
</ul>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">def inverse_log_clip(x):
    return np.clip(np.expm1(x), 0, None)

voting_core = VotingRegressor(estimators=voting_base_estimators, n_jobs=-1)

voting_model = TransformedTargetRegressor(
    regressor=voting_core,
    func=np.log1p,
    inverse_func=inverse_log_clip
)
voting_model.fit(X_train, y_train_raw)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>검증 RMSLE 일반 대여 0.506 · 일반 반납 0.480 · 새싹 대여 0.190 · 새싹 반납 0.193</li>
<li>여러 모델의 평균적인 의견을 반영하는 견고한 기준선</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/d3a8f1a411a4836abd2a81172a1392d9_1518f1a4.png"/></figure>
<hr/>
<h2>2. Stacking과 데이터 누수 방지</h2>
<h3>문제 상황</h3>
<ul>
<li>"이 시점엔 LightGBM, 저 시점엔 XGBoost를 더 믿어야 한다"는 판단까지 메타모델(Ridge)이 학습하면 성능이 더 오를 것이라 가정</li>
<li>sklearn 기본 <code>StackingRegressor</code>를 시계열 데이터에 그대로 쓰자 <code>ValueError: cross_val_predict only works for partitions</code> 발생</li>
<li><code>cross_val_predict</code>는 모든 데이터를 정확히 한 번씩 예측해야 하는데, <code>TimeSeriesSplit</code>은 맨 앞 구간의 OOF 예측이 애초에 불가능 ⇒ 일반 K-Fold 도구를 시계열에 그대로 쓸 수 없음</li>
</ul>
<h3>해결</h3>
<ul>
<li>폴드를 직접 돌며 OOF 예측을 만드는 <code>ManualStackingRegressor</code> 설계</li>
</ul>
<pre class="mermaid">flowchart TD
  CV["TimeSeriesSplit 5개 폴드"] --&gt; F["폴드마다 base 모델을 새로 학습"]
  F --&gt; O["검증 폴드 예측을 OOF로 수집"]
  O --&gt; M{"OOF가 있는&lt;br&gt;샘플인가"}
  M --&gt;|"아니오, 맨 앞 구간"| X["메타모델 학습에서 제외"]
  M --&gt;|예| R["Ridge 메타모델 학습"]
  R --&gt; P["base 모델은 전체 학습 데이터로 다시 학습해 예측"]</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">class ManualStackingRegressor(BaseEstimator, RegressorMixin):
    def fit(self, X, y):
        X = X.reset_index(drop=True)
        y = np.asarray(y)

        # 1) 폴드별로 base 모델을 새로 학습시켜 OOF 예측 수집
        oof_preds = {name: np.full(len(X), np.nan) for name in self.base_model_names}
        for name in self.base_model_names:
            for train_idx, test_idx in self.cv.split(X):
                fold_model = build_base_model(name, self.target_name)
                fold_model.fit(X.iloc[train_idx], y[train_idx])
                oof_preds[name][test_idx] = fold_model.predict(X.iloc[test_idx])

        # 2) OOF가 없는(맨 앞 구간) 샘플은 메타모델 학습에서 제외
        oof_df = pd.DataFrame(oof_preds)
        valid_mask = oof_df.notna().all(axis=1)
        self.final_estimator_ = clone(self.final_estimator)
        self.final_estimator_.fit(oof_df[valid_mask], y[valid_mask.values])

        # 3) 예측에 쓸 base 모델은 전체 학습 데이터로 다시 학습
        self.final_base_models_ = {
            name: build_base_model(name, self.target_name).fit(X, y)
            for name in self.base_model_names
        }
        return self</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>검증 RMSLE 일반 대여 0.503 · 일반 반납 0.478 · 새싹 대여 0.190 · 새싹 반납 0.193</li>
<li>Voting과 거의 같은 수준 ⇒ 메타모델까지 학습하는 복잡함이 뚜렷한 이득으로 이어지지 않음</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/d3a8f1a411a4836abd2a81172a1392d9_0f68f1a4.png"/></figure>
<hr/>
<h2>3. Voting vs Stacking</h2>
<h3>문제 상황</h3>
<ul>
<li>더 정교한 Stacking이 모든 타깃에서 Voting을 앞설 것이라 예상</li>
</ul>
<h3>결과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>Voting ⇒ Stacking</th><th>차이</th></tr></thead><tbody><tr><th>일반 대여</th><td>0.506 ⇒ 0.503</td><td>0.003</td></tr><tr><th>일반 반납</th><td>0.480 ⇒ 0.478</td><td>0.002</td></tr><tr><th>새싹 대여 · 반납</th><td>0.190대 동일</td><td>없음</td></tr></tbody></table></div>
<ul>
<li>두 base 모델(LightGBM, XGBoost)의 예측 경향이 이미 비슷해 메타모델이 조정할 여지가 작음</li>
<li>차이가 오차 범위 안이라면 학습 시간이 긴 Stacking보다 단순한 Voting 우선</li>
<li>이후 튜닝 리더보드에서 새싹 반납은 RandomForest가 단일 최고 성능 ⇒ 앙상블 base에 없던 RandomForest까지 포함해 타깃별 챔피언을 다시 선정</li>
</ul>
<details class="n-toggle"><summary><h4>챔피언 선정 코드</h4></summary><div class="n-tb"><pre><code class="language-python">SINGLE_CANDIDATE_MODELS = ["LightGBM", "XGBoost", "RandomForest"]

# Voting · Stacking 결과에 단일 모델 3종 결과를 합쳐 타깃별 RMSLE 최저 모델 선택
champion_df = pd.DataFrame(champion_results)
champion_idx = champion_df.groupby("target")["RMSLE"].idxmin()
champion_table = champion_df.loc[champion_idx].sort_values("target").reset_index(drop=True)</code></pre></div></details>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/d3a8f1a411a4836abd2a81172a1392d9_c878f1a4.png"/></figure>
<hr/>
<h2>4. 테스트 데이터는 한 번만</h2>
<h3>문제 상황</h3>
<ul>
<li>검증 데이터로 여러 번 비교 · 선택하다 보면 모델이 검증 데이터에 조금씩 맞춰질 위험</li>
<li>테스트 결과를 보고 다시 튜닝하면 테스트 데이터도 검증 데이터처럼 오염됨</li>
</ul>
<h3>해결</h3>
<ul>
<li>데이터를 시간순으로 Train 60% · Val 20% · Test 20%로 나누고, 모델 선택은 Val 안에서 끝냄</li>
<li>챔피언 모델을 X_train으로 재학습 ⇒ 한 번도 쓰지 않은 X_test로 한 번만 평가 ⇒ <code>FinalTest_{target}</code>로 MLflow 기록</li>
</ul>
<h3>결과</h3>
<ul>
<li>검증 RMSLE 0.19 ~ 0.51대와 비슷할 것이라는 예상보다 좋은 결과</li>
<li>일반 대여 0.503 ⇒ 0.489, 일반 반납 0.478 ⇒ 0.471, 새싹 대여 0.190 ⇒ 0.135, 새싹 반납 0.193 ⇒ 0.136</li>
<li>특히 새싹 타깃에서 크게 개선 ⇒ 처음 보는 기간에서도 안정적인 일반화 성능 확인</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/d3a8f1a411a4836abd2a81172a1392d9_2bb8f1a4.png"/></figure>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">⚠️</div><div class="n-cb"><p>최종 테스트 결과는 보고용으로만 사용하고, 재튜닝이나 모델 교체의 근거로 쓰지 않기</p></div></div>
<h2>5. 타깃별 챔피언과 MLflow 기록</h2>
<h3>최종 챔피언</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>챔피언 모델</th><th>RMSLE</th><th>RMSE</th><th>MAE</th></tr></thead><tbody><tr><th>일반 대여</th><td>Stacking</td><td>0.48941</td><td>2.352</td><td>1.412</td></tr><tr><th>일반 반납</th><td>Stacking</td><td>0.47058</td><td>2.242</td><td>1.350</td></tr><tr><th>새싹 대여</th><td>LightGBM (단일, 튜닝)</td><td>0.13473</td><td>0.263</td><td>0.060</td></tr><tr><th>새싹 반납</th><td>RandomForest (단일, 튜닝)</td><td>0.13567</td><td>0.228</td><td>0.070</td></tr></tbody></table></div>
<ul>
<li>일반 타깃은 Stacking, 새싹 타깃은 단일 모델이 챔피언 ⇒ 앙상블이 항상 이기지는 않음</li>
<li>새싹 반납은 앙상블 base에 없던 RandomForest가 이김 ⇒ 단일 후보까지 넣어 다시 비교한 이유</li>
</ul>
<h3>base 모델에 들어간 best_params</h3>
<p>앙상블은 튜닝 실험의 마지막 run에 저장된 <code>best_params.json</code>을 그대로 불러와 사용</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>일반 대여</th><th>일반 반납</th><th>새싹 대여</th><th>새싹 반납</th></tr></thead><tbody><tr><th>LightGBM</th><td>  • 학습률 0.0262<br/>  • 트리 1,444개<br/>  • 잎 88 · 깊이 11</td><td>  • 학습률 0.0434<br/>  • 트리 3,568개<br/>  • 잎 13 · 깊이 3</td><td>  • 학습률 0.0187<br/>  • 트리 4,706개<br/>  • 잎 31 · 깊이 6</td><td>  • 학습률 0.0302<br/>  • 트리 3,920개<br/>  • 잎 19 · 깊이 6</td></tr><tr><th>XGBoost</th><td>  • 학습률 0.0220<br/>  • 트리 499개 · 깊이 8</td><td>  • 학습률 0.0164<br/>  • 트리 466개 · 깊이 8</td><td>  • 학습률 0.0213<br/>  • 트리 488개 · 깊이 9</td><td>  • 학습률 0.0159<br/>  • 트리 482개 · 깊이 8</td></tr><tr><th>RandomForest</th><td>  • 트리 250개 · 깊이 10</td><td>  • 트리 150개 · 깊이 10</td><td>  • 트리 250개 · 깊이 10</td><td>  • 트리 200개 · 깊이 10</td></tr></tbody></table></div>
<ul>
<li>전체 파라미터는 <a class="n-link" href="#seoul_bike/n/3ac8f1a411a480d8a478c31f4f64a90a">프로젝트 머신러닝</a>의 최종 하이퍼파라미터 표에 정리</li>
</ul>
<h3>MLflow 기록 규칙</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>규칙</th></tr></thead><tbody><tr><th>실험 이름</th><td><code>bike_demand_prediction_ensemble</code> (팀 공통)</td></tr><tr><th>run 이름</th><td>  • <code>Voting_{target}</code> · <code>Stacking_{target}</code><br/>  • 최종 평가 <code>FinalTest_{target}</code><br/>  • 챔피언 요약 <code>Champion_Summary</code></td></tr><tr><th>태그</th><td><code>target</code> · <code>model</code> · <code>author</code> · <code>run_date</code> (최종 평가는 <code>stage=final_test</code> 추가)</td></tr><tr><th>모델 저장</th><td><code>mlflow.sklearn.log_model(..., serialization_format="cloudpickle")</code> ⇒ Supabase <code>mlflow-artifacts</code> 버킷</td></tr></tbody></table></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p>skops(기본 직렬화)는 커스텀 역변환 함수와 LightGBM · XGBoost 객체를 신뢰되지 않은 타입으로 보고 로드를 거부해 cloudpickle로 저장</p></div></div>
<h2>배운 점</h2>
<ul>
<li>정교한 방법이 항상 더 좋은 성능을 내지는 않음 ⇒ 차이가 없다면 단순한 방법 선택</li>
<li>시계열 데이터에는 일반 교차 검증 도구를 그대로 쓰지 말고 시간 순서를 지키는 방식 사용</li>
<li>테스트 데이터는 마지막 관문으로만 남겨 두어야 결과를 믿을 수 있음</li>
</ul>
