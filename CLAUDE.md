# Studio

Original songs written as code, each in the style of one artist, and the site that plays them.

## Commands
- Check a score: `cd studio && python3 song.py --check <name>`, then `uv run --with numpy repeat.py <name>`.
- Build: `cd studio && ./batch.sh <name>`. No GarageBand: recorded instruments, plus `synth.py` for organ, synths and fiddle. `band:<name>` also makes the coloured GarageBand project, and that one opens GarageBand.
- Check finished songs: `cd studio && uv run --with numpy musicqa.py [name ...]`.
- Put finished songs on the site: `python3 tools/publish.py [folder with the MP3s]`.
- Test the site: `python3 tools/qa.py`. Ship it: `tools/deploy.sh`. A push deploys nothing.
- Apps (`apple/`: iPhone, iPad, Mac): type-check here with `xcrun swiftc -typecheck -wmo` before pushing; `apps.yml` builds, tests and photographs them on GitHub. `gh workflow run apps.yml` also makes the unsigned store build, which `apple/store.sh` signs here.
- TestFlight: download artifact `store`, `apple/store.sh <folder> <out>`, then `asc builds upload --app 6854753795` with `--ipa` and with `--pkg`. Raise `CURRENT_PROJECT_VERSION` in `apple/project.yml` first. Never submit for review without a yes.
- The apps' Make page: `Writer.swift` writes songs from `web/scores/<id>.json` (made by `tools/scores.py`), `Sounds.swift` makes every instrument from scratch, `Core.swift` is the mixer and runs on the sound thread (no waiting, no making or freeing memory there), `Wish.swift` reads typed requests. Look at it without clicking: `Studio -page Make -make crows -beat 60 [-edit 0] [-ask "sadder"]`, which plays muted and clears saved projects first.
- Test the Mac app: `apple/QA/check.sh` runs the unit tests, then presses the real buttons and types requests in a debug build. `MOUSE=1` also borrows the pointer for one real drag. SwiftUI sliders ignore made-up clicks, so test them through accessibility.
- Many songs: write to `studio/BRIEF.md`, list the ids in `build/ready.txt`, then `./queue.sh 8`.
- Covers: one scene a song in `covers/scenes*.js`. Take its photograph on GitHub: `gh workflow run covers.yml -f groups='["id id"]' -f secs=170`, put the JPGs in `covers/negatives`, then `python3 tools/covers.py <id>`. `publish.py` leaves out a song with no cover.
- Films on the page are MP4s in `web/films`, made by `films/tools/film.py`. Keep each under 25 MB, Cloudflare's limit.

## Films
- Drawn in `web/making/films/<name>.js` (`films/web` is a link to `web/making`). Look at one: `python3 films/tools/sheet.py <name> films/shots/sheet.jpg [seconds ...]`.
- Sound: `python3 films/score/<name>.py`, `films/score/mix.sh <name> <folder with the tracks>`, then `python3 films/score/notes.py <name>`. Tone is in `films/score/<name>.eq`.
- Movie file: `python3 films/tools/film.py <name> out.mp4`. Test: `python3 films/tools/qa.py`.
- Made-up people only. Never a real actor's face or voice, and never a director's own characters, props or scenes.
- A frame depends only on the time: no state, no `Math.random()`, use `rnd()`. Every cut lands on a bar line, and `films/tools/check.py` tests it.
- The music engine starts a quarter of a second late; `mix.sh` cuts that off. `still()` keeps the last 90 drawings, so give each still picture its own key.

## Rules
- Original tunes and words only. Say "in the style of", never "by". No cloned voices.
- No loops: under 20% repeated bars in `repeat.py`.
- A new song needs a line in `studio/shelves.json` (its kind of music), or `publish.py` stops.
- `tinny.py` must say ok before a song goes on the site.
- Keep GarageBand's track colours the same on the site (`kind()` in `tools/publish.py`, `--lead` and friends in `web/style.css`).

## Traps
- Never take the photographs on the iMac: it restarts the graphics chip.
- Only `band:` builds open GarageBand. One at a time: `gb.sh` clicks its menus, so don't type while it is in front.
- Apple's "Unprocessed" 808 and 909 kits only have a kick. Use "Modern 808".
- GarageBand exports to the last folder it used, so exports go to `~/Music/Songs`.
- Electric guitar speakers 4 and 12 whistle at 3 kHz. `smooth.py` evens out what is left.
- Safari won't play audio without range requests. `web/worker.js` answers them.
