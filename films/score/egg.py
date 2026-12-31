"""The score for Soft Boiled: 51 bars at 120, two seconds each, so every cut lands on a bar line. One clock ticks all the way through; every floor down adds a layer, and the climb plays them all at once.
Run: uv run --with numpy python3 score/egg.py  -> build/film/egg/*.wav in the studio folder"""
import os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
def exs(name): return subprocess.run(["find", "/Library/Application Support/Logic/Sampler Instruments/", "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
s = Song("Soft Boiled", 120, {
    "gl": track("Piano", 0, exs("Yamaha Grand Piano"), -.1, 0, 30, "lowpass=f=6500"), "or": track("Organ", 19, exs("Gamer's Organ"), .1, -4, 34, "lowpass=f=3800"),
    "st": track("Strings", 48, exs("String Ensemble"), .15, -2, 28, "lowpass=f=4200"), "tp": track("Low Brass", 57, exs("Trumpets+"), 0, -4, 26, "lowpass=f=1900"), "bs": track("Undertow", 38, exs("Velvetine Synth Pad"), 0, -1, 12, "lowpass=f=700")}, swing=0, seed=400, by="In the spirit of the big, ticking scores behind Christopher Nolan's films")
def run(*bars): return " | ".join(" ".join(f"{n}:.25" for n in (b.split() * 16)[:16]) for b in bars)   # sixteenths that never stop
A, F, Cc, G = "A3 E4 A4 C5", "F3 C4 A4 C5", "G3 C4 E4 G4", "G3 D4 G4 B4"
s.sec("The egg", "Am | Am | F | G", hold=[("bs", 1, 36, 50, 50)], lead=("gl", "A4:2 E5:2 | r:4 | A4:2 F5:2 | r:2 D5:2", 0, 56), vel=.7)
s.sec("No salt", "Am | F | C | G", hold=[("bs", 1, 36, 50, 40)], lead=("gl", "r:4 | r:3 C5:1 | r:4 | r:3 B4:1", 0, 42), vel=.55)
s.sec("Soft Boiled", "Am | F | G", hold=[("bs", 2, 33, 50, 100), ("tp", 2, 43, 60, 104), ("or", 4, 52, 76, 86), ("st", 3, 57, 76, 84)], lead=("gl", "A2:4 | F2:4 | G2:4", 0, 100), vel=1.08)
s.sec("The rule", "Am | Am | F | F | E", hold=[("bs", 1, 36, 50, 46), ("st", 2, 50, 64, 36)], lead=("gl", "r:4 | r:2 E5:2 | r:4 | r:2 C5:2 | r:2 G#4:2", 0, 40), vel=.56)
s.sec("First basement", "Am | F | C | G", hold=[("bs", 1, 36, 50, 74)], lead=("gl", run(A, F, Cc, G), 0, 70), vel=.88)
s.sec("Three minutes", "Am | F", hold=[("bs", 1, 36, 50, 44)], lead=("gl", "A4:2 E5:2 | F5:4", 0, 50), vel=.6)
s.sec("Second basement", "Am | F | C | G", hold=[("bs", 1, 36, 50, 82), ("or", 3, 50, 70, 68)], lead=[("gl", run(A, F, Cc, G), 0, 66), ("st", "E5:4 | F5:4 | G5:4 | D5:4", 0, 66)], vel=.92)
s.sec("One spoon", "Am | E", hold=[("bs", 1, 36, 50, 44)], lead=("gl", "A4:4 | G#4:4", 0, 48), vel=.6)
s.sec("The bottom", "Am | F | C | G | Am | E", hold=[("bs", 1, 36, 50, 84), ("or", 4, 48, 72, 84)], lead=[("st", "A5:4 | C6:4 | G5:4 | B5:2 D6:2 | C6:4 | B5:4", 0, 78), ("gl", "A3:2 E4:2 | F3:2 C4:2 | C4:2 G4:2 | G3:2 D4:2 | A3:2 E4:2 | E3:2 G#4:2", 0, 60)], vel=.92)
s.sec("All at once", "F | G | Am | E", hold=[("bs", 2, 33, 50, 96), ("or", 4, 50, 74, 84), ("tp", 2, 45, 62, 86)], lead=[("gl", run(F, G, A, "G#3 E4 B4 D5"), 0, 84), ("st", "C6:2 A5:2 | B5:2 D6:2 | C6:1 D6:1 E6:2 | D6:2 B5:2", 0, 84)], vel=1.02)
s.sec("The climb", "Am | F | G | E", hold=[("bs", 2, 33, 50, 108), ("or", 5, 52, 79, 98), ("tp", 3, 45, 65, 104)], lead=[("gl", run("A3 E4 A4 E5", "F3 C4 A4 F5", "G3 D4 B4 G5", "G#3 E4 B4 G#5"), 0, 98), ("st", "E5:1 A5:1 C6:1 E6:1 | F5:1 A5:1 C6:1 F6:1 | G5:1 B5:1 D6:1 G6:1 | E6:4", 0, 98)], vel=1.12)
s.sec("Four minutes", "C | C | F | G", hold=[("bs", 1, 36, 50, 36)], lead=("gl", "r:4 | r:2 G4:1 C5:1 | E5:3 D5:1 | B4:4", 0, 46), vel=.55)
s.sec("Salt", "Am | F | C", hold=[("bs", 1, 36, 50, 46), ("st", 2, 52, 67, 46)], lead=("gl", "C5:2 A4:2 | A4:1 C5:1 F5:2 | E5:2 G5:2", 0, 54), vel=.68)
s.sec("The end", "Am | Am", hold=[("bs", 1, 33, 50, 50)], lead=("gl", "A2:4 | r:4", 0, 74), vel=.8)
if __name__ == "__main__":
    d = "build/film/egg"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); s.render(d, d); print("SCORE DONE")
