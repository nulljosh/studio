#!/bin/sh
# Ship web/ to studio.jaybulb.com. A push alone deploys nothing.
set -e
cd "$(dirname "$0")/.."
python3 tools/check.py
python3 films/tools/check.py
env -u CLOUDFLARE_API_TOKEN npx wrangler deploy -c tools/wrangler.jsonc
# Safari needs 206 answers, and only the live server can prove them.
sleep 60
for f in $(cd web && ls films/*.mp4 songs/wilco.mp3 making/audio/egg.mp3); do
  got=$(curl -s -o /dev/null -r 0-99 -w '%{http_code}' "https://studio.jaybulb.com/$f?t=$(date +%s)")
  [ "$got" = 206 ] || { echo "LIVE CHECK FAILED: $f answered $got, not 206"; exit 1; }
done
echo "live: songs and films stream"
