from band import Song, track, kit
# An old truck, a gravel road, and a father who only talks through engines. Harmonica between verses, brushes behind.
D1 = {"K": "x.......x.x.....", "X": "....x.......x...", "H": "x...x...x...x..."}
D2 = {"K": "x.......x.x....." "x.....x.x......." "x.......x.x....." "x.....x.x.x.....", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X..g....X.g.", "H": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x.......x.......", "S": "....X...x.x.XxXX", "3": "..........x.x..."}
VC, CC, BC = "Em | D | C | G | Em | D | Am7 | C", "G | D | Em | C | G | D | C | G", "Am7 | C | G | D | Am7 | C | Em | D"
V1 = """r:.5 B4:.5 B4:.5 E5:.5 D5:.5 B4:.5 G4:1 | A4:1.5 F#4:.5 D4:1 r:1 | r:.5 E4:.5 G4:.5 A4:.5 C5:1 G4:1 | B4:2.5 r:1.5 | r:1 G4:.5 B4:.5 E5:1.5 D5:.5 | D5:1 A4:.5 B4:.5 A4:1 F#4:1 | G4:.5 A4:.5 C5:1 E5:1 C5:1 | D5:.5 C5:.5 G4:2 r:1"""
V2 = """E5:1 D5:.5 B4:.5 G4:1 B4:1 | r:.5 A4:.5 D5:.5 E5:.5 F#5:1 D5:1 | E5:1.5 C5:.5 G4:1 r:1 | D5:.5 B4:.5 G4:1 B4:1 r:1 | r:.5 E5:.5 G5:1 E5:.5 D5:.5 B4:1 | A4:1 D5:1.5 A4:.5 F#4:1 | r:.5 C5:.5 C5:.5 A4:.5 G4:1 A4:1 | C5:1 E5:1 D5:.5 C5:1.5"""
V3 = """r:1 E5:.5 E5:.5 D5:1 B4:1 | F#5:1 D5:.5 A4:.5 D5:2 | C5:.5 D5:.5 E5:1 G5:1 E5:1 | D5:3 r:1 | B4:.5 D5:.5 E5:.5 D5:.5 B4:1 G4:1 | F#4:.5 A4:.5 D5:1.5 E5:.5 D5:1 | C5:1 A4:.5 C5:.5 E5:1.5 D5:.5 | C5:2 G4:1 r:1"""
C1 = """D5:1 G5:1.5 D5:.5 B4:1 | A4:1 D5:1 F#5:1 r:1 | E5:1.5 D5:.5 B4:1 G4:1 | C5:1 E5:2 r:1 | G5:1 D5:.5 B4:.5 D5:2 | F#5:1 E5:.5 D5:.5 A4:1 D5:1 | E5:1 C5:1 G4:1 A4:1 | B4:3 r:1"""
C2 = """G5:1.5 A5:.5 G5:1 D5:1 | F#5:1.5 D5:.5 A4:1 r:1 | G5:.5 E5:.5 B4:1 E5:1 D5:1 | E5:1 G5:1.5 E5:.5 C5:1 | B4:.5 D5:.5 G5:1 B5:1 G5:1 | A5:1 F#5:1 D5:1 r:1 | C5:.5 E5:.5 G5:1 E5:1 D5:1 | D5:1 B4:1 G4:2"""
BR = """C5:1 E5:.5 D5:.5 C5:1 A4:1 | G4:1 C5:1 E5:1 r:1 | D5:1.5 B4:.5 D5:1 G5:1 | F#5:2 D5:1 r:1 | E5:.5 E5:.5 G5:1 E5:1 C5:1 | E5:1 D5:.5 C5:.5 G4:2 | B4:1 E5:1 G5:1 B5:1 | A5:3 r:1"""
H1 = """/B5:2 G5:1 E5:1 | /A5:1.5 F#5:.5 D5:2 | r:.5 E5:.5 G5:.5 A5:.5 G5:1 E5:1 | D5:3 r:1"""
H2 = """/E5:1 G5:1 /B5:1.5 A5:.5 | /F#5:1 A5:1 D6:1 A5:1 | G5:.5 E5:.5 C5:1 E5:1 G5:1 | /B5:2 G5:1 D5:1 | G5:.5 B5:.5 E6:1.5 D6:.5 B5:1 | A5:1 F#5:.5 E5:.5 D5:2 | /C6:1 A5:.5 G5:.5 E5:1 C5:1 | /E5:1.5 D5:.5 C5:1 r:1"""
OUT = """/G5:2 E5:1 B4:1 | A4:1 D5:1 F#5:2 | /E5:1.5 D5:.5 C5:1 G4:1 | B4:4"""
AN = "r:4 | r:2 F#5:.5 A5:.5 D5:1 | r:4 | r:2.5 G5:.5 E5:1 | r:4 | r:2 A5:1 F#5:1 | r:4 | r:2 D5:.5 E5:.5 G5:1"
BA = "0:6:R 8:4:R 12:4:5 || 0:6:R 6:2:5 8:6:R 14:2:A || 0:8:R 8:4:5 12:4:3 || 0:6:R 8:2:R 10:2:3 12:2:5 14:2:A"
BB = "0:4:R 4:4:5 8:4:R 12:2:3 14:2:A || 0:6:R 6:2:R 8:4:5 12:4:3 || 0:4:R 4:2:3 6:2:5 8:6:O 14:2:A || 0:4:R 4:4:3 8:4:5 12:2:R 14:2:A"
s = Song("My Father's Good Wrench", 84, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=.3, mix=-5), "hm": track("Harmonica", 22, pan=.1, mix=-2), "ac": track("Acoustic Guitar", 25, pan=-.3, mix=-1),
    "sl": track("Slide Guitar", 27, pan=.45, mix=-5), "pn": track("Piano", 0, pan=.2, mix=-5), "bs": track("Bass", 33, mix=1), "dr": kit("Barn Kit", 1, gm=8)}, swing=.05, seed=1945 + 26, by="In the spirit of Neil Young")
S1, S2 = [("ac", "D...D.u.d.u.D.u." "D...D.uuD.u.d.u.")], [("ac", "D..uD.u.D.uuD.u." "D...D.uuD.u.D.uu")]; PN = [("pn", "x.......x...x...", 3, 60, 77, 1)]
s.sec("Intro", "Em | D | C | G", strum=S1, lead=("hm", H1), vel=.82)
s.sec("Verse 1", VC, drums=D1, bass=BA, strum=S1, lead=("ld", V1), vel=.86, words="""My father had a good wrench
He kept it in the truck
He'd fix a thing before it broke
And call the whole thing luck""")
s.sec("Verse 2", VC, drums=D1, bass=BA, strum=S1, lead=[("sl", AN, 0, 58, False), ("ld", V2)], vel=.9, words="""He never said he loved us
He'd ask us how it ran
He'd lie down in the gravel
With a flashlight in his hand""")
HOOK = "Hold the light, hold it steady\nHold it where I can see\nI was cold and I wasn't ready\nBut he was talking to me"
CH = dict(bass=BB, strum=S2, comp=PN, harm=("bv", 84), hold=[("sl", 2, 57, 74, 48)], words=HOOK, crash=True, fill=FILL, drums=D2)
s.sec("Chorus 1", CC, vel=1.0, lead=("ld", C1), **CH)
s.sec("Harmonica", VC, drums=D2, bass=BA, strum=S2, comp=PN, lead=("hm", H2), vel=.96)
s.sec("Verse 3", VC, drums=D1, bass=BA, strum=S1, comp=PN, lead=[("sl", AN, 0, 60, False), ("ld", V3)], vel=.9, words="""Now the truck is in my driveway
And it hasn't run since May
And I'm lying in the gravel
With my own boy in the way""")
s.sec("Chorus 2", CC, vel=1.03, lead=("ld", C2), **CH)
s.sec("Bridge", BC, drums=D1, fill=FILL, bass="0:15:R", strum=S1, hold=[("bv", 3, 57, 74, 52)], lead=("ld", BR), vel=.86, words="""And I don't know what I'm doing
I guess he never knew
You just keep on turning something
Till the something turns for you""")
s.sec("Chorus 3", CC, 2, vel=1.07, lead=[("hm", " | ".join(["r:4"] * 8) + " | " + AN, 0, 66, False), ("ld", C1 + " | " + C2)], **{**CH, "words": HOOK + "\n" + HOOK})
s.sec("Outro", "Em | D | C | G", strum=S1, lead=("hm", OUT), vel=.76)
s.end("Em", ("ac",), 6)
s.own_drums = True; s.drums_over = -3; s.space = .7; s.ride = {"Bridge": -1, "Chorus 3": 1}
