---
id: 5dc8f1a411a48312bf7f81a5aab693a2
제목: EDA 기반 트러블 슈팅(v2)
아이콘: /notion/icons/search_gray.svg
상위_페이지_id: 43e8f1a411a480a68558de9a9d4b73cd
순서: 700
형식: html
---

<blockquote class="n-quote"><p>수요의 평균 흐름에 출렁임(변동성)을 더하자 4개 타깃 모두에서 중요도 1위, 기온 및 계절 플래그는 기존 변수로 충분</p></blockquote>
<h2>한눈에 보기</h2>
<pre class="mermaid">flowchart LR
  subgraph P["시도"]
    P1["rolling_std_3h&lt;br&gt;변동성"]
    P2["is_extreme_temp&lt;br&gt;극한 기온"]
    P3["is_season_change&lt;br&gt;환절기"]
  end
  subgraph R["결과"]
    R1["4개 타깃&lt;br&gt;중요도 1위"]
    R2["최하위권&lt;br&gt;temperature로 충분"]
    R3["하위권&lt;br&gt;month_cos만 유효"]
  end
  P1 --&gt; R1
  P2 --&gt; R2
  P3 --&gt; R3</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>계산 방식</th><th>결과</th></tr></thead><tbody><tr><th><code>{target}_rolling_std_3h</code></th><td>lag1h, lag2h, lag3h 표준편차</td><td>4개 타깃 중요도 1위</td></tr><tr><th><code>is_extreme_temp</code></th><td>기온 0도 이하 또는 30도 이상이면 1</td><td>최하위권</td></tr><tr><th><code>is_season_change</code></th><td>환절기 월이면 1</td><td>하위권 (0.01 ~ 0.04)</td></tr><tr><th><code>is_long_weekend</code></th><td>공휴일이면서 주말이면 1</td><td>중요도 낮음</td></tr><tr><th><code>day_type</code></th><td>평일 0, 주말 1, 공휴일 2</td><td>중요도 낮음</td></tr></tbody></table></div>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_1ea8f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_6398f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_84e8f1a4.png"/></figure>
<hr/>
<h2>1. 수요 변동성</h2>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_1aa8f1a4.png"/></figure>
<h3>문제 상황</h3>
<ul>
<li>처음에는 기상 및 인프라 환경이 수요를 결정하는 핵심 지표라고 가정</li>
<li>초기 모델에서 환경 변수 중요도가 낮게 나오면서, 직전 시간대 수요 흐름이 더 핵심이라는 쪽으로 가설 수정</li>
<li>v1의 <code>roll3h_mean</code>은 수요가 어느 방향으로 움직이는지(추세)만 알려 줌</li>
<li>추세가 같아도 그 흐름이 안정적인지, 크게 출렁이는지에 따라 다음 시간 수요가 달라짐 ⇒ 평균만으로는 불안정성을 설명 불가</li>
</ul>
<h3>해결</h3>
<ul>
<li>평균 옆에 표준편차를 두어 "지금 수요가 안정적인가, 불안정한가"라는 정보를 추가</li>
</ul>
<pre class="mermaid">flowchart LR
  L["직전 3시간 수요&lt;br&gt;lag1h, lag2h, lag3h"] --&gt; M["평균&lt;br&gt;roll3h_mean"]
  L --&gt; S["표준편차&lt;br&gt;rolling_std_3h"]
  M --&gt; Q1["수요가 어느 방향으로&lt;br&gt;움직이는지"]
  S --&gt; Q2["수요가 얼마나&lt;br&gt;출렁이는지"]</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">for col in rent_target_cols:
    l1, l2, l3 = f'{col}_lag1h', f'{col}_lag2h', f'{col}_lag3h'
    df[f'{col}_roll3h_mean'] = df[[l1, l2, l3]].mean(axis=1)
    df[f'{col}_rolling_std_3h'] = df[[l1, l2, l3]].std(axis=1).fillna(0)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li><code>rolling_std_3h</code>가 4개 타깃(일반/새싹, 대여/반납) 모두에서 중요도 1위</li>
<li>XGBoost 및 LightGBM 모두 RMSLE 개선</li>
<li>최종 레포에서는 같은 방식으로 직전 24시간 평균, 표준편차(<code>roll24h_mean</code> 및 <code>roll24h_std</code>)까지 확장</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_e808f1a4.png"/></figure>
<p>[그림1] 4개 타깃 모두에서 확인한 변동성 지표의 중요도</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_7dc8f1a4.png"/></figure>
<p>[그림2] 파생변수 도입에 따른 모델별 RMSLE 개선 추이</p>
<hr/>
<h2>2. 극한 기온</h2>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_ef28f1a4.png"/></figure>
<h3>문제 상황</h3>
<ul>
<li>수요는 미세한 기온 변화보다 30도 이상 및 0도 이하 같은 극단적인 날씨에 크게 줄어들 것이라 예상</li>
<li>외부 체감온도 데이터를 새로 모으기보다 기존 기온 데이터에서 극단값만 골라내기로 결정</li>
</ul>
<h3>해결</h3>
<ul>
<li>극단값 플래그 <code>is_extreme_temp</code> 추가 ⇒ 수요가 급감하는 기온 기준을 모델에 직접 표시</li>
</ul>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">df['is_extreme_temp'] = (
    (df['temperature'] &lt;= 0) | (df['temperature'] &gt;= 30)
).astype(int)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>예상과 달리 <code>is_extreme_temp</code> 중요도는 전체 피처 중 최하위권</li>
<li>가설이 틀린 것이 아니라 트리 모델(XGBoost, LightGBM)이 연속형 <code>temperature</code>만으로 "몇 도를 넘으면 수요가 급감하는지" 기준을 이미 스스로 찾아 분기</li>
<li>사람이 0, 1로 나눠 준 보조 변수의 필요성이 낮았던 것</li>
<li>성능을 끌어올리지는 못했지만, 베이스라인 트리 모델이 기온의 비선형 패턴을 이미 잘 학습하고 있다는 근거 확보</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_0978f1a4.png"/></figure>
<p>[그림3] 극한 기온 변수 검증: 베이스라인 모델의 비선형 학습 성능 분석</p>
<hr/>
<h2>3. 계절 전환</h2>
<h3>문제 상황</h3>
<ul>
<li>날씨가 오락가락하는 환절기에는 수요 변동이 클 것이라 예상</li>
<li>v1의 <code>month_sin</code> 및 <code>month_cos</code>에 환절기 플래그 <code>is_season_change</code>를 더하면 계절 패턴을 더 세밀하게 학습할 것이라 가정</li>
</ul>
<h3>결과</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>일반 타깃</th><th>새싹 타깃</th></tr></thead><tbody><tr><th><code>is_season_change</code></th><td>하위권</td><td>하위권</td></tr><tr><th><code>month_sin</code></th><td>하위권</td><td>하위권</td></tr><tr><th><code>month_cos</code></th><td>중위권 (0.14 ~ 0.17)</td><td>상위권 (0.36 ~ 0.39, 파생변수 12개 중 3 ~ 4위)</td></tr></tbody></table></div>
<h3>원인</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>축</th><th>가장 큰 달</th><th>가장 작은 달</th><th>수요와의 관계</th></tr></thead><tbody><tr><th><code>month_cos</code></th><td>12월 및 1월 (겨울)</td><td>6월 (여름)</td><td>여름 ⇔ 겨울 차이는 대여량과 바로 연결</td></tr><tr><th><code>month_sin</code></th><td>3월 (봄)</td><td>9월 (가을)</td><td>봄 및 가을은 둘 다 타기 좋아 차이가 작음</td></tr></tbody></table></div>
<ul>
<li>새싹(신규 및 체험) 이용자는 날씨 좋을 때 타는 여가 수요라 여름 ⇔ 겨울 축에 더 크게 좌우 ⇒ 새싹 타깃에서 <code>month_cos</code>가 강하게 작동</li>
<li>일반 이용자는 출퇴근 등 생활 목적이 있어 날씨가 다소 궂어도 꾸준히 이용</li>
<li><code>is_season_change</code>는 트리 모델이 <code>month</code> 및 <code>temperature</code> 조합으로 이미 학습하고 있어 추가 기여가 작음</li>
</ul>
<h3>결론</h3>
<ul>
<li><code>is_season_change</code> 및 <code>month_sin</code> 제거, 새싹 타깃에 기여한 <code>month_cos</code>만 남기는 선별적 정리</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5dc8f1a411a48312bf7f81a5aab693a2_2498f1a4.png"/></figure>
<p>[그림4] 계절성 변수(month_sin 및 month_cos) 기여도 분석과 선별적 제거</p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p>최종 레포(<code>serving/constant.py</code>)에는 <code>is_season_change</code>와 <code>month_sin</code>이 피처로 남아 있고, 환절기 월은 3, 5, 9, 11월로 계산됨</p></div></div>
<hr/>
<h2>4. 날짜 유형</h2>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">df['is_long_weekend'] = (df['is_holiday'] &amp; df['is_weekend']).astype(int)

df['day_type'] = np.where(
    df['is_holiday'] == 1, 2,
    np.where(df['is_weekend'] == 1, 1, 0)
)</code></pre></div></details>
<ul>
<li><code>day_type</code> 및 <code>is_long_weekend</code>는 데이터 안에서 해당 날짜 비중이 작거나 다른 변수에 묻혀 중요도 낮음</li>
<li>달력 정보보다 대여소별로 수요가 얼마나 출렁이는지가 급격한 수요 변화를 잡는 데 더 유효</li>
</ul>
<h2>5. 최종 모델에서 다시 확인</h2>
<p>MLflow 실험이 Supabase에 남긴 피처 중요도 그래프 기준</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>v2 피처</th><th>최종 튜닝 모델에서의 위치</th></tr></thead><tbody><tr><th><code>rolling_std_3h</code></th><td>  • XGBoost 새싹 대여 5위 (새싹 반납 <code>rolling_std_3h</code>)<br/>  • 같은 방식으로 확장한 <code>roll24h_mean</code>은 새싹 대여 3위 및 새싹 반납 2위</td></tr><tr><th><code>month_cos</code></th><td>XGBoost 일반 반납 Top 10 (10위)</td></tr><tr><th><code>month_sin</code></th><td>XGBoost 새싹 반납 Top 10 (10위)</td></tr><tr><th><code>day_type</code></th><td>베이스라인 LightGBM 일반 대여 분기 횟수 Top 10 (7위)</td></tr><tr><th><code>is_extreme_temp</code>, <code>is_season_change</code>, <code>is_long_weekend</code></th><td>튜닝된 RandomForest 새싹 반납 하위 10개</td></tr></tbody></table></div>
<ul>
<li>기온 및 계절 플래그가 하위권이라는 EDA 결론은 최종 모델에서도 같음</li>
<li><code>month_sin</code>은 새싹 반납에서 Top 10에 들어 문서의 "하위권" 결론과 일부 다름 ⇒ 최종 피처 목록에 남아 있는 것과도 연결</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/556999428113252672/038063e467f24ffc8017fd021520a12f/artifacts/feature_importances/XGBoost_sprout_rent_cnt_3_feature_importance.png"/><figcaption class="n-cap">튜닝된 XGBoost 새싹 대여 Top 10 (MLflow 아티팩트)</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/556999428113252672/f883836775db43dea550594569e8b61e/artifacts/feature_importances/RandomForest_sprout_rtn_cnt.png"/><figcaption class="n-cap">튜닝된 RandomForest 새싹 반납 Top 10 및 Bottom 10 (MLflow 아티팩트)</figcaption></figure>
<h2>배운 점</h2>
<ul>
<li>같은 정보를 사람이 플래그로 다시 만들어 주는 것보다, 모델이 아직 모르는 정보(변동성)를 주는 것이 효과적</li>
<li>실패한 변수도 "기존 피처가 이미 그 패턴을 담고 있다"는 검증 결과로 의미가 있음</li>
</ul>
