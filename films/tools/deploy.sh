#!/bin/sh
# Ship web/ to matinee.jaybulb.com. A push alone deploys nothing.
set -e
cd "$(dirname "$0")/.."
python3 tools/check.py
env -u CLOUDFLARE_API_TOKEN npx wrangler deploy -c tools/wrangler.jsonc
