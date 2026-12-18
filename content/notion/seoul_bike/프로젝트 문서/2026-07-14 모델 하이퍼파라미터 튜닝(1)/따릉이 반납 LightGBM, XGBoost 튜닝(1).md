---
id: 3a08f1a411a48004b06be3e6a6efa537
제목: 따릉이 반납 LightGBM, XGBoost 튜닝(1)
아이콘: 📁
상위_페이지_id: 39d8f1a411a480f995ccd1c81dd007fc
순서: 162
---

## **🚲 자전거 반납 LightGBM, XGBoost 튜닝**

- **날짜:** 2026년 7월 14일
- **작성자:** 전지혜

**1. 목표**

- 기본 모델 대비 10% ~ 20% 성능 향상 (RMSLE 기준)

**2. 실험 환경**

- **탐색 횟수:** 모델당 5회 (총 20회 학습)
- **하이퍼파라미터 범위:**
    - `n_estimators`: 100~300
    - `learning_rate`: 0.01~0.1
    - `max_depth`: 5~10

<p><b>3. 실험 결과(MLflow 최적값)  </b>기준은 rmsle가 가장 낮은값</p>

![](/notion/img/3a08f1a411a48004b06be3e6a6efa537_1.png)

<div class="n-tw"><table class="n-table"><tr><td>타겟</td><td>모델</td><td>rmsle</td><td>mae</td><td>rmse</td></tr><tr><td>general_rtn_cnt</td><td>lgbm</td><td>0.60222171782853222</td><td><br/>2.0365314383675073</td><td><br/>3.5842608760778933</td></tr><tr><td>general_rtn_cnt</td><td>XGBoost</td><td>0.5603064851629401</td><td><br/>1.861562967300415</td><td><br/>3.276538772751774</td></tr><tr><td>sprout_rtn_cnt</td><td>lgbm</td><td>0.19051202241672033</td><td><br/>0.13241201255667062</td><td><br/>0.34523394815395253</td></tr><tr><td>sprout_rtn_cnt</td><td>XGBoost</td><td>0.19142887100629047</td><td><br/>0.13373902440071106</td><td><br/>0.34719296994436943</td></tr></table></div>
