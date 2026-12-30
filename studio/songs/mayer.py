from band import Song, track, kit, check
G = {"K": "x.....x...x.....", "S": "....X.......X...", "G": ".......g.g.....g", "H": "x.o.x.o.x.o.x.oo"}
G2 = {"K": "x.....x...x...o.", "S": "....X.......X...", "G": ".......g.g......", "R": "x.o.x.o.x.o.x.o."}
FILL = {"K": "x.....x...x.....", "S": "....X.....x.XxX.", "H": "x.o.x.o.x.......", "2": "..........x....."}
SOFT = {"K": "x.......x.......", "X": "....x.......x...", "H": "o.o.o.o.o.o.o.o."}
V = """r:1 F#4:.5 F#4:.5 A4:.5 A4:.5 B4:.5 A4:.5 | /C#5:1 A4:1.5 r:1.5 | r:1 B4:.5 B4:.5 D5:.5 B4:.5 A4:.5 F#4:.5 | G4:1 E4:1.5 r:1.5 |
 r:1 F#4:.5 A4:.5 D5:.5 D5:.5 E5:.5 D5:.5 | /C#5:1 A4:1.5 r:1.5 | r:1 B4:.5 D5:.5 B4:.5 A4:.5 B4:.5 A4:.5 | G4:1 E4:1 D4:1 r:1"""
P = "r:.5 D5:.5 D5:.5 D5:.5 C#5:.5 B4:.5 A4:.5 B4:.5 | /C#5:2.5 r:1.5 | r:.5 B4:.5 B4:.5 D5:.5 D5:.5 E5:.5 D5:.5 F#5:.5 | /E5:2 C#5:1 r:1"
C = """/D5:1 B4:.5 D5:1 E5:.5 F#5:1 | /E5:2.5 r:1.5 | r:1 C#5:.5 E5:.5 C#5:.5 A4:1 F#4:.5 | /B4:2.5 r:1.5 |
 /E5:1 B4:.5 D5:1 E5:.5 G5:1 | /E5:2.5 r:1.5 | r:1 D5:.5 D5:.5 C#5:.5 A4:.5 B4:.5 A4:.5 | /D5:2.5 r:1.5"""
B = """r:.5 D5:.5 F5:.5 D5:.5 C5:.5 A4:.5 A4:.5 Bb4:.5 | /C5:2.5 r:1.5 | r:1 C5:.5 C5:.5 E5:.5 C5:.5 A4:1 | /C5:1 A4:1.5 r:1.5 |
 r:.5 D5:.5 F5:.5 D5:.5 D5:.5 Bb4:.5 Bb4:.5 C5:.5 | /E5:2.5 r:1.5 | r:1 E5:.5 E5:.5 C5:.5 E5:.5 F5:1 | /E5:2 C#5:1 r:1"""
SOLO = """/D5:.5 E5:.5 F#5:.5 /A5:1 F#5:.5 E5:.5 D5:.5 | /E5:1.5 C#5:.5 A4:1 r:1 | r:.5 A4:.25 B4:.25 C#5:.5 E5:.5 /F#5:1 E5:.5 C#5:.5 | /D5:.75 B4:.25 A4:.5 B4:1.5 r:1 |
 r:.5 /G5:.5 F#5:.25 E5:.25 D5:.5 /B5:1 G5:.5 E5:.5 | /A5:1.5 G5:.25 E5:.25 D5:.5 E5:1.5 | /F#5:.5 F5:.25 D5:.25 A4:.5 B4:.25 D5:.25 /F#5:1 D5:1 | /D5:2.5 r:1.5"""
RIFF = "r:1 /B4:.5 D5:.5 F#5:.5 E5:.5 D5:1 | /E5:1 D5:.5 B4:.5 A4:2 | r:1 /A4:.5 B4:.5 D5:.5 E5:.5 /F#5:1 | E5:.5 D5:.5 D5:2 r:1"
VC, CC = "D | F#m7 | Gmaj7 | Em7 A7sus4", "G | A | F#m7 | Bm7 | Em7 | A7sus4 | D | D"
BV = "0:5:R 6:3:R 10:3:5 14:2:A || 0:5:R 6:2:R 10:4:O 14:2:A"
BC = "0:3:R 3:3:R 6:3:O 10:3:R 13:3:5 || 0:3:R 3:3:R 6:3:O 10:4:5 14:2:A"
s = Song("Half a Mile of Headlights", 82, {
    "ld": track("Lead Guitar", 27, pan=.05, mix=3), "el": track("Clean Guitar", 26, pan=-.45, mix=-4), "ac": track("Acoustic Guitar", 25, pan=.45, mix=-4),
    "bs": track("Bass", 33, mix=0), "or": track("Organ", 16, pan=.25, mix=-9), "dr": kit("Roots Kit", 0, gm=32)}, swing=.14, seed=11, by="In the spirit of John Mayer")
s.sec("Intro", "Gmaj7 | A7sus4 | D | D", drums=SOFT, bass="0:7:R 8:6:R", lead=("ld", RIFF), pick=[("ac", "R 3 2 1 3 2 1 2")], vel=.7)
s.sec("Verse 1", VC, 2, drums=SOFT, bass="0:7:R 8:6:R", lead=("ld", V), pick=[("ac", "R 3 2 1 3 2 1 2")], vel=.74, words="""There's a light on in your kitchen
And a song I half remember
And I've got the engine running
'Cause I'm no good at surrender""")
s.sec("Lift 1", "Bm7 | A | Gmaj7 | A7sus4 A7", drums=G, fill=FILL, bass="0:7:R 8:7:R", lead=("ld", P), strum=[("ac", "D...D...D...D.uu")], hold=[("or", 3, 55, 72, 62)], vel=.92, words="And I could turn around right here\nBut you're the only thing that's clear")
HOOK = "Half a mile of headlights\nBetween my heart and home\nHalf a mile of headlights\nAnd I'm not driving alone"
s.sec("Chorus 1", CC, drums=G2, fill=FILL, bass=BC, lead=("ld", C), strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D.......D.....u.", 2)], hold=[("or", 3, 57, 74, 76)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, 2, drums=G, bass=BV, lead=("ld", V), strum=[("ac", "D...d.uu..u.D.u.")], pick=[("el", ". 3+2 . 2+1 . 3+2 2+1 .")], hold=[("or", 2, 55, 70, 50)], vel=.92, words="""Now the road is wet and shining
And the radio is talking
Every mile I put behind me
Feels like half a mile of walking""")
s.sec("Lift 2", "Bm7 | A | Gmaj7 | A7sus4 A7", drums=G, fill=FILL, bass="0:7:R 8:7:R", lead=("ld", P), strum=[("ac", "D...D...D...D.uu")], hold=[("or", 3, 55, 72, 70)], vel=.96, words="And I could turn around right here\nBut you're the only thing that's clear")
s.sec("Chorus 2", CC, drums=G2, fill=FILL, bass=BC, lead=("ld", C), strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D.......D.....u.", 2)], hold=[("or", 3, 57, 74, 80)], vel=1.04, crash=True, words=HOOK)
s.sec("Bridge", "Bbmaj7 | C | Am7 | D7 | Gm7 | C | Fmaj7 | A7", drums=SOFT, fill=FILL, bass="0:7:R 8:4:R 12:4:5", lead=("ld", B), pick=[("ac", "R 3 2 1 3 2 1 2")], hold=[("or", 3, 57, 74, 60)], vel=.76, words="""Maybe love is just a porch light
That somebody left on
You don't have to be forgiven
You just have to come home""")
s.sec("Solo", CC, drums=G2, fill=FILL, bass=BC, lead=("ld", SOLO), strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D.......D.....u.", 2)], hold=[("or", 3, 57, 74, 84)], vel=1.06, crash=True)
s.sec("Hush", "G | A | F#m7 | A7sus4 B7", lead=("ld", " | ".join(C.replace("\n", " ").split("|")[:2]) + " | r:1 C#5:.5 E5:.5 C#5:.5 A4:1 F#4:.5 | E5:2 D#5:2"), pick=[("ac", "R 3 2 1 3 2 1 2")], vel=.6, words="Half a mile of headlights\nBetween my heart and home")
s.sec("Chorus 3, up a key", "A | B | G#m7 | C#m7 | F#m7 | B7sus4 | E | E", drums=G2, fill=FILL, bass=BC, lead=("ld", C, 2), strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D..uD...D..uD.u.", 2)], hold=[("or", 3, 57, 76, 90)], vel=1.1, crash=True, words=HOOK)
s.sec("Outro", "Amaj7 | B7sus4 | E | E", drums=SOFT, bass="0:7:R 8:6:R", lead=("ld", RIFF, 2), pick=[("ac", "R 3 2 1 3 2 1 2")], hold=[("or", 3, 55, 72, 46)], vel=.7)
s.end("Eadd9", ("ac", "el"), 6)
s.tag = "singing softly, warm, bluesy, intimate"; s.ride = {"Hush": 5, "Chorus 3, up a key": 1.5}
