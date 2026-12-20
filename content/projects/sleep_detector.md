---
순서: 1
제목: AI 기반 상용차 운전자 졸음 감지 및 능동형 안전 대응 앱 서비스
기간: 2026.10.12 ~ 2026.11.26 (6주)
팀원:
- 이름: 박은비
  팀장: true
- 이름: 김세호
- 이름: 장수연
- 이름: 전지혜
- 이름: 권덕윤
깃허브: https://github.com/eunbipark0223-max/sleep_detector
버튼:
- 글자: 배포 사이트 ↗
  주소: https://sleepdetector-production-aecd7971.up.railway.app
  강조: true
- 글자: 앱 웹 시연 ↗
  주소: https://kwu-kdt-ai.github.io/sleep-guard/app/
- 글자: API 문서 ↗
  주소: https://sleepdetector-production-aecd7971.up.railway.app/docs
- 글자: 노션 ↗
  주소: https://pitch-stocking-a41.notion.site/AI-App-5758f1a411a483edb971017795de5808
노션_첫_페이지_id: 5758f1a411a483edb971017795de5808
일정_DB_id:
- 68d8f1a411a48350962587a2298e3db8
DB_이름:
- id: 68d8f1a411a48350962587a2298e3db8
  이름: 업무 DB
- id: 8ae8f1a411a4820cbaf98715c50acea4
  이름: W&B 실험 관리 기록
DB_묶음:
- id: 68d8f1a411a48350962587a2298e3db8
  보여줄_DB:
  - id: 68d8f1a411a48350962587a2298e3db8
    이름: ''
- id: 4328f1a411a483b7bdcb8747d7181fdf
  보여줄_DB:
  - id: 68d8f1a411a48350962587a2298e3db8
    이름: ''
---

## 개요

스마트폰 카메라 1차 분석 + 서버 AI 2차 판정으로 운전자의 졸음을 감지하고, 단계별 경고 · 음성 퀴즈 · 휴게 안내 · 관리자 긴급 대응으로 졸음운전 사고 예방

## 배경

- 졸음운전 사고 100건당 사망자 13.4명 (과속의 1.9배)
- 사업용 화물차 사망률은 자가용의 2.8배
- 휴게 규정(2시간 운전 후 15분 휴식)을 확인할 수단 부재

## 핵심 기능

```흐름
폰 1차 판정 | ML Kit로 눈 감김 · 고개 숙임 실시간 감지
서버 2차 판정 | EAR + CNN 재확인 · 확실히 뜬 눈이면 경고 취소
단계별 경고 | 화면 · 음성 경고 · 음성 퀴즈 · 졸음쉼터 안내
AI 보고서 · 챗봇 | Gemini · RAG 기반 상황 요약 · 규정 안내
관리자 대응 | 실시간 관제 · 긴급 알림 · 조치완료
```

## 기술

| 구분 | 기술 |
| --- | --- |
| 앱 | Flutter · ML Kit |
| 서버 · AI | FastAPI · PyTorch |
| LLM · RAG | Gemini · ChromaDB |

## 성과

| 지표 | 결과 |
| --- | --- |
| 눈 판정 정확도 | **94.2%** |
| RAG 정답률 | **16% → 94%** |
| 서버 전송량 | **90% 감소** |
| 평균 경고 지연 | **0.21초** |
