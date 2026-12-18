---
id: 4518f1a411a483b98a618110a3eb2265
제목: CNN 모델 전체 비교(11.05)
아이콘: 📊
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 4328
---

<ul>
<li>서버는 지금 <code>eye_cnn_548.pt</code> + 기준 0.4 (CNN · EAR 둘 다 확실히 뜸일 때만 취소)</li>
<li>여러 실험 중 <b>효과가 분명했던 건<br/></b><b><span style="background:rgba(120,120,120,.12);">(1) 한국인 데이터 미세조정<br/>(2) AI-Hub 548 컬러 추가 학습<br/>(3) 반쯤 감은 눈을 '감음 쪽' 으로 학습 (노트북 13번, 시드 0)</span></b></li>
<li>정규화 · vscale · 개인 기준 · 해상도 · 비율 · 앙상블 · 다른 구조는 효과 없음</li>
<li>남은 건 13번 시드 재확인 → 새 시험지 최종 시험 (월요일 11/09 까지 모델 결정 · 강사님 보고)</li>
</ul>

---

- 노트북 `notebooks/eye_cnn.ipynb` (1 ~ 13번) · `notebooks/eye_personal.ipynb`
- PC 도구 `notebooks/aihub548.py`
- 최종 시험 규칙 `notebooks/new_test_rules.md`
- 기준값은 사진 1장 평가로 정한 값 (서버는 의심 1건에 사진 최대 3장 다수결 예정 — 팀장 11/04)

---

## 1. 서버에서 CNN 이 하는 일

<ul>
<li>흐름: 폰 (ML Kit) 이 '눈 감김' 의심 → 사진을 서버로 → MediaPipe 눈 점 → <code>crop_eye</code> (A) → <code>prep_eye</code> (B, 흑백 64×64 · 사진마다 평균 0 · 표준편차 1) → CNN 감음 확률 + EAR</li>
<li>판정 (<code>face_service._normalize</code>): 감음 = CNN ≥ t / <b>취소 = CNN &lt; t − 0.1 그리고 EAR ≥ 개인 EAR 기준 + 0.03</b> (둘 다 확실히 뜸일 때만) — 10/28 팀 결정, 졸음 놓침이 괜한 경고보다 위험</li>
<li>지금 값<br/><code>eye_cnn_548.pt</code> · <code>CNN_CLOSED_PROB</code> 0.4<br/><code>EAR_THRESHOLD</code> 0.23 (개인 기준 EAR = 운행 전 사진 5장 중간값 × 0.7, 0.15 ~ 0.25)</li>
<li>지표 뜻<br/><b>오경보</b> = 뜬 눈인데 서버가 취소 못 함 (앱에 경고 나감)<br/><b>감은 눈 취소</b> = 진짜 졸음을 없에기 (가장 위험)<br/><b>반쯤 감은 사진 취소</b> = 목표는 "폰이 의심해 서버로 온 반쯤 감은 사진은 취소하지 않는 것" (팀장 11/05 문구, 감은 눈과 따로 보고)</li>
</ul>

## 2. 데이터

| 데이터 | 사람 · 카메라 | 쓴 곳 |
| --- | --- | --- |
| MRL Eye (Kaggle) | 외국인 37명 · 적외선 눈 사진 84,898장 | 처음 학습 (사람 단위 70 / 15 / 15) |
| AI-Hub 173 「졸음운전 예방 운전자 상태」 | 한국인 실제 운전자 · 적외선 (열림 / 닫힘만) | 미세조정 (실제도로 Training + Validation 통제 27명), test = 실제도로 운전자 |
| AI-Hub 548 「안구 움직임」 | 한국인 웹캠 컬러 · 뜸 / 반쯤 / 감음 라벨 | 추가 학습 763명 (train 648 / val 115), Validation 151명 = 측정 (1회, 12번에서 씀) |
| 팀 사진 (5명) | 폰 카메라 · 일부러 뜸 · 반쯤 · 감음 + 조건 (고개 · 마스크 · 선글라스) | 평가만 (학습 X, 10/27 팀 결정), 시연 · 안전 확인 |
| AI-Hub 71421 「디스플레이 중심 안구」 | 한국인 컬러 (스마트폰 · 차량 LCD) · 반쯤 라벨 없음 | Validation 13명 = 외부 시험 (11/03 · 11/04 씀), Training 45명 = 새 시험지 N2 |
| CEW | 외국인 저해상도 컬러 | 참고만 (11/03 판단에서 뺌) |
| 548 `TS_G1_2` · 173 통제환경 Training | 처음 쓰는 사람 | 새 시험지 N3 (255명) · N1 (216명, 참고) |

- AI-Hub 원본 · 자른 눈은 PC · 본인 드라이브만 (재배포 금지), W&amp;B · 노션에는 숫자만

## 3. 흐름 (날짜별)

| 날짜 | 한 일 | 결과 · 결정 |
| --- | --- | --- |
| 10/13 ~ 15 | MRL 데이터 확인 · ResNet18 학습 (1 · 2번) | MRL test 95.9% |
| 10/27 | 강사님 피드백 (MRL = 외국인 · 적외선) → AI-Hub 173 재평가 · 미세조정 (3번) | 173 test 균형 82.5% → **93.8%** |
| 10/28 | 팀 회의: CNN 채택 | `eye_cnn_aihub.pt` • 0.4, CNN · EAR 둘 다 확실히 뜸일 때만 취소, 팀 사진 458/458 서버 일치 |
| 10/29 | W&amp;B 기록 (run 6개, 시드 비교) | 시드마다 틀리는 방향이 다름 → 공개 데이터 test 로 모델 선택 X |
| 11/02 | 폰 컬러 사진에 약한지 확인 (548 Validation G1 65명) | 균형 79.7% (감은 눈 감음 판정 59.5%) → 추가 학습 대상 |
| 11/03 | 548 눈 자르기 · 추가 학습 (7번), 증강 · 구조 · 앙상블 (8 · 9번), 외부 시험 (10번) | 151명 83.1% → **99.4%** → 서버 `eye_cnn_548.pt` 교체. 적외선은 `eye_cnn_aihub.pt` 보관 |
| 11/04 | 중간 점검 1 · 2 (기준값 곡선 · 조건별 표 · CEW 원인 · vscale 12번) | 팀장 확정 규칙 12개, 548 763명으로 다시 자름 |
| 11/05 새벽 | 12번 시드 재확인 · 151명 1회 | vscale 우위 151명에서 재현 X (개선은 t 효과) |
| 11/05 | 11번 정규화 × 5-fold · 개인 기준 · 13번 · 새 시험지 규칙 | 정규화 · 개인 기준 효과 없음, **반쯤 학습 효과 있음 (잠정)** |
| 11/05 밤 ~ 06 | N1 판정 · N3 받기 · 13-5 시도 | N3 255명 확정, 13-5 는 Colab GPU 한도로 대기 |

## 4. 모델 계보

| 모델 | 학습 | 상태 |
| --- | --- | --- |
| `eye_cnn.pt` | MRL (ImageNet 시작) | 여사 |
| `eye_cnn_aihub.pt` | MRL → 173 미세조정 | 10/28 ~ 11/02 서버, 적외선 카메라용 보관 |
| **`eye_cnn_548.pt`** | MRL → 173 → 548 G1 324명 | **지금 서버 (0.4)** |
| `eye_cnn8_*` (resnet18 · effb0 · mnv3 · ens3 · resnet18\_ir) | 548 + 상황 증강 / 구조 / 적외선 30% 섞기 | 채택 안 함 (11/03) |
| `eye_cnn12_*` (k100\_100 기준 + vscale 4개, 시드 0 · 1) | MRL(vscale) → 173 → 548 763명 | 규칙상 k085\_100 · 0.11 이었지만 151명 재현 X, 서버 안 바꿈 |
| `eye_cnn13_*` (half1 · half05 · focal · cw65 · res96, 시드 0) | 12번 기준 173 단계 → 548 단계만 다르게 (res96 만 처음부터) | 잠정 half1 · focal → 시드 1 대기 |
| `eye_personal_*` (none · open · open\_closed) | 내 눈 기준 사진과 비교 | 효과 없음 |

- 공통: ResNet18 · 흑백 64×64 (res96 만 96) · 출력 1개 = 감음 확률 · 증강 train 만 · val 손실로 조기 종료 · 감음 · 뜸 반반 뽑기 (173 · 548 단계)

## 5. 단계별 핵심 결과

**5-1. 공개 데이터 점수 ≠ 실제 운전자 (10/27 ~ 29)**

<div class="n-tw"><table class="n-table"><tr><th>모델</th><th>MRL test</th><th>AI-Hub 173 test 균형</th><th>뜸 재현율</th><th>감음 정밀도</th></tr><tr><td>MRL 만</td><td>95.9%</td><td>82.5%</td><td>73.2%</td><td>40.0%</td></tr><tr><td style="background:rgba(193,76,138,.13);"><b><span style="background:rgba(51,126,169,.13);">미세조정 (채택)</span></b></td><td style="background:rgba(193,76,138,.13);">96.2%</td><td style="background:rgba(193,76,138,.13);"><b>93.8%</b></td><td style="background:rgba(193,76,138,.13);"><b>95.9%</b></td><td style="background:rgba(193,76,138,.13);"><b>81.2%</b></td></tr><tr><td>AI-Hub 173 만</td><td>92.9%</td><td>93.4%</td><td>95.8%</td><td>80.8%</td></tr></table></div>

- 시드 0 · 1 · 2: MRL test 96 ~ 97% 로 비슷한데 173 에서 감음 재현율 66 ~ 92% · 뜸 73 ~ 94% — 틀리는 방향이 매번 다름 → 공개 데이터 test 로 고르면 안 됨
- 나눠 보기 (미세조정): 트럭 96.5% · 안경 씀 91.3% (반사) · 마스크 영향 작음

**5-2. 폰 컬러 사진 → 548 추가 학습 (11/02 ~ 03)**

<ul>
<li><code>eye_cnn_aihub</code> 는 컬러 감은 눈을 59 ~ 66% 만 감음으로 봄 (적외선으로만 학습)</li>
<li>548 추가 학습 → 151명 균형 83.1% → <b>99.4%</b>, 팀 사진 반쯤 → 감음 50 → 78 / 109, 대신 173 (적외선) 94.1 → 83.0% → 팀장 결정: "카메라에 맞는 모델" (폰 = <code>eye_cnn_548</code>, 적외선 = <code>eye_cnn_aihub</code> 보관)</li>
<li>8 · 9번 (상황 증강 · effb0 · mnv3 · 앙상블 · TTA · 적외선 30% 섞기): 151명 · 팀 사진에서 비슷 → 71421 한 번 (규칙 미리): <code>eye_cnn_548</code> CNN 뜬 눈 오판 5.4% vs <code>resnet18_ir</code> 21.1% → <b><code>eye_cnn_548</code></b><b> 유지</b></li>
<li>CEW (외국인): 548 67.9% vs aihub 86.8% → 주 사용자가 한국인이라 판단에서 뺌 (원인 확인은 11/04: 얼굴 검출은 원인 아님, 해상도 약 4%p, EAR 단독도 CEW 20.6% → 사진 자체 차이)</li>
<li>팀장 제안 CNN 개인 기준 (팀 사진 5명): 효과 없음 → 고정 0.4</li>
</ul>

**5-3. 중간 점검 (11/04) — 151명 · 서버 규칙 · 기준 0.4**

<div class="n-tw"><table class="n-table"><tr><th>모델</th><th>뜬 눈 오경보</th><th>반쯤 취소</th><th>감은 눈 취소</th></tr><tr><td><code>eye_cnn_aihub</code> (예전)</td><td>2.8%</td><td>61.5%</td><td>9.2%</td></tr><tr><td style="background:rgba(51,126,169,.13);"><b><code>eye_cnn_548</code></b><b> (지금)</b></td><td style="background:rgba(51,126,169,.13);">3.2%</td><td style="background:rgba(51,126,169,.13);"><b><span style="background:rgba(217,115,13,.13);">43.6%</span></b></td><td style="background:rgba(51,126,169,.13);"><b><span style="background:rgba(217,115,13,.13);">0.0%</span></b></td></tr></table></div>

- 조건 사진 (팀, `eye_cnn_548`): 감은 눈 취소 전부 0 / 고개 숙임 오경보 **10/10** (CNN · EAR 둘 다 무너짐) · 선글라스 6/10 · 마스크 4/19 · 고개 돌림 0/20. 선글라스 뜸 눈은 폰이 의심 안 함 (A 0/10)
- 71421 오경보 40 ~ 50% 는 모델 상관없이 EAR 쪽 (화면을 내려다보는 각도)

**5-4. 12번 vscale (세로 누르기, 11/04 ~ 05)**

- 설정 5개 (k100\_100 기준 · k085\_100 · k075\_100 · k075\_090 · k080\_080) × MRL → 173 → 548 763명
- 115명 고르기 (t 0.11 ~): 반쯤 취소 시드 평균 k085\_100 29.6% vs 기준 32.7% → 규칙상 채택 (t 0.11)
- **151명 1회:** 최종 5.1% · 0 · 34.9% / 기준 4.5% · 0 · 33.6% / `eye_cnn_548` 3.2% · 0 · 43.6% → **vscale 우위 재현 X, 오경보 3% 넘음, 반쯤 감소는 t 를 0.11 로 낮춘 효과** → 서버 안 바꿈

**5-5. 11번 정규화 × 사람 단위 5-fold (11/05)**

<div class="n-tw"><table class="n-table"><tr><th>정규화</th><th><a href="/p/4518f1a411a483b98a618110a3eb2265?pvs=25#7838f1a411a48326bbaa0122be5fdb31">AI-Hub 173</a></th><th><a href="/p/4518f1a411a483b98a618110a3eb2265?pvs=25#7838f1a411a48326bbaa0122be5fdb31">AI-Hub 548</a></th><th><a href="/p/4518f1a411a483b98a618110a3eb2265?pvs=25#7838f1a411a48326bbaa0122be5fdb31">MRL</a></th><th>가장 나쁜 데이터</th></tr><tr><td style="background:rgba(144,101,176,.13);"><b><span style="background:rgba(203,145,47,.15);">z (지금)</span></b></td><td style="background:rgba(144,101,176,.13);"><b>0.942 ± 0.007</b></td><td style="background:rgba(144,101,176,.13);">0.987 ± 0.008</td><td style="background:rgba(144,101,176,.13);">0.977 ± 0.011</td><td style="background:rgba(144,101,176,.13);"><b>0.9422</b></td></tr><tr><td>clahe</td><td>0.940 ± 0.009</td><td>0.987 ± 0.009</td><td>0.978 ± 0.008</td><td>0.9398</td></tr><tr><td>hist</td><td>0.938 ± 0.007</td><td>0.985 ± 0.009</td><td>0.976 ± 0.011</td><td>0.9383</td></tr><tr><td>clahe_res</td><td>0.936 ± 0.007</td><td>0.986 ± 0.008</td><td>0.972 ± 0.014</td><td>0.9364</td></tr></table></div>

- 판정 **z 유지** (다른 정규화는 같은 fold 끼리도 꾸준히 낮음). fold 간 표준편차 0.007 ~ 0.011 → 1%p 안쪽 차이는 흔들림 크기

**5-6. 개인 기준 (운행 전 내 눈 사진, 11/05)**

- 숫자 시뮬레이션 (115명 · 측정 추첨 시드 5개, `personal_baseline_sim.py`): 뜬 눈만 · 뜬 눈 + 감은 눈 2점 모두 같은 오경보에서 0.5 ~ 2%p, EAR 섞으면 더 나쁨
- 사진 비교 모델 (`eye_personal.ipynb`, 83명): 오경보 3% 에서 반쯤 못 봄 none 21.8% · open 18.9% · open\_closed 24.1% → **효과 없음**
- 서버 개인 EAR 은 해가 없어 그대로 (115명 중 53명이 상한 0.25)

**5-7. 13번 — 아직 안 해 본 방법 (11/05, 시드 0)**

<div class="n-tw"><table class="n-table"><tr><th>설정</th><th>t (0.20 ~)</th><th>오경보</th><th>감은 눈 취소</th><th>반쯤 취소</th><th>같은 오경보 2% 에서 반쯤</th></tr><tr><td style="background:rgba(68,131,97,.14);"><b>half1</b> (반쯤 = 1)</td><td style="background:rgba(68,131,97,.14);">0.48</td><td style="background:rgba(68,131,97,.14);">2.9%</td><td style="background:rgba(68,131,97,.14);">0</td><td style="background:rgba(68,131,97,.14);"><b><span style="background:rgba(212,76,71,.13);">24.3%</span></b></td><td style="background:rgba(68,131,97,.14);">26.5%</td></tr><tr><td style="background:rgba(68,131,97,.14);"><b>focal</b></td><td style="background:rgba(68,131,97,.14);">0.20</td><td style="background:rgba(68,131,97,.14);">2.8%</td><td style="background:rgba(68,131,97,.14);">0</td><td style="background:rgba(68,131,97,.14);"><b><span style="background:rgba(212,76,71,.13);">24.7%</span></b></td><td style="background:rgba(68,131,97,.14);">30.2%</td></tr><tr><td>half05 (반쯤 = 0.5)</td><td>0.26</td><td>2.9%</td><td>0</td><td>25.4%</td><td>27.4%</td></tr><tr><td>기준 k100_100</td><td>0.20</td><td>1.3%</td><td>0</td><td>35.4%</td><td>32.9%</td></tr><tr><td>cw65 (감음 65%)</td><td>0.20</td><td>1.3%</td><td>0</td><td>36.9%</td><td>32.0%</td></tr><tr><td>res96 (입력 96)</td><td>0.20</td><td>1.2%</td><td>0</td><td>39.2%</td><td>33.1%</td></tr><tr><td>(참고) <code>eye_cnn_548</code></td><td>—</td><td>—</td><td>—</td><td>—</td><td>33.1%</td></tr></table></div>

- **반쯤 감은 눈을 학습에 넣은 쪽이 같은 오경보 (2 ~ 3%) 에서도 5 ~ 7%p 낮음** — 12번 vscale (1 ~ 3%p) 보다 큼. 오경보 1% 에서는 차이 거의 없음
- 주의: half1 은 적외선 (MRL test 65.7% · 173 81.2%) 이 크게 떨어짐, 기준 · cw65 · res96 은 t 하한에서 오경보 여유를 다 못 씀
- 다음: 시드 1 재확인 (half1 · focal) → 최종 후보 1개

## 6. 효과 있었던 것 / 없었던 것

<div class="n-tw"><table class="n-table"><tr><th>방법</th><th>결과</th><th>날짜</th></tr><tr><td style="background:rgba(203,145,47,.15);">한국인 적외선 (173) 미세조정</td><td style="background:rgba(203,145,47,.15);"><b><span style="background:rgba(144,101,176,.13);">효과 있음</span></b><span style="background:rgba(144,101,176,.13);"> (82.5 → 93.8%)</span></td><td style="background:rgba(203,145,47,.15);">10/27</td></tr><tr><td style="background:rgba(203,145,47,.15);">한국인 컬러 (548) 추가 학습</td><td style="background:rgba(203,145,47,.15);"><b><span style="background:rgba(144,101,176,.13);">효과 있음</span></b><span style="background:rgba(144,101,176,.13);"> (151명 83.1 → 99.4%, 감은 눈 취소 9.2 → 0%)</span></td><td style="background:rgba(203,145,47,.15);">11/03</td></tr><tr><td style="background:rgba(203,145,47,.15);">반쯤 감은 눈을 감음 쪽으로 학습</td><td style="background:rgba(203,145,47,.15);"><b><span style="background:rgba(144,101,176,.13);">효과 있음 (잠정, 시드 0)</span></b><span style="background:rgba(144,101,176,.13);"> — 같은 오경보에서 5 ~ 7%p</span></td><td style="background:rgba(203,145,47,.15);">11/05</td></tr><tr><td>상황 증강 · 다른 구조 · 앙상블 · TTA · 적외선 섞기</td><td>효과 없음 (비슷하거나 71421 에서 나쁨)</td><td>11/03</td></tr><tr><td>CNN 개인 기준 (팀 사진 · 115명 · 사진 비교)</td><td>효과 없음</td><td>11/03 · 11/05</td></tr><tr><td>vscale (세로 누르기)</td><td>효과 없음 (151명 재현 X)</td><td>11/05</td></tr><tr><td>정규화 (CLAHE · 평활화 · 해상도)</td><td>효과 없음 (z 가 가장 좋음)</td><td>11/05</td></tr><tr><td>감음 비율 65% · 입력 96</td><td>효과 없음</td><td>11/05</td></tr><tr><td>기준값 t 낮추기</td><td>반쯤 취소는 줄지만 그만큼 오경보 늘어남 (곡선 위를 움직일 뿐)</td><td>11/04 · 05</td></tr></table></div>

## 7. 규칙 (결과 보기 전에 정한 것)

<ul>
<li>데이터 역할 (11/04 중간 점검): 548 학습용 val 115명 = <b>고르기</b> (t · 설정) / Validation 151명 = 측정 1회 / 팀 사진 = 시연 확인. 고른 데이터로 성능 재면 안 됨</li>
<li>12-0 (팀장 11/04): 오경보 ≤ 3% 가장 낮은 t · 감은 눈 취소 0 · 기준보다 반쯤 2%p 넘게 · 시드 2개 · 151명 1회</li>
<li>13-0 (팀장 11/05 수정): <b>t 하한 0.11 → 0.20</b> (12번에서 t 가 바닥으로 내려가 재현 안 됨), 채택 없으면 "후보 없음 → <code>eye_cnn_548</code> + 0.4 유지"</li>
<li>최종 시험 (<code>new_test_rules.md</code> 5번, 팀장 11/05): <code>eye_cnn_548</code> + 0.4 vs 최종 후보 1개
<ul>
<li>N3 548 <code>TS_G1_2</code> G1 255명: 반쯤 취소 2%p 넘게 낮음 + 같은 사람끼리 차이의 95% 범위 &lt; 0 + 감은 눈 취소 안 늘고 + 오경보 +1%p 이하</li>
<li>N2 71421 Training 45명: 감은 눈 취소 안 늘고 + 오경보 +1%p 이하 (반쯤 라벨 없음, 사람별 수치 같이)</li>
<li>N1 173 통제환경 216명: 참고만 (폰과 다른 환경, 판정 불가 감음 40.9%)</li>
<li>못 넘으면 서버 그대로, 나빠도 다시 고르지 않음, 팀 사진 안전 확인은 시험 뒤</li>
</ul>
</li>
<li>겹침 0 을 숫자로: N3 = TS_G1_2 사람 320명 − Validation 65명 = 255명 (학습 · 고르기 763 · TS_G1_1 과 0) / N1 ∩ 학습 통제 27명 = 0 / N2 ∩ 71421 Validation 13명 = 0</li>
<li>도구: <code><a href="http://aihub548.py">aihub548.py</a> pick --exp 13</code> (t 0.20 ~) · <code>compare</code> (같은 사진 두 모델, 사람 단위 복원 추출 2,000번) · <code>eval --set n3</code></li>
</ul>

## 8. 한계 · 주의

- CNN 실험은 **서버 취소만** 바꿈 — 폰이 놓치는 반쯤 감은 눈 (팀 사진 60 / 109) 은 그대로, 폰 + 서버 전체 시연은 아직 (팀장: 실험은 이번 주까지, 그 뒤 시연 준비 먼저)
- 고개 숙임 · 선글라스는 3장 다수결로도 안 풀림 (발표 한계)
- 548 은 시선 데이터라 감은 눈 · 반쯤이 적고 (사람당 반쯤 중앙 3장), 반쯤 라벨에 깜빡임 중간 · 아래 보기 섞임
- 같은 val 115명을 11 · 12 · 13번에서 계속 씀 → 최종 시험 (새 데이터) 비중이 큼
- 최종 숫자는 사진 1장 평가 (서버는 3장 다수결 예정)
