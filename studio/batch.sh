#!/bin/zsh
setopt pipefail
# ./batch.sh name... : plays each song on the recorded instruments, no GarageBand. "band:name" also makes the coloured GarageBand project (that one opens GarageBand)
for x in "$@"; do n=${${x#real:}#band:}
  t=$(python3 -c "import sys; sys.path[:0]=['songs','.']; import importlib; print(importlib.import_module('$n').s.title)")
  if [[ $x == band:* ]]; then python3 song.py $n && echo "BUILT $n" || { echo "BUILD FAILED $n"; ./gb.sh discard "$t"; ./gb.sh discard; continue }; ./gb.sh discard "$t"; ./gb.sh hide; fi
  python3 real.py $n && uv run -q --with numpy tinny.py "build/$t (real instruments).mp3" | tail -1 && python3 collect.py >/dev/null && echo "REAL OK $n" || echo "REAL FAILED $n"
done; echo "BATCH DONE"
