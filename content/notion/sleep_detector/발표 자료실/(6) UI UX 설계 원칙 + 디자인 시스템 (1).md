---
id: 9438f1a411a4825fbd75810b4b4cbfd9
제목: (6) UI/UX 설계 원칙 + 디자인 시스템 (1)
상위_페이지_id: 6478f1a411a482f886e1810f40271780
순서: 2559
---

- 손 쓰지 않기: 답은 말로만 · 스크롤 없음 · 3단계 뒤로 가기 막기
- 한눈에 알아보기: 단계 색 4가지 (초록 · 노랑 · 주황 · 빨강) + 단계별 표정 캐릭터 + 큰 글씨 한 줄
- 같은 말 하기: 단계 문구 한 곳 (lib/stage\_texts.dart) → 화면 글자 = 음성 문장
- 필요한 것만: 숫자 · 기술 설명은 관리자 웹으로, 기사 화면은 할 일만

## 디자인 시스템

- 레퍼런스 Headspace → Dembrandt 로 실제 값 추출 → lib/design\_tokens.dart (디자인 기준값) + sleep\_detector\_app/design/DESIGN\_[SYSTEM.md](http://SYSTEM.md) (정리 표)
- 크림 바탕 · 남색 한 방울 섞은 검정 글자 · 카드 둥글기 20 · 납작 그림자 · 움직임 0.15 · 0.3 · 0.4초
- 캐릭터: lib/widgets/buddy.dart (단계별 동그란 캐릭터, 그림 파일 없이 코드로) · 정상 웃음 · 주의 걱정 · 휴식 권고 졸림/경고 · 위험 깜짝

## 시행착오 → 깨달은 점

- 부엉이 PPT 색 → readdy 애플 → 관리자 웹 → 애플 → Headspace 전면 (파랑 · 타일) → 이상함 → 일러스트 · 카드만 Headspace
- 레퍼런스 여러 개 섞으면 'AI 같음' → 하나 고르고 토큰부터

## 캡처 (Claude)

- before\_after\_home.png (Headspace 적용 전 · 후 홈) →아직..

<p></p>
