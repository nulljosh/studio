from band import Song, track, kit
# Somebody sticks a lost glove on the mill railing. The tune is all in the high bass; the voice stays low and flat until the end, when there are two.
D1 = {"K": "x.......x..x...." "x.......x.......", "S": "....x.......x...", "H": "xxxxxxxxxxxxxxxx" "xxxxxxxxxx.xxxxx"}
D2 = {"K": "x...x...x...x..." "x...x...x.x.x...", "S": "....X..x....X..." "....X.......X.x.", "H": "xxxxxxxxxxxxxxxx", "2": "................" "..........x....." "................" "......x...x....."}
D3 = {"K": "x...x...x...x...", "S": "....X..x....X..x" "....X..x..x.X.x.", "O": "..x...x...x...x.", "T": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
TOM = {"3": "x..x..x.x..x..x." "x..x..x.x.x.x...", "2": "......x.......x." "......x.....x.x.", "K": "x.......x......."}
FILL = {"K": "x...x...x...x...", "S": "....X..x....XxXX", "2": "........xx......", "3": "..........xx...."}
VC, CC, MC = "Am | Am | F | G | Am | Am | F | Em", "F | G | Am | Am | F | G | Dm | Em", "Am | F | C | G | Am | F | Dm | Em"
V1 = """r:.5 A3:.5 C4:1 C4:.5 A3:.5 C4:1 | E4:1 C4:1 r:2 | r:.5 A3:.5 C4:1 F4:.5 C4:.5 A3:1 | B3:2 r:2 | r:.5 E4:.5 E4:.5 D4:.5 E4:.5 D4:.5 C4:1 | A3:.5 C4:1.5 r:2 | r:.5 C4:.5 F4:1 C4:.5 D4:.5 C4:1 | B3:2 r:2"""
V2 = """r:.5 C4:.5 E4:1 E4:.5 E4:.5 C4:.5 D4:.5 | E4:1 A3:1 r:2 | r:.5 C4:.5 C4:1 A3:.5 C4:.5 F4:1 | D4:2 r:2 | r:.5 C4:.5 C4:1 A3:.5 C4:.5 E4:1 | A4:1 E4:1 r:2 | r:.5 F4:.5 F4:1 A4:.5 G4:.5 F4:1 | E4:2 r:2"""
V3 = """r:.5 A3:.5 E4:.5 E4:.5 E4:.5 G4:.5 E4:1 | C4:.5 A3:1.5 r:2 | r:.5 F4:.5 A4:1 F4:.5 C4:.5 A3:1 | G4:2 r:2 | r:.5 E4:.5 A4:.5 A4:.5 C5:.5 B4:.5 A4:1 | G4:.5 E4:1.5 r:2 | r:.5 C4:.5 A4:1 F4:.5 G4:.5 A4:1 | G4:2 r:2"""
V4 = """r:.5 C4:.5 A3:1 r:.5 A3:.5 C4:.5 A3:.5 | E4:.5 E4:1.5 r:2 | r:.5 C4:.5 F4:1 r:.5 F4:.5 C4:.5 D4:.5 | B3:2 r:2 | r:.5 A3:.5 C4:1 C4:.5 A3:.5 C4:1 | E4:1 C4:1 r:2 | r:.5 C4:.5 F4:1 A4:1 F4:1 | E4:3 r:1"""
H = "r:1 C4:1 F4:2 | r:1 D4:1 G4:2 | r:.5 G4:.5 A4:1 C5:.5 B4:.5 A4:1 | E4:3 r:1 | r:1 C4:1 F4:2"
C1 = H + " | r:1 G4:1 B4:2 | r:.5 F4:.5 A4:1 A4:.5 G4:.5 F4:1 | E4:3 r:1"
C2 = H + " | r:1 D4:1 B4:2 | r:.5 A4:.5 D5:1 C5:.5 A4:.5 F4:1 | G4:3 r:1"
C3 = "r:1 F4:1 C5:2 | r:1 G4:1 D5:2 | r:.5 C5:.5 E5:1 D5:.5 C5:.5 A4:1 | C5:3 r:1 | r:1 A4:1 C5:2 | r:1 B4:1 D5:2 | r:.5 D5:.5 F5:1 D5:.5 E5:.5 D5:1 | B4:3 r:1"
HB = """A3:.5 A3:.5 C4:.5 A3:.5 E4:1 D4:.5 C4:.5 | A3:.5 A3:.5 C4:.5 D4:.5 E4:1 G4:1 | F4:.5 F4:.5 E4:.5 C4:.5 A3:1 C4:1 | D4:.5 D4:.5 B3:.5 D4:.5 G3:1 B3:1 | A3:.5 E4:.5 E4:.5 D4:.5 C4:.5 D4:.5 E4:1 | A4:1 G4:.5 E4:.5 C4:.5 D4:.5 A3:1 | C4:.5 C4:.5 A3:.5 C4:.5 F4:1 E4:.5 C4:.5 | B3:.5 B3:.5 G3:.5 B3:.5 E4:2"""
HC = """F4:.5 A4:.5 C5:1 A4:.5 G4:.5 F4:1 | G4:.5 B4:.5 D5:1 B4:.5 A4:.5 G4:1 | E4:.5 A4:.5 C5:1 B4:.5 A4:.5 E4:1 | A4:.5 G4:.5 E4:.5 D4:.5 C4:.5 D4:.5 E4:1 | C4:.5 F4:.5 A4:1 G4:.5 F4:.5 C4:1 | D4:.5 G4:.5 B4:1 A4:.5 G4:.5 D4:1 | F4:.5 E4:.5 D4:.5 F4:.5 A4:1 F4:1 | G4:.5 E4:.5 B3:.5 E4:.5 G4:2"""
HD = """E4:1 A4:.5 G4:.5 E4:.5 D4:.5 C4:1 | A3:.5 C4:.5 F4:.5 G4:.5 A4:1 F4:1 | E4:.5 G4:.5 C5:1 B4:.5 G4:.5 E4:1 | D4:.5 G4:.5 B4:.5 D5:.5 B4:1 G4:1 | C5:1 B4:.5 A4:.5 E4:.5 G4:.5 A4:1 | F4:.5 A4:.5 C5:.5 A4:.5 F4:.5 E4:.5 C4:1 | D4:.5 F4:.5 A4:.5 D5:.5 C5:.5 A4:.5 F4:1 | E4:.5 G4:.5 B4:.5 G4:.5 E4:2"""
GT = """/E5:3 D5:1 | /C5:2 A4:2 | /G5:3 E5:1 | /D5:2 B4:2 | /A5:2 G5:1 E5:1 | /F5:3 C5:1 | /D5:1 F5:1 A5:2 | /G5:2 B4:2"""
SY = "C5:4 | D5:4 | E5:4 | E5:2 D5:1 C5:1 | A4:4 | B4:4 | D5:4 | E5:3.5 r:.5"
SY2 = "A5:4 | B5:4 | C6:2 B5:1 A5:1 | E5:4 | F5:4 | G5:4 | A5:2 F5:2 | G5:3.5 r:.5"
s = Song("Glove on the Railing", 136, {
    "ld": track("The Tune", 54, mix=0), "hb": track("High Bass", 34, pan=.1, mix=1), "fz": track("Cold Guitar", 29, pan=-.4, mix=-4), "g1": track("Scratch Guitar", 30, pan=.55, mix=-7), "sy": track("Synth Strings", 50, pan=.15, mix=-5), "pd": track("Cold Pad", 89, mix=-13),
    "bs": track("Bass", 33, mix=1), "dr": kit("Retro Rock Kit", 1, gm=8)}, swing=0, seed=1979, by="In the spirit of Joy Division")
B1 = "0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R || 0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:A"; B0 = "0:8:R 8:7:R"
G1 = [("g1", "D...D.D.D...D.Du" "D...D.D.D.D.DuDu")]; G2 = [("g1", "DuDuDuDuDuDuDuDu" "D.DuDuD.DuDuDuDu")]
s.sec("High bass", VC, drums=TOM, fill=FILL, bass=B0, lead=("hb", HB, 0, 86, False), vel=.84)
s.sec("Verse 1", VC, drums=D1, bass=B1, lead=("ld", V1), hold=[("pd", 3, 52, 69, 56)], vel=.84, words="""A glove was on the railing
Outside the mill at six
Somebody stuck it on a spike
It waved at all the bricks""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B1, lead=[("hb", HB.replace("A3:.5 A3:.5 C4:.5 A3:.5 E4:1", "r:.5 A3:.5 C4:.5 A3:.5 E4:1").replace("A4:1 G4:.5 E4:.5", "r:1 G4:.5 E4:.5"), 0, 66, False), ("ld", V2)], vel=.87, words="""I passed it in the morning
I passed it in the rain
It pointed at the bus stop
And no one ever came""")
HOOK = "One hand, one hand\nNobody takes it down\nOne hand, one hand\nIt's pointing at the town"
CH = dict(fill=FILL, bass=B1, crash=True)
s.sec("Chorus 1", CC, drums=D2, strum=G1, lead=[("hb", HC, 0, 82, False), ("sy", SY, 0, 70, False), ("ld", C1)], vel=1.02, words=HOOK, **CH)
s.sec("Machine", MC, drums=D2, fill=FILL, bass=B1, strum=G1, lead=[("hb", HD, 0, 88, False), ("fz", GT, 0, 78, False)], vel=1.0)
s.sec("Verse 3", VC, drums=D1, fill=FILL, bass=B1, strum=[("g1", "D...............")], lead=[("sy", "r:4 | r:4 | r:4 | G4:4 | r:4 | r:4 | r:4 | B4:4", 0, 60, False), ("ld", V3)], vel=.9, words="""The shift came out at ten to five
They smoked, they didn't talk
A man reached up and set it straight
And went off on his walk""")
s.sec("Chorus 2", CC, drums=D2, strum=G2, lead=[("hb", HC.replace("C5:1 A4:.5 G4:.5 F4:1", "A4:1 C5:.5 A4:.5 G4:1").replace("A4:1 G4:.5 F4:.5 C4:1", "C5:1 A4:.5 F4:.5 E4:1"), 0, 84, False), ("sy", SY2, 0, 72, False), ("ld", C2)], vel=1.05, words=HOOK, **CH)
s.sec("Cold guitar", MC, drums=D3, fill=FILL, bass=B1, strum=G2, lead=[("hb", HB.replace("G4:1 | F4:.5 F4:.5 E4:.5 C4:.5 A3:1 C4:1", "C5:1 | E4:.5 E4:.5 G4:.5 E4:.5 C4:1 G4:1").replace("A3:.5 A3:.5 C4:.5 D4:.5 E4:1", "F4:.5 F4:.5 C4:.5 D4:.5 F4:1").replace("A4:1 G4:.5 E4:.5 C4:.5 D4:.5 A3:1 | C4:.5 C4:.5 A3:.5 C4:.5 F4:1 E4:.5 C4:.5", "A4:1 G4:.5 F4:.5 C4:.5 D4:.5 A3:1 | D4:.5 D4:.5 A3:.5 D4:.5 F4:1 E4:.5 D4:.5"), 0, 80, False), ("fz", "/A5:1.5 G5:.5 E5:1 A5:1 | /C6:2 A5:1 F5:1 | /G5:1.5 E5:.5 C5:1 G5:1 | /B5:2 D6:1 B5:1 | /E6:1.5 D6:.5 C6:1 A5:1 | /A5:.5 C6:.5 A5:.5 F5:.5 C5:2 | /F5:1 A5:1 D6:1 A5:1 | /B5:1 G5:1 E5:2", 0, 90, False)], vel=1.05, crash=True)
s.sec("Verse 4", VC, drums={"K": "x...............", "H": "x.x.x.x.x.x.x.x."}, fill=FILL, lead=[("hb", "A3:4 | A3:4 | F3:4 | G3:4 | A3:4 | E3:4 | F3:4 | E3:4", 0, 66, False), ("ld", V4)], hold=[("pd", 3, 52, 69, 70)], vel=.74, words="""It snowed the second week of March
I looked, the way I do
A glove was on the railing
This morning there were two""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, bass=B1, strum=G2, crash=True, lead=[("hb", HC + " | " + HC.replace("F4:.5 A4:.5 C5:1", "C5:.5 A4:.5 F4:1").replace("G4:.5 B4:.5 D5:1", "D5:.5 B4:.5 G4:1"), 0, 86, False), ("sy", SY + " | " + SY2, 0, 78, False), ("ld", C1 + " | " + C3)], vel=1.08, words="""Two hands, two hands
Nobody takes them down
Two hands, two hands
They're waving at the town
Two hands, two hands
Nobody takes them down
Two hands, two hands
The whole way through the town""")
s.sec("High bass, alone", "Am | Am | F | G", drums=TOM, lead=("hb", "A3:.5 A3:.5 C4:.5 A3:.5 E4:2 | A3:.5 C4:.5 D4:.5 E4:.5 G4:2 | F4:.5 F4:.5 E4:.5 C4:.5 A3:2 | D4:.5 B3:.5 G3:3", 0, 76, False), hold=[("pd", 3, 52, 69, 60)], vel=.74)
s.end("Am", ("g1",), 6)
s.own_drums = True; s.drums_over = 0; s.space = 1.1; s.ride = {"Verse 4": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, low baritone, flat, cold, post-punk"; s.wet = .22
