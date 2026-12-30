from band import Song, track, kit
# she moved two streets away; her cat still comes to his door at five. A sunny tune about not being over it
G = {"K": "x.....x...x....." "x..x......x....." "x.....x...x..x.." "x..x....x.......", "S": "....X..g.g..X..." "....X..g....X..g" "....X..g.g..X..." "....X..g..X.X.gX",
     "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.xx" "x.x.x.x.x.x.x.x." "x.x.x.x.x.r.x...", "O": "................" "................" "................" "..............x.", "s": "..x...x...x...x."}
LOW = {"K": "x.........x.....", "X": "....x.......x..x", "s": "x.x.x.x.x.x.x.x."}
HALF = {"K": "x.....x........." "x......x..x.....", "S": "........X......." "........X.....g.", "R": "x...x...x...x..."}
FILL = {"K": "x.....x.........", "S": "....X..gX.XXg.XX", "H": "x.x.x.x........."}
FIG = [("ac", "R . 2 . 3 . 1 . . 2 . 3 R . 2 . || R . 3 . 2 1 . . 3 . 2 . R . 1+2 .", 0)]
STR = [("ac", "D..uD.uu.uD.D.u." "D..uD.uu..DuD.u.")]
CHOP = [("gt", "..m...m..m....m.", 5)]
VC, V2 = "Dadd9 | Cmaj9 | Dadd9 | Cmaj9 | G6 | Em7 | Cmaj9 | A7sus4", "Em7 | A7 | Dadd9 | Bm7 | Em7 | A7 | Cmaj9 | A7sus4"
PRE = "Bm7 | E7 | G | A7sus4"
CC = "D | F#7 | Bm7 | Am7 D7 | G | Gm6 | D/F# B7 | Em7 A7"
TAG = "G | A | Bbmaj7 C | D"
BR = "Bbmaj7 | C | Dm7 | Am7 | Bbmaj7 | C | G | A7sus4"
BV = "0:5:R 6:2:R 10:3:5 14:2:6 || 0:3:R 3:3:R 8:2:O 10:4:5"
BC = "0:5:R 6:2:5 8:2:O 10:3:5 14:2:A || 0:3:R 3:4:3 8:4:5 14:2:A || 0:5:R 6:2:7 10:3:5 14:2:A || 0:6:R 8:4:R 12:2:5 14:2:A"
V = """F#4:.5 F#4:.5 A4:1 r:.5 F#4:.5 E4:1 | r:.5 E4:.5 G4:.5 E4:.5 D4:1 r:1 | F#4:.5 F#4:.5 A4:.5 B4:.5 A4:1 F#4:1 | r:1 G4:.5 B4:.5 G4:1 r:1 |
 B4:.75 B4:.25 D5:1 B4:1 A4:.5 G4:.5 | r:.5 G4:.5 B4:1 G4:.5 E4:1.5 | E4:.5 G4:.5 B4:1 C5:1 B4:1 | A4:2.5 r:1.5"""
VB = """r:1 G4:.5 B4:.5 D5:1 B4:1 | C#5:.75 A4:.75 G4:.5 E4:1 r:1 | r:.5 F#4:.5 A4:.5 D5:1 A4:.5 F#4:1 | D5:.5 B4:.5 A4:1 F#4:1 r:1 |
 r:1 B4:.5 D5:.5 E5:1 D5:1 | C#5:1.5 A4:.5 E4:1 r:1 | G4:.5 B4:.5 E5:1 D5:.5 B4:.5 G4:1 | A4:1 B4:.5 D5:.5 E5:2"""
P = "D5:1 D5:.5 B4:.5 F#4:1 r:1 | E5:1 D5:.5 B4:.5 G#4:1 r:1 | r:1 B4:.5 D5:.5 G5:1 D5:1 | E5:3 r:1"
C = """A4:.5 F#5:1 E5:.5 D5:1 A4:.5 r:.5 | r:.5 C#5:.5 E5:.5 C#5:.5 A#4:1 r:1 | B4:.5 D5:.5 F#5:.75 E5:.25 D5:1 B4:.5 r:.5 | C5:1 E5:.5 C5:.5 A4:1 r:1 |
 r:.5 B4:.5 D5:.5 G5:1 F#5:.5 D5:1 | E5:1.5 D5:.5 Bb4:1 r:1 | A4:.5 D5:.5 F#5:.5 A5:.5 F#5:.75 D#5:.75 B4:.5 | E5:1 G5:.5 E5:.5 C#5:1 r:1"""
C3 = " | ".join(C.split("|")[:2]) + """ | B4:.5 D5:.5 F#5:.5 B5:1 A5:.5 F#5:1 | G5:1 E5:.5 C5:.5 D5:1 r:1 |
 G5:.5 B5:1 G5:.5 D5:1 B4:.5 r:.5 | r:.5 Bb4:.5 E5:1 G5:.5 E5:.5 D5:1 | A5:1 F#5:.5 A5:.5 B5:1 A5:.5 F#5:.5 | G5:1.5 E5:.5 E5:1 C#5:1"""
TT = "B4:.5 D5:.5 G5:1 D5:1 r:1 | C#5:.5 E5:.5 A5:1 E5:1 r:1 | F5:1 D5:1 G5:1 E5:1 | F#5:1 D5:3"
RIF = "r:.5 D5:.5 G5:.5 B5:.75 A5:.25 G5:.5 D5:1 | r:.5 A4:.5 C#5:.5 E5:1.5 r:1 | A5:.75 F5:.75 D5:.5 E5:.5 G5:.5 C5:1 | D5:2 r:2"
B = """D5:2 A4:1 F4:1 | E5:1.5 D5:.5 C5:1 r:1 | F5:2 D5:1 A4:1 | C5:1.5 B4:.5 A4:1 r:1 |
 D5:1 F5:1 A5:2 | G5:1.5 E5:.5 C5:1 r:1 | B4:1 D5:1 G5:1 B5:1 | A5:3 r:1"""
s = Song("Your Cat Still Likes Me", 104, {"ld": track("Lead Guitar", 27, mix=0), "fl": track("Flute", 73, pan=.3, mix=-5), "ac": track("Acoustic Guitar", 25, pan=-.2, mix=-3), "gt": track("Scratch Guitar", 27, pan=.45, mix=-9),
  "or": track("Organ", 16, pan=.2, mix=-10), "bs": track("Bass", 33, mix=2), "dr": kit("Roots Kit", -9, gm=32)}, swing=.14, seed=1999, by="In the spirit of Sugar Ray")
s.sec("Intro", "Dadd9 | Cmaj9 | Dadd9 | Cmaj9", pick=FIG, vel=.8)
s.sec("Verse 1", VC, drums=LOW, bass=BV, pick=FIG, lead=("ld", V), vel=.88, words="You took the couch and you took the lamp\nLeft me a fork and a parking pass\nTwo streets away and I can see your light\nBut who's that at my door")
s.sec("Pre 1", PRE, drums=LOW, fill=FILL, bass="0:14:R", strum=[("ac", "D.......D.......")], lead=("ld", P), hold=[("or", 3, 57, 74, 56)], vel=.92, words="Five o'clock and right on the dot\nHe wants his dinner")
s.sec("Chorus 1", CC, drums=G, bass=BC, strum=STR, lead=("ld", C), vel=1, crash=True, words="Your cat still likes me, what can I say\nHe walks right past your window every day\nI'll send you a photo, he's fine\nAnd he's eating off the good plate one more time")
s.sec("Break", TAG, drums=G, bass=BV, strum=CHOP, pick=FIG, lead=("fl", RIF), vel=.95)
s.sec("Verse 2", V2, drums=G, bass=BC, strum=CHOP, pick=FIG, lead=("ld", VB), vel=.93, words="I text you proof that he got here\nYou text me back a little thumbs up\nI've had that thumb for two weeks\nI keep on looking like it might be more")
s.sec("Pre 2", PRE, drums=G, fill=FILL, bass="0:6:R 8:6:O", strum=STR, lead=("fl", P), hold=[("or", 3, 57, 74, 60)], vel=.96)
s.sec("Chorus 2", CC, drums=G, bass=BC, strum=STR + CHOP, lead=("ld", C), harm=("fl", 70), vel=1.02, crash=True, words="Your cat still likes me, what can I say\nHe walks right past your window every day\nI'll send you a photo, he's fine\nAnd he's eating off the good plate one more time")
s.sec("Bridge", BR, drums=HALF, bass="0:10:R 12:4:5", lead=("fl", B), hold=[("or", 3, 57, 76, 66)], vel=.86, words="All right, I'll tell you now\nI bought the fancy tins\nThe salmon in the sauce\nHe's not here for me")
s.sec("Breakdown", "D | F#7 | Bm7 | Am7 D7", pick=FIG, lead=("ld", " | ".join(C.split("|")[:4])), vel=.76, words='Your cat still likes me, what can I say\nHe walks right past your window every day')
s.sec("Chorus 3", CC, drums=G, bass=BC, strum=STR + CHOP, lead=("ld", C3), harm=("fl", 74), hold=[("or", 3, 57, 76, 66)], vel=1.06, crash=True, words="Your cat still likes me, what can I say\nCome by and get him any time of day\nI'll put the kettle on, I'll find a chair\nHe'd like it if the two of us were there")
s.sec("Tag", TAG, drums=G, fill=FILL, bass=BV, strum=STR, lead=("ld", TT), harm=("fl", 74), vel=1.06, crash=True, words="Two streets away, two streets away\nIt's almost five, come on")
s.sec("Outro", "G | Gm6 | Dadd9 | Dadd9", bass="0:14:R", pick=FIG, lead=("ld", "B4:1 D5:1 G5:2 | E5:2 Bb4:2 | A4:4 | r:4"), vel=.75)
s.end("Dadd9", ("ac",), 6)
s.tag = "singing, sunny, relaxed, grinning"; s.rap = "talking on the beat, easygoing, grinning"; s.own_drums = True; s.drums_over = .5; s.wet = .05
