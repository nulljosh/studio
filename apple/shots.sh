#!/bin/bash
# Pictures of every screen, light and dark: shots.sh <build products> <out folder>. Runs on a GitHub Mac. The apps are muted (see Rehearsal).
set -um   # m: without it a script's background jobs ignore the signal that stops a recording
P=$1; OUT=$2; APP=com.nulljosh.studio; mkdir -p "$OUT"
phone() { # name of the device, folder
  D=$(xcrun simctl list devices available -j | WANT="$1" python3 -c "
import json,os,re,sys
ds=[(k,d) for k,v in json.load(sys.stdin)['devices'].items() if 'iOS' in k for d in v if re.match(os.environ['WANT'],d['name'])]
print(sorted(ds,key=lambda x:([int(n) for n in x[0].split('iOS-')[1].split('-')],x[1]['name']))[-1][1]['udid'])")
  xcrun simctl boot "$D"; xcrun simctl bootstatus "$D" -b | tail -1
  xcrun simctl status_bar "$D" override --time 9:41 --batteryState charged --batteryLevel 100 --cellularBars 4 --wifiBars 3
  xcrun simctl install "$D" "$P/Debug-iphonesimulator/Studio.app"
  for t in light dark; do
    xcrun simctl ui "$D" appearance $t
    shoot() { n=$1; shift; xcrun simctl launch --terminate-running-process "$D" $APP "$@" > /dev/null; sleep 8; f="$OUT/$KIND-$n-$t.png"
      # a slow machine can still be showing the empty launch screen, which makes a tiny picture
      for i in 1 2 3 4 5 6 7 8; do sleep 4; xcrun simctl io "$D" screenshot "$f" > /dev/null 2>&1; [ "$(stat -f %z "$f")" -gt 200000 ] && break; done; [ "$(stat -f %z "$f")" -gt 200000 ] && echo "$KIND $n $t"; }
    KIND=$2
    shoot songs -song crows -at 62
    shoot player -song crows -at 62 -open 1
    shoot films -song crows -at 62 -page Films
    shoot pick -page Make -pick 1
    shoot make -page Make -make crows -beat 60
    shoot notes -page Make -make crows -beat 60 -edit 0
    # a short film of the player with the notes going by
    xcrun simctl launch --terminate-running-process "$D" $APP -song crows -at 58 -open 1 > /dev/null; sleep 20
    xcrun simctl io "$D" recordVideo --codec h264 --force "$OUT/$KIND-player-$t.mov" > /dev/null 2>&1 & R=$!; sleep 14; kill -INT $R; for i in 1 2 3 4 5 6 7 8 9 10; do kill -0 $R 2>/dev/null || break; sleep 1; done; kill -9 $R 2>/dev/null; wait $R 2>/dev/null
    if [ $t = light ]; then
      xcrun simctl ui "$D" content_size accessibility-extra-large; shoot big-songs -song crows -at 62; shoot big-player -song crows -at 62 -open 1; xcrun simctl ui "$D" content_size large
    fi
  done
  xcrun simctl shutdown "$D"
}
phone "iPhone .* Pro Max" iphone
phone "iPad Pro 13" ipad
for t in Light Dark; do
  for s in "songs -song crows -at 62" "films -song crows -at 62 -page Films" "small -song crows -at 62 -small 1" "make -page Make -make crows -beat 60" "notes -page Make -make crows -beat 60 -edit 0"; do
    set -- $s; n=$1; shift
    "$P/Debug/Studio.app/Contents/MacOS/Studio" -theme $t "$@" > /dev/null 2>&1 & pid=$!; sleep 12
    osascript -e 'tell application "System Events" to set frontmost of process "Studio" to true' 2>/dev/null; sleep 1
    id=$(PID=$pid swift -e 'import CoreGraphics; import Foundation
let p = Int(ProcessInfo.processInfo.environment["PID"]!)!
for w in CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as! [[String: Any]] where w["kCGWindowOwnerPID"] as? Int == p && w["kCGWindowLayer"] as? Int == 0 { print(w["kCGWindowNumber"]!); break }')
    screencapture -x -o -l "$id" "$OUT/mac-$n-$t.png" && echo "mac $n $t"; kill $pid
  done
done
n=$(ls "$OUT"/*.png | wc -l); echo "$n pictures"; [ "$n" -ge 34 ]
