---
id: 5168f1a411a483e6b5f001c1b4371585
제목: CNN 눈 판정 학습 및 검증(11.18)
아이콘: 💙
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1040
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3>결과 요약</h3>
<ul>
<li>서버 모델 = <b><code>eye_cnn_548.pt</code></b> (ResNet18 · MRL ⇒ AI-Hub 173 ⇒ AI-Hub 548 컬러 순서로 학습 · 기준 0.4)</li>
<li>정확도를 결정한 요인 ⇒ 모델 종류 ❌ · <b>데이터</b> ✅</li>
<li>최종 시험 후보 탈락 ⇒ 규칙대로 서버 모델 유지</li>
<li><span style="background:rgba(51,126,169,.13);">11/18 추가</span> 베이스라인 82.5% ⇒ 최종 99.4% 비교 ([베이스라인 ⇒ 실험 ⇒ 최종값]) · W&amp;B 실험 관리 ([실험 진행 및 관리]) · 김세호 요청 문구 통일 ([미세조정] · [서버 확인 규칙] · [한계])</li>
</ul>
<pre class="mermaid">flowchart LR
    A["MRL Eye Dataset&lt;br/&gt;외국인 · 적외선&lt;br/&gt;eye_cnn.pt&lt;br/&gt;균형 82.5%"] --&gt;|"한국인 운전자 미세조정&lt;br/&gt;(학습률 1/10)"| B["AI-Hub 173&lt;br/&gt;한국인 · 적외선&lt;br/&gt;eye_cnn_aihub.pt&lt;br/&gt;균형 93.8%"]
    B --&gt;|"휴대폰 컬러 사진&lt;br/&gt;추가 학습"| C["AI-Hub 548&lt;br/&gt;한국인 · 웹캠 컬러&lt;br/&gt;eye_cnn_548.pt&lt;br/&gt;균형 99.4% (서버 모델)"]

    classDef base fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef mid fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef final fill:#dcfce7,stroke:#16a34a,color:#14532d
    class A base
    class B mid
    class C final</pre></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🧠</div><div class="n-cb">
<h3>서버 눈 확인용 CNN · ResNet18 선정 이유</h3>
<ul>
<li><b>역할 분담</b> · 휴대폰 1차 판정 = Google ML Kit Face Detection (휴대폰 내부 눈 뜸 확률) / 서버 확인 = CNN + EAR</li>
<li><b>모델</b> · ResNet18 (ImageNet 사전학습 ⇒ 전이학습 · 흑백 1채널 ⇒ 3채널 복사 · 출력 = 감음 확률 1개)</li>
<li>입력이 64×64 흑백 눈 사진 ⇒ 깊은 모델 불필요</li>
<li>서버 CPU 기준 눈 1개 약 5 ~ 13ms · 파일 44.8MB</li>
<li><b>발견 사항</b> · 정확도를 높인 것은 모델 교체가 아닌 데이터</li>
<li><b>파일</b> · <code>notebooks/eye_cnn.ipynb</code> (CNN 학습 노트북 · Colab T4) · <code>sleep_detector_api/services/eye_preprocess.py</code> (<code>crop_eye</code> 눈 영역 추출 · <code>prep_eye</code> 정규화, 학습과 서버가 같은 함수 사용)</li>
<li><b>그림 계획</b> · CNN 종류 연표 (LeNet ⇒ ResNet ⇒ EfficientNet) · 앱 ⇒ 서버 판정 흐름도</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🗺️</div><div class="n-cb">
<h3>학습 · 시험 데이터 · 적외선/컬러 × 외국인/한국인</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>외국인</b></th><th><b>한국인</b></th></tr></thead><tbody><tr><th><b>적외선</b></th><td>MRL Eye Dataset (37명 · 84,898장 · 눈 영역 흑백)</td><td>AI-Hub 173 [졸음운전 예방을 위한 운전자 상태 정보 영상] (실제 운전자 599명 · 눈 223,872개 · 버스 · 승용 · 택시 · 트럭)</td></tr><tr><th><b>컬러</b></th><td>CEW (인터넷 얼굴 사진 · 눈 폭 약 15px · 학습 미사용)</td><td>AI-Hub 548 [안구 움직임 영상 데이터] (웹캠 컬러)</td></tr></tbody></table></div>
<ul>
<li><b>최종 시험</b> · AI-Hub 71421 [디스플레이 중심 안구 움직임 영상] (한국인 · 컬러 · 노트북 · 모니터 · 차량 LCD · 태블릿)</li>
<li><b>확인용</b> · 팀 사진 (시연 휴대폰 갤럭시 S10 5G 컬러 · 팀원 5명 · 458장 + 조건 사진 마스크 · 선글라스 · 고개 숙임 · 고개 돌림)</li>
<li><b>출처</b> · MRL = Fusek (ISVC 2018) · Kaggle akashshingha850/mrl-eye-dataset / AI-Hub 데이터명</li>
<li><b>그림 계획</b> · 2 × 2 데이터 지도</li>
</ul>
<hr/>
<h4>1️⃣ 데이터 예시 사진</h4>
<ul>
<li><b>MRL Eye Dataset</b> (외국인 · 적외선 · 눈 영역 흑백) ⇒ 학습 1단계</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_1.png"/></figure>
<ul>
<li><b>AI-Hub 173</b> (한국인 운전자 · 적외선 · 실제 차량) ⇒ 학습 2단계 (미세조정)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_2.png"/></figure>
<ul>
<li><b>AI-Hub 548</b> (한국인 · 웹캠 컬러) ⇒ 학습 3단계 = 서버 모델 <code>eye_cnn_548.pt</code></li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_3.png"/></figure>
<ul>
<li><b>CEW</b> (외국인 인터넷 얼굴 · 컬러 · 눈 폭 약 15px) ⇒ 학습 ❌ · 시험 전용</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_4.png"/></figure>
<ul>
<li><b>AI-Hub 71421</b> (한국인 · 컬러 · 화면을 보는 영상) ⇒ 처음 보는 데이터 최종 시험</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_5.png"/></figure>
<ul>
<li><b>팀 사진</b> (팀원 5명 · 갤럭시 S10 5G 컬러 · 눈 영역만) ⇒ 실제 앱 조건 확인용</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_6.png"/></figure></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">1️⃣</div><div class="n-cb">
<h3>공개 데이터 점수 ≠ 실제 앱 점수</h3>
<ul>
<li><b>원인</b> · MRL = 외국인 · 적외선 · 실험실 ⇒ 한국인 운전자와 눈 모양 · 카메라가 다름 (강사님 지적)</li>
<li><b>결과</b> · <code>eye_cnn.pt</code> (ResNet18 · MRL만 학습) ⇒ MRL 시험 <b>95.9%</b> ⇒ 한국인 실제 운전자 (AI-Hub 173 시험 33,190개 눈) 균형 정확도 <span style="background:rgba(212,76,71,.13);"><b>82.5%</b></span></li>
<li>뜬 눈 4개 중 1개 이상을 [감음]으로 판정 ⇒ 졸음 경고 10회 중 6회가 오경보 (감음 정밀도 40%)</li>
<li>시드만 바꾼 비교 (s0 · s1 · s2) · MRL 시험 95.9 ~ 97.1%로 유사 ↔ 한국인 감음 재현율 79 ~ 92% · 오판 방향이 매번 다름</li>
<li><b>발견 사항</b>
<ul>
<li>MRL 점수 최고 모델(s2) = 감은 눈을 가장 많이 놓침 ⇒ [test 96%]만으로는 신뢰 불가</li>
<li>기준값을 바꿔도 77 ~ 84% ⇒ 기준값 조정 ❌ · 데이터 필요 ✅</li>
</ul>
</li>
<li><b>기록</b> · W&amp;B 프로젝트 <code>eye-cnn</code> (run 6개 · 설정 · 학습 곡선 · 시험 결과)</li>
<li><b>그림 계획</b> · 시드별 MRL 점수 vs 한국인 재현율 막대 · W&amp;B val_loss 곡선 3개</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">2️⃣</div><div class="n-cb">
<h3>한국인 운전자 데이터로 미세조정</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>내용</b></th></tr></thead><tbody><tr><th><b>해결</b></th><td>MRL 모델에서 시작 ⇒ AI-Hub 173으로 미세조정 (학습률 1/10) ⇒ <code>eye_cnn_aihub.pt</code> (적외선용, 현재 보관)</td></tr><tr><th><b>결과</b></th><td>  • 균형 정확도 82.5% ⇒ <span style="background:rgba(68,131,97,.14);"><b>93.8%</b></span><br/>  • 뜬 눈 재현율 73.2 ⇒ 95.9%<br/>  • 감음 정밀도 40 ⇒ 81.2%<br/>  • MRL 96.2% 유지</td></tr><tr><th><b>세부 결과</b></th><td>  • 트럭(서비스 대상) 86.0 ⇒ <b>96.5%</b><br/>  • 마스크 착용 시에도 차이 1%p (93.2 vs 94.1%)<br/>  • AI-Hub 173만으로 처음부터 학습 ⇒ MRL 92.9%로 하락 ⇒ MRL에서 시작한 미세조정이 우수</td></tr></tbody></table></div>
<ul>
<li><b>공들인 점</b> · 학습 데이터도 서버와 동일하게 추출 (MediaPipe 눈 특징점 ⇒ <code>crop_eye</code> ⇒ <code>prep_eye</code>) · 운전자 단위 분할 · 정확도 대신 균형 정확도 (실제 도로는 뜬 눈 83%)</li>
<li><b>문제 ⇒ 해결</b> · AI-Hub 해외 IP 다운로드 차단 ⇒ Colab 사용 불가 ⇒ 국내 PC에서 수령 후 추출</li>
<li><b>발견 사항</b> · 마스크 착용 시 서버 얼굴 미검출 47.6% (AI-Hub, 미착용 시 4.7%) ⇒ 얼굴을 찾지 못하면 취소 ⇒ 계속 감으면 6초 재전송으로 확정 (김세호 통일 문구 · 11/18)</li>
<li><b>파일</b> · <code>notebooks/aihub_crop.py</code> (AI-Hub 사진 ⇒ 서버와 같은 방식으로 눈 영역 추출)</li>
<li><b>그림 계획</b> · 세 모델 비교 표 (MRL만 · 미세조정 · AI-Hub만) · 차종 · 마스크 · 안경별 막대</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">3️⃣</div><div class="n-cb">
<h3>휴대폰 컬러 카메라 대응 · AI-Hub 548 추가 학습</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>내용</b></th></tr></thead><tbody><tr><th><b>문제</b></th><td><code>eye_cnn_aihub.pt</code> (적외선 학습) ⇒ AI-Hub 548 Validation 151명 (한국인 · 웹캠 컬러) 감은 눈 <span style="background:rgba(212,76,71,.13);"><b>66.3%</b></span>만 감지 · 균형 83.1%</td></tr><tr><th><b>원인</b></th><td>적외선 ↔ 컬러 카메라 차이</td></tr><tr><th><b>해결</b></th><td>AI-Hub 548 학습 묶음 TS_G1_1 (Validation 인물 자동 제외 · 324명 · 눈 44,707개)로 추가 학습 ⇒ <b><code>eye_cnn_548.pt</code></b> (11/03 서버 교체 · 기준 0.4)</td></tr><tr><th><b>결과</b></th><td>  • 균형 83.1 ⇒ <span style="background:rgba(68,131,97,.14);"><b>99.4%</b></span><br/>  • 서버의 감은 눈 경고 취소 9.2 ⇒ <b>0%</b><br/>  • 팀 사진 반쯤 감은 눈 ⇒ 감음 50 ⇒ 78/109</td></tr><tr><th><b>대가</b></th><td>적외선 (AI-Hub 173) 94.1 ⇒ 83.0% ⇒ 카메라에 맞는 모델 선택</td></tr></tbody></table></div>
<ul>
<li><b>발견 사항</b> · AI-Hub 548 = 사진 단위 분할 ⇒ Validation 인물이 학습 데이터에 전원 포함 ⇒ 인물 기준으로 직접 제외</li>
<li><b>파일</b> · <code>notebooks/aihub548.py</code> (AI-Hub 548 평가 도구 · 서버 판정 그대로 재현)</li>
<li><b>그림 계획</b> · 이전 vs 548 모델 비교 표 · 기준값별 곡선</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">4️⃣</div><div class="n-cb">
<h3>99%의 신뢰성 · 데이터 누수 점검</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>점검 항목</b></th><th><b>결과</b></th></tr></thead><tbody><tr><th><b>같은 사람 · 같은 사진이 학습 · 시험에 포함</b></th><td><b>0명 · 0장</b></td></tr><tr><th><b>라벨 무작위 섞기 학습</b></th><td><b>49.2%</b> (동전 던지기 수준) ⇒ 정답 누출 경로 없음</td></tr><tr><th><b>인물 단위 부트스트랩</b></th><td>99.2 ~ 99.7%</td></tr><tr><th><b>오판 사진 60장 분석</b></th><td>57장이 실제로 감았거나 가늘게 뜬 눈 (라벨 잡음)</td></tr><tr><th><b>노트북 계산 vs 실제 서버</b> (<code>sleep_detector_api/services/face_service.py</code>)</th><td>팀 사진 <b>458/458 일치</b></td></tr><tr><th><b>Kaggle MRL 기존 분할</b></th><td>37명 전원이 학습 · 시험에 혼재 ⇒ 인물 단위로 재분할</td></tr></tbody></table></div>
<ul>
<li><b>발견 사항</b> · 99% = 학습과 같은 촬영 환경의 수치 ⇒ 처음 보는 데이터로 별도 시험</li>
<li><b>그림 계획</b> · 누수 점검 체크리스트 표</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">5️⃣</div><div class="n-cb">
<h3>처음 보는 한국인 데이터로 최종 시험</h3>
<ul>
<li><b>데이터</b> · AI-Hub 71421 Validation 6명 (감은 눈 261 · 뜬 눈 795장)</li>
<li><b>규칙 (시험 전 결정)</b> · 감은 눈 취소 · 뜬 눈 오경보가 모두 악화되지 않을 때만 교체</li>
<li><b>결과</b> · <code>eye_cnn_548.pt</code> 감은 눈 <b>261/261</b> (차량 LCD 34/34) · CNN 균형 <span style="background:rgba(68,131,97,.14);"><b>97.3%</b></span></li>
<li><b>도전 모델</b> · <code>eye_cnn8_resnet18_ir</code> (ResNet18 + 상황 증강 + AI-Hub 173 적외선 30% 혼합) ⇒ CNN 뜬 눈 오판 5.4 ⇒ 21.1% (4배) ⇒ 탈락</li>
<li><b>발견 사항</b>
<ul>
<li>선정용 점수가 비슷하면 단순한 모델 선택 · 최종 시험지를 별도로 둔 이유</li>
<li>뜬 눈 오경보 41.9% ⇒ CNN 원인 ❌ · EAR 원인 ✅ (화면을 내려다보면 눈꺼풀이 내려와 EAR 감소)</li>
</ul>
</li>
<li><b>그림 계획</b> · 현재 모델 vs 도전 모델 표</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">6️⃣</div><div class="n-cb">
<h3>시도했으나 효과가 없었던 방법</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>시도</b></th><th><b>결과</b></th></tr></thead><tbody><tr><th><b>상황별 증강</b> (색온도 · 야간 · 역광 · 그림자 · 안경 반사 · 흔들림 · JPEG)</th><td>합성 야간 사진 92.7 ⇒ 96.4% / 처음 보는 데이터에서 뜬 눈 오판 증가 ⇒ ❌</td></tr><tr><th><b>EfficientNet-B0 · MobileNetV3 · 3개 앙상블</b></th><td>한국인 데이터에서 같은 수준 · 적외선 77 ~ 79% · 앙상블 CPU 3배 (65ms) ⇒ ❌</td></tr><tr><th><b>정규화 비교</b> (CLAHE · 히스토그램 평활화) × 인물 단위 5-fold</th><td>현재 정규화(사진별 평균 0 · 표준편차 1) 0.942 최고 ⇒ 유지</td></tr><tr><th><b>세로 압축 증강</b> (vscale · 강사님 제안)</th><td>선정 데이터 −3.1%p ⇒ 151명에서 재현 ❌</td></tr><tr><th><b>개인 기준</b> (운행 전 본인 눈 사진) · <code>notebooks/eye_personal.ipynb</code> (본인 사진과 비교하는 모델)</th><td>같은 오경보 수준에서 효과 없음</td></tr><tr><th><b>좌우 반전 평균 (TTA)</b></th><td>±0.3%p · 계산량 2배 ⇒ ❌</td></tr></tbody></table></div>
<ul>
<li><b>발견 사항</b>
<ul>
<li>개선처럼 보이던 결과 대부분 = <b>기준값만 낮춘 효과</b> ⇒ 같은 오경보 곡선에서 비교해야 구분 가능</li>
<li>시드 0 1위(vscale 0.8 고정) ⇒ 시드 1에서 역전 ⇒ 시드 재확인 필요</li>
</ul>
</li>
<li><b>효과가 있었던 방법</b> · 반쯤 감은 눈을 [감음 쪽]으로 학습 ⇒ 같은 오경보 수준에서 반쯤 취소 5 ~ 7%p 감소 (선정 데이터)</li>
<li><b>그림 계획</b> · 시도별 결과 표 · 같은 오경보 곡선</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">7️⃣</div><div class="n-cb">
<h3>최종 시험 · 규칙 우선, 결과는 그대로 보고</h3>
<ul>
<li><b>규칙 사전 커밋</b> · <code>notebooks/new_test_rules.md</code> (최종 시험 규칙 · 인물 중복 0 수치 확인)</li>
<li><b>후보</b> · <code>eye_cnn13_half1_s0</code> (반쯤 감은 눈을 감음 쪽으로 학습 · 시드 0 · 기준 0.48)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>시험 데이터</b></th><th><b>뜬 눈 오경보</b></th><th><b>반쯤 감은 눈 취소</b></th><th><b>판정</b></th></tr></thead><tbody><tr><th><b>AI-Hub 548 TS_G1_2 255명</b> (한국인 · 웹캠 컬러 · 학습 미사용)</th><td>3.4% ⇒ 6.2%</td><td>47.6% ⇒ 33.2%</td><td>❌ (오경보 +1%p 초과)</td></tr><tr><th><b>AI-Hub 71421 Training 47명</b> (한국인 · 화면을 보는 영상)</th><td>29.1% ⇒ 37.5%</td><td>라벨 없음</td><td>❌</td></tr></tbody></table></div>
<ul>
<li><b>결과</b> · 서버 <code>eye_cnn_548.pt</code> + 기준 0.4 유지</li>
<li><b>발견 사항</b> · 규칙을 먼저 정했기 때문에 개선이 재현되지 않았음을 객관적으로 확인</li>
<li><b>그림 계획</b> · 최종 시험 표 (현재 vs 후보)</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">8️⃣</div><div class="n-cb">
<h3>서버 확인 규칙 · CNN + EAR 이중 확인</h3>
<ul>
<li><b>규칙</b> · CNN(감음 확률 0.4) · EAR(0.23) <b>모두 [명확히 뜸]일 때만</b> 경고 취소</li>
<li><b>취소 기준</b> · CNN 0.3 미만 그리고 EAR 0.26 이상 (EAR 0.26 = 기준 0.23 + 0.03, 개인 기준 사용 시 개인 기준 + 0.03)</li>
<li><b>설계 이유</b> · 가장 위험한 오류 = 실제 졸음인데 경고 취소</li>
<li><b>결과</b> · 팀 사진 반쯤 감은 눈 취소 48.6% (CNN 단독) ⇒ 26.6% (이중 확인) ⇒ <span style="background:rgba(68,131,97,.14);"><b>22.9%</b></span> (<code>eye_cnn_548</code>)</li>
<li><b>감은 눈 취소</b> · 팀 사진 0/159 · AI-Hub 548 Validation 0/900 · CEW 0/1,171</li>
<li><b>발견 사항</b> · CNN 단독(48.6%)이 EAR 단독(34.9%)보다 불리 ⇒ [CNN을 도입했다] ❌ · [어떻게 결합할지까지 수치로 결정했다] ✅</li>
<li><b>시연 도구</b> · <code>sleep_detector_api/tools/webcam_eye_cnn.py</code> (웹캠 실시간 · 모델이 보는 64×64 눈 표시 · 서버 판정 한 줄)</li>
<li><b>그림 계획</b> · 규칙별 취소율 표 · 웹캠 도구 화면</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">⚠️</div><div class="n-cb">
<h3>한계 · 눈만으로 해결되지 않는 상황</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>상황</b></th><th><b>결과</b></th><th><b>대응</b></th></tr></thead><tbody><tr><th><b>고개 숙임</b></th><td>뜬 눈도 100% 감음 판정</td><td>앱 고개 숙임 규칙이 담당 (김세호)</td></tr><tr><th><b>선글라스 · 감은 눈</b></th><td>휴대폰이 2/10만 의심 ⇒ 서버까지 사진 미전송</td><td>남은 한계 (대응 기능 없음 · 11/18)</td></tr><tr><th><b>반쯤 감은 눈</b></th><td>서버 23 ~ 44% 취소</td><td>PERCLOS(누적 비율)로 보완</td></tr><tr><th><b>CEW (외국인 인터넷 사진)</b></th><td>뜬 눈 68% 감음</td><td>원인 = 해상도 일부 + 사진 자체 차이 (EAR도 32% 오판) + 추가 학습의 일반성 손실</td></tr></tbody></table></div>
<ul>
<li><b>그림 계획</b> · 조건별 표 (밝은 곳 · 어두운 곳 · 마스크 · 선글라스 · 고개)</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📈</div><div class="n-cb">
<h3>베이스라인 ⇒ 실험 ⇒ 최종값 (11/18 추가 · 틀 45쪽 · 테마본 44쪽)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>단계</b></th><th><b>모델 (특징)</b></th><th><b>변경 사항</b></th><th><b>시험지</b></th><th><b>결과</b></th></tr></thead><tbody><tr><th><b>베이스라인</b></th><td><code>eye_cnn.pt</code> (MRL만 · ResNet18)</td><td>—</td><td>AI-Hub 173 실제 도로 (눈 33,190개)</td><td>균형 82.5% · 감음 정밀도 40.0%</td></tr><tr><th><b>실험 1</b></th><td><code>eye_cnn_aihub.pt</code> (MRL ⇒ AI-Hub 173)</td><td>한국인 운전자 미세조정 (학습률 1/10)</td><td>같은 시험지</td><td>균형 93.8% · 감음 정밀도 81.2%</td></tr><tr><th><b>실험 2 · 최종</b></th><td><code>eye_cnn_548.pt</code> (+ AI-Hub 548 컬러 · 기준 0.4)</td><td>휴대폰과 같은 컬러 사진 추가 학습</td><td>AI-Hub 548 Validation 151명</td><td>83.1% ⇒ <b>99.4%</b> · 감은 눈 취소 9.2% ⇒ 0%</td></tr><tr><th><b>실험 3 · 탈락</b></th><td><code>eye_cnn13_half1_s0</code> (반쯤 감은 눈 = 감음 학습)</td><td>반쯤 라벨 학습</td><td>AI-Hub 548 TS_G1_2 255명 (처음 쓰는 인물)</td><td>반쯤 취소 47.6 ⇒ 33.2% · 오경보 +2.9%p ⇒ 탈락</td></tr></tbody></table></div>
<ul>
<li><b>실험 기준 (결과 확인 전)</b> · 균형 정확도 (감은 눈 비중 2 ~ 17%) · 감은 눈 취소 증가 시 ❌ · 오경보 +1%p 초과 시 ❌ · 시드 2개 · 시험지 1회만 · 규칙 사전 커밋 (<code>notebooks/new_test_rules.md</code>)</li>
<li><b>발견 사항</b> · 정확도를 결정한 요인 = 모델 종류 ❌ · 데이터 ✅ (EfficientNet-B0 · MobileNetV3 · 앙상블도 유사)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_7.png"/><figcaption class="n-cap">베이스라인 → 실험 → 최종값 | CNN 눈 판정 (테마본)</figcaption></figure></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🧪</div><div class="n-cb">
<h3>실험 진행 및 관리 · W&amp;B (11/18 추가 · 틀 46쪽 · 테마본 45쪽)</h3>
<pre class="mermaid">flowchart LR
    A["① 가설 · 합격선&lt;br/&gt;사전 커밋"] --&gt; B["② Colab T4 학습&lt;br/&gt;(시드 0 · 1)"]
    B --&gt; C["③ W&amp;B 자동 기록&lt;br/&gt;설정 · 학습 곡선 · 결과 표"]
    C --&gt; D["④ 선정 데이터로&lt;br/&gt;후보 1개"]
    D --&gt; E["⑤ 새 시험지 1회&lt;br/&gt;⇒ 채택 / 탈락"]
    E --&gt; F["⑥ 노션 W&amp;B 실험 관리 기록&lt;br/&gt;· 팀 회의"]</pre>
<ul>
<li><b>프로젝트</b> · <code>eye-cnn</code> (CNN · 장수연) · <code>eye-kpi1</code> (KPI ① · 김세호)</li>
<li><b>명명 규칙</b> · run 이름 <code>b_{실험}_{설정}_s{시드}</code> (예: <code>b_v13_half1_s0</code>) · 그룹 vscale12 · exp13 · eval · 태그 = 서버 모델 · 베이스라인 · 후보 · 탈락</li>
<li><b>기록 항목</b> · 설정 · val 손실 · 재현율 · 기준값별 표 · 차종별 표 / 사진 업로드 ❌ (AI-Hub 재배포 금지 ⇒ 수치만)</li>
<li><b>규모</b> · <code>eye-cnn</code> 29개 (11/07 기준) · <code>eye-kpi1</code> = 김세호 작성 예정</li>
<li><b>발견 사항</b> · 시드만 바꿔도 MRL 시험 96 ~ 97%로 동일 ⇒ 한국인 운전자 감음 재현율 66 ~ 92% ⇒ 공개 데이터 점수로 모델 선정 ❌</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/5168f1a411a483e6b5f001c1b4371585_8.png"/><figcaption class="n-cap">실험 진행 및 관리 — W&amp;B (테마본)</figcaption></figure></div></div>
