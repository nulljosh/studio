from band import Song, track, kit
# She always tied his tie. He slips it off over his head so the knot stays hers. A soft trumpet, a tapped rim, chords that turn one bar sooner than you expect.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.....x.x.....x.", "X": "x..x..x...x..x..", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x..x..x." "x..x..x.x.......", "S": "....x.......X..." "....x.......X.g.", "X": "..x....x..x....." "x..x..x...x.....", "R": "x.xxx.xxx.xxx.xx", "T": "............x..."}
D3 = {"K": "x.....x.x...x.x." "x..x..x.x.....x.", "S": "....X.......X..g" "....X..g..x.X...", "R": "x.xxx.xxx.xxx.xx", "T": "....x.......x...", "C": "x..............." "................"}
FILL = {"K": "x.......x.......", "S": "....x..x..x.X.XX", "2": "........x..x....", "H": "x.x.x.x."}
VC, V2C = "Cmaj7 | Fmaj7 | Em7 | A7 | Dm7 | G7sus4 | Cmaj7 | Gm7 C7", "Cmaj7 | Am7 | Dm7 | G7 | Em7 | A7 | Dm7 | G7sus4"
CC, BC = "Fmaj7 | Fm6 | Em7 | Am7 | Abmaj7 | Dbmaj7 | Dm7 | G7sus4 | Cmaj7 | Bb9", "Ebmaj7 | Cm7 | Abmaj7 | G7 | Ebmaj7 | Cm7 | Dm7 | G7sus4"
V1 = Q("r G4 B4:1 B4 G4 E4:1 | A4:1 C5:1 r:2 | r B4 D5:1 D5 B4 G4:1 | C#5:1 E5:1 r:2 | D5 F5 r D5 F5 A5:1 r | F5 D5:1.5 r:2 | r E5 G5:1 E5 D5 B4:1 | D5:1 Bb4:1 r:2")
V2 = Q("r E5 G5:1 G5 E5 B4:1 | C5:1 A4:1 r:2 | r D5 F5:1 F5 D5 A4:1 | B4:2 r:2 | r B4 E5:1 G5 E5 D5:1 | C#5:1 A4:1 r:2 | r A4 D5:1 F5 D5 C5:1 | D5:2 r:2")
V3 = Q("r E5 G5:1 E5 D5 B4:1 | C5:1 A4:1 r:2 | r G4 B4:1 B4 D5 G5:1 | E5:2 r:2 | r A4 D5:1 F5 A5 F5:1 | D5:1 C5:1 r:2 | E5 E5 G5:1 B5 G5 E5:1 | D5:2 r:2")
V4 = Q("r G4 B4:1 C5 E5 G5:1 | E5:1 C5:1 r:2 | r F4 A4:1 A4 C5 D5:1 | B4:2 r:2 | B4 D5 D5 G5 E5:1 D5 B4 | C#5:2 r:2 | D5 D5 F5:1 D5 A4:1 r | C5:2 r:2")
C1 = Q("A4 C5 E5 E5 C5 A5 E5 C5 | D5:2 r:2 | G4 B4 D5:1 G5 D5 B4:1 | E5:2 r:2 | Eb5 C5 r C5 G5:1 Eb5 C5 | F5:2 r:2 | A4 D5 D5 F5 F5 A5 F5 D5 | G5:2 r:2 | r E5 G5:1 B5 G5 E5:1 | D5:2.5 r:1.5")
C2 = Q("C5 E5 A5 A5 E5 C6 A5 E5 | Ab5:2 r:2 | B4 D5 G5:1 B5 G5 E5:1 | C5:2 r:2 | G5 Eb5 r Eb5 C6:1 G5 Eb5 | Ab5:2 r:2 | D5 F5 F5 A5 A5 C6 A5 F5 | D5:2 r:2 | r G5 B5:1 D6 B5 G5:1 | F5:2.5 r:1.5")
C3 = Q("E5 A5 A5 C6 A5 E5 C5 E5 | F5:2 r:2 | D5 G5 G5:1 B5 G5 B5:1 | A5:2 r:2 | C6 Ab5 r Ab5 G5:1 Eb5 G5 | F5:2 r:2 | F5 A5 A5 C6 D6:1 C6 A5 | G5:2 r:2 | r E5 G5:1 B5 D6 B5:1 | G5:3 r:1")
BR = Q("r G4 Bb4:1 D5 Eb5 G5:1 | Eb5:1 C5:1 r:2 | r C5 Eb5:1 G5 Eb5 C5:1 | B4:2 r:2 | r Bb4 D5:1 G5 Eb5 Bb4:1 | G5:1 Eb5:1 r:2 | r A4 C5:1 F5 D5 A4:1 | C5:2 r:2")
HK = "B4:.5' E5:.5' r:.5 G5:1 E5:.5 D5:1 | C5:.5' A4:.5' r:.5 C5:1 E5:1.5 | D5:.5' F5:.5' r:.5 A5:1 F5:.5 E5:1 | D5:1.5 C5:.5 G4:1 r:1"
TP = """G5:1.5 E5:.5 D5:.5 B4:.5 G4:1 | C5:.5 E5:.5 A5:1.5 G5:.5 E5:1 | F5:1.5 E5:.5 D5:.5 C5:.5 A4:1 | B4:.5 D5:.5 F5:1 G5:1 r:1 | B5:1.5 G5:.5 E5:1 D5:1 | C#5:.5 E5:.5 G5:1.5 E5:.5 A5:1 | A5:.5 F5:.5 D5:1 F5:.5 A5:.5 C6:1 | D6:1.5 C6:.5 G5:1 r:1"""
SH = "r:4 | r:2.5 C5:.5' D5:.5' Ab5:.5' | r:4 | r:2.5 E5:.5' A5:.5' G5:.5' | r:4 | r:2.5 Ab5:.5' F5:.5' C5:.5' | r:4 | r:2.5 G5:.5' D5:.5' F5:.5' | r:4 | r:2.5 F5:.5' D5:.5' Bb4:.5'"
SH2 = "r:4 | r:2 F5:.5' Ab5:1 C6:.5' | r:4 | r:2 C5:.5' E5:1 G5:.5' | r:4 | r:2 F5:.5' C6:1 Ab5:.5' | r:4 | r:2 C5:.5' F5:1 G5:.5' | r:4 | r:2 Bb5:.5' F5:1 D5:.5'"
FL = "r:4 | r:3 A5:.5 C6:.5 | r:4 | r:3 E5:.5 C#5:.5 | r:4 | r:3 G5:.5 F5:.5 | r:4 | r:3 Bb5:.5 G5:.5"
s = Song("The Knot You Tied for Me", 108, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=.3, mix=-6), "tp": track("Soft Trumpet", 56, pan=.15, mix=-3), "fl": track("Flute", 73, pan=-.35, mix=-7), "tb": track("Trombones", 57, pan=-.3, mix=-9), "st": track("Strings", 48, pan=-.1, mix=-6),
    "vb": track("Vibraphone", 11, pan=.45, mix=-10), "pn": track("Piano", 0, pan=-.25, mix=-3), "ny": track("Nylon Guitar", 24, pan=.35, mix=-6), "bs": track("Bass", 33, mix=1), "dr": kit("SoCal Kit", -2, gm=8)}, swing=.03, seed=1965, by="In the spirit of Burt Bacharach")
P1 = [("pn", "x..x..x...x..x..", 4, 55, 74)]; P2 = [("pn", "x..x..x.x..x..x.", 4, 57, 77, 1)]; NY = [("ny", "d..u..d...d..u.." "d..u..d.d..u..u.")]
B1 = "0:6:R 6:2:5 8:6:5 14:2:R || 0:6:R 6:2:O 8:6:5 14:2:A"; B2 = "0:6:R 6:2:5 8:4:O 12:2:5 14:2:A || 0:3:R 3:3:3 6:2:5 8:6:R 14:2:A || 0:6:R 6:2:R 8:4:5 12:4:3"
HOOK = """So I slip it off over my head
And I hang it by the door
Blue silk, and a little thread
Still tied the way you tied it before
The knot you tied for me"""
s.sec("Trumpet", "Cmaj7 | Am7 | Dm7 | G7sus4", strum=NY, drums={"X": "x..x..x...x..x.."}, bass=B1, lead=("tp", HK, 0, 76, False), hold=[("st", 3, 57, 74, 46)], vel=.86)
s.sec("Verse 1", VC, strum=NY, drums=D1, bass=B1, lead=("ld", V1), vel=.84, words="""You did it from behind me
Your chin up on my shoulder
Over, under, round and through
The toast was getting colder""")
s.sec("Verse 2", V2C, strum=NY, comp=P1, drums=D1, bass=B1, lead=[("fl", FL.replace("G5:.5 F5:.5", "E5:.5 G5:.5").replace("Bb5:.5 G5:.5", "F5:.5 G5:.5").replace("E5:.5 C#5:.5", "D5:.5 F5:.5"), 0, 58, False), ("ld", V2)], vel=.88, words="""I never learned to tie it
I never had to know
I'd stand there like a schoolboy
You'd pat me, and I'd go""")
s.sec("Chorus 1", CC, comp=P2, drums=D2, fill=FILL, bass=B2, hold=[("st", 4, 57, 78, 70)], lead=[("tp", SH, 0, 64, False), ("ld", C1)], vel=1.0, words=HOOK)
s.sec("Verse 3", VC, comp=P1, drums=D1, bass=B1, hold=[("vb", 3, 60, 77, 44)], lead=[("fl", FL, 0, 60, False), ("ld", V3)], vel=.89, words="""I've worn it to the bank, dear
I've worn it to a wake
It's getting kind of shiny
There's a little bit of cake""")
s.sec("Chorus 2", CC, comp=P2, strum=NY, drums=D3, fill=FILL, bass=B2, hold=[("st", 4, 59, 81, 78), ("tb", 3, 48, 65, 48)], lead=[("tp", SH2, 0, 76, False), ("ld", C2)], harm=("bv", 76), vel=1.05, words=HOOK)
s.sec("Bridge", BC, comp=[("pn", "x.......x.......", 4, 55, 75, 1)], bass="0:8:R 8:7:5", drums={"X": "....x.......x...", "s": "x.o.x.o.x.o.x.o."}, fill=FILL, hold=[("st", 4, 57, 78, 66)], lead=("ld", BR), vel=.86, words="""They've got a chart with pictures
A fellow on a screen
He does it in eight seconds
I don't know what I've seen""")
s.sec("Trumpet alone", V2C, comp=P1, strum=NY, drums=D2, fill=FILL, bass=B2, hold=[("st", 3, 57, 76, 58), ("vb", 2, 64, 79, 40)], lead=("tp", TP, 0, 86, False), vel=.96)
s.sec("Verse 4", V2C, comp=[("pn", "x...............", 4, 55, 74, 1)], lead=("ld", V4), hold=[("st", 3, 55, 72, 44)], vel=.78, words="""Our boy has got a job now
He needed one to wear
I gave him yours, he pulled it loose
And we both just stood there""")
s.sec("Chorus 3", CC.replace("Bb9", "Cmaj7"), comp=P2, strum=NY, drums=D3, fill=FILL, bass=B2, hold=[("st", 4, 59, 82, 82), ("tb", 3, 48, 65, 54)], lead=[("tp", SH2.replace("Bb5:.5' F5:1 D5:.5'", "E5:.5' G5:1 B5:.5'"), 0, 82, False), ("ld", C3)], harm=("bv", 82), vel=1.08, words="""So I stood him up straight in the hall
And I came around behind
Over, under, that was all
We got it right the seventh time
The way you did for me""")
s.sec("Trumpet, leaving", "Fmaj7 | Fm6 | Em7 | A7 | Dm7 | G7sus4 | Cmaj7", strum=NY, comp=P1, drums=D1, bass=B1, hold=[("st", 3, 57, 76, 50)], lead=("tp", "A5:.5' C6:.5' r:.5 A5:1 E5:.5 C5:1 | D5:.5' F5:.5' r:.5 Ab5:1 F5:1.5 | G5:.5' B5:.5' r:.5 G5:1 D5:.5 B4:1 | C#5:1.5 E5:.5 G5:2 | F5:.5' A5:.5' r:.5 F5:1 D5:.5 A4:1 | C5:1.5 D5:.5 F5:2 | E5:4", 0, 74, False), vel=.84)
s.end("Cmaj7", ("ny", "pn"), 5)
s.own_drums = True; s.drums_over = -2; s.space = 1.0; s.ride = {"Verse 4": -1, "Chorus 3": 1}
s.feel = "latin"; s.tag = "singing, smooth, tender, careful, sixties pop with an orchestra"; s.wet = .14
