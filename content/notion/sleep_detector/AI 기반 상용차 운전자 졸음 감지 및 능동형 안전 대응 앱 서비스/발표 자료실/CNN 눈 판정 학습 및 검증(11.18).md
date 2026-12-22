---
id: 5168f1a411a483e6b5f001c1b4371585
제목: CNN 눈 판정 학습 및 검증(11.18)
아이콘: 💙
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1000
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3>결과</h3>
<ul>
<li>서버 모델 = <b><code>eye_cnn_548.pt</code></b> (ResNet18 · MRL → AI-Hub 173 → AI-Hub 548 컬러 순서로 학습 · 기준 0.4)</li>
<li>정확도를 가른 것 ⇒ 모델 종류 ❌ · <b>데이터</b> ✅</li>
<li>최종 시험 후보 탈락 ⇒ 규칙대로 서버 모델 유지</li>
<li><span style="background:rgba(51,126,169,.13);">11/18 추가</span> 베이스라인 82.5% → 최종 99.4% 비교 (12번) · W&amp;B 실험 관리 (13번) · A 수정 요청 문구 통일 (4 · 10 · 11번)</li>
</ul></div></div>
<h3>1. 서버 눈 확인용 CNN — 왜 ResNet18인가</h3>
<ul>
<li>역할 분담: 폰 1차 판정 = Google ML Kit Face Detection (폰 안 눈 뜸 확률) / 서버 확인 = CNN + EAR</li>
<li>모델: ResNet18 (ImageNet 사전학습 → 전이학습 · 흑백 1채널 → 3채널 복사 · 출력 = 감음 확률 1개)</li>
<li>입력 64×64 흑백 눈 사진 ⇒ 깊은 모델 불필요</li>
<li>서버 CPU 눈 1개 약 5 ~ 13ms · 파일 44.8MB</li>
<li>[알아낸 점] 정확도를 올린 건 모델 교체가 아니라 데이터</li>
<li>파일: <code>notebooks/eye_cnn.ipynb</code> (CNN 학습 노트북 · Colab T4) · <code>sleep_detector_api/services/eye_preprocess.py</code> (crop_eye 눈 자르기 · prep_eye 정규화 — 학습과 서버가 같은 함수)</li>
<li>그림 → Claude: CNN 종류 연표 (LeNet → ResNet → EfficientNet) · 앱 → 서버 판정 흐름도</li>
</ul>
<h3>2. 학습 · 시험 데이터 — 적외선/컬러 × 외국인/한국인</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th>외국인</th><th>한국인</th></tr></thead><tbody><tr><td>적외선</td><td>MRL Eye Dataset (37명 · 84,898장 · 눈만 흑백)</td><td>AI-Hub 173 「졸음운전 예방을 위한 운전자 상태 정보 영상」 (실제 운전자 599명 · 눈 223,872개 · 버스 · 승용 · 택시 · 트럭)</td></tr><tr><td>컬러</td><td>CEW (인터넷 얼굴 사진 · 눈 폭 약 15px · 학습 안 함)</td><td>AI-Hub 548 「안구 움직임 영상 데이터」 (웹캠 컬러)</td></tr></tbody></table></div>
<ul>
<li>마지막 시험: AI-Hub 71421 「디스플레이 중심 안구 움직임 영상」 (한국인 · 컬러 · 노트북 · 모니터 · 차량 LCD · 태블릿)</li>
<li>확인용: 팀 사진 (시연 폰 갤럭시 S10 5G 컬러 · 팀원 5명 · 458장 + 조건 사진 마스크 · 선글라스 · 고개 숙임 · 고개 돌림)</li>
<li>출처: MRL = Fusek (ISVC 2018) · Kaggle akashshingha850/mrl-eye-dataset / AI-Hub 데이터 이름</li>
<li>그림 → Claude: 2 × 2 데이터 지도</li>
</ul>
<h4>데이터 예시 사진</h4>
<p><b>MRL Eye Dataset</b> (외국인 · 적외선 · 눈만 잘린 흑백) → 학습 1단계</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_1.png"/></figure>
<p><b>AI-Hub 173</b> (한국인 운전자 · 적외선 · 실제 차량) → 학습 2단계 (미세조정)</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_2.png"/></figure>
<p><b>AI-Hub 548</b> (한국인 · 웹캠 컬러) → 학습 3단계 = 서버 모델 <code>eye_cnn_548.pt</code></p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_3.png"/></figure>
<p><b>CEW</b> (외국인 인터넷 얼굴 · 컬러 · 눈 폭 약 15px) → 학습 ❌ · 시험만</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_4.png"/></figure>
<p><b>AI-Hub 71421</b> (한국인 · 컬러 · 화면 보는 영상) → 처음 보는 데이터 마지막 시험</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_5.png"/></figure>
<p><b>팀 사진</b> (팀원 5명 · 갤럭시 S10 5G 컬러 · 눈 조각만) → 실제 앱 조건 확인용</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_6.png"/></figure>
<h3>3. 공개 데이터 점수 ≠ 우리 앱 점수</h3>
<ul>
<li>[원인] MRL = 외국인 · 적외선 · 실험실 → 한국인 운전자와 눈 모양 · 카메라 다름 (강사님 지적)</li>
<li>[결과] <code>eye_cnn.pt</code> (ResNet18 · MRL만 학습) → MRL 시험 <b>95.9%</b> → 한국인 실제 운전자 (AI-Hub 173 시험 33,190개 눈) 균형 정확도 <span style="background:rgba(212,76,71,.13);"><b>82.5%</b></span></li>
<li>뜬 눈 4개 중 1개 이상 '감음' ⇒ 졸음 경고 10번 중 6번이 틀린 경고 (감음 정밀도 40%)</li>
<li>시드만 바꾼 비교 (s0 · s1 · s2): MRL 시험 95.9 ~ 97.1% 비슷 ↔ 한국인 감음 재현율 79 ~ 92% · 틀리는 방향 매번 다름</li>
<li>[알아낸 점] MRL 점수 최고 (s2) = 감은 눈 가장 많이 놓침 ⇒ "test 96%"만 믿으면 안 됨</li>
<li>[알아낸 점] 기준값 바꿔도 77 ~ 84% ⇒ 기준값 조정 ❌ · 데이터 필요 ✅</li>
<li>기록: W&amp;B 프로젝트 eye-cnn (run 6개 · 설정 · 학습 곡선 · 시험 결과)</li>
<li>그림 → Claude: 시드별 MRL 점수 vs 한국인 재현율 막대 · W&amp;B val_loss 곡선 3개</li>
</ul>
<h3>4. 한국인 운전자 데이터로 미세조정</h3>
<ul>
<li>[해결] MRL 모델에서 시작 → AI-Hub 173으로 미세조정 (학습률 1/10) → <code>eye_cnn_aihub.pt</code> (적외선용 · 지금은 보관)</li>
<li>[결과] 균형 정확도 82.5% → <span style="background:rgba(68,131,97,.14);"><b>93.8%</b></span> · 뜬 눈 재현율 73.2 → 95.9% · 감음 정밀도 40 → 81.2% · MRL 96.2% 유지</li>
<li>트럭 (우리 대상) 86.0 → <b>96.5%</b> · 마스크 써도 차이 1%p (93.2 vs 94.1%)</li>
<li>AI-Hub 173만으로 처음부터 학습 → MRL 92.9%로 떨어짐 ⇒ MRL에서 시작한 미세조정이 나음</li>
<li>공들인 점: 학습 데이터도 서버와 똑같이 자름 (MediaPipe 눈 점 → crop_eye → prep_eye) · 운전자 단위 분할 · 정확도 대신 균형 정확도 (실제 도로는 뜬 눈 83%)</li>
<li>[문제 → 해결] AI-Hub 해외 IP 다운로드 차단 → Colab ❌ → 한국 PC에서 받고 자름</li>
<li>[알아낸 점] 마스크 → 서버 얼굴 미검출 47.6%(AI-Hub) (안 쓰면 4.7%) ⇒ 얼굴을 못 찾으면 취소 → 계속 감으면 6초 재전송으로 확정 (A 통일 문구 · 11/18)</li>
<li>파일: <code>notebooks/aihub_crop.py</code> (AI-Hub 사진 → 서버와 같은 방식으로 눈 자르기)</li>
<li>그림 → Claude: 세 모델 비교 표 (MRL만 · 미세조정 · AI-Hub만) · 차종 · 마스크 · 안경별 막대</li>
</ul>
<h3>5. 폰 컬러 카메라에 맞추기 — AI-Hub 548 추가 학습</h3>
<ul>
<li>[문제] <code>eye_cnn_aihub.pt</code> (적외선 학습) → AI-Hub 548 Validation 151명 (한국인 · 웹캠 컬러) 감은 눈 <span style="background:rgba(212,76,71,.13);"><b>66.3%</b></span>만 잡음 · 균형 83.1%</li>
<li>[원인] 적외선 ↔ 컬러 카메라 차이</li>
<li>[해결] AI-Hub 548 학습 묶음 TS_G1_1 (Validation 사람 자동 제외 · 324명 · 눈 44,707개)로 추가 학습 → <b><code>eye_cnn_548.pt</code></b> (11/03 서버 교체 · 기준 0.4)</li>
<li>[결과] 균형 83.1 → <span style="background:rgba(68,131,97,.14);"><b>99.4%</b></span> · 서버가 감은 눈 경고 취소 9.2 → <b>0%</b> · 팀 사진 반쯤 감은 눈 → 감음 50 → 78/109</li>
<li>대가: 적외선 (AI-Hub 173) 94.1 → 83.0% ⇒ 카메라에 맞는 모델 선택</li>
<li>[알아낸 점] AI-Hub 548 = 사진 단위 분할 → Validation 사람이 학습 데이터에 전원 포함 → 사람 기준으로 직접 제외</li>
<li>파일: <code>notebooks/aihub548.py</code> (AI-Hub 548 평가 도구 · 서버 판정 그대로 재현)</li>
<li>그림 → Claude: 이전 vs 548 모델 비교 표 · 기준값별 곡선</li>
</ul>
<h3>6. "99% 믿어도 되나" — 데이터 누수 점검</h3>
<ul>
<li>같은 사람 · 같은 사진이 학습 · 시험에 → <b>0명 · 0장</b></li>
<li>라벨 무작위 섞기 학습 → <b>49.2%</b> (동전 던지기 수준) ⇒ 답이 새는 길 없음</li>
<li>사람 단위 부트스트랩 → 99.2 ~ 99.7%</li>
<li>틀린 사진 60장 중 57장 → 실제로 감았거나 가늘게 뜬 눈 (라벨 잡음)</li>
<li>노트북 계산 vs 실제 서버 (<code>sleep_detector_api/services/face_service.py</code>) → 팀 사진 <b>458/458 일치</b></li>
<li>Kaggle MRL 원래 분할 → 37명 전원이 학습 · 시험에 섞임 → 사람 단위로 다시 나눔</li>
<li>[알아낸 점] 99% = 학습과 같은 촬영 환경 숫자 ⇒ 처음 보는 데이터로 따로 시험</li>
<li>그림 → Claude: 누수 점검 체크리스트 표</li>
</ul>
<h3>7. 처음 보는 한국인 데이터로 마지막 시험</h3>
<ul>
<li>데이터: AI-Hub 71421 Validation 6명 (감은 눈 261 · 뜬 눈 795장)</li>
<li>규칙 (시험 전): 감은 눈 취소 · 뜬 눈 오경보 둘 다 나빠지지 않을 때만 교체</li>
<li>[결과] <code>eye_cnn_548.pt</code> 감은 눈 <b>261/261</b> (차량 LCD 34/34) · CNN 균형 <span style="background:rgba(68,131,97,.14);"><b>97.3%</b></span></li>
<li>도전 모델 eye_cnn8_resnet18_ir (ResNet18 + 상황 증강 + AI-Hub 173 적외선 30% 섞기) → CNN 뜬 눈 오판 5.4 → 21.1% (4배) → 탈락</li>
<li>[알아낸 점] 고르기용 점수가 비슷하면 단순한 쪽 · 마지막 시험지를 따로 둔 이유</li>
<li>[알아낸 점] 뜬 눈 오경보 41.9% → CNN 원인 ❌ · EAR 원인 ✅ (화면을 내려다보면 눈꺼풀이 내려옴 → EAR 작아짐)</li>
<li>그림 → Claude: 지금 모델 vs 도전 모델 표</li>
</ul>
<h3>8. 해 봤지만 효과 없던 것</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>시도</th><th>결과</th></tr></thead><tbody><tr><td>상황별 증강 (색온도 · 밤 · 역광 · 그림자 · 안경 반사 · 흔들림 · JPEG)</td><td>합성 밤 사진 92.7 → 96.4% / 처음 보는 데이터에서 뜬 눈 오판 ↑ → ❌</td></tr><tr><td>EfficientNet-B0 · MobileNetV3 · 3개 앙상블</td><td>한국인 데이터 같은 수준 · 적외선 77 ~ 79% · 앙상블 CPU 3배 (65ms) → ❌</td></tr><tr><td>정규화 비교 (CLAHE · 히스토그램 평활화) × 사람 단위 5-fold</td><td>지금 정규화 (사진마다 평균 0 · 표준편차 1) 0.942 최고 → 유지</td></tr><tr><td>세로 누르기 증강 (vscale · 강사님 제안)</td><td>고르기 데이터 −3.1%p → 151명에서 재현 ❌</td></tr><tr><td>개인 기준 (운행 전 내 눈 사진) · notebooks/eye_personal.ipynb (내 사진과 비교하는 모델)</td><td>같은 오경보에서 효과 없음</td></tr><tr><td>좌우 반전 평균 (TTA)</td><td>±0.3%p · 계산 2배 → ❌</td></tr></tbody></table></div>
<ul>
<li>[알아낸 점] 좋아 보이던 개선 대부분 = <b>기준값만 낮춘 효과</b> ⇒ 같은 오경보 곡선으로 비교해야 구분</li>
<li>[알아낸 점] 시드 0 1위 (vscale 0.8 고정) → 시드 1에서 뒤집힘 ⇒ 시드 재확인 필요</li>
<li>효과 보인 것: 반쯤 감은 눈을 '감음 쪽'으로 학습 → 같은 오경보에서 반쯤 취소 5 ~ 7%p ↓ (고르기 데이터)</li>
<li>그림 → Claude: 시도별 결과 표 · 같은 오경보 곡선</li>
</ul>
<h3>9. 최종 시험 — 규칙 먼저, 결과는 그대로</h3>
<ul>
<li>규칙 먼저 커밋: <code>notebooks/new_test_rules.md</code> (최종 시험 규칙 · 사람 겹침 0 숫자 확인)</li>
<li>후보: eye_cnn13_half1_s0 (반쯤 감은 눈을 감음 쪽으로 학습 · 시드 0 · 기준 0.48)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>시험 데이터</th><th>뜬 눈 오경보</th><th>반쯤 감은 눈 취소</th><th>판정</th></tr></thead><tbody><tr><td>AI-Hub 548 TS_G1_2 255명 (한국인 · 웹캠 컬러 · 학습에 안 씀)</td><td>3.4% → 6.2%</td><td>47.6% → 33.2%</td><td>❌ (오경보 +1%p 초과)</td></tr><tr><td>AI-Hub 71421 Training 47명 (한국인 · 화면 보는 영상)</td><td>29.1% → 37.5%</td><td>라벨 없음</td><td>❌</td></tr></tbody></table></div>
<ul>
<li>[결과] 서버 <code>eye_cnn_548.pt</code> + 기준 0.4 유지</li>
<li>[알아낸 점] 규칙을 먼저 정했기 때문에 ⇒ 개선이 재현 안 된 것을 정직하게 확인</li>
<li>그림 → Claude: 최종 시험 표 (지금 vs 후보)</li>
</ul>
<h3>10. 서버 확인 규칙 — 도장 두 개</h3>
<ul>
<li>규칙: CNN (감음 확률 0.4) · EAR (0.23) <b>둘 다 '확실히 뜸'일 때만</b> 경고 취소</li>
<li>취소 기준: CNN 0.3 미만 그리고 EAR 0.26 이상 · ※ EAR 0.26 = 기준 0.23 + 0.03 (개인 기준을 쓰면 개인 기준 + 0.03)</li>
<li>[원인] 가장 위험한 실수 = 진짜 졸음인데 경고 취소</li>
<li>[결과] 팀 사진 반쯤 감은 눈 취소 48.6% (CNN 혼자) → 26.6% (둘 다) → <span style="background:rgba(68,131,97,.14);"><b>22.9%</b></span> (eye_cnn_548)</li>
<li>감은 눈 취소 → 팀 사진 0/159 · AI-Hub 548 Validation 0/900 · CEW 0/1,171</li>
<li>[알아낸 점] CNN 혼자 (48.6%)가 EAR 혼자 (34.9%)보다 불리 ⇒ "CNN을 넣었다" ❌ · "어떻게 합칠지까지 숫자로 정했다" ✅</li>
<li>시연 도구: <code>sleep_detector_api/tools/webcam_eye_cnn.py</code> (웹캠 실시간 · 모델이 보는 64×64 눈 표시 · 서버 판정 한 줄)</li>
<li>그림 → Claude: 규칙별 취소율 표 · 웹캠 도구 화면</li>
</ul>
<h3>11. 한계 — 눈만으로는 안 되는 상황</h3>
<ul>
<li>고개 숙임 → 뜬 눈도 100% 감음 판정 ⇒ 앱의 고개 숙임 규칙이 담당 (A)</li>
<li>선글라스 감은 눈 → 폰이 2/10만 의심 ⇒ 서버까지 사진이 안 옴 ⇒ 남은 한계 (대응 기능 없음 · 11/18)</li>
<li>반쯤 감은 눈 → 서버 23 ~ 44% 취소 ⇒ PERCLOS (누적 비율)가 보완</li>
<li>CEW (외국인 인터넷 사진) → 뜬 눈 68% 감음 ⇒ 원인 = 해상도 일부 + 사진 자체 차이 (EAR도 32% 틀림) + 추가 학습의 일반성 손실</li>
<li>그림 → Claude: 조건별 표 (밝은 곳 · 어두운 곳 · 마스크 · 선글라스 · 고개)</li>
</ul>
<hr/>
<h3>12. 베이스라인 → 실험 → 최종값 (11/18 추가 · 틀 45쪽 · 테마본 44쪽)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>모델 (특징)</th><th>바꾼 것</th><th>시험지</th><th>결과</th></tr></thead><tbody><tr><td>베이스라인</td><td><code>eye_cnn.pt</code> (MRL만 · ResNet18)</td><td>—</td><td>AI-Hub 173 실제도로 (눈 33,190개)</td><td>균형 82.5% · 감음 정밀도 40.0%</td></tr><tr><td>실험 1</td><td><code>eye_cnn_aihub.pt</code> (MRL → AI-Hub 173)</td><td>한국인 운전자 미세조정 (학습률 1/10)</td><td>같은 시험지</td><td>균형 93.8% · 감음 정밀도 81.2%</td></tr><tr><td>실험 2 · 최종</td><td><code>eye_cnn_548.pt</code> (+ AI-Hub 548 컬러 · 기준 0.4)</td><td>폰과 같은 컬러 사진 추가 학습</td><td>AI-Hub 548 Validation 151명</td><td>83.1% → <b>99.4%</b> · 감은 눈 취소 9.2% → 0%</td></tr><tr><td>실험 3 · 탈락</td><td><code>eye_cnn13_half1_s0</code> (반쯤 감은 눈 = 감음 학습)</td><td>반쯤 라벨 학습</td><td>AI-Hub 548 TS_G1_2 255명 (처음 쓰는 사람)</td><td>반쯤 취소 47.6 → 33.2% · 오경보 +2.9%p → 탈락</td></tr></tbody></table></div>
<ul>
<li>실험 기준 (결과 보기 전): 균형 정확도 (감은 눈 2 ~ 17%뿐) · 감은 눈 취소 늘면 ❌ · 오경보 +1%p 넘으면 ❌ · 시드 2개 · 시험지 1번만 · 규칙 먼저 커밋 (<code>notebooks/new_test_rules.md</code>)</li>
<li>[알아낸 점] 정확도를 가른 것 = 모델 종류 ❌ · 데이터 ✅ (EfficientNet-B0 · MobileNetV3 · 앙상블도 비슷)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_7.png"/><figcaption class="n-cap">베이스라인 → 실험 → 최종값 | CNN 눈 판정 (테마본)</figcaption></figure>
<h3>13. 실험 진행 및 관리 — W&amp;B (11/18 추가 · 틀 46쪽 · 테마본 45쪽)</h3>
<ol>
<li>가설 · 합격선 먼저 커밋</li>
<li>Colab T4 학습 (시드 0 · 1)</li>
<li>W&amp;B 자동 기록 (설정 · 학습 곡선 · 결과 표)</li>
<li>고르기 데이터로 후보 1개</li>
<li>새 시험지 1번 → 채택 / 탈락</li>
<li>노션 「W&amp;B 실험 관리 기록」 · 팀 회의</li>
</ol>
<ul>
<li>프로젝트: <code>eye-cnn</code> (CNN · B) · <code>eye-kpi1</code> (KPI ① · A)</li>
<li>run 이름 <code>b_{실험}_{설정}_s{시드}</code> (예: b_v13_half1_s0) · 그룹 vscale12 · exp13 · eval · 태그 = 서버 모델 · 베이스라인 · 후보 · 탈락</li>
<li>기록: 설정 · val 손실 · 재현율 · 기준값별 표 · 차종별 표 / 사진 업로드 ❌ (AI-Hub 재배포 금지 → 숫자만)</li>
<li>규모: eye-cnn 29개 (11/07 기준) · eye-kpi1 = A 채울 칸</li>
<li>[알아낸 점] 시드만 바꿔도 MRL 시험 96 ~ 97% 같음 → 한국인 운전자 감음 재현율 66 ~ 92% ⇒ 공개 데이터 점수로 모델 고르기 ❌</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_8.png"/><figcaption class="n-cap">실험 진행 및 관리 — W&amp;B (테마본)</figcaption></figure>
