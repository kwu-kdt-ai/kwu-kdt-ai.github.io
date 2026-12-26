---
id: da08f1a411a4824bbd8981d54466a1b5
제목: EDA 기반 트러블 슈팅(v3)
아이콘: /notion/icons/search_gray.svg
상위_페이지_id: 43e8f1a411a480a68558de9a9d4b73cd
순서: 670
형식: html
---

<blockquote class="n-quote"><p>변수를 나열하는 것보다 변수 사이의 관계(교집합)와 과거의 실제 행동을 직접 알려 주는 것이 효과적</p></blockquote>
<h2>한눈에 보기</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>계산 방식</th><th>결과</th></tr></thead><tbody><tr><th><code>is_riverside_park</code></th><td>500m 안에 공원이 있고 1km 안에 하천이 있으면 1</td><td>평균 대여 4.15건 ⇒ 7.82건 (약 2배)</td></tr><tr><th><code>{target}_lag168h</code></th><td>168시간(1주일) 전 같은 대여소 수요</td><td>Gain 기준 중요도 Top 4</td></tr></tbody></table></div>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/da08f1a411a4824bbd8981d54466a1b5_21b8f1a4.png"/></figure>
<hr/>
<h2>1. 공간 교집합</h2>
<h3>문제 상황</h3>
<ul>
<li>처음에는 대여소 근처에 공원이 많거나 강이 가까우면 수요가 높을 것이라 보고, 공원 수 및 강 거리를 각각 투입</li>
<li>모델은 두 값을 따로 떨어진 숫자로만 인식 ⇒ 공원이 많아도 강과 멀면 레저 수요가 적은데 이를 구분하지 못해 예측 오차 발생</li>
<li>개수 및 거리 같은 단순 수치로는 "자전거 타기 좋은 수변 공원인지"라는 공간 맥락 전달 불가</li>
</ul>
<h3>해결</h3>
<ul>
<li>두 조건을 동시에 만족할 때만 1이 되는 교집합 변수 설계 ⇒ "레저형 수요가 생기는 특별한 공간"이라는 의미를 직접 표시</li>
</ul>
<pre class="mermaid">flowchart LR
  A["park_cnt_500m &gt; 0&lt;br&gt;500m 안 공원"] --&gt; C{"두 조건&lt;br&gt;모두 충족"}
  B["river_cnt_1km &gt; 0&lt;br&gt;1km 안 하천"] --&gt; C
  C --&gt;|예| Y["is_riverside_park = 1&lt;br&gt;평균 대여 7.82건"]
  C --&gt;|아니오| N["is_riverside_park = 0&lt;br&gt;평균 대여 4.15건"]</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">df['is_riverside_park'] = (
    (df['park_cnt_500m'] &gt; 0) &amp; (df['river_cnt_1km'] &gt; 0)
).astype(int)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>2024년 전체 실제 대여 이력 기준, 공원 인근이나 강변 중 하나만 해당하는 일반 지역은 평균 4.15건, 수변공원 교집합 지역은 평균 7.82건</li>
<li>레저 수요가 약 2배 높은 공간을 하나의 변수로 구분</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/da08f1a411a4824bbd8981d54466a1b5_9738f1a4.png"/></figure>
<p>[그림1] 수변공원 교집합 변수에 따른 레저 수요 설명력</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/da08f1a411a4824bbd8981d54466a1b5_80f8f1a4.png"/></figure>
<hr/>
<h2>2. 1주일 전 수요</h2>
<h3>문제 상황</h3>
<ul>
<li>처음에는 날짜 및 요일을 범주형으로 넣으면 요일별 대여 패턴을 자연스럽게 학습할 것이라 예상</li>
<li>모델은 전체 경향만 잡고, 특정 요일 및 시간대에 반복되는 대여소별 급증 패턴은 놓친 채 평균값에 수렴</li>
<li><code>dayofweek</code> 및 <code>month</code> 같은 이름표만으로는 "지난주 같은 시간에 사람들이 어떻게 탔는지"를 기억하지 못함 (기존 방식에서 중요도 15위 밖)</li>
</ul>
<h3>해결</h3>
<ul>
<li>정확히 1주일 전 같은 시간의 실제 대여량 <code>lag168h</code> (<code>general_rent_cnt_lag168h</code> 등) 추가</li>
<li>"지난주 이때 많이 탔으면 이번 주 이때도 많이 탄다"는 이용 습관을 직접 학습</li>
</ul>
<pre class="mermaid">flowchart LR
  W1["지난주 화요일 18시&lt;br&gt;실제 대여량"] --&gt;|"168시간 뒤로 이동"| W2["이번 주 화요일 18시&lt;br&gt;lag168h 값"]
  W2 --&gt; M["모델 입력"]
  D["day_of_week 및 month&lt;br&gt;범주형 이름표"] -.-&gt;|"중요도 15위 밖"| M</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">shifts = [1, 2, 3, 24, 168]   # 168 = 24시간 × 7일
for h in shifts:
    temp_df = lag_base_df.copy()
    temp_df.index = temp_df.index.set_levels(
        temp_df.index.levels[1] + pd.Timedelta(hours=h), level=1
    )
    temp_df.columns = [f'{col}_lag{h}h' for col in rent_target_cols]</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>범주형 방식에서는 밀려나 있던 시간 이동 변수가 트리 모델 Gain 기준 중요도 Top 4로 진입</li>
<li>4개 타깃 모두에 같은 방식으로 적용 (<code>{target}_lag168h</code>)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/da08f1a411a4824bbd8981d54466a1b5_7938f1a4.png"/></figure>
<p>[그림2] 1주일 전 같은 시간대 데이터(<code>lag168h</code>)의 설명력</p>
<h2>최종 모델에서 다시 확인</h2>
<p>MLflow 실험이 Supabase에 남긴 피처 중요도 그래프 기준</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>v3 피처</th><th>최종 튜닝 모델에서의 위치</th></tr></thead><tbody><tr><th><code>lag168h</code></th><td>XGBoost 일반 대여 및 일반 반납 모두 4위 (중요도 약 0.09)</td></tr><tr><th><code>is_riverside_park</code></th><td>튜닝된 RandomForest 새싹 반납 하위 10개</td></tr></tbody></table></div>
<ul>
<li>1주일 전 수요는 최종 모델에서도 일반 타깃의 핵심 신호로 유지</li>
<li>수변공원 여부는 대여량 차이(4.15건 ⇒ 7.82건)는 뚜렷했지만, 최종 트리 모델 순위는 낮음 (대여소별 타깃 인코딩이 공간 특성을 함께 담는 것으로 추정)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/556999428113252672/a2d3cb02714e479f94ce83196de780a0/artifacts/feature_importances/XGBoost_general_rtn_cnt_3_feature_importance.png"/><figcaption class="n-cap">튜닝된 XGBoost 일반 반납 Top 10 (MLflow 아티팩트)</figcaption></figure>
<h2>배운 점</h2>
<ul>
<li>공간: 여러 조건의 관계를 정의해 의미 있는 맥락을 만들어 주는 것이 모델의 이해도를 높임</li>
<li>시간: 범주 분류보다 과거의 실제 행동 수치를 시계열로 직접 넣어 주는 것이 정확도 향상에 효과적</li>
</ul>
