from band import Song, track, kit
# Mr. Cope pays for two deck chairs and sits in one. A music hall bounce, a slightly rude trombone, and neighbours who sing la.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x......." "x.......x.....o.", "X": "....x.......x...", "H": "x...x...x...x.x."}
D2 = {"K": "x.......x.x....." "x..x....x.x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.....x.x.x....." "x.x.....x.....x.", "S": "....X.......X..." "....X.......X.X.", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x...", "C": "x..............." "................" "................" "................"}
MARCH = {"K": "x...x...x...x...", "S": "..g.x.g...g.x.gg" "..g.x.g.x.x.x.g.", "P": "....x.......x..."}
FILL = {"K": "x.......x.......", "S": "x.x.X.x.xxX.X.X.", "T": "x...x...x...x..."}
VC, CC, BC = "A | C#7 | D | A | F#m | B7 | D | E7", "D | E7 | A | F#7 | Bm | E7 | A | A7", "F#m | C#7 | F#m | B7 | D | A/C# | B7 | E7"
V1 = """A4:.5 B4:.5 C#5:1 C#5:.5 E5:.5 C#5:.5 B4:.5 | G#4:1 B4:.5 C#5:1.5 r:1 | A4:.5 B4:.5 D5:1 D5:.5 D5:.5 F#5:.5 D5:.5 | C#5:2 r:2 | r:.5 C#5:.5 F#5:1 C#5:.5 A4:1 C#5:.5 | D#5:1 B4:1 F#4:1 r:1 | D5:.5 B4:.5 F#4:1 A4:1 r:1 | B4:1 G#4:.5 E4:1.5 r:1"""
V2 = """E5:.5 C#5:.5 E5:.5 C#5:.5 A4:1 A4:.5 B4:.5 | C#5:.5 B4:.5 G#4:.5 F4:1.5 r:1 | A4:.5 A4:.5 D5:.5 F#5:.5 D5:.5 F#5:1 D5:.5 | E5:2 r:2 | r:.5 F#5:.5 F#5:.5 C#5:.5 C#5:.5 A4:1 C#5:.5 | D#5:1 F#5:.5 B4:1.5 r:1 | r:.5 F#5:.5 D5:.5 A4:1 D5:.5 F#5:1 | G#5:1 E5:.5 B4:1.5 r:1"""
V3 = Q("""C#5 C#5 E5 E5 A5 E5 C#5 C#5 | F5 C#5 G#4 C#5:1.5 r:1 | D5 D5 F#5 D5 A4 D5 F#5 D5 | C#5:2 r:2 | C#5 C#5 F#5 C#5 A4 C#5 C#5 F#5 | F#5 D#5 B4 F#4:1.5 r:1 | A4 D5 F#5:1 D5 F#5 A4:1 | G#4:1 B4:2 r:1""")
V4 = Q("""E5 E5 A5 E5 C#5 E5 A5 E5 | C#5 F5 G#5 C#5:1.5 r:1 | A4 D5 F#5 A5 F#5 D5 F#5 D5 | A4:2 r:2 | F#5 F#5 A5 F#5 C#5 F#5 A4 C#5 | D#5 D#5 F#5 A5:1.5 r:1 | D5 D5 F#5:1 D5 F#5 A5 F#5 | D5:1 E5:2 r:1""")
V5 = Q("""C#5 C#5 E5 C#5 A4 C#5 E5 C#5:.25 C#5:.25 | B4 C#5 G#4 B4 F4:1 r:1 | D5 D5 A4 D5 F#5 D5 A4 D5 | C#5:2 r:2 | r C#5 C#5 A4 F#5 C#5 A4:1 | F#4:1 A4 B4:1.5 r:1 | A4 A4 D5:1 A4 F#4 A4 F#4 | E4:2.5 r:1.5""")
C1 = """r:.5 A4:.5 F#5:1 D5:.5 F#5:1 A5:.5 | G#5:1 E5:1 B4:1 r:1 | E5:.5 E5:.5 A5:.5 E5:.5 C#5:.5 E5:.5 C#5:.5 A4:.25 C#5:.25 | C#5:2.5 r:1.5 | r:.5 B4:.5 F#5:1 D5:.5 F#5:1 B4:.5 | G#5:1 B5:.5 G#5:1.5 r:1 | E5:.5 C#5:.5 A5:1 E5:1 r:1 | C#5:1 B4:.5 A4:1.5 r:1"""
C2 = """r:.5 F#5:.5 A5:1 F#5:.5 D5:1 F#5:.5 | B5:1 G#5:1 E5:1 r:1 | r:.5 C#5:.5 A5:1 E5:.5 C#5:1 E5:.5 | r:.5 F#5:.5 C#5:2 r:1 | r:.5 D5:.5 B5:1 F#5:.5 D5:1 F#5:.5 | G#5:1 E5:.5 D5:1.5 r:1 | C#5:.5 E5:.5 A5:1 C#6:1 r:1 | A5:1 E5:.5 C#5:1.5 r:1"""
C3 = """r:.5 D5:.5 A5:1 D6:.5 A5:1 F#5:.5 | G#5:1 B5:1 E5:1 r:1 | C#5:.5 C#5:.5 E5:1 C#5:.25 E5:.25 A5:.5 E5:.5 C#5:.5 | F#5:2.5 r:1.5 | D5:.5 F#5:.5 B5:.5 F#5:.5 D5:1 F#5:.5 B4:.5 | B5:1 G#5:.5 E5:1.5 r:1 | A4:.5 C#5:.5 E5:1 A5:1 r:1 | C#5:1 E5:.5 A4:1.5 r:1"""
BR = """r:.5 F#4:.5 A4:1 C#5:.5 F#5:1 C#5:.5 | F5:1 C#5:.5 G#4:1.5 r:1 | r:.5 C#5:.5 F#5:.5 A5:.5 F#5:.5 C#5:1.5 | D#5:.5 D#5:.5 B4:2 r:1 | r:.5 F#5:.5 D5:.5 F#5:.5 A5:.5 A5:1 F#5:.5 | E5:1 C#5:.5 A4:1.5 r:1 | D#5:.5 F#5:.5 A5:1 F#5:1 r:1 | B4:.5 D5:.5 E5:2 r:1"""
LA = """A5:1 F#5:.5 A5:.5 D6:1 A5:1 | B5:1.5 G#5:.5 E5:2 | C#5:.5 E5:.5 A5:1 E5:1 C#5:1 | F#5:2 C#5:1 r:1 | B5:1 F#5:.5 B5:.5 D6:1 B5:1 | G#5:1.5 B5:.5 E5:2 | A5:1 E5:1 C#5:1 E5:1 | A5:3 r:1"""
LA2 = """F#5:1 D5:.5 F#5:.5 A5:1 D5:1 | G#5:1 E5:1 B4:1 r:1 | A5:.5 C#6:.5 A5:1 E5:1 A5:1 | A#4:1 C#5:1 F#5:1 r:1 | D5:1 F#5:.5 B5:.5 F#5:1 D5:1 | E5:1.5 G#5:.5 B5:1 r:1 | C#5:1 E5:1 A5:1 C#6:1 | A5:3 r:1"""
TB = "D3:1' A3:1' F#3:1' A3:1' | E3:1' B3:1' G#3:1' E3:1' | A3:1' E3:1' C#4:1' A3:1' | A#3:1 C#4:1 F#3:1 r:1 | B3:1' F#3:1' D4:1' B3:1' | G#3:1' B3:1' E4:1 D4:1 | C#4:1' A3:1' E3:1' A3:1' | C#4:.5 B3:.5 A3:.5 G3:.5 E3:1 r:1"
TPA = "r:4 | r:2 B4:.5' D5:.5' G#4:1' | r:4 | r:3 A#4:.5' C#5:.5' | r:4 | r:2 E5:.5' D5:.5' B4:1' | r:4 | r:2 A4:.5' C#5:.5' E5:1'"
RIFF = "/A4:.5 C#5:.5 E5:.5 A5:.5 r:.5 E5:.5 C#5:1 | /F5:.5 C#5:.5 G#4:.5 C#5:.5 r:.5 B4:.5 C#5:1 | /F#5:.5 D5:.5 A4:.5 D5:.5 r:.5 F#5:.5 D5:1 | /G#4:.5 B4:.5 D5:.5 E5:.5 G#5:1 r:1"
AN = "r:4 | r:3 /F5:.5 G#5:.5 | r:4 | r:2 /E5:.5 C#5:.5 A4:1 | r:4 | r:3 /F#5:.5 D#5:.5 | r:4 | r:3 /B4:.5 D5:.5"
PS = Q("""r A5 C#6 E6 C#6 A5 E5:1 | F5 G#5 C#6 B5 G#5:1 F5 C#5 | D6:.25 F#6:.25 D6 A5 F#5 A5 D6 F#6:1 | E6 C#6 A5 E5 C#5 E5 A5:1 | F#5 A5 C#6 F#6 C#6 A5 F#5:1 | D#6 B5 A5 F#5 D#5 F#5 B5:1 | A5 D6 F#6 D6 A5 F#5 D5:1 | E5 G#5 B5 D6 E6:1 r:1""")
s = Song("Number Nine Deck Chair", 118, {
    "ld": track("The Tune", 54, mix=0), "g1": track("Acoustic Guitar", 25, pan=-.45, mix=-4), "g2": track("Clean Guitar", 27, pan=.45, mix=-5), "pn": track("Tack Piano", 1, pan=.25, mix=-4), "bv": track("The Neighbours", 53, pan=-.2, mix=-6), "tb": track("Trombone", 57, pan=-.35, mix=-6),
    "tp": track("Trumpet", 56, pan=.35, mix=-7), "cl": track("Clarinet", 71, pan=.15, mix=-7), "bs": track("Bass", 33, mix=2), "dr": kit("Liverpool Kit", 0, gm=8)}, swing=.12, unit=8, seed=1968, by="In the spirit of The Kinks")
G1, G2 = [("g1", "D...D.u.D...D.u." "D...D.u.D.u.D.u.")], [("g1", "D.u.D.uuD.u.D.uu"), ("g2", "....D.......D..." "....D.......D.u.")]
P1, P2 = [("pn", "..x...x...x...x.", 3, 59, 76)], [("pn", "x.x.x.x.x.x.x.x." "x...x.x.x.x.x.x.", 3, 61, 79, 1)]
B1 = "0:3:R 8:3:5 || 0:3:R 8:3:5 12:3:A || 0:3:R 4:2:R 8:3:5 || 0:3:R 4:3:3 8:3:5 12:3:A"; B2 = "0:3:R 4:3:3 8:3:5 12:3:6 || 0:3:R 4:3:5 8:3:3 12:2:5 14:2:A || 0:3:O 4:3:5 8:3:3 12:3:5 || 0:2:R 2:2:R 4:3:5 8:3:6 12:3:A"
s.sec("Along the front", "A | C#7 | D | E7", strum=G1, bass="0:3:R 8:3:5", lead=("g2", RIFF, 0, 80, False), drums={"K": "................" "................" "x.......x......." "x...x...x...x...", "T": "................" "................" "....x.......x..." "x.x.x.x.x.xxxxxx"}, vel=.82)
s.sec("Verse 1", VC, strum=G1, bass=B1, drums=D1, lead=("ld", V1), vel=.84, words="""Mister Cope gets down to the front by ten
With a flask and a folded mac
He pays the boy for two deck chairs
And he always brings them back""")
s.sec("Verse 2", VC, strum=G1, comp=P1, bass=B1, drums=D1, fill=FILL, lead=[("cl", AN.replace("/", ""), 0, 60, False), ("ld", V2)], vel=.88, words="""He takes number nine by the breakwater wall
And he sets it to face the sea
His newspaper goes on number ten
With a cup and a spoon for tea""")
s.sec("Chorus 1", CC, strum=G2, comp=P2, bass=B2, drums=D2, fill=FILL, lead=[("tb", TB, 0, 72, False), ("ld", C1)], harm=("bv", 84), vel=1.0, crash=True, words="""It's number nine for Mister Cope
In the wind and the drizzle and the spray
It's fifty pence till half past five
And he comes here every day""")
s.sec("Verse 3", VC, strum=G1, comp=[("pn", "x...x...x...x...", 3, 57, 74, 1)], bass=B2, drums=MARCH, lead=[("tp", "r:4 | r:2 C#5:.5' C#5:.5' F5:1' | r:4 | r:2 E5:.5' E5:.5' A4:1' | r:4 | r:2 D#5:.5' D#5:.5' F#5:1' | r:4 | r:3 B4:.5' D5:.5'", 0, 66, False), ("ld", V3)], vel=.89, words="""Now the council has written, they're sorry to say
That the canvas is not up to code
There'll be benches in steel with a bolt at each heel
All along the promenade road""")
s.sec("Verse 4", VC, strum=G2, comp=P1, bass=B1, drums=D2, fill=FILL, lead=[("g2", AN, 0, 66, False), ("ld", V4)], vel=.91, words="""So they sold off the lot in the car park at noon
It was drizzling, and nobody came
But a man in a mac with a pound in his hand
Who knew two of the chairs by their name""")
s.sec("Chorus 2", CC, strum=G2, comp=P2, bass=B2, drums=D3, fill=FILL, lead=[("tb", TB.replace("D3:1' A3:1' F#3:1' A3:1'", "F#3:1' D3:1' A3:1' D4:1'"), 0, 74, False), ("tp", TPA, 0, 70, False), ("ld", C2)], harm=("bv", 88), vel=1.04, crash=True, words="""It's number nine for Mister Cope
Between the bins and the gate
He pays himself at half past five
And he never leaves it late""")
s.sec("Mrs. Bell", BC, strum=[("g1", "D.......D......." "D.......D...d.u.")], comp=[("pn", "x...x...x...x...", 3, 55, 72)], bass="0:7:R 8:7:5", drums={"R": "x...x.x.x...x.x.", "X": "....x.......x...", "K": "x..............."}, hold=[("bv", 3, 55, 72, 58)], lead=[("cl", "r:4 | r:2 G#5:.5 F5:.5 C#5:1 | r:4 | r:2 F#5:.5 D#5:.5 B4:1 | r:4 | r:2 A5:.5 E5:.5 C#5:1 | r:4 | r:2 G#4:.5 B4:.5 D5:1", 0, 60, False), ("ld", BR)], vel=.87, words="""And Missis Bell at forty-two
Says, look at him out in the rain
He's got his front lawn like Margate sands
And he's waving at the train""")
s.sec("Piano on the pier", VC, strum=G2, bass=B2, drums=D3, fill=FILL, lead=[("tb", "A3:2' C#4:2' | F3:2' G#3:2' | F#3:2' A3:2' | E3:2' C#4:2' | F#3:2' A3:2' | D#4:2' B3:2' | A3:2' F#3:2' | E3:1' G#3:1' B3:1' D4:1'", 0, 70, False), ("pn", PS, 0, 90, False)], vel=1.0, crash=True)
s.sec("Verse 5, Sunday", VC, strum=[("g1", "D.......D......." "D.......D.....u.")], bass="0:14:R", lead=("ld", V5), vel=.78, words="""But on Sunday he did something I'd never seen him do
He got up and he walked round the pair
He put his paper on number nine
And he sat in the other chair""")
s.sec("Chorus 3", CC, strum=G2, comp=P2, bass=B2, drums=D3, fill=FILL, lead=[("tb", TB.replace("A3:1' E3:1' C#4:1' A3:1'", "C#4:1' A3:1' E3:1' C#4:1'"), 0, 74, False), ("cl", TPA, 0, 72, False), ("ld", C3)], harm=("bv", 90), vel=1.06, crash=True, words="""It's number ten for Mister Cope
And the view's a little to the right
You can see the gate and the neighbour's dog
And he stayed there half the night""")
s.sec("La, along the road", CC, 2, strum=G2, comp=P2, bass=B2, drums=D3, fill=FILL, lead=[("tb", TB + " | " + TB.replace("D3:1' A3:1'", "A3:1' D3:1'").replace("B3:1' F#3:1'", "D4:1' B3:1'"), 0, 72, False), ("tp", " | ".join(["r:4"] * 8) + " | " + "A4:4 | B4:3 r:1 | A4:4 | C#5:3 r:1 | D5:4 | D5:3 r:1 | E5:4 | C#5:3 r:1", 0, 72, False), ("ld", LA + " | " + LA2)], harm=("bv", 98), vel=1.08, words="La la la, la la, la la\nLa la la, la la la la\nLa la la, la la, la la\nLa la la la la")
s.end("A", ("g1", "pn"), 4)
s.own_drums = True; s.drums_over = -3; s.space = .7; s.ride = {"Verse 1": -1, "Verse 5, Sunday": -1, "Chorus 3": 1}
s.feel = "pop"; s.tag = "singing, wry, English, light, fond of everyone"; s.wet = .1
