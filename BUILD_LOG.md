# Лог сборки APK

Статус: success

```
# Лог сборки APK
Старт: Tue Dec  1 18:23:08 UTC 2026
Ветка: main
Событие: push
Runner: Linux
OK: web-папка
npm warn deprecated tar@6.2.1: Old versions of tar are not supported, and contain widely publicized security vulnerabilities, which have been fixed in the current version. Please update. Support for old versions may be purchased (at exorbitant rates) by contacting i@izs.me
npm warn deprecated glob@9.3.5: Old versions of glob are not supported, and contain widely publicized security vulnerabilities, which have been fixed in the current version. Please update. Support for old versions may be purchased (at exorbitant rates) by contacting i@izs.me

added 106 packages in 4s
[warn] The bundledWebRuntime configuration option has been deprecated. Can be safely deleted.
✔ Adding native android project in android in 20.31ms
✔ add in 20.53ms
✔ Copying web assets from www to android/app/src/main/assets/public in 1.44ms
✔ Creating capacitor.config.json in android/app/src/main/assets in 244.74μs
✔ copy android in 6.09ms
✔ Updating Android plugins in 968.69μs
[info] Found 7 Capacitor plugins for android:
       @capacitor/camera@6.1.3
       @capacitor/clipboard@6.0.3
       @capacitor/device@6.0.3
       @capacitor/geolocation@6.1.1
       @capacitor/haptics@6.0.3
       @capacitor-community/speech-recognition@6.0.1
       @capacitor-community/text-to-speech@5.1.0
✔ update android in 18.56ms
✔ Syncing Gradle in 158.62μs
[success] android platform added!
Follow the Developer Workflow guide to get building:
https://capacitorjs.com/docs/basics/workflow
--- version ---
10:        versionCode 196
11:        versionName "1.2.0"
OK: постоянный ключ подписи найден — подпись стабильная
[warn] The bundledWebRuntime configuration option has been deprecated. Can be safely deleted.
✔ Copying web assets from www to android/app/src/main/assets/public in 3.54ms
✔ Creating capacitor.config.json in android/app/src/main/assets in 677.52μs
✔ copy android in 9.85ms
✔ Updating Android plugins in 958.41μs
[info] Found 7 Capacitor plugins for android:
       @capacitor/camera@6.1.3
       @capacitor/clipboard@6.0.3
       @capacitor/device@6.0.3
       @capacitor/geolocation@6.1.1
       @capacitor/haptics@6.0.3
       @capacitor-community/speech-recognition@6.0.1
       @capacitor-community/text-to-speech@5.1.0
✔ update android in 24.63ms
[info] Sync finished in 0.044s
OK: AndroidManifest.xml обновлён
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

        <queries>
        <intent><action android:name="android.speech.RecognitionService"/></intent>
        <intent><action android:name="android.intent.action.TTS_SERVICE"/></intent>
    </queries>
        <uses-permission android:name="android.permission.FLASHLIGHT"/>
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PROJECTION"/>
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
    <uses-permission android:name="android.permission.RECORD_AUDIO"/>
    <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/AppTheme">

        <activity
            android:configChanges="orientation|keyboardHidden|keyboard|screenSize|locale|smallestScreenSize|screenLayout|uiMode"
            android:name=".MainActivity"
            android:label="@string/title_activity_main"
            android:theme="@style/AppTheme.NoActionBarLaunch"
            android:launchMode="singleTask"
            android:exported="true">

            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>

        </activity>

        <provider
            android:name="androidx.core.content.FileProvider"
            android:authorities="${applicationId}.fileprovider"
            android:exported="false"
            android:grantUriPermissions="true">
            <meta-data
                android:name="android.support.FILE_PROVIDER_PATHS"
                android:resource="@xml/file_paths"></meta-data>
        </provider>
        <provider
        android:name="androidx.core.content.FileProvider"
        android:authorities="${applicationId}.fileprovider"
        android:exported="false"
        android:grantUriPermissions="true">
        <meta-data
            android:name="android.support.FILE_PROVIDER_PATHS"
            android:resource="@xml/file_paths" />
    </provider>
    <service android:name=".ScreenCaptureService" android:foregroundServiceType="mediaProjection" android:exported="false"/>
    <service android:name=".NexusAccessibilityService" android:exported="true" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
        <intent-filter>
            <action android:name="android.accessibilityservice.AccessibilityService"/>
        </intent-filter>
        <meta-data android:name="android.accessibilityservice" android:resource="@xml/nexus_accessibility"/>
    </service>
</application>

    <!-- Permissions -->

    <uses-permission android:name="android.permission.INTERNET" />
</manifest>

--- java ---
total 44
drwxr-xr-x 2 runner runner 4096 Dec  1 18:23 .
drwxr-xr-x 3 runner runner 4096 Dec  1 18:23 ..
-rw-r--r-- 1 runner runner  412 Dec  1 18:23 MainActivity.java
-rw-r--r-- 1 runner runner 2353 Dec  1 18:23 NexusAccessibilityService.java
-rw-r--r-- 1 runner runner 3141 Dec  1 18:23 NexusControlPlugin.java
-rw-r--r-- 1 runner runner 8434 Dec  1 18:23 NexusNativePlugin.java
-rw-r--r-- 1 runner runner 6751 Dec  1 18:23 ScreenCaptureService.java
-rw-r--r-- 1 runner runner 3362 Dec  1 18:23 ScreenPlugin.java
Downloading https://services.gradle.org/distributions/gradle-8.2.1-all.zip
..................10%..................20%...................30%..................40%...................50%..................60%..................70%...................80%..................90%...................100%

Welcome to Gradle 8.2.1!

Here are the highlights of this release:
 - Kotlin DSL: new reference documentation, assignment syntax by default
 - Kotlin DSL is now the default with Gradle init
 - Improved suggestions to resolve errors in console output
 - Reduced sync memory consumption

For more details see https://docs.gradle.org/8.2.1/release-notes.html

To honour the JVM settings for this build a single-use Daemon process will be forked. For more on this, please refer to https://docs.gradle.org/8.2.1/userguide/gradle_daemon.html#sec:disabling_the_daemon in the Gradle documentation.
Daemon will be stopped at the end of the build 

> Configure project :app
WARNING: Using flatDir should be avoided because it doesn't support any meta-data formats.

> Configure project :capacitor-cordova-android-plugins
WARNING: Using flatDir should be avoided because it doesn't support any meta-data formats.
Warning: SDK processing. This version only understands SDK XML versions up to 3 but an SDK XML file of version 4 was encountered. This can happen if you use versions of Android Studio and the command-line tools that were released at different times.

> Task :app:preBuild UP-TO-DATE
> Task :app:preDebugBuild UP-TO-DATE
> Task :app:mergeDebugNativeDebugMetadata NO-SOURCE
> Task :app:javaPreCompileDebug
> Task :capacitor-android:preBuild UP-TO-DATE
> Task :capacitor-android:preDebugBuild UP-TO-DATE
> Task :capacitor-camera:preBuild UP-TO-DATE
> Task :capacitor-camera:preDebugBuild UP-TO-DATE
> Task :capacitor-android:writeDebugAarMetadata
> Task :capacitor-camera:writeDebugAarMetadata
> Task :capacitor-clipboard:preBuild UP-TO-DATE
> Task :capacitor-clipboard:preDebugBuild UP-TO-DATE
> Task :capacitor-community-speech-recognition:preBuild UP-TO-DATE
> Task :capacitor-community-speech-recognition:preDebugBuild UP-TO-DATE
> Task :capacitor-clipboard:writeDebugAarMetadata
> Task :capacitor-community-text-to-speech:preBuild UP-TO-DATE
> Task :capacitor-community-text-to-speech:preDebugBuild UP-TO-DATE
> Task :capacitor-community-speech-recognition:writeDebugAarMetadata
> Task :capacitor-cordova-android-plugins:preBuild UP-TO-DATE
> Task :capacitor-community-text-to-speech:writeDebugAarMetadata
> Task :capacitor-cordova-android-plugins:preDebugBuild UP-TO-DATE
> Task :capacitor-device:preBuild UP-TO-DATE
> Task :capacitor-cordova-android-plugins:writeDebugAarMetadata
> Task :capacitor-device:preDebugBuild UP-TO-DATE
> Task :capacitor-geolocation:preBuild UP-TO-DATE
> Task :capacitor-geolocation:preDebugBuild UP-TO-DATE
> Task :capacitor-device:writeDebugAarMetadata
> Task :capacitor-geolocation:writeDebugAarMetadata
> Task :capacitor-haptics:preBuild UP-TO-DATE
> Task :capacitor-haptics:preDebugBuild UP-TO-DATE
> Task :capacitor-haptics:writeDebugAarMetadata
> Task :app:generateDebugResValues
> Task :app:checkDebugAarMetadata
> Task :capacitor-android:generateDebugResValues
> Task :capacitor-android:generateDebugResources
> Task :capacitor-android:packageDebugResources
> Task :capacitor-camera:generateDebugResValues
> Task :capacitor-camera:generateDebugResources
> Task :capacitor-camera:packageDebugResources
> Task :capacitor-clipboard:generateDebugResValues
> Task :capacitor-clipboard:generateDebugResources
> Task :capacitor-clipboard:packageDebugResources
> Task :capacitor-community-speech-recognition:generateDebugResValues
> Task :capacitor-community-speech-recognition:generateDebugResources
> Task :capacitor-community-speech-recognition:packageDebugResources
> Task :capacitor-community-text-to-speech:generateDebugResValues
> Task :capacitor-community-text-to-speech:generateDebugResources
> Task :capacitor-community-text-to-speech:packageDebugResources
> Task :capacitor-cordova-android-plugins:generateDebugResValues
> Task :capacitor-cordova-android-plugins:generateDebugResources
> Task :capacitor-cordova-android-plugins:packageDebugResources
> Task :capacitor-device:generateDebugResValues
> Task :capacitor-device:generateDebugResources
> Task :capacitor-device:packageDebugResources
> Task :capacitor-geolocation:generateDebugResValues
> Task :capacitor-geolocation:generateDebugResources
> Task :capacitor-geolocation:packageDebugResources
> Task :capacitor-haptics:generateDebugResValues
> Task :capacitor-haptics:generateDebugResources
> Task :capacitor-haptics:packageDebugResources
> Task :app:mapDebugSourceSetPaths
> Task :app:generateDebugResources
> Task :app:packageDebugResources
> Task :app:createDebugCompatibleScreenManifests
> Task :app:extractDeepLinksDebug
> Task :capacitor-android:extractDeepLinksDebug
> Task :capacitor-camera:extractDeepLinksDebug
> Task :capacitor-camera:processDebugManifest
> Task :app:parseDebugLocalResources
> Task :capacitor-android:processDebugManifest
> Task :capacitor-clipboard:extractDeepLinksDebug
> Task :capacitor-community-speech-recognition:extractDeepLinksDebug
> Task :capacitor-clipboard:processDebugManifest
> Task :capacitor-community-speech-recognition:processDebugManifest
> Task :capacitor-community-text-to-speech:extractDeepLinksDebug
> Task :capacitor-community-text-to-speech:processDebugManifest
> Task :capacitor-cordova-android-plugins:extractDeepLinksDebug
> Task :capacitor-device:extractDeepLinksDebug
> Task :capacitor-geolocation:extractDeepLinksDebug
> Task :capacitor-cordova-android-plugins:processDebugManifest
> Task :capacitor-device:processDebugManifest
> Task :capacitor-geolocation:processDebugManifest
> Task :capacitor-haptics:extractDeepLinksDebug
> Task :capacitor-haptics:processDebugManifest
> Task :app:mergeDebugResources
> Task :capacitor-android:compileDebugLibraryResources
> Task :app:processDebugMainManifest
> Task :app:processDebugManifest
> Task :capacitor-camera:compileDebugLibraryResources
> Task :app:processDebugManifestForPackage
> Task :capacitor-android:parseDebugLocalResources
> Task :capacitor-camera:parseDebugLocalResources
> Task :capacitor-clipboard:compileDebugLibraryResources
> Task :capacitor-clipboard:parseDebugLocalResources
> Task :capacitor-community-speech-recognition:compileDebugLibraryResources
> Task :capacitor-camera:generateDebugRFile
> Task :capacitor-android:generateDebugRFile
> Task :capacitor-clipboard:generateDebugRFile
> Task :capacitor-community-text-to-speech:compileDebugLibraryResources
> Task :capacitor-community-speech-recognition:parseDebugLocalResources
> Task :capacitor-community-text-to-speech:parseDebugLocalResources
> Task :capacitor-community-speech-recognition:generateDebugRFile
> Task :capacitor-community-text-to-speech:generateDebugRFile
> Task :capacitor-cordova-android-plugins:compileDebugLibraryResources
> Task :capacitor-cordova-android-plugins:parseDebugLocalResources
> Task :capacitor-device:compileDebugLibraryResources
> Task :capacitor-geolocation:compileDebugLibraryResources
> Task :capacitor-device:parseDebugLocalResources
> Task :capacitor-cordova-android-plugins:generateDebugRFile
> Task :capacitor-geolocation:parseDebugLocalResources
> Task :capacitor-device:generateDebugRFile
> Task :capacitor-geolocation:generateDebugRFile
> Task :capacitor-haptics:compileDebugLibraryResources
> Task :capacitor-haptics:parseDebugLocalResources
> Task :capacitor-android:javaPreCompileDebug
> Task :capacitor-haptics:generateDebugRFile

> Task :capacitor-android:compileDebugJavaWithJavac
Note: Some input files use unchecked or unsafe operations.
Note: Recompile with -Xlint:unchecked for details.

> Task :capacitor-clipboard:javaPreCompileDebug
> Task :capacitor-camera:javaPreCompileDebug
> Task :capacitor-community-speech-recognition:javaPreCompileDebug
> Task :capacitor-community-text-to-speech:javaPreCompileDebug
> Task :capacitor-cordova-android-plugins:javaPreCompileDebug
> Task :capacitor-android:bundleLibCompileToJarDebug
> Task :capacitor-device:javaPreCompileDebug
> Task :app:processDebugResources

> Task :capacitor-camera:compileDebugJavaWithJavac
Note: /home/runner/work/nexus_ai_control/nexus_ai_control/node_modules/@capacitor/camera/android/src/main/java/com/capacitorjs/plugins/camera/CameraBottomSheetDialogFragment.java uses unchecked or unsafe operations.
Note: Recompile with -Xlint:unchecked for details.

> Task :capacitor-camera:bundleLibCompileToJarDebug
> Task :capacitor-clipboard:compileDebugJavaWithJavac
> Task :capacitor-clipboard:bundleLibCompileToJarDebug
> Task :capacitor-community-speech-recognition:compileDebugJavaWithJavac
> Task :capacitor-community-speech-recognition:bundleLibCompileToJarDebug

> Task :capacitor-community-text-to-speech:compileDebugJavaWithJavac
Note: /home/runner/work/nexus_ai_control/nexus_ai_control/node_modules/@capacitor-community/text-to-speech/android/src/main/java/com/getcapacitor/community/tts/TextToSpeech.java uses or overrides a deprecated API.
Note: Recompile with -Xlint:deprecation for details.
Note: /home/runner/work/nexus_ai_control/nexus_ai_control/node_modules/@capacitor-community/text-to-speech/android/src/main/java/com/getcapacitor/community/tts/TextToSpeech.java uses unchecked or unsafe operations.
Note: Recompile with -Xlint:unchecked for details.

> Task :capacitor-cordova-android-plugins:compileDebugJavaWithJavac NO-SOURCE
> Task :capacitor-community-text-to-speech:bundleLibCompileToJarDebug
> Task :capacitor-cordova-android-plugins:bundleLibCompileToJarDebug
> Task :capacitor-device:compileDebugJavaWithJavac
> Task :capacitor-device:bundleLibCompileToJarDebug
> Task :capacitor-geolocation:javaPreCompileDebug
> Task :capacitor-haptics:javaPreCompileDebug
> Task :capacitor-geolocation:compileDebugJavaWithJavac
> Task :capacitor-geolocation:bundleLibCompileToJarDebug
> Task :capacitor-haptics:compileDebugJavaWithJavac
> Task :capacitor-haptics:bundleLibCompileToJarDebug
> Task :app:mergeDebugShaders

> Task :app:compileDebugJavaWithJavac
Note: Some input files use or override a deprecated API.
Note: Recompile with -Xlint:deprecation for details.

> Task :app:compileDebugShaders NO-SOURCE
> Task :app:generateDebugAssets UP-TO-DATE
> Task :capacitor-android:mergeDebugShaders
> Task :capacitor-android:compileDebugShaders NO-SOURCE
> Task :capacitor-android:generateDebugAssets UP-TO-DATE
> Task :capacitor-android:packageDebugAssets
> Task :capacitor-camera:mergeDebugShaders
> Task :capacitor-camera:compileDebugShaders NO-SOURCE
> Task :capacitor-camera:generateDebugAssets UP-TO-DATE
> Task :capacitor-camera:packageDebugAssets
> Task :capacitor-clipboard:mergeDebugShaders
> Task :capacitor-clipboard:compileDebugShaders NO-SOURCE
> Task :capacitor-clipboard:generateDebugAssets UP-TO-DATE
> Task :capacitor-clipboard:packageDebugAssets
> Task :capacitor-community-speech-recognition:mergeDebugShaders
> Task :capacitor-community-speech-recognition:compileDebugShaders NO-SOURCE
> Task :capacitor-community-speech-recognition:generateDebugAssets UP-TO-DATE
> Task :capacitor-community-speech-recognition:packageDebugAssets
> Task :capacitor-community-text-to-speech:mergeDebugShaders
> Task :capacitor-community-text-to-speech:compileDebugShaders NO-SOURCE
> Task :capacitor-community-text-to-speech:generateDebugAssets UP-TO-DATE
> Task :capacitor-community-text-to-speech:packageDebugAssets
> Task :capacitor-cordova-android-plugins:mergeDebugShaders
> Task :capacitor-cordova-android-plugins:compileDebugShaders NO-SOURCE
> Task :capacitor-cordova-android-plugins:generateDebugAssets UP-TO-DATE
> Task :capacitor-cordova-android-plugins:packageDebugAssets
> Task :capacitor-device:mergeDebugShaders
> Task :capacitor-device:compileDebugShaders NO-SOURCE
> Task :capacitor-device:generateDebugAssets UP-TO-DATE
> Task :capacitor-device:packageDebugAssets
> Task :capacitor-geolocation:mergeDebugShaders
> Task :capacitor-geolocation:compileDebugShaders NO-SOURCE
> Task :capacitor-geolocation:generateDebugAssets UP-TO-DATE
> Task :capacitor-geolocation:packageDebugAssets
> Task :capacitor-haptics:mergeDebugShaders
> Task :capacitor-haptics:compileDebugShaders NO-SOURCE
> Task :capacitor-haptics:generateDebugAssets UP-TO-DATE
> Task :capacitor-haptics:packageDebugAssets
> Task :app:mergeDebugAssets
> Task :app:compressDebugAssets
> Task :capacitor-camera:bundleLibRuntimeToJarDebug
> Task :capacitor-clipboard:bundleLibRuntimeToJarDebug
> Task :capacitor-android:bundleLibRuntimeToJarDebug
> Task :capacitor-device:bundleLibRuntimeToJarDebug
> Task :capacitor-geolocation:bundleLibRuntimeToJarDebug
> Task :capacitor-haptics:bundleLibRuntimeToJarDebug
> Task :capacitor-community-speech-recognition:bundleLibRuntimeToJarDebug
> Task :capacitor-community-text-to-speech:bundleLibRuntimeToJarDebug
> Task :capacitor-cordova-android-plugins:bundleLibRuntimeToJarDebug
> Task :app:desugarDebugFileDependencies
> Task :app:dexBuilderDebug
> Task :app:processDebugJavaRes NO-SOURCE
> Task :capacitor-android:processDebugJavaRes NO-SOURCE
> Task :capacitor-camera:processDebugJavaRes NO-SOURCE
> Task :capacitor-clipboard:processDebugJavaRes NO-SOURCE
> Task :capacitor-community-speech-recognition:processDebugJavaRes NO-SOURCE
> Task :capacitor-community-text-to-speech:processDebugJavaRes NO-SOURCE
> Task :capacitor-cordova-android-plugins:processDebugJavaRes NO-SOURCE
> Task :capacitor-device:processDebugJavaRes NO-SOURCE
> Task :capacitor-geolocation:processDebugJavaRes NO-SOURCE
> Task :capacitor-haptics:processDebugJavaRes NO-SOURCE
> Task :app:checkDebugDuplicateClasses
> Task :app:mergeDebugJavaResource

> Task :app:mergeDebugGlobalSynthetics
WARNING: /home/runner/.gradle/caches/transforms-3/8ddc58df0346cae91c8be1c7d4a4fd89/transformed/play-services-location-21.1.0-runtime.jar: D8: The companion object Companion could not be found in class com.google.android.gms.internal.location.zze

> Task :app:mergeDebugJniLibFolders
> Task :capacitor-android:mergeDebugJniLibFolders
> Task :capacitor-android:mergeDebugNativeLibs NO-SOURCE
> Task :app:mergeProjectDexDebug
> Task :capacitor-android:copyDebugJniLibsProjectOnly
> Task :capacitor-camera:mergeDebugJniLibFolders
> Task :capacitor-camera:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-camera:copyDebugJniLibsProjectOnly
> Task :app:mergeLibDexDebug
> Task :capacitor-clipboard:mergeDebugJniLibFolders
> Task :capacitor-clipboard:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-clipboard:copyDebugJniLibsProjectOnly
> Task :capacitor-community-speech-recognition:mergeDebugJniLibFolders
> Task :capacitor-community-speech-recognition:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-community-speech-recognition:copyDebugJniLibsProjectOnly
> Task :capacitor-community-text-to-speech:mergeDebugJniLibFolders
> Task :capacitor-community-text-to-speech:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-community-text-to-speech:copyDebugJniLibsProjectOnly
> Task :capacitor-cordova-android-plugins:mergeDebugJniLibFolders
> Task :capacitor-cordova-android-plugins:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-cordova-android-plugins:copyDebugJniLibsProjectOnly
> Task :capacitor-device:mergeDebugJniLibFolders
> Task :capacitor-device:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-device:copyDebugJniLibsProjectOnly
> Task :capacitor-geolocation:mergeDebugJniLibFolders
> Task :capacitor-geolocation:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-geolocation:copyDebugJniLibsProjectOnly
> Task :capacitor-haptics:mergeDebugJniLibFolders
> Task :capacitor-haptics:mergeDebugNativeLibs NO-SOURCE
> Task :capacitor-haptics:copyDebugJniLibsProjectOnly
> Task :app:validateSigningDebug
> Task :app:mergeDebugNativeLibs NO-SOURCE
> Task :app:stripDebugDebugSymbols NO-SOURCE
> Task :app:writeDebugAppMetadata
> Task :app:writeDebugSigningConfigVersions
> Task :capacitor-android:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-android:copyDebugJniLibsProjectAndLocalJars
> Task :app:mergeExtDexDebug
> Task :capacitor-android:extractDebugAnnotations
> Task :capacitor-android:extractDeepLinksForAarDebug
> Task :capacitor-android:mergeDebugGeneratedProguardFiles
> Task :capacitor-android:mergeDebugConsumerProguardFiles
> Task :capacitor-android:prepareDebugArtProfile
> Task :capacitor-android:prepareLintJarForPublish
> Task :capacitor-camera:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-camera:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-android:mergeDebugJavaResource
> Task :capacitor-camera:extractDebugAnnotations
> Task :capacitor-android:syncDebugLibJars
> Task :capacitor-android:bundleDebugAar
> Task :capacitor-android:assembleDebug
> Task :capacitor-camera:extractDeepLinksForAarDebug
> Task :capacitor-camera:mergeDebugGeneratedProguardFiles
> Task :capacitor-camera:mergeDebugConsumerProguardFiles
> Task :capacitor-camera:prepareDebugArtProfile
> Task :capacitor-camera:prepareLintJarForPublish
> Task :capacitor-clipboard:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-camera:mergeDebugJavaResource
> Task :capacitor-clipboard:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-clipboard:extractDebugAnnotations
> Task :capacitor-camera:syncDebugLibJars
> Task :capacitor-camera:bundleDebugAar
> Task :capacitor-camera:assembleDebug
> Task :capacitor-clipboard:extractDeepLinksForAarDebug
> Task :capacitor-clipboard:mergeDebugGeneratedProguardFiles
> Task :capacitor-clipboard:mergeDebugConsumerProguardFiles
> Task :capacitor-clipboard:prepareDebugArtProfile
> Task :capacitor-clipboard:prepareLintJarForPublish
> Task :capacitor-clipboard:mergeDebugJavaResource
> Task :capacitor-community-speech-recognition:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-clipboard:syncDebugLibJars
> Task :capacitor-clipboard:bundleDebugAar
> Task :capacitor-clipboard:assembleDebug
> Task :capacitor-community-speech-recognition:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-community-speech-recognition:extractDebugAnnotations
> Task :capacitor-community-speech-recognition:extractDeepLinksForAarDebug
> Task :capacitor-community-speech-recognition:mergeDebugGeneratedProguardFiles
> Task :capacitor-community-speech-recognition:mergeDebugConsumerProguardFiles
> Task :capacitor-community-speech-recognition:prepareDebugArtProfile
> Task :capacitor-community-speech-recognition:prepareLintJarForPublish
> Task :capacitor-community-speech-recognition:mergeDebugJavaResource
> Task :capacitor-community-speech-recognition:syncDebugLibJars
> Task :capacitor-community-speech-recognition:bundleDebugAar
> Task :capacitor-community-speech-recognition:assembleDebug
> Task :capacitor-community-text-to-speech:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-community-text-to-speech:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-community-text-to-speech:extractDebugAnnotations
> Task :capacitor-community-text-to-speech:extractDeepLinksForAarDebug
> Task :capacitor-community-text-to-speech:mergeDebugGeneratedProguardFiles
> Task :capacitor-community-text-to-speech:mergeDebugConsumerProguardFiles
> Task :capacitor-community-text-to-speech:prepareDebugArtProfile
> Task :capacitor-community-text-to-speech:prepareLintJarForPublish
> Task :capacitor-community-text-to-speech:mergeDebugJavaResource
> Task :capacitor-cordova-android-plugins:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-community-text-to-speech:syncDebugLibJars
> Task :capacitor-community-text-to-speech:bundleDebugAar
> Task :capacitor-community-text-to-speech:assembleDebug
> Task :capacitor-cordova-android-plugins:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-cordova-android-plugins:extractDebugAnnotations
> Task :capacitor-cordova-android-plugins:extractDeepLinksForAarDebug
> Task :capacitor-cordova-android-plugins:mergeDebugGeneratedProguardFiles
> Task :app:packageDebug
> Task :app:createDebugApkListingFileRedirect
> Task :app:assembleDebug
> Task :capacitor-cordova-android-plugins:mergeDebugConsumerProguardFiles
> Task :capacitor-cordova-android-plugins:prepareDebugArtProfile
> Task :capacitor-cordova-android-plugins:prepareLintJarForPublish
> Task :capacitor-device:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-cordova-android-plugins:mergeDebugJavaResource
> Task :capacitor-device:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-cordova-android-plugins:syncDebugLibJars
> Task :capacitor-cordova-android-plugins:bundleDebugAar
> Task :capacitor-cordova-android-plugins:assembleDebug
> Task :capacitor-device:extractDebugAnnotations
> Task :capacitor-device:extractDeepLinksForAarDebug
> Task :capacitor-device:mergeDebugGeneratedProguardFiles
> Task :capacitor-device:mergeDebugConsumerProguardFiles
> Task :capacitor-device:prepareDebugArtProfile
> Task :capacitor-device:prepareLintJarForPublish
> Task :capacitor-geolocation:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-geolocation:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-device:mergeDebugJavaResource
> Task :capacitor-geolocation:extractDebugAnnotations
> Task :capacitor-device:syncDebugLibJars
> Task :capacitor-device:bundleDebugAar
> Task :capacitor-device:assembleDebug
> Task :capacitor-geolocation:extractDeepLinksForAarDebug
> Task :capacitor-geolocation:mergeDebugGeneratedProguardFiles
> Task :capacitor-geolocation:mergeDebugConsumerProguardFiles
> Task :capacitor-geolocation:prepareDebugArtProfile
> Task :capacitor-geolocation:prepareLintJarForPublish
> Task :capacitor-haptics:stripDebugDebugSymbols NO-SOURCE
> Task :capacitor-geolocation:mergeDebugJavaResource
> Task :capacitor-haptics:copyDebugJniLibsProjectAndLocalJars
> Task :capacitor-geolocation:syncDebugLibJars
> Task :capacitor-geolocation:bundleDebugAar
> Task :capacitor-geolocation:assembleDebug
> Task :capacitor-haptics:extractDebugAnnotations
> Task :capacitor-haptics:extractDeepLinksForAarDebug
> Task :capacitor-haptics:mergeDebugGeneratedProguardFiles
> Task :capacitor-haptics:mergeDebugConsumerProguardFiles
> Task :capacitor-haptics:prepareDebugArtProfile
> Task :capacitor-haptics:prepareLintJarForPublish
> Task :capacitor-haptics:mergeDebugJavaResource
> Task :capacitor-haptics:syncDebugLibJars
> Task :capacitor-haptics:bundleDebugAar
> Task :capacitor-haptics:assembleDebug

BUILD SUCCESSFUL in 1m 12s
264 actionable tasks: 264 executed
OK: APK собран — android/app/build/outputs/apk/debug/app-debug.apk (6.5M)
OK: APK опубликован в Releases (тег apk-latest)
```
