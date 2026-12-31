#!/bin/sh
# New songs are ready: put them on the site, commit, push and ship. tools/update.sh <folder with the MP3s> "message" [--hold name ...]
set -e
cd "$(dirname "$0")/.."
from=$1; note=$2; shift 2
count() { python3 -c "import json; print(len(json.load(open('web/songs/index.json'))))"; }
had=$(count)
python3 tools/publish.py "$from" "$@"
[ "$(count)" -ge "$had" ] || { echo "Stopped: fewer songs than before ($(count), was $had). Wrong folder?"; git checkout -- web/songs; exit 1; }
python3 tools/scores.py   # the apps open these and learn from them
python3 tools/check.py --write
git add -A
git commit -q -m "$note"
git -c http.postBuffer=157286400 push -q
tools/deploy.sh
