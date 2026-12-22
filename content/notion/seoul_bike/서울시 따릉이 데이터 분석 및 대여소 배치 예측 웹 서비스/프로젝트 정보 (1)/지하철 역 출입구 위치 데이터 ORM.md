---
id: 5958f1a411a483c8afd1016985643be7
제목: 지하철 역 출입구 위치 데이터 ORM
아이콘: 📁
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 7538f1a411a4826a90c0876085e43dde
형식: html
---

<p>지하철 역 출입구 위치 데이터 ORM을 진행해주시기 바랍니다.</p>
<p>ORM은 계속 진행했던 <code>/models/models.py</code>에 MySQL에 저장할 테이블의 구조를 작성한 클래스를 정의한 후, <code>collect_*.py</code>에 코드를 추가하여 데이터를 MySQL에 적재하는 것을 의미합니다.</p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>첫 번째</b>로, <a href="https://data.seoul.go.kr/dataList/OA-21232/S/1/datasetView.do?tab=A">https://data.seoul.go.kr/dataList/OA-21232/S/1/datasetView.do?tab=A</a> 사이트에서 API 키를 발급 받아 <code>.env</code> 파일에 아래의 코드를 추가합니다.</p>
<pre><code>INFRA_SUBWAY_KEY=발급_받은_API_키</code></pre>
<p><b>두 번째</b>로, <code>/models/models.py</code>에 <code>InfraSubway</code> 클래스를 정의하여 <code>infra_subway</code> 테이블을 생성합니다. 이때, 주요 칼럼들은 위 사이트에 접속하여 미리보기 → OpenAPI → 출력값을 활용하면 됩니다.</p>
<p><b>세 번째</b>로, <code>/data/collect_infra.py</code>에 발급 받은 API 키를 활용하여 생성한 테이블에 데이터를 적재하는 코드를 추가합니다.</p>
<p><b>마지막</b>으로, MySQL에서 적재된 데이터를 확인하고, <span class="n-mention">@eunbi P</span>에게 <code>/models/models.py</code>, <code>.env</code>,<code>/data/collect_infra.py</code>파일을 전달하면, <span class="n-mention">@eunbi P</span>가 이 데이터를 가지고 이어서 코딩을 진행할 예정입니다. <u>순차적으로 진행해야하는 상황이니 꼼꼼하지만 빠르게 코딩해서 전달해주면 됩니다.</u></p></div></div>
