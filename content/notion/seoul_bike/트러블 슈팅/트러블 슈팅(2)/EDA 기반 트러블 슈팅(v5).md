---
id: 97e8f1a411a483158f8f01ae4fff6b2a
제목: EDA 기반 트러블 슈팅(v5)
아이콘: /notion/icons/search_gray.svg
상위_페이지_id: 43e8f1a411a48098b583e0c551768727
순서: 730
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb"><p>v5 인프라 시너지 초안, 최종 정리본은 <a class="n-link" href="#seoul_bike/n/4788f1a411a483cc9fa781a04f85a387">EDA 기반 트러블 슈팅(v5)</a></p></div></div>
<h2>인프라 시너지 (초안)</h2>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/97e8f1a411a483158f8f01ae4fff6b2a_a978f1a4.png"/></figure>
<ul>
<li><b>가설:</b> 상업시설 수(<code>biz_cnt_300m</code>) 및 공원 수(<code>park_cnt_500m</code>) 같은 공간 정보와 시계열 정보를 각각 독립 피처로 적용
<ul>
<li>주변 인프라가 풍부할수록 유동인구가 많아 기본 수요가 높을 것으로 예상</li>
<li>시계열 정보와 결합하면 특정 시간대 기본 수요 설명에 유리할 것으로 예상</li>
</ul>
</li>
<li><b>문제:</b> 인프라가 특정 시간대에 어떤 의미를 갖는지 모델이 스스로 예측하지 못함</li>
<li><b>원인:</b> 공간 및 시계열 데이터 나열만으로는 이용객 행동 패턴 전달이 어려움</li>
<li><b>해결 방향:</b> 시간 조건 × 인프라 교차 시너지 변수(<code>synergy_biz_weekday</code>, <code>synergy_leisure_weekend</code>) 도입</li>
</ul>
