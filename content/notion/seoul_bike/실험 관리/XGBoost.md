---
id: 43e8f1a411a4807193a0e810051d052a
제목: XGBoost
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
순서: 260
형식: html
---

<h2>역할</h2>
<ul>
<li>층(Level) 단위로 균형 있게 트리를 키우는 부스팅 모델, LightGBM보다 학습은 무겁지만 예측 성능이 안정적</li>
<li>튜닝 초점: 트리 깊이와 분할 조건 조절로 안정적인 기본 성능 확보</li>
</ul>
<h2>주요 파라미터</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파라미터</th><th>의미</th><th>탐색 범위/값</th></tr></thead><tbody><tr><td><code>learning_rate</code></td><td>학습 속도</td><td>0.005 ~ 0.1</td></tr><tr><td><code>n_estimators</code></td><td>생성할 트리 개수</td><td>100 ~ 800</td></tr><tr><td><code>max_depth</code></td><td>트리의 최대 깊이</td><td>4 ~ 12</td></tr><tr><td><code>min_child_weight</code></td><td>노드 분할에 필요한 최소 가중치 합</td><td>1 ~ 10</td></tr><tr><td><code>gamma</code></td><td>노드 분할에 필요한 최소 손실 감소량</td><td>탐색 기록 없음</td></tr><tr><td><code>subsample</code></td><td>트리마다 사용할 데이터 비율</td><td>0.6 ~ 1.0</td></tr><tr><td><code>colsample_bytree</code></td><td>트리마다 사용할 피처 비율</td><td>0.6 ~ 1.0</td></tr><tr><td><code>reg_alpha</code>, <code>reg_lambda</code></td><td>L1, L2 규제 강도</td><td>탐색 기록 없음</td></tr><tr><td><code>tree_method</code></td><td>트리 생성 방식</td><td><code>hist</code> 고정</td></tr></tbody></table></div>
<h2>튜닝 방향</h2>
<ul>
<li><code>learning_rate</code>는 낮게, <code>n_estimators</code>는 크게 설정 (LightGBM과 같은 방식)</li>
<li><code>max_depth</code>가 복잡도를 좌우하는 핵심 파라미터, 3 ~ 12 사이에서 탐색</li>
<li><code>gamma</code>를 키워 불필요한 가지 분할 억제 (과적합이 심할 때 효과적)</li>
<li><code>min_child_weight</code>를 키워 보수적이고 단순한 분할 유도</li>
<li><code>subsample</code>, <code>colsample_bytree</code>로 트리마다 다른 데이터와 피처를 보게 해 과적합 방지</li>
<li><code>reg_alpha</code>, <code>reg_lambda</code>를 키워 복잡한 트리에 페널티 부여</li>
<li>2차 튜닝은 기본, 안정성 중심(얕은 트리와 많은 트리 수), 밸런스 3가지 전략으로 탐색 (각 50 trials)</li>
<li>2차 튜닝 담당: 박은비</li>
</ul>
<h2>결과</h2>
<p>2차 튜닝 검증 RMSLE (타깃별 최고 실행)</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>RMSLE</th><th>실행</th></tr></thead><tbody><tr><td><code>general_rent_cnt</code></td><td>0.5050</td><td><code>XGBoost_general_rent_cnt_3</code> (밸런스)</td></tr><tr><td><code>general_rtn_cnt</code></td><td>0.4780</td><td><code>XGBoost_general_rtn_cnt_3</code> (밸런스)</td></tr><tr><td><code>sprout_rent_cnt</code></td><td>0.1907</td><td><code>XGBoost_sprout_rent_cnt</code> (기본)</td></tr><tr><td><code>sprout_rtn_cnt</code></td><td>0.1931</td><td><code>XGBoost_sprout_rtn_cnt</code> (기본)</td></tr></tbody></table></div>
<ul>
<li>베이스라인 대비 <code>general_rent_cnt</code> RMSLE 0.51257 ⇒ 0.50504 (단일 모델 중 최고)</li>
<li>최종 모델 사용
<ul>
<li><code>general_rent_cnt</code>, <code>general_rtn_cnt</code>: Custom Stacking의 Base 모델 (LightGBM과 함께 사용)</li>
</ul>
</li>
<li>세부 기록: <a class="n-link" href="#seoul_bike/n/2048f1a411a482afb3c3813b974048ed">XGBoost (2차)</a></li>
</ul>
