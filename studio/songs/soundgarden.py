from band import Song, track, kit
# Dad bolted a satellite dish to the chimney and it came down in the roses. Now it holds rain and birds. Seven beats to the line all the way through, a riff that keeps falling over its own feet, and a tune that climbs until it runs out of ladder.
D1 = {"K": "x.....x.x....." "..x.x.....x...", "S": "....X.......X." "......X.....X.", "H": "x.x.x.x.x.x.x."}
D2 = {"K": "x..x..x.x..x.." "..x.x...x.x...", "S": "....X..g....X." "......X...g.X.", "O": "x...x...x...x." "..x...x...x...", "C": "x............." ".............."}
D3 = {"K": "x..x..x.x..x.." "x.x.x...x.x..x" "x..x..x.x..x.." "x.x.x..x..x.xx", "S": "....X..g....X." "......X..g..X." "....X..g....X." "......X.....XX", "R": "x.x.x.x.x.x.x.", "C": "x............." ".............." "x............." ".............."}
TOM = {"3": "x..x..x...x..." "..x..x....x.x.", "2": "........x....." "......x.......", "S": "............x." "............x.", "K": "x.......x....." "..x.......x..."}
FILL = {"K": "x...x...x...x.", "S": "XX..X.XX......", "1": "..xx..........", "2": "........XxX...", "3": "...........XXX"}
E1, E2, E3, E4 = "E3:.5 E3:.5 G3:.5 A3:.5 r:.5 Bb3:.5 A3:.5", "E3:.5 D4:.5 B3:.5 G3:.5 F#3:.5 G3:.5 F3:.5", "E3:1 B3:.5 Bb3:.5 A3:.5 G3:.5 E3:.5", "r:.5 E3:.5 G3:.5 E3:.5 C4:.5 B3:.5 Bb3:.5"
E5, E6 = "E3:.5 E3:.5 r:.5 D4:.5 E4:.5 D4:.5 B3:.5", "Bb3:.5 A3:.5 G3:.5 E3:1 r:.5 F3:.5"
GG, AA, CC, BB = "G3:1 D4:.5 C4:.5 Bb3:.5 G3:.5 F3:.5", "A3:1 E4:.5 D4:.5 C4:.5 A3:.5 G3:.5", "C4:1 G3:.5 C4:.5 E4:.5 D4:.5 C4:.5", "B3:1 F#3:.5 B3:.5 C4:.5 B3:.5 A3:.5"
G2, A2 = "G3:.5 G3:.5 r:.5 B3:.5 D4:.5 B3:.5 G3:.5", "A3:.5 A3:.5 r:.5 C#4:.5 E4:.5 C4:.5 A3:.5"
J = " | ".join
def low(r, v=88, bass=True): return [("fz", r, -12, v, False), ("fz", r, -5, v - 10, False)] + ([("bs", r, -24, v + 2, False)] if bass else [])
VC, QC, RC = "Em | Em | G | A | Em | Em | C | B", "Em | C | G | A | Em | C | Am | B", "C | G | D | A | C | G | F | B"
V1 = """E4:.5 G4:.5 B4:.5 A4:.5 B4:.5 G4:.5 E4:.5 | G4:1 E4:1.5 r:1 | r:1 D4:.5 G4:1 G4:.5 B4:.5 | C#5:.5 A4:2 r:1 | B4:.5 B4:.5 E5:1 D5:.5 B4:1 | G4:1 E4:1.5 r:1 | r:.5 C5:.5 C5:.5 E5:1 C5:.5 G4:.5 | B4:.5 F#4:2 r:1"""
V2 = """E5:.5 E5:.5 G5:1 E5:.5 D5:.5 B4:.5 | E5:1 B4:1.5 r:1 | r:.5 B4:.5 D5:1 B4:.5 G4:1 | C#5:1 A4:1.5 r:1 | r:.5 B4:.5 E5:.5 E5:.5 G5:.5 E5:.5 D5:.5 | B4:1 G4:1.5 r:1 | E5:.5 D5:.5 C5:1 G4:.5 C5:.5 D5:.5 | B4:2.5 r:1"""
V3 = """r:.5 B4:.5 E5:.5 D5:.5 E5:.5 B4:.5 G4:.5 | B4:1 E4:1.5 r:1 | r:.5 G4:.5 B4:1 B4:.5 D5:.5 B4:.5 | A4:2.5 r:1 | G5:.5 G5:.5 E5:.5 D5:.5 B4:.5 D5:.5 E5:.5 | E5:1 B4:1.5 r:1 | E5:.5 E5:.5 G5:1 E5:.5 D5:.5 C5:.5 | D#5:2.5 r:1"""
V4 = """E4:.5 E4:.5 G4:1 B4:.5 A4:.5 G4:.5 | C5:1 E4:1.5 r:1 | G4:.5 A4:.5 B4:1 D5:.5 B4:.5 G4:.5 | E4:2.5 r:1 | E4:.5 G4:.5 B4:.5 B4:.5 E5:.5 D5:.5 B4:.5 | C5:1 G4:1.5 r:1 | C5:.5 C5:.5 E5:1 C5:.5 A4:1 | B4:1 F#4:1.5 r:1"""
C1 = """G5:2 E5:1 C5:.5 | D5:2.5 r:1 | A5:2 F#5:1 D5:.5 | E5:2.5 r:1 | G5:.5 G5:.5 C6:1 G5:.5 E5:1 | B5:1.5 G5:1 r:1 | A5:1 F5:.5 A5:.5 C6:1.5 | B5:2.5 r:1"""
C2 = """C6:2 G5:1 E5:.5 | B5:2.5 r:1 | D6:2 A5:1 F#5:.5 | C#6:2.5 r:1 | C6:.5 C6:.5 G5:1 E5:.5 G5:1 | D5:1.5 B4:1 r:1 | C5:1 F5:.5 A5:.5 C6:1.5 | F#5:2.5 r:1"""
S1 = """/B5:1.5 A5:.5 G5:.5 E5:1 | r:.5 /Bb5:.5 A5:.5 G5:.5 /E5:1.5 | /D6:1 B5:.5 G5:.5 D5:.5 G5:1 | /C#6:1.5 E6:.5 C#6:.5 A5:1 | G5:.25 A5:.25 B5:.25 G5:.25 A5:.25 B5:.25 D6:.25 B5:.25 /E6:1.5 | /D6:.5 B5:.5 /A5:.5 G5:.5 E5:1.5 | /C6:1 /E6:1 C6:.5 G5:1 | /D#6:1.5 B5:.5 F#5:.5 B5:1 |
 E5:.5 /G5:.5 E5:.5 /A5:.5 E5:.5 /Bb5:.5 E5:.5 | /B5:.5 E5:.5 /D6:.5 E5:.5 /E6:1.5 | D6:.25 B5:.25 G5:.25 D5:.25 G5:.25 B5:.25 D6:.25 B5:.25 /G6:1.5 | /E6:.5 C#6:.5 A5:.5 E5:.5 A5:1.5 | /G5:.5 G5:.5 /Bb5:.5 A5:.5 G5:.5 E5:1 | r:.5 /E6:1 D6:.5 B5:.5 G5:1 | C6:.25 G5:.25 E5:.25 G5:.25 C6:.25 E6:.25 C6:.25 G5:.25 /E6:1.5 | /F#6:2 D#6:.5 B5:1"""
AN = J(["r:3.5", "r:2 /E5:.5 /G5:1", "r:3.5", "r:2 /E5:.5 /C#5:1", "r:3.5", "r:1.5 /Bb5:.5 A5:.5 G5:1", "r:3.5", "r:2 /D#5:.5 /F#5:1"])
AN2 = J(["r:3.5", "r:2.5 /D6:1", "r:3.5", "r:2.5 /E6:1", "r:3.5", "r:2.5 /G5:1", "r:3.5", "r:2.5 /D#6:1"])
s = Song("Dish Full of Rain", 114, {
    "ld": track("The Tune", 54, mix=1), "bv": track("Second Voice", 53, pan=.3, mix=-6), "cl": track("Wet Guitar", 27, pan=-.35, mix=-3), "fz": track("Low Guitar", 30, pan=-.6, mix=-1), "g2": track("Open Guitar", 29, pan=.6, mix=-4), "so": track("Lead Guitar", 30, pan=.15, mix=-2),
    "or": track("Leslie", 16, pan=.25, mix=-10), "bs": track("Bass", 34, mix=2), "dr": kit("Garage Kit", 1, gm=16)}, swing=.04, meter=3.5, seed=1994, by="In the spirit of Soundgarden")
PK = [("cl", "R 3 2 1 2 3 2 || R 2 3 1 2 1 3 || R 3 1 2 3 2 1 || R 2 1 3 2 3 2", 0)]; BIG = [("g2", "D..D..D.D..uD." "D.uuD...D.D.uu"), ("fz", "D.....D.D....." "D...D...D.D...")]
CB = "0:4:R 4:2:R 6:2:5 8:4:R 12:2:3 || 0:2:R 2:2:R 4:4:5 8:2:O 10:2:R 12:2:A || 0:4:R 4:2:O 6:2:R 8:4:5 12:2:R || 0:2:R 2:2:3 4:4:R 8:2:5 10:2:3 12:2:A"
s.sec("Clear sky", QC, pick=PK, lead=("so", "r:3.5 | r:1.5 /G5:1 E5:1 | r:3.5 | r:1.5 /A5:1 /E5:1 | r:3.5 | r:1.5 /C6:1 G5:1 | r:3.5 | /B4:3.5", 0, 58, False), vel=.72)
s.sec("Riff", "Em | Em | Em | Em | Em | Em | Em | Em", drums=D2, fill=FILL, lead=low(J([E1, E2, E3, E4, E1, E6, E5, E2]), 92), strum=[("g2", ".............." "............D." "D............." "..............")], vel=1.03, crash=True)
s.sec("Verse 1", VC, drums=D1, lead=low(J([E1, E2, GG, AA, E3, E4, CC, BB]), 72) + [("ld", V1)], vel=.86, words="""Dad bolted a dish to the chimney
He aimed it at a star
We got nine kinds of weather
And a man who sold a car""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, lead=low(J([E5, E6, G2, A2, E1, E4, CC, BB]), 76) + [("so", AN, 0, 62, False), ("ld", V2)], vel=.91, words="""Then he went up with a spanner
To bring in one more show
The dish came down in the roses
And it didn't want to go""")
HOOK = "Dish full of rain\nDish full of sky\nEvery bird in the county\nComes down when it's dry"
CH = dict(fill=FILL, bass=CB, strum=BIG, harm=("bv", 84), crash=True)
s.sec("Chorus 1", RC, drums=D2, lead=("ld", C1), hold=[("or", 3, 55, 72, 70)], vel=1.04, words=HOOK, **CH)
s.sec("Riff again", "Em | Em | Em | Em", drums=D3, fill=FILL, lead=low(J([E3, E2, E5, E4]), 92) + [("so", "r:3.5 | r:1.5 /B5:1 /Bb5:1 | r:3.5 | r:1.5 /G5:.5 A5:.5 /E5:1", 0, 74, False)], vel=1.02, crash=True)
s.sec("Verse 3", VC, drums=D1, fill=FILL, lead=low(J([E3, E6, G2, AA, E5, E2, CC, BB]), 76) + [("so", AN2, 0, 60, False), ("ld", V3)], vel=.9, words="""He moved away for the winter
He left us every screw
It's been on its back in the long grass
Catching whatever came through""")
s.sec("Chorus 2", RC, drums=D3, lead=("ld", C2), hold=[("or", 3, 55, 72, 74)], vel=1.07, words=HOOK, **CH)
s.sec("Guitar", "Em | Em | G | A | Em | Em | C | B", 2, drums=D3, fill=FILL, lead=low(J([E1, E4, GG, AA, E5, E6, CC, BB, E3, E2, G2, A2, E1, E6, CC, BB]), 84) + [("so", S1, 0, 92, False)], hold=[("or", 3, 55, 72, 62)], vel=1.05, crash=True)
s.sec("Verse 4", QC, pick=PK, drums=TOM, fill=FILL, bass="0:13:R", hold=[("or", 3, 55, 71, 50)], lead=("ld", V4), vel=.75, words="""There's a robin in the middle
Where the signal used to be
I've pulled a chair up to the window
It's the best thing on TV""")
s.sec("Chorus 3", RC, 2, drums=D3, lead=[("so", J([AN2.replace("D6:1", "D5:1").replace("E6:1", "A5:1"), J(["r:3.5", "r:2 /B5:.5 /D6:1", "r:3.5", "r:2 /A5:.5 /C#6:1", "r:3.5", "r:2 /D6:.5 /B5:1", "/A5:1.5 /C6:2", "/D#6:3.5"])]), 0, 76, False), ("ld", C1 + " | " + C2)], hold=[("or", 4, 55, 74, 80)], vel=1.11, words=HOOK + "\n" + HOOK, **CH)
s.sec("Riff, sinking", "Em | Em | Em | Em | Em | Em", drums=D2, lead=low(J([E1, E2, E5, E6, E3, "E3:.5 G3:.5 F3:.5 E3:2"]), 92), strum=[("g2", "D............." "..............")], vel=1.0, crash=True)
s.end("Em", ("cl", "g2"), 7)
s.own_drums = True; s.drums_over = 0; s.space = 1.0; s.feel = "rock"; s.ride = {"Verse 1": -1, "Verse 4": -1, "Chorus 3": 1}
s.tag = "singing, huge wailing high voice, heavy, odd time, psychedelic"; s.wet = .16
