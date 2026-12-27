---
id: 43e8f1a411a480429812cc5d0cfa9cd7
제목: 선형 모델 (Ridge, Lasso, ElasticNet)
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
순서: 280
형식: html
---

<h2>역할</h2>
<ul>
<li>회귀 계수에 규제를 거는 선형 회귀 모델 (Ridge는 L2, Lasso는 L1, ElasticNet은 L1과 L2 혼합)</li>
<li>트리 모델과 전혀 다른 원리로 예측해 앙상블의 다양성을 높이는 목적</li>
</ul>
<h2>주요 파라미터</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파라미터</th><th>의미</th><th>탐색 범위/값</th></tr></thead><tbody><tr><td><code>alpha</code></td><td>규제 강도</td><td>Ridge 1e-5 ~ 100 (log), Lasso 1e-6 ~ 10 (log), ElasticNet 1e-4 ~ 1.0 (log)</td></tr><tr><td><code>l1_ratio</code></td><td>L1과 L2 규제 혼합 비율 (ElasticNet 전용)</td><td>0.0 ~ 1.0</td></tr><tr><td><code>max_iter</code></td><td>학습 최대 반복 횟수</td><td>3회차에 3000 적용</td></tr><tr><td><code>tol</code></td><td>학습 종료 허용 오차</td><td>탐색 기록 없음</td></tr></tbody></table></div>
<h2>튜닝 방향</h2>
<ul>
<li><code>alpha</code>를 키워 회귀 계수를 0에 가깝게 억제</li>
<li><code>l1_ratio</code>로 ElasticNet의 최적 규제 조합 탐색</li>
<li>수렴 경고(Convergence Warning)가 뜨면 <code>max_iter</code>를 늘림</li>
<li><code>tol</code>을 키우면 학습은 빨라지지만 정밀도가 떨어지므로 시간 단축이 필요할 때만 조정</li>
<li>2차 튜닝은 기본, 광범위 탐색, 좁은 규제와 수렴 안정화, 강한 규제 4가지 전략으로 탐색 (각 30 trials)</li>
<li>2차 튜닝 담당: 김세호</li>
</ul>
<h2>결과</h2>
<p>2차 튜닝 검증 RMSLE (타깃별 최고 실행)</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>타깃</th><th>Ridge</th><th>Lasso</th><th>ElasticNet</th></tr></thead><tbody><tr><td><code>general_rent_cnt</code></td><td>0.6165</td><td>0.5984</td><td>0.6182</td></tr><tr><td><code>general_rtn_cnt</code></td><td>0.5835</td><td>0.5689</td><td>0.5842</td></tr><tr><td><code>sprout_rent_cnt</code></td><td>0.1953</td><td>0.1948</td><td>0.1949</td></tr><tr><td><code>sprout_rtn_cnt</code></td><td>0.1966</td><td>0.1950</td><td>0.1960</td></tr></tbody></table></div>
<p><span style="background:rgba(120,120,120,.12);">⚠ 4회차(강한 규제) 표는 RMSLE와 MAE 열이 뒤바뀌어 있어 MAE 칸의 값을 RMSLE로 읽음 (Lasso 0.5984는 README의 0.59835와 일치)</span></p>
<ul>
<li>베이스라인 대비 <code>general_rent_cnt</code> RMSLE: Lasso 0.62655 ⇒ 0.59835, Ridge 변화 없음, ElasticNet 0.60624 ⇒ 0.61820 (악화)</li>
<li>최종 모델 사용
<ul>
<li>선형 모델은 최종 모델의 Base 모델로 쓰이지 않음 (Custom Stacking의 Base는 LightGBM과 XGBoost)</li>
<li>Ridge는 Custom Stacking의 메타 모델로만 사용</li>
</ul>
</li>
<li>세부 기록: <a class="n-link" href="#seoul_bike/n/63b8f1a411a483e1b4238106e419c3e8">선형 모델 (2차)</a></li>
</ul>
