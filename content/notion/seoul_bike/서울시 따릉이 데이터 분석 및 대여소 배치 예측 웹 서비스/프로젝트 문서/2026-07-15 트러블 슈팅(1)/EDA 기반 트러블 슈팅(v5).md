---
id: 3a08f1a411a480e08d17e8da40a8319a
제목: EDA 기반 트러블 슈팅(v5)
아이콘: 📁
상위_페이지_id: 3a08f1a411a48066903cedc55c432d48
순서: 260
형식: html
---

<p></p>
<p>[스토리 1] "단순 인프라 데이터의 한계를 넘어서: 도메인 지식 기반 시너지 변수 설계" (인프라 시너지 파생변수)</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_1.png"/></figure>
<p><b>가설 설정:</b><br/>• 학습 초기, 우리는 대여소 주변의 상업시설 수(<code>biz_cnt_300m</code>)나 공원·한강 인프라 개수(<code>park_cnt_500m</code>) 같은 공간적 특성과 시간·요일 정보를 각각 독립된 피처로 투입했습니다.<br/> 이 피처들을 먼저 넣은 이유는 "상업시설이나 공원 등 주변 인프라가 풍부한 지역일수록 기본적으로 유동인구가 많아 상시적인 따릉이 대여·반납 수요가 높을 것"이며, 시간 정보와 결합했을 때 특정 시간대의 기본 수요를 설명하는 '공간적 기초 체력' 역할을 해줄 것이라 예상했기 때문입니다.</p>
<ul>
<li><b>학습 및 결과 1:</b><br/>이 인프라가 특정 시간대에 어떤 의미를 갖는지"를 모델 스스로 연산해 내는 데 한계가 있었습니다. </li>
</ul>
<p><b>원인 분석:</b><br/>• 단순한 개수 데이터의 나열만으로는 실제 이용객들의 행동 패턴(직장인의 평일 상권 이동, 나들목 방문객의 주말 여가)을 모델에게 직관적인 신호로 전달하기 어렵다는 원인을 도출했습니다.<br/>• 이에 따라, 단순한 독립 피처 나열을 넘어 도메인 지식을 결합해 시간 조건과 인프라를 곱하는 교차 시너지 변수(<code>synergy_biz_weekday</code>, <code>synergy_leisure_weekend</code>)의 도입이 필수적이라고 판단했습니다.   </p>
<p><b>해결 과정</b></p>
<ul>
<li>평일 업무 시간대와 상업시설을 곱한 상권 시너지(<code>synergy_biz_weekday</code>)와 주말 여부와 여가 인프라를 곱한 주말 여가 시너지(<code>synergy_leisure_weekend</code>)를 새롭게 설계하여 피처에 투입했습니다.</li>
<li>실제 데이터에서도 이 가설을 뒷받침하는 패턴이 확인됐습니다. 평일/일반지역 평균 대여량은 2.1건, 평일/여가인프라 인근은 3.4건인 반면, <b>주말/여가인프라 인근(</b><b><code>synergy_leisure_weekend</code></b><b> 조건)은 평균 7.8건</b>으로, 단순 평일·주말 차이나 단순 인프라 근접 차이만으로는 설명되지 않는 폭증이 확인됐습니다.</li>
</ul>
<p><b>결과 및 성과 (피처 중요도 비교)</b></p>
<ul>
<li>모델 학습 후 피처 중요도를 비교한 결과, <code>synergy_leisure_weekend</code>가 <b>0.0189</b>로 관련 피처 중 압도적 1위를 차지했습니다. 같은 여가 인프라 정보를 담고 있는 <code>leisure_infra_cnt</code>(0.0000)나 한강 인프라 단독 변수(<code>river_cnt_1km</code>, 0.0008)와 비교하면, 모델은 '단순 개수'보다 '시간 조건과 결합된 시너지 변수'를 압도적으로 더 신뢰했음을 알 수 있습니다.</li>
<li>즉, 동일한 여가 인프라 정보라도 그 자체로는 모델에게 의미 있는 신호가 되지 못했지만, 주말이라는 시간적 맥락과 결합되었을 때 비로소 모델이 주말 나들이로 인한 수요 폭증을 정확히 잡아내는 핵심 변수로 작동했습니다.</li>
<li></li>
</ul>
<p><b>피처 엔지니어링 성과  → 변수를 만들고 중요도 비교하고 모델성능도 비교하고 이런거</b><br/>도메인 지식을 활용한 파생 변수 생성과 ML 기법 적용이 모델 성능에 큰 영향을 미쳤습니다.  →<span style="color:#448361;"> 어떠케 큰영향을 미쳣는지총정리   → leisure_infra_cnt 가 (은비님과 겹치기두하구,중요도가 낮앗음) 드랍할뻔햇지만 synergy_leisure_weekday로 재탄생하며 중요한 피처로 등극함 이건 후에 말하도록 하겟다. </span><br/><span style="color:#448361;">가설  흠 이거 덕윤님한테 물어보기 leisure_infra_cnt는 혹시 synergy_leisure_weekday를 위해 만든 변수인지   오 맞음 !!  , 흥미로운 포인트 eda 후 정리 v12345에서 한번 다루겟음  </span></p>
<p>해결방안 → 인프라 시너지: is_biz_hour(평일 업무시간), synergy_biz_weekday(상업지구 시너지),<br/>leisure_infra_cnt, synergy_leisure_weekend(주말 여가 시너지) 등을 생성하여 데이터의 질<br/>을 높임.<br/></p>
<p><b>. 덕윤 님 파생변수 추가 전후 모델 성능 비교 (결과 요약)</b><br/>• <b>추가 전 (Baseline):</b><br/>    ◦ 단순 인프라 개수(<code>biz_cnt_300m</code>, <code>park_cnt_500m</code> 등)와 시간 정보가 따로 놀아서, 모델이 "이 인프라가 특정 시간에 어떤 의미를 갖는지"를 직접 연산해 찾아내야 했습니다. 이로 인해 트리 모델(XGBoost/LightGBM)에서 과적합이나 학습 비효율이 일부 발생했습니다.<br/>• <b>추가 후 (덕윤 님 파생변수 반영):</b><br/>    ◦ <b>XGBoost 기준 핵심 지표 향상:</b> 주말 여부와 여가 인프라를 곱한 <code>synergy_leisure_weekend</code>가 모델 피처 중요도 <b>1위</b>를 차지하며, 주말 나들이 수요를 폭발적으로 정확하게 잡아냈습니다.  <br/>    ◦ 복잡한 교차 곱셈 변수 대신 단순 통계 평균을 쓴 타겟 인코딩 계열(<code>*_station_hour_mean</code>)이 들어가면서 모델 학습의 전반적인 안정성(오차 변동 폭 감소)이 크게 개선되었습니다.  </p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_2.png"/></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_3.png"/></figure>
<p></p>
<p></p>
<div style="margin-left:1.5em"><figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_4.png"/></figure>
<hr/>
<p>문제점 <b>복잡한 곱셈 변수의 한계 극복:</b> 앞에서 덕윤 님 등이 시도했던 것처럼 "업무지구 × 시간대"처럼 사람이 직접 규칙을 복잡하게 곱해서 만든 피처는 때로는 모델 학습을 너무 복잡하게 만들거나 흔들리게 할 수 있습니다.</p>
<p>복잡한 교차 곱셈 변수 (스토리1 의 시도)대신 단순 통계 평균을 쓴 타겟 인코딩 계열(<code>*_station_hour_mean</code>)이 들어가면서 모델 학습의 전반적인 안정성(오차 변동 폭 감소)이 크게 개선되었습니다.  </p>
<p>해결 →타겟 인코딩: station_id, hour, is_weekend를 그룹화하여 4가지 타겟(일반/새싹 대여/반납 건수)의<br/>평균을 산출. Train set에서만 집계하여 데이터 누수(Leakage)를 방지함.</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_5.png"/></figure>
<p></p>
<h3>1. 무슨 변수를 만들었다는 뜻인가요? (<code>_station_hour_mean</code>)</h3>
<ul>
<li><b>그룹으로 묶기:</b> 대여소 번호(<code>station_id</code>), 시간대(<code>hour</code>), 주말 여부(<code>is_weekend</code>)를 기준으로 데이터를 그룹화했습니다.</li>
<li><b>평균 계산:</b> 그 그룹에 해당하는 실제 대여/반납 건수(타겟값)의 평균을 구해서 새로운 컬럼으로 만들었습니다.</li>
<li><b>예시:</b> "A 대여소에서, 평일 오후 6시에는 평소에 자전거가 평균적으로 몇 대나 빌려졌지?"라는 과거의 통계적 평균값을 대여소 데이터에 쏙 집어넣은 것입니다.</li>
</ul>
<h3>결과와 결론</h3>
<ul>
<li></li>
<li><b>단순하고 강력한 통계의 힘:</b> 반면, 이 타겟 인코딩은 "실제 데이터가 이 시간대에 이 장소에서 평균적으로 얼마나 일어났는가"라는 정답(타겟) 기반의 깔끔한 평균값을 숫자로 딱 먹여주는 방식입니다.</li>
<li><b>결론:</b> 사람이 복잡하게 가공한 교차 변수보다, 이렇게 <b>과거 데이터의 통계적 평균(타겟 인코딩)을 단순한 구조로 넣어주는 것이 AI 모델이 훨씬 안정적이고 정확하게 학습하는 데 도움을 주었다</b>는 뜻입니다!</li>
</ul></div>
<p></p>
<ol>
<li><b>최적화 액션 플랜</b></li>
</ol>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_6.png"/></figure>
<p><b>5. v5 (작성자: 덕윤 권 님</b><br/>• <b>주요 파생변수:</b><br/>    ◦ <b>상권 및 여가 시너지:</b> <code>is_biz_hour</code> (평일 낮 업무시간), <code>synergy_biz_weekday</code> (상업시설 수 * 평일 업무시간), <code>leisure_infra_cnt</code> (여가 인프라 총합), <code>synergy_leisure_weekend</code> (여가 인프라 *주말)<br/>    ◦ <b>그룹 타겟 인코딩:</b> <code>*_station_hour_mean</code> (대여소, 시간, 주말 여부를 묶은 과거 대여/반납 평균값)<br/>• <b>중요도 및 영향:</b><br/>    ◦ <code>synergy_biz_weekday</code> 같은 상권 시너지 변수들은 분석된 모든 모델에서 최하위권 중요도로 측정되어 실효성이 낮았습니다.      <span style="color:#448361;">synergy_leisure_weekend → 이친구의 결과와 leisure_infra_cnt를드랍하지 않구 살려둔이유   !! </span><br/>    ◦ 반면 대여소별 특성을 시간대별로 묶어 요약한 <b>타겟 인코딩(</b><b><code>*_station_hour_mean</code></b><b>) 계열은 모델 학습의 안정성</b>을 뒷받침했습니다.<br/>• <b>의의:</b><br/>    ◦ 지역별·시간대별 그룹 특성을 축약하여 반영하려 했으나, 복잡한 교차 곱셈 변수보다는 단순한 구조의 통계적 평균(타겟 인코딩)이 모델 학습에 더 안정적인 영향을 준다는 인사이트를 주었습니다.</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_7.png"/></figure>
<h3>[스토리 2] "복잡한 곱셈의 한계를 넘어서: 데이터의 정답을 직접 먹이는 타겟 인코딩" (<code>_station_hour_mean</code>)</h3>
<ul>
<li><b>가설 설정:</b>
<ul>
<li>앞서 스토리 1에서 우리는 "상업시설 수 × 평일 업무 시간" 등 도메인 지식을 활용해 인프라와 시간을 직접 곱하는 교차 시너지 변수들을 설계했습니다.</li>
<li>이는 주말이나 야간에는 불필요한 값을 0으로 밀어버림으로써, 특정 시간대 상권의 파워를 모델에게 명확히 알려주겠다는 의도에서 출발했습니다.</li>
</ul>
</li>
<li><b>학습 및 결과 1:</b>
<ul>
<li>실제로 검증 오차(RMSLE)는 Baseline 0.724 → 시너지 변수 도입 후 0.644로 전반적으로 개선됐습니다.</li>
<li>다만 개별 피처 단위로 보면, <code>synergy_biz_weekday</code>처럼 사람이 직접 규칙을 짜서 만든 피처는 요일·시간 조건에 따라 값이 갑자기 0으로 급추락하는 등 불필요한 굴곡(단절)을 만들었고, 이런 피처들은 여러 모델에서 중요도가 최하위권에 머물렀습니다.<br/><br/></li>
</ul>
</li>
<li><b>원인 분석:</b>
<ul>
<li>사람이 머리로 유추해 만든 인위적인 곱셈 규칙은 데이터의 순수한 연속성을 훼손하고 모델 학습을 과도하게 복잡하게 만드는 '노이즈'로 작용한다는 원인을 도출했습니다.</li>
<li>이에 따라, 사람이 인위적으로 수식을 꼬는 방식 대신 실제 데이터의 통계적 패턴을 가장 직관적이고 안정적으로 반영할 수 있는 전면적인 대안이 필요하다고 판단했습니다.</li>
</ul>
</li>
<li><b>해결 과정:</b>
<ul>
<li>복잡한 교차 곱셈 변수 대신 단순 통계 평균을 쓴 타겟 인코딩 계열(<code>_station_dow_hour_mean</code>)을 도입했습니다.</li>
<li>대여소 번호(<code>station_id</code>), 요일(<code>day_of_week/is_weekend)</code>, 시간대(<code>hour</code>)를 그룹화하여 4가지 타겟(일반/새싹 대여 및 반납 건수)의 평균을 산출했습니다.</li>
<li>이때 <b>Train set에서만 집계하여 시계열 데이터 누수(Data Leakage)를 완벽히 방지</b>했습니다.</li>
</ul>
</li>
<li><b>결과):</b>
<ul>
<li>검증 오차(RMSLE)는 Baseline 0.724 → 시너지 변수 도입 0.644 → 타겟 인코딩 적용 0.582로, 피처가 고도화될수록 예측 오차가 단계적으로 줄어들었습니다.</li>
<li>모델 학습 효율을 저하시키던 복잡한 교차 변수 및 실효성이 떨어진 단일 인프라 피처들은 과감하게 제거 대상으로 분류했습니다.</li>
<li>사람이 인위적으로 가공한 복잡한 교차 변수보다, 누수 방지 원칙 하에 과거 데이터의 통계적 평균(타겟 인코딩)을 단순한 구조로 넣어주는 것이 AI 모델의 정확한 학습에 더 강력하게 작용했습니다.</li>
</ul>
</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3a08f1a411a480e08d17e8da40a8319a_8.png"/></figure>
<p></p>
<p></p>
<p></p>
