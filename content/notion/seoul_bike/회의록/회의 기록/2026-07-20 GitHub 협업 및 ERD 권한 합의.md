---
id: 4428f1a411a48128aec9d745b174bf11
제목: GitHub 협업 및 ERD/권한 합의
상위_페이지_id: 4428f1a411a481f2b3c0cf1bd31ffaca
데이터베이스_id: 4428f1a411a481ecb2a7000bf94beb4d
날짜: '2026-07-20'
담당자:
- 권덕윤
- 김세호
- 박은비
- 장수연
- 전지혜
형식: html
---

<h2>안건</h2>
<ul>
<li>GitHub 협업 시작</li>
<li>웹 서비스 ERD, 권한, 역할별 화면 기능</li>
</ul>
<h2>결정 사항</h2>
<ul>
<li>기본 브랜치 pull 후 개인 <code>feature/*</code> 브랜치에서 작업하고 PR로 병합</li>
<li>모델을 돌리는 PC에서는 클론하지 않고 다른 PC에서 진행</li>
<li>ERD 초안 5개 테이블: Account, DispatchOrder, Station, District, Bike</li>
<li>자치구 내/간 재배치는 출발 및 도착 대여소로 판별</li>
<li>권한은 역할 검사 ⇒ 자치구 범위 제한 ⇒ 본인 데이터 조건 순서, <code>@require_role</code> 데코레이터로 구현</li>
<li>역할별 화면 기능 명세: 이용자, 기사, 자치구 관리자, 중앙 관리자</li>
<li><span style="background:rgba(212,76,71,.13);">📢 최종 발표는 8월, 전원 출석</span></li>
</ul>
<h2>담당</h2>
<ul>
<li>권덕윤: MLflow 등록 모델 로딩 방식, <code>/predict</code> 요청 및 응답 스펙 초안</li>
<li>김세호: 기사 페이지</li>
<li>박은비: GitHub 유의사항 공유, 자치구 관리자 페이지</li>
<li>장수연: 베이스라인 마무리, LightGBM 코드 재작성</li>
<li>전지혜: 로그인 및 회원가입 화면 (07.21 배정)</li>
</ul>
<h2>다음 할 일</h2>
<ul>
<li>07.21까지 화면 HTML 거의 완성</li>
<li>07.22 오후 풀스택 중간 점검</li>
</ul>
