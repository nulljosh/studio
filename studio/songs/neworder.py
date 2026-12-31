from band import Song, track, kit
# He rings his own flat to hear the answering machine. It still says we. A machine plays the low bass, a person plays the high one, and the drums never get tired.
K4 = "x...x...x...x..."
D0 = {"K": K4 + "x...x...x...x.x.", "H": "..x...x...x...x."}
D1 = {"K": "x...x...x...x..." "x...x...x...x.x.", "S": "....x.......x...", "H": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.xxxxxx"}
D2 = {"K": "x...x...x...x..." "x...x...x..xx...", "S": "....X.......X..." "....X.......X..x", "O": "..x...x...x...x.", "H": "x.xxx.xxx.xxx.xx", "L": "....x.......x..." "....x.......x.xx"}
D3 = {**D2, "T": "x.xxx.xxx.xxx.xx", "K": "x...x...x...x.x." "x...x...x..xx..." "x...x...x...x.x." "x...x.x.x...xx..", "C": "x..............." "................" "................" "................"}
BUILD = {"K": "x..............." "x..............." "x.......x......." "x.......x......." "x...x...x...x..." "x...x...x...x..." "x.x.x.x.x.x.x.x." "xxxxxxxxxxxxxxxx", "L": "................" "............x..." "................" "............x.x." "....x.......x..." "....x.......x.x." "....x...x...x.x." "x.x.x.x.x.x.xxxx", "H": "..x...x...x...x."}
FILL = {"K": "x...x...x...x...", "S": "....X..xx.x.XxXX", "2": "......xx........", "3": "..........xx...."}
STOP = {"K": "x...x...x.......", "L": "....X.......X.X."}
VC, CC, IC = "C | D | Em7 | Bm7 | C | D | G | G", "G | D | Am7 | C | G | Bm7 | C | D", "Em7 | C | G | D | Em7 | C | Am7 | D"
V1 = """r:.5 G4:.5 C5:.5 C5:.5 E5:.5 D5:.5 C5:1 | A4:1.5 r:2.5 | r:.5 G4:.5 B4:1 B4:.5 A4:.5 G4:1 | F#4:2 r:2 | r:.5 C5:.5 E5:.5 D5:.5 E5:.5 D5:.5 C5:1 | A4:1.5 r:2.5 | r:.5 B4:.5 D5:.5 D5:.5 B4:.5 A4:.5 B4:.5 A4:.5 | G4:2 r:2"""
V2 = """r:.5 E5:.5 E5:.5 D5:.5 C5:.5 D5:.5 E5:1 | D5:1.5 r:2.5 | r:.5 B4:.5 E5:1 D5:.5 B4:.5 G4:1 | B4:2 r:2 | r:.5 G4:.5 C5:.5 E5:.5 G5:.5 E5:.5 C5:1 | D5:.5 A4:1.5 r:2 | r:.5 G4:.5 B4:.5 D5:.5 D5:.5 E5:.5 D5:1 | B4:2 r:2"""
V3 = """r:.5 G4:.5 G4:.5 C5:.5 C5:1 D5:.5 E5:.5 | F#5:.5 D5:.5 A4:1 r:2 | r:.5 E5:.5 G5:.5 E5:.5 D5:.5 B4:.5 D5:1 | B4:2 r:2 | r:.5 E5:.5 E5:.5 G5:.5 E5:1 D5:.5 C5:.5 | A4:.5 D5:.5 F#5:1 r:2 | r:.5 D5:.5 D5:.5 G5:.5 D5:.5 B4:.5 A4:.5 B4:.5 | D5:2 r:2"""
V4 = """r:.5 C5:.5 C5:.5 D5:.5 E5:1 C5:.5 G4:.5 | A4:.5 D5:.5 A4:1 r:2 | r:.5 B4:.5 E5:1 r:.5 E5:.5 G5:.5 E5:.5 | F#5:1 D5:1 r:2 | r:.5 E5:.5 G5:.5 E5:.5 C5:.5 D5:.5 E5:1 | D5:.5 A4:1.5 r:2 | r:.5 B4:.5 G4:.5 A4:.5 B4:1 r:.5 D5:.5 | G4:2.5 r:1.5"""
H = "D5:1.5 B4:.5 D5:1 G5:1 | F#5:2 r:2 | r:.5 E5:.5 E5:.5 D5:.5 E5:.5 D5:.5 C5:.5 D5:.5 | E5:3 r:1"
C1 = H + " | D5:1.5 B4:.5 G5:1 B5:1 | A5:2 r:2 | G5:1 E5:1 r:.5 C5:.5 D5:.5 E5:.5 | D5:3 r:1"
C2 = H + " | B5:1.5 G5:.5 D5:1 G5:1 | F#5:2 r:2 | E5:1 G5:1 r:.5 E5:.5 G5:.5 E5:.5 | A5:3 r:1"
C3 = "B5:1.5 G5:.5 B5:1 D6:1 | A5:2 r:2 | r:.5 G5:.5 A5:.5 G5:.5 E5:.5 G5:.5 A5:.5 G5:.5 | E5:3 r:1 | G5:1.5 D5:.5 G5:1 B5:1 | D6:2 r:2 | C6:1 G5:1 r:.5 E5:.5 G5:.5 A5:.5 | F#5:3 r:1"
HB = """E4:.5 E4:.5 G4:.5 E4:.5 C5:1 B4:.5 G4:.5 | A4:.5 A4:.5 F#4:.5 A4:.5 D4:1.5 E4:.5 | G4:.5 G4:.5 E4:.5 G4:.5 B4:1 D5:1 | B4:.5 A4:.5 F#4:.5 D4:.5 F#4:2 | C5:.5 B4:.5 G4:.5 E4:.5 G4:1 C5:1 | D5:1 A4:.5 F#4:.5 A4:1 D4:1 | B4:.5 G4:.5 D4:.5 G4:.5 B4:1 A4:.5 G4:.5 | D4:.5 E4:.5 G4:3"""
HC = """D4:.5 G4:.5 B4:.5 G4:.5 D5:1 B4:1 | A4:.5 A4:.5 F#4:.5 D4:.5 A4:2 | C5:.5 A4:.5 E4:.5 A4:.5 C5:1 B4:.5 A4:.5 | G4:.5 E4:.5 C4:.5 E4:.5 G4:2 | B4:.5 D5:.5 G4:.5 B4:.5 D5:1 G4:1 | F#4:.5 A4:.5 B4:.5 A4:.5 D5:2 | E4:.5 G4:.5 C5:.5 G4:.5 E5:1 C5:1 | D5:.5 C5:.5 A4:.5 F#4:.5 D4:2"""
HI = """B4:1 E4:.5 G4:.5 B4:.5 D5:.5 B4:1 | G4:.5 E4:.5 C4:.5 E4:.5 G4:1 C5:1 | D5:1.5 B4:.5 G4:.5 A4:.5 B4:1 | A4:.5 F#4:.5 D4:.5 F#4:.5 A4:2 | E5:1 D5:.5 B4:.5 G4:.5 B4:.5 E4:1 | E4:.5 G4:.5 C5:.5 D5:.5 E5:1 C5:1 | A4:.5 C5:.5 E5:.5 C5:.5 A4:1 E4:1 | F#4:.5 A4:.5 D5:.5 A4:.5 F#4:2"""
SY = "G5:3 E5:1 | F#5:4 | G5:3 B5:1 | D5:4 | E5:3 G5:1 | A5:4 | B5:2 A5:1 G5:1 | D5:3.5 r:.5"
SY2 = "B4:4 | A4:4 | C5:4 | G4:3 A4:1 | B4:4 | D5:4 | E5:4 | D5:3.5 r:.5"
NT = {"C": "C5 E5 G5 C6 D5", "D": "D5 F#5 A5 D6 E5", "Em7": "E5 G5 B5 D6 F#5", "Bm7": "D5 F#5 A5 B5 E5", "G": "D5 G5 B5 D6 A5", "Am7": "C5 E5 G5 A5 B5"}
def seq(chords, shapes, d=.25):
    """the machine: reads each chord in its own order, '-' is a rest"""
    out = []
    for i, c in enumerate(chords.split(" | ")):
        n = NT[c].split(); out.append(" ".join(f"r:{d}" if k == "-" else f"{n[int(k)]}:{d}'" for k in shapes[i % len(shapes)]))
    return " | ".join(out)
SA = ["0-1-2-1-0-1-3-2-", "2-10-2-1-3-2-10-", "0-2-1-3-2-1-0-1-", "3-2-10-2-1-2-0--", "1-0-2-0-3-0-2-1-", "0-12-3-2-1-0-2--"]; SB = ["0120-1203-2102-1", "01-23-21-01-2321", "2-1020-3-2101-20", "10-203-12-0213-2", "3210-210-3201-20", "0-31-2-10-32-101", "12-012-30-21-023"]
s = Song("We're Not Home", 124, {
    "ld": track("The Tune", 54, mix=0), "hb": track("High Bass", 33, pan=.1, mix=1), "g1": track("Clean Guitar", 27, pan=-.5, mix=-6), "sq": track("Sequencer", 81, pan=.4, mix=-14), "sy": track("Synth Strings", 50, pan=-.15, mix=-5), "ch": track("Choir Machine", 52, pan=.2, mix=-10),
    "bs": track("Sequenced Bass", 38, mix=1), "dr": kit("Roots Kit", -4, gm=25)}, swing=0, seed=1983, by="In the spirit of New Order")
B1 = "0:1:R! 2:1:O 3:1:R 4:1:R 6:1:O 7:1:R 8:1:R 10:1:O 11:1:R 12:1:R 14:1:O 15:1:5 || 0:1:R! 2:1:O 3:1:R 4:1:R 6:1:O 7:1:5 8:1:R 10:1:O 11:1:R 12:1:3 14:1:5 15:1:A"
B2 = "0:1:R! 1:1:R 2:1:O 4:1:R! 5:1:R 6:1:O 8:1:R! 9:1:R 10:1:O 12:1:5! 13:1:5 14:1:O || 0:1:R! 1:1:R 2:1:O 4:1:R! 5:1:R 6:1:5 8:1:R! 9:1:R 10:1:O 12:1:R! 13:1:5 14:1:A"
G1 = [("g1", "..u.D.u...u.D.uu" "..u.D.u.u.u.D.u.")]; G2 = [("g1", "D.uuD.uuD.uuD.uu" "D.uuD.uuDuuuD.uu")]
s.sec("The line rings", VC, drums=D0, fill=STOP, bass=B1, lead=[("sq", seq(VC, SA), 0, 66, False), ("hb", " | ".join(["r:4"] * 4 + HB.split(" | ")[4:]), 0, 80, False)], vel=.84)
s.sec("Verse 1", VC, drums=D1, bass=B1, lead=[("sq", seq(VC, SA[2:] + SA[:2]), 0, 54, False), ("ld", V1)], vel=.85, words="""I rang the flat at lunchtime
I knew no one was in
I let it ring for ages
And waited for you to begin""")
HOOK = "We're not home right now\nLeave your name and we'll ring you back\nWe're not home right now\nSpeak up, the line is bad"
CH = dict(fill=FILL, bass=B2, strum=G2, crash=True)
s.sec("Chorus 1", CC, drums=D2, lead=[("hb", HC, 0, 76, False), ("sy", SY2, 0, 70, False), ("ld", C1)], vel=1.0, words=HOOK, **CH)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B1, strum=G1, lead=[("sq", seq(VC, SA[4:] + SA[:4]), 0, 54, False), ("hb", " | ".join("r:4" if i % 2 == 0 else x for i, x in enumerate(HB.split(" | "))), 0, 66, False), ("ld", V2)], vel=.88, words="""You did it in the kitchen
You did it in one take
You can hear the kettle starting
You can hear me drop a plate""")
s.sec("Chorus 2", CC, drums=D2, lead=[("hb", HC.replace("B4:.5 D5:.5 G4:.5 B4:.5", "G4:.5 B4:.5 D5:.5 B4:.5"), 0, 78, False), ("sy", SY2.replace("B4:4", "D5:4").replace("C5:4", "E5:4"), 0, 74, False), ("ld", C2)], vel=1.03, words=HOOK, **CH)
s.sec("High bass", IC, drums=D3, fill=FILL, bass=B2, strum=G1, lead=[("sq", seq(IC, SB), 0, 58, False), ("hb", HI, 0, 92, False)], hold=[("ch", 3, 57, 74, 62)], vel=1.0, crash=True)
s.sec("Verse 3", VC, drums={**D1, "S": "............x..." "............x.x."}, fill=STOP, bass=B1, lead=[("sq", seq(VC, SA[1:] + SA[:1]), 0, 52, False), ("ld", V3)], hold=[("ch", 3, 55, 72, 50)], vel=.86, words="""My sister said, just tape right over
It takes a minute, that's all
She doesn't know about the kettle
She doesn't know that I call""")
s.sec("Strings", IC, drums=D3, fill=STOP, bass=B2, strum=G2, lead=[("sq", seq(IC, SB[3:] + SB[:3]), 0, 58, False), ("hb", HI.replace("B4:1 E4:.5 G4:.5", "E4:1 G4:.5 A4:.5").replace("E5:1 D5:.5 B4:.5", "B4:1 D5:.5 B4:.5"), 0, 80, False), ("sy", "B5:3 A5:1 | G5:4 | D6:3 B5:1 | A5:4 | B5:2 E6:2 | C6:3 G5:1 | E5:2 A5:2 | F#5:3.5 r:.5", 0, 88, False)], vel=1.05, crash=True)
s.sec("Verse 4", VC, drums=BUILD, lead=[("hb", "C4:4 | D4:4 | E4:4 | B3:4 | C4:4 | D4:4 | G3:4 | G3:3 D4:1", 0, 62, False), ("ld", V4)], hold=[("sy", 3, 57, 74, 66)], vel=.76, words="""I pressed the button down on Sunday
I said, I'm not home right now
You can hear the kettle starting
I put one on, somehow""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, bass=B2, strum=G2, crash=True, hold=[("ch", 4, 57, 77, 66)], lead=[("sq", " | ".join(["r:4"] * 8) + " | " + seq(CC, SB[5:] + SB[:5]), 0, 60, False), ("hb", HC + " | " + HC.replace("D4:.5 G4:.5 B4:.5 G4:.5 D5:1", "B4:.5 G4:.5 D4:.5 G4:.5 B4:1").replace("C5:.5 A4:.5 E4:.5 A4:.5", "A4:.5 C5:.5 E5:.5 C5:.5"), 0, 84, False), ("sy", SY2 + " | G5:3 B5:1 | A5:4 | C6:3 A5:1 | G5:4 | D6:3 B5:1 | F#5:4 | G5:2 C6:2 | A5:3.5 r:.5", 0, 80, False), ("ld", C1 + " | " + C3)], vel=1.08, words="""I'm not home right now
Leave your name and I'll ring you back
I'm not home right now
Speak up, the line is bad
We're not home right now
Leave your name and we'll ring you back
I'm not home right now
Wait for it, wait for the""")
s.sec("Beep", "C | D | G | G", drums=D0, fill={"K": "x..............."}, bass=B1, lead=[("sq", seq("C | D | G | G", SA[3:]), 0, 60, False), ("hb", HB.split(" | ")[0].replace("E4:.5 E4:.5", "G4:.5 E4:.5") + " | A4:.5 F#4:.5 D4:.5 F#4:.5 A4:2 | B4:.5 G4:.5 D4:.5 E4:.5 G4:2 | r:4", 0, 72, False)], vel=.76)
s.end("G", ("g1",), 4)
s.own_drums = True; s.drums_over = 1; s.space = .8; s.ride = {"Verse 4": -1, "Chorus 3": 1}
s.feel = "pop"; s.tag = "singing, plain, boyish, dance rock, synth, melancholy"; s.wet = .14
