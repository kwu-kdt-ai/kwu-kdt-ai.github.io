---
id: b898f1a411a48384ac8981630789e0c7
제목: EDA 데이터 탐색(11.11)
아이콘: 💙
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1040
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">📌</div><div class="n-cb">
<h3>결과</h3>
<ul>
<li>데이터 7종 확인 ⇒ 모델보다 <b>데이터 차이</b>가 성능을 갈랐음</li>
<li>공개 데이터 기존 분할 2개 → 같은 사람이 학습 · 시험에 섞임 ⇒ 전부 사람 단위로 다시 나눔</li>
<li>외부 데이터 오경보 원인 = 눈 크기 (CEW) · 시선 (71421) ⇒ 모델 탓 ❌ · 데이터 성격 ✅</li>
<li>자세한 내용 · 표: 「[B] EDA 전체 정리 · 데이터 확인부터 새 시험지까지 - 2026-11-11」 · 예상 질문: 「[B] 발표 예상 질문」 [EDA] 탭</li>
</ul></div></div>
<ul>
<li>그림 파일: <code>D:\scratch\eda_ppt\fig\</code> (PNG · 슬라이드에 바로 붙이기) · 만드는 코드 <code>D:\scratch\eda_ppt\eda_charts.py</code> (분포 그래프) · <code>eda_examples.py</code> (예시 사진 판)</li>
<li>AI-Hub 예시 사진 = 팀장 허락 (11/11) · 팀원 얼굴 ❌ · 눈 조각만</li>
</ul>
<hr/>
<h3>01. 쓴 데이터 한눈에 — 적외선 / 컬러 × 외국인 / 한국인</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th></th><th>외국인</th><th>한국인</th></tr></thead><tbody><tr><td>적외선</td><td>MRL Eye Dataset (37명 · 눈만 흑백 84,898장)</td><td>AI-Hub 173 「졸음운전 예방을 위한 운전자 상태 정보 영상」 (실제 운전자)</td></tr><tr><td>컬러</td><td>CEW (인터넷 얼굴 사진 · 원인 확인만)</td><td>AI-Hub 548 「안구 움직임 영상 데이터」 (웹캠) · AI-Hub 71421 「디스플레이 중심 안구 움직임」 (화면 보는 영상) · 팀 사진</td></tr></tbody></table></div>
<ul>
<li>학습 순서: MRL → AI-Hub 173 → AI-Hub 548 / 평가만: 팀 사진 · 71421 · CEW · 새 시험지</li>
<li>확인 항목 공통: 장수 · 라벨 · <b>사람 번호</b> · 감은 눈 비율 · 사진 크기 · 눈 크기 · 조건별 (안경 · 마스크 · 차종 · 기기)</li>
<li>[알아낸 점] 앱 = 폰 컬러 카메라 ⇒ 적외선 데이터만으로는 부족 → 548 추가 학습의 근거</li>
<li>그림: 2 × 2 데이터 지도 (위 표) + 아래 예시 사진 판 한 장씩 작게</li>
</ul>
<h3>02. MRL Eye Dataset — 공개 분할의 함정</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_1.png"/><figcaption class="n-cap"><code>ex_mrl.png</code> — MRL 예시 (뜸 6 · 감음 6)</figcaption></figure>
<div class="n-file">eda_photos_mrl.zip</div>
<ul>
<li>↑ 위 판에 쓴 사진 12장 (한 장씩 · 원래 크기 PNG · 파일 이름 = 라벨_피험자_센서_크기)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_2.png"/><figcaption class="n-cap"><code>02_mrl_subjects.png</code> — 피험자별 감은 눈 비율 · 장수</figcaption></figure>
<ul>
<li>[문제] Kaggle 기존 train / val / test → <b>37명 전원</b>이 세 구간에 다 있음 (사진 단위 무작위)</li>
<li>[원인 → 결과] 같은 사람 연속 촬영 사진이 학습 · 시험에 나눠짐 → 정확도 부풀려짐</li>
<li>[해결] 파일 이름의 피험자 번호로 직접 분할 → train 16 / val 10 / test 11명 · <b>세 구간 모두 감음 49.4%</b></li>
<li>사람마다 감은 눈 비율 2 ~ 100% · 장수 382 ~ 10,257장 ⇒ 비율까지 맞추는 분할 필수</li>
<li>[알아낸 점] Kaggle "정확도 99%" 노트북도 같은 분할이면 [처음 보는 사람] 성능 아님</li>
</ul>
<h3>03. AI-Hub 173 — 한국인 실제 운전자, 감은 눈은 드묾</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_3.png"/><figcaption class="n-cap"><code>ex_aihub173.png</code> — 실제도로 · 통제환경 원본 + 자른 눈</figcaption></figure>
<div class="n-file">eda_photos_aihub173.zip</div>
<ul>
<li>↑ 위 판에 쓴 사진 15장 (원본 얼굴 5 · 자른 눈 10 · 원래 크기 PNG)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_4.png"/><figcaption class="n-cap"><code>03_aihub173_drivers.png</code> — 운전자 575명의 감은 눈 비율</figcaption></figure>
<ul>
<li>원본도 흑백 (적외선) · 버스 · 승용 · 택시 · 트럭 · 눈마다 열림 / 닫힘 라벨</li>
<li>감은 눈 → 두 눈 다 감은 사진 약 8% (Validation) · 운전자별 0 ~ 70% 퍼짐 · 한쪽만 감음 4%</li>
<li>[해결] 눈 하나씩 라벨 · 운전자 단위 분할 · test = 실제도로 운전자만 · 학습은 감음 · 뜸 반반 뽑기</li>
<li>[문제 → 해결] AI-Hub 해외 IP 차단 → Colab ❌ → 한국 PC에서 받고 서버와 같은 방식으로 자름</li>
<li>[알아낸 점] 마스크 → MediaPipe 얼굴 못 찾음 47.6% ⇒ 서버는 앱 판단대로 경고</li>
</ul>
<h3>04. AI-Hub 548 — 폰 같은 컬러 카메라 · 반쯤 감은 눈 라벨</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_5.png"/><figcaption class="n-cap"><code>ex_aihub548.png</code> — 웹캠 컬러 원본 + 자른 컬러 눈 (뜸 · 반쯤 · 감음)</figcaption></figure>
<div class="n-file">eda_photos_aihub548.zip</div>
<ul>
<li>↑ 위 판에 쓴 사진 14장 (원본 1280×720 4 · 자른 컬러 눈 10 · PNG)</li>
<li>한국인 1,510명 · 1280×720 · 거리 30 / 50cm · 정면 · 왼쪽 · 오른쪽 보기 · 눈마다 뜸 / 반쯤 / 감음</li>
<li>[문제] 시선 추적 데이터 → 감은 눈 1.5 ~ 1.8% · 반쯤 1.7 ~ 1.8%</li>
<li>[문제] Validation 65명 전원이 Training 에도 있음 (사진 단위 분할)</li>
<li>[해결] Validation 151명을 학습에서 자동 제외 · 고르기용 115명 따로 · 처음 쓰는 255명 = 최종 시험지</li>
<li>[알아낸 점] 라벨 잡음 → 틀린 사진 60장 중 57장 = [뜸] 라벨인데 실제로 감았거나 가늘게 뜬 눈</li>
<li>[알아낸 점] 받은 파일 손상 (0.80GB 빠짐 · zip 이름인데 7z) → 자르기 실패로 발견 · 복구</li>
</ul>
<h3>05. 감은 눈 비율 — 데이터마다 50% ~ 2%</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_6.png"/><figcaption class="n-cap"><code>01_label_ratio.png</code> — 데이터별 뜸 · 반쯤 · 감음 비율</figcaption></figure>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>감음</th><th>반쯤</th></tr></thead><tbody><tr><td>MRL Eye Dataset</td><td>49.4%</td><td>—</td></tr><tr><td>AI-Hub 173 실제도로 (자른 눈)</td><td>17.3%</td><td>—</td></tr><tr><td>AI-Hub 548 Validation G1</td><td>1.8%</td><td>1.7%</td></tr><tr><td>AI-Hub 548 TS_G1_2 255명</td><td>1.5%</td><td>1.8%</td></tr><tr><td>CEW</td><td>49.2%</td><td>—</td></tr><tr><td>팀 사진 (기본)</td><td>37.1%</td><td>25.5%</td></tr></tbody></table></div>
<ul>
<li>[문제] 감은 눈이 2% 면 [모두 뜸] 만 말해도 정확도 98%</li>
<li>[해결] 학습 = 감음 · 뜸 반반 뽑기 / 평가 = <b>균형 정확도</b> (감은 눈 맞힌 비율과 뜬 눈 맞힌 비율의 평균)</li>
<li>[알아낸 점] 반쯤 감은 눈 라벨 = 548 · 팀 사진뿐 ⇒ 반쯤 취소율은 이 둘로만 잠</li>
</ul>
<h3>06. 눈 자르기 · 정규화 — 학습과 서버를 같게</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_7.png"/><figcaption class="n-cap"><code>06_normalization.png</code> — 정규화 4가지 × 사람 단위 5-fold</figcaption></figure>
<ul>
<li>[문제] MRL 은 이미 눈만 잘린 사진 ↔ 서버는 얼굴 사진에서 직접 자름 ⇒ 모양이 다르면 성능 떨어짐</li>
<li>[해결] MRL 평균 눈 사진 측정 (눈 폭 66% · 눈 중심 위에서 53%) → 서버 자르기 <b>한 변 = 눈 폭 × 1.5</b></li>
<li>같은 함수 <code>sleep_detector_api/services/eye_preprocess.py</code> (crop_eye 눈 자르기 · prep_eye 흑백 64×64 · 사진마다 평균 0 · 표준편차 1) 를 학습 · 서버가 함께 씀</li>
<li>정규화 4가지 비교 → 지금 방식 0.942 (가장 나쁜 데이터) 최고 · CLAHE 0.940 · 평활화 0.938</li>
<li>[알아낸 점] fold 간 흔들림 0.7 ~ 1.1%p ⇒ 1%p 안쪽 차이는 개선이라 말하지 않음</li>
</ul>
<h3>07. 눈 크기 — CEW 오경보와 앱 카메라 프레임</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_8.png"/><figcaption class="n-cap"><code>04_eye_width.png</code> — 데이터별 눈 폭 분포</figcaption></figure>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_9.png"/><figcaption class="n-cap"><code>ex_cew.png</code> — CEW 예시 (인터넷 얼굴 사진 100×100)</figcaption></figure>
<div class="n-file">eda_photos_cew.zip</div>
<ul>
<li>↑ 위 판에 쓴 사진 12장 (뜸 6 · 감음 6 · 100×100 PNG)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_10.png"/><figcaption class="n-cap"><code>ex_team.png</code> — 팀 사진 눈 조각 (원본 사진 · 앱 카메라 크기 프레임 · 조건)</figcaption></figure>
<div class="n-file">eda_photos_team_eyes.zip</div>
<ul>
<li>↑ 위 판에 쓴 눈 조각 16장 (얼굴 없음 · 영상 프레임 눈은 24 ~ 27px 그대로)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>눈 폭 가운데값</th><th>CNN 단독 뜬 눈 오경보</th></tr></thead><tbody><tr><td>팀 원본 사진 (2208×2944)</td><td>93px</td><td>—</td></tr><tr><td>AI-Hub 548 Validation 151명</td><td>46px</td><td>0.9%</td></tr><tr><td>팀 영상 프레임 (앱 카메라 크기 360×640)</td><td><b>19px</b></td><td>서버 오경보 1/60 · 감은 눈 취소 0/57</td></tr><tr><td>548 을 0.33배로 줄임</td><td>15px</td><td>6.3% (7배)</td></tr><tr><td>CEW</td><td>16px</td><td>67.9%</td></tr></tbody></table></div>
<ul>
<li>[문제] CEW 뜬 눈 68% 를 감음으로 봄</li>
<li>[원인 → 결과] 눈 16px → 64×64 로 늘리면 흐려짐 · 548 을 같은 크기로 줄이면 오경보 7배 ⇒ 해상도 = 원인 중 하나</li>
<li>단 줄인 548 (6.3%) 은 CEW (67.9%) 의 1/10 · EAR 도 CEW 만 32% ⇒ 인터넷 사진 · 압축 · 각도 차이까지</li>
<li>[알아낸 점] 앱이 서버로 보내는 프레임도 눈 약 19px (11/11 확인) ⇒ 작은 눈은 앱에서도 흔함 · 그래도 팀 프레임은 안 무너짐 ⇒ CEW = 크기 + 사진 성격 차이</li>
</ul>
<h3>08. 시선 — 화면을 내려다보면 뜬 눈도 EAR 이 작아짐</h3>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_11.png"/><figcaption class="n-cap"><code>ex_aihub71421.png</code> — AI-Hub 71421 화면 보는 영상</figcaption></figure>
<div class="n-file">eda_photos_aihub71421.zip</div>
<ul>
<li>↑ 위 판에 쓴 사진 4장 (1920×1080 · 용량 때문에 JPEG)</li>
</ul>
<figure class="n-img"><img alt="" loading="lazy" src="/notion/img/b898f1a411a48384ac8981630789e0c7_12.png"/><figcaption class="n-cap"><code>05_ear_by_label.png</code> — 데이터별 EAR 분포 (점선 = 서버 기준 0.23)</figcaption></figure>
<ul>
<li>[문제] AI-Hub 71421 뜬 눈 오경보 41.9% · CNN 혼자는 5.4%</li>
<li>[원인 → 결과] 눈만 내려 화면을 봄 → 눈꺼풀이 내려옴 → 뜬 눈 EAR 이 기준 0.23 근처로 → 오경보 대부분이 EAR 쪽</li>
<li>고개 각도가 거의 없는 사람 (−2.5°) 도 오경보 높음 ⇒ 고개 ❌ · 시선 ✅</li>
<li>기기별: 차량 LCD 63.2% · 노트북 49.5% · 태블릿 10.2% · 운전 자세 (팀 사진) 0.6%</li>
<li>[알아낸 점] EAR 빼고 CNN 만 쓰면 7.0% → 단 반쯤 감은 눈 영향 모름 ⇒ 서버 규칙 유지 · 발표 한계로</li>
</ul>
<h3>09. 데이터 역할 — 고르기 · 측정 · 최종 시험 따로</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>데이터</th><th>역할</th><th>학습과 겹침</th></tr></thead><tbody><tr><td>AI-Hub 548 Training 고르기용 115명</td><td>기준값 · 설정 고르기</td><td>0명</td></tr><tr><td>AI-Hub 548 Validation 151명</td><td>측정 1회</td><td>0명 (자동 제외)</td></tr><tr><td>AI-Hub 548 TS_G1_2 255명</td><td>최종 시험 (컬러)</td><td>0명</td></tr><tr><td>AI-Hub 71421 Training 47명</td><td>최종 시험 (화면 보는 영상)</td><td>0명</td></tr><tr><td>AI-Hub 173 통제환경 216명</td><td>참고 (적외선)</td><td>0명</td></tr><tr><td>팀 사진 518장</td><td>시연 확인 마지막 1회</td><td>학습 X</td></tr></tbody></table></div>
<ul>
<li>[문제] 고른 데이터로 성능까지 재면 점수 부풀려짐</li>
<li>[해결] 역할을 미리 나눠 고정 · 사람 번호로 겹침 0 을 숫자로 확인 · 규칙 먼저 커밋 (<code>notebooks/new_test_rules.md</code>)</li>
<li>[알아낸 점] 공개 데이터 기존 분할은 믿지 않기 ⇒ MRL · 548 둘 다 같은 사람이 섞여 있었음</li>
<li>그림: 위 표 (데이터 → 역할 흐름도로 바꿔도 됨)</li>
</ul>
