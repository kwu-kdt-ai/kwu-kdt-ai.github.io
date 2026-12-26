---
id: 43e8f1a411a4804e8db9c2dcda0edc35
제목: Base 모델 RandomForest
아이콘: /notion/icons/layers_gray.svg
상위_페이지_id: 43e8f1a411a48055b074e9be99ee1034
순서: 370
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>핵심</b></span> 여러 의사결정 트리 독립적 생성 및 Bagging ⇒ 분산 저하 및 앙상블 예측 안정성 상승</p>
<hr/>
<p><span style="background:rgba(212,76,71,.13);"><b>목표</b></span>  예측값의 변동성(분산) 감</p>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>파라미터</b></td><td><b>의미</b></td><td><b>튜닝 방향성</b></td></tr><tr><td><b><code>max_depth</code></b></td><td>트리가 무한정 깊어지는 것 방지 ⇒ 노이즈 학습 방지</td><td>데이터 수가 적을수록 과적합을 막기 위해 값을 낮춤</td></tr><tr><td><b><code>min_samples_split</code></b></td><td>노드를 분할하기 위해 필요한 최소 샘플 수</td><td>값 증가 ⇒ 모델이 너무 세밀하고 복잡하게 학습하는 것 방지</td></tr><tr><td><b><code>max_features</code></b></td><td>각 분할에서 탐색할 최대 피처의 수</td><td>전체 피처의 제곱근(<code>sqrt</code>)이나 로그(<code>log2</code>)로 설정 ⇒ 트리들 간의 다양성 확보</td></tr></tbody></table></div></div></div>
<p></p>
