from band import Song, track, kit
# The boss hands him a broom. Twenty years later he owns the hall, and there's a boy at the stage door. The shaker is the broom: it sweeps through the whole record.
D1 = {"K": "x..x.....x....x." "x.....x..x......" "x..x.....x....x." "x.x...x..x....x.", "S": "....X..g.g..X..g" "....X..g..g.X..." "....X..g.g..X..g" "....X.g..g..X.g.", "H": "xxxxxxxoxxxxxxxx" "xxxxxx.oxxxxxx.x" "xxxxxxxoxxxxxxxx" "xxxxxx.xxxxxrx.x", "s": "..o...o...o...o."}
D2 = {**D1, "K": "x..x..x...x.x..." "x.x...x..x...x.." "x..x..x...x.x..." "x.x..xx..x....x.", "T": "x...x...x...x...", "O": "..............x." "................"}
DB = {"K": "x.....x...x....." "x..x..x...x..x..", "S": "....X..g....X.gg" "....X.g..g..X...", "B": "x.x.x.x.x.x.x.x.", "s": "..o...o...o...o."}
BARE = {"K": "x..x......x....." "x.....x..x..x...", "S": "....X..g.g..X..g" "....X..g..g.X.g.", "s": "x.xxx.xxx.xxx.xx"}
SOFT = {"K": "x.........x.....", "X": "....x.......x...", "s": "x.xxx.xxx.xxx.xx"}
FILL = {"K": "x..x......x.....", "S": "....X..gxgxgXXqX", "H": "xxxxxxx"}; STOP = {"K": "x..x..x.........", "S": "....X..X"}
VC, CC, BC = "D9 | D9 | D9 | D9 | D9 | D9 | D9 | Em7 D9", "D9 | D9 | G9 | D9 | D9 | D9 | A7#9 | D9", "G9 | G9 | G9 | G9 | Bb9 | Bb9 | A9 | A7#9"
V1 = """D5:.5 D5:.5 r:.5 A4:.25 C5:.25 A4:.5 D5:.5 r:1 | r:1 A4:.5 C5:.5 A4:.25 F#4:.25 D4:.5 r:1 | r:.5 D5:.25 D5:.25 F#5:.5 E5:.25 D5:.25 C5:.5 A4:.5 r:1 | r:1 C5:.25 D5:.5 C5:.25 A4:.5 D4:.5 r:1 |
 E5:.25 E5:.5 C5:.25 D5:.5 E5:.25 D5:.25 r:2 | E5:.25 E5:.5 C5:.25 A4:.5 D5:.5 r:2 | r:.5 D5:.25 F#5:.25 A5:.5 F#5:.5 E5:.5 D5:.5 r:1 | r:.5 B4:.25 D5:.25 E5:.5 D5:.5 D5:1 r:1"""
V2 = """r:.5 F#5:.5 F#5:.25 E5:.25 D5:.5 C5:.25 A4:.25 r:1.5 | r:.5 F#5:.5 F#5:.25 E5:.25 D5:.5 A5:.5 r:1.5 | r:1 D5:.25 D5:.5 C5:.25 D5:.5 A4:.5 r:1 | A4:.5 C5:.25 A4:.25 F#4:.5 D4:.5 r:2 |
 r:.5 D5:.25 D5:.5 E5:.25 F#5:.5 A5:.5 F#5:.5 r:1 | r:1 E5:.25 E5:.5 C5:.25 D5:1 r:1 | D5:.25 D5:.25 F#5:.5 F#5:.25 D5:.25 E5:.25 D5:.25 C5:.5 r:1.5 | r:1 B4:.5 D5:.25 D5:.75 D5:.5 r:1"""
V3 = """r:1 A4:.25 A4:.25 D5:.5 C5:.25 A4:.25 C5:.5 A4:.5 r:.5 | r:.5 F#4:.25 A4:.25 A4:.5 C5:.25 A4:.25 D5:1 r:1 | r:.5 F#5:.5 E5:.25 D5:.25 r:.25 C5:.25 D5:.5 A4:.5 r:1 | D5:.25 D5:.25 r:.5 C5:.5 A4:.5 D5:1 r:1 |
 r:.5 D5:.25 F#5:.75 D5:.25 E5:.25 A5:.5 r:1.5 | r:.5 E5:.25 E5:.75 C5:.25 A4:.25 D5:.5 r:1.5 | D5:.25 D5:.25 r:.5 F#5:.5 D5:.25 E5:.25 A5:.5 F#5:.5 r:1 | r:1 B4:.25 E5:.75 r:.25 D5:.25 C5:.5 D5:1"""
C1 = """D5:.5 F#5:.5 D5:.5 A5:1 r:1.5 | F#5:.5 A5:.5 F#5:.5 C6:1 r:1.5 | B5:.25 A5:.25 G5:.25 F5:.25 D5:.5 F5:.25 G5:.25 G5:.25 F5:.25 D5:.5 r:1 | r:.5 F#5:.5 E5:.5 D5:.25 C5:.25 D5:1 r:1 |
 D5:.5 F#5:.5 D5:.5 A5:1 r:1.5 | F#5:.5 A5:.5 F#5:.5 C6:1 r:1.5 | C#6:.25 A5:.25 G5:.25 E5:.25 G5:.25 A5:.5 G5:.25 E5:.25 C#5:.25 E5:.25 G5:.25 A5:1 | r:1 F#5:.5 D5:.5 r:2"""
C2 = """r:.5 A5:.5 F#5:.25 D5:.25 A5:1 r:1.5 | r:.5 C6:.5 A5:.25 F#5:.25 C6:1 r:1.5 | D6:.25 B5:.25 A5:.25 G5:.25 B5:.5 G5:.25 A5:.25 B5:.25 A5:.25 G5:.5 r:1 | A5:.5 A5:.5 F#5:.5 E5:.25 D5:.25 F#5:1 r:1 |
 r:.5 D6:.5 C6:.25 A5:.25 D6:1 r:1.5 | r:.5 C6:.5 A5:.25 E5:.25 F#5:1 r:1.5 | E5:.25 G5:.25 A5:.25 C#6:.25 A5:.25 C#6:.5 A5:.25 G5:.25 A5:.25 G5:.25 E5:.25 C#5:1 | r:1 A5:.5 D6:.5 r:2"""
BR = """r:.5 D5:.25 D5:.25 F5:.5 D5:.5 G5:1 r:1 | r:.5 D5:.25 D5:.25 B4:.5 D5:.5 G4:1 r:1 | r:.5 F5:.25 G5:.25 B5:.5 A5:.25 G5:.25 F5:1 r:1 | r:.5 D5:.25 F5:.25 G5:.5 F5:.5 D5:1 r:1 |
 F5:.25 F5:.25 Ab5:.5 F5:.25 D5:.25 F5:.5 Bb5:.5 F5:.5 r:1 | F5:.25 F5:.25 Ab5:.5 F5:.25 D5:.25 Bb4:1 r:1.5 | r:.5 E5:.25 G5:.5 E5:.25 G5:.5 A5:.5 C#6:.5 r:1 | r:.5 A5:.25 G5:.25 E5:.5 G5:.5 A5:1 r:1"""
SX = """r:.5 A5:.25 C6:.25 D6:1 C6:.25 A5:.25 F5:.25 D5:.25 A5:1 | r:1 D5:.25 F5:.25 G5:.25 A5:.25 C6:.5 A5:.5 r:1 | A5:.25' A5:.25' r:.25 A5:.25' C6:.25 A5:.25 G5:.25 E5:.25 D5:1 r:1 | r:.5 F#5:.5 A5:.25 F#5:.25 E5:.25 D5:.25 C5:.5 A4:.5 D5:1 |
 D6:.75 C6:.25 D6:.75 C6:.25 A5:.5 F#5:.5 r:1 | C6:.25 A5:.25 G5:.25 F#5:.25 A5:.25 G5:.25 F#5:.25 E5:.25 D5:.5 r:1.5 | r:.25 A5:.25 C6:.25 D6:.25 E6:1 D6:.25 C6:.25 A5:.5 F#5:1 | E5:.5 G5:.5 B5:.5 G5:.5 A5:1 D5:1"""
A1 = "r:2.5 A4:.25 C5:.5 A4:.25 D5:.5 | r:2.5 A4:.25 C5:.5 A4:.25 D5:.5 | r:4 | r:3.25 C5:.25' D5:.5' | r:2.5 C5:.25 D5:.5 C5:.25 A4:.5 | r:2.5 C5:.25 D5:.5 C5:.25 F#5:.5 | r:4 | r:2 F#4:.25' r:.25 F#4:.25' r:.25 A4:1"
H1 = "r:3.5 C5:.25' D5:.25' | r:4 | r:3 F#5:.25' r:.25 E5:.5' | r:4 | r:2.5 A5:.25' r:.25 F#5:1 | r:2.5 A5:.25' r:.25 E5:1 | r:4 | r:3 E5:.25' F#5:.25' A5:.5'"
H2 = "D5:.25' r:3.75 | r:3.5 A5:.25' r:.25 | r:3 E5:.25' E5:.25' F#5:.5' | r:2.5 F#5:1.5 | D5:.25' r:3.75 | r:3 C5:.25' D5:.25' F#5:.5' | r:3.25 A5:.25' r:.5 | E5:.25' G5:.25' r:3.5"
HC = "D5:.25' r:2.25 F#5:.25' A5:.5' F#5:.25' A5:.5' | D5:.25' r:2.25 F#5:.25' A5:.5' F#5:.25' C6:.5' | G5:.25' r:2.75 B5:.5' D6:.5' | r:3 A5:.25' A5:.25' F#5:.5' | A5:.25' r:2.25 A5:.25' C6:.5' A5:.25' D6:.5' | A5:.25' r:2.25 A5:.25' C6:.5' A5:.25' E5:.5' | C#5:3.5 r:.5 | D5:.25' r:2.75 A5:.25' C6:.25' D6:.5'"
HB = "r:3 G5:.5' F5:.5' | r:3 F5:.5' G5:.5' | r:3 B5:.5' A5:.5' | r:3.5 D5:.5' | Bb5:.25' r:2.75 Ab5:.5' Bb5:.5' | r:2.5 D5:.25' F5:.25' Ab5:1 | A5:.25' r:2.75 G5:.5' A5:.5' | G5:4"
s = Song("Who's Got the Broom", 112, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Band Shouts", 53, pan=.35, mix=-5), "g1": track("Scratch Guitar", 28, pan=-.5, mix=-6), "g2": track("Clean Riff Guitar", 27, pan=.5, mix=-7), "br": track("Horns", 61, pan=-.15, mix=-2), "sx": track("Saxophone", 66, pan=.15, mix=0),
    "or": track("Organ", 16, pan=.3, mix=-11), "bs": track("Bass", 33, mix=3), "dr": kit("Motown Revisited Kit", 2, gm=8)}, swing=.12, seed=1933, by="In the spirit of James Brown")
S1, S2, SB = [("g1", "..u..uu...u.uu.." "..u..u.u..u.uu.u", 5)], [("g1", "u.u..uu.u.u.uu.u" "..u.uu.u..u.uuuu", 5)], [("g1", "..uu..u...uu..u." "..uu..u.u.uu.uu.", 7)]
R1 = [("g2", ". 3 . 2 . 4 3 . || . 3 . 1 . 2 . 4 || . 3 . 2 . 4 3 . || 2 . 3 . 4 . 3 2", 5)]
B1 = "0:2:R! 3:1:R 6:1:7 7:2:O 10:2:R 13:1:5 14:2:7 || 0:3:R! 6:2:R 9:1:5 10:1:6 11:2:7 14:1:O || 0:2:R! 3:1:R 6:1:7 7:2:O 10:2:R 12:1:3 13:3:5 || 0:3:R! 5:1:R 6:2:5 9:2:7 12:1:5 13:1:7 14:2:A"
B2 = "0:1:R! 2:1:R 3:2:O 6:1:7 7:2:5 10:2:R 13:1:R 14:2:5 || 0:2:R! 3:1:3 4:2:5 7:1:7 8:2:O 11:1:7 12:2:5 14:2:A || 0:1:R! 2:1:R 3:2:O 6:1:7 7:2:5 10:2:3 12:2:5 14:2:7 || 0:2:R! 3:1:R 6:2:7 8:1:O 10:1:7 11:1:5 12:2:3 14:2:A"
BQ = "0:3:R! 7:1:7 8:1:O 14:2:5 || 0:3:R! 6:1:5 7:1:7 10:4:R || 0:3:R! 7:1:7 8:1:O 11:1:3 14:2:5 || 0:2:R! 10:1:5 11:1:7 14:2:A"
s.sec("Count it off", "D9 | D9 | Em7 D9 | A7#9", drums=D1, fill=STOP, bass=B1, strum=S1, lead=("br", "D5:.25' r:.5 D5:.25' r:1 F#5:.25' A5:.25' C6:.5' r:1 | r:2.5 A5:.25' r:.25 F#5:1 | G5:.5' E5:.5' r:1 F#5:.25' F#5:.25' A5:.5' r:1 | C#5:.25' r:.5 G5:.25' A5:.5' r:2.5", 0, 96), vel=.96, crash=True)
s.sec("Verse 1", VC, drums=D1, bass=B1, strum=S1, pick=R1, lead=[("br", H1, 0, 80, False), ("ld", V1)], vel=.88, words="""Boss man gave me a broom
Said, start by the door
I said, man, that's a ballroom
He said, that's a floor
I swept up the tickets
I swept up the gum
I found me a trumpet
And I learned me some""")
HOOK = "Who's got the broom? (He's got the broom)\nWho's got the broom? (He's got the broom)\nPush it to the left and pull it on back\nDon't step where it's wet\nWho's got the room? (He's got the room)\nWho's got the room? (He's got the room)\nIf the man's got the broom, then the man's got the room\nSweep it"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B2, strum=S2, lead=[("bv", A1, 0, 90, False), ("br", HC, 0, 88, False), ("ld", C1)], hold=[("or", 3, 57, 76, 56)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B2, strum=S1, pick=R1, lead=[("br", H2, 0, 82, False), ("ld", V2)], vel=.92, words="""Ten years in the corner
Ten years on the stage
The man in the office
Got shaky with age
He sold me the building
The sign and the chairs
I said, what about the broom, sir?
He said, it's still there""")
s.sec("Bridge", BC, drums=DB, fill=STOP, bass=B1, strum=SB, lead=[("br", HB, 0, 84, False), ("ld", BR)], hold=[("or", 4, 57, 76, 66)], vel=1.0, crash=True, words="""Now the lights are mine
And the door is mine
And the leak in the roof
And the parking sign
And the bill from the gas man
And the bell and the bar
And I know every corner
Where the quarters are""")
s.sec("Just the broom", "D9 | D9 | D9 | D9 | D9 | D9 | D9 | A7#9", drums=BARE, fill=FILL, bass=BQ, lead=[("g2", "r:4 | r:2.5 A4:.25' C5:.25' D5:1 | r:4 | r:2.5 C5:.25' A4:.25' F#4:1 | D5:.25' r:.5 C5:.25' A4:.5' r:2.5 | r:2.5 A4:.25' C5:.25' E5:1 | F#5:.25' r:.5 E5:.25' D5:.5' r:2.5 | r:1 C#5:.25' E5:.25' G5:.5' A5:2", 0, 76, False)], vel=.8, words="(spoken) Hear that? That's the broom\nLeave the light on. Let the man work")
s.sec("Saxophone", VC, drums=D2, fill=FILL, bass=B2, strum=S2, lead=[("br", H1, 0, 80, False), ("sx", SX, 0, 98)], hold=[("or", 3, 57, 76, 58)], vel=1.02, crash=True)
s.sec("Verse 3", VC, drums=SOFT, fill=STOP, bass=BQ, pick=R1, lead=("ld", V3), vel=.82, words="""There's a boy by the stage door
At a quarter past nine
Said, mister, you hiring?
I said, get in line
I gave him the broom, man
I showed him the door
I said, son, that's a ballroom
He said, that's a floor""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=B2, strum=S2, lead=[("bv", A1, 0, 94, False), ("br", HC, 0, 92, False), ("ld", C2)], hold=[("or", 3, 57, 76, 64)], vel=1.05, crash=True, words=HOOK)
s.sec("Chorus 3", CC.replace("A7#9 | D9", "A7#9 | Em7 D9"), drums=D2, fill=FILL, bass=B1, strum=S2, pick=R1, lead=[("bv", A1.replace("r:2 F#4:.25' r:.25 F#4:.25' r:.25 A4:1", "r:2 A4:.25' r:.25 A4:.25' r:.25 D5:1"), 0, 98, False), ("sx", "r:4 | r:4 | r:3 D5:.25 F5:.25 G5:.5 | r:2 A5:.5 F#5:.5 D5:1 | r:4 | r:4 | r:4 | r:2.5 A5:.25 C6:.25 D6:1", 0, 86, False), ("br", HC, 0, 94, False), ("ld", C1.replace("r:1 F#5:.5 D5:.5 r:2", "r:1 G5:.5 E5:.5 r:2"))], hold=[("or", 3, 57, 76, 68)], vel=1.1, crash=True, words=HOOK)
s.sec("Lock up", "D9 | D9 | G9 | A7#9", drums=D1, fill=STOP, bass=B2, strum=S1, lead=("br", "r:.5 D5:.25' r:.25 F#5:.25' r:.25 A5:.5' r:2 | r:.5 D5:.25' r:.25 F#5:.25' r:.25 C6:.5' r:2 | r:.5 G5:.25' r:.25 B5:.25' r:.25 D6:1 r:1.5 | C#5:.5' E5:.5' G5:.5' A5:.5' r:2", 0, 100, False), vel=1.0)
s.end("D9", ("g1", "or"), 4)
s.own_drums = True; s.drums_over = 1; s.space = .6; s.ride = {"Just the broom": -1, "Chorus 3": 1}
s.feel = "funk"; s.tag = "singing, shouted funk, gritty, commanding, tight"; s.wet = .08
