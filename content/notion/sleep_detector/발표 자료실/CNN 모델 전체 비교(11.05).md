---
id: 4518f1a411a483b98a618110a3eb2265
제목: CNN 모델 전체 비교(11.05)
아이콘: 📊
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1610
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>결과 요약</h3>
<ul>
<li>현재 서버: <code>eye_cnn_548.pt</code> + 기준 0.4 (CNN과 EAR 모두 확실히 뜸일 때만 취소)</li>
<li><b>효과가 명확했던 실험</b>
<ul>
<li>1️⃣ 한국인 데이터 미세조정</li>
<li>2️⃣ AI-Hub 548 컬러 추가 학습</li>
<li>3️⃣ 반쯤 감은 눈을 [감음 쪽]으로 학습 (노트북 13번, 시드 0)</li>
</ul>
</li>
<li>정규화, vscale, 개인 기준, 해상도, 비율, 앙상블, 다른 구조는 효과 없음</li>
<li><b>남은 일</b>: 13번 시드 재확인 ⇒ 새 시험지 최종 시험 (11/09 월요일까지 모델 결정 및 강사님 보고)</li>
</ul></div></div>
<ul>
<li><b>노트북</b>: <code>notebooks/eye_cnn.ipynb</code> (1 ~ 13번), <code>notebooks/eye_personal.ipynb</code></li>
<li><b>PC 도구</b>: <code>notebooks/aihub548.py</code></li>
<li><b>최종 시험 규칙</b>: <code>notebooks/new_test_rules.md</code></li>
<li>기준값은 사진 1장 평가로 정한 값 (서버는 의심 1건에 사진 최대 3장 다수결 예정, 박은비 11/04)</li>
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
<li><code>eye_cnn_548.pt</code>, <code>CNN_CLOSED_PROB</code> 0.4</li>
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
<div class="n-tw"><table class="n-table"><thead><tr><th><b>데이터</b></th><th><b>대상 및 카메라</b></th><th><b>사용처</b></th></tr></thead><tbody><tr><th><b>MRL Eye (Kaggle)</b></th><td>외국인 37명, 적외선 눈 사진 84,898장</td><td>초기 학습 (인물 단위 70 / 15 / 15)</td></tr><tr><th><b>AI-Hub 173 「졸음운전 예방 운전자 상태」</b></th><td>한국인 실제 운전자, 적외선 (열림 / 닫힘만)</td><td>미세조정 (실제도로 Training + Validation 통제 27명), test = 실제도로 운전자</td></tr><tr><th><b>AI-Hub 548 「안구 움직임」</b></th><td>한국인 웹캠 컬러, 뜸 / 반쯤 / 감음 라벨</td><td>추가 학습 763명 (train 648 / val 115), Validation 151명 = 측정 (1회, 12번에서 사용)</td></tr><tr><th><b>팀 사진 (5명)</b></th><td>휴대폰 카메라, 의도적 뜸 / 반쯤 / 감음 + 조건 (고개, 마스크, 선글라스)</td><td>평가 전용 (학습 미사용, 10/27 팀 결정), 시연 및 안전 확인</td></tr><tr><th><b>AI-Hub 71421 「디스플레이 중심 안구」</b></th><td>한국인 컬러 (스마트폰, 차량 LCD), 반쯤 라벨 없음</td><td>Validation 13명 = 외부 시험 (11/03, 11/04 사용), Training 45명 = 새 시험지 N2</td></tr><tr><th><b>CEW</b></th><td>외국인 저해상도 컬러</td><td>참고용 (11/03 판단에서 제외)</td></tr><tr><th><b>548 </b><b><code>TS_G1_2</code></b><b> 및 173 통제환경 Training</b></th><td>처음 사용하는 인물</td><td>새 시험지 N3 (255명), N1 (216명, 참고)</td></tr></tbody></table></div>
<ul>
<li>AI-Hub 원본 및 추출한 눈은 PC와 본인 드라이브에만 보관 (재배포 금지), W&amp;B와 노션에는 수치만</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>날짜별 진행</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>날짜</b></th><th><b>작업</b></th><th><b>결과 및 결정</b></th></tr></thead><tbody><tr><th><b>10/13 ~ 15</b></th><td>MRL 데이터 확인, ResNet18 학습 (1, 2번)</td><td>MRL test 95.9%</td></tr><tr><th><b>10/27</b></th><td>강사님 피드백 (MRL = 외국인, 적외선) ⇒ AI-Hub 173 재평가 및 미세조정 (3번)</td><td>173 test 균형 82.5% ⇒ <b>93.8%</b></td></tr><tr><th><b>10/28</b></th><td>팀 회의, CNN 채택</td><td><code>eye_cnn_aihub.pt</code>, 0.4, CNN과 EAR 모두 확실히 뜸일 때만 취소, 팀 사진 458/458 서버 일치</td></tr><tr><th><b>10/29</b></th><td>W&amp;B 기록 (run 6개, 시드 비교)</td><td>시드마다 오판 방향이 다름 ⇒ 공개 데이터 test로 모델 선택 X</td></tr><tr><th><b>11/02</b></th><td>휴대폰 컬러 사진 취약성 확인 (548 Validation G1 65명)</td><td>균형 79.7% (감은 눈 감음 판정 59.5%) ⇒ 추가 학습 대상</td></tr><tr><th><b>11/03</b></th><td>548 눈 추출, 추가 학습 (7번), 증강 / 구조 / 앙상블 (8, 9번), 외부 시험 (10번)</td><td>151명 83.1% ⇒ <b>99.4%</b> ⇒ 서버 <code>eye_cnn_548.pt</code> 교체, 적외선용 <code>eye_cnn_aihub.pt</code> 보관</td></tr><tr><th><b>11/04</b></th><td>중간 점검 1, 2 (기준값 곡선, 조건별 표, CEW 원인, vscale 12번)</td><td>박은비 확정 규칙 12개, 548 763명으로 재추출</td></tr><tr><th><b>11/05 새벽</b></th><td>12번 시드 재확인 및 151명 1회</td><td>vscale 우위 151명에서 재현 실패 (개선은 t 효과)</td></tr><tr><th><b>11/05</b></th><td>11번 정규화 × 5-fold, 개인 기준, 13번, 새 시험지 규칙</td><td>정규화 및 개인 기준 효과 없음, <b>반쯤 학습 효과 있음 (잠정)</b></td></tr><tr><th><b>11/05 밤 ~ 06</b></th><td>N1 판정, N3 수령, 13-5 시도</td><td>N3 255명 확정, 13-5는 Colab GPU 한도로 대기</td></tr></tbody></table></div></div></div>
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
<h3>단계별 핵심 결과</h3>
<h4>1️⃣ 공개 데이터 점수 ≠ 실제 운전자 (10/27 ~ 29)</h4>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>모델</b></th><th><b>MRL test</b></th><th><b>AI-Hub 173 test 균형</b></th><th><b>뜸 재현율</b></th><th><b>감음 정밀도</b></th></tr></thead><tbody><tr><th><b>MRL 단독</b></th><td>95.9%</td><td>82.5%</td><td>73.2%</td><td>40.0%</td></tr><tr><th><b>미세조정 (채택)</b></th><td>96.2%</td><td><b>93.8%</b></td><td><b>95.9%</b></td><td><b>81.2%</b></td></tr><tr><th><b>AI-Hub 173 단독</b></th><td>92.9%</td><td>93.4%</td><td>95.8%</td><td>80.8%</td></tr></tbody></table></div>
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
<div class="n-tw"><table class="n-table"><thead><tr><th><b>정규화</b></th><th><b>AI-Hub 173</b></th><th><b>AI-Hub 548</b></th><th><b>MRL</b></th><th><b>가장 어려운 데이터</b></th></tr></thead><tbody><tr><th><b>z (현재)</b></th><td><b>0.942 ± 0.007</b></td><td>0.987 ± 0.008</td><td>0.977 ± 0.011</td><td><b>0.9422</b></td></tr><tr><th><b>clahe</b></th><td>0.940 ± 0.009</td><td>0.987 ± 0.009</td><td>0.978 ± 0.008</td><td>0.9398</td></tr><tr><th><b>hist</b></th><td>0.938 ± 0.007</td><td>0.985 ± 0.009</td><td>0.976 ± 0.011</td><td>0.9383</td></tr><tr><th><b>clahe_res</b></th><td>0.936 ± 0.007</td><td>0.986 ± 0.008</td><td>0.972 ± 0.014</td><td>0.9364</td></tr></tbody></table></div>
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
<h3>효과 있었던 방법 / 없었던 방법</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>방법</b></th><th><b>결과</b></th><th><b>날짜</b></th></tr></thead><tbody><tr><th><b>한국인 적외선 (173) 미세조정</b></th><td>효과 있음 (82.5 ⇒ 93.8%)</td><td>10/27</td></tr><tr><th><b>한국인 컬러 (548) 추가 학습</b></th><td>효과 있음 (151명 83.1 ⇒ 99.4%, 감은 눈 취소 9.2 ⇒ 0%)</td><td>11/03</td></tr><tr><th><b>반쯤 감은 눈을 감음 쪽으로 학습</b></th><td>효과 있음 (잠정, 시드 0), 같은 오경보에서 5 ~ 7%p</td><td>11/05</td></tr><tr><th><b>상황 증강, 다른 구조, 앙상블, TTA, 적외선 혼합</b></th><td>효과 없음 (유사하거나 71421에서 악화)</td><td>11/03</td></tr><tr><th><b>CNN 개인 기준 (팀 사진, 115명, 사진 비교)</b></th><td>효과 없음</td><td>11/03, 11/05</td></tr><tr><th><b>vscale (세로 압축)</b></th><td>효과 없음 (151명 재현 실패)</td><td>11/05</td></tr><tr><th><b>정규화 (CLAHE, 평활화, 해상도)</b></th><td>효과 없음 (z가 최고)</td><td>11/05</td></tr><tr><th><b>감음 비율 65%, 입력 96</b></th><td>효과 없음</td><td>11/05</td></tr><tr><th><b>기준값 t 하향</b></th><td>반쯤 취소는 감소하나 그만큼 오경보 증가 (곡선 위 이동에 불과)</td><td>11/04, 05</td></tr></tbody></table></div></div></div>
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
<li><span style="background:rgba(120,120,120,.12);">⚠️ CNN 실험은 </span><span style="background:rgba(120,120,120,.12);"><b>서버 취소만</b></span><span style="background:rgba(120,120,120,.12);"> 변경, 휴대폰이 놓치는 반쯤 감은 눈 (팀 사진 60 / 109)은 그대로, 휴대폰 + 서버 전체 시연은 미실시 (박은비: 실험은 이번 주까지, 이후 시연 준비 우선)</span></li>
<li>고개 숙임과 선글라스는 3장 다수결로도 해결 불가 (발표 한계)</li>
<li>548은 시선 데이터라 감은 눈과 반쯤이 적고 (인물당 반쯤 중앙값 3장), 반쯤 라벨에 깜빡임 중간과 아래 응시가 혼재</li>
<li>같은 val 115명을 11, 12, 13번에서 반복 사용 ⇒ 최종 시험 (새 데이터)의 비중이 큼</li>
<li>최종 수치는 사진 1장 평가 기준 (서버는 3장 다수결 예정)</li>
</ul>
