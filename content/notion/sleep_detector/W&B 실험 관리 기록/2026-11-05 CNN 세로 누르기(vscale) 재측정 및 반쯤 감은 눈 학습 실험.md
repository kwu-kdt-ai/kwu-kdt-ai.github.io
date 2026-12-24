---
id: 0f58f1a411a4820aa4ae01efe2884280
제목: CNN 세로 누르기(vscale) 재측정 및 반쯤 감은 눈 학습 실험
아이콘: 💙
상위_페이지_id: 5758f1a411a483edb971017795de5808
데이터베이스_id: 8ae8f1a411a4820cbaf98715c50acea4
날짜: '2026-11-05'
담당자:
- 장수연
형식: html
---

<h3>요약</h3>
<ul>
<li>세로 누르기 증강 선택 모델 <code>eye_cnn12_k085_100_s0</code> (세로 85 ~ 100% 누르기, 기준 0.11) 을 AI-Hub 548 Validation 151명 (한국인, 웹캠 컬러, 학습 제외) 에서 1회 측정 ⇒ <span style="background:rgba(212,76,71,.13);"><b>우위 재현 안 됨</b></span> (반쯤 취소 34.9% vs 기준 모델 33.6%)</li>
<li>반쯤 감은 눈 학습 실험 5개 (그룹 <code>exp13</code>) ⇒ 반쯤 감은 눈을 감음으로, 0.5 로, focal loss, 감음 65% 뽑기, 입력 96×96</li>
<li><span style="background:rgba(68,131,97,.14);">✅ 고르기 (AI-Hub 548 Training 중 고르기용 115명) ⇒ </span><span style="background:rgba(68,131,97,.14);"><code>eye_cnn13_half1_s0</code></span><span style="background:rgba(68,131,97,.14);"> (반쯤 ⇒ 감음 학습) 반쯤 취소 </span><span style="background:rgba(68,131,97,.14);"><b>24.3%</b></span><span style="background:rgba(68,131,97,.14);">, </span><span style="background:rgba(68,131,97,.14);"><code>eye_cnn13_focal_s0</code></span><span style="background:rgba(68,131,97,.14);"> (focal loss) 24.7% vs 기준 35.4%</span></li>
<li><code>eye_cnn13_half1_s0</code> ⇒ MRL Eye Dataset test 균형 <span style="background:rgba(212,76,71,.13);"><b>65.7%</b></span>, 적외선 뜬 눈도 감음 쪽으로 기울음</li>
</ul>
<h3>실험 개요</h3>
<hr/>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>목적</td><td>① 세로 누르기 증강 선택 모델 최종 측정 ② 반쯤 감은 눈 취소 줄이는 다른 방법 찾기</td></tr><tr><td>가설</td><td>반쯤 감은 눈을 "감음 쪽" 으로 학습하면 반쯤 취소 ↓ (대신 오경보 ↑ 가능)</td></tr><tr><td>배경</td><td>세로 누르기 증강 효과 = 대부분 기준값 t 를 다시 고른 효과, 정규화 × 5-fold 교차검증 및 개인 기준 ⇒ 효과 없음</td></tr><tr><td>상태</td><td>완료 (시드 1 재확인은 11/07)</td></tr><tr><td>그룹</td><td><code>eval</code> (측정), <code>exp13</code> (학습)</td></tr></tbody></table></div>
<h3>설정(Config)</h3>
<hr/>
<h4><b>(1) 데이터</b></h4>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>특징</th><th>쓰는 곳</th></tr></thead><tbody><tr><td>AI-Hub 548 「안구 움직임 영상 데이터」 train 546명</td><td>한국인, 웹캠 컬러</td><td>학습 (반쯤 감은 눈 4,951개 포함 여부가 실험마다 다름)</td></tr><tr><td>AI-Hub 548 Training 중 고르기용 115명</td><td>한국인, 웹캠 컬러, 학습에 안 씀, 7,046장</td><td>설정 고르기 (서버 판정)</td></tr><tr><td>AI-Hub 548 Validation 151명</td><td>한국인, 웹캠 컬러, 학습 제외, 한 번만</td><td>세로 누르기 증강 최종 측정</td></tr><tr><td>AI-Hub 173 및 MRL Eye Dataset</td><td>적외선 (한국인 운전자, 외국인 37명)</td><td>적외선 시험 (참고)</td></tr></tbody></table></div>
<h4><b>(2) 모델 및 Run</b></h4>
<div class="n-tw"><table class="n-table"><thead><tr><th>run</th><th>모델 (특징)</th><th>시작 가중치</th></tr></thead><tbody><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_pick_v12_1105">b_pick_v12_1105</a></td><td>평가 run (표 3개: 고르기용 115명, Validation 151명, 팀 사진 안전 확인)</td><td>—</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v13_half1_s0">b_v13_half1_s0</a></td><td><code>eye_cnn13_half1_s0</code> (반쯤 감은 눈 4,951개를 <b>감음 (1)</b> 으로 학습)</td><td><code>eye_cnn12_k100_100_s0</code> 의 AI-Hub 173 단계</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v13_half05_s0">b_v13_half05_s0</a></td><td><code>eye_cnn13_half05_s0</code> (반쯤 감은 눈을 <b>0.5</b>, 부드러운 라벨)</td><td>같음</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v13_focal_s0">b_v13_focal_s0</a></td><td><code>eye_cnn13_focal_s0</code> (<b>focal loss</b> γ 2, 헷갈리는 눈에 학습 비중)</td><td>같음</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v13_cw65_s0">b_v13_cw65_s0</a></td><td><code>eye_cnn13_cw65_s0</code> (뽑기 비율 <b>감음 65 : 뜸 35</b>)</td><td>같음</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v13_res96_s0">b_v13_res96_s0</a></td><td><code>eye_cnn13_res96_s0</code> (입력 <b>96×96</b>, 기존 64)</td><td>처음부터 (ImageNet)</td></tr></tbody></table></div>
<ul>
<li>기준 모델 = <code>eye_cnn12_k100_100_s0</code> (세로 누르기 없음, MRL Eye Dataset ⇒ AI-Hub 173 ⇒ AI-Hub 548, 새로 안 돌림)</li>
<li>AI-Hub 548 단계 ⇒ 학습률 3e-5, 최대 5 에포크, patience 2, batch 256, 시드 0</li>
<li>반쯤 감은 눈 ⇒ train 546명 것만, 고르기용 115명 및 Validation 151명 반쯤 눈 X (고르기 및 시험 공정)</li>
<li>환경 ⇒ Colab T4, 18:28 ~ 18:59</li>
</ul>
<h3>결과</h3>
<hr/>
<h4><b>(1) 세로 누르기 증강 최종 측정</b></h4>
<ul>
<li>데이터 = AI-Hub(548) Validation 151명 (서버 판정, 1회)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델 (특징)</th><th>기준 t</th><th>오경보</th><th>감은 눈 취소</th><th>반쯤 취소</th></tr></thead><tbody><tr><td><code>eye_cnn12_k085_100_s0</code> (세로 85 ~ 100%, 선택)</td><td>0.11</td><td>5.1%</td><td>0</td><td>34.9%</td></tr><tr><td><code>eye_cnn12_k100_100_s0</code> (누르기 없음, 기준)</td><td>0.12</td><td>4.5%</td><td>0</td><td><b>33.6%</b></td></tr><tr><td><code>eye_cnn_548</code> (지금 서버 모델)</td><td>0.4</td><td><b>3.2%</b></td><td>0</td><td>43.6%</td></tr></tbody></table></div>
<ul>
<li>오경보 = 뜬 눈인데 서버가 취소 못 해 경고가 나간 비율</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0f58f1a411a4820aa4ae01efe2884280_1.png"/><figcaption class="n-cap">run b_pick_v12_1105 의 final_151 표</figcaption></figure>
<h4><b>(2) 반쯤 감은 눈 학습 실험</b></h4>
<ul>
<li>균형 = Colab CNN 단독, 기준 0.4 (참고), t / 오경보 / 반쯤 취소 = 고르기용 115명 서버 판정</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델 (특징)</th><th>AI-Hub 548 고르기용 115명 눈 균형</th><th>AI-Hub 173 test 균형</th><th>MRL Eye Dataset test 균형</th><th>t</th><th>오경보</th><th>반쯤 취소</th></tr></thead><tbody><tr><td><b><code>eye_cnn13_half1_s0</code></b> (반쯤 ⇒ 감음)</td><td>97.22%</td><td>81.20%</td><td><span style="color:#d44c47;">65.74%</span></td><td>0.48</td><td>2.9%</td><td><span style="background:rgba(68,131,97,.14);"><b>24.3%</b></span></td></tr><tr><td><b><code>eye_cnn13_focal_s0</code></b> (focal loss)</td><td>98.62%</td><td>86.37%</td><td>82.25%</td><td>0.20</td><td>2.8%</td><td><b>24.7%</b></td></tr><tr><td><code>eye_cnn13_half05_s0</code> (반쯤 ⇒ 0.5)</td><td>98.48%</td><td>86.88%</td><td>81.26%</td><td>0.26</td><td>2.9%</td><td>25.4%</td></tr><tr><td><code>eye_cnn13_cw65_s0</code> (감음 65%)</td><td>98.74%</td><td>87.81%</td><td>83.38%</td><td>0.20</td><td>1.3%</td><td>36.9%</td></tr><tr><td><code>eye_cnn13_res96_s0</code> (입력 96)</td><td><b>98.79%</b></td><td>—</td><td>—</td><td>0.20</td><td>1.2%</td><td>39.2%</td></tr><tr><td><code>eye_cnn12_k100_100_s0</code> (기준)</td><td>98.51%</td><td>87.34%</td><td>82.35%</td><td>0.20</td><td>1.3%</td><td>35.4%</td></tr></tbody></table></div>
<ul>
<li>감은 눈 취소 ⇒ 6개 모두 0 / 604</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0f58f1a411a4820aa4ae01efe2884280_2.png"/><figcaption class="n-cap">a548/val_loss 곡선 — <code>eye_cnn13_*_s0</code> 5개, 위 0.105 선 = <code>eye_cnn13_half1_s0</code></figcaption></figure>
<h3>분석 및 결론</h3>
<hr/>
<ul>
<li>세로 누르기 증강 ⇒ Validation 151명에서 우위 재현 X, 개선은 대부분 t 효과 ⇒ <b>채택 안 함</b></li>
<li>반쯤 감은 눈 학습 가설 ⇒ <span style="background:rgba(68,131,97,.14);"><b>맞음</b></span>, 반쯤을 감음 쪽으로 보게 하는 방향 (<code>eye_cnn13_half1</code>, <code>eye_cnn13_focal</code>, <code>eye_cnn13_half05</code>) 이 효과</li>
<li><code>eye_cnn13_cw65</code> (비율만), <code>eye_cnn13_res96</code> (해상도) ⇒ 효과 없음</li>
<li><span style="background:rgba(217,115,13,.13);"><b>주의</b></span> 오경보 수준 다름 ⇒ 같은 오경보로 맞춰도 기준 대비 6 ~ 7%p ↓ (세로 누르기 증강 1 ~ 3%p 보다 큼)</li>
<li><code>eye_cnn13_half1</code> 및 <code>eye_cnn13_half05</code> val 손실이 높은 건 학습 라벨에 반쯤이 들어간 탓 ⇒ 손실로 설정끼리 비교 X</li>
<li>다음 액션 ⇒ <code>eye_cnn13_half1</code> 및 <code>eye_cnn13_focal</code> 시드 1 재확인 ⇒ 최종 후보 1개 ⇒ 처음 보는 데이터로 최종 시험</li>
</ul>
<h3>기타</h3>
<hr/>
<ul>
<li>고르기 규칙 ⇒ 결과 보기 전 커밋, t 범위 0.20 ~ 0.95 (세로 누르기 증강 때는 0.11 부터라 Validation 151명 오경보 5.1%)</li>
<li>채택 조건 ⇒ 기준 모델보다 반쯤 취소 2%p 넘게 낮을 때만</li>
<li><code>eye_cnn13_res96_s0</code> ⇒ 적외선 시험 배열을 64 로만 만들어 둬서 AI-Hub 173 및 MRL Eye Dataset 미측정</li>
<li>정규화 × 5-fold 교차검증 및 개인 기준 모델 (<code>eye_personal.ipynb</code>) ⇒ W&amp;B 에 안 올림</li>
<li>시드 1 학습 ⇒ 11/05 밤 Colab 무료 GPU 한도로 못 돌림 ⇒ 11/07</li>
</ul>
