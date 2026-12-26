---
id: 0b28f1a411a4821bbedc815731f0e6cd
제목: CNN W&B 실험 기록
상위_페이지_id: a608f1a411a4833c828f814a12cb885b
순서: 1240
형식: html
---

<h1>CNN 눈 뜸/감음 판정 CNN — W&amp;B 실험 기록</h1>
<hr/>
<h2>그래프 및 표에 나오는 이름 정리</h2>
<h3> 데이터 이름</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>이름</th><th>링크 /  내용</th></tr></thead><tbody><tr><td>MRL</td><td><a href="https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset">MRL Eye Dataset</a> <b>  외</b><b>국인 37명 / 눈만 잘린 / 적외선   /  </b><span style="background:rgba(203,145,47,.15);"><b>첫 학습 baseline </b></span></td></tr><tr><td>AI-Hub 173</td><td> <a href="https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&amp;topMenu=100&amp;searchKeyword=%EC%A1%B8%EC%9D%8C%EC%9A%B4%EC%A0%84%20%EC%98%88%EB%B0%A9%EC%9D%84%20%EC%9C%84%ED%95%9C%20%EC%9A%B4%EC%A0%84%EC%9E%90%20%EC%83%81%ED%83%9C%20%EC%A0%95%EB%B3%B4%20%EC%98%81%EC%83%81&amp;aihubDataSe=data&amp;dataSetSn=173">졸음운전 예방을 위한 운전자 상태 정보 영상</a>   <b>한국인 실제 운전자 / 적외선  </b><span style="background:rgba(203,145,47,.15);"><b>미세조정 </b></span></td></tr><tr><td>AI-Hub 548</td><td><a href="https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=548">안구 움직임 영상 데이터</a> <b>  한국인 웹캠 컬러 얼굴 사진, [라벨 뜸 / 반쯤 / 감음] </b><b><code>G1</code></b><b> = 데이터 그룹 1<br/>  </b><span style="background:rgba(203,145,47,.15);"><b>컬러 시험 </b></span></td></tr></tbody></table></div>
<h3>1. 분류 정의</h3>
<ul>
<li>이진 분류: <b>양성(1) = 감음(closed)</b>, 음성(0) = 뜸(open)</li>
<li>모델 출력 1개 ⇒ sigmoid ⇒ <b>감음 확률</b></li>
<li>손실 = <code>BCEWithLogitsLoss</code></li>
<li>따로 표시가 없으면 판정 기준 <b>0.5</b> (서버 채택값은 0.4, 4번)</li>
</ul>
<h3>2. run 이름 (그래프 범례)</h3>
<p>규칙: <code>b_&lt;모델&gt;_lr&lt;학습률&gt;_s&lt;시드&gt;</code> (<code>b_</code> = 담당자 장수연)</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>run 이름</th><th>뜻</th></tr></thead><tbody><tr><td><code>b_mrl_lr3e-4_s0</code></td><td><b>MRL만</b>: ImageNet ⇒ MRL 학습, 학습률 3e-4, 시드 0 (<code>eye_cnn.pt</code>)</td></tr><tr><td><code>b_ft_lr3e-5_s0</code></td><td><b>미세조정(채택)</b>: MRL만 모델 ⇒ AI-Hub 173 추가 학습, 학습률 3e-5 (<code>eye_cnn_aihub.pt</code>)</td></tr><tr><td><code>b_aihub-only_lr3e-4_s0</code></td><td><b>AI-Hub만</b>: ImageNet ⇒ AI-Hub 173 학습 (비교용)</td></tr><tr><td><code>b_mrl_lr3e-4_s1</code> /<code>_s2</code></td><td>시드 비교: MRL만을 시드만 1, 2로 바꿔 다시 학습</td></tr><tr><td><code>b_ft_tables</code></td><td>학습 없는 run. 비교 표 3개(세 모델, 기준값별, 나눠 보기)만 올림</td></tr><tr><td><code>b_eval548_g1</code></td><td>학습 없는 run. AI-Hub 548 컬러 사진 시험 결과 (6번)</td></tr></tbody></table></div>
<h3>3. 학습 곡선 그래프 (에포크마다 기록)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>그래프 제목</th><th>뜻</th></tr></thead><tbody><tr><td><b><code>Step</code></b> (x축)</td><td><b>에포크</b> (1 = 첫 에포크)</td></tr><tr><td><code>train_loss</code></td><td>train 평균 손실 (증강 적용)</td></tr><tr><td><code>val_loss</code></td><td>val 손실. 조기 종료 및 저장 가중치 선택 기준</td></tr><tr><td><code>val_acc</code></td><td>val 정확도</td></tr><tr><td><code>val_closed_recall</code></td><td>val <b>감음 재현율</b> = 감은 눈 중 감음으로 맞힌 비율 (졸음을 놓치지 않는가)</td></tr><tr><td><code>val_open_recall</code></td><td>val <b>뜸 재현율</b> = 뜬 눈 중 뜸으로 맞힌 비율 (괜한 경고를 하지 않는가)</td></tr><tr><td><code>sec</code></td><td>에포크 하나에 걸린 시간 (초, Colab T4)</td></tr></tbody></table></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p>⚠️ <b>val 세트가 모델마다 다름</b></p></div></div>
<h3>4. 시험 결과 표 (학습 후 test 세트 1번)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>이름</th><th>뜻</th></tr></thead><tbody><tr><td><code>MRL_acc</code></td><td>MRL test 정확도 (사람 단위로 나눈 11명, 12,614장)</td></tr><tr><td><code>AIHub_acc</code></td><td>AI-Hub 173 test 정확도 (실제 도로 운전자 118명, 눈 33,190개, 학습 및 val 에 안 쓴 사람)</td></tr><tr><td><code>AIHub_balanced_acc</code></td><td>AI-Hub test <b>균형 정확도</b> = (감음 재현율 + 뜸 재현율) / 2</td></tr><tr><td><code>AIHub_closed_recall</code></td><td>AI-Hub test 감음 재현율</td></tr><tr><td><code>AIHub_open_recall</code></td><td>AI-Hub test 뜸 재현율</td></tr><tr><td><code>AIHub_closed_precision</code></td><td>AI-Hub test <b>감음 정밀도</b> = 감음이라고 한 것 중 실제 감은 눈 비율 (낮으면 괜한 경고가 많음)</td></tr></tbody></table></div>
<ul>
<li>AI-Hub test 는 감은 눈이 약 8% 뿐 ⇒ 전부 ’뜸’이라고만 해도 정확도 92% ⇒ <b>균형 정확도를 주 지표로 씀</b></li>
<li><code>runs.summary["..."]</code> = W&amp;B 표 패널이 run 요약값에서 표를 읽어 오는 표시 (따옴표 안이 표 이름)</li>
<li><code>기준값별 곡선_table</code> 표
<ul>
<li><code>step</code> = <b>판정 기준값</b> (에포크 아님)</li>
<li><code>lineKey</code> = 지표 이름</li>
<li><code>lineVal</code> = 값</li>
</ul>
</li>
</ul>
<h3>5. 파일 및 코드 이름</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>이름</th><th>뜻</th></tr></thead><tbody><tr><td><code>eye_cnn.pt</code></td><td>MRL만 모델 가중치</td></tr><tr><td><code>eye_cnn_aihub.pt</code></td><td>미세조정 모델 가중치 (서버 채택)</td></tr><tr><td><code>last.pt</code></td><td>학습 중간 저장 (Colab 끊김 대비). W&amp;B 학습 곡선은 여기 기록된 에포크별 값을 올린 것</td></tr><tr><td><code>aihub_compare.json</code></td><td>세 모델 비교 숫자 + 미세조정 및 AI-Hub만 에포크별 기록</td></tr><tr><td><code>crop_eye</code></td><td>MediaPipe 눈꼬리 점 사이 폭 W ⇒ 한 변 1.5W 정사각형으로 눈 자르기</td></tr><tr><td><code>prep_eye</code></td><td>흑백 ⇒ 64×64 ⇒ 사진마다 평균 0, 표준편차 1 정규화</td></tr><tr><td><code>face_service</code></td><td>서버에서 CNN 및 EAR 로 눈 판정하는 파일</td></tr><tr><td><code>CNN_CLOSED_PROB</code></td><td>서버 감음 판정 기준 (0.4)</td></tr><tr><td><code>EAR</code> / <code>EAR_THRESHOLD</code></td><td>Eye Aspect Ratio (눈 점 6개의 세로/가로 비율), 서버 기준 0.23</td></tr></tbody></table></div>
<hr/>
<h2>1. 요약</h2>
<ul>
<li>MRL(공개 데이터)만 학습 ⇒ MRL test 95.9% / 한국인 실제 운전자 균형 정확도 82.5%</li>
<li>문제: 뜬 눈을 ’감음’으로 오판 多 ⇒ 감음 정밀도 40% (경고 10번 중 6번은 괜한 경고)</li>
<li>시드만 바꿔 다시 학습 ⇒ MRL test 는 늘 96~97%, 한국인 운전자에서 틀리는 방향은 매번 다름</li>
<li>해결: AI-Hub 173 한국인 운전자로 미세조정 ⇒ 균형 정확도 <b>82.5% ⇒ 93.8%</b>, 트럭 96.5%</li>
<li>결정 (10/28): <b>미세조정 + 기준 0.4</b> 채택, 서버는 CNN과 EAR 둘 다 ’확실히 뜸’일 때만 경고 취소</li>
<li>남은 약점 (11/02): 컬러 사진에서 감은 눈 확신이 낮음 (균형 79.7%) ⇒ 548 로 추가 학습 예정</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th>MRL만 (처음)</th><th>미세조정 (채택)</th><th>변화</th></tr></thead><tbody><tr><td>MRL test 정확도</td><td>95.9%</td><td>96.2%</td><td>+0.3%p</td></tr><tr><td>AI-Hub 균형 정확도</td><td>82.5%</td><td><b>93.8%</b></td><td>+11.3%p</td></tr><tr><td>뜸 재현율</td><td>73.2%</td><td><b>95.9%</b></td><td>+22.7%p</td></tr><tr><td>감음 정밀도</td><td>40.0%</td><td><b>81.2%</b></td><td>+41.2%p</td></tr><tr><td>감음 재현율</td><td>91.7%</td><td>91.7%</td><td>유지</td></tr></tbody></table></div>
<hr/>
<h2>2. 실험 설정</h2>
<p><b>공통</b></p>
<ul>
<li>모델
<ul>
<li>ResNet18 (ImageNet 가중치)</li>
<li>흑백 1채널 ⇒ 3채널 복사</li>
<li><code>fc</code> 를 출력 1개로 교체</li>
</ul>
</li>
<li>입력: 64×64 흑백, 서버와 같은 전처리 (<code>crop_eye</code> ⇒ <code>prep_eye</code>)</li>
<li>학습
<ul>
<li>AdamW (weight decay 1e-4)</li>
<li>CosineAnnealing</li>
<li>batch 256</li>
<li>Colab T4</li>
</ul>
</li>
<li>증강 (train 만)
<ul>
<li>좌우 반전</li>
<li>회전 ±10°</li>
<li>크기 ±15%</li>
<li>위치 ±5%</li>
<li>감마 0.6~1.6
<ul>
<li>밝기 및 대비 대신 감마: <code>prep_eye</code> 가 사진마다 정규화해서 직선 변화는 효과가 사라짐</li>
</ul>
</li>
<li>흐림</li>
<li>잡음</li>
</ul>
</li>
<li>조기 종료: val 손실 기준, 가장 낮았던 에포크 가중치 저장</li>
</ul>
<p><b>데이터 나누기</b></p>
<ul>
<li>MRL: <b>사람 단위</b> 70 / 15 / 15 (Kaggle 기존 분할은 37명 전원이 train, val, test 에 섞여 있어 안 씀)</li>
<li>AI-Hub 173: <b>운전자 단위</b>, test = 실제 도로 운전자만</li>
<li>AI-Hub 감은 눈 약 8% ⇒ train 에서 감음과 뜸을 반반 뽑음</li>
</ul>
<p><b>비교 모델</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>run</th><th>데이터</th><th>시작 가중치</th><th>학습률</th><th>최대 에포크 / patience</th><th>멈춘 에포크</th><th>최고 에포크 (val 손실)</th></tr></thead><tbody><tr><td><code>b_mrl_lr3e-4_s0</code></td><td>MRL</td><td>ImageNet</td><td>3e-4</td><td>12 / 3</td><td>4</td><td><b>1</b> (0.0986)</td></tr><tr><td><code>b_ft_lr3e-5_s0</code></td><td>MRL ⇒ AI-Hub</td><td>MRL만</td><td>3e-5 (1/10)</td><td>5 / 2</td><td>5</td><td><b>4</b> (0.1475)</td></tr><tr><td><code>b_aihub-only_lr3e-4_s0</code></td><td>AI-Hub</td><td>ImageNet</td><td>3e-4</td><td>12 / 3</td><td>4</td><td><b>1</b> (0.1440)</td></tr><tr><td><code>b_mrl_lr3e-4_s1</code> / <code>s2</code></td><td>MRL</td><td>ImageNet</td><td>3e-4</td><td>12 / 3</td><td>4 / 5</td><td>1 / 2</td></tr></tbody></table></div>
<hr/>
<h2>3. 세 모델 비교 (같은 test 세트, 기준 0.5)</h2>
<p>세 모델 비교 표</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0b28f1a411a4821bbedc815731f0e6cd_1.png"/><figcaption class="n-cap">세 모델 비교 표</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th>모델</th><th>MRL test 정확도</th><th>AI-Hub 정확도</th><th>AI-Hub 균형 정확도</th><th>감음 재현율</th><th>뜸 재현율</th><th>감음 정밀도</th></tr></thead><tbody><tr><td>MRL만</td><td>95.9%</td><td>76.2%</td><td>82.5%</td><td>91.7%</td><td>73.2%</td><td>40.0%</td></tr><tr><td><b>미세조정</b></td><td><b>96.2%</b></td><td><b>95.2%</b></td><td><b>93.8%</b></td><td><b>91.7%</b></td><td><b>95.9%</b></td><td><b>81.2%</b></td></tr><tr><td>AI-Hub만</td><td>92.9%</td><td>95.0%</td><td>93.4%</td><td>91.1%</td><td>95.8%</td><td>80.8%</td></tr></tbody></table></div>
<ul>
<li>MRL만: 뜬 눈 4개 중 1개 이상을 ’감음’으로 오판 ⇒ 감음 정밀도 40% ⇒ 괜한 졸음 경고 多</li>
<li>MRL만은 기준값을 0.3~0.7 로 바꿔도 균형 정확도 77~84% ⇒ 기준값으로 해결 안 됨</li>
<li>미세조정: 감음 재현율 유지 + 뜬 눈 오판 크게 감소, MRL test 도 안 떨어짐</li>
<li>AI-Hub만: AI-Hub 는 비슷하지만 MRL test 92.9% 로 떨어짐 ⇒ <b>미세조정 채택</b></li>
</ul>
<hr/>
<h2>4. 에포크별 학습 곡선</h2>
<blockquote class="n-quote"><p>0-3 참고: 파란 선(MRL만)은 MRL val, 빨강(미세조정) 및 초록(AI-Hub만)은 AI-Hub val 기준</p></blockquote>
<p>세 모델 학습 곡선</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0b28f1a411a4821bbedc815731f0e6cd_2.png"/><figcaption class="n-cap">세 모델 학습 곡선</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th>에포크</th><th>val 손실 (MRL만 / 미세조정 / AI-Hub만)</th><th>train 손실 (MRL만 / 미세조정 / AI-Hub만)</th></tr></thead><tbody><tr><td>1</td><td><b>0.0986</b> / 0.1661 / <b>0.1440</b></td><td>0.0598 / 0.1796 / 0.1573</td></tr><tr><td>2</td><td>0.1129 / 0.1639 / 0.1629</td><td>0.0295 / 0.1325 / 0.1253</td></tr><tr><td>3</td><td>0.1407 / 0.1525 / 0.1766</td><td>0.0242 / 0.1189 / 0.1158</td></tr><tr><td>4</td><td>0.1305 / <b>0.1475</b> / 0.1779</td><td>0.0227 / 0.1103 / 0.1081</td></tr><tr><td>5</td><td>– / 0.1545 / –</td><td>– / 0.1065 / –</td></tr></tbody></table></div>
<p>(굵게 = 저장한 가중치)</p>
<ul>
<li>MRL만 및 AI-Hub만: <b>1 에포크가 최고</b> ⇒ 이후 train 손실만 내려가고 val 손실은 올라감 (과적합) ⇒ 조기 종료가 1 에포크 가중치 보존</li>
<li>미세조정: MRL 로 배운 상태 + 작은 학습률(1/10) ⇒ 4 에포크까지 val 손실 꾸준히 내려감</li>
<li>에포크당 시간: MRL 약 37초, AI-Hub 약 92~97초</li>
</ul>
<hr/>
<h2>5. 판정 기준값 (미세조정, AI-Hub test)</h2>
<p>기준값별 표</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0b28f1a411a4821bbedc815731f0e6cd_3.png"/><figcaption class="n-cap">기준값별 표</figcaption></figure>
<p>기준값별 그래프</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0b28f1a411a4821bbedc815731f0e6cd_4.png"/><figcaption class="n-cap">기준값별 그래프</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th>기준</th><th>감음 재현율</th><th>뜸 재현율</th><th>균형 정확도</th><th>감음 정밀도</th></tr></thead><tbody><tr><td>0.3</td><td>94.1%</td><td>93.9%</td><td>94.0%</td><td>75.0%</td></tr><tr><td><b>0.4 (채택)</b></td><td>93.2%</td><td>95.1%</td><td><b>94.1%</b></td><td>78.6%</td></tr><tr><td>0.5</td><td>91.7%</td><td>95.9%</td><td>93.8%</td><td>81.2%</td></tr><tr><td>0.6</td><td>89.9%</td><td>96.6%</td><td>93.2%</td><td>83.6%</td></tr><tr><td>0.7</td><td>87.9%</td><td>97.2%</td><td>92.5%</td><td>85.9%</td></tr></tbody></table></div>
<ul>
<li>졸음 놓침이 괜한 경고보다 위험 + 균형 정확도 최고 ⇒ <b>0.4</b> (팀 사진 KPI(1) 함께 확인 후 10/28 확정)</li>
<li>test 세트로 고른 값 ⇒ 다소 낙관적일 수 있음 (다음 548 학습부터는 val 로 고름, 7번)</li>
</ul>
<hr/>
<h2>6. 나눠 보기 (AI-Hub test 균형 정확도)</h2>
<p>나눠 보기 표</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0b28f1a411a4821bbedc815731f0e6cd_5.png"/><figcaption class="n-cap">나눠 보기 표</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>MRL만</th><th>미세조정</th><th>AI-Hub만</th></tr></thead><tbody><tr><td>버스 / 승용 / 택시</td><td>82.6 / 83.2 / 75.7%</td><td>93.1 / 95.2 / 89.8%</td><td>93.0 / 94.8 / 89.4%</td></tr><tr><td><b>트럭 (서비스 대상)</b></td><td>86.0%</td><td><b>96.5%</b></td><td>95.4%</td></tr><tr><td>안경 안 씀 / 씀</td><td>83.7 / 80.6%</td><td>95.3 / 91.3%</td><td>94.9 / 90.9%</td></tr><tr><td>마스크 안 씀 / 씀</td><td>82.5 / 82.3%</td><td>94.1 / 93.2%</td><td>93.6 / 93.1%</td></tr><tr><td>남 / 여</td><td>82.3 / 83.9%</td><td>93.5 / 97.9%</td><td>93.1 / 97.7%</td></tr><tr><td>20 / 30 / 40 / 50 / 60 / 70대</td><td>68.4 / 81.0 / 84.4 / 82.2 / 83.8 / 78.2%</td><td>94.7 / 93.4 / 95.0 / 93.4 / 93.0 / 87.5%</td><td>95.0 / 93.0 / 94.1 / 92.9 / 93.4 / 90.0%</td></tr></tbody></table></div>
<ul>
<li>트럭 운전자 96.5% 로 가장 높음</li>
<li>마스크 영향 거의 없음 (약 1%p, 얼굴을 찾은 경우)</li>
<li>안경이 가장 어려움 (약 4%p 낮음, 렌즈 반사)</li>
<li>70대는 인원이 적어 수치가 흔들릴 수 있음</li>
</ul>
<hr/>
<h2>7. 시드 비교 — MRL만, 시드만 바꿔 다시 학습 (10/29)</h2>
<p>시드 비교 학습 곡선</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0b28f1a411a4821bbedc815731f0e6cd_6.png"/><figcaption class="n-cap">시드 비교 학습 곡선</figcaption></figure>
<p>시드 비교 AI-Hub 결과</p>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/0b28f1a411a4821bbedc815731f0e6cd_7.png"/><figcaption class="n-cap">시드 비교 AI-Hub 결과</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th>run</th><th>MRL test</th><th>최고 에포크 (val 손실)</th><th>AI-Hub 균형 정확도</th><th>감음 재현율</th><th>뜸 재현율</th><th>감음 정밀도</th></tr></thead><tbody><tr><td><code>b_mrl_lr3e-4_s0</code></td><td>95.9%</td><td>1 (0.0986)</td><td>82.5%</td><td><b>91.7%</b></td><td>73.2%</td><td>40.0%</td></tr><tr><td><code>b_mrl_lr3e-4_s1</code></td><td>96.9%</td><td>1 (0.0909)</td><td>83.9%</td><td>80.3%</td><td>87.5%</td><td>55.5%</td></tr><tr><td><code>b_mrl_lr3e-4_s2</code></td><td><b>97.1%</b></td><td>2 (0.0879)</td><td>84.2%</td><td><b>79.3%</b></td><td>89.1%</td><td>58.6%</td></tr><tr><td>(참고) 10/27 다른 런타임 재학습</td><td>96.9%</td><td>–</td><td>80.2%</td><td>66.5%</td><td>94.0%</td><td>–</td></tr><tr><td><b>미세조정</b> <code>b_ft_lr3e-5_s0</code></td><td>96.2%</td><td>4 (0.1475)</td><td><b>93.8%</b></td><td>91.7%</td><td>95.9%</td><td>81.2%</td></tr></tbody></table></div>
<ul>
<li>MRL val 곡선 3개는 거의 겹침 (96~97%) ⇒ <b>공개 데이터 안에서는 시드 차이가 안 보임</b></li>
<li>한국인 운전자에서는 감음 재현율 66.5~91.7%, 뜸 재현율 73.2~94.0% ⇒ <b>졸음 놓침 ↔︎ 괜한 경고, 틀리는 방향이 매번 다름</b></li>
<li>MRL test 최고(s2, 97.1%)가 감은 눈을 거의 가장 많이 놓침 ⇒ <b>공개 데이터 test 점수로 모델을 고르면 안 됨</b></li>
<li>시드를 골라도 균형 정확도 80~84% ⇒ 미세조정 93.8% 에 못 미침 ⇒ 원인은 운이 아니라 <b>데이터 차이</b></li>
<li>s0 은 증강 난수를 시드에 고정하기 전 코드, s1, s2 는 고정 후 ⇒ ’재학습마다 흔들리는 정도’로 해석</li>
<li>미세조정은 시드 0 하나만 학습 ⇒ 미세조정의 시드별 흔들림은 아직 안 잼</li>
</ul>
<hr/>
<h2>8. AI-Hub 548 컬러 사진 시험 — <code>b_eval548_g1</code> (11/02)</h2>
<ul>
<li>왜: 지금 모델은 적외선(MRL 및 AI-Hub 173)으로만 학습 ⇒ 폰 같은 컬러 카메라에서 맞는지 확인</li>
<li>데이터: AI-Hub 548 Validation G1
<ul>
<li>한국인 65명</li>
<li>웹캠 컬러 얼굴 사진 4,233장 (감음 및 반쯤 감음 전부 + 사람 및 거리마다 뜬 눈 25장)</li>
</ul>
</li>
<li>판정: 서버 <code>face_service</code> 그대로
<ul>
<li>CNN 0.4</li>
<li>EAR 0.23</li>
<li>취소는 둘 다 ’확실히 뜸’일 때만</li>
</ul>
</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>라벨</th><th>사진</th><th>감음으로 판정</th><th>서버가 경고 취소</th></tr></thead><tbody><tr><td>뜸</td><td>3,250</td><td>0.1%</td><td>96.2%</td></tr><tr><td>반쯤 감음</td><td>478</td><td>9.0%</td><td>66.3%</td></tr><tr><td>감음</td><td>505</td><td>59.5%</td><td>10.6%</td></tr></tbody></table></div>
<ul>
<li>뜬 눈은 거의 완벽 (괜한 경고 0.1%) / 감은 눈은 CNN 이 59.5% 만 감음 ⇒ 균형 정확도 79.7%</li>
<li>거리, 안경, 보는 방향별 차이 작음 ⇒ 컬러 사진 전반에서 감은 눈을 덜 확신</li>
<li>기준값을 0.1 로 낮추면 90.9% (뜬 눈 오판 0.8%) ⇒ 순서는 맞게 매기는데 확신이 낮음</li>
<li>실제 앱에서는: 진짜 감은 눈을 서버가 취소하는 건 10.6% (CNN과 EAR 둘 다 확인하는 규칙 덕분)</li>
<li>548 은 사진 단위로 나뉘어 Validation 65명이 Training 에 전원 있음 ⇒ 추가 학습 때는 이 사람들을 빼고, 기준값은 val 로 고름</li>
</ul>
<hr/>
<h2>9. 서버 적용 (10/28)</h2>
<ul>
<li>모델: <code>eye_cnn_aihub.pt</code></li>
<li>기준값
<ul>
<li>감음 기준 <code>CNN_CLOSED_PROB</code> 0.4</li>
<li><code>EAR_THRESHOLD</code> 0.23</li>
</ul>
</li>
<li>규칙: CNN과 EAR <b>둘 다 ’확실히 뜸’일 때만 경고 취소</b>, 하나라도 감음 / 애매하면 경고 유지
<ul>
<li>이유
<ul>
<li>졸음 놓침이 괜한 경고보다 위험</li>
<li>3, 7번처럼 CNN 단독은 데이터가 바뀌면 틀리는 방향까지 바뀜 ⇒ 원리가 다른 EAR 로 보완</li>
</ul>
</li>
</ul>
</li>
<li>확인: 팀 사진 및 영상 프레임 458장 ⇒ 노트북 계산 = 서버 결과 <b>458/458 일치</b> (모델 및 전처리 동일)</li>
</ul>
<hr/>
<h2>10. 한계</h2>
<ul>
<li>적외선 ⇒ 폰 컬러 카메라 차이: 8번에서 확인, 548 로 추가 학습 예정</li>
<li>얼굴을 못 찾은 사진(마스크, 고개 돌림)은 학습 및 평가에서 빠짐 (서버도 CNN 까지 안 감)</li>
<li>기준값 0.4 는 test 로 고름 ⇒ 다소 낙관적일 수 있음</li>
<li>미세조정 시드별 흔들림 미측정, 시드 비교 s0 조건 차이</li>
<li>출처
<ul>
<li>MRL Eye Dataset (Kaggle <code>akashshingha850/mrl-eye-dataset</code>)</li>
<li>AI-Hub 「졸음운전 예방을 위한 운전자 상태 정보 영상」, 「안구 움직임 영상 데이터」 (한국지능정보사회진흥원)</li>
<li>AI-Hub 원본 및 자른 눈 사진은 재배포하지 않음 (W&amp;B 및 이 문서에 사진 없음)</li>
</ul>
</li>
</ul>
