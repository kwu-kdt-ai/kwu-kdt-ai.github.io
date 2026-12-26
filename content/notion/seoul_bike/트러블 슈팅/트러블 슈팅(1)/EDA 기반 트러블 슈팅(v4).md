---
id: 6d78f1a411a483b9a1790158187ad606
제목: EDA 기반 트러블 슈팅(v4)
아이콘: /notion/icons/search_gray.svg
상위_페이지_id: 43e8f1a411a480a68558de9a9d4b73cd
순서: 680
형식: html
---

<blockquote class="n-quote"><p>시간 맥락과 공간 맥락을 결합하고, 절대 수치 대신 평소 대비 변화를 담아 예측 정확도 향상</p></blockquote>
<h2>한눈에 보기</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>계산 방식</th><th>결과</th></tr></thead><tbody><tr><th><code>subway_last_mile_synergy</code></th><td>300m 안 지하철역 수 × 심야 여부(23, 0, 1시)</td><td>심야 예측 0.76건 ⇒ 1.25건 (실제 1.27건)</td></tr><tr><th><code>pop_spike_ratio</code></th><td>현재 유동인구 ÷ 직전 24시간 평균 유동인구</td><td>인구 급증 구간 RMSLE 0.482 ⇒ 0.364</td></tr><tr><th><code>population_dynamic_flux</code></th><td>생활인구의 직전 시간 대비 변화량</td><td>노이즈로 분류, 제거 결정</td></tr></tbody></table></div>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/6d78f1a411a483b9a1790158187ad606_d488f1a4.png"/></figure>
<hr/>
<h2>1. 심야 대중교통 연계</h2>
<h3>문제 상황</h3>
<ul>
<li>대중교통이 끊기는 심야 시간대(23 ~ 01시) 수요는 평소와 다른 독립적인 패턴을 가질 것이라 예상</li>
<li>베이스라인 모델은 전체 수요는 맞췄지만, 막차 직후 심야 실제 수요 1.27건을 0.76건으로 크게 과소예측</li>
<li>지하철역 개수와 시간 피처가 따로 있어, 밤 11시 이후 역에서 내려 집까지 가는 라스트 마일 수요를 모델이 이해하지 못함</li>
</ul>
<h3>해결</h3>
<ul>
<li>심야 여부와 역 개수를 교차 결합한 <code>subway_last_mile_synergy</code> 설계</li>
<li>v1 시계열 피처(주기성 및 lag)가 기본 흐름을 잡고, 그 위에 심야 맥락 변수를 얹어 학습</li>
</ul>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">is_late_night = df['hour'].isin([23, 0, 1]).astype(int)
df['subway_last_mile_synergy'] = df['subway_cnt_300m'] * is_late_night</code></pre></div></details>
<h3>결과</h3>
<pre class="mermaid">flowchart LR
  B["베이스라인&lt;br&gt;0.76건"] --&gt;|"v1 시계열 학습"| V1["1.15건"]
  V1 --&gt;|"v4 막차 시너지 결합"| V4["1.25건"]
  V4 -.-&gt;|"98% 이상 적중"| R["실제 심야 수요&lt;br&gt;1.27건"]</pre>
<ul>
<li>중요도 최상위는 lag 변수들이 차지했지만, 이 변수는 심야 역 인근 귀가 수요를 세밀하게 보정</li>
<li>시간 맥락과 공간(인프라) 맥락이 만날 때 예측 성능이 올라간다는 점 확인</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/6d78f1a411a483b9a1790158187ad606_f4d8f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/6d78f1a411a483b9a1790158187ad606_8778f1a4.png"/></figure>
<hr/>
<h2>2. 인구 급증 감지</h2>
<h3>문제 상황</h3>
<ul>
<li>처음에는 인구 총량이 많으면 따릉이 수요도 비례해서 높을 것이라 가정</li>
<li>인구가 많은 오피스 지역인데 심야 및 주말에 수요가 급감하거나, 인구가 적은 지역인데 출퇴근 및 행사 때 수요가 급증하는 괴리 발생</li>
<li>수요는 사람이 평소보다 갑자기 몰릴 때 생기는데, 절대 수치인 인구 총량은 이 상대적 변화를 담지 못함</li>
</ul>
<h3>해결</h3>
<ul>
<li>대여소마다 직전 24시간 평균 유동인구를 기준선으로 두고, 현재 유동인구를 그 기준선으로 나눈 비율 설계</li>
<li>평균으로 나누기 때문에 1이 평소 수준 ⇒ 1보다 크면 평소보다 붐비는 상태</li>
</ul>
<pre class="mermaid">flowchart LR
  F["현재 시간대&lt;br&gt;유동인구 flwpop_tot"] --&gt; R["pop_spike_ratio"]
  A["직전 24시간 평균 유동인구&lt;br&gt;shift 1 및 rolling 24"] --&gt; R
  R --&gt; H{"1보다&lt;br&gt;큰가"}
  H --&gt;|예| U["평소보다 붐빔"]
  H --&gt;|아니오| D["평소 수준 이하"]</pre>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python">daily_avg_flwpop = df.groupby('station_id')['flwpop_tot'].transform(
    lambda x: x.shift(1).rolling(window=24, min_periods=1).mean()
)
pop_spike_ratio = df['flwpop_tot'] / daily_avg_flwpop
df['pop_spike_ratio'] = pop_spike_ratio.replace([np.inf, -np.inf], np.nan).fillna(0)</code></pre></div></details>
<h3>결과</h3>
<ul>
<li>2024년 하반기 테스트 데이터
<ul>
<li>인구 총량만 쓴 기존 모델(회색선)은 급증 시점을 놓침</li>
<li><code>pop_spike_ratio</code>를 넣은 최종 모델(초록선)은 실제 수요(빨간선)의 피크를 따라감</li>
</ul>
</li>
<li>특정 하루가 아닌 테스트 셋 전체의 인구 급증 구간에서 RMSLE 0.482 ⇒ 0.364</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/6d78f1a411a483b9a1790158187ad606_5788f1a4.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/6d78f1a411a483b9a1790158187ad606_2cb8f1a4.png"/></figure>
<hr/>
<h2>3. 인구 유출입</h2>
<h3>문제 상황</h3>
<ul>
<li>생활인구가 들어오고 나가는 흐름 자체를 피처로 만들려고 기획</li>
<li>의도대로 표현하려면 순간변화율(미분)을 구해야 해서 계산 과정이 복잡하고, 피처로서 의미도 약함</li>
</ul>
<h3>결론</h3>
<ul>
<li>노이즈로 분류해 제거하기로 결정 ⇒ 평소 대비 변화는 <code>pop_spike_ratio</code>로 충분</li>
</ul>
<details class="n-toggle"><summary><h4>구현 코드</h4></summary><div class="n-tb"><pre><code class="language-python"># 대여소별 생활인구의 직전 시간 대비 차이
df['population_dynamic_flux'] = df.groupby('station_id')['lvgpop_tot'].diff().fillna(0)</code></pre></div></details>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p>최종 레포(<code>serving/constant.py</code>)에는 <code>population_dynamic_flux</code>가 직전 시간 대비 차이로 계산되어 피처로 남아 있음</p></div></div>
<h2>최종 모델에서 다시 확인</h2>
<p>MLflow 실험이 Supabase에 남긴 피처 중요도 그래프 기준</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>v4 피처</th><th>MLflow 그래프에서의 위치</th></tr></thead><tbody><tr><th><code>subway_last_mile_synergy</code></th><td>  • 베이스라인 LightGBM 일반 대여 하위 10개 (분기 횟수 0)<br/>  • 튜닝된 RandomForest 새싹 반납 하위 10개</td></tr><tr><th><code>pop_spike_ratio</code></th><td>베이스라인 LightGBM 일반 대여 하위 10개 (분기 횟수 0)</td></tr></tbody></table></div>
<ul>
<li>전체 중요도로는 하위권이지만, 심야 예측(0.76건 ⇒ 1.25건) 및 인구 급증 구간 RMSLE(0.482 ⇒ 0.364)처럼 특정 구간 오차를 줄이는 보정 역할</li>
<li>전체 중요도만 보고 제거하면 이런 구간별 효과를 놓칠 수 있다는 근거</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/239387232777494054/20d4d8da937d4a949b563bcfade00ece/artifacts/feature_importances/LightGBM_general_rent_cnt.png"/><figcaption class="n-cap">베이스라인 LightGBM 일반 대여 Top 10 및 Bottom 10 (MLflow 아티팩트)</figcaption></figure>
<h2>배운 점</h2>
<ul>
<li>단순한 인프라 개수나 총인구에 머물지 않고, 시간 및 공간 맥락을 결합한 변수가 모델의 빈 곳을 채움</li>
<li>무작정 변수를 늘리기보다 노이즈는 제거하고 시간 맥락 및 상대적 변화량에 집중하는 방향으로 튜닝</li>
</ul>
<details class="n-toggle"><summary><h3>정리 전 메모</h3></summary><div class="n-tb"><ul>
<li>파생변수 총정리 V4
<ul>
<li>FLUX는 기획 과정에서 부족함을 느껴 구현하지 못했지만, RATIO는 분모로 사용한 하루 평균 유동인구(대여소별 기준선)라는 아이디어가 인상적이었음</li>
<li>이후 FLUX를 노이즈로 구분하고 드랍한 것까지 수학을 이해하고 활용하려는 시도가 돋보임</li>
</ul>
</li>
<li>ratio는 평균으로 나눠 숫자 1을 기준으로 삼을 수 있게 함</li>
<li>단순한 인프라 개수나 총 인구수에 갇히지 않고 모델에게 맥락을 학습시키려는 의도</li>
<li>subway_last_mile_synergy: 심야 대중교통 단절로 따릉이 수요 증가 예상, 새싹보다 일반 따릉이 수요에 영향이 있을 것으로 예상</li>
<li>발표용 한 마디: "저희는 무분별하게 변수를 늘리기보다, 모델의 성능을 저해하는 노이즈 변수는 과감히 제거하고, 실제 예측력에 핵심적인 기여를 하는 시간적 맥락과 상대적 변화량에 집중하여 모델을 더 빠르고 정확하게 튜닝했습니다."</li>
</ul></div></details>
