---
id: 4428f1a411a48174ba4bd807ea5f8974
제목: QA
아이콘: /notion/icons/bug_gray.svg
상위_페이지_id: 3288f1a411a480cea1bce63bf223a52c
순서: 90
형식: html
---

<h2>개요</h2>
<ul>
<li>강사 점검 4회와 팀 내부 화면 점검, 모델 Test 평가로 품질 확인</li>
<li>점검마다 나온 항목을 결과와 조치로 정리, 강사 피드백 원문 요약은 <a class="n-link" href="#seoul_bike/n/43e8f1a411a480dca798e8202b5cfa05">피드백</a>에 정리</li>
</ul>
<pre class="mermaid">flowchart LR
    A["1️⃣ 중간 점검(1)&lt;br/&gt;07.16 모델 검증"] --&gt; B["2️⃣ 중간 점검(2)&lt;br/&gt;07.22 화면"]
    B --&gt; C["3️⃣ Test 평가&lt;br/&gt;07.26"]
    C --&gt; D["4️⃣ 이용자 화면 점검&lt;br/&gt;07.28"]
    D --&gt; E["5️⃣ 최종 산출물 점검&lt;br/&gt;07.29"]
    E --&gt; F["6️⃣ 사용성 점검&lt;br/&gt;08.01"]
    F --&gt; G["최종 발표&lt;br/&gt;08.03"]</pre>
<div class="n-tw"><table class="n-table"><thead><tr><th>구분</th><th>날짜</th><th>점검 주체</th><th>항목 수</th></tr></thead><tbody><tr><td>1️⃣ 중간 점검(1)</td><td>07.16</td><td>강사</td><td>6</td></tr><tr><td>2️⃣ 중간 점검(2)</td><td>07.22</td><td>강사</td><td>6</td></tr><tr><td>3️⃣ 모델 Test 평가</td><td>07.26</td><td>팀</td><td>4</td></tr><tr><td>4️⃣ 이용자 화면 점검</td><td>07.28</td><td>팀</td><td>2</td></tr><tr><td>5️⃣ 최종 산출물 점검</td><td>07.29</td><td>강사, 팀</td><td>7</td></tr><tr><td>6️⃣ 사용성 점검</td><td>08.01</td><td>팀</td><td>6</td></tr></tbody></table></div>
<h2>1️⃣ 중간 점검(1) 피드백 반영</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>점검 항목</th><th>결과</th><th>조치</th><th>날짜</th></tr></thead><tbody><tr><th>타깃 변환과 평가 지표</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>  • log1p로 학습하고 expm1로 복원할 때 0 하한 적용 (inverse_log_clip)<br/>  • 주 지표 RMSLE, 보조 지표 RMSE와 MAE</td><td>07.16</td></tr><tr><th>시계열 검증과 데이터 누수</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>  • 시간순 Train, Validation, Test 6:2:2 분할<br/>  • 타깃 인코딩은 Train 구간만으로 계산<br/>  • TimeSeriesSplit 폴드를 직접 순회하는 OOF Stacking (ManualStackingRegressor)</td><td>07.16 ~ 07.26</td></tr><tr><th>시계열 피처 확장</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>  • 168시간 lag<br/>  • 24시간 rolling 평균과 표준편차<br/>  • 대여소 × 요일 × 시간 타깃 인코딩</td><td>07.16</td></tr><tr><th>앙상블 구성</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>Voting을 기준선으로 두고 Stacking으로 확장</td><td>07.18 ~ 07.26</td></tr><tr><th>중요도가 낮은 피처</th><td>삭제</td><td>  • 반복적으로 중요도가 낮은 6개 피처 삭제 (07.16 논의)<br/>  • 최종 피처는 8개 알고리즘 중요도 평균 0.01 미만 제거 기준</td><td>07.16</td></tr><tr><th>인구 변화량 피처 해석</th><td>제외</td><td><code>population_dynamic_flux</code>를 이동 흐름으로 설명하기 어려워 인구 ratio 피처만 사용</td><td>07.16</td></tr></tbody></table></div>
<ul>
<li>피드백 분담: 1 ~ 4번 장수연, 5번 권덕윤, 6번 박은비 (07.16)</li>
<li>피처 해석 문제는 전지혜가 제기한 트러블슈팅</li>
</ul>
<h2>2️⃣ 중간 점검(2) UI 피드백 반영</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>점검 항목</th><th>결과</th><th>조치</th><th>날짜</th></tr></thead><tbody><tr><th>날짜, 대여소 수 등 데이터 일관성</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>  • 모의 데이터를 <code>mock_data.js</code> 한 곳에서 관리<br/>  • 07.28 백엔드 연결 후 화면 수치를 API로 조회</td><td>07.22 ~ 07.28</td></tr><tr><th>관리자와 기사 화면 반응형</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>  • 관리자 전체를 이용자 화면 디자인에 맞추고 반응형 도입<br/>  • 기사 경로 지도 모바일 반응형</td><td>07.23</td></tr><tr><th>기사 경로 지도 빈 화면</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>기사 경로 지도(<code>driver_map</code>) 페이지 신설</td><td>07.23</td></tr><tr><th>중앙 관리자와 자치구 관리자</th><td>통합</td><td>관리자(<code>admin</code>) 한 역할로 합치고 자치구 필터로 조회</td><td>07.22 ~ 07.28</td></tr><tr><th>로그인 화면 서비스 설명</th><td><span style="background:rgba(68,131,97,.14);">✅ 반영</span></td><td>  • 좌측 패널 설명 문구 변경<br/>  • 비로그인 공개 요약 (대여소 수, 총 자전거 수, 금일 대여량)</td><td>07.23 ~ 07.28</td></tr><tr><th>예측 결과 시각화</th><td><span style="background:rgba(120,120,120,.12);">⚠ 부분 반영</span></td><td>  • 데이터 분석 화면에 실제 대여량과 AI 예측량 비교, 변수 중요도 추가<br/>  • 07.29 팀 점검에서 예측 그래프가 평평하고 예측 활용이 잘 드러나지 않는다는 의견</td><td>07.22 ~ 08.01</td></tr></tbody></table></div>
<ul>
<li>07.22 강사 평가에서 역할 4개 분리, 예측 모델의 의사결정 화면 반영, 칸반 구조의 지시서 관리, 이용자 화면 반응형은 잘한 점으로 확인</li>
</ul>
<h2>3️⃣ 모델 Test 평가</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>점검 항목</th><th>결과</th><th>조치</th><th>날짜</th></tr></thead><tbody><tr><th>일반 대여 (<code>general_rent_cnt</code>)</th><td>RMSLE 0.48941<br/>RMSE 2.352, MAE 1.412</td><td>Custom Stacking 챔피언 선정</td><td>07.26</td></tr><tr><th>일반 반납 (<code>general_rtn_cnt</code>)</th><td>RMSLE 0.47058<br/>RMSE 2.242, MAE 1.350</td><td>Custom Stacking 챔피언 선정</td><td>07.26</td></tr><tr><th>새싹 대여 (<code>sprout_rent_cnt</code>)</th><td>RMSLE 0.13473<br/>RMSE 0.263, MAE 0.060</td><td>튜닝한 LightGBM 단일 모델 선정</td><td>07.26</td></tr><tr><th>새싹 반납 (<code>sprout_rtn_cnt</code>)</th><td>RMSLE 0.13567<br/>RMSE 0.228, MAE 0.070</td><td>튜닝한 RandomForest 단일 모델 선정</td><td>07.26</td></tr></tbody></table></div>
<ul>
<li>Test 구간은 최종 모델 평가에 한 번만 사용</li>
<li>일반 대여 Validation RMSLE: Voting 0.50631 ⇒ 튜닝 XGBoost 0.50504 ⇒ Stacking 0.50337</li>
<li><span style="background:rgba(68,131,97,.14);">✅ 새싹 타깃은 앙상블보다 튜닝한 단일 모델의 성능이 높아 단일 모델을 챔피언으로 선정</span></li>
</ul>
<h2>4️⃣ 이용자 화면 점검</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>점검 항목</th><th>결과</th><th>조치</th><th>날짜</th></tr></thead><tbody><tr><th>모바일 지도 반응형 미적용</th><td>수정</td><td>이용자 대여소 지도 모바일 반응형 적용</td><td>07.28</td></tr><tr><th>대여 기능 없음</th><td>추가</td><td>  • 모바일은 QR 스캔, 데스크톱은 자전거 ID 입력으로 대여<br/>  • 대여 중에는 대여하기 버튼을 반납하기로 바꿔 어느 대여소에서나 반납<br/>  • 1인 1대 대여 기준, 대여 테이블 추가로 ERD 변경</td><td>07.28</td></tr></tbody></table></div>
<h2>5️⃣ 최종 산출물 점검</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>점검 항목</th><th>결과</th><th>조치</th><th>날짜</th></tr></thead><tbody><tr><th>따릉이 수량의 최댓값, 최솟값 이상</th><td>수정</td><td>데이터 연결 오류 수정</td><td>07.29</td></tr><tr><th>고갈 히트맵에서 지시서 작성 시 대여소 구분</th><td>수정</td><td>[수거 대여소]를 [배치 대여소]로 표시</td><td>07.29</td></tr><tr><th>수거 대여소 재고가 0일 때 배치 최대 수량</th><td>수정</td><td>배치 최대 수량이 0으로 막히던 계산 수정</td><td>07.29</td></tr><tr><th>AI 추천 지시서의 긴급 표시</th><td>수정</td><td>관리자(빨강)와 기사(긴급) 화면에 긴급 표시 반영</td><td>07.29</td></tr><tr><th>AI 추천 지시서 중복 발송</th><td>수정</td><td>발송 후 추천 목록에서 제거</td><td>07.29</td></tr><tr><th>기사 경로 지도의 고장 수거 표시</th><td>수정</td><td>초록 배치 대여소 대신 노랑 고장, 빨강 수거로 표시</td><td>07.29</td></tr><tr><th>README와 노션 제출물</th><td>보강</td><td>  • 노션도 최종 제출 대상 (강사 안내)<br/>  • README 데이터 출처와 수집 항목 보강 (07.30 재검사)<br/>  • 4개 자치구 선정 이유 추가 (08.02 강사 피드백)</td><td>07.29 ~ 08.02</td></tr></tbody></table></div>
<h2>6️⃣ 사용성 점검</h2>
<div class="n-tw"><table class="n-table"><thead><tr><th>점검 항목</th><th>결과</th><th>조치</th><th>날짜</th></tr></thead><tbody><tr><th>이용자 지표 기준</th><td>확인</td><td>  • 이용자 지표가 실시간 값이 아니라 서비스 안의 대여 기록 기준임을 확인<br/>  • 이용자 페이지 일부 문구 변경</td><td>08.01</td></tr><tr><th>기사 지시 카드 버튼 문구</th><td>수정</td><td>[지시 시작]을 [수행 시작]으로 변경</td><td>08.01</td></tr><tr><th>고장 신고가 긴급 알림으로 표시</th><td>수정</td><td>고장 신고와 고장 수거 지시서를 긴급과 분리해 표시 (v1.0 <code>header.js</code>)</td><td>08.01 ~ 08.02</td></tr><tr><th>실시간 데이터 연동 미작동</th><td>수정</td><td>실시간 연동 오류 수정</td><td>08.01</td></tr><tr><th>자전거 이동 흐름 데이터</th><td>확인</td><td><code>rt_bike_status</code>는 대여소별 거치 대수 스냅샷이라 이동 흐름 없음 ⇒ 흐름 분석은 대여 이력 사용</td><td>08.01</td></tr><tr><th>Railway 배포</th><td><span style="background:rgba(120,120,120,.12);">⚠ 실패</span></td><td>팀 데이터가 Railway 무료 요금제 한도보다 커서 실패, 이후 고도화 작업에서 다시 배포 예정</td><td>08.02</td></tr></tbody></table></div>
<h2>알려진 한계</h2>
<ul>
<li><span style="background:rgba(120,120,120,.12);">⚠ v1.0 저장소에는 테스트 코드와 테스트 패키지가 없어 자동화 테스트 없이 화면 점검과 강사 점검으로 검증</span></li>
<li><span style="background:rgba(120,120,120,.12);">⚠ 07.28 데이터 연결, 백엔드, 모델 서빙을 한 사람이 하루 만에 진행해 교차 검토가 부족했음 (07.29 팀 대화)</span></li>
<li><span style="background:rgba(120,120,120,.12);">⚠ 08.02 Railway 배포는 팀 데이터가 Railway 무료 요금제 한도보다 커서 실패, 이후 고도화 작업에서 다시 배포 예정</span></li>
<li>README v1.0의 개선사항(실시간 인구 예보 부재, 일반과 새싹 미구분 실시간 재고 등)은 백로그에서 관리</li>
</ul>
<h2>관련 문서</h2>
<ul>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a480dca798e8202b5cfa05">피드백</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a48037bad8e9741e2d7390">중간 점검(1)</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a48087a0a6fbc4de626e48">중간 점검(2)</a></li>
<li><a class="n-link" href="#seoul_bike/n/43e8f1a411a480cb8124e56d8f1fb318">트러블 슈팅</a></li>
<li><a class="n-link" href="#seoul_bike/n/4428f1a411a4815799ebe1a41d647e12">백로그</a></li>
</ul>
