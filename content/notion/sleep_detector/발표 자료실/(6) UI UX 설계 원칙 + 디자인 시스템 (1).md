---
id: 9438f1a411a4825fbd75810b4b4cbfd9
제목: (6) UI/UX 설계 원칙 + 디자인 시스템 (1)
아이콘: 💜
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 1500
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🎯</div><div class="n-cb">
<h3>UI/UX 설계 원칙</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>원칙</b></th><th><b>구현</b></th></tr></thead><tbody><tr><th><b>손을 쓰지 않는 조작</b></th><td>  • 음성으로만 응답<br/>  • 스크롤 없음<br/>  • 3단계 (긴급) 뒤로 가기 차단</td></tr><tr><th><b>한눈에 인지</b></th><td>  • 단계 색 4가지 (초록 · 노랑 · 주황 · 빨강)<br/>  • 단계별 표정 캐릭터<br/>  • 큰 글씨 한 줄</td></tr><tr><th><b>문구 일치</b></th><td>단계 문구를 한 곳에서 관리 (<code>lib/stage_texts.dart</code>) ⇒ 화면 문구 = 음성 문장</td></tr><tr><th><b>필요한 정보만</b></th><td>수치 · 기술 설명은 관리자 웹으로, 기사 화면은 할 일만 표시</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">🎨</div><div class="n-cb">
<h3>디자인 시스템</h3>
<ul>
<li><b>토큰 추출</b> · 레퍼런스 Headspace ⇒ Dembrandt로 실제 값 추출 ⇒ <code>lib/design_tokens.dart</code> (디자인 기준값) + <code>sleep_detector_app/design/DESIGN_SYSTEM.md</code> (정리 표)</li>
<li><b>기본 스타일</b> · 크림 바탕 · 남색을 살짝 섞은 검정 글자 · 카드 모서리 20 · 평면 그림자 · 애니메이션 0.15 · 0.3 · 0.4초</li>
<li><b>캐릭터</b> · <code>lib/widgets/buddy.dart</code> (단계별 원형 캐릭터 · 이미지 파일 없이 코드로 구현)</li>
</ul>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>단계</b></th><th><b>캐릭터 표정</b></th></tr></thead><tbody><tr><th><b>0단계 (정상)</b></th><td>웃음</td></tr><tr><th><b>1단계 (주의)</b></th><td>걱정</td></tr><tr><th><b>2단계 (휴식 권고)</b></th><td>졸림 / 경고</td></tr><tr><th><b>3단계 (긴급)</b></th><td>놀람</td></tr></tbody></table></div></div></div>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">💡</div><div class="n-cb">
<h3>시행착오 ⇒ 발견 사항</h3>
<pre class="mermaid">flowchart LR
    A["부엉이&lt;br/&gt;PPT 색상"] --&gt; B["readdy&lt;br/&gt;애플 스타일"] --&gt; C["관리자 웹&lt;br/&gt;디자인 기조"] --&gt; D["애플 스타일"] --&gt; E["Headspace 전면 적용&lt;br/&gt;(파랑 · 타일)"]
    E --&gt;|"어색함"| F["일러스트 · 카드만&lt;br/&gt;Headspace 적용"]

    classDef trial fill:#f3f4f6,stroke:#6b7280,color:#374151
    classDef final fill:#dcfce7,stroke:#16a34a,color:#14532d
    class A,B,C,D,E trial
    class F final</pre>
<ul>
<li>여러 레퍼런스를 혼합하면 [AI가 만든 듯한] 인상 ⇒ 레퍼런스 하나를 정하고 토큰부터 추출</li>
</ul></div></div>
<hr/>
<h3>캡처</h3>
<ul>
<li><code>before_after_home.png</code> (Headspace 적용 전 · 후 홈) · 추가 예정</li>
</ul>
