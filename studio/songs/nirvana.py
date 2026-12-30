from band import Song, track, kit
# Quiet, then not. Four chords that don't quite belong together, a verse you have to lean in for, and a chorus about a school photo.
D1 = {"K": "x.....x...x....." "x.....x.x.x.....", "S": "....X.......X..." "....X.......X..g", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.xx..x.x.xx...." "x.xx..x...x.x.x." "x.xx..x.x.xx...." "x..x..x.x.x.x.xx", "S": "....X.......X..." "....X..g....X..." "....X.......X..." "....X.......X.XX", "C": "x...x...x...x...", "O": "..x...x...x...x."}
FILL = {"K": "x.x.x.x.x.x.x.x.", "S": "X.XXX.XXXXXXXXXX", "3": "........x.x.x.x."}
VC, CC, BC = "F5 | Ab5 | Eb5 | Db5 | F5 | Ab5 | Bb5 | C5", "Fm | Db | Ab | Eb | Fm | Db | Bbm | C", "Bbm | Db | Fm | C | Bbm | Db | Eb | C"
V1 = """r:1 C4:.5 C4:.5 F4:1 C4:1 | Eb4:1.5 C4:.5 Ab3:1 r:1 | r:.5 Bb3:.5 Eb4:.5 G4:.5 F4:.5 Eb4:.5 Bb3:1 | Db4:2 r:2 | r:1 F4:.5 G4:.5 Ab4:.5 G4:.5 F4:1 | Eb4:1 Ab4:1.5 Eb4:.5 C4:1 | r:.5 D4:.5 F4:.5 Bb4:.5 F4:1 D4:1 | E4:.5 G4:.5 C4:2 r:1"""
V2 = """F4:.5 Ab4:.5 F4:.5 C4:.5 F4:1 r:1 | r:.5 C4:.5 Eb4:1 Ab4:.5 G4:.5 Eb4:1 | G4:1 Eb4:.5 Bb3:.5 Eb4:2 | r:1 F4:.5 Ab4:.5 Db4:2 | C4:.5 C4:.5 Ab4:1 G4:.5 F4:.5 C4:1 | Ab4:.5 Bb4:.5 C5:1 Ab4:1 r:1 | Bb4:1.5 F4:.5 D4:1 F4:1 | G4:1 E4:1 C4:1 r:1"""
V3 = """r:.5 F4:.5 C5:1 Ab4:.5 G4:.5 F4:1 | C5:1 Ab4:.5 Eb4:.5 C4:1 r:1 | Eb4:.5 F4:.5 G4:1 Bb4:1 G4:1 | F4:.5 Ab4:1.5 Db4:1 r:1 | F4:1.5 G4:.5 Ab4:1 C5:1 | Eb5:1 C5:.5 Ab4:.5 Eb4:1 r:1 | r:.5 Bb4:.5 D5:1 Bb4:.5 F4:.5 D4:1 | C4:.5 E4:.5 G4:1 C5:1 r:1"""
C1 = """C5:1.5 Ab4:.5 F4:1 Ab4:1 | F5:1.5 Db5:.5 Ab4:1 r:1 | C5:.5 Eb5:.5 C5:1 Ab4:1 C5:1 | Bb4:2 G4:1 r:1 | F5:1 F5:.5 C5:.5 Ab4:1 C5:1 | Db5:1 F5:2 r:1 | Db5:1 Bb4:.5 F4:.5 Bb4:1 Db5:1 | E5:1.5 C5:.5 G4:1 r:1"""
C2 = """F5:1 C5:.5 Ab4:.5 C5:1 F5:1 | Ab5:1.5 F5:.5 Db5:2 | Eb5:1 C5:1 Ab4:.5 C5:.5 Eb5:1 | G5:1.5 Eb5:.5 Bb4:1 r:1 | C5:.5 F5:.5 Ab5:1.5 F5:.5 C5:1 | Db5:.5 F5:.5 Ab5:1 F5:1 Db5:1 | F5:1.5 Db5:.5 Bb4:1 F5:1 | G5:2 E5:1 C5:1"""
BR = """Db5:1 Bb4:1 F4:2 | r:.5 Ab4:.5 Db5:.5 F5:.5 Db5:1 Ab4:1 | C5:1.5 Ab4:.5 F4:1 r:1 | G4:1 C5:1 E5:1 G4:1 | F5:1 Db5:.5 Bb4:.5 F4:1 Bb4:1 | Ab4:1 F5:2 r:1 | Eb5:.5 G5:.5 Bb5:1 G5:1 Eb5:1 | E5:1 G5:1 C6:2"""
SOLO = """/C5:1.5 Ab4:.5 F4:1 C5:1 | Db5:1 /F5:1.5 Db5:.5 Ab4:1 | /Eb5:1 C5:.5 Ab4:.5 Eb5:2 | /G5:1 Bb5:1 G5:.5 Eb5:.5 Bb4:1 | F5:.5 Ab5:.5 /C6:1.5 Ab5:.5 F5:1 | /Ab5:2 F5:1 Db5:1 | Db5:.5 F5:.5 Bb5:1 /Db6:1 Bb5:1 | /C6:1 G5:1 E5:1 C5:1"""
RIFF = "r:2 Ab4:.5 G4:.5 F4:1 | r:2.5 Eb4:.5 C4:1 | r:2 G4:1 Bb4:1 | r:1 F4:.5 Ab4:.5 Db5:2"
RIFF2 = "r:4 | r:2 C5:.5 Bb4:.5 Ab4:1 | r:4 | r:2 Db5:1 F4:1 | r:4 | r:2.5 Eb5:.5 C5:1 | r:4 | r:2 G4:.5 E4:.5 C4:1"
BA = "0:3:R 3:3:R 6:4:R 10:4:5 14:2:A || 0:3:R 3:3:R 6:2:5 8:6:R 14:2:A || 0:3:R 3:3:5 6:4:R 10:2:R 12:4:5 || 0:3:R 3:3:R 6:2:R 8:4:O 12:4:A"
BB = "0:2:R 2:2:R 4:2:R 6:2:5 8:2:R 10:2:R 12:2:3 14:2:A || 0:2:R 2:2:R 4:2:3 6:2:R 8:2:5 10:2:5 12:2:R 14:2:A || 0:2:R 2:2:R 4:2:5 6:2:R 8:2:R 10:2:3 12:2:O 14:2:A"
s = Song("Picture Day", 116, {
    "ld": track("The Tune", 54, mix=1), "bv": track("Second Voice", 53, pan=.3, mix=-5), "cl": track("Clean Guitar", 27, pan=-.3, mix=-3), "g1": track("Loud Guitar", 30, pan=-.6, mix=-5), "g2": track("Louder Guitar", 29, pan=.6, mix=-5),
    "so": track("Lead Guitar", 29, pan=.1, mix=-1), "ce": track("Low Strings", 48, pan=.25, mix=-6), "bs": track("Bass", 34, mix=2), "dr": kit("Garage Kit", 1, gm=16)}, swing=0, seed=1991, by="In the spirit of Nirvana")
PK = [("cl", "R . 2 . 3 . 1 2 || R . 3 . 2 1 . 2 || R 2 . 3 . 1 2 . || R . 1 . 3 2 . 1", 3)]
LOUD = [("g1", "D..DD.uuD..DD.uu" "D..DD.uuD.uuD.uu"), ("g2", "D..DD.u.D..DD.uu" "D.uuD.u.D..DD.D.")]; MUTE = [("g1", "m.mmm.m.m.mmm.mm")]
s.sec("Intro", "F5 | Ab5 | Eb5 | Db5", pick=PK, lead=("so", RIFF, 0, 66, False), vel=.76)
s.sec("Intro, loud", "Fm | Db | Ab | Eb", drums=D2, bass=BB, strum=LOUD, lead=("so", "/C5:2 Ab4:1 F4:1 | /F5:1.5 Db5:.5 Ab4:2 | Eb5:1 C5:1 /Ab4:2 | G4:1 Bb4:1 Eb5:2", 0, 88, False), vel=1.0, crash=True)
s.sec("Verse 1", VC, drums=D1, bass=BA, pick=PK, lead=("ld", V1), vel=.8, words="""Comb your hair with water
Mama says sit straight
The man behind the camera
Smells like a paper plate""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=BA, pick=PK, hold=[("ce", 1, 41, 55, 60)], lead=[("so", RIFF2, 0, 58, False), ("ld", V2)], vel=.85, words="""Everybody's laughing
At the kid who blinked
I wore my brother's sweater
I forgot it shrinked""")
HOOK = "Smile, smile, say it like you mean it\nHold still, it doesn't hurt\nSmile, smile, nobody's seen it\nThere's gravy on my shirt"
CH = dict(bass=BB, strum=LOUD, drums=D2, fill=FILL, harm=("bv", 86), words=HOOK, crash=True)
s.sec("Chorus 1", CC, vel=1.05, lead=("ld", C1), **CH)
s.sec("Verse 3", VC, drums=D1, fill=FILL, bass=BA, pick=PK, hold=[("ce", 1, 41, 55, 66)], lead=[("so", RIFF2, 0, 60, False), ("ld", V3)], vel=.84, words="""Now I'm on the mantel
In a wooden frame
Everybody's visitors
Get to learn my name""")
s.sec("Chorus 2", CC, vel=1.07, lead=("ld", C2), **CH)
s.sec("Guitar", CC, vel=1.05, drums=D2, fill=FILL, bass=BB, strum=LOUD, lead=("so", SOLO), crash=True)
s.sec("Bridge", BC, vel=.8, drums={"K": "x.........x.....", "X": "........x......."}, fill=FILL, bass="0:15:R", pick=PK, strum=MUTE, hold=[("ce", 1, 41, 57, 74)], lead=("ld", BR), words="""And I look so happy
I look so polite
I look like somebody
Who slept last night""")
s.sec("Chorus 3", CC, 2, vel=1.1, lead=[("so", " | ".join(["r:4"] * 8) + " | " + RIFF2.replace("4", "5").replace("r:5", "r:4"), 0, 78, False), ("ld", C1 + " | " + C2)], **{**CH, "words": HOOK + "\n" + HOOK})
s.sec("Outro", "F5 | Ab5 | Eb5 | Db5", pick=PK, hold=[("ce", 1, 41, 55, 64)], lead=("so", "Ab4:1 G4:.5 F4:1.5 r:1 | Eb4:1 C4:2 r:1 | G4:.5 Bb4:.5 Eb5:2 r:1 | Db5:1 Ab4:3", 0, 56, False), vel=.72, words="(spoken) Next")
s.end("F5", ("cl", "ce"), 5)
s.own_drums = True; s.drums_over = -1; s.space = .6; s.ride = {"Verse 1": -1, "Bridge": -1, "Chorus 3": 1}
