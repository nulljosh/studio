from band import Song, track, kit
# She packed a suitcase and stood it in the hall three weeks ago. Nobody has mentioned it. Jangling guitars, a lazy backbeat, a singer who says less than he knows.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x.x....." "x.......x..x....", "S": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x.x....." "x.......x.x...x.", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "s": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x..x....x.x....." "x..x....x.x..x..", "S": "....X.......X..." "....X..g....X...", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x...", "C": "x..............." "................" "................" "................"}
SOFT = {"K": "x.......x......." "x.....o.x.......", "X": "....x.......x...", "s": "o.o.o.o.o.o.o.o."}
FILL = {"K": "x.......x.......", "S": "....X..x..x.xXXX", "3": "..........x.x..."}
VC, CC, BC = "E | A | C#m | B | E | A | F#m | B", "A | B | E | C#m | A | B | E | E", "D | A | E | E | D | A | B | B"
V1 = Q("r B4 B4 G#4 B4 G#4 E4 G#4 | A4:1 C#5:1.5 r:1.5 | r C#5 E5 C#5 C#5 G#4 E4 G#4 | B4:2 r:2 | r B4 E5:1 B4 G#4:1 B4 | C#5:1 A4:1.5 r:1.5 | r A4 A4 C#5:1 A4 F#4 A4 | B4:2 r:2")
V2 = Q("r E5 E5 E5 B4 B4 G#4 B4 | A4 C#5 E5 C#5:1.5 r:1 | r C#5 C#5 G#4 C#5 E5 C#5 E5 | D#5:2 r:2 | r G#4 B4 B4 E5 B4 G#4 B4 | E5:1 C#5 A4:1.5 r:1 | r F#4 A4:1 A4 C#5:1 A4 | F#4:2 r:2")
V3 = Q("r B4 E5 B4 E5:1 B4 G#4 | A4 A4 C#5:1 A4:1 r:1 | r G#4 C#5 C#5 E5:1 C#5 C#5 | D#5:1 B4:1.5 r:1.5 | B4 B4 E5 E5 B4 E5 G#5 E5 | C#5:1 E5 A4:1.5 r:1 | A4 A4 C#5:1 C#5 A4 F#4:1 | B4:2 r:2")
V4 = Q("r B4 G#4 B4 E5 G#5 E5 B4 | C#5:1 E5:1.5 r:1.5 | C#5 C#5 E5 C#5 G#4:1 C#5 E5 | D#5 F#5:1.5 r:2 | r E5 G#5 E5 B4:1 B4 E5 | C#5 C#5 E5:1 A4:1 r:1 | A4 A4 C#5:1 A4 F#4:1 A4 | B4 F#4:1.5 r:2")
V5 = Q("G#4 G#4 B4:1 B4 E5:1 B4 | A4:1 C#5:1.5 r:1.5 | E5 C#5 C#5:1 G#4:1 G#4 C#5 | B4:2 r:2 | G#4 G#4 B4 B4 E5:1 B4:1 | C#5:1 A4:1.5 r:1.5 | r A4 C#5 C#5 A4:1 A4 F#4 | B4:2 r:2")
C1 = Q("E5 E5 A5:1 E5:1 C#5 E5 | F#5:3 r:1 | r B4 E5 E5 E5 G#5 E5 B4 | C#5:2.5 r:1.5 | r C#5 A5:1 E5 C#5:1 C#5 | B5:1 F#5 D#5:1.5 r:1 | B4 B4 G#5:1 E5 B4 G#4:1 | E4:2.5 r:1.5")
C2 = Q("C#5 E5 A5:1 C#6:1 A5 E5 | B5:3 r:1 | r E5 G#5 G#5 B5 G#5 E5 G#5 | E5:2.5 r:1.5 | r C#5 E5 E5 A5 E5 C#5 E5 | D#5:2 r:2 | B4 E5 G#5:1 E5:1 B4 G#4 | E5:2.5 r:1.5")
C3 = Q("A5 E5 C#5:1 A5:1 E5 C#5 | F#5:3 r:1 | r B4 G#5 G#5 E5 B5 G#5 E5 | C#5:2.5 r:1.5 | r E5 A5 E5 A5 C#6 A5 E5 | B5:2 r:2 | E5 E5 B5:1 G#5 E5 B4:1 | E5:3 r:1")
C4 = Q("E5 A5 C#6:1 A5:1 E5 A5 | B5:3 r:1 | r G#5 B5 B5 G#5 E5 G#5 B5 | G#5:2.5 r:1.5 | r E5 C#6:1 A5 E5:1 E5 | F#5:1 D#5 B4:1.5 r:1 | B4 E5 G#5:1 B5 G#5 E5:1 | E5:3 r:1")
BR = Q("D5 F#5 A5:1 F#5:1.5 r | E5 E5 A5:1 C#5:1.5 r | B4 E5 G#5:1 E5:1.5 r | B5:1 G#5 E5:1.5 r:1 | r D5 F#5:1 D5 A5:1 F#5 | E5:1 C#5 E5:1.5 r:1 | r D#5 F#5:1 D#5 B4:1 D#5 | F#5:3 r:1")
J1 = "E5:.5 B4:.5 E5:.5 G#5:.5 F#5:.5 E5:.5 B4:.5 E5:.5 | C#5:.5 E5:.5 A5:.5 E5:.5 F#5:.5 E5:.5 C#5:.5 A4:.5"
RIFF = J1 + " | E5:.5 C#5:.5 E5:.5 G#5:.5 B5:.5 G#5:.5 E5:.5 C#5:.5 | F#5:.5 D#5:.5 B4:.5 D#5:.5 F#5:1 r:1"
RIFF2 = "G#5:.5 E5:.5 B4:.5 E5:.5 G#5:.5 B5:.5 G#5:.5 E5:.5 | A5:.5 E5:.5 C#5:.5 E5:.5 A5:1 E5:1 | G#5:.5 E5:.5 C#5:.5 E5:.5 G#5:.5 E5:.5 C#5:.5 G#4:.5 | B4:.5 D#5:.5 F#5:.5 B5:.5 F#5:1 r:1 | " + J1.replace("F#5:.5 E5:.5 B4:.5 E5:.5", "B5:.5 G#5:.5 E5:.5 B4:.5") + " | A5:.5 F#5:.5 C#5:.5 F#5:.5 A5:.5 F#5:.5 C#5:1 | D#5:.5 F#5:.5 B5:.5 F#5:.5 D#5:1 r:1"
AN = "r:4 | r:2.5 E5:.5 C#5:.5 A4:.5 | r:4 | r:2 F#5:.5 D#5:.5 B4:1 | r:4 | r:2.5 A5:.5 E5:.5 C#5:.5 | r:4 | r:2 D#5:.5 F#5:.5 B4:1"
CHM = "A5:.5 E5:.5 C#5:.5 E5:.5 A5:.5 E5:.5 C#5:.5 E5:.5 | B5:.5 F#5:.5 D#5:.5 F#5:.5 B5:1 F#5:1 | G#5:.5 E5:.5 B4:.5 E5:.5 G#5:.5 E5:.5 B4:.5 E5:.5 | G#5:.5 E5:.5 C#5:.5 E5:.5 G#5:1 E5:1 | C#6:.5 A5:.5 E5:.5 A5:.5 C#6:.5 A5:.5 E5:.5 C#5:.5 | D#5:.5 F#5:.5 B5:.5 F#5:.5 D#5:1 B4:1 | E5:.5 G#5:.5 B5:.5 G#5:.5 E5:.5 G#5:.5 B5:.5 G#5:.5 | E5:.5 B4:.5 G#4:.5 B4:.5 E5:2"
SL = """/G#5:1.5 B5:.5 /E5:2 | /C#6:1 A5:.5 E5:.5 /A5:1.5 r:.5 | /G#5:1 E5:.5 G#5:.5 /C#6:1 G#5:1 | /B5:1.5 F#5:.5 /D#5:1 r:1 | r:.5 /E5:.5 G#5:.5 B5:.5 /E6:1.5 B5:.5 | /C#6:.5 E6:.5 C#6:.5 A5:.5 /E5:1 A5:1 | /A5:.5 F#5:.5 C#5:.5 F#5:.5 /A5:1 C#6:1 | /D#6:1.5 B5:.5 /F#5:2 |
 /B5:1 E6:.5 G#6:.5 /E6:1 B5:1 | /A5:.5 C#6:.5 E6:1 /C#6:1 A5:1 | r:.5 /G#5:.5 C#6:.5 E6:.5 /G#6:1.5 E6:.5 | /F#6:1 D#6:.5 B5:.5 /F#5:1 r:1 | /E5:.5 G#5:.5 B5:1 /G#5:.5 E5:.5 B4:1 | /C#5:.5 E5:.5 A5:.5 C#6:.5 /E6:1 C#6:1 | /C#6:1.5 A5:.5 F#5:.5 A5:.5 C#6:1 | /B5:3 r:1"""
s = Song("Nobody Mentions the Suitcase", 112, {
    "ld": track("The Tune", 54, mix=0), "g1": track("Twelve String", 27, pan=-.5, mix=-3), "ac": track("Acoustic Guitar", 25, pan=.4, mix=-3), "g2": track("Edge Guitar", 29, pan=.5, mix=-7), "so": track("Slide Guitar", 28, pan=.15, mix=-2), "or": track("Organ", 16, pan=.3, mix=-7),
    "pn": track("Piano", 0, pan=-.25, mix=-7), "bv": track("Voices", 53, pan=.2, mix=-8), "bs": track("Bass", 33, mix=2), "dr": kit("SoCal Kit", 0, gm=8)}, swing=.04, seed=1989, by="In the spirit of Tom Petty")
A1, A2 = [("ac", "D...D.uu..u.D.u." "D...D.uu..uuD.uu")], [("ac", "D.uuD.uu.uuuD.uu"), ("g2", "D.......D.....D." "D.......D...D...")]; A0 = [("ac", "D.......D.....u." "D.......D...d.u.")]
B1 = "0:3:R 4:3:R 8:2:R 10:2:R 12:3:R || 0:3:R 4:3:R 8:2:R 10:2:5 12:2:3 14:2:A"; B2 = "0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:3 || 0:2:R 2:2:R 4:2:R 6:2:5 8:2:R 10:2:R 12:2:3 14:2:A"
PN = [("pn", "x...x...x...x...", 3, 59, 76)]
s.sec("Twelve strings", "E | A | C#m | B", strum=A0, lead=("g1", RIFF, 0, 84, False), drums={"K": "................" "................" "................" "........x.x.....", "s": "x.x.x.x.x.x.x.x.", "S": "................" "................" "................" "............x.XX"}, vel=.84)
s.sec("Verse 1", VC, strum=A1, bass=B1, drums=D1, lead=("ld", V1), vel=.85, words="""You packed a suitcase on a Monday
You set it down there in the hall
It's Thursday, three weeks later
And it's leaning on the wall""")
s.sec("Verse 2", VC, strum=A1, bass=B1, drums=D1, fill=FILL, hold=[("or", 3, 56, 73, 54)], lead=[("g1", AN, 0, 66, False), ("ld", V2)], vel=.88, words="""The dog's come to like it, he sleeps on the side
The mail goes on top when it comes
I walk around it in my socks at night
I've only kicked it once""")
CH = dict(strum=A2, bass=B2, comp=PN, crash=True)
s.sec("Chorus 1", CC, drums=D2, fill=FILL, hold=[("or", 4, 56, 75, 70)], lead=[("g1", CHM, 0, 70, False), ("ld", C1)], harm=("bv", 82), vel=1.0, words="""There's a suitcase in the hall
And nobody's saying a word
You pass the salt, I pass the peas
It's the loudest thing I've heard""", **CH)
s.sec("Verse 3", VC, strum=A1, bass=B1, drums=D2, lead=[("so", "r:4 | r:3 /C#5:1 | r:4 | r:2.5 /D#5:1.5 | r:4 | r:3 /E5:1 | r:4 | r:2.5 /F#5:1.5", 0, 62, False), ("ld", V3)], vel=.89, words="""Your sister called up from Oklahoma
I said you're out, you were right there
You were painting your toes on the back porch step
With a pencil in your hair""")
s.sec("Verse 4", VC, strum=A1, bass=B2, drums=D2, fill=FILL, comp=PN, hold=[("or", 3, 56, 73, 58)], lead=[("g1", AN.replace("E5:.5 C#5:.5 A4:.5", "A4:.5 C#5:.5 E5:.5").replace("F#5:.5 D#5:.5 B4:1", "B4:.5 D#5:.5 F#5:1"), 0, 66, False), ("ld", V4)], vel=.92, words="""So I was sweeping on a Sunday
And I picked it up to clear the floor
It came up light as a box of nothing
And I set it back like before""")
s.sec("Chorus 2", CC, drums=D3, fill=FILL, hold=[("or", 4, 56, 76, 74)], lead=[("g1", CHM.replace("A5:.5 E5:.5 C#5:.5 E5:.5", "C#5:.5 E5:.5 A5:.5 E5:.5"), 0, 72, False), ("ld", C2)], harm=("bv", 86), vel=1.03, words="""There's a suitcase in the hall
And nobody's saying a word
There's nothing in it, not a sock
It's the best news that I've heard""", **CH)
s.sec("Kettle", BC, strum=A0, bass="0:7:R 8:7:5", drums=SOFT, fill=FILL, comp=[("pn", "x.......x.......", 3, 55, 72)], hold=[("or", 4, 54, 74, 74)], lead=("ld", BR), vel=.87, words="""I could ask you, you could tell me
We could go on half the night
Or I could put the kettle on
And leave the hallway light""")
s.sec("Slide", f"{VC} | {VC}", strum=A2, bass=B2, drums=D3, fill=FILL, comp=PN, hold=[("or", 4, 56, 75, 68)], lead=[("g1", " | ".join(["r:4"] * 8) + " | " + RIFF2, 0, 72, False), ("so", SL, 0, 94, False)], vel=1.03, crash=True)
s.sec("Verse 5, a foot a day", VC, strum=A0, bass="0:14:R", drums=SOFT, fill=FILL, lead=("ld", V5), vel=.79, words="""So I move it every morning
Just a foot back from the door
It was by the stairs at Christmas
I don't see it anymore""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, hold=[("or", 4, 56, 76, 78)], lead=[("g1", CHM + " | " + CHM.replace("A5:.5 E5:.5 C#5:.5 E5:.5", "E5:.5 A5:.5 C#6:.5 A5:.5").replace("G#5:.5 E5:.5 B4:.5 E5:.5", "B4:.5 E5:.5 G#5:.5 E5:.5"), 0, 74, False), ("so", " | ".join(["r:4"] * 9) + " | r:2 /F#5:1 B5:1 | r:4 | r:2 /G#5:1 E5:1 | r:4 | r:2 /D#6:1 B5:1 | r:4 | /E6:2 B5:2", 0, 78, False), ("ld", C3 + " | " + C4)], harm=("bv", 92), vel=1.08, words="""There's no suitcase in the hall
And nobody's saying a word
The dog is looking for his wall
It's the nicest thing I've heard
There's no suitcase in the hall
And nobody's saying a word
You pass the salt, I pass the peas
It's the nicest thing I've heard""", **CH)
s.sec("Out the door", "E | A | C#m | B | E | A", strum=A2, bass=B2, drums=D3, hold=[("or", 3, 56, 75, 66)], lead=[("g1", RIFF.replace("F#5:1 r:1", "B4:.5 D#5:.5 F#5:1") + " | " + "E5:.5 G#5:.5 B5:.5 G#5:.5 E5:.5 B4:.5 G#4:.5 B4:.5 | A4:.5 C#5:.5 E5:.5 A5:.5 E5:1 C#5:1", 0, 86, False), ("so", "/B5:2 G#5:1 E5:1 | /E5:3 r:1 | /G#5:2 C#6:2 | /B5:3 r:1 | /E6:2 B5:2 | /A5:4", 0, 78, False)], vel=1.0)
s.end("E", ("ac", "g1"), 5)
s.own_drums = True; s.drums_over = -2; s.space = .7; s.ride = {"Verse 1": -1, "Verse 5, a foot a day": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, dry nasal drawl, laid back, sly"; s.wet = .1
