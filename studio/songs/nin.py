from band import Song, track, kit
# An office shredder that eats a whole marriage one sheet at a time, and a man on the carpet with a roll of tape. A machine beat, a rude synth bass, guitars like a power tool, and one piano that nobody oiled.
D1 = {"K": "x.....x...x....." "x.....x.x......." "x.....x...x....." "x..x..x.......x.", "L": "....x.......x...", "s": "o.ooo.o.o.ooo.oo", "X": "..............x." "...x............" "......x........." "...........x...."}
D2 = {"K": "x.....x...x....." "x..x..x.x.....x.", "S": "....X.......X...", "H": "x.xxx.x.x.xxx.xx" "x.xxx.x.xxx.x.x.", "L": "....x.......x...", "X": "..............x." "...x......x....."}
D3 = {"K": "x..xx.x.x..x..x." "x..xx.x...x.x..." "x..xx.x.x..x..x." "x.x.x...x.xxx...", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X..X....X.XX", "O": "x...x...x...x...", "L": "....X.......X..."}
MOT = {"3": "x..x..x.x..x..x." "x..x..x.x.x.xxxx", "2": "......x.......x." "..........x.....", "S": "....X.......X...", "K": "x...x...x...x...", "s": "xxxxxxxxxxxxxxxx"}
FILL = {"K": "x...x...x.x.x.x.", "S": "....X...XxXxqqqq", "3": "......x.x...x..."}
IC, V1C, V2C, CC = "Cm | Cm | Db | Db", "Cm | Cm | Db | Db | Cm | Cm | Fm | G", "Cm | Cm | Db | Db | Cm | Ab | Fm | G", "Cm | Eb | Ab | Db | Cm | Eb | Fm | G"
MC, V3C = "Cm | Db | Cm | Db | Fm | Db | Cm | G", "Abmaj7 | Eb/G | Fm | Cm | Abmaj7 | Eb/G | Db | G"
V1 = """r:1 C4:.5 C4:.5 Eb4:.5 C4:.5 G4:.5 F4:.5 | Eb4:1 C4:1 r:2 | r:1 F4:.5 F4:.5 Ab4:.5 F4:.5 Db4:1 | F4:.5 Db4:1.5 r:2 | r:.5 G4:.5 G4:.5 F4:.5 Eb4:.5 G4:.5 C5:.5 G4:.5 | Eb4:1 r:3 | r:1 Ab4:.5 Ab4:.5 C5:.5 Ab4:.5 F4:1 | D4:.5 G4:1.5 r:2"""
V2 = """C5:.5 C5:.5 G4:.5 Eb4:.5 G4:1 r:1 | r:.5 F4:.5 Eb4:1 C4:1 r:1 | r:.5 Db4:.5 F4:.5 Ab4:.5 Db5:1 Ab4:1 | F4:1 Db4:2 r:1 | r:1 C5:.5 C5:.5 Eb5:1 D5:.5 C5:.5 | C5:.5 Ab4:.5 Eb4:1 r:2 | r:.5 F4:.5 Ab4:.5 C5:.5 Ab4:1 F4:.5 F4:.5 | G4:1 B4:2 r:1"""
V3 = """r:1 Eb4:.5 Eb4:.5 G4:1 Eb4:.5 C4:.5 | r:.5 F4:.5 G4:1 Eb4:1 r:1 | r:1 C4:.5 C4:.5 F4:1 Ab4:.5 F4:.5 | G4:1 Eb4:2 r:1 | r:1 C5:.5 C5:.5 Eb5:1 C5:.5 Ab4:.5 | Bb4:.5 G4:.5 Eb5:2 r:1 | Db5:.5 Db5:.5 F5:1 Db5:.5 Ab4:.5 F4:1 | G4:3 r:1"""
C1 = """C5:.5 Eb5:.5 C5:1 G4:1 r:1 | Bb4:.5 Eb5:.5 G5:1 Eb5:1 r:1 | C5:.5 Eb5:.5 Ab5:1 Eb5:.5 C5:.5 Eb5:1 | F5:3 r:1 | G5:.5 F5:.5 Eb5:1 C5:1 r:1 | G5:.5 F5:.5 Eb5:1 Bb4:1 r:1 | Ab5:.5 G5:.5 F5:1 C5:.5 Ab4:.5 C5:1 | D5:3 r:1"""
C2 = """G5:.5 G5:.5 C6:1 G5:1 r:1 | G5:.5 G5:.5 Bb5:1 G5:1 r:1 | Ab5:.5 G5:.5 Ab5:1 C6:.5 Ab5:.5 Eb5:1 | Ab5:3 r:1 | Eb5:.5 G5:.5 C6:1 Eb5:1 r:1 | Bb5:.5 G5:.5 Eb5:1 G5:1 r:1 | C6:.5 Ab5:.5 F5:1 Ab5:.5 F5:.5 C5:1 | B5:3 r:1"""
# the machine: one bar chews, the next bar swallows
M1 = "C4:.25 C4:.25 r:.5 C4:.5 Db4:.5 r:.5 C4:.25 C4:.25 Bb3:.5 G3:.5 | C4:.25 C4:.25 r:.5 C4:.5 Eb4:.5 Db4:.5 r:.5 C4:1"
M2 = "Db4:.25 Db4:.25 r:.5 Db4:.5 F4:.5 r:.5 Db4:.25 Db4:.25 C4:.5 Ab3:.5 | Db4:.25 Db4:.25 r:.5 Db4:.5 E4:.5 F4:.5 r:.5 Db4:.5 C4:.5"
M3 = "F4:.25 F4:.25 r:.5 F4:.5 Ab4:.5 r:.5 F4:.25 F4:.25 Eb4:.5 C4:.5 | G3:.25 G3:.25 r:.5 G3:.5 Ab3:.5 B3:.5 r:.5 D4:.5 F4:.5"
a, b, c, d = *M1.split(" | "), *M2.split(" | "); e, f = M3.split(" | "); MM = " | ".join([a, c, b, d, e, c, a, f])
M4 = "r:2 G4:.25 F4:.25 Eb4:.5 C4:1 | r:4 | r:2.5 F4:.25 Ab4:.25 Db4:1 | r:4 | r:2 C5:.25 Bb4:.25 G4:.5 Eb4:1 | r:4 | r:3 Ab4:.5 F4:.5 | r:2 D4:.5 F4:.5 G4:1"
SAW = """/C5:1 /Db5:1 /C5:.5 Bb4:.5 G4:1 | /F5:2 Db5:.5 Ab4:.5 F4:1 | r:.5 /Eb5:.5 G5:.5 Eb5:.5 /C6:2 | /Ab5:.5 F5:.5 Db5:1 /F5:1.5 E5:.5 | /Ab5:1.5 F5:.5 /C6:1 Ab5:1 | F5:.25 Ab5:.25 Db6:.5 /Db6:1 Ab5:.5 F5:.5 Db5:1 | /G5:1 Eb5:.5 C5:.5 G5:.25 F5:.25 Eb5:.5 C5:1 | /D5:1 F5:1 /B5:2"""
P1 = "r:1 G5:.5 Eb5:.5 r:2 | r:4 | r:1 Ab5:.5 F5:.5 r:1 E5:1 | r:4 | r:1 G5:.5 C6:.5 r:2 | r:3 Ab5:.5 G5:.5 | r:4 | r:1 F5:.5 D5:.5 B4:2"
s = Song("Feed It Slowly", 104, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-6), "sy": track("Machine Synth", 81, pan=-.25, mix=-7), "pn": track("Old Piano", 1, pan=.25, mix=-4), "fz": track("Power Tool Guitar", 30, pan=-.6, mix=-4), "g2": track("Second Guitar", 29, pan=.6, mix=-6),
    "so": track("Lead Saw", 30, pan=.1, mix=-3), "st": track("Cold Strings", 50, pan=.2, mix=-9), "pd": track("Hum", 90, mix=-13), "bs": track("Synth Bass", 38, mix=2), "dr": kit("Roots Kit", -9, gm=25)}, swing=0, seed=1989, by="In the spirit of Nine Inch Nails")
B1 = "0:1:R 2:1:R 3:1:R 6:2:R 10:1:R 11:1:R 14:1:O || 0:1:R 2:1:R 3:1:R 6:2:O 8:1:R 12:2:5 14:2:A"
B2 = "0:2:R 2:1:R 3:1:R 4:2:O 6:2:R 8:2:R 10:1:R 11:1:R 12:2:O 14:2:A || 0:2:R 2:1:R 3:1:R 4:2:5 6:2:R 8:2:O 10:1:R 11:1:R 12:2:5 14:2:A || 0:2:R 2:1:R 3:1:R 4:2:O 6:2:3 8:2:R 10:1:R 11:1:R 12:2:3 14:2:A"
LOUD = [("fz", "D..mD.m.D..mD.D." "D..mD.m.D.mmD.D."), ("g2", "D.....D...D....." "D.....D.D.....D.")]; GATE = [("fz", "m.mm..m.m.mm..mm" "m.mm..m.D...m.mm")]
s.sec("Plug it in", IC, drums={"s": "o.ooo.o.o.ooo.oo", "X": D1["X"]}, lead=("sy", f"{M1} | {M2}", 0, 66, False), hold=[("pd", 3, 48, 67, 60)], vel=.72)
s.sec("Intro", IC, drums=D1, bass=B1, lead=[("sy", f"{M1} | {M2}", 0, 74, False), ("pn", "r:4 | r:2 G5:.5 F5:.5 Eb5:1 | r:4 | r:2 Ab5:.5 F5:.5 E5:1", 0, 58, False)], vel=.84)
s.sec("Verse 1", V1C, drums=D1, bass=B1, lead=[("sy", M4, 0, 56, False), ("ld", V1)], vel=.82, words="""There's a shredder in the back room
With a red light and a grin
It says one sheet at a time, please
So I put the whole week in""")
s.sec("Verse 2", V2C, drums=D2, fill=FILL, bass=B1, strum=GATE, lead=[("pn", P1, 0, 60, False), ("ld", V2)], vel=.88, words="""I put in the lease we both signed
And the photo from the pier
It has eaten every birthday
And the better half of the year""")
HOOK = "Feed it slowly, feed it slowly\nWatch it pull you by the sleeve\nFeed it slowly, feed it slowly\nIt says thank you when you leave"
CH = dict(drums=D3, fill=FILL, bass=B2, strum=LOUD, harm=("bv", 84), crash=True)
s.sec("Chorus 1", CC, lead=("ld", C1), hold=[("st", 3, 55, 75, 72)], vel=1.04, words=HOOK, **CH)
s.sec("The motor", MC, drums=MOT, fill=FILL, bass=B2, strum=[("g2", "D.....D...D....." "D.....D.D.....D.")], lead=[("sy", MM, 0, 86, False), ("so", SAW, 0, 90, False)], vel=1.0, crash=True)
s.sec("Verse 3", V3C, comp=[("pn", "x...........x..." "x.......x.......", 3, 55, 72, 1)], hold=[("pd", 3, 50, 69, 56)], lead=("ld", V3), vel=.72, words="""Now I'm sitting on the carpet
With the tape and the desk light
There's a strip that has your left eye
I've been looking for the right""")
s.sec("It hums unplugged", "Fm | Db | Ab | G", drums={"K": "x...x...x...x..." "x...x...x...x..." "x...x...x...x..." "x.x.x.x.x.x.x.x.", "s": "xxxxxxxxxxxxxxxx", "S": "................" "................" "........x.x.x.x." "x.x.x.x.xxxxXXXX"}, bass="0:1:R 2:1:R 4:1:R 6:1:R 8:1:R 10:1:R 12:1:R 14:1:R", strum=GATE, hold=[("st", 4, 55, 77, 78)], lead=("pn", "Ab5:1 G5:1 F5:2 | F5:1 E5:1 Db5:2 | Eb5:1 G5:1 Ab5:2 | B5:1 Ab5:1 G5:2", 0, 72, False), vel=.88, words="(spoken) I pulled the plug out. It still hums")
s.sec("Chorus 2", CC, 2, lead=[("pn", " | ".join(["r:4"] * 8) + " | r:3 G5:1 | r:3 Bb5:1 | r:4 | F5:1 Ab5:1 Db6:2 | r:3 Eb5:1 | r:3 G5:1 | r:4 | B5:1 G5:1 D5:2", 0, 78, False), ("ld", C1 + " | " + C2)], hold=[("st", 4, 55, 79, 80)], vel=1.1, words=HOOK + """
Tape it slowly, tape it slowly
Put the water by the sky
Tape it slowly, tape it slowly
That's your hand. You're waving hi""", **CH)
s.sec("One strip left", "Abmaj7 | Eb/G | Db | Cm", hold=[("pd", 3, 50, 69, 54)], drums={"s": "o.ooo.o.o.ooo.oo" "o.ooo.o.o......." "o.o............." "................"}, lead=("pn", "Eb5:.5 Eb5:.5 G5:1 Eb5:.5 C5:1.5 | r:.5 F5:.5 G5:1 Eb5:2 | Ab5:.5 F5:.5 E5:1 F5:1 Db5:1 | Eb5:1 C5:3", 0, 62, False), vel=.68)
s.end("Cm", ("pn", "pd"), 6)
s.own_drums = True; s.drums_over = 1; s.space = .7; s.feel = "rock"; s.ride = {"Verse 1": -1, "Verse 3": -1, "Chorus 2": 1}
s.tag = "singing, close and bitter, industrial rock, whisper to shout"; s.wet = .12
