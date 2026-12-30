---
id: 3b28f1a411a480ddb50be5a51174ca36
제목: RandomForest 모델 하이퍼파라미터 튜닝
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3288f1a411a48081a4b7000b01a12b4d
날짜: '2026-07-18'
담당자:
- 권덕윤
진행_상태: 완료
형식: html
---

<h2>진행 기록</h2>
<ul>
<li>탐색 범위를 바꿔 3~4개를 실행하는 방식으로 RandomForest 튜닝 분담</li>
<li>튜닝 파일이 베이스라인을 실행해 MLflow에 잘못 업로드 ⇒ 기록 삭제 후 파일명을 tuning으로 변경</li>
<li>RMSLE 0, 2분 만에 학습이 끝나는 문제 ⇒ 코드 재작성 (트리 수 100~1000, <code>max_features</code>에 None 추가, 탐색 50회)</li>
</ul>
<h2>결과물</h2>
<ul>
<li>README 튜닝 결과 표 RandomForest 항목 (RMSLE 0.52536 ⇒ 0.51667)</li>
</ul>
<h2>할 일</h2>
<ul>
<li>통합 베이스라인으로 RandomForest 2차 튜닝</li>
<li><code>max_depth</code>, <code>min_samples_split</code>, <code>n_estimators</code>, <code>max_features</code> 탐색</li>
<li>타깃 4개별 결과를 MLflow <code>bike_demand_prediction_tuning</code> 실험에 기록</li>
</ul>
<h2>완료 기준</h2>
<ul class="n-todo">
<li>⬜ 타깃 4개 모두 튜닝 run 기록</li>
<li>⬜ 타깃별 <code>best_params.json</code> 저장</li>
<li>⬜ 튜닝 결과를 모델 하이퍼파라미터 튜닝(2)에 정리</li>
</ul>
