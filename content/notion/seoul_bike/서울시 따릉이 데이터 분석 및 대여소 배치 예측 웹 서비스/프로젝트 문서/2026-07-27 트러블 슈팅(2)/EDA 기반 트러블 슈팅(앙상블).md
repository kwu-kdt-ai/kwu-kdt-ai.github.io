---
id: 3aa8f1a411a480c5b53ee73521ba9761
제목: EDA 기반 트러블 슈팅(앙상블)
아이콘: 📁
상위_페이지_id: 3aa8f1a411a480f6b784fe435d57a859
순서: 150
형식: html
---

<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3aa8f1a411a480c5b53ee73521ba9761_1.png"/></figure>
<h2></h2>
<p><b>1. "한 모델의 확신보다, 여러 모델의 합의가 낫다" (Voting 앙상블 채택)</b></p>
<ul>
<li>해당 로직: <code>VotingRegressor(estimators=[LightGBM, XGBoost])</code> — 두 모델의 예측값을 평균</li>
<li>가설 설정: baseline 단계에서 LightGBM, XGBoost를 포함한 8개 모델을 각각 Optuna로 튜닝했을 때, 트리 기반 모델이 선형 모델보다 확실히 우세했습니다. 그래서 "가장 성능 좋은 단일 모델 하나만 골라 쓰면 충분하다"고 가정했습니다.</li>
<li>가설의 재정립: 하지만 개별 모델의 오차를 뜯어보니, LightGBM과 XGBoost가 잘 맞히는 구간과 못 맞히는 구간이 서로 달랐습니다. "가장 좋은 모델 하나"보다 "서로 다른 방식으로 틀리는 모델들을 섞어 오차를 상쇄"시키는 쪽이 더 안정적일 수 있다는 쪽으로 방향을 바꿨습니다.</li>
<li>원인 분석 및 사고의 전환: 단일 모델은 특정 상황에서 유독 약점을 보이면 예측 전체가 흔들리는 리스크가 있습니다. 앙상블은 한 모델의 약점을 다른 모델이 메워주는 구조라 극단적 실패 가능성을 줄여줍니다. 팀 규칙에서 Voting을 "기준선으로 반드시 제출"하도록 못 박은 이유이기도 합니다.</li>
<li>해결 과정: <code>TransformedTargetRegressor</code>로 감싸 <code>log1p</code> 학습 → <code>expm1</code> 복원을 자동화했고, 하이퍼파라미터는 튜닝 실험에서 MLflow API로 <code>best_params</code>를 직접 불러와 재사용했습니다.</li>
<li>결과 (실측): 검증 RMSLE는 일반 대여 0.506 / 일반 반납 0.480 / 새싹 대여 0.190 / 새싹 반납 0.193이었습니다. 여러 모델의 '평균적인 의견'을 반영하는 견고한 기준선 역할을 했습니다.</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3aa8f1a411a480c5b53ee73521ba9761_2.png"/></figure>
<hr/>
<p><b>2. "평균만 내는 건 아깝다 — 모델의 판단까지 학습시키자" (Stacking 도입과 데이터 누수 방어)</b></p>
<ul>
<li>해당 로직: <code>ManualStackingRegressor</code> (Base: LightGBM/XGBoost → Meta: Ridge, <code>TimeSeriesSplit(n_splits=5)</code> 기반 OOF)</li>
<li>가설 설정: "이 시점엔 LightGBM을, 저 시점엔 XGBoost를 더 믿어야 한다"는 판단 자체를 메타모델(Ridge)에게 학습시키면 성능이 더 오를 거라 가정하고, sklearn 기본 <code>StackingRegressor</code>를 그대로 쓰려 했습니다.</li>
<li>가설의 재정립: 시계열 데이터에 그대로 적용하니 <code>ValueError: cross_val_predict only works for partitions</code>가 발생했습니다.</li>
<li>원인 분석 및 사고의 전환: sklearn의 <code>cross_val_predict</code>는 전체 데이터를 정확히 한 번씩만 예측해야 한다는 조건을 강제하는데, <code>TimeSeriesSplit</code>은 맨 앞 구간에 대해 OOF 예측이 애초에 불가능합니다. 일반적인 K-Fold 도구를 순서가 있는 시계열에 그대로 쓸 수 없다는 걸 깨달은 지점입니다.</li>
<li>해결 과정: <code>TimeSeriesSplit</code> 폴드를 직접 순회하며 OOF 예측을 만드는 <code>ManualStackingRegressor</code>를 새로 설계했습니다. OOF가 없는 맨 앞 구간은 메타모델 학습에서 제외했습니다.</li>
<li>결과 (실측): 검증 RMSLE는 일반 대여 0.503 / 일반 반납 0.478 / 새싹 대여 0.190 / 새싹 반납 0.193으로, Voting과 거의 동일했습니다. 메타모델까지 학습시키는 복잡함이 뚜렷한 이득으로 이어지지는 않았습니다.</li>
<li></li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3aa8f1a411a480c5b53ee73521ba9761_3.png"/></figure>
<p><b>3. "복잡함이 항상 정답은 아니다" (Voting vs Stacking 실측 비교)</b></p>
<ul>
<li>해당 로직: Voting 4개 run vs Stacking 4개 run — 타깃별 검증 RMSLE 직접 비교</li>
<li>가설 설정: Stacking이 더 정교한 방식이니 모든 타깃에서 Voting을 앞설 것이라 예상했습니다.</li>
<li>가설의 재정립: 실제 비교(일반 대여 0.506→0.503 / 일반 반납 0.480→0.478 / 새싹 대여·반납 0.190대 동일)에서 두 방식의 차이는 사실상 오차 범위 안이었습니다.</li>
<li>원인 분석 및 사고의 전환: 두 base 모델(LightGBM, XGBoost)의 예측 경향 자체가 이미 비슷해, 메타모델이 둘 사이에서 조정할 여지가 크지 않았던 것으로 보입니다.</li>
<li>해결 과정: 성능 차이가 유의미하지 않다면, 학습 시간이 더 오래 걸리는 Stacking을 고집할 이유가 없다고 판단해 단순함(Voting)을 우선하는 쪽으로 정리했습니다.</li>
<li>결과 (실측): "더 정교한 방법 = 더 좋은 성능" 공식이 성립하지 않았고, "단순한 방법으로도 충분했다"는 것 자체가 유의미한 결론이 되었습니다.</li>
<li></li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3aa8f1a411a480c5b53ee73521ba9761_4.png"/></figure>
<p><b>4. "성적표는 딱 한 번만 받는다 — 그리고 그 결과는 기대 이상이었다" (X_test 오염 방지 원칙과 일반화 성능)</b></p>
<ul>
<li>해당 로직: <code>FinalTest_{target}</code> — 한 번도 쓴 적 없는 X_test/Y_test로 단 한 번 최종 평가</li>
<li>가설 설정: 검증에서 나온 RMSLE(0.19~0.51대)가 테스트에서도 비슷한 수준일 거라 예상했습니다.</li>
<li>가설의 재정립: 실제로는 일반 대여 0.503→0.489, 일반 반납 0.478→0.471, 새싹 대여 0.190→0.135, 새싹 반납 0.193→0.136로, 특히 새싹 타깃에서 크게 좋아졌습니다.</li>
<li>원인 분석 및 사고의 전환: val 기준으로 여러 번 비교·선택하는 과정 자체가 val에 살짝 맞춰지는 위험이 있어, test는 마지막에 딱 한 번만 보는 원칙을 지켰습니다. 그 결과 처음 보는 기간에서도 모델이 안정적으로(오히려 더 낫게) 작동함을 확인했습니다.</li>
<li>해결 과정: 챔피언 모델을 X_train으로 재학습시키고 X_test로 딱 한 번 평가해 <code>FinalTest_{target}</code>로 MLflow에 기록, 이후 재튜닝 근거로는 쓰지 않기로 했습니다.</li>
<li>결과 (실측): val 안에서 모델 선택을 끝내고 test는 순수 검증 관문으로만 남겨, 실제로 일반화 성능이 검증 단계보다 더 좋게 나오는 결과를 얻었습니다.</li>
<li></li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/3aa8f1a411a480c5b53ee73521ba9761_5.png"/></figure>
<hr/>
<p></p>
<p></p>
