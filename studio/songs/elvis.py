from band import Song, track, kit
# He bought a corsage for a dance she didn't wait for. It lives in the icebox, next to the milk. Slow, swaying, four men humming behind him.
D0 = {"K": "x.......o.......", "X": "....o.......o...", "H": "o...o.o.o...o.o."}
D1 = {"K": "x.......x.....o." "x.......x.......", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.......x.....x." "x.....x.x.......", "S": "....x.......x..." "....x.......x.g.", "R": "x.x.x.x.x.x.x.x.", "T": "....o.......o..."}
FILL = {"K": "x.......x.......", "S": "....x...x.x.xtXt", "H": "x.x.x.x."}
VC, V4C, BC = "D | F#7 | G | A7 | D | Bm | Em7 A7 | D A7", "D | F#7 | G | A7 | D | Bm | Em7 A7 | D", "G | Gm6 | D | B7 | E7 | E7 | A7 | A7"
V1 = """r:1 A4:.5 A4:.5 F#4:1.5 A4:.5 | A#4:1 C#5:.5 A#4:.5 F#4:1 C#4:1 | r:1 D5:.5 D5:.5 B4:1 G4:1 | C#5:.5 B4:.5 A4:2 r:1 |
 r:.5 A4:.5 D5:1 D5:.5 F#5:.5 D5:1 | D5:.5 C#5:.5 B4:1 F#4:1 r:1 | r:.5 G4:.5 B4:1 C#5:.5 E5:.5 C#5:1 | A4:1 F#4:.5 D4:1.5 r:1"""
V2 = """r:.5 D5:.5 F#5:1 D5:.5 A4:1.5 | r:.5 F#4:.5 A#4:1 C#5:.5 E5:.5 C#5:1 | r:.5 B4:.5 D5:1 B4:.5 G4:.5 B4:1 | C#5:.5 C#5:.5 E5:2 r:1 |
 r:.5 A4:.5 F#5:1 E5:.5 D5:.5 A4:1 | B4:.5 D5:.5 F#5:1 D5:1 r:1 | r:.5 G4:.5 E5:1 C#5:.5 B4:.5 A4:1 | D5:1 A4:.5 F#4:1.5 r:1"""
V3 = """A4:.5 D5:.5 F#5:1 F#5:.5 D5:.5 A4:1 | C#5:1 E5:.5 C#5:1.5 r:1 | G4:.5 B4:.5 D5:1 D5:.5 B4:1.5 | r:.5 E5:.5 C#5:2 r:1 |
 r:.5 F#5:.5 A5:1 F#5:.5 D5:.5 F#5:1 | F#5:1 D5:.5 B4:1 B4:.5 r:1 | r:.5 B4:.5 E5:1 C#5:.5 A4:1.5 | F#5:.5 E5:.5 D5:1 A4:1 r:1"""
V4 = """r:.5 A4:.5 A4:1 D5:.5 D5:.5 F#4:1 | A#4:.5 C#5:.5 F#5:1 C#5:1 r:1 | r:.5 D5:.5 B4:1 D5:.5 G5:.5 D5:1 | C#5:1 B4:.5 A4:1.5 r:1 |
 r:.5 D5:.5 D5:1 F#5:.5 A5:.5 F#5:1 | F#5:.5 E5:.5 D5:1 B4:1 r:1 | r:.5 E5:.5 G5:1 E5:.5 C#5:.5 A4:1 | D5:1.5 A4:.5 D4:1 r:1"""
B1 = """r:.5 D5:.5 G5:1 D5:.5 B4:.5 G5:1 | G5:.5 E5:.5 D5:1 Bb4:1 r:1 | r:.5 F#5:.5 A5:1 F#5:.5 D5:.5 F#5:1 | D#5:1 F#5:.5 B4:1.5 r:1 |
 r:.5 E5:.5 G#5:.5 G#5:.5 B5:1 G#5:1 | E5:.5 D5:.5 E5:1 B4:1 r:1 | r:.5 A4:.5 C#5:1 E5:.5 G5:1.5 | r:.5 E5:.5 C#5:1 B4:.5 A4:1.5"""
B2 = """B4:.5 D5:.5 G5:1 G5:.5 D5:.5 B4:1 | E5:.5 D5:.5 Bb4:1 G4:1 r:1 | r:.5 D5:.5 F#5:1 A5:.5 F#5:.5 D5:1 | F#5:1 D#5:.5 B5:1.5 r:1 |
 r:.5 B4:.5 E5:1 G#5:.5 B5:.5 G#5:1 | B5:.5 G#5:.5 E5:1 D5:1 r:1 | r:.5 C#5:.5 E5:1 A5:.5 G5:.5 E5:1 | C#5:1 B4:.5 A4:1.5 r:1"""
GT = """/F#5:1 A5:.5 F#5:.5 D5:1 r:.5 A4:.5 | /C#5:.5 E5:.5 F#5:.5 A#5:.5 /C#6:1.5 A#5:.5 | /B5:.5 D6:.5 B5:.5 G5:.5 D5:1 r:.5 G5:.5 | /A5:.5 G5:.5 E5:.5 C#5:.5 A4:1 r:1 |
 r:.5 D5:.5 F#5:.5 A5:.5 /D6:1 A5:1 | /F#5:.5 B5:.5 D6:.5 B5:.5 /F#5:1.5 E5:.5 | G5:.5 B5:.5 D6:.5 B5:.5 /C#6:.5 A5:.5 G5:.5 E5:.5 | F#5:.5 A5:.5 /D6:1 A5:.5 G5:.5 E5:1"""
GL = """D5:1 F#5:.5 D5:.5 r:2 | r:3.5 E5:.5 | /G5:.5 B5:.5 G5:.5 r:.5 r:2 | r:4 | r:2 /F#5:1 F#5:1 | r:4 | r:4 | D5:.5 F#5:.5 F#5:1 r:2"""
ANS = "r:4 | r:3 F#4:.5 A#4:.5 | r:4 | r:3 E4:.5 G4:.5 | r:4 | r:3 D4:.5 F#4:.5 | r:4 | r:2.5 F#4:.5 G4:.5 A4:.5"
ANS2 = "r:3.5 D4:.5 | r:3 A#3:.5 C#4:.5 | r:3.5 G4:.5 | r:3 C#4:.5 E4:.5 | r:3.5 F#4:.5 | r:3 B3:.5 D4:.5 | r:3.5 E4:.5 | r:3 D4:.5 C#4:.5"
LOW = "D3:1.5' D3:.5' A2:1' D3:1' | F#3:1.5' F#3:.5' C#3:1' F#3:1' | G3:1.5' G3:.5' D3:1' G3:1' | A3:1' G3:1' E3:1' C#3:1' | D3:1.5' D3:.5' F#3:1' D3:1' | B2:1.5' B2:.5' D3:1' F#3:1' | E3:1' G3:1' A3:1' A2:1' | D3:1' F#3:1' A3:1' A2:1'"
LICK = "r:4 | r:4 | r:4 | r:3 /E5:.33 G5:.33 A5:.34 | r:4 | r:4 | r:4 | r:3 /A4:.33 C#5:.33 E5:.34"
s = Song("Corsage in the Icebox", 76, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Quartet, high", 53, pan=.3, mix=-7), "b2": track("Quartet, low", 52, pan=-.25, mix=-7), "ac": track("Acoustic Guitar", 25, pan=-.4, mix=-4), "so": track("Answer Guitar", 27, pan=.4, mix=-4),
    "pn": track("Piano", 0, pan=.25, mix=-5), "bs": track("Upright Bass", 32, mix=3), "dr": kit("Roots Kit", -4, gm=8)}, swing=.32, unit=8, seed=1956, by="In the spirit of Elvis Presley")
S1, S2 = [("ac", "D...d.u.D...d.u." "D...d.u.D.u.d.u.")], [("ac", "D.u.D.u.D.u.D.u." "D...D.u.D.u.D.uu")]
P1, P2 = [("pn", "..x...x...x...x.", 3, 57, 74)], [("pn", "x.x.x.x.x.x.x.x.", 3, 60, 79)]
BA = "0:6:R 8:6:5 || 0:6:R 8:4:3 12:4:A || 0:6:R 8:6:5 || 0:4:R 4:4:3 8:4:5 12:4:A"; BW = "0:4:R 4:4:3 8:4:5 12:4:6 || 0:4:R 4:4:3 8:4:5 12:4:A || 0:6:O 6:2:5 8:4:3 12:4:5 || 0:4:R 4:4:5 8:4:3 12:4:A"
OO = lambda v: [("bv", 3, 55, 72, v)]
s.sec("Humming", "D | Bm | Em7 | A7", bass="0:15:R", strum=[("ac", "D.......D.....d.")], hold=OO(70), lead=[("b2", "D3:2 A3:2 | B2:2 F#3:2 | E3:2 B3:2 | A2:3 r:1", 0, 66, False), ("so", "r:2 /F#5:1 D5:1 | r:2 /D5:1 B4:1 | r:2 /G5:.5 E5:.5 B4:1 | r:1 /C#5:.5 E5:.5 G5:1 r:1", 0, 64, False)], vel=.76)
s.sec("Verse 1", VC, drums=D0, bass=BA, strum=S1, lead=[("so", LICK, 0, 58, False), ("ld", V1)], vel=.82, words="""There's a white corsage in the icebox
By the butter and the milk
I paid a dollar down in April
It's got a little bow of silk""")
s.sec("Verse 2", VC, drums=D1, bass=BA, strum=S1, comp=P1, lead=[("bv", ANS, 0, 62, False), ("ld", V2)], vel=.87, words="""I pressed my pants, I shined my shoes up
I walked the eight blocks to your door
Your daddy stood there in his slippers
He said you'd left at half past four""")
s.sec("Bridge 1", BC, drums=D2, fill=FILL, bass=BW, strum=S2, comp=P2, hold=OO(78), lead=[("b2", "G3:3 r:1 | G3:2 D3:2 | F#3:3 r:1 | B3:2 F#3:2 | E3:3 r:1 | G#3:2 B3:2 | A3:3 r:1 | G3:1 E3:1 C#3:2", 0, 74, False), ("ld", B1)], vel=1.0, words="""And Mama says, son, throw that out now
She needs the room for Sunday's ham
And I say yes ma'am, in the morning
And shut the lid. And there I am""")
s.sec("Verse 3", VC, drums=D1, bass=BA, strum=S1, comp=P1, lead=[("b2", LOW, 0, 64, False), ("bv", ANS2, 0, 60, False), ("ld", V3)], vel=.88, words="""Now the edges all have gone to brown
And the ribbon's lost its curl
I took it out to fix the pin once
The card still says, To my best girl""")
s.sec("Guitar", VC, drums=D2, fill=FILL, bass=BW, strum=S2, hold=OO(72), lead=[("b2", LOW.replace("D3:1.5' D3:.5' A2:1' D3:1'", "D3:1.5' D3:.5' F#3:1' A3:1'"), 0, 68, False), ("so", GL, 0, 78, False), ("so", GT, 0, 90, False)], vel=.98)
s.sec("Bridge 2", BC, drums=D2, fill=FILL, bass=BW, strum=S2, comp=P2, hold=OO(84), lead=[("b2", "G3:2 B3:2 | Bb3:2 G3:2 | A3:2 F#3:2 | D#3:2 F#3:2 | E3:2 B3:2 | G#3:2 E3:2 | A3:2 G3:2 | E3:1 C#3:1 A2:2", 0, 78, False), ("so", "r:4 | r:3 /G5:.5 Bb5:.5 | r:4 | r:3 /D#5:.5 F#5:.5 | r:4 | r:3 /B5:.5 G#5:.5 | r:4 | r:3 /G5:.5 E5:.5", 0, 68, False), ("ld", B2)], vel=1.06, words="""And the iceman came on Tuesday morning
He looked in there and shook his head
He put the new block down beside it
And moved it further up instead""")
s.sec("Verse 4, just the guitar", V4C, strum=[("ac", "D.......D.....d." "D.......D...d.u.")], bass="0:14:R", hold=OO(50), lead=("ld", V4), vel=.76, words="""Last night I came in late and hungry
I felt around in there for jam
She's got it in a glass of water
And where it used to be, there's ham""")
s.sec("On the table", "G | Gm6 | D/A | A7 | D | D", drums=D0, bass=BA, strum=S1, comp=P1, hold=OO(74), lead=[("b2", "G3:3 r:1 | D3:2 G3:2 | A3:3 r:1 | A2:2 C#3:2 | D3:1.5' D3:.5' A2:1' D3:1' | D3:3 r:1", 0, 70, False), ("ld", "r:1 B4:.5 D5:.5 G5:1.5 D5:.5 | Bb4:1 D5:.5 E5:.5 G5:1 D5:1 | r:1 A4:.5 D5:.5 F#5:1 D5:1 | C#5:.5 B4:.5 A4:2 r:1 | r:4 | r:1 F#4:1 D4:2")], vel=.84, words="""There's a white corsage on the table
By the butter and the milk
Good night""")
s.end("D6", ("ac", "pn"), 6)
s.own_drums = True; s.drums_over = -4; s.space = 1.1; s.ride = {"Verse 4, just the guitar": -1, "Bridge 2": 1}
s.feel = "soul"; s.tag = "singing, deep warm croon, slow, tender, slight tremble"; s.wet = .24
