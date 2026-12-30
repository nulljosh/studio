#!/bin/sh
# New songs are ready: put them on the site, commit, push and ship. tools/update.sh <folder with the MP3s> "message" [--hold name ...]
set -e
cd "$(dirname "$0")/.."
from=$1; note=$2; shift 2
python3 tools/publish.py "$from" "$@"
python3 tools/check.py --write
git add -A
git commit -q -m "$note"
git -c http.postBuffer=157286400 push -q
tools/deploy.sh
