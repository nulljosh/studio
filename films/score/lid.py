"""The score for With the Lid: 78 bars at 160, so every cut lands on a bar line. Surf guitar for the driving, almost nothing for the talking.
Run: uv run --with numpy python3 score/lid.py  -> build/film/lid/*.wav in the studio folder"""
import json, os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track, kit
L = "/Library/Application Support/Logic/Sampler Instruments/"
def exs(name): return subprocess.run(["find", L, "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
SPRING = "aecho=.8:.7:29|43|67:.4|.28|.18,tremolo=f=7.2:d=.3"
s = Song("With the Lid", 160, {
    "ld": track("Surf Guitar", 27, L + "08 Guitars/Vintage Strat.exs", -.12, 2, 24, SPRING), "g2": track("Twang Guitar", 26, exs("Vintage Cinema Electric Guitar"), .35, -2, 16, "bass=g=4:f=140"), "bs": track("Bass", 33, L + "02 Bass/Fingerstyle Electric Bass.exs", 0, 1, 4),
    "or": track("Organ", 16, exs("Gamer's Organ"), .25, -7, 14), "vb": track("Vibraphone", 11, L + "04 Keyboards/Mallets/Vibraphone.exs", .2, -5, 22), "tp": track("Trumpets", 56, exs("Trumpets+"), .1, -3, 20), "dr": kit("Garage Kit", 0, gm=8)}, swing=0, seed=237, by="In the spirit of Quentin Tarantino's record collection")
def trem(x):   # "A3:4" = the same note picked four times, a sixteenth each: the surf sound
    return " | ".join(" ".join(" ".join([f"{n.split(':')[0]}:.25"] * int(n.split(":")[1])) for n in b.split()) for b in x.split("|"))
R1 = trem("A3:4 C4:2 A3:2 E4:4 D4:2 C4:2 | G4:4 E4:2 D4:2 C4:4 B3:4 | A3:4 C4:2 A3:2 E4:4 G4:2 A4:2 | C5:4 B4:2 A4:2 G#4:4 E4:4 | F4:4 A4:2 F4:2 C5:4 A4:4") + " | E4:.5 G#4:.5 B4:.5 D5:.5 E5:2"
SURF = {"K": "x.......x.x.....", "S": "....X.xx....X...", "R": "x.x.x.x.x.x.x.x."}; SURF2 = {"K": "x.x.....x.x...x.", "S": "....X.xx....X..x", "R": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x...x...x...x...", "S": "XxxxXxxx........", "1": "........Xxxx....", "3": "............Xxxx"}; HIT = {"K": "x...............", "C": "x...............", "S": "x..............."}
TALK = {"H": "x...x...x...x...", "K": "x.........x.....", "S": "....g.......g..."}; DRIVE = "0:2:R 4:2:5 8:2:6 12:2:5 || 0:2:R 4:2:3 8:2:5 12:2:A"; ROLL = "0:2:R 2:2:R 4:2:5 6:2:R 8:2:R 10:2:R 12:2:5 14:2:A"
s.sec("The boot", "Am | Am | Am | F | F | E7", drums={"H": "x...............", "K": "x..............."}, hold=[("g2", 2, 40, 57, 70)], lead=("vb", "A5:2 E5:2 | r:4 | r:2 C5:1 B4:1 | A4:4 | r:4 | G#4:2 B4:2", 0, 58), fill=FILL, vel=.7)
s.sec("With the Lid", "Am | C G | Am | F E | F | E7", drums=SURF, bass=ROLL, comp=[("or", "x.....x...x.....", 3, 57, 74)], lead=("ld", R1, 0, 112), vel=1.08, crash=True)
s.sec("Chapter one", "Am | Am", drums={"K": "x...............", "C": "x..............."}, bass="0:15:R", lead=("ld", "A3:4 | r:2 E3:1 G3:1", 0, 100), vel=.9)
s.sec("The drive", "Am | Am | D7 | Am | F | E7 | Am | Am | D7 | Am | F | G | E7", drums=TALK, bass=DRIVE, lead=("vb", "r:4 | r:4 | r:3 A4:1 | C5:2 r:2 | r:4 | r:2 G#4:1 B4:1 | r:4 | r:4 | r:3 F#4:1 | E4:3 r:1 | r:4 | r:4 | r:2 D5:1 B4:1", 0, 52), vel=.6)
s.sec("Seven years", "Am | F", bass="0:15:R", drums={"H": "x.......x......."}, vel=.56)
s.sec("Drive faster", "E7 | E7 | E7 | Am | Am", drums={"K": "x...............", "H": "x.x.x.x.x.x.x.x."}, fill=FILL, bass="0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R", lead=[("tp", "G#4:3 r:1 | r:4 | r:4 | r:4 | r:4", 0, 100, False), ("ld", trem("E3:16 | E3:16 | E3:8 F3:4 E3:4 | A3:4 C4:2 A3:2 E4:4 D4:2 C4:2 | E4:4 G4:4 A4:8"), 0, 84)], vel=.82)
s.sec("Chapter three", "Am | Am", drums={"K": "x...............", "C": "x..............."}, bass="0:15:R", lead=("ld", "E4:4 | r:2 C4:1 B3:1", 0, 100), vel=.9)
s.sec("The path", "Am | G", drums={"K": "x...x...x...x...", "S": "....x.......x...", "1": "..............xx"}, bass=ROLL, lead=("g2", "A2:1 C3:.5 A2:.5 E3:1 D3:1 | G2:1 B2:.5 G2:.5 D3:1 E3:1", 0, 96), vel=.92)
s.sec("Big Glen", "Am | Am | C | G E", drums={"K": "................"}, vel=.4)
s.sec("The kitchen", "Dm | A7 | Dm", hold=[("or", 3, 53, 70, 62)], pick=[("g2", "R . 1 . 2 . 1 .", 3)], bass="0:7:R 8:7:5", lead=("tp", "A4:1.5 D5:.5 F5:2 | E5:1 C#5:1 A4:2 | D5:1 E5:1 F5:2", 0, 96, False), drums={"K": "x.......x.......", "S": "x.xxx.x.x.xxx.x."}, vel=.84)
s.sec("Eyes", "Bb | A7 | A7", drums=HIT, bass="0:15:R", lead=[("tp", "D5:3 r:1 | E5:3 r:1 | G5:3 r:1", 0, 104, False), ("g2", "Bb2:4 | A2:4 | E3:4", 0, 100)], vel=.98)
s.sec("Which Sunday", "Dm | Dm | Dm | Bb | Bb | A7 | A7 | A7 | Dm | Dm | Gm | Dm", bass=("0:2:R 8:2:R"), hold=[("or", 2, 50, 62, 40)], lead=("vb", "r:4 | r:2 D5:2 | r:4 | F5:3 r:1 | r:4 | r:4 | r:4 | r:4 | r:4 | r:2 A4:1 D5:1 | F5:2 E5:2 | D5:4", 0, 48), vel=.5)
s.sec("Chapter two", "G | G", drums={"K": "x...............", "C": "x..............."}, bass="0:15:R", lead=("vb", "B4:1 D5:1 G5:2 | r:4", 0, 80), vel=.8)
s.sec("The potluck", "Gmaj7 | Em7 | Am7 | D7 | D7 | D7", drums=None, vel=.4)
s.sec("The boot, again", "Am | Am | F | F | E7 | Am", drums={"H": "x...............", "K": "x..............."}, bass="0:7:R 8:6:5", hold=[("g2", 2, 40, 57, 66)], lead=("vb", "A5:2 E5:2 | r:4 | r:2 C5:1 B4:1 | r:4 | G#4:3 r:1 | r:4", 0, 56), vel=.66)
s.sec("The end", "Am | C G | F E | Am", drums=SURF2, bass=ROLL, comp=[("or", "x.....x...x.....", 3, 57, 74)], lead=("ld", trem("A3:4 C4:2 A3:2 E4:4 D4:2 C4:2 | G4:4 E4:2 D4:2 C4:4 B3:4 | C5:4 B4:2 A4:2 G#4:4 E4:4") + " | A4:1 E4:1 A3:2", 0, 114), vel=1.08, crash=True)
# two scenes have their own little band, laid in by hand
bar = {n: t for t, _, n, _ in s.secs}
def lay(k, sec, notes):
    for b, d, p, v in notes: s.ev.append((k, bar[sec] + b, d, p, v))
G = bar["Big Glen"]   # three knocks and a silence, then the freeze at 3.45 seconds: beat 9.2
lay("ld", "Big Glen", [(9.2, 1.3, p, 112) for p in (57, 64, 69)] + [(10.5 + i * .25, .25, p, 108) for i, p in enumerate([72] * 4 + [71] * 2 + [69] * 2 + [68] * 4 + [64] * 8)]); lay("bs", "Big Glen", [(9.2, 1.2, 33, 110), (11, 1, 31, 100), (12, 2, 28, 104), (14, 1.5, 28, 100)])
lay("dr", "Big Glen", [(9.2, .2, 49, 112), (9.2, .2, 36, 118), (9.2, .2, 38, 112)] + [(10 + i * .5, .2, 51, 84) for i in range(11)] + [(10, .2, 36, 100), (11, .2, 38, 104), (12, .2, 36, 100), (12.5, .2, 36, 92), (13, .2, 38, 106), (14, .2, 36, 100), (15, .2, 38, 110)])
CH = [(55, 59, 62, 66), (55, 59, 62, 64), (57, 60, 64, 67)]   # the potluck: cheerful until 4.5 seconds, beat 12
for i, c in enumerate(CH):
    lay("or", "The potluck", [(i * 4 + b, .4, p, 70) for b in (0, 1.5, 2.5, 3.5) for p in c]); r = (31, 28, 33)[i]; lay("bs", "The potluck", [(i * 4, 1.4, r, 92), (i * 4 + 1.5, .5, r + 7, 80), (i * 4 + 2, 1.4, r + 7, 88), (i * 4 + 3.5, .5, r, 78)])
    lay("dr", "The potluck", [(i * 4 + b * .5, .1, 42, 52 + 12 * (b % 2 == 0)) for b in range(8)] + [(i * 4 + b, .1, 37, 78) for b in (0, 1.5, 3)] + [(i * 4 + b, .1, 36, 74) for b in (0, 1.5, 2, 3.5)])
lay("vb", "The potluck", [(0, 1, 74, 80), (1, .5, 71, 74), (1.5, 1.5, 78, 84), (3.5, .5, 76, 76), (4, 1.5, 74, 80), (5.5, .5, 71, 72), (6, 2, 67, 78), (8, .5, 72, 80), (8.5, .5, 76, 80), (9, 1, 79, 86), (10, .5, 76, 78), (10.5, 1.4, 72, 80)])
lay("tp", "The potluck", [(12, 3, 60, 92), (12, 3, 63, 92), (12, 3, 66, 92)]); lay("g2", "The potluck", [(12, 8, 38, 100)])
if __name__ == "__main__":
    import numpy as np, kits
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); [print(n, round(s.sec_of(t), 2)) for t, _, n, _ in s.secs]; d = "build/film/lid"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    dr = s.tracks.pop("dr"); s.render(d, d); hits = [[round(s.sec_of(max(0, b)) + .25, 4), p, v] for i, b, _, p, v in s.ev if i == "dr"]; y, miss, used = kits.play("Garage Kit", hits, s.sec_of(s.t) + 4, 160); print(len(hits), "drum hits from", len(used), "recordings, missing", miss)
    y *= 10 ** (-19 / 20) / np.sqrt(np.mean(y[np.abs(y).max(1) > .01] ** 2)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(kits.FS), "-ac", "2", "-i", "-", "-af", "acompressor=threshold=-20dB:ratio=3:attack=12:release=120,alimiter=limit=.9:level=false", "-ar", "44100", "-c:a", "pcm_f32le", f"{d}/dr.wav"], input=y.astype(np.float32).tobytes(), check=True)
    json.dump({"hits": len(hits)}, open(f"{d}/dr.json", "w")); print("SCORE DONE")
