from band import Song, track, kit
# A boy, his father, a stick for the thorns and a basket that comes home empty. Three beats to the bar, an upright bass that wanders, flute, strings, and a voice that says go on until it means it.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......o..." "x.....o.....", "X": "....o.......", "R": "x...x.x.x.x." "x...x...x.x."}
D2 = {"K": "x.....x....." "x...x.....x.", "S": "....x...o..." "....x..g..o.", "R": "x...x.x.x.x.", "s": "x.x.x.x.x.x."}
D3 = {"K": "x.....x.x..." "x...x.....x.", "S": "....X...x..." "....X..g..x.", "R": "x.x.x.x.x.x.", "T": "....x...x...", "C": "x..........." "............" "............" "............"}
HUSH = {"s": "o...o.o.o...", "K": "o..........."}
FILL = {"K": "x.....x.....", "S": "x.x.xxX.X.XX"}
VC = "G | G | C/G | G | G | Bm7 | C | D | Em7 | Bm7 | C | G | Am7 | D | G | D7"
V4C = "Em7 | Bm7 | C | G | Em7 | Bm7 | C | D | Em7 | Bm7 | C | G | Am7 | D | G | D7"
CC = "C | D | G | Em7 | C | D | G | G7 | C | D | Bm7 | Em7 | Am7 | D | G | G"
V1 = """B4:1.5 G4:.5 B4:1 | D5:1.5 B4:.5 D5:1 | E5:1 C5:2 | r:3 | r:1 B4:1 D5:1 | F#5:1.5 D5:.5 B4:1 | E5:1 C5:2 | r:3 |
 r:2 B4:1 | D5:1.5 B4:.5 F#5:1 | E5:.5 G5:1.5 E5:.5 C5:.5 | D5:2 r:1 | r:1 A4:1 C5:1 | D5:1.5 A4:.5 F#4:1 | G4:2 r:1 | r:3"""
V2 = """G5:1.5 D5:.5 D5:1 | B5:1 G5:1 r:1 | E5:1.5 C5:1.5 | D5:2 r:1 | r:2 B4:1 | D5:1.5 B4:.5 D5:1 | G5:1.5 E5:.5 C5:1 | D5:2 r:1 |
 r:2 G4:1 | B4:1.5 D5:.5 F#5:1 | E5:.5 C5:.5 E5:1 G5:1 | D5:2 r:1 | r:1 C5:1 E5:1 | F#5:1.5 D5:.5 A4:1 | B4:1 G4:2 | r:3"""
V3 = """r:2 D5:1 | D5:1.5 B4:.5 D5:1 | G5:.5 E5:.5 C5:.5 E5:1.5 | D5:2 r:1 | r:1 B4:1 G5:1 | F#5:1 D5:.5 B4:1.5 | E5:2.5 r:.5 | r:3 |
 r:1 E5:1 G5:1 | D5:.5 F#5:1 D5:.5 B4:1 | E5:1 C5:.5 E5:1.5 | r:3 | r:1 E5:1 C5:1 | A4:1 D5:.5 D5:.5 F#5:1 | B4:2.5 r:.5 | r:3"""
V4 = """r:2 G4:1 | B4:1 D5:.5 B4:1 F#4:.5 | G4:.5 C5:1.5 G4:1 | B4:2 r:1 | r:1 E5:1 D5:1 | B4:1.5 F#4:.5 B4:1 | C5:1 G4:2 | A4:2 r:1 |
 r:1 G4:1 B4:1 | D5:1 B4:.5 B4:.5 F#5:1 | E5:.5 C5:.5 G5:1 E5:1 | r:3 | r:1 C5:1 A4:1 | D5:1.5 A4:.5 D5:1 | G4:2.5 r:.5 | r:3"""
V5 = """r:2 B4:1 | D5:1 D5:.5 G5:1.5 | E5:1 C5:1 E5:1 | D5:2 r:1 | r:1 D5:1 B4:1 | F#5:1.5 D5:.5 F#5:1 | G5:1.5 E5:1.5 | F#5:2 r:1 |
 r:1 B4:1 E5:1 | D5:.5 F#5:1.5 D5:1 | G5:1 E5:.5 C5:.5 E5:1 | r:3 | r:1 A4:1 C5:1 | D5:1 F#5:1 A5:1 | B5:1 G5:.5 D5:1.5 | r:3"""
C1 = """G5:2 E5:1 | A5:1.5 F#5:.5 D5:1 | B5:1 G5:1 D5:1 | r:3 | r:1 E5:1 G5:1 | A5:1 F#5:1 D5:1 | G5:2.5 r:.5 | r:3 |
 r:1 C5:1 E5:1 | F#5:1 A5:1.5 F#5:.5 | B5:1.5 A5:1.5 | G5:2 r:1 | E5:1 A5:2 | F#5:1 D5:2 | G5:2.5 r:.5 | r:3"""
C2 = """E5:2 G5:1 | F#5:1 A5:1 D6:1 | B5:1.5 G5:.5 B5:1 | r:3 | r:1 G5:1 C6:1 | A5:1.5 F#5:.5 A5:1 | B5:2.5 r:.5 | r:3 |
 r:1 E5:1 C5:1 | D5:1 F#5:1 A5:1 | D6:1.5 B5:1.5 | G5:2 r:1 | C6:1 E5:2 | D5:1 A5:2 | B5:2.5 r:.5 | r:3"""
C3 = """C6:2 G5:1 | D5:1 F#5:1 A5:1 | G5:1.5 B5:.5 D6:1 | r:3 | r:1 C6:1 G5:1 | F#5:1 A5:1 D6:1 | D6:2.5 r:.5 | r:3 |
 r:1 G5:1 E5:1 | A5:1 D6:1 A5:1 | F#5:1.5 B5:1.5 | E5:2 r:1 | A5:1 C6:2 | A5:1 F#5:2 | D5:2.5 r:.5 | r:3"""
VMC = "C | D | G | G | C | D | G | G | C | D | Bm7 | Em7 | Am7 | D | G | G"
VM = """E5:1 G5:2 | r:3 | B5:1 D5:2 | r:3 | G5:1.5 E5:.5 C5:1 | F#5:1 D5:2 | G5:1 B5:2 | D5:2 r:1 | C5:1 G5:1 E5:1 | A5:1.5 F#5:.5 D5:1 | r:3 | r:3 | E5:1 C6:2 | A5:1 F#5:2 | G5:3 | r:3"""
FL = Q("""D6:1 B5 D6 G6:1 | F#6 G6 D6 B5 G5:1 | E6:1 C6 E6 G6:1 | D6:2 r:1 | r G5 B5 D6 G6 B6 | A6:1 F#6 D6 B5:1 | C6 E6 G6 E6 C6 G5 | A5:2 r:1 |
 B5 E6 G6:1 F#6 E6 | D6:1 F#6 D6 B5:1 | C6:.33 D6:.33 E6:.34 G6:1 E6:1 | D6 B5 G5:1 r:1 | A5 C6 E6 G6 E6 C6 | D6 F#6 A6:1 F#6 D6 | B5 D6 G6:2 | r A6 F#6 D6 C6 A5""")
SX = Q("""r:3 | r:1 G5:1 D5:1 | r:3 | r B4 D5 G5 B5:1 | A5:.25 B5:.25 A5 G5:1 D5:1 | r:3 | E5 G5 C6:2 | A5 F#5 D5:1 r:1 |
 G5:1.5 B5 E5:1 | r:3 | E5 G5 C6 E6 D6 C6 | B5:1 G5:1 D5:1 | C6:1.5 A5 E5:1 | F#5 A5 D6:2 | D6 B5 G5 B5 D5:1 | F#5:1 A5:1 C6:1""")
AF = Q("r:3 | r:3 | r:3 | r D6 B5 G5 D5:1 | r:3 | r:3 | r:3 | r A5 F#5 D5 A5:1 | r:3 | r:3 | r:3 | r B5 D6 G6 D6:1 | r:3 | r:3 | r B5 G5 D5 B4:1 | r C5 F#5 A5 C6:1")
AF2 = Q("r:3 | r:3 | r:1 G5 C6 E6:1 | r:1 D6 B5 G5:1 | r:3 | r:3 | r:3 | F#5 A5 D6:1 A5:1 | r:3 | r:3 | r:3 | r:3 | r:3 | r:3 | r:1 G5 B5 D6 G6 | r F#6 D6 C6 A5:1")
STR = "E5:3 | F#5:3 | D5:3 | G5:1 B5:1 D6:1 | E6:3 | D6:3 | B5:3 | r:1 D6:1 F6:1 | E6:3 | D6:3 | F#5:3 | B5:1 G5:1 E5:1 | C6:3 | A5:3 | B5:3 | D5:1 G5:1 B5:1"
s = Song("Basket of Blackberries", 128, {
    "ld": track("The Tune", 54, mix=0), "ac": track("Acoustic Guitar", 25, pan=-.4, mix=-2), "g2": track("Nylon Guitar", 24, pan=.4, mix=-5), "fl": track("Flute", 73, pan=.3, mix=-4), "sx": track("Saxophone", 65, pan=-.2, mix=-5), "vb": track("Vibraphone", 11, pan=.45, mix=-9),
    "st": track("Strings", 48, pan=.1, mix=-6), "bv": track("Voices", 53, pan=.25, mix=-8), "or": track("Organ", 16, pan=-.3, mix=-10), "bs": track("Upright Bass", 32, mix=3), "dr": kit("Speakeasy Kit", -2, gm=32)}, swing=.12, unit=8, meter=3, seed=1970, by="In the spirit of Van Morrison")
A1 = [("ac", "D...d.u.d.u." "D...d.uuD.u.")]; A2 = [("ac", "D.u.D.uuD.u." "D.uuD.u.D.uu")]; A0 = [("ac", "D.......d.u." "D...........")]
PK = [("g2", "R 3 2 1 2 3 || R 2 3 1 3 2 || R 3 1 2 1 3")]; VB = [("vb", "x.....o....." "....o...x...", 3, 60, 77)]
B1 = "0:4:R 4:4:5 8:4:O || 0:6:R 6:2:3 8:4:5 || 0:4:O 4:4:5 8:2:3 10:2:A || 0:8:R 8:4:A"; B2 = "0:4:R 4:2:5 6:2:6 8:4:O || 0:4:R 4:4:3 8:2:5 10:2:A || 0:2:R 2:2:5 4:4:O 8:4:5 || 0:4:R 4:2:3 6:2:5 8:2:6 10:2:A"
s.sec("Down the lane", "G | C/G | G | D7 | G | C/G | G | D7", strum=A0, pick=PK, bass="0:11:R", drums=HUSH, lead=("fl", Q("r:3 | r G5 C6:1 E6:1 | D6:2 B5 G5 | A5:2 r:1 | r B5 D6:1 G6:1 | E6 C6 G5:1 C6:1 | B5:1.5 G5 D5:1 | r:3"), 0, 72, False), vel=.8)
s.sec("Verse 1", VC, strum=A1, bass=B1, drums=D1, lead=("ld", V1), vel=.84, words="""Down the back lane in September
With a basket on my arm
My father bent the thorns with a stick
And kept me out of harm""")
s.sec("Verse 2", VC, strum=A1, pick=PK, bass=B2, drums=D1, fill=FILL, lead=[("fl", AF, 0, 62, False), ("ld", V2)], vel=.88, words="""One for the basket, one for me
And one for the road in between
My hands were blue as a Sunday suit
And the basket came home clean""")
HOOK = "Oh, a basket of blackberries\nAnd the light nearly gone\nHe said, there's plenty higher up\nGo on, now, go on"
CH = dict(strum=A2, bass=B2, fill=FILL, crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=D2, comp=VB, lead=[("st", STR, 0, 68, False), ("ld", C1)], harm=("bv", 72), vel=1.0, **CH)
s.sec("Verse 3", VC, strum=A1, pick=PK, bass=B1, drums=D2, comp=VB, lead=[("sx", SX.replace("G5:1.5 B5:.5 E5:1", "r:3").replace("A5:.25 B5:.25 A5:.5 G5:1 D5:1", "r:3").replace("E5:.5 G5:.5 C6:2", "r:3"), 0, 58, False), ("ld", V3)], vel=.9, words="""My mother looked in at the bottom
She looked in at my teeth
She said, the birds must be terrible
On that hedge down by the heath""")
s.sec("Chorus 2", CC, drums=D3, comp=VB, hold=[("or", 3, 57, 74, 60)], lead=[("st", STR.replace("E5:3 | F#5:3", "G5:3 | A5:3").replace("C6:3 | A5:3", "E6:3 | D6:3"), 0, 74, False), ("ld", C2)], harm=("bv", 78), vel=1.04, **CH)
s.sec("Flute and saxophone", VC, strum=A2, pick=PK, bass=B2, drums=D3, fill=FILL, hold=[("st", 3, 57, 76, 58)], lead=[("sx", SX, 0, 78, False), ("fl", FL, 0, 90, False)], vel=1.0)
s.sec("Verse 4, by the window", V4C, strum=A0, bass="0:11:R", drums=HUSH, lead=[("vb", "r:3 | r:3 | r:3 | D5:1 B4:1 G4:1 | r:3 | r:3 | r:3 | F#5:1 D5:1 A4:1 | r:3 | r:3 | r:3 | G5:1 D5:1 B4:1 | r:3 | r:3 | r:3 | A5:1 F#5:1 C5:1", 0, 50, False), ("ld", V4)], vel=.75, words="""He's eighty-five and he's resting now
In a chair by the window pane
So I went down the lane in his big coat
With the stick, in the rain""")
s.sec("Verse 5", VC, strum=A1, pick=PK, bass=B1, drums=D1, fill=FILL, hold=[("st", 3, 55, 74, 48)], lead=[("fl", AF2, 0, 60, False), ("ld", V5)], vel=.87, words="""I set the basket on his knees
There were nine of them, maybe ten
He looked at me, he looked at my teeth
And he said, go back down again""")
s.sec("Chorus 3", CC, drums=D3, comp=VB, hold=[("or", 4, 57, 76, 66)], lead=[("st", STR, 0, 80, False), ("fl", AF.replace("r:.5 A5:.5 F#5:.5 D5:.5 A5:1", "r:.5 F5:.5 G5:.5 B5:.5 D6:1").replace("r:.5 D6:.5 B5:.5 G5:.5 D5:1", "r:.5 E5:.5 G5:.5 B5:.5 D6:1").replace("r:.5 B5:.5 D6:.5 G6:.5 D6:1", "r:.5 E6:.5 D6:.5 B5:.5 G5:1").replace("r:.5 C5:.5 F#5:.5 A5:.5 C6:1", "r:.5 D5:.5 G5:.5 B5:.5 D6:1"), 0, 72, False), ("ld", C3)], harm=("bv", 84), vel=1.08, **CH)
s.sec("Go on", VMC, strum=A2, pick=PK, bass=B2, drums=D3, fill=FILL, comp=VB, hold=[("or", 3, 57, 74, 60)], lead=[("bv", "r:3 | F#5:1 A5:2 | r:3 | D5:1 G5:2 | r:3 | r:3 | r:3 | D5:1 G5:2 | r:3 | r:3 | D5:1 F#5:2 | E5:1 G5:2 | r:3 | r:3 | r:3 | D5:1 B5:2", 0, 84, False), ("sx", "r:3 | r:3 | r:3 | r:3 | r:3 | r:3 | r:3 | r:1 G5:.5 B5:.5 D6:1 | r:3 | r:3 | F#5:.5 B5:.5 D6:1 B5:1 | G5:.5 B5:.5 E6:2 | r:3 | r:3 | B5:.5 D6:.5 G6:1.5 D6:.5 | B5:.5 G5:.5 D5:2", 0, 78, False), ("ld", VM)], vel=1.02, words="""Go on (go on), go on (go on)
One for the basket, one for me
There's plenty higher up
Go on, now, go on""")
s.end("G", ("ac", "g2"), 6)
s.own_drums = True; s.drums_over = -4; s.space = .9; s.ride = {"Verse 1": -1, "Verse 4, by the window": -1, "Chorus 3": 1}
s.feel = "jazz"; s.tag = "singing, soulful, Irish, growling and soft, free phrasing"; s.wet = .16
