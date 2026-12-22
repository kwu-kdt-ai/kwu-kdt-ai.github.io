---
id: 6058f1a411a4829ca5ec81c31e7c2205
제목: CNN 모델 전체 비교(11.04)
아이콘: 📊
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1250
형식: html
---

<ul>
<li>기준값은 사진 1장 평가로 정했고, 서버는 3장 다수결 (11/04 팀장 안내, 아직 main 전)</li>
<li><b>고르기는 548 학습용 val 115명만</b> (팀 확정 규칙). 아래 팀 사진 · 71421 · CEW · 173 · 548 train 은 <b>비교 · 확인용</b> — 이 숫자로 다시 고르지 않음</li>
<li>151명 (548 Validation) 은 아직 안 잼 — 최종 모델 · 기준 모델 각 1회 (규칙 10)</li>
<li>오경보 = 뜬 눈인데 서버가 취소 못 함 (앱 경고 나감) · 취소 = CNN &lt; t − 0.1 그리고 EAR ≥ 0.26 · 분모 = 얼굴 찾은 사진</li>
</ul>
<h2>1. 모델</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>학습 사슬</th><th>서버 t</th></tr></thead><tbody><tr><td><code>eye_cnn.pt</code></td><td>MRL (외국인 적외선)</td><td>(예전)</td></tr><tr><td><code>eye_cnn_aihub.pt</code></td><td>MRL → 173 (한국인 적외선)</td><td>0.4 (10/28 ~ 11/02 서버)</td></tr><tr><td><code>eye_cnn_548.pt</code></td><td>MRL → 173 → 548 G1 324명 (한국인 컬러)</td><td><b>0.4 (지금 서버)</b></td></tr><tr><td><code>eye_cnn8_resnet18.pt</code></td><td><code>eye_cnn_aihub</code> → 548 컬러 + 상황 증강</td><td>—</td></tr><tr><td><code>eye_cnn8_resnet18_ir.pt</code></td><td>위 + 173 적외선 30% 섞음</td><td>—</td></tr><tr><td><code>eye_cnn12_k100_100_s0.pt</code></td><td>MRL → 173 → 548 <b>763명</b> (기준, vscale 없음)</td><td>0.12 (val 에서 고름)</td></tr><tr><td><code>eye_cnn12_k085_100_s0.pt</code></td><td>위 + MRL vscale k ∈ [0.85, 1.0]</td><td>0.11</td></tr><tr><td><code>eye_cnn12_k075_100_s0.pt</code></td><td>vscale [0.75, 1.0]</td><td>0.11</td></tr><tr><td><code>eye_cnn12_k075_090_s0.pt</code></td><td>vscale [0.75, 0.9]</td><td>0.11</td></tr><tr><td><code>eye_cnn12_k080_080_s0.pt</code></td><td>vscale 0.8 고정</td><td>0.13</td></tr></tbody></table></div>
<h2>2. 데이터 나누기 (사용자 요청 기준)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>국내 / 국외</th><th>적외선 / 컬러→흑백</th><th>학습에 썼나</th><th>역할</th></tr></thead><tbody><tr><td>MRL test</td><td>국외</td><td>적외선</td><td>안 씀 (MRL train 은 씀)</td><td>참고 (Colab 값)</td></tr><tr><td>AI-Hub 173 train / test</td><td>국내</td><td>적외선</td><td>train 씀 / test 안 씀</td><td>참고</td></tr><tr><td>AI-Hub 548 train (648명)</td><td>국내</td><td>컬러→흑백 (웹캠)</td><td><b>씀</b></td><td>외움 확인</td></tr><tr><td>AI-Hub 548 학습용 val (115명)</td><td>국내</td><td>컬러→흑백</td><td>조기 종료 · <b>고르기</b></td><td>고르기</td></tr><tr><td>AI-Hub 548 Validation (151명)</td><td>국내</td><td>컬러→흑백</td><td>안 씀</td><td>성능 측정 (1회, 아직)</td></tr><tr><td>팀 사진</td><td>국내</td><td>컬러→흑백 (폰)</td><td>안 씀</td><td>시연 확인</td></tr><tr><td>AI-Hub 71421 Validation</td><td>국내</td><td>컬러→흑백 (스마트폰 · 차량 LCD 등)</td><td>안 씀</td><td>외부 시험</td></tr><tr><td>CEW</td><td>국외</td><td>컬러→흑백 (저해상도 얼굴)</td><td>안 씀</td><td>참고</td></tr></tbody></table></div>
<h2>3. CNN 단독 (눈 사진, 기준 0.4, 균형 정확도 = (감음 재현율 + 뜸 재현율) / 2)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>548 train (학습 O)</th><th>548 val 115명 (감음 · 뜸)</th><th>548 반쯤 → 감음</th><th>173 train (학습 O)</th><th>173 test (감음 · 뜸)</th><th>MRL test (Colab)</th></tr></thead><tbody><tr><td><code>eye_cnn</code> (MRL)</td><td>87.0%</td><td>87.1% (75.9 · 98.2)</td><td>20.3%</td><td>78.5%</td><td>81.3% (91.9 · 70.6)</td><td>95.9% (기준 0.5)</td></tr><tr><td><code>eye_cnn_aihub</code></td><td>79.4%</td><td>79.1% (58.4 · 99.8)</td><td>7.1%</td><td>96.2%</td><td><b>94.5%</b> (93.8 · 95.1)</td><td>96.3%</td></tr><tr><td><code>eye_cnn_548</code> (지금 서버)</td><td>99.1%</td><td>98.4% (97.9 · 98.9)</td><td>53.8%</td><td>84.6%</td><td>83.1% (98.3 · 68.0)</td><td>80.8%</td></tr><tr><td><code>eye_cnn8_resnet18</code></td><td>98.9%</td><td>98.6%</td><td>53.3%</td><td>85.1%</td><td>82.9%</td><td>—</td></tr><tr><td><code>eye_cnn8_resnet18_ir</code></td><td>98.6%</td><td>98.2% (97.6 · 98.8)</td><td>49.7%</td><td>94.5%</td><td><b>93.8%</b> (95.8 · 91.9)</td><td>—</td></tr><tr><td><code>k100_100</code> (기준)</td><td>99.4%</td><td>98.5% (98.1 · 98.9)</td><td>57.4%</td><td>88.9%</td><td>87.9%</td><td>82.4%</td></tr><tr><td><code>k085_100</code></td><td>99.5%</td><td><b>98.8%</b></td><td>52.9%</td><td>88.4%</td><td><b>88.3%</b></td><td><b>83.6%</b></td></tr><tr><td><code>k075_100</code></td><td>99.5%</td><td>98.7%</td><td>52.9%</td><td>87.7%</td><td>86.0%</td><td>82.2%</td></tr><tr><td><code>k075_090</code></td><td>99.5%</td><td>98.6%</td><td>52.3%</td><td>88.5%</td><td>88.1%</td><td>80.8%</td></tr><tr><td><code>k080_080</code></td><td>99.3%</td><td>98.7%</td><td>56.8%</td><td>86.8%</td><td>85.2%</td><td>76.3%</td></tr></tbody></table></div>
<ul>
<li>548 train 은 감음 · 뜸 6,000개씩 뽑음 (시드 0), 173 train 도 같음. 173 test 33,430개 (PC 에서 노트북 3-2 와 같은 방식으로 분할을 다시 만듦 — Colab 33,190 과 240개 차이, 참고용)</li>
<li>MRL test 는 Colab W&amp;B 값 (12번 모델은 기준 0.4, 예전 모델은 기준 0.5 — 11/03 정리)</li>
<li><b>학습 O vs X (같은 548):</b> train 99.3 ~ 99.5% vs val 98.5 ~ 98.8% → 차이 1%p 안쪽, 외움 작음</li>
<li><b>국내 컬러 vs 국내 적외선:</b> 548 로 이어 학습한 모델은 173 test 가 83 ~ 88% 로 떨어짐 (<code>eye_cnn_aihub</code> 94.5%) — 적외선 일부 잊음. 적외선 섞은 <code>eye_cnn8_resnet18_ir</code> 만 둘 다 유지 (98.2% · 93.8%)</li>
<li><b>국외 적외선 (MRL):</b> 컬러로 이어 학습하면 76 ~ 84% — 강사님 말씀대로 참고 (떨어져도 괜찮음)</li>
<li>12번 기준(763명) 은 지금 서버 <code>eye_cnn_548</code>(324명) 보다 173 · MRL 이 조금 나음 (87.9 vs 83.1%)</li>
</ul>
<h2>4. 서버 판정 (얼굴 사진 → MediaPipe · crop_eye · EAR · CNN), 각 모델 자기 t</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델 (t)</th><th>val 115명 오경보 · 감은 눈 취소 · 반쯤 취소</th><th>팀 사진 일반 (오경보 · 반쯤 취소)</th><th>팀 조건 사진 오경보</th><th>71421 오경보</th><th>CEW 오경보</th></tr></thead><tbody><tr><td><code>eye_cnn_aihub</code> (0.4)</td><td>0.5% · <b>9.6%</b> · 70.4%</td><td>0.0% · 26.6%</td><td>33.9%</td><td>41.5%</td><td>41.9%</td></tr><tr><td><code>eye_cnn_548</code> (0.4, 지금)</td><td>1.0% · 0.3% · 43.5%</td><td>0.6% · 22.9%</td><td>33.9%</td><td>41.9%</td><td>68.5%</td></tr><tr><td><code>eye_cnn8_resnet18_ir</code> (0.4)</td><td>—</td><td>0.0% · 24.8%</td><td>39.0%</td><td>48.8%</td><td>67.9%</td></tr><tr><td><code>k100_100</code> 기준 (0.12)</td><td>2.8% · 0 · 31.2%</td><td>1.2% · 12.8%</td><td>40.7%</td><td>50.2%</td><td>89.9%</td></tr><tr><td><code>k085_100</code> (0.11)</td><td>2.5% · 0 · 29.6%</td><td>5.6% · 6.4%</td><td>45.8%</td><td>50.8%</td><td>90.6%</td></tr><tr><td><code>k075_100</code> (0.11)</td><td>2.8% · 0 · 30.1%</td><td>1.2% · 11.9%</td><td>35.6%</td><td>49.9%</td><td>88.8%</td></tr><tr><td><code>k075_090</code> (0.11)</td><td>2.7% · 0 · 33.4%</td><td>1.9% · 5.5%</td><td>39.0%</td><td>47.2%</td><td>89.3%</td></tr><tr><td><b><code>k080_080</code></b><b> (0.13)</b></td><td>2.5% · 0 · <b>27.7%</b></td><td>3.1% · 9.2%</td><td>42.4%</td><td>52.2%</td><td>90.9%</td></tr></tbody></table></div>
<ul>
<li>감은 눈 취소: 팀 사진 · 71421 (261장) · CEW (1,174장) 전 모델 <b>건</b></li>
<li>건수: val 115명 뜸 5,581 · 감음 604 · 반쯤 635 (판정 불가 169 · 45 · 12, 모두 얼굴 못 찾음) / 팀 일반 뜸 160 · 감음 159 · 반쯤 109 / 조건 뜸 59 · 감음 29 / 71421 뜸 795 · 감음 261 / CEW 뜸 1,229 · 감음 1,174</li>
</ul>
<p><b>같은 t = 0.4 로 맞추면</b> (val 115명 반쯤 취소): <code>eye_cnn_548</code> 43.5% · 12번 5개 42.2 ~ 45.7% → <b>반쯤 취소가 줄어든 대부분은 t 를 낮춘 효과</b>, vscale 자체 효과는 시드 0 에서 기준 대비 −3.5%p (k080_080, t 각자)</p>
<h2>5. 읽는 법 · 주의</h2>
<ul>
<li><b>t 가 0.11 ~ 0.13 (범위 바닥):</b> 새 모델은 뜬 눈을 감음 확률 거의 0 으로 봄 → 오경보 3% 를 바닥 근처 t 에서 이미 만족 → 규칙상 가장 낮은 t. 2개 설정은 범위 하한 0.11 에 걸림 → 순위가 범위 하한 영향을 받음 (팀장 보고 필요)</li>
<li>t 를 낮추면 "확실히 뜸" 이 감음 확률 0.01 ~ 0.03 미만일 때만 → 반쯤 취소 ↓ (졸음 놓침 ↓) 대신 뜬 눈 오경보 ↑ — 팀 사진 일반 0.6 → 1 ~ 6%, 71421 42 → 47 ~ 52%, CEW 68 → 89 ~ 91%</li>
<li><b>71421 오경보 40 ~ 50% 는 모델 상관없이 높음</b> (예전 <code>eye_cnn_aihub</code> 도 41.5%) → CNN 이 아니라 EAR ≥ 0.26 조건에서 걸림 (확인: <code>eye_cnn_548</code> 취소 못 한 333장 중 <b>326장이 EAR &lt; 0.26</b>, CNN 이 막은 건 56장 · 둘 다 49장. 화면을 내려다보는 각도라 EAR 이 낮은 것으로 추정, 11/03 은 'CNN 감음 판정' 기준이라 낮게 보였음)</li>
<li>CEW 는 원인 확인 결과대로 (해상도 일부 + 사진 자체 차이) 참고만</li>
<li>팀 조건 사진 (고개 · 마스크 · 선글라스) 오경보 34 ~ 46% — 3장 다수결로도 안 풀리는 쪽 (팀장 안내)</li>
</ul>
<h2>6. 지금 판단 (시드 0, 잠정)</h2>
<ul>
<li>후보 5개 전부 (감은 눈 취소 0, 오경보 ≤ 3%). 반쯤 취소 낮은 순: <b>k080_080 27.7%</b> · k085_100 29.6% · k075_100 30.1% · 기준 31.2% · k075_090 33.4%</li>
<li>잠정: <code>k080_080</code> (기준보다 3.5%p 낮음 &gt; 2%p) → <b>시드 1 재확인 (k080_080 · k085_100 · 기준)</b> 뒤 확정</li>
<li>팀원 공유 pt: 시드 재확인 · 151명 1회 뒤 확정 (지금은 잠정 <code>eye_cnn12_k080_080_s0.pt</code> + t 0.13)</li>
</ul>
<h2>7. 최종 — 시드 재확인 · 151명 1회</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>설정</th><th>115명 반쯤 취소 시드 0 / 1 / 평균</th><th>t (시드 0 / 1)</th></tr></thead><tbody><tr><td><b>k085_100</b></td><td>29.6 / 29.6 / <b>29.6%</b></td><td>0.11 / 0.11</td></tr><tr><td>k080_080</td><td>27.7 / 32.8 / 30.2%</td><td>0.13 / 0.11</td></tr><tr><td>k100_100 (기준)</td><td>31.2 / 34.2 / 32.7%</td><td>0.12 / 0.11</td></tr></tbody></table></div>
<ul>
<li>판정 k085_100 (기준보다 3.1%p ↓) → <code>eye_cnn12_k085_100_s0.pt</code> + t 0.11 (config 는 강사님 보고 뒤 팀장)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>151명 (1회)</th><th>오경보</th><th>감은 눈 취소</th><th>반쯤 취소</th></tr></thead><tbody><tr><td>최종 k085_100 · 0.11</td><td>5.1% (377/7,380)</td><td>0/900</td><td>34.9% (283/810)</td></tr><tr><td>기준 · 0.12</td><td>4.5% (330/7,380)</td><td>0/900</td><td>33.6% (272/810)</td></tr><tr><td>지금 <code>eye_cnn_548</code> · 0.4</td><td>3.2% (236/7,380)</td><td>0/900</td><td>43.6% (353/810)</td></tr></tbody></table></div>
<ul>
<li>151명에서 vscale 우위 재현 안 됨, 오경보 3% 넘음, 같은 오경보에서 곡선 거의 겹침 → 개선은 대부분 t 효과</li>
<li>팀 사진 (최종 0.11): 일반 오경보 5.6% (9/160) · 반쯤 취소 6.4% · 고개 돌림 3/20 · 선글라스 10/10</li>
</ul>
