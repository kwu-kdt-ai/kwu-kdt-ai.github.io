---
id: 4428f1a411a481e7890cf11e07f62705
제목: Data 모델링
아이콘: /notion/icons/database_gray.svg
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
순서: 120
형식: html
---

<h2>개요</h2>
<ul>
<li>서비스 테이블 7개와 머신러닝 마스터 테이블, 수집 원본 테이블로 나눠 설계 (ORM 테이블 30개)</li>
<li>수집 원본은 그대로 두고 마스터 테이블로 합쳐 학습에 사용, 서비스 테이블은 웹 서비스 동작에 사용</li>
<li>컬럼 타입, 제약 조건, 인덱스, 상태 변화는 <a class="n-link" href="#seoul_bike/n/4428f1a411a4817b9c72ff9c3161f820">DB 설계서</a>에 정리</li>
</ul>
<pre class="mermaid">flowchart LR
    A[("1️⃣ 수집 원본&lt;br/&gt;대여 이력, 기상, 인구, 인프라")] --&gt; B["2️⃣ total_master.py&lt;br/&gt;대여소 × 1시간 결합"]
    B --&gt; C[("3️⃣ 머신러닝 마스터&lt;br/&gt;demand_prediction_master_2024")]
    C --&gt; D["4️⃣ 학습과 서빙 피처"]
    E[("실시간 수집&lt;br/&gt;rt_weather, rt_air, rt_bike_status")] --&gt; D
    E --&gt; F["init_tables.py&lt;br/&gt;재고 초기값"]
    F --&gt; G[("서비스 테이블 7개")]</pre>
<h2>서비스 테이블</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>테이블</th><th>엔티티</th><th>주요 컬럼</th><th>갱신 주체</th></tr></thead><tbody><tr><td><code>account</code></td><td>회원</td><td>  • <code>login_id</code> (고유)<br/>  • <code>role</code> (admin, driver, user)<br/>  • <code>district_id</code> (기사 담당 자치구)<br/>  • <code>is_active</code> (탈퇴 시 false)</td><td>회원가입, 프로필</td></tr><tr><td><code>station_loc</code></td><td>대여소</td><td>  • <code>station_id</code><br/>  • 좌표, 자치구, 행정동<br/>  • 기상청 격자 좌표</td><td>수집 스크립트</td></tr><tr><td><code>station_stock</code></td><td>대여소 재고</td><td>  • 정원(거치대 수)<br/>  • 일반, 새싹, 고장 자전거 수</td><td>대여, 반납, 지시서 완료 트랜잭션</td></tr><tr><td><code>rental</code></td><td>대여</td><td>  • 대여, 반납 대여소<br/>  • 자전거 ID와 종류<br/>  • 상태 (대여중, 완료)<br/>  • 이동 거리, 이용 시간, 탄소 절감량</td><td>일반 회원 대여와 반납</td></tr><tr><td><code>dispatch</code></td><td>지시서</td><td>  • 수거, 배치 대여소<br/>  • 일반, 새싹 수량<br/>  • 담당 기사, 지시 관리자<br/>  • 상태 (대기, 진행중, 완료)<br/>  • 긴급 여부, 지시 종류 (일반, 고장수거)</td><td>관리자 발송, 기사 수행</td></tr><tr><td><code>report</code></td><td>고장 신고</td><td>  • 자전거 ID<br/>  • 신고 대여소, 신고 회원<br/>  • 고장 내용</td><td>일반 회원 신고</td></tr><tr><td><code>favorite_station</code></td><td>즐겨찾기</td><td>  • 회원<br/>  • 대여소</td><td>일반 회원</td></tr></tbody></table></div>
<h2>서비스 ERD</h2>
<pre class="mermaid">erDiagram
    account ||--o{ rental : "대여"
    account ||--o{ dispatch : "지시 및 수행"
    account ||--o{ report : "신고"
    account ||--o{ favorite_station : "즐겨찾기"
    station_loc ||--|| station_stock : "재고"
    station_loc ||--o{ rental : "대여 및 반납"
    station_loc ||--o{ dispatch : "수거 및 배치"
    station_loc ||--o{ report : "신고 대여소"
    station_loc ||--o{ favorite_station : "대상"
    report |o--o{ dispatch : "고장 수거"
    account {
        int id PK
        string login_id UK
        string role
        int district_id
    }
    station_loc {
        string station_id PK
        string district
        string admin_dong
    }
    station_stock {
        string station_id PK, FK
        int capacity
        int general_bike_cnt
        int sprout_bike_cnt
        int broken_bike_cnt
    }
    rental {
        int id PK
        int user_id FK
        string rent_station_id FK
        string return_station_id FK
        string status
    }
    dispatch {
        int id PK
        string from_station_id FK
        string to_station_id FK
        int driver_id FK
        int ordered_by FK
        int report_id FK
        string status
        string order_type
    }
    report {
        int id PK
        string station_id FK
        int reported_by FK
        string bike_id
    }
    favorite_station {
        int id PK
        int user_id FK
        string station_id FK
    }</pre>
<h2>주요 관계</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>관계</th><th>카디널리티</th><th>설명</th></tr></thead><tbody><tr><td><code>account</code> ⇒ <code>rental</code></td><td>1 : N</td><td>한 회원이 여러 번 대여 (동시에는 한 대)</td></tr><tr><td><code>account</code> ⇒ <code>dispatch</code></td><td>1 : N</td><td>관리자가 지시하고 기사 한 명이 여러 지시서 수행 (두 개의 외래키)</td></tr><tr><td><code>account</code> ⇒ <code>report</code></td><td>1 : N</td><td>한 회원이 여러 번 고장 신고</td></tr><tr><td><code>account</code> ⇒ <code>favorite_station</code></td><td>1 : N</td><td>한 회원이 여러 대여소 즐겨찾기</td></tr><tr><td><code>station_loc</code> ⇒ <code>station_stock</code></td><td>1 : 1</td><td>대여소마다 재고 하나</td></tr><tr><td><code>station_loc</code> ⇒ <code>rental</code></td><td>1 : N</td><td>대여 대여소와 반납 대여소로 두 번 참조</td></tr><tr><td><code>station_loc</code> ⇒ <code>dispatch</code></td><td>1 : N</td><td>수거 대여소와 배치 대여소로 두 번 참조</td></tr><tr><td><code>station_loc</code> ⇒ <code>report</code></td><td>1 : N</td><td>한 대여소에 여러 고장 신고</td></tr><tr><td><code>report</code> ⇒ <code>dispatch</code></td><td>1 : N</td><td>고장 수거 지시서가 묶음의 대표 신고와 연결</td></tr></tbody></table></div>
<ul>
<li>고장 수거 지시서는 수거 대여소와 배치 대여소가 같고, 묶인 신고 건수를 수량으로 저장</li>
<li><span style="background:rgba(120,120,120,.12);">⚠ </span><span style="background:rgba(120,120,120,.12);"><code>report.status</code></span><span style="background:rgba(120,120,120,.12);">는 v1.0 화면에서 쓰지 않고, 신고의 진행 상태는 연결된 지시서 상태로 판단</span></li>
</ul>
<h2>머신러닝 마스터 테이블</h2>
<ul>
<li><code>demand_prediction_master_2024</code>: 2024년 시간 × 대여소 단위 학습 테이블, 기본키 <code>(datetime_hr, station_id)</code></li>
<li>학습 데이터 규모는 2024년 대여 및 반납 이력 약 2,820만 행 중 4개 자치구 약 440만 건</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>그룹</th><th>컬럼 수</th><th>내용</th></tr></thead><tbody><tr><td>키</td><td>2</td><td><code>datetime_hr</code>, <code>station_id</code></td></tr><tr><td>타깃</td><td>4</td><td>일반, 새싹 대여 및 반납 건수</td></tr><tr><td>이용 패턴</td><td>22</td><td>이용 시간, 성별, 연령대별 대여 및 반납 건수</td></tr><tr><td>위치</td><td>3</td><td>자치구, 위도, 경도</td></tr><tr><td>인프라</td><td>7</td><td>지하철역, 직장, 교육시설, 공원, 하천 개수와 거리</td></tr><tr><td>기상</td><td>4</td><td>기온, 강수량, 적설량, 미세먼지</td></tr><tr><td>인구</td><td>14</td><td>유동인구, 생활인구 (총계와 연령대)</td></tr><tr><td>달력</td><td>3</td><td>공휴일, 요일, 주말</td></tr></tbody></table></div>
<pre class="mermaid">flowchart LR
    I[("infra_master&lt;br/&gt;대여소별 인프라")] --&gt; M[("demand_prediction_master_2024")]
    E[("env_master_2024&lt;br/&gt;시간별 기상")] --&gt; M
    P[("pop_master_2024&lt;br/&gt;시간, 자치구별 인구")] --&gt; M
    H[("korea_holidays&lt;br/&gt;공휴일")] --&gt; M
    R[("rent_history_2024&lt;br/&gt;대여 이력")] --&gt; M</pre>
<pre><code>예측 타깃
general_rent_cnt   일반 자전거 대여 건수
general_rtn_cnt    일반 자전거 반납 건수
sprout_rent_cnt    새싹 자전거 대여 건수
sprout_rtn_cnt     새싹 자전거 반납 건수</code></pre>
<h2>설계 결정</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>날짜</th><th>결정</th><th>내용</th></tr></thead><tbody><tr><td>07.06</td><td>데이터베이스 생성</td><td>  • MySQL <code>seoul_bike</code>, 문자셋 utf8mb4<br/>  • 데이터마다 ORM 모델을 정의하고 수집 스크립트로 적재</td></tr><tr><td>07.07</td><td>기상 데이터 기준</td><td>서울(108) 지점 값을 4개 자치구에 복제</td></tr><tr><td>07.07</td><td>하천 공간 데이터</td><td>  • 테이블 <code>infra_river</code><br/>  • 면 형태 SHP를 WKT 텍스트로 저장</td></tr><tr><td>07.08</td><td>시간 단위 통일</td><td>  • 모든 데이터를 1시간 단위로 통일<br/>  • 대여 이력은 대여소별 1시간 단위로 집계해 적재</td></tr><tr><td>07.20</td><td>서비스 ERD 초안</td><td>  • Account, DispatchOrder, Station, District, Bike 5개 테이블<br/>  • 자치구 내외 재배치는 출발, 도착 대여소로 판별</td></tr><tr><td>07.28</td><td>대여 기능 반영</td><td>  • 대여 테이블 추가로 ERD 변경<br/>  • 수요 예측 테이블을 따로 만들어 서비스와 연결</td></tr><tr><td>07.28</td><td>수집 테이블 재적재 방식</td><td>하천, 지하철 테이블은 DELETE 후 추가해 스키마와 기본키 보존</td></tr><tr><td>v1.0</td><td>최종 구조</td><td>  • 자치구는 테이블 대신 상수로 관리 (1 마포구, 2 강서구, 3 송파구, 4 영등포구)<br/>  • 자전거는 테이블 없이 <code>bike_id</code> 문자열로 기록<br/>  • 재고는 <code>station_stock</code>만 서비스가 관리하고 <code>rt_bike_status</code>는 스냅샷 로그로 보관</td></tr></tbody></table></div>
<h2>관련 문서</h2>
<ul>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a4817b9c72ff9c3161f820">DB 설계서</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a480de981fd9aa7a726b3f">데이터 보관소</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a481a8970ec69b717f1c8e">요구사항 명세서</a></li>
</ul>
