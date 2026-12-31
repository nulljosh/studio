from band import Song, track, kit
# No words. A horse walks into the yard with an empty saddle; somebody whistles for the rider, the whole town comes out to look, and an old man saddles up to go and find him. The clank is a loose stirrup. It gets home in the major.
WALK = {"X": "x.....x.x.....x." "x.....x.x......." "x.....x.x.....x." "x.....x.....x.x.", "T": "................" "............o..." "................" "........o......."}
HOOF = {"3": "x.ooo.oox.ooo.oo" "x.ooo.oox.oox.oo", "X": "..x...x...x...x.", "K": "x.......x......."}
GAL = {"3": "x.ooo.oox.ooo.oo" "x.ooo.oox.oox.oo", "K": "x.......x.......", "S": "....x.gg....x.gg" "....x.gg....x.xx", "T": "............x..." "................", "L": "................" "................" "................" "............X..."}
BIG = {"3": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.xxx.x.", "2": "................" "..............xx", "K": "x...x...x...x...", "S": "....X.gg....X.gg" "....X.gg....X.xx" "....X.gg....X.gg" "....X.gx..x.XxXx", "C": "x..............." "................" "................" "................", "T": "x.......x......." "x.......x...x..."}
STILL = {"T": "x..............." "................" "..........o....." "................", "3": "................" "............x..." "................" "............x.x."}
TOWN = {"K": "x.....x.x......." "x.....x...x.....", "L": "....X.......X...", "3": "..........x.x.x." "............xxxx", "T": "x.......x.......", "s": "o.o.o.o.o.o.o.o."}
FILL = {"K": "x.......x...x...", "S": "....x.xxX.xxXXXX", "3": "x.x.....x.x.x.x.", "2": "..x.x..........."}
A, A_ = "Gm | Gm | Eb | F | Gm | Bb | Cm | D", "Am | Am | F | G | Am | C | Dm | E"
B, HOME = "Bb | F/A | Gm | Dm | Eb | Bb/D | Cm7 | F", "A | E/G# | F#m | C#m | D | A/C# | Bm7 | E"
W, Q, S = "Gm | Gm | Ab | Ab | Gm | Gm | Fm | D", "Gm | Ebmaj7 | Cm6 | D7 | Gm | Abmaj7 | Cm6 | D7", "Gm | Eb | F | Gm | Cm | Gm | Ab | D"
T1 = """G4:1.5 D5:.5 Bb5:2 | G5:.5 F5:.5 D5:3 | G5:1.5 Eb5:.5 Bb5:1 G5:1 | F5:.5 A5:.5 C6:3 | Bb5:1.5 A5:.5 G5:1 D5:1 | F5:.5 G5:.5 D5:1 Bb4:2 | C5:1 Eb5:1 G5:1.5 Eb5:.5 | D5:1 F#5:1 D5:1 r:1"""
T2 = """D5:1.5 G5:.5 D6:2 | Bb5:.5 C6:.5 G5:3 | Eb5:1.5 G5:.5 Bb5:1 Eb5:1 | C6:.5 Bb5:.5 A5:3 | D5:.5 G5:.5 Bb5:1.5 A5:.5 G5:1 | F5:1 Bb5:1 D5:2 | Eb5:.5 G5:.5 C6:1.5 Bb5:.5 G5:1 | A5:1 F#5:1 D5:1 r:1"""
T3 = """A4:1.5 E5:.5 C6:2 | A5:.5 G5:.5 E5:3 | A5:1.5 F5:.5 C6:1 A5:1 | G5:.5 B5:.5 D6:3 | C6:1.5 B5:.5 A5:1 E5:1 | G5:.5 A5:.5 E5:1 C5:2 | D5:1 F5:1 A5:1 D6:1 | B5:1 G#5:1 E5:2"""
BT = """D5:2 F5:1 Bb5:1 | A5:3 F5:1 | G5:1 Bb5:1 D6:1 Bb5:1 | A5:2 F5:1 D5:1 | Eb5:1.5 F5:.5 G5:1 Bb5:1 | F5:2 D5:2 | Eb5:1 G5:1 Bb5:1 G5:1 | A5:3 r:1"""
BH = """C#5:2 E5:1 A5:1 | G#5:3 E5:1 | F#5:1 A5:1 C#6:1 A5:1 | G#5:2 E5:1 C#5:1 | D5:1.5 E5:.5 F#5:1 A5:1 | E5:2 C#5:2 | D5:1 F#5:1 A5:1.5 F#5:.5 | G#5:1 B4:1 E5:2"""
CALL = """r:2 G5:.5 D5:1.5 | r:4 | r:1 G5:.5 Bb5:.5 G5:2 | r:3 F5:.5 A5:.5 | r:2 Bb5:.5 G5:1.5 | r:4 | r:1 Eb5:.5 G5:.5 C6:2 | A5:.5 F#5:.5 D5:3"""
TW = """r:4 | r:2 /D4:.5 /G4:.5 /Bb4:.5 /D5:.5 | r:4 | r:2 /C5:.5 A4:.5 F4:1 | r:4 | r:2.5 /F4:.5 /Bb4:1 | r:4 | r:3 /A4:.5 /F#4:.5"""
TW2 = """r:4 | r:2.5 /Bb4:.5 /G4:1 | r:4 | r:2 /F4:.5 /A4:.5 /C5:1 | r:4 | r:2 /D5:.5 /Bb4:.5 /F4:1 | r:4 | r:2 /D4:.5 /F#4:.5 /A4:.5 /C5:.5"""
TOWNG = """G4:.5 G4:.25 G4:.25 Bb4:.5 G4:.5 /D5:1 C5:.5 Bb4:.5 | /G4:2 r:.5 F4:.5 D4:1 | Ab4:.5 Ab4:.25 Ab4:.25 C5:.5 Ab4:.5 /Eb5:1 C5:.5 Ab4:.5 | /Bb4:.5 /Ab4:2.5 r:1 | G4:.5 G4:.25 G4:.25 D5:.5 Bb4:.5 /G5:1 F5:.5 D5:.5 | /Bb4:1.5 C5:.5 /G4:2 | F4:.5 Ab4:.5 C5:.5 F5:.5 /Ab5:1 F5:1 | /F#5:1 D5:.5 A4:.5 /D4:2"""
RIDE = """/G5:.5 G5:.25 G5:.25 A5:.5 Bb5:.5 /D6:1 Bb5:.5 G5:.5 | /Eb5:.5 G5:.5 /Bb5:1.5 A5:.25 G5:.25 Eb5:1 | F5:.5 F5:.25 F5:.25 A5:.5 C6:.5 /F6:1.5 Eb6:.5 | /D6:1 Bb5:.5 A5:.5 G5:2 | C5:.25 Eb5:.25 G5:.25 C6:.25 G5:.25 Eb5:.25 C5:.25 Eb5:.25 /G5:1 /C6:1 | /Bb5:.5 A5:.5 G5:.5 F5:.5 D5:1 G5:1 | /Ab5:1 C6:.5 Eb6:.5 /Eb6:.5 C6:.5 Ab5:1 | F#5:.5 A5:.5 C6:.5 D6:.5 /F#6:2"""
STAND = """r:2 D5:2 | G5:3 Bb5:1 | A5:1.5 G5:.5 Eb5:2 | F#5:1 A5:.5 F#5:.5 D5:2 | r:2 G5:1 Bb5:1 | C6:3 Ab5:1 | G5:1 Eb5:1 C5:1 Eb5:1 | D5:1 F#5:1 A5:2"""
STIR = """D6:.5 r:.5 Bb5:.5 r:.5 G5:1 r:1 | r:4 | C6:.5 r:.5 A5:.5 r:.5 G5:1 r:1 | r:3 F#5:.5 A5:.5 | D6:.5 r:.5 Bb5:.5 r:.5 D5:1 r:1 | r:2 Eb5:.5 r:.5 G5:1 | C6:.5 r:.5 A5:.5 r:.5 Eb5:1 r:1 | r:2 C6:.5 A5:.5 F#5:1"""
HN = """D4:4 | Bb3:2 D4:2 | Eb4:3 G4:1 | F4:2 A4:2 | G4:3 D4:1 | F4:2 D4:2 | Eb4:2 G4:2 | A4:2 F#4:2"""
HN2 = """E4:2 C4:2 | A3:2 E4:2 | F4:2 A4:2 | G4:1 B4:3 | C5:2 A4:2 | G4:2 E4:2 | F4:2 D4:2 | E4:1 G#4:1 B4:2"""
J = " | ".join
s = Song("The Horse Came Home Alone", 116, {
    "ld": track("A Voice, No Words", 54, mix=0), "wh": track("Somebody Whistling", 73, pan=-.1, mix=-2), "tp": track("Trumpet", 56, pan=.15, mix=-1), "ob": track("Oboe", 68, pan=.25, mix=-2), "gt": track("Twang Guitar", 28, pan=-.25, mix=-3), "ac": track("Nylon Guitar", 24, pan=.4, mix=-4),
    "hn": track("Horns", 60, pan=-.35, mix=-7), "ch": track("Choir", 52, mix=-6), "st": track("Strings", 48, pan=.1, mix=-5), "vb": track("Loose Stirrup", 11, pan=.45, mix=-8), "or": track("Church Organ", 18, pan=-.2, mix=-11), "bs": track("Bass", 32, mix=2), "dr": kit("Barn Kit", 0, gm=8)}, swing=.02, seed=1966, by="In the spirit of Ennio Morricone")
GAC = [("ac", "D.uuD.uuD.uuD.uu" "D.uuD.uuD.D.D.uu")]; PIC = [("ac", "R . 3 2 1 2 3 . || R . 2 3 1 . 2 3 || R 3 2 1 . 2 3 2 || R . 3 1 2 . 1 .")]
BB_ = "0:4:R 4:2:R 6:2:R 8:4:5 12:2:5 14:2:R || 0:4:R 4:2:R 6:2:5 8:4:R 12:2:3 14:2:A || 0:4:R 4:2:3 6:2:5 8:4:O 12:2:5 14:2:R || 0:4:R 4:4:3 8:4:5 12:2:5 14:2:A"; TWO = "0:6:R 8:6:5 || 0:6:R 8:4:5 12:4:A"
s.sec("Dust", A, drums=WALK, hold=[("or", 2, 43, 58, 58)], lead=("wh", CALL, 0, 70, False), vel=.7)
s.sec("Hooves", "Gm | Gm | Eb | F", drums=HOOF, bass=TWO, strum=GAC, lead=("gt", "/G4:1.5 /D4:.5 /G4:2 | r:2 /Bb4:.5 /A4:.5 /G4:1 | /Eb4:1.5 /G4:.5 /Bb4:2 | /A4:1 /F4:.5 /G4:.5 /A4:2", 0, 78, False), vel=.84)
s.sec("Head, whistled", A, drums=HOOF, fill=FILL, bass=TWO, strum=GAC, lead=[("gt", TW, 0, 70, False), ("wh", T1, 0, 88)], hold=[("st", 2, 55, 70, 54)], vel=.92)
s.sec("Head, for trumpet", A, drums=GAL, fill=FILL, bass=BB_, strum=GAC, lead=[("hn", HN, 0, 66, False), ("gt", TW2, 0, 66, False), ("tp", T2, 0, 92)], hold=[("st", 4, 55, 75, 76)], vel=1.02, crash=True)
s.sec("The empty saddle", B, pick=PIC, bass="0:15:R", lead=("ob", BT, 0, 84), hold=[("st", 3, 53, 72, 58)], vel=.78)
s.sec("The whole town comes out", W, drums=TOWN, fill=FILL, bass="0:3:R 3:1:R 4:4:5 8:3:R 11:1:R 12:4:5 || 0:3:R 3:1:R 4:4:3 8:4:5 12:2:3 14:2:A", comp=[("ch", "x..x..x.........", 4, 55, 74)], lead=[("gt", TOWNG, 0, 88, False), ("wh", "r:4 | r:2.5 D6:.5 Bb5:1 | r:4 | r:3 Eb6:.5 C6:.5 | r:4 | r:3 D6:1 | r:4 | r:3 A5:.5 D6:.5", 0, 70, False)], vel=.98, crash=True)
s.sec("Head, for a voice", A, drums=GAL, fill=FILL, bass=BB_, strum=GAC, lead=[("hn", HN.replace("D4:4", "G4:2 D4:2"), 0, 70, False), ("ld", T1.replace("D5:1 F#5:1 D5:1 r:1", "F#5:1 A5:1 D5:2"))], hold=[("st", 4, 55, 77, 78), ("ch", 4, 53, 72, 70)], vel=1.05, crash=True)
s.sec("The yard goes quiet", Q, drums=STILL, hold=[("or", 3, 48, 67, 60)], lead=[("vb", STIR, 0, 60, False), ("tp", STAND, 0, 74)], bass="0:14:R", vel=.7)
s.sec("An old man saddles up", S, drums=BIG, fill=FILL, bass=BB_, strum=GAC, comp=[("ch", "x.......x..x....", 4, 55, 74)], lead=("gt", RIDE, 0, 94, False), hold=[("st", 3, 55, 74, 66)], vel=1.02, crash=True)
s.sec("Head, at a gallop", f"{A} | {A_}", drums=BIG, fill=FILL, bass=BB_, strum=GAC, lead=[("hn", HN + " | " + HN2, 0, 76, False), ("tp", J(["r:4", "r:2 G5:1 D5:1", "r:4", "r:2 F5:1 A5:1", "r:4", "r:3 F5:1", "r:4", "r:2 A5:1 D6:1", "r:4", "r:1 C6:1 B5:1 A5:1", "r:4", "r:1 G5:1 B5:1 G5:1", "r:4", "r:2 G5:1 E5:1", "r:4", "B4:1 E5:1 G#5:2"]), 0, 84, False), ("ld", T1.replace("D5:1 F#5:1 D5:1 r:1", "D5:1 F#5:1 A5:2") + " | " + T3)], hold=[("st", 4, 57, 79, 84), ("ch", 4, 55, 74, 80)], vel=1.11, crash=True)
s.sec("Two horses at the gate", HOME, pick=PIC, bass="0:15:R", drums={"X": WALK["X"]}, lead=[("vb", "r:3 E5:1 | r:4 | r:3 C#6:1 | r:4 | r:3 F#5:1 | r:3 A5:1 | r:4 | r:3 G#5:1", 0, 50, False), ("ob", BH, 0, 80)], hold=[("st", 3, 52, 71, 60)], vel=.76)
s.end("A", ("ac", "st"), 7)
s.own_drums = True; s.drums_over = -2; s.space = 1.3; s.feel = "rock"; s.ride = {"The yard goes quiet": -1, "Head, at a gallop": 1}
s.tag = "instrumental, no singing, western film music, whistle, trumpet, wordless soprano"; s.wet = .24
