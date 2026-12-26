---
id: 7a68f1a411a4822eb4de0112361f9fb3
제목: CNN 모델 전체 비교(11.07)
아이콘: 📊
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1740
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>결과 요약</h3>
<ul>
<li>현재 서버: <code>eye_cnn_548.pt</code> + 기준 0.4 (CNN과 EAR 모두 확실히 뜸일 때만 취소)</li>
<li><b>효과가 명확했던 실험</b>
<ul>
<li>1️⃣ 한국인 데이터 미세조정</li>
<li>2️⃣ 548 컬러 추가 학습</li>
<li>3️⃣ 반쯤 감은 눈을 [감음 쪽]으로 학습 (13번, 시드 0)</li>
</ul>
</li>
<li>정규화, vscale, 개인 기준, 해상도, 비율, 앙상블, 다른 구조는 효과 없음</li>
<li><b>11/07 최종 시험</b>: 최종 후보 <code>eye_cnn13_half1_s0</code> (반쯤 감은 눈을 감음으로 학습, 0.48)는 반쯤 취소를 크게 줄였으나 오경보가 함께 증가해 <span style="color:#d44c47;"><b>탈락</b></span> ⇒ <b><code>eye_cnn_548</code></b><b> + 0.4 유지, 추가 학습 없음</b> ([시드 1 재확인 ⇒ 최종 시험] 참고)</li>
<li>강사님 보고 시기는 박은비 결정</li>
</ul></div></div>
<ul>
<li><b>담당</b>: 장수연</li>
<li><b>노트북</b>: <code>notebooks/eye_cnn.ipynb</code> (1 ~ 13번), <code>notebooks/eye_personal.ipynb</code></li>
<li><b>PC 도구</b>: <code>notebooks/aihub548.py</code></li>
<li><b>최종 시험 규칙</b>: <code>notebooks/new_test_rules.md</code></li>
<li>기준값은 사진 1장 평가로 정한 값 (서버는 의심 1건에 사진 최대 3장 다수결 예정, 박은비 11/04)</li>
<li><b>이전 정리</b>: CNN 학습 기록 1 ~ 4 (W&amp;B), CNN 모델 전체 비교 11-04 및 11-05 ⇒ 이 페이지는 해당 내용을 처음부터 다시 통합한 문서</li>
</ul>
<hr/>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>서버에서 CNN의 역할</h3>
<pre class="mermaid">flowchart LR
    A["휴대폰 ML Kit&lt;br/&gt;눈 감김 의심"] --&gt; B["사진 서버 전송"]
    B --&gt; C["MediaPipe&lt;br/&gt;눈 특징점"]
    C --&gt; D["crop_eye&lt;br/&gt;(김세호)"]
    D --&gt; E["prep_eye (장수연)&lt;br/&gt;흑백 64×64 및 정규화"]
    E --&gt; F["CNN 감음 확률&lt;br/&gt;+ EAR"]
    F --&gt; G{"판정"}
    G --&gt;|"CNN ≥ t"| H["감음 및 경고"]
    G --&gt;|"CNN &lt; t − 0.1&lt;br/&gt;그리고 EAR ≥ 개인 기준 + 0.03"| I["취소"]

    classDef app fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    classDef server fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef ok fill:#dcfce7,stroke:#16a34a,color:#14532d
    class A,B app
    class C,D,E,F,G server
    class H warn
    class I ok</pre>
<ul>
<li><b>판정</b> (<code>face_service._normalize</code>)
<ul>
<li>감음 = CNN ≥ t</li>
<li><b>취소 = CNN &lt; t − 0.1 그리고 EAR ≥ 개인 EAR 기준 + 0.03</b> (둘 다 확실히 뜸일 때만)</li>
<li>10/28 팀 결정, 졸음 누락이 불필요한 경고보다 위험</li>
</ul>
</li>
<li><b>현재 값</b>
<ul>
<li><code>eye_cnn_548.pt</code></li>
<li><code>CNN_CLOSED_PROB</code> 0.4</li>
<li><code>EAR_THRESHOLD</code> 0.23 (개인 기준 EAR = 운행 전 사진 5장 중앙값 × 0.7, 0.15 ~ 0.25)</li>
</ul>
</li>
<li><b>지표 정의</b>
<ul>
<li><b>오경보</b> = 뜬 눈인데 서버가 취소하지 못함 (앱에 경고 발생)</li>
<li><b>감은 눈 취소</b> = 실제 졸음을 제거 (가장 위험)</li>
<li><b>반쯤 감은 사진 취소</b> = 목표는 [휴대폰이 의심해 서버로 온 반쯤 감은 사진은 취소하지 않는 것] (박은비 11/05 문구, 감은 눈과 별도 보고)</li>
</ul>
</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>데이터</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>데이터</b></th><th><b>대상 및 카메라</b></th><th><b>사용처</b></th></tr></thead><tbody><tr><th><b>MRL Eye (Kaggle)</b></th><td>외국인 37명, 적외선 눈 사진 84,898장</td><td>초기 학습 (인물 단위 70 / 15 / 15)</td></tr><tr><th><b>AI-Hub 173 「졸음운전 예방 운전자 상태」</b></th><td>한국인 실제 운전자, 적외선 (열림 / 닫힘만)</td><td>미세조정 (실제도로 Training + Validation 통제 27명), test = 실제도로 운전자</td></tr><tr><th><b>AI-Hub 548 「안구 움직임」</b></th><td>한국인 웹캠 컬러, 뜸 / 반쯤 / 감음 라벨</td><td>추가 학습 763명 (train 648 / val 115), Validation 151명 = 측정 (1회, 12번에서 사용)</td></tr><tr><th><b>팀 사진 (5명)</b></th><td>휴대폰 카메라, 의도적 뜸 / 반쯤 / 감음 + 조건 (고개, 마스크, 선글라스)</td><td>평가 전용 (학습 미사용, 10/27 팀 결정), 시연 및 안전 확인</td></tr><tr><th><b>AI-Hub 71421 「디스플레이 중심 안구」</b></th><td>한국인 컬러 (스마트폰, 차량 LCD), 반쯤 라벨 없음</td><td>  • Validation 13명 중 사진을 추출한 <b>6명</b> (뜸 795, 감음 261) = 외부 시험 (11/03, 11/04 사용)<br/>  • Training <b>47명</b> (뜬 눈 47명, 감은 눈 45명, 두 라벨 모두 있는 인물 45명) = 새 시험지 N2</td></tr><tr><th><b>CEW</b></th><td>외국인 저해상도 컬러</td><td>참고용 (11/03 판단에서 제외)</td></tr><tr><th><b>548 </b><b><code>TS_G1_2</code></b><b> 및 173 통제환경 Training</b></th><td>처음 사용하는 인물</td><td>새 시험지 N3 (255명), N1 (216명, 참고)</td></tr></tbody></table></div>
<ul>
<li>AI-Hub 원본 및 추출한 눈은 PC와 본인 드라이브에만 보관 (재배포 금지), W&amp;B와 노션에는 수치만</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>날짜별 진행</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>날짜</b></th><th><b>작업</b></th><th><b>결과 및 결정</b></th></tr></thead><tbody><tr><th><b>10/13 ~ 15</b></th><td>MRL 데이터 확인, ResNet18 학습 (1, 2번)</td><td>MRL test 95.9%</td></tr><tr><th><b>10/27</b></th><td>강사님 피드백 (MRL = 외국인, 적외선) ⇒ AI-Hub 173 재평가 및 미세조정 (3번)</td><td>173 test 균형 82.5% ⇒ <b>93.8%</b></td></tr><tr><th><b>10/28</b></th><td>팀 회의, CNN 채택</td><td><code>eye_cnn_aihub.pt</code>, 0.4, CNN과 EAR 모두 확실히 뜸일 때만 취소, 팀 사진 458/458 서버 일치</td></tr><tr><th><b>10/29</b></th><td>W&amp;B 기록 (run 6개, 시드 비교)</td><td>시드마다 오판 방향이 다름 ⇒ 공개 데이터 test로 모델 선택 불가</td></tr><tr><th><b>11/02</b></th><td>휴대폰 컬러 사진 취약성 확인 (548 Validation G1 65명)</td><td>균형 79.7% (감은 눈 감음 판정 59.5%) ⇒ 추가 학습 대상</td></tr><tr><th><b>11/03</b></th><td>548 눈 추출, 추가 학습 (7번), 증강 / 구조 / 앙상블 (8, 9번), 외부 시험 (10번)</td><td>151명 83.1% ⇒ <b>99.4%</b> ⇒ 서버 <code>eye_cnn_548.pt</code> 교체, 적외선용 <code>eye_cnn_aihub.pt</code> 보관</td></tr><tr><th><b>11/04</b></th><td>중간 점검 1, 2 (기준값 곡선, 조건별 표, CEW 원인, vscale 12번)</td><td>박은비 확정 규칙 12개, 548 763명으로 재추출</td></tr><tr><th><b>11/05 새벽</b></th><td>12번 시드 재확인 및 151명 1회</td><td>vscale 우위 151명에서 재현 실패 (개선은 t 효과)</td></tr><tr><th><b>11/05</b></th><td>11번 정규화 × 5-fold, 개인 기준, 13번, 새 시험지 규칙</td><td>정규화 및 개인 기준 효과 없음, <b>반쯤 학습 효과 있음 (잠정)</b></td></tr><tr><th><b>11/05 밤 ~ 06</b></th><td>N1 판정, N3 수령, 13-5 시도</td><td>N3 255명 확정, 13-5는 Colab GPU 한도로 대기</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>모델 계보</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델</b></th><th><b>학습</b></th><th><b>상태</b></th></tr></thead><tbody><tr><th><b><code>eye_cnn.pt</code></b></th><td>MRL (ImageNet 시작)</td><td>최초 모델, 미사용</td></tr><tr><th><b><code>eye_cnn_aihub.pt</code></b></th><td>MRL ⇒ 173 미세조정</td><td>10/28 ~ 11/02 서버, 적외선 카메라용 보관</td></tr><tr><th><b><code>eye_cnn_548.pt</code></b></th><td>MRL ⇒ 173 ⇒ 548 G1 324명</td><td><b>현재 서버 (0.4)</b></td></tr><tr><th><b><code>eye_cnn8_*</code></b> (resnet18, effb0, mnv3, ens3, resnet18_ir)</th><td>548 + 상황 증강 / 구조 / 적외선 30% 혼합</td><td>미채택 (11/03)</td></tr><tr><th><b><code>eye_cnn12_*</code></b> (k100_100 기준 + vscale 4개, 시드 0, 1)</th><td>MRL (vscale) ⇒ 173 ⇒ 548 763명</td><td>규칙상 k085_100 (0.11)이었으나 151명 재현 실패, 서버 미교체</td></tr><tr><th><b><code>eye_cnn13_*</code></b> (half1, half05, focal, cw65, res96, 시드 0)</th><td>12번 기준 173 단계 ⇒ 548 단계만 변경 (res96만 처음부터)</td><td>잠정 half1, focal ⇒ 시드 1 대기</td></tr><tr><th><b><code>eye_personal_*</code></b> (none, open, open_closed)</th><td>본인 눈 기준 사진과 비교</td><td>효과 없음</td></tr></tbody></table></div>
<ul>
<li><b>공통</b>
<ul>
<li>ResNet18, 흑백 64×64 (res96만 96)</li>
<li>출력 1개 = 감음 확률</li>
<li>증강은 train만</li>
<li>val 손실로 조기 종료</li>
<li>감음 / 뜸 균등 추출 (173, 548 단계)</li>
</ul>
</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>단계별 핵심 결과: 11/02 ~ 11/05</h3>
<h4>1️⃣ 공개 데이터 점수 ≠ 실제 운전자 (10/27 ~ 29)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델</b></th><th><b>MRL test</b></th><th><b>173 test 균형</b></th><th><b>뜸 재현율</b></th><th><b>감음 정밀도</b></th></tr></thead><tbody><tr><th><b>MRL 단독</b></th><td>95.9%</td><td>82.5%</td><td>73.2%</td><td>40.0%</td></tr><tr><th><b>미세조정 (채택)</b></th><td>96.2%</td><td><b>93.8%</b></td><td><b>95.9%</b></td><td><b>81.2%</b></td></tr><tr><th><b>173 단독</b></th><td>92.9%</td><td>93.4%</td><td>95.8%</td><td>80.8%</td></tr></tbody></table></div>
<ul>
<li>시드 0, 1, 2: MRL test 96 ~ 97%로 유사하나 173에서 감음 재현율 66 ~ 92%, 뜸 73 ~ 94% ⇒ 오판 방향이 매번 다름 ⇒ 공개 데이터 test로 선정 불가</li>
<li><b>세부 (미세조정)</b>
<ul>
<li>트럭 96.5%</li>
<li>안경 착용 91.3% (반사)</li>
<li>마스크 영향 작음</li>
</ul>
</li>
</ul>
<h4>2️⃣ 휴대폰 컬러 사진 ⇒ 548 추가 학습 (11/02 ~ 03)</h4>
<ul>
<li><code>eye_cnn_aihub</code>는 컬러 감은 눈을 59 ~ 66%만 감음으로 판정 (적외선으로만 학습)</li>
<li>548 추가 학습
<ul>
<li>151명 균형 83.1% ⇒ <b>99.4%</b></li>
<li>팀 사진 반쯤 ⇒ 감음 50 ⇒ 78 / 109</li>
<li>대신 173 (적외선) 94.1 ⇒ 83.0%</li>
<li>박은비 결정 [카메라에 맞는 모델] (휴대폰 = <code>eye_cnn_548</code>, 적외선 = <code>eye_cnn_aihub</code> 보관)</li>
</ul>
</li>
<li><b>8, 9번</b> (상황 증강, effb0, mnv3, 앙상블, TTA, 적외선 30% 혼합)
<ul>
<li>151명 및 팀 사진에서 유사 ⇒ 71421 1회 (규칙 사전 결정)</li>
<li><code>eye_cnn_548</code> CNN 뜬 눈 오판 5.4% vs <code>resnet18_ir</code> 21.1% ⇒ <b><code>eye_cnn_548</code></b><b> 유지</b></li>
</ul>
</li>
<li><b>CEW (외국인)</b>
<ul>
<li>548 67.9% vs aihub 86.8% ⇒ 주 사용자가 한국인이라 판단에서 제외</li>
<li>원인 확인 (11/04)
<ul>
<li>얼굴 검출은 원인 아님</li>
<li>해상도 약 4%p</li>
<li>EAR 단독도 CEW 20.6% ⇒ 사진 자체 차이</li>
</ul>
</li>
</ul>
</li>
<li><b>박은비 제안 CNN 개인 기준</b> (팀 사진 5명): 효과 없음 ⇒ 0.4 고정</li>
</ul>
<h4>3️⃣ 중간 점검 (11/04): 151명, 서버 규칙, 기준 0.4</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델</b></th><th><b>뜬 눈 오경보</b></th><th><b>반쯤 취소</b></th><th><b>감은 눈 취소</b></th></tr></thead><tbody><tr><th><b><code>eye_cnn_aihub</code></b><b> (이전)</b></th><td>2.8%</td><td>61.5%</td><td>9.2%</td></tr><tr><th><b><code>eye_cnn_548</code></b><b> (현재)</b></th><td>3.2%</td><td><b>43.6%</b></td><td><b>0.0%</b></td></tr></tbody></table></div>
<ul>
<li><b>조건 사진 (팀, </b><b><code>eye_cnn_548</code></b><b>)</b>
<ul>
<li>감은 눈 취소 전부 0</li>
<li>고개 숙임 오경보 <b>10/10</b> (CNN과 EAR 모두 실패)</li>
<li>선글라스 6/10</li>
<li>마스크 4/19</li>
<li>고개 돌림 0/20</li>
<li>선글라스 뜬 눈은 휴대폰이 의심하지 않음 (김세호 0/10)</li>
</ul>
</li>
<li>71421 오경보 40 ~ 50%는 모델과 무관하게 EAR 측 원인 (화면을 내려다보는 각도)</li>
</ul>
<h4>4️⃣ 12번 vscale (세로 압축, 11/04 ~ 05)</h4>
<ul>
<li>설정 5개 (k100_100 기준, k085_100, k075_100, k075_090, k080_080) × MRL ⇒ 173 ⇒ 548 763명</li>
<li><b>115명 선정</b> (t 0.11 ~): 반쯤 취소 시드 평균 k085_100 29.6% vs 기준 32.7% ⇒ 규칙상 채택 (t 0.11)</li>
<li><b>151명 1회</b>
<ul>
<li>최종 5.1%, 0, 34.9%</li>
<li>기준 4.5%, 0, 33.6%</li>
<li><code>eye_cnn_548</code> 3.2%, 0, 43.6%</li>
<li><b>vscale 우위 재현 실패, 오경보 3% 초과, 반쯤 감소는 t를 0.11로 낮춘 효과</b> ⇒ 서버 미교체</li>
</ul>
</li>
</ul>
<h4>5️⃣ 11번 정규화 × 인물 단위 5-fold (11/05)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>정규화</b></th><th><b>173</b></th><th><b>548</b></th><th><b>MRL</b></th><th><b>가장 어려운 데이터</b></th></tr></thead><tbody><tr><th><b>z (현재)</b></th><td><b>0.942 ± 0.007</b></td><td>0.987 ± 0.008</td><td>0.977 ± 0.011</td><td><b>0.9422</b></td></tr><tr><th><b>clahe</b></th><td>0.940 ± 0.009</td><td>0.987 ± 0.009</td><td>0.978 ± 0.008</td><td>0.9398</td></tr><tr><th><b>hist</b></th><td>0.938 ± 0.007</td><td>0.985 ± 0.009</td><td>0.976 ± 0.011</td><td>0.9383</td></tr><tr><th><b>clahe_res</b></th><td>0.936 ± 0.007</td><td>0.986 ± 0.008</td><td>0.972 ± 0.014</td><td>0.9364</td></tr></tbody></table></div>
<ul>
<li><b>판정: z 유지</b> (다른 정규화는 같은 fold 간 비교에서도 일관되게 낮음), fold 간 표준편차 0.007 ~ 0.011 ⇒ 1%p 이내 차이는 편차 수준</li>
</ul>
<h4>6️⃣ 개인 기준 (운행 전 본인 눈 사진, 11/05)</h4>
<ul>
<li><b>수치 시뮬레이션</b> (115명, 측정 추첨 시드 5개, <code>personal_baseline_sim.py</code>): 뜬 눈만 / 뜬 눈 + 감은 눈 2점 모두 같은 오경보에서 0.5 ~ 2%p, EAR 혼합 시 더 나쁨</li>
<li><b>사진 비교 모델</b> (<code>eye_personal.ipynb</code>, 83명): 오경보 3%에서 반쯤 누락
<ul>
<li>none 21.8%</li>
<li>open 18.9%</li>
<li>open_closed 24.1% ⇒ <b>효과 없음</b></li>
</ul>
</li>
<li>서버 개인 EAR은 부작용이 없어 유지 (115명 중 53명이 상한 0.25)</li>
</ul>
<h4>7️⃣ 13번: 미시도 방법 검증 (11/05, 시드 0)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>설정</b></th><th><b>t (0.20 ~)</b></th><th><b>오경보</b></th><th><b>감은 눈 취소</b></th><th><b>반쯤 취소</b></th><th><b>같은 오경보 2%에서 반쯤</b></th></tr></thead><tbody><tr><th><b>half1 (반쯤 = 1)</b></th><td>0.48</td><td>2.9%</td><td>0</td><td><b>24.3%</b></td><td>26.5%</td></tr><tr><th><b>focal</b></th><td>0.20</td><td>2.8%</td><td>0</td><td><b>24.7%</b></td><td>30.2%</td></tr><tr><th><b>half05 (반쯤 = 0.5)</b></th><td>0.26</td><td>2.9%</td><td>0</td><td>25.4%</td><td>27.4%</td></tr><tr><th><b>기준 k100_100</b></th><td>0.20</td><td>1.3%</td><td>0</td><td>35.4%</td><td>32.9%</td></tr><tr><th><b>cw65 (감음 65%)</b></th><td>0.20</td><td>1.3%</td><td>0</td><td>36.9%</td><td>32.0%</td></tr><tr><th><b>res96 (입력 96)</b></th><td>0.20</td><td>1.2%</td><td>0</td><td>39.2%</td><td>33.1%</td></tr><tr><th><b>(참고) </b><b><code>eye_cnn_548</code></b></th><td>—</td><td>—</td><td>—</td><td>—</td><td>33.1%</td></tr></tbody></table></div>
<ul>
<li><b>반쯤 감은 눈을 학습에 포함한 설정이 같은 오경보 (2 ~ 3%)에서도 5 ~ 7%p 낮음</b> ⇒ 12번 vscale (1 ~ 3%p)보다 큰 효과, 오경보 1%에서는 차이 거의 없음</li>
<li><b>주의</b>
<ul>
<li>half1은 적외선 성능 (MRL test 65.7%, 173 81.2%) 큰 폭 하락</li>
<li>기준, cw65, res96은 t 하한에서 오경보 여유를 모두 활용하지 못함</li>
</ul>
</li>
<li><b>다음 단계</b>: 시드 1 재확인 (half1, focal) ⇒ 최종 후보 1개</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>시드 1 재확인 ⇒ 최종 후보 ⇒ 최종 시험 (11/07)</h3>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>결정 (박은비 11/07)</b>: 최종 후보 <code>eye_cnn13_half1_s0</code> (반쯤 감은 눈을 [감음]으로 학습, 기준 0.48)는 N3 및 N2 오경보 기준 초과로 <b>탈락</b> ⇒ 서버는 규칙대로 <code>eye_cnn_548</code> (컬러로 추가 학습한 현재 서버 모델) + 0.4 <b>유지</b>, 추가 학습 없음, N3 및 N2는 이번에 사용했으므로 다른 모델 판단에 재사용하지 않음</p></div></div>
<h4>1️⃣ 시드 1 재확인</h4>
<ul>
<li>AI-Hub 548 Training 중 선정용 115명 (한국인, 웹캠 컬러, 학습 미사용), 얼굴을 찾은 사진 기준 뜸 5,581, 감음 604, 반쯤 635장</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델 (특징)</b></th><th><b>시드 0: t, 오경보, 반쯤 취소</b></th><th><b>시드 1: t, 오경보, 반쯤 취소</b></th><th><b>감은 눈 취소 (s0 / s1)</b></th><th><b>결과</b></th></tr></thead><tbody><tr><th><b><code>eye_cnn13_half1</code></b> (반쯤 감은 눈을 감음으로 학습)</th><td>0.48, 161/5,581, 154/635 (24.3%)</td><td>0.46, 167/5,581, 151/635 (23.8%)</td><td>0/604, 0/604</td><td><b>채택 (시드 평균 24.0%)</b></td></tr><tr><th><b><code>eye_cnn13_focal</code></b> (판별이 어려운 눈에 학습 비중)</th><td>0.20, 159/5,581, 157/635 (24.7%)</td><td>0.20, 160/5,581, 160/635 (25.2%)</td><td>0/604, 0/604</td><td>후보 (25.0%)</td></tr><tr><th><b><code>eye_cnn12_k100_100</code></b> (세로 압축 없는 기준 모델)</th><td>0.20, 75/5,581, 225/635 (35.4%)</td><td>0.20, 63/5,581, 256/635 (40.3%)</td><td>0/604, <b>1/604</b></td><td>탈락 (시드 1 감은 눈 취소)</td></tr></tbody></table></div>
<ul>
<li><b>시드 1 학습</b>: Colab T4 11/07 (W&amp;B <code>b_v13_half1_s1</code>, <code>b_v13_focal_s1</code>), 서버 반영 파일은 규칙대로 시드 0 (<code>eye_cnn13_half1_s0</code> + 0.48)</li>
</ul>
<h4>2️⃣ 최종 시험</h4>
<ul>
<li>같은 사진을 <code>eye_cnn_548</code> + 0.4 (현재 서버)와 <code>eye_cnn13_half1_s0</code> + 0.48 (후보)로 판정, 건수 = 해당 / 판정된 사진 (판정 불가 = 얼굴 미검출)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>시험지 (특징)</b></th><th><b>뜬 눈 오경보</b></th><th><b>감은 눈 취소</b></th><th><b>반쯤 감은 사진 취소</b></th><th><b>판정 불가 (뜸 / 감음 / 반쯤)</b></th><th><b>판정</b></th></tr></thead><tbody><tr><th><b>N3</b> AI-Hub 548 <code>TS_G1_2</code> G1 255명 (한국인, 웹캠 컬러, 처음 사용하는 인물)</th><td>417/12,388 (3.4%) ⇒ 774/12,388 (6.2%), <b>+2.9%p</b> (95% +2.2 ~ +3.6%p)</td><td><b>5/1,530 ⇒ 1/1,530</b> (−0.3%p, 95% −0.5 ~ −0.1%p)</td><td>920/1,934 (47.6%) ⇒ 642/1,934 (33.2%), <b>−14.4%p (95% −24.1 ~ −7.6%p)</b></td><td>322 / 90 / 91 (두 모델 동일)</td><td>X (오경보 +1%p 초과)</td></tr><tr><th><b>N2</b> AI-Hub 71421 Training 47명 (화면을 내려다보는 영상, 뜬 눈 47명, 감은 눈 45명)</th><td>605/2,078 (29.1%) ⇒ 780/2,078 (37.5%), <b>+8.4%p</b> (95% +5.1 ~ +12.2%p)</td><td>0/1,109 ⇒ 0/1,109</td><td>라벨 없음</td><td>1 / 0 / —</td><td>X (오경보 +1%p 초과)</td></tr><tr><th><b>N1</b> AI-Hub 173 통제환경 (한국인, 적외선 카메라, 졸음 재현, 참고용)</th><td>34,144/56,640 (60.3%) ⇒ 37,321/56,640 (65.9%), +5.6%p (95% +5.0 ~ +6.2%p)</td><td>34/14,401 ⇒ 6/14,401 (−0.2%p)</td><td>라벨 없음</td><td>17,683 / 9,976 / — (216명)</td><td>참고 (채택 판단 미사용)</td></tr></tbody></table></div>
<ul>
<li><b>N2 인물별</b>: 대부분 0 ~ 5장 증가했으나 일부 인물에서 큰 폭 증가 (71421_091 6 ⇒ 31/50, 71421_118 6 ⇒ 35/50)</li>
<li>N3 감은 눈 취소는 <b>현재 서버도 5장</b> 존재 (0건 아님)</li>
</ul>
<h4>3️⃣ 오경보를 동일하게 맞춘 비교 (보고용 곡선, 기준값 재선정 없음)</h4>
<ul>
<li>N3 같은 사진, t 0.05 ~ 0.95</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/7a68f1a411a4822eb4de0112361f9fb3_1.png"/><figcaption class="n-cap">N3 AI-Hub 548 TS_G1_2 255명 — 왼쪽 반쯤 감은 사진 취소, 오른쪽 감은 눈 취소 (x = 뜬 눈 오경보, 아래일수록 좋음). 동그라미 = 각자 기준값 (0.4 / 0.48)</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>오경보 (이하)</b></th><th><b><code>eye_cnn_548</code></b><b> 반쯤 취소 (t)</b></th><th><b><code>eye_cnn13_half1_s0</code></b><b> 반쯤 취소 (t)</b></th><th><b>차이</b></th></tr></thead><tbody><tr><th><b>3%</b></th><td>51.0% (0.53)</td><td>49.3% (0.86)</td><td>−1.7%p</td></tr><tr><th><b>4%</b></th><td>44.2% (0.29)</td><td>42.5% (0.62)</td><td>−1.7%p</td></tr><tr><th><b>5%</b></th><td>39.6% (0.18)</td><td>37.4% (0.55)</td><td>−2.2%p</td></tr><tr><th><b>6%</b></th><td>37.2% (0.14)</td><td>33.6% (0.49)</td><td>−3.6%p</td></tr></tbody></table></div>
<ul>
<li><b>같은 오경보에서 half1이 1.7 ~ 3.6%p 우수</b> ⇒ N3의 −14.4%p 대부분은 뜬 눈도 감음 쪽으로 판정한 효과 (곡선 위 이동), 115명 선정 시의 5 ~ 7%p보다 작음</li>
<li>오경보는 2.5% 아래로 내려가지 않음 (서버 규칙의 EAR 조건 때문)</li>
</ul>
<h4>4️⃣ 팀 사진 안전 확인 (팀원 5명, 시연 휴대폰, 의도적 연기, 선정 미사용)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>묶음</b></th><th><b>뜬 눈 오경보 548 ⇒ half1</b></th><th><b>감은 눈 취소</b></th><th><b>반쯤 감은 사진 취소 548 ⇒ half1</b></th><th><b>판정 불가</b></th></tr></thead><tbody><tr><th><b>밝은 곳</b></th><td>0/80 ⇒ 0/80</td><td>0/79 ⇒ 0/79</td><td>12/54 ⇒ 7/54</td><td>0</td></tr><tr><th><b>어두운 곳</b></th><td>1/80 ⇒ 3/80</td><td>0/80 ⇒ 0/80</td><td>13/55 ⇒ 6/55</td><td>0</td></tr><tr><th><b>고개 돌림</b></th><td>0/20 ⇒ 1/20</td><td>—</td><td>—</td><td>0</td></tr><tr><th><b>고개 숙임</b></th><td>10/10 ⇒ 10/10</td><td>—</td><td>—</td><td>0</td></tr><tr><th><b>마스크</b></th><td>4/19 ⇒ 4/19</td><td>0/19 ⇒ 0/19</td><td>—</td><td>뜸 1, 감음 1</td></tr><tr><th><b>선글라스</b></th><td>6/10 ⇒ 8/10</td><td>0/10 ⇒ 0/10</td><td>—</td><td>0</td></tr></tbody></table></div>
<ul>
<li><b>눈을 뜬 채 3초 이상 고개를 숙인 경우는 잘못된 경고</b>로 정의 (박은비 11/07) ⇒ 표에서도 오경보로 분류, 앱 규칙은 박은비와 김세호 별도 담당</li>
<li>야간 성능은 위 [어두운 곳] 행으로 확인 (현재 서버: 오경보 1/80, 감은 눈 취소 0/80)</li>
</ul>
<h4>5️⃣ 서버 재확인 사진 1장 ⇒ 3장 (팀 영상 프레임)</h4>
<ul>
<li>1초 간격 3장 묶음 58개 (뜸 20, 반쯤 19, 감음 19, 프레임 174장)</li>
<li>1장 = 프레임별 판정 / 3장 = 3장 중 2장 이상 확실히 뜸일 때만 취소 (얼굴 미검출 사진은 확실히 뜸으로 집계하지 않음)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델 (t)</b></th><th><b>감은 눈 취소 1장 ⇒ 3장</b></th><th><b>뜬 눈 오경보 1장 ⇒ 3장</b></th><th><b>반쯤 감은 사진 취소 1장 ⇒ 3장</b></th><th><b>얼굴 미검출 취소 (1장)</b></th><th><b>규칙상</b></th></tr></thead><tbody><tr><th><b><code>eye_cnn_548</code></b><b> (0.4)</b></th><td>0/57 ⇒ 0/19</td><td>1/60 (1.7%) ⇒ 0/20 (0%)</td><td>19/57 (33.3%) ⇒ 6/19 (31.6%)</td><td>0</td><td>합격</td></tr><tr><th><b><code>eye_cnn13_half1_s0</code></b><b> (0.48)</b></th><td>0/57 ⇒ 0/19</td><td>2/60 (3.3%) ⇒ 1/20 (5.0%)</td><td>7/57 (12.3%) ⇒ 2/19 (10.5%)</td><td>0</td><td>탈락 (오경보 +1.7%p)</td></tr></tbody></table></div>
<ul>
<li><b>차이는 묶음 1개 수준, 얼굴 미검출 효과는 미확인 (팀 영상에 얼굴 미검출 사진 없음), 5명이 연기한 영상이라 방향 확인용</b></li>
<li>기준값 t를 0.20 ~ 0.95로 바꿔 봐도 1장과 3장에서 적합한 t가 동일 ⇒ t 변경 근거 없음</li>
<li>도입 여부는 박은비가 김세호와 전지혜에게 구현 비용 및 지연 시간 확인 후 결정</li>
</ul>
<h4>6️⃣ 시선을 내려 볼 때의 오경보: AI-Hub 71421 Validation 6명 (화면을 보는 영상, 뜸 795, 감음 261장, <code>eye_cnn_548</code> + 0.4)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>규칙</b></th><th><b>뜬 눈 오경보</b></th><th><b>감은 눈 취소</b></th></tr></thead><tbody><tr><th><b>현재 서버 (CNN과 EAR 모두 확실히 뜸)</b></th><td>333/795 (41.9%)</td><td>0/261</td></tr><tr><th><b>고개 15° 이상 숙인 사진만 EAR 제외 (뜸 11장 해당)</b></th><td>333/795 (41.9%)</td><td>0/261</td></tr><tr><th><b>고개 10° 이상 (뜸 87, 감음 20장 해당, 참고)</b></th><td>318/795 (40.0%)</td><td>0/261</td></tr><tr><th><b>참고: 모든 사진 EAR 제외 (CNN 단독)</b></th><td>56/795 (7.0%)</td><td>0/261</td></tr></tbody></table></div>
<ul>
<li><b>원인은 고개 각도가 아닌 시선</b>: 고개 각도 중앙값 −2.5°인 인물 (152)도 오경보 135/194, 눈만 내려 화면을 보면 눈꺼풀이 내려와 EAR 감소</li>
<li><b>CNN 단독이면 7.0%이나 반쯤 감은 눈에 대한 영향은 미확인 ⇒ 서버 규칙 유지</b>, 발표 한계로 기재 (박은비 11/07)</li>
<li>각도는 서버에 없는 값이라 같은 MediaPipe 얼굴 특징점 모델로 별도 계산 (아래 = + 방향은 팀 고개 숙임 사진으로 확인, 숙임 +10.9°, 정면 −7.5°)</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>효과 있었던 방법 / 없었던 방법</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>결과</b></th><th><b>날짜</b></th></tr></thead><tbody><tr><th><b>한국인 적외선 (173) 미세조정</b></th><td><b>효과 있음</b> (82.5 ⇒ 93.8%)</td><td>10/27</td></tr><tr><th><b>한국인 컬러 (548) 추가 학습</b></th><td><b>효과 있음</b> (151명 83.1 ⇒ 99.4%, 감은 눈 취소 9.2 ⇒ 0%)</td><td>11/03</td></tr><tr><th><b>반쯤 감은 눈을 감음 쪽으로 학습</b> (<code>eye_cnn13_half1</code>)</th><td>시드 1에서도 재현 (115명), <b>최종 시험에서는 오경보가 함께 증가해 탈락</b>, 같은 오경보로 맞추면 N3에서 1.7 ~ 3.6%p만 우수</td><td>11/05, 11/07</td></tr><tr><th><b>서버 재확인 사진 3장 (2장 이상 뜸일 때 취소)</b></th><td>차이 묶음 1개 수준 (팀 영상, 방향 확인용), 도입 미정</td><td>11/07</td></tr><tr><th><b>고개 숙임 시 EAR 조건 제외</b></th><td>효과 없음 (원인은 시선) ⇒ 미적용</td><td>11/07</td></tr><tr><th><b>상황 증강, 다른 구조, 앙상블, TTA, 적외선 혼합</b></th><td>효과 없음 (유사하거나 71421에서 악화)</td><td>11/03</td></tr><tr><th><b>CNN 개인 기준 (팀 사진, 115명, 사진 비교)</b></th><td>효과 없음</td><td>11/03, 11/05</td></tr><tr><th><b>vscale (세로 압축)</b></th><td>효과 없음 (151명 재현 실패)</td><td>11/05</td></tr><tr><th><b>정규화 (CLAHE, 평활화, 해상도)</b></th><td>효과 없음 (z가 최고)</td><td>11/05</td></tr><tr><th><b>감음 비율 65%, 입력 96</b></th><td>효과 없음</td><td>11/05</td></tr><tr><th><b>기준값 t 하향</b></th><td>반쯤 취소는 감소하나 그만큼 오경보 증가 (곡선 위 이동에 불과)</td><td>11/04, 05</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>사전 확정 규칙 (결과 확인 전 결정)</h3>
<ul>
<li><b>데이터 역할</b> (11/04 중간 점검)
<ul>
<li>548 학습용 val 115명 = <b>선정</b> (t, 설정)</li>
<li>Validation 151명 = 측정 1회</li>
<li>팀 사진 = 시연 확인</li>
<li>선정에 쓴 데이터로 성능 측정 금지</li>
</ul>
</li>
<li><b>12-0</b> (박은비 11/04)
<ul>
<li>오경보 ≤ 3% 중 가장 낮은 t</li>
<li>감은 눈 취소 0</li>
<li>기준 대비 반쯤 2%p 초과 개선</li>
<li>시드 2개</li>
<li>151명 1회</li>
</ul>
</li>
<li><b>13-0</b> (박은비 11/05 수정): <b>t 하한 0.11 ⇒ 0.20</b> (12번에서 t가 하한까지 내려가 재현 실패), 채택 후보가 없으면 [후보 없음 ⇒ <code>eye_cnn_548</code> + 0.4 유지]</li>
<li><b>최종 시험</b> (<code>new_test_rules.md</code> 5번, 박은비 11/05): <code>eye_cnn_548</code> + 0.4 vs 최종 후보 1개
<ul>
<li><b>N3</b> 548 <code>TS_G1_2</code> G1 255명: 반쯤 취소 2%p 초과 감소 + 동일 인물 간 차이의 95% 범위 &lt; 0 + 감은 눈 취소 미증가 + 오경보 +1%p 이하</li>
<li><b>N2</b> 71421 Training 45명: 감은 눈 취소 미증가 + 오경보 +1%p 이하 (반쯤 라벨 없음, 인물별 수치 병기)</li>
<li><b>N1</b> 173 통제환경 216명: 참고용 (휴대폰과 다른 환경, 판정 불가 감음 40.9%)</li>
<li>기준 미달 시 서버 유지, 결과가 나빠도 재선정하지 않음, 팀 사진 안전 확인은 시험 후</li>
</ul>
</li>
<li><b>중복 0 수치 확인</b>
<ul>
<li>N3 = TS_G1_2 인물 320명 − Validation 65명 = 255명 (학습 및 선정 763, TS_G1_1과 0)</li>
<li>N1 ∩ 학습 통제 27명 = 0</li>
<li>N2 ∩ 71421 Validation 13명 = 0</li>
</ul>
</li>
<li><b>도구</b>
<ul>
<li><code>aihub548.py pick --exp 13</code> (t 0.20 ~)</li>
<li><code>compare</code> (같은 사진 두 모델, 인물 단위 복원 추출 2,000회)</li>
<li><code>eval --set n3</code></li>
</ul>
</li>
</ul></div></div>
<h3>한계 및 주의</h3>
<ul>
<li><code>eye_cnn_548</code>은 컬러로 추가 학습하면서 적외선 카메라 사진 성능 하락 (MRL 96.3 ⇒ 80.8%, 173 94.1 ⇒ 83.0%), 야간 성능과는 별개, 휴대폰 카메라로 촬영한 어두운 곳 팀 사진에서는 오경보 1/80, 감은 눈 취소 0/80</li>
<li>시선을 내려 볼 때의 오경보 원인은 고개 각도가 아닌 시선, CNN 단독이면 71421 Validation에서 7.0%이나 반쯤 감은 눈 영향 미확인 ⇒ 서버 규칙 유지</li>
<li><span style="background:rgba(120,120,120,.12);">⚠️ </span><span style="background:rgba(120,120,120,.12);"><b>고개 숙임</b></span><span style="background:rgba(120,120,120,.12);"> (눈을 뜬 채 3초 이상)은 잘못된 경고로 정의, 서버 및 모델로 해결 불가 (10/10 오경보)</span></li>
<li>CNN 실험은 <b>서버 취소만</b> 변경, 휴대폰이 놓치는 반쯤 감은 눈 (팀 사진 60 / 109)은 그대로, 휴대폰 + 서버 전체 시연은 미실시 (박은비: 실험은 이번 주까지, 이후 시연 준비 우선)</li>
<li>고개 숙임과 선글라스는 3장 다수결로도 해결 불가 (발표 한계)</li>
<li>548은 시선 데이터라 감은 눈과 반쯤이 적고 (인물당 반쯤 중앙값 3장), 반쯤 라벨에 깜빡임 중간과 아래 응시가 혼재</li>
<li>같은 val 115명을 11, 12, 13번에서 반복 사용 ⇒ 최종 시험 (새 데이터)의 비중이 큼</li>
<li>최종 수치는 사진 1장 평가 기준 (서버는 3장 다수결 예정)</li>
</ul>
