from band import Song, track, kit
# Mama's flour tin and what the money in it was for. Two beats to the bar, fiddle, a flat-picked guitar, high harmony, and one verse with almost nothing under it.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x.......", "X": "....x.......x...", "H": "..x...x...x...x."}
D2 = {"K": "x.......x.......", "S": "..g.x.g...g.x.g." "..g.x.g.g.g.x.gg", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.......x.....x." "x.......x...x...", "S": "g.g.X.g.g.g.X.gg" "g.g.X.ggg.g.X.xg", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x...", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.......x.......", "S": "g.g.X.g.x.x.xxxX", "H": "x.x.x.x."}
VC, V2C = "G | G | C | G | G | Em | A7 | D7", "G | Bm | C | G | Em | G/D | C | D7"
CC, UP, V5C = "G | C | G | D7 | C | G/B | A7 D7 | G", "A | D | A | E7 | D | A/C# | B7 E7 | A", "Em | C | G | D | Em | C | Am7 | D7"
V1 = Q("D5:1 B4 A4 G4:1 B4 D5 | D5 D5 B4 A4 G4:1 r:1 | E4 G4 C5 C5 E5 C5 G4 C5 | D5:2 r:2 | B4 D5 D5 B4 G5:1 D5 B4 | E5:1 B4 D5 G4:1 r:1 | E5 C#5 A4 C#5 E5 C#5 A4 C#5 | D5:2 r:2")
V2 = Q("D5 G5 G5 D5 B4:1 B4 D5 | F#5:1 D5 B4 F#4:1 r:1 | C5 C5 E5 C5 G5:1 E5 C5 | D5:2 r:2 | B4 E5 E5 D5 B4:1 G4 B4 | D5:1 B4 A4 B4:1 r:1 | E5 D5 C5 C5 E5 C5 G4 C5 | A4:2 r:2")
V3 = Q("B4 D5 D5 G5 D5:1 B4 D5 | G5:1 D5 B4 D5:1 r:1 | C5 C5 E5 E5 C5 G4 C5 E5 | D5:2 r:2 | D5 B4 D5 D5 G5:1 D5 B4 | G4:1 B4 D5 E5:1 r:1 | C#5 E5 E5 C#5 A4:1 C#5 E5 | D5:2 r:2")
V4 = Q("B4 B4 D5 D5 B4 G5 D5 B4 | F#5:1 D5 F#5 B4:1 r:1 | G4 C5 C5 E5 G5:1 E5 C5 | B4:2 r:2 | E5 G5 G5 E5 B4:1 E5 G5 | D5:1 B4 D5 G5:1 r:1 | C5 D5 E5 E5 C5 G5 E5 C5 | D5:2 r:2")
V5 = Q("B4 E5 E5 D5 B4:1 G4 B4 | C5:1 C5 B4 G4:1 r:1 | D5 D5 D5 B4 G4:1 B4 D5 | A4:2 r:2 | B4 B4 E5 E5 G5 E5 B4 E5 | G5:1 E5 D5 C5:1 r:1 | A4 C5 E5 C5 A4 C5 E5 C5 | D5:3 r:1")
C1 = Q("G5:1 D5 B4 D5:1 B4 D5 | E5:1 C5 D5 G5:1 r:1 | D5:1 D5 B4 G4:1 B4 D5 | F#5:1 D5 C5 A4:1 r:1 | E5:1 E5 C5 G5:1 E5 C5 | D5:1 B4 D5 G5:1 r:1 | E5 E5 C#5 E5 F#5 D5 A4 C5 | B4:1 B4 A4 G4:1 r:1")
C2 = Q("B5:1 G5 D5 G5:1 D5 G5 | G5:1 E5 G5 C6:1 r:1 | B5:1 G5 D5 B4:1 D5 G5 | A5:1 F#5 D5 F#5:1 r:1 | G5:1 E5 G5 C6:1 G5 E5 | D5:1 G5 B5 D6:1 r:1 | C#5 E5 A5 G5 F#5 A5 F#5 D5 | G5:1 D5 B4 G4:1 r:1")
C3 = Q("A5:1 E5 C#5 E5:1 C#5 E5 | F#5:1 A5 F#5 D5:1 r:1 | C#5:1 E5 A5 C#6:1 A5 E5 | B5:1 G#5 E5 B4:1 r:1 | D5 F#5 F#5 A5 D6:1 A5 F#5 | E5:1 C#5 E5 A5:1 r:1 | D#5 F#5 B5 A5 G#5 B5 G#5 E5 | A5:1 E5 C#5 A4:1 r:1")
C4 = Q("E5:1 A5 C#6 A5:1 E5 A5 | A5:1 F#5 A5 D6:1 r:1 | A5:1 C#6 A5 E5:1 C#5 E5 | G#5:1 B5 G#5 E5:1 r:1 | F#5 A5 A5 F#5 D5:1 F#5 A5 | C#6:1 A5 C#6 E5:1 r:1 | B5 A5 F#5 D#5 E5 G#5 B5 D6 | C#6:1 C#6 B5 A5:1 r:1")
F1 = """G5:.5 B5:.25 A5:.25 G5:.5 D5:.5 B4:.25 D5:.25 G5:.5 B5:1 | A5:.25 B5:.25 A5:.5 G5:.5 E5:.5 D5:1 r:1 | C5:.5 E5:.25 G5:.25 C6:.5 G5:.5 E5:.5 G5:.5 C6:1 | B5:.5 G5:.5 D5:.25 E5:.25 D5:.5 B4:1 r:1"""
F2 = """/D6:.5 B5:.25 G5:.25 B5:.5 D6:.5 G5:.5 B5:.5 D6:1 | E6:.5 C6:.25 G5:.25 C6:.5 E6:.5 /C6:1 G5:1 | B5:.25 C6:.25 B5:.5 G5:.5 D5:.5 B4:.5 D5:.5 G5:1 | F#5:.5 A5:.25 C6:.25 D6:.5 A5:.5 F#5:1 r:1 |
 E5:.25 G5:.25 C6:.5 E6:.5 C6:.5 G5:.5 E5:.5 C6:1 | D6:.5 B5:.25 G5:.25 D5:.5 G5:.5 B5:1 D6:1 | C#6:.5 A5:.25 E5:.25 G5:.5 E5:.5 F#5:.25 A5:.25 C6:.5 A5:.5 F#5:.5 | G5:.5 B5:.25 A5:.25 G5:.5 D5:.5 G5:1 r:1"""
G2 = """G4:.5 B4:.25 D5:.25 G5:.5 D5:.5 B4:.25 D5:.25 B4:.5 G4:1 | F#4:.5 B4:.25 D5:.25 F#5:.5 D5:.5 B4:.5 F#4:.5 B4:1 | C5:.25 D5:.25 E5:.5 G5:.5 E5:.5 C5:.25 E5:.25 G5:.5 C6:1 | B5:.5 G5:.25 D5:.25 B4:.5 D5:.5 G5:1 r:1 |
 E5:.25 G5:.25 B5:.5 G5:.5 E5:.5 B4:.5 E5:.5 G5:1 | D5:.5 G5:.25 A5:.25 B5:.5 G5:.5 D5:.5 B4:.5 D5:1 | E5:.5 C5:.25 E5:.25 G5:.5 C6:.5 A5:.25 G5:.25 E5:.5 C5:1 | D5:.5 F#5:.25 A5:.25 C6:.5 A5:.5 F#5:.5 D5:.5 A4:1"""
AN = "r:4 | r:3 D5:.25 G5:.25 B5:.5 | r:4 | r:2.5 B5:.25 A5:.25 G5:.5 D5:.5 | r:4 | r:3 G5:.25 E5:.25 B4:.5 | r:4 | r:2.5 F#5:.25 A5:.25 C6:.5 A5:.5"
AN2 = "r:4 | r:3 F#5:.25 D5:.25 B4:.5 | r:4 | r:2.5 D5:.25 E5:.25 G5:.5 B5:.5 | r:4 | r:3 B5:.25 G5:.25 D5:.5 | r:4 | r:2.5 A5:.25 F#5:.25 D5:.5 C5:.5"
s = Song("Mama's Egg Money", 126, {
    "ld": track("The Tune", 54, mix=0), "bv": track("High Harmony", 53, pan=.3, mix=-3), "vi": track("Fiddle", 40, pan=.3, mix=-2), "fp": track("Lead Flat Picked Guitar", 25, pan=-.3, mix=-2), "ac": track("Acoustic Guitar", 25, pan=-.4, mix=-3), "ny": track("Autoharp Guitar", 24, pan=.4, mix=-6),
    "pn": track("Piano", 1, pan=-.2, mix=-7), "st": track("Strings", 48, pan=.1, mix=-11), "bs": track("Upright Bass", 32, mix=2), "dr": kit("Barn Kit", -3, gm=8)}, swing=.05, seed=1971, by="In the spirit of Dolly Parton")
A1 = [("ac", "p...D...p...D.u." "p...D.u.p...D.uu")]; A2 = [("ac", "p...D.uup...D.uu" "p..uD.u.p..uD.uu")]; PN = [("pn", "....x.......x...", 3, 60, 77)]; NY = [("ny", "R 2 1 3 2 1 3 2 || R 1 3 2 1 3 2 1", 2)]
B1 = "0:7:R 8:7:5 || 0:7:R 8:4:5 12:4:A"; B2 = "0:7:R 8:7:5 || 0:4:R 4:4:3 8:4:5 12:4:A || 0:7:O 8:7:5 || 0:7:R 8:4:3 12:4:5"
HOOK = """Mama's egg money, two bits and a dime
Forty-one hens and a whole lot of time
Ask her what for and she'd tell you it's rain
Then she'd lick on her thumb and she'd count it again"""
s.sec("Fiddle", "G | G | C | G", strum=A1, bass=B1, lead=("vi", F1, 0, 90, False), vel=.9)
s.sec("Verse 1", VC, strum=A1, bass=B1, lead=("ld", V1), vel=.84, words="""Mama kept a flour tin up over the stove
With the egg money folded up small
A dime and a quarter, a dollar in spring
And she never said what for at all""")
s.sec("Verse 2", V2C, strum=A1, bass=B1, drums=D1, lead=[("fp", AN2, 0, 62, False), ("ld", V2)], vel=.88, words="""My shoes had a hole you could look through at church
I said, Mama, what's in there for
She said, that's for rain, and she set the lid on
And she went for to sweep off the floor""")
s.sec("Chorus 1", CC, strum=A2, bass=B2, drums=D2, fill=FILL, comp=PN, lead=("ld", C1), harm=("bv", 86), vel=1.0, words=HOOK)
s.sec("Fiddle tune", CC, strum=A2, bass=B2, drums=D3, fill=FILL, comp=PN, lead=("vi", F2, 0, 96, False), vel=1.0)
s.sec("Verse 3", VC, strum=A1, bass=B1, drums=D1, lead=[("vi", AN, 0, 60, False), ("ld", V3)], vel=.88, words="""The June I was grown there's a knock at my door
And a ticket laid out on my bed
One way out to Nashville, a sandwich in wax
It looks like it's raining, she said""")
s.sec("Verse 4", V2C, strum=A2, bass=B1, drums=D2, pick=NY, lead=[("fp", AN2, 0, 66, False), ("ld", V4)], vel=.92, words="""So I sang in the lounges, I sang in the fairs
I mailed a check home every week
She wrote me, the new roof is holding up fine
And the roof, I found out, had a leak""")
s.sec("Chorus 2", CC, strum=A2, bass=B2, drums=D3, fill=FILL, comp=PN, lead=("ld", C2), harm=("bv", 92), vel=1.04, words=HOOK)
s.sec("Guitar", V2C, strum=A2, bass=B2, drums=D2, fill=FILL, lead=("fp", G2, 0, 98, False), hold=[("vi", 1, 67, 79, 44)], vel=.98)
s.sec("Verse 5", V5C, pick=NY, hold=[("st", 3, 55, 74, 58)], lead=("ld", V5), vel=.76, words="""I came home in April to close up the house
I lifted that tin from the shelf
There was every last check that I ever had sent
With a note: Buy some shoes for yourself""")
LAST = """Mama's egg money, two bits and a dime
Forty-one hens and a whole lot of time
I've got it up over the stove in the rain
And I lick on my thumb and I count it again"""
s.sec("Chorus 3, up a tone", UP, strum=A2, bass=B2, drums=D2, fill=FILL, comp=PN, hold=[("st", 3, 57, 76, 60)], lead=("ld", C3), harm=("bv", 90), vel=1.03, crash=True, words=LAST)
s.sec("Chorus 4", UP, strum=A2, bass=B2, drums=D3, fill=FILL, comp=PN, hold=[("st", 3, 57, 78, 66)], lead=[("vi", "r:4 | r:3 A5:.25 F#5:.25 D5:.5 | r:4 | r:3 E5:.25 G#5:.25 B5:.5 | r:4 | r:3 C#5:.25 E5:.25 A5:.5 | r:4 | r:3 E5:.5 A5:.5", 0, 78, False), ("ld", C4)], harm=("bv", 94), vel=1.08, words=LAST)
s.sec("Fiddle, last time", "A | D | A E7 | A", strum=A2, bass=B2, drums=D3, fill=FILL, comp=PN, lead=("vi", "A5:.5 C#6:.25 B5:.25 A5:.5 E5:.5 C#5:.25 E5:.25 A5:.5 C#6:1 | D6:.5 A5:.25 F#5:.25 A5:.5 D6:.5 F#5:1 A5:1 | C#6:.25 D6:.25 C#6:.5 A5:.5 E5:.5 G#5:.5 B5:.5 E5:1 | A5:1 E5:.5 C#5:.5 A5:2", 0, 94, False), vel=1.0)
s.end("A", ("ac", "ny"), 5)
s.own_drums = True; s.drums_over = -3; s.space = .7; s.ride = {"Verse 5": -1, "Chorus 4": 1}
s.feel = "pop"; s.tag = "singing, bright, clear, mountain country, smiling through it"; s.wet = .1
