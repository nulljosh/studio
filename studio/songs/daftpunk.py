from band import Song, track, kit
# The power came back but nobody set the clock on the VCR. It says midnight, so it is. The bell that blinks on two and four runs all the way through.
K4 = "x...x...x...x..."
TICK = {"B": "....x.......x...", "K": "................" "................" "x...............", "s": "..o...o...o...o."}
D0 = {"K": K4, "B": "....o.......o...", "H": "..x...x...x...x." "..x...x...x..xx."}
D1 = {"K": K4, "L": "....X.......X...", "O": "..x...x...x...x.", "H": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.xrx.xx" "x.xxx.xxx.xxx.xx" "x.xxx.xxx.xxxrx."}
D2 = {"K": K4 + K4 + K4 + "x...x...x..xx...", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X..g....X.xx", "L": "....x.......x...", "O": "..x...x...x...x.", "T": "x.xxx.xxx.xxx.xx", "H": "xxxxxxxxxxxxxxxx"}
D3 = {**D2, "1": "................" "..........x.x..." "................" "........x..x..x.", "3": "................" "................" "......x..x......" "..............x."}
BUILD = {"S": "x...x...x...x..." "x.x.x.x.x.x.x.x." "xxxxxxxxxxxxxxxx" "rrrrrrrrtttt....", "K": K4 + K4 + "x.x.x.x.x.x.x.x." "................"}
FILL = {"K": "x...x...x.......", "S": "....X..x.xX.XXrX", "O": "..x...x."}; STOP = {"K": "x...x...x.......", "L": "....X.......X.x."}
VC, CC, BC = "Gm9 | Gm9 | Ebmaj7 | Ebmaj7 | Cm9 | Cm9 | D7sus4 | D7", "Ebmaj7 | F6 | Dm7 | Gm7 | Ebmaj7 | F6 | Cm9 | D7#9", "Ebmaj9 | Dm7 | Cm9 | Bbmaj7 | Ebmaj9 | F6 | Gm9 | D7sus4"
V1 = """D5:.5 D5:.25 Bb4:.25 D5:.5 F5:.5 D5:.5 r:1.5 | D5:.5 D5:.25 Bb4:.25 A4:.5 D5:1 r:1.5 | G4:.25 Bb4:.25 D5:.5 r:.5 G4:.25 Bb4:.25 Eb5:.5 D5:.5 r:1 | G5:.5 Eb5:.5 G5:.5 F5:.25 Eb5:.75 r:1.5 |
 Eb5:.5 Eb5:.25 D5:.25 Eb5:.5 G5:.5 r:2 | Eb5:.5 Eb5:.25 D5:.25 C5:.5 Bb4:1 r:1.5 | r:.5 C5:.25 D5:.25 G5:.5 D5:.5 C5:.5 D5:.5 r:1 | r:.5 D5:.25 D5:.25 F#5:.5 A5:.5 D5:1 r:1"""
V2 = """G5:.5 F5:.25 D5:.25 F5:.5 G5:.5 D5:.5 r:1.5 | G5:.5 F5:.25 D5:.25 Bb4:.5 D5:1 r:1.5 | Bb4:.25 D5:.25 G5:.5 r:.5 Bb4:.25 D5:.25 G5:.5 Eb5:.5 r:1 | Bb5:.5 r:.5 G5:.25 F5:.25 Eb5:.5 G5:1 r:1 |
 G5:.5 G5:.25 Eb5:.25 G5:.5 Bb5:.5 G5:.5 r:1.5 | G5:.5 G5:.25 Eb5:.25 D5:.5 C5:1 r:1.5 | r:.5 G5:.25 G5:.25 A5:.5 G5:.5 C6:.5 A5:.25 G5:.75 r:.5 | r:.5 A5:.25 A5:.25 C6:.5 A5:.5 F#5:1 r:1"""
C1 = """r:.5 G5:.5 Bb5:.5 G5:.5 Bb5:.5 D6:1 r:.5 | r:1 C6:.5 A5:.5 C6:1 r:1 | r:.5 D5:.25 F5:.25 A5:.5 F5:.5 A5:.5 C6:1 A5:.5 | r:.5 F5:.25 G5:.25 Bb5:.5 F5:.5 D5:1.5 r:.5 |
 r:.5 Bb5:.5 D6:.5 Bb5:.5 G5:.5 D6:1 r:.5 | r:1 A5:.5 C6:.5 D6:1 r:1 | r:.5 Eb5:.25 G5:.25 Bb5:.5 G5:.5 D6:.5 C6:1 Bb5:.5 | r:.5 A5:.5 F#5:.5 C6:.5 A5:1.5 r:.5"""
C2 = """r:.5 D5:.5 G5:.5 Bb5:.5 G5:.5 Bb5:1 r:.5 | r:1 A5:.5 F5:.5 A5:1 r:1 | r:.5 F5:.25 A5:.25 C6:.5 A5:.5 F5:.5 A5:1 C6:.5 | r:.5 D5:.25 F5:.25 G5:.5 Bb5:.5 G5:1.5 r:.5 |
 r:.5 G5:.5 Bb5:.5 D6:.5 Bb5:.5 G5:1 r:.5 | r:1 C6:.5 D6:.5 A5:1 r:1 | r:.5 G5:.25 Bb5:.25 C6:.5 Bb5:.5 G5:.5 Bb5:1 D6:.5 | r:.5 F#5:.5 A5:.5 D6:.5 C6:.5 A5:1 r:.5"""
BR = "G5:1 Bb5:1 G5:1 r:1 | A5:1 C6:1 A5:1 r:1 | Eb5:.5 G5:.5 Bb5:.5 r:.5 Eb5:.5 G5:.5 D6:1 | F5:1 Bb5:1 F5:1 r:1 | Bb5:1 D6:1 Bb5:1 r:1 | A5:1 C6:1 D6:1 r:1 | r:.5 D5:.25 D5:.25 G5:.5 F5:.5 A5:.5 Bb5:1 G5:.5 | C6:1 A5:1 G5:1.5 r:.5"
TB = """D6:.75 Bb5:.25 G5:.5 Bb5:.5 D6:.5 Eb6:.5 D6:1 | C6:.75 A5:.25 F5:.5 A5:.5 C6:1 r:1 | A5:.25 C6:.25 D6:.5 C6:.5 A5:.5 F5:.5 D5:.5 F5:.5 A5:.5 | G5:.5 Bb5:.5 D6:.5 F6:1 D6:.5 r:1 |
 Eb6:.75 D6:.25 Bb5:.5 G5:.5 Bb5:.5 D6:.5 G6:1 | F6:.75 D6:.25 C6:.5 A5:.5 C6:1 r:1 | Eb6:.25 D6:.25 C6:.5 Bb5:.5 G5:.5 Eb5:.5 G5:.5 Bb5:.5 D6:.5 | C6:.5 A5:.5 F#5:.5 A5:.5 D6:1.5 r:.5"""
TB2 = """r:.5 G5:.25' G5:.25' Bb5:.5 r:.5 D6:.5 Bb5:.25 G5:.25 Bb5:.5 r:.5 | r:.5 A5:.25' A5:.25' C6:.5 r:.5 D6:.5 C6:.25 A5:.25 F5:.5 r:.5 | r:.5 F5:.25' F5:.25' A5:.5 r:.5 C6:.5 A5:.25 F5:.25 D5:.5 r:.5 | r:.5 D5:.25' F5:.25' G5:.5 r:.5 Bb5:.5 D6:.25 F6:.25 D6:.5 r:.5 |
 r:.5 Bb5:.25' Bb5:.25' D6:.5 r:.5 Eb6:.5 D6:.25 Bb5:.25 G5:.5 r:.5 | r:.5 C6:.25' C6:.25' D6:.5 r:.5 F6:.5 D6:.25 C6:.25 A5:.5 r:.5 | r:.5 G5:.25' Bb5:.25' C6:.5 r:.5 D6:.5 Eb6:.25 D6:.25 C6:.5 r:.5 | F#5:.5 A5:.5 C6:.5 D6:.5 F6:.5 D6:.5 C6:.5 A5:.5"""
def blink(*n): return " | ".join(f"r:1 {a}:.5' r:1.5 {a}:.5' r:.5" for a in n)
s = Song("Still Blinking Twelve", 118, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Robot Voices", 53, pan=.25, mix=-5), "g1": track("Disco Guitar", 28, pan=-.5, mix=-5), "sy": track("Talking Synth", 81, pan=.1, mix=-8), "vb": track("Clock Light", 11, pan=.5, mix=-9), "ep": track("Electric Piano", 4, pan=.3, mix=-6),
    "pd": track("Pad", 90, mix=-11), "st": track("Synth Strings", 50, pan=-.1, mix=-9), "bs": track("Synth Bass", 38, mix=2), "dr": kit("Roots Kit", -5, gm=25)}, swing=.06, seed=1997, by="In the spirit of Daft Punk")
G1, G2 = [("g1", "..u.u..u..u.uu.u" "..u.u..u.uu.u.u.", 5)], [("g1", "u.uu.u.uu.uu.u.u" "u.uu.u.uu.u.uuuu", 5)]; E1, E2 = [("ep", "..x..x....x..x.." "..x..x....x.x...", 4, 57, 77)], [("ep", "x..x..x...x..x.." "x..x..x..x..x.x.", 4, 57, 79)]
BV = "0:2:R! 3:1:R 4:1:O 6:2:R 9:1:7 10:2:O 14:2:5 || 0:2:R! 3:1:R 4:1:O 7:1:5 8:2:7 11:1:5 12:2:3 14:2:A || 0:2:R! 2:1:O 4:2:R 6:1:O 9:1:5 10:2:7 13:1:O 14:2:R || 0:2:R! 3:1:R 6:2:5 8:2:R 10:1:O 12:2:7 14:2:A"
BC2 = "0:2:R! 2:2:O 4:2:R 6:2:O 8:2:R 10:2:O 12:2:5 14:2:O || 0:2:R! 2:2:O 4:2:R 7:1:O 8:2:3 10:2:O 12:2:5 14:2:A || 0:2:R! 2:2:O 4:2:5 6:2:O 8:2:R 11:1:O 12:2:3 14:2:5 || 0:2:R! 2:2:O 4:2:R 6:2:O 8:2:7 10:2:5 12:2:3 14:2:A"
s.sec("The power comes back", "Gm9 | Gm9 | Ebmaj7 | D7sus4", drums=TICK, lead=[("vb", blink("D6", "D6", "D6", "D6"), 0, 72, False), ("ep", "r:2.5 G4:.25' Bb4:.25' D5:1 | r:2.5 A4:.25' Bb4:.25' F5:1 | r:2.5 G4:.25' Bb4:.25' D5:1 | G4:.5' A4:.5' C5:.5' D5:2.5", 0, 70, False)], hold=[("pd", 4, 52, 72, 50)], vel=.78)
s.sec("Kick", "Gm9 | Gm9 | Ebmaj7 | D7sus4", drums=D0, fill=STOP, bass=BV, strum=[("g1", "..u.u..u..u.uu.u" "..u.u..u.uu.u.u.", 5)], lead=("vb", blink("D6", "D6", "D6", "C6"), 0, 66, False), vel=.88)
s.sec("Verse 1", VC, drums=D1, fill=STOP, bass=BV, strum=G1, lead=[("vb", blink("D6", "D6", "D6", "D6", "D6", "D6", "D6", "D6"), 0, 52, False), ("ld", V1)], vel=.9, words="""Power went out Sunday
Power came back on
Fixed the lamp, fixed the heating
One thing is still wrong
VCR's flashing
Doesn't know the date
Every time I look up
Nobody is late""")
HOOK = "It's still blinking twelve\nBlinking twelve\nIn my front room it's midnight\nAnd it suits me well\nIt's still blinking twelve\nBlinking twelve\nWe can dance until morning\nMorning can't tell"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=BC2, strum=G2, comp=E1, lead=("ld", C1), harm=("bv", 88), hold=[("st", 3, 58, 77, 62)], vel=1.0, crash=True, words=HOOK)
s.sec("Talking synth", CC, drums=D2, fill=STOP, bass=BC2, strum=G1, comp=E1, lead=("sy", TB2, 0, 86, False), hold=[("pd", 4, 52, 74, 58)], vel=.99, crash=True)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=BV, strum=G1, comp=[("ep", "x...............", 4, 55, 76)], lead=[("sy", "r:3 D6:.25' F6:.25' D6:.5' | r:4 | r:3 Bb5:.25' D6:.25' Eb6:.5' | r:4 | r:3 Eb6:.25' D6:.25' C6:.5' | r:4 | r:4 | r:3 D6:.5' C6:.5'", 0, 66, False), ("ld", V2)], vel=.94, words="""Neighbour came to see us
Asked me for the time
Took one look at the telly
Said, your clock's like mine
Now there's twenty people
Shoes along the wall
Someone went and brought their own
Blinking in the hall""")
s.sec("Hook 2", CC, drums=D2, fill=FILL, bass=BC2, strum=G2, comp=E2, lead=("ld", C2), harm=("bv", 92), hold=[("st", 3, 60, 79, 68)], vel=1.03, crash=True, words=HOOK)
s.sec("Don't set it", BC, drums={"B": "....x.......x..."}, bass="0:14:R", comp=[("ep", "x.......x.......", 4, 55, 76)], lead=[("vb", blink("D6", "D6", "D6", "D6", "D6", "D6", "D6", "D6"), 0, 60, False), ("ld", BR)], harm=("bv", 78), hold=[("pd", 4, 52, 74, 74)], vel=.76, words="""Don't set it
Don't set it
You know how, I know how
Don't set it
Leave it on
Leave it on
Little longer at midnight
Leave it on""")
s.sec("Build", "Ebmaj9 | F6 | Gm9 | D7sus4", drums=BUILD, bass="0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R", lead=("sy", "G5:.5' Bb5:.5' D6:.5' Bb5:.5' G5:.5' Bb5:.5' D6:.5' F6:.5' | A5:.5' C6:.5' D6:.5' C6:.5' A5:.5' C6:.5' D6:.5' F6:.5' | Bb5:.25' D6:.25' G5:.25' D6:.25' Bb5:.25' D6:.25' G5:.25' D6:.25' A5:.25' D6:.25' G5:.25' D6:.25' Bb5:.25' D6:.25' F6:.25' D6:.25' | G6:3 r:1", 0, 80, False), hold=[("pd", 4, 52, 76, 70), ("st", 3, 60, 79, 66)], vel=.94)
s.sec("Hook 3", CC, drums=D3, fill=FILL, bass=BC2, strum=G2, comp=E1, lead=[("sy", TB2, 0, 62, False), ("ld", C1)], harm=("bv", 96), hold=[("st", 4, 57, 79, 74)], vel=1.08, crash=True, words=HOOK)
s.sec("Solo over midnight", CC, drums=D3, fill=STOP, bass=BV, strum=G2, comp=E2, lead=("sy", TB, 0, 94), hold=[("st", 4, 57, 79, 66)], vel=1.06, crash=True)
s.sec("Hook 4", CC, drums=D3, fill=FILL, bass=BC2, strum=G2, comp=E2, lead=[("vb", blink("G6", "F6", "F6", "D6", "G6", "F6", "Eb6", "D6"), 0, 70, False), ("ld", C2.replace("r:.5 D5:.5 G5:.5 Bb5:.5 G5:.5 Bb5:1", "r:.5 Bb5:.5 G5:.5 Bb5:.5 D6:.5 Bb5:1"))], harm=("bv", 98), hold=[("st", 4, 57, 80, 78)], vel=1.1, crash=True, words="""It's still blinking twelve
Blinking twelve
In my front room it's midnight
And it suits me well
It's still blinking twelve
Blinking twelve
Somebody pressed record, now
Midnight's on the shelf""")
s.sec("Everyone goes home", "Gm9 | Ebmaj7 | Cm9 | D7sus4", drums=TICK, bass="0:2:R! 3:1:R 6:2:R || 0:2:R! 3:1:R", lead=[("vb", blink("D6", "D6", "D6", "D6"), 0, 66, False), ("bv", "r:1 A5:1 D5:2 | r:1 G5:1 D5:2 | r:1 G5:1 Eb5:2 | A5:1 G5:3", 0, 66)], vel=.74, words="(spoken) What time is it?\nTwelve")
s.end("Gm9", ("ep", "pd"), 5)
s.own_drums = True; s.drums_over = 1; s.space = .6; s.ride = {"Don't set it": -1, "Hook 4": 1}
s.feel = "pop"; s.tag = "singing, robotic, vocoder, smooth, disco"; s.wet = .1
