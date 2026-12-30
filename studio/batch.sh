#!/bin/zsh
setopt pipefail
# ./batch.sh name... : builds each song in GarageBand, then plays it on the real instruments. "real:name" only does the second half
for x in "$@"; do n=${x#real:}
  t=$(python3 -c "import sys; sys.path[:0]=['songs','.']; import importlib; print(importlib.import_module('$n').s.title)")
  if [[ $x != real:* ]]; then python3 song.py $n && echo "BUILT $n" || { echo "BUILD FAILED $n"; ./gb.sh discard "$t"; ./gb.sh discard; continue }; ./gb.sh discard "$t"; fi
  python3 real.py $n && uv run -q --with numpy tinny.py "build/$t (real instruments).mp3" | tail -1 && python3 collect.py >/dev/null && echo "REAL OK $n" || echo "REAL FAILED $n"
done; ./gb.sh hide; echo "BATCH DONE"
