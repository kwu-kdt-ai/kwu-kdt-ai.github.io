---
id: 21f8f1a411a483c9aa7f818095e9e7db
제목: 파생변수 EDA
아이콘: /notion/icons/search_gray.svg
상위_페이지_id: 43e8f1a411a480a68558de9a9d4b73cd
순서: 740
형식: html
---

<blockquote class="n-quote"><p>v1 ~ v5 파생변수가 어떻게 쌓여 최종 피처 81개가 되었는지, 비슷한 피처가 왜 다른 결과를 냈는지 정리</p></blockquote>
<h2>최종 피처 구성</h2>
<pre class="mermaid">flowchart LR
  BASE["기본 피처 25개&lt;br&gt;위치, 인프라, 기상, 인구, 시간"] --&gt; FC["최종 피처&lt;br&gt;81개"]
  V["v1 ~ v5 파생변수 20개"] --&gt; FC
  TS["시계열 피처 28개&lt;br&gt;lag 및 rolling"] --&gt; FC
  IA["타깃 간 상호작용 4개"] --&gt; FC
  TE["타겟 인코딩 4개"] --&gt; FC
  DROP["원본 6개 제거&lt;br&gt;biz_cnt_300m 외"] -.-&gt; FC</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>그룹</th><th>개수</th><th>내용</th></tr></thead><tbody><tr><th>기본 피처</th><td>25</td><td>  • 위치 및 인프라 (<code>lat</code>, <code>subway_cnt_300m</code>, <code>dist_river</code> 등)<br/>  • 기상 (<code>temperature</code>, <code>precipitation</code>, <code>pm10</code>)<br/>  • 연령대별 유동 및 생활인구<br/>  • <code>day_of_week</code>, <code>month</code>, <code>hour</code></td></tr><tr><th>v1 ~ v5 파생변수</th><td>20</td><td>  • v1 및 v4: 주기, 도메인 플래그, 심야 시너지, 인구 비율 11개<br/>  • v2: 기온, 계절, 날짜 4개<br/>  • v3: <code>is_riverside_park</code><br/>  • v5: 인프라 시너지 4개</td></tr><tr><th>시계열 피처</th><td>28</td><td>  • 타깃 4개 × (<code>lag1h</code>, <code>lag24h</code>, <code>lag168h</code>, <code>roll3h_mean</code>, <code>rolling_std_3h</code>, <code>roll24h_mean</code>, <code>roll24h_std</code>)</td></tr><tr><th>타깃 간 상호작용</th><td>4</td><td>  • 1시간 전 반납 ÷ 대여 비율 (일반/새싹)<br/>  • 1시간 전 반납 − 대여 차이 (일반/새싹)</td></tr><tr><th>타겟 인코딩</th><td>4</td><td>  • <code>{target}_station_dow_hour_mean</code></td></tr></tbody></table></div>
<hr/>
<h2>버전별 파생변수</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>버전</th><th>주요 파생변수</th><th>중요도 및 영향</th></tr></thead><tbody><tr><th><a class="n-link" href="#seoul_bike/n/dca8f1a411a482a8a16f0123916ce1b0">Untitled</a></th><td>  • 시간/월 주기: <code>hour_sin</code>, <code>hour_cos</code>, <code>month_sin</code>, <code>month_cos</code><br/>  • 조건 및 비율: <code>is_rush_hour</code>, <code>is_bad_weather</code>, <code>pm10_grade</code>, <code>flow_to_living_ratio</code>, <code>infra_density_score</code><br/>  • 기초 시계열: <code>lag1h</code>, <code>lag24h</code>, <code>roll3h_mean</code></td><td>  • lag 및 rolling이 트리 모델 최상위권, 모델의 기본 시계열 뼈대<br/>  • <code>pm10_grade</code> 같은 단일 플래그는 중요도 낮아 제거 대상</td></tr><tr><th><a class="n-link" href="#seoul_bike/n/5dc8f1a411a48312bf7f81a5aab693a2">Untitled</a></th><td>  • 날짜 및 환경 유형: <code>day_type</code>, <code>is_long_weekend</code>, <code>is_season_change</code>, <code>is_extreme_temp</code><br/>  • 시계열 변동성: <code>rolling_std_3h</code></td><td>  • 날짜, 환절기, 극한 기온 플래그는 중요도 낮음<br/>  • <code>rolling_std_3h</code> 4개 타깃 중요도 1위</td></tr><tr><th><a class="n-link" href="#seoul_bike/n/da08f1a411a4824bbd8981d54466a1b5">Untitled</a></th><td>  • 공간 교집합: <code>is_riverside_park</code><br/>  • 장기 시계열: <code>lag168h</code></td><td>  • 수변공원 지역 평균 대여 약 2배<br/>  • <code>lag168h</code> 트리 모델(GBM, XGBoost, RF) 상위권</td></tr><tr><th><a class="n-link" href="#seoul_bike/n/6d78f1a411a483b9a1790158187ad606">Untitled</a></th><td>  • 대중교통 시너지: <code>subway_last_mile_synergy</code><br/>  • 인구 변동: <code>pop_spike_ratio</code><br/>  • 인구 유출입: <code>population_dynamic_flux</code></td><td>  • 심야 시너지는 중요도는 낮지만 심야 수요 보정<br/>  • 인구 급증 구간 RMSLE 0.482 ⇒ 0.364<br/>  • 유출입은 노이즈로 분류</td></tr><tr><th><a class="n-link" href="#seoul_bike/n/4788f1a411a483cc9fa781a04f85a387">Untitled</a></th><td>  • 상권 및 여가 시너지: <code>is_biz_hour</code>, <code>synergy_biz_weekday</code>, <code>leisure_infra_cnt</code>, <code>synergy_leisure_weekend</code><br/>  • 타겟 인코딩: <code>station_dow_hour_mean</code></td><td>  • 상권 시너지는 모든 모델 최하위권<br/>  • 여가 시너지 관련 피처 중 1위<br/>  • 타겟 인코딩으로 RMSLE 0.582</td></tr></tbody></table></div>
<hr/>
<h2>비슷한 피처, 다른 결과</h2>
<h3>수변공원 vs 여가 인프라 합</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>피처</th><th>값의 형태</th><th>결과</th><th>이유</th></tr></thead><tbody><tr><th><code>is_riverside_park</code> (v3)</th><td>0, 1</td><td>중요 피처</td><td>수변공원인지 아닌지 명확하게 구분</td></tr><tr><th><code>leisure_infra_cnt</code> (v5)</th><td>공원 수 + 하천 수</td><td>노이즈 (0.0000)</td><td>숫자가 커질수록 수요가 어떻게 바뀌는지 모호</td></tr><tr><th><code>synergy_leisure_weekend</code> (v5)</th><td>여가 인프라 합 × 주말(1, 0)</td><td>관련 피처 중 1위 (0.0189)</td><td>주말 조건이 붙으면서 인프라 값과 수요의 관계가 명확해짐</td></tr></tbody></table></div>
<ul>
<li><code>is_riverside_park</code>는 평상시 공간 수요, <code>synergy_leisure_weekend</code>는 주말 나들이 같은 특정 상황의 급증 수요를 설명 ⇒ 서로 다른 영역에서 정확도 보완</li>
<li><code>leisure_infra_cnt</code>는 단독으로는 노이즈지만 <code>synergy_leisure_weekend</code>의 재료라 유지</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/21f8f1a411a483c9aa7f818095e9e7db_7bd8f1a4.png"/></figure>
<h3>악천후 vs 적설량</h3>
<ul>
<li>원본 <code>snowfall</code>은 중요도가 낮아 학습 데이터에서 제거</li>
<li>대신 <code>is_bad_weather</code> 계산식 안에 들어가 "눈이 오면 타기 어려운 날"이라는 신호로 남음</li>
</ul>
<pre class="mermaid">flowchart LR
  SN["snowfall&lt;br&gt;원본 수치"] --&gt;|"학습 데이터에서 제거"| X["단독 피처 없음"]
  SN --&gt;|"snowfall &gt; 0 조건으로 사용"| BW["is_bad_weather&lt;br&gt;최종 피처 유지"]
  PR["precipitation &gt; 0"] --&gt; BW
  PM["pm10_grade ≥ 3"] --&gt; BW</pre>
<hr/>
<h2>학습 전에 제거한 원본 컬럼</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>원본 컬럼</th><th>대신 정보를 담는 파생변수</th></tr></thead><tbody><tr><th><code>biz_cnt_300m</code></th><td><code>infra_density_score</code>, <code>synergy_biz_weekday</code></td></tr><tr><th><code>park_cnt_500m</code></th><td><code>is_riverside_park</code>, <code>leisure_infra_cnt</code></td></tr><tr><th><code>snowfall</code></th><td><code>is_bad_weather</code></td></tr><tr><th><code>is_holiday</code></th><td><code>day_type</code>, <code>is_long_weekend</code></td></tr><tr><th><code>is_weekend</code></th><td><code>day_type</code>, <code>is_biz_hour</code>, <code>synergy_leisure_weekend</code></td></tr><tr><th><code>pm10_grade</code></th><td><code>is_bad_weather</code></td></tr></tbody></table></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p>문서에서 제거하기로 한 <code>month_sin</code>, <code>is_season_change</code>, <code>population_dynamic_flux</code>, <code>synergy_biz_weekday</code>는 최종 레포(<code>serving/constant.py</code>) 피처 목록에 남아 있음</p></div></div>
<hr/>
<h2>MLflow 기록으로 본 최종 순위</h2>
<p>Supabase에 저장된 튜닝 모델 피처 중요도 그래프 기준</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>피처</th><th>위치</th></tr></thead><tbody><tr><th>최상위</th><td>  • 타깃 인코딩 (v5)</td><td>XGBoost 4개 타깃 및 RandomForest 모두 1위</td></tr><tr><th>상위권</th><td>  • <code>lag1h</code> 및 <code>lag24h</code> (v1)<br/>  • <code>lag168h</code> (v3)<br/>  • <code>roll3h_mean</code> (v1) 및 <code>roll24h_mean</code></td><td>일반 타깃 2 ~ 5위, 새싹 타깃은 반대편 타깃의 이동평균 및 lag가 2 ~ 4위</td></tr><tr><th>중위권</th><td>  • <code>rolling_std_3h</code> (v2)<br/>  • <code>month_cos</code> 및 <code>month_sin</code> (v1)<br/>  • 타깃 간 상호작용 (<code>rtn_to_rent_ratio_1h</code> 및 <code>net_diff_1h</code>)</td><td>타깃에 따라 Top 10 하단에 진입</td></tr><tr><th>하위권</th><td>  • <code>is_bad_weather</code> (v1)<br/>  • <code>is_season_change</code>, <code>is_extreme_temp</code>, <code>is_long_weekend</code> (v2)<br/>  • <code>is_riverside_park</code> (v3)<br/>  • <code>subway_last_mile_synergy</code> 및 <code>pop_spike_ratio</code> (v4)<br/>  • <code>is_biz_hour</code> 및 <code>synergy_biz_weekday</code> (v5)</td><td>RandomForest 및 베이스라인 LightGBM 하위 10개</td></tr></tbody></table></div>
<ul>
<li>버전과 상관없이 "과거 실제 수요"를 담은 피처가 최종까지 살아남음</li>
<li>이진 플래그 및 곱셈 시너지는 전체 중요도는 낮지만, v3 및 v4처럼 특정 구간 오차를 줄인 기록이 있고, 최종 레포 피처 목록에도 남아 있음</li>
</ul>
<details class="n-toggle"><summary><h4>피처 중요도 그래프 (Supabase 저장본)</h4></summary><div class="n-tb"><figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/556999428113252672/f06c5523be574b71aa5cd83e7e3ea777/artifacts/feature_importances/XGBoost_general_rent_cnt_3_feature_importance.png"/><figcaption class="n-cap">XGBoost 일반 대여 Top 10</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="https://(프로젝트).(Supabase)/storage/v1/object/public/mlflow-artifacts/556999428113252672/f883836775db43dea550594569e8b61e/artifacts/feature_importances/RandomForest_sprout_rtn_cnt.png"/><figcaption class="n-cap">RandomForest 새싹 반납 Top 10 및 Bottom 10</figcaption></figure></div></details>
