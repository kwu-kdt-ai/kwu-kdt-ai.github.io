---
id: 56c8f1a411a482548a9f017ab77773e7
제목: '[CNN] 세로 누르기(vscale) 실험'
아이콘: 💙
상위_페이지_id: 5758f1a411a483edb971017795de5808
데이터베이스_id: 8ae8f1a411a4820cbaf98715c50acea4
날짜: '2026-11-04'
담당자:
- 장수연
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">✅</div><div class="n-cb">
<h3>요약</h3>
<ul>
<li>중간 점검 2 반영 ⇒ 정규화 × 5-fold 교차검증 대신 세로 누르기 증강 (vscale · MRL Eye Dataset 눈 사진 세로를 k배로 누름) 실험</li>
<li>MRL Eye Dataset → AI-Hub(173) → AI-Hub(548) 처음부터 다시 학습, 설정 5개 × 시드 0 + 상위 2개 · 기준 × 시드 1 ⇒ run 8개 (그룹 <code>vscale12</code>)</li>
<li>AI-Hub(548) 학습용 val 115명 눈 균형 5개 모두 98.5 ~ 98.9% ⇒ <span style="background:rgba(203,145,47,.15);"><b>이 숫자로는 못 고름</b></span> → PC 서버 판정으로 고르기</li>
<li>고르기 결과 ⇒ <code>eye_cnn12_k085_100_s0</code> (세로 85 ~ 100% 누르기) + 기준 0.11, 반쯤 감은 사진 취소 평균 29.6% vs 기준 모델 32.7%</li>
</ul></div></div>
<h3>실험 개요</h3>
<hr/>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>목적</td><td>반쯤 감은 눈을 "확실히 뜸" 으로 보고 경고를 취소하는 일 줄이기</td></tr><tr><td>가설</td><td>MRL Eye Dataset 눈을 세로로 눌러 "가늘게 뜬 눈" 을 더 보게 하면 반쯤 감은 눈 판단 개선</td></tr><tr><td>배경</td><td><code>eye_cnn_548</code> (지금 서버 모델) 의 AI-Hub(548) Validation 151명 반쯤 취소 43.6%, 중간 점검 2 (강사님 → 팀장) ⇒ 정규화 대신 vscale · 설정 5개 · Validation 151명은 한 번만</td></tr><tr><td>상태</td><td>완료</td></tr><tr><td>그룹</td><td><code>vscale12</code></td></tr></tbody></table></div>
<h3>설정(Config)</h3>
<hr/>
<h4><b>(1) 데이터</b></h4>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>특징</th><th>쓰는 곳</th></tr></thead><tbody><tr><td>MRL Eye Dataset</td><td>외국인 37명 · 적외선 · 눈만 흑백</td><td>1단계 학습 (<b>vscale 적용</b>) · test 12,614장</td></tr><tr><td>AI-Hub(173)「졸음운전 예방을 위한 운전자 상태 정보 영상」</td><td>한국인 실제 운전자 · 적외선</td><td>2단계 학습 · test 눈 33,190개</td></tr><tr><td>AI-Hub(548) 「안구 움직임 영상 데이터」 Training 763명</td><td>한국인 · 웹캠 컬러 · G1 · G2 · U1</td><td>3단계 학습 train 648명 / 고르기용 val 115명 (눈 14,744개)</td></tr><tr><td>AI-Hub(548) Validation 151명</td><td>한국인 · 웹캠 컬러 · 학습 제외</td><td>최종 측정 1회 (11/05)</td></tr></tbody></table></div>
<h4><b>(2) 모델 · Run</b></h4>
<div class="n-tw"><table class="n-table"><thead><tr><th>run</th><th>모델 (특징)</th><th>세로 비율 k</th><th>시드</th></tr></thead><tbody><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k100_100_s0">b_v12_k100_100_s0</a></td><td><code>eye_cnn12_k100_100_s0</code> (세로 누르기 없음 · <b>기준 모델</b>)</td><td>1.0</td><td>0</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k085_100_s0">b_v12_k085_100_s0</a></td><td><code>eye_cnn12_k085_100_s0</code> (세로 85 ~ 100% 누르기 · 약하게)</td><td>0.85 ~ 1.0</td><td>0</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k075_100_s0">b_v12_k075_100_s0</a></td><td><code>eye_cnn12_k075_100_s0</code> (세로 75 ~ 100% 누르기 · 넓게)</td><td>0.75 ~ 1.0</td><td>0</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k075_090_s0">b_v12_k075_090_s0</a></td><td><code>eye_cnn12_k075_090_s0</code> (세로 75 ~ 90% · 항상 누름)</td><td>0.75 ~ 0.9</td><td>0</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k080_080_s0">b_v12_k080_080_s0</a></td><td><code>eye_cnn12_k080_080_s0</code> (세로 80% 고정)</td><td>0.8</td><td>0</td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k080_080_s1">b_v12_k080_080_s1</a></td><td><code>eye_cnn12_k080_080_s1</code> (세로 80% 고정 · 시드 재확인)</td><td>0.8</td><td><b>1</b></td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k085_100_s1">b_v12_k085_100_s1</a></td><td><code>eye_cnn12_k085_100_s1</code> (세로 85 ~ 100% · 시드 재확인)</td><td>0.85 ~ 1.0</td><td><b>1</b></td></tr><tr><td><a href="https://forge.coreweave.com/wandb/syeonris72-kwu/eye-cnn/runs/b_v12_k100_100_s1">b_v12_k100_100_s1</a></td><td><code>eye_cnn12_k100_100_s1</code> (누르기 없음 · 기준 모델 시드 재확인)</td><td>1.0</td><td><b>1</b></td></tr></tbody></table></div>
<ul>
<li>vscale ⇒ 세로를 k배로 누름, 빈 위 · 아래 = 원래 사진 맨 위 · 맨 아래 줄 복사, <b>MRL Eye Dataset train 에만</b> (<code>prep_eye</code> 전), 서버 추론에는 안 씀</li>
<li>단계 ⇒ MRL Eye Dataset (3e-4 · 최대 12 · patience 3) → AI-Hub 173 (3e-5 · 5 · 2) → AI-Hub 548 (3e-5 · 5 · 2)</li>
<li>공통 ⇒ ResNet18 (ImageNet 시작) · 64×64 흑백 · batch 256 · AdamW · 감음 · 뜸 반반 뽑기</li>
<li>환경 ⇒ Colab T4, run 하나 16 ~ 18분, 18:17 ~ 21:33</li>
</ul>
<h3>결과</h3>
<hr/>
<ul>
<li>Colab 시험 값 ⇒ CNN 단독 · 기준 0.4 (참고용)</li>
<li>반쯤 취소 ⇒ AI-Hub 548 Training 중 고르기용 115명 (학습에 안 씀) · 서버 판정 (CNN + EAR) · 오경보 ≤ 3% 인 가장 낮은 기준 t</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델 (특징)</th><th>AI-Hub(548) 고르기용 115명 눈 균형</th><th>AI-Hub(173) test 균형</th><th>MRL Eye Dataset test 균형</th><th>반쯤 감은 사진 취소 (t)</th></tr></thead><tbody><tr><td><code>eye_cnn12_k100_100_s0</code> (누르기 없음 · 기준)</td><td>98.51%</td><td>87.34%</td><td>82.35%</td><td>31.2% (0.12)</td></tr><tr><td><b><code>eye_cnn12_k085_100_s0</code></b> (85 ~ 100%)</td><td><b>98.78%</b></td><td><b>87.75%</b></td><td><b>83.57%</b></td><td>29.6% (0.11)</td></tr><tr><td><code>eye_cnn12_k075_100_s0</code> (75 ~ 100%)</td><td>98.66%</td><td>85.78%</td><td>82.20%</td><td>30.1% (0.11)</td></tr><tr><td><code>eye_cnn12_k075_090_s0</code> (75 ~ 90%)</td><td>98.64%</td><td>87.63%</td><td>80.77%</td><td>33.4% (0.11)</td></tr><tr><td><code>eye_cnn12_k080_080_s0</code> (80% 고정)</td><td>98.67%</td><td>84.55%</td><td><span style="color:#d44c47;">76.33%</span></td><td><b>27.7%</b> (0.13)</td></tr><tr><td><code>eye_cnn12_k080_080_s1</code> (80% 고정 · 시드 1)</td><td>98.68%</td><td>87.74%</td><td>80.38%</td><td>—</td></tr><tr><td><code>eye_cnn12_k085_100_s1</code> (85 ~ 100% · 시드 1)</td><td><b>98.89%</b></td><td>85.77%</td><td>83.65%</td><td>—</td></tr><tr><td><code>eye_cnn12_k100_100_s1</code> (기준 · 시드 1)</td><td>98.57%</td><td>87.66%</td><td>80.53%</td><td>—</td></tr></tbody></table></div>
<ul>
<li>후보 조건 ⇒ 그 t 에서 감은 눈 취소 0 (5개 모두 통과)</li>
<li>시드 0 · 1 평균 ⇒ <b><code>eye_cnn12_k085_100</code></b><b> 29.6%</b> vs 기준 <code>eye_cnn12_k100_100</code> 32.7% ⇒ <code>eye_cnn12_k085_100_s0</code> + t 0.11 선택</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/56c8f1a411a482548a9f017ab77773e7_1.png"/><figcaption class="n-cap"><b>a548/val_loss 곡선</b> | AI-Hub 548 단계, <code>eye_cnn12_*</code> run 8개</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/56c8f1a411a482548a9f017ab77773e7_2.png"/><figcaption class="n-cap"><b>mrl/val_loss 곡선</b> | MRL Eye Dataset 단계, 세로 비율마다 멈춘 위치 다름</figcaption></figure>
<h3>분석 · 결론</h3>
<hr/>
<ul>
<li>가설 ⇒ <span style="background:rgba(217,115,13,.13);"><b>약하게만 맞음</b></span>, 반쯤 취소 차이 1 ~ 3%p</li>
<li>t 가 0.11 ~ 0.13 (범위 바닥) ⇒ 같은 t 0.4 로 맞추면 5개 모두 반쯤 취소 42 ~ 46% ⇒ 줄어든 대부분 = t 를 다시 고른 효과</li>
<li>적외선 (AI-Hub(173) · MRL Eye Dataset) ⇒ 마지막 AI-Hub(548) 컬러 학습으로 뜬 눈을 감음 쪽으로 기움, 항상 누르는 <code>eye_cnn12_k080_080_s0</code> 이 가장 심함 (MRL Eye Dataset 뜸 재현율 52.7%)</li>
<li>AI-Hub(548) 단계 ⇒ 5 에포크 끝까지 val 손실 ↓ 인 설정 3개</li>
<li>다음 액션 ⇒ <code>eye_cnn12_k085_100_s0</code> · 기준 모델을 AI-Hub 548 Validation 151명에서 한 번 측정 (11/05)</li>
</ul>
<h3>기타</h3>
<hr/>
<ul>
<li>정규화 × 5-fold 교차검증 ⇒ 보류 (11/05 에 실행), W&amp;B run 없음</li>
<li>기준값은 사진 1장 평가로 정한 값 (서버는 3장 다수결 예정)</li>
<li>Colab 에포크 기록 (<code>val_bal</code> 등) = 기준 0.5, 마지막 시험 값 = 기준 0.4</li>
<li>한 run 안에 단계를 접두어로 구분 ⇒ <code>mrl/…</code> (MRL Eye Dataset) · <code>a173/…</code> (AI-Hub(173)) · <code>a548/…</code> (AI-Hub(548))</li>
</ul>
