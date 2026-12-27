---
id: 43e8f1a411a48047924efcb979736036
제목: LightGBM
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
순서: 250
형식: html
---

<h2>역할</h2>
<ul>
<li>잎(Leaf) 단위로 트리를 깊게 키우는 부스팅 모델, 학습 속도는 빠르지만 과적합 위험이 큰 편</li>
<li>튜닝 초점: 잎 개수와 트리 깊이 등 복잡도 제어로 과적합 방지</li>
</ul>
<h2>주요 파라미터</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파라미터</th><th>의미</th><th>탐색 범위/값</th></tr></thead><tbody><tr><td><code>learning_rate</code></td><td>학습 속도</td><td>0.005 ~ 0.15 (log)</td></tr><tr><td><code>n_estimators</code></td><td>생성할 트리 개수</td><td>300 ~ 5000</td></tr><tr><td><code>num_leaves</code></td><td>트리 하나의 최대 잎 개수</td><td>4 ~ 128</td></tr><tr><td><code>max_depth</code></td><td>트리의 최대 깊이</td><td>3 ~ 12</td></tr><tr><td><code>min_child_samples</code></td><td>잎 노드에 필요한 최소 데이터 수</td><td>10 ~ 300</td></tr><tr><td><code>subsample</code></td><td>트리마다 사용할 데이터 비율</td><td>0.5 ~ 1.0</td></tr><tr><td><code>colsample_bytree</code></td><td>트리마다 사용할 피처 비율</td><td>0.5 ~ 1.0</td></tr><tr><td><code>reg_alpha</code>, <code>reg_lambda</code></td><td>L1, L2 규제 강도</td><td>1e-4 ~ 50 (log)</td></tr></tbody></table></div>
<h2>튜닝 방향</h2>
<ul>
<li><code>learning_rate</code>는 낮게, <code>n_estimators</code>는 크게 설정 (두 값은 반비례 관계)</li>
<li><code>num_leaves</code>와 <code>max_depth</code>를 함께 낮춰 트리가 지나치게 깊어지는 것 억제</li>
<li><code>min_child_samples</code>를 키워 소수의 데이터만 남는 잎 노드 방지 (<code>num_leaves</code>와 함께 조정)</li>
<li><code>subsample</code>, <code>colsample_bytree</code>를 1보다 작게 설정해 트리 간 다양성 확보와 과적합 억제</li>
<li><code>reg_alpha</code>, <code>reg_lambda</code>를 키워 모델 가중치 축소</li>
<li>2차 튜닝은 균형, 과적합 대응, 과소적합 대응, 빠른 실험 4가지 전략으로 탐색 (40 ~ 80 trials)</li>
<li>2차 튜닝 담당: 장수연</li>
</ul>
<h2>결과</h2>
<p>2차 튜닝 검증 RMSLE (타깃별 최고 실행)</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>RMSLE</th><th>실행</th></tr></thead><tbody><tr><td><code>general_rent_cnt</code></td><td>0.5078</td><td><code>LightGBM_general_rent_cnt_2</code> (과적합 대응)</td></tr><tr><td><code>general_rtn_cnt</code></td><td>0.4838</td><td><code>LightGBM_general_rtn_cnt_3</code> (과소적합 대응)</td></tr><tr><td><code>sprout_rent_cnt</code></td><td>0.1902</td><td><code>LightGBM_sprout_rent_cnt_2</code> (과적합 대응)</td></tr><tr><td><code>sprout_rtn_cnt</code></td><td>0.1930</td><td><code>LightGBM_sprout_rtn_cnt</code> (균형)</td></tr></tbody></table></div>
<ul>
<li>베이스라인 대비 <code>general_rent_cnt</code> RMSLE 0.51319 ⇒ 0.50778</li>
<li>최종 모델 사용
<ul>
<li><code>sprout_rent_cnt</code>: LightGBM 단일 모델 (테스트 RMSLE 0.13473)</li>
<li><code>general_rent_cnt</code>, <code>general_rtn_cnt</code>: Custom Stacking의 Base 모델 (XGBoost와 함께 사용)</li>
</ul>
</li>
<li>세부 기록: <a class="n-link" href="#seoul_bike/n/e6f8f1a411a48285a862810ef73a8b97">LightGBM (2차)</a></li>
</ul>
