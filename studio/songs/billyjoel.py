from band import Song, track, kit
# Four guys from the lumber yard, one second-place bowling trophy with an arm off. Whoever had the worst year gets to keep it. A piano that can't sit still, a saxophone, and a key change for Vic.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x......." "x.......x.x...o.", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x.x......." "x..x....x.x.....", "S": "....X.......X..." "....X.......X..g", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.....x.x.x....." "x.x...x.x.....x.", "S": "....X.......X..g" "....X..g....X...", "R": "x.x.x.x.x.x.x.x.", "B": "x...x...x...x...", "C": "x..............." "................" "................" "................"}
HALF = {"K": "x.........x.....", "S": "........X.......", "R": "x...x...x...x..."}
FILL = {"K": "x.......x.......", "S": "....X..xX.xxX.XX", "1": "................", "3": "...........x...."}
VC, CC, BC = "F | Am7 | Bb | C | Dm7 | G7 | Bb C | F", "Bb | C/Bb | Am7 | Dm7 | Gm7 | C7 | F | F7", "Db | Ab/C | Bbm7 | Eb7 | Db | Fm7 | Gm7 | C7"
V5C, CU = "F | Am7 | Bb | C | Dm7 | G7 | Bb C | F D7", "C | D/C | Bm7 | Em7 | Am7 | D7 | G | G7"
V1 = Q("""C5 C5 A4 C5 F5 C5 A4 C5 | E5 C5 A4 G4 E4:1 r:1 | Bb4 Bb4 D5 Bb4 Bb4 F5 D5 Bb4:.25 D5:.25 | E5 E5 G5 E5 C5 G4:1 r | D5 D5 A4 F4 A4 D5 A4 F4 | B4 D5 F5:1 D5:1 r:1 | Bb4 Bb4 D5 D5 E5:1 C5 C5 | C5:1 A4 F4:1.5 r:1""")
V2 = Q("""r F5 F5 C5 F5 A5 F5 C5 | E5 C5 E5 G5 E5:1 r:1 | r D5 F5 D5 Bb4 D5 F5 D5 | G5:1 E5 C5:1.5 r:1 | r A4 D5 D5 F5 A5 F5 D5 | D5 B4 D5 F5 D5:1 r:1 | r D5 F5 D5 G5 G5 E5 C5 | A5:1 F5 C5:1.5 r:1""")
V3 = Q("""F5 C5 A4 C5 F5 C5 A4 C5 | C5 E5 G5 E5 A4:1 r:1 | D5 F5 D5 Bb4 F5 D5 Bb4 D5 | C5 E5 G5 C6 G5:1 r:1 | A5 F5 D5 F5 A5 F5 D5 F5 | B4 D5 F5 D5 B4:1 r:1 | F5 F5 Bb5 F5 E5 C5 E5 G5 | F5 C5 A4:1 F4:1 r:1""")
V4 = Q("""A4:.25 C5:.25 F5 C5 A4 C5 F5 A5 F5 | G5 E5 C5 E5 A5:1 r:1 | r F5 D5 Bb4 F5 Bb5 F5 D5 | E5 G5 E5 C5 G4:1 r:1 | r D5 F5 D5 A5 F5 D5 F5 | D5 D5 F5 D5 B5 G5:1 r | r Bb4 D5 F5 G5 G5 E5 C5 | F5:1 C5 A4:1.5 r:1""")
V5 = Q("""C5 A4 F4 A4 C5 A4 C5 A4 | C5 E5 C5 A4 G4:1 r:1 | r Bb4 D5 D5 Bb4 F5 D5 Bb4 | C5:1 E5 G4:1.5 r:1 | A4:.25 A4:.25 D5 D5 A4 F5 D5 A4 D5 | B4 D5 B4 G4 B4:1 r:1 | r Bb4 D5 F5 G5 E5 C5 C5 | C5:1 A4 F4:1.5 r:1""")
C1 = Q("""D5:1 F5 Bb5:1.5 F5:1 | G5:1 C6 G5:1.5 r:1 | E5:1 G5 C6:1 A5 G5:1 | F5:1 A5 D5:1.5 r:1 | r D5 G5 D5 D5 Bb5 G5 F5 | E5 G5 E5 C5 Bb5:1 r:1 | C5 C5 A5:1.5 F5 A5:1 | C6:1 A5 F5 C5:1 r:1""")
C2 = Q("""F5:1 D5 F5:1.5 Bb5:1 | C6:1 G5 E5:1.5 r:1 | C6:1 A5 G5:1 E5 C5:1 | D5:1 F5 A5:1.5 r:1 | r G5 Bb5 Bb5 G5 D6 Bb5 G5 | G5 Bb5 G5 E5 C5:1 r:1 | F5 F5 C6:1.5 A5 F5:1 | A5:1 F5 A5 C6:1 r:1""")
C3 = Q("""G5:1 E5 C6:1.5 G5:1 | A5:1 D6 A5:1.5 r:1 | F#5:1 A5 D6:1 B5 A5:1 | G5:1 B5 E5:1.5 r:1 | C5 E5 A5 E5 A5 C6 A5 E5 | F#5 A5 F#5 F#5 D5 A5:1 r | D5 D5 B5:1.5 G5 B5:1 | D6:1 B5 G5 D5:1 r:1""")
C4 = Q("""C6:1 G5 E5:1.5 G5:1 | F#5:1 A5 D6:1.5 r:1 | D6:1 B5 A5:1 F#5 D5:1 | E5:1 G5 B5:1.5 r:1 | r E5 A5 A5 C6 E5 A5 C6 | A5 C6 A5 F#5 D5:1 r:1 | G5 B5 D6:1.5 B5 G5:1 | B5:1 G5 B5 G5:1 r:1""")
BR = Q("""r Ab4 Db5:1 F5 Ab5:1 F5 | Eb5:1 C5 Ab4:1.5 r:1 | r F5 Bb5:1 Ab5 F5:1 Db5 | G5:2.5 r:1.5 | Db5 F5 Ab5:1 Db6 Ab5 F5:1 | C6:1 Ab5:1.5 r:1.5 | D5 D5 G5:1 Bb5:1 G5:1 | Bb5:1 G5:2 r:1""")
RIFF = Q("F5:.25 A5:.25 C6 A5 F5 C6:.25 D6:.25 C6 A5:1 | E5:.25 G5:.25 A5 G5 E5 C5 E5 G5:1 | D5:.25 F5:.25 Bb5 F5 D5 Bb5:.25 C6:.25 Bb5 F5:1 | E5 G5 C6 E6 D6:.25 C6:.25 G5 E5:1")
SX = Q("""/D5 F5 Bb5 D6 /F6:1.5 D6 | /E6 C6 G5 C6 /E6:1 D6 C6 | /C6:1.5 A5 G5 E5 C5:1 | r D5 F5 A5 /C6 A5 D6:1 | /Bb5:.25 C6:.25 D6 Bb5 G5 /F6 D6 Bb5:1 | G5 Bb5 C6 E6 /G6:1 E6:1 | /F6:.33 C6:.33 A5:.34 F5 A5 /C6:1.5 A5 | Eb5 F5 A5 C6 /Eb6:1 C6:1 |""")[:-1]
PS = Q("""D6:.25 F6:.25 D6 Bb5 F5 D5 F5 Bb5:.25 C6:.25 D6 | E6 C6 G5 E6 C6 G5 E5 G5 | G6:.33 E6:.33 C6:.34 A5 C6 E6 C6 A5 G5 | F5:.25 A5:.25 C6 D6 F6 D6 A5 F5:1 | Bb5 D6 G6 D6 Bb5 G5 D5 G5 | E5:.25 G5:.25 Bb5 C6 E6 G6 E6 C6 Bb5 | A5:.33 C6:.33 F6:.34 A6 F6 C6 A5 F5 A5 | C6 A5 F5 Eb5 C5:1 r:1""")
BRS = "r:2 F5:.5' F5:.5' D5:1' | r:2 G5:.5' E5:.5' C5:1' | r:2 G5:.5' E5:.5' A4:1' | r:2 F5:.5' A5:.5' D5:1' | r:2 D5:.5' G5:.5' Bb5:1' | r:2 G5:.5' E5:.5' Bb4:1' | r:2 F5:.5' A5:.5' C6:1' | A5:.5' C6:.5' Eb5:1' F5:1' r:1"
BRU = "r:2 G5:.5' G5:.5' E5:1' | r:2 A5:.5' F#5:.5' D5:1' | r:2 A5:.5' F#5:.5' B4:1' | r:2 G5:.5' B5:.5' E5:1' | r:2 E5:.5' A5:.5' C6:1' | r:2 A5:.5' F#5:.5' C5:1' | r:2 G5:.5' B5:.5' D6:1' | B5:.5' D6:.5' F5:1' G5:1' r:1"
AN = "r:4 | r:3 C5:.5 A4:.5 | r:4 | r:3 G5:.5 E5:.5 | r:4 | r:3 F5:.5 D5:.5 | r:4 | r:2.5 A5:.5 F5:.5 C5:.5"
s = Song("Second Place at Maple Lanes", 128, {
    "ld": track("The Tune", 54, mix=0), "pn": track("Piano", 0, pan=-.1, mix=0), "g1": track("Clean Guitar", 27, pan=-.45, mix=-6), "ac": track("Acoustic Guitar", 25, pan=.45, mix=-7), "br": track("Horns", 61, pan=.25, mix=-7), "sx": track("Saxophone", 65, pan=.1, mix=0),
    "or": track("Organ", 16, pan=.35, mix=-9), "bv": track("Voices", 53, pan=-.25, mix=-7), "bs": track("Bass", 33, mix=2), "dr": kit("Retro Rock Kit", 0, gm=8)}, swing=.08, unit=8, seed=1979, by="In the spirit of Billy Joel")
P1 = [("pn", "x...x.x.x...x.x." "x..xx.x.x.x.x.x.", 3, 57, 74, 1)]; P2 = [("pn", "x.xxx.x.x.xxx.x." "x.x.xxx.x.x.xxxx", 4, 60, 80, 1)]; P0 = [("pn", "x.......x.......", 3, 53, 70, 1)]
G1 = [("g1", "..D...D...D...D.")]; G2 = [("g1", "..D..uD...D..uDu"), ("ac", "D.uuD.uuD.uuD.uu")]
B1 = "0:4:R 4:4:5 8:4:R 12:2:3 14:2:A || 0:3:R 4:3:3 8:3:5 12:4:A"; B2 = "0:3:R 3:1:R 4:2:O 6:2:5 8:3:R 12:2:3 14:2:5 || 0:2:R 2:2:3 4:2:5 6:2:6 8:3:O 12:2:5 14:2:A || 0:3:R 4:2:3 6:2:5 8:2:R 10:2:3 12:2:5 14:2:A"
s.sec("Piano, league night", "F | Am7 | Bb | C", lead=("pn", RIFF, 0, 90, False), bass="0:14:R", comp=[("pn", "x.......x.......", 2, 48, 62, 1)], vel=.86)
s.sec("Verse 1", VC, comp=P1, bass=B1, drums=D1, lead=("ld", V1), vel=.86, words="""Four guys from the lumber yard in matching bowling shirts
We lost it by a single pin in nineteen seventy-three
They gave us a trophy with a little brass man
And his arm fell off in the car with me""")
s.sec("Verse 2", VC, comp=P1, bass=B1, drums=D2, fill=FILL, strum=G1, lead=[("or", AN, 0, 58, False), ("ld", V2)], vel=.9, words="""Nobody's wife would have it sitting on the shelf
So Fish made up a rule one New Year's Eve
The one who's had the worst year keeps it by himself
The other three buy drinks before they leave""")
HOOK = "Second place at Maple Lanes\nHere he comes with his one good arm\nWhoever had the worst year gets to take him home\nAnd we ring, and we bring something warm"
CH = dict(comp=P2, bass=B2, strum=G2, fill=FILL, crash=True)
s.sec("Chorus 1", CC, drums=D3, hold=[("or", 3, 57, 74, 60)], lead=[("br", BRS, 0, 78, False), ("ld", C1)], harm=("bv", 84), vel=1.0, words=HOOK, **CH)
s.sec("Verse 3", VC, comp=P1, bass=B2, drums=D2, strum=G1, lead=[("sx", "r:4 | r:3 E5:.5 C5:.5 | r:4 | r:2.5 G5:.5 E5:.5 C5:.5 | r:4 | r:3 D5:.5 B4:.5 | r:4 | r:2.5 C5:.5 F5:.5 A5:.5", 0, 66, False), ("ld", V3)], vel=.92, words="""Vic fell off a roof in March and landed in a hedge
Tommy had the annex burn, and then the twins had flu
Fish just put his hand up from the far side of the bar
And nobody asked him, and he never said who""")
s.sec("Verse 4", VC, comp=P1, bass=B1, drums=D2, fill=FILL, strum=G2, lead=[("or", AN.replace("C5:.5 A4:.5", "A4:.5 E5:.5").replace("F5:.5 D5:.5", "D5:.5 G5:.5"), 0, 60, False), ("ld", V4)], vel=.92, words="""I went eleven years without that guy up on my wall
I sold insurance, learned to sail and hurt my back
I'd pass him every New Year's like a hot potato
And then it was my turn to take him back""")
s.sec("Chorus 2", CC, drums=D3, hold=[("or", 3, 57, 74, 64)], lead=[("br", BRS.replace("F5:.5' F5:.5' D5:1'", "D5:.5' F5:.5' Bb5:1'"), 0, 82, False), ("ld", C2)], harm=("bv", 88), vel=1.04, words=HOOK, **CH)
s.sec("On the step", BC, comp=P0, bass="0:7:R 8:7:5", drums=HALF, fill=FILL, hold=[("or", 4, 55, 74, 68)], lead=("ld", BR), vel=.86, words="""They didn't say a word to me
They left him by the door
With a six-pack and a pot roast
And the lights on in Vic's Ford""")
s.sec("Saxophone", CC, drums=D3, hold=[("or", 3, 57, 74, 62)], lead=("sx", SX, 0, 98, False), vel=1.05, **CH)
s.sec("Piano", CC, comp=[("pn", "x.......x.......", 2, 48, 60, 1)], bass=B2, drums=D2, fill=FILL, strum=G2, lead=[("br", BRS, 0, 70, False), ("pn", PS, 0, 96, False)], vel=1.0)
s.sec("Verse 5, New Year's Eve", V5C, comp=P0, lead=("ld", V5), vel=.76, words="""New Year's Eve at Fish's and the four of us are three
Nobody put his hand up for the worst
I gave him to Vic's daughter, who was standing by the tree
She said, he always told us you came first""")
s.sec("Chorus 3, up a step", CU, 2, drums=D3, hold=[("or", 4, 57, 76, 70)], lead=[("br", BRU + " | " + BRU.replace("G5:.5' G5:.5' E5:1'", "E5:.5' G5:.5' C6:1'"), 0, 88, False), ("sx", " | ".join(["r:4"] * 9) + " | r:2.5 /F#5:.5 A5:.5 D6:.5 | r:4 | r:2.5 /E5:.5 G5:.5 B5:.5 | r:4 | r:2.5 /A5:.5 C6:.5 F#5:.5 | r:4 | r:2 /D6:1 B5:1", 0, 80, False), ("ld", C3 + " | " + C4)], harm=("bv", 94), vel=1.09, words="""Second place at Maple Lanes
Here he comes with his one good arm
If she says we came in first, then we came in first, that's all
And we ring, and we bring something warm
Second place at Maple Lanes
Here he comes with his one good arm
Whoever had the worst year gets to take him home
And we ring, and we bring something warm""", **CH)
s.sec("Last frame", "C | D/C | Bm7 | Em7 | Am7 | D7 | G | G", comp=P2, bass=B2, drums=D3, fill=FILL, strum=G2, lead=[("br", BRU, 0, 80, False), ("sx", Q("/E6:1.5 C6 G5:1 C6:1 | /D6 F#6 D6 A5 F#5:1 D5:1 | /B5 D6 F#6:1.5 D6 B5:1 | /G6:1.5 E6 B5:1 G5:1 | /A5 C6 E6 C6 /E6 C6 A5:1 | F#5 A5 D6 A5 /F#6:1 D6:1 | /G6:1.5 D6 B5 G5 D5:1 | G5:3 r:1"), 0, 96, False)], vel=1.05, crash=True)
s.end("G6", ("pn", "ac"), 5)
s.own_drums = True; s.drums_over = -2; s.space = .8; s.ride = {"Verse 1": -1, "Verse 5, New Year's Eve": -1, "Chorus 3, up a step": 1}
s.feel = "pop"; s.tag = "singing, bright tenor, New York storyteller, quick, warm"; s.wet = .12
