# Mixtape

Original songs written as code, each in the style of one artist, and the site that plays them.

## Commands
- Check a score: `cd studio && python3 song.py --check <name>`, then `uv run --with numpy repeat.py <name>`.
- Build: `cd studio && ./batch.sh <name>`. `real:<name>` redoes the mix only. About 8 minutes a song.
- Put finished songs on the site: `python3 tools/publish.py [folder with the MP3s]`.
- Test the site: `python3 tools/qa.py`. Ship it: `tools/deploy.sh`. A push deploys nothing.
- Many songs: write to `studio/BRIEF.md`, list the ids in `build/ready.txt`, then `./queue.sh 8`.
- Covers: one function a song in `covers/covers.js`, then `python3 tools/covers.py <id>`. `publish.py` leaves out a song with no cover.
- Films on the page are MP4s from the `matinee` repo (`tools/film.py`), in `web/films`. Keep each under 25 MB, Cloudflare's limit.

## Rules
- Original tunes and words only. Say "in the style of", never "by". No cloned voices.
- No loops: under 20% repeated bars in `repeat.py`.
- `tinny.py` must say ok before a song goes on the site.
- Keep GarageBand's track colours the same on the site (`kind()` in `tools/publish.py`, `--lead` and friends in `web/style.css`).

## Traps
- One build at a time: `gb.sh` clicks GarageBand's own menus. Don't type while it is in front.
- GarageBand exports to the last folder it used, so exports go to `~/Music/Songs`.
- Electric guitar speakers 4 and 12 whistle at 3 kHz. `smooth.py` evens out what is left.
- Safari won't play audio without range requests. `web/worker.js` answers them.
