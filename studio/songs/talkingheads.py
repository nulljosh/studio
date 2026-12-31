from band import Song, track, kit
# A man labels everything in the house. Then his wife borrows the label maker. One key, a lot of small parts that never line up, and the chorus finally opens the windows.
D0 = {"K": "x.....x.....x..." "x..x........x...", "s": "x.xxx.xxx.xxx.xx", "X": "....o.....o....." "....o.......o..o"}
D1 = {"K": "x..x..x...x....." "x..x......x..x..", "S": "....X..g.g..X..." "....X..g....X.g.", "H": "x.xxx.x.x.xxx.x.", "s": "..x...x...x...x."}
D2 = {"K": "x..x..x...x..x.." "x..x..x.x.....x." "x..x..x...x..x.." "x.x...x...xx....", "S": "....X..g.g..X..g", "H": "x.x.x.x.x.x.x.x.", "O": "..............x." "................", "B": "x..x..x...x.x..." "x..x..x.x...x..."}
D3 = {**D2, "T": "..x...x...x...x.", "L": "............X..." "....X.......X..."}
DOWN = {"X": "....x.......x...", "s": "x.o.x.o.x.o.x.oo", "B": "x.....o.....x..." "..o.....x......."}
FILL = {"K": "x..x..x...x.....", "S": "....X..x.xX.X.XX", "2": "........x.......", "3": "...........x.x.."}
STOP = {"K": "x..x..x.........", "S": "....X.......XX.X"}
VC, CC, BC = "A7 | A7 | D/A | G | A7 | A7 | D/A | G", "D | E | F#m | A | D | E | G | A", "F#m7 | F#m7 | G6 | G6 | F#m7 | F#m7 | Bm7 | E7sus4"
V1 = """r:.5 E4:.5 A4:.5 A4:.5 C#5:.5 A4:.5 G4:.5 E4:.5 | r:.5 E4:.5 A4:.5 A4:.5 C#5:.5 B4:.5 A4:1 | r:.5 A4:.5 D5:.5 D5:.5 D5:.5 C5:.5 A4:.5 F#4:.5 | B4:.5 A4:.5 G4:.5 A4:.5 B4:1 r:1 | C#5:.5 C#5:.5 E5:.5 C#5:.5 r:.5 A4:.5 G4:.5 E4:.5 | C#5:.5 C#5:.5 E5:.5 E5:.5 r:.5 G4:.5 A4:1 | r:.5 A4:.5 F#4:.5 A4:.5 D5:.5 A4:.5 F#4:.5 A4:.5 | r:.5 G4:.5 B4:.5 B4:.5 D5:.5 E5:.5 D5:1"""
V2 = """r:.5 C#5:.5 C#5:.5 B4:.5 C#5:.5 A4:.5 E5:1 | r:.5 C#5:.5 C#5:.5 B4:.5 A4:.5 G4:.5 A4:1 | r:.5 F#4:.5 A4:.5 A4:.5 D5:.5 D5:.5 F#5:.5 D5:.5 | r:.5 B4:.5 D5:.5 B4:.5 G4:.5 A4:.5 B4:1 | r:.5 E5:.5 E5:.5 C#5:.5 A4:1 r:.5 C#5:.5 | E5:.5 C#5:.5 G4:1 r:.5 A4:.5 C#5:1 | r:.5 A4:.5 F#5:.5 D5:.5 r:.5 A4:.5 F#5:.5 D5:.5 | r:.5 D5:.5 D5:.5 B4:.5 G4:.5 B4:.5 D5:1"""
V3 = """r:.5 A4:.5 C#5:.5 C#5:.5 E5:.5 C#5:.5 A4:.5 G4:.5 | r:1 A4:.5 A4:.5 E4:.5 G4:.5 A4:1 | r:.5 F#4:.5 D5:.5 D5:.5 A4:.5 B4:.5 A4:.5 F#4:.5 | r:.5 G4:.5 B4:.5 D5:.5 r:.5 D5:.5 B4:1 | r:.5 E5:.5 G5:.5 E5:.5 C#5:.5 A4:.5 C#5:.5 A4:.5 | r:.5 A4:.5 C#5:.5 r:.5 C#5:.5 B4:.5 A4:1 | r:.5 A4:.5 D5:.5 D5:.5 F#5:.5 D5:.5 A4:.5 D5:.5 | r:.5 D5:.5 D5:.5 B4:.5 G4:.5 A4:.5 B4:1"""
H = "r:1 F#4:.5 A4:.5 D5:1 D5:1 | B4:1 G#4:.5 B4:.5 E5:1 r:1 | r:.5 A4:.5 C#5:1 C#5:.5 B4:.5 A4:1"
C1 = H + """ | C#5:1 E5:2 r:1 | A4:.5 D5:.5 F#5:1 D5:.5 F#5:.5 A5:1 | G#5:1 E5:1 B4:1 r:1 | r:.5 B4:.5 D5:1 D5:.5 E5:.5 D5:1 | C#5:1 A4:2 r:1"""
C2 = H + """ | E5:1 A5:2 r:1 | F#5:.5 F#5:.5 A5:1 F#5:.5 E5:.5 D5:1 | E5:1 G#5:1 B5:1 r:1 | r:.5 D5:.5 G5:1 B5:.5 A5:.5 G5:1 | E5:1 C#5:2 r:1"""
C3 = """r:1 A4:.5 D5:.5 F#5:1 F#5:1 | G#5:1 E5:.5 G#5:.5 B5:1 r:1 | r:.5 C#5:.5 F#5:1 A5:.5 F#5:.5 C#5:1 | E5:1 C#5:2 r:1 | D5:.5 F#5:.5 A5:1 A5:.5 F#5:.5 D5:1 | B4:1 E5:1 G#5:1 r:1 | r:.5 G5:.5 B5:1 G5:.5 E5:.5 D5:1 | E5:1 A5:2 r:1"""
BR = """C#5:2 r:1 E5:.5 E5:.5 | A4:1 r:3 | B4:.5 G4:.5 r:1 D5:.5 D5:.5 B4:.5 G4:.5 | r:4 | C#5:2 r:1 A4:.5 A4:.5 | F#4:1 r:3 | B4:.5 B4:.5 D5:1 A4:1 F#4:1 | B4:2 r:2"""
# a clavinet that answers, a small blip that goes round in threes
CV = """r:1.5 G4:.25 A4:.25 r:.5 E4:.5 G4:.5 A4:.5 | r:2.5 C#5:.25 A4:.25 G4:.5 r:.5 | r:1.5 F#4:.25 A4:.25 r:.5 D5:.5 r:1 | B4:.25 G4:.25 r:2 D4:.5 G4:1 | r:1.5 A4:.25 G4:.25 r:.5 C#5:.5 A4:.5 r:.5 | r:.5 E4:.25 G4:.25 r:1.5 A4:.5 r:1 | r:2.5 A4:.25 F#4:.25 D4:1 | r:.5 B4:.25 D5:.25 B4:.5 G4:.5 r:2"""
CV2 = """A4:.25 A4:.25 r:1 G4:.5 E4:.5 r:.5 A4:1 | r:1 C#5:.5 r:.5 A4:.25 G4:.25 E4:.5 r:1 | D5:.25 D5:.25 r:1 A4:.5 F#4:.5 r:.5 A4:1 | r:1 B4:.5 r:.5 G4:.25 D4:.25 G4:.5 r:1 | r:.5 E5:.5 C#5:.5 A4:.5 r:1 G4:.25 A4:.25 r:.5 | C#5:.5 r:1 E4:.5 G4:.5 A4:.5 r:1 | r:.5 F#5:.5 D5:.5 A4:.5 r:2 | D5:.5 r:1 B4:.5 G4:.5 B4:.5 r:1"""
SY = """A5:.75' E5:.75' C#5:.75' A5:.75' G5:.5' E5:.5' | r:4 | A5:.75' F#5:.75' D5:.75' A5:.75' F#5:.5' D5:.5' | r:4 | G5:.75' E5:.75' A5:.75' C#6:.75' A5:.5' E5:.5' | r:4 | D6:.75' A5:.75' F#5:.75' D5:.75' A5:.5' F#5:.5' | B5:.75' G5:.75' D5:.75' G5:1.75'"""
# the guitar solo is all elbows
SO = """/A5:.5 A5:.25 G5:.25 r:.5 /C6:.5 A5:.5 r:.5 E5:1 | G5:.25 A5:.25 r:.5 /E6:1 C#6:.5 A5:.5 r:1 | /F#6:.75 D6:.75 A5:.5 r:.5 F#5:.5 A5:1 | /B5:.5 r:.5 /B5:.5 r:.5 D6:.25 B5:.25 G5:.5 D5:1 | C#6:.25 C#6:.25 C#6:.25 A5:.25 r:.5 G5:.5 /E5:1 r:1 | /G6:1.5 E6:.5 C#6:.5 A5:.5 r:1 | A5:.25 D6:.25 F#6:.5 r:.5 D6:.5 A5:.5 F#5:.5 D5:1 | /G5:.5 B5:.5 D6:.5 /B5:1.5 r:1"""
s = Song("I Bought a Label Maker", 116, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Everybody Else", 53, pan=.3, mix=-5), "g1": track("Scratch Guitar", 27, pan=-.55, mix=-5), "g2": track("Chop Guitar", 28, pan=.55, mix=-7), "cv": track("Clavinet", 7, pan=-.25, mix=-7), "sy": track("Blip", 81, pan=.4, mix=-13), "so": track("Lead Guitar", 28, pan=.1, mix=-2),
    "or": track("Organ", 16, pan=.2, mix=-9), "bs": track("Bass", 33, mix=3), "dr": kit("Garage Kit", 0, gm=8)}, swing=.05, seed=1980, by="In the spirit of Talking Heads")
B0 = "0:2:R! 3:1:R 6:2:O 10:2:7 13:2:5 || 0:2:R! 3:1:R 6:1:5 8:2:7 14:2:O || 0:2:R! 3:1:R 6:2:O 10:2:5 13:3:R || 0:2:R! 3:2:R 6:2:5 10:1:3 12:2:2 14:2:A"
B1 = "0:3:R! 3:2:R 6:2:5 8:2:O 11:2:5 14:2:R || 0:3:R! 4:2:O 7:2:5 10:2:R 12:2:3 14:2:A || 0:2:R! 3:3:R 6:2:O 8:2:R 10:3:5 14:2:7 || 0:3:R! 3:2:5 6:2:O 8:3:5 12:2:3 14:2:A"
G1 = [("g1", "..uu..u...uu.u.." "..uu..u.u...uu..")]; G2 = [("g1", "D.uu.uD.D.uu.uDu" "D.uu.uD.uu.uD.uu"), ("g2", "....u..u....u..." "....u.....u.u...", 5)]; G3 = [("g1", "D.uuDuD.D.uuDuDu"), ("g2", "..u.u..u..u.u..u" "..u.u.u...u.uu..", 5)]
OR = [("or", 3, 57, 73, 66)]
s.sec("Batteries included", VC, drums=D0, fill=STOP, bass=B0, lead=("cv", CV, 0, 78, False), vel=.82)
s.sec("Verse 1", VC, drums=D1, bass=B0, strum=G1, lead=[("cv", CV2, 0, 58, False), ("ld", V1)], vel=.86, words="""I bought a label maker
It came with batteries
I labelled all the light switches
I labelled all the keys
This is a door. It's labelled
This is a chair. It's fine
I put one on the thermostat
And now I know it's mine""")
HOOK = "It says it on the front of it\nYou can read it from the hall\nEverything is what it says it is\nAnd I ask it, is that all"
CH = dict(fill=FILL, bass=B1, harm=("bv", 84), hold=OR, crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=D2, strum=G2, lead=("ld", C1), vel=1.0, **CH)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B0, strum=G1, lead=[("sy", SY, 0, 60, False), ("ld", V2)], vel=.89, words="""I labelled the drawer for spoons
And then I labelled the spoons
My neighbour said it's very neat
I did his house by noon
I labelled him. He let me
It's Tom. It's on his shirt
I did the dog, I did the hose
I put one on the dirt""")
s.sec("Chorus 2", CC, drums=D2, strum=G2, lead=("ld", C2), vel=1.03, **CH)
s.sec("Elbows", VC, drums=D3, fill=STOP, bass=B1, strum=G1, lead=[("cv", CV, 0, 66, False), ("so", SO, 0, 90, False)], vel=1.0)
s.sec("The list", BC, drums=DOWN, bass="0:3:R 6:2:5 || 10:2:O 13:3:R", lead=[("sy", "r:2 C#6:.5' A5:.5' F#5:1' | r:4 | r:3 B5:.5' D6:.5' | r:2 E6:.5' B5:.5' G5:1' | r:2 E5:.5' A5:.5' C#6:1' | r:4 | r:3 D5:.5' F#5:.5' | r:2 A5:.5' B5:.5' E6:1'", 0, 56, False), ("ld", BR)], hold=[("or", 3, 55, 71, 46)], vel=.74, words="""Stairs. More stairs
Window. Other window
Hand. Other hand
This one I left blank""")
s.sec("Verse 3", VC, drums=D1, bass=B0, strum=G1, lead=[("cv", CV2.replace("A4:.25 A4:.25", "E5:.25 C#5:.25").replace("r:.5 E5:.5 C#5:.5", "r:.5 A4:.5 G4:.5"), 0, 54, False), ("ld", V3)], hold=[("or", 3, 57, 73, 44)], vel=.88, words="""My wife picked up the label maker
She typed and took her time
She pressed it on my forehead
She said, now that one's mine
I asked her what she'd put on it
She said, don't ask me twice
I wore it on the bus to work
And everyone was nice""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, bass=B1, strum=G3, hold=OR, crash=True, harm=("bv", 92), vel=1.08, lead=[("cv", " | ".join(["r:4", "r:3 B4:.5 G#4:.5", "r:4", "r:3 E5:.5 C#5:.5", "r:4", "r:3 E5:.5 B4:.5", "r:4", "r:3 C#5:.5 E5:.5"] * 2), 0, 74, False), ("ld", C1 + " | " + C3)], words=HOOK + """
It says it on the front of me
They can read it down the hall
Everyone is what it says they are
And I never asked at all""")
s.sec("Batteries not included", "A7 | A7 | D/A | G", drums=D0, bass=B0, lead=("cv", CV.split(" | r:1.5 A4")[0].replace("E4:.5 G4:.5 A4:.5", "C#5:.5 A4:.5 G4:.5"), 0, 66, False), strum=G1, vel=.76, words="(spoken) Stairs. More stairs")
s.end("A7", ("g1", "or"), 4)
s.own_drums = True; s.drums_over = 0; s.space = .5; s.ride = {"The list": -1, "Chorus 3": 1}
s.feel = "funk"; s.tag = "singing, nervous, yelping, half talking, funk, art rock"; s.wet = .08
