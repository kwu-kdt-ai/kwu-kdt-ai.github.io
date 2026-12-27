---
id: 43e8f1a411a4804e8db9c2dcda0edc35
제목: RandomForest
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
순서: 270
형식: html
---

<h2>역할</h2>
<ul>
<li>여러 의사결정 트리를 독립적으로 학습한 뒤 평균하는 배깅(Bagging) 모델, 예측값의 분산 감소와 앙상블 안정성에 유리</li>
<li>튜닝 초점: 트리 깊이와 분할 조건 제한, 피처 무작위 선택으로 트리 간 다양성 확보</li>
</ul>
<h2>주요 파라미터</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파라미터</th><th>의미</th><th>탐색 범위/값</th></tr></thead><tbody><tr><td><code>n_estimators</code></td><td>생성할 트리 개수</td><td>100 ~ 1000</td></tr><tr><td><code>max_depth</code></td><td>트리의 최대 깊이</td><td>탐색 기록 없음</td></tr><tr><td><code>min_samples_split</code></td><td>노드 분할에 필요한 최소 샘플 수</td><td>탐색 기록 없음</td></tr><tr><td><code>max_features</code></td><td>분할마다 살펴볼 최대 피처 수</td><td><code>sqrt</code>, <code>log2</code>, <code>None</code> 후보</td></tr></tbody></table></div>
<h2>튜닝 방향</h2>
<ul>
<li><code>max_depth</code>를 제한해 트리가 노이즈까지 학습하는 것 방지 (데이터가 적을수록 낮게)</li>
<li><code>min_samples_split</code>을 키워 지나치게 세밀한 분할 방지</li>
<li><code>max_features</code>를 전체 피처의 제곱근(<code>sqrt</code>)이나 로그(<code>log2</code>)로 두어 트리 간 다양성 확보</li>
<li>07.18 첫 튜닝에서 RMSLE 0, 2분 만에 학습 종료 ⇒ 코드 재작성 후 트리 수 100 ~ 1000, <code>max_features</code>에 <code>None</code> 추가, 50 trials로 재실행</li>
<li>07.18 분담 때 탐색 범위를 바꿔 3 ~ 4회 실행하기로 계획 (세부 기록에는 1회분 결과만 남아 있음)</li>
<li>2차 튜닝 담당: 권덕윤</li>
</ul>
<h2>결과</h2>
<p>2차 튜닝 검증 RMSLE</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>RMSLE</th><th>실행</th></tr></thead><tbody><tr><td><code>general_rent_cnt</code></td><td>0.5166</td><td><code>RandomForest_general_rent_cnt</code></td></tr><tr><td><code>general_rtn_cnt</code></td><td>0.4888</td><td><code>RandomForest_general_rtn_cnt</code></td></tr><tr><td><code>sprout_rent_cnt</code></td><td>0.1915</td><td><code>RandomForest_sprout_rent_cnt</code></td></tr><tr><td><code>sprout_rtn_cnt</code></td><td>0.1920</td><td><code>RandomForest_sprout_rtn_cnt</code></td></tr></tbody></table></div>
<p><span style="background:rgba(120,120,120,.12);">⚠ 세부 기록 표는 RMSLE와 MAE 열이 뒤바뀌어 있어 MAE 칸의 값을 RMSLE로 옮겨 적음 (README의 0.51667과 일치)</span></p>
<ul>
<li>베이스라인 대비 <code>general_rent_cnt</code> RMSLE 0.52536 ⇒ 0.51667</li>
<li>최종 모델 사용
<ul>
<li><code>sprout_rtn_cnt</code>: RandomForest 단일 모델 (테스트 RMSLE 0.13567)</li>
</ul>
</li>
<li>세부 기록: <a class="n-link" href="#seoul_bike/n/5138f1a411a4821a9e0381e6656e7678">RandomForest (2차)</a></li>
</ul>
