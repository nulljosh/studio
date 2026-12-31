from band import Song, track, kit
# A man of seventy-nine plants a pear tree. Two slide guitars in harmony, a wall of acoustics, and a chord that slips down a half step just before it gets home.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x.......", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x......." "x..x....x.x.....", "S": "....X.......X..." "....X.......X.g.", "H": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
D3 = {"K": "x..x..x.x......." "x.....x.x.x.....", "S": "....X.......X..g" "....X..g....X.x.", "R": "x.x.x.x.x.x.x.x.", "T": "x.xxX.xxx.xxX.xx", "C": "x..............." "................"}
FILL = {"K": "x.......x.......", "S": "....X.......x.xX", "1": "........x.......", "2": "..........xx....", "T": "x.xxX.xx"}
VC, V2C = "D | F#m7 | D7 | G | Gm6 | D | E7 | A7", "D | A/C# | Bm | Am7 | G | Gm6 | D | A7"
CC, CL, BC = "G | A | F#m7 | Bm7 | G | G#dim7 | D/A | A7", "G | A | F#m7 | Bm7 | G | G#dim7 | A7 | D", "Bm | Bm | G | D | Bm | E7 | G | A7"
V1 = Q("A4 D5 D5 A4 F#4:1 A4 D5 | C#5:2 r:2 | A4 C5 C5 A4 D5:1 C5 A4 | B4:2 r:2 | Bb4 D5 D5 Bb4 G4:1 Bb4 D5 | F#5:1 D5 r:2.5 | B4 E5 E5 D5 B4:1 G#4 B4 | C#5:2 r:2")
V2 = Q("F#5 F#5 F#5 E5 D5:1 A4 D5 | C#5:1 A4 r:2.5 | B4 D5 D5 C#5 B4:1 F#4 A4 | C5:2 r:2 | B4 D5 D5 E5 G5:1 D5 B4 | Bb4:1 D5 r:2.5 | A4 F#4 F#4 A4 D5:1 F#5 D5 | E5:2 r:2")
V3 = Q("D5 A4 A4 D5 F#5:1 D5 A4 | C#5:1 F#5 r:2.5 | D5 C5 C5 D5 F#5:1 A5 F#5 | D5:2 r:2 | Bb4 G4 G4 Bb4 D5:1 E5 D5 | F#5:1 A5 r:2.5 | G#5 B5 B5 G#5 E5:1 D5 B4 | C#5:2 r:2")
V4 = Q("F#4 A4 A4 D5 F#5:1 D5 F#5 | C#5:1 C#5 r:2.5 | B4 B4 B4 C#5 D5:1 F#5 D5 | C5:2 r:2 | G4 B4 B4 D5 G5:1 D5 G5 | E5:1 D5 r:2.5 | D5 A4 A4 D5 F#5:1 D5 A4 | E5:2 r:2")
C1 = Q("B4 D5 G5:1 D5 B4 D5 G5 | E5:2.5 r:1.5 | C#5 E5 A5:1 E5 C#5 E5 A5 | F#5:2.5 r:1.5 | B5 B5 G5 D5 G5:1 B5 G5 | F5:1 D5 B4 G#4:1 r:1 | A4 D5 F#5:1 F#5 D5 A4 D5 | C#5:2.5 r:1.5")
C2 = Q("D5 G5 B5:1 G5 D5 G5 B5 | A5:2.5 r:1.5 | E5 A5 C#6:1 A5 E5 A5 C#6 | B5:2.5 r:1.5 | B5 D6 D6 B5 G5:1 B5 D6 | B5:1 G#5 F5 D5:1 r:1 | D5 F#5 A5:1 A5 F#5 D5 F#5 | E5:2.5 r:1.5")
C3 = Q("B4 D5 G5:1 B5 G5:1 D5 | A5:2.5 r:1.5 | C#5 E5 A5:1 C#6 A5:1 E5 | B5:2.5 r:1.5 | G5 B5 B5 D6 B5:1 G5 B5 | D6:1 B5 G#5 F5:1 r:1 | E5 G5 C#5:1 E5 G5 E5 C#5 | D5:3 r:1")
BR = Q("B4 D5 F#5 F#5 D5 B4 D5 F#5 | D5:1 B4 r:2.5 | B4 D5 G5 G5 D5 B4 D5 G5 | F#5:2 r:2 | D5 F#5 B5 A5 F#5 D5 F#5 B5 | G#5:2 r:2 | r:1 B4 D5 G5:1 D5 B4 | C#5:2.5 r:1.5")
S0 = """/F#5:1.5 D5:.5 A5:2 | /C#6:1 A5:.5 F#5:.5 A5:2 | /C6:1.5 A5:.5 F#5:1 A5:1 | /B5:3 r:1 | /Bb5:1 G5:.5 E5:.5 D5:2 | /F#5:1.5 A5:.5 D6:2 | /B5:1 G#5:.5 B5:.5 E5:2 | /E5:1 G5:1 C#5:2"""
S1 = """/A5:1 F#5:.5 A5:.5 D6:1.5 A5:.5 | /A5:1.5 C#6:.5 /A5:1 E5:1 | /F#5:.5 B5:.5 D6:1 C#6:.5 B5:.5 F#5:1 | /A5:1.5 C6:.5 A5:1 r:1 | /D6:2 B5:.5 G5:.5 B5:1 | /Bb5:1.5 G5:.5 E5:1 G5:1 | /D6:1 A5:.5 F#5:.5 A5:1 D5:1 | /E5:1 G5:1 /C#6:1 A5:1"""
S2 = """/B5:1.5 A5:.5 G5:1 D5:1 | /E5:1 A5:1 /C#6:2 | /C#6:1 A5:.5 E5:.5 F#5:2 | /D6:1.5 B5:.5 F#5:2 | /G5:1 B5:.5 D6:.5 B5:2 | /G#5:1 F5:.5 D5:.5 B4:2 | /E5:1 G5:.5 A5:.5 C#6:1 E5:1 | /F#5:1 A5:1 /D6:2"""
AN = "r:4 | r:2 /A5:1 F#5:1 | r:4 | r:2.5 /B5:.5 G5:1 | r:4 | r:2.5 /D5:.5 A5:1 | r:4 | r:2 /G5:1 E5:1"; AN2 = "r:4 | r:3 /C#6:.5 A5:.5 | r:4 | r:3 /D6:.5 B5:.5 | r:4 | r:3 /F5:.5 G#5:.5 | r:4 | r:3 /E5:.5 C#5:.5"
s = Song("He Never Tasted the Pears", 106, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=.25, mix=-5), "sl": track("Lead Slide Guitar", 27, pan=-.25, mix=-1), "s2": track("Lead Slide, Lower", 26, pan=.25, mix=-4), "ac": track("Acoustic Guitar", 25, pan=-.4, mix=-2),
    "pn": track("Piano", 0, pan=.3, mix=-7), "or": track("Organ", 18, pan=-.2, mix=-11), "bs": track("Bass", 33, mix=1), "dr": kit("Liverpool Kit", 0, gm=8)}, swing=.04, seed=1973, by="In the spirit of George Harrison")
A1 = [("ac", "D...D.uuD.u.D.uu" "D..uD.u.D.uuD.u.", 2)]; A2 = [("ac", "D.uuD.uuD.uuDuuu" "D.uuDuu.D.uuD.uu")]; PN = [("pn", "x...x...x...x...", 3, 57, 74, 1)]
B1 = "0:7:R 8:4:R 12:2:5 14:2:A || 0:6:R 6:2:5 8:6:3 14:2:A"; B2 = "0:4:R 4:2:5 6:2:R 8:4:3 12:2:5 14:2:A || 0:6:R 6:2:O 8:4:5 12:2:3 14:2:A || 0:3:R 3:3:R 6:2:5 8:4:O 12:4:5"
HOOK = """And he never tasted the pears
No, he never tasted the pears
He put out his hand for whoever was next
And he went in and up the stairs"""
s.sec("Slide", VC, strum=A1, bass="0:15:R", lead=("sl", S0), harm=("s2", 80), vel=.86)
s.sec("Verse 1", VC, strum=A1, bass="0:15:R", drums={"T": "....x.......x..."}, lead=("ld", V1), vel=.84, words="""The fella who planted this tree
Was seventy-nine at the time
He put in a stick with a label
And tied it up straight with some twine""")
s.sec("Verse 2", V2C, strum=A1, bass=B1, drums=D1, hold=[("or", 3, 55, 72, 46)], lead=[("sl", AN.replace("A5:1 F#5:1", "A5:1 E5:1").replace("B5:.5 G5:1", "C6:.5 A5:1").replace("D5:.5 A5:1", "D5:.5 Bb5:1"), 0, 58, False), ("ld", V2)], vel=.88, words="""His wife said, you'll never see blossom
He said, well, I don't suppose so
He gave it a bucket of water
And went for his tea, nice and slow""")
CH = dict(bass=B2, comp=PN)
s.sec("Chorus 1", CC, strum=A2, drums=D2, fill=FILL, lead=("ld", C1), harm=("bv", 82), vel=1.0, words=HOOK, **CH)
s.sec("Verse 3", VC, strum=A1, bass=B1, drums=D1, comp=[("pn", "....x.......x...", 3, 60, 76)], lead=[("sl", AN.replace("A5:1 F#5:1", "C#5:1 E5:1"), 0, 60, False), ("ld", V3)], vel=.9, words="""It flowered the spring he'd be ninety
We'd only just moved in the place
The lady next door told the story
With juice running off of her face""")
s.sec("Chorus 2", CC, strum=A2, drums=D3, fill=FILL, hold=[("or", 3, 57, 74, 62)], lead=[("sl", AN2, 0, 66, False), ("ld", C2)], harm=("bv", 88), vel=1.04, words=HOOK, **CH)
s.sec("Two slides", V2C, strum=A2, drums=D3, fill=FILL, hold=[("or", 3, 57, 74, 58)], lead=("sl", S1, 0, 94), harm=("s2", 88), vel=1.02, **CH)
s.sec("Bridge", BC, strum=[("ac", "D.......D.......")], drums={"K": "x...............", "T": "....x.......x..."}, fill=FILL, bass="0:15:R", hold=[("or", 4, 55, 74, 66)], lead=("ld", BR), vel=.86, words="""There's a wasp in the grass with the windfalls
There's a blackbird who's there before me
There's a kid with one shoe on the wall
And they all eat for free""")
s.sec("Verse 4", V2C, strum=[("ac", "D.......d...u...", 2)], lead=[("sl", "r:4 | r:2.5 /C#5:.5 E5:1 | r:4 | r:3 /E5:1 | r:4 | r:2.5 /E5:.5 G5:1 | r:4 | r:2 /C#6:1 A5:1", 0, 54, False), ("ld", V4)], bass="0:15:R", vel=.8, words="""This morning I saved you a pip, love
I stuck it in dirt in a tin
I'm sixty-one. It's on the window
And something has put out its chin""")
s.sec("Chorus 3", CL, strum=A2, drums=D3, fill=FILL, hold=[("or", 4, 57, 76, 68)], lead=[("sl", AN2.replace("E5:.5 C#5:.5", "F#5:.5 A5:.5"), 0, 72, False), ("ld", C3)], harm=("bv", 92), vel=1.07, words="""And I'll never taste those pears
No, I'll never taste those pears
I'll put out my hand for whoever is next
And I'll go in and up the stairs""", crash=True, **CH)
s.sec("Slides, going out", CL, strum=A1, drums=D2, fill=FILL, bass=B1, hold=[("or", 3, 57, 74, 56)], lead=("sl", S2), harm=("s2", 84), vel=.94)
s.end("D", ("ac",), 6)
s.own_drums = True; s.drums_over = -1; s.space = 1.0; s.ride = {"Verse 4": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, gentle, a little dry, Liverpool, patient"; s.wet = .14
