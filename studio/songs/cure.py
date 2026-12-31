from band import Song, track, kit
# A birthday balloon comes down an inch a day. Two minutes of slow drums and a low six string before anybody sings, and it never hurries after that either.
D1 = {"K": "x.......x......." "x.......x.x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "3": "................" "..............x."}
D2 = {"K": "x.....x.x......." "x.....x.x.x....." "x.....x.x......." "x..x..x.x.......", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X..g....X.x.", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
D3 = {**D2, "O": "..x...x...x...x.", "2": "................" "..............x." "................" "..........x.....", "3": "................" "...............x" "................" "............x..."}
TOM = {"3": "x.....x.x.......", "2": "....x.......x...", "K": "x.......x.......", "T": "....x.......x..."}
SOFT = {"K": "x...............", "X": "........x.......", "s": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x.......x.......", "S": "....X...x.X.X.xX", "1": "......x.........", "2": "........x..x....", "3": ".............x.."}
VC, CC, IC = "E | E | C#m7 | C#m7 | A | A | F#m7 | B7sus4", "A | E | B | C#m7 | A | E | F#m7 | B", "Emaj7 | Emaj7 | Amaj7 | Amaj7 | C#m7 | C#m7 | F#m7 | B7sus4"
V1 = """r:1 E4:.5 G#4:.5 B4:1 G#4:.5 B4:.5 | G#4:.5 F#4:.5 E4:1.5 r:1.5 | r:1 E4:.5 G#4:.5 C#5:1 B4:.5 G#4:.5 | B4:.5 G#4:2 r:1.5 | r:.5 C#5:.5 E5:1 C#5:.5 B4:.5 A4:.5 B4:.5 | C#5:.5 A4:1.5 r:2 | r:.5 A4:.5 C#5:.5 C#5:.5 E5:1 C#5:.5 A4:.5 | B4:2.5 r:1.5"""
V2 = """r:.5 G#4:.5 B4:.5 B4:.5 E5:.5 D#5:.5 B4:.5 G#4:.5 | B4:.5 E4:1.5 r:2 | r:.5 G#4:.5 C#5:1 B4:.5 C#5:.5 E5:1 | C#5:2 r:2 | r:.5 A4:.5 C#5:.5 E5:.5 E5:.5 D#5:.5 C#5:1 | E5:.5 C#5:1.5 r:2 | r:.5 F#4:.5 A4:.5 A4:.5 C#5:.5 E5:.5 C#5:.5 A4:.5 | F#4:2.5 r:1.5"""
V3 = """r:.5 B4:.5 E5:.5 D#5:.5 E5:.5 B4:.5 G#4:.5 F#4:.5 | E4:.5 G#4:1.5 r:2 | r:.5 B4:.5 G#4:1 C#5:.5 B4:.5 G#4:1 | E5:2 r:2 | r:.5 C#5:.5 C#5:.5 D#5:.5 E5:.5 D#5:.5 C#5:1 | A4:.5 E5:1.5 r:2 | r:.5 C#5:.5 A4:1 F#4:.5 A4:.5 C#5:1 | E5:2 r:2"""
V4 = """r:.5 E4:.5 G#4:.5 G#4:.5 B4:.5 G#4:.5 E4:.5 F#4:.5 | G#4:.5 E4:1.5 r:2 | r:.5 E4:.5 G#4:.5 G#4:.5 C#5:1 B4:.5 G#4:.5 | B4:2 r:2 | r:.5 A4:.5 C#5:.5 B4:.5 A4:1 r:.5 A4:.5 | C#5:.5 B4:.5 A4:1 r:2 | r:.5 A4:.5 C#5:1 E5:.5 C#5:.5 A4:1 | B4:3 r:1"""
H = "r:.5 A4:.5 C#5:.5 E5:.5 C#5:.5 E5:1.5 | r:.5 E5:.5 G#5:.5 F#5:.5 E5:2 | r:.5 D#5:.5 F#5:1 D#5:.5 C#5:.5 B4:1 | G#4:3 r:1"
C1 = H + " | r:.5 C#5:.5 E5:.5 A5:.5 E5:.5 C#5:1.5 | r:.5 B4:.5 E5:.5 F#5:.5 G#5:2 | r:.5 C#5:.5 C#5:.5 E5:.5 F#5:1 E5:.5 C#5:.5 | D#5:3 r:1"
C2 = H + " | r:.5 E5:.5 A5:.5 G#5:.5 E5:.5 C#5:1.5 | r:.5 G#5:.5 B5:.5 G#5:.5 E5:2 | r:.5 E5:.5 F#5:.5 A5:.5 F#5:1 E5:.5 C#5:.5 | F#5:3 r:1"
C3 = "r:.5 E5:.5 A5:.5 B5:.5 C#6:.5 A5:1.5 | r:.5 G#5:.5 B5:.5 G#5:.5 E5:2 | r:.5 F#5:.5 B5:1 A5:.5 F#5:.5 D#5:1 | E5:3 r:1 | r:.5 E5:.5 C#5:.5 E5:.5 A5:.5 E5:1.5 | r:.5 E5:.5 G#5:.5 B5:.5 G#5:2 | r:.5 A5:.5 F#5:.5 E5:.5 C#5:1 A4:.5 C#5:.5 | B4:3 r:1"
SX = """E4:1.5 F#4:.5 G#4:1 B4:1 | G#4:1 F#4:1 E4:2 | C#4:1.5 E4:.5 A4:1 G#4:1 | E4:1 C#4:1 A3:2 | G#4:1.5 A4:.5 B4:1 C#5:1 | E5:1 B4:1 G#4:2 | F#4:1 A4:1 C#5:1.5 A4:.5 | B4:1 A4:1 F#4:2"""
SV = "r:2 B4:1 G#4:1 | r:4 | r:2 G#4:1 E4:1 | r:4 | r:2 E4:1 C#4:1 | r:4 | r:2 A4:1 C#5:1 | r:3 F#4:1"
SU = """B4:.5 G#4:.5 E4:.5 F#4:.5 G#4:.5 B4:.5 E5:1 | D#5:.5 B4:.5 G#4:.5 B4:.5 E4:2 | C#5:.5 A4:.5 E4:.5 G#4:.5 A4:.5 C#5:.5 E5:1 | G#5:.5 E5:.5 C#5:.5 B4:.5 A4:2 | E5:.5 C#5:.5 G#4:.5 B4:.5 C#5:.5 E5:.5 G#5:1 | F#5:.5 E5:.5 C#5:.5 B4:.5 G#4:2 | A4:.5 C#5:.5 E5:.5 F#5:.5 A5:1 F#5:1 | E5:.5 F#5:.5 B4:.5 A4:.5 F#4:2"""
SC = """A4:1 E4:.5 A4:.5 C#5:2 | B4:1 G#4:.5 B4:.5 E4:2 | F#4:1 B4:.5 C#5:.5 D#5:2 | E5:1 C#5:.5 B4:.5 G#4:2 | C#5:1 A4:.5 E4:.5 A4:2 | G#4:1 B4:.5 E5:.5 B4:2 | A4:1 F#4:.5 A4:.5 C#5:2 | B4:1 F#4:.5 A4:.5 D#4:2"""
BL = "B5:.5 G#5:.5 r:1 E5:.5 B5:.5 r:1 | r:4 | G#5:.5 E5:.5 r:1 C#5:.5 G#5:.5 r:1 | r:4 | A5:.5 E5:.5 r:1 C#5:.5 A5:.5 r:1 | r:4 | F#5:.5 C#5:.5 r:1 A5:.5 E5:.5 r:1 | r:2 F#5:.5 B5:.5 r:1"
BL2 = "r:2 E5:.5 G#5:.5 B5:1 | r:4 | r:2 C#5:.5 E5:.5 G#5:1 | r:4 | r:2 E5:.5 A5:.5 C#6:1 | r:4 | r:2 C#5:.5 F#5:.5 A5:1 | r:3 B5:.5 F#5:.5"
s = Song("Balloon on the Ceiling", 104, {
    "ld": track("The Tune", 54, mix=0), "sx": track("Six String Bass", 27, pan=.15, mix=0), "g1": track("Watery Guitar", 28, pan=-.5, mix=-5), "ac": track("Acoustic Guitar", 25, pan=.5, mix=-8), "st": track("Synth Strings", 50, pan=-.1, mix=-4), "ce": track("Small Bells", 11, pan=.4, mix=-9), "pd": track("Pad", 89, mix=-12), "pn": track("Piano", 0, pan=-.3, mix=-9),
    "bs": track("Bass", 33, mix=3), "dr": kit("SoCal Kit", 0, gm=8)}, swing=.02, seed=1989, by="In the spirit of The Cure")
B1 = "0:2:R! 2:2:R 4:2:R 6:2:R 8:2:5 10:2:5 12:2:R 14:2:3 || 0:2:R! 2:2:R 4:2:3 6:2:3 8:2:5 10:2:3 12:2:2 14:2:A"
B2 = "0:2:R! 2:2:R 4:2:R 6:2:5 8:2:O 10:2:5 12:2:3 14:2:5 || 0:2:R! 2:2:R 4:2:5 6:2:R 8:2:O 10:2:O 12:2:5 14:2:A || 0:2:R! 2:2:5 4:2:3 6:2:5 8:2:R 10:2:R 12:2:5 14:2:3 || 0:2:R! 2:2:R 4:2:3 6:2:5 8:2:6 10:2:5 12:2:3 14:2:A"
P1 = [("g1", "R 2 1 3 2 1 3 2 || 1 2 3 1 2 3 1 2", 2)]; P2 = [("g1", "1 3 2 1 2 3 1 2 || 2 1 3 1 2 1 3 2 || 3 1 2 3 1 2 3 1 || 1 2 1 3 2 1 2 3", 4)]
AC = [("ac", "D...D.uuD.u.D.uu")]
s.sec("Seven o'clock", IC, drums=SOFT, fill=FILL, bass="0:15:R", hold=[("pd", 4, 52, 71, 70)], lead=("ce", BL, 0, 66, False), vel=.76)
s.sec("Intro", IC, drums=D1, fill=FILL, bass=B1, pick=P1, hold=[("st", 3, 57, 76, 72)], lead=("sx", SX, 0, 88, False), vel=.92, crash=True)
s.sec("Verse 1", VC, drums=D1, bass=B1, pick=P1, lead=[("sx", SV, 0, 58, False), ("ld", V1)], vel=.85, words="""The balloon is on the ceiling
From the night that you were here
It's red and it has your name on
With a ribbon by my ear""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B1, pick=P2, lead=[("ce", BL2, 0, 54, False), ("ld", V2)], hold=[("st", 3, 55, 72, 52)], vel=.88, words="""By Tuesday it was at the lampshade
By Friday, at the door
It followed when I went to bed
It had never done that before""")
HOOK = "And it's coming down, it's coming down\nAn inch or so a day\nAnd it's coming down, it's coming down\nAnd I don't get in its way"
CH = dict(fill=FILL, bass=B2, strum=AC, pick=P2, crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=D2, lead=[("sx", SC, 0, 70, False), ("ld", C1)], hold=[("st", 4, 57, 78, 74)], vel=1.01, **CH)
s.sec("Six string", IC, drums=D2, fill=FILL, bass=B2, pick=P2, lead=[("ce", BL2, 0, 56, False), ("sx", SU, 0, 92, False)], hold=[("st", 3, 57, 76, 72)], vel=.98)
s.sec("Verse 3", VC, drums=D1, fill=FILL, bass=B1, pick=P1, comp=[("pn", "x...............", 3, 57, 73)], lead=[("sx", SV.replace("B4:1 G#4:1", "G#4:1 E4:1").replace("A4:1 C#5:1", "C#5:1 A4:1"), 0, 56, False), ("ld", V3)], vel=.86, words="""It's by the table now for breakfast
It's at the height of you
I poured it out some orange juice
It's something I could do""")
s.sec("Chorus 2", CC, drums=D3, lead=[("sx", SC.replace("A4:1 E4:.5 A4:.5", "C#5:1 A4:.5 E4:.5").replace("G#4:1 B4:.5 E5:.5", "E5:1 B4:.5 G#4:.5"), 0, 74, False), ("ld", C2)], hold=[("st", 4, 57, 79, 80)], vel=1.05, **CH)
s.sec("Verse 4", VC, drums=SOFT, fill=FILL, bass="0:15:R", hold=[("pd", 4, 52, 71, 70)], lead=[("ce", BL.replace("B5:.5 G#5:.5 r:1 E5:.5 B5:.5", "E5:.5 B5:.5 r:1 G#5:.5 E5:.5"), 0, 50, False), ("ld", V4)], vel=.74, words="""This morning it was on the carpet
It was small and soft and red
I picked it up, I put it down
On your side of the bed""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, bass=B2, strum=AC, pick=P2, crash=True, comp=[("pn", "x...x...x...x...", 3, 60, 77)], hold=[("st", 4, 57, 80, 84)], lead=[("sx", SC + " | " + SC.replace("C#5:2", "E5:2").replace("E4:2", "G#4:2").replace("A4:2", "C#5:2"), 0, 80, False), ("ld", C1 + " | " + C3)], vel=1.08, words=HOOK + "\n" + HOOK.replace("And I don't get in its way", "And I can't get in its way"))
s.sec("Seven o'clock again", "Emaj7 | Amaj7 | Emaj7 | Amaj7", drums=SOFT, hold=[("pd", 4, 52, 71, 70)], lead=("sx", "E4:1.5 F#4:.5 G#4:2 | A4:1 G#4:1 E4:2 | B4:1.5 G#4:.5 E4:2 | C#4:1 E4:3", 0, 66, False), vel=.7)
s.end("E", ("ac", "g1"), 6)
s.own_drums = True; s.drums_over = -2; s.space = 1.2; s.ride = {"Verse 4": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, aching, slow, dreamy, gothic pop, 1989"; s.wet = .24
