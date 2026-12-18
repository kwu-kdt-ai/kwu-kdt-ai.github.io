---
id: e2d8f1a411a48236af62813aeed8a401
제목: GitHub 사용법 쉬운 정리
아이콘: 🧩
상위_페이지_id: 8418f1a411a483f1ba0681d3ad1bc80d
순서: 116
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">ℹ️</div><div class="n-cb"><h3><b>팀원 개인 브랜치명</b></h3>
<ul><li><p>팀장: <code>main</code>  ( 전체 통합 파일) - main에 절대 푸시 하지 말기 .</p>
</li><li><p>세호(A): <code>a-face</code></p>
</li><li><p>수연(B): <code>b-llm</code></p>
</li><li><p>지혜(C): <code>c-app</code></p>
</li><li><p>덕윤(D): <code>d-admain</code></p>
</li></ul><hr/>
<ul><li><p><b><span style="background:rgba(212,76,71,.13);"><code>.env</code></span></b><b><span style="background:rgba(212,76,71,.13);">  파일은 깃허브에 올리지 않기!!! (개인 공유 값이 들어 있음)</span></b></p>
</li><li><p><code>.env_example</code>: 공통으로 사용하는 값만 올리기</p>
</li></ul></div></div>

<p></p>

<ul>
<li><span style="background:rgba(203,145,47,.15);"><code>main</code></span><span style="background:rgba(203,145,47,.15);"> 브랜치 : 팀장님만 변경하는 파일 통합본 </span></li>
<li><b><span style="background:rgba(212,76,71,.13);"><code>commit</code></span></b><b><span style="background:rgba(212,76,71,.13);"> (내 PC에만 저장)</span></b>
<ul>
<li>작업/변경한 내용을 내 컴퓨터(로컬)의 깃 기록에 <b>저장(스냅샷)</b>하는 것</li>
<li>이 단계까지는 인터넷(깃허브)에 올라가지 않고 오직 내 PC에만 기록이 남음</li>
</ul>
</li>
<li><b><span style="background:rgba(212,76,71,.13);"><code>push</code></span></b><b><span style="background:rgba(212,76,71,.13);"> (깃허브에 업로드) — 내 개인 브렌치로 올라감</span></b>
<ul>
<li>내 컴퓨터에 <code>commit</code> 해둔 기록들을 인터넷(깃허브)으로 <b>업로드</b>하는 것</li>
<li><code>push</code>를 해야만 다른 팀원들이 깃허브에서 내 변경 사항을 볼 수 있음</li>
</ul>
</li>
</ul>

## **Git 정리**

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>기본 개념</b></p>
<ul><li><p><code>commit</code>: 내 PC에 저장(세이브) — 파일 골라서 저장 가능(임시 실험용 파일들은 저장이 필요 없을 시)</p>
</li><li><p><code>push</code>: 내 저장을 GitHub에 올리기 — 파일 골라서 올리기 가능(개인적으로 실험한 파일은 올리지 않기)</p>
</li><li><p><code>pull</code>: GitHub의 새 내용을 내 PC로 가져오기</p>
</li></ul></div></div>

<div class="n-callout" style="background:rgba(51,126,169,.13);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);">⭐ </span><b><span style="background:rgba(120,120,120,.12);">팀원</span></b></p>
<p><code>git pull origin main</code>           ← 전체 통합 파일  받아서 합치기 <b><span style="background:rgba(212,76,71,.13);">매일 작업 전에 필수</span></b></p>
<p><code>git commit -m</code> "무엇을 했는지"   ← 내 PC에 저장</p>
<p><code>git push origin d-admin</code>        ← GitHub에 올리기</p>
<p>그다음 팀장에게 <code>push</code> 했다고 알려주세요 </p></div></div>

<div class="n-callout" style="background:rgba(193,76,138,.13);"><div class="n-cb"><p><b>팀장이  —  </b><b><code>main</code></b><b>에 합칠 때</b></p>
<p><code>git checkout main</code></p>
<p><code>git pull</code>                       ← GitHub의 main 최신으로</p>
<p><code>git fetch</code>                      ← 팀원 브랜치 소식 받기</p>
<p><code>git merge origin/d-admin</code>       ← 팀원 브랜치 합치기</p>
<p><code>git push</code>                       ← 합친 결과 올리기</p>
</div></div>

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><b>자주 쓰는 확인 명령</b></p>
<ul>
<li><code>git status</code>: 지금 바뀐 파일, 내가 어느 브랜치에 있는지</li>
<li><code>git log --oneline</code>: 저장 기록</li>
<li><code>git branch</code>: 내 브랜치 목록</li>
</ul>
</div></div>
