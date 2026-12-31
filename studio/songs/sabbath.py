from band import Song, track, kit
# A blacksmith's anvil outlives the house, the flood and the blacksmith. A slow low riff the singer walks along with, a gallop in the middle, and a real clank where the hammer lands.
D0 = {"T": "X..............." "................" "X..............." "........X......."}
D1 = {"K": "x.......x.x....." "x.....x.x..x...." "x.......x.x..x.." "x...x...x.......", "S": "....X.......X..." "....X.......X..g" "....X..g....X..." "....X.......X...", "R": "x...x.x.x...x.x."}
D2 = {"K": "x..x..x.x.xx...." "x..x..x...xx.x..", "S": "....X..g....X..." "....X..g....X.X.", "O": "x...x...x...x...", "C": "x..............." "................"}
D3 = {"K": "x..x..x.x.xx...." "x..x..x...xx.x..", "S": "....X..g....X..g" "....X.g.....X.XX", "R": "x.x.x.x.x.x.x.x.", "C": "x...............", "T": "............X..." "................" "............X..." "........X......."}
GAL = {"K": "x..xx..xx..xx..x" "x..xx..xx.x.x.x.", "S": "....X.......X..." "....X..g....X.g.", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.......x...x...", "S": "X..XX...........", "1": "......XxX.......", "2": ".........xXx....", "3": "............XXXX"}
F1, F2, F3, F4, F5 = "F#3:1.5 A3:.5 F#3:.5 E3:.5 F#3:1", "C4:1 B3:.5 A3:.5 F#3:2", "F#3:1 F#3:.5 A3:.5 B3:.5 C4:.5 B3:1", "A3:1 F#3:1 E3:1 F#3:1", "F#3:2 C4:1.5 B3:.5"
A1, B1, G1 = "A3:1.5 C4:.5 A3:.5 G3:.5 A3:1", "B3:1 D4:.5 B3:.5 A3:.5 B3:.5 F#3:1", "G3:1.5 B3:.5 G3:.5 F#3:.5 G3:1"
R1, R2, R3 = " | ".join([F1, F2, A1, B1, F3, F4, G1, F5]), " | ".join([F3, F4, A1, B1, F1, F2, G1, F3]), " | ".join([F1, F2, F3, F5])
Q1, Q2, Q3, Q4 = "F#3:.5 F#3:.25 F#3:.25 A3:.5 B3:.5 C4:.5 B3:.5 A3:.5 F#3:.5", "F#3:.5 F#3:.25 F#3:.25 E3:.5 F#3:.5 A3:1 F#3:1", "E3:.5 E3:.25 E3:.25 G3:.5 A3:.5 Bb3:.5 A3:.5 G3:.5 E3:.5", "E3:.5 E3:.25 E3:.25 B3:.5 A3:.5 G3:1 F3:1"
Q5, Q6 = "G3:.5 G3:.25 G3:.25 B3:.5 C4:.5 D4:1 B3:1", "C4:.5 C4:.25 C4:.25 E4:.5 D4:.5 C4:1 G3:1"
def heavy(r, v=90, low=True): return [("fz", r, -12, v, False), ("fz", r, -5, v - 8, False)] + ([("bs", r, -24, v + 2, False)] if low else [])
VC, CC, QC = "F#m | F#m | A | B | F#m | F#m | G | F#m", "D | E | F#m | F#m | D | E | G | F#m", "F#m | D | A | E | F#m | D | G | F#m"
V1 = """r:.5 C#4:.5 F#4:1 F#4:.5 A4:.5 F#4:.5 E4:.5 | r:.5 E4:.5 F#4:1 C#4:1 r:1 | r:1 A4:.5 A4:.5 C#5:1 B4:.5 A4:.5 | F#4:1 D#4:2 r:1 | F#4:1 A4:1 C#5:1 B4:.5 A4:.5 | A4:.5 F#4:.5 C#4:2 r:1 | r:1 G4:.5 G4:.5 B4:1 G4:.5 F#4:.5 | F#4:1 C#4:2 r:1"""
V2 = """r:.5 F#4:.5 C#5:1 C#5:.5 B4:.5 A4:.5 C#5:.5 | r:.5 B4:.5 A4:1 F#4:1 r:1 | C#5:.5 C#5:.5 E5:1.5 C#5:.5 B4:.5 A4:.5 | B4:2 r:2 | C#5:.5 C#5:.5 F#5:1.5 E5:.5 C#5:.5 B4:.5 | A4:1 F#4:2 r:1 | r:.5 D5:.5 D5:1 B4:.5 G4:.5 B4:.5 G4:.5 | A4:.5 F#4:2.5 r:1"""
V3 = """r:.5 C#4:.5 F#4:.5 F#4:.5 A4:1 F#4:.5 F#4:.5 | r:.5 F#4:.5 A4:1 D4:1 r:1 | C#5:.5 C#5:.5 E5:1 C#5:.5 B4:.5 A4:1 | B4:3 r:1 | r:.5 F#4:.5 C#5:1 C#5:.5 B4:.5 C#5:.5 A4:.5 | r:.5 F#4:.5 D5:1 A4:1 r:1 | B4:.5 D5:.5 G5:1 D5:.5 B4:.5 D5:1 | C#5:3 r:1"""
C1 = """D5:.5 D5:.5 A4:1 D5:1 D5:.5 r:.5 | E5:2 B4:1 r:1 | C#5:.5 C#5:.5 F#5:1.5 E5:.5 C#5:1 | C#5:3 r:1 | F#5:.5 F#5:.5 D5:1 A5:1 F#5:.5 r:.5 | G#5:2 E5:1 r:1 | D5:.5 D5:.5 G5:1 F#5:.5 D5:.5 B4:1 | C#5:3 r:1"""
C2 = """D5:.5 D5:.5 A4:1 D5:1 D5:.5 r:.5 | E5:2 B4:1 r:1 | C#5:.5 C#5:.5 F#5:1.5 E5:.5 C#5:1 | F#5:3 r:1 | D5:.5 F#5:.5 A5:1 D6:1 A5:.5 r:.5 | B5:1 G#5:2 r:1 | B5:.5 B5:.5 D6:1 B5:.5 G5:.5 D5:1 | F#5:3 r:1"""
C3 = """D5:.5 D5:.5 A4:1 D5:1 D5:.5 r:.5 | E5:2 B4:1 r:1 | C#5:.5 C#5:.5 F#5:1 C#5:.5 F#5:.5 A5:1 | F#5:3 r:1 | F#5:.5 F#5:.5 D5:1 A5:1 F#5:.5 r:.5 | B5:2 G#5:1 r:1 | D5:.5 D5:.5 G5:1 F#5:.5 D5:.5 G5:1 | F#4:3 r:1"""
SOLO = """/C#5:.5 E5:.5 /F#5:1 E5:.25 F#5:.25 E5:.25 C#5:.25 B4:.5 A4:.5 | /F#5:1.5 A5:.5 /B5:1 A5:.5 F#5:.5 | G5:.25 E5:.25 G5:.25 E5:.25 /B5:1 A5:.5 G5:.5 E5:1 | /E5:.5 G5:.5 /B5:.5 D6:.5 /B5:1.5 r:.5 | C6:.5 B5:.5 A5:.5 F#5:.5 /A5:1 F#5:.5 E5:.5 | F#5:.25 A5:.25 F#5:.25 A5:.25 F#5:.25 A5:.25 F#5:.25 A5:.25 /C#6:2 | /D6:1 B5:.5 G5:.5 D5:.5 G5:.5 B5:1 | /C6:1 G5:.5 E5:.5 C5:1 r:1 |
 r:.5 /C#6:.5 C#6:.5 E6:.5 /C#6:1 A5:.5 F#5:.5 | /F#6:2 E6:.5 C#6:.5 A5:.5 F#5:.5 | E5:.5 G5:.5 Bb5:.5 A5:.5 G5:.5 E5:.5 D5:.5 E5:.5 | /B5:.5 B5:.5 /B5:.5 B5:.5 /E6:2 | C#6:.25 B5:.25 A5:.25 F#5:.25 B5:.25 A5:.25 F#5:.25 E5:.25 /A5:1 F#5:1 | /A5:.5 C#6:.5 /E6:1 C#6:.25 A5:.25 C#6:.25 A5:.25 F#5:1 | /G5:1 B5:1 /D6:1 B5:.5 G5:.5 | /E6:1.5 C6:.5 /G5:1 F#5:1"""
s = Song("Nobody Moves the Anvil", 76, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-7), "fz": track("Low Riff Guitar", 30, pan=-.55, mix=-1), "g2": track("Open Chords", 29, pan=.55, mix=-6), "so": track("Lead Guitar", 29, pan=.15, mix=-1), "cl": track("Clean Guitar", 27, pan=-.3, mix=-3),
    "or": track("Chapel Organ", 18, pan=.2, mix=-9), "bs": track("Bass", 33, mix=2), "dr": kit("Retro Rock Kit", 1, gm=8)}, swing=.1, seed=1968, by="In the spirit of Black Sabbath")
G2 = [("g2", "D.......D......." "D.......D.....u.")]; G3 = [("g2", "D.....D.D....u.." "D..D....D.D...u.")]; CB = "0:4:R 6:2:R 8:4:5 12:2:3 14:2:A || 0:3:R 4:2:R 6:2:5 8:4:O 12:2:5 14:2:A || 0:6:R 6:2:R 8:2:R 10:2:3 12:4:5"
s.sec("Hammer", "F#m | F#m | F#m | F#m", drums=D0, lead=heavy(R3, 84, False), hold=[("or", 2, 42, 58, 56)], vel=.84)
s.sec("Riff", "F#m | F#m | F#m | F#m", drums=D2, fill=FILL, lead=heavy(" | ".join([F3, F4, F1, F2]), 94), strum=[("g2", "D..............." "........D.......")], vel=1.0, crash=True)
s.sec("Verse 1", VC, drums=D1, lead=heavy(R1, 74) + [("ld", V1)], vel=.86, words="""They built the house around the anvil
It was here before the door
Six strong men had tried to shift it
Then they sent for seven more""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, lead=heavy(R2, 78) + [("ld", V2)], strum=[("g2", "D..............." "................")], vel=.92, words="""The river came up through the kitchen
Took the table and the bed
Took the stove and took the staircase
It never even turned its head""")
HOOK = "Nobody moves the anvil\nBring a chain, bring a mule\nNobody moves the anvil\nIt's got time to watch a fool"
CH = dict(fill=FILL, bass=CB, harm=("bv", 82), crash=True)
s.sec("Chorus 1", CC, drums=D2, strum=G2 + [("fz", "D.....D.D......." "D.....D.D...mmm.")], lead=("ld", C1), hold=[("or", 3, 54, 71, 70)], vel=1.03, words=HOOK, **CH)
s.tempo.append((s.t, 116))
QR = " | ".join([Q1, Q2, Q3, Q4, Q1, Q2, Q5, Q6]); QS = " | ".join([Q2, Q1, Q4, Q3, Q1, Q1, Q5, Q6])
s.sec("Faster", "F#m | F#m | Em | Em | F#m | F#m | G | C", 2, drums=GAL, fill=FILL, lead=heavy(QR + " | " + QS, 90) + [("so", SOLO, 0, 94, False)], strum=[("g2", "................" "................" "D..............." "................")], vel=1.05, crash=True)
s.tempo.append((s.t, 72))
s.sec("Verse 3", QC, pick=[("cl", "R . 3 . 2 . 1 . || R . 2 . 3 . 2 1 || R . 3 2 1 . 2 .", 2)], bass="0:15:R", hold=[("or", 3, 54, 69, 56)], drums=D0, fill=FILL, lead=("ld", V3), vel=.76, words="""We put the old man in the churchyard
Every neighbour wore his black
A boy went home and hit the anvil
And the valley hit it back""")
s.tempo.append((s.t, 77))
s.sec("Chorus 2", CC, 2, drums=D3, strum=G3 + [("fz", "D.....D.D....mm." "D.....D.D...mmm.")], lead=[("so", " | ".join(["r:4", "r:3 /B5:1", "r:4", "r:1 /C#6:1 A5:1 F#5:1"] * 2 + ["r:4", "r:3 /E6:1", "r:4", "r:1 /A5:1 /C#6:1 E6:1", "r:4", "r:3 /G#5:1", "r:4", "r:1 /C#6:1 C6:1 A5:1"]), 0, 80, False), ("ld", C2 + " | " + C3)], hold=[("or", 4, 54, 73, 76)], vel=1.09, words=HOOK + """
Nobody moves the anvil
All the walls have gone to grass
Nobody moves the anvil
It just sits and lets you pass""", **CH)
s.tempo.append((s.t, 66))
s.sec("Still there", "F#m | F#m | F#m | F#m", drums={"T": D0["T"], "K": "x.......x......." "x.......x......." "x.......x......." "x...............", "S": "....X.......X..." "....X.......X..." "....X.......X..." "................", "C": "x..............." "................"}, lead=heavy(" | ".join([F1, F2, F3, "C4:2 F#3:2"]), 96), strum=[("g2", "D..............." "................")], vel=1.0)
s.end("F#m", ("g2", "or"), 6)
s.own_drums = True; s.drums_over = 0; s.space = 1.0; s.feel = "rock"; s.ride = {"Verse 1": -1, "Verse 3": -1, "Chorus 2": 1}
s.tag = "singing, plain high nasal voice, heavy doom rock, ominous"; s.wet = .16
