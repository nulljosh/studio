"""The score for Zero Percent Chance: 32 bars at 80, three seconds each, so every cut lands on a bar line. A small tune on one piano that the whole orchestra has learned by the time the sky opens.
Run: uv run --with numpy python3 films/score/cloud.py  -> build/film/cloud/*.wav in the working folder"""
import os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
def exs(name): return subprocess.run(["find", "/Library/Application Support/Logic/Sampler Instruments/", "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
s = Song("Zero Percent Chance", 80, {
    "gl": track("Piano", 0, exs("Yamaha Grand Piano"), -.1, 0, 34, "lowpass=f=6500"), "st": track("Strings", 48, exs("String Ensemble"), .15, 0, 34, "lowpass=f=5500"),
    "tp": track("Horns", 60, exs("Trumpets+"), -.2, -4, 34, "lowpass=f=2200"), "vb": track("Vibraphone", 11, "/Library/Application Support/Logic/Sampler Instruments/04 Keyboards/Mallets/Vibraphone.exs", .3, -4, 44), "bs": track("Undertow", 38, exs("Velvetine Synth Pad"), 0, -2, 16, "lowpass=f=700")}, swing=0, seed=81, by="In the spirit of the big warm orchestras behind Steven Spielberg's films")
s.sec("The street", "Eb | Ab | Bb", hold=[("bs", 1, 31, 46, 48), ("st", 1, 50, 67, 46)], lead=("gl", "Bb4:1.5 C5:.5 Eb5:1 G4:1 | Ab4:1.5 C5:.5 Bb4:2 | F4:.5 G4:.5 Ab4:1 D5:2", 0, 66), vel=.8)
s.sec("The television", "Eb | Cm", hold=[("bs", 1, 31, 46, 40)], lead=("vb", "G5:.5 r:.5 Bb5:.5 r:.5 G5:.5 F5:.5 Eb5:1 | r:1 C5:.5 Eb5:.5 D5:2", 0, 40), vel=.62)
s.sec("The noise", "Cm | Ab", hold=[("bs", 1, 29, 43, 56), ("st", 1, 43, 60, 36)], lead=("gl", "r:1 G5:.5 r:1.5 F#5:.5 r:.5 | r:1 G5:.5 r:.5 Ab5:.5 r:1.5", 0, 40), vel=.7)
s.sec("The garage", "Cm | Fm | Bb", hold=[("bs", 1, 29, 43, 60), ("st", 1, 46, 65, 46)], lead=[("gl", "C4:.5 Eb4:.5 G4:.5 D5:.5 C5:.5 G4:.5 Eb4:1 | C4:.5 F4:.5 Ab4:.5 Eb5:.5 C5:.5 Ab4:.5 F4:1 | Bb3:.5 F4:.5 Ab4:.5 C5:.5 D5:2", 0, 54), ("vb", "r:4 | r:4 | r:2 F6:.5 D6:.5 Bb5:1", 0, 36)], vel=.78)
s.sec("The face", "Eb | F", hold=[("bs", 1, 31, 46, 60), ("st", 1, 50, 74, 64)], lead=("vb", "Bb4:1.5 C5:.5 Eb5:1 G5:1 | A5:3 r:1", 0, 46), vel=.9)
s.sec("Lost", "Ab | Eb | Bb", hold=[("bs", 1, 31, 46, 40), ("st", 1, 50, 67, 36)], lead=("gl", "Eb5:1 C5:.5 Bb4:.5 Ab4:2 | G4:1 Bb4:.5 C5:.5 Bb4:2 | F4:1 G4:.5 Ab4:.5 F4:2", 0, 54), vel=.68)
s.sec("Supper", "Eb | Ab", hold=[("bs", 1, 31, 46, 46), ("st", 1, 53, 70, 44)], lead=[("gl", "Bb4:.5 Eb5:.5 G5:.5 Eb5:.5 C5:.5 Eb5:.5 Ab5:.5 G5:.5 | F5:.5 Eb5:.5 C5:.5 Eb5:.5 Bb5:1 Ab5:1", 0, 62), ("vb", "r:2 G5:1 Bb5:1 | r:2 C6:2", 0, 38)], vel=.85)
s.sec("Dad", "Cm | F | Bb", hold=[("bs", 1, 33, 46, 40)], lead=("vb", "r:2 Eb5:.5 D5:.5 C5:1 | r:2 C5:.5 Eb5:.5 A4:1 | r:1 D5:.5 F5:.5 Bb5:2", 0, 38), vel=.6)
s.sec("The lights go out", "Cm | Ab", hold=[("bs", 1, 27, 41, 78), ("st", 1, 41, 60, 60)], lead=("tp", "r:2 G3:2 | Ab3:2 C4:2", 0, 48), vel=.85)
s.sec("Everyone looks up", "Fm | Bb", hold=[("bs", 1, 29, 43, 78), ("st", 1, 48, 74, 78)], lead=[("tp", "Ab3:1 C4:1 F4:2 | F4:1 Ab4:1 Bb4:2", 0, 62), ("gl", "F3:.5 C4:.5 F4:.5 Ab4:.5 F3:.5 C4:.5 F4:.5 C5:.5 | Bb3:.5 F4:.5 Ab4:.5 D5:.5 Bb3:.5 F4:.5 Bb4:.5 D5:.5", 0, 64)], vel=.95)
s.sec("The mother", "Eb | Ab | Cm | Bb", hold=[("bs", 1, 27, 41, 90), ("st", 1, 46, 75, 92)], lead=[("tp", "Bb3:1.5 C4:.5 Eb4:1 G4:1 | Ab4:1.5 G4:.5 Eb4:2 | G4:1.5 Ab4:.5 Bb4:1 Eb4:1 | F4:1 G4:1 Bb4:2", 0, 74), ("gl", "Eb4:.5 G4:.5 Bb4:.5 Eb5:.5 G5:.5 Eb5:.5 Bb4:.5 G4:.5 | Ab3:.5 Eb4:.5 Ab4:.5 C5:.5 Eb5:.5 C5:.5 Ab4:.5 Eb4:.5 | C4:.5 G4:.5 C5:.5 Eb5:.5 G5:.5 Eb5:.5 C5:.5 G4:.5 | Bb3:.5 F4:.5 Bb4:.5 D5:.5 F5:.5 D5:.5 F5:.5 Bb5:.5", 0, 74)], vel=1.08)
s.sec("Goodbye", "Ab | Bb", hold=[("bs", 1, 31, 46, 46), ("st", 1, 53, 70, 48)], lead=("gl", "Eb5:1.5 C5:.5 Bb4:1 Ab4:1 | F4:1 Bb4:1 D5:2", 0, 60), vel=.78)
s.sec("One hundred percent", "Eb | Eb", hold=[("bs", 1, 31, 46, 70), ("st", 2, 51, 74, 72), ("tp", 2, 51, 63, 50)], lead=("gl", "Bb4:1 C5:.5 Eb5:.5 G5:1 Bb5:1 | Eb5:.5 G5:.5 Bb5:.5 Eb6:2.5", 0, 78), vel=.95)
if __name__ == "__main__":
    d = "build/film/cloud"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); s.render(d, d); print("SCORE DONE")
