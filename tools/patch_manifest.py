import re
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
extra = (
    '<uses-permission android:name="android.permission.INTERNET"/>\n'
    '    <uses-feature android:name="android.software.leanback" android:required="false"/>\n'
    '    <uses-feature android:name="android.hardware.touchscreen" android:required="false"/>\n'
    '    <application android:usesCleartextTraffic="true" android:banner="@mipmap/ic_launcher"'
)
s = s.replace('<application', extra, 1)
s = re.sub(r'android:label="[^"]*"', 'android:label="SAH TV PRO"', s, count=1)
s = re.sub(
    r'(<category android:name="android.intent.category.LAUNCHER"\s*/>)',
    r'\1\n                <category android:name="android.intent.category.LEANBACK_LAUNCHER"/>',
    s, count=1)
open(p, 'w', encoding='utf-8').write(s)
print(s)

# رفع إصدار Kotlin في مشروع أندرويد المولَّد
import os
for f in ['android/settings.gradle', 'android/build.gradle']:
    if os.path.exists(f):
        t = open(f, encoding='utf-8').read()
        t = re.sub(r'(org\.jetbrains\.kotlin\.android"\s+version\s+")[^"]+(")', r'\g<1>2.1.21\2', t)
        t = re.sub(r"(ext\.kotlin_version\s*=\s*')[^']+(')", r'\g<1>2.1.21\2', t)
        open(f, 'w', encoding='utf-8').write(t)
        print(f, 'patched')
