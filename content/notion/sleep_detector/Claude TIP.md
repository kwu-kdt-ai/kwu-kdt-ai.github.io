---
id: fc48f1a411a48261973b8125cc03189d
제목: Claude TIP
아이콘: 🧡
상위_페이지_id: 5758f1a411a483edb971017795de5808
순서: 1260
형식: html
---

<hr/>
<h2>세션 관리</h2>
<h3>1️⃣ 컨텍스트 정리</h3>
<ul>
<li><code>/compact</code> ⇒ 진행하던 세션 내용을 압축하여 토큰 절약</li>
<li><code>/compact 남길 내용</code> ⇒ 요약할 때 꼭 유지할 내용 지정 (예: <code>/compact API 변경 사항과 테스트 명령은 유지</code>)</li>
<li><code>/clear</code> ⇒ 관련 없는 작업으로 넘어갈 때 대화 초기화</li>
<li><code>/btw 질문</code> ⇒ 대화 기록에 남기지 않는 짧은 질문</li>
<li><code>/context</code> ⇒ 현재 컨텍스트 사용량과 불러온 파일 확인</li>
<li><code>/usage</code> ⇒ 사용량을 스킬, 서브에이전트, MCP 서버별로 확인</li>
</ul>
<details class="n-toggle"><summary><h4>상황별 선택 기준</h4></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>상황</th><th>권장 명령</th></tr></thead><tbody><tr><td>같은 작업이 길어져 앞부분 대화가 불필요할 때</td><td><code>/compact</code></td></tr><tr><td>다른 작업으로 넘어갈 때</td><td><code>/clear</code></td></tr><tr><td>같은 수정을 두 번 요청했는데도 결과가 틀릴 때</td><td><code>/clear</code> 후 알게 된 내용을 담아 새 프롬프트 작성</td></tr><tr><td>흐름과 무관한 짧은 질문</td><td><code>/btw</code></td></tr></tbody></table></div>
<ul>
<li>긴 세션의 <code>/compact</code>는 대화 전체를 다시 읽어 요약하는 큰 요청이므로, 작업 단위가 바뀌는 시점에는 <code>/clear</code>가 더 효율적</li>
</ul></div></details>
<h3>2️⃣ 세션 이어가기 및 되돌리기</h3>
<ul>
<li><code>Esc</code> ⇒ 현재 작업 중단 (그때까지의 내용은 유지되어 바로 방향 수정 가능)</li>
<li><code>Esc</code> 두 번 또는 <code>/rewind</code> ⇒ 이전 프롬프트 시점으로 코드와 대화 되돌리기</li>
<li><code>/rename 이름</code> ⇒ 여러 날에 걸친 작업 세션에 이름 지정</li>
<li><code>claude --continue</code> ⇒ 가장 최근 세션 재개</li>
<li><code>claude --resume 이름</code> ⇒ 이름 붙인 세션 재개</li>
</ul>
<pre><code class="language-bash"># 가장 최근 세션 이어서 작업
claude --continue

# 이름 붙인 세션 다시 열기
claude --resume 세션이름</code></pre>
<hr/>
<h2>작업 방식</h2>
<h3>3️⃣ 플랜 모드</h3>
<ul>
<li><code>Shift+Tab</code> ⇒ 권한 모드 전환 (manual ⇒ accept edits ⇒ plan 순서로 순환)</li>
<li><code>/plan 요청</code> ⇒ 해당 요청 하나만 플랜 모드로 진행</li>
<li><code>claude --permission-mode plan</code> ⇒ 처음부터 플랜 모드로 시작</li>
<li>계획 승인 화면에서 <code>Ctrl+G</code> ⇒ 편집기에서 계획을 직접 수정한 뒤 진행</li>
</ul>
<pre class="mermaid">flowchart LR
  A[요청 입력] --&gt; B[코드 탐색]
  B --&gt; C[계획 작성]
  C --&gt; D{계획 검토}
  D --&gt;|수정 필요| B
  D --&gt;|승인| E[코드 작성]
  E --&gt; F[테스트 및 확인]</pre>
<p><span style="background:rgba(120,120,120,.12);">⚠️ 플랜 모드에서도 셸 명령은 파일을 바꿀 수 있으므로, 계획 단계에서 실행되는 명령도 확인 필요</span></p>
<h3>4️⃣ 프롬프트 작성</h3>
<ul>
<li>파일 이름, 증상, 완료 기준을 함께 적으면 수정 요청 횟수 감소</li>
<li><code>@경로</code> ⇒ 파일 내용을 메시지에 바로 포함</li>
<li>오류 화면 및 디자인 시안 ⇒ 스크린샷을 그대로 붙여넣기</li>
<li><code>be ambitious</code> ⇒ 빈 화면, 오류 상태 등 주변 작업까지 포함한 완성형 결과 요청</li>
<li><code>ultrathink</code> ⇒ 해당 질문 하나만 깊게 추론 (<code>think hard</code> 같은 표현은 일반 문장으로 처리)</li>
<li>요구 사항이 정리되지 않은 상태 ⇒ Claude에게 인터뷰를 요청해 스펙부터 작성</li>
</ul>
<details class="n-toggle"><summary><h4>프롬프트 예시</h4></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>이렇게 쓰기보다</th><th>이렇게 쓰기</th></tr></thead><tbody><tr><td>로그인 버그 고쳐줘</td><td>세션이 만료된 뒤 로그인이 실패해. src/auth/의 토큰 갱신 부분을 보고, 문제를 재현하는 실패 테스트를 먼저 작성한 다음 고쳐줘</td></tr><tr><td>캘린더 위젯 추가해줘</td><td>기존 위젯 패턴을 따라 월을 고르고 연도를 넘길 수 있는 캘린더 위젯을 만들어줘. 새 라이브러리는 쓰지 말아줘</td></tr></tbody></table></div>
<pre><code>공개 API에 요청 제한을 넣고 싶은데 아직 구체적으로 정하지 못했어.
스펙을 쓸 수 있을 때까지 나를 인터뷰한 뒤 SPEC.md에 정리해줘.</code></pre></div></details>
<h3>5️⃣ <code>CLAUDE.md</code></h3>
<ul>
<li><code>/init</code> ⇒ 코드베이스를 읽고 <code>CLAUDE.md</code> 초안 생성</li>
<li>코드만 보고 알 수 없는 내용(실행 명령, 팀 규칙, 주의점)만 기록</li>
<li>모든 세션에 매번 불러오는 파일이므로 200줄 이하 유지 권장</li>
<li>특정 폴더에만 해당하는 규칙 ⇒ <code>.claude/rules/</code>에 <code>paths:</code> 조건과 함께 분리</li>
<li><code>/context all</code> ⇒ <code>CLAUDE.md</code>가 제대로 불러와졌는지 확인</li>
</ul>
<details class="n-toggle"><summary><h4><code>CLAUDE.md</code> 기본 틀</h4></summary><div class="n-tb"><pre><code class="language-markdown"># Commands
- 빌드 · 테스트 · 실행 명령

# Conventions
- 코드에서 드러나지 않는 팀 규칙

# Gotchas
- 실수하기 쉬운 지점</code></pre></div></details>
<hr/>
<h2>도구 연결</h2>
<h3>6️⃣ MCP 연결</h3>
<ul>
<li><code>claude mcp add</code> ⇒ 노션, 피그마 등 외부 서비스 연결</li>
<li><code>/mcp</code> ⇒ 연결 상태 확인, 인증, 사용하지 않는 서버 끄기</li>
<li>연결된 서버마다 도구 설명이 컨텍스트를 차지하므로, 쓰지 않는 서버는 꺼 두는 것을 권장</li>
<li>CLI가 있는 서비스는 CLI 우선 (예: <code>gh</code> 로그인 시 PR 생성 및 리뷰 확인 가능)</li>
</ul>
<pre><code class="language-bash"># 노션 연결
claude mcp add --transport http notion https://mcp.notion.com/mcp

# 피그마 연결 (모든 프로젝트에서 사용)
claude mcp add --scope user --transport http figma https://mcp.figma.com/mcp</code></pre>
<h3>7️⃣ 스킬</h3>
<ul>
<li>팀 절차와 반복 작업을 <code>.claude/skills/&lt;이름&gt;/SKILL.md</code>에 저장</li>
<li>평소에는 이름과 설명만 불러오고 필요할 때 전체 내용을 읽어 <code>CLAUDE.md</code>보다 가벼움</li>
<li><code>disable-model-invocation: true</code> ⇒ Claude가 스스로 실행하지 않고 <code>/이름</code> 입력 시에만 실행 (배포처럼 되돌리기 어려운 작업에 사용)</li>
</ul>
<details class="n-toggle"><summary><h4><code>SKILL.md</code> 예시</h4></summary><div class="n-tb"><pre><code class="language-markdown">---
name: release
description: 새 버전 배포. 버전 올리기, 변경 기록 작성, 태그 푸시까지 진행
disable-model-invocation: true
---
1. main 브랜치이고 변경 사항이 없는지 확인. 아니면 멈추고 질문
2. 버전 올린 뒤 커밋
3. 지난 태그 이후 병합된 PR을 CHANGELOG.md에 한 줄씩 정리
4. 태그를 만들어 푸시</code></pre></div></details>
<h3>8️⃣ 필수 설치 툴</h3>
<ul>
<li>최신 문서 확인부터 보안 테스트까지 다루는 설치 도구 3가지 소개 영상</li>
<li><a href="https://youtube.com/shorts/Ekf7hznOEg0?si=lIoZkt6Qt7uUdYoj">https://youtube.com/shorts/Ekf7hznOEg0?si=lIoZkt6Qt7uUdYoj</a></li>
</ul>
<hr/>
<h2>프로젝트 활용</h2>
<h3>9️⃣ 웹 및 앱 구조도 HTML 구현</h3>
<ul>
<li>아키파이(Archify) ⇒ 저장소를 분석해 브라우저에서 바로 열리는 HTML 구조도를 만드는 스킬</li>
<li>PNG, SVG, PPTX 등 다른 형식으로 내보내기 가능</li>
<li>후속 요청으로 부분 수정 가능 (예: "인증 흐름 추가해줘", "캐시 미스 경로 강조해줘")</li>
</ul>
<details class="n-toggle"><summary><h4>공식 프롬프트</h4></summary><div class="n-tb"><pre><code>https://github.com/eunbipark0223-max/sleep_detector 저장소 분석해서 아키파이로 구조도를 만들어줘.</code></pre></div></details>
<details class="n-toggle"><summary><h4>설치 방법</h4></summary><div class="n-tb"><pre><code class="language-bash">npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --global --copy --yes</code></pre>
<ul>
<li><code>--global</code> 제외 시 현재 프로젝트에만 설치</li>
<li>저장소: <a href="https://github.com/tt-a1i/archify">https://github.com/tt-a1i/archify</a></li>
</ul></div></details>
<pre class="mermaid">flowchart LR
  A[아키파이 설치] --&gt; B[저장소 주소와 함께 요청]
  B --&gt; C[저장소 분석]
  C --&gt; D[HTML 구조도 생성]
  D --&gt; E[후속 요청으로 수정]
  E --&gt; D</pre>
<h3>🔟 화면 시안 도구 (임시)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>도구</b></th><th><b>하는 일</b></th><th><b>우리 프로젝트에서</b></th></tr></thead><tbody><tr><td><b>Figma + Figma MCP</b></td><td>  • Claude Code가 Figma 파일을 읽고 화면을 직접 그리는 기능<br/>  • 2026년 3월 업데이트로 캔버스 쓰기(<code>use_figma</code>) 지원<br/>  • 캔버스 쓰기는 베타 기간 무료, 이후 사용량 기반 유료 전환 예정</td><td>  • 가장 정석적인 방법<br/>  • 원격 서버는 데스크톱 앱 없이 연결 가능<br/>  • 캔버스 쓰기는 Professional 이상 유료 플랜과 파일 편집 권한 필요<br/>  • 무료(View / Collab) 좌석은 읽기 도구 월 20회 제한<br/>  • 처음 연결과 인증에 시간 소요</td></tr><tr><td><b>Google Stitch</b> (Google Labs, 무료)</td><td>  • 글로 설명하면 앱 화면 시안 생성<br/>  • Figma로 넘기기 및 코드 내보내기 가능</td><td>  • 시안 뽑기에 빠름<br/>  • Flutter 코드 내보내기는 품질이 엇갈린다는 평이 있어, 시안만 쓰고 코드는 전지혜가 직접 맞추는 것이 안전</td></tr><tr><td><b>Claude 자체</b> (아티팩트)</td><td>  • 화면 시안을 클릭되는 웹 페이지(아티팩트)로 만들어 링크로 공유</td><td>  • 설치 없이 바로 가능<br/>  • 단계별 경고 화면 시안 몇 개를 만들어 팀원과 비교하기 좋음</td></tr></tbody></table></div>
<details class="n-toggle"><summary><h4>Figma MCP 연결 방법</h4></summary><div class="n-tb"><ul>
<li>연결 후 <code>/plugin</code> 또는 <code>/mcp</code>에서 figma 선택 후 브라우저 인증</li>
<li>캔버스 쓰기가 가능한 플랜
<ul>
<li>Professional</li>
<li>Education</li>
<li>Organization</li>
<li>Enterprise</li>
</ul>
</li>
<li>데스크톱 서버는 조직용 특수 환경용으로, Figma 데스크톱 앱과 유료 플랜의 Dev / Full 좌석 필요</li>
</ul>
<pre><code class="language-bash"># 플러그인으로 연결 (권장)
claude plugin install figma@claude-plugins-official

# 원격 서버 직접 연결
claude mcp add --scope user --transport http figma https://mcp.figma.com/mcp</code></pre></div></details>
<hr/>
<h2>권한 및 보안</h2>
<ul>
<li>기본 권한 모드는 auto (일상적인 작업은 확인 없이 진행하고 위험한 작업은 차단)</li>
<li><code>/permissions</code> ⇒ 허용 / 차단 규칙과 최근 차단된 작업 확인</li>
<li>꼭 막아야 하는 파일 ⇒ <code>.claude/settings.json</code>의 <code>deny</code> 규칙으로 차단 (모든 권한 모드에 적용)</li>
</ul>
<pre><code class="language-json">{
  "permissions": {
    "deny": ["Read(./.env)", "Read(./.env.local)", "Read(./secrets/**)"]
  }
}</code></pre>
<p><span style="background:rgba(120,120,120,.12);">⚠️ </span><span style="background:rgba(120,120,120,.12);"><code>--dangerously-skip-permissions</code></span><span style="background:rgba(120,120,120,.12);">(bypassPermissions)는 차단 규칙 외의 모든 작업을 확인 없이 실행하므로 일회용 컨테이너에서만 사용</span></p>
<hr/>
<details class="n-toggle"><summary><h4>참고 자료</h4></summary><div class="n-tb"><ul>
<li><a href="https://code.claude.com/docs/en/best-practices">Claude Code 공식 문서 - Best practices</a></li>
<li><a href="https://code.claude.com/docs/en/permission-modes">Claude Code 공식 문서 - Permission modes</a></li>
<li><a href="https://developers.figma.com/docs/figma-mcp-server/">Figma MCP 서버 문서</a></li>
<li><a href="https://www.figma.com/blog/the-figma-canvas-is-now-open-to-agents/">Figma 블로그 - 캔버스 쓰기 발표</a></li>
<li><a href="https://github.com/tt-a1i/archify">Archify 저장소</a></li>
</ul></div></details>
