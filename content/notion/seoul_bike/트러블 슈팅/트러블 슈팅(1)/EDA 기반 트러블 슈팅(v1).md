---
id: dca8f1a411a482a8a16f0123916ce1b0
제목: EDA 기반 트러블 슈팅(v1)
아이콘: 📁
상위_페이지_id: 43e8f1a411a480a68558de9a9d4b73cd
순서: 670
형식: html
---

<blockquote class="n-quote"><p>외부 요인 수치보다 직전 수요 흐름과 시간 주기가 예측에 더 중요</p></blockquote>
<h2>한눈에 보기</h2>
<pre class="mermaid">flowchart LR
  subgraph P["문제"]
    P1["23시와 0시를&lt;br&gt;먼 값으로 학습"]
    P2["원본 환경 수치의&lt;br&gt;낮은 영향도"]
    P3["직전 수요 흐름&lt;br&gt;미반영"]
  end
  subgraph S["해결"]
    S1["sin · cos&lt;br&gt;주기 변환"]
    S2["도메인 플래그&lt;br&gt;5종"]
    S3["lag · rolling&lt;br&gt;피처"]
  end
  subgraph R["결과"]
    R1["끊김 없는&lt;br&gt;주기 학습"]
    R2["악천후 · 출퇴근&lt;br&gt;신호 포착"]
    R3["트리 모델&lt;br&gt;최상위 중요도"]
  end
  P1 --&gt; S1 --&gt; R1
  P2 --&gt; S2 --&gt; R2
  P3 --&gt; S3 --&gt; R3</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>계산 방식</th><th>의도</th></tr></thead><tbody><tr><th><code>hour_sin</code> · <code>hour_cos</code></th><td>sin · cos(2π × hour ÷ 24)</td><td>23시와 0시를 가까운 값으로 표현</td></tr><tr><th><code>month_sin</code> · <code>month_cos</code></th><td>sin · cos(2π × month ÷ 12)</td><td>12월과 1월을 가까운 값으로 표현</td></tr><tr><th><code>is_rush_hour</code></th><td>7 · 8 · 9 · 18 · 19 · 20시면 1</td><td>출퇴근 시간 표시</td></tr><tr><th><code>pm10_grade</code></th><td>미세먼지 30 · 80 · 150 기준 1 ~ 4등급</td><td>수치 대신 체감 등급</td></tr><tr><th><code>is_bad_weather</code></th><td>비 · 눈이 오거나 미세먼지 3등급 이상이면 1</td><td>타기 어려운 날 표시</td></tr><tr><th><code>flow_to_living_ratio</code></th><td>유동인구 ÷ 생활인구</td><td>머무는 사람 대비 지나가는 사람</td></tr><tr><th><code>infra_density_score</code></th><td>지하철 · 상업 · 교육 · 공원 · 하천 개수 합</td><td>주변 인프라 밀집도</td></tr><tr><th><code>{target}_lag1h</code> · <code>lag24h</code></th><td>1시간 전 · 24시간 전 같은 대여소 수요</td><td>직전 흐름 · 어제 같은 시각</td></tr><tr><th><code>{target}_roll3h_mean</code></th><td>lag1h · lag2h · lag3h 평균</td><td>최근 3시간 추세</td></tr></tbody></table></div>
<hr/>
<h2>1. 시간 주기성</h2>
<h3>문제 상황</h3>
<ul>
<li>23시 ⇒ 0시, 12월 ⇒ 1월로 넘어가는 시점에서 예측 오차 급증</li>
<li>시간을 정수로만 학습해 23과 0을 가장 먼 값으로 인식 ⇒ 실제로는 붙어 있는 시간대를 완전히 다른 패턴으로 예측</li>
</ul>
<h3>해결</h3>
<ul>
<li>시간 · 월을 원 위의 점으로 보고 sin · cos 두 좌표로 변환</li>
<li>23시와 0시가 원 위에서 바로 옆 점이 되어 거리가 가까워짐</li>
</ul>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">df['hour_sin'] = np.sin(2 * np.pi * df['hour'] / 24)
df['hour_cos'] = np.cos(2 * np.pi * df['hour'] / 24)
df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>야간 ⇒ 새벽 수요가 끊기지 않고 이어진 흐름으로 학습</li>
<li>이후 v2에서 <code>month_cos</code>가 새싹 타깃 상위권 피처로 확인</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/dca8f1a411a482a8a16f0123916ce1b0_3588f1a4.png"/></figure>
<hr/>
<h2>2. 외부 요인 도메인 플래그</h2>
<h3>문제 상황</h3>
<ul>
<li>강수량 · 미세먼지 같은 원본 환경 변수의 예측 영향도가 예상보다 낮음</li>
<li>원본 수치는 단순한 증감일 뿐, "자전거 타기 좋은 날인지" 같은 이용자 맥락을 모델이 알 수 없음</li>
</ul>
<h3>해결</h3>
<ul>
<li>사람이 자전거를 탈지 판단하는 기준으로 수치를 범위 · 조건으로 묶은 플래그 설계</li>
<li><code>is_bad_weather</code>는 비 · 눈 · 미세먼지 중 하나라도 나쁘면 1</li>
</ul>
<pre class="mermaid">flowchart LR
  A["precipitation &gt; 0"] --&gt; D{"하나라도&lt;br&gt;해당"}
  B["snowfall &gt; 0"] --&gt; D
  C["pm10_grade ≥ 3"] --&gt; D
  D --&gt;|예| Y["is_bad_weather = 1"]
  D --&gt;|아니오| N["is_bad_weather = 0"]</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">df['is_rush_hour'] = df['hour'].isin([7, 8, 9, 18, 19, 20]).astype(int)

df['pm10_grade'] = pd.cut(
    df['pm10'], bins=[-np.inf, 30, 80, 150, np.inf], labels=[1, 2, 3, 4]
).astype(float)

df['is_bad_weather'] = (
    (df['precipitation'] &gt; 0) | (df['snowfall'] &gt; 0) | (df['pm10_grade'] &gt;= 3)
).astype(int)

df['flow_to_living_ratio'] = (df['flwpop_tot'] / df['lvgpop_tot']).replace([np.inf, -np.inf], np.nan).fillna(0)

df['infra_density_score'] = (
    df['subway_cnt_300m'] + df['biz_cnt_300m'] + df['edu_cnt_500m']
    + df['park_cnt_500m'] + df['river_cnt_1km']
)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>악천후 · 출퇴근처럼 수요가 크게 바뀌는 조건을 모델이 명확하게 포착</li>
<li>중요도 수치는 낮아도 수요가 급감하는 상황을 알려 주는 신호 역할</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/dca8f1a411a482a8a16f0123916ce1b0_44b8f1a4.png"/></figure>
<hr/>
<h2>3. 과거 수요 참조</h2>
<h3>문제 상황</h3>
<ul>
<li>처음에는 현재 시점의 기상 · 환경 변수만으로 다음 시간 수요를 예측할 수 있다고 가정</li>
<li>그러나 환경 조건이 같아도 직전 수요 흐름에 따라 결과가 크게 달라짐</li>
<li>환경 변수만 쓰는 모델은 수요가 이어지는 흐름(시계열 관성)을 학습하지 못함</li>
</ul>
<h3>해결</h3>
<ul>
<li>"현재 수요는 과거 흐름이 쌓인 결과"라는 관점으로 과거 수요 피처 직접 설계</li>
</ul>
<pre class="mermaid">flowchart LR
  L1["lag1h&lt;br&gt;1시간 전"] --&gt; M["roll3h_mean&lt;br&gt;3시간 평균"]
  L2["lag2h&lt;br&gt;2시간 전"] --&gt; M
  L3["lag3h&lt;br&gt;3시간 전"] --&gt; M
  L24["lag24h&lt;br&gt;어제 같은 시각"] --&gt; F["모델 입력"]
  M --&gt; F
  L1 --&gt; F</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">shifts = [1, 2, 3, 24, 168]
for h in shifts:
    temp_df = lag_base_df.copy()
    # 시간 인덱스를 h시간 뒤로 밀어 과거 값을 현재 행에 맞춤
    temp_df.index = temp_df.index.set_levels(
        temp_df.index.levels[1] + pd.Timedelta(hours=h), level=1
    )
    temp_df.columns = [f'{col}_lag{h}h' for col in rent_target_cols]

for col in rent_target_cols:
    l1, l2, l3 = f'{col}_lag1h', f'{col}_lag2h', f'{col}_lag3h'
    df[f'{col}_roll3h_mean'] = df[[l1, l2, l3]].mean(axis=1)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>변동이 큰 상황에서도 수요 관성을 참고해 안정적으로 예측</li>
<li>lag · rolling 피처가 트리 모델 최상위 중요도를 차지하며 예측의 기본 뼈대 역할</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/dca8f1a411a482a8a16f0123916ce1b0_0818f1a4.png"/></figure>
<hr/>
<h2>4. 피처 중요도 확인</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>상위 피처</th><th>해석</th></tr></thead><tbody><tr><th>공통</th><td>  • <code>sprout_rent_cnt_roll3h_mean</code><br/>  • <code>{target}_lag1h</code><br/>  • <code>{target}_lag24h</code><br/>  • <code>{target}_roll3h_mean</code></td><td>직전 수요 흐름이 가장 강한 신호</td></tr><tr><th>트리 모델</th><td>  • lag · rolling 계열</td><td>시계열 연속성이 중요</td></tr><tr><th>선형 모델</th><td>  • <code>flwpop_{age}</code><br/>  • <code>month</code> · <code>month_sin</code> · <code>month_cos</code></td><td>정적인 상태 · 인구 특성이 중요</td></tr><tr><th>중요도 낮음</th><td>  • <code>biz_cnt_300m</code> · <code>park_cnt_500m</code><br/>  • <code>snowfall</code><br/>  • <code>is_holiday</code> · <code>is_weekend</code><br/>  • <code>pm10_grade</code></td><td>직관적으로는 중요해 보이지만 실제 패턴에서는 영향 작음</td></tr></tbody></table></div>
<h2>5. 이후 반영</h2>
<ul>
<li>추세를 담는 lag · rolling 피처 위주로 확장 ⇒ v2 변동성, v3 1주일 전 수요로 이어짐</li>
<li>중요도가 낮은 원본 컬럼 6개는 파생변수 생성 후 학습 데이터에서 제거 (<code>biz_cnt_300m</code>, <code>park_cnt_500m</code>, <code>snowfall</code>, <code>is_holiday</code>, <code>is_weekend</code>, <code>pm10_grade</code>)</li>
<li>제거한 원본 값도 파생변수 계산에는 그대로 사용 (예: <code>snowfall</code> ⇒ <code>is_bad_weather</code>, <code>is_weekend</code> ⇒ <code>day_type</code> · 시너지 변수)</li>
</ul>
<h2>6. 최종 모델에서 다시 확인</h2>
<p>MLflow 튜닝 실험(<code>bike_demand_prediction_tuning</code>)이 Supabase에 남긴 피처 중요도 그래프 기준</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>v1 피처</th><th>최종 튜닝 모델에서의 위치</th></tr></thead><tbody><tr><th><code>lag1h</code> · <code>lag24h</code></th><td>XGBoost 일반 대여 · 반납 모두 2 · 3위 (1위는 타깃 인코딩)</td></tr><tr><th><code>roll3h_mean</code></th><td>  • 일반 반납 5위 · 일반 대여 6위<br/>  • 새싹 대여는 반대편(새싹 반납) <code>roll3h_mean</code>이 2위</td></tr><tr><th><code>month_sin</code> · <code>month_cos</code></th><td>  • <code>month_cos</code> 일반 반납 Top 10 (10위)<br/>  • <code>month_sin</code> 새싹 반납 Top 10 (10위)</td></tr><tr><th><code>hour_sin</code></th><td>베이스라인 LightGBM 일반 대여 분기 횟수 Top 10 (8위)</td></tr><tr><th><code>is_bad_weather</code></th><td>튜닝된 RandomForest 새싹 반납 하위 10개</td></tr></tbody></table></div>
<ul>
<li>과거 수요 참조(lag · rolling)는 최종 모델까지 핵심 신호로 유지</li>
<li>원본 기상 수치(<code>precipitation</code> · <code>temperature</code>)는 Top 10에 남고, 이진 플래그인 <code>is_bad_weather</code>는 하위권</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/556999428113252672/f06c5523be574b71aa5cd83e7e3ea777/artifacts/feature_importances/XGBoost_general_rent_cnt_3_feature_importance.png"/><figcaption class="n-cap">튜닝된 XGBoost 일반 대여 Top 10 (MLflow 아티팩트)</figcaption></figure>
