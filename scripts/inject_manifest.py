#!/usr/bin/env python3
# Внедряет в сгенерированный Capacitor AndroidManifest.xml
# нужные разрешения, <queries> и службы Nexus.
import sys

P = 'android/app/src/main/AndroidManifest.xml'

try:
    s = open(P, encoding='utf-8').read()
except FileNotFoundError:
    print('ОШИБКА: не найден %s' % P)
    sys.exit(1)

perms = [
    'android.permission.FLASHLIGHT',
    'android.permission.POST_NOTIFICATIONS',
    'android.permission.MODIFY_AUDIO_SETTINGS',
    'android.permission.FOREGROUND_SERVICE',
    'android.permission.FOREGROUND_SERVICE_MEDIA_PROJECTION',
    'android.permission.SYSTEM_ALERT_WINDOW',
    'android.permission.RECORD_AUDIO',
    'android.permission.REQUEST_INSTALL_PACKAGES',
]

queries = (
    '    <queries>\n'
    '        <intent><action android:name="android.speech.RecognitionService"/></intent>\n'
    '        <intent><action android:name="android.intent.action.TTS_SERVICE"/></intent>\n'
    '    </queries>\n'
)
if '<queries>' not in s:
    s = s.replace('<application', queries + '    <application', 1)

add = ''.join(
    '    <uses-permission android:name="%s"/>\n' % x
    for x in perms if x not in s
)
s = s.replace('<application', add + '    <application', 1)

svc = (
    '    <service android:name=".ScreenCaptureService" '
    'android:foregroundServiceType="mediaProjection" android:exported="false"/>\n'
    '    <service android:name=".NexusAccessibilityService" android:exported="true" '
    'android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">\n'
    '        <intent-filter>\n'
    '            <action android:name="android.accessibilityservice.AccessibilityService"/>\n'
    '        </intent-filter>\n'
    '        <meta-data android:name="android.accessibilityservice" '
    'android:resource="@xml/nexus_accessibility"/>\n'
    '    </service>\n'
)
provider = (
    '    <provider\n'
    '        android:name="androidx.core.content.FileProvider"\n'
    '        android:authorities="${applicationId}.fileprovider"\n'
    '        android:exported="false"\n'
    '        android:grantUriPermissions="true">\n'
    '        <meta-data\n'
    '            android:name="android.support.FILE_PROVIDER_PATHS"\n'
    '            android:resource="@xml/file_paths" />\n'
    '    </provider>\n'
)
s = s.replace('</application>', provider + svc + '</application>', 1)

open(P, 'w', encoding='utf-8').write(s)
print('OK: AndroidManifest.xml обновлён')
print(s)
