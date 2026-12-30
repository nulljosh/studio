from band import Song, track, kit
# He took the wrong coat from a party. It fits.
D1 = {"3": "x.......x.......", "S": "....x.......x...", "T": "x.x.x.x.x.x.x.x."}
D2 = {"3": "x...x...x...x...", "S": "....X.......X...", "T": "x.x.x.x.x.x.x.x.", "K": "x.......x......."}
D3 = {"3": "x.x.x.x.x.x.x.x.", "S": "x...X...x...X..." "x...X...x.x.X...", "T": "x.x.x.x.x.x.x.x.", "K": "x...x...x...x..."}
FILL = {"3": "x.x.x.x.xxxxxxxx", "S": "....X.......X.X."}
VC, CC, SC = "D | D | G | D | D | D | G | D", "A | G | D | D | A | G | D | D", "D | G | D | G | D | G | A | A"
V1 = """r:1 F#4:.5 F#4:.5 A4:.5 A4:.5 F#4:1 | r:.5 A4:.5 A4:.5 B4:.5 A4:1 r:1 | r:1 B4:.5 B4:.5 D5:.5 B4:.5 G4:1 | A4:.5 F#4:.5 D4:1 r:2 | r:1 A4:.5 A4:.5 D5:.5 A4:.5 F#4:1 | r:.5 F#4:.5 A4:.5 A4:.5 F#4:1 D4:1 | r:1 D5:.5 B4:.5 B4:.5 G4:.5 B4:1 | A4:1.5 F#4:.5 D4:1 r:1"""
V2 = """r:.5 A4:.5 A4:.5 A4:.5 D5:1 A4:1 | F#4:.5 A4:.5 A4:1 F#4:1 r:1 | r:.5 D5:.5 D5:.5 B4:.5 G4:1 B4:1 | D5:1 A4:.5 F#4:.5 A4:1 r:1 | r:.5 D5:.5 D5:.5 F#5:.5 D5:1 A4:1 | A4:.5 A4:.5 F#4:.5 A4:.5 D5:1 r:1 | r:1 B4:1 D5:1 G4:1 | F#4:1 A4:1 D4:1 r:1"""
V3 = """F#4:.5 F#4:.5 A4:.5 D5:.5 D5:1 r:1 | r:1 D5:.5 A4:.5 A4:.5 F#4:.5 A4:1 | B4:.5 B4:.5 G4:.5 B4:.5 D5:1 r:1 | r:.5 A4:.5 D5:.5 A4:.5 F#4:1 r:1 | F#5:1 D5:.5 D5:.5 A4:1 r:1 | r:.5 A4:.5 A4:.5 F#4:.5 D4:1 F#4:1 | r:.5 G4:.5 B4:.5 D5:.5 G5:1 D5:1 | F#5:1 D5:.5 A4:.5 D5:1 r:1"""
V4 = """r:1 D5:.5 D5:.5 F#5:1 D5:1 | r:.5 D5:.5 A4:.5 D5:.5 F#5:1 A4:1 | r:1 G5:.5 D5:.5 B4:1 D5:1 | F#5:.5 D5:.5 A4:1 D5:1 r:1 | r:.5 F#5:.5 F#5:.5 D5:.5 A4:1 D5:1 | A4:1 D5:.5 F#5:.5 D5:1 r:1 | r:.5 B4:.5 D5:.5 G5:.5 D5:1 B4:1 | A4:1 D5:2 r:1"""
C1 = """r:1 C#5:1 E5:1 C#5:1 | B4:1.5 D5:.5 G4:1 r:1 | F#5:1 D5:.5 A4:.5 D5:1 F#4:1 | A4:2 r:2 | r:1 E5:1 C#5:1 A4:1 | D5:1.5 B4:.5 G4:1 r:1 | A4:.5 D5:.5 F#5:1 D5:1 A4:1 | D5:2 r:2"""
C2 = """r:1 E5:1 A5:1 E5:1 | G5:1.5 D5:.5 B4:1 r:1 | F#5:.5 A5:.5 F#5:1 D5:1 A4:1 | D5:2 F#5:1 r:1 | r:1 C#5:1 E5:1 A5:1 | G5:1 B5:.5 G5:.5 D5:1 r:1 | F#5:1 D5:1 A4:1 D5:1 | F#4:1 A4:1 D5:1 r:1"""
SOLO = """/A5:2 F#5:1 A5:1 | /B5:.5 A5:.5 G5:1 D5:.5 G5:.5 B4:1 | D5:.25 F#5:.25 A5:.5 /D6:1 A5:.5 F#5:.5 D5:1 | r:.5 /G5:.5 B5:.5 D6:.5 /B5:1 G5:1 | /F#6:1 D6:.5 A5:.5 /D6:1 F#5:1 | G5:.5 G5:.5 B5:.5 G5:.5 /D6:1 B5:1 | /C#6:.5 E6:.5 C#6:.5 A5:.5 E5:1 A5:1 | /E6:1 C#6:1 /A5:1 r:1 |
 /D6:.5 D6:.5 /F#6:1 D6:.5 A5:.5 F#5:1 | /G5:1.5 B5:.5 D6:1 G5:1 | A5:.5 D6:.5 A5:.5 F#5:.5 /A5:1 D5:1 | B5:.5 G5:.5 D5:.5 G5:.5 /B5:1 r:1 | /F#5:.5 A5:.5 D6:.5 F#6:.5 /D6:1 A5:1 | /D6:1 B5:1 G5:.5 B5:.5 D5:1 | E5:.5 A5:.5 C#6:.5 E6:.5 /A5:1 C#6:1 | /E5:1 A5:1 E5:1 r:1"""
DR1 = "A3:4 | A3:3.5 r:.5 | B3:4 | A3:3.5 r:.5 | A3:4 | A3:3 F#3:1 | G3:4 | A3:3.5 r:.5"; DR2 = "D4:2 A3:2 | D4:3.5 r:.5 | D4:2 B3:2 | D4:3.5 r:.5 | F#4:2 D4:2 | A3:3.5 r:.5 | B3:2 D4:2 | A3:3.5 r:.5"
DR3 = "E4:4 | D4:3.5 r:.5 | D4:2 F#4:2 | A4:3.5 r:.5 | E4:2 C#4:2 | B3:3.5 r:.5 | D4:4 | A3:3.5 r:.5"
s = Song("The Wrong Coat", 112, {
    "ld": track("The Tune", 54, mix=0), "vl": track("Fiddle", 40, pan=.35, mix=-6), "g1": track("Jangle Guitar", 27, pan=-.5, mix=-3), "g2": track("Edge Guitar", 26, pan=.5, mix=-5), "fz": track("Noise Guitar", 30, pan=.1, mix=-3), "pn": track("Piano", 0, pan=-.2, mix=-8),
    "ce": track("Bells", 11, pan=.45, mix=-12), "bs": track("Bass", 33, mix=1), "dr": kit("Garage Kit", 0, gm=8)}, swing=.02, seed=1967, by="In the spirit of the Velvet Underground")
G1 = [("g1", "D.D.D.DuD.D.D.Du" "D.D.DuD.D.D.DuDu")]; G2 = G1 + [("g2", "..D...D...D...D." "..D...D...D.D.D.")]; G3 = [("g1", "DuDuDuDuDuDuDuDu"), ("g2", "D.D.D.D.D.D.D.D." "D.D.D.DuD.D.DuDu")]
B1 = "0:4:R 4:4:R 8:4:5 12:4:R || 0:4:R 4:4:5 8:4:R 12:4:3"; B2 = "0:2:R 2:2:R 4:2:R 6:2:5 8:2:R 10:2:R 12:2:5 14:2:R || 0:2:R 2:2:R 4:2:3 6:2:3 8:2:5 10:2:5 12:2:3 14:2:A"
s.sec("Intro", "D | D | G | D", strum=G1, lead=("ce", "F#5:1 A5:1 D5:2 | A5:1 F#5:1 D5:2 | G5:1 B5:1 D5:2 | F#5:2 A5:2", 0, 56, False), vel=.76)
s.sec("Verse 1", VC, drums=D1, bass=B1, strum=G1, lead=("ld", V1), vel=.84, words="""I took the wrong coat from the party
It was grey and so was mine
There was a matchbook in the pocket
And a ticket for the nine-oh-nine""")
s.sec("Verse 2", VC, drums=D1, bass=B1, strum=G1, lead=[("vl", DR1, 0, 62, False), ("ld", V2)], vel=.88, words="""It had a key to number thirty
It had a button on a thread
It had a list in someone's writing
Eggs, and stamps, and call Fred""")
HOOK = "And it fits me, it fits me\nIt's better in the sleeves\nAnd it fits me, it fits me\nI think it's mine to leave"
CH = dict(bass=B2, strum=G2, words=HOOK, comp=[("pn", "x...x...x...x...", 3, 57, 74, 1)])
s.sec("Chorus 1", CC, drums=D2, fill=FILL, lead=[("vl", DR3, 0, 72, False), ("ld", C1)], vel=.98, **CH)
s.sec("Verse 3", VC, drums=D2, bass=B2, strum=G2, lead=[("vl", DR2, 0, 68, False), ("ld", V3)], vel=.94, words="""So I went up to number thirty
The key went in without a sound
There was a plant, I gave it water
There was a cat, it came around""")
s.sec("Noise", f"{SC} | {SC}", drums=D3, fill=FILL, bass=B2, strum=G3, lead=[("vl", " | ".join(["A3:4", "B3:4", "D4:4", "D4:4", "F#4:4", "G4:4", "E4:4", "C#4:3.5 r:.5", "A4:4", "B4:4", "A4:4", "G4:4", "F#4:4", "D4:4", "E4:4", "A3:3.5 r:.5"]), 0, 80, False), ("fz", SOLO, 0, 94, False)], vel=1.06)
s.sec("Verse 4", VC, drums=D1, bass=B1, strum=G1, lead=[("ce", "r:3 A5:1 | r:4 | r:3 B5:1 | r:4 | r:3 D5:1 | r:4 | r:3 G5:1 | r:4", 0, 50, False), ("ld", V4)], vel=.84, words="""And someone knocked, it was near midnight
My old grey coat was standing there
He said, I fed your fish this evening
I said, come in, pull up a chair""")
s.sec("Chorus 2", CC, 2, drums=D3, fill=FILL, lead=[("vl", DR3 + " | " + DR3.replace("E4:4", "A4:2 E4:2").replace("D4:4", "F#4:2 D4:2"), 0, 80, False), ("ld", C2 + " | " + C1)], vel=1.04, **{**CH, "words": HOOK + "\nAnd it fits him, it fits him\nHe wears it like his own\nAnd it fits him, it fits him\nHe says he'll walk it home"})
s.end("D", ("g1", "vl"), 6)
s.own_drums = True; s.drums_over = -3; s.space = .6; s.ride = {"Verse 1": -1, "Noise": 1}
s.tag = "singing, deadpan, half spoken, lo-fi, droning"; s.wet = .1
