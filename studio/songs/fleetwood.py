from band import Song, track, kit
# Two people who have split up, driving to the same place in separate cars. The bass and the toms never let go.
D1 = {"K": "x.....x.x.......", "S": "....X.......X...", "H": "x.o.x.o.x.o.x.o.", "s": "x.xxx.xxx.xxx.xx"}
D2 = {"K": "x.....x.x.....x." "x.....x.x..x...." "x.....x.x.....x." "x..x..x.x.......", "S": "....X.......X..g" "....X.......X..." "....X..g....X..." "....X.......X.g.", "H": "x.x.x.x.x.x.x.x.", "O": "..............x." "................" "..............x." "................", "T": "....x.......x..."}
TOM = {"K": "x...x...x...x...", "3": "x..x..x...x.x..." "x..x..x...x...x." "x..x..x...x.x..." "x..x..x..xx.x.x.", "s": "..x...x...x...x."}
FILL = {"K": "x.....x.x.......", "S": "....X.....X.X...", "1": "........x.......", "3": ".............xXX"}
VC, CC = "Em7 | D | Cmaj7 | Em7 | Em7 | D | Cmaj7 | D", "Cmaj7 | D | Bm7 | Em7 | Cmaj7 | D | G | D"
VA = """r:.5 E4:.5 G4:.5 A4:.5 B4:1 A4:1 | F#4:1 D4:2 r:1 | r:.5 E4:.5 G4:.5 G4:.5 B4:1 A4:.5 G4:.5 | B4:2 r:2 | r:.5 G4:.5 B4:.5 B4:.5 D5:1 B4:1 | A4:1 F#4:2 r:1 | r:.5 E4:.5 G4:.5 A4:.5 B4:1 C5:.5 B4:.5 | A4:2 r:2"""
VB = """r:.5 B4:.5 B4:.5 D5:.5 E5:1 D5:1 | A4:1 F#4:2 r:1 | r:.5 C5:.5 B4:.5 C5:.5 E5:1 D5:.5 C5:.5 | B4:2 r:2 | r:.5 E5:.5 D5:.5 B4:.5 G4:1 B4:1 | D5:1 A4:2 r:1 | r:.5 C5:.5 B4:.5 A4:.5 G4:1 E4:.5 G4:.5 | F#4:2 r:2"""
VX = """r:.5 G4:.5 E4:.5 G4:.5 B4:1 G4:1 | A4:1 D4:2 r:1 | r:.5 G4:.5 E4:.5 G4:.5 C5:1 B4:.5 G4:.5 | E4:2 r:2 | r:.5 B4:.5 G4:.5 B4:.5 E5:1 D5:1 | F#4:1 A4:2 r:1 | r:.5 C5:.5 C5:.5 B4:.5 E5:1 C5:.5 B4:.5 | D5:2 r:2"""
C1 = """E5:1 D5:.5 B4:1 G4:1 r:.5 | A4:.5 B4:.5 A4:1 F#4:1 r:1 | D5:1 D5:.5 B4:1 F#4:1 r:.5 | G4:.5 A4:.5 B4:2 r:1 | E5:1 D5:.5 E5:1 G5:1 r:.5 | F#5:.5 E5:.5 D5:1 A4:1 r:1 | B4:1 D5:.5 G5:1 D5:1 r:.5 | A4:.5 B4:.5 A4:2 r:1"""
C2 = """G5:1 E5:.5 G5:1 B5:1 r:.5 | A5:.5 F#5:.5 A5:1 D5:1 r:1 | F#5:1 D5:.5 F#5:1 B5:1 r:.5 | G5:.5 F#5:.5 E5:2 r:1 | G5:1 E5:.5 C5:1 E5:1 r:.5 | D5:.5 F#5:.5 A5:1 F#5:1 r:1 | G5:1 B5:.5 D6:1 B5:1 r:.5 | A5:.5 B5:.5 A5:2 r:1"""
SOLO = """/B5:2 A5:.5 G5:.5 E5:1 | F#5:1 A5:1 D5:2 | /E5:.5 G5:.5 B5:1 C6:1 B5:1 | G5:3 r:1 | E5:.25 G5:.25 A5:.25 B5:.25 D6:1 B5:1 A5:1 | /A5:1.5 F#5:.5 D5:1 F#5:1 | /G5:1 E6:1.5 D6:.5 B5:1 | A5:4"""
AN = "r:4 | r:2.5 A5:.5 F#5:.5 D5:.5 | r:4 | r:2.5 B5:.5 G5:.5 E5:.5 | r:4 | r:2.5 D5:.5 F#5:.5 A5:.5 | r:4 | r:2 A5:.5 B5:.5 D6:1"
BV = "0:3:R 3:1:R 4:2:O 6:2:7 8:3:R 11:1:5 12:2:7 14:2:O || 0:3:R 3:1:R 4:2:5 6:2:R 8:4:R 12:2:5 14:2:A"
BC = "0:4:R 4:2:5 6:2:O 8:2:R 10:2:3 12:4:5 || 0:4:R 4:2:O 6:2:5 8:4:R 12:2:3 14:2:A || 0:4:R 4:2:7 6:2:5 8:2:3 10:4:R 14:2:5 || 0:3:R 3:3:5 6:2:O 8:4:7 12:2:5 14:2:A"
BR = "0:2:R 2:1:R 3:3:O 6:2:7 8:2:5 10:2:3 12:4:R || 0:2:R 2:1:R 3:3:O 6:2:5 8:2:7 10:2:5 12:2:3 14:2:A"
s = Song("Separate Cars", 118, {
    "ld": track("Lead Guitar", 27, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-8), "ac": track("Acoustic Guitar", 25, pan=-.35, mix=-3), "el": track("Picked Guitar", 26, pan=.45, mix=-6), "so": track("Solo Guitar", 28, pan=.1, mix=1),
    "ep": track("Electric Piano", 4, pan=.2, mix=-7), "or": track("Organ", 16, pan=-.2, mix=-11), "bs": track("Bass", 33, mix=2), "dr": kit("Roots Kit", 1, gm=8)}, swing=.03, seed=1977, by="In the spirit of Fleetwood Mac")
A1, A2 = [("ac", "D...d.u.d...d.u.")], [("ac", "D..ud.u.d..ud.uu")]; E1, E2 = [("el", ". 1 2 3 . 2 3 1", 3)], [("el", "3 2 1 . 2 3 . 1", 3)]; EP = [("ep", "x.....x...x.....", 4, 55, 76)]
s.sec("Intro", "Em7 | D | Cmaj7 | D", drums={"K": "x...x...x...x...", "s": D1["s"]}, bass=BV, pick=E1, vel=.82)
s.sec("Verse 1", VC, 2, drums=D1, bass=BV, lead=("ld", VA + " | " + VB), pick=E1, vel=.88, words="""You took the scenic highway
I took the one with the lights
One song on both radios
Two cars going through the night
You passed me near the river
You never turned your head round
But your brake lights said something
And then we were out of town""")
HOOK = "Separate cars now\nSame town, same time\nSeparate stars now\nStill one sky\nDon't you slow down\nDon't you signal\nWe'll both get there\nYou and I"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=BC, lead=("ld", C1), harm=("bv", 80), strum=A1, comp=EP, vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, 2, drums={**D1, "T": "....x.......x..."}, bass=BV, lead=[("so", AN + " | " + AN, 0, 60, False), ("ld", VX + " | " + VB)], strum=A1, pick=E2, vel=.92, words="""Your coat's still on my back seat
Your map's still under my wheel
Nobody folds it like you
Nobody asks how I feel
A diner by the border
Same booth and two different plates
We'll sit there like two strangers
And sing while the whole world waits""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=BC, lead=("ld", C1), harm=("bv", 84), strum=A2, comp=EP, hold=[("or", 3, 57, 76, 62)], vel=1.03, crash=True, words=HOOK)
s.sec("Just the bass", "Em7 | Em7 | Em7 | Em7 | Em7 | D | Cmaj7 | D", drums=TOM, fill=FILL, bass=BR, vel=.86)
s.sec("Guitar solo", VC, drums=D2, fill=FILL, bass=BC, lead=("so", SOLO), strum=A2, comp=EP, hold=[("or", 3, 57, 76, 70)], vel=1.04, crash=True)
s.sec("Chorus 3", CC, 2, drums={**D2, "3": TOM["3"]}, fill=FILL, bass=BC, lead=[("so", " | ".join(["r:4"] * 8) + " | " + AN, 0, 74, False), ("ld", C1 + " | " + C2)], harm=("bv", 88), strum=A2, comp=EP, hold=[("or", 4, 57, 79, 74)], vel=1.08, crash=True, words=HOOK)
s.sec("Outro", "Em7 | D | Cmaj7 | D", drums=TOM, bass=BV, pick=E2, lead=("so", "/B5:2 G5:1 E5:1 | F#5:1 D5:3 | E5:1 G5:1 B5:2 | A5:3 r:1", 0, 76, False), vel=.88)
s.end("Em9", ("el",), 6)
s.own_drums = True; s.drums_over = -2; s.space = .7; s.ride = {"Just the bass": -1, "Chorus 3": 1}
s.tag = "singing, husky, cool, bruised"
