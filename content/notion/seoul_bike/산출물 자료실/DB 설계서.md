---
id: 4428f1a411a4817b9c72ff9c3161f820
제목: DB 설계서
아이콘: 🖤
상위_페이지_id: 43e8f1a411a480fa9df9e95817d771b5
순서: 530
형식: html
---

<h2>1️⃣ 개요</h2>
<ul>
<li>MySQL 사용, SQLAlchemy ORM(<code>models/models.py</code>)으로 테이블 정의</li>
<li>서비스 테이블과 머신러닝 테이블을 나눠 설계</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>테이블</th><th>역할</th></tr></thead><tbody><tr><td>서비스</td><td><code>account</code></td><td>회원 (관리자, 기사, 일반 회원)</td></tr><tr><td>서비스</td><td><code>station_loc</code></td><td>대여소 기본 정보</td></tr><tr><td>서비스</td><td><code>station_stock</code></td><td>대여소 실시간 재고</td></tr><tr><td>서비스</td><td><code>rental</code></td><td>대여 및 반납 이력</td></tr><tr><td>서비스</td><td><code>dispatch</code></td><td>재배치 및 고장 수거 지시서</td></tr><tr><td>서비스</td><td><code>report</code></td><td>고장 신고</td></tr><tr><td>서비스</td><td><code>favorite_station</code></td><td>즐겨찾기 대여소</td></tr><tr><td>머신러닝</td><td><code>infra_master</code></td><td>대여소별 인프라 피처</td></tr><tr><td>머신러닝</td><td><code>env_master_2024</code></td><td>시간별 기상, 미세먼지</td></tr><tr><td>머신러닝</td><td><code>pop_master_2024</code></td><td>시간, 자치구별 유동 및 생활 인구</td></tr><tr><td>머신러닝</td><td><code>korea_holidays</code></td><td>2024년 공휴일</td></tr><tr><td>머신러닝</td><td><code>demand_prediction_master_2024</code></td><td>시간 × 대여소 학습용 마스터 (약 441만 행)</td></tr><tr><td>모니터링</td><td><code>demand_prediction_forecast</code></td><td>전일 실제 대여량 추정치와 백테스트 예측치 비교</td></tr></tbody></table></div>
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
        int district_id "기사 담당 구역 1~4"
        boolean is_active "탈퇴 시 false"
        datetime created_at
    }
    station_loc {
        string station_id PK
        string address_1
        decimal lat
        decimal lon
        string district "자치구"
        string admin_dong "행정동"
        int grid_x "기상청 격자 X"
        int grid_y "기상청 격자 Y"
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
        float distance_km
        int duration_min
        float carbon_reduction
    }
    report {
        int id PK
        string bike_id
        string station_id FK
        int reported_by FK
        string issue
        string status "수리대기, 해결완료"
    }
    dispatch {
        int id PK
        string from_station_id FK
        string to_station_id FK
        int general_qty
        int sprout_qty
        int driver_id FK
        int ordered_by FK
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
<li>고장 수거 지시서는 <code>report_id</code>로 대표 신고와 연결, 수거 대여소와 배치 대여소가 같음</li>
<li><code>favorite_station</code>은 회원과 대여소 조합이 중복되지 않도록 유니크 제약 적용</li>
</ul>
<h2>3️⃣ 테이블 관계</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>관계</th><th>내용</th></tr></thead><tbody><tr><td><code>account</code> 1 : N <code>rental</code></td><td>한 회원이 여러 번 대여</td></tr><tr><td><code>account</code> 1 : N <code>dispatch</code></td><td>관리자가 지시, 기사 한 명이 여러 지시서 수행</td></tr><tr><td><code>account</code> 1 : N <code>report</code></td><td>한 회원이 여러 번 고장 신고</td></tr><tr><td><code>station_loc</code> 1 : 1 <code>station_stock</code></td><td>대여소마다 실시간 재고 하나</td></tr><tr><td><code>station_loc</code> 1 : N <code>rental</code></td><td>한 대여소에서 여러 번 대여 및 반납</td></tr><tr><td><code>station_loc</code> 1 : N <code>dispatch</code></td><td>한 대여소가 재배치 출발지 또는 도착지</td></tr><tr><td><code>station_loc</code> 1 : N <code>report</code></td><td>한 대여소에 여러 고장 신고 접수</td></tr><tr><td><code>report</code> 1 : N <code>dispatch</code></td><td>고장 수거 지시서가 대표 신고와 연결</td></tr></tbody></table></div>
<h2>4️⃣ 머신러닝 테이블 ERD</h2>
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
<li>피처 마스터에는 성별, 연령대별 대여 및 반납 건수와 인프라, 기상, 인구 피처가 함께 들어 있음</li>
<li>조회 속도를 위해 복합 인덱스 <code>ix_demand_prediction_master_2024_station_dt</code> 적용</li>
</ul>
<h2>5️⃣ 상태 변화</h2>
<h3>대여 (rental)</h3>
<pre class="mermaid">stateDiagram-v2
    state "대여중" as RENTING
    state "완료" as DONE
    [*] --&gt; RENTING: 대여 (출발 대여소 재고 1대 감소)
    RENTING --&gt; DONE: 반납 (반납 대여소 재고 1대 증가)
    DONE --&gt; [*]: 이동 거리, 이용 시간, 탄소 절감량 기록</pre>
<h3>지시서 (dispatch)</h3>
<pre class="mermaid">stateDiagram-v2
    state "대기" as WAIT
    state "진행중" as DOING
    state "완료" as DONE
    [*] --&gt; WAIT: 관리자 지시서 발송
    WAIT --&gt; DOING: 기사 수행 시작
    DOING --&gt; DONE: 기사 완료 처리 (QR 또는 ID)
    DONE --&gt; [*]: 재고 갱신</pre>
<ul>
<li>재배치 완료: 수거 대여소 재고 감소, 배치 대여소 재고 증가</li>
<li>고장 수거 완료: 고장 자전거 수 감소</li>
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
</ul>
