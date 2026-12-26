---
id: d328f1a411a482e1a8b701cf740177a4
제목: 지하철 역 출입구 위치 데이터 ORM
아이콘: /notion/icons/table_gray.svg
상위_페이지_id: 43e8f1a411a480de981fd9aa7a726b3f
순서: 140
형식: html
---

<p>지하철 역 출입구 위치 데이터 ORM을 진행해주시기 바랍니다.</p>
<p>ORM은 계속 진행했던 <code>/models/models.py</code>에 MySQL에 저장할 테이블의 구조를 작성한 클래스를 정의한 후, <code>collect_*.py</code>에 코드를 추가하여 데이터를 MySQL에 적재하는 것을 의미합니다.</p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb">
<ul>
<li><b>첫 번째</b>
<ul>
<li><a href="https://data.seoul.go.kr/dataList/OA-21232/S/1/datasetView.do?tab=A">서울시 역사마스터 정보</a> 사이트에서 API 키 발급</li>
<li><code>.env</code> 파일에 아래의 코드 추가</li>
</ul>
</li>
</ul>
<pre><code>INFRA_SUBWAY_KEY=발급_받은_API_키</code></pre>
<ul>
<li><b>두 번째</b>
<ul>
<li><code>/models/models.py</code>에 <code>InfraSubway</code> 클래스를 정의하여 <code>infra_subway</code> 테이블 생성</li>
<li>주요 칼럼들은 위 사이트에 접속하여 미리보기 → OpenAPI → 출력값 활용</li>
</ul>
</li>
<li><b>세 번째</b>
<ul>
<li><code>/data/collect_infra.py</code>에 발급 받은 API 키를 활용하여 생성한 테이블에 데이터를 적재하는 코드 추가</li>
</ul>
</li>
<li><b>마지막</b>
<ul>
<li>MySQL에서 적재된 데이터 확인</li>
<li><span class="n-mention">@박은비</span>에게 <code>/models/models.py</code>, <code>.env</code>, <code>/data/collect_infra.py</code> 파일 전달</li>
<li><span class="n-mention">@박은비</span>가 이 데이터를 가지고 이어서 코딩 진행 예정</li>
<li><u>순차적으로 진행해야 하는 상황이므로 꼼꼼하지만 빠르게 코딩해서 전달</u></li>
</ul>
</li>
</ul></div></div>
