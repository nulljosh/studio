from band import Song, track, kit
# A father's canoe hangs over the car for twenty-one years. A quick waltz: two picked guitars, bells, flute and oboe answering each other, a small choir singing the names of rivers.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":1" for k in t.split())  # a note with no length is one beat
D1 = {"K": "x...........", "X": "......x.....", "s": "x.o.x.o.x.o."}
D2 = {"K": "x.....x....." "x.........x.", "S": "......x....." "......x..g..", "T": "x...x...x...", "s": "x.oxx.oxx.ox"}
D3 = {"K": "x.....x....." "x...x.....x.", "S": "....x...x..." "....X...X.g.", "R": "x.x.x.x.x.x.", "T": "x...X...X...", "C": "x..........." "............" "............" "............"}
FILL = {"K": "x.....x.....", "S": "....x.x.xxxX", "2": "..x.........", "T": "x...x...x..."}
VC = "D | D | A/C# | A/C# | Bm7 | Bm7 | F#m7 | F#m7 | G | G | D/F# | D/F# | Em7 | Em7 | A7sus4 | A7"
V2C = "D | Dmaj7 | G | G | Bm7 | Bm7 | A | A | G | G | F#m7 | F#m7 | Em7 | G | A7sus4 | A7"
CC = "G | D/F# | Em7 | D | G | D/F# | A | A | Bm | F#m | G | D | Em7 | G | A7 | A7"
BC = "Bbmaj7 | Bbmaj7 | F | F | Gm7 | Gm7 | D | D | Bbmaj7 | Bbmaj7 | F | F | C | C | A7 | A7"
V1 = Q("F#5 D5:.5 E5:.5 D5 | A4 D5 F#5 | E5 C#5 A4 | C#5:2 r:.5 C#5:.5 | B4 D5 D5 | F#5 D5 B4 | C#5:3 | r:2.5 A4:.5 | B4 B4 D5 | G5 D5 B4 | A4 D5 D5 | F#5:2 r:.5 F#5:.5 | E5 G5 E5 | D5 B4 G4 | A4:3 | r:2.5 A4:.5")
V2 = Q("F#5:1.5 E5:.5 D5 | A5 F#5:.5 E5:.5 C#5 | D5:1.5 B4:.5 D5 | G5:2 r:.5 D5:.5 | F#5:1.5 D5:.5 B4 | D5:1.5 A4:.5 B4 | C#5:3 | r:2.5 C#5:.5 | D5:1.5 B4:.5 G4 | B4:1.5 D5:.5 G5 | F#5:1.5 E5:.5 C#5 | A4:2 A4:.5 C#5:.5 | B4:1.5 D5:.5 E5 | G5:1.5 D5:.5 B4 | D5:3 | r:2.5 D5:.5")
V3 = Q("D5 F#5 D5 | A5 F#5 D5 | E5:1.5 C#5:.5 E5 | A4:2 A4:.5 B4:.5 | D5 B4 D5 | F#5 D5 A4 | C#5:3 | r:2.5 C#5:.5 | D5:1.5 D5:.5 B4 | G4 B4 D5 | F#5 D5 A4 | D5:2 r:.5 D5:.5 | E5:1.5 D5:.5 B4 | G4 B4 E5 | D5:3 | r:2.5 E5:.5")
V4 = Q("D5 D5 A4 | F#4 A4 D5 | E5:1.5 C#5:.5 A4 | C#5:2 A4:.5 A4:.5 | B4 D5 B4 | F#5 D5 B4 | A4:3 | r:2.5 A4:.5 | B4 B4 G4 | D5 B4 G4 | F#4 A4 D5 | A4:2 r:.5 A4:.5 | B4 G4 B4 | D5 B4 E5 | D5:3 | r:2.5 D5:.5")
C1 = Q("G5:2 D5 | F#5 A5 F#5 | G5:1.5 E5:.5 B4 | D5:2 r:.5 D5:.5 | G5 B5 G5 | A5 F#5 D5 | E5:3 | r:2.5 E5:.5 | F#5:2 D5 | C#5 F#5 A5 | B5:1.5 A5:.5 G5 | F#5:2 F#5:.5 F#5:.5 | G5 E5 B4 | D5:2 B4 | C#5:3 | r:2 A4:.5 A4:.5")
C2 = Q("B5:2 G5 | A5 D6 A5 | B5:1.5 G5:.5 E5 | F#5:2 r:.5 F#5:.5 | D5 G5 B5 | D6 A5 F#5 | C#6:3 | r:2.5 B5:.5 | D6:2 B5 | A5 C#6 A5 | G5:1.5 B5:.5 D6 | A5:2 A5:.5 A5:.5 | B5 G5 E5 | G5:2 B5 | A5:3 | r:2.5 E5:.5")
C3 = Q("D5:2 B4 | D5 F#5 D5 | E5:1.5 G5:.5 B5 | A5:2 r:.5 A5:.5 | B5 D5 G5 | F#5 A5 D5 | C#5:3 | r:2.5 C#5:.5 | D5:2 F#5 | A5 F#5 C#5 | D5:1.5 G5:.5 B5 | D5:2 D5:.5 D5:.5 | E5 G5 B5 | B5:2 D5 | E5:3 | r:2.5 B5:.5")
C4 = Q("D6:2 B5 | A5 F#5 A5 | G5:1.5 B5:.5 G5 | A5:2 r:.5 A5:.5 | G5 D5 B5 | A5 D6 F#5 | E5:3 | r:2.5 A5:.5 | B5:2 F#5 | A5 C#6 F#5 | G5:1.5 D6:.5 B5 | A5:2 F#5:.5 F#5:.5 | G5 B5 G5 | D5:2 G5 | E5:3 | r:3")
BR = Q("D5 F5 D5 | A5 F5 D5 | C5 A4 C5 | F5:2 r:.5 F5:.5 | D5 Bb4 D5 | G5 F5 D5 | F#5:3 | r:2.5 D5:.5 | F5 D5 F5 | Bb5 A5 F5 | C5 F5 A5 | C5:2 C5:.5 C5:.5 | E5 G5 E5 | C5 E5 G5 | E5:3 | r:3")
FL = """A5:.5 F#5:.5 D5:.5 F#5:.5 A5:.5 D6:.5 | C#6:1 A5:.5 F#5:.5 E5:1 | D5:.5 G5:.5 B5:.5 D6:.5 B5:1 | r:1 G5:.5 A5:.5 B5:1 | A5:.5 F#5:.5 D5:.5 B4:.5 D5:1 | F#5:.5 A5:.5 B5:1.5 A5:.5 | E5:.5 A5:.5 C#6:.5 E6:.5 C#6:1 | A5:2 r:1 |
 B5:.5 D6:.5 B5:.5 G5:.5 D5:1 | G5:.5 B5:.5 D6:1.5 B5:.5 | C#6:.5 A5:.5 F#5:.5 E5:.5 F#5:1 | A5:1.5 C#6:.5 A5:1 | G5:.5 E5:.5 B4:.5 E5:.5 G5:1 | B5:.5 G5:.5 D5:.5 G5:.5 B5:1 | D6:1 A5:.5 E5:.5 D5:1 | E5:1 C#5:1 A4:1"""
OB = "F#5:2 E5:1 | F#5:1 A5:2 | B5:1.5 A5:.5 G5:1 | D5:3 | D5:2 F#5:1 | B5:2 A5:1 | A5:1.5 E5:.5 C#5:1 | E5:3 | D5:2 G5:1 | B5:2 G5:1 | F#5:1.5 C#5:.5 E5:1 | A5:3 | G5:2 E5:1 | D5:2 G5:1 | E5:1 D5:1 A4:1 | C#5:3"
AN = "r:3 | r:3 | r:3 | r:1 E5:.5 A5:.5 C#6:.5 A5:.5 | r:3 | r:3 | r:.5 A5:.5 F#5:.5 E5:.5 C#5:1 | r:3 | r:3 | r:3 | r:3 | r:1 A5:.5 D6:.5 A5:.5 F#5:.5 | r:3 | r:3 | r:.5 D5:.5 E5:.5 A5:.5 G5:1 | r:3"
AN2 = "r:3 | r:3 | r:3 | r:1 B5:.5 G5:.5 D5:1 | r:3 | r:3 | r:.5 C#5:.5 E5:.5 A5:.5 C#6:.5 A5:.5 | r:3 | r:3 | r:3 | r:3 | r:1 F#5:.5 E5:.5 C#5:1 | r:3 | r:3 | r:.5 G5:.5 A5:.5 D6:.5 A5:1 | r:3"
TP = "r:3 | r:3 | r:3 | A5:.5 F#5:.5 D5:1 r:1 | r:3 | r:3 | r:.5 E5:.5 A5:.5 C#6:.5 B5:.5 A5:.5 | E5:2 r:1 | r:3 | r:3 | r:3 | D5:.5 F#5:.5 A5:1 r:1 | r:3 | r:3 | r:.5 E5:.5 G5:.5 A5:.5 C#6:1 | A5:2 r:1"
s = Song("The Canoe in the Garage", 138, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Small Choir", 53, pan=.25, mix=-4), "ac": track("Acoustic Guitar", 25, pan=-.35, mix=-2), "ny": track("Second Guitar", 24, pan=.4, mix=-3), "fl": track("Flute", 73, pan=-.3, mix=-5), "ob": track("Oboe", 68, pan=.3, mix=-6),
    "tp": track("Trumpet", 56, pan=.15, mix=-6), "vb": track("Bells", 11, pan=.45, mix=-9), "pn": track("Piano", 0, pan=-.15, mix=-7), "ch": track("Choir Pad", 52, mix=-10), "bs": track("Bass", 33, mix=1), "dr": kit("Barn Kit", -3, gm=8)}, meter=3, swing=0, seed=2003, by="In the spirit of Sufjan Stevens")
P1 = [("ac", "R 2 1 3 2 1 || R 1 3 2 1 3")]; P2 = [("ny", "R 3 1 2 1 3 || R 2 3 1 3 2", 2)]; ST = [("ac", "D..uD.u.D.u." "D..uD.uuD.uu")]
VB = [("vb", "x...x...x..." "..x...x...x.", 2, 66, 81)]; PN = [("pn", "x...x...x...", 3, 57, 74, 1)]
B1 = "0:11:R || 0:7:R 8:4:5"; B2 = "0:4:R 4:4:5 8:4:O || 0:6:R 6:2:3 8:4:5 || 0:4:O 4:4:3 8:4:A"
HOOK = """Au Sable, Manistee, Black River, Pine
He said them like people he knew
Au Sable, Manistee, maybe July
And the front seat is saved for you"""
E = lambda t: " | ".join(["r:3"] * 15 + [t])
s.sec("Two guitars", "D | D | A/C# | A/C# | Bm7 | Bm7 | G | A7", pick=P1 + P2, lead=("vb", "F#5:1 A5:1 D6:1 | A5:3 | E5:1 A5:1 C#6:1 | A5:3 | D5:1 F#5:1 B5:1 | F#5:3 | G5:1 B5:1 D6:1 | C#6:3", 0, 58, False), vel=.8)
s.sec("Verse 1", VC, pick=P1, lead=("ld", V1), vel=.82, words="""Dad built a canoe from a kit in the mail
The winter that Grandpa was ill
It hung from the rafters on two yellow ropes
And some nights it moves in there still""")
s.sec("Verse 2", V2C, pick=P1 + P2, bass=B1, drums=D1, lead=[("ob", AN2, 0, 58, False), ("ld", V2)], vel=.87, words="""He'd sand it on Sundays with the radio low
The dust on his arms and his hair
He put in two seats and he varnished them twice
And he pencilled our names under there""")
s.sec("Chorus 1", CC, strum=ST, pick=P2, bass=B2, drums=D2, fill=FILL, comp=VB, lead=[("fl", TP, 0, 62, False), ("ld", C1)], harm=("bv", 84), vel=.99, words=HOOK)
s.sec("Verse 3", VC, pick=P1 + P2, bass=B1, drums=D1, comp=[("pn", "x...........", 3, 57, 74, 1)], lead=[("fl", AN, 0, 60, False), ("ld", V3)], vel=.88, words="""I was nine, I was twelve, I was gone to Detroit
There were bikes, there was snow on the floor
He parked underneath it for twenty-one years
He ducked when he opened the door""")
s.sec("Chorus 2", CC, strum=ST, pick=P2, bass=B2, drums=D3, fill=FILL, comp=VB + PN, hold=[("ch", 3, 57, 76, 66)], lead=[("tp", TP, 0, 72, False), ("ld", C2)], harm=("bv", 90), vel=1.04, words=HOOK)
s.sec("Bridge", BC, pick=P2, bass="0:12:R", hold=[("ch", 4, 53, 74, 62)], comp=[("pn", "x.....x.....", 3, 57, 74, 1)], lead=("ld", BR), vel=.84, words="""My sister said, sell it. The buyer had cash
He asked did it float. We said, well
He asked did it float, and we looked at the floor
And the truth is we never could tell""")
s.sec("Flute and oboe", V2C, pick=P1 + P2, bass=B2, drums=D3, fill=FILL, comp=VB + PN, hold=[("ch", 3, 57, 74, 52)], lead=[("ob", OB, 0, 72, False), ("fl", FL, 0, 88, False), ("ld", E("r:2 A4:.5 A4:.5"))], vel=1.0)
s.sec("Verse 4", VC, pick=P1, lead=("ld", V4), vel=.78, words="""So we tied it on top with the two yellow ropes
To the lake with the gas station sign
It floated. It leaked. I was up in the front
I bailed with his hat the whole time""")
LAST = """Au Sable, Manistee, Black River, Pine
I said them like people I knew
Au Sable, Manistee, first of July
And the back seat was saved for you"""
s.sec("Chorus 3", CC, pick=P1 + P2, bass=B1, drums=D1, comp=[("vb", "x...x...x...", 2, 66, 81)], hold=[("ch", 3, 57, 74, 60)], lead=("ld", C3), harm=("bv", 80), vel=.95, words=LAST)
s.sec("Everybody in", CC, strum=ST, pick=P2, bass=B2, drums=D3, fill=FILL, comp=VB + PN, hold=[("ch", 4, 57, 78, 76)], lead=[("tp", TP.replace("A5:.5 F#5:.5 D5:1", "D5:.5 F#5:.5 A5:1"), 0, 80, False), ("bv", C1.replace("A4:.5 A4:.5", "r:1"), 0, 84, False), ("ld", C4)], vel=1.07, crash=True, words=LAST)
s.sec("One guitar", "G | D/F# | Em7 | D | G | A7 | D | D", pick=P1, lead=("ob", "B5:2 G5:1 | A5:3 | G5:1 E5:1 B4:1 | D5:3 | D5:1 G5:1 B5:1 | E5:2 C#5:1 | D5:3 | F#5:3", 0, 60, False), vel=.72)
s.end("Dadd9", ("ac",), 6)
s.own_drums = True; s.drums_over = -3; s.space = 1.0; s.ride = {"Verse 4": -1, "Everybody in": 1}
s.feel = "pop"; s.tag = "singing, whispery, high, gentle, close"; s.wet = .14
