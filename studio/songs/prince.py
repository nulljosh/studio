from band import Song, track, kit
D = {"K": "x..x..x...x.x...", "S": "....X.......X...", "L": "....x..x....x..x", "H": "x.x.x.x.x.x.x.x.", "T": "..x...x...x...x."}
D2 = {"K": "x...x...x...x...", "S": "....X.......X...", "L": "....x.......x...", "H": "x.xxx.xxx.xxx.xx", "O": "..x...x...x...x."}
FILL = {"K": "x..x..x.........", "S": "....X...xrxrXqXq", "L": "....x.......x..."}
V = """r:.5 E4:.25 G4:.25 A4:.5 A4:.25 B4:.25 A4:.5 G4:.5 E4:1 | r:1 G4:.25 G4:.25 A4:.5 B4:.5 A4:.5 G4:1 | r:.5 E4:.25 G4:.25 A4:.5 B4:.25 D5:.25 B4:.5 A4:.5 G4:1 | A4:.5 G4:.5 E4:1 r:2 |
 r:.5 E4:.25 G4:.25 A4:.5 A4:.25 B4:.25 A4:.5 G4:.5 E4:1 | r:1 G4:.25 G4:.25 A4:.5 B4:.5 D5:.5 E5:1 | r:.5 E5:.25 E5:.25 D5:.5 B4:.5 A4:.5 B4:.5 G4:1 | A4:.5 B4:.5 E4:1 r:2"""
C = """E5:1 D5:.5 B4:.5 C5:1 G4:1 | r:1 C5:.5 D5:.5 E5:1 D5:1 | F#5:1 E5:.5 D5:.5 A4:1 D5:1 | B4:3 r:1 | E5:1 D5:.5 B4:.5 C5:1 G5:1 | r:1 G5:.5 E5:.5 D5:1 C5:1 | F#5:1 A5:.5 F#5:.5 E5:1 D5:1 | E5:3 r:1"""
V2 = """B4:.25 B4:.25 D5:.25 E5:.25 r:.5 D5:.5 B4:.5 A4:.5 B4:.5 r:.5 | r:.5 C#5:.5 C#5:.25 E5:.25 C#5:.5 A4:1 r:1 | E5:.25 E5:.25 G5:.25 E5:.25 r:.5 D5:.5 B4:.5 G4:.5 A4:.5 r:.5 | r:1 C#5:.5 E5:.5 G5:1 r:1 |
 B4:.25 D5:.25 E5:.25 G5:.25 r:.5 E5:.5 D5:.5 E5:.5 B4:.5 r:.5 | r:.5 C#5:.5 E5:.25 C#5:.25 A4:.5 G4:.5 A4:1 r:.5 | G5:.25 G5:.25 E5:.25 D5:.25 r:.5 B4:.5 D5:.5 E5:.5 G5:.5 r:.5 | r:1 A5:.5 G5:.5 E5:1 r:1"""
C2 = """G5:1 E5:.5 D5:.5 E5:1 C5:1 | r:1 E5:.5 G5:.5 B5:1 G5:1 | A5:1 F#5:.5 E5:.5 D5:1 F#5:1 | G5:1.5 F#5:.5 E5:1 r:1 | B5:1 G5:.5 E5:.5 G5:1 C6:1 | r:1 B5:.5 G5:.5 E5:1 G5:1 | A5:1 D6:.5 A5:.5 F#5:1 A5:1 | B5:3 r:1"""
SOLO = """/B5:1.5 A5:.25 G5:.25 E5:1 G5:1 | /A5:.5 B5:.25 A5:.25 G5:.5 E5:.5 D5:.5 E5:1.5 | /D5:.5 E5:.5 G5:.5 A5:.5 /B5:1 A5:.5 G5:.5 | /D6:2 B5:.5 A5:.5 G5:1 |
 E5:.25 G5:.25 A5:.25 B5:.25 E5:.25 G5:.25 A5:.25 B5:.25 /D6:1 B5:1 | /E6:2 D6:.5 B5:.5 G5:1 | A5:.33 B5:.33 D6:.34 A5:.33 B5:.33 D6:.34 /E6:1 D6:1 | /B5:3 r:1"""
s = Song("Velvet Traffic", 112, {
    "ld": track("Lead Guitar", 28, mix=0), "bv": track("Second Voice", 54, pan=.35, mix=-6), "gt": track("Scratch Guitar", 27, pan=-.45, mix=-4), "so": track("Solo Guitar", 30, pan=.1, mix=0), "sy": track("Synth Brass", 62, pan=.2, mix=-5),
    "pd": track("Synth Strings", 50, mix=-10), "bs": track("Synth Bass", 38, mix=1), "dr": kit("SoCal Kit", 1, gm=16)}, swing=.06, seed=1999, by="In the spirit of Prince")
VC, CC = "Em7 | A7 | Em7 | A7 | Em7 | A7 | Em7 | A7", "Cmaj7 | Cmaj7 | D | Em7 | Cmaj7 | Cmaj7 | D | Em7"
BW = "0:1:R 2:1:R 3:2:7 6:2:O 8:1:R 10:1:3 11:2:5 14:2:7 || 0:3:R 4:1:O 6:2:7 8:2:5 11:1:R 12:2:3 14:2:A || 0:1:R 2:1:R 3:2:7 6:2:O 9:2:R 12:1:5 13:3:7 || 0:2:R 3:1:O 5:2:7 8:3:R 12:4:A"
BV = "0:2:R 3:1:R 4:2:O 7:1:R 8:2:R 11:2:7 14:2:O || 0:2:R 3:1:R 4:2:O 7:1:R 10:2:5 12:2:7 14:2:A"
SCR, SCR2 = [("gt", "..u.d.uu..u.d.u.", 5)], [("gt", ".u.ud..u.u.ud.uu", 4)]; STAB = [("sy", "x..x......x.....", 3, 62, 79)]
HOOK = "Velvet traffic, moving slow\nEvery light is letting us go\nVelvet traffic, purple street\nYou drive, and I'll keep the beat"
s.sec("Intro", "Em7 | A7 | Em7 | A7", drums=D, bass=BV, strum=SCR, comp=STAB, vel=.88)
s.sec("Verse 1", VC, drums=D, bass=BV, strum=SCR, lead=("ld", V), vel=.9, words="""You had a coat like a movie curtain
I had a dollar and a comb
You said you were almost certain
You weren't going home
I said the city is a slow piano
And every window is a key
You said play me something, honey, play it
Play it next to me""")
CH = dict(bass=BV, lead=("ld", C), harm=("bv", 82), comp=STAB, hold=[("pd", 3, 60, 79, 74)], crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=D2, fill=FILL, strum=SCR, vel=1.0, **CH)
s.sec("Verse 2", VC, drums={**D, "K": "x.....x...x..x..", "s": "..x..x..x..x..x."}, bass=BW, strum=SCR2, lead=("ld", V2), vel=.94, words="""You put your feet up on the dashboard
You drew a heart in the steam
I never knew what the horn was made for
Till you made it scream
We got a quarter tank of midnight
And the radio is on its knees
If the morning wants to find us, baby
It can say please""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, strum=SCR2, vel=1.03, **{**CH, "bass": BW})
s.sec("Guitar solo", CC, drums=D2, fill=FILL, bass=BV, lead=("so", SOLO), hold=[("pd", 3, 60, 79, 84)], comp=STAB, vel=1.05, crash=True)
s.sec("Just drums", "Em7 | A7 | Em7 | A7", drums={**D, "s": "x.xxx.xxx.xxx.xx"}, bass=BW, lead=("so", "r:3 E5:.5 G5:.5 | A5:.5 G5:.5 E5:1 r:2 | r:3 B5:.5 A5:.5 | G5:.5 E5:.5 D5:.5 E5:1.5 r:1", 0, 70, False), vel=.8)
s.sec("Chorus 3", CC, 2, drums=D2, fill=FILL, strum=SCR, vel=1.08, **{**CH, "lead": [("so", " | ".join(["r:4"] * 8) + " | " + SOLO, 0, 74, False), ("ld", C + " | " + C2)]})
s.end("Em9", ("gt",), 4)
s.tag = "singing, sensual, falsetto funk, playful"; s.wet = .2; s.own_drums = True; s.space = .6
