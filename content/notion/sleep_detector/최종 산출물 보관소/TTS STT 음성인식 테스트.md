---
id: b558f1a411a48278b3d201792cdd10a6
제목: TTS/STT 음성인식 테스트
아이콘: 🖤
상위_페이지_id: 63b8f1a411a482c4862801e593946645
순서: 1930
형식: html
---

<p>기준 코드: 앱 <code>voice_service.dart</code>, 시험 앱 <code>lib/tools/stt_test_main.dart</code> / 서버 <code>voice_quiz_service.py</code>, <code>config.py</code>, 채점 도구 <code>tools/stt_score.py</code> (GitHub <code>main</code>)</p>
<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-ci">⚠️</div><div class="n-cb"><p><b>핵심 요약</b></p>
<ul>
<li><b>평가 대상</b>: TTS <code>flutter_tts</code>, STT <code>speech_to_text</code> (안드로이드 기본 음성 인식), 퀴즈 채점</li>
<li><b>결과</b>: 조용한 곳 95%, 주행 소음 67% (따라 말하기 100문장)</li>
<li><b>KPI 5 목표 90% 미달</b> (주행 소음)</li>
</ul></div></div>
<h2>1⃣ 음성 퀴즈 시나리오</h2>
<h3>1-1. 음성 퀴즈 흐름</h3>
<pre class="mermaid">flowchart LR
  A["서버 퀴즈 내기&lt;br/&gt;문장, 듣는 시간 10초"] --&gt; B["앱 TTS로 문제 읽기"]
  B --&gt; C["1초 쉼"]
  C --&gt; D["앱 STT로 대답 듣기"]
  D --&gt; E{"서버 채점&lt;br/&gt;유사도 0.7 이상?"}
  E -- "통과" --&gt; F["퀴즈 끝"]
  E -- "실패" --&gt; G["한 번 더 (2번째)"]
  G -- "2번 실패" --&gt; H["단계 +1&lt;br/&gt;관리자에게 '퀴즈 응답 없음'"]</pre>
<p>그림 1-1. 음성 퀴즈 흐름</p>
<ul>
<li>폰에 이미 있는 안드로이드 기본 기능(음성 합성 및 음성 인식)을 앱에서 호출해 사용</li>
<li>직접 만든 부분은 "언제, 어떻게 듣고 말할지" 정하는 코드와 채점 규칙</li>
</ul>
<h3>1-2. TTS (말하기)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>사용한 것</b></td><td><code>flutter_tts</code> → 폰의 안드로이드 기본 음성 합성</td></tr><tr><td><b>설정</b></td><td>한국어(ko-KR). 말이 끝날 때까지 기다린 뒤 다음으로 진행</td></tr><tr><td><b>규칙</b></td><td>새 음성이 오면 이전 음성을 끊고 최신 것만 재생 (겹쳐 말하지 않도록)</td></tr><tr><td><b>쓰이는 곳</b></td><td>  • 경고 음성<br/>  • 퀴즈 문제<br/>  • 휴식 안내<br/>  • 휴게 알림<br/>  • 눈 기준 측정 안내</td></tr></tbody></table></div>
<h3>1-3. STT (듣기)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>사용한 것</b></td><td><code>speech_to_text</code> → 폰의 안드로이드(구글) 기본 음성 인식</td></tr><tr><td><b>설정</b></td><td>한국어(ko_KR), 받아쓰기 모드, 중간 결과도 받기</td></tr><tr><td><b>녹음</b></td><td>남기지 않음, 들은 글자만 사용</td></tr></tbody></table></div>
<p><b>시험으로 정한 듣는 방식</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>규칙</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>마이크 켜는 때</b></td><td>TTS가 끝나고 1초 뒤 (바로 켜면 폰이 자기 목소리를 들음)</td></tr><tr><td><b>듣는 시간</b></td><td>최대 10초 (처음 7초 → 시험으로 늘림)</td></tr><tr><td><b>다시 켜기</b></td><td>안드로이드 인식기는 3초간 말이 없거나 말하다 1초 쉬면 스스로 꺼짐 ⇒ 10초 안이면 다시 켜서 계속 듣기</td></tr><tr><td><b>따라 말하기</b></td><td>쉬어도 바로 이어 듣고, 문장과 0.7 이상 비슷해지면 그 자리에서 종료</td></tr><tr><td><b>최종 글자 기다림</b></td><td>멈춘 뒤 최대 1.5초 (기다리지 않으면 "98"이 "9"로 남음)</td></tr><tr><td><b>두 번째 띠링</b></td><td>화면에 "다시 한번 말씀해 주세요" 표시, 따라 말하기는 10초를 새로 부여</td></tr></tbody></table></div>
<h3>1-4. 퀴즈 출제와 채점 (서버)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>출제</b></td><td>따라 말하기 문장 100개 중 랜덤 1개 (안전 다짐 문장, 직전에 낸 문장은 빼고 선택)</td></tr><tr><td><b>읽는 말</b></td><td>"크게 말하세요. (문장)." 소리 내어 크게 말하게 해 잠을 깨우고, 시끄러운 차 안에서도 잘 들리도록</td></tr><tr><td><b>정답 보관</b></td><td>서버에만 보관. 앱에는 문제와 듣는 시간(10초)만 전송</td></tr><tr><td><b>채점</b></td><td>AI(LLM) 없이 코드로만 (<code>voice_quiz_service.py</code>)</td></tr><tr><td><b>기회</b></td><td>2번. 2번 모두 실패하면 단계 +1, 관리자에게 "퀴즈 응답 없음"</td></tr></tbody></table></div>
<p><b>따라 말하기 채점 순서</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>순서</b></th><th><b>하는 일</b></th><th><b>예</b></th></tr></thead><tbody><tr><td><b>1⃣ 글자 정리</b></td><td>정답 문장과 들은 글자에서 띄어쓰기와 문장부호 제거</td><td>"쉬어 가겠습니다." = "쉬어가겠습니다"</td></tr><tr><td><b>2⃣ 문장 포함 여부</b></td><td>들은 글자 안에 정답 문장이 그대로 있으면 1점 (앞뒤 군말은 무시)</td><td>"네 졸리면 참지 말고 쉬어 가겠습니다 네" → 1.00</td></tr><tr><td><b>3⃣ 유사도 계산</b></td><td>들은 글자 중 정답과 가장 비슷한 부분을 찾아 틀린 글자 수(편집 거리) 계산. 유사도 = 1 − 틀린 글자 수 ÷ 정답 글자 수</td><td>정답 12글자 중 3글자 틀림 → 0.75</td></tr><tr><td><b>4⃣ 통과 판정</b></td><td>유사도 0.7 이상이면 통과</td><td>0.75 → 통과</td></tr><tr><td><b>무응답</b></td><td>들은 글자가 없으면 0점, 실패</td><td>—</td></tr></tbody></table></div>
<p><b>채점 예시 (실제 채점 코드로 계산)</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>정답 문장</b></th><th><b>들은 글자</b></th><th><b>유사도</b></th><th><b>판정</b></th></tr></thead><tbody><tr><td><b>졸리면 참지 말고 쉬어 가겠습니다</b></td><td>졸리면 참지 말고 쉬어 가겠습니다.</td><td>1.00</td><td>통과</td></tr><tr><td><b>충분히 자고 운전하겠습니다</b></td><td>할머니 자고 운전하겠습니다 자고 운</td><td>0.75</td><td>통과</td></tr><tr><td><b>기다리는 가족을 생각하겠습니다</b></td><td>사인은 가족을 생각하겠습니다</td><td>0.71</td><td>통과</td></tr><tr><td><b>졸리면 참지 말고 쉬어 가겠습니다</b></td><td>졸리면</td><td>0.21</td><td>실패</td></tr><tr><td><b>졸리면 참지 말고 쉬어 가겠습니다</b></td><td>오늘 날씨 좋네요</td><td>0.00</td><td>실패</td></tr></tbody></table></div>
<ul>
<li>낱말 하나를 비슷한 발음으로 잘못 들은 경우는 통과, 일부만 말하거나 관계없는 말은 실패</li>
</ul>
<details class="n-toggle"><summary><b>덧셈 채점 (3회차까지 시험, 현재 미출제)</b></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>문제</b></td><td>받아올림 없는 두 자리 + 두 자리 (예: 23 + 45). 한글로 읽어 줌 ("이십삼 더하기 사십오")</td></tr><tr><td><b>숫자 추출</b></td><td>들은 말에서 아라비아 숫자, 한자어, 고유어 숫자를 모두 추출 ("68", "육십팔", "예순여덟" → 68)</td></tr><tr><td><b>답 선택</b></td><td>추출한 숫자 중 마지막 두 자리 이상 수 ("이십삼 더하기 사십오는 육십팔이요" → 68)</td></tr><tr><td><b>판정</b></td><td>정답과 같으면 통과</td></tr></tbody></table></div></div></details>
<hr/>
<h2>2⃣ 평가 방법</h2>
<h3>2-1. 시험 도구</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>도구</b></th><th><b>위치</b></th><th><b>하는 일</b></th></tr></thead><tbody><tr><td><b>폰: STT 시험 앱</b></td><td><code>sleep_detector_app/lib/tools/stt_test_main.dart</code></td><td>실제 앱과 같은 듣기 코드(<code>VoiceService</code>)로 문제를 TTS로 읽고 STT로 대답을 들음. 문제마다 한 줄씩 <code>stt_test.csv</code>에 기록</td></tr><tr><td><b>PC: 채점 도구</b></td><td><code>sleep_detector_api/tools/stt_score.py</code></td><td>CSV를 서버 퀴즈 채점과 <b>같은 코드</b>(<code>voice_quiz_service</code>)로 채점</td></tr></tbody></table></div>
<p><b>시험 순서</b></p>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>순서</b></th><th><b>하는 일</b></th></tr></thead><tbody><tr><td><b>1⃣ 준비</b></td><td>폰에서 시험 앱 실행 → 사람(t)과 환경(조용한 곳 / 주행 소음) 선택 → [시작]</td></tr><tr><td><b>2⃣ 문제 풀기</b></td><td>폰이 문제를 읽음 → 1초 뒤 마이크 켜짐 → 대답 → 다음 문제 (문제 사이 1.2초)</td></tr><tr><td><b>3⃣ 기록</b></td><td>문제마다 들은 글자, 걸린 시간, 상태를 폰의 <code>stt_test.csv</code>에 저장 (저장 실패 시 로그 <code>[stt_csv]</code> 줄로 재생성)</td></tr><tr><td><b>4⃣ 꺼내기</b></td><td>adb로 CSV를 PC로 가져옴</td></tr><tr><td><b>5⃣ 채점</b></td><td><code>stt_score.py</code>로 채점 → 결과 출력</td></tr></tbody></table></div>
<details class="n-toggle"><summary><b>CSV 기록 항목</b></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th><b>칸</b></th><th><b>뜻</b></th></tr></thead><tbody><tr><td><b>person, cond</b></td><td>사람, 환경 (quiet / noise)</td></tr><tr><td><b>n, type</b></td><td>문제 번호, 유형 (repeat 따라 말하기 / add 덧셈)</td></tr><tr><td><b>display, expected</b></td><td>화면에 보인 문제, 정답</td></tr><tr><td><b>heard</b></td><td>폰이 들은 글자 그대로</td></tr><tr><td><b>ms_first, ms_total</b></td><td>첫 글자까지 걸린 시간, 듣기 끝까지 걸린 시간 (마이크가 켜진 뒤부터)</td></tr><tr><td><b>status</b></td><td>ok (들음), no_speech (무응답), unavailable (음성 인식 사용 불가)</td></tr></tbody></table></div>
<ul>
<li>녹음은 남기지 않고 들은 글자만 기록</li>
</ul></div></details>
<details class="n-toggle"><summary><b>채점 도구 출력 항목</b></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th><b>출력</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>유형 × 환경 통과율</b></td><td>따라 말하기와 덧셈을 조용한 곳 및 주행 소음별로, 무응답 및 오류 수와 함께</td></tr><tr><td><b>기준별 통과율</b></td><td>유사도 기준을 0.6, 0.7, 0.8, 0.9로 바꿔 다시 채점한 통과율 (통과 기준을 정할 때 사용)</td></tr><tr><td><b>걸린 시간</b></td><td>듣기 끝까지 및 첫 글자까지 걸린 시간의 중간값과 최대</td></tr><tr><td><b>틀린 문제 목록</b></td><td>문제 → 들은 글자 그대로, 유사도 (원인을 보고 듣는 방식을 고칠 때 사용)</td></tr><tr><td><b>판정</b></td><td>전체 통과율이 90% (KPI 5) 이상인지</td></tr></tbody></table></div></div></details>
<h3>2-2. 조건과 지표</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>내용</b></th></tr></thead><tbody><tr><td><b>환경</b></td><td>  • 조용한 곳 (quiet)<br/>  • 주행 소음 (noise): 팀장에서 50cm 거리에 시연 폰, 시연 폰에서 약 70cm 거리에 아이패드 (화물차 주행 영상 약 65~70dB), <a href="https://youtu.be/b2uS42_txxI?si=OK-22oNLQN1mEKiD">주행 영상 링크</a></td></tr><tr><td><b>문제</b></td><td>1~3회차: 따라 말하기 10 + 덧셈 10 (20문제) / 4회차: 따라 말하기 100문장</td></tr><tr><td><b>통과율</b></td><td>통과한 문제 ÷ 전체 문제</td></tr><tr><td><b>따라 말하기 통과</b></td><td>들은 글자와 문장의 유사도(0~1)가 기준 이상 (0.8 → 11/02부터 0.7)</td></tr><tr><td><b>덧셈 통과</b></td><td>들은 말에서 숫자를 읽어 정답과 같으면 통과</td></tr><tr><td><b>함께 본 것</b></td><td>  • 무응답 수<br/>  • 걸린 시간<br/>  • 기준별(0.6~0.9) 통과율<br/>  • 틀린 문제 목록</td></tr></tbody></table></div>
<hr/>
<h2>3⃣ 평가 결과</h2>
<h3>3-1. 최종 결과 (4회차 11/19, 따라 말하기 100문장)</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>환경</b></th><th><b>통과</b></th><th><b>무응답</b></th></tr></thead><tbody><tr><td><b>조용한 곳</b></td><td><b>95/100 (95%)</b></td><td>0</td></tr><tr><td><b>주행 소음</b></td><td><b>67/100 (67%)</b></td><td>1</td></tr></tbody></table></div>
<p>⇒ <b>KPI 5 (요구사항 NFR-05) 미달</b>: 주행 소음 67% (목표 90%)</p>
<h3>3-2. 회차별 요약</h3>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>회차</b></th><th><b>날짜</b></th><th><b>환경</b></th><th><b>목적</b></th><th><b>문제</b></th><th><b>결과</b></th></tr></thead><tbody><tr><td><b>1회차</b></td><td>10/29</td><td>조용</td><td>베이스라인 설정: 조용한 곳에서 듣는 방식을 먼저 확정</td><td>20문제 (따라 말하기 10 + 덧셈 10)</td><td>70% → <b>95%</b> (실제 앱 코드로 확인)</td></tr><tr><td><b>2회차</b></td><td>11/02</td><td>소음</td><td>주행 소음에서 생긴 문제 수정</td><td>20문제</td><td>1~8차 합계 <b>97/151 (64%)</b></td></tr><tr><td><b>3회차</b></td><td>11/19</td><td>조용, 소음</td><td>수정한 방식을 실제 앱 조건으로, 횟수를 늘려 재측정</td><td>20문제 × 5회</td><td>조용 <b>90%</b>, 소음 <b>66%</b> (덧셈 소음 52%)</td></tr><tr><td><b>4회차</b></td><td>11/19</td><td>조용, 소음</td><td>최종 확정한 따라 말하기 100문장으로 마지막 측정</td><td>따라 말하기 100문장</td><td>조용 <b>95%</b>, 소음 <b>67%</b></td></tr></tbody></table></div>
<p>⇒ 3회차에서 덧셈이 가장 약해 (소음 52%, 계산하느라 화면을 보게 됨) <b>덧셈 퀴즈 제외</b></p>
<details class="n-toggle"><summary><h3>3-3. 회차별 상세</h3></summary><div class="n-tb"><div class="n-tw"><table class="n-table"><thead><tr><th><b>회차</b></th><th><b>시험</b></th><th><b>환경</b></th><th><b>이 시험 전에 바꾼 것</b></th><th><b>기준</b></th><th><b>따라 말하기</b></th><th><b>덧셈</b></th><th><b>합계</b></th></tr></thead><tbody><tr><td><b>1회차 (10/29)</b></td><td>1차</td><td>조용</td><td>처음 상태: 안드로이드 기본 설정, 7초 동안 한 번만 듣기</td><td>0.8</td><td>8/10</td><td>6/10</td><td>14/20 (70%)</td></tr><tr><td></td><td>2차</td><td>조용</td><td>3초 말이 없으면 인식기가 꺼짐 → 꺼져도 7초까지 다시 켜기</td><td>0.8</td><td>5/10</td><td>10/10</td><td>15/20 (75%)</td></tr><tr><td></td><td>3차</td><td>조용</td><td>문장 중간에 쉬면 뒤가 잘림 → 끊긴 말 이어 붙여 듣기</td><td>0.8</td><td>8/10</td><td>7/10</td><td>15/20 (75%)</td></tr><tr><td></td><td>4차</td><td>조용</td><td>덧셈 답이 한 자리로 잘림 (58 → 5) → 최종 글자를 최대 1.5초 기다림, '바쁨' 오류면 다시 시도</td><td>0.8</td><td>9/10</td><td>5/10</td><td>14/20 (70%)</td></tr><tr><td></td><td>5차</td><td>조용</td><td>'바쁨 → 시간 초과' 반복 → '바쁨'이면 완전히 끄고 0.8초 쉬기</td><td>0.8</td><td>—</td><td>—</td><td>8문제에서 중단</td></tr><tr><td></td><td>6차</td><td>조용</td><td>5차가 멈춤 → 조각 사이 끄고 0.3초 쉬기</td><td>0.8</td><td>8/10</td><td>8/10</td><td>16/20 (80%)</td></tr><tr><td></td><td>7차</td><td>조용</td><td>따라 말하기 뒤를 놓치고 덧셈은 첫 글자만 들음 → 유형별로 다르게 듣기</td><td>0.8</td><td>7/10</td><td>9/10</td><td>16/20 (80%)</td></tr><tr><td></td><td>8차</td><td>조용</td><td>7초에 문장 끝이 잘림 → 듣기 <b>10초</b>, 채점 수정 ('9 99'를 999로 읽던 버그)</td><td>0.8</td><td>10/10</td><td>10/10</td><td>20/20 (100%)</td></tr><tr><td></td><td>9차</td><td>조용</td><td>다 말한 뒤에도 3초를 더 들음 → 0.9 이상 비슷해지면 바로 끝, 채점 수정 (가장 비슷한 부분으로)</td><td>0.8</td><td>9/10</td><td>10/10</td><td>19/20 (95%)</td></tr><tr><td></td><td>10차</td><td>조용</td><td>0.8~0.9 사이면 안 끝남 → 두 번째 띠링부터 '다시 한번 말씀해 주세요' + 10초 새로</td><td>0.8</td><td>10/10</td><td>9/10</td><td>19/20 (95%)</td></tr><tr><td></td><td>실제 앱 확인</td><td>조용</td><td>시험 도구의 듣는 방식을 실제 앱 코드(VoiceService)로 옮김, 서버 듣기 시간 10초</td><td>0.8</td><td>10/10</td><td>9/10</td><td><b>19/20 (95%)</b></td></tr><tr><td><b>2회차 (11/02)</b></td><td>1차</td><td>소음</td><td>바꾼 것 없음 (조용한 곳 방식 그대로). 소음이 커서 11문제에서 중단</td><td>0.8</td><td>1/3</td><td>3/8</td><td>4/11 (36%)</td></tr><tr><td></td><td>2차</td><td>소음</td><td>'바쁨' 20번, 무응답 7번 → 못 들은 조각 뒤 끄고 쉬기, '바쁨'이 이어지면 쉬는 시간 0.5 → 1 → 1.5초</td><td>0.8</td><td>7/10</td><td>6/10</td><td>13/20 (65%)</td></tr><tr><td></td><td>3차</td><td>소음</td><td>2차와 같음</td><td>0.8</td><td>7/10</td><td>7/10</td><td>14/20 (70%)</td></tr><tr><td></td><td>4차</td><td>소음</td><td>2차와 같음</td><td>0.8</td><td>6/10</td><td>6/10</td><td>12/20 (60%)</td></tr><tr><td></td><td>5차</td><td>소음</td><td>2차와 같음</td><td>0.8</td><td>8/10</td><td>6/10</td><td>14/20 (70%)</td></tr><tr><td></td><td>6차</td><td>소음</td><td>2차와 같음</td><td>0.8</td><td>6/10</td><td>7/10</td><td>13/20 (65%)</td></tr><tr><td></td><td>7차</td><td>소음</td><td>2차와 같음</td><td>0.8</td><td>7/10</td><td>7/10</td><td>14/20 (70%)</td></tr><tr><td></td><td>8차</td><td>소음</td><td>낱말 하나를 비슷한 발음으로 잘못 들어 탈락 → 통과 기준 0.8 → <b>0.7</b></td><td>0.7</td><td>7/10</td><td>6/10</td><td>13/20 (65%)</td></tr><tr><td></td><td>합계</td><td>소음</td><td>—</td><td></td><td></td><td></td><td><b>97/151 (64%)</b></td></tr><tr><td><b>3회차 (11/19)</b></td><td>20문제 × 5회</td><td>조용</td><td>덧셈 '칠십팔'을 '칠십'에서 끊음 → 0으로 끝나는 수면 계속 듣기. 질문 앞 안내 '깨어 있는지 확인할게요.', 실제 앱 문장 100개, 20문제 × 5회</td><td>0.7</td><td>49/50 (98%)</td><td>41/50 (82%)</td><td><b>90/100 (90%)</b></td></tr><tr><td></td><td>20문제 × 5회</td><td>소음</td><td>위와 같음</td><td>0.7</td><td>40/50 (80%)</td><td>26/50 (52%)</td><td><b>66/100 (66%)</b></td></tr><tr><td><b>4회차 (11/19)</b></td><td>100문장</td><td>조용</td><td>덧셈 뺌 → 운전 중 퀴즈는 따라 말하기만, 실제 앱 문장 100개를 한 번씩 모두</td><td>0.7</td><td>95/100 (95%)</td><td>—</td><td><b>95/100 (95%)</b></td></tr><tr><td></td><td>100문장</td><td>소음</td><td>위와 같음</td><td>0.7</td><td>67/100 (67%)</td><td>—</td><td><b>67/100 (67%)</b></td></tr></tbody></table></div></div></details>
<p>⇒ 1회차는 조용한 곳에서 <b>듣는 방식</b>을, 2회차는 주행 소음에서 <b>'바쁨' 오류와 통과 기준</b>을 수정. 3회차에서 가장 약한 덧셈을 빼고, 4회차에서 최종 100문장으로 측정</p>
<hr/>
<h2>4⃣ 결론</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th><b>항목</b></th><th><b>채택</b></th><th><b>근거</b></th></tr></thead><tbody><tr><td><b>퀴즈 종류</b></td><td>따라 말하기만 (덧셈 제외)</td><td>덧셈이 가장 약하고 (소음 52%), 계산하느라 화면을 보게 됨 (3-2 3회차)</td></tr><tr><td><b>듣는 시간</b></td><td>10초</td><td>7초에서 문장 끝이 잘림 (3-3 1회차 8차)</td></tr><tr><td><b>통과 기준</b></td><td>유사도 0.7</td><td>소음 속 낱말 하나 오인식으로 탈락 (3-3 2회차 8차)</td></tr><tr><td><b>기회</b></td><td>2번, 2번 실패면 단계 +1</td><td>주행 소음 67% 보완. 인식에 실패해도 안전한 쪽(경고 상승)으로 처리</td></tr></tbody></table></div>
<hr/>
<h2>5⃣ 한계</h2>
<ul>
<li>주행 소음 67%로 KPI 5 목표 90%에 <b>미달</b>. 퀴즈 기회 2번과 무응답 시 단계 상승으로 보완</li>
<li>안드로이드 기본 음성 인식을 그대로 사용해 인식기 자체의 소음 성능은 개선 불가</li>
<li>통화용 이어폰으로 마이크를 입에 가깝게 하는 방법은 <b>미측정</b> (다음 시험 과제)</li>
</ul>
