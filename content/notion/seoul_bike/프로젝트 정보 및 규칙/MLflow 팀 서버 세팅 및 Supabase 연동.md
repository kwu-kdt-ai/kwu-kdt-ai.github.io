---
id: 39c8f1a411a480e8958bee19c6c4d841
제목: MLflow 팀 서버 세팅 및 Supabase 연동
아이콘: 📁
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3348f1a411a48010ae12000bd984b513
순서: 6
---

<details class="n-toggle"><summary>MLflow 팀 서버 세팅</summary><div class="n-tb"><ul>
<li><span discussion-urls="discussion://39c8f1a4-11a4-80e8-958b-ee19c6c4d841/3a28f1a4-11a4-8033-8dd7-ef09aaf3497d/3a28f1a4-11a4-803b-9a76-001c25e44755">팀원 중 한 명만 진행하면 됨</span></li>
</ul>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p>Windows 검색창 &gt; 고급 보안이 포함된 Windows 방화벽</p>
<p>왼쪽 메뉴 &gt; [인바운드 규칙] &gt; [새 규칙...]</p>
<p>[포트] &gt; [TCP] &gt; 특정 로컬 포트에 <code>5000</code> 입력 &gt; [연결 허용]</p>
<p>프로필(도메인, 개인, 공용) 모두 체크 + 이름: <code>MLflow_Server</code></p>
</div></div><pre><code class="language-powershell">$env:SUPABASE_S3_ENDPOINT_URL="https://(프로젝트).(Supabase)/storage/v1/s3"
$env:SUPABASE_ACCESS_KEY_ID="(가림)"
$env:SUPABASE_SECRET_ACCESS_KEY="(가림)"
$env:SUPABASE_REGION="ap-northeast-2"
$env:SUPABASE_ARTIFACT_URI="s3://mlflow-artifacts"
$env:MLFLOW_S3_ENDPOINT_URL=$env:SUPABASE_S3_ENDPOINT_URL
$env:AWS_ACCESS_KEY_ID=$env:SUPABASE_ACCESS_KEY_ID
$env:AWS_SECRET_ACCESS_KEY=$env:SUPABASE_SECRET_ACCESS_KEY
$env:AWS_REGION=$env:SUPABASE_REGION
$env:MLFLOW_ALLOW_FILE_STORE="true"
</code></pre>
<pre><code class="language-powershell">mlflow server --host 0.0.0.0 --port 5000 --backend-store-uri "file:///D:/seoul_bike/mlruns" --default-artifact-root "$env:SUPABASE_ARTIFACT_URI" --allowed-hosts "(내부 주소),(내부 주소),localhost:,127.0.0.1:" --cors-allowed-origins "(내부 주소)"
</code></pre>
</div></details>

---

<details class="n-toggle"><summary>Supabase 연동</summary><div class="n-tb"><p><a class="n-bookmark" href="(Supabase)">(Supabase)</a></p>
<ul>
<li>앙상블을 위해서 supabase 연동</li>
<li>환경 변수(<code>.env</code>) ⇒ Supabase S3 자격 증명(Endpoint, Access Key, Secret Key 등)을 <code>os.environ</code>을 통해 강제로 시스템 환경 변수에 덮어 씌우는 방식으로 구현</li>
<li>MLflow가 내부적으로 boto3(AWS SDK)를 사용할 때 AWS S3가 아닌 Supabase Storage를 바라보게 됨</li>
</ul>
</div></details>
