---
id: e2d8f1a411a48236af62813aeed8a401
제목: GitHub 사용법 쉬운 정리
아이콘: 🧩
상위_페이지_id: 8418f1a411a483f1ba0681d3ad1bc80d
순서: 630
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🌿</div><div class="n-cb">
<h3>팀원별 브랜치</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>담당</b></th><th><b>브랜치</b></th><th><b>비고</b></th></tr></thead><tbody><tr><th><b>박은비 (팀장)</b></th><td><code>main</code></td><td>전체 통합본, <b>팀원은 main에 직접 push 금지</b></td></tr><tr><th><b>김세호</b></th><td><code>a-face</code></td><td></td></tr><tr><th><b>장수연</b></th><td><code>b-llm</code></td><td></td></tr><tr><th><b>전지혜</b></th><td><code>c-app</code></td><td></td></tr><tr><th><b>권덕윤</b></th><td><code>d-admain</code></td><td></td></tr></tbody></table></div>
<p><span style="background:rgba(212,76,71,.13);">⚠️ </span><span style="background:rgba(212,76,71,.13);"><code>.env</code></span><span style="background:rgba(212,76,71,.13);"> 파일은 GitHub 업로드 금지 (개인 값 포함) · </span><span style="background:rgba(212,76,71,.13);"><code>.env_example</code></span><span style="background:rgba(212,76,71,.13);">에는 공통으로 사용하는 값만 업로드</span></p></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🧩</div><div class="n-cb">
<h3>Git 기본 개념</h3>
<pre class="mermaid">flowchart LR
    W["내 작업 파일"] --&gt;|"commit&lt;br/&gt;(내 PC에만 저장)"| L["로컬 Git 기록"]
    L --&gt;|"push&lt;br/&gt;(내 개인 브랜치로 업로드)"| R["GitHub&lt;br/&gt;개인 브랜치"]
    R --&gt;|"merge&lt;br/&gt;(박은비가 통합)"| M["GitHub&lt;br/&gt;main"]
    M --&gt;|"pull&lt;br/&gt;(최신 내용 받기)"| W

    classDef local fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef remote fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef main fill:#fef9c3,stroke:#ca8a04,color:#713f12
    class W,L local
    class R remote
    class M main</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>명령</b></th><th><b>의미</b></th><th><b>참고</b></th></tr></thead><tbody><tr><th><b><code>main</code></b><b> 브랜치</b></th><td>박은비만 변경하는 전체 통합본</td><td>—</td></tr><tr><th><b><code>commit</code></b></th><td>작업 · 변경 내용을 내 PC(로컬)의 Git 기록에 <b>저장(스냅샷)</b></td><td>  • 이 단계까지는 GitHub에 올라가지 않고 내 PC에만 기록<br/>  • 파일을 골라 저장 가능 (임시 실험용 파일은 저장 불필요)</td></tr><tr><th><b><code>push</code></b></th><td><code>commit</code>한 기록을 GitHub의 <b>내 개인 브랜치로 업로드</b></td><td>  • push해야 다른 팀원이 GitHub에서 변경 사항 확인 가능<br/>  • 파일을 골라 업로드 가능 (개인 실험 파일은 업로드 제외)</td></tr><tr><th><b><code>pull</code></b></th><td>GitHub의 새 내용을 내 PC로 가져오기</td><td>—</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">⭐</div><div class="n-cb">
<h3>팀원 작업 순서</h3>
<pre><code class="language-bash">git pull origin main             # 전체 통합본 받아서 합치기 (매일 작업 전 필수)
git commit -m "무엇을 했는지"      # 내 PC에 저장
git push origin d-admin          # GitHub에 업로드</code></pre>
<p><span style="background:rgba(212,76,71,.13);">📢 </span><span style="background:rgba(212,76,71,.13);"><code>git pull origin main</code></span><span style="background:rgba(212,76,71,.13);">은 매일 작업 전 필수 · push 후에는 박은비에게 완료 사실 공유</span></p></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🔀</div><div class="n-cb">
<h3>팀장 병합 순서 (<code>main</code>에 통합)</h3>
<pre class="mermaid">flowchart LR
    A["git checkout main"] --&gt; B["git pull&lt;br/&gt;GitHub main 최신화"]
    B --&gt; C["git fetch&lt;br/&gt;팀원 브랜치 변경 사항 수신"]
    C --&gt; D["git merge origin/d-admin&lt;br/&gt;팀원 브랜치 병합"]
    D --&gt; E["git push&lt;br/&gt;병합 결과 업로드"]</pre>
<pre><code class="language-bash">git checkout main
git pull                         # GitHub의 main 최신 상태로
git fetch                        # 팀원 브랜치 변경 사항 받기
git merge origin/d-admin         # 팀원 브랜치 병합
git push                         # 병합 결과 업로드</code></pre></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🔍</div><div class="n-cb">
<h3>자주 쓰는 확인 명령</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>명령</b></th><th><b>확인 내용</b></th></tr></thead><tbody><tr><th><b><code>git status</code></b></th><td>현재 변경된 파일, 현재 브랜치</td></tr><tr><th><b><code>git log --oneline</code></b></th><td>저장 기록</td></tr><tr><th><b><code>git branch</code></b></th><td>내 브랜치 목록</td></tr></tbody></table></div></div></div>
