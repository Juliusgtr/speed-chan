#!/bin/bash
# Build Speed-chan♪ APK tanpa Gradle: aapt2 + javac + d8 + zipalign + apksigner
set -e
cd "$(dirname "$0")"

export JAVA_HOME="$HOME/workspace/tools/jdk17"
export PATH="$JAVA_HOME/bin:$PATH"
SDK="$HOME/workspace/tools/android-sdk"
BT="$SDK/build-tools/34.0.0"
ANDROID_JAR="$SDK/platforms/android-34/android.jar"
OUT="$(cd .. && pwd)/SpeedChan.apk"

rm -rf build
mkdir -p build/gen build/classes build/dex
cp ../index.html assets/index.html
python3 make_icon.py

"$BT/aapt2" compile --dir res -o build/res.zip
"$BT/aapt2" link -o build/app-unsigned.apk \
  -I "$ANDROID_JAR" \
  --manifest AndroidManifest.xml \
  build/res.zip \
  --java build/gen \
  -A assets

find src build/gen -name '*.java' > build/sources.txt
javac -encoding UTF-8 -source 8 -target 8 -bootclasspath "$ANDROID_JAR" \
  -d build/classes @build/sources.txt

"$BT/d8" --lib "$ANDROID_JAR" --min-api 24 --output build/dex \
  $(find build/classes -name '*.class')

cd build/dex && zip -q ../app-unsigned.apk classes.dex && cd ../..
unzip -l build/app-unsigned.apk | grep -q classes.dex || { echo "ERROR: classes.dex tidak masuk APK"; exit 1; }
"$BT/zipalign" -p -f 4 build/app-unsigned.apk build/app-aligned.apk

if [ ! -f kencangchan.keystore ]; then
  keytool -genkeypair -keystore kencangchan.keystore -alias kencangchan \
    -keyalg RSA -keysize 2048 -validity 10000 \
    -storepass ${KEYSTORE_PASSWORD:?atur KEYSTORE_PASSWORD dulu} -keypass ${KEYSTORE_PASSWORD:?atur KEYSTORE_PASSWORD dulu} \
    -dname "CN=Airis, O=Kencang-chan, C=ID" >/dev/null 2>&1
fi

"$BT/apksigner" sign --ks kencangchan.keystore --ks-pass pass:${KEYSTORE_PASSWORD:?atur KEYSTORE_PASSWORD dulu} \
  --key-pass pass:${KEYSTORE_PASSWORD:?atur KEYSTORE_PASSWORD dulu} --out "$OUT" build/app-aligned.apk

"$BT/apksigner" verify "$OUT"
"$BT/aapt2" dump badging "$OUT" | head -8
ls -lh "$OUT"
# Nama file berversi wajib: NamaApp-vX.Y.apk (aturan Julius 2026-12-15)
VER=$(grep -o 'android:versionName="[^"]*"' AndroidManifest.xml | head -1 | cut -d'"' -f2)
BASE=$(basename "$OUT" .apk)
cp "$OUT" "$(dirname "$OUT")/${BASE}-v${VER}.apk"
ls -lh "$(dirname "$OUT")/${BASE}-v${VER}.apk"
echo BUILD-OK
