#!/bin/zsh
# GarageBand steps. Usage: ./gb.sh close | open file.mid | save folder "Name" | export folder "Name" | look out.jpg
# Needs Accessibility. Do not type or move the mouse while it runs.
set -e
ui() { osascript -e 'with timeout of 30 seconds' -e 'tell application "System Events" to tell process "GarageBand"' -e "$1" -e 'end tell' -e 'end timeout' }
keys() { # type only into GarageBand: take the front back first if someone is using another app
  for i in {1..5}; do [[ $(osascript -e 'tell application "System Events" to get name of first process whose frontmost is true') == GarageBand ]] && break; osascript -e 'tell application "GarageBand" to activate'; sleep .6; done; ui "$1" }
front() { osascript -e 'tell application "GarageBand" to activate'; sleep 1 }
menu() { # menus only answer when GarageBand is in front: come forward, click, and give the screen straight back, so nobody's typing lands in it
  local was=$(osascript -e 'tell application "System Events" to get bundle identifier of first process whose frontmost is true') r=0
  osascript -e 'tell application "GarageBand" to activate' -e 'delay 0.5' -e 'tell application "System Events" to tell process "GarageBand"' -e "click menu item \"$2\" of menu 1 of menu bar item \"$1\" of menu bar 1" -e 'end tell' >/dev/null || r=$?
  sleep .3; [[ -z $was || $was == com.apple.garageband* ]] || osascript -e "tell application id \"$was\" to activate" >/dev/null 2>&1 || true
  return $r }
wins() { ui 'get name of windows' }
goto() { # in a save box: name, then folder
  keys 'keystroke "a" using command down'; sleep .7; keys 'key code 51'; sleep .7; keys "keystroke \"$2\""; sleep .7
  keys 'keystroke "g" using {command down, shift down}'; sleep 1.5; keys "keystroke \"$1\""; sleep 1; keys 'key code 36'; sleep 1.5 }
hide() { osascript -e 'tell application "System Events" to set visible of process "GarageBand" to false' >/dev/null 2>&1 || true } # out of the way while it works alone
case "$1" in
  close) wins | grep -q Tracks && { menu File Close; sleep 3 } || true ;;
  discard) # throw away a test project this script opened: only ever one called Untitled (or the name given), and wait until it has gone
    for i in {1..8}; do
      w=$(wins 2>/dev/null || true); [[ $w == *Tracks* ]] || break
      [[ $w == *Untitled*Tracks* || ( -n "$2" && $w == *"$2 - Tracks"* ) ]] || { echo "the open project is not a test: $w" >&2; exit 4 }
      ui 'click (first button of (first window whose subrole is "AXDialog") whose name starts with "Don")' >/dev/null 2>&1 || { menu File Close || true; sleep 1.5; continue }
      sleep 2
    done; for i in {1..10}; do w=$(wins 2>/dev/null || true); [[ $w == *Tracks* ]] || break; ui 'click (first button of (first window whose subrole is "AXDialog") whose name starts with "Don")' >/dev/null 2>&1 || true; sleep 2; done # hidden windows can take a while to go
    [[ $w != *Tracks* ]] || { echo "could not close: $w" >&2; exit 4 } ;;
  open) w=$(wins 2>/dev/null || true); [[ $w != *Tracks* ]] || { echo "another project is still open: $w" >&2; exit 5 }
    open -g -a GarageBand "${2:A}"; for i in {1..90}; do sleep 2; wins 2>/dev/null | grep -q Tracks && break; done; hide; sleep 4; wins ;;
  hide) hide ;;
  save) # no keystrokes: they would land wherever someone is typing
    menu File "Save As…"; for i in {1..20}; do sleep .5; w=$(ui 'get name of first window whose subrole is "AXDialog"' 2>/dev/null) && break; done
    d='(first window whose subrole is "AXDialog")'; f=$(ui "get name of (first text field of $d)" 2>/dev/null || true)
    ui "set value of text field 1 of $d to \"$3\"" >/dev/null; sleep .6; ui "click button \"Save\" of $d" >/dev/null
    for i in {1..60}; do sleep 1; wins | grep -q "^$3 - Tracks\|, $3 - Tracks" && break; done; wins
    [[ -d "$2/$3.band" ]] || { echo "saved somewhere else than $2" >&2; exit 3 } ;;
  resave) menu File Save; sleep 4 ;;
  export) # the real GarageBand sound as WAV: export folder "Name"
    w="$2/$3.wav"; rm -f "$w"; menu Share "Export Song to Disk…"; sleep 4; x='of window "Export Song to Disk"'
    ui "click radio button \"WAVE\" $x" >/dev/null; sleep 1; ui "set value of text field 1 $x to \"$3\""; sleep 1
    ui "click button \"Export\" $x" >/dev/null; sleep 1; hide
    old=-1; for i in {1..150}; do sleep 4; n=$(stat -f %z "$w" 2>/dev/null || echo 0); [[ $n -gt 100000 && $n == $old ]] && break; old=$n; done
    ls -la "$w" ;;
  look) screencapture -x -t jpg "$2"; sips -Z 1440 "$2" >/dev/null ;;
esac
