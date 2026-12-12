"""Merakit petualangan-latifah.apk tanpa Gradle.

Butuh: JDK 17 dan Android SDK (build-tools 36.1.0, platforms android-36.1).
Jalankan dari folder mana saja:  python android/build.py
Kunci tanda tangan dibuat sekali di android/latifah-release.jks
(kata sandinya di android/keystore.properties). Simpan keduanya baik-baik:
pembaruan APK harus ditandatangani dengan kunci yang sama.
"""
import os, shutil, subprocess, zipfile, secrets, pathlib, glob

VERSION_CODE = '1'
VERSION_NAME = '1.0'

ROOT = pathlib.Path(__file__).resolve().parent
PROJ = ROOT.parent
SDK = os.environ.get('ANDROID_HOME') or os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Android', 'Sdk')
BT = os.path.join(SDK, 'build-tools', '36.1.0')
JAR = os.path.join(SDK, 'platforms', 'android-36.1', 'android.jar')
win = os.name == 'nt'
AAPT2 = os.path.join(BT, 'aapt2' + ('.exe' if win else ''))
D8 = os.path.join(BT, 'd8' + ('.bat' if win else ''))
ZIPALIGN = os.path.join(BT, 'zipalign' + ('.exe' if win else ''))
APKSIGNER = os.path.join(BT, 'apksigner' + ('.bat' if win else ''))
JDK = os.environ.get('JAVA_HOME') or (r'C:\Program Files\Java\jdk-17' if win else '')
KEYTOOL = os.path.join(JDK, 'bin', 'keytool' + ('.exe' if win else '')) if JDK else 'keytool'
JAVAC = os.path.join(JDK, 'bin', 'javac' + ('.exe' if win else '')) if JDK else 'javac'


def run(cmd, env=None):
    print('>', os.path.basename(str(cmd[0])), *[str(c) for c in cmd[1:4]], '...')
    subprocess.run([str(c) for c in cmd], check=True, env=env)


B = ROOT / 'build'
shutil.rmtree(B, ignore_errors=True)
(B / 'classes').mkdir(parents=True)
assets = B / 'assets'
assets.mkdir()
shutil.copy(PROJ / 'index.html', assets / 'index.html')

run([AAPT2, 'compile', '--dir', ROOT / 'res', '-o', B / 'res.zip'])
run([AAPT2, 'link', '-o', B / 'base.apk', '-I', JAR, '--manifest', ROOT / 'AndroidManifest.xml',
     '--min-sdk-version', '24', '--target-sdk-version', '35',
     '--version-code', VERSION_CODE, '--version-name', VERSION_NAME,
     '-A', assets, B / 'res.zip'])

java = glob.glob(str(ROOT / 'src' / '**' / '*.java'), recursive=True)
run([JAVAC, '-source', '8', '-target', '8', '-bootclasspath', JAR, '-Xlint:-options', '-d', B / 'classes', *java])
classes = glob.glob(str(B / 'classes' / '**' / '*.class'), recursive=True)
run([D8, '--release', '--min-api', '24', '--lib', JAR, '--output', B, *classes])

with zipfile.ZipFile(B / 'base.apk', 'a', zipfile.ZIP_DEFLATED) as z:
    z.write(B / 'classes.dex', 'classes.dex')
run([ZIPALIGN, '-p', '-f', '4', B / 'base.apk', B / 'aligned.apk'])

ks = ROOT / 'latifah-release.jks'
props = ROOT / 'keystore.properties'
if not ks.exists():
    pw = secrets.token_urlsafe(18)
    run([KEYTOOL, '-genkeypair', '-keystore', ks, '-alias', 'latifah', '-keyalg', 'RSA', '-keysize', '2048',
         '-validity', '10000', '-storepass', pw, '-keypass', pw, '-dname', 'CN=Petualangan Latifah, O=Petualangan Latifah'])
    props.write_text('storePassword=' + pw + '\nkeyAlias=latifah\n', encoding='utf-8')
pw = dict(l.split('=', 1) for l in props.read_text(encoding='utf-8').split() if '=' in l)['storePassword']

out = PROJ / 'petualangan-latifah.apk'
env = dict(os.environ, LATIFAH_KS_PW=pw)
run([APKSIGNER, 'sign', '--ks', ks, '--ks-key-alias', 'latifah', '--ks-pass', 'env:LATIFAH_KS_PW',
     '--key-pass', 'env:LATIFAH_KS_PW', '--out', out, B / 'aligned.apk'], env=env)
run([APKSIGNER, 'verify', '--verbose', out])
print('Selesai:', out, round(out.stat().st_size / 1024), 'KB')
