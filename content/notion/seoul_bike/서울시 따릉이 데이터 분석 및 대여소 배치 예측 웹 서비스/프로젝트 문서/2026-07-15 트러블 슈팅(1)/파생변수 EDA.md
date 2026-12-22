---
id: 3a58f1a411a4805d8677df732bef0762
제목: 파생변수 EDA
아이콘: 📁
상위_페이지_id: 3a08f1a411a48066903cedc55c432d48
순서: 270
형식: html
---

<p><b>v1 (작성자: 장수연 님)</b></p>
<ul>
<li><b>주요 파생변수:</b>
<ul>
<li><b>시간/월 주기성 인코딩:</b><code>hour_sin</code>, <code>hour_cos</code>, <code>month_sin</code>, <code>month_cos</code></li>
<li><b>조건 및 비율 지표:</b><code>is_rush_hour</code>, <code>is_bad_weather</code>, <code>pm10_grade</code>, <code>flow_to_living_ratio</code> (유동인구 대비 생활인구 비율), <code>infra_density_score</code> (인프라 밀집도 점수)</li>
<li><b>기초 시계열 변수:</b><code>{target}_lag1h</code>, <code>{target}_lag24h</code>, <code>{target}_roll3h_mean</code></li>
</ul>
</li>
<li><b>중요도 및 영향:</b>
<ul>
<li>모델 전반의 뼈대를 잡는 <b>기초 시계열 변수(</b><code>lag1h</code><b>, </b><code>roll3h_mean</code><b>)들이 트리 모델에서 최상위권 중요도</b>를 기록하며 예측력을 하드캐리했습니다.</li>
<li>반면 <code>pm10_grade</code>, <code>is_bad_weather</code> 같은 기상·환경 기반 단일 플래그들은 트리 모델에서 중요도가 낮게 측정되어 추후 드랍(제거) 대상이 되었습니다.</li>
</ul>
</li>
<li><b>의의:</b>
<ul>
<li>24시간과 12개월의 순환적 특성을 삼각함수로 자연스럽게 이어주고, 시계열 기반의 단기 흐름(<code>lag</code>, 이동평균)을 선점하여 <b>수요 예측 모델이 갖추어야 할 가장 기본적인 시계열 뼈대</b>를 완성했습니다.</li>
</ul>
</li>
</ul>
<p><b>2. v2 (작성자: 지혜 전 님)</b></p>
<ul>
<li><b>주요 파생변수:</b>
<ul>
<li><b>날짜 및 환경 유형:</b><code>day_type</code> (평일/주말/공휴일 조합), <code>is_long_weekend</code> (연휴 여부), <code>is_season_change</code> (환절기 여부), <code>is_extreme_temp</code> (극한 기온 여부)</li>
<li><b>시계열 변동성:</b><code>{target}_rolling_std_3h</code> (직전 3시간 수요의 표준편차)</li>
</ul>
</li>
<li><b>중요도 및 영향:</b>
<ul>
<li>날짜의 특수성이나 환절기/극한 기온 같은 플래그(<code>is_long_weekend</code>, <code>is_season_change</code>)들은 데이터 내 비중이 적거나 타 변수에 묻혀 중요도가 낮았습니다.</li>
<li>하지만 <b>직전 3시간 변동성(</b><code>rolling_std_3h</code><b>)은 수요가 급변하는 대여소의 특성을 잡아내는 데 유의미한 기여</b>를 했습니다.</li>
</ul>
</li>
<li><b>의의:</b>
<ul>
<li>단순한 달력 정보(주말/평일)를 넘어, 대여소별로 수요가 출렁이는 '변동성(Standard Deviation)'을 수치화함으로써 <b>급격한 수요 변화를 포착하는 보조적 단서</b>를 제공했습니다.</li>
</ul>
</li>
</ul>
<p><b>3. v3 (작성자: 박은비 님)</b></p>
<ul>
<li><b>주요 파생변수:</b>
<ul>
<li><b>공간 교집합 인프라:</b><code>is_riverside_park</code> (공원 500m 이내 <b>AND</b> 하천 거리 1km 미만)</li>
<li><b>장기 시계열 습관:</b><code>{target}_lag168h</code> (1주일 전, 즉 168시간 전 동일 대여소의 대여량)</li>
</ul>
</li>
<li><b>중요도 및 영향:</b>
<ul>
<li><code>is_riverside_park</code>는 공간적 특성을 보조하는 분기점으로 작용하며 레저 수요의 차이를 명확히 갈라놓았고, <code>lag168h</code>는 트리 모델(GBM, XGBoost, RF)에서 <b>즉시 중요도 Top 상위권(높음)에 진입</b>하며 강력한 성능 기여를 했습니다.</li>
</ul>
</li>
<li><b>의의:</b>
<ul>
<li><b>[공간적 맥락]</b> "공원만 많거나 강만 가까운 상태"의 단일 조건 한계를 극복하고, 두 조건을 동시에 만족하는 <b>'수변공원 교집합'을 통해 레저·산책 수요의 설명력을 약 2배 가까이 극대화</b>했습니다.</li>
<li><b>[시간적 맥락]</b> 요일이라는 모호한 이름표 대신 <b>"1주일 전 동시간대 실제 이용량"이라는 구체적인 과거 행동 습관</b>을 모델에 직접 주입하여 장기 주기성 패턴 예측력을 높였습니다.</li>
</ul>
</li>
</ul>
<p><b>4. v4 (작성자: 김세호 님)</b></p>
<ul>
<li><b>주요 파생변수:</b>
<ul>
<li><b>대중교통 시너지:</b><code>subway_last_mile_synergy</code> (지하철 막차 시간대 23~01시 × 지하철 역 개수)</li>
<li><b>인구 변동 지표:</b><code>pop_spike_ratio</code> (하루 평균 유동인구 대비 현재 시간대 유동인구 비율)</li>
<li><b>인구 유출입:</b><code>population_dynamic_flux</code> (생활인구 유출입량 — <i>이후 구현 복잡성으로 미분/변화율 계열은 최종 제외</i>)</li>
</ul>
</li>
<li><b>중요도 및 영향:</b>
<ul>
<li>심야 시간대 라스트 마일 수요를 타겟팅한 <code>subway_last_mile_synergy</code> 등은 도메인 아이디어였으나, 이미 강력한 시계열 <code>lag</code> 변수들이 선점하고 있는 구조 속에서 상대적으로 낮은 중요도를 보였습니다.</li>
</ul>
</li>
<li><b>의의:</b>
<ul>
<li>단순한 인프라 개수나 총인구수에 갇히지 않고, <b>"심야 시간"이라는 시간적 맥락을 결합</b>하거나 <b>"평소 대비 얼마나 사람이 급증했는가"를 비율(</b><code>spike_ratio</code><b>)로 환산</b>하려는 도메인 지식 기반 시도의 좋은 선례를 남겼습니다.</li>
</ul>
</li>
</ul>
<p><b>5. v5 (작성자: 덕윤 권 님)</b></p>
<ul>
<li><b>주요 파생변수:</b>
<ul>
<li><b>상권 및 여가 시너지:</b><code>is_biz_hour</code> (평일 낮 업무시간), <code>synergy_biz_weekday</code> (상업시설 수 × 평일 업무시간), <code>leisure_infra_cnt</code> (여가 인프라 총합), <code>synergy_leisure_weekend</code> (여가 인프라 × 주말)</li>
<li><b>그룹 타겟 인코딩:</b><code>_station_hour_mean</code> (대여소, 시간, 주말 여부를 묶은 과거 대여/반납 평균값)</li>
</ul>
</li>
<li><b>중요도 및 영향:</b>
<ul>
<li><code>synergy_biz_weekday</code> 같은 상권 시너지 변수들은 분석된 모든 모델에서 최하위권 중요도로 측정되어 실효성이 낮았습니다.</li>
<li>반면 대여소별 특성을 시간대별로 묶어 요약한 <b>타겟 인코딩(</b><code>_station_hour_mean</code><b>) 계열은 모델 학습의 안정성</b>을 뒷받침했습니다.</li>
</ul>
</li>
<li><b>의의:</b>
<ul>
<li>지역별·시간대별 그룹 특성을 축약하여 반영하려 했으나, 복잡한 교차 곱셈 변수보다는 단순한 구조의 통계적 평균(타겟 인코딩)이 모델 학습에 더 안정적인 영향을 준다는 인사이트를 주었습니다.</li>
</ul>
</li>
</ul>
<p>&lt;+&gt; 결과분석과 팀원 각각의 스토리</p>
<ul>
<li>수연씨의 피처가 핵심피처로 자리잡음 / 공학도로서의 숫자를 보는 시각</li>
<li>v2은비와 덕윤 v5 →<b>공간 교집합 인프라:</b><code>is_riverside_park</code> (공원 500m 이내 <b>AND</b> 하천 거리 1km 미만)  은비님꺼, 중요한피처<br/>덕윤 leisure_infra_cnt 노이즈 → 각각의차이점과 결과가 갈리게 된원인</li>
</ul>
<p>그럼에도 불구하고 덕윤이의 leisure_infra_cnt를 남겨둔 이유는 ⇒ synergy_leisure_weekend일 것으로 유추 </p>
<p>leisure_infra_cnt → 이걸 덕윤님은 기획햇지만 일단 은비님의 파생변수 아이디어와 비슷해 우린 이걸 검증할 필요가 딱히 없을거 같고 이건 실제로 노이즈가 맞아</p>
<p>자 왜 노이즈일까 덕윤이꺼와 은비꺼의 차이가 무엇일까.</p>
<p>자 은비는 확실하게 이진수로구분할 걸 요햇어. 수변근처인지 1 / 아닌지0</p>
<p>반면 덕윤인ㄴ 가중치를 부여햇어 인프라총합이 높을수록 점수가 높아지는데 이 숫자가 어떻게 수요랑 연관되는지가 모호해 따라서 노이즈가 된거지  </p>
<p>비슷한데 은비껀 중요한피처로, 덕윤이껀 노이즈로 분류된 로직을 여기다가 적을거야.</p>
<p>"단순 시설 개수를 합산하는 방식은 수요와의 선형적 관계가 모호하여 모델에게 불필요한 노이즈로 작용했습니다. 반면, 은비 님의 수변공원 변수는 공간적 특성을 명확히 구분(0/1)하여 모델이 강력한 예측 신호를 포착할 수 있게 했습니다. 우리는 이 결과에 따라, 기여도가 낮은 시설 총량 변수는 과감히 드랍하고 예측 성능에 실질적인 도움을 주는 변수들 위주로 최적화를 진행했습니다.” → <span style="color:#448361;">혹시 드랍피처인지 최종 leisure_infra_cnt가 아님 → 자 왜냐면 synergy_leisure_weekend때매</span></p>
<h1><b>자 근데!! 여기서 중요한게 나와 여긴 덕윤이의 필살기야!!</b></h1>
<p>synergy_leisure_weekend → lisure_infra_cnt*is_weekend</p>
<p>이게 왜 핵심피처가 되엇는가. 자 leisure_infra_cnt는 가중치. 근데 is_weekend는 주말 1 평일0 → 따라서 모호햇던 가중치와 수요량의 관계가 명확해짐</p>
<p>자 은비와 다른점은 무엇인가. →  무슨 피처가 더 중요할까… 이거     자 흠… 이거 까다로움 </p>
<p><br/>은비 님의 변수가 따릉이 수요의 **공간적 기초 체력(평상시 수요)**을 책임진다면, 덕윤 님의 시너지 변수는 <b>특정 상황(주말 나들이)에서 발생하는 폭발적 수요를 설명</b>하는 핵심 엔진 역할을 했습니다. 두 변수는 서로 다른 영역에서 모델의 정확도를 보완하고 있습니다."<br/><br/></p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a58f1a411a4805d8677df732bef0762_1.png"/></figure>
<ul>
<li>세호님의 flux드랍 스토리 </li>
<li></li>
<li>수연씨의 is_bad_weather과 지혜의 snowfall 이건 어째서 하나는 중요피처로,하나는 드랍피처로 갈리게되엇는가 </li>
</ul>
