#!/bin/zsh
# Runs every unit test, then presses the Mac app's real buttons, all on this Mac: apple/QA/check.sh [folder for the builds]. Muted. Takes about four minutes.
setopt nullglob; cd "${0:h}/.."; export DEVELOPER_DIR=${DEVELOPER_DIR:-/Applications/Xcode.app/Contents/Developer}; T=${1:-$(mktemp -d)}; mkdir -p $T; arch=$(uname -m)
P=$(xcrun --sdk macosx --show-sdk-platform-path)/Developer; B=$T/StudioTests.xctest/Contents; rm -rf "${T:?}/StudioTests.xctest"; mkdir -p $B/MacOS $B/Resources; cp Tests/score-crows.json ../web/songs/crows.json ../web/songs/index.json $B/Resources
print '<?xml version="1.0"?><plist version="1.0"><dict><key>CFBundleIdentifier</key><string>com.nulljosh.studio.tests</string><key>CFBundleExecutable</key><string>StudioTests</string><key>CFBundlePackageType</key><string>BNDL</string></dict></plist>' > $B/Info.plist
xcrun --sdk macosx swiftc -swift-version 5 -O -wmo -module-name StudioTests -target $arch-apple-macos13.0 -F $P/Library/Frameworks -I $P/usr/lib -L $P/usr/lib -Xlinker -bundle -Xlinker -rpath -Xlinker $P/Library/Frameworks -Xlinker -rpath -Xlinker $P/usr/lib -emit-library -o $B/MacOS/StudioTests Tests/*.swift Studio/{Song,Project,Sounds,Core,Writer,Wish}.swift 2>&1 | grep error:
xcrun xctest $T/StudioTests.xctest 2>&1 | grep -E "error:|Executed|passed \(|failed \(" | sed 's/^.*Tests\///'
A=$T/Studio.app/Contents; rm -rf "${T:?}/Studio.app"; mkdir -p $A/MacOS $A/Resources; cp ../web/songs/index.json $A/Resources; cp -R ../web/scores $A/Resources/
xcrun actool Studio/Assets.xcassets --compile $A/Resources --platform macosx --minimum-deployment-target 13.0 --app-icon AppIcon --output-partial-info-plist $T/partial.plist > /dev/null
print '<?xml version="1.0"?><plist version="1.0"><dict><key>CFBundleIdentifier</key><string>com.nulljosh.studio.check</string><key>CFBundleExecutable</key><string>Studio</string><key>CFBundleName</key><string>Studio</string><key>CFBundlePackageType</key><string>APPL</string><key>CFBundleShortVersionString</key><string>1.0.0</string><key>NSHighResolutionCapable</key><true/></dict></plist>' > $A/Info.plist
xcrun --sdk macosx swiftc -D LOCALQA -O -wmo -swift-version 5 -parse-as-library -target $arch-apple-macos13.0 Studio/*.swift QA/Check.swift -o $A/MacOS/Studio 2>&1 | grep error:
codesign -s - --force $T/Studio.app 2> /dev/null; $A/MacOS/Studio -page Make -make crows -theme Dark
