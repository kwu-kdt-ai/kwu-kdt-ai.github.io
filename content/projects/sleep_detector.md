---
순서: 1
제목: AI 기반 상용차 운전자 졸음 감지 및 능동형 안전 대응 앱 서비스
기간: 2026.10.12 ~ 11.26
카드_설명: 스마트폰 카메라 1차 분석 + 서버 AI 2차 판정으로 운전자의 졸음을 감지하고, 단계별 경고 · 음성 퀴즈 · 휴게 안내 · 관리자 긴급 대응으로 졸음운전 사고 예방
카드_아래_글: 2026.10.12 ~ 11.26 (6주)
카드_기술: Flutter · FastAPI · PyTorch
깃허브: https://github.com/eunbipark0223-max/sleep_detector
버튼:
- 글자: 배포 사이트 열기 ↗
  주소: https://sleepdetector-production-aecd7971.up.railway.app
  강조: true
- 글자: API 문서 ↗
  주소: https://sleepdetector-production-aecd7971.up.railway.app/docs
성과:
- 값: 94.2%
  설명: 눈 판정 정확도
- 값: 0.21초
  설명: 평균 경고 지연
- 값: 16% → 94%
  설명: RAG 정답률
- 값: 90% 감소
  설명: 서버 전송량
노션_첫_페이지_id: 5758f1a411a483edb971017795de5808
업무_DB:
- id: 68d8f1a411a48350962587a2298e3db8
  이름: 업무 DB
일정_DB_id:
- 68d8f1a411a48350962587a2298e3db8
DB_이름:
- id: 68d8f1a411a48350962587a2298e3db8
  이름: 업무 DB
- id: 4328f1a411a483b7bdcb8747d7181fdf
  이름: 프로젝트 일정
- id: 8ae8f1a411a4820cbaf98715c50acea4
  이름: W&B 실험 관리 기록
---

## 프로젝트 배경

- 졸음운전 사고 100건당 사망자 13.4명 (과속의 1.9배)
- 사업용 화물차 사망률은 자가용의 2.8배
- 휴게 규정(2시간 운전 후 15분 휴식)을 확인할 수단 부재

## 핵심 기능

- 2단계 졸음 판정: 폰 ML Kit → 서버 EAR + CNN
- 단계별 경고 · 음성 퀴즈 · 졸음쉼터 안내
- AI 보고서 · 챗봇 (Gemini · RAG)
- 관리자 실시간 관제 · 긴급 알림

## 기술

- Flutter · ML Kit
- FastAPI · PyTorch
- Gemini · ChromaDB
