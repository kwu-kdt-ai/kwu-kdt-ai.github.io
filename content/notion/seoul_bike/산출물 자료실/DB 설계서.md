---
id: 4428f1a411a4817b9c72ff9c3161f820
제목: DB 설계서
아이콘: /notion/icons/database_gray.svg
상위_페이지_id: 43e8f1a411a480fa9df9e95817d771b5
순서: 510
형식: html
---

<blockquote class="n-quote"><p>MySQL <code>seoul_bike</code> 데이터베이스의 서비스, 머신러닝, 수집 테이블 구조와 관계</p></blockquote>
<h2>1️⃣ 개요</h2>
<ul>
<li>데이터베이스 <code>seoul_bike</code>, 문자셋 utf8mb4 (07.06 공통 환경 배포)</li>
<li>SQLAlchemy ORM(<code>models/models.py</code>)으로 테이블 30개 정의, 연결은 <code>database/db_connection.py</code></li>
<li>서비스 테이블과 머신러닝 테이블을 나눠 설계, 수집 원본은 그대로 두고 마스터 테이블로 합쳐 학습에 사용</li>
</ul>
<pre class="mermaid">flowchart LR
    RAW[("수집 원본 17개&lt;br/&gt;대여 이력, 기상, 인구, 인프라")] --&gt; TM["total_master.py"]
    TM --&gt; MS[("머신러닝 마스터&lt;br/&gt;infra_master&lt;br/&gt;demand_prediction_master_2024")]
    MS --&gt; ML["학습, 서빙 피처"]
    RT[("실시간 수집&lt;br/&gt;rt_weather, rt_air, rt_bike_status")] --&gt; ML
    RAW --&gt; INIT["init_tables.py&lt;br/&gt;재고 시딩"]
    RT --&gt; INIT
    INIT --&gt; SVC[("서비스 테이블 7개&lt;br/&gt;회원, 대여소, 재고, 대여, 지시서")]
    RT --&gt; MON[("demand_prediction_forecast&lt;br/&gt;모니터링")]</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>테이블</th><th>역할</th></tr></thead><tbody><tr><td>서비스</td><td><code>account</code></td><td>회원 (관리자, 기사, 일반 회원)</td></tr><tr><td>서비스</td><td><code>station_loc</code></td><td>대여소 기본 정보 (좌표, 자치구, 행정동, 기상청 격자)</td></tr><tr><td>서비스</td><td><code>station_stock</code></td><td>대여소 실시간 재고 (서비스가 직접 관리하는 유일한 재고)</td></tr><tr><td>서비스</td><td><code>rental</code></td><td>대여 및 반납 이력</td></tr><tr><td>서비스</td><td><code>dispatch</code></td><td>재배치 및 고장 수거 지시서</td></tr><tr><td>서비스</td><td><code>report</code></td><td>고장 신고</td></tr><tr><td>서비스</td><td><code>favorite_station</code></td><td>즐겨찾기 대여소</td></tr><tr><td>머신러닝</td><td><code>infra_master</code></td><td>대여소별 인프라 피처</td></tr><tr><td>머신러닝</td><td><code>env_master_2024</code></td><td>시간별 기상, 미세먼지</td></tr><tr><td>머신러닝</td><td><code>pop_master_2024</code></td><td>시간, 자치구별 유동 및 생활 인구</td></tr><tr><td>머신러닝</td><td><code>korea_holidays</code></td><td>2024년 공휴일</td></tr><tr><td>머신러닝</td><td><code>demand_prediction_master_2024</code></td><td>시간 × 대여소 학습용 마스터</td></tr><tr><td>모니터링</td><td><code>demand_prediction_forecast</code></td><td>전일 실제 대여량 추정치와 backtest 예측치 비교</td></tr></tbody></table></div>
<details class="n-toggle"><summary>수집 원본 테이블 17개</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>분류</th><th>테이블</th><th>내용</th></tr></thead><tbody><tr><td>대여 이력</td><td><code>rent_history_2024</code></td><td>2024년 시간, 대여소별 대여 및 반납 건수 (성별, 연령대 포함)</td></tr><tr><td>대여 이력</td><td><code>rent_history_2023</code></td><td>2023년 12월 25일 ~ 31일 패딩용 이력</td></tr><tr><td>실시간</td><td><code>rt_bike_status</code></td><td>대여소별 거치대 수, 거치 대수, 거치율 스냅샷</td></tr><tr><td>실시간</td><td><code>rt_weather</code></td><td>기온, 강수량, 습도</td></tr><tr><td>실시간</td><td><code>rt_air</code></td><td>미세먼지(PM10), 초미세먼지(PM2.5)</td></tr><tr><td>기상</td><td><code>hourly_temp_2024</code></td><td>2024년 시간별 기온</td></tr><tr><td>기상</td><td><code>hourly_precip_2024</code></td><td>2024년 시간별 강수량</td></tr><tr><td>기상</td><td><code>hourly_snow_2024</code></td><td>2024년 시간별 적설량</td></tr><tr><td>기상</td><td><code>hourly_air_2024</code></td><td>2024년 시간별 미세먼지</td></tr><tr><td>인구</td><td><code>pop_flow_2024</code></td><td>분기, 자치구별 유동인구 (성별, 연령대, 시간대, 요일)</td></tr><tr><td>인구</td><td><code>pop_living_2024</code></td><td>일자, 시간대, 자치구별 생활인구 (성별, 연령대)</td></tr><tr><td>인프라</td><td><code>infra_park</code></td><td>공원 위치와 정보</td></tr><tr><td>인프라</td><td><code>infra_school</code></td><td>초, 중, 고 위치</td></tr><tr><td>인프라</td><td><code>infra_univ</code></td><td>대학 위치</td></tr><tr><td>인프라</td><td><code>infra_business</code></td><td>사업체 등록 현황 (직장 위치)</td></tr><tr><td>인프라</td><td><code>infra_river</code></td><td>하천 공간 데이터 (WKT, LONGTEXT)</td></tr><tr><td>인프라</td><td><code>infra_subway</code></td><td>지하철 역사 위치</td></tr></tbody></table></div></div></details>
<h2>2️⃣ 서비스 테이블 ERD</h2>
<pre class="mermaid">erDiagram
    account ||--o{ rental : "대여"
    account ||--o{ report : "신고"
    account ||--o{ dispatch : "지시 및 수행"
    account ||--o{ favorite_station : "즐겨찾기"
    station_loc ||--|| station_stock : "재고"
    station_loc ||--o{ rental : "대여 및 반납 대여소"
    station_loc ||--o{ report : "신고 대여소"
    station_loc ||--o{ dispatch : "수거 및 배치 대여소"
    station_loc ||--o{ favorite_station : "즐겨찾기 대상"
    report |o--o{ dispatch : "고장 수거 지시"
    account {
        int id PK
        string login_id UK
        string password_hash
        string name
        string role "admin, driver, user"
        int district_id "기사 담당 자치구 1~4"
        string phone
        string email
        boolean is_active "탈퇴 시 false"
        datetime created_at
    }
    station_loc {
        string station_id PK
        string address_1
        string address_2
        decimal lat
        decimal lon
        string district "자치구"
        string admin_dong "행정동"
        int grid_x "기상청 격자 X"
        int grid_y "기상청 격자 Y"
        datetime created_at
    }
    station_stock {
        string station_id PK, FK
        int capacity "거치대 수"
        int general_bike_cnt
        int sprout_bike_cnt
        int broken_bike_cnt
        datetime updated_at
    }
    rental {
        int id PK
        int user_id FK
        string bike_id
        string bike_type "general, sprout"
        string rent_station_id FK
        string return_station_id FK
        string status "대여중, 완료"
        datetime rent_time
        datetime return_time
        float distance_km
        int duration_min
        float carbon_reduction
    }
    report {
        int id PK
        string bike_id
        string station_id FK
        int reported_by FK
        text issue
        string status "수리대기, 해결완료"
        datetime reported_at
    }
    dispatch {
        int id PK
        string from_station_id FK
        string to_station_id FK
        int general_qty
        int sprout_qty
        int driver_id FK
        int ordered_by FK
        datetime ordered_at
        datetime pickup_completed_at
        datetime dropoff_completed_at
        string status "대기, 진행중, 완료"
        boolean is_emergency
        string order_type "일반, 고장수거"
        int report_id FK
    }
    favorite_station {
        int id PK
        int user_id FK
        string station_id FK
    }</pre>
<ul>
<li><code>dispatch</code>는 관리자(<code>ordered_by</code>)와 기사(<code>driver_id</code>) 두 곳에서 <code>account</code> 참조</li>
<li>고장 수거 지시서는 수거 대여소와 배치 대여소가 같고, <code>report_id</code>로 묶음의 첫 신고와 연결</li>
<li>고장 수거 지시서의 <code>general_qty</code>에는 묶인 미배정 신고 건수 저장</li>
</ul>
<h2>3️⃣ 서비스 테이블 명세</h2>
<details class="n-toggle"><summary>account (회원)</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>id</code></td><td>INT</td><td>PK, 자동 증가</td><td>회원 번호</td></tr><tr><td><code>login_id</code></td><td>VARCHAR(50)</td><td>UNIQUE, NOT NULL, 인덱스</td><td>로그인 아이디</td></tr><tr><td><code>password_hash</code></td><td>VARCHAR(255)</td><td>NOT NULL</td><td>argon2 해시</td></tr><tr><td><code>name</code></td><td>VARCHAR(100)</td><td>NOT NULL</td><td>이름</td></tr><tr><td><code>role</code></td><td>VARCHAR(20)</td><td>NOT NULL, CHECK</td><td><code>admin</code>, <code>driver</code>, <code>user</code></td></tr><tr><td><code>district_id</code></td><td>INT</td><td>NULL 허용</td><td>기사 담당 자치구 (1~4)</td></tr><tr><td><code>phone</code></td><td>VARCHAR(30)</td><td>NULL 허용</td><td>전화번호</td></tr><tr><td><code>email</code></td><td>VARCHAR(255)</td><td>NULL 허용</td><td>이메일</td></tr><tr><td><code>is_active</code></td><td>BOOLEAN</td><td>NOT NULL, 기본 true</td><td>탈퇴 시 false (soft delete)</td></tr><tr><td><code>created_at</code></td><td>DATETIME</td><td>기본 현재 시각</td><td>가입일시</td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary>station_loc (대여소)</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>station_id</code></td><td>VARCHAR(50)</td><td>PK</td><td>대여소 ID</td></tr><tr><td><code>address_1</code>, <code>address_2</code></td><td>VARCHAR(255)</td><td>NULL 허용</td><td>주소</td></tr><tr><td><code>lat</code>, <code>lon</code></td><td>DECIMAL(10, 7)</td><td>NULL 허용</td><td>위도, 경도</td></tr><tr><td><code>district</code></td><td>VARCHAR(50)</td><td>NULL 허용</td><td>자치구</td></tr><tr><td><code>admin_dong</code></td><td>VARCHAR(50)</td><td>NULL 허용</td><td>행정동 (카카오 좌표 변환 API로 1회 역지오코딩)</td></tr><tr><td><code>grid_x</code>, <code>grid_y</code></td><td>INT</td><td>NULL 허용</td><td>기상청 격자 좌표</td></tr><tr><td><code>created_at</code></td><td>DATETIME</td><td>기본 현재 시각</td><td>수집일시</td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary>station_stock (재고)</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>station_id</code></td><td>VARCHAR(50)</td><td>PK, FK ⇒ station_loc</td><td>대여소 ID</td></tr><tr><td><code>capacity</code></td><td>INT</td><td>NOT NULL, 기본 0</td><td>거치대 수</td></tr><tr><td><code>general_bike_cnt</code></td><td>INT</td><td>NOT NULL, 0 이상</td><td>일반 자전거 수</td></tr><tr><td><code>sprout_bike_cnt</code></td><td>INT</td><td>NOT NULL, 0 이상</td><td>새싹 자전거 수</td></tr><tr><td><code>broken_bike_cnt</code></td><td>INT</td><td>NOT NULL, 0 이상</td><td>고장 자전거 수</td></tr><tr><td><code>updated_at</code></td><td>DATETIME</td><td>수정 시 자동 갱신</td><td>마지막 갱신 시각</td></tr></tbody></table></div>
<ul>
<li><code>init_tables.py</code>가 대여 이력의 일반, 새싹 비율과 <code>rt_bike_status</code> 현재 거치 대수로 초기값 시딩</li>
</ul></div></details>
<details class="n-toggle"><summary>rental (대여)</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>id</code></td><td>INT</td><td>PK, 자동 증가</td><td>대여 번호</td></tr><tr><td><code>user_id</code></td><td>INT</td><td>FK ⇒ account, 인덱스</td><td>회원</td></tr><tr><td><code>bike_id</code></td><td>VARCHAR(50)</td><td>NOT NULL</td><td>자전거 식별자 (QR 또는 ID 입력)</td></tr><tr><td><code>bike_type</code></td><td>VARCHAR(20)</td><td>NOT NULL</td><td><code>general</code>, <code>sprout</code></td></tr><tr><td><code>rent_station_id</code></td><td>VARCHAR(50)</td><td>FK ⇒ station_loc, NOT NULL</td><td>대여 대여소</td></tr><tr><td><code>return_station_id</code></td><td>VARCHAR(50)</td><td>FK ⇒ station_loc, NULL 허용</td><td>반납 대여소</td></tr><tr><td><code>status</code></td><td>VARCHAR(20)</td><td>기본 대여중</td><td>대여중, 완료</td></tr><tr><td><code>rent_time</code>, <code>return_time</code></td><td>DATETIME</td><td>-</td><td>대여, 반납 시각</td></tr><tr><td><code>distance_km</code></td><td>FLOAT</td><td>NULL 허용</td><td>두 대여소 사이 직선거리 (하버사인)</td></tr><tr><td><code>duration_min</code></td><td>INT</td><td>NULL 허용</td><td>이용 시간 (분)</td></tr><tr><td><code>carbon_reduction</code></td><td>FLOAT</td><td>NULL 허용</td><td>탄소 절감량 (거리 × 0.21 kg)</td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary>report (고장 신고)</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>id</code></td><td>INT</td><td>PK, 자동 증가</td><td>신고 번호</td></tr><tr><td><code>bike_id</code></td><td>VARCHAR(50)</td><td>NOT NULL</td><td>고장 자전거</td></tr><tr><td><code>station_id</code></td><td>VARCHAR(50)</td><td>FK ⇒ station_loc, 인덱스</td><td>신고 대여소</td></tr><tr><td><code>reported_by</code></td><td>INT</td><td>FK ⇒ account</td><td>신고 회원</td></tr><tr><td><code>issue</code></td><td>TEXT</td><td>NOT NULL</td><td>고장 내용</td></tr><tr><td><code>status</code></td><td>VARCHAR(20)</td><td>기본 수리대기</td><td>수리대기, 해결완료</td></tr><tr><td><code>reported_at</code></td><td>DATETIME</td><td>기본 현재 시각</td><td>신고 시각</td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary>dispatch (지시서)</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>id</code></td><td>INT</td><td>PK, 자동 증가</td><td>지시서 번호</td></tr><tr><td><code>from_station_id</code></td><td>VARCHAR(50)</td><td>FK ⇒ station_loc</td><td>수거 대여소</td></tr><tr><td><code>to_station_id</code></td><td>VARCHAR(50)</td><td>FK ⇒ station_loc</td><td>배치 대여소</td></tr><tr><td><code>general_qty</code></td><td>INT</td><td>0 이상</td><td>일반 자전거 수량 (고장 수거는 신고 건수)</td></tr><tr><td><code>sprout_qty</code></td><td>INT</td><td>0 이상</td><td>새싹 자전거 수량</td></tr><tr><td><code>driver_id</code></td><td>INT</td><td>FK ⇒ account</td><td>담당 기사</td></tr><tr><td><code>ordered_by</code></td><td>INT</td><td>FK ⇒ account, NOT NULL</td><td>지시 관리자</td></tr><tr><td><code>ordered_at</code></td><td>DATETIME</td><td>기본 현재 시각</td><td>지시 시각</td></tr><tr><td><code>pickup_completed_at</code></td><td>DATETIME</td><td>NULL 허용</td><td>수행 시작 시각</td></tr><tr><td><code>dropoff_completed_at</code></td><td>DATETIME</td><td>NULL 허용</td><td>완료 시각</td></tr><tr><td><code>status</code></td><td>VARCHAR(20)</td><td>기본 대기</td><td>대기, 진행중, 완료</td></tr><tr><td><code>is_emergency</code></td><td>BOOLEAN</td><td>기본 false</td><td>긴급 여부</td></tr><tr><td><code>order_type</code></td><td>VARCHAR(20)</td><td>기본 일반</td><td>일반, 고장수거</td></tr><tr><td><code>report_id</code></td><td>INT</td><td>FK ⇒ report, NULL 허용</td><td>연결된 대표 신고</td></tr></tbody></table></div></div></details>
<details class="n-toggle"><summary>favorite_station (즐겨찾기)</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>id</code></td><td>INT</td><td>PK, 자동 증가</td><td>즐겨찾기 번호</td></tr><tr><td><code>user_id</code></td><td>INT</td><td>FK ⇒ account, 인덱스</td><td>회원</td></tr><tr><td><code>station_id</code></td><td>VARCHAR(50)</td><td>FK ⇒ station_loc</td><td>대여소</td></tr></tbody></table></div>
<ul>
<li>회원과 대여소 조합 유니크 제약 (<code>uq_favorite_user_station</code>)</li>
</ul></div></details>
<h2>4️⃣ 제약 조건과 인덱스</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>이름</th><th>대상</th><th>목적</th></tr></thead><tbody><tr><td><code>ck_account_role</code></td><td><code>account.role</code></td><td>역할을 admin, driver, user로 제한</td></tr><tr><td><code>ck_station_stock_*_nonneg</code></td><td>일반, 새싹, 고장 자전거 수</td><td>재고 음수 방지</td></tr><tr><td><code>ck_dispatch_*_qty_nonneg</code></td><td>일반, 새싹 수량</td><td>지시 수량 음수 방지</td></tr><tr><td><code>uq_favorite_user_station</code></td><td>회원, 대여소</td><td>즐겨찾기 중복 방지</td></tr><tr><td><code>ix_demand_prediction_master_2024_station_dt</code></td><td>대여소, 시간</td><td>대여소 기준 lag 및 rolling 구간 조회 속도 개선</td></tr><tr><td><code>ix_rt_weather_region_measure_date</code></td><td>지역, 측정 시각</td><td>예측 시 가장 가까운 기상 관측치 조회</td></tr><tr><td><code>ix_rt_air_region_measure_date</code></td><td>지역, 측정 시각</td><td>예측 시 가장 가까운 미세먼지 관측치 조회</td></tr></tbody></table></div>
<ul>
<li>단일 인덱스: <code>account.login_id</code>, <code>rental.user_id</code>, <code>report.station_id</code>, <code>favorite_station.user_id</code>, <code>rt_bike_status.station_id</code>, <code>rt_bike_status.created_at</code>, <code>demand_prediction_master_2024.district</code></li>
</ul>
<h2>5️⃣ 테이블 관계</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>관계</th><th>내용</th></tr></thead><tbody><tr><td><code>account</code> 1 : N <code>rental</code></td><td>한 회원이 여러 번 대여</td></tr><tr><td><code>account</code> 1 : N <code>dispatch</code></td><td>관리자가 지시, 기사 한 명이 여러 지시서 수행</td></tr><tr><td><code>account</code> 1 : N <code>report</code></td><td>한 회원이 여러 번 고장 신고</td></tr><tr><td><code>account</code> 1 : N <code>favorite_station</code></td><td>한 회원이 여러 대여소 즐겨찾기</td></tr><tr><td><code>station_loc</code> 1 : 1 <code>station_stock</code></td><td>대여소마다 실시간 재고 하나</td></tr><tr><td><code>station_loc</code> 1 : 1 <code>infra_master</code></td><td>대여소마다 인프라 피처 하나</td></tr><tr><td><code>station_loc</code> 1 : N <code>rental</code></td><td>한 대여소에서 여러 번 대여 및 반납</td></tr><tr><td><code>station_loc</code> 1 : N <code>dispatch</code></td><td>한 대여소가 재배치 출발지 또는 도착지</td></tr><tr><td><code>station_loc</code> 1 : N <code>report</code></td><td>한 대여소에 여러 고장 신고 접수</td></tr><tr><td><code>report</code> 1 : N <code>dispatch</code></td><td>고장 수거 지시서가 대표 신고와 연결</td></tr></tbody></table></div>
<h2>6️⃣ 머신러닝 테이블 ERD</h2>
<pre class="mermaid">erDiagram
    station_loc ||--|| infra_master : "대여소 인프라 (FK)"
    station_loc ||..o{ demand_prediction_master_2024 : "station_id"
    infra_master ||..o{ demand_prediction_master_2024 : "인프라 피처"
    env_master_2024 ||..o{ demand_prediction_master_2024 : "기상 피처"
    pop_master_2024 ||..o{ demand_prediction_master_2024 : "인구 피처"
    korea_holidays ||..o{ demand_prediction_master_2024 : "공휴일 피처"
    infra_master {
        string station_id PK, FK
        int subway_cnt_300m
        int biz_cnt_300m
        int edu_cnt_500m
        int park_cnt_500m
        int river_cnt_1km
        float dist_subway
        float dist_river
    }
    env_master_2024 {
        int id PK
        datetime measure_date
        string region_name
        float pm10
        float temperature
        float precipitation
        float snowfall
    }
    pop_master_2024 {
        datetime datetime PK
        string district_name PK
        float flwpop_tot
        float lvgpop_tot
    }
    korea_holidays {
        date holiday_date PK
        string holiday_name
    }
    demand_prediction_master_2024 {
        datetime datetime_hr PK
        string station_id PK
        int general_rent_cnt "타깃"
        int sprout_rent_cnt "타깃"
        int general_rtn_cnt "타깃"
        int sprout_rtn_cnt "타깃"
        float temperature
        float pm10
        float flwpop_tot
        boolean is_holiday
        int day_of_week
    }</pre>
<ul>
<li>실선은 실제 외래키(<code>infra_master.station_id</code>), 점선은 <code>total_master.py</code>에서 결합할 때 쓰는 키 기준 관계</li>
<li>학습 데이터 규모: 2024년 4개 자치구 대여 데이터 약 440만 건 (07.17 기준)</li>
</ul>
<details class="n-toggle"><summary>demand_prediction_master_2024 컬럼 구성</summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>그룹</th><th>개수</th><th>컬럼</th></tr></thead><tbody><tr><td>키</td><td>2</td><td><code>datetime_hr</code>, <code>station_id</code></td></tr><tr><td>타깃</td><td>4</td><td>일반, 새싹 대여 및 반납 건수</td></tr><tr><td>이용 시간</td><td>2</td><td><code>total_use_min</code>, <code>avg_use_min</code></td></tr><tr><td>성별</td><td>6</td><td>대여, 반납별 남성, 여성, 미상 건수</td></tr><tr><td>연령대</td><td>14</td><td>대여, 반납별 10대 이하 ~ 60대 이상, 미상 건수</td></tr><tr><td>위치</td><td>3</td><td><code>district</code>, <code>lat</code>, <code>lon</code></td></tr><tr><td>인프라</td><td>7</td><td>300m 지하철역, 직장 수, 500m 교육시설, 공원 수, 1km 하천 수, 지하철역 및 하천 거리</td></tr><tr><td>기상</td><td>4</td><td>기온, 강수량, 적설량, 미세먼지</td></tr><tr><td>인구</td><td>14</td><td>유동인구, 생활인구 (총계, 10대 ~ 60대 이상)</td></tr><tr><td>달력</td><td>3</td><td><code>is_holiday</code>, <code>day_of_week</code>, <code>is_weekend</code></td></tr></tbody></table></div></div></details>
<h2>7️⃣ 모니터링 테이블</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>컬럼</th><th>타입</th><th>제약</th><th>설명</th></tr></thead><tbody><tr><td><code>target_date</code></td><td>DATE</td><td>PK</td><td>비교 대상 일자 (배치 실행 시점의 전일)</td></tr><tr><td><code>hour</code></td><td>INT</td><td>PK</td><td>0 ~ 23시</td></tr><tr><td><code>district_id</code></td><td>INT</td><td>PK</td><td>1 ~ 4 자치구, 0 서울시 전체</td></tr><tr><td><code>actual_total</code></td><td>INT</td><td>기본 0</td><td>실제 총 대여량 추정치 (일반 + 새싹)</td></tr><tr><td><code>predicted_total</code></td><td>INT</td><td>기본 0</td><td>표본 대여소 backtest를 실제 비율로 확대한 예측 총량</td></tr><tr><td><code>sample_station_cnt</code></td><td>INT</td><td>기본 0</td><td>backtest에 사용한 표본 대여소 수</td></tr><tr><td><code>computed_at</code></td><td>DATETIME</td><td>자동 갱신</td><td>배치 계산 시각</td></tr></tbody></table></div>
<h2>8️⃣ 상태 변화</h2>
<h3>대여 (rental)</h3>
<pre class="mermaid">stateDiagram-v2
    state "대여중" as RENTING
    state "완료" as DONE
    [*] --&gt; RENTING: 대여 (대여소 재고 1대 감소)
    RENTING --&gt; DONE: 반납 (반납 대여소 재고 1대 증가)
    DONE --&gt; [*]: 이동 거리, 이용 시간, 탄소 절감량 기록</pre>
<ul>
<li>한 회원은 동시에 한 대만 대여 가능, 이미 대여 중인 자전거는 다시 대여 불가</li>
<li>재고 감소는 "재고 1대 이상" 조건을 건 UPDATE 한 번으로 처리해 동시 요청에도 음수가 되지 않음</li>
<li>반납 시 대여 때와 같은 자전거 ID인지 확인</li>
</ul>
<h3>지시서 (dispatch)</h3>
<pre class="mermaid">stateDiagram-v2
    state "대기" as WAIT
    state "진행중" as DOING
    state "완료" as DONE
    [*] --&gt; WAIT: 관리자 지시서 발송 (담당 기사 필수)
    WAIT --&gt; DOING: 기사 수행 시작
    DOING --&gt; DONE: 기사 완료 처리 (QR 또는 ID)
    DONE --&gt; [*]: 재고 갱신</pre>
<ul>
<li>재배치 완료: 수거 대여소 재고 감소, 배치 대여소 재고 증가 (정원 초과 불가)</li>
<li>고장 수거 완료: 고장 자전거 수만 감소</li>
<li>기사 한 명이 동시에 진행할 수 있는 지시서는 하나 (같은 대여소 고장 수거 묶음은 함께 처리)</li>
</ul>
<h3>고장 신고 (report)</h3>
<pre class="mermaid">stateDiagram-v2
    state "미배정" as NONE
    state "대기" as WAIT
    state "수행 중" as DOING
    state "완료" as DONE
    [*] --&gt; NONE: 일반 회원 고장 신고
    NONE --&gt; WAIT: 관리자가 대여소 단위로 묶어 수거 지시서 발송
    WAIT --&gt; DOING: 기사 수행 시작
    DOING --&gt; DONE: 기사 수거 완료
    DONE --&gt; [*]</pre>
<ul>
<li>고장 신고 관리 화면의 진행 상태는 신고에 연결된 지시서 상태를 그대로 표시</li>
<li>이미 지시서가 나간 시점 이전의 신고는 함께 묶인 것으로 보고 다시 묶지 않음</li>
</ul>
<p><span style="background:rgba(120,120,120,.12);">⚠ </span><span style="background:rgba(120,120,120,.12);"><code>report.status</code></span><span style="background:rgba(120,120,120,.12);">(수리대기, 해결완료) 컬럼은 v1.0 화면 흐름에서 쓰지 않고, 진행 상태는 지시서 상태로 판단</span></p>
<h2>9️⃣ 자치구 코드</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><code>district_id</code></th><th>자치구</th></tr></thead><tbody><tr><td>0</td><td>서울시 전체 (모니터링 테이블 전용)</td></tr><tr><td>1</td><td>마포구</td></tr><tr><td>2</td><td>강서구</td></tr><tr><td>3</td><td>송파구</td></tr><tr><td>4</td><td>영등포구</td></tr></tbody></table></div>
<ul>
<li>자치구는 테이블이 아닌 상수(<code>serving/district.py</code>)로 관리, <code>station_loc.district</code> 이름과 일치</li>
</ul>
<h2>🔟 작업 기록</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>날짜</th><th>내용</th></tr></thead><tbody><tr><td>07.06</td><td><code>seoul_bike</code> 데이터베이스 생성, 각자 담당 데이터의 테이블 모델 정의 후 수집 스크립트 작성과 적재</td></tr><tr><td>07.07</td><td>DB 설계 및 ERD 작성 일정 공지 (07.09, 박은비 중심), 하천 테이블명 <code>infra_river</code> 확정</td></tr><tr><td>07.08</td><td><code>models.py</code> 테이블 정의 반복 수정</td></tr><tr><td>07.13</td><td>MySQL 전체 테이블 삭제 후 DB 덤프로 재적재</td></tr><tr><td>07.28</td><td>통합 코드에 서비스 테이블 생성 스크립트(<code>init_tables.py</code>) 포함, 하천과 지하철 테이블은 DELETE 후 추가하는 방식으로 바꿔 스키마와 PK 보존</td></tr><tr><td>07.28</td><td>발표 정리 분담: 권덕윤 배포 후 DB ERD와 주요 테이블, 김세호 ORM 구조와 데이터 로드 방식</td></tr><tr><td>07.30</td><td>권덕윤 API와 DB 발표 자료(ERD 추가 v3) 공유</td></tr></tbody></table></div>
<h2>관련 문서</h2>
<ul>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a480de981fd9aa7a726b3f">데이터 보관소</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a48020927cdc667671e81a">프로젝트 데이터베이스</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a480b09efbdb42b94f6486">데이터 베이스 초기화</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a4811c8caedc97edcd4195">시스템 아키텍처도</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a480cabdd7f718b440e3a2">API 명세서</a></li>
</ul>
