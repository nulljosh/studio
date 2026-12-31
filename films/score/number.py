"""The score for Now Serving: 24 bars at 60, four seconds each, so every cut lands on a bar line. A slow, polite court dance for piano and strings that goes wrong in the middle and comes back as if nothing happened.
Run: uv run --with numpy python3 films/score/number.py  -> build/film/number/*.wav in the working folder"""
import os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
def exs(name): return subprocess.run(["find", "/Library/Application Support/Logic/Sampler Instruments/", "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
s = Song("Now Serving", 60, {
    "gl": track("Piano", 0, exs("Yamaha Grand Piano"), -.1, 0, 30, "lowpass=f=6000"), "st": track("Strings", 48, exs("String Ensemble"), .15, -1, 30, "lowpass=f=5000"),
    "tp": track("Brass", 57, exs("Trumpets+"), 0, -5, 26, "lowpass=f=2400"), "vb": track("Vibraphone", 11, "/Library/Application Support/Logic/Sampler Instruments/04 Keyboards/Mallets/Vibraphone.exs", .3, -4, 40), "bs": track("Undertow", 38, exs("Velvetine Synth Pad"), 0, -2, 14, "lowpass=f=700")}, swing=0, seed=68, by="In the spirit of the old concert music Stanley Kubrick put behind his films")
s.sec("The corridor", "Gm | D", hold=[("bs", 1, 31, 46, 50), ("st", 1, 50, 67, 46)], lead=("gl", "G4:1 Bb4:.75 A4:.25 G4:1 D4:1 | F#4:1 A4:.75 C5:.25 Bb4:.5 A4:.5 F#4:1", 0, 74), vel=.85)
s.sec("Take a number", "Eb | D", hold=[("bs", 1, 31, 46, 46), ("st", 1, 50, 67, 44)], lead=("gl", "G4:1 Eb4:.75 F4:.25 G4:1 Bb4:1 | A4:1.5 G4:.5 F#4:2", 0, 70), vel=.8)
s.sec("Now Serving", "Gm", hold=[("bs", 1, 31, 46, 96), ("st", 1, 43, 70, 96), ("tp", 1, 50, 67, 86)], lead=("gl", "G2:4", 0, 100), vel=1.05)
s.sec("The room", "Gm | Cm | D", hold=[("bs", 1, 31, 46, 50), ("st", 1, 48, 67, 48)], lead=[("gl", "D5:1 Bb4:.75 C5:.25 D5:1 G4:1 | Eb5:1 D5:.5 C5:.5 Bb4:.5 C5:.5 G4:1 | A4:1 Bb4:.5 C5:.5 F#4:2", 0, 72), ("vb", "r:2 G5:2 | r:2 G5:2 | r:2 A5:2", 0, 34)], vel=.82)
s.sec("The counter", "Gm | Eb | D", hold=[("bs", 1, 33, 46, 36)], lead=("gl", "r:3 D4:1 | r:3 Eb4:1 | r:3 F#4:1", 0, 46), vel=.55)
s.sec("Eleven. Three. Nine.", "Gm | Ab", hold=[("bs", 1, 31, 46, 70), ("st", 2, 48, 68, 66)], lead=("gl", "G3:.5 D4:.5 G4:.5 D4:.5 G3:.5 D4:.5 Bb4:.5 D4:.5 | Ab3:.5 Eb4:.5 Ab4:.5 Eb4:.5 Ab3:.5 Eb4:.5 C5:.5 Eb4:.5", 0, 80), vel=.95)
s.sec("The stare", "Gm | Ab | D", hold=[("bs", 1, 29, 44, 88), ("st", 1, 43, 74, 92), ("tp", 1, 46, 63, 72)], lead=("gl", "G2:1 G2:1 Ab2:1 G2:1 | Ab2:1 A2:1 Bb2:1 B2:1 | C3:.5 C3:.5 C#3:.5 C#3:.5 D3:.5 D3:.5 D3:.5 D3:.5", 0, 90), vel=1.05)
s.sec("Staff only", "Gm | D", hold=[("bs", 1, 29, 44, 84), ("st", 1, 43, 62, 78), ("tp", 1, 46, 62, 76)], lead=("gl", "G3:1 Bb3:.75 A3:.25 G3:1 D3:1 | F#3:1 A3:.75 C4:.25 Bb3:.5 A3:.5 F#3:1", 0, 86), vel=1.0)
s.sec("The other side", "Gm | Eb | D", hold=[("bs", 1, 33, 46, 36)], lead=("gl", "r:3 D4:1 | r:3 Eb4:1 | r:3 F#4:1", 0, 46), vel=.55)
s.sec("The room, again", "Gm | D", hold=[("bs", 1, 31, 46, 56), ("st", 1, 50, 70, 56)], lead=[("gl", "G4:1 Bb4:.75 A4:.25 G4:1 D5:1 | C5:1 Bb4:.5 A4:.5 F#4:2", 0, 76), ("vb", "r:2 D6:2 | r:2 A5:2", 0, 40)], vel=.9)
s.sec("The end", "G", hold=[("bs", 1, 31, 46, 60), ("st", 1, 50, 71, 60)], lead=("gl", "G3:.5 B3:.5 D4:.5 G4:.5 B4:2", 0, 62), vel=.8)
if __name__ == "__main__":
    d = "build/film/number"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); s.render(d, d); print("SCORE DONE")
