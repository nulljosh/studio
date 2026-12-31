from band import Song, track, kit
# Walter carried jumper cables and got the whole night shift home. It starts as one man and a piano; by the end there's a sax, bells and a full lot of engines.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x...x...x...x...", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x......." "x.....x.x.x...x.", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.x...x.x.......", "S": "....X.......X..." "....X.......X..." "....X.......X..." "....X.......X.XX", "O": "x...x...x...x...", "T": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x...x...x...x...", "S": "X.X.X.xxXxXXXXXX", "3": "........x.x.x.xx"}; LIFT = {"K": "x...x...x...x...", "S": "o.o.o.o.x.x.x.XX"}
VC, CC = "G | G/B | C | G | Em | C | Am7 | D", "C | D | G/B | Em | Am7 | C | D | G"
V5C, SC = "Em | C | G | D/F# | Em | C | Am7 | D", "Em | C | G | D/F# | Em | C | Am7 | D | G | G/B | C | Em | Am7 | C | D | D"
V1 = Q("""D5:1 B4 G4 B4:1 B4 B4 | D5:1 B4 G4:1.5 r:1 | G4 G4 C5 C5 E5 C5 G4 A4 | B4:2 r:2 | B4 B4 E5 B4 G4 B4 G4 E4 | E5:1 C5:1 G4:1 r:1 | r A4 C5:1 A4 C5:1 E5 | F#4:1 A4 D5:1.5 r:1""")
V2 = Q("""r D5 G5 D5 B4 D5 B4 G4 | B4:1 D5:1.5 r:1.5 | r C5 E5:1 C5 G5:1 E5 | D5:1 B4 D5:1.5 r:1 | E5 G5 B5:1 G5 B5:1 G5 | E5:1 E5 C5 E5:1 r:1 | r C5 E5:1 C5 A4:1 C5 | D5:1 F#5 A4:1.5 r:1""")
V3 = Q("""r D5 D5 B4 G4 B4 D5 B4 | B4 D5 G5:1 D5:1 r:1 | r E5 G5 E5 C5:1 C5 D5 | D5 B4 D5 G5:1.5 r:1 | B4:1 E5 B4 G5:1 E5:1 | G4 C5 E5:1 C5:1 r:1 | r A4 E5 C5 A4:1 C5:1 | F#5:1 D5 A4:1.5 r:1""")
V4 = Q("""r G4 B4 D5 D5 B4 D5 B4 | G5:1 D5 B4:1.5 r:1 | r C5 E5 G5 C5:1 E5 G5 | D5:1 G5:2 r:1 | r E5 G5 E5 B5 G5 E5 G5 | E5:1 C5:1.5 r:1.5 | r C5 E5:1 A5 E5:1 C5 | D5:1 F#5 A5:1.5 r:1""")
V5 = Q("""G4 G4 B4 B4 E5 B4 G4 B4 | C5:1 E5:1.5 r:1.5 | B4 D5 B4:1 G4 B4 D5 B4 | A4:2 r:2 | r G4 B4 E5 B4 G4 E5 E5 | E5:1 C5 G4:1.5 r:1 | r C5 A4:1 C5 E5:1 C5 | D5:1 A4 F#4:1.5 r:1""")
V6 = Q("""G4 B4 D5:1.5 B4 G4:1 | B4 B4 D5 G5:1 D5 r:1 | C5 C5 E5 E5 C5 C5 G4 A4 | B4:2 r:2 | E5 G5 B5:1 G5 E5:1 E5 | G5:1 E5 E5 C5:1 r:1 | r C5 E5 E5 A5 A5 G5:1 | F#5:1 A5 D5:1.5 r:1""")
C1 = Q("""G5:1 G5:1 E5 C5 E5 G5 | A5:3 r:1 | B5 G5 B5:1 G5 D5 G5 F#5 | G5:3 r:1 | C5 C5 E5 C5 E5 A5 E5 G5 | G5:1 E5 C5:1.5 r:1 | r A4 D5 F#5 D5 F#5 A5 F#5 | G5:3 r:1""")
C2 = Q("""E5:1 G5:1 C6 G5 E5 G5 | F#5:3 r:1 | G5 D5 B5:1 D6 B5 G5 A5 | B5:3 r:1 | E5 E5 A5 E5 G5 C6 A5 G5 | E5:1 G5 C6:1.5 r:1 | r D5 A5 F#5 D5 F#5 A5 A5 | B5:3 r:1""")
C3 = Q("""C6:1 G5:1 E5 G5 C6 B5 | A5:3 r:1 | D6 B5 G5:1 B5 D6 B5 G5 | B5:3 r:1 | C5 E5 A5 A5 C6 A5 G5 A5 | C6:1 G5 E5:1.5 r:1 | r F#5 A5 A5 D6 A5 F#5 A5 | D6:3 r:1""")
SX = """r:1 B4:.5 E5:.5 G5:1.5 E5:.5 | G5:.5 A5:.5 G5:.5 E5:.5 C5:1 E5:1 | D5:1 G5:.5 B5:.5 D6:1.5 B5:.5 | A5:1.5 F#5:.5 D5:1 r:1 | r:.5 E5:.5 G5:.5 B5:.5 E6:1.5 D6:.5 | C6:1 G5:.5 E5:.5 G5:1 C6:1 | A5:.5 C6:.5 E6:1 C6:.5 A5:.5 G5:1 | F#5:.5 A5:.5 D6:2 r:1 |
 G5:.5 G5:.5 B5:.5 D6:.5 G6:1.5 D6:.5 | F#6:.5 G6:.5 D6:.5 B5:.5 G5:1 B5:1 | C6:.5 D6:.5 E6:1 C6:.5 G5:.5 E5:1 | r:.5 B5:.5 E6:.5 G6:.5 E6:1 B5:1 | C6:1 A5:.5 C6:.5 E6:1 G6:1 | E6:.5 C6:.5 G5:.5 C6:.5 E6:1.5 r:.5 | F#6:1.5 D6:.5 A5:1 D6:1 | A6:2 F#6:1 D6:1"""
RIFF = "B5:.5 D6:.5 G5:1 D5:.5 G5:.5 B5:1 | G5:.5 B5:.5 D5:1.5 G5:.5 A5:.5 B5:.5 | C6:.5 G5:.5 E5:1 G5:.5 C6:.5 E6:1 | D6:1 B5:.5 G5:.5 D5:2"
GLK = "G5:1 C6:1 E6:1 C6:1 | A5:1 D6:1 F#6:1 D6:1 | B5:1 D6:1 G6:1 D6:1 | G5:1 B5:1 E6:1 B5:1 | A5:1 C6:1 E6:1 C6:1 | G5:1 C6:1 E6:1 G6:1 | F#5:1 A5:1 D6:1 A5:1 | B5:1 D6:1 G6:2"
GLK2 = "E6:1 C6:1 G5:1 C6:1 | F#6:1 D6:1 A5:1 D6:1 | G6:1 D6:1 B5:1 D6:1 | E6:1 B5:1 G5:1 B5:1 | E6:1 C6:1 A5:1 C6:1 | E6:1 G6:1 C6:1 G5:1 | D6:1 A5:1 F#5:1 A5:1 | G6:1 D6:1 B5:2"
AN = "r:4 | r:3 /D5:.5 B4:.5 | r:4 | r:2.5 /G5:.5 D5:.5 B4:.5 | r:4 | r:3 /G5:.5 E5:.5 | r:4 | r:3 /A5:.5 F#5:.5"
s = Song("Jumper Cables in the Trunk", 126, {
    "ld": track("The Tune", 54, mix=0), "pn": track("Piano", 0, pan=-.2, mix=-2), "ac": track("Acoustic Guitar", 25, pan=-.45, mix=-5), "g1": track("Loud Guitar", 29, pan=.5, mix=-5), "g2": track("Clean Guitar", 27, pan=.35, mix=-6), "gl": track("Bells", 11, pan=.4, mix=-10),
    "or": track("Organ", 16, pan=.25, mix=-7), "sx": track("Saxophone", 66, pan=.05, mix=1), "bv": track("Voices", 53, pan=-.3, mix=-8), "bs": track("Bass", 33, mix=2), "dr": kit("Retro Rock Kit", 1, gm=8)}, swing=.03, seed=1978, by="In the spirit of Bruce Springsteen")
P1, P2 = [("pn", "x...x.x.x...x.x." "x...x.x.x.x.x.x.", 3, 58, 76, 1)], [("pn", "x.x.x.x.x.x.x.x.", 4, 60, 81, 1)]; P0 = [("pn", "x.......x.......", 3, 55, 72, 1)]
A1, A2 = [("ac", "D...D.uuD...D.u." "D...D.uuD.u.D.uu")], [("ac", "D.uuD.uuD.uuD.uu"), ("g1", "D.....D.D.......") ]; A3 = [("ac", "DuuuDuuuDuuuDuuu"), ("g1", "D.D.D.D.D.D.D.Du" "D.D.D.D.D.D.DuDu")]
B1 = "0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R || 0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:A"; B2 = "0:2:R 2:2:R 4:2:R 6:2:O 8:2:R 10:2:R 12:2:5 14:2:R || 0:2:R 2:2:R 4:2:5 6:2:R 8:2:R 10:2:3 12:2:5 14:2:A || 0:2:R 2:2:R 4:2:R 6:2:3 8:2:5 10:2:5 12:2:3 14:2:A"
s.sec("One light in the lot", "G | G/B | C | G", comp=P0, lead=("pn", RIFF, 0, 78, False), vel=.76)
s.sec("Verse 1", VC, comp=P0, strum=[("ac", "D.......D.......")], lead=("ld", V1), vel=.8, words="""Walter worked nights at the bottling plant
He had cables rolled up in the trunk
In the lot in January, two A.M.
And half of what we drove was junk""")
s.sec("Verse 2", VC, comp=P1, strum=A1, bass=B1, drums=D1, fill=LIFT, lead=[("g2", AN, 0, 58, False), ("ld", V2)], vel=.88, words="""You'd hear him come across the gravel
You'd see his breath before his face
He'd say red to red, and black to the block
Now don't you touch it, just in case""")
HOOK = "Don't shut it off till you're home\nKeep it running till you're home\nThere's a light on the dash and it's ten below\nSo don't shut it off till you're home"
CH = dict(comp=P2, bass=B2, words=HOOK, crash=True)
s.sec("Chorus 1", CC, strum=A2, drums=D2, fill=FILL, hold=[("or", 4, 57, 76, 70)], lead=[("gl", GLK, 0, 64, False), ("ld", C1)], harm=("bv", 78), vel=1.0, **CH)
s.sec("The riff", "G | G/B | C | G", comp=P2, strum=A2, bass=B2, drums=D3, hold=[("or", 3, 59, 76, 66)], lead=[("gl", RIFF, 0, 80, False), ("sx", "D5:2 G5:2 | B4:2 D5:2 | E5:2 G5:2 | D5:3 r:1", 0, 80, False)], vel=1.02)
s.sec("Verse 3", VC, comp=P1, strum=A1, bass=B1, drums=D2, lead=[("g2", AN.replace("/D5:.5 B4:.5", "/B4:.5 D5:.5"), 0, 60, False), ("ld", V3)], vel=.9, words="""They closed the plant the spring that I turned thirty
They chained the gate and they sold off the trucks
Walt drove a school bus out in Harmon
He said the heater worked, with luck""")
s.sec("Verse 4", VC, comp=P1, strum=A2, bass=B2, drums=D2, fill=FILL, hold=[("or", 3, 57, 74, 60)], lead=("ld", V4), vel=.92, words="""I moved away, I got a car that starts
It talks to me, it knows the way
His sister called me on a Tuesday
I drove all night and half the day""")
s.sec("Chorus 2", CC, strum=A3, drums=D3, fill=FILL, hold=[("or", 4, 57, 77, 76)], lead=[("gl", GLK2, 0, 68, False), ("ld", C2)], harm=("bv", 84), vel=1.04, **CH)
s.sec("Saxophone", SC, comp=P2, strum=A3, bass=B2, drums=D3, fill=LIFT, hold=[("or", 4, 57, 77, 76)], lead=("sx", SX, 0, 102, False), vel=1.06, crash=True)
s.sec("Verse 5, her kitchen", V5C, comp=P0, lead=("ld", V5), hold=[("or", 3, 55, 71, 40)], vel=.76, words="""There were fifty people in the kitchen
And as many out in the snow
She put them in my hand, still tied with string
She said, he said that you would know""")
s.sec("Verse 6, ten miles out", VC, comp=P1, strum=A1, bass=B1, drums=D1, fill=FILL, lead=("ld", V6), vel=.88, words="""Ten miles out there's a kid with his hood up
With a baby in a car that's junk
I say red to red, and black to the block
And I leave them rolled up in his trunk""")
s.sec("Chorus 3", CC, 2, strum=A3, drums=D3, fill=FILL, hold=[("or", 4, 57, 77, 82)], lead=[("gl", GLK + " | " + GLK2, 0, 72, False), ("sx", " | ".join(["r:4"] * 8) + " | E5:3 G5:1 | F#5:3 r:1 | G5:3 D5:1 | B4:3 r:1 | C5:3 E5:1 | G5:3 r:1 | A5:2 F#5:2 | G5:3 r:1", 0, 82, False), ("ld", C3 + " | " + C2)], harm=("bv", 92), vel=1.09, **{**CH, "words": HOOK + "\n" + HOOK})
s.sec("Tail lights", "G | G/B | C | G | Em | C | Am7 D | G", comp=P2, strum=A3, bass=B2, drums=D3, fill=FILL, hold=[("or", 4, 57, 77, 78)], lead=[("gl", RIFF + " | E6:.5 B5:.5 G5:1 B5:.5 E6:.5 G6:1 | E6:1 C6:.5 G5:.5 C6:2 | A5:.5 C6:.5 E6:1 D6:.5 A5:.5 F#5:1 | G5:1 B5:1 D6:2", 0, 80, False), ("sx", "D6:3 B5:1 | G5:2 B5:1 D6:1 | E6:2.5 C6:.5 G5:1 | B5:3 r:1 | G5:1.5 B5:.5 E6:2 | C6:1 E6:1 G6:1.5 r:.5 | E6:1 C6:1 A5:1 F#5:1 | G5:3 r:1", 0, 96, False)], vel=1.05, crash=True)
s.end("G", ("pn", "ac"), 6)
s.own_drums = True; s.drums_over = -2; s.space = 1.0; s.ride = {"Verse 1": -1, "Verse 5, her kitchen": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, hoarse, big hearted, storyteller, anthem"; s.wet = .16
