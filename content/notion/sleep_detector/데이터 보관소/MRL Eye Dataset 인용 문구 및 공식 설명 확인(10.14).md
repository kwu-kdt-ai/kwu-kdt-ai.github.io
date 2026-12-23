---
id: cd38f1a411a482e597a101f6487025ac
제목: MRL Eye Dataset 인용 문구 및 공식 설명 확인(10.14)
아이콘: ✅
상위_페이지_id: 7b08f1a411a4826395f981d159319293
순서: 1680
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<h3>요약</h3>
<ul>
<li>MRL Eye Dataset은 데이터 페이지가 안내하는 <b>Fusek (2018) ISVC 논문</b>으로 인용</li>
<li>공식 페이지에는 [공개] 표기만 있고 별도 라이선스 문구 없음</li>
<li>실제로 내려받은 Kaggle 판도 함께 표기</li>
</ul></div></div>
<ul>
<li><a href="https://mrl.cs.vsb.cz/eyedataset.html">MRL Eye Dataset 공식 페이지</a>, <a href="https://mrl.cs.vsb.cz/publications/fusek_isvc2018.bib">공식 BibTeX</a></li>
<li><code>notebooks/eye_cnn.ipynb</code>의 MRL 데이터 확인 (10.14 Colab 실행 결과)</li>
</ul>
<hr/>
<h2>1️⃣ 인용 문구</h2>
<h3>논문</h3>
<p>데이터 페이지가 상세 설명의 출처로 안내하는 논문</p>
<blockquote class="n-quote"><p>Fusek, R. (2018). Pupil localization using geodesic distance. In <i>Advances in Visual Computing (ISVC 2018)</i>, Lecture Notes in Computer Science, vol. 11241, pp. 433–444. Springer. <a href="https://doi.org/10.1007/978-3-030-03801-4_38">https://doi.org/10.1007/978-3-030-03801-4_38</a></p></blockquote>
<h3>데이터셋</h3>
<blockquote class="n-quote"><p>Fusek, R. MRL Eye Dataset. MRL, VŠB – Technical University of Ostrava. <a href="http://mrl.cs.vsb.cz/eyedataset">http://mrl.cs.vsb.cz/eyedataset</a></p></blockquote>
<h3>Kaggle 판 (실제 다운로드 경로)</h3>
<blockquote class="n-quote"><p>akashshingha850, MRL Eye Dataset (Kaggle). <a href="https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset">https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset</a></p></blockquote>
<ul>
<li>Kaggle 표기 라이선스는 MIT</li>
<li>원본과 같은 84,898장을 awake / sleepy 폴더로 나눈 판</li>
</ul>
<details class="n-toggle"><summary><h3>공식 BibTeX (원문 그대로)</h3></summary><div class="n-tb"><pre><code>@ARTICLE{Fusek2018433,
author={Fusek, R.},
title={Pupil localization using geodesic distance},
journal={Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics)},
year={2018},
volume={11241 LNCS},
pages={433-444},
doi={10.1007/978-3-030-03801-4_38},
document_type={Conference Paper},
}</code></pre></div></details>
<h3>이용 조건</h3>
<ul>
<li>공식 페이지에는 "The dataset is publically available" 표기만 있고 별도 라이선스 문구 없음 ⇒ 논문 인용으로 출처 표기</li>
</ul>
<p><span style="background:rgba(120,120,120,.12);">⚠️ </span><span style="background:rgba(120,120,120,.12);"><b>팀 규칙</b></span><span style="background:rgba(120,120,120,.12);"> | MRL 원본과 학습된 </span><span style="background:rgba(120,120,120,.12);"><code>.pt</code></span><span style="background:rgba(120,120,120,.12);"> 파일은 GitHub 및 zip에 올리지 않고 구글 드라이브로만 공유</span></p>
<hr/>
<h2>2️⃣ 공식 데이터 설명</h2>
<ul>
<li><b>제작</b>: 체코 VŠB – 오스트라바 공과대학교 MRL 연구실 (문의: Radovan Fusek), 운전자 행동 연구를 위해 실제 환경에서 수집</li>
<li><b>촬영</b>: <b>적외선 사진</b>, 저해상도와 고해상도, 여러 조명과 여러 장비로 촬영</li>
<li><b>규모</b>: <b>37명 (남 33, 여 4), 84,898장</b>, 동공 위치 주석 약 15,000장 별도 제공</li>
<li><b>눈 영역 추출</b>: <b>HOG + SVM 눈 검출기</b>로 잘라 낸 사진</li>
</ul>
<h3>파일 이름 규칙 (공식)</h3>
<ul>
<li><b>예시</b>: <code>s0001_00001_0_0_0_0_0_01.png</code></li>
<li><b>순서</b>: 피험자 _ 사진 번호 _ 성별 _ 안경 _ 눈 상태 _ 반사 _ 조명 _ 센서</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>값</b></th></tr></thead><tbody><tr><th><b>성별</b></th><td>0 남 / 1 여</td></tr><tr><th><b>안경</b></th><td>0 없음 / 1 있음</td></tr><tr><th><b>눈 상태</b></th><td><b>0 감음 / 1 뜸</b></td></tr><tr><th><b>반사</b></th><td>0 없음 / 1 작음 / 2 큼</td></tr><tr><th><b>조명</b></th><td>0 나쁨 / 1 좋음</td></tr><tr><th><b>센서</b></th><td>  • 01 Intel RealSense RS 300 (640×480)<br/>  • 02 IDS Imaging (1280×1024)<br/>  • 03 Aptina (752×480)</td></tr></tbody></table></div>
<hr/>
<h2>3️⃣ 확인 결과 대조</h2>
<ul>
<li><b>파일 이름 규칙</b>: 노트북에서 통상 규칙으로 추정한 항목 의미가 공식 설명과 <b>일치</b> (폴더 라벨로 확인한 눈 상태도 일치: sleepy = 0, awake = 1, 불일치 0장)</li>
<li><b>센서 02 사진 크기</b>: 센서 02 사진이 가장 컸던 이유 (중간값 126px) ⇒ 1280×1024 고해상도 장비</li>
<li><b>자르는 범위 차이</b>: 사진마다 자르는 범위가 조금씩 다른 이유 ⇒ 사람이 아닌 HOG + SVM 검출기가 자름 ⇒ 학습 시 <b>크기 ±15%, 위치 ±5% 흔들기</b> 증강을 넣은 근거</li>
<li><b>적외선 ↔ 컬러</b>: 원본은 적외선 사진, 우리 폰은 컬러 사진 ⇒ 서버에서 흑백 변환 및 사진별 정규화 (<code>services/eye_preprocess.py</code>의 <code>prep_eye</code>)</li>
</ul>
<pre class="mermaid">flowchart LR
    A["폰 컬러 사진"] --&gt; B["서버 흑백 변환"]
    B --&gt; C["사진별 정규화 (prep_eye)"]</pre>
<p><span style="background:rgba(120,120,120,.12);">⚠️ </span><span style="background:rgba(120,120,120,.12);"><b>성별 수 불일치</b></span></p>
<ul>
<li>공식 설명은 <b>남 33, 여 4</b>, 파일 이름으로 센 피험자별 성별은 <b>남 32, 여 5</b> ⇒ 한 명이 다르게 기재됨</li>
<li>성별 수를 말할 때는 공식 값 사용, 학습에는 성별을 쓰지 않으므로 영향 없음</li>
</ul>
