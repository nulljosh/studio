from band import Song, track, kit
# Leave the porch light on. The drum lands on two and four, the guitar only ever answers in the gaps, and the bass does the talking.
D1 = {"K": "....x.......x...", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x.x.xxx.x.x.x.x.xx"}
D2 = {"K": "....x.......x..." "....x.......x..." "....x.......x..." "x...x.......x.x.", "S": "....x.......X..." "....x.......X..g" "....x.......X..." "....x..g....X.g.", "H": "x.x.x.x.x.x.x.x.x.xxx.x.x.x.x.xx", "s": "x.xxx.xxx.xxx.xx"}
FILL = {"K": "....x.......x...", "S": "....x...xx.xX...", "1": "..........x.....", "3": ".............xXX"}
VC, CC, BC = "A | E | F#m | D | A | E | D | A", "A | D | A | E | A | D | E | A", "F#m | D | A | E | F#m | D | Bm | E"
V1 = """r:.5 C#4:.5 E4:.5 E4:.5 F#4:.5 E4:.5 C#4:1 | B3:.5 E4:1.5 r:2 | r:.5 A3:.5 C#4:.5 F#4:.5 E4:1 C#4:1 | D4:1 A3:2 r:1 | r:.5 E4:.5 E4:.5 A4:.5 G#4:.5 E4:.5 C#4:1 | E4:.5 G#4:1.5 F#4:.5 E4:.5 r:1 | F#4:1 D4:.5 F#4:.5 A4:1 F#4:1 | E4:1 C#4:2 r:1"""
V2 = """r:1 A4:.5 A4:.5 G#4:.5 E4:.5 C#4:1 | E4:1 B3:.5 C#4:.5 E4:2 | F#4:.5 E4:.5 C#4:.5 A3:.5 C#4:1 F#4:1 | r:.5 F#4:.5 A4:.5 F#4:.5 D4:2 | C#4:.5 C#4:.5 E4:.5 A4:.5 C#5:1 A4:1 | B4:1 G#4:.5 E4:.5 G#4:1 r:1 | A4:.5 F#4:.5 D4:1 F#4:.5 E4:.5 D4:1 | E4:3 r:1"""
C1 = """A4:1.5 E4:.5 C#4:1 E4:1 | F#4:.5 A4:1.5 F#4:1 D4:1 | E4:1 A4:.5 B4:.5 C#5:1 A4:1 | B4:2 G#4:1 r:1 | C#5:1.5 A4:.5 E4:1 A4:1 | F#4:.5 A4:1.5 D4:1 F#4:1 | E4:.5 G#4:.5 B4:1 G#4:.5 F#4:.5 E4:1 | A4:3 r:1"""
C2 = """C#5:1 A4:1 E4:.5 F#4:.5 A4:1 | A4:1 F#4:.5 D4:.5 F#4:2 | C#4:.5 E4:.5 A4:1 E4:1 C#4:1 | E4:1 G#4:1 B4:1 r:1 | A4:.5 A4:.5 C#5:1 B4:.5 A4:.5 E4:1 | D4:1 F#4:.5 A4:.5 B4:1 A4:1 | G#4:1 B4:1.5 G#4:.5 E4:1 | A4:2 C#5:1 r:1"""
SOLO = """/E5:1.5 C#5:.5 A4:1 C#5:1 | B4:1 E5:.5 G#5:.5 E5:2 | r:.5 F#5:.5 A5:.5 F#5:.5 C#5:1 E5:1 | /F#5:1.5 E5:.5 D5:1 A4:1 | C#5:.25 D5:.25 E5:.5 A5:1 E5:.5 C#5:.5 A4:1 | G#4:.5 B4:.5 E5:1 /G#5:1 B5:1 | /A5:1 F#5:.5 D5:.5 F#5:1 A5:1 | E5:1 C#5:1 A4:2"""
BR = """F#4:1 A4:1.5 G#4:.5 F#4:1 | D4:.5 F#4:.5 A4:1 F#4:1 r:1 | E4:1 C#4:.5 E4:.5 A4:1 B4:1 | G#4:1.5 E4:.5 B3:1 r:1 | C#5:1 A4:.5 F#4:.5 A4:2 | A4:1 F#4:1 D4:1 F#4:1 | B3:.5 D4:.5 F#4:1 B4:1.5 A4:.5 | G#4:1 B4:2 r:1"""
AN = "r:3 E5:.5 C#5:.5 | r:4 | r:3 A4:.5 C#5:.5 | r:2 F#5:1 D5:1 | r:4 | r:2 G#5:.5 E5:.5 B4:1 | r:4 | r:2 A4:.5 C#5:.5 E5:1"
BA = "0:2:R 2:2:R 4:3:5 8:2:O 10:2:5 12:3:3 || 2:2:R 4:4:R 8:2:3 10:2:5 12:3:O || 0:3:R 4:2:5 6:2:R 10:2:3 12:3:5 || 2:2:5 4:3:3 8:3:R 12:2:R 14:2:A"
BB = "0:4:R 4:2:3 6:2:5 8:4:O 12:2:5 14:2:3 || 0:2:R 4:2:R 6:2:3 8:2:5 10:2:6 12:4:5 || 0:4:R 6:2:5 8:2:O 10:2:5 12:2:3 14:2:R || 0:2:O 2:2:5 4:4:3 8:2:R 10:2:R 12:2:5 14:2:A"
s = Song("Leave the Porch Light", 76, {
    "ld": track("Trombone", 57, mix=0), "bv": track("Backing Voices", 52, pan=.25, mix=-5), "gt": track("Skank Guitar", 27, pan=-.4, mix=-4), "so": track("Lead Guitar", 26, pan=.15, mix=0),
    "or": track("Bubble Organ", 16, pan=.4, mix=-8), "pn": track("Piano", 0, pan=-.2, mix=-8), "bs": track("Bass", 33, mix=3), "dr": kit("Roots Kit", 0, gm=0)}, swing=.12, seed=1945, by="In the spirit of Bob Marley")
SK = [("gt", "..x...x...x...x.", 3, 57, 76, .4), ("or", "..xx..xx..xx..xx", 3, 55, 72, .3)]; SP = SK + [("pn", "..x...x...x...x.", 3, 60, 79, .4)]
s.sec("Intro", "A | D | A | E", drums=D1, bass=BA, comp=SK, lead=("so", "E5:1 C#5:.5 A4:.5 C#5:2 | D5:1 F#5:1 A4:2 | C#5:.5 E5:.5 A5:1 E5:2 | B4:3 r:1", 0, 74, False), vel=.84)
s.sec("Verse 1", VC, drums=D1, bass=BA, comp=SK, lead=("ld", V1), vel=.88, words="""My mother had a saying
She said it every night
It isn't what you're carrying
It's who left on the light""")
HOOK = "Leave the porch light burning\nSomebody's walking home\nLong road, slow turning\nNobody walks alone"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=BB, comp=SP, lead=("ld", C1), harm=("bv", 82), vel=.98, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1, bass=BA, comp=SK, lead=[("so", AN, 0, 62, False), ("ld", V2)], vel=.9, words="""The bus don't run on Sundays
The rain don't ask you why
But there's a yellow window
At the bottom of the sky""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=BB, comp=SP, lead=("ld", C2), harm=("bv", 84), vel=1.0, crash=True, words=HOOK)
s.sec("Guitar solo", VC, drums=D2, fill=FILL, bass=BA, comp=SP, lead=("so", SOLO), vel=1.0)
s.sec("Bridge", BC, drums=D1, bass="0:7:R 8:4:5 12:4:3", comp=SK, lead=("ld", BR), hold=[("bv", 3, 57, 74, 58)], vel=.9, words="""If you've got a kettle, fill it
If you've got a chair, there's two
If you've got a door, don't lock it
Somebody did that for you""")
s.sec("Chorus 3", CC, 2, drums=D2, fill=FILL, bass=BB, comp=SP, lead=[("so", " | ".join(["r:4"] * 8) + " | " + AN, 0, 68, False), ("ld", C1 + " | " + C2)], harm=("bv", 88), vel=1.05, crash=True, words=HOOK + "\n" + HOOK)
s.sec("Outro", "A | D | A | A", drums=D1, bass=BA, comp=SK, lead=("so", "A5:1 E5:1 C#5:2 | F#5:1 D5:1 A4:2 | E5:.5 C#5:.5 A4:1 C#5:2 | A4:4", 0, 70, False), vel=.8)
s.end("A", ("or",), 4)
s.own_drums = True; s.drums_over = -2; s.space = .7; s.ride = {"Bridge": -1, "Chorus 3": 1}
