"""The score for The Deep End: 54 bars at 120, two seconds each, so every cut lands on a bar line. Brass and hammered low strings for the machine, then one wide, slow tune for the fish.
Run: uv run --with numpy python3 score/deep.py  -> build/film/deep/*.wav in the studio folder"""
import os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
def exs(name): return subprocess.run(["find", "/Library/Application Support/Logic/Sampler Instruments/", "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
s = Song("The Deep End", 120, {
    "gl": track("Piano", 0, exs("Yamaha Grand Piano"), -.1, -1, 32, "lowpass=f=6000"), "st": track("Strings", 48, exs("String Ensemble"), .15, 0, 28, "lowpass=f=5000"),
    "tp": track("Brass", 57, exs("Trumpets+"), 0, -3, 24, "lowpass=f=2600"), "vb": track("Vibraphone", 11, "/Library/Application Support/Logic/Sampler Instruments/04 Keyboards/Mallets/Vibraphone.exs", .3, -5, 40), "bs": track("Undertow", 38, exs("Velvetine Synth Pad"), 0, 0, 12, "lowpass=f=700")}, swing=0, seed=86, by="In the spirit of the big, warm orchestras behind James Cameron's films")
HAM = lambda a, b: f"{a}:.5 {a}:.25 {a}:.25 {b}:.5 {a}:.5 {a}:.5 {a}:.25 {a}:.25 {b}:.5 {a}:.5"
s.sec("Six o'clock", "Dm | Bb | F | C", hold=[("bs", 1, 36, 50, 64)], lead=("vb", "A5:2 D6:2 | r:4 | C6:2 A5:2 | r:2 G5:2", 0, 56), vel=.75)
s.sec("Gary", "Dm | F | C | C", hold=[("bs", 1, 36, 50, 40)], lead=("vb", "r:4 | r:3 A5:1 | r:4 | r:3 E5:1", 0, 42), vel=.5)
s.sec("The Deep End", "Dm | Bb | C", hold=[("bs", 2, 33, 50, 96), ("st", 4, 50, 74, 90), ("tp", 2, 46, 62, 84)], lead=("gl", "D3:2 A3:2 | Bb2:2 F3:2 | C3:4", 0, 84), vel=1.0)
s.sec("The suit", "Dm | Dm | Bb | C | Dm", hold=[("bs", 1, 33, 48, 90), ("tp", 2, 50, 65, 74)], lead=[("st", " | ".join([HAM("D3", "F3"), HAM("D3", "A3"), HAM("Bb2", "D3"), HAM("C3", "E3"), HAM("D3", "A3")]), 0, 100), ("gl", "D4:2 F4:2 | A4:4 | Bb4:2 D5:2 | C5:2 E5:2 | D5:4", 0, 82)], vel=1.05)
s.sec("Going down", "Dm | Bb | F | C", hold=[("bs", 1, 33, 48, 80), ("st", 3, 50, 69, 62)], lead=("gl", "A4:1 F4:1 D4:1 A3:1 | Bb4:1 F4:1 D4:1 Bb3:1 | A4:1 F4:1 C4:1 A3:1 | G4:1 E4:1 C4:1 G3:1", 0, 66), vel=.85)
s.sec("The radio", "Dm | Dm | Bb | Bb | C", hold=[("bs", 1, 36, 50, 44)], lead=("vb", "r:4 | r:2 D6:2 | r:4 | r:2 F5:2 | r:4", 0, 40), vel=.52)
s.sec("The bottom", "Gm | Gm | Eb | A", hold=[("bs", 2, 31, 48, 84), ("st", 3, 43, 62, 66)], lead=("vb", "D6:4 | Bb5:4 | G5:4 | C#6:4", 0, 50), vel=.8)
s.sec("The cable", "Dm | Dm | Eb | A", hold=[("bs", 2, 33, 48, 98), ("tp", 3, 50, 67, 98)], lead=("st", " | ".join([HAM("D3", "Eb3"), HAM("D3", "F3"), HAM("Eb3", "G3"), "A3:.25 " * 15 + "A3:.25"]), 0, 108), vel=1.1)
s.sec("Dark", "Dm | Dm | Dm", hold=[("bs", 1, 33, 45, 40)], lead=("gl", "r:4 | A3:2 G#3:2 | r:4", 0, 40), vel=.5)
s.sec("Gary, again", "Bb | F | C | Dm | Bb | C", hold=[("bs", 1, 33, 48, 74), ("st", 4, 50, 74, 74)], lead=[("vb", "F5:1 A5:1 D6:2 | C6:4 | E5:1 G5:1 C6:2 | A5:4 | F5:1 Bb5:1 D6:2 | E6:4", 0, 66), ("gl", "r:4 | F4:2 A4:2 | r:4 | D4:2 F4:2 | r:4 | G4:2 C5:2", 0, 56)], vel=.86)
s.sec("Up", "Dm | Bb | F | C", hold=[("bs", 2, 33, 48, 104), ("tp", 3, 50, 67, 98)], lead=[("st", "D5:1 F5:1 A5:2 | Bb5:2 A5:1 F5:1 | A5:1 C6:1 F6:2 | E6:3 D6:1", 0, 108), ("gl", "D3:.5 A3:.5 D4:.5 F4:.5 A4:.5 F4:.5 D4:.5 A3:.5 | Bb2:.5 F3:.5 Bb3:.5 D4:.5 F4:.5 D4:.5 Bb3:.5 F3:.5 | F3:.5 C4:.5 F4:.5 A4:.5 C5:.5 A4:.5 F4:.5 C4:.5 | C3:.5 G3:.5 C4:.5 E4:.5 G4:.5 E4:.5 G4:.5 C5:.5", 0, 94)], vel=1.1)
s.sec("Surface", "F | C | Bb", hold=[("bs", 2, 33, 48, 104), ("tp", 3, 53, 70, 102), ("st", 4, 57, 79, 96)], lead=("gl", "F4:1 A4:1 C5:2 | E5:2 D5:1 C5:1 | D5:4", 0, 100), vel=1.12)
s.sec("Morning", "F | C | F", hold=[("bs", 1, 36, 50, 52), ("st", 2, 53, 69, 50)], lead=("gl", "A4:1 C5:1 F5:2 | E5:2 G4:2 | A4:4", 0, 54), vel=.65)
s.sec("The end", "Bb | F", hold=[("bs", 1, 33, 48, 60), ("st", 3, 53, 72, 58)], lead=("vb", "D6:2 F6:2 | C6:4", 0, 60), vel=.8)
if __name__ == "__main__":
    d = "build/film/deep"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); s.render(d, d); print("SCORE DONE")
