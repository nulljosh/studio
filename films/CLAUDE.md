# Matinee

Original short films drawn in code, each in the style of one director, and the page that plays them.

## Commands
- Look at a film: `python3 tools/sheet.py <name> shots/sheet.jpg [seconds ...]`.
- Sound: `python3 score/<name>.py`, then `score/mix.sh <name> <folder with the tracks>`, then `python3 score/notes.py <name>`.
- Movie file: `python3 tools/film.py <name> out.mp4`. About 2 minutes.
- Test: `python3 tools/qa.py`. Ship: `tools/deploy.sh`. A push deploys nothing.

## Rules
- Made-up people only. Never a real actor's face or voice, and never a director's own characters, props or scenes.
- Say "in the style of", never "by".
- A frame depends only on the time. No state, no `Math.random()`: use `rnd()`.
- Every cut lands on a bar line. `check.py` tests it.
- `tinny.py` must say ok before a film goes on the page. Each film's tone is in `score/<name>.eq`.

## Traps
- The music engine lives in the `studio` repo and starts a quarter of a second late. `mix.sh` cuts that off.
- `still()` keeps the last 90 drawings. Give each still picture its own key.
- Safari won't play audio without range requests. `web/worker.js` answers them.
