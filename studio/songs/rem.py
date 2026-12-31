from band import Song, track, kit
# The water tower has the town's name on it, spelled wrong. Twenty years later so does everything else. The twelve string never strums, the bass sings, and a second voice says something different underneath.
D1 = {"K": "x.....x.x......." "x.....x.x.x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x.x....." "x..x....x.x....." "x.....x.x.x....." "x..x..x.x.....x.", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X..g....X.x.", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x...", "O": "................" "..............x."}
D3 = {**D2, "T": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
DOWN = {"3": "x.....x.....x..." "x.....x...x.....", "T": "....x.......x..."}
FILL = {"K": "x.....x.x.......", "S": "....X...x.xxX.XX", "2": "..........x.....", "3": ".............x.."}
VC, CC, BC = "Em7 | G | Am7 | C | Em7 | G | C | D", "C | G | D | Em7 | C | G | Am7 | D", "Am7 | Bm7 | C | D | Am7 | Bm7 | Fmaj7 | D"
V1 = """r:.5 B4:.5 E5:.5 D5:.5 B4:1 G4:.5 A4:.5 | B4:.5 B4:.5 D5:.5 B4:.5 r:2 | r:1 A4:.5 C5:.5 E5:1 C5:1 | G4:.5 E4:1.5 r:2 | r:.5 G4:.5 B4:.5 B4:.5 E5:.5 D5:.5 B4:1 | D5:.5 D5:.5 G5:.5 D5:1.5 r:1 | r:.5 E5:.5 E5:.5 C5:.5 G4:.5 A4:.5 C5:1 | D5:3 r:1"""
V2 = """r:.5 E5:.5 G5:.5 E5:.5 D5:1 B4:.5 D5:.5 | B4:.5 D5:.5 G4:1 r:2 | r:.5 C5:.5 E5:.5 D5:.5 C5:.5 A4:.5 E5:1 | G5:2 r:2 | r:.5 B4:.5 B4:.5 D5:.5 G5:.5 E5:.5 D5:1 | B4:.5 A4:.5 G4:1.5 r:1.5 | r:.5 G4:.5 C5:.5 D5:.5 E5:.5 G5:.5 E5:1 | F#5:3 r:1"""
V3 = """G4:.5 A4:.5 B4:.5 B4:.5 E5:1 D5:.5 B4:.5 | D5:.5 B4:.5 G4:1.5 r:1.5 | r:1 C5:.5 C5:.5 A4:1 G4:.5 A4:.5 | C5:2 r:2 | r:.5 D5:.5 E5:.5 D5:.5 G5:.5 F#5:.5 E5:1 | D5:.5 G5:2 r:1.5 | r:.5 E5:.5 C5:.5 C5:.5 G5:.5 E5:.5 C5:1 | A4:3 r:1"""
H = "r:.5 G4:.5 C5:.5 E5:.5 G5:2 | r:.5 D5:.5 D5:.5 B4:.5 G4:2 | r:.5 A4:.5 D5:.5 D5:.5 F#5:.5 E5:.5 D5:1 | B4:.5 D5:.5 E5:2 r:1"
C1 = H + " | r:.5 E5:.5 G5:.5 E5:.5 G5:2 | G5:.5 D5:.5 B4:.5 D5:.5 B4:2 | r:.5 C5:.5 E5:.5 E5:.5 G5:.5 E5:.5 C5:1 | A4:.5 B4:.5 D5:2 r:1"
C2 = H + " | r:.5 G5:.5 G5:.5 E5:.5 C5:2 | D5:.5 G5:.5 B5:.5 G5:.5 D5:2 | r:.5 E5:.5 A5:.5 G5:.5 E5:.5 C5:.5 E5:1 | F#5:.5 E5:.5 D5:2 r:1"
C3 = "r:.5 E5:.5 G5:.5 G5:.5 C6:2 | r:.5 B5:.5 G5:.5 D5:.5 B4:2 | r:.5 D5:.5 F#5:.5 A5:.5 F#5:.5 E5:.5 D5:1 | G5:.5 F#5:.5 E5:2 r:1 | r:.5 G5:.5 E5:.5 G5:.5 C6:1.5 G5:.5 | B5:.5 G5:.5 D5:.5 E5:.5 G5:2 | r:.5 E5:.5 C5:.5 E5:.5 A5:.5 G5:.5 E5:1 | D5:.5 E5:.5 D5:3"
BR = """r:.5 E4:.5 A4:1 C5:.5 B4:.5 A4:1 | F#4:.5 A4:.5 B4:2 r:1 | r:.5 G4:.5 C5:1 E5:.5 D5:.5 C5:1 | A4:.5 B4:.5 D5:2 r:1 | r:.5 C5:.5 E5:.5 E5:.5 G5:1 E5:.5 D5:.5 | D5:.5 A4:.5 F#4:2 r:1 | r:.5 A4:.5 C5:.5 E5:.5 F5:1 E5:.5 C5:.5 | A4:.5 D5:2.5 r:1"""
RF = """E5:.5 B4:.5 D5:.5 G4:.5 B4:.5 E5:.5 D5:1 | D5:.5 G4:.5 B4:.5 D5:.5 G5:.5 F#5:.5 D5:1 | E5:.5 A4:.5 C5:.5 E5:.5 A5:.5 G5:.5 E5:.5 C5:.5 | G5:.5 C5:.5 E5:.5 D5:.5 C5:.5 G4:.5 E5:1 | B5:.5 G5:.5 E5:.5 D5:.5 B4:.5 D5:.5 E5:1 | D5:.5 B4:.5 G5:.5 D5:.5 B4:.5 A4:.5 G4:1 | E5:.5 G5:.5 C5:.5 E5:.5 D5:.5 E5:.5 G5:1 | F#5:.5 D5:.5 A4:.5 D5:.5 E5:.5 D5:.5 A4:1"""
SO = """/B5:.5 G5:.5 E5:.5 G5:.5 D5:.5 E5:.5 G5:1 | B5:.5 D6:.5 B5:.5 G5:.5 /A5:.5 G5:.5 D5:1 | C5:.5 E5:.5 A5:.5 C6:.5 B5:.5 A5:.5 G5:1 | /E5:1 G5:.5 C6:.5 G5:1 E5:1 | E6:.5 D6:.5 B5:.5 G5:.5 B5:.5 G5:.5 E5:1 | G5:.5 D5:.5 G5:.5 B5:.5 D6:1 B5:1 | C6:.5 B5:.5 G5:.5 E5:.5 G5:.5 A5:.5 C6:1 | /A5:1 F#5:.5 A5:.5 D5:2"""
# the second voice has its own words and never waits for the first
O1 = "E4:3 r:1 | D4:1.5 B3:.5 D4:2 | F#4:3 r:1 | G4:1.5 E4:.5 B3:2 | G4:3 r:1 | D4:1 G4:1 B4:2 | A4:1.5 G4:.5 E4:2 | F#4:3 r:1"
O2 = "G4:2 C5:2 | B4:1.5 A4:.5 G4:2 | A4:2 F#4:2 | G4:1 B4:1 G4:2 | C5:2 G4:2 | B4:1.5 G4:.5 D4:2 | E4:1 A4:1 C5:2 | A4:3 r:1"
s = Song("They Spelled It Wrong", 126, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Backing Voices", 53, pan=.25, mix=-7), "v2": track("The Other Voice", 52, pan=-.3, mix=-5), "ac": track("Twelve String", 25, pan=-.45, mix=-3), "g1": track("Jangle Guitar", 27, pan=.45, mix=-3), "so": track("Lead Guitar", 26, pan=.15, mix=-2),
    "pn": track("Piano", 0, pan=-.15, mix=-8), "bs": track("Bass", 33, mix=3), "dr": kit("Portland Kit", 0, gm=8)}, swing=.02, seed=1983, by="In the spirit of R.E.M.")
B1 = "0:3:R 4:2:5 6:2:O 8:3:5 12:2:3 14:2:5 || 0:2:O 2:2:5 4:4:3 8:2:R 10:2:2 12:2:3 14:2:A || 0:3:R 4:2:3 6:2:5 8:4:O 12:2:7 14:2:5 || 0:4:3 4:2:5 6:2:O 8:2:5 10:2:3 12:2:2 14:2:A"
B2 = "0:2:R! 2:2:R 4:2:3 6:2:5 8:2:O 10:2:O 12:2:5 14:2:3 || 0:2:R! 2:2:R 4:2:5 6:2:3 8:2:R 10:2:3 12:2:5 14:2:A || 0:2:R! 2:2:5 4:2:O 6:2:5 8:2:3 10:2:5 12:2:3 14:2:2 || 0:2:R! 2:2:R 4:2:3 6:2:3 8:2:5 10:2:6 12:2:5 14:2:A"
P1 = [("ac", "R 3 2 1 2 3 1 2 || R 2 3 1 2 1 3 2")]; P2 = P1 + [("g1", "1 2 3 2 1 3 2 3 || 2 1 3 2 1 2 3 1 || 1 3 2 1 3 2 1 2 || 3 2 1 2 3 1 2 1", 5)]
ST = [("ac", "D...D.uuD.uuD.uu")]
s.sec("Twelve string", VC, drums=DOWN, fill=FILL, bass="0:6:R 8:6:5", pick=P1, lead=("so", RF, 0, 72, False), vel=.82)
s.sec("Verse 1", VC, drums=D1, bass=B1, pick=P1, lead=("ld", V1), vel=.86, words="""They put our name on the water tower
In letters ten feet tall
And the painter used one E too many
And nobody looked at all""")
HOOK = "They spelled it wrong, they spelled it wrong\nYou can see it from the county line\nThey spelled it wrong and it's up there now\nAnd the paint is good till ninety-nine"
CH = dict(fill=FILL, bass=B2, harm=("bv", 74), crash=True)
s.sec("Chorus 1", CC, drums=D2, pick=P2, strum=ST, lead=[("v2", O1, 0, 72, False), ("ld", C1)], vel=.99, words=HOOK, **CH)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B1, pick=P2, lead=("ld", V2), vel=.89, words="""The mayor said he'd fix it Monday
But the ladder went to the fair
And the painter's boy was in my class
And he couldn't look up there""")
s.sec("Chorus 2", CC, drums=D2, pick=P2, strum=ST, lead=[("v2", O2, 0, 74, False), ("ld", C2)], vel=1.02, words=HOOK, **CH)
s.sec("Trucker", BC, drums=DOWN, fill=FILL, bass="0:8:R 8:7:5 || 0:6:R 6:4:3 10:5:5", pick=[("g1", "R 1 2 3 1 2 3 2 || R 2 1 3 2 1 2 3")], lead=("ld", BR), hold=[("v2", 3, 55, 72, 52)], comp=[("pn", "x...............", 3, 57, 74)], vel=.76, words="""A trucker stopped to use the phone
He read it out, he read it slow
He said it like it's written there
And we all said, I guess it's so""")
s.sec("Guitar", VC, drums=D3, fill=FILL, bass=B2, strum=ST, pick=[P2[1]], lead=("so", SO, 0, 84, False), comp=[("pn", "x...x...x...x...", 3, 60, 76)], vel=1.0, crash=True)
s.sec("Verse 3", VC, drums={"K": "x.......x.......", "T": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}, fill=FILL, bass="0:6:R 6:2:5 8:6:3 14:2:A", pick=P1, lead=("ld", V3), vel=.84, words="""Now it's on the bank and on the school bus
It's on the fire truck door
And the painter's boy is mayor now
And he spells it like before""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, pick=P2, strum=ST, comp=[("pn", "x...x...x...x...", 3, 60, 77)], bass=B2, harm=("bv", 84), crash=True, lead=[("v2", O1 + " | " + O2, 0, 80, False), ("ld", C1 + " | " + C3)], vel=1.07, words="""We spell it wrong, we spell it wrong
You can see it from the county line
It's in the stone on my father's grave
And the mason did it, good and fine
We spell it wrong, we spell it wrong
It's on the jail and the welcome sign
We spell it wrong and it's up there now
And the kids all paint it every time""")
s.sec("Twelve string, going", "Em7 | G | C | G", bass="0:8:R 8:7:5", pick=P1, lead=("so", "E5:.5 B4:.5 D5:.5 G4:.5 B4:2 | D5:.5 G4:.5 B4:.5 D5:.5 G5:2 | G5:.5 E5:.5 C5:.5 E5:.5 D5:.5 C5:.5 G4:1 | B4:4", 0, 62, False), vel=.72)
s.end("G", ("ac", "g1"), 6)
s.own_drums = True; s.drums_over = -2; s.space = .8; s.ride = {"Trucker": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, mumbled, warm, southern, jangle rock, 1980s"; s.wet = .14
