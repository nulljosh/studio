"""The score for Unsalted: 48 bars at 120, two seconds each, so every cut lands on a bar line. A front-porch tune for guitar, clarinet, bassoon and tuba. It is very pleased with itself at the start and much less so by the motel.
Run: uv run --with numpy python3 films/score/butter.py  -> build/film/butter/*.wav in the working folder"""
import os, subprocess, sys
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
def exs(name): return subprocess.run(["find", "/Library/Application Support/Logic/Sampler Instruments/", "/Library/Application Support/GarageBand/Instrument Library/Sampler/", "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0] or sys.exit(f"no {name}")
L = "/Library/Application Support/Logic/Sampler Instruments/"
s = Song("Unsalted", 120, {
    "g2": track("Guitar", 24, exs("Classical Acoustic Guitar"), -.25, 2, 14, "lowpass=f=9000"), "bs": track("Upright bass", 32, exs("Upright Jazz Bass"), 0, 1, 6), "tu": track("Tuba", 58, exs("Tuba Solo Staccato"), .1, 0, 16, "lowpass=f=1600"),
    "cl": track("Clarinet", 71, exs("Clarinet Solo Legato"), .3, 0, 22, "lowpass=f=7000"), "bn": track("Bassoon", 70, exs("Bassoon Solo Legato"), -.3, 1, 20), "st": track("Strings", 48, exs("String Ensemble"), .1, -3, 32, "lowpass=f=4200"), "vb": track("Vibraphone", 11, L + "04 Keyboards/Mallets/Vibraphone.exs", .3, -5, 30)}, swing=.12, seed=113, by="In the spirit of the dry folk tunes around the Coen brothers' films")
P = [("g2", "R . 2 1 . 2 1 2", 3)]; WALK = "0:4:R 8:4:5"
s.sec("The road", "G | G | C | D", pick=P, vel=.72, lead=("cl", "r:4 | B4:1.5 A4:.5 G4:1 D4:1 | E4:1.5 G4:.5 C5:2 | B4:.5 A4:.5 G4:.5 A4:.5 F#4:2", 0, 62), hold=[("st", 2, 43, 62, 30)])
s.sec("The plan", "G | G | C | Am | D", bass="0:6:R", vel=.52, lead=("bn", "r:3 D3:.5 G3:.5 | r:4 | r:3 E3:.5 C3:.5 | r:4 | r:2 F#3:.5 A3:.5 D3:1", 0, 58))
s.sec("The cow", "C | G | D", hold=[("st", 1, 48, 74, 74)], vel=.9, lead=("vb", "E5:1 G5:1 C6:2 | B5:1 G5:1 D5:2 | F#5:1 A5:1 D6:2", 0, 46))
s.sec("The job", "Em | Am | Em | B7", bass="0:3:R 4:3:5 8:3:R 12:3:5", vel=.74, lead=[("bn", "E3:.5 r:.5 G3:.5 r:.5 F#3:.5 E3:.5 B2:1 | A2:.5 r:.5 C3:.5 r:.5 B2:.5 A2:.5 E3:1 | E3:.5 r:.5 G3:.5 r:.5 B3:.5 A3:.5 G3:1 | F#3:.5 r:.5 D#3:.5 r:.5 B2:2", 0, 80), ("cl", "r:4 | r:3 E5:.5 D#5:.5 | r:4 | r:2 B4:.5 A4:.5 F#4:1", 0, 58)])
s.sec("The van", "G | C | G | D", pick=P, bass=WALK, vel=.84, lead=("cl", "D5:.5 B4:.5 G4:.5 B4:.5 D5:1 G5:1 | E5:1 C5:1 r:2 | r:3 B4:1 | A4:1 r:3", 0, 70))
s.sec("The line", "G | Em | C | D", pick=P, bass=WALK, vel=.9, lead=[("cl", "B4:1.5 A4:.5 G4:1 D4:1 | E4:.5 G4:.5 B4:.5 E5:.5 D5:2 | E5:1.5 D5:.5 C5:1 G4:1 | A4:.5 B4:.5 A4:.5 G4:.5 F#4:2", 0, 74), ("tu", "G2:1 r:1 D2:1 r:1 | E2:1 r:1 B2:1 r:1 | C2:1 r:1 G2:1 r:1 | D2:1 r:1 A2:1 r:1", 0, 82)])
s.sec("The call", "Am | Em | C | D", bass="0:6:R", vel=.5, lead=("bn", "r:4 | r:3 B3:.5 G3:.5 | r:4 | r:3 A3:.5 F#3:.5", 0, 56))
s.sec("The deputy", "Em | Em | C | Am | B7", pick=[("g2", "R . . . 1 . . .", 3)], bass="0:10:R", vel=.72, hold=[("st", 1, 45, 62, 34)], lead=("vb", "r:2 B4:2 | r:2 E5:2 | r:2 G5:2 | r:2 C5:1 B4:1 | D#5:4", 0, 48))
s.sec("The motel", "C | Cm | G | D", bass=WALK, vel=.76, lead=[("cl", "G4:1.5 E4:.5 C5:2 | G4:1.5 Eb4:.5 C5:2 | B4:1.5 G4:.5 D4:2 | C5:1 A4:1 F#4:2", 0, 66), ("bn", "C3:1 G3:1 C3:1 G3:1 | C3:1 G3:1 C3:1 G3:1 | G2:1 D3:1 G2:1 D3:1 | D3:1 A2:1 D3:1 A2:1", 0, 62)])
s.sec("The door", "Em | C | B7", bass="0:12:R", vel=.62, hold=[("st", 1, 40, 58, 50)], lead=("bn", "r:4 | E3:1 G3:1 C3:2 | B2:4", 0, 66))
s.sec("What's left", "Am | Em | C | D", bass="0:6:R", vel=.5, lead=("tu", "r:4 | r:4 | r:4 | r:2 D2:2", 0, 78))
s.sec("The fair", "C | G | D | G", pick=P, bass=WALK, vel=.9, hold=[("st", 1, 48, 70, 50)], lead=[("cl", "E5:1 G5:1 E5:1 C5:1 | D5:1 B4:1 G4:2 | r:2 A4:.5 B4:.5 A4:1 | G4:1 r:1 D4:.5 G4:.5 G4:1", 0, 72), ("tu", "C2:1 r:1 G2:1 r:1 | G2:1 r:1 D2:1 r:1 | D2:1 r:1 A2:1 r:1 | G2:1 r:1 G2:1 r:1", 0, 80)])
if __name__ == "__main__":
    d = "build/film/butter"; os.makedirs(d, exist_ok=True); [os.remove(f"{d}/{f}") for f in os.listdir(d)]
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); s.render(d, d); print("SCORE DONE")
