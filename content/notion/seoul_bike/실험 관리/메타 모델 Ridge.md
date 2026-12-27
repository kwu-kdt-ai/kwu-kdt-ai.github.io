---
id: 43e8f1a411a48083ba6dfaa13e678ec4
제목: 메타 모델 Ridge
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
순서: 290
형식: html
---

<h2>역할</h2>
<ul>
<li>스태킹에서 Base 모델들의 예측값을 입력으로 받아 최종 예측을 내는 메타 모델</li>
<li>Base 모델 결과를 단순하게 묶어 특정 모델에 가중치가 쏠리지 않도록 구성</li>
</ul>
<h2>주요 파라미터</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파라미터</th><th>의미</th><th>탐색 범위/값</th></tr></thead><tbody><tr><td><code>alpha</code></td><td>메타 모델의 규제 강도</td><td>탐색 기록 없음</td></tr><tr><td><code>positive</code></td><td>가중치를 양수로만 제한할지 여부</td><td>기록 없음 (<code>True</code> 권장)</td></tr></tbody></table></div>
<h2>튜닝 방향</h2>
<ul>
<li><code>alpha</code>를 조금 크게 잡아 특정 Base 모델 예측값에 가중치가 쏠리는 것 방지</li>
<li><code>positive=True</code>로 Base 모델의 기여도(가중치)가 음수로 튀는 것을 막아 안정적이고 해석하기 쉬운 앙상블 결과 확보</li>
<li>메타 모델은 Base 모델 튜닝이 모두 끝난 뒤 진행 (07.18 분담)</li>
</ul>
<p><span style="background:rgba(120,120,120,.12);">⚠ 기존 결론 메모 "Baseline 기본 모델 쓰는 것으로 확정"은 어떤 값을 기본값으로 썼는지 기록이 없어 확인 필요 (alpha 기본값을 쓴 것으로 추정)</span></p>
<h2>결과</h2>
<ul>
<li>구성: Base LightGBM + XGBoost, 메타 모델 Ridge, <code>TimeSeriesSplit</code> 폴드를 직접 순회해 만든 OOF 예측으로 학습 (<code>ManualStackingRegressor</code>)</li>
<li><code>general_rent_cnt</code> 검증 RMSLE: Custom Stacking 0.50337 (Voting 0.50631, 단일 XGBoost 튜닝 0.50504보다 낮음)</li>
<li>최종 모델 사용
<ul>
<li><code>general_rent_cnt</code>: Custom Stacking (테스트 RMSLE 0.48941)</li>
<li><code>general_rtn_cnt</code>: Custom Stacking (테스트 RMSLE 0.47058)</li>
</ul>
</li>
</ul>
