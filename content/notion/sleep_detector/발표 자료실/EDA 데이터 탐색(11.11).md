---
id: b898f1a411a48384ac8981630789e0c7
제목: EDA 데이터 탐색(11.11)
아이콘: 💙
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1460
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>결과 요약</h3>
<ul>
<li>데이터 7종 점검 ⇒ 성능을 결정한 요인 = 모델 X, <b>데이터 차이</b> O</li>
<li>공개 데이터 기존 분할 2종 ⇒ 같은 사람이 학습 및 시험에 혼재 ⇒ 전부 인물 단위로 재분할</li>
<li>외부 데이터 오경보 원인 = 눈 크기 (CEW)와 시선 (71421) ⇒ 모델 문제 X, 데이터 성격 O</li>
<li><b>상세 내용</b>: 「EDA 전체 정리 · 데이터 확인부터 새 시험지까지 - 2026-11-11」 / 예상 질문: 「발표 예상 질문」 EDA 탭</li>
</ul>
<pre class="mermaid">flowchart LR
    A["MRL Eye Dataset&lt;br/&gt;외국인, 적외선"] --&gt; B["AI-Hub 173&lt;br/&gt;한국인 운전자, 적외선"]
    B --&gt; C["AI-Hub 548&lt;br/&gt;한국인, 웹캠 컬러"]
    C --&gt; D["서버 모델"]
    E["평가 전용&lt;br/&gt;팀 사진, AI-Hub 71421, CEW, 새 시험지"] -.-&gt; D

    classDef train fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    classDef model fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef eval fill:#f3f4f6,stroke:#6b7280,color:#374151
    class A,B,C train
    class D model
    class E eval</pre></div></div>
<ul>
<li><b>그림 파일</b>
<ul>
<li><code>D:\scratch\eda_ppt\fig\</code> (PNG, 슬라이드에 바로 사용)</li>
<li>생성 코드
<ul>
<li><code>D:\scratch\eda_ppt\eda_charts.py</code> (분포 그래프)</li>
<li><code>eda_examples.py</code> (예시 사진 판)</li>
</ul>
</li>
</ul>
</li>
<li><b>AI-Hub 예시 사진</b>
<ul>
<li>박은비 허락 (11/11)</li>
<li>팀원 얼굴 X, 눈 영역만</li>
</ul>
</li>
</ul>
<hr/>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>사용 데이터 개요: 적외선 / 컬러 × 외국인 / 한국인</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>외국인</b></th><th><b>한국인</b></th></tr></thead><tbody><tr><th><b>적외선</b></th><td>MRL Eye Dataset (37명, 눈 영역 흑백 84,898장)</td><td>AI-Hub 173 「졸음운전 예방을 위한 운전자 상태 정보 영상」 (실제 운전자)</td></tr><tr><th><b>컬러</b></th><td>CEW (인터넷 얼굴 사진, 원인 확인용)</td><td>  • AI-Hub 548 「안구 움직임 영상 데이터」 (웹캠)<br/>  • AI-Hub 71421 「디스플레이 중심 안구 움직임」 (화면을 보는 영상)<br/>  • 팀 사진</td></tr></tbody></table></div>
<ul>
<li><b>학습 순서</b>: MRL ⇒ AI-Hub 173 ⇒ AI-Hub 548</li>
<li><b>평가 전용</b>
<ul>
<li>팀 사진</li>
<li>71421</li>
<li>CEW</li>
<li>새 시험지</li>
</ul>
</li>
<li><b>공통 점검 항목</b>
<ul>
<li>장수</li>
<li>라벨</li>
<li><b>인물 번호</b></li>
<li>감은 눈 비율</li>
<li>사진 크기</li>
<li>눈 크기</li>
<li>조건별 (안경, 마스크, 차종, 기기)</li>
</ul>
</li>
<li><b>발견 사항</b>: 앱 = 휴대폰 컬러 카메라 ⇒ 적외선 데이터만으로는 부족 ⇒ AI-Hub 548 추가 학습의 근거</li>
<li><b>그림 계획</b>: 2 × 2 데이터 지도 (위 표) + 하단에 예시 사진 판을 하나씩 작게 배치</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>MRL Eye Dataset: 공개 분할의 함정</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_1.png"/><figcaption class="n-cap"><code>ex_mrl.png</code> — MRL 예시 (뜸 6, 감음 6)</figcaption></figure>
<div class="n-file">eda_photos_mrl.zip</div>
<ul>
<li>위 판에 사용한 사진 12장 (한 장씩, 원래 크기 PNG, 파일 이름 = 라벨_피험자_센서_크기)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_2.png"/><figcaption class="n-cap"><code>02_mrl_subjects.png</code> — 피험자별 감은 눈 비율 및 장수</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>내용</b></th></tr></thead><tbody><tr><th><b>문제</b></th><td>Kaggle 기존 train / val / test ⇒ <b>37명 전원</b>이 세 구간에 모두 포함 (사진 단위 무작위)</td></tr><tr><th><b>원인 ⇒ 결과</b></th><td>같은 사람의 연속 촬영 사진이 학습 및 시험에 나뉨 ⇒ 정확도 과대 추정</td></tr><tr><th><b>해결</b></th><td>파일 이름의 피험자 번호로 직접 분할 ⇒ train 16 / val 10 / test 11명, <b>세 구간 모두 감음 49.4%</b></td></tr></tbody></table></div>
<ul>
<li>사람마다 감은 눈 비율 2 ~ 100%, 장수 382 ~ 10,257장 ⇒ 비율까지 맞추는 분할 필수</li>
<li><b>발견 사항</b>: Kaggle [정확도 99%] 노트북도 같은 분할이면 [처음 보는 사람] 기준 성능이 아님</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>AI-Hub 173: 한국인 실제 운전자, 감은 눈은 드묾</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_3.png"/><figcaption class="n-cap"><code>ex_aihub173.png</code> — 실제도로 및 통제환경 원본 + 자른 눈</figcaption></figure>
<div class="n-file">eda_photos_aihub173.zip</div>
<ul>
<li>위 판에 사용한 사진 15장 (원본 얼굴 5, 추출한 눈 10, 원래 크기 PNG)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_4.png"/><figcaption class="n-cap"><code>03_aihub173_drivers.png</code> — 운전자 575명의 감은 눈 비율</figcaption></figure>
<ul>
<li><b>구성</b>
<ul>
<li>원본도 흑백 (적외선)</li>
<li>버스, 승용, 택시, 트럭</li>
<li>눈마다 열림 / 닫힘 라벨</li>
</ul>
</li>
<li><b>감은 눈 분포</b>
<ul>
<li>두 눈 모두 감은 사진 약 8% (Validation)</li>
<li>운전자별 0 ~ 70% 편차</li>
<li>한쪽만 감음 4%</li>
</ul>
</li>
<li><b>해결</b>
<ul>
<li>눈 단위 라벨</li>
<li>운전자 단위 분할</li>
<li>test = 실제도로 운전자만</li>
<li>학습은 감음 / 뜸 균등 추출</li>
</ul>
</li>
<li><b>문제 ⇒ 해결</b>: AI-Hub 해외 IP 차단 ⇒ Colab 사용 불가 ⇒ 국내 PC에서 수령 후 서버와 같은 방식으로 추출</li>
<li><b>발견 사항</b>: 마스크 착용 시 MediaPipe 얼굴 미검출 47.6% ⇒ 서버는 앱 판단대로 경고</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>AI-Hub 548: 휴대폰과 같은 컬러 카메라, 반쯤 감은 눈 라벨</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_5.png"/><figcaption class="n-cap"><code>ex_aihub548.png</code> — 웹캠 컬러 원본 + 자른 컬러 눈 (뜸 / 반쯤 / 감음)</figcaption></figure>
<div class="n-file">eda_photos_aihub548.zip</div>
<ul>
<li>위 판에 사용한 사진 14장 (원본 1280×720 4, 추출한 컬러 눈 10, PNG)</li>
<li><b>구성</b>
<ul>
<li>한국인 1,510명</li>
<li>1280×720</li>
<li>거리 30 / 50cm</li>
<li>정면 / 왼쪽 / 오른쪽 응시</li>
<li>눈마다 뜸 / 반쯤 / 감음</li>
</ul>
</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>구분</b></th><th><b>내용</b></th></tr></thead><tbody><tr><th><b>문제</b></th><td>  • 시선 추적 데이터 ⇒ 감은 눈 1.5 ~ 1.8%, 반쯤 1.7 ~ 1.8%<br/>  • Validation 65명 전원이 Training에도 포함 (사진 단위 분할)</td></tr><tr><th><b>해결</b></th><td>  • Validation 151명을 학습에서 자동 제외<br/>  • 선정용 115명 별도 구성<br/>  • 처음 쓰는 255명 = 최종 시험지</td></tr></tbody></table></div>
<ul>
<li><b>발견 사항</b>
<ul>
<li>라벨 잡음 ⇒ 오판 사진 60장 중 57장 = [뜸] 라벨이지만 실제로 감았거나 가늘게 뜬 눈</li>
<li>수령 파일 손상 (0.80GB 누락, zip 이름이지만 7z 형식) ⇒ 눈 추출 실패로 발견 및 복구</li>
</ul>
</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>감은 눈 비율: 데이터별 50% ~ 2%</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_6.png"/><figcaption class="n-cap"><code>01_label_ratio.png</code> — 데이터별 뜸 / 반쯤 / 감음 비율</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>데이터</b></th><th><b>감음</b></th><th><b>반쯤</b></th></tr></thead><tbody><tr><th><b>MRL Eye Dataset</b></th><td>49.4%</td><td>—</td></tr><tr><th><b>AI-Hub 173 실제도로 (추출한 눈)</b></th><td>17.3%</td><td>—</td></tr><tr><th><b>AI-Hub 548 Validation G1</b></th><td>1.8%</td><td>1.7%</td></tr><tr><th><b>AI-Hub 548 TS_G1_2 255명</b></th><td>1.5%</td><td>1.8%</td></tr><tr><th><b>CEW</b></th><td>49.2%</td><td>—</td></tr><tr><th><b>팀 사진 (기본)</b></th><td>37.1%</td><td>25.5%</td></tr></tbody></table></div>
<ul>
<li><b>문제</b>: 감은 눈이 2%이면 [모두 뜸]으로만 답해도 정확도 98%</li>
<li><b>해결</b>: 학습 = 감음과 뜸 균등 추출 / 평가 = <b>균형 정확도</b> (감은 눈 적중률과 뜬 눈 적중률의 평균)</li>
<li><b>발견 사항</b>: 반쯤 감은 눈 라벨 = AI-Hub 548과 팀 사진에만 존재 ⇒ 반쯤 취소율은 두 데이터로만 측정</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>눈 추출, 정규화, 학습과 서버의 일치</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_7.png"/><figcaption class="n-cap"><code>06_normalization.png</code> — 정규화 4가지 × 사람 단위 5-fold</figcaption></figure>
<ul>
<li><b>문제</b>: MRL은 이미 눈 영역만 잘린 사진 ↔ 서버는 얼굴 사진에서 직접 추출 ⇒ 형식이 다르면 성능 저하</li>
<li><b>해결</b>: MRL 평균 눈 사진 측정 (눈 폭 66%, 눈 중심이 위에서 53%) ⇒ 서버 추출 <b>한 변 = 눈 폭 × 1.5</b></li>
<li><b>공용 함수</b>: <code>sleep_detector_api/services/eye_preprocess.py</code>
<ul>
<li>crop_eye 눈 추출</li>
<li>prep_eye 흑백 64×64, 사진별 평균 0, 표준편차 1</li>
<li>학습과 서버가 함께 사용</li>
</ul>
</li>
<li><b>정규화 4가지 비교</b>
<ul>
<li>현재 방식 0.942 (가장 어려운 데이터 기준) 최고</li>
<li>CLAHE 0.940</li>
<li>평활화 0.938</li>
</ul>
</li>
<li><b>발견 사항</b>: fold 간 편차 0.7 ~ 1.1%p ⇒ 1%p 이내 차이는 개선으로 보지 않음</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>눈 크기: CEW 오경보와 앱 카메라 프레임</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_8.png"/><figcaption class="n-cap"><code>04_eye_width.png</code> — 데이터별 눈 폭 분포</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_9.png"/><figcaption class="n-cap"><code>ex_cew.png</code> — CEW 예시 (인터넷 얼굴 사진 100×100)</figcaption></figure>
<div class="n-file">eda_photos_cew.zip</div>
<ul>
<li>위 판에 사용한 사진 12장 (뜸 6, 감음 6, 100×100 PNG)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_10.png"/><figcaption class="n-cap"><code>ex_team.png</code> — 팀 사진 눈 조각 (원본 사진, 앱 카메라 크기 프레임, 조건)</figcaption></figure>
<div class="n-file">eda_photos_team_eyes.zip</div>
<ul>
<li>위 판에 사용한 눈 영역 16장 (얼굴 없음, 영상 프레임 눈은 24 ~ 27px 원본 크기)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>데이터</b></th><th><b>눈 폭 중앙값</b></th><th><b>CNN 단독 뜬 눈 오경보</b></th></tr></thead><tbody><tr><th><b>팀 원본 사진 (2208×2944)</b></th><td>93px</td><td>—</td></tr><tr><th><b>AI-Hub 548 Validation 151명</b></th><td>46px</td><td>0.9%</td></tr><tr><th><b>팀 영상 프레임 (앱 카메라 크기 360×640)</b></th><td><b>19px</b></td><td>서버 오경보 1/60, 감은 눈 취소 0/57</td></tr><tr><th><b>AI-Hub 548을 0.33배로 축소</b></th><td>15px</td><td>6.3% (7배)</td></tr><tr><th><b>CEW</b></th><td>16px</td><td>67.9%</td></tr></tbody></table></div>
<ul>
<li><b>문제</b>: CEW 뜬 눈의 68%를 감음으로 판정</li>
<li><b>원인 ⇒ 결과</b>: 16px 눈을 64×64로 확대하면 흐려짐, AI-Hub 548을 같은 크기로 축소하면 오경보 7배 ⇒ 해상도 = 원인 중 하나</li>
<li>단, 축소한 548 (6.3%)은 CEW (67.9%)의 1/10, EAR도 CEW에서만 32% 오판 ⇒ 인터넷 사진, 압축, 각도 차이까지 복합 원인</li>
<li><b>발견 사항</b>: 앱이 서버로 보내는 프레임도 눈 약 19px (11/11 확인) ⇒ 작은 눈은 앱에서도 흔함, 그럼에도 팀 프레임은 성능 유지 ⇒ CEW = 크기 + 사진 성격 차이</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>시선: 화면을 내려다보면 뜬 눈도 EAR 감소</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_11.png"/><figcaption class="n-cap"><code>ex_aihub71421.png</code> — AI-Hub 71421 화면 보는 영상</figcaption></figure>
<div class="n-file">eda_photos_aihub71421.zip</div>
<ul>
<li>위 판에 사용한 사진 4장 (1920×1080, 용량 문제로 JPEG)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_12.png"/><figcaption class="n-cap"><code>05_ear_by_label.png</code> — 데이터별 EAR 분포 (점선 = 서버 기준 0.23)</figcaption></figure>
<ul>
<li><b>문제</b>: AI-Hub 71421 뜬 눈 오경보 41.9%, CNN 단독은 5.4%</li>
<li><b>원인 ⇒ 결과</b>: 눈만 내려 화면을 응시 ⇒ 눈꺼풀이 내려옴 ⇒ 뜬 눈 EAR이 기준 0.23 부근으로 하락 ⇒ 오경보 대부분이 EAR 쪽</li>
<li>고개 각도가 거의 없는 사람 (−2.5°)도 오경보 높음 ⇒ 원인 = 고개 X, 시선 O</li>
<li><b>기기별</b>
<ul>
<li>차량 LCD 63.2%</li>
<li>노트북 49.5%</li>
<li>태블릿 10.2%</li>
<li>운전 자세 (팀 사진) 0.6%</li>
</ul>
</li>
<li><b>발견 사항</b>: EAR을 빼고 CNN만 쓰면 7.0% ⇒ 단, 반쯤 감은 눈에 대한 영향은 미확인 ⇒ 서버 규칙 유지, 발표에서 한계로 제시</li>
</ul></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>데이터 역할 분리: 선정, 측정, 최종 시험</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>데이터</b></th><th><b>역할</b></th><th><b>학습과 중복</b></th></tr></thead><tbody><tr><th><b>AI-Hub 548 Training 선정용 115명</b></th><td>기준값 및 설정 선정</td><td>0명</td></tr><tr><th><b>AI-Hub 548 Validation 151명</b></th><td>측정 1회</td><td>0명 (자동 제외)</td></tr><tr><th><b>AI-Hub 548 TS_G1_2 255명</b></th><td>최종 시험 (컬러)</td><td>0명</td></tr><tr><th><b>AI-Hub 71421 Training 47명</b></th><td>최종 시험 (화면을 보는 영상)</td><td>0명</td></tr><tr><th><b>AI-Hub 173 통제환경 216명</b></th><td>참고 (적외선)</td><td>0명</td></tr><tr><th><b>팀 사진 518장</b></th><td>시연 확인 마지막 1회</td><td>학습 미사용</td></tr></tbody></table></div>
<pre class="mermaid">flowchart LR
    A["선정용 115명&lt;br/&gt;기준값 및 설정 선정"] --&gt; B["Validation 151명&lt;br/&gt;측정 1회"]
    B --&gt; C["최종 시험&lt;br/&gt;TS_G1_2 255명, 71421 47명"]
    C --&gt; D["팀 사진 518장&lt;br/&gt;시연 확인 1회"]

    classDef step fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    classDef final fill:#dcfce7,stroke:#16a34a,color:#14532d
    class A,B step
    class C,D final</pre>
<ul>
<li><b>문제</b>: 선정에 쓴 데이터로 성능까지 측정하면 점수 과대 추정</li>
<li><b>해결</b>
<ul>
<li>역할을 미리 나눠 고정</li>
<li>인물 번호로 중복 0을 수치로 확인</li>
<li>규칙 사전 커밋 (<code>notebooks/new_test_rules.md</code>)</li>
</ul>
</li>
<li><b>발견 사항</b>: 공개 데이터의 기존 분할은 그대로 신뢰하지 않기 ⇒ MRL과 AI-Hub 548 모두 같은 사람이 혼재</li>
<li><b>그림 계획</b>: 위 표 (데이터 ⇒ 역할 흐름도로 대체 가능)</li>
</ul></div></div>
