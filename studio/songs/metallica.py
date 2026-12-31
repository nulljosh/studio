import re
from band import Song, track, kit
# A snow plough driver, forty miles of county road, and twins on the way. Clean guitar first, then sixteenths with the palm down all night; two lead guitars walk side by side in the middle; the last verse is his own driveway.
THR = {"K": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.x.xxxx", "S": "..X...X...X...X." "..X...X...X...XX", "R": "x...x...x...x..."}
VER = {"K": "x.xx..x.x.xx..x." "x.xx..x.xxx...xx", "S": "....X.......X..." "....X..g....X...", "H": "x.x.x.x.x.x.x.x."}
VER2 = {"K": "xxx.xxx.xxx.xxx." "xxx.xxx.x.xxxxxx", "S": "....X.......X..." "....X.......X..X", "H": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
HALF = {"K": "x..x..x.x.....x." "x..x..xxx..x....", "S": "........X......." "........X.....X.", "O": "x...x...x...x...", "C": "x..............." "................"}
HALF2 = {"K": "x..xxx..x..xxx.." "x..xxxxxx.....xx", "S": "........X......." "........X....XX.", "R": "x.x.x.x.x.x.x.x.", "C": "x.......x......." "x..............."}
FILL = {"K": "x.x.x.x.x.x.x.x.", "S": "XXrX............", "1": "....XXrX........", "2": "........XXrX....", "3": "............XXXX"}
pm = lambda r: re.sub(r"(:\.25)(?= )", r"\1'", r + " ").strip()  # the quick notes are choked with the palm
E1 = "E3:.25 E3:.25 E3:.25 B3:.25 E3:.25 E3:.25 Bb3:.25 A3:.25 E3:.25 E3:.25 E3:.25 G3:.25 E3:.25 F#3:.25 G3:.5"
E2 = "E3:.25 E3:.25 E3:.5 E3:.25 E3:.25 E3:.5 G3:.5 F#3:.5 F3:.5 E3:.5"
E3 = "E3:.25 E3:.25 E3:.5 Bb3:.5 A3:.5 G3:.5 F3:.5 E3:1"
E4 = "E3:.5 E3:.25 E3:.25 G3:.5 E3:.25 E3:.25 A3:.5 E3:.25 E3:.25 Bb3:.5 A3:.5"
GG = "G3:.25 G3:.25 G3:.25 D4:.25 G3:.25 G3:.25 C4:.25 B3:.25 G3:.5 B3:.5 A3:.5 G3:.5"
FF = "F3:.25 F3:.25 F3:.5 C4:.5 B3:.5 F3:.25 F3:.25 F3:.5 A3:.5 F#3:.5"
CR = "C4:.25 C4:.25 C4:.5 G3:.5 B3:.5 C4:.25 C4:.25 C4:.5 E4:.5 D4:.5"
BR = "B3:.25 B3:.25 B3:.5 C4:.25 B3:.25 A3:.5 B3:.5 A3:.5 G3:.5 F#3:.5"
AR = "A3:.25 A3:.25 A3:.25 E4:.25 A3:.25 A3:.25 D4:.25 C4:.25 A3:.5 C4:.5 B3:.5 A3:.5"
J = " | ".join
def riff(r, v=88): return [("fz", pm(r), -12, v, False), ("fz", pm(r), -5, v - 8, False), ("bs", pm(r), -24, v, False)]
RV1, RV2, RV3 = J([E1, E2, GG, FF, E4, E2, CR, BR]), J([E4, E3, GG, FF, E1, E2, CR, BR]), J([E1, E4, GG, FF, E2, E1, CR, BR])
IC, VC, CC, QC, TC, SC = "Em | Cmaj7 | Am | B", "Em | Em | G | F | Em | Em | C | B", "Em | C | G | D | Em | C | Am | B", "Em | D/F# | Am7 | G | Em | D/F# | Cmaj7 | B", "Em | D/F# | Am7 | Fmaj7 | Em | G | F | B", "Em | F | Em | G | Am | F | C | B"
V1 = """r:.5 E4:.5 G4:1 G4:.5 E4:.5 G4:.5 A4:.5 | B4:2 r:2 | D5:.5 D5:.5 B4:1 G4:.5 A4:.5 B4:1 | A4:2 r:2 | r:1 E4:.5 G4:.5 B4:1 A4:.5 G4:.5 | r:.5 G4:.5 B4:1 E4:1 r:1 | G4:.5 G4:.5 C5:1 B4:.5 G4:.5 E4:1 | F#4:3 r:1"""
V2 = """E5:.5 D5:.5 E5:1 D5:.5 B4:.5 G4:1 | B4:1 E4:1 r:2 | D5:1 B4:.5 D5:.5 G5:.5 D5:.5 B4:1 | C5:3 r:1 | r:.5 B4:.5 E5:1 D5:.5 B4:.5 E5:1 | r:.5 D5:.5 E5:1 B4:1 r:1 | C5:.5 C5:.5 E5:1 D5:.5 C5:.5 G4:1 | B4:3 r:1"""
V3 = """E5:.5 G5:.5 E5:1 D5:.5 E5:.5 B4:1 | G4:1 E4:1 r:2 | B4:.5 D5:.5 G5:1 D5:.5 B4:.5 D5:1 | A4:3 r:1 | E5:.5 F#5:.5 G5:1.5 E5:.5 B4:1 | B4:.5 D5:.5 G4:1 r:2 | E5:.5 E5:.5 G5:1 E5:.5 D5:.5 C5:1 | D#5:3 r:1"""
V4 = """r:1 E4:.5 G4:.5 B4:1 A4:.5 G4:.5 | r:.5 F#4:.5 A4:1 D4:1 r:1 | E4:.5 G4:.5 C5:1 B4:.5 G4:.5 E4:1 | B4:3 r:1 | r:.5 B4:.5 E5:1 D5:.5 B4:.5 G4:1 | r:.5 F#4:.5 A4:1 F#4:1 r:1 | C5:1 C5:1 G4:.5 A4:.5 G4:1 | B4:1 F#4:2 r:1"""
C1 = """E5:1 B4:1 E5:.5 G5:1.5 | E5:2 r:2 | D5:1 D5:.5 B4:.5 D5:1 r:1 | F#5:3 r:1 | G5:1 E5:1 G5:.5 B5:1.5 | G5:2 r:2 | A5:1 A5:.5 G5:.5 E5:1 r:1 | D#5:3 r:1"""
C2 = """B5:1 G5:1 B5:.5 E5:1.5 | C6:2 r:2 | B5:1 B5:.5 G5:.5 D5:1 r:1 | A5:3 r:1 | E5:1 G5:1 E5:.5 B5:1.5 | C6:2 r:2 | E5:1 A5:.5 B5:.5 C6:1 r:1 | B5:3 r:1"""
CLEAN = """r:1 B4:.5 E5:.5 G5:1 F#5:.5 E5:.5 | B4:1.5 C5:.5 E5:2 | r:1 E5:.5 C5:.5 A4:1 C5:1 | D#5:1 F#5:1 B4:2"""
T1 = """B5:1.5 A5:.5 G5:1 E5:1 | F#5:1.5 A5:.5 D6:2 | C6:1 B5:.5 G5:.5 E5:1 G5:1 | A5:1.5 B5:.5 C6:1 E5:1 | B5:.5 C6:.5 B5:.5 A5:.5 G5:1 B5:1 | D6:1.5 B5:.5 G5:1 D5:1 | F5:.5 A5:.5 C6:1 A5:1 F5:1 | F#5:1 B5:3"""
T2 = """G5:1.5 F#5:.5 E5:1 B4:1 | D5:1.5 F#5:.5 A5:2 | E5:1 G5:.5 E5:.5 C5:1 E5:1 | E5:1.5 G5:.5 A5:1 C5:1 | G5:.5 A5:.5 G5:.5 F#5:.5 E5:1 G5:1 | B5:1.5 G5:.5 D5:1 B4:1 | C5:.5 F5:.5 A5:1 F5:1 C5:1 | D#5:1 F#5:3"""
S1 = """/E5:.5 G5:.25 A5:.25 B5:.5 G5:.25 B5:.25 /D6:.5 B5:.5 G5:.5 E5:.5 | F5:.25 A5:.25 C6:.25 A5:.25 F5:.25 A5:.25 C6:.25 A5:.25 /F6:1 E6:.5 C6:.5 | /E6:1.5 D6:.25 B5:.25 G5:.25 B5:.25 G5:.25 E5:.25 D5:.5 E5:.5 | r:.5 /B5:.5 D6:.25 B5:.25 G5:.5 /D6:1 B5:.5 G5:.5 | A5:.25 B5:.25 C6:.25 A5:.25 B5:.25 C6:.25 E6:.25 C6:.25 A5:1 E5:1 | /C6:1 A5:.25 C6:.25 A5:.25 F5:.25 /A5:.5 F5:.5 C5:1 | G5:.25 C6:.25 E6:.25 C6:.25 G5:.25 C6:.25 E6:.25 C6:.25 /G6:1 E6:1 | /F#6:1 D#6:.5 B5:.5 /B5:1.5 r:.5"""
S2 = """/B5:1 /E6:1 D6:.5 B5:.5 G5:1 | /F5:.5 A5:.5 /C6:1.5 B5:.25 A5:.25 F5:1 | E5:.25 F#5:.25 G5:.25 A5:.25 B5:.25 A5:.25 G5:.25 F#5:.25 E5:.5 B4:.5 E5:1 | /D5:.5 G5:.5 B5:.5 D6:.5 /B5:1 G5:1 | /E6:1 C6:.5 A5:.5 /C6:.25 B5:.25 A5:.25 E5:.25 A5:1 | F5:.25 A5:.25 C6:.25 F6:.25 C6:.25 A5:.25 F5:.25 A5:.25 /C6:1 A5:1 | /E6:.5 D6:.5 C6:.5 G5:.5 /E5:1 G5:1 | B5:.25 D#6:.25 F#6:.25 D#6:.25 B5:.25 D#6:.25 F#6:.25 D#6:.25 /F#6:2"""
s = Song("Blade Down Till Morning", 98, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-6), "cl": track("Clean Guitar", 27, pan=-.4, mix=-3), "ac": track("Acoustic Guitar", 25, pan=.4, mix=-8), "fz": track("Palm Down Guitar", 30, pan=-.6, mix=-1), "g2": track("Open Chords", 29, pan=.6, mix=-5),
    "so": track("Lead Guitar", 29, pan=.2, mix=-2), "gt": track("Lead Guitar Two", 29, pan=-.2, mix=-4), "st": track("Snow", 48, pan=.1, mix=-11), "bs": track("Bass", 34, mix=1), "dr": kit("SoCal Kit", 1, gm=16)}, swing=0, seed=1986, by="In the spirit of Metallica")
PK = [("cl", "R . 3 2 1 . 2 3 || R . 2 1 2 3 . 2 || R 3 2 . 1 . 3 2 || R . 3 . 2 1 2 .", 0)]; BIG = [("g2", "D.....D.D......." "D.....D.D...D.uu"), ("fz", "D..mmmD.D..mmm.." "D..mmmD.D..mmmmm")]
CB = "0:3:R 3:1:R 4:1:R 5:1:R 6:2:R 8:3:R 11:1:R 12:2:5 14:2:A || 0:3:R 3:1:R 4:1:R 5:1:R 6:2:5 8:4:O 12:2:R 14:2:A"
s.sec("First flakes", IC, pick=PK, lead=("ac", CLEAN, 0, 70, False), hold=[("st", 2, 55, 71, 52)], vel=.7)
s.sec("Engine", "Em | Em | Em | Em", drums={"K": "x.......x......." "x.......x......." "x...x...x...x..." "x.x.x.x.x.x.xxxx", "S": "................" "................" "........X......." "....X...XXXXrrrr", "C": "x...............", "O": "x...x...x...x..."}, lead=riff(J([E2, E3, E1, E3]), 92), strum=[("g2", "D..............." "D.......D.......")], vel=1.0, crash=True)
s.sec("Riff", "Em | Em | Em | Em", drums=THR, fill=FILL, lead=riff(J([E1, E4, E1, E3]), 94) + [("so", "r:4 | r:2 /B5:1 /Bb5:1 | r:4 | /G5:1 F5:1 E5:2", 0, 74, False)], vel=1.03, crash=True)
s.sec("Verse 1", VC, drums=VER, lead=riff(RV1, 74) + [("ld", V1)], vel=.88, words="""Snow came down at suppertime
Phone was ringing by the stove
Got my thermos, got my orders
Forty miles of county road""")
s.sec("Verse 2", VC, drums=VER2, fill=FILL, lead=riff(RV2, 76) + [("ld", V2)], vel=.92, words="""White in front and white behind me
Sparks are coming off the blade
Someone's having twins this evening
And the doctor's running late""")
HOOK = "Blade down till morning\nShove it to the side\nBlade down till morning\nMake it two trucks wide"
CH = dict(fill=FILL, bass=CB, strum=BIG, harm=("bv", 86), crash=True)
s.sec("Chorus 1", CC, drums=HALF, lead=("ld", C1), vel=1.04, words=HOOK, **CH)
s.sec("Verse 3", VC, drums=VER2, fill=FILL, lead=riff(RV3, 78) + [("ld", V3)], vel=.92, words="""Three o'clock, the wipers frozen
Radio is just a hiss
Twins are born, says the dispatcher
One's named Dale and one's named Chris""")
s.sec("Chorus 2", CC, drums=HALF2, lead=("ld", C2), vel=1.07, words=HOOK, **CH)
s.sec("Top of the pass", TC, 1, pick=PK, bass="0:8:R 8:8:R || 0:8:R 8:4:5 12:4:3", drums={"R": "x...x...x...x...", "K": "x.........x.....", "X": "........x......."}, fill=FILL, lead=[("so", T1, 0, 80, False), ("gt", T2, 0, 78, False)], hold=[("st", 3, 55, 74, 66)], vel=.86)
s.sec("Solo", SC, 2, drums=THR, fill=FILL, lead=riff(J([E1, FF, E4, GG, AR, FF, CR, BR, E2, FF, E1, GG, AR, FF, CR, BR]), 88) + [("so", S1 + " | " + S2, 0, 94, False)], strum=[("g2", "D..............." "D.......D.......")], vel=1.06, crash=True)
s.sec("Verse 4", QC, pick=PK, bass="0:15:R", hold=[("st", 3, 55, 72, 60)], drums={"R": "x.......x.......", "K": "x..............."}, fill=FILL, lead=("ld", V4), vel=.74, words="""Got home reaching for the shovel
Sun was coming up by then
Someone's done the drive already
Small boots, out and back again""")
s.sec("Chorus 3", CC, 2, drums=HALF2, lead=[("so", J(["r:4", "r:2 /G5:1 /C6:1", "r:4", "r:1 /A5:1 /F#5:1 /D6:1", "r:4", "r:2 /E6:1 /C6:1", "r:4", "r:1 /F#5:1 /B5:2", "r:4", "r:2 /C6:.5 B5:.5 G5:1", "r:4", "r:1 /D6:1 A5:1 F#5:1", "r:4", "r:2 /G5:.5 E5:.5 /G5:1", "r:4", "r:1 /B5:1 /D#6:1 /F#6:1"]), 0, 80, False), ("ld", C1 + " | " + C2)], hold=[("st", 4, 57, 76, 70)], vel=1.1, words=HOOK + "\n" + HOOK, **CH)
s.sec("Park it", "Em | Em | Em | Em", drums=THR, fill=FILL, lead=riff(J([E1, E4, E2, E3]), 96), strum=[("g2", "D..............." "........D.......")], vel=1.08, crash=True)
s.end("Em", ("g2", "cl"), 6)
s.own_drums = True; s.drums_over = 0; s.space = .7; s.feel = "rock"; s.ride = {"Verse 1": -1, "Verse 4": -1, "Chorus 3": 1}
s.tag = "singing, gruff, barked, thrash metal, clean intro"; s.wet = .1
