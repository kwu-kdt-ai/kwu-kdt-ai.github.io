---
id: 43c8f1a411a481bda6a1fe67aa9f174f
제목: 03 README 앱
상위_페이지_id: 6758f1a411a4824eb11b01d3ed8aeff8
순서: 1830
형식: html
---

<blockquote class="n-quote"><p><b>운전 중 거치대에 두고 쓰는 안드로이드 앱, 전면 카메라로 눈 상태 실시간 판정 ⇒ 졸음 의심 시 서버 확인 ⇒ 단계별 경고, 음성 퀴즈, 졸음쉼터 안내</b></p></blockquote>
<ul>
<li><b>관련 문서</b>: <a href="01_README_%EC%A0%84%EC%B2%B4.md">전체 README</a>, <a href="02_README_%EC%84%9C%EB%B2%84.md">서버 README</a>, <a href="04_README_%EB%85%B8%ED%8A%B8%EB%B6%81.md">노트북 README</a></li>
</ul>
<hr/>
<h1>화면 미리보기</h1>
<blockquote class="n-quote"><p><b>홈 및 운행 준비</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_home.png"/><figcaption class="n-cap">홈</figcaption></figure>
<blockquote class="n-quote"><p><b>단계별 경고</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_stage.png"/><figcaption class="n-cap">단계별 경고</figcaption></figure>
<blockquote class="n-quote"><p><b>휴식 및 리포트</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_rest.png"/><figcaption class="n-cap">휴식 및 리포트</figcaption></figure>
<blockquote class="n-quote"><p><b>기록, 쉼터, 도우미</b></p></blockquote>
<figure class="n-img"><img alt="" loading="lazy" src="https://raw.githubusercontent.com/eunbipark0223-max/sleep_detector/main/docs/images/app_etc.png"/><figcaption class="n-cap">기록, 쉼터, 도우미</figcaption></figure>
<hr/>
<h1>실행 환경</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>Dart SDK</td><td>^3.12.2</td></tr><tr><td>Android minSdk</td><td>24</td></tr><tr><td>카메라</td><td><code>camera_android</code> Camera2 방식</td></tr><tr><td>시연 기기</td><td>안드로이드 실기기 (Android 12, API 31)</td></tr><tr><td>에뮬레이터</td><td>Pixel_7_API_34</td></tr><tr><td>IDE</td><td>Android Studio</td></tr></tbody></table></div>
<p><span style="background:rgba(120,120,120,.12);">⚠️ ML Kit 얼굴 감지 및 음성 인식(STT)은 에뮬레이터에서 부정확 ⇒ </span><span style="background:rgba(120,120,120,.12);"><b>실기기 시험 필수</b></span></p>
<p>팀원 모두 아이폰 사용 ⇒ 개발은 Windows + 안드로이드 에뮬레이터, 시연은 안드로이드 폰 1대 (Flutter 특성상 Mac과 Xcode로 아이폰 빌드 가능)</p>
<h2>1️⃣ 실행 준비</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    A["&lt;b&gt;1️⃣ Firebase 설정 파일&lt;/b&gt;&lt;br/&gt;&lt;small&gt;google-services.json&lt;br/&gt;⇒ android/app/&lt;/small&gt;"]
    B["&lt;b&gt;2️⃣ SHA-1 등록&lt;/b&gt;&lt;br/&gt;&lt;small&gt;Gradle signingReport&lt;br/&gt;⇒ Firebase 콘솔&lt;/small&gt;"]
    C["&lt;b&gt;3️⃣ 패키지 설치&lt;/b&gt;&lt;br/&gt;&lt;small&gt;flutter pub get&lt;/small&gt;"]
    D["&lt;b&gt;4️⃣ 서버 주소&lt;/b&gt;&lt;br/&gt;&lt;small&gt;--dart-define&lt;br/&gt;API_BASE_URL&lt;/small&gt;"]
    E["&lt;b&gt;5️⃣ 실행&lt;/b&gt;&lt;br/&gt;&lt;small&gt;flutter run&lt;/small&gt;"]
    A --&gt; B --&gt; C --&gt; D --&gt; E
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    class A,B,C,D,E gray</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>내용</th></tr></thead><tbody><tr><td>Firebase 설정 파일</td><td><code>android/app/google-services.json</code> = GitHub 미포함 ⇒ 팀 드라이브, Firebase 프로젝트 <code>sleep-detector</code></td></tr><tr><td>패키지 이름</td><td><code>com.example.sleep_detector_app</code> (Firebase 등록 이름과 동일해야 함)</td></tr><tr><td>SHA-1 등록</td><td>Android Studio Gradle 탭 ⇒ <code>app</code> ⇒ <code>Tasks</code> ⇒ <code>android</code> ⇒ <code>signingReport</code> ⇒ SHA1 값 Firebase 등록 (구글 로그인용)</td></tr></tbody></table></div>
<h2>2️⃣ 설치 및 실행</h2>
<pre><code class="language-bash">cd sleep_detector_app
flutter pub get
flutter run                                                  # 에뮬레이터 (서버 10.0.2.2:8000)
flutter run --dart-define=API_BASE_URL=http://&lt;PC IP&gt;:8000   # 실기기
flutter build apk --release --dart-define=API_BASE_URL=&lt;배포 주소&gt;
dart run flutter_launcher_icons                              # 앱 아이콘 다시 만들기</code></pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>실행 환경</th><th>서버 주소 (<code>lib/config.dart</code>의 <code>baseUrl</code>)</th></tr></thead><tbody><tr><td>에뮬레이터 (기본값)</td><td><code>http://10.0.2.2:8000</code></td></tr><tr><td>실기기 + 같은 와이파이 PC 서버</td><td><code>http://(PC의 IP):8000</code></td></tr><tr><td>배포 서버 (Railway)</td><td><code>https://(배포 주소)</code></td></tr></tbody></table></div>
<h2>3️⃣ 앱 권한</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>권한</th><th>용도</th><th>안내 시점</th></tr></thead><tbody><tr><td>카메라</td><td>눈 상태 감지 및 눈 기준 측정</td><td>처음 [운행 시작] (한 번)</td></tr><tr><td>마이크</td><td>운전 중 음성 퀴즈 답 듣기</td><td>처음 [운행 시작] (한 번)</td></tr><tr><td>위치</td><td>경고 위치 기록 및 가까운 졸음쉼터</td><td>처음 [운행 시작] (한 번)</td></tr><tr><td>사진 및 저장소</td><td>프로필 사진, 사진 1장 테스트</td><td>사용 시</td></tr><tr><td>화면 켜 두기</td><td>운행 중 화면 꺼짐 방지 (wakelock)</td><td>항상</td></tr></tbody></table></div>
<blockquote class="n-quote"><p>개인정보 동의는 회원가입 시 진행 (얼굴 사진, 위치, 30일 보관, AI에는 판정 숫자만 전송), MY 탭 「개인정보 처리방침」에서 다시 보기 가능</p></blockquote>
<hr/>
<h1>화면 구성</h1>
<h2>1️⃣ 화면 흐름</h2>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    SP["&lt;b&gt;시작&lt;/b&gt;&lt;br/&gt;&lt;small&gt;splash, 자동 로그인&lt;/small&gt;"] --&gt; LG["&lt;b&gt;로그인 및 회원가입&lt;/b&gt;&lt;br/&gt;&lt;small&gt;login, signup&lt;/small&gt;"]
    LG --&gt; HM["&lt;b&gt;홈&lt;/b&gt;&lt;br/&gt;&lt;small&gt;main, home&lt;/small&gt;"]
    HM --&gt; CB["&lt;b&gt;눈 기준 측정&lt;/b&gt;&lt;br/&gt;&lt;small&gt;calibration 5초&lt;br/&gt;운행마다&lt;/small&gt;"]
    CB --&gt; DR["&lt;b&gt;운행&lt;/b&gt;&lt;br/&gt;&lt;small&gt;drive, 카메라 감지&lt;br/&gt;1단계 및 2단계 카드&lt;/small&gt;"]
    DR --&gt;|2단계| QZ["&lt;b&gt;음성 퀴즈&lt;/b&gt;&lt;br/&gt;&lt;small&gt;quiz, 따라 말하기&lt;/small&gt;"]
    QZ --&gt;|통과| DR
    DR --&gt;|3단계| WN["&lt;b&gt;긴급 경고&lt;/b&gt;&lt;br/&gt;&lt;small&gt;warning, 잠금&lt;/small&gt;"]
    DR --&gt;|쉼터 안내| MP["&lt;b&gt;졸음쉼터 지도&lt;/b&gt;&lt;br/&gt;&lt;small&gt;map&lt;/small&gt;"]
    WN --&gt;|쉼터 안내| MP
    DR --&gt;|정차했어요| RS["&lt;b&gt;휴식&lt;/b&gt;&lt;br/&gt;&lt;small&gt;rest 15분&lt;/small&gt;"]
    WN --&gt;|정차했어요| RS
    RS --&gt;|운행 재개| DR
    DR --&gt;|운행 종료| RP["&lt;b&gt;운행 리포트&lt;/b&gt;&lt;br/&gt;&lt;small&gt;drive_report&lt;/small&gt;"]
    RP --&gt; HM
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef orange fill:#faece0,stroke:#d98a4e,stroke-width:1.5px,color:#1e293b
    classDef red fill:#f9e6e6,stroke:#c95b5b,stroke-width:1.5px,color:#1e293b
    class SP,LG,HM,CB,DR,MP,RS,RP gray
    class QZ orange
    class WN red</pre>
<ul>
<li>하단 탭
<ul>
<li><b>홈</b></li>
<li><b>운행 기록</b></li>
<li><b>가까운 졸음쉼터</b></li>
<li><b>규정 도우미</b></li>
<li><b>MY</b></li>
</ul>
</li>
</ul>
<h2>2️⃣ 디자인</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody><tr><td>분위기</td><td>  • 신한 슈퍼SOL 느낌<br/>  • 바탕 <code>#F0F4FB</code> 그라데이션<br/>  • 남색 탭바</td></tr><tr><td>글꼴</td><td>스포카 한 산스 Neo (예전 Pretendard)</td></tr><tr><td>규격</td><td>  • 버튼 높이 56, 둥글기 16<br/>  • 누르면 살짝 작아지는 버튼<br/>  • 아이폰식 확인 창</td></tr><tr><td>캐릭터</td><td>  • 단계별 표정의 동그란 해 캐릭터 (<code>widgets/buddy.dart</code>)<br/>  • 3단계 캐릭터 콩콩</td></tr><tr><td>앱 아이콘</td><td>단계 표정 4개, 스플래시는 단계 얼굴 파도타기 + 스피너</td></tr><tr><td>문장</td><td>문장 끝 마침표 없음, 한글 단어 중간 줄바꿈 방지</td></tr></tbody></table></div>
<h3>디자인 토큰 (<code>design_tokens.dart</code>, <code>theme.dart</code>)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>값</th></tr></thead><tbody><tr><td>참고</td><td>Apple Human Interface Guidelines (글자 단계, 4의 배수 간격) + Headspace (따뜻한 회색, 납작 그림자) + 앱 고유 남색 및 단계 색</td></tr><tr><td>바탕</td><td>  • <code>#F0F4FB</code> 연파랑 (아래로 살짝 진해지는 그라데이션)<br/>  • 카드 흰색<br/>  • 구분선 <code>#E1E6EF</code></td></tr><tr><td>글자</td><td>  • 제목 및 본문 <code>#1C2033</code> (블랙 네이비)<br/>  • 설명 <code>#63605D</code><br/>  • 힌트 <code>#8E8A84</code></td></tr><tr><td>브랜드</td><td>  • 남색 <code>#1F2A5C</code><br/>  • 진한 남색 <code>#151D42</code><br/>  • AI 카드 보라 <code>#6A4CC2</code></td></tr><tr><td>단계 색</td><td>  • 0단계 (정상) <code>#2E9E5B</code><br/>  • 1단계 (주의) <code>#F2B01E</code><br/>  • 2단계 (휴식 권고) <code>#F28C28</code><br/>  • 3단계 (긴급) <code>#D93025</code><br/>(관리자 웹과 동일)</td></tr><tr><td>글자 크기</td><td>Large Title 34, Title 28 / 22 / 20, Headline, Body 17, Callout 16, Subheadline 15, Footnote 13, Caption 12</td></tr><tr><td>간격</td><td>4, 8, 12, 16, 20, 24, 32</td></tr><tr><td>둥글기</td><td>  • 작은 칸 8<br/>  • 입력칸 12<br/>  • 카드 및 시트 16<br/>  • 홈 큰 카드 28<br/>  • 알약 999</td></tr><tr><td>크기</td><td>  • 큰 버튼 높이 56<br/>  • 목록 한 줄 50 (장갑 착용 및 운전 중 고려)<br/>  • 탭 아이콘 25</td></tr><tr><td>그림자</td><td>  • 버튼: 아래로 2px 납작<br/>  • 카드: 아래 8px 부드럽게</td></tr><tr><td>움직임</td><td>150 / 300 / 400ms, 캐릭터 숨쉬기 2.4초 (긴급 0.9초)</td></tr></tbody></table></div>
<h3>화면 목록 (<code>lib/screens/</code>)</h3>
<p><b>시작 및 인증</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>화면</th><th>파일</th><th>내용</th></tr></thead><tbody><tr><td>시작</td><td><code>splash_screen.dart</code></td><td>단계 얼굴 파도타기, 자동 로그인</td></tr><tr><td>로그인</td><td><code>login_screen.dart</code></td><td>이메일 및 구글 로그인 (구글 첫 로그인 기사는 사번, 전화번호, 차량번호 입력)</td></tr><tr><td>회원가입</td><td><code>signup_screen.dart</code></td><td>사번 확인 ⇒ 정보 입력 ⇒ 전화번호 인증 (시연용) ⇒ 개인정보 동의</td></tr><tr><td>계정 찾기</td><td><code>find_account_screens.dart</code></td><td>  • 이메일 찾기 (전화 인증)<br/>  • 비밀번호 찾기 (이메일 인증)</td></tr></tbody></table></div>
<p><b>메인 탭</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>화면</th><th>파일</th><th>내용</th></tr></thead><tbody><tr><td>하단 탭 및 MY</td><td><code>main_screen.dart</code></td><td>  • 떠 있는 탭바<br/>  • MY 탭 (이번 달 운행 분석, 내 정보, 가이드, 개인정보 처리방침, 로그아웃)</td></tr><tr><td>홈</td><td><code>home_screen.dart</code></td><td>  • 단계별 첫 카드, 캐릭터 말풍선<br/>  • 장치 상태<br/>  • 오늘 / 총 운행 시간<br/>  • 휴식 표<br/>  • 운행 단위 리포트<br/>  • [운행 시작] / [이어서 운행]</td></tr><tr><td>운행 기록</td><td><code>history_screen.dart</code></td><td>  • 월 선택 (바퀴 날짜 창)<br/>  • 달력 점 (오늘, 누른 날)<br/>  • 날짜별 경고</td></tr><tr><td>가까운 졸음쉼터</td><td><code>map_screen.dart</code></td><td>  • 카카오맵<br/>  • 도로 시간순 '12분 · 9.3km'<br/>  • 목록 접기<br/>  • 길찾기 연결</td></tr><tr><td>규정 도우미</td><td><code>chat_screen.dart</code></td><td>RAG 챗봇, 빠른 질문, 근거 규정 카드</td></tr></tbody></table></div>
<p><b>운행</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>화면</th><th>파일</th><th>내용</th></tr></thead><tbody><tr><td>눈 기준 측정</td><td><code>calibration_screen.dart</code></td><td>운행마다 5초간 평소 눈 뜸 확률 측정, 사진 5장 서버 전송 (촬영 즉시 전송, 서버 응답 대기 없음)</td></tr><tr><td>운행</td><td><code>drive_screen.dart</code></td><td>  • 큰 카메라, 실시간 판정<br/>  • 30초 ping<br/>  • 1단계 및 2단계 카드<br/>  • 감지 실패 시 빨간 눈</td></tr><tr><td>긴급 경고</td><td><code>warning_screen.dart</code></td><td>3단계 잠금 화면, 10초 반복, [깨어 있어요] ⇒ [쉼터 안내] / [정차했어요]</td></tr><tr><td>음성 퀴즈</td><td><code>quiz_screen.dart</code></td><td>문장 큰 글자, '듣는 중' 및 '들은 문장' 표시, 채점 결과</td></tr><tr><td>휴식</td><td><code>rest_screen.dart</code></td><td>[정차했어요] ⇒ 15분 타이머 ⇒ [운행 재개], 휴게 규정</td></tr><tr><td>운행 리포트</td><td><code>drive_report_screen.dart</code></td><td>운행 시간, 경고 요약, 운행 타임라인, AI 운행 정리</td></tr></tbody></table></div>
<p><b>기록 및 기타</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>화면</th><th>파일</th><th>내용</th></tr></thead><tbody><tr><td>경고 상세</td><td><code>event_detail_screen.dart</code></td><td>단계, 사진, 실제 주소, AI 보고서, 법령 원문, 운행 번호</td></tr><tr><td>규정 보기</td><td><code>regulation_screen.dart</code></td><td>근거 규정 카드</td></tr><tr><td>알림</td><td><code>notice_screen.dart</code></td><td>관리자 조치완료 알림, 남색 점</td></tr><tr><td>내 정보</td><td><code>profile_screen.dart</code>, <code>account_edit_screens.dart</code></td><td>  • 애플 설정 스타일<br/>  • 이름, 전화, 차량, 비밀번호, 이메일 변경<br/>  • 눈 기준 재측정</td></tr><tr><td>사용 가이드 및 개인정보</td><td><code>guide_screen.dart</code>, <code>privacy_screen.dart</code></td><td>앱 사용법, 가입 동의문과 같은 처리방침</td></tr><tr><td>사진 1장 테스트</td><td><code>upload_screen.dart</code></td><td>카메라 없이 사진으로 판정 시험 (시연 대비)</td></tr></tbody></table></div>
<hr/>
<h1>운행 중 단계별 화면</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>화면</th><th>소리 및 음성</th><th>버튼</th></tr></thead><tbody><tr><td>1단계 (주의)</td><td>운행 화면 카드</td><td>경고음 + "OO님, 졸음이 감지됐어요. 정신 차려 주세요."</td><td>—</td></tr><tr><td>2단계 (휴식 권고)</td><td>운행 화면 유지 (경고 화면 X) + 음성 퀴즈</td><td>경고음 + "OO님, 쉼터에서 쉬어 가세요." ⇒ 퀴즈</td><td>퀴즈 뒤 [쉼터 안내] / [정차했어요]</td></tr><tr><td>3단계 (긴급)</td><td>잠금 경고 화면 (<code>&lt;</code> 표시, 잠금 유지)</td><td>10초마다 알람 + "OO님, 지금 바로 정차하세요."</td><td>[깨어 있어요] (10초) ⇒ 반복 멈춤 ⇒ [쉼터 안내] / [정차했어요]</td></tr></tbody></table></div>
<h2>단계 전환 세부 규칙</h2>
<ul>
<li>2단계 퀴즈 중에도 판정 지속 ⇒ 졸음 확정 시 퀴즈를 닫고 바로 3단계</li>
<li>퀴즈 2번 실패 ⇒ 운행 화면 단계도 바로 3단계</li>
<li>쉼터 화면을 보는 동안: 2단계는 감지 중지, 3단계는 감지 지속</li>
<li>관리자 [조치완료] ⇒ 앱에 2초 안팎으로 반영 (3단계 동안 2초마다 확인)</li>
<li>2단계를 [이어서 운행]으로 다시 열면 경고음과 음성 없이 화면만 표시 (3단계는 다시 울림)</li>
<li>휴식 중 [새로운 운행 시작] ⇒ 눈 기준 측정 ⇒ 남은 휴식 화면부터 ⇒ [운행 재개] ⇒ 0단계 새 운행 (15분이 지났어도 휴식 완료 화면부터, [이어서 운행]은 휴식 뒤 1단계)</li>
<li>정차 후 [운행 종료]해도 서버 시각 기준 15분이 지나면 휴식 자동 인정 (정차 없이 종료한 2단계는 그대로)</li>
</ul>
<p><b>단계별 문구 (</b><b><code>stage_texts.dart</code></b><b>)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th>단계</th><th>화면 큰 글씨 및 음성</th></tr></thead><tbody><tr><td>0단계</td><td>안전 운전 중이에요</td></tr><tr><td>1단계</td><td>졸음이 감지됐어요 / 정신 차려 주세요</td></tr><tr><td>2단계</td><td>쉼터에서 쉬어 가세요</td></tr><tr><td>3단계</td><td>관리자에게 알렸어요 / 지금 바로 정차하세요 (10초 반복 음성)</td></tr><tr><td>고개 숙임 취소</td><td>고개를 들고 앞을 봐 주세요 (단계 변화 없음)</td></tr></tbody></table></div>
<ul>
<li>말투: 경고(큰 글씨, 음성)는 짧고 단호하게, 그 밖의 안내는 '-어요'체</li>
<li>음성은 큰 글씨와 같은 문장 (줄바꿈만 제거) ⇒ 기사가 어디서 보든 같은 말</li>
</ul>
<hr/>
<h1>눈 판정 (<code>services/eye_monitor.dart</code>)</h1>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'lineColor': '#94a3b8',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'wrappingWidth': 500 }
}}%%
flowchart LR
    F["&lt;b&gt;카메라 프레임&lt;/b&gt;"] --&gt; M["&lt;b&gt;ML Kit&lt;/b&gt;&lt;br/&gt;&lt;small&gt;눈 뜸 및 웃음 확률&lt;br/&gt;고개 각도&lt;/small&gt;"]
    M --&gt; J{"&lt;b&gt;프레임 판정&lt;/b&gt;"}
    J --&gt;|웃음 0.8 이상| O["&lt;b&gt;뜸으로 처리&lt;/b&gt;"]
    J --&gt;|확률 없음| U["&lt;b&gt;모름&lt;/b&gt;&lt;br/&gt;&lt;small&gt;3초 ⇒ 카메라 확인 안내&lt;/small&gt;"]
    J --&gt;|0.4 미만| C["&lt;b&gt;감김&lt;/b&gt;"]
    C --&gt; MS["&lt;b&gt;순간 졸음 의심&lt;/b&gt;&lt;br/&gt;&lt;small&gt;1.5초 연속&lt;/small&gt;"]
    C --&gt; PC["&lt;b&gt;졸음 잦음 의심&lt;/b&gt;&lt;br/&gt;&lt;small&gt;30초 중 15% 이상&lt;/small&gt;"]
    M --&gt; HD["&lt;b&gt;고개 숙임 의심&lt;/b&gt;&lt;br/&gt;&lt;small&gt;평소보다 6°, 3초&lt;/small&gt;"]
    MS --&gt; SV["&lt;b&gt;서버 /detect&lt;/b&gt;&lt;br/&gt;&lt;small&gt;사진 1장&lt;/small&gt;"]
    PC --&gt; SV
    HD --&gt; SV
    classDef gray fill:#f5f7fb,stroke:#cbd5e1,stroke-width:1.5px,color:#1e293b
    classDef blue fill:#e8eefb,stroke:#5b76b8,stroke-width:1.5px,color:#1e293b
    class F,M,J,O,U,C,MS,PC,HD gray
    class SV blue</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>감지</th><th>조건</th><th>경고 이유 이름</th></tr></thead><tbody><tr><td>순간 졸음</td><td>두 눈 평균 뜸 확률 0.4 미만이 1.5초 이상</td><td><code>microsleep</code></td></tr><tr><td>졸음 잦음 (PERCLOS)</td><td>최근 30초 중 눈 감은 비율 15% 이상</td><td><code>perclos</code></td></tr><tr><td>고개 숙임</td><td>평소보다 6° 이상 숙인 채 3초 이상 (얼굴을 놓치면 사진 없이 전송)</td><td>순간 졸음과 같이 처리</td></tr><tr><td>얼굴 없음 및 모름</td><td>3초 이상 판정 불가</td><td>카메라 위치 확인 안내</td></tr></tbody></table></div>
<ul>
<li>판정은 <b>시간 기준</b> (1.5초, 30초) ⇒ 폰마다 fps가 달라도 같은 기준</li>
<li>평소: 30초마다 <code>POST /drive/ping</code> (사진 없음)</li>
<li>졸음 의심: <code>POST /detect</code> (사진 1장 + 이유, 수치, 위치)</li>
</ul>
<h2>1️⃣ 오경보 감소 장치</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>장치</th><th>이유</th><th>효과</th></tr></thead><tbody><tr><td>웃음 확률 0.8 이상 감김 제외</td><td>웃으면 눈이 가늘어짐</td><td>웃는 얼굴 오판 24/96 ⇒ <b>0/96</b></td></tr><tr><td>고개 숙임 별도 규칙</td><td>숙인 뜬 눈을 ML Kit가 10/10 감음으로 오판</td><td>눈 감고 고개 떨구기 6/6 감지</td></tr><tr><td>작은 얼굴 무시 (<code>minFaceSize</code> 0.15)</td><td>조수석 및 뒷좌석 얼굴</td><td>다른 사람 얼굴 판정 제외</td></tr><tr><td>운행마다 5초 개인 기준</td><td>사람마다 눈 크기와 실눈 정도 차이</td><td>개인별 기준 (0.2 ~ 0.4 범위 제한)</td></tr><tr><td>경고 뒤 10초 유예</td><td>눈을 뜬 직후 같은 경고 반복</td><td>경고 남발 방지</td></tr><tr><td>짧은 뜸 무시 (<code>openBlipSec</code> 0.3초)</td><td>감은 채 잠깐 떴다 다시 감음</td><td>연속 감김 끊김 방지</td></tr><tr><td>감긴 프레임 보관 후 전송</td><td>의심 확정 뒤 촬영하면 이미 눈을 떴을 가능성</td><td>서버 확인 정확도 유지</td></tr><tr><td>PERCLOS 재경고 30초 제한</td><td>같은 30초 구간으로 연속 의심</td><td>단시간 경고 반복 방지</td></tr></tbody></table></div>
<h3>시연 폰 검증 및 경고 후 미각성 대응</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>상황</th><th>결과</th></tr></thead><tbody><tr><td>눈 감고 고개 떨구기</td><td>6/6 감지</td></tr><tr><td>손으로 4초 가림, 눈 뜬 채 숙였다 들기</td><td>오경보 0회</td></tr><tr><td>내비 약 5초 주시</td><td>경고 0회</td></tr><tr><td>평상 운전 2명 × 10분</td><td>반쯤 감은 눈 오경보 0회</td></tr><tr><td>고개 숙임 지속</td><td>10.07초에 확정</td></tr><tr><td>얼굴 화면 이탈</td><td>6.01초에 확정</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>상황</th><th>처리</th></tr></thead><tbody><tr><td>눈 뜸, 눈 비비기</td><td>10초 동안 재경고 X ⇒ 단계 유지</td></tr><tr><td>눈 계속 감음, 얼굴 화면 밖</td><td>6초 대기 ⇒ 사진 없이 재전송 ⇒ 한 단계 위</td></tr><tr><td>고개 계속 숙임</td><td>10초 대기, [고개를 들어 주세요] ⇒ 재전송 ⇒ 한 단계 위</td></tr><tr><td>끝까지 깨지 않음</td><td>1단계 ⇒ 2단계 (음성 퀴즈) ⇒ 3단계 확정</td></tr></tbody></table></div>
<h2>2️⃣ ML Kit 확률 사용 이유</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>방법</th><th>완전히 감음</th><th>반쯤 포함</th></tr></thead><tbody><tr><td>폰 EAR (윤곽 점)</td><td>71.1%</td><td>64.9%</td></tr><tr><td><b>ML Kit 확률</b></td><td><b>100%</b></td><td><b>88.8%</b></td></tr></tbody></table></div>
<pre class="mermaid">%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Pretendard, -apple-system, BlinkMacSystemFont, sans-serif',
    'xyChart': { 'backgroundColor': 'transparent', 'plotColorPalette': '#d5def2, #5b76b8', 'width': 420 }
  }
}}%%
xychart-beta
    title "완전히 감은 눈 균형 정확도"
    x-axis ["폰 EAR", "ML Kit 확률"]
    y-axis "균형 정확도 (%)" 50 --&gt; 100
    bar [71.1, 0]
    bar [0, 100]</pre>
<ul>
<li>폰 화면 속 눈 폭 약 17px ⇒ 폰 EAR은 완전히 감은 눈도 57.9% 놓침</li>
<li>반쯤 감은 눈은 서버 EAR과 CNN으로 보완</li>
</ul>
<h3>주요 설정값 (<code>lib/config.dart</code>)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th>설정</th><th>값</th><th>설명</th></tr></thead><tbody><tr><td><code>eyeClosedProb</code></td><td>0.4</td><td>눈 뜸 확률이 이보다 작으면 감김</td></tr><tr><td><code>smileOpenProb</code></td><td>0.8</td><td>웃음 확률 이상이면 감김 제외</td></tr><tr><td><code>closedSec</code>, <code>openBlipSec</code></td><td>1.5초, 0.3초</td><td>순간 졸음 의심 시간, 무시하는 짧은 뜸</td></tr><tr><td><code>microsleepPhotos</code></td><td>1장</td><td>순간 졸음 사진 수 (11/23 3장 ⇒ 1장)</td></tr><tr><td><code>perclosWindowSec</code>, <code>perclosThreshold</code></td><td>30초, 0.15</td><td>PERCLOS 구간, 기준</td></tr><tr><td><code>headDownDeg</code>, <code>headDownSec</code>, <code>headResendSec</code>, <code>headResendFaceSec</code></td><td>6°, 3초, 6초, 10초</td><td>고개 숙임 기준, 서버 취소 뒤 재전송 (얼굴 없음 6초, 얼굴 있는 숙임 10초)</td></tr><tr><td><code>halfCheckOn</code>, <code>halfCheckSec</code></td><td>true, 10초</td><td>반쯤 감은 눈 서버 확인, 간격</td></tr><tr><td><code>unknownSec</code>, <code>minFaceSize</code></td><td>3초, 0.15</td><td>얼굴 없음 안내, 최소 얼굴 크기</td></tr><tr><td><code>calibSec</code>, <code>calibRatio</code>, <code>calibMin</code>, <code>calibMax</code>, <code>calibMinFaces</code></td><td>5초, 0.5, 0.2, 0.4, 3장</td><td>개인 기준 = 평소 눈 뜸 확률 중간값 × 0.5 (0.2 ~ 0.4), 확률이 나온 사진이 3장 미만이면 측정 실패</td></tr><tr><td><code>graceAfterWarningSec</code></td><td>10초</td><td>경고 뒤 재의심 유예</td></tr><tr><td><code>pingSec</code></td><td>30초</td><td>서버 상태 전송 (서버 <code>PING_SEC</code>과 동일)</td></tr><tr><td><code>headBaseSec</code>, <code>headUpResetSec</code></td><td>60초, 0.5초</td><td>평소 고개 각도 기준 구간, 이 시간만큼 계속 들어야 숙임 시간 초기화</td></tr><tr><td><code>useContourEar</code>, <code>earClosed</code>, <code>minEyeWidthPx</code></td><td>false, 0.2, 20px</td><td>폰 EAR (ML Kit 윤곽) 미사용 (KPI(1) 균형 71.1%), 켤 때 쓸 기준, 최소 눈 폭</td></tr><tr><td><code>baseUrl</code></td><td><code>http://10.0.2.2:8000</code></td><td>서버 주소 (<code>--dart-define=API_BASE_URL</code>로 변경)</td></tr></tbody></table></div>
<details class="n-toggle"><summary><h3>눈 판정 세부 동작</h3></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>동작</th><th>내용</th></tr></thead><tbody><tr><td>ML Kit 설정</td><td>분류(눈 뜸 및 웃음 확률) 켬, 빠른 모드, 최소 얼굴 0.15, 윤곽과 랜드마크 및 추적 끔</td></tr><tr><td>프레임 처리</td><td>분석 중이면 새 프레임 버림, 두 눈 평균 눈 뜸 확률 ⇒ 감김 / 뜸 / 모름</td></tr><tr><td>미세수면</td><td>연속 감김 1.5초, 다시 눈을 떠야 다음 졸음으로 집계</td></tr><tr><td>PERCLOS</td><td>  • 최근 30초 15% 이상<br/>  • 모름 제외 계산<br/>  • 기준 아래로 내려갔다 다시 넘어야 집계<br/>  • 직전 의심 뒤 30초 안 X</td></tr><tr><td>고개 숙임</td><td>  • 평소 각도 = 최근 60초 동안 눈 뜨고 숙이지 않은 프레임의 중간값<br/>  • 6° 이상 3초<br/>  • 화면 밖으로 떨궈도 숙임으로 계속 집계<br/>  • 계기판 보기 1.0 ~ 2.3초 vs 졸아서 숙이기 3.8 ~ 7.4초 (10/29 시험)</td></tr><tr><td>웃음 제외</td><td>웃음 0.8 이상 = 뜸 (감김, 숙임, 평소 각도 계산에서 제외)</td></tr><tr><td>사진</td><td>감긴 프레임 미리 보관 ⇒ 의심 확정 시 그 프레임 전송 (순간 졸음 1장, 11/23 3장 ⇒ 1장)</td></tr><tr><td>경고 뒤 유예</td><td>경고 뒤 눈을 한 번이라도 뜨면 10초 재의심 X, 계속 감고 있으면 유예 없음</td></tr><tr><td>재전송</td><td>서버 취소 뒤 계속 감음 또는 숙임 ⇒ 사진 없이 다시 전송 (<code>eye_resend</code>) ⇒ 서버가 앱 판단대로 확정</td></tr><tr><td>반쯤 감은 눈</td><td>눈 뜬 상태면 10초마다 사진 1장 ⇒ 서버 EAR (출발 전 뜬 눈 × 0.85 미만, 4번 중 3번)</td></tr><tr><td>모름</td><td>3초 지속 시 카메라 확인 신호</td></tr></tbody></table></div></div></details>
<hr/>
<h1>서버 통신</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>상황</th><th>요청</th><th>내용</th></tr></thead><tbody><tr><td>평소</td><td><code>POST /drive/ping</code></td><td>30초마다, 사진 없음<br/>  • 단계<br/>  • 연속 운전 시간<br/>  • 휴게 알림<br/>  • 토큰 갱신</td></tr><tr><td>졸음 의심</td><td><code>POST /detect</code></td><td>감긴 순간 사진 1장 + 이유, 수치, 위치</td></tr><tr><td>반쯤 감은 눈 확인</td><td><code>POST /detect</code></td><td>눈 뜬 동안 10초마다 사진 1장</td></tr><tr><td>연결 끊김</td><td>—</td><td>[다시 시도] 창 + 음성 안내, [이어서 운행]으로 경고 및 휴식 복원</td></tr></tbody></table></div>
<ul>
<li>성능: 경고 지연 평균 <b>0.21초</b> (KPI(2)), 서버 전송량 <b>90% 감소</b> (KPI(6)) ⇒ <a href="01_README_%EC%A0%84%EC%B2%B4.md">전체 README</a></li>
</ul>
<hr/>
<h1>음성 (TTS 및 STT)</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>상황</th><th>음성</th></tr></thead><tbody><tr><td>1단계</td><td>경고음 + "OO님, 졸음이 감지됐어요. 정신 차려 주세요." (1번)</td></tr><tr><td>2단계</td><td>경고음 + "OO님, 쉼터에서 쉬어 가세요." (1번) ⇒ 음성 퀴즈</td></tr><tr><td>3단계</td><td>10초마다 알람 + "OO님, 지금 바로 정차하세요." ([깨어 있어요] 누르면 멈춤)</td></tr><tr><td>음성 퀴즈</td><td>"크게 말하세요" + 문장 읽기 ⇒ 띠링 ⇒ 10초 듣기 ⇒ "다시 한번 말씀해 주세요" (기회 2번)</td></tr><tr><td>휴게 알림 및 쉼터</td><td>연속 운전 시간 안내, 카카오맵 안내 음성</td></tr></tbody></table></div>
<ul>
<li>TTS가 끝난 뒤에만 마이크 켜기 ⇒ 자기 목소리 인식 방지</li>
<li>새 경고 시 이전 음성 끊기, 단계가 오를 때만 다시 말하기</li>
<li>화면 큰 글자와 '들은 문장'은 소리를 놓쳤을 때의 보조 수단 (터치 불필요)</li>
</ul>
<h2>음성 인식 방식 (<code>voice_service.dart</code>)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>항목</th><th>규칙</th></tr></thead><tbody><tr><td>TTS</td><td><code>flutter_tts</code>, ko-KR, 말이 끝날 때까지 대기, 새 음성 시 이전 음성 끊기 (겹침 방지)</td></tr><tr><td>마이크 켜기</td><td>TTS 종료 1초 뒤 (자기 목소리 인식 및 첫 듣기 실패 방지)</td></tr><tr><td>STT</td><td><code>speech_to_text</code>, ko_KR, 최대 10초, 중간 결과 화면 표시, 반환은 최종 결과 (무응답 '')</td></tr><tr><td>자동 재시작</td><td>안드로이드 인식기가 약 3초 무음 또는 1초 쉼에 끊김 ⇒ 10초 안이면 다시 켜서 계속 듣기 (두 번째부터 '다시 한번 말씀해 주세요')</td></tr><tr><td>따라 말하기 종료</td><td>문장과 0.7 이상 비슷해지면 그 자리에서 종료, 두 번째 띠링부터 10초 새로 시작</td></tr><tr><td>최종 결과 대기</td><td>멈춘 뒤 최대 1.5초 (중간 결과만 남는 문제 방지)</td></tr><tr><td>채점</td><td>서버에서만 진행 (앱 유사도 계산은 '그만 들을 때' 판단용)</td></tr><tr><td>기록</td><td>녹음 및 음성 파일 저장 X, 인식 글자만</td></tr></tbody></table></div>
<hr/>
<h1>코드 구성</h1>
<blockquote class="n-quote"><p>각 파일 맨 위 주석 = 담당, 우선순위, 하는 일, 이름 약속 (다른 파일이 부르는 함수 이름과 JSON 칸 이름은 변경 금지)</p></blockquote>
<h2>1️⃣ 서비스 (<code>lib/services/</code>)</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>파일 (<code>lib/services/</code>)</th><th>담당</th><th>주요 함수 및 내용</th></tr></thead><tbody><tr><td><code>eye_monitor.dart</code></td><td>김세호</td><td>  • <code>processFrame</code><br/>  • <code>onSuspect</code> 콜백<br/>  • <code>lastSuspectJpgs</code><br/>  • 개인 기준 측정 (<code>calibrateFromProbs</code>)<br/>  • 사진 1장 분석</td></tr><tr><td><code>api_service.dart</code></td><td>전지혜</td><td>  • <code>sendDetect</code><br/>  • <code>sendPing</code><br/>  • <code>fetchDriveState</code><br/>  • <code>startDrive</code><br/>  • <code>endDrive</code><br/>  • <code>sendCalibration</code><br/>  • <code>startRest</code><br/>  • <code>resumeDrive</code><br/>  • <code>submitAnswer</code><br/>  • <code>fetchMyEvents</code><br/>  • <code>sendChat</code><br/>(모든 요청 JWT 첨부)</td></tr><tr><td><code>auth_service.dart</code></td><td>권덕윤</td><td>  • 가입, 로그인, 구글 로그인<br/>  • 내 정보, 프로필 사진<br/>  • 토큰 저장 (<code>flutter_secure_storage</code>)<br/>  • <code>authHeaders()</code><br/>  • 실패 = <code>AuthException</code> (화면에 그대로 표시 가능한 문구)</td></tr><tr><td><code>voice_service.dart</code></td><td>박은비</td><td>  • <code>speak</code><br/>  • <code>alarm</code> (진동 3번 + <code>alarm.wav</code>)<br/>  • <code>listen</code><br/>  • <code>lastAnswerSec</code><br/>  • <code>stop</code></td></tr><tr><td><code>rest_area_service.dart</code></td><td>장수연</td><td>  • <code>nearestRestAreas</code> (직선)<br/>  • <code>nearestRestAreasByRoad</code> (직선 8곳 ⇒ 서버 도로 시간순)<br/>  • 음성 안내 문장</td></tr><tr><td><code>drive_log.dart</code></td><td>전지혜</td><td>  • 운행 시작 및 종료 시각 폰 저장<br/>  • <code>groupDrives</code> (운행 시간 안 경고 묶기, 기록 없는 예전 경고는 60분 간격으로 추정)</td></tr></tbody></table></div>
<h2>2️⃣ 담당별 화면</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>담당</th><th>화면</th></tr></thead><tbody><tr><td>전지혜</td><td>  • 운행 (<code>drive</code>)<br/>  • 경고 (<code>warning</code>)<br/>  • 로그인, 스플래시<br/>  • 회원가입 (사번, 전화 인증)<br/>  • 계정 찾기<br/>  • 내 정보 수정<br/>  • 알림<br/>  • 규정 보기<br/>  • 사용 가이드<br/>  • 사진 1장 테스트</td></tr><tr><td>권덕윤</td><td>  • 홈, 하단 탭<br/>  • 운행 기록<br/>  • 내 정보<br/>  • 눈 기준 측정<br/>  • 휴식<br/>  • 음성 퀴즈 화면</td></tr><tr><td>장수연</td><td>  • 가까운 졸음쉼터 지도<br/>  • 규정 도우미 채팅</td></tr><tr><td>박은비</td><td>  • 운행 리포트<br/>  • 경고 상세<br/>  • 단계 공통 틀 (<code>stage_layout</code>)<br/>  • 연락처 입력 창</td></tr></tbody></table></div>
<details class="n-toggle"><summary><h3>모델, 유틸, 공통 파일 및 패키지</h3></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th>파일</th><th>내용</th></tr></thead><tbody><tr><td><code>models/sleep_response.dart</code></td><td>  • <code>/detect</code> 응답 (<code>isSleep</code>, <code>stage</code>, <code>driverVoice</code>, <code>sleepCount10min</code>, <code>eventId</code> 등)<br/>  • <code>VoiceQuiz</code> (<code>quizId</code>, <code>type</code>, <code>speak</code>, <code>display</code>, <code>listenSec</code>, 정답 없음)<br/>  • <code>Regulation</code></td></tr><tr><td><code>models/drive_status.dart</code></td><td>  • <code>/drive/ping</code> 응답 (<code>stage</code>, <code>driveMin</code>, <code>restDue</code>, <code>restMessage</code>)<br/>  • <code>DriveState</code> (<code>/drive/state</code>)</td></tr><tr><td><code>models/sleep_event.dart</code></td><td><code>/events/my</code> 한 줄, 단계 이름, 경고 이유 이름, <code>report</code> 객체 (문자열이면 JSON 해석)</td></tr><tr><td><code>utils/camera_image_utils.dart</code></td><td>  • <code>toInputImage</code> (CameraImage ⇒ ML Kit 입력, Android nv21)<br/>  • <code>toJpg</code> (의심 순간만 jpg 변환)</td></tr><tr><td><code>utils/phone_format.dart</code></td><td>전화번호 자동 하이픈 (<code>010-1234-5678</code>, <code>02-1234-5678</code>), 서버 <code>format_phone</code>과 같은 형식</td></tr><tr><td><code>stage_texts.dart</code></td><td>단계별 문구 한 곳 관리 (화면 파일에 단계 문구 직접 작성 금지)</td></tr><tr><td><code>rest_regulations.dart</code></td><td>휴식 화면 [관련 규정 보기] 고정 규정 (<code>knowledge/</code> 제45조, 화물 제21조, 여객 제44조의6 원문 발췌)</td></tr><tr><td><code>theme.dart</code>, <code>design_tokens.dart</code></td><td>색, 글자, 간격, 둥글기 토큰 (관리자 웹과 같은 단계 색)</td></tr><tr><td><code>main.dart</code></td><td>Firebase 초기화 ⇒ <code>SplashScreen</code> (저장 토큰 확인 ⇒ 메인 / 로그인)</td></tr></tbody></table></div>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>패키지 (<code>pubspec.yaml</code>)</th></tr></thead><tbody><tr><td>눈 판정 및 카메라</td><td>  • <code>google_mlkit_face_detection</code><br/>  • <code>camera</code><br/>  • <code>camera_android</code> (Camera2)<br/>  • <code>image</code> (프레임 ⇒ jpg)</td></tr><tr><td>서버 및 인증</td><td>  • <code>http</code><br/>  • <code>http_parser</code><br/>  • <code>flutter_secure_storage</code> (토큰)<br/>  • <code>firebase_core</code><br/>  • <code>firebase_auth</code><br/>  • <code>google_sign_in</code></td></tr><tr><td>음성 및 소리</td><td>  • <code>flutter_tts</code><br/>  • <code>speech_to_text</code><br/>  • <code>audioplayers</code> (경고음)</td></tr><tr><td>위치 및 지도</td><td>  • <code>geolocator</code><br/>  • <code>geocoding</code> (주소)<br/>  • <code>webview_flutter</code> (카카오맵)<br/>  • <code>url_launcher</code> (길찾기)</td></tr><tr><td>기타</td><td>  • <code>wakelock_plus</code> (화면 켜 두기)<br/>  • <code>permission_handler</code><br/>  • <code>image_picker</code><br/>  • <code>flutter_launcher_icons</code> (개발용)</td></tr></tbody></table></div></div></details>
<hr/>
<h1>도구 및 문제 해결</h1>
<div class="n-tw"><table class="n-table"><thead><tr><th>시험용 도구 (<code>lib/tools/</code>)</th><th>용도</th><th>담당 / 브랜치</th></tr></thead><tbody><tr><td><code>eye_live_main.dart</code></td><td>실시간 눈 판정 확인</td><td>김세호 / <code>a-face</code></td></tr><tr><td><code>eye_measure_main.dart</code></td><td>사진 여러 장 ML Kit 측정 (KPI(1))</td><td>김세호 / <code>a-face</code></td></tr><tr><td><code>stt_test_main.dart</code></td><td>음성 퀴즈 STT 인식률 시험, 따라 말하기 100문장 모드 (KPI(5))</td><td>박은비 / <code>main</code></td></tr><tr><td><code>quiz_preview_main.dart</code></td><td>음성 퀴즈 화면 미리보기</td><td>박은비 / <code>main</code></td></tr><tr><td><code>map_preview_main.dart</code></td><td>졸음쉼터 지도 미리보기</td><td>장수연 / <code>b-llm</code></td></tr></tbody></table></div>
<pre><code class="language-bash">flutter run -t lib/tools/eye_live_main.dart
flutter test</code></pre>
<h2>자주 발생하는 오류</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>오류</th><th>원인 및 해결</th></tr></thead><tbody><tr><td>구글 로그인 실패 (<code>ApiException: 10</code>)</td><td>SHA-1 미등록 ⇒ Firebase 콘솔 등록</td></tr><tr><td><code>google-services.json</code> 없음</td><td><code>android/app/</code>에 파일 추가</td></tr><tr><td>실기기 서버 연결 실패</td><td><code>10.0.2.2</code>는 에뮬레이터 전용 ⇒ PC IP 또는 배포 주소로 <code>API_BASE_URL</code> 지정</td></tr><tr><td>눈 판정 안 됨 (빨간 눈)</td><td>카메라 권한 확인, 얼굴이 충분히 크게 나오도록 거치</td></tr><tr><td>음성 퀴즈 인식 실패</td><td>마이크 권한, 실기기 사용, 인식 엔진, 인터넷 확인</td></tr><tr><td>띠링을 "다시 말하라"로 오해</td><td>안드로이드가 내는 소리 ⇒ 화면에 "말씀해 주세요" 크게 안내</td></tr></tbody></table></div>
<p><b>남은 한계</b></p>
<ul>
<li>앱이 화면에 떠 있을 때만 감지 (앱 밖 감지는 시험 후 제외, 11/26)</li>
<li>선글라스 + 감은 눈 감지 취약 (10번 중 2번만 의심)</li>
<li>계기판 내려다보기는 실제로 눈꺼풀이 내려와 경고 가능 ⇒ 거치대를 눈높이에 설치</li>
<li>고개는 그대로 두고 눈만 내리까는 졸음은 감지 어려움</li>
<li>주행 소음 속 STT 인식률 67% (목표 90% 미달, 조용한 곳 95%)</li>
</ul>
<hr/>
<h1>폴더 구조</h1>
<pre><code>lib/
├── main.dart              앱 시작점
├── config.dart            판정 기준 · 서버 주소
├── theme.dart · design_tokens.dart   색 · 글꼴 · 버튼 규격
├── stage_texts.dart       단계별 안내 문장 · 경고 이유 이름
├── rest_regulations.dart  휴게 규정 문장
├── screens/               화면 23개 파일
├── services/              eye_monitor · api_service · voice_service · auth_service · rest_area_service · drive_log
├── models/                sleep_response · drive_status · sleep_event
├── utils/                 카메라 영상 ⇒ ML Kit 입력 · 전화번호 형식
├── widgets/               buddy (단계 캐릭터) · month_picker · system_status · stage_layout 등
└── tools/                 시험용 별도 실행 화면
assets/
├── icon/                  앱 아이콘 (단계 표정 4개)
├── sounds/                경고음 alarm.wav
├── fonts/                 스포카 한 산스 Neo · Pretendard
└── rest_areas.json        졸음쉼터 · 휴게소 위치</code></pre>
<ul>
<li><code>services/drive_log.dart</code>: [운행 시작] ~ [운행 종료]를 폰에 기록 ⇒ 홈 리포트 '운행 1', '운행 2' 묶음</li>
<li><code>services/rest_area_service.dart</code>: <code>assets/rest_areas.json</code> 읽기, 서버 도로 거리 요청 (실패 시 직선 거리)</li>
<li><code>assets/rest_areas.json</code>: 공공데이터 「전국졸음쉼터표준데이터」 ⇒ <code>notebooks/rest_areas_json.py</code>로 생성</li>
<li><code>widgets/</code> 전체
<ul>
<li>auth_ui</li>
<li>buddy</li>
<li>chatbot_icon</li>
<li>contact_dialog</li>
<li>google_logo</li>
<li>home_ui</li>
<li>month_picker</li>
<li>month_report</li>
<li>owl_says</li>
<li>press</li>
<li>stage_layout</li>
<li>system_status</li>
<li>verify_field</li>
<li>web_ui</li>
</ul>
</li>
</ul>
