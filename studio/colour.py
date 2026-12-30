"""Gives each open GarageBand track its family's colour: python3 colour.py (the symphony) or colour.py song (songs/song.py).
Needs Accessibility. Points were measured on the iMac's 2880x1620 screen with a full-size GarageBand window."""
import importlib, subprocess, sys
RED, ORANGE, YELLOW, CYAN, BLUE, PURPLE, PINK = 58, 114, 170, 394, 506, 590, 674  # palette x
W, B, P, H, S = CYAN, ORANGE, RED, PINK, BLUE
if len(sys.argv) > 1:
    sys.path.insert(0, "songs"); s = importlib.import_module(sys.argv[1]).s
    from band import thicken; thicken(s)  # doubled guitars are tracks too
    def family(k, t):
        g = t["gm"]
        return RED if k == "dr" else YELLOW if k == "ld" else PINK if g < 24 else ORANGE if g < 32 else BLUE if g < 40 else PURPLE if 52 <= g < 55 or g > 79 else CYAN
    TRACKS = [family(k, t) for k, t in s.tracks.items() if any(e[0] == k for e in s.ev)]
    gap = min(129, 1290 / len(TRACKS)); top = round(176 + (gap - 80) * .53)  # GarageBand squeezes the rows past ten tracks; a wrong guess lands on the solo buttons
else:
    TRACKS = [W, W, W, W, B, B, B, P, H, P, S, S, S, S, S, H]  # engine.BAND order as GarageBand shows it
    top, gap = 176, 80
ui = lambda s: subprocess.run(["osascript", "-e", 'tell application "GarageBand" to activate', "-e", "delay 1", "-e",
                               f'tell application "System Events" to tell process "GarageBand" to {s}'], check=True, capture_output=True)
ui('click menu item "Assign Track Color…" of menu 1 of menu bar item "Track" of menu bar 1')
pts = [v for i, x in enumerate(TRACKS) for v in (90, round(top + gap * i), x, 1534)]
subprocess.run(["build/click", *map(str, pts + [14, 1500])], check=True)  # last click closes the palette
