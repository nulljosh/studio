from band import Song, track, kit
G = {"K": "x.....x.x.......", "S": "....X.......X..g", "H": "x.o.x.o.x.o.x.o."}
G2 = {"K": "x.....x.x.x.....", "S": "....X.......X...", "R": "x.o.x.o.x.o.x.o.", "T": "....x.......x..."}
FILL = {"K": "x.....x.x.......", "S": "....X...x.x.XXXX", "H": "x.o.x.o.", "3": "..........x....."}
SOFT = {"K": "x.......x.......", "X": "............x...", "H": "o...o...o...o..."}
V = """B4:.5 B4:.5 B4:.5 D5:1 B4:.5 A4:.5 G4:.5 | A4:.5 A4:.5 B4:.5 A4:.5 F#4:1 D4:1 | r:.5 G4:.5 G4:.5 G4:.5 A4:.5 B4:.5 D5:.5 B4:.5 | A4:.5 G4:.5 E4:2 r:1 |
 r:.5 B4:.25 B4:.25 B4:.5 B4:.5 D5:1 B4:.5 A4:.5 | A4:.5 A4:.5 D5:.5 B4:.5 A4:.5 F#4:.5 D4:1 | r:.5 E4:.5 G4:.5 A4:.5 B4:.5 D5:.5 E5:.5 D5:.5 | B4:.5 A4:.5 G4:2 r:1"""
P = "r:.5 C5:.5 C5:.5 C5:.5 C5:.5 B4:.5 A4:.5 B4:.5 | C5:1.5 G4:.5 E4:1 r:1 | r:.5 B4:.5 B4:.5 D5:1 B4:.5 r:.5 A4:.5 | A4:1 F#4:.5 A4:.5 D5:2"
C = """E5:1 E5:1 G5:2 | r:1 B4:.5 D5:.5 D5:.5 B4:.5 D5:1 | A4:.5 F#5:1.5 E5:.5 D5:.5 r:1 | r:4 |
 E5:1 E5:1 G5:2 | r:.5 D5:.5 D5:.5 E5:.5 D5:.5 B4:.5 A4:.5 G4:.5 | A4:2.5 r:1.5 | r:4"""
C3 = " | ".join(C.replace("\n", " ").split("|")[:4]) + " | G5:1 G5:1 E5:2 | r:.5 G5:.5 G5:.5 B5:.5 A5:.5 G5:.5 D5:.5 B4:.5 | A5:2.5 r:1.5 | r:4"  # the last loud one reaches for a note he has not dared yet
CF = "r:4 | r:4 | r:4 | r:2 B4:.5 D5:.5 E5:1 | r:4 | r:4 | r:4 | r:1 D5:.5 E5:.5 F#5:.5 E5:.5 D5:1"
B = """r:.5 B4:.5 B4:.5 B4:.5 E5:1 D5:.5 B4:.5 | r:.5 D5:.5 D5:.5 B4:.5 A4:.5 B4:.5 F#4:1 | r:.5 C5:.5 C5:.5 D5:.5 E5:1 D5:.5 C5:.5 | B4:.5 B4:.5 D5:.5 B4:.5 A4:.5 G4:1.5 |
 r:.5 C5:.5 E5:.5 E5:.5 G5:.5 E5:.5 D5:.5 C5:.5 | r:.5 C5:.5 D5:.5 D5:.5 E5:.5 D5:.5 C5:1 | r:1 D5:.5 D5:.5 E5:.5 D5:.5 G5:1 | F#5:2.5 r:1.5"""
RIFF = "r:.5 D5:.5 G5:.5 F#5:.5 D5:1 B4:1 | A4:1.5 D5:.5 F#4:2 | r:.5 E4:.5 G4:.5 D5:.5 C5:1 G4:1 | B4:2.5 r:1.5"
VC, CC, RC = "G | D/F# | Em7 | C", "C | G | D | Em7 | C | G | D | D", "G | D/F# | Cadd9 | G"
BV = "0:5:R 6:2:R 8:6:R 14:2:5 || 0:5:R 6:2:R 8:4:R 12:2:5 14:2:A"
ROLL = [("pn", "R 3 2 1 2 3 2 1")]
s = Song("Two Cups Out", 88, {
    "ld": track("Lead Guitar", 26, mix=2), "pn": track("Piano", 0, pan=-.3, mix=-2), "ac": track("Acoustic Guitar", 25, pan=.45, mix=-4), "el": track("Jangle Guitar", 27, pan=-.5, mix=-5), "gt": track("Answering Guitar", 25, pan=.3, mix=-3),
    "bs": track("Bass", 33, mix=0), "or": track("Organ", 16, pan=.2, mix=-9), "dr": kit("Portland Kit", 0, gm=8)}, swing=.05, seed=23, by="In the spirit of Counting Crows")
s.sec("Intro", RC, drums=None, lead=("gt", RIFF), pick=ROLL, vel=.8)
s.sec("Verse 1", VC, 2, drums=SOFT, bass="0:7:R 8:7:R", lead=("ld", V), pick=ROLL, strum=[("ac", "D...d.u...u.d.u.")], vel=.84, words="""I still put two cups on the counter in the morning
And I still leave the left side of the bed
The radiator talks like it's got something to tell me
But it's only ever something that you said""")
s.sec("Lift 1", "Am7 | C | G | D", drums=G, fill=FILL, bass=BV, lead=("ld", P), strum=[("ac", "D..uD.uuD..uD.uu")], hold=[("or", 3, 55, 72, 62)], vel=.92, words="And everybody tells me it gets quiet\nWell, it got quiet. That's the part I mind")
HOOK = "Two cups out\nOne for me and one for no one\nTwo cups out\nAnd the coffee's getting cold"
CH = dict(drums=G2, fill=FILL, bass=BV, lead=[("gt", CF, 0, 84, False), ("ld", C)], hold=[("or", 3, 57, 74, 78)], crash=True)
s.sec("Chorus 1", CC, strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D.....D.....D.u.", 3)], comp=[("pn", "x...x...x...x...", 3, 60, 77, 1)], vel=1.0, words=HOOK, **CH)
s.sec("Verse 2", VC, 2, drums=G, bass=BV, lead=("ld", V), pick=ROLL + [("el", ". 2 1 2 . 2 1 .", 3)], strum=[("ac", "D...d.uu..u.D.u.")], vel=.92, words="""Your sister called and said you're painting in Seattle
She said you finally learned to sleep at night
I told her that I'm working and I told her that I'm better
And I sat there for an hour without the light""")
s.sec("Lift 2", "Am7 | C | G | D", drums=G, fill=FILL, bass=BV, lead=("ld", P), strum=[("ac", "D..uD.uuD..uD.uu")], hold=[("or", 3, 55, 72, 70)], vel=.96, words="And everybody tells me it gets quiet\nWell, it got quiet. That's the part I mind")
s.sec("Chorus 2", CC, strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D.....D.....D.u.", 3)], comp=[("pn", "x...x...x...x...", 3, 60, 77, 1)], vel=1.04, words=HOOK, **CH)
s.sec("Bridge", "Em7 | Bm7 | C | G | Am7 | C | D7sus4 | D7", drums=SOFT, fill=FILL, bass="0:15:R", lead=("ld", B), pick=ROLL, hold=[("or", 3, 55, 72, 58)], vel=.82, words="""It doesn't break, you know, that's just a thing we say
It goes on beating like it didn't hear the news
It gets up, makes the coffee, every single day
And sets a place for you""")
s.sec("Chorus 3", CC, strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D..uD.D.u.D.D.u.", 3)], comp=[("pn", "x.x.x.x.x.x.x.x.", 3, 62, 79, 1)], vel=1.08, words=HOOK, **{**CH, "lead": [("gt", CF, 0, 84, False), ("ld", C3)]})
s.sec("Last time", "C | G | D | Em7 | C | G | D | D7sus4", drums=SOFT, bass="0:15:R", lead=("ld", C), pick=ROLL, hold=[("or", 3, 55, 72, 52)], vel=.78, words="One cup out\nOne for me, and that's the whole thing\nOne cup out\nAnd I drink it while it's hot")
s.sec("Outro", RC, lead=("gt", RIFF), pick=ROLL, vel=.7)
s.end("G", ("pn", "ac"), 6)
s.tag = "singing, aching, close to tears"
