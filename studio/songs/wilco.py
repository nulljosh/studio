from band import Song, track, kit
G = {"K": "x.......x.x.....", "S": "....x.......x...", "H": "x.o.x.o.x.o.x.o."}
G2 = {"K": "x.....x.x.x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
MOTO = {"K": "x...x...x...x...", "S": "....X.......X..g", "H": "xoxoxoxoxoxoxoxo", "s": "..x...x...x...x."}
MOTO2 = {"K": "x...x...x...x...", "S": "....X.......X.x.", "R": "x.x.x.x.x.x.x.x.", "O": "..x...x...x...x."}
FILL = {"K": "x...x...x...x...", "S": "x.x.x.x.xxxxXXXX"}
V = """r:.5 E4:.5 G4:.5 G4:.5 A4:.5 G4:.5 E4:.5 D4:.5 | E4:.5 G4:.5 C5:2 r:1 | r:.5 A4:.5 C5:.5 C5:.5 D5:.5 C5:.5 A4:.5 G4:.5 | A4:.5 G4:.5 E4:2 r:1 |
 r:.5 E4:.5 A4:.5 A4:.5 B4:.5 C5:.5 B4:.5 A4:.5 | B4:.5 A4:.5 G4:2 r:1 | r:.5 A4:.5 C5:.5 A4:.5 G4:.5 A4:.5 C5:.5 D5:.5 | C5:.5 B4:.5 /D5:2 r:1"""
C = """/C5:3 A4:.5 C5:.5 | /E5:1.5 C5:1.5 r:1 | r:1 D5:.5 D5:.5 E5:1 D5:1 | /C5:2.5 r:1.5 |
 r:.5 C5:.5 C5:.5 C5:1 A4:.5 C5:.5 D5:.5 | /E5:1.5 D5:.5 C5:1 r:1 | r:1 D5:.5 F5:.5 E5:.5 D5:.5 C5:1 | /D5:2.5 r:1.5"""
N1 = """/A4:1 C5:.5 A4:.5 E5:1 D5:.5 C5:.5 | A4:.5 A4:.5 A4:.5 A4:.5 C5:1 A4:1 | /C5:1 F5:.5 E5:.5 C5:1 A4:1 | C5:.5 C5:.5 C5:.5 C5:.5 D5:1 C5:1 |
 /E5:1 G5:.5 E5:.5 C5:1 G4:1 | E5:.5 E5:.5 E5:.5 E5:.5 G5:1 E5:1 | /D5:1 B4:.5 D5:.5 G5:2 | F5:.5 D5:.5 B4:.5 D5:.5 /G5:2"""
N2 = """/A5:1.5 G5:.5 E5:.5 G5:.5 A5:1 | A5:.25 C6:.25 A5:.25 C6:.25 A5:.25 C6:.25 A5:.25 C6:.25 /A5:2 | /C6:1.5 A5:.5 F5:.5 A5:.5 C6:1 | C6:.25 B5:.25 C6:.25 B5:.25 C6:.25 B5:.25 A5:.25 B5:.25 /C6:2 |
 /E5:.5 G5:.5 /C6:1 B5:.5 G5:.5 E5:1 | G5:.25 G5:.25 G5:.25 G5:.25 F#5:.25 F#5:.25 F#5:.25 F#5:.25 G5:.25 G5:.25 G5:.25 G5:.25 /C6:1 | /B5:1 A#5:.5 B5:.5 /D6:2 | D6:.25 B5:.25 D6:.25 B5:.25 D6:.25 B5:.25 D6:.25 B5:.25 /D6:2"""
VC, CC, MC = "C | Cmaj7 | Fmaj7 | C | Am7 | Em7 | F | G", "F | C | G | Am | F | C | Dm7 | G", "Am | Am | F | F | C | C | G | G"
TRAV = [("ac", "R 3 4 2 R 3 4 1")]
BV = "0:7:R 8:4:5 12:3:R || 0:7:R 8:4:R 12:3:A"
EIGHT = "0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:R"
s = Song("Paper Weather", 108, {
    "ld": track("Vibraphone", 11, mix=2), "ac": track("Acoustic Guitar", 25, pan=-.35, mix=-3), "el": track("Edge Guitar", 26, pan=.5, mix=-6), "nz": track("Noise Guitar", 30, pan=.15, mix=0),
    "pn": track("Electric Piano", 4, pan=.35, mix=-7), "bs": track("Bass", 34, mix=-1), "dr": kit("Roots Kit", 0, gm=32)}, swing=.0, seed=31, by="In the spirit of Wilco")
s.sec("Intro", "C | Cmaj7 | Fmaj7 | C", pick=TRAV, vel=.8)
s.sec("Verse 1", VC, bass="0:15:R", lead=("ld", V), pick=TRAV, vel=.82, words="""The weatherman is guessing with a smile
He's got a paper sun behind his head
You've been a cold front coming for a while
I've been a lawn chair folded in the shed""")
HOOK = "Oh, paper weather\nNothing's getting wet\nHold it all together\nIt hasn't happened yet"
s.sec("Chorus 1", CC, drums=G, bass=BV, lead=("ld", C), strum=[("ac", "D...D.u...uuD.u.")], comp=[("pn", "x.....x.x.....x.", 3, 57, 74)], vel=.92, words=HOOK)
s.sec("Verse 2", VC, drums=G, bass=BV, lead=("ld", V), pick=TRAV, comp=[("pn", "....x.......x...", 3, 57, 74)], strum=[("el", "D...............", 2)], vel=.9, words="""I took the phone apart to hear it hum
I put it back with half the pieces gone
You said that any day now it would come
I said that any day now is too long""")
s.sec("Chorus 2", CC, drums=G2, fill=FILL, bass=BV, lead=("ld", C), strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D.....D.....D...", 2)], comp=[("pn", "x.....x.x.....x.", 3, 57, 74)], vel=1.0, crash=True, words=HOOK)
s.sec("The drive, part one", MC, drums=MOTO, bass=EIGHT, lead=("nz", N1, 0, 84, False), strum=[("ac", "D.d.D.d.D.d.D.du")], comp=[("pn", "x.x.x.x.x.x.x.x.", 2, 64, 79)], vel=.96, crash=True)
s.sec("The drive, part two", MC, drums=MOTO2, fill=FILL, bass=EIGHT, lead=("nz", N2, 0, 98, False), strum=[("ac", "D.d.D.d.D.d.D.du"), ("el", "D.D.D.D.D.D.D.D.", 2)], comp=[("pn", "x.x.x.x.x.x.x.x.", 3, 64, 81)], vel=1.1, crash=True)
s.sec("Verse 3", VC, lead=("ld", V), pick=TRAV, vel=.74, words="""So let it rain on everything we own
The records and the letters and the chairs
I'd rather stand there soaking to the bone
Than be the only dry thing anywhere""")
s.sec("Chorus 3", CC, 2, drums=G2, fill=FILL, bass=BV, lead=[("ld", C + " | " + C), ("nz", " | ".join(["r:4"] * 8) + " | " + C, -12, 74, False)], strum=[("ac", "D..uD.uuD..uD.uu"), ("el", "D.....D.....D...", 2)], comp=[("pn", "x.....x.x.....x.", 3, 57, 74)], vel=1.04, crash=True, words="""Oh, real weather
Everything is wet
Standing here together
And it isn't over yet""")
s.sec("Outro", "C | Cmaj7 | Fmaj7 | C", pick=TRAV, vel=.7)
s.end("C", ("ac",), 6)
s.tag = "singing gently, dry, tired, folk"
s.air = 5
