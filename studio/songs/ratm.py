from band import Song, track, kit
# The roof leaks, the landlord sends a bucket with a bow on it, and forty tenants bring theirs back full. One fat riff for the whole band in unison, rapped verses over the bass, a solo that sounds like somebody working a light switch.
D0 = {"K": "x.........x....." "x.....x...x.....", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D1 = {"K": "x..x..x...x..x.." "x..x....x.x..x..", "S": "....X..g.g..X..." "....X..g.g..X..g", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x..x..x...xx.x.." "x..x..x.x.x..x..", "S": "....X..g....X..g" "....X.g..g..X.X.", "O": "x...x...x...x...", "C": "x..............." "................"}
D3 = {"K": "x.xx..x...xx.x.." "x..x..x.x.xx.xx.", "S": "....X..g....X..g" "....X.g..g..X.XX", "O": "x...x...x...x...", "C": "x.......x......." "x...............", "T": "..x...x...x...x."}
SW = {"K": "x...x...x...x...", "S": "....X..g....X.g.", "H": "xxxxxxxxxxxxxxxx", "L": "....x.......x..."}
FILL = {"K": "x..x..x.x.x.x.x.", "S": "....X..XX.XXXXXX", "3": "..........x.x..."}
A1 = "G3:.5 r:.25 G3:.25 Bb3:.5 G3:.5 r:.5 F3:.25 G3:.25 C4:.5 Bb3:.5"
A2 = "r:.5 G3:.5 Db4:.5 C4:.5 Bb3:.25 C4:.25 Bb3:.25 G3:.25 F3:.5 G3:.5"
A3 = "G3:.25 G3:.25 r:.5 G4:.5 F4:.5 r:.5 D4:.5 Bb3:.5 C4:.5"
A4 = "G3:.25 G3:.25 r:.5 Bb3:.5 C4:.5 Db4:.5 C4:.5 Bb3:.5 G3:.5"
A5 = "G3:.5 r:.25 G3:.25 Bb3:.5 C4:.5 r:.5 Db4:.25 C4:.25 Bb3:.5 F3:.5"
A6 = "r:.5 G3:.5 F4:.5 D4:.5 C4:.25 Db4:.25 C4:.25 Bb3:.25 G3:.5 r:.5"
BB, CC_, EE, DD = "Bb3:.5 r:.25 Bb3:.25 D4:.5 Bb3:.5 r:.5 F3:.5 Bb3:.5 D4:.5", "C4:.5 r:.25 C4:.25 G3:.5 C4:.5 r:.5 Bb3:.5 G3:.5 C4:.5", "Eb4:.5 r:.25 Eb4:.25 Bb3:.5 Eb4:.5 r:.5 G3:.5 Bb3:.5 Eb4:.5", "D4:.5 r:.25 D4:.25 A3:.5 C4:.5 D4:.5 C4:.5 A3:.5 F#3:.5"
B2, C22 = "Bb3:.25 Bb3:.25 r:.5 F4:.5 D4:.5 r:.5 Bb3:.5 F3:.5 A3:.5", "C4:.25 C4:.25 r:.5 G4:.5 E4:.5 r:.5 C4:.5 Bb3:.5 G3:.5"
W1, W2, W3 = "G3:.5 r:.5 G3:.25 Bb3:.25 r:.5 C4:.5 Bb3:.25 G3:.25 r:.5 F3:.5", "G3:.5 r:.5 G3:.25 Bb3:.25 r:.5 Db4:.5 C4:.25 Bb3:.25 G3:.5 r:.5", "Bb3:.5 r:.25 Bb3:.25 D4:.5 Bb3:.5 F3:.5 r:.25 F3:.25 A3:.5 C4:.5"
W4, W5, W6 = "C4:.5 r:.25 C4:.25 Eb4:.5 C4:.5 r:.5 G3:.5 Bb3:.5 C4:.5", "D4:.5 r:.25 D4:.25 F4:.5 D4:.5 C4:.5 A3:.5 F#3:.5 r:.5", "G3:1 r:.5 F3:.5 G3:.25 Bb3:.25 G3:.5 r:1"
J = " | ".join
def all_in(r, v=90): return [("fz", r, -12, v, False), ("fz", r, 0, v - 16, False), ("bs", r, -24, v + 2, False)]
VC, CC = "Gm | Gm | Gm | Bb F | Gm | Gm | C | D", "Gm | Gm | Bb | C | Gm | Gm | Eb | D"
C1 = """D5:.5 D5:.5 D5:1 G5:.5 D5:1.5 | r:4 | F5:.5 F5:.5 D5:1 Bb4:1 F5:1 | r:4 | G5:.5 G5:.5 D5:1 Bb5:.5 G5:1.5 | r:4 | Bb5:.5 G5:.5 Eb5:1 G5:2 | A5:3 r:1"""
C2 = """G5:.5 G5:.5 G5:1 Bb5:.5 G5:1.5 | r:4 | D5:.5 F5:.5 Bb5:1 F5:1 D5:1 | r:4 | Bb5:.5 Bb5:.5 G5:1 D6:.5 Bb5:1.5 | r:4 | G5:.5 Bb5:.5 G5:1 Eb5:2 | F#5:3 r:1"""
C3 = """D5:.5 D5:.5 D5:1 G5:.5 D5:1.5 | D5:.5 D5:.5 G5:1 Bb5:2 | F5:.5 F5:.5 D5:.5 D5:.5 F5:1 D5:.5 Bb4:.5 | E5:1 G5:.5 E5:.5 C5:2 | G5:.5 G5:.5 D5:1 Bb5:.5 G5:1.5 | G5:.5 G5:.5 Bb5:1 D6:2 | Bb5:.5 Bb5:.5 G5:1 Bb5:1 G5:.5 Eb5:.5 | F#5:.5 A5:.5 D6:2 r:1"""
CHIRP = "r:4 | r:3 G5:.25' Bb5:.25' G5:.5' | r:4 | r:2.5 F5:.25' F5:.25' A5:.5' C6:.5' | r:4 | r:3 D6:.25' Db6:.25' C6:.5' | r:4 | r:2.5 A5:.25' A5:.25' F#5:.5' D5:.5'"
CHIRP2 = "r:3.5 G5:.25' G5:.25' | r:4 | r:2.5 Bb5:.5' G5:.25' G5:.25' F5:.5' | r:4 | r:3 G5:.25' D5:.25' G5:.5' | r:4 | r:2.5 E5:.5' G5:.25' E5:.25' C5:.5' | r:3 F#5:.25' A5:.25' C6:.5'"
sw = lambda a, b, n=4: " ".join([f"{a}:.25' {b}:.25'"] * n)  # the light switch: on, off, on, off
SOLO = J([f"{sw('G4', 'G5')} {sw('Bb4', 'Bb5', 2)} G5:.5 F5:.5", f"r:.5 {sw('G4', 'G5', 3)} /D6:2", f"{sw('F5', 'Bb5')} {sw('D5', 'F5', 2)} Bb5:1", "/E5:.5 G5:.5 /C6:1 Bb5:.25' Bb5:.25' G5:.25' G5:.25' E5:1",
          f"/G5:2 {sw('Db5', 'Db6', 2)} {sw('C5', 'C6', 2)}", f"G5:.25' G5:.25' r:.25 G5:.25' Bb5:.25' r:.25 Bb5:.25' r:.25 /D6:1 {sw('Bb5', 'G5', 2)}", "/Eb6:1.5 D6:.25 Bb5:.25 G5:.5 Bb5:.5 Eb5:1", f"{sw('D5', 'D6', 6)} /F#6:1",
          "G5:.25 F5:.25 D5:.25 G5:.25 F5:.25 D5:.25 G5:.25 F5:.25 /Bb5:1 G5:1", f"r:.5 /C6:.5 /Db6:.5 /C6:.5 Bb5:.5 G5:.5 {sw('G4', 'G5', 2)}", f"{sw('Bb4', 'Bb5', 2)} {sw('D5', 'D6', 2)} {sw('F5', 'F6', 2)} /D6:1", "/C6:1 G5:.5 E5:.5 /G5:1 C5:1",
          f"{sw('G4', 'G5', 8)}", f"{sw('Bb4', 'Bb5', 4)} {sw('D5', 'D6', 4)}", "/G6:2 Eb6:.5 Bb5:.5 G5:1", "F#5:.25' F#5:.25' A5:.25' A5:.25' C6:.25' C6:.25' D6:.25' D6:.25' /F#6:2"])
s = Song("Bring Your Own Bucket", 92, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Whole Building", 53, pan=.3, mix=-4), "fz": track("Riff Guitar", 30, pan=-.55, mix=0), "g2": track("Scratch Guitar", 29, pan=.6, mix=-7), "so": track("Light Switch Guitar", 29, pan=.15, mix=-2),
    "bs": track("Bass", 34, mix=3), "dr": kit("SoCal Kit", 2, gm=16)}, swing=.06, seed=1992, by="In the spirit of Rage Against the Machine")
SCR = [("g2", "..mm..m...mm.mm." "..mm..m.m.m..mUm")]; HIT = [("g2", "D..D..D...D..D.." "D..D..D.D...uuD.")]
s.sec("One drip", "Gm | Gm | Gm | Gm", drums=D0, lead=("bs", J([W1, W2, W1, A4]), -24, 84, False), vel=.76)
s.sec("Riff", "Gm | Gm | Gm | Gm", drums=D2, fill=FILL, lead=all_in(J([A1, A2, A3, A4])), vel=1.03, crash=True)
s.sec("Verse 1", VC, drums=D1, strum=SCR, lead=[("bs", J([W1, W2, W1, W3, W1, W6, W4, W5]), -24, 88, False), ("so", CHIRP, 0, 68, False)], vel=.86, words="""Water in the hallway, water in the hall light
Six floors of people getting rained on all night
Called up the landlord, landlord sent a letter
Letter said the weather would be getting better
Then he sent a bucket with a bow around the handle
Company card and a complimentary candle
Nine hundred dollars for a room with a river
And he wants it on the first, and he wants it delivered""")
HOOK = "Bring your own bucket\nBring it to his door\nBring your own bucket\nPour it on his floor"
CR = [A1, A2, BB, CC_, A3, A4, EE, DD]; CH = dict(fill=FILL, strum=HIT, harm=("bv", 92), crash=True)
s.sec("Chorus 1", CC, drums=D2, lead=all_in(J(CR), 86) + [("ld", C1)], vel=1.04, words=HOOK, **CH)
s.sec("Verse 2", VC, drums=D1, fill=FILL, strum=[("g2", "....m..m....m.m." "..m.m..m..mmU.m.")], lead=[("bs", J([W6, W1, W2, W3, W6, W2, W4, W5]), -24, 90, False), ("fz", J(["r:4", "r:2 Db4:.5 C4:.25 Bb3:.25 G3:1"] * 3 + ["r:4", "r:2 C4:.5 A3:.5 F#3:1"]), -12, 74, False), ("so", CHIRP2, 0, 66, False)], vel=.9, words="""Mrs. Ortega has a pot on the pillow
Kid in 4B floats a boat by the window
Baby in the bathtub, that's where it's driest
Top floor pays extra, the puddles are highest
I wrote it all down and I sent him the paper
He sent back a man with a clipboard and a stapler
Man wrote damp, man wrote minor
Man wore boots from a better designer""")
s.sec("Chorus 2", CC, drums=D3, lead=all_in(J([A3, A2, BB, CC_, A1, A4, EE, DD]), 88) + [("ld", C2)], vel=1.06, words=HOOK, **CH)
s.sec("Light switch", CC, 2, drums=SW, fill=FILL, strum=[("g2", "m.m.m.m.m.m.m.m." "m.mmm.m.m.mmm.mm")], lead=[("bs", J([A1, A1, BB, CC_, A3, A3, EE, DD, W1, A2, BB, W4, A1, A4, EE, DD]), -24, 92, False), ("so", SOLO, 0, 92, False)], vel=1.0, crash=True)
s.sec("Only water", "Gm | Gm | Gm | Gm | Gm | Gm | Gm | D", drums={"K": "x..............." * 4 + "x...x...x...x..." * 3 + "x.x.x.x.x.x.x.x.", "X": "....x.......x..." * 4 + "................" * 4, "S": "................" * 5 + "....o.......o..." + "..o.o.o...o.o.o." + "xxxxxxxxXXXXXXXX", "H": "x...x...x...x..." * 4 + "x.x.x.x.x.x.x.x." * 4}, lead=[("bs", J([W6, "G3:3 r:1", W6, "G3:1 r:1 F3:1 F#3:1", W1, W2, A4, "D4:.5 D4:.5 D4:.5 D4:.5 D4:.25 D4:.25 D4:.25 D4:.25 D4:.5 F#3:.5"]), -24, 80, False), ("so", J(["r:4", "r:3 D5:1", "r:4", "r:3 Db5:1", "r:2 /G5:2", "r:2 /Bb5:2", "/C6:2 /Db6:2", sw("D5", "D6", 8)]), 0, 62, False)], strum=[("g2", "................" * 4 + "m.m.m.m.m.m.m.m." * 3 + "mmmmmmmmDuDuDuDu")], vel=.8, words="""(spoken) It's only water
It's only water
It's only water
It's only water""")
s.sec("Verse 3", VC, drums=D1, fill=FILL, strum=SCR, lead=[("bs", J([A1, W2, A5, W3, W1, A6, W4, W5]), -24, 92, False), ("fz", J([A1, "r:4", A5, "r:4", "r:4", A6, "r:4", "D4:.5 r:1.5 D4:.5 r:1.5"]), -12, 78, False), ("so", J(["r:4"] * 5 + ["r:3 G5:.25' G5:.25' Bb5:.5'", "r:4", "r:3 F#5:1"]), 0, 66, False)], vel=.94, words="""Forty of us walked there, nobody was shouting
Forty full buckets and nobody counting
Marble on the floor and a man at the table
He said, can you leave it? We said, we are able
He said, who is paying for the rug and the leather?
We handed him his letter. It was all about the weather
Somebody had tied a little bow on a handle
Somebody else had remembered the candle""")
s.sec("Chorus 3", CC, 2, drums=D3, lead=all_in(J(CR + [A5, A6, B2, C22, A5, A4, EE, DD]), 90) + [("so", J(["r:4", "r:2 /G5:1 /Bb5:1", "r:4", "r:2 /E5:1 /G5:1", "r:4", "r:2 /D6:1 /Db6:1", "r:4", "/D6:4"] + ["r:4"] * 8), 0, 78, False), ("ld", C1 + " | " + C3)], vel=1.11, words=HOOK + """
Bring your own kettle, bring your own pot
Bring him every drop of the rain that you've got
Bring your own bucket, bring your own cup
Hold it up high till he's looking up""", **CH)
s.sec("Last drip", "Gm | Gm | Gm | Gm", drums={**D3, "C": "x..............."}, lead=all_in(J([A5, A2, A6, "G3:.25 G3:.25 r:.5 Bb3:.5 C4:.5 Db4:.5 C4:.5 G3:1"]), 96), vel=1.1, crash=True)
s.end("G5", ("g2",), 4)
s.own_drums = True; s.drums_over = 1; s.space = .6; s.feel = "hiphop"; s.ride = {"Verse 1": 1, "Only water": -1, "Chorus 3": 1}
s.tag = "rap, shouted, tight, angry, funk metal"; s.wet = .08
