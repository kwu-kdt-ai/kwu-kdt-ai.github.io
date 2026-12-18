---
id: cd38f1a411a482e597a101f6487025ac
제목: MRL Eye Dataset 인용 문구 및 공식 설명 확인(10.14)
아이콘: ✅
상위_페이지_id: 7b08f1a411a4826395f981d159319293
순서: 1783
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p>MRL Eye Dataset 을 쓸 때는 데이터 페이지가 안내하는 <b>Fusek (2018) ISVC 논문</b>을 인용한다.</p>
<p>공식 페이지에는 "공개"라는 말만 있고 별도 라이선스 문구는 없다.</p>
<p>실제로 받은 Kaggle 판도 함께 적는다.</p>
</div></div>

- 확인한 곳: [MRL Eye Dataset 공식 페이지](https://mrl.cs.vsb.cz/eyedataset.html) · [공식 bibtex](https://mrl.cs.vsb.cz/publications/fusek_isvc2018.bib)
- 관련: 노트북 `notebooks/eye_cnn.ipynb` 1. MRL 데이터 확인 (10.14 Colab 실행 결과)

---

## 1. 인용 문구

### 논문 (데이터 페이지가 "자세한 내용은 이 논문을 보라"고 안내)

> Fusek, R. (2018). Pupil localization using geodesic distance. In *Advances in Visual Computing (ISVC 2018)*, Lecture Notes in Computer Science, vol. 11241, pp. 433–444. Springer. [https://doi.org/10.1007/978-3-030-03801-4\_38](https://doi.org/10.1007/978-3-030-03801-4_38)

### 데이터셋

> Fusek, R. MRL Eye Dataset. MRL, VŠB – Technical University of Ostrava. [http://mrl.cs.vsb.cz/eyedataset](http://mrl.cs.vsb.cz/eyedataset)

### 실제로 받은 곳 (Kaggle 판)

> akashshingha850, MRL Eye Dataset (Kaggle). [https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset](https://www.kaggle.com/datasets/akashshingha850/mrl-eye-dataset) — Kaggle 표기 라이선스 MIT, 원본과 같은 84,898장을 awake / sleepy 폴더로 나눈 판

### 공식 bibtex (그대로)

```txt
@ARTICLE{Fusek2018433,
author={Fusek, R.},
title={Pupil localization using geodesic distance},
journal={Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics)},
year={2018},
volume={11241 LNCS},
pages={433-444},
doi={10.1007/978-3-030-03801-4_38},
document_type={Conference Paper},
}
```

### 이용 조건

- 공식 페이지: "The dataset is publically available" — 별도 라이선스 문구 없음 → 논문 인용으로 출처 표기
- 팀 규칙: MRL 원본 · 학습된 `.pt` 는 GitHub · zip 에 올리지 않고 구글 드라이브로만 공유

---

## 2. 공식 페이지로 확인한 데이터 설명

- 만든 곳: 체코 VŠB – 오스트라바 공과대학교 MRL 연구실 (문의: Radovan Fusek). 운전자 행동 연구에서 실제 환경으로 모은 데이터
- **적외선 사진**, 저해상도 · 고해상도, 여러 조명 · 여러 장비로 촬영
- **37명 (남 33 · 여 4), 84,898장**, 동공 위치 주석 약 15,000장 별도 제공
- 눈 사진은 **HOG + SVM 눈 검출기**로 잘라 낸 것

### 파일 이름 칸의 뜻 (공식)

`s0001_00001_0_0_0_0_0_01.png` = 피험자 \_ 사진 번호 \_ 성별 \_ 안경 \_ 눈 상태 \_ 반사 \_ 조명 \_ 센서

| 칸 | 값 |
| --- | --- |
| 성별 | 0 남 · 1 여 |
| 안경 | 0 없음 · 1 있음 |
| **눈 상태** | **0 감음 · 1 뜨** |
| 반사 | 0 없음 · 1 작음 · 2 큼 |
| 조명 | 0 나쁨 · 1 좋음 |
| 센서 | 01 Intel RealSense RS 300 (640×480) · 02 IDS Imaging (1280×1024) · 03 Aptina (752×480) |

---

## 3. 우리 확인 결과와 맞춰 본 것

- 노트북에서 "통상 알려진 규칙"으로 추정했던 칸 뜻이 공식 설명과 **같음** (폴더 라벨로 확인한 눈 상태도 일치: sleepy = 0, awake = 1, 불일치 0장)
- 센서 02 사진이 가장 컨던 이유 (중간값 126px) → 1280×1024 고해상도 장비
- 사진마다 자르는 범위가 조금씩 다르던 이유 → 사람이 자른 게 아니라 HOG + SVM 검출기가 자름 → 학습 때 **크기 ±15% · 위치 ±5% 흔들기** 증강을 넣는 근거
- ⚠️ 성별 수가 다름: 공식 설명은 **남 33 · 여 4**, 파일 이름으로 센 피험자별 성별은 **남 32 · 여 5** → 한 명이 다르게 적혀 있음. 성별 수를 말할 때는 공식 값을 쓰고, 학습에는 성별을 쓰지 않으므로 영향 없음
- 적외선 사진 ↔ 우리 폰은 컬러 사진 → 서버에서 흑백 · 사진마다 정규화 (`services/eye_preprocess.py` 의 `prep_eye`)
