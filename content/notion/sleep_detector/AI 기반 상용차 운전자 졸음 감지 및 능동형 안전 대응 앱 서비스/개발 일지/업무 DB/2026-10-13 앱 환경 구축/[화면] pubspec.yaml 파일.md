---
id: e818f1a411a4823a91cd81271564eb04
제목: '[화면] pubspec.yaml 파일'
상위_페이지_id: dfb8f1a411a482d090f38112db5313cd
순서: 630
형식: html
---

<ul>
<li>위치 기능 gps 추가</li>
<li>기획안 요구사항 반영</li>
<li>‘^’ 빼고 버전 고정</li>
</ul>
<pre><code class="language-yaml">name: sleep_detector
description: "A new Flutter project."
publish_to: 'none'

version: 1.0.0+1

environment:
  sdk: ^3.12.2

dependencies:
  flutter:
    sdk: flutter
  http: ^1.2.0 # 서버 통신
  flutter_secure_storage: ^10.0.0 # 토큰 안전 저장
  firebase_core: ^3.6.0 # 인증 (구글 = Firebase)
  firebase_auth: ^5.3.0
  google_sign_in: ^7.0.0

  image_picker: ^1.1.2 # 사진 고르기
  http_parser: ^4.0.2 # 파일 형식 지정

  # 🔽 [추가완료] GPS 위치 기능 패키지
  geolocator: ^13.0.1        # 현재 위치(GPS) 가져오기

  # 🔽 [추가완료] 기획안에 필요한 카메라, 화면 유지, 음성 기능 패키지
  camera: ^0.11.0+2          # 전면 카메라 사용[cite: 3]
  wakelock_plus: ^1.2.8      # 운전 중 화면 꺼짐 방지[cite: 3]
  flutter_tts: ^4.2.0        # AI가 말하는 기능 (TTS)[cite: 3]
  speech_to_text: ^7.0.0     # 기사의 목소리를 인식하는 기능 (STT)[cite: 3]

  # 🔽 [추가완료] 10.13 기획안: ML Kit 얼굴 인식 및 이미지 변환 패키지 (버전 고정)[cite: 4, 5]
  google_mlkit_face_detection: 0.12.0  # 폰에서 눈 감김 1차 판정 (^ 없이 버전 고정)[cite: 4, 5]
  image: 4.3.0                         # 감긴 프레임(CameraImage)을 jpg로 변환 (^ 없이 버전 고정)[cite: 4, 5]

  cupertino_icons: ^1.0.8

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^6.0.0

flutter:
  uses-material-design: true</code></pre>
