from band import Song, track, kit
# Two kids with walkie-talkies the summer one of them broke a leg, and one of them, grown up, putting a battery in. It starts with a piano and somebody hitting a floor tom, and by the end there are nine people in the room.
D0 = {"K": "x...x...x...x...", "T": "....x.......x..."}
D1 = {"K": "x...x...x...x..." "x.x.x...x...x...", "S": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x...x...x...x..." "x...x...x..xx..." "x...x...x...x..." "x.x.x...x...x.x.", "S": "....X.......X..." "....X.......X..x" "....X.......X..." "....X..x....X.x.", "T": "x.x.x.x.x.x.x.x.", "O": "..x...x...x...x.", "3": "................" "..........x....." "................" "......x...x....."}
D3 = {**D2, "C": "x..............." "................" "x..............." "................", "S": "....X..x....X..." "....X..x....X.xx" "....X..x....X..." "....X.x.x.x.XXXX"}
DOWN = {"3": "x.......x......." "x.......x.x.....", "s": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x...x...x...x...", "S": "x..xX.x.xx.xXXXX", "3": "........x...x..."}
BUILD = {"K": "................" * 4 + "x...x...x...x..." * 4, "3": "................" * 2 + "x.......x......." * 2 + "x...x...x...x..." * 2 + "x.x.x.x.x.x.x.x." * 2, "S": "................" * 6 + "....x.......x..." + "x.x.x.x.xxxxXXXX"}
VC, CC, BC = "D | D | Bm | Bm | G | G | A | A", "G | D | A | Bm | G | D | Em7 | A", "Bm | Bm | G | G | Em7 | Em7 | A | A"
V1 = """r:.5 F#4:.5 A4:1 F#4:.5 A4:.5 A4:.5 F#4:.5 | A4:2 r:2 | r:.5 F#4:.5 B4:1 B4:.5 C#5:.5 D5:.5 B4:.5 | F#4:2 r:2 | r:.5 B4:.5 B4:.5 D5:.5 D5:1 D5:.5 B4:.5 | B4:.5 D5:.5 G4:1 r:2 | r:.5 C#5:.5 E5:.5 E5:.5 C#5:.5 B4:.5 A4:1 | A4:2 r:2"""
V2 = """r:.5 A4:.5 D5:1 D5:.5 C#5:.5 A4:.5 F#4:.5 | A4:1 F#4:1 r:2 | r:.5 B4:.5 D5:1 D5:.5 C#5:.5 B4:.5 A4:.5 | B4:2 r:2 | r:.5 D5:.5 D5:.5 B4:.5 D5:.5 E5:.5 D5:.5 B4:.5 | G4:.5 B4:1.5 r:2 | r:.5 A4:.5 C#5:.5 C#5:.5 E5:.5 D5:.5 C#5:1 | E5:2 r:2"""
V3 = """r:.5 D5:.5 F#5:1 D5:.5 E5:.5 D5:.5 A4:.5 | D5:.5 A4:1.5 r:2 | r:.5 F#4:.5 B4:1 r:.5 B4:.5 D5:.5 C#5:.5 | B4:.5 F#4:1.5 r:2 | r:.5 D5:.5 G5:.5 F#5:.5 D5:.5 B4:.5 D5:.5 E5:.5 | D5:1 B4:1 r:2 | r:.5 C#5:.5 C#5:1 r:.5 E5:.5 E5:.5 D5:.5 | C#5:.5 E5:1.5 r:2"""
V4 = """r:.5 A4:.5 F#4:1 A4:.5 A4:.5 B4:.5?""".replace(" B4:.5?", " D5:.5 A4:.5") + """ | F#4:.5 A4:1.5 r:2 | r:.5 F#4:.5 B4:1 B4:.5 A4:.5 F#4:1 | D4:2 r:2 | r:.5 G4:.5 B4:.5 D5:.5 D5:1 B4:.5 D5:.5 | G5:.5 D5:.5 B4:1 r:2 | r:.5 C#5:.5 C#5:.5 E5:.5 A5:.5 E5:.5 C#5:1 | E5:3 r:1"""
H = "r:.5 D5:.5 G5:1 D5:.5 E5:.5 D5:1 | F#5:3 r:1 | r:.5 E5:.5 A5:1 E5:2 | r:.5 D5:.5 F#5:1 B4:2"
C1 = H + " | r:1 D5:.5 D5:.5 G5:.5 D5:.5 G5:.5 E5:.5 | F#5:3 r:1 | r:.5 E5:.5 E5:.5 G5:.5 E5:.5 D5:.5 B4:1 | C#5:3 r:1"
C2 = H + " | r:1 G5:.5 G5:.5 B5:.5 G5:.5 B5:.5 A5:.5 | A5:3 r:1 | r:.5 G5:.5 G5:.5 B5:.5 G5:.5 E5:.5 D5:1 | E5:3 r:1"
C3 = "r:.5 G5:.5 B5:1 G5:.5 A5:.5 B5:1 | D6:3 r:1 | r:.5 A5:.5 C#6:1 A5:2 | r:.5 F#5:.5 B5:1 D5:2 | r:1 D5:.5 G5:.5 B5:.5 A5:.5 G5:.5 E5:.5 | F#5:3 r:1 | r:.5 G5:.5 B5:.5 G5:.5 E5:.5 G5:.5 E5:1 | A5:3 r:1"
BR = """r:.5 F#4:.5 B4:1 B4:.5 A4:.5 B4:.5 C#5:.5 | D5:.5 B4:1.5 r:2 | r:.5 B4:.5 G4:.5 B4:.5 D5:.5 B4:.5 G4:1 | B4:2 r:2 | r:.5 G4:.5 B4:.5 G4:.5 E4:1 G4:1 | B4:1 E4:1 r:2 | r:.5 A4:.5 C#5:.5 A4:.5 E4:1 A4:1 | C#5:1 A4:2 r:1"""
PN = """D4:.5 A4:.5 D4:.5 A4:.5 F#4:.5 A4:.5 D5:1 | D4:.5 A4:.5 D4:.5 B4:.5 A4:.5 F#4:.5 E4:1 | D4:.5 F#4:.5 B3:.5 F#4:.5 D4:.5 F#4:.5 B4:1 | D4:.5 B4:.5 D4:.5 A4:.5 F#4:.5 D4:.5 C#4:1 | D4:.5 G4:.5 B3:.5 G4:.5 D4:.5 G4:.5 B4:1 | D4:.5 B4:.5 D4:.5 A4:.5 G4:.5 D4:.5 B3:1 | E4:.5 A4:.5 C#4:.5 A4:.5 E4:.5 A4:.5 C#5:1 | E4:.5 C#5:.5 E4:.5 B4:.5 A4:.5 E4:.5 G4:1"""
FD = """/D5:1 A5:1.5 F#5:.5 D5:1 | /F#5:2 D5:1 A4:1 | /B5:1 A5:.5 F#5:.5 D5:1 F#5:1 | /B5:3 r:1 | /G5:1 B5:1.5 A5:.5 G5:1 | /D6:2 B5:1 G5:1 | /A5:1 C#6:.5 B5:.5 A5:1 E5:1 | /E5:3 r:1"""
FD2 = "r:4 | r:2 D5:.5 F#5:.5 A5:1 | r:4 | r:2 F#5:.5 D5:.5 B4:1 | r:4 | r:2 G5:.5 B5:.5 D6:1 | r:4 | r:2 C#6:.5 A5:.5 E5:1"
VL = "D5:4 | A4:2 D5:2 | C#5:4 | D5:2 F#5:2 | G5:4 | F#5:2 D5:2 | E5:2 G5:2 | E5:3.5 r:.5"; VL2 = "B5:3 G5:1 | A5:4 | A5:2 C#6:2 | B5:4 | D6:3 B5:1 | A5:2 F#5:2 | G5:2 B5:2 | A5:3.5 r:.5"
HN = "r:2 G4:1 B4:1 | A4:3 r:1 | r:2 A4:1 C#5:1 | B4:3 r:1 | r:2 B4:1 D5:1 | D5:3 r:1 | r:2 G4:1 B4:1 | C#5:3 r:1"
s = Song("Say Over When You're Done", 124, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Everyone", 53, pan=.2, mix=-4), "pn": track("Upright Piano", 1, pan=-.2, mix=-4), "g1": track("Loud Guitar", 29, pan=-.55, mix=-5), "ac": track("Acoustic Guitar", 25, pan=.5, mix=-7), "fd": track("Fiddle", 40, pan=.35, mix=-4), "vl": track("Strings", 48, pan=-.3, mix=-6), "hn": track("Horn", 60, pan=.1, mix=-8), "or": track("Church Organ", 18, pan=.1, mix=-13),
    "bs": track("Bass", 33, mix=2), "dr": kit("Garage Kit", 1, gm=8)}, swing=.02, seed=2004, by="In the spirit of Arcade Fire")
B1 = "0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:5 || 0:2:R 2:2:R 4:2:R 6:2:R 8:2:5 10:2:5 12:2:3 14:2:A"
B2 = "0:2:R! 2:2:O 4:2:R 6:2:O 8:2:R 10:2:O 12:2:5 14:2:O || 0:2:R! 2:2:R 4:2:5 6:2:5 8:2:O 10:2:O 12:2:3 14:2:A || 0:2:R! 2:2:O 4:2:5 6:2:O 8:2:R 10:2:O 12:2:3 14:2:5 || 0:2:R! 2:2:R 4:2:3 6:2:3 8:2:5 10:2:5 12:2:6 14:2:A"
AC = [("ac", "D.DuD.DuD.DuD.Du" "D.DuD.DuD.DuDuDu")]; G2 = AC + [("g1", "D.D.D.D.D.D.D.D." "D.D.D.D.D.D.DuDu")]
P8 = [("pn", "x.x.x.x.x.x.x.x.", 3, 60, 77, 1)]
s.sec("Testing, testing", VC, drums=D0, fill=FILL, lead=("pn", PN, 0, 80, False), vel=.82)
s.sec("Verse 1", VC, drums=D0, bass=B1, lead=[("pn", PN.replace("F#4:.5 A4:.5 D5:1", "A4:.5 F#4:.5 D4:1").replace("D4:.5 G4:.5 B4:1", "B4:.5 G4:.5 D5:1"), 0, 56, False), ("ld", V1)], vel=.83, words="""We had the walkie-talkies
The summer you broke your leg
You were two doors down at the window
Your cast as white as an egg""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B1, strum=AC, lead=[("fd", FD2, 0, 54, False), ("ld", V2)], vel=.88, words="""You told me there were wolves on Maple
And lights on the baseball field
You told me that your dad had gone out
And I knew that part was real""")
HOOK = "Say over when you're done\nSay over, say over\nI can hear you, number one\nI'm still under the covers"
CH = dict(fill=FILL, bass=B2, strum=G2, comp=P8, crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=D2, lead=[("vl", VL, 0, 72, False), ("ld", C1)], harm=("bv", 88), vel=1.0, **CH)
s.sec("September", BC, drums=DOWN, fill=FILL, bass="0:15:R", hold=[("or", 3, 55, 72, 66)], comp=[("pn", "x.......x.......", 3, 57, 74)], lead=("ld", BR), vel=.75, words="""They took your cast off in the fall
And you ran right past my door
And nobody said over
And nobody said over""")
s.sec("Verse 3", VC, drums=D1, fill=FILL, bass=B1, strum=AC, lead=[("pn", PN.replace("D4:.5 A4:.5 D4:.5 A4:.5", "F#4:.5 A4:.5 D4:.5 A4:.5").replace("E4:.5 A4:.5 C#4:.5 A4:.5", "C#4:.5 A4:.5 E4:.5 A4:.5"), 0, 58, False), ("ld", V3)], vel=.89, words="""I found mine in my mother's basement
I bought it a battery
I stood in the road in my work shoes
And I said, it's only me""")
s.sec("Chorus 2", CC, drums=D2, lead=[("vl", VL2, 0, 74, False), ("hn", HN, 0, 66, False), ("ld", C2)], harm=("bv", 90), vel=1.04, **CH)
s.sec("Fiddle", VC, drums=D3, fill=FILL, bass=B2, strum=G2, comp=P8, lead=[("vl", "F#5:4 | A5:4 | D5:4 | F#5:4 | B4:4 | G5:4 | C#5:4 | E5:3.5 r:.5", 0, 66, False), ("fd", FD, 0, 94, False)], vel=1.02, crash=True)
s.sec("Verse 4", VC, drums=BUILD, hold=[("or", 3, 55, 72, 70)], lead=[("vl", "r:4 | r:4 | r:4 | r:4 | G4:4 | B4:4 | C#5:4 | E5:4", 0, 64, False), ("ld", V4)], vel=.76, words="""It hissed like snow along the driveway
I nearly let it drop
And a kid said, who is this, mister
You say over when you stop""")
s.sec("Chorus 3", CC, 2, drums=D3, hold=[("or", 4, 55, 76, 70)], lead=[("vl", VL + " | " + VL2, 0, 84, False), ("hn", HN + " | " + HN.replace("G4:1 B4:1", "B4:1 D5:1"), 0, 76, False), ("fd", " | ".join(["r:4"] * 8) + " | " + FD2.replace("D5:.5 F#5:.5 A5:1", "A5:.5 F#5:.5 D5:1"), 0, 74, False), ("ld", C1 + " | " + C3)], harm=("bv", 100), vel=1.1, **{**CH, "words": HOOK + "\n" + HOOK.replace("I'm still under the covers", "I'm out here in the road, over")})
s.sec("Two doors down", "D | D | Bm | G", drums=D0, lead=("pn", "D4:.5 A4:.5 D4:.5 A4:.5 F#4:.5 D4:.5 A4:1 | D4:.5 A4:.5 D5:.5 A4:.5 F#4:2 | D4:.5 F#4:.5 B4:.5 F#4:.5 D4:2 | D4:.5 G4:.5 B3:1 r:2", 0, 66, False), vel=.72, words="(spoken) Over")
s.end("D", ("ac", "pn"), 6)
s.own_drums = True; s.drums_over = -1; s.space = 1.0; s.ride = {"September": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, urgent, cracking, big group chorus, indie rock"; s.wet = .16
