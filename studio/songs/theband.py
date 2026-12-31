from band import Song, track, kit
# A flood took the church and the bell sank. The whole county pulls it out with mules. Drums that lean back, two keyboards arguing, a fiddle, a low horn, and everybody on the chorus.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.....x...x....." "x.....x.....x...", "S": "........X......." "........X.....g.", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x..x..x...x....." "x.....x..xx.....", "S": "....X..g....X..." "....X.......X.g.", "H": "x.x.x.x.x.x.x.x.", "3": "..............o."}
D3 = {"K": "x..x..x.x.x....." "x.....x..xx...x.", "S": "....X..g....X.g." "....X..g....X..X", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x...", "C": "x..............." "................" "................" "................"}
WORK = {"K": "x.......x......." "x.......x.....x.", "3": "x...x...x...x...", "X": "....x.......x...", "L": "............x..."}
FILL = {"K": "x.....x.........", "S": "....X....x.xX.xx", "1": "..........x.....", "3": "........x....x.x"}
VC, V4C, CC = "Eb | Ab/Eb | Eb | Bb | Cm | Ab | Eb/Bb | Bb7", "Cm | Ab | Eb | Bb | Cm | Ab | Eb/Bb | Bb7", "Ab | Eb/G | Fm7 | Eb | Ab | Eb/G | F7 | Bb7"
V1 = Q("""r Bb4 Eb5 Eb5 G5 Eb5 Bb4 Bb4 | C5 C5 Eb5 C5 Ab4:1 r:1 | r Bb4 G4 Bb4 Eb5 G5 Eb5 Bb4 | D5 F5 D5 Bb4 F4:1 r:1 | r C5 C5 G4 C5 Eb5 C5 Eb5 | Eb5 C5 Ab4 C5 Eb5:1 r:1 | r G4 Bb4 Bb4 G4 Bb4 Eb5 Bb4 | D5 F5:1 D5 Bb4:1 r:1""")
V2 = Q("""Bb4 G5 G5 Eb5 G5 Bb5 G5 Eb5 | C5 Eb5 C5 Ab4 C5:1 r:1 | r Eb5 Eb5 Bb4 Eb5 G5 Bb5 G5 | D5 D5 F5 D5 Bb4:1 r:1 | G4:.25 G4:.25 C5 C5:.25 Eb5 C5:.25 G5 Eb5 C5 C5 | C5 Eb5 Ab5 Eb5 C5:1 r:1 | Bb4 Bb4 Eb5:1 Bb4 G4 Bb4 Eb5 | F5 Ab5:1 F5 D5:1 r:1""")
V3 = Q("""Eb5 Eb5 G5 Eb5 Bb4 Eb5 G5 Eb5 | C5 Eb5:1 C5 Ab4:1 r:1 | r G4 Bb4 Eb5 Eb5 G5 Bb5:1 | D5 F5:1 D5 F5:1 r:1 | r:.25 C5:.25 Eb5 C5:.25 G5 Eb5:.25 C5 Eb5 G5 G5 | Eb5 Eb5 Ab5 C6 Ab5:1 r:1 | Bb4 Bb4 G5:1 Eb5:1 r:1 | F5 D5:1 Bb4:1.5 r:1""")
V4 = Q("""r:.25 G4:.25 C5 C5:.25 Eb5 C5:.25 Eb5 C5 G4 G4 | C5 Eb5 C5 Ab4 C5:1 r:1 | Bb4:1 G4 Bb4:1 G4 Eb5 Bb4 | D5 Bb4 D5 F5 D5:1 r:1 | r C5 Eb5 C5 G5 Eb5 G5 Eb5 | C5 C5 Eb5 C5 Ab4:1 r:1 | r Bb4 Eb5 G4 Bb4 Bb4 G5 Eb5 | r:1 F5 D5 Bb4:1 r:1""")
V5 = Q("""Bb4 Eb5 G5 Eb5 Eb5 Bb5 G5 Eb5 | Ab5 Eb5 C5 Eb5 Ab5:1 r:1 | r Eb5 G5 Eb5 Bb4 G4 Bb4 G4 | F5 D5 Bb4 D5 F5:1 r:1 | r:.25 G4:.25 C5 C5:.25 G5 Eb5:.25 C5 Eb5 C5 Eb5 | C6 Ab5 Eb5 Ab5 C5:1 r:1 | Bb4 Bb4 G5:1 Eb5 Bb4 Eb5:1 | F5 F5 Ab5 F5 D5:1 r:1""")
C1 = Q("""C5:1 Eb5 Ab5:1.5 Ab5 Eb5 | G5 Eb5 Bb4 G5:1 Eb5:1 r | C5:1 Eb5 F5:1.5 Ab5 F5 | Bb5 G5 Eb5 G5:1.5 r:1 | Ab5:1 Eb5 C5:1.5 Eb5 Ab5 | Bb5 G5 Eb5 G5:1 Bb4:1 r | C5 C5 F5:1.5 A5 F5:1 | Ab5 F5 D5 F5:1.5 r:1""")
C2 = Q("""Eb5:1 C5 C6:1.5 Ab5 Ab5 | Bb5 G5 G5 Bb5:1 G5:1 r | Ab5:1 F5 C6:1.5 F5 Ab5 | G5 Eb5 G5 Bb5:1.5 r:1 | C6:1 Ab5 Eb5:1.5 Ab5 C6 | G5 Bb5 G5 Eb5:1 G5:1 r | F5 F5 A5:1.5 C6 A5:1 | F5 Ab5 F5 Bb5:1.5 r:1""")
C3 = Q("""Ab5:1 Eb5 C6:1.5 Eb5 C5 | Eb5 G5 Bb5 Bb5:1 G5:1 r | C6:1 C5 Ab5:1.5 C6 Ab5 | Bb5 Bb5 G5 Eb5:1.5 r:1 | C6:1 Eb5 Ab5:1.5 C6 Ab5 | G5 Eb5 G5 Bb5:1 Eb5:1 r | A5 F5 C6:1.5 F5 A5:1 | D6 Bb5 Ab5 F5:1.5 r:1""")
TUBA = "Ab2:1.5' Ab2:.5' Eb3:1' C3:1' | G2:1.5' G2:.5' Eb3:1' Bb2:1' | F3:1.5' F3:.5' C3:1' Ab2:1' | Eb3:1.5' Eb3:.5' Bb2:1' G2:1' | Ab2:1.5' Ab2:.5' C3:1' Eb3:1' | G2:1.5' G2:.5' Bb2:1' Eb3:1' | F2:1.5' F2:.5' A2:1' C3:1' | Bb2:1' D3:1' F3:1' Ab2:1'"
FD = Q("""/G5 Bb5 G5 Eb5 G5:.25 Ab5:.25 G5 Eb5:1 | /C5 Eb5 Ab5 C6 /Bb5:.25 Ab5:.25 Eb5 C5:1 | /Bb5 G5 Eb5 G5 Bb5 Eb6 /Bb5:1 | /F5:.25 G5:.25 F5 D5 Bb4 D5 F5 Bb5:1 | /C6 G5 Eb5 G5 /C6:1.5 Bb5 | /Ab5:.25 Bb5:.25 Ab5 Eb5 C5 Eb5 Ab5 C6:1 | /Eb6:1 Bb5 G5 Eb5 G5 Bb5:1 | /Ab5 F5 D5 F5 /Bb5:1.5 r""")
OG = Q("""Eb5 G5 Bb5 Eb6 D6:.25 Eb6:.25 Bb5 G5:1 | C6:.25 Db6:.25 C6 Ab5 Eb5 Ab5 C6 Eb6:1 | Bb5:.33 C6:.33 Bb5:.34 G5 Eb5 G5:.25 Ab5:.25 Bb5 Eb5:1 | D6 Bb5 F5 D5 F5 Bb5 D6 F6 | Eb6 C6 G5 C6 Eb6:.25 F6:.25 Eb6 C6:1 | C6:.25 Eb6:.25 Ab6 Eb6 C6 Ab5 C6 Eb6:1 | G6:.33 Eb6:.33 Bb5:.34 G5 Bb5 Eb6 D6 Bb5:1 | Ab5 D6 F6 D6 Bb5 Ab5 F5:1""")
BELL = "r:3 Eb5:1 | r:4 | r:3 Bb4:1 | r:4 | r:3 Eb5:1 | r:4 | r:3 Bb4:1 | r:4"
AN = "r:4 | r:3 /C5:.5 Eb5:.5 | r:4 | r:3 /D5:.5 F5:.5 | r:4 | r:3 /Eb5:.5 Ab5:.5 | r:4 | r:3 /F5:.5 D5:.5"
s = Song("Bell in the River", 90, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The County", 53, pan=.3, mix=-5), "b2": track("The County, low", 52, pan=-.35, mix=-8), "pn": track("Tack Piano", 1, pan=-.25, mix=-3), "or": track("Organ", 16, pan=.35, mix=-4), "ac": track("Acoustic Guitar", 25, pan=-.5, mix=-5),
    "so": track("Answer Guitar", 27, pan=.45, mix=-5), "vl": track("Fiddle", 40, pan=.2, mix=-4), "tb": track("Low Horn", 57, pan=-.15, mix=-6), "ce": track("The Bell", 11, pan=0, mix=-6), "bs": track("Bass", 33, mix=2), "dr": kit("Barn Kit", 1, gm=8)}, swing=.14, seed=1969, by="In the spirit of The Band")
P1, P2 = [("pn", "x..x..x.x..xx.x." "x.x...x.x..x..xx", 3, 58, 76, 1)], [("pn", "x.xx..x.x.xxx.x." "x..xx.x.x.xx..xx", 4, 59, 80, 1)]; P0 = [("pn", "x.......x.....x.", 3, 55, 72, 1)]
AG, AG2 = [("ac", "D...d.uu..u.D.u." "D...d.uuD...D.u.")], [("ac", "D.uuD.uuD.u.Duuu")]
B1 = "0:4:R 6:2:R 8:3:5 12:3:3 || 0:4:R 6:1:5 7:1:R 10:3:R 14:2:A || 0:3:O 6:3:5 10:2:R 12:3:3"; B2 = "0:3:R 3:1:R 6:2:O 8:2:5 10:3:R 14:2:A || 0:3:R 4:2:3 6:2:5 8:3:O 12:2:5 14:2:A"
s.sec("Down at the landing", "Eb | Ab/Eb | Eb | Bb7", comp=P0, strum=[("ac", "D.......D.....u.")], lead=[("vl", "r:1 /Bb4:.5 Eb5:.5 /G5:2 | /Ab5:1 Eb5:.5 C5:.5 /Eb5:2 | r:1 /G5:.5 Bb5:.5 /Eb5:2 | /F5:1 D5:1 Bb4:2", 0, 74, False), ("ce", "Eb5:4 | r:4 | Bb4:4 | r:4", 0, 60, False)], vel=.8)
s.sec("Verse 1", VC, comp=P1, strum=AG, bass=B1, drums=D1, lead=("ld", V1), vel=.86, words="""The water took the church the spring that I was ten
It took the Harlan bridge and most of Harlan's hens
It set the steeple down as gentle as a hat
The bell went to the bottom, and that was that""")
s.sec("Verse 2", VC, comp=P1, strum=AG, bass=B1, drums=D1, fill=FILL, hold=[("or", 3, 56, 73, 54)], lead=[("so", AN, 0, 68, False), ("ld", V2)], vel=.88, words="""Now Sunday there's no ringing, so nobody's on time
The preacher hits a plow blade, and it don't quite chime
And the boys who dive for catfish say it's standing on its lip
And it hums a little when they pass a ship""")
CH = dict(comp=P2, bass=B2, strum=AG2, fill=FILL, crash=True)
HOOK = "Haul away, there's a bell in the river\nHaul away, get a hold of the chain\nOld Miss Pru says she'll see it delivered\nIf it takes every mule in the rain"
s.sec("Chorus 1", CC, drums=D2, hold=[("or", 3, 57, 75, 66)], lead=[("tb", TUBA, 0, 84, False), ("ld", C1)], harm=("bv", 92), vel=1.0, words=HOOK, **CH)
s.sec("Verse 3", VC, comp=P1, strum=AG, bass=B2, drums=D2, hold=[("or", 3, 56, 73, 56)], lead=[("tb", "r:4 | r:2 Ab2:1' C3:1' | r:4 | r:2 Bb2:1' D3:1' | r:4 | r:2 Ab2:1' Eb3:1' | r:4 | r:2 F3:1' Bb2:1'", 0, 76, False), ("ld", V3)], vel=.91, words="""We had three mules, two tractors, and the high school team
A Catholic with a winch that ran on steam
We pulled from seven in the morning till the rope burned through
And the river, it pulled too""")
s.sec("Chorus 2", CC, drums=D3, hold=[("or", 4, 57, 76, 70)], lead=[("tb", TUBA.replace("Ab2:1.5' Ab2:.5' Eb3:1' C3:1'", "Ab2:1' C3:1' Eb3:1' Ab3:1'"), 0, 88, False), ("vl", "/Eb5:2 Ab5:2 | /G5:3 r:1 | /F5:2 C6:2 | /Bb5:3 r:1 | /C6:2 Ab5:2 | /G5:3 r:1 | /A5:2 F5:2 | /D5:3 r:1", 0, 66, False), ("ld", C2)], harm=("bv", 96), vel=1.04, words=HOOK, **CH)
s.sec("Organ, then fiddle", VC, comp=P2, strum=AG2, bass=B2, drums=D3, fill=FILL, lead=[("or", " | ".join(OG.split(" | ")[:4] + ["r:4"] * 4), 0, 92, False), ("vl", " | ".join(["r:4"] * 4 + FD.split(" | ")[4:]), 0, 96, False), ("tb", "r:4 | r:4 | r:4 | r:4 | C3:1.5' C3:.5' G2:1' Eb3:1' | Ab2:1' C3:1' Eb3:1' Ab2:1' | Bb2:1.5' Bb2:.5' G2:1' Eb3:1' | Bb2:1' F3:1' D3:1' Bb2:1'", 0, 82, False)], vel=1.0, crash=True)
s.sec("Verse 4, coming up", V4C, comp=P0, bass="0:6:R 8:6:5", drums=WORK, hold=[("b2", 3, 50, 67, 54)], lead=("ld", V4), vel=.78, words="""It came up slow and sideways with a catfish in its throat
Half the river hanging off it like a coat
And Pru, who's ninety-one and hadn't walked since fall
She got up and she kicked it. That was all""")
s.sec("It rings", "Eb | Ab/Eb | Eb | Bb7", comp=P0, bass="0:15:R", lead=[("ce", "Eb4:4 | Eb5:4 | Eb4:2 Bb4:2 | Eb5:4", 0, 96, False), ("ce", "Bb4:4 | Bb4:4 | Bb4:4 | D5:4", 0, 70, False), ("vl", "r:2 /Bb4:2 | /C5:2 Eb5:2 | /G5:2 Eb5:2 | /F5:3 r:1", 0, 62, False)], hold=[("b2", 3, 51, 68, 66), ("bv", 3, 55, 72, 60)], vel=.8)
s.sec("Verse 5", VC, comp=P1, strum=AG, bass=B1, drums=D2, fill=FILL, hold=[("or", 3, 56, 73, 58)], lead=[("ce", BELL, 0, 66, False), ("so", AN.replace("/C5:.5 Eb5:.5", "/Eb5:.5 C5:.5").replace("/Eb5:.5 Ab5:.5", "/Ab5:.5 Eb5:.5"), 0, 66, False), ("ld", V5)], vel=.9, words="""It's cracked now, and it's flat, and it's sitting in a tree
There ain't no church. There's just the bell, and you, and me
But ten o'clock on Sunday you can hear it down the shore
And the catfish come up to see who it's for""")
s.sec("Chorus 3", CC, 2, drums=D3, hold=[("or", 4, 57, 76, 74), ("b2", 3, 51, 68, 62)], lead=[("tb", TUBA + " | " + TUBA.replace("Ab2:1.5' Ab2:.5' Eb3:1' C3:1'", "C3:1' Ab2:1' Eb3:1' Ab3:1'").replace("F2:1.5' F2:.5' A2:1' C3:1'", "F3:1' C3:1' A2:1' F2:1'"), 0, 90, False), ("ce", BELL + " | " + BELL, 0, 80, False), ("vl", " | ".join(["r:4"] * 8) + " | " + Q("/C6 Ab5 Eb5 Ab5 /C6:2 | /Bb5 G5 Eb5 G5 /Bb5:2 | /Ab5 C6 F5 Ab5 /C6:2 | /G5 Bb5 Eb6 Bb5 /G5:2 | /Ab5 C6 Eb6 C6 /Ab5:2 | /G5 Eb5 G5 Bb5 /Eb6:2 | /C6 A5 F5 A5 /C6:2 | /D6 Bb5 F5 Ab5 /Bb5:1.5 r"), 0, 78, False), ("ld", C3 + " | " + C2)], harm=("bv", 100), vel=1.08, words="""Ring away, there's a bell by the river
Ring away, give a pull on the chain
Old Miss Pru says it ought to be louder
You can hear it from here to the train
Haul away, there's a bell by the river
Haul away, give a pull on the chain
Old Miss Pru says it ought to be louder
You can hear it from here to the train""", **CH)
s.sec("Ten o'clock", "Eb | Ab/Eb | Eb | Eb", comp=P0, bass="0:15:R", lead=[("ce", "Eb4:4 | Eb5:4 | Eb4:4 | Eb5:4", 0, 84, False), ("vl", "/G5:2 Eb5:2 | /C5:2 Eb5:2 | /Bb4:4 | r:4", 0, 60, False)], hold=[("b2", 3, 51, 68, 54)], vel=.76)
s.end("Eb", ("pn", "ac"), 6)
s.own_drums = True; s.drums_over = -2; s.space = .7; s.ride = {"Verse 1": -1, "Verse 4, coming up": -1, "Chorus 3": 1}
s.feel = "neworleans"; s.tag = "singing, ragged group voices, country soul, plain, warm"; s.wet = .1
