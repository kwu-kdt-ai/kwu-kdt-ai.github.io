---
id: 4788f1a411a483cc9fa781a04f85a387
제목: EDA 기반 트러블 슈팅(v5)
아이콘: /notion/icons/search_gray.svg
상위_페이지_id: 43e8f1a411a480a68558de9a9d4b73cd
순서: 690
형식: html
---

<blockquote class="n-quote"><p>사람이 규칙을 짜서 곱한 변수보다 과거 데이터의 통계 평균(타겟 인코딩)이 더 안정적</p></blockquote>
<h2>한눈에 보기</h2>
<pre class="mermaid">flowchart LR
  B["Baseline&lt;br&gt;RMSLE 0.724"] --&gt;|"시너지 변수"| S["0.644"]
  S --&gt;|"타겟 인코딩"| T["0.582"]</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>계산 방식</th><th>결과</th></tr></thead><tbody><tr><th><code>is_biz_hour</code></th><td>평일 9 ~ 18시면 1</td><td>시너지 변수 재료</td></tr><tr><th><code>synergy_biz_weekday</code></th><td>300m 안 상업시설 수 × <code>is_biz_hour</code></td><td>모든 모델 최하위권</td></tr><tr><th><code>leisure_infra_cnt</code></th><td>500m 안 공원 수 + 1km 안 하천 수</td><td>중요도 0.0000</td></tr><tr><th><code>synergy_leisure_weekend</code></th><td><code>leisure_infra_cnt</code> × 주말 여부</td><td>관련 피처 중 1위 (0.0189)</td></tr><tr><th><code>{target}_station_dow_hour_mean</code></th><td>학습 구간의 대여소, 요일, 시간대별 타깃 평균</td><td>RMSLE 0.644 ⇒ 0.582</td></tr></tbody></table></div>
<hr/>
<h2>1. 인프라 시너지</h2>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_c7a8f1a4.png"/></figure>
<h3>문제 상황</h3>
<ul>
<li>처음에는 상업시설 수(<code>biz_cnt_300m</code>) 및 공원 수(<code>park_cnt_500m</code>) 같은 주변 인프라와 시간 및 요일 정보를 각각 독립 피처로 투입</li>
<li>인프라가 풍부할수록 유동인구가 많아 기본 수요가 높고, 시간 정보와 함께 쓰면 시간대별 기본 수요를 설명할 것이라 예상</li>
<li>실제로는 "이 인프라가 특정 시간대에 어떤 의미인지"를 모델이 스스로 연산해 내지 못하고, 트리 모델에서 과적합 및 학습 비효율 일부 발생</li>
<li>개수 나열만으로는 직장인의 평일 상권 이동, 나들목 방문객의 주말 여가 같은 행동 패턴을 전달하기 어려움</li>
</ul>
<h3>해결</h3>
<ul>
<li>도메인 지식을 바탕으로 시간 조건과 인프라를 곱한 교차 시너지 변수 설계</li>
</ul>
<pre class="mermaid">flowchart LR
  P["park_cnt_500m"] --&gt; L["leisure_infra_cnt&lt;br&gt;여가 인프라 합"]
  R["river_cnt_1km"] --&gt; L
  L --&gt; S["synergy_leisure_weekend"]
  W["is_weekend&lt;br&gt;주말 1 및 평일 0"] --&gt; S
  B["biz_cnt_300m"] --&gt; SB["synergy_biz_weekday"]
  H["is_biz_hour&lt;br&gt;평일 9~18시"] --&gt; SB</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">df['is_biz_hour'] = (df['hour'].between(9, 18) &amp; (df['is_weekend'] == 0)).astype(int)
df['synergy_biz_weekday'] = df['biz_cnt_300m'] * df['is_biz_hour']

df['leisure_infra_cnt'] = df['park_cnt_500m'] + df['river_cnt_1km']
df['synergy_leisure_weekend'] = df['leisure_infra_cnt'] * df['is_weekend']</code></pre></div></details>
<h3>데이터 확인</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>평균 대여량</th></tr></thead><tbody><tr><th>평일 및 일반 지역</th><td>2.1건</td></tr><tr><th>평일 및 여가 인프라 인근</th><td>3.4건</td></tr><tr><th>주말 및 여가 인프라 인근</th><td>7.8건</td></tr></tbody></table></div>
<ul>
<li>평일 및 주말 차이나 인프라 근접 차이 하나만으로는 설명되지 않는 급증 ⇒ 두 조건이 겹칠 때 수요가 크게 늘어남</li>
</ul>
<h3>결과</h3>
<ul>
<li><code>synergy_leisure_weekend</code> 중요도 0.0189로 관련 피처 중 1위, XGBoost 기준 전체 중요도 1위</li>
<li>같은 여가 인프라 정보인 <code>leisure_infra_cnt</code>(0.0000), 하천 단독 변수 <code>river_cnt_1km</code>(0.0008)보다 훨씬 높음</li>
<li>같은 정보라도 주말이라는 시간 맥락과 결합할 때 비로소 주말 나들이 수요를 잡는 핵심 변수로 작동</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_6278f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_c298f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_2778f1a4.png"/></figure>
<hr/>
<h2>2. 타겟 인코딩</h2>
<h3>문제 상황</h3>
<ul>
<li>시너지 변수 도입 후 검증 RMSLE는 0.724 ⇒ 0.644로 전체적으로 개선</li>
<li>하지만 <code>synergy_biz_weekday</code>처럼 사람이 규칙을 짠 피처는 요일 및 시간 조건에 따라 값이 갑자기 0으로 떨어지는 단절이 생기고, 여러 모델에서 중요도 최하위권</li>
<li>사람이 유추한 곱셈 규칙이 데이터 연속성을 해치고 학습을 복잡하게 만드는 노이즈로 작용</li>
</ul>
<h3>해결</h3>
<ul>
<li>복잡한 교차 곱셈 대신 과거 데이터의 통계 평균을 그대로 넣는 타겟 인코딩 도입</li>
<li>타겟 인코딩 방식
<ul>
<li>station_id, hour, is_weekend를 그룹화하여 4가지 타겟(일반/새싹 대여/반납 건수)의 평균 산출</li>
<li>Train set에서만 집계하여 데이터 누수(Leakage) 방지</li>
</ul>
</li>
<li>최종 레포 코드는 주말 여부 대신 요일(<code>day_of_week</code>)로 묶고, 값이 없으면 한 단계씩 넓은 평균으로 채움</li>
<li>예시: "A 대여소에서 화요일 오후 6시에 평균 몇 대가 빌려졌는지"를 피처로 제공</li>
</ul>
<pre class="mermaid">flowchart TD
  T["학습 구간&lt;br&gt;시간순 앞 60%만 사용"] --&gt; P{"대여소, 요일, 시간대&lt;br&gt;평균이 있는가"}
  P --&gt;|예| V1["그 평균 사용"]
  P --&gt;|아니오| F{"대여소 및 시간대&lt;br&gt;평균이 있는가"}
  F --&gt;|예| V2["그 평균 사용"]
  F --&gt;|아니오| V3["전체 평균 사용"]</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python"># 미래 데이터 참조 방지: 시간순 앞 60%(학습 구간)만으로 평균 계산
train_only_df = df_sorted.iloc[:train_end].copy()
group_cols = ['station_id', 'day_of_week', 'hour']

for target in TARGET_COLUMNS:
    col = f'{target}_station_dow_hour_mean'
    target_mean = train_only_df.groupby(group_cols)[target].mean().reset_index()
    df_sorted = pd.merge(df_sorted, target_mean.rename(columns={target: col}), on=group_cols, how='left')

    # 값이 없으면 대여소 및 시간대 평균 ⇒ 전체 평균 순서로 채움
    fallback_mean = train_only_df.groupby(['station_id', 'hour'])[target].mean().reset_index()
    ...
    df_sorted[col] = df_sorted[col].fillna(train_only_df[target].mean())</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>검증 RMSLE 0.724 (Baseline) ⇒ 0.644 (시너지 변수) ⇒ 0.582 (타겟 인코딩)으로 피처가 고도화될수록 단계적으로 감소</li>
<li>오차 변동 폭이 줄어 학습 안정성 개선</li>
<li>학습 효율을 떨어뜨리던 복잡한 교차 변수와 실효성 낮은 단일 인프라 피처는 제거 대상으로 분류</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_a448f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_3de8f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_d548f1a4.png"/></figure>
<hr/>
<h2>3. 최적화 액션 플랜</h2>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/4788f1a411a483cc9fa781a04f85a387_a1b8f1a4.png"/></figure>
<h2>최종 모델에서 다시 확인</h2>
<p>MLflow 실험이 Supabase에 남긴 피처 중요도 그래프 기준</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>v5 피처</th><th>MLflow 그래프에서의 위치</th></tr></thead><tbody><tr><th><code>{target}_station_dow_hour_mean</code></th><td>  • 튜닝된 XGBoost 4개 타깃 모두 1위 (일반 반납 약 0.35, 일반 대여 약 0.26, 새싹 반납 약 0.17, 새싹 대여 약 0.09)<br/>  • 튜닝된 RandomForest 새싹 반납 1위 (약 0.31)<br/>  • 베이스라인 LightGBM 일반 대여 분기 횟수 1위</td></tr><tr><th><code>synergy_biz_weekday</code></th><td>튜닝된 RandomForest 새싹 반납 최하위 (중요도 약 0)</td></tr><tr><th><code>is_biz_hour</code></th><td>튜닝된 RandomForest 새싹 반납 하위 10개</td></tr></tbody></table></div>
<ul>
<li>타깃 인코딩이 모든 모델 및 타깃에서 가장 강한 피처로 자리 잡음 ⇒ RMSLE 0.644 ⇒ 0.582 개선과 같은 흐름</li>
<li>사람이 규칙을 짠 상권 시너지는 최종 모델에서도 거의 쓰이지 않음</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/556999428113252672/6ef834e462bf4d14ab639839acf09ebe/artifacts/feature_importances/XGBoost_sprout_rtn_cnt_3_feature_importance.png"/><figcaption class="n-cap">튜닝된 XGBoost 새싹 반납 Top 10 (MLflow 아티팩트)</figcaption></figure>
<h2>배운 점</h2>
<ul>
<li><code>leisure_infra_cnt</code>는 v3 <code>is_riverside_park</code>와 겹치고 중요도도 낮아 제거될 뻔했지만, <code>synergy_leisure_weekend</code>를 만드는 재료라 유지</li>
<li>누수 방지 원칙을 지키면서 과거 데이터의 통계 평균을 단순한 구조로 넣는 것이 사람이 가공한 교차 변수보다 효과적</li>
</ul>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p>최종 레포(<code>serving/constant.py</code>)에는 <code>synergy_biz_weekday</code>와 <code>leisure_infra_cnt</code>도 피처로 남아 있음</p></div></div>
