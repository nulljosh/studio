from band import Song, track, kit
# A stolen traffic cone lives in the bathroom of a shared house, and there's a hole down the road without one. Two guitars tuned by somebody who left early, a singer who reads it out like a notice on a fridge, and a long middle where the song falls down the hole.
D1 = {"K": "x.....xx..x....." "x..x..x.x.x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x..x..x.x..x...." "x..x..x...x.x...", "S": "....X..g....X..g" "....X.......X.g.", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
D3 = {"K": "x..x..x.x..x..x." "x..x..x.x.x.x...", "S": "....X..g....X.X." "....X..g..g.X.XX", "O": "x...x...x...x...", "C": "x..............." "................" "................" "........x......."}
TOM = {"3": "x...x...x...x..." "x...x...x.x.x...", "2": "......x........." "..........x...x.", "K": "x.......x......."}
CRASH = {"K": "x.x.x.x.x.x.x.x." "x.x.x.x.x.xxx.xx", "S": "x.x.X.x.x.x.X.x." "x.x.X.x.x.xxX.XX", "C": "x...x...x...x..." "x.......x.......", "D": "..x.......x....."}
FILL = {"K": "x...x...x...x...", "S": "X.x.X.x.XXxXXXXX", "2": "........x.x....."}
VC, CC, QC = "Dadd9 | Dadd9 | Gmaj7 | Gmaj7 | Dadd9 | Dadd9 | Bbmaj7 | A7sus4", "G | Bm | F#m | A | G | Bm | C | A", "Dadd9 | F#m11 | Gmaj7 | Gmaj7 | Dadd9 | F#m11 | Bbmaj7 | A7sus4"
V1 = """r:.5 A4:.5 A4:.5 A4:.5 F#4:.5 A4:.5 A4:.5 F#4:.5 | E4:1 D4:1 r:2 | r:1 B4:.5 B4:.5 D5:1 B4:.5 A4:.5 | G4:1 B4:2 r:1 | A4:.5 A4:.5 A4:1 F#4:.5 A4:.5 D5:.5 A4:.5 | F#4:1 E4:1 r:2 | r:.5 A4:.5 D5:.5 D5:.5 F5:.5 D5:.5 A4:1 | E4:3 r:1"""
V2 = """r:1 F#4:.5 F#4:.5 A4:1 D5:.5 A4:.5 | F#4:1 D4:1 r:2 | r:.5 G4:.5 B4:.5 B4:.5 D5:1 B4:.5 A4:.5 | B4:2 r:2 | r:.5 A4:.5 D5:.5 D5:.5 E5:1 D5:1 | A4:1 F#4:1 r:2 | r:1 A4:.5 A4:.5 D5:1 D5:.5 Bb4:.5 | A4:3 r:1"""
V3 = """r:.5 D5:.5 F#5:1 D5:.5 A4:.5 D5:.5 A4:.5 | F#4:1 A4:1 r:2 | B4:.5 B4:.5 D5:1 B4:.5 G4:.5 B4:1 | G4:3 r:1 | r:.5 A4:.5 A4:.5 D5:.5 E5:.5 D5:.5 A4:1 | F#5:1 D5:1 r:2 | D5:.5 D5:.5 F5:1 D5:.5 Bb4:.5 A4:1 | A4:3 r:1"""
V4 = """D4:.5 F#4:.5 A4:1 A4:.5 F#4:.5 A4:1 | C#5:1 A4:1 r:2 | B4:.5 B4:.5 D5:1 B4:.5 A4:.5 B4:1 | G4:3 r:1 | F#4:.5 A4:.5 D5:1 D5:.5 A4:.5 F#4:1 | A4:1 C#5:1 r:2 | r:.5 D5:.5 F5:1 D5:.5 D5:.5 Bb4:.5 A4:.5 | E4:3 r:1"""
C1 = """D5:.5 D5:.5 G5:3 | F#5:2 r:2 | A5:.5 A5:.5 F#5:1.5 C#5:.5 A4:.5 C#5:.5 | E5:2 C#5:1 r:1 | D5:.5 D5:.5 B5:3 | F#5:2 r:2 | G5:.5 G5:.5 E5:1 C5:.5 E5:.5 G5:1 | A5:2 E5:1 r:1"""
C2 = """G5:.5 G5:.5 B5:3 | D6:2 r:2 | C#6:.5 C#6:.5 A5:1.5 F#5:.5 C#5:.5 F#5:.5 | A5:2 E5:1 r:1 | D5:.5 G5:.5 D6:3 | B5:2 r:2 | E5:.5 G5:.5 C6:1 G5:.5 E5:.5 C5:1 | E5:2 C#5:1 r:1"""
J = " | ".join
# the second guitar: bright open strings with one that is a half step wrong
d1, d2, d3 = "A5:.5 D5:.5 E5:.5 D5:.5 A5:.5 D5:.5 Eb5:.5 D5:.5", "F#5:.5 A5:.5 D5:.5 A5:.5 G5:.5 A5:.5 D5:1", "r:.5 D6:.5 A5:.5 Eb6:.5 D6:.5 A5:.5 E5:.5 A5:.5"
g1, g2 = "B5:.5 D5:.5 F#5:.5 D5:.5 B5:.5 C6:.5 B5:.5 D5:.5", "r:.5 D5:.5 G5:.5 B5:.5 F#5:.5 G5:.5 D5:1"
b1, a1 = "A5:.5 F5:.5 D5:.5 F5:.5 Bb5:.5 A5:.5 F5:.5 D5:.5", "A5:.5 E5:.5 D5:.5 E5:.5 G5:.5 G#5:.5 A5:1"
CH1, CH2 = J([d1, d2, g1, g2, d3, d1, b1, a1]), J([d3, "r:2 A5:.5 Eb5:.5 D5:1", "r:4", g1, d2, "r:2 E5:.5 D5:.5 A4:1", b1, "r:2 G#5:.5 A5:.5 E5:1"])
HOLE = J(["/D5:4", "/Eb5:2 /D5:2", "/A5:4", "/G#5:3 r:1", "/D6:4", "/C#6:2 /D6:2", "/A5:1 /Bb5:1 /A5:2", "/G#5:4"])
NOI = J(["/D6:2 /Eb6:2", "/D6:.5 D6:.5 /Eb6:.5 Eb6:.5 /F6:2", "A5:.25 Bb5:.25 A5:.25 Bb5:.25 A5:.25 Bb5:.25 A5:.25 Bb5:.25 /D6:2", "/G#5:1 /A5:1 /G#5:1 /A5:1", "/F#6:4", "/E6:.5 /Eb6:.5 /D6:.5 /C#6:.5 /C6:.5 /B5:.5 /Bb5:.5 /A5:.5", "D5:.25 D6:.25 D5:.25 D6:.25 Eb5:.25 Eb6:.25 Eb5:.25 Eb6:.25 D5:.25 D6:.25 D5:.25 D6:.25 /A5:1", "/C#6:3 r:1",
         "/G6:2 /F#6:2", "/D6:1 /A5:1 /D6:1 /G#5:1", "/B5:.5 B5:.5 B5:.5 C6:.5 /B5:2", "/D5:4", "A5:.5 G#5:.5 A5:.5 D6:.5 A5:.5 G#5:.5 A5:.5 Eb6:.5", "/D6:1.5 /Eb6:1.5 /D6:1", "/A6:2 /G6:1 /F6:1", "/E6:2 /C#6:2"])
s = Song("Put the Cone Back", 138, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Housemates", 53, pan=.3, mix=-6), "g1": track("Guitar in Its Own Tuning", 29, pan=-.55, mix=-2), "g2": track("Chiming Guitar", 27, pan=.5, mix=-4), "fz": track("Guitar with a Screwdriver", 30, pan=.15, mix=-4),
    "or": track("Fridge Hum", 90, mix=-13), "bs": track("Bass", 33, mix=2), "dr": kit("Garage Kit", 0, gm=8)}, swing=.02, seed=1988, by="In the spirit of Sonic Youth")
B1 = "0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:5 || 0:2:R 2:2:R 4:2:5 6:2:R 8:2:R 10:2:O 12:2:5 14:2:A"
B2 = "0:2:R 2:2:R 4:2:O 6:2:R 8:2:5 10:2:R 12:2:O 14:2:5 || 0:2:R 2:2:R 4:2:R 6:2:3 8:2:5 10:2:5 12:2:3 14:2:A"
S1 = [("g1", "D..uD.u.D..uD.uu" "D..uD.u.D.uuD.u.")]; S2 = [("g1", "D.uuD.uuD.uuD.uu" "D.uuDuDuD.uuDuuu")]; S3 = [("g1", "DuDuDuDuDuDuDuDu" "D.DuDuDuD.DuDuDu"), ("g2", "D...D...D...D.u.")]
s.sec("Somebody tunes up", "Dadd9 | Dadd9 | Gmaj7 | Gmaj7 | Dadd9 | Dadd9 | Bbmaj7 | A7sus4", lead=("g2", CH1, 0, 72, False), hold=[("or", 3, 50, 69, 54)], drums={"H": "................" * 4 + "x.x.x.x.x.x.x.x." * 4, "K": "................" * 4 + "x...x...x...x..." * 4}, vel=.76)
s.sec("Intro", "Dadd9 | Dadd9 | Gmaj7 | Gmaj7 | Dadd9 | Dadd9 | Bbmaj7 | A7sus4", drums=D2, fill=FILL, bass=B1, strum=S2, lead=("g2", J([d3, d1, g2, g1, d2, d3, b1, a1]), 0, 86, False), vel=.98, crash=True)
s.sec("Verse 1", VC, drums=D1, bass=B1, strum=S1, lead=[("g2", CH2, 0, 60, False), ("ld", V1)], vel=.84, words="""There's a traffic cone in the bathroom
It's been with us since the spring
Nobody remembers who took it
No one remembers a thing""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B2, strum=S1, lead=[("g2", CH1, 0, 62, False), ("ld", V2)], vel=.87, words="""We put a towel on it
We put a hat on it once
It's been to four house parties
It paid no rent for months""")
CH = dict(fill=FILL, strum=S3, harm=("bv", 84), crash=True)
HOOK = "Put the cone back\nPut the cone back where you found it\nPut the cone back\nThere's a hole with no cone round it"
s.sec("Chorus 1", CC, drums=D3, bass=B2, lead=("ld", C1), vel=1.03, words=HOOK, **CH)
s.sec("Verse 3", VC, drums=D2, fill=FILL, bass=B1, strum=S2, lead=[("g2", J([d2, "r:4", g1, "r:4", d1, "r:4", b1, "r:4"]), 0, 64, False), ("ld", V3)], vel=.88, words="""A man came by from the city
He was looking for the hole
It had eaten half a hatchback
And a mailbox and a pole""")
s.sec("Chorus 2", CC, drums=D3, bass=B1, lead=[("fz", J(["r:4", "r:2 /D6:2", "r:4", "r:3 /C#6:1", "r:4", "r:2 /F#6:2", "r:4", "/E6:4"]), 0, 66, False), ("ld", C2)], vel=1.06, words=HOOK, **CH)
s.sec("The hole", "Dadd9 | Dadd9 | Dadd9 | Dadd9 | Dadd9 | Dadd9 | Bbmaj7 | A7sus4", drums=TOM, bass="0:15:R || 0:8:R 8:7:5", hold=[("or", 3, 50, 69, 70)], lead=[("g2", J([d1, "r:4", d2, "r:4", d3, "r:4", b1, a1]), 0, 58, False), ("fz", HOLE, 0, 62, False)], vel=.78, words="(spoken) Hello? Hello? It goes down a long way")
s.sec("All the way down", "Dadd9 | Dadd9 | Gmaj7 | Gmaj7 | Dadd9 | Dadd9 | Bbmaj7 | A7sus4", 2, drums=CRASH, fill=FILL, bass="0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R || 0:2:R 2:2:R 4:2:R 6:2:R 8:2:O 10:2:O 12:2:5 14:2:A", strum=[("g1", "DuDuDuDuDuDuDuDu" "DuDuDuDuDuDuDDDD"), ("g2", "D.uuD.uuD.uuD.uu" "DuDuD.uuDuDuD.uu")], lead=("fz", NOI, 0, 90, False), vel=1.07, crash=True)
s.sec("Verse 4", QC, bass="0:15:R", drums={"H": "x...x...x...x...", "K": "x..............."}, fill=FILL, lead=[("g2", CH1.replace("Eb5", "E5"), 0, 58, False), ("ld", V4)], hold=[("or", 3, 50, 69, 56)], vel=.74, words="""So we walked it down at midnight
Like a cousin to the train
And we stood it by the hole there
It looked shorter in the rain""")
s.sec("Chorus 3", CC, 2, drums=D3, bass=B2, lead=[("fz", J(["r:4"] * 8 + ["r:4", "r:2 /D6:1 /B5:1", "r:4", "r:3 /A5:1", "r:4", "r:2 /F#6:1 /D6:1", "r:4", "/A5:2 /E6:2"]), 0, 70, False), ("ld", C1 + " | " + C2)], vel=1.1, words=HOOK + """
Now the cone's back
Now the cone's back where we found it
Now the cone's back
There are four more cones around it""", **CH)
s.sec("Walking home", "Dadd9 | Dadd9 | Gmaj7 | Gmaj7 | Dadd9 | Dadd9", drums=D1, bass=B1, strum=S1, lead=("g2", J([d2, d1, g2, g1, d3, "A5:1 D5:1 E5:2"]), 0, 70, False), vel=.8)
s.end("Dadd9", ("g1", "g2"), 8)
s.own_drums = True; s.drums_over = -1; s.space = .8; s.feel = "rock"; s.ride = {"Verse 1": -1, "Verse 4": -1, "All the way down": 1}
s.tag = "singing, deadpan, half spoken, cool, noisy guitars"; s.wet = .1
