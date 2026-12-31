# Mixtape

Original songs written as code, each in the style of one artist, and the site that plays them.

## Commands
- Check a score: `cd studio && python3 song.py --check <name>`, then `uv run --with numpy repeat.py <name>`.
- Build: `cd studio && ./batch.sh <name>`. No GarageBand: recorded instruments, plus `synth.py` for organ, synths and fiddle. `band:<name>` also makes the coloured GarageBand project, and that one opens GarageBand.
- Check finished songs: `cd studio && uv run --with numpy musicqa.py [name ...]`.
- Put finished songs on the site: `python3 tools/publish.py [folder with the MP3s]`.
- Test the site: `python3 tools/qa.py`. Ship it: `tools/deploy.sh`. A push deploys nothing.
- Apps (`apple/`: iPhone, iPad, Mac): type-check here with `xcrun swiftc -typecheck -wmo` before pushing; `apps.yml` builds, tests and photographs them on GitHub. `gh workflow run apps.yml` also makes the unsigned store build, which `apple/store.sh` signs here.
- Many songs: write to `studio/BRIEF.md`, list the ids in `build/ready.txt`, then `./queue.sh 8`.
- Covers: one scene a song in `covers/scenes*.js`. Take its photograph on GitHub: `gh workflow run covers.yml -f groups='["id id"]' -f secs=170`, put the JPGs in `covers/negatives`, then `python3 tools/covers.py <id>`. `publish.py` leaves out a song with no cover.
- Films on the page are MP4s from the `matinee` repo (`tools/film.py`), in `web/films`. Keep each under 25 MB, Cloudflare's limit.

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
