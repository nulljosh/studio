from band import Song, track, kit
from engine import notes
# A cast iron skillet that has never met soap. A shuffle, two guitars singing in thirds, a slide, two drummers' worth of drums, and a six-year-old who already knows the rule.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
N = "C C# D Eb E F F# G Ab A Bb B".split()
def third(text, scale=(9, 11, 1, 2, 4, 6, 7), up=2):
    """the second guitar: the same line two steps up the scale"""
    pool = [p for p in range(40, 100) if p % 12 in scale]; out = []
    for tok in text.split():
        if tok == "|" or tok[0] == "r": out.append(tok); continue
        n, d = tok.split(":"); p = notes(n.strip("/") + ":1")[0][2]; i = max(k for k, x in enumerate(pool) if x <= p); q = pool[i + up]
        out.append(("/" if n[0] == "/" else "") + f"{N[q % 12]}{q // 12 - 1}:{d}")
    return " ".join(out)
D1 = {"K": "x.......x.....x." "x.......x.......", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x.....x." "x.....x.x.x.....", "S": "....X..g....X..." "....X.g.....X..g", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
D3 = {"K": "x.....x.x...x.x." "x.x...x.x.x...x.", "S": "....X.g.....X.g." "....X..g..g.X.x.", "R": "x.x.x.x.x.x.x.x.", "B": "x...x...x...x...", "2": "..........o.o..." "......o.......o.", "C": "x..............." "................" "................" "................"}
LOW = {"K": "x.......o.......", "R": "x.x.x.x.x.x.x.x.", "X": "....x.......x...", "3": "......o...o....." "......o.....o.o."}
FILL = {"K": "x.......x.......", "S": "x.xxX.xx........", "1": "........xxx.....", "2": "...........xx...", "3": ".............xXx"}
VC, CC = "A7 | A7 | A7 | A7 | D7 | D7 | A7 | A7 | E7 | D7 | A7 | E7", "C | G | D | A | C | G | D E7 | A7"
JC = "Am7 | D9 | Am7 | D9 | Am7 | D9 | F | G"
V1 = Q("""r A4 C#5 E5 C#5 E5 G5 E5 | E5 C#5 A4 C#5 A4:1 r:1 | r:4 | r:4 | A4:.25 A4:.25 D5 D5 C5 A4 D5 F#5 D5 | F#5 D5 C5 D5 A4:1 r:1 | r:4 | r:4 | G#4 B4 E5 D5 B4:.25 D5:.25 E5 D5 B4 | A4 D5 F#5 D5 C5:1 r:1 | r:4 | r:4""")
V2 = Q("""E5 E5 G5 E5 C#5 E5 C#5 A4:.25 C#5:.25 | E5 G5 E5 C#5 A4:1 r:1 | r:4 | r:4 | A4:.25 C5:.25 F#5 F#5 D5 A4 F#5 D5 C5 | D5 F#5 A5 F#5 D5:1 r:1 | r:4 | r:4 | B4 D5 E5 E5:.25 D5:.25 G#5 E5 D5 B4 | F#5 D5 C5 A4 D5:1 r:1 | r:4 | r:4""")
V3 = Q("""A4 C#5 E5 C#5 A4 C#5 E5 C#5 | E5 C#5 A4 G4 A4:1 r:1 | r:4 | r:4 | D5 D5 A4 D5 F#5 D5 A4 C5 | D5 C5 A4 F#4 A4:1 r:1 | r:4 | r:4 | B4 B4 E5 B4 G#4 B4 D5 B4 | D5 D5 F#5 D5 C5 A4 D5:1 | r:4 | r:4""")
V4 = Q("""A4 C#5 C#5 E5 E5 A5 G5:.25 E5:.25 C#5 | E5 G5 A5 E5 C#5:1 r:1 | r:4 | r:4 | A4 D5 F#5 A5 F#5 D5 A4 C5:.25 D5:.25 | F#5 A5 F#5 D5 A4:1 r:1 | r:4 | r:4 | B4 E5 G#5 E5 D5 E5 B4 B4:.25 D5:.25 | A5 F#5 D5 C5 D5:1 r:1 | r:4 | r:4""")
C1 = Q("E5:1 C5 G5:1.5 E5:1 | D5:1 B4:1.5 r:1.5 | D5:1 A4 F#5:1.5 D5:1 | E5:2.5 r:1.5 | r G4 C5:1 E5 G5:1 E5 | D5:1 G5:1.5 r:1.5 | D5 D5 F#5:1 E5 G#5:1 B4 | A4:2.5 r:1.5")
C2 = Q("G5:1 E5 C6:1.5 G5:1 | B5:1 G5:1.5 r:1.5 | A5:1 F#5 D5:1.5 F#5:1 | C#5:2.5 r:1.5 | r C5 E5:1 G5 C6:1 G5 | B5:1 D5:1.5 r:1.5 | F#5 F#5 A5:1 G#5 B5:1 E5 | C#5:2.5 r:1.5")
C3 = Q("C5:1 E5 G5:1.5 C6:1 | D6:1 B5:1.5 r:1.5 | F#5:1 D5 A5:1.5 F#5:1 | E5:2.5 r:1.5 | r E5 G5:1 C6 E5:1 G5 | D5:1 B5:1.5 r:1.5 | A5 A5 F#5:1 B5 G#5:1 E5 | A5:2.5 r:1.5")
RIFF = Q("E5 A5 r G5 E5 D5 C#5 A4 | r G4 A4 C#5 D5 C#5 A4:1 | G5 B5 G5 D5 F#5 A5 F#5 D5 | E5 G5 A5:2 r:1 | A5 E5 r C#5 E5 G5 A5:1 | r B5 A5 G5 E5 D5 C#5 A4 | B4 D5 G5 B5 A5 F#5 D5 A4 | C#5 E5 A5:3")
RC = "A7 | A7 | G D | A7 | A7 | A7 | G D | A7"
BRF = "A2:.5 A2:.5 r:.5 G2:.5 E2:.5 G2:.5 A2:1 | r:.5 G2:.5 A2:.5 C3:.5 C#3:.5 E3:.5 A2:1 | G2:1 B2:.5 D3:.5 D3:1 F#2:.5 D3:.5 | A2:1 E3:.5 G2:.5 A2:1 G2:.5 E2:.5 | A2:.5 C#3:.5 r:.5 E3:.5 G3:.5 E3:.5 A2:1 | r:.5 A2:.5 C3:.5 C#3:.5 E3:.5 G2:.5 A2:1 | G2:1 D3:.5 B2:.5 D3:.5 F#3:.5 A2:.5 D3:.5 | A2:2 E2:.5 G2:.5 G#2:1"
def ans(*x):
    """the slide only talks in the two bars where nobody sings"""
    return " | ".join(f"r:4 | r:4 | {a}" for a in x)
A1 = ans(Q("/C#5:1 E5 G5 /A5:1.5 G5 | /E5 G5 E5 C#5 A4:1 r:1"), Q("r /E5 G5 A5 /C6 A5 G5 E5 | /G5 E5 C#5 A4 /E5:1 r:1"), Q("/A5 G5 E5 C#5 /D5 C#5 A4:1 | B4 D5 /G#5:1 E5 D5 B4:1"))
A2 = ans(Q("r /A5:1 C6 A5 G5 /E5:1 | G5 A5 G5 E5 /C#5:1 r:1"), Q("/E6:1.5 C#6 A5 G5 E5:1 | r /G5 A5 G5 /C#5 E5 A4:1"), Q("/C#6:1 A5 G5 /E5 G5 A5:1 | /B5 G#5 E5 D5 /B4:1 r:1"))
A3 = ans(Q("r:2 /E5:1 G5:1 | /A5:3 r:1"), Q("r:2 /C#5:1 E5:1 | /G5:2 E5:1 r:1"), Q("/A4:2 C#5:1 E5:1 | /G#5:2 B4:1 r:1"))
A4 = ans(Q("/G5 A5 /C6 A5 G5 E5 C#5 E5 | /G5:1 E5 C#5 A4:1 r:1"), Q("/A5 C#6 E6:1 /G6:1 E6 C#6 | A5 G5 E5 G5 /A5:1 r:1"), Q("r /E6 C#6 A5 /G5 A5 C#6 E6 | /D6 B5 G#5 B5 /E6:1 r:1"))
SL = Q("""/E6:1.5 C#6 A5 C#6 /E6:1 | /G6:1 E6 C#6 /A5:1.5 G5 | r /A5 C#6 E6 /G6 E6 C#6 A5 | /C6:.25 C#6:.25 A5 G5 E5 /A5:1.5 r | /F#6:1.5 D6 C6 A5 /D6:1 | /A5 C6 D6 F#6 /A6:1 F#6 D6 |
 /E6:.33 C#6:.33 A5:.34 E6:.33 C#6:.33 A5:.34 G5 E5 C#5:1 | r /E5 G5 A5 /C#6 A5 /E6:1 | /G#6:1 E6 D6 /B5 D6 E6 G#6 | /A6:1 F#6 D6 /C6 A5 F#5 D5 | /E5 G5 A5 C#6 /E6:1.5 C#6 | /B5 D6 E6 D6 /B5:1 G#5:1""")
TW = Q("""C5:1 E5 G5 A5:1.5 G5 | F#5:1 E5 D5 A4:2 | r C5 E5 G5 A5 C6 A5:1 | A5 F#5 D5 E5 F#5:1.5 r | E5 G5 A5 C6 B5 A5 G5 E5 | F#5 A5 C6 B5 A5:2 | A5 C6 F5 A5 C6:1 A5:1 | B5 G5 D5 G5 B5:1 D6:1 |
 E6:1 C6 A5 G5 A5 C6 E6 | D6 C6 A5 F#5 A5:1 D6:1 | C6 E6 r C6 E6 r C6 A5 | F#5 A5 r F#5 A5 r D6:1 | G6:1 E6 D6 C6 A5 G5 A5 | F#6:1 D6 C6 A5 F#5 A5:1 | C6 A5 F5 A5 C6 F6 C6 A5 | D6 B5 G5 B5 D6 G6:1.5""")
s = Song("Never Soap That Skillet", 118, {
    "ld": track("The Tune", 54, mix=0), "gt": track("Lead Guitar One", 29, pan=-.4, mix=-2), "fz": track("Lead Guitar Two", 29, pan=.4, mix=-3), "so": track("Slide Guitar", 29, pan=.15, mix=-1), "g1": track("Rhythm Guitar", 27, pan=-.5, mix=-5), "or": track("Organ", 16, pan=.3, mix=-5),
    "pn": track("Piano", 0, pan=-.2, mix=-6), "bv": track("Voices", 53, pan=.2, mix=-9), "bs": track("Bass", 33, mix=2), "dr": kit("Barn Kit", 1, gm=8)}, swing=.26, unit=8, seed=1971, by="In the spirit of The Allman Brothers Band")
R1, R2 = [("g1", "..D...u.D..u..D." "..D...u.D...D.u.")], [("g1", "D.u.D.u.D.u.D.uu" "D.u.D.uuD.u.D.u.")]
P1 = [("pn", "x...x.x.x...x.x." "x.x.x...x.x.x.x.", 3, 59, 78, 1)]; O1 = [("or", "....x.x.....x.x.", 3, 57, 74)]
W1 = "0:4:R 4:2:R 6:2:3 8:4:5 12:2:6 14:2:5 || 0:4:O 4:2:7 6:2:5 8:4:6 12:2:5 14:2:3 || 0:4:R 4:4:3 8:2:5 10:2:6 12:4:7 || 0:4:O 4:4:6 8:4:5 12:2:3 14:2:A"
BC2 = "0:6:R 6:2:R 8:4:5 12:2:O 14:2:A || 0:4:R 4:2:3 6:2:5 8:4:O 12:2:5 14:2:A"
s.sec("The riff", RC, drums=D2, fill=FILL, strum=R2, hold=[("or", 3, 57, 74, 60)], lead=[("bs", BRF, 0, 92, False), ("gt", RIFF, 0, 90, False), ("fz", third(RIFF), 0, 84, False)], vel=1.0)
s.sec("Verse 1", VC, drums=D1, bass=W1, strum=R1, comp=O1, lead=[("so", A1, 0, 84, False), ("ld", V1)], vel=.88, words="""That skillet is black as the bottom of a well
I said that skillet is black as the bottom of a well
She could cook in a hurricane and ring the dinner bell""")
HOOK = "Don't you soap that skillet\nDon't you leave it wet\nA hundred years of supper\nAnd it ain't forgot one yet"
CH = dict(comp=P1, bass=BC2, strum=R2, fill=FILL, words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=D2, hold=[("or", 4, 57, 76, 72)], lead=("ld", C1), harm=("bv", 82), vel=1.0, **CH)
s.sec("Verse 2", VC, drums=D2, bass=W1, strum=R1, comp=O1 + P1, lead=[("so", A2, 0, 88, False), ("ld", V2)], vel=.92, words="""Uncle John took a wife who put the skillet in the sink
He took himself a wife, and put that skillet in the sink
Eighty-one and a bad hip, and she got there in a blink""")
s.sec("Chorus 2", CC, drums=D3, hold=[("or", 4, 57, 76, 76)], lead=[("gt", Q("r:4 | r:2 /B5 G5 D5:1 | r:4 | r:2 /C#6 A5 E5:1 | r:4 | r:2 /D6 B5 G5:1 | r:4 | r:2 /E5 G5 A5:1"), 0, 74, False), ("ld", C2)], harm=("bv", 86), vel=1.04, **CH)
s.sec("Slide", VC, drums=D3, fill=FILL, bass=W1, strum=R2, comp=P1, hold=[("or", 4, 57, 76, 66)], lead=("so", SL, 0, 98, False), vel=1.05, crash=True)
s.sec("Two guitars, low", JC, drums=LOW, bass="0:6:R 8:3:5 12:3:O || 0:6:R 6:2:3 8:6:5 14:2:A", hold=[("or", 4, 57, 74, 56)], comp=[("pn", "x.....x.........", 3, 57, 74)], lead=[("gt", " | ".join(TW.split(" | ")[:8]), 0, 80, False), ("fz", " | ".join(["r:4"] * 4) + " | " + third(" | ".join(TW.split(" | ")[4:8]), (9, 11, 0, 2, 4, 6, 7)), 0, 74, False)], vel=.82)
s.sec("Two guitars, high", JC, drums=D3, fill=FILL, bass="0:4:R 4:4:5 8:4:O 12:4:5 || 0:4:R 4:4:3 8:4:5 12:4:A", strum=R2, comp=P1, hold=[("or", 4, 57, 76, 70)], lead=[("gt", " | ".join(TW.split(" | ")[8:]), 0, 94, False), ("fz", third(" | ".join(TW.split(" | ")[8:]), (9, 11, 0, 2, 4, 6, 7), -2), 0, 90, False)], vel=1.06, crash=True)
s.sec("Verse 3, by the pound", VC, drums=LOW, bass="0:14:R", hold=[("or", 3, 55, 72, 46)], lead=[("so", A3, 0, 66, False), ("ld", V3)], vel=.78, words="""Now she's gone, and the rest of it went off by the pound
The bed and the table and the clock went by the pound
But I drove home with the skillet, seat belt on and safe and sound""")
s.sec("Verse 4", VC, drums=D2, fill=FILL, bass=W1, strum=R1, comp=O1 + P1, lead=[("so", A4, 0, 88, False), ("ld", V4)], vel=.92, words="""My girl is six years old, she's got to stand up on a chair
She cracks an egg with both hands, and she gets it everywhere
I reached out for the dish soap, and she gave me such a stare""")
s.sec("Chorus 3", CC, drums=D3, hold=[("or", 4, 57, 76, 80)], lead=[("gt", Q("/E5:2 G5:2 | /D5:3 r:1 | /F#5:2 A5:2 | /E5:3 r:1 | /G5:2 C6:2 | /B5:3 r:1 | /A5:2 /G#5:2 | /A5:3 r:1"), 0, 78, False), ("ld", C3)], harm=("bv", 92), vel=1.08, **CH)
s.sec("The riff again", RC, drums=D3, fill=FILL, strum=R2, comp=P1, hold=[("or", 4, 57, 76, 70)], lead=[("bs", BRF, 0, 94, False), ("gt", RIFF, 0, 94, False), ("fz", third(RIFF), 0, 88, False), ("so", Q("r:4 | r:2 /E6:1 C#6:1 | r:4 | r:2 /A5 C#6 E6:1 | r:4 | r:2 /G6:1 E6:1 | r:4 | r:1 /E6:3"), 0, 80, False)], vel=1.07, crash=True)
s.end("A7", ("g1", "or"), 5)
s.own_drums = True; s.drums_over = -2; s.space = .8; s.ride = {"Verse 1": -1, "Verse 3, by the pound": -1, "Slide": 1}
s.feel = "rock"; s.tag = "singing, southern blues, gruff, warm, unhurried"; s.wet = .12
