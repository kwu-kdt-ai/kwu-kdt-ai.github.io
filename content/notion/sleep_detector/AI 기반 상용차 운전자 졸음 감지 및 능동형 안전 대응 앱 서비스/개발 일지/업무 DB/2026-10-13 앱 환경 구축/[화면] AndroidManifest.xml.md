---
id: 6b08f1a411a482f88b59016163182961
제목: '[화면] AndroidManifest.xml'
상위_페이지_id: dfb8f1a411a482d090f38112db5313cd
순서: 640
형식: html
---

<ul>
<li>음성 출력만 반영되어있던 코드에서 음성 인식과 , 위치 기능 관련 권한 추가</li>
</ul>
<pre><code class="language-xml">&lt;manifest xmlns:android="http://schemas.android.com/apk/res/android"&gt;
    &lt;!-- 앱이 기기의 특정 기능(인터넷, 갤러리, 카메라)에 접근할 수 있도록 사용자에게 허가를 요청하는 선언 --&gt;
    &lt;uses-permission android:name="android.permission.INTERNET"/&gt;
    &lt;!-- 사진 읽기 (Android 13+) --&gt;
    &lt;uses-permission android:name="android.permission.READ_MEDIA_IMAGES"/&gt;
    &lt;!-- 사진 읽기 (Android 12 이하) --&gt;
    &lt;uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE"/&gt;
    &lt;uses-permission android:name="android.permission.CAMERA"/&gt;
    &lt;!-- GPS 위치: 정확(수 m) / 대략(수백 m) --&gt;
    &lt;uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/&gt;
    &lt;uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION"/&gt;
    &lt;!-- 운전 중 음성 퀴즈: 마이크로 기사 대답 듣기 (speech_to_text) --&gt;
    &lt;uses-permission android:name="android.permission.RECORD_AUDIO"/&gt;
    &lt;!-- 운행 중 화면 꺼짐 방지 (wakelock_plus) --&gt;
    &lt;uses-permission android:name="android.permission.WAKE_LOCK"/&gt;


    &lt;application
        android:label="sleep_detector"
        android:name="${applicationName}"
        android:icon="@mipmap/ic_launcher"
        android:usesCleartextTraffic="true"&gt;
        &lt;activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop"
            android:taskAffinity=""
            android:theme="@style/LaunchTheme"
            android:configChanges="orientation|keyboardHidden|keyboard|screenSize|smallestScreenSize|locale|layoutDirection|fontScale|screenLayout|density|uiMode"
            android:hardwareAccelerated="true"
            android:windowSoftInputMode="adjustResize"&gt;
            &lt;!-- Specifies an Android theme to apply to this Activity as soon as
                 the Android process has started. This theme is visible to the user
                 while the Flutter UI initializes. After that, this theme continues
                 to determine the Window background behind the Flutter UI. --&gt;
            &lt;meta-data
              android:name="io.flutter.embedding.android.NormalTheme"
              android:resource="@style/NormalTheme"
              /&gt;
            &lt;intent-filter&gt;
                &lt;action android:name="android.intent.action.MAIN"/&gt;
                &lt;category android:name="android.intent.category.LAUNCHER"/&gt;
            &lt;/intent-filter&gt;
        &lt;/activity&gt;
        &lt;!-- Don't delete the meta-data below.
             This is used by the Flutter tool to generate GeneratedPluginRegistrant.java --&gt;
        &lt;meta-data
            android:name="flutterEmbedding"
            android:value="2" /&gt;
    &lt;/application&gt;
    &lt;!-- Required to query activities that can process text, see:
         https://developer.android.com/training/package-visibility and
         https://developer.android.com/reference/android/content/Intent#ACTION_PROCESS_TEXT.

         In particular, this is used by the Flutter engine in io.flutter.plugin.text.ProcessTextPlugin. --&gt;
    &lt;queries&gt;
        &lt;intent&gt;
            &lt;action android:name="android.intent.action.PROCESS_TEXT"/&gt;
            &lt;data android:mimeType="text/plain"/&gt;
        &lt;/intent&gt;
        &lt;!-- Android 11+ : 폰의 음성인식(STT) · 음성합성(TTS) 엔진을 찾을 수 있게 선언 --&gt;
        &lt;intent&gt;
            &lt;action android:name="android.speech.RecognitionService"/&gt;
        &lt;/intent&gt;
        &lt;intent&gt;
            &lt;action android:name="android.intent.action.TTS_SERVICE"/&gt;
        &lt;/intent&gt;
    &lt;/queries&gt;
&lt;/manifest&gt;
</code></pre>
