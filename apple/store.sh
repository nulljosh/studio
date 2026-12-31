#!/bin/bash
# Signs the apps GitHub built (artifact "store" of the apps workflow) for App Store Connect: store.sh <folder with the two zips> [out folder]
# GitHub builds them because the store wants the newest Xcode; the certificates never leave this Mac. It doesn't upload or submit.
set -euo pipefail
KEYS=${KEYS:-$HOME/.appstoreconnect}; IN=$(cd "$1" && pwd); OUT=$(mkdir -p "${2:-build/store}" && cd "${2:-build/store}" && pwd); ID=com.nulljosh.mixtape; HERE=$(cd "$(dirname "$0")" && pwd)
WORK=$(mktemp -d); KC="$WORK/sign.keychain-db"; KP=$(uuidgen); PASS="$KEYS/ios/dist.p12.pass"
BEFORE=$(security list-keychains -d user | tr -d '" ')
cleanup() { security list-keychains -d user -s $BEFORE; security delete-keychain "$KC" 2>/dev/null || true; rm -rf "${WORK:?}"; }
trap cleanup EXIT
# On macOS 13 a new keychain sometimes can't find Apple's chain, however long you wait, so each one is tried on a small file first
keys() {
  security list-keychains -d user -s $BEFORE; security delete-keychain "$KC" 2>/dev/null || true
  KC="$WORK/sign$(uuidgen).keychain-db"   # a new name each time: a bad one is remembered by its path
  security create-keychain -p "$KP" "$KC"; security unlock-keychain -p "$KP" "$KC"; security set-keychain-settings "$KC"
  security import "$KEYS/ios/dist.p12" -k "$KC" -P "$(cat "$PASS")" -T /usr/bin/codesign > /dev/null
  security import "$KEYS/temida/installer.p12" -k "$KC" -P "$(cat "$PASS")" -T /usr/bin/productbuild -T /usr/bin/productsign > /dev/null
  security import "$KEYS/wwdr-g3.cer" -k "$KC" > /dev/null
  security set-key-partition-list -S apple-tool:,apple: -s -k "$KP" "$KC" > /dev/null
  security list-keychains -d user -s "$KC" $BEFORE
  WHO=$(security find-identity -v -p codesigning "$KC" | awk '/Apple Distribution/ {print $2; exit}')
  INST=$(security find-identity -v "$KC" | awk -F'"' '/Mac Developer Installer/ {print $2; exit}')
  [ -n "$WHO" ] && [ -n "$INST" ] || { echo "a signing certificate is missing"; exit 1; }
  cp /bin/ls "$WORK/try"; codesign --force -s "$WHO" "$WORK/try" 2> /dev/null && echo "keychain ready after $n"
}
for n in 1 2 3 4 5 6 7 8 9 10; do keys && break; [ $n = 10 ] && { echo "codesign can't use the certificate"; exit 1; }; sleep 15; done
check() { [ "$(defaults read "$1" CFBundleIdentifier)" = $ID ] || { echo "not Mixtape: $1"; exit 1; }; V=$(defaults read "$1" CFBundleShortVersionString)-$(defaults read "$1" CFBundleVersion); }

echo "iPhone"
mkdir "$WORK/Payload"; ditto -x -k "$IN/Mixtape-ios.zip" "$WORK/Payload"; APP="$WORK/Payload/Mixtape.app"; check "$APP/Info.plist"
cp "$KEYS/mixtape/IOS.mobileprovision" "$APP/embedded.mobileprovision"; xattr -cr "$APP"; chmod -R a+rX "$APP"   # the store refuses files only we can read
security cms -D -i "$KEYS/mixtape/IOS.mobileprovision" > "$WORK/p.plist"; plutil -extract Entitlements xml1 -o "$WORK/e.plist" "$WORK/p.plist"
codesign --force --timestamp --entitlements "$WORK/e.plist" -s "$WHO" "$APP"; codesign --verify --strict "$APP"
(cd "$WORK" && rm -f "$OUT/Mixtape-$V.ipa" && zip -qry "$OUT/Mixtape-$V.ipa" Payload); echo "ready: $OUT/Mixtape-$V.ipa"

echo "Mac"
mkdir "$WORK/mac"; ditto -x -k "$IN/Mixtape-mac.zip" "$WORK/mac"; APP="$WORK/mac/Mixtape.app"; check "$APP/Contents/Info.plist"
[ "$(lipo -archs "$APP/Contents/MacOS/Mixtape" | tr ' ' '\n' | sort | xargs)" = "arm64 x86_64" ] || { echo "not a universal build"; exit 1; }
cp "$KEYS/mixtape/MAC.provisionprofile" "$APP/Contents/embedded.provisionprofile"; xattr -cr "$APP"; chmod -R a+rX "$APP"
security cms -D -i "$KEYS/mixtape/MAC.provisionprofile" > "$WORK/p.plist"; cp "$HERE/Mac.entitlements" "$WORK/e.plist"; TEAM=$(plutil -extract TeamIdentifier.0 raw "$WORK/p.plist")
/usr/libexec/PlistBuddy -c "Add :com.apple.application-identifier string $TEAM.$ID" -c "Add :com.apple.developer.team-identifier string $TEAM" "$WORK/e.plist"
codesign --force --options runtime --timestamp --entitlements "$WORK/e.plist" -s "$WHO" "$APP"; codesign --verify --strict "$APP"
productbuild --component "$APP" /Applications --sign "$INST" --keychain "$KC" "$OUT/Mixtape-$V.pkg" > /dev/null; echo "ready: $OUT/Mixtape-$V.pkg"
