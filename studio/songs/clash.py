from band import Song, track, kit
# The council locks the outdoor pool on the hottest day of June. Fast and downstroked, then the middle drops to a slow reggae while the lock man takes his boots off.
D1 = {"K": "x.....x.x.x....." "x.....x...x...x.", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.x...x.x.x....." "x.....x.x.x...x." "x.x...x.x.x....." "x..x..x...x.x...", "S": "....X.......X..." "....X.......X..." "....X.......X..." "....X..x....X.x.", "O": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "........x......." "................"}
DTOM = {"3": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x.", "K": "x...x...x...x...", "2": "..........x.x..." "....x.....x.x.x."}
DUB = {"K": "........x......." "........x.....x." "........x......." "..x.....x.......", "X": "........x.......", "H": "x.xxx.x.x.x.x.xx" "x.x.x.xxx.x.x.x.", "S": "................" "..............r." "................" ".............x.x"}
FILL = {"K": "x.....x.x.......", "S": "....X.x.xxxxXXXX", "2": "......x.........", "3": "..........x....."}
STOP = {"K": "x.......x.......", "S": "x.......X...XXXX"}
VC, CC, DC = "A | A | D | A | F#m | D | E | E | A | A | D | A | F#m | D | E | A", "D | A | E | F#m | D | A | D E | A", "F#m7 | Bm7 | F#m7 | E | F#m7 | Bm7 | D | E"
V1 = """r:.5 E4:.5 A4:.5 A4:.5 C#5:.5 A4:.5 A4:1 | E4:.5 A4:1.5 r:2 | r:.5 A4:.5 D5:1 D5:.5 F#5:.5 D5:1 | C#5:2 r:2 | r:.5 C#5:.5 C#5:.5 A4:.5 C#5:.5 A4:.5 F#4:1 | A4:.5 D5:1.5 r:2 | r:.5 B4:.5 E5:1 B4:.5 B4:.5 G#4:1 | B4:2 r:2 |
 r:.5 C#5:.5 E5:.5 E5:.5 E5:.5 C#5:.5 A4:1 | C#5:.5 E5:1.5 r:2 | r:.5 D5:.5 F#5:1 F#5:.5 D5:.5 A4:1 | A4:2 r:2 | r:.5 A4:.5 C#5:.5 C#5:.5 F#5:.5 C#5:.5 C#5:1 | D5:.5 F#5:1.5 r:2 | r:.5 E5:.5 G#5:1 E5:.5 D5:.5 B4:1 | A4:2 r:2"""
V2 = """r:.5 C#5:.5 C#5:.5 B4:.5 A4:.5 A4:.5 C#5:1 | A4:.5 E5:1.5 r:2 | r:1 D5:.5 D5:.5 A4:.5 B4:.5 D5:1 | E5:2 r:2 | F#5:.5 F#5:.5 C#5:1 C#5:.5 A4:.5 C#5:1 | A4:.5 F#4:1.5 r:2 | r:.5 G#4:.5 B4:1 E5:.5 D5:.5 B4:1 | E5:2 r:2 |
 r:.5 E5:.5 E5:.5 E5:.5 C#5:.5 E5:.5 A5:1 | E5:.5 C#5:1.5 r:2 | r:.5 A4:.5 F#5:1 D5:.5 F#5:.5 A5:1 | E5:2 r:2 | r:.5 C#5:.5 F#5:.5 E5:.5 C#5:.5 C#5:.5 A4:1 | F#5:.5 D5:1.5 r:2 | r:.5 B4:.5 E5:1 G#5:.5 E5:.5 D5:1 | C#5:2 r:2"""
V3 = """r:1 A4:.5 A4:.5 A4:.5 C#5:.5 E5:1 | C#5:.5 C#5:1.5 r:2 | r:.5 F#4:.5 A4:1 D5:.5 A4:.5 F#4:1 | A4:2 r:2 | r:.5 A4:.5 C#5:.5 F#5:.5 F#5:.5 C#5:.5 C#5:1 | A4:.5 D5:1.5 r:2 | r:.5 E5:.5 B4:1 G#4:.5 B4:.5 E5:1 | G#4:2 B4:1 r:1"""
H = "F#5:1 D5:1 r:.5 A4:.5 D5:.5 F#5:.5 | E5:2 r:2 | r:.5 B4:.5 E5:.5 E5:.5 G#5:.5 E5:.5 B4:.5 E5:.5 | C#5:2 r:2"
C1 = H + " | A5:1 F#5:1 r:.5 D5:.5 F#5:.5 A5:.5 | E5:2 r:2 | r:.5 D5:.5 F#5:.5 D5:.5 E5:.5 E5:.5 G#5:.5 E5:.5 | A5:2 r:2"
C2 = H + " | D5:1 F#5:1 r:.5 F#5:.5 A5:.5 F#5:.5 | C#5:2 r:2 | r:.5 A4:.5 D5:.5 F#5:.5 B5:.5 G#5:.5 E5:.5 G#5:.5 | A5:2.5 r:1.5"
C3 = "A5:1 F#5:1 r:.5 D5:.5 F#5:.5 A5:.5 | A5:2 r:2 | r:.5 E5:.5 G#5:.5 G#5:.5 B5:.5 G#5:.5 E5:.5 G#5:.5 | F#5:2 r:2 | F#5:1 A5:1 r:.5 A5:.5 F#5:.5 D5:.5 | E5:2 r:2 | r:.5 F#5:.5 A5:.5 F#5:.5 G#5:.5 E5:.5 B5:.5 G#5:.5 | A5:3 r:1"
DB = """r:.5 F#4:.5 A4:.5 A4:.5 C#5:.5 A4:.5 A4:.5 F#4:.5 | r:.5 D5:1.5 r:2 | r:.5 E4:.5 F#4:.5 A4:.5 C#5:.5 A4:.5 E4:.5 F#4:.5 | r:.5 B4:1.5 r:2 | r:.5 C#5:.5 C#5:.5 A4:.5 E5:.5 C#5:.5 A4:.5 C#5:.5 | r:.5 B4:1.5 r:2 | r:.5 F#4:.5 A4:.5 A4:.5 D5:.5 D5:.5 A4:.5 B4:.5 | r:.5 G#4:2.5 r:1"""
RF = "/A4:.5 A4:.5 C#5:.5 E5:1 C#5:.5 B4:.5 A4:.5 | r:.5 E5:1 C#5:.5 /E5:1 r:1 | /D5:.5 D5:.5 F#5:.5 A5:1 F#5:.5 E5:.5 D5:.5 | r:.5 C#5:1 B4:.5 /A4:1 r:1"
GS = """/A5:1.5 F#5:.5 A5:1 D6:1 | /C#6:1 A5:.5 E5:.5 A5:2 | B5:.5 B5:.5 /G#5:1 E5:.5 G#5:.5 B5:1 | /A5:1 C#6:.5 A5:.5 F#5:2 | /D6:.5 D6:.5 D6:.5 A5:.5 /F#5:1 A5:1 | E5:.5 A5:.5 C#6:.5 E6:.5 /C#6:1 A5:1 | /F#5:.5 A5:.5 D6:1 /E6:.5 B5:.5 G#5:1 | /A5:3 r:1"""
AN = ["r:4", "r:2 E5:.5 C#5:.5 A4:1", "r:4", "r:2 A5:.5 F#5:.5 E5:1", "r:4", "r:2 A4:.5 C#5:.5 E5:1", "r:4", "r:2 C#6:.5 A5:.5 E5:1"]
OY = "r:4 | r:1 A4:.5' A4:.5' r:2 | r:4 | r:1 C#5:.5' C#5:.5' r:2 | r:4 | r:1 E5:.5' E5:.5' r:2 | r:4 | r:1 C#5:.5' E5:.5' r:2"
s = Song("Padlock on the Pool", 148, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Lads", 53, pan=.2, mix=-5), "g1": track("Rhythm Guitar", 29, pan=-.55, mix=-3), "g2": track("Chop Guitar", 28, pan=.5, mix=-5), "so": track("Lead Guitar", 29, pan=.25, mix=-2),
    "pn": track("Pub Piano", 1, pan=-.2, mix=-8), "or": track("Bubble Organ", 16, pan=.4, mix=-9), "bs": track("Bass", 34, mix=2), "dr": kit("Garage Kit", 1, gm=8)}, swing=.02, seed=1979, by="In the spirit of The Clash")
B1 = "0:2:R! 2:2:R 4:2:R 6:2:5 8:2:R 10:2:R 12:2:3 14:2:5 || 0:2:R! 2:2:R 4:2:O 6:2:O 8:2:5 10:2:5 12:2:3 14:2:A || 0:2:R! 2:2:R 4:2:3 6:2:3 8:2:5 10:2:5 12:2:6 14:2:5 || 0:2:O! 2:2:O 4:2:5 6:2:5 8:2:3 10:2:R 12:2:R 14:2:A"
B2 = "0:2:R! 2:2:R 4:2:R 6:2:R 8:2:5 10:2:5 12:2:O 14:2:5 || 0:2:R! 2:2:3 4:2:5 6:2:3 8:2:R 10:2:R 12:2:5 14:2:A"
BD = "0:3:R 4:2:R 6:3:5 12:2:O 14:2:5 || 2:3:R 6:2:3 8:4:5 14:2:A || 0:2:O 2:3:5 6:4:R 12:2:3 14:2:5 || 0:3:R 4:3:3 8:2:5 10:2:R 14:2:A"
G1 = [("g1", "D.D.D.D.D.D.D.Du" "D.D.D.DuD.D.D.D.")]; G2 = [("g1", "D.DuD.DuD.DuDuDu"), ("g2", "..U...U...U...U." "..U...U...U.UuU.", 5)]; GV = G1 + [("g2", "....U.......U..." "....U.....U.U...", 5)]
s.sec("Hottest day", "A | A | D | A | A | A | D | E", drums=DTOM, fill=STOP, bass="0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R", strum=[("g1", "D...............")], lead=("so", RF + " | /A4:.5 C#5:.5 E5:.5 A5:1 E5:.5 C#5:.5 A4:.5 | r:.5 E5:1 G5:.5 /E5:1 r:1 | /F#5:.5 F#5:.5 A5:.5 D6:1 A5:.5 F#5:.5 D5:.5 | /E5:1 B4:.5 G#4:.5 E5:2", 0, 80, False), vel=.88)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=B1, strum=G1, lead=("ld", V1), vel=.88, words="""They put a padlock on the pool
The hottest day in June
A fella from the council came
And left by afternoon
The sign said closed for saving cash
The sign said thank you, please
And forty kids were stood outside
With towels round their knees""")
HOOK = "Hey, you, who's got the key\nIt's only water, let us in\nHey, you, who's got the key\nMy sister's learning how to swim"
CH = dict(bass=B2, strum=G2, crash=True, comp=[("pn", "x.x.x.x.x.x.x.x.", 3, 60, 77)])
s.sec("Chorus 1", CC, drums=D2, fill=FILL, lead=("ld", C1), harm=("bv", 90), vel=1.02, words=HOOK, **CH)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B1, strum=GV, lead=[("so", " | ".join((AN[:2] + ["r:4"] * 2 + ["r:4", "r:2 F#5:.5 A5:.5 D5:1"] + ["r:4", "r:2 B4:.5 E5:.5 G#5:1"]) * 2), 0, 66, False), ("ld", V2)], vel=.91, words="""Now Denny's uncle picks at locks
He does it with a pin
He told the kids to turn around
And then he let them in
It didn't make a single sound
The gate swung open wide
And Mrs Pike from number six
Was first one down the slide""")
s.sec("Chorus 2", CC, drums=D2, fill=STOP, lead=[("so", OY.replace("'", ""), 12, 60, False), ("ld", C2)], harm=("bv", 92), vel=1.05, words=HOOK, **CH)
s.sec("Boots off", DC, drums=DUB, fill=FILL, bass=BD, comp=[("g2", "....x.......x...", 3, 60, 76), ("or", "..xx..x...xx..x." "..x...xx..xx..x.", 3, 57, 73)], lead=("ld", DB), vel=.76, words="""They sent a man to lock it up
He had his dinner in a bag
He took his boots off, one by one
He hung his jacket on the flag""")
s.sec("Everybody in", CC, drums=D2, fill=FILL, bass=B2, strum=G2, lead=("so", GS, 0, 92, False), vel=1.04, crash=True)
s.sec("Verse 3", "A | A | D | A | F#m | D | E | E", drums=DTOM, fill=FILL, bass="0:4:R 4:4:R 8:4:R 12:4:5", strum=[("g1", "D.......D.......")], lead=("ld", V3), vel=.84, words="""They filled it in for parking cars
They did it in the night
But I still got that padlock, me
It locks my daughter's bike""")
s.sec("Chorus 3", CC, 2, drums=D2, fill=FILL, lead=[("so", " | ".join(["r:4"] * 8 + AN), 0, 78, False), ("ld", C1 + " | " + C3)], harm=("bv", 98), vel=1.1, words=HOOK + """
Hey, you, who's got the key
It's only water, let us in
Hey, you, who's got the key
My daughter's learning how to swim""", **CH)
s.end("A", ("g1", "g2"), 5)
s.own_drums = True; s.drums_over = 0; s.space = .6; s.ride = {"Boots off": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, shouted, punk rock, gang vocals, London"; s.wet = .08
