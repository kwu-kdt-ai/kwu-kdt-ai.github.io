---
id: 3b28f1a411a480dba0c8fd23fd46b5b0
제목: Supabase Storage 연동
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
데이터베이스_id: 3288f1a411a48081a4b7000b01a12b4d
날짜: '2026-07-17'
담당자:
- 장수연
진행_상태: 완료
형식: html
---

<h2>진행 기록</h2>
<ul>
<li>MLflow 산출물 저장소를 Supabase Storage로 변경해 앙상블 때 API로 모델을 바로 불러오는 구조로 전환 (07.18 공지)</li>
<li>기본 모델과 피처 중요도 그림을 Supabase에 자동 저장</li>
<li>튜닝 최적 파라미터는 태그 대신 JSON 파일(<code>log_dict</code>)로 저장하도록 통일</li>
</ul>
<h2>결과물</h2>
<ul>
<li>Supabase 버킷의 모델 파일과 <code>best_params.json</code> (README v1.0 트러블슈팅에 기재)</li>
</ul>
<h2>할 일</h2>
<ul>
<li>Supabase Storage에 <code>mlflow-artifacts</code> 버킷 연결</li>
<li><code>.env</code>의 Supabase 주소와 키를 S3 호환 환경 변수로 연결해 <code>boto3</code>로 통신</li>
<li>모델 파일(<code>.pkl</code>), 그래프, <code>best_params.json</code>이 Supabase에 저장되는지 확인</li>
</ul>
<h2>완료 기준</h2>
<ul class="n-todo">
<li>⬜ MLflow run의 아티팩트가 Supabase 버킷에 저장됨</li>
<li>⬜ 저장한 <code>best_params.json</code>을 <code>mlflow.artifacts.load_dict()</code>로 다시 불러오기 성공</li>
<li>⬜ 연동 방법이 개발 환경 문서에 정리됨</li>
</ul>
