"""The score for Four Minutes Fast: 32 bars at 80, three seconds each, so every cut lands on a bar line. A piano in an empty room, low strings, and one wrong note that never resolves.
Run: uv run --with numpy python3 score/clock.py  -> build/film/clock/*.wav in the studio folder"""
import os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
def exs(name): return subprocess.run(["find", "/Library/Application Support/Logic/Sampler Instruments/", "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
s = Song("Four Minutes Fast", 80, {
    "gl": track("Piano", 0, exs("Yamaha Grand Piano"), -.1, 1, 34, "lowpass=f=5200"), "vb": track("Far Piano", 0, exs("Worn Tape Piano"), .35, -5, 48, "lowpass=f=3200"),
    "st": track("Low Strings", 48, exs("String Ensemble"), .1, -3, 30, "lowpass=f=2600"), "bs": track("Undertow", 38, exs("Velvetine Synth Pad"), 0, -2, 14, "lowpass=f=700")}, swing=0, seed=604, by="In the spirit of David Fincher's quiet, cold scores")
s.sec("Six oh four", "Dm | Dm", hold=[("bs", 2, 38, 52, 60)], lead=("gl", "r:4 | r:2 A4:1 G#4:1", 0, 46), vel=.7)
s.sec("Four Minutes Fast", "Dm | Bb | Gm", hold=[("bs", 2, 38, 52, 76), ("st", 3, 43, 62, 62)], lead=[("gl", "D4:.5 A4:.5 F4:.5 A4:.5 D4:.5 A4:.5 G#4:.5 A4:.5 | D4:.5 Bb4:.5 F4:.5 Bb4:.5 D4:.5 Bb4:.5 A4:.5 Bb4:.5 | D4:.5 Bb4:.5 G4:.5 Bb4:.5 D5:2", 0, 74), ("vb", "r:4 | F5:3 E5:1 | D5:4", 0, 60)], vel=.95)
s.sec("The kitchen", "Dm | Dm | A", hold=[("bs", 2, 38, 52, 54)], lead=("vb", "r:3 A4:1 | r:4 | r:2 C#5:2", 0, 46), vel=.6)
s.sec("The notebook", "Dm | Bb", hold=[("bs", 2, 38, 52, 62)], lead=("gl", "D4:.25 A4:.25 D4:.25 A4:.25 D4:.25 A4:.25 D4:.25 G#4:.25 D4:.25 A4:.25 D4:.25 A4:.25 D4:.25 A4:.25 E4:.5 | D4:.25 Bb4:.25 D4:.25 Bb4:.25 D4:.25 Bb4:.25 D4:.25 A4:.25 F4:.5 D4:.5 A3:1", 0, 62), vel=.8)
s.sec("The caretaker", "Gm | Gm | Eb | A", hold=[("bs", 2, 36, 50, 56), ("st", 2, 43, 58, 40)], lead=("vb", "r:4 | r:3 D5:1 | r:4 | r:2 G#4:2", 0, 44), vel=.6)
s.sec("The wall", "Dm | Bb | Gm", hold=[("bs", 2, 38, 52, 74), ("st", 3, 45, 65, 66)], lead=[("gl", "D3:.5 A3:.5 D4:.5 F4:.5 A4:1 G#4:1 | D3:.5 Bb3:.5 D4:.5 F4:.5 Bb4:1 A4:1 | G3:.5 D4:.5 G4:.5 Bb4:.5 D5:2", 0, 76), ("vb", "A5:4 | F5:2 E5:2 | D5:4", 0, 52)], vel=.95)
s.sec("Eleven years", "Bb | A", hold=[("bs", 2, 38, 52, 72), ("st", 3, 46, 66, 70)], lead=("gl", "F4:1.6 D4:1.6 Bb3:.8 | C#4:.8 E4:1.6 G4:1.6", 0, 78), vel=.95)
s.sec("Go home", "Dm | F | Gm | A", hold=[("bs", 2, 36, 52, 54), ("st", 2, 45, 60, 44)], lead=("gl", "r:2 A4:1 F4:1 | r:4 | r:2 Bb4:1 G4:1 | r:4", 0, 50), vel=.66)
s.sec("Every clock", "Dm | Bb | A", hold=[("bs", 2, 38, 52, 86), ("st", 4, 45, 72, 84)], lead=[("gl", "D3:.25 A3:.25 D4:.25 F4:.25 A4:.25 F4:.25 D4:.25 A3:.25 D3:.25 A3:.25 D4:.25 F4:.25 G#4:.25 F4:.25 D4:.25 A3:.25 | D3:.25 Bb3:.25 D4:.25 F4:.25 Bb4:.25 F4:.25 D4:.25 Bb3:.25 D3:.25 Bb3:.25 D4:.25 F4:.25 A4:.25 F4:.25 D4:.25 Bb3:.25 | C#3:.25 A3:.25 C#4:.25 E4:.25 A4:.25 E4:.25 C#4:.25 A3:.25 A2:2", 0, 88), ("vb", "A5:4 | D6:4 | C#6:2 r:2", 0, 66)], vel=1.05)
s.sec("The watch", "Dm | Dm | Dm", hold=[("bs", 1, 38, 50, 34)], lead=("vb", "r:4 | r:1 A4:3 | r:4", 0, 40), vel=.5)
s.sec("Marrow", "Bb | Gm", hold=[("bs", 2, 38, 52, 72), ("st", 3, 46, 66, 70)], lead=("gl", "D4:1 F4:1 A4:2 | G4:1 D4:1 G#4:2", 0, 66), vel=.85)
s.sec("The end", "Dm", hold=[("bs", 1, 38, 50, 60)], lead=("gl", "D3:4", 0, 62), vel=.8)
if __name__ == "__main__":
    d = "build/film/clock"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); s.render(d, d); print("SCORE DONE")
