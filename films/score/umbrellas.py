"""The score for The Office of Lost Umbrellas: 48 bars at 120, so every cut lands on a bar line. No GarageBand needed.
Run from the studio folder: python3 ../../matinee/score/umbrellas.py  -> build/film/umbrellas/*.wav and the mix"""
import os, subprocess, sys, json
STUDIO = os.environ.get("STUDIO", os.path.expanduser("~/Documents/Josh/Code/labs/symphony")); os.chdir(STUDIO); sys.path[:0] = [STUDIO, STUDIO + "/songs"]
from band import Song, track
L = "/Library/Application Support/Logic/Sampler Instruments/"; O = L + "09 Orchestral/"; K = L + "04 Keyboards/"
PIZZ = "/Library/Application Support/GarageBand/Instrument Library/Sampler/Sampler Instruments/iOS Instruments/Strings Pizzicato iOS KB.exs"
def exs(name): return subprocess.run(["find", L, "-name", name + ".exs"], capture_output=True, text=True).stdout.split("\n")[0]
s = Song("The Office of Lost Umbrellas", 120, {
    "ld": track("Toy Celesta", 8, K + "Toy Celesta.exs", .1, 0, 14), "mb": track("Toy Piano", 10, K + "Toy Piano.exs", -.2, -1, 16), "gl": track("Glockenspiel", 9, O + "04 Tuned Percussion/Glockenspiel.exs", .35, -6, 14), "mr": track("Marimba", 12, K + "Mallets/Mini Marimba.exs", -.4, -4, 8),
    "hp": track("Harp", 46, O + "06 Harp/Harp.exs", -.3, -2, 16), "pz": track("Plucked Strings", 45, PIZZ, .3, -3, 14), "cl": track("Clarinet", 71, O + "01 Woodwinds/Clarinet Solo Legato.exs", .3, -2, 14), "bn": track("Bassoon", 70, O + "01 Woodwinds/Bassoon Solo Staccato.exs", -.15, -1, 12),
    "bl": track("Bassoon, long notes", 70, O + "01 Woodwinds/Bassoon Solo Legato.exs", -.15, -1, 14), "tu": track("Tuba", 58, O + "02 Brass/Tuba Solo Staccato.exs", 0, -3, 10), "st": track("Strings", 48, exs("String Ensemble"), 0, -4, 18)}, swing=.04, seed=1112, by="In the spirit of Wes Anderson's composers")
TU = ("tu", "0:2:R 8:2:5 || 0:2:R 8:2:5 12:2:A"); PZ = [("pz", ". 1 2 1 . 1 2 1", 3)]; MR = [("mr", "x.xxx.xxx.xxx.xx", 2, 60, 76)]
A = "F5:.5 A5:.5 C6:.5 A5:.5 F5:1 C5:1 | E5:.5 G5:.5 Bb5:.5 G5:.5 E5:1 C5:1 | D5:.5 F5:.5 A5:.5 F5:.5 D6:1 A5:1 | Bb5:.5 A5:.5 G5:.5 F5:.5 E5:1 G5:1"
A2 = "C6:.5 A5:.5 F5:.5 A5:.5 C6:1 F6:1 | E6:.5 D6:.5 C6:.5 Bb5:.5 G5:1 C6:1 | A5:.5 D6:.5 F6:.5 D6:.5 A5:1 F5:1 | G5:.5 Bb5:.5 D6:.5 Bb5:.5 C6:1 E6:1"
s.sec("Title", "F | C7", pick=[("hp", "R 1 2 3 1 2 3 1", 3)], lead=("gl", "r:1 C6:.5 F6:.5 A6:1 F6:1 | G6:1 E6:1 C6:2", 0, 74), vel=.9)
s.sec("Station", "F | C7/E | Dm | Bb C7", bass=TU, pick=PZ, comp=MR, lead=("ld", A), vel=.9)
s.sec("Office", "F | C7/E | Dm | Gm7 C7", bass=TU, pick=PZ, lead=[("mb", A2), ("cl", "A4:2 C5:2 | Bb4:2 G4:2 | F4:2 A4:2 | Bb4:2 G4:2", 0, 60)], vel=.9)
s.sec("Ledger", "Dm | Gm | C7", pick=[("pz", "R . 1 . 2 . 1 .", 3)], lead=[("mr", "D5:.5 D5:.5 F5:.5 D5:.5 A4:.5 D5:.5 F5:1 | r:1 G5:.5 G5:.5 Bb5:.5 G5:.5 D5:1 | C5:.5 E5:.5 G5:.5 Bb5:.5 C6:2", 0, 80)], vel=.84)
s.sec("Four o'clock", "Dm | A7 | Dm", bass=("tu", "0:2:R 8:2:5"), lead=("bn", "D3:1 F3:.5 E3:.5 D3:1 A2:1 | C#3:1 E3:.5 G3:.5 F3:1 E3:1 | D3:1 A3:.5 G3:.5 F3:1 D3:1", 0, 92), pick=[("pz", ". . 1 . . . 2 .", 3)], vel=.86)
s.sec("Wooden handle", "Dm | Gm | Bb | F/A | Gm7 | C7", hold=[("st", 3, 53, 70, 48)], lead=[("bl", "r:1 D3:1.5 F3:.5 A3:1 | G3:3 r:1 | r:1 F3:1 D3:1 Bb2:1 | C3:3 r:1 | r:4 | r:4", 0, 74), ("ld", "r:4 | r:3 D5:.5 G5:.5 | F5:2 r:2 | r:4 | r:1 Bb5:1 A5:.5 G5:.5 F5:1 | E5:1 G5:1 C6:2", 0, 66)], vel=.7)
s.sec("The back rooms", "F | C7/E | F | Bb | Dm | G7 | C7", bass=("tu", "0:2:R 4:2:5 8:2:R 12:2:5 || 0:2:R 4:2:5 8:2:R 12:2:A"), pick=[("pz", ". 1 . 2 . 1 . 3", 3)], comp=MR, hold=[("st", 3, 57, 74, 44)], lead=[("cl", "C5:.5 F5:.5 A5:.5 F5:.5 C6:1 A5:1 | Bb5:.5 G5:.5 E5:.5 G5:.5 C5:2 | C5:.5 F5:.5 A5:.5 C6:.5 F5:1 A5:1 | D6:.5 Bb5:.5 F5:.5 Bb5:.5 D5:2 | F5:.5 A5:.5 D6:.5 A5:.5 F5:1 D5:1 | G5:.5 B5:.5 D6:.5 B5:.5 G5:1 F5:1 | E5:1 G5:1 Bb5:1 r:1", 0, 88), ("gl", "r:4 | r:2 C6:.5 E6:.5 G6:1 | r:4 | r:2 F6:.5 D6:.5 Bb5:1 | r:4 | r:2 D6:.5 F6:.5 B5:1 | r:4", 0, 70)], vel=1)
s.sec("Bottom drawer", "Bb | Bbm6 | F/C", lead=("mb", "D6:1 F6:1 D6:1 Bb5:1 | Db6:1.5 Bb5:.5 G5:1 Db6:1 | C6:3 r:1", 0, 70), pick=[("hp", "R . 1 . 2 . 3 .", 3)], vel=.7)
s.sec("Miss Finch", "Dm7 | Gm7 | C7sus4", hold=[("st", 4, 53, 74, 70)], lead=("ld", "r:1 F5:1 A5:1 C6:1 | Bb5:1.5 A5:.5 G5:1 D5:1 | F5:1 G5:1 C6:2", 0, 66), vel=.78)
s.sec("The counter", "F | Bb | Gm7 | C7 | F/A | Bb C7 | Dm", pick=[("hp", "R . . 1 . . 2 .", 3)], lead=[("cl", "r:4 | r:2 D5:1 F5:1 | D5:3 r:1 | r:4 | r:1 A4:1 C5:1 F5:1 | D5:1 F5:1 E5:1 G5:1 | F5:3 r:1", 0, 62), ("mb", "r:2 A5:1 C6:1 | r:4 | r:2 Bb5:1 G5:1 | E5:1 r:3 | r:4 | r:4 | r:2 A5:1 D6:1", 0, 58)], vel=.68)
s.sec("Station, dry", "Bb | C7 | Am7 Dm | Gm7 C7", bass=TU, pick=PZ, comp=MR, hold=[("st", 4, 57, 79, 78)], lead=[("ld", "D6:.5 Bb5:.5 F5:.5 Bb5:.5 D6:1 F6:1 | E6:.5 C6:.5 G5:.5 C6:.5 E6:1 G6:1 | E6:1 C6:1 F6:1 D6:1 | D6:.5 Bb5:.5 G5:.5 Bb5:.5 C6:1 E6:1", 0, 96), ("cl", "F5:2 D5:2 | E5:2 G5:2 | C5:2 A4:2 | Bb4:2 G4:2", 0, 72)], vel=1)
s.sec("The end", "F | F", bass=("tu", "0:2:R 4:2:5 8:2:R"), pick=[("hp", "R 1 2 3 . . . .", 3)], lead=("gl", "F6:.5 C6:.5 A5:.5 F5:.5 F6:1 r:1 | r:2 F5:.5 r:1.5", 0, 82), vel=.86)
if __name__ == "__main__":
    print(len(s.ev), "notes,", s.sec_of(s.t), "seconds"); [print(n, round(s.sec_of(t), 2)) for t, _, n, _ in s.secs]; d = "build/film/umbrellas"; os.makedirs(d, exist_ok=True); s.render(d, d); print("SCORE DONE")
