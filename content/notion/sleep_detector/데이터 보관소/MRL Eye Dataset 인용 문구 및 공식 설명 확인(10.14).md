---
id: cd38f1a411a482e597a101f6487025ac
제목: MRL Eye Dataset 인용 문구 및 공식 설명 확인(10.14)
아이콘: ✅
상위_페이지_id: 7b08f1a411a4826395f981d159319293
순서: 1300
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p>MRL Eye Dataset 을 쓸 때는 데이터 페이지가 안내하는 <b>Fusek (2018) ISVC 논문</b>을 인용한다.</p>
<p>공식 페이지에는 "공개"라는 말만 있고 별도 라이선스 문구는 없다.</p>
<p>실제로 받은 Kaggle 판도 함께 적는다.</p></div></div>
<ul>
<li>확인한 곳: <a href="https://mrl.cs.vsb.cz/eyedataset.html">MRL Eye Dataset 공식 페이지</a> · <a href="https://mrl.cs.vsb.cz/publications/fusek_isvc2018.bib">공식 bibtex</a></li>
<li>관련: 노트북 <code>notebooks/eye_cnn.ipynb</code> 1. MRL 데이터 확인 (10.14 Colab 실행 결과)</li>
</ul>
<hr/>
<h2>1. 인용 문구</h2>
<h3>논문 (데이터 페이지가 "자세한 내용은 이 논문을 보라"고 안내)</h3>
<blockquote class="n-quote"><p>Fusek, R. (2018). Pupil localization using geodesic distance. In <i>Advances in Visual Computing (ISVC 2018)</i>, Lecture Notes in Computer Science, vol. 11241, pp. 433–444. Springer. <a href="https://doi.org/10.1007/978-3-030-03801-4_38">https://doi.org/10.1007/978-3-030-03801-4_38</a></p></blockquote>
<h3>데이터셋</h3>
<blockquote class="n-quote"><p>Fusek, R. MRL Eye Dataset. MRL, VŠB – Technical University of Ostrava. <a href="http://mrl.cs.vsb.cz/eyedataset">http://mrl.cs.vsb.cz/eyedataset</a></p></blockquote>
<h3>실제로 받은 곳 (Kaggle 판)</h3>
<blockquote class="n-quote"><p>akashshingha850, MRL Eye Dataset (Kaggle). <a href="https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset">https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset</a> — Kaggle 표기 라이선스 MIT, 원본과 같은 84,898장을 awake / sleepy 폴더로 나눈 판</p></blockquote>
<h3>공식 bibtex (그대로)</h3>
<pre><code>@ARTICLE{Fusek2018433,
author={Fusek, R.},
title={Pupil localization using geodesic distance},
journal={Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics)},
year={2018},
volume={11241 LNCS},
pages={433-444},
doi={10.1007/978-3-030-03801-4_38},
document_type={Conference Paper},
}</code></pre>
<h3>이용 조건</h3>
<ul>
<li>공식 페이지: "The dataset is publically available" — 별도 라이선스 문구 없음 → 논문 인용으로 출처 표기</li>
<li>팀 규칙: MRL 원본 · 학습된 <code>.pt</code> 는 GitHub · zip 에 올리지 않고 구글 드라이브로만 공유</li>
</ul>
<hr/>
<h2>2. 공식 페이지로 확인한 데이터 설명</h2>
<ul>
<li>만든 곳: 체코 VŠB – 오스트라바 공과대학교 MRL 연구실 (문의: Radovan Fusek). 운전자 행동 연구에서 실제 환경으로 모은 데이터</li>
<li><b>적외선 사진</b>, 저해상도 · 고해상도, 여러 조명 · 여러 장비로 촬영</li>
<li><b>37명 (남 33 · 여 4), 84,898장</b>, 동공 위치 주석 약 15,000장 별도 제공</li>
<li>눈 사진은 <b>HOG + SVM 눈 검출기</b>로 잘라 낸 것</li>
</ul>
<h3>파일 이름 칸의 뜻 (공식)</h3>
<p><code>s0001_00001_0_0_0_0_0_01.png</code> = 피험자 _ 사진 번호 _ 성별 _ 안경 _ 눈 상태 _ 반사 _ 조명 _ 센서</p>
<div class="n-tw"><table class="n-table"><thead><tr><th>칸</th><th>값</th></tr></thead><tbody><tr><td>성별</td><td>0 남 · 1 여</td></tr><tr><td>안경</td><td>0 없음 · 1 있음</td></tr><tr><td><b>눈 상태</b></td><td><b>0 감음 · 1 뜨</b></td></tr><tr><td>반사</td><td>0 없음 · 1 작음 · 2 큼</td></tr><tr><td>조명</td><td>0 나쁨 · 1 좋음</td></tr><tr><td>센서</td><td>01 Intel RealSense RS 300 (640×480) · 02 IDS Imaging (1280×1024) · 03 Aptina (752×480)</td></tr></tbody></table></div>
<hr/>
<h2>3. 우리 확인 결과와 맞춰 본 것</h2>
<ul>
<li>노트북에서 "통상 알려진 규칙"으로 추정했던 칸 뜻이 공식 설명과 <b>같음</b> (폴더 라벨로 확인한 눈 상태도 일치: sleepy = 0, awake = 1, 불일치 0장)</li>
<li>센서 02 사진이 가장 컨던 이유 (중간값 126px) → 1280×1024 고해상도 장비</li>
<li>사진마다 자르는 범위가 조금씩 다르던 이유 → 사람이 자른 게 아니라 HOG + SVM 검출기가 자름 → 학습 때 <b>크기 ±15% · 위치 ±5% 흔들기</b> 증강을 넣는 근거</li>
<li>⚠️ 성별 수가 다름: 공식 설명은 <b>남 33 · 여 4</b>, 파일 이름으로 센 피험자별 성별은 <b>남 32 · 여 5</b> → 한 명이 다르게 적혀 있음. 성별 수를 말할 때는 공식 값을 쓰고, 학습에는 성별을 쓰지 않으므로 영향 없음</li>
<li>적외선 사진 ↔ 우리 폰은 컬러 사진 → 서버에서 흑백 · 사진마다 정규화 (<code>services/eye_preprocess.py</code> 의 <code>prep_eye</code>)</li>
</ul>
