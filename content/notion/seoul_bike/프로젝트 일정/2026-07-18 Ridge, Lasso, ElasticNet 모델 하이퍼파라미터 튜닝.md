---
id: 3b28f1a411a48087a19fc9a6bc41b89f
제목: Ridge, Lasso, ElasticNet 모델 하이퍼파라미터 튜닝
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3288f1a411a48081a4b7000b01a12b4d
날짜: '2026-07-18'
담당자:
- 김세호
진행_상태: 완료
형식: html
---

<h2>진행 기록</h2>
<ul>
<li>탐색 범위를 광범위, 미세 조정, 과적합 방지 3세트로 나눠 튜닝</li>
<li>튜닝 1~4를 동시에 돌리다 학교 PC 메모리 부족으로 멈춰 1, 2만 나눠 실행</li>
<li>배포된 <code>tuning.ipynb</code>에서 튜닝 부분만 수정하고 하이퍼파라미터는 JSON으로 저장</li>
</ul>
<h2>결과물</h2>
<ul>
<li>MLflow 실험 <code>bike_demand_prediction_tuning</code> 기록 (README 기준 Lasso RMSLE 0.62655 ⇒ 0.59835)</li>
</ul>
<h2>할 일</h2>
<ul>
<li>통합 베이스라인으로 Ridge, Lasso, ElasticNet 2차 튜닝</li>
<li><code>alpha</code>, <code>l1_ratio</code> 탐색 범위를 조정하며 반복 실험</li>
<li>타깃 4개별 결과를 MLflow <code>bike_demand_prediction_tuning</code> 실험에 기록</li>
</ul>
<h2>완료 기준</h2>
<ul class="n-todo">
<li>⬜ 선형 모델 3종 × 타깃 4개 튜닝 run 기록</li>
<li>⬜ 타깃별 <code>best_params.json</code> 저장</li>
<li>⬜ 선형 모델의 한계를 트리 모델과 비교해 정리</li>
</ul>
