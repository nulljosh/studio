from band import Song, track, kit
# Eddie grows tomatoes on the fire escape. Three and a half chords, talked more than sung, two guitars that never agree on the rhythm, and strings that only come in when Eddie goes out.
D1 = {"K": "x.......x.x....." "x.....x.x.......", "S": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x.x....." "x.......x.x...x." "x.....x.x.x....." "x..x....x.......", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X..g....X.x.", "H": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
D3 = {**D2, "T": "x.x.x.x.x.x.x.x.", "O": "................" "..............x.", "C": "x..............." "................" "................" "................"}
SOFT = {"X": "....x.......x...", "K": "x.........x....." "x...x.....x.....", "s": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x.....x.x.......", "S": "....X.....x.X.xx", "3": "........x......."}
VC, CC, SC = "G | F | C | G | G | F | C | D", "C | D | G | Em7 | C | D | G | G", "G | F | C | G | Em7 | D | C | D"
V1 = """r:.5 B4:.5 B4:.5 B4:.5 D5:.5 B4:.5 B4:.5 A4:.5 | C5:.5 A4:.5 F4:.5 A4:1.5 r:1 | r:1 G4:.5 G4:.5 C5:.5 G4:.5 E4:.5 G4:.5 | G4:1.5 r:2.5 | r:.5 B4:.5 D5:.5 B4:.5 D5:.5 B4:.5 G4:.5 A4:.5 | A4:.5 C5:.5 A4:.5 F4:1.5 r:1 | r:.5 G4:.5 G4:.5 C5:.5 G4:1 E4:.5 G4:.5 | A4:2 r:2"""
V2 = """D5:.5 D5:.5 B4:.5 G4:.5 r:.5 B4:.5 B4:.5 B4:.5 | A4:.5 A4:.5 C5:.5 A4:.5 r:2 | r:.5 G4:.5 E5:.5 C5:.5 G4:.5 A4:.5 G4:.5 A4:.5 | B4:2 r:2 | D5:.5 B4:.5 G4:1 D5:.5 B4:.5 r:.5 B4:.5 | A4:.25 A4:.5 C5:.25 A4:.5 A4:.5 F4:.5 r:1.5 | r:.5 C5:.5 C5:.5 D5:.5 E5:.5 C5:.5 G4:.5 A4:.5 | F#4:2 r:2""".replace("A4:.25 A4:.5 C5:.25 A4:.5 A4:.5", "A4:.5 A4:.5 C5:.5 A4:.5")
V3 = """B4:.5 G4:.5 r:.5 B4:.5 B4:.5 A4:.5 G4:.5 B4:.5 | C5:.5 A4:.5 F4:1 r:2 | r:.5 E4:.5 G4:.5 G4:.5 C5:1 G4:.5 A4:.5 | B4:.5 G4:1.5 r:2 | r:.5 B4:.5 E5:.5 D5:.5 B4:.5 D5:.5 r:.5 B4:.5 | A4:.5 A4:.5 D5:.5 A4:.5 F#4:1 r:1 | r:.5 G4:.5 C5:.5 C5:.5 E5:.5 C5:.5 G4:.5 A4:.5 | A4:.5 D5:1.5 r:2"""
V4 = """D5:.5 B4:.5 G4:.5 B4:1.5 G4:.5 A4:.5 | A4:.5 F4:.5 A4:.5 C5:.5 r:2 | r:.5 G4:.5 E4:.5 G4:.5 r:.5 A4:.5 G4:.5 E4:.5 | G4:2 r:2 | r:.5 B4:.5 E5:.5 D5:.5 B4:.5 D5:.5 E5:1 | F#5:.5 D5:.5 A4:.5 B4:.5 A4:1 r:1 | r:.5 G4:.5 G4:.5 C5:.5 E5:.5 D5:.5 C5:.5 G4:.5 | D5:3 r:1"""
H = "E5:1 r:.5 G5:.5 E5:1 r:.5 C5:.5 | A4:.5 D5:.5 A4:1.5 r:1.5 | r:.5 B4:.5 D5:1 r:.5 B4:.5 D5:.5 B4:.5 | B4:2 r:2"
C1 = H + " | G5:1 r:.5 G5:.5 E5:1 r:.5 E5:.5 | F#5:.5 A5:.5 F#5:1.5 r:1.5 | r:.5 D5:.5 B4:1 r:.5 B4:.5 D5:.5 D5:.5 | r:.5 D5:.5 B4:.5 G4:1.5 r:1"
C2 = H + " | C5:1 r:.5 E5:.5 G5:1 r:.5 E5:.5 | D5:.5 F#5:.5 D5:1.5 r:1.5 | r:.5 B4:.5 G5:1 r:.5 D5:.5 B4:.5 D5:.5 | r:.5 G5:.5 D5:.5 B4:1.5 r:1"
C3 = "G5:1 r:.5 C6:.5 G5:1 r:.5 E5:.5 | F#5:.5 A5:.5 D5:1.5 r:1.5 | r:.5 D5:.5 G5:1 r:.5 G5:.5 B5:.5 G5:.5 | E5:2 r:2 | E5:1 r:.5 G5:.5 C6:1 r:.5 G5:.5 | A5:.5 F#5:.5 D5:1.5 r:1.5 | r:.5 D5:.5 D5:.5 B4:.5 G5:1 D5:.5 B4:.5 | D5:3 r:1"
RF = "r:2 B4:.5 D5:.5 G4:1 | r:2 A4:.5 C5:.5 F4:1 | r:2 G4:.5 E5:.5 C5:1 | r:2 D5:.5 B4:.5 G4:1 | r:2 G5:.5 D5:.5 B4:1 | r:2 C5:.5 F5:.5 A4:1 | r:2 E5:.5 G5:.5 C5:1 | r:2 A4:.5 F#4:.5 D4:1"
RF2 = "r:3 G5:.5 D5:.5 | r:4 | r:3 E5:.5 G5:.5 | r:2 B5:1 G5:1 | r:4 | r:3 F5:.5 C5:.5 | r:4 | r:2 /A5:1 F#5:1"
SO = """/G5:1.5 F5:.5 D5:.5 B4:.5 D5:1 | /A5:.5 A5:.5 C6:.5 A5:1 F5:.5 C5:1 | r:.5 /E5:.5 G5:.5 E5:.5 /C6:1 G5:1 | /D6:1 B5:.5 G5:.5 r:1 G5:.5 B5:.5 | /B5:.5 B5:.5 B5:.5 B5:.5 /D6:1.5 B5:.5 | /C6:1 A5:.5 F5:.5 A5:1 r:1 | /G5:.5 E5:.5 C5:.5 E5:.5 /G5:1 C6:1 | /A5:2 F#5:1 r:1"""
ST = "D5:4 | C5:4 | E5:4 | D5:4 | G5:4 | F#5:4 | E5:2 C5:2 | D5:3.5 r:.5"; SL = "B3:2 D4:2 | A3:2 F3:2 | C4:2 E4:2 | D4:2 B3:2 | E4:2 G3:2 | F#3:2 A3:2 | G3:2 C4:2 | A3:3.5 r:.5"
s = Song("Tomatoes on the Fire Escape", 104, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Building", 53, pan=.3, mix=-6), "g1": track("Dry Guitar", 27, pan=-.55, mix=-3), "g2": track("Rough Guitar", 29, pan=.55, mix=-5), "so": track("Lead Guitar", 29, pan=.15, mix=-2), "pn": track("Piano", 0, pan=-.15, mix=-8), "st": track("Strings", 48, pan=.1, mix=-6), "ce": track("Low Strings", 48, pan=-.2, mix=-6),
    "bs": track("Bass", 33, mix=3), "dr": kit("Motown Revisited Kit", 0, gm=8)}, swing=.06, seed=1989, by="In the spirit of Lou Reed")
B1 = "0:4:R 4:2:R 6:2:5 8:4:R 12:2:3 14:2:5 || 0:4:R 4:2:3 6:2:5 8:3:O 12:2:5 14:2:A || 0:6:R 6:2:2 8:4:3 12:2:5 14:2:6 || 0:4:O 4:2:5 6:2:3 8:4:R 12:2:R 14:2:A"
B2 = "0:2:R! 2:2:R 4:2:R 6:2:5 8:2:R 10:2:3 12:2:5 14:2:6 || 0:2:R! 2:2:R 4:2:3 6:2:5 8:2:O 10:2:5 12:2:3 14:2:A || 0:2:R! 2:2:5 4:2:6 6:2:5 8:2:R 10:2:R 12:2:3 14:2:5 || 0:2:O! 2:2:5 4:2:3 6:2:5 8:2:R 10:2:3 12:2:2 14:2:A"
G1 = [("g1", "D...D.uuD.u.D.uu" "D...D.uuD.uuD...")]; G2 = G1 + [("g2", "D.....D.D......." "D.....D.D...D.Du")]; G3 = [("g1", "D.uuD.uuD.uuD.uu"), ("g2", "D.D.DuD.D.D.DuDu" "D.D.DuDuD.D.D.D.")]
s.sec("Two guitars", "G | F | C | G", drums=D1, fill=FILL, bass=B1, strum=G2, lead=("so", " | ".join(RF.split(" | ")[:4]), 0, 74, False), vel=.88)
s.sec("Verse 1", VC, drums=D1, bass=B1, strum=G1, lead=("ld", V1), vel=.85, words="""Eddie grew tomatoes on the fire escape
In a bucket that said paint
He stood out there in his undershirt and robe
Like a farmer, or a saint""")
HOOK = "Hey, Eddie, how're they doing\nHe'd say, they're doing fine\nHey, Eddie, how're they doing\nHe'd say, get your own, these are mine"
CH = dict(fill=FILL, bass=B2, comp=[("pn", "x...x...x...x...", 3, 57, 74, 1)])
s.sec("Chorus 1", CC, drums=D2, strum=G2, lead=("ld", C1), harm=("bv", 80), vel=.99, words=HOOK, **CH)
s.sec("Verse 2", VC, drums=D1, bass=B1, strum=G2, lead=[("so", RF2, 0, 60, False), ("ld", V2)], vel=.88, words="""Rita on four said they dripped on her wash
The super said, it's a fire law
Eddie said, honey, if the building burns
That's what the salad is for""")
s.sec("Chorus 2", CC, drums=D2, strum=G3, lead=("ld", C2), harm=("bv", 84), vel=1.02, words=HOOK, crash=True, **CH)
s.sec("Lead guitar", VC, drums=D3, fill=FILL, bass=B2, strum=G3, lead=("so", SO, 0, 90, False), comp=[("pn", "x...x...x...x...", 3, 57, 74)], vel=1.02, crash=True)
s.sec("Verse 3", SC, drums=SOFT, bass="0:8:R 8:7:5", strum=[("g1", "D.......D...D.u.")], lead=[("ce", SL, 0, 58, False), ("ld", V3)], vel=.78, words="""August, he went in for tests at Saint Luke's
He gave me a can and a key
He said, twice a day, and don't sing to them, man
They've heard enough singing from me""")
s.sec("Verse 4", SC, drums=SOFT, fill=FILL, bass="0:6:R 6:2:5 8:6:3 14:2:A", strum=[("g1", "D...d...D...d.u.")], lead=[("ce", SL.replace("B3:2 D4:2", "D4:2 G3:2").replace("E4:2 G3:2", "B3:2 E4:2"), 0, 62, False), ("st", ST, 0, 60, False), ("ld", V4)], vel=.8, words="""Rita came up in her slippers last night
With some salt, and we sat down
We ate the last ones right there with our hands
You could see halfway across town""")
s.sec("Chorus 3", CC, 2, drums=D3, strum=G3, lead=[("st", "G5:4 | F#5:4 | D5:4 | B4:4 | E5:4 | A5:4 | G5:2 D5:2 | B4:4 | C6:4 | A5:4 | B5:4 | G5:4 | G5:2 C6:2 | A5:2 F#5:2 | D5:2 G5:2 | B5:3.5 r:.5", 0, 74, False), ("ld", C1 + " | " + C3)], harm=("bv", 92), vel=1.08, crash=True, words=HOOK + """
Hey, Eddie, how're they doing
I'd say they're doing fine
Hey, Eddie, how're they doing
There's one still green on the vine""", **CH)
s.sec("One guitar", "G | F | C | G", drums=SOFT, bass="0:8:R 8:7:5", strum=[("g1", "D...D.uuD.u.D...")], lead=("so", "r:2 B4:.5 G4:.5 D5:1 | r:2 C5:.5 A4:.5 F4:1 | r:2 E5:.5 C5:.5 G4:1 | B4:.5 A4:.5 G4:3", 0, 60, False), vel=.74)
s.end("G", ("g1",), 5)
s.own_drums = True; s.drums_over = -2; s.space = .6; s.ride = {"Verse 3": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, talked, deadpan, dry, New York, two guitars"; s.wet = .08
