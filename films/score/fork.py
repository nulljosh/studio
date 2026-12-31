"""The score for The Tuner: 24 bars at 60, four seconds each, so every cut lands on a bar line. Low held notes and a lot of room, all circling an A that nobody plays until she taps the fork. Then the whole world plays it back.
Run: uv run --with numpy python3 films/score/fork.py  -> build/film/fork/*.wav in the working folder"""
import os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
def exs(name): return subprocess.run(["find", "/Library/Application Support/Logic/Sampler Instruments/", "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
s = Song("The Tuner", 60, {
    "gl": track("Piano", 0, exs("Yamaha Grand Piano"), -.1, -2, 50, "lowpass=f=4200"), "st": track("Strings", 48, exs("String Ensemble"), .15, 0, 44, "lowpass=f=4600"), "lo": track("Low strings", 43, exs("String Ensemble"), -.2, 0, 40, "lowpass=f=1400"),
    "tp": track("Brass", 57, exs("Trumpets+"), 0, -3, 44, "lowpass=f=1500"), "bs": track("Undertow", 38, exs("Velvetine Synth Pad"), 0, 0, 24, "lowpass=f=600")}, swing=0, seed=93, by="In the spirit of the huge slow sound around Denis Villeneuve's films")
s.sec("The flat", "Dm | Dm | Bb", hold=[("bs", 1, 26, 41, 84), ("lo", 1, 38, 53, 58)], lead=("gl", "r:4 | r:2 D4:2 | F4:1 E4:3", 0, 52), vel=.85)
s.sec("The boots", "Dm", hold=[("bs", 1, 26, 41, 70)], lead=("gl", "D2:2 D2:2", 0, 62), vel=.8)
s.sec("The shape", "Dm | Bb", hold=[("bs", 1, 26, 41, 96), ("lo", 1, 38, 55, 86), ("tp", 1, 41, 57, 74)], lead=("st", "D4:4 | F4:4", 0, 66), vel=1.0)
s.sec("The radio", "Gm | Dm", hold=[("bs", 1, 31, 43, 46)], lead=("gl", "r:3 Bb3:1 | r:3 F4:1", 0, 44), vel=.6)
s.sec("The door", "Bb | F", hold=[("bs", 1, 26, 41, 80), ("lo", 1, 41, 57, 66)], lead=("tp", "D3:4 | C3:4", 0, 58), vel=.9)
s.sec("Inside", "Dm | Bb | C", hold=[("bs", 1, 26, 41, 92), ("lo", 1, 38, 57, 80), ("st", 1, 57, 74, 60)], lead=[("tp", "D3:2 F3:2 | Bb3:4 | G3:2 E3:2", 0, 66), ("gl", "D4:1 F4:1 E4:1 D4:1 | D4:1 F4:1 G4:1 F4:1 | E4:1 G4:1 C5:2", 0, 58)], vel=1.0)
s.sec("The case", "Gm | C", hold=[("bs", 1, 31, 43, 52), ("lo", 1, 43, 57, 40)], lead=("gl", "D4:2 Bb3:2 | r:2 G4:2", 0, 48), vel=.68)
s.sec("The note", "Dm | Dm", hold=[("bs", 2, 26, 38, 26)], lead=("lo", "r:4 | r:2 A3:2", 0, 40), vel=.5)
s.sec("The answer", "D | G | A", hold=[("bs", 1, 26, 42, 104), ("lo", 1, 38, 57, 98), ("st", 1, 57, 81, 92), ("tp", 1, 50, 66, 84)], lead=("gl", "A2:1 A3:1 D4:1 A4:1 | B2:1 B3:1 D4:1 B4:1 | A2:1 A3:1 E4:1 C#5:1", 0, 88), vel=1.1)
s.sec("In tune", "D | G", hold=[("bs", 1, 26, 42, 56), ("st", 1, 54, 71, 42)], lead=("gl", "r:3 F#4:1 | r:3 B4:1", 0, 50), vel=.7)
s.sec("The next one", "D | D", hold=[("bs", 1, 26, 42, 78), ("lo", 1, 38, 57, 60), ("st", 1, 57, 78, 62)], lead=("gl", "F#4:1 E4:1 D4:2 | A3:1 D4:3", 0, 60), vel=.9)
if __name__ == "__main__":
    d = "build/film/fork"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); s.render(d, d); print("SCORE DONE")
