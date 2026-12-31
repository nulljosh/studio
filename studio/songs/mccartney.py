from band import Song, track, kit
# The teapot lost its lid the first week they were married. A bouncing piano, a bass that sings its own tune, and a last chorus up a tone.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x.......", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x......." "x.....x.x...x...", "S": "....X.......X..." "....X.......X.x.", "H": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
D3 = {"K": "x..x..x.x......." "x..x..x.x.x.....", "S": "....X.......X..." "....X..g....X.x.", "R": "x.x.x.x.x.x.x.x.", "T": "x.x.X.x.x.x.X.x.", "C": "x..............." "................"}
FILL = {"K": "x.......x.......", "S": "....X...x.xx....", "1": "............x.x.", "3": "..............xX", "H": "x.x.x.x."}
VC, V2C = "F | F/A | Bb | C7 | F | Dm | Gm7 | C7", "F | A7 | Dm | Cm7 | Bb | C7/Bb | F/A | C7"
CC, BC = "Bb | C | Am7 | Dm | Gm7 | C7 | F | F7", "Db | Ab/C | Bbm7 | F | Db | Ab/C | G7 | C7"
UP = "C | D | Bm7 | Em | Am7 | D7 | G | G7"
V1 = Q("""A4 C5 C5 A4 F4:1 A4 C5 | F5:1 C5 A4:1.5 r:1 | Bb4 D5 D5 C5 Bb4:1 D5 F5 | E5:2 r:2 | A4 C5 F5 E5 C5:1 A4 C5 | D5:1 A4 F4:1.5 r:1 | G4 Bb4 D5 D5 F5:1 D5 Bb4 | C5:2 r:2""")
V2 = Q("""A4 C5 F5 C5 A4:1 F4 A4 | C#5:1 C#5 D5 E5:1 C#5 r | D5 F5 F5 E5 D5:1 A4 D5 | C5:2 r:2 | Bb4 D5 D5 Bb4 D5:1 F5 D5 | C5:1 Bb4 C5 E5:1 G4 r | A4 C5 C5 F5 C5:1 A4 C5 | E5:2 r:2""")
V3 = Q("""C5 F5 F5 C5 A4:1 F4 A4 | C5:1 A4 C5 F5:1 C5 r | D5 F5 D5 Bb4 D5:1 F5 D5 | C5:2 r:2 | A4 F5 F5 E5 C5:1 A4 C5 | F5:1 D5 E5 F5:1 A4 r | Bb4 D5 F5 D5 G5:1 F5 D5 | E5:2 r:2""")
V4 = Q("""F4 A4 A4 C5 F5:1 E5 F5 | C5:1 C5 A4 F4:1 F4 r | D5 F5 D5 Bb4 F4:1 Bb4 D5 | G4:2 r:2 | C5 F5 F5 G5 A5:1 F5 C5 | D5:1 F5 E5 A5:1 F5 r | Bb4 D5 D5 F5 G5:1 D5 Bb4 | C5:2 r:2""")
C1 = Q("""D5 F5:1 D5 F5 D5 F5:1 | E5:2.5 r:1.5 | E5 E5 G5:1 E5 C5 A4:1 | D5:1.5 r:2.5 | D5 G5 F5 D5 Bb4 D5 G5:1 | E5:2.5 r:1.5 | C5 C5 F5:1 A5 F5 C5:1 | A4:1.5 r:2.5""")
C2 = Q("""F5 Bb5:1 F5 D5 F5 Bb5:1 | G5:2.5 r:1.5 | C5 E5 A5:1 G5 E5 C5:1 | F5:1.5 r:2.5 | D5 Bb5 G5 F5 D5 F5 Bb5:1 | G5:2.5 r:1.5 | A5 A5 C6:1 A5 F5 A5:1 | F5:1.5 r:2.5""")
C3 = Q("""E5 G5:1 E5 G5 E5 C5:1 | D5:2.5 r:1.5 | F#5 F#5 A5:1 F#5 D5 B4:1 | E5:1.5 r:2.5 | C5 A5 G5 E5 C5 E5 A5:1 | F#5:2.5 r:1.5 | D5 D5 G5:1 B5 G5 D5:1 | B4:1.5 r:2.5""")
C4 = Q("""G5 C6:1 G5 E5 G5 C6:1 | A5:2.5 r:1.5 | B5 B5 D6:1 B5 A5 F#5:1 | G5:1.5 r:2.5 | E5 C6 A5 G5 E5 G5 C6:1 | A5:2.5 r:1.5 | B5 B5 D6:1 B5 A5 B5:1 | G5:1.5 r:2.5""")
BR = Q("""F5:1 Db5 Ab5:1.5 r:1 | r Eb5 C5:1 Eb5 Ab4:1 r | r:1.5 Db5 F5:1 Db5 C5 | A4:2 r:2 | F5:1 F5 Eb5 Db5:1 F5 Ab5 | C5:2 r:2 | r:1 B4 D5:1 F5:1 D5 | E5:2 r:2""")
RF = "r:4 | r:2 C5:.5 E5:.5 G5:.5 E5:.5"
IN = "A5:1 F5:.5 C5:.5 F5:1 A5:1 | C6:1 A5:.5 F5:.5 C5:2 | Bb5:1 F5:.5 D5:.5 F5:1 D5:1 | E5:.5 G5:.5 Bb5:1 G5:1 C5:1"
GT = """/F5:1 A5:.5 C6:.5 A5:1 F5:1 | /E5:.5 G5:.5 C#6:1 A5:.5 G5:.5 E5:1 | /F5:.5 A5:.5 D6:1.5 A5:.5 F5:1 | /Eb5:.5 G5:.5 Bb5:.5 C6:.5 G5:1 r:1 | /D6:1.5 Bb5:.5 F5:.5 D5:.5 F5:1 | /C6:1 Bb5:.5 G5:.5 E5:1 C5:1 | /C6:.5 A5:.5 F5:.5 C5:.5 /F5:1 A5:1 | /G5:1 Bb5:.5 G5:.5 E5:1 C5:1"""
s = Song("A Saucer for a Lid", 104, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Harmony", 53, pan=.3, mix=-4), "so": track("Lead Guitar", 27, pan=.35, mix=-3), "pn": track("Piano", 0, pan=-.3, mix=-2), "ac": track("Acoustic Guitar", 25, pan=.45, mix=-6), "hn": track("French Horn", 60, pan=-.2, mix=-7),
    "tp": track("Little Trumpet", 56, pan=.2, mix=-7), "st": track("Strings", 48, mix=-8), "bs": track("Singing Bass", 33, mix=2), "dr": kit("Liverpool Kit", 0, gm=8)}, swing=.1, unit=8, seed=1970, by="In the spirit of Paul McCartney")
P1 = [("pn", "x.o.x.o.x.o.x.o.", 3, 57, 74, 1)]; P2 = [("pn", "x...x.x.x...x.x.", 3, 60, 77, 1)]; AC = [("ac", "D...D.u.D.uuD.u." "D...D.uuD.u.D.uu")]
B1 = "0:3:R 4:2:5 6:2:3 8:4:O 12:2:5 14:2:A || 0:4:R 4:2:3 6:2:5 8:3:6 11:1:5 12:4:A"; B2 = "0:3:R 3:1:5 4:2:O 6:2:5 8:2:3 10:2:5 12:2:O 14:2:A || 0:2:O 2:2:5 4:4:3 8:3:R 11:1:2 12:2:3 14:2:5 || 0:4:R 4:2:5 6:2:6 8:4:O 12:2:3 14:2:A"
s.sec("Intro", "F | F/A | Bb | C7", comp=P1, lead=("pn", IN, 0, 70, False), bass="0:8:R 8:4:5 12:4:A", vel=.84)
s.sec("Verse 1", VC, drums=D1, bass=B1, comp=P1, lead=("ld", V1), vel=.86, words="""You dropped the lid the week that we were wed
You said, there goes the wedding set
I put a saucer over it instead
And that's the way it's sitting yet""")
HOOK = """A saucer for a lid, love
It was only till Monday
It didn't fit, but it did, love
And there's tea on a Sunday"""
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B2, comp=P2, strum=AC, lead=("ld", C1), harm=("bv", 82), vel=.99, words=HOOK)
s.sec("Verse 2", V2C, drums=D1, bass=B1, comp=P1, hold=[("st", 3, 55, 74, 50)], lead=[("tp", "r:4 | r:3 E5:.5' G5:.5' | r:4 | r:2 G5:.5' Eb5:.5' C5:1 | r:4 | r:3 G5:.5' E5:.5' | r:4 | r:2.5 C5:.5' E5:.5' G5:.5'", 0, 60, False), ("ld", V2)], vel=.89, words="""It poured for your mother, it poured for the vicar
It poured when the ceiling fell in
It poured for the boy when he'd got a bit bigger
And came down the stairs with a grin""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=B2, comp=P2, strum=AC, hold=[("st", 3, 57, 77, 68)], lead=("ld", C2), harm=("bv", 88), vel=1.03, words=HOOK)
s.sec("Bridge", BC, drums={"K": "x.......x.......", "T": "....x.......x..."}, fill=FILL, bass="0:8:R 8:7:R", comp=[("pn", "x.......x.......", 4, 56, 75, 1)], hold=[("st", 4, 56, 77, 74)], lead=[("hn", "r:4 | r:2 Ab4:1 C5:1 | r:4 | r:2 C5:1 A4:1 | r:4 | r:2.5 Eb5:.5 C5:1 | r:4 | r:3 Bb4:1", 0, 68, False), ("ld", BR)], vel=.88, words="""One for me, and one for you
And one for the pot
Leave it a minute or two
It's hot, love, it's hot""")
s.sec("Guitar", V2C, drums=D3, fill=FILL, bass=B2, comp=P2, strum=AC, lead=("so", GT, 0, 90, False), hold=[("st", 3, 57, 77, 60)], vel=1.02)
s.sec("Verse 3", VC, bass="0:15:R", comp=[("pn", "x.......x.......", 3, 57, 74, 1)], hold=[("st", 3, 55, 72, 54)], lead=("ld", V3), vel=.8, words="""And Sunday I pulled out the cooker to clean it
And there was the lid on the floor
With forty-odd years and a marble beneath it
Not chipped, not a mark that I saw""")
s.sec("Verse 4", VC, drums=D1, fill=FILL, bass=B1, comp=P1, strum=AC, lead=[("tp", "r:4 | r:3 A5:.5' F5:.5' | r:4 | r:2.5 G5:.5' E5:.5' C5:.5' | r:4 | r:3 D5:.5' F5:.5' | r:4 | r:2 Bb5:.5' G5:.5' E5:1", 0, 62, False), ("ld", V4)], vel=.92, words="""We washed it and dried it and gave it its place, love
It sat like it never had gone
We looked at the lid and you pulled such a face, love
And put the old saucer back on""")
s.sec("Chorus 3, up a tone", UP, drums=D3, fill=FILL, bass=B2, comp=P2, strum=AC, hold=[("st", 3, 59, 79, 76)], lead=("ld", C3), harm=("bv", 90), vel=1.07, crash=True, words=HOOK)
s.sec("Chorus 4", UP, drums=D3, fill=FILL, bass=B2, comp=P2, strum=AC, hold=[("st", 4, 59, 80, 80)], lead=[("so", "r:4 | r:4 | r:4 | r:4 | r:4 | r:4 | /B5:.5 D6:.5 B5:.5 G5:.5 D5:1 G5:1 | /F5:.5 G5:.5 B5:.5 D6:.5 B5:1 G5:1", 0, 84, False), ("ld", C4)], harm=("bv", 92), vel=1.09, words=HOOK)
s.sec("Ending", "C | Cm6 | G/D | D7 | G", drums=D1, bass=B1, comp=P1, lead=[("tp", "E5:1 G5:.5 C6:.5 G5:2 | Eb5:1 G5:.5 A5:.5 G5:2 | B5:1 G5:.5 D5:.5 G5:1 B5:1 | A5:.5 F#5:.5 D5:1 C5:1 A4:1 | B4:.5' D5:.5' G5:1 r:2", 0, 76, False)], hold=[("st", 3, 57, 76, 58)], vel=.86)
s.end("G6", ("ac", "pn"), 5)
s.own_drums = True; s.drums_over = -1; s.space = .8; s.ride = {"Verse 3": -1, "Chorus 4": 1}
s.feel = "pop"; s.tag = "singing, bright, sweet, tuneful, smiling"; s.wet = .1
