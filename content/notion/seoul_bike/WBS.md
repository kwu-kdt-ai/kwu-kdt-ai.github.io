---
id: 4428f1a411a481db92ccc01ab0611949
제목: WBS
아이콘: /notion/icons/list_gray.svg
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
순서: 80
형식: html
---

<h2>개요</h2>
<ul>
<li>팀 프로젝트 기간 07.06 ~ 08.03의 작업을 4단계, 작업 패키지 21개, 작업 88개로 분해</li>
<li>작업과 담당, 기간은 <a class="n-link" href="#seoul_bike/n/3288f1a411a480758c71cad770200331">프로젝트 일정 및 문서</a> DB의 행 기준 (같은 작업이 여러 날 이어진 행은 하나로 합친 기간)</li>
<li>주차별 목표와 마일스톤, 계획 대비 변경은 <a class="n-link" href="#seoul_bike/n/4428f1a411a48165ba7afcd1aa91d736">일정 계획</a>에 정리</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>기간</th><th>작업 패키지</th><th>작업 수</th></tr></thead><tbody><tr><td>1️⃣ 데이터 수집</td><td>07.06 ~ 07.18</td><td>공통 환경, 따릉이, 환경, 인구, 인프라 및 달력, 병합 및 적재</td><td>33</td></tr><tr><td>2️⃣ 모델링</td><td>07.13 ~ 07.29</td><td>Baseline, MLflow 및 Supabase, 피처 엔지니어링 및 EDA, 중간 점검(1) 피드백 반영, 1차 및 2차 튜닝, 앙상블</td><td>33</td></tr><tr><td>3️⃣ 웹 서비스</td><td>07.20 ~ 08.01</td><td>설계 및 협업 환경, 역할별 화면 구현, 중간 점검(2) 피드백 반영, 백엔드 및 연동, 디버깅 및 사용성 개선</td><td>17</td></tr><tr><td>4️⃣ 발표 준비</td><td>07.27 ~ 08.03</td><td>README, 발표 자료, 시연 영상</td><td>5</td></tr></tbody></table></div>
<pre class="mermaid">flowchart LR
    A["1️⃣ 데이터 수집&lt;br/&gt;07.06 ~ 07.18"] --&gt; B["2️⃣ 모델링&lt;br/&gt;07.13 ~ 07.29"]
    B --&gt; C["3️⃣ 웹 서비스&lt;br/&gt;07.20 ~ 08.01"]
    C --&gt; D["4️⃣ 발표 준비&lt;br/&gt;07.27 ~ 08.03"]</pre>
<h2>일정</h2>
<pre class="mermaid">gantt
    title 작업 패키지 일정
    dateFormat YYYY-MM-DD
    axisFormat %m/%d

    section 1️⃣ 데이터 수집
    공통 환경                 :a1, 2026-07-06, 2d
    따릉이 데이터             :a2, 2026-07-06, 6d
    환경 데이터               :a3, 2026-07-06, 3d
    인구 데이터               :a4, 2026-07-06, 3d
    인프라 및 달력 데이터     :a5, 2026-07-06, 6d
    병합 및 적재              :a6, 2026-07-08, 11d

    section 2️⃣ 모델링
    Baseline                  :b1, 2026-07-13, 5d
    MLflow 및 Supabase        :b2, 2026-07-13, 5d
    1차 튜닝                  :b3, 2026-07-14, 2d
    피처 엔지니어링 및 EDA    :b4, 2026-07-14, 16d
    중간 점검(1)              :milestone, m1, 2026-07-16, 0d
    중간 점검(1) 피드백 반영  :b5, 2026-07-16, 1d
    2차 튜닝                  :b6, 2026-07-18, 2d
    앙상블                    :b7, 2026-07-18, 9d

    section 3️⃣ 웹 서비스
    설계 및 협업 환경         :c1, 2026-07-20, 1d
    역할별 화면 구현          :c2, 2026-07-21, 2d
    중간 점검(2)              :milestone, m2, 2026-07-22, 0d
    중간 점검(2) 피드백 반영  :c3, 2026-07-23, 1d
    백엔드 및 연동            :c4, 2026-07-26, 3d
    디버깅 및 사용성 개선     :c5, 2026-07-27, 6d

    section 4️⃣ 발표 준비
    README                    :d1, 2026-07-27, 7d
    발표 자료                 :d2, 2026-07-28, 6d
    시연 영상                 :d3, 2026-08-02, 1d
    최종 발표                 :milestone, m3, 2026-08-03, 0d</pre>
<ul>
<li>앙상블은 일정 DB 기준 07.18 ~ 07.20 파이프라인 구축, 채널 공지 기준 07.26 Voting과 Stacking 완료 및 Test 데이터 최종 평가</li>
<li>백엔드 및 연동은 일정 DB 기준 07.26, 채널 공지 기준 07.28 새벽 완료</li>
</ul>
<h2>1️⃣ 데이터 수집</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>작업 패키지</th><th>WBS</th><th>작업</th><th>담당</th><th>기간</th></tr></thead><tbody><tr><td>1.1 공통 환경</td><td>1.1.1</td><td>전체 프로젝트 폴더 및 데이터베이스 생성</td><td>  • 권덕윤<br/>  • 김세호<br/>  • 박은비<br/>  • 장수연<br/>  • 전지혜</td><td>07.06</td></tr><tr><td></td><td>1.1.2</td><td>전체 데이터 수집 및 ORM 구현 코드 병합</td><td>장수연</td><td>07.06 ~ 07.07</td></tr><tr><td>1.2 따릉이 데이터</td><td>1.2.1</td><td>2024년 따릉이 대여 및 반납 이력 데이터 수집 및 ORM 구현</td><td>장수연</td><td>07.06</td></tr><tr><td></td><td>1.2.2</td><td>따릉이 대여소 위치 데이터 수집 및 ORM 구현</td><td>박은비</td><td>07.06</td></tr><tr><td></td><td>1.2.3</td><td>실시간 따릉이 대여소별 거치 데이터 수집 및 ORM 구현</td><td>박은비</td><td>07.06</td></tr><tr><td></td><td>1.2.4</td><td>2024년 따릉이 대여 및 반납 이력 데이터 전처리</td><td>장수연</td><td>07.08 ~ 07.11</td></tr><tr><td></td><td>1.2.5</td><td>따릉이 대여소 위치 데이터 전처리</td><td>장수연</td><td>07.08 ~ 07.11</td></tr><tr><td></td><td>1.2.6</td><td>2024년 따릉이 대여 및 반납 이력 데이터 수집</td><td>장수연</td><td>07.11</td></tr><tr><td></td><td>1.2.7</td><td>따릉이 데이터 병합</td><td>장수연</td><td>07.11</td></tr><tr><td>1.3 환경 데이터</td><td>1.3.1</td><td>2024년 환경 데이터 수집 및 ORM 구현</td><td>권덕윤</td><td>07.06 ~ 07.08</td></tr><tr><td></td><td>1.3.2</td><td>실시간 환경 데이터 수집 및 ORM 구현</td><td>김세호</td><td>07.06</td></tr><tr><td>1.4 인구 데이터</td><td>1.4.1</td><td>2024년 생활인구 데이터 수집 및 ORM 구현</td><td>전지혜</td><td>07.06 ~ 07.07</td></tr><tr><td></td><td>1.4.2</td><td>2024년 유동인구 데이터 수집 및 ORM 구현</td><td>전지혜</td><td>07.06</td></tr><tr><td></td><td>1.4.3</td><td>2024년 생활인구 데이터 전처리</td><td>김세호</td><td>07.08</td></tr><tr><td></td><td>1.4.4</td><td>2024년 유동인구 데이터 전처리</td><td>김세호</td><td>07.08</td></tr><tr><td></td><td>1.4.5</td><td>2024년 인구 데이터 병합</td><td>김세호</td><td>07.08</td></tr><tr><td>1.5 인프라 및 달력 데이터</td><td>1.5.1</td><td>공원 위치 데이터 수집 및 ORM 구현</td><td>권덕윤</td><td>07.06</td></tr><tr><td></td><td>1.5.2</td><td>대학교 위치 데이터 수집 및 ORM 구현</td><td>장수연</td><td>07.06</td></tr><tr><td></td><td>1.5.3</td><td>대한민국 공휴일 데이터 수집 및 ORM 구현</td><td>장수연</td><td>07.06</td></tr><tr><td></td><td>1.5.4</td><td>직장 위치 데이터 수집 및 ORM 구현</td><td>권덕윤</td><td>07.06 ~ 07.07</td></tr><tr><td></td><td>1.5.5</td><td>학교(초, 중, 고) 위치 데이터 수집 및 ORM 구현</td><td>박은비</td><td>07.06</td></tr><tr><td></td><td>1.5.6</td><td>하천 공간 데이터 수집 및 ORM 구현</td><td>박은비</td><td>07.07</td></tr><tr><td></td><td>1.5.7</td><td>지하철 역 출입구 위치 데이터 수집 및 ORM 구현</td><td>권덕윤</td><td>07.09</td></tr><tr><td></td><td>1.5.8</td><td>공원 위치 데이터 전처리</td><td>박은비</td><td>07.08 ~ 07.09</td></tr><tr><td></td><td>1.5.9</td><td>대학교 위치 데이터 전처리</td><td>박은비</td><td>07.08</td></tr><tr><td></td><td>1.5.10</td><td>대한민국 공휴일 데이터 전처리</td><td>장수연</td><td>07.08</td></tr><tr><td></td><td>1.5.11</td><td>직장 위치 데이터 전처리</td><td>박은비</td><td>07.08</td></tr><tr><td></td><td>1.5.12</td><td>학교(초, 중, 고) 위치 데이터 전처리</td><td>박은비</td><td>07.08 ~ 07.09</td></tr><tr><td></td><td>1.5.13</td><td>인프라 데이터 병합</td><td>장수연</td><td>07.08 ~ 07.11</td></tr><tr><td>1.6 병합 및 적재</td><td>1.6.1</td><td>전체 데이터 병합</td><td>장수연</td><td>07.08 ~ 07.11</td></tr><tr><td></td><td>1.6.2</td><td>2024년 따릉이 대여 및 반납 이력 데이터 데이터베이스 적재</td><td>장수연</td><td>07.13</td></tr><tr><td></td><td>1.6.3</td><td>2024년 따릉이 대여 이력 데이터 데이터베이스 재적재</td><td>장수연</td><td>07.17</td></tr><tr><td></td><td>1.6.4</td><td>데이터베이스 초기화</td><td>  • 권덕윤<br/>  • 김세호<br/>  • 박은비<br/>  • 장수연</td><td>07.18</td></tr></tbody></table></div>
<ul>
<li>대상 지역은 영등포구(여의도), 마포구, 송파구, 강서구(마곡지구) 4곳 (07.07 확정)</li>
<li>시간 단위는 대여소 × 1시간으로 통일 (07.08)</li>
</ul>
<h2>2️⃣ 모델링</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>작업 패키지</th><th>WBS</th><th>작업</th><th>담당</th><th>기간</th></tr></thead><tbody><tr><td>2.1 Baseline</td><td>2.1.1</td><td>피처(x), 타깃(y) 분리</td><td>  • 김세호<br/>  • 박은비<br/>  • 장수연</td><td>07.13</td></tr><tr><td></td><td>2.1.2</td><td>Train, Validation, Test 데이터 3분할</td><td>  • 김세호<br/>  • 박은비<br/>  • 장수연</td><td>07.13</td></tr><tr><td></td><td>2.1.3</td><td>평가 지표 함수 설정 및 기본 모델 학습 코드 작성</td><td>  • 김세호<br/>  • 박은비<br/>  • 장수연</td><td>07.13</td></tr><tr><td></td><td>2.1.4</td><td>전체 Baseline 코드 작성</td><td>장수연</td><td>07.13</td></tr><tr><td></td><td>2.1.5</td><td>전체 Baseline 코드 통합</td><td>장수연</td><td>07.17</td></tr><tr><td></td><td>2.1.6</td><td>Baseline 코드 기본 모델 MLflow 업로드</td><td>장수연</td><td>07.17</td></tr><tr><td>2.2 MLflow 및 Supabase</td><td>2.2.1</td><td>MLflow 업로드 코드 작성</td><td>장수연</td><td>07.13</td></tr><tr><td></td><td>2.2.2</td><td>MLflow 설정</td><td>  • 김세호<br/>  • 박은비<br/>  • 장수연<br/>  • 전지혜</td><td>07.14</td></tr><tr><td></td><td>2.2.3</td><td>MLflow 팀서버 세팅</td><td>장수연</td><td>07.14</td></tr><tr><td></td><td>2.2.4</td><td>Supabase Storage 연동</td><td>장수연</td><td>07.17</td></tr><tr><td>2.3 피처 엔지니어링 및 EDA</td><td>2.3.1</td><td>피처 엔지니어링</td><td>  • 권덕윤<br/>  • 김세호<br/>  • 박은비</td><td>07.14 ~ 07.16</td></tr><tr><td></td><td>2.3.2</td><td>피처 중요도 기반 삭제 피처 관리</td><td>김세호</td><td>07.16</td></tr><tr><td></td><td>2.3.3</td><td>피처 엔지니어링 기반 트러블 슈팅 및 EDA</td><td>  • 장수연<br/>  • 전지혜</td><td>07.15 ~ 07.29</td></tr><tr><td>2.4 중간 점검(1) 피드백 반영</td><td>2.4.1</td><td>중간 점검(1) 피드백 1, 2, 3, 4번 반영 Baseline 코드 수정</td><td>장수연</td><td>07.16</td></tr><tr><td></td><td>2.4.2</td><td>중간 점검(1) 피드백 5번 반영 Baseline 코드 수정</td><td>권덕윤</td><td>07.16</td></tr><tr><td></td><td>2.4.3</td><td>중간 점검(1) 피드백 6번 반영 Baseline 코드 수정</td><td>박은비</td><td>07.16</td></tr><tr><td>2.5 1차 하이퍼파라미터 튜닝</td><td>2.5.1</td><td>따릉이 대여 데이터 LightGBM 모델 하이퍼파라미터 튜닝</td><td>장수연</td><td>07.14</td></tr><tr><td></td><td>2.5.2</td><td>따릉이 대여 데이터 XGBoost 모델 하이퍼파라미터 튜닝</td><td>장수연</td><td>07.14</td></tr><tr><td></td><td>2.5.3</td><td>따릉이 반납 데이터 LightGBM 모델 하이퍼파라미터 튜닝</td><td>전지혜</td><td>07.14</td></tr><tr><td></td><td>2.5.4</td><td>따릉이 반납 데이터 XGBoost 모델 하이퍼파라미터 튜닝</td><td>전지혜</td><td>07.14</td></tr><tr><td></td><td>2.5.5</td><td>따릉이 데이터 Ridge 모델 하이퍼파라미터 튜닝</td><td>장수연</td><td>07.14 ~ 07.15</td></tr><tr><td></td><td>2.5.6</td><td>따릉이 데이터 Lasso 모델 하이퍼파라미터 튜닝</td><td>장수연</td><td>07.14 ~ 07.15</td></tr><tr><td></td><td>2.5.7</td><td>따릉이 데이터 ElasticNet 모델 하이퍼파라미터 튜닝</td><td>장수연</td><td>07.14 ~ 07.15</td></tr><tr><td></td><td>2.5.8</td><td>일반 따릉이 대여 및 반납 데이터 RandomForest 모델 하이퍼파라미터 튜닝</td><td>박은비</td><td>07.14 ~ 07.15</td></tr><tr><td></td><td>2.5.9</td><td>일반 따릉이 대여 및 반납 데이터 GradientBoosting 모델 하이퍼파라미터 튜닝</td><td>박은비</td><td>07.14 ~ 07.15</td></tr><tr><td></td><td>2.5.10</td><td>새싹 따릉이 대여 및 반납 데이터 RandomForest 모델 하이퍼파라미터 튜닝</td><td>박은비</td><td>07.14 ~ 07.15</td></tr><tr><td></td><td>2.5.11</td><td>새싹 따릉이 대여 및 반납 데이터 GradientBoosting 모델 하이퍼파라미터 튜닝</td><td>박은비</td><td>07.14 ~ 07.15</td></tr><tr><td>2.6 2차 하이퍼파라미터 튜닝</td><td>2.6.1</td><td>LightGBM 모델 하이퍼파라미터 튜닝</td><td>장수연</td><td>07.18</td></tr><tr><td></td><td>2.6.2</td><td>XGBoost 모델 하이퍼파라미터 튜닝</td><td>박은비</td><td>07.18</td></tr><tr><td></td><td>2.6.3</td><td>RandomForest 모델 하이퍼파라미터 튜닝</td><td>권덕윤</td><td>07.18</td></tr><tr><td></td><td>2.6.4</td><td>Ridge, Lasso, ElasticNet 모델 하이퍼파라미터 튜닝</td><td>김세호</td><td>07.18</td></tr><tr><td></td><td>2.6.5</td><td>모델 하이퍼파라미터 튜닝(2) 정리</td><td>  • 권덕윤<br/>  • 김세호<br/>  • 박은비<br/>  • 장수연</td><td>07.19</td></tr><tr><td>2.7 앙상블</td><td>2.7.1</td><td>앙상블 파이프라인 구축</td><td>장수연</td><td>07.18 ~ 07.20</td></tr></tbody></table></div>
<ul>
<li>1차 튜닝은 07.14 편성 기준 부스팅 모델, 트리 모델, 선형 모델 세 조로 진행</li>
<li>07.26 Voting과 Stacking 완료 후 Test 데이터로 최종 모델 평가 (채널 공지, 일정 DB 행 없음)</li>
</ul>
<h2>3️⃣ 웹 서비스</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>작업 패키지</th><th>WBS</th><th>작업</th><th>담당</th><th>기간</th></tr></thead><tbody><tr><td>3.1 설계 및 협업 환경</td><td>3.1.1</td><td>데이터 테이블 필드 설계(ERD)</td><td>  • 권덕윤<br/>  • 박은비<br/>  • 장수연</td><td>07.20</td></tr><tr><td></td><td>3.1.2</td><td>인증 구조 설정 및 역할별 접근 권한(RBAC) 합의</td><td>  • 권덕윤<br/>  • 박은비<br/>  • 장수연</td><td>07.20</td></tr><tr><td></td><td>3.1.3</td><td>GitHub 브랜치 생성</td><td>  • 권덕윤<br/>  • 김세호<br/>  • 박은비<br/>  • 장수연<br/>  • 전지혜</td><td>07.20</td></tr><tr><td>3.2 역할별 화면 구현</td><td>3.2.1</td><td>일반 회원(user) 페이지 구현</td><td>장수연</td><td>07.21 ~ 07.22</td></tr><tr><td></td><td>3.2.2</td><td>기사(driver) 페이지 구현</td><td>  • 김세호<br/>  • 장수연</td><td>07.21 ~ 07.22</td></tr><tr><td></td><td>3.2.3</td><td>관리자(admin) 페이지 구현</td><td>  • 권덕윤<br/>  • 장수연</td><td>07.21 ~ 07.22</td></tr><tr><td></td><td>3.2.4</td><td>전체 헤더(header) 구현</td><td>박은비</td><td>07.21 ~ 07.22</td></tr><tr><td></td><td>3.2.5</td><td>전체 페이지 모의 데이터 연결 및 통합</td><td>장수연</td><td>07.22</td></tr><tr><td>3.3 중간 점검(2) 피드백 반영</td><td>3.3.1</td><td>중간 점검(2) 피드백 반영 일반 회원(user) 페이지 구현</td><td>장수연</td><td>07.23</td></tr><tr><td></td><td>3.3.2</td><td>중간 점검(2) 피드백 반영 기사(driver) 페이지 구현</td><td>김세호</td><td>07.23</td></tr><tr><td></td><td>3.3.3</td><td>중간 점검(2) 피드백 반영 관리자(admin) 페이지 구현</td><td>  • 권덕윤<br/>  • 장수연</td><td>07.23</td></tr><tr><td></td><td>3.3.4</td><td>중간 점검(2) 피드백 반영 전체 헤더(header) 구현</td><td>박은비</td><td>07.23</td></tr><tr><td>3.4 백엔드 및 연동</td><td>3.4.1</td><td>FastAPI 기반 백엔드</td><td>장수연</td><td>07.26</td></tr><tr><td></td><td>3.4.2</td><td>모델 서빙</td><td>장수연</td><td>07.26</td></tr><tr><td></td><td>3.4.3</td><td>프론트 백엔드 연결</td><td>장수연</td><td>07.26</td></tr><tr><td></td><td>3.4.4</td><td>카카오 맵 API 연결</td><td>장수연</td><td>07.26</td></tr><tr><td>3.5 디버깅 및 사용성 개선</td><td>3.5.1</td><td>전체 웹 서비스 디버깅 및 사용성 개선</td><td>  • 박은비<br/>  • 장수연</td><td>07.27 ~ 08.01</td></tr></tbody></table></div>
<ul>
<li>07.20부터 GitHub 기능 브랜치와 PR로 협업, 07.28 통합 코드를 저장소에 업로드</li>
<li>로그인 및 회원가입 화면은 07.21 전지혜 담당으로 배정 (DM 기록, 일정 DB 행 없음)</li>
</ul>
<h2>4️⃣ 발표 준비</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>작업 패키지</th><th>WBS</th><th>작업</th><th>담당</th><th>기간</th></tr></thead><tbody><tr><td>4.1 README</td><td>4.1.1</td><td>README 파일 작성</td><td>장수연</td><td>07.27 ~ 08.02</td></tr><tr><td>4.2 발표 자료</td><td>4.2.1</td><td>발표 PPT 데이터베이스 및 API 설계 내용 정리</td><td>권덕윤</td><td>07.28 ~ 07.29</td></tr><tr><td></td><td>4.2.2</td><td>발표 PPT 화면 및 기능 구현 내용 정리</td><td>박은비</td><td>07.28 ~ 07.29</td></tr><tr><td></td><td>4.2.3</td><td>발표 PPT 제작</td><td>장수연</td><td>07.28 ~ 08.02</td></tr><tr><td>4.3 시연 영상</td><td>4.3.1</td><td>프로젝트 시연 동영상 촬영 및 제작</td><td>박은비</td><td>08.02</td></tr></tbody></table></div>
<ul>
<li>07.28 발표 내용 정리 분담 중 김세호(ORM 구조, MLflow 기록, 앙상블 방식, 최종 테스트)와 전지혜(EDA 기대효과, 개선사항, 향후 계획) 몫은 일정 DB 행 없음 (채널 기록)</li>
<li>팀원 회고는 07.30 작성 요청, 08.02 12:00 마감</li>
<li>08.03 최종 발표</li>
</ul>
<h2>관련 문서</h2>
<ul>
<li><a class="n-link" href="#seoul_bike/n/3288f1a411a480758c71cad770200331">프로젝트 일정 및 문서</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a48165ba7afcd1aa91d736">일정 계획</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a4819b885dfb29d29d28f4">데일리 스크럼</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a481f2b3c0cf1bd31ffaca">회의록</a></li>
</ul>
