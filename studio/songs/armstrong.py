from band import Song, track, kit
# Everybody is in the kitchen, and there is one corner piece.
D1 = {"R": "x...x.x.x...x.x.", "P": "....x.......x...", "K": "o.......o......."}
D2 = {"S": "x..gX.g.x..gX.gg" "x.g.X..gx..gX.g.", "K": "x.......x.......", "P": "....x.......x..."}
D3 = {"R": "x...x.x.x...x.x.", "P": "....x.......x...", "K": "x...x...x...x...", "S": "....X.g.....X.g." "....X.g...g.X.x.", "C": "x..............." "................"}
FILL = {"K": "x.......x.......", "S": "x.xxX.xxx.xxX.X."}
VC, CC, BC = "F | F7 | Bb | Bbm6 | F/C | D7 | Gm7 C7 | F C7", "F | A7 | D7 | D7 | G7 | C7 | F D7 | G7 C7", "Bb | Bdim7 | F/C | D7 | G7 | G7 | C7 | C7"
V1 = """r:1 C5:.5 A4:.5 F4:.5 A4:.5 C5:1 | Eb5:1 C5:.5 A4:.5 F4:1 r:1 | r:1 D5:.5 Bb4:.5 F4:.5 Bb4:.5 D5:1 | Db5:1 Bb4:.5 G4:.5 F4:1 r:1 | r:.5 C5:.5 F5:1 C5:.5 A4:.5 F4:1 | F#4:.5 A4:.5 C5:1 A4:1 r:1 | r:.5 G4:.5 Bb4:.5 D5:.5 E5:.5 C5:.5 Bb4:1 | A4:1 F4:2 r:1"""
V2 = """F5:.5 C5:.5 A4:1 C5:.5 A4:.5 r:1 | r:.5 A4:.5 C5:.5 Eb5:.5 F5:1 C5:1 | D5:.5 F5:.5 D5:1 Bb4:1 r:1 | r:.5 Db5:.5 F5:.5 Db5:.5 Bb4:1 G4:1 | A4:.5 C5:.5 F5:1 A5:.5 F5:.5 r:1 | C5:1 A4:.5 F#4:.5 D5:1 r:1 | D5:.5 Bb4:.5 G4:1 C5:.5 E5:.5 G5:1 | F5:1 C5:.5 A4:.5 F4:1 r:1"""
C1 = """A4:.5 C5:.5 F5:1.5 C5:.5 A4:1 | C#5:.5 E5:.5 G5:1 E5:1 r:1 | F#5:1 D5:.5 C5:.5 A4:1 F#4:1 | A4:1 D5:2 r:1 | B4:.5 D5:.5 F5:1.5 D5:.5 B4:1 | C5:.5 E5:.5 G5:1 Bb5:.5 G5:.5 E5:1 | A5:1 F5:1 F#5:.5 D5:.5 C5:1 | B4:.5 D5:.5 F5:1 E5:1 r:1"""
C2 = """C5:1 A5:1.5 F5:.5 C5:1 | E5:1 G5:.5 E5:.5 C#5:1 r:1 | D5:.5 F#5:.5 A5:1 C6:.5 A5:.5 F#5:1 | D5:1 A5:1 F#5:1 r:1 | G5:1 F5:.5 D5:.5 B4:1 D5:1 | E5:1 G5:1 C6:.5 Bb5:.5 G5:1 | F5:.5 A5:.5 C6:1 A5:.5 F#5:.5 D5:1 | F5:1 D5:1 C5:1 r:1"""
BR = """D5:1 F5:1.5 D5:.5 Bb4:1 | D5:1 F5:1 Ab5:1 r:1 | A5:1 F5:.5 C5:.5 F5:1 A4:1 | C5:.5 D5:.5 F#5:1 A5:1 r:1 | G5:1 F5:.5 D5:.5 B4:1 G4:1 | B4:.5 D5:.5 F5:1 D5:1 r:1 | E5:1 G5:.5 E5:.5 C5:1 Bb4:1 | C5:1 E5:1 G5:1 r:1"""
TP = """r:.5 C5:.5 F5:.5 A5:.5 C6:1.5 A5:.5 | G5:.5 E5:.5 C#5:.5 E5:.5 A5:1 r:1 | /C6:1 A5:.5 F#5:.5 D5:.5 F#5:.5 A5:1 | r:1 A5:.5 C6:.5 /D6:1 A5:1 | B5:.5 G5:.5 F5:.5 D5:.5 G5:1 B5:1 | C6:1.5 Bb5:.5 G5:.5 E5:.5 C5:1 | F5:.5 A5:.5 C6:1 D6:.5 C6:.5 A5:1 | B5:.5 D6:.5 F5:1 G5:.5 E5:.5 r:1 |
 /F6:2 C6:1 A5:1 | E6:1 C#6:.5 A5:.5 G5:1 r:1 | F#5:.5 A5:.5 C6:.5 D6:.5 A5:1 F#5:1 | r:.5 D6:.5 D6:.5 C6:.5 A5:1 F#5:1 | /D6:1.5 B5:.5 G5:1 F5:1 | E5:.5 G5:.5 Bb5:.5 C6:.5 E6:1 C6:1 | C6:.5 A5:.5 F5:1 A5:.5 C6:.5 D6:1 | D6:.5 B5:.5 G5:1 C6:1 r:1"""
CL = """r:4 | r:1.5 A5:.5 C6:.5 A5:.5 F5:.5 Eb5:.5 | r:4 | r:1.5 G5:.5 Bb5:.5 Db6:.5 Bb5:.5 G5:.5 | r:4 | r:1.5 D5:.5 F#5:.5 A5:.5 C6:.5 A5:.5 | r:4 | r:2 A5:.5 F5:.5 E5:.5 G5:.5"""
CL2 = """r:.5 F5:.5 A5:.5 C6:.5 A5:.5 F5:.5 C5:1 | G5:.5 A5:.5 C#6:.5 A5:.5 G5:.5 E5:.5 C#5:1 | r:.5 A5:.5 F#5:.5 A5:.5 C6:.5 D6:.5 C6:1 | A5:.5 F#5:.5 D5:.5 F#5:.5 A5:1 r:1 | r:.5 D6:.5 B5:.5 G5:.5 F5:.5 G5:.5 B5:1 | C6:.5 G5:.5 E5:.5 G5:.5 Bb5:.5 G5:.5 E5:1 | r:.5 C6:.5 A5:.5 F5:.5 A5:.5 F#5:.5 D5:1 | G5:.5 B5:.5 D6:.5 B5:.5 G5:.5 E5:.5 C5:1"""
TB = """F3:2 A3:1 C4:1 | E4:1.5 C#4:.5 A3:2 | D4:1 C4:1 A3:2 | F#3:1 A3:1 D4:2 | G3:2 B3:1 D4:1 | C4:1.5 Bb3:.5 G3:2 | A3:1 C4:1 F#3:2 | G3:1 B3:1 C4:2"""
WALK = "0:4:R 4:4:3 8:4:5 12:4:3 || 0:4:R 4:4:5 8:4:O 12:4:A || 0:4:O 4:4:5 8:4:3 12:4:5 || 0:4:R 4:4:3 8:4:5 12:4:A"; TWO = "0:6:R 8:6:5"
s = Song("Save Me the Corner Piece", 108, {
    "ld": track("The Tune", 66, mix=0), "tp": track("Trumpet", 56, pan=.1, mix=0), "cl": track("Clarinet", 71, pan=.4, mix=-5), "tb": track("Trombone", 57, pan=-.4, mix=-6), "gt": track("Rhythm Guitar", 24, pan=-.3, mix=-7),
    "pn": track("Tack Piano", 1, pan=.25, mix=-4), "bs": track("Upright Bass", 32, mix=2), "dr": kit("Roots Kit", -2, gm=32)}, swing=.3, unit=8, seed=1928, by="In the spirit of Louis Armstrong")
P1 = [("pn", "....x.......x...", 4, 57, 75)]; P2 = [("pn", "x...x.x.x...x...", 4, 57, 77)]; GT = [("gt", "D...D...D...D...")]
s.sec("Trumpet, alone", "F | D7 | Gm7 | C7", bass="0:15:R", lead=("tp", "C5:.5 F5:.5 A5:1 C6:2 | A5:.5 F#5:.5 D5:1 C6:2 | Bb5:.5 D6:.5 Bb5:.5 G5:.5 F5:.5 D5:.5 G5:1 | E5:.5 G5:.5 Bb5:.5 C6:.5 E6:2", 0, 92), comp=[("pn", "x...............", 4, 55, 74)], vel=.86)
s.sec("Verse 1", VC, drums=D1, bass=TWO, strum=GT, comp=P1, lead=[("cl", CL, 0, 58, False), ("ld", V1)], vel=.86, words="""There's a pan up on the stove now
There's a crowd around the door
There's an uncle with a napkin
Been there since a quarter to four""")
HOOK = "Save me the corner piece, darling\nThe brown one, the one that burned\nYou can have the silver spoons, dear\nI'll be here till it's my turn"
CH = dict(comp=P2, strum=GT, words=HOOK)
s.sec("Chorus 1", CC, drums=D1, fill=FILL, bass=WALK, lead=[("tb", TB, 0, 62, False), ("ld", C1)], vel=.94, **CH)
s.sec("Verse 2", VC, drums=D2, bass=TWO, strum=GT, comp=P1, lead=[("tp", CL.replace("Db6", "Db5"), 0, 60, False), ("ld", V2)], vel=.9, words="""Now the middle's for the preacher
And the soft part's for the kids
And your mama gets the first one
For the lifting of the lid""")
s.sec("Trumpet", f"{CC} | {CC}", drums=D3, fill=FILL, bass=WALK, strum=GT, comp=P2, lead=[("tb", TB + " | " + TB.replace("F3:2 A3:1 C4:1", "A3:1 C4:1 F3:2").replace("G3:2 B3:1 D4:1", "D4:1 B3:1 G3:2"), 0, 60, False), ("tp", TP, 0, 96, False)], vel=1.02)
s.sec("Bridge", BC, drums=D1, bass=TWO, comp=P1, lead=[("cl", "r:4 | r:2 Ab5:.5 F5:.5 D5:1 | r:4 | r:2 C5:.5 A5:.5 F#5:1 | r:4 | r:2 B5:.5 G5:.5 F5:1 | r:4 | r:2 Bb5:.5 G5:.5 E5:1", 0, 58, False), ("ld", BR)], vel=.84, words="""And if they ring that dinner bell
And I'm late a-coming in
Leave a plate up on the warmer
With a cloth to keep it in""")
s.sec("Everybody", CC, drums=D3, fill=FILL, bass=WALK, lead=[("tb", TB, 0, 70, False), ("cl", CL2, 0, 72, False), ("ld", C2)], vel=1.06, **CH)
s.sec("Everybody, louder", CC, drums=D3, fill=FILL, bass=WALK, lead=[("tb", TB.replace("D4:1 C4:1 A3:2", "A3:1 C4:1 D4:2").replace("A3:1 C4:1 F#3:2", "C4:1 A3:1 D4:2"), 0, 76, False), ("cl", CL2.replace("r:.5 F5:.5 A5:.5 C6:.5", "C6:.5 A5:.5 F5:.5 A5:.5"), 0, 78, False), ("tp", TP.split(" |\n")[1], 0, 90, False), ("ld", C1)], vel=1.12, **CH)
s.end("F6", ("pn", "gt"), 5)
s.own_drums = True; s.drums_over = -4; s.space = .7; s.ride = {"Verse 1": -1, "Everybody, louder": 1}
s.tag = "singing, warm gravelly jazz, smiling, swing"; s.wet = .14
