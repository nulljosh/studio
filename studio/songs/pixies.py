from band import Song, track, kit
# Uncle takes his wooden leg off at night, and one spring it puts out a leaf. Bass and a dry voice, then everything at once, then bass again.
D1 = {"K": "x.......x.x....." "x..x....x.......", "S": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.x...x.x.x....." "x..x....x.x...x." "x.x...x.x.x....." "x..x..x.x...x...", "S": "....X.......X..." "....X.......X..." "....X.......X..." "....X..x..x.X.X.", "O": "x.x.x.x.x.x.x.x."}
D3 = {**D2, "S": "....X..x....X..." "....X.......X..x" "....X..x....X..." "....X.x.X.x.X.XX", "C": "x..............." "........x......."}
FILL = {"K": "x.......x.......", "S": "x.x.X.x.xxxxXXXX", "3": "..........x.x..."}
STOP = {"K": "x...............", "S": "............XXXX"}
VC, CC, DC = "G | Eb | C | B | G | Eb | C | D", "C | E | A | F | C | E | F | G", "Em | Em | C | C | Em | Em | F | D"
V1 = """r:.5 D4:.5 G4:.5 G4:.5 B4:.5 G4:.5 D4:1 | D#4:.5 G4:1.5 r:2 | r:.5 G4:.5 C5:1 G4:.5 E4:.5 G4:1 | B4:2 r:2 | r:.5 B4:.5 D5:.5 D5:.5 B4:.5 G4:.5 B4:1 | G4:.5 D#5:1.5 r:2 | r:.5 C5:.5 E5:1 C5:.5 G4:.5 E4:1 | A4:2 r:2"""
V2 = """r:.5 G4:.5 B4:1 r:.5 B4:.5 D5:.5 B4:.5 | D#5:.5 Bb4:.5 G4:1 r:2 | r:.5 E4:.5 G4:1 r:.5 G4:.5 C5:.5 A4:.5 | F#4:2 r:2 | r:.5 D5:.5 D5:.5 B4:.5 G4:.5 A4:.5 B4:1 | D#5:.5 G4:1.5 r:2 | r:.5 G4:.5 E5:1 C5:.5 D5:.5 E5:1 | F#5:2 r:2"""
V3 = """r:.5 D4:.5 B4:.5 A4:.5 G4:.5 G4:.5 B4:1 | G4:.5 D#4:1.5 r:2 | r:1 G4:1 C5:.5 C5:.5 E5:1 | D#5:1 B4:1 r:2 | r:.5 G4:.5 D5:.5 B4:.5 D5:1 r:.5 B4:.5 | D#5:.5 G5:.5 Bb4:1 r:2 | r:.5 C5:.5 G5:1 E5:.5 C5:.5 G4:1 | D5:2 r:2"""
H = "r:.5 G4:.5 C5:1 r:.5 E5:.5 E5:.5 D5:.5 | B4:3 r:1 | r:.5 C#5:.5 E5:1 r:.5 C#5:.5 A5:.5 G5:.5 | F5:3 r:1"
C1 = H + " | r:.5 E5:.5 G5:1 r:.5 E5:.5 G5:1 | r:.5 E5:.5 G#5:2 r:1 | r:1 C5:.5 C5:.5 F5:.5 D5:.5 C5:1 | B4:3 r:1"
C2 = H + " | r:.5 G5:.5 C6:1 r:.5 G5:.5 E5:1 | r:.5 B4:.5 E5:2 r:1 | r:1 A5:.5 A5:.5 C6:.5 A5:.5 F5:1 | D5:3 r:1"
C3 = "r:.5 C5:.5 G5:1 r:.5 G5:.5 C6:.5 G5:.5 | G#5:3 r:1 | r:.5 E5:.5 A5:1 r:.5 E5:.5 C#6:.5 B5:.5 | A5:3 r:1 | r:.5 G5:.5 E5:1 r:.5 E5:.5 G5:1 | r:.5 G#5:.5 B5:2 r:1 | r:1 F5:.5 A5:.5 C6:.5 A5:.5 F5:1 | G5:3 r:1"
BR = "r:.5 B4:.5 B4:.5 G4:.5 r:2.5 | r:.5 B4:.5 E5:.5 B4:.5 r:2.5 | r:.5 G4:.5 C5:.5 C5:.5 r:2.5 | r:.5 C5:.5 E5:.5 C5:.5 r:2.5".replace("r:2.5", "r:2") + " | r:.5 E5:.5 G5:.5 E5:.5 r:2 | r:.5 E5:.5 B4:.5 G4:.5 r:2 | r:.5 A4:.5 C5:.5 F5:.5 r:2 | r:.5 F#5:.5 A5:.5 F#5:.5 r:2"
# a surf line played by somebody who was told to use one string
SO = """/G5:.5 G5:.5 G5:.5 F5:.5 /E5:1 C5:1 | /G#5:.5 G#5:.5 G#5:.5 A5:.5 /B5:2 | /C#6:.5 C#6:.5 C#6:.5 B5:.5 /A5:1 E5:1 | /A5:.5 A5:.5 C6:.5 A5:.5 /F5:2 | /C6:1.5 B5:.5 /G5:1 E5:1 | /B5:.5 B5:.5 E6:.5 B5:.5 /G#5:2 | /A5:.5 C6:.5 A5:.5 F5:.5 /C6:1 A5:1 | /B5:.5 B5:.5 B5:.5 B5:.5 /D6:2"""
RF = "r:1.5 B4:.5 D5:.5 B4:.5 /G4:1 | r:1.5 D#5:.5 G5:.5 D#5:.5 /Bb4:1 | r:1.5 E5:.5 G5:.5 E5:.5 /C5:1 | r:1 /B5:1 F#5:.5 D#5:.5 B4:1 | r:1.5 G5:.5 B5:.5 G5:.5 /D5:1 | r:1.5 G5:.5 Bb5:.5 G5:.5 /D#5:1 | r:1.5 G5:.5 C6:.5 G5:.5 /E5:1 | r:1 /A5:1 F#5:.5 D5:.5 A4:1"
KIM = "r:4 | r:1 D#5:1.5 Bb4:1.5 | r:4 | r:1 D#5:1.5 B4:1.5 | r:4 | r:1 G5:1.5 D#5:1.5 | r:4 | r:1 F#5:1.5 D5:1.5"
KIM2 = "C5:4 | B4:4 | C#5:4 | C5:4 | E5:4 | E5:4 | F5:4 | D5:3 r:1"
s = Song("The Leg Grew a Leaf", 138, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Her Voice", 53, pan=.3, mix=-5), "g1": track("Loud Guitar", 30, pan=-.55, mix=-2), "ac": track("Acoustic Guitar", 25, pan=.5, mix=-6), "so": track("Surf Guitar", 28, pan=.2, mix=-1),
    "bs": track("Bass", 34, mix=4), "dr": kit("SoCal Kit", 1, gm=8)}, swing=0, seed=1988, by="In the spirit of Pixies")
B1 = "0:2:R! 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:A || 0:2:R! 2:2:R 4:2:R 6:2:R 8:2:R 10:2:3 12:2:5 14:2:3 || 0:2:R! 2:2:R 4:2:R 6:2:R 8:2:O 10:2:R 12:2:5 14:2:2 || 0:2:R! 2:2:R 4:2:5 6:2:5 8:2:R 10:2:R 12:2:3 14:2:A"
B2 = "0:2:R! 2:2:R 4:2:R 6:2:R 8:2:5 10:2:5 12:2:5 14:2:5 || 0:2:R! 2:2:R 4:2:R 6:2:R 8:2:R 10:2:3 12:2:5 14:2:A"
G2 = [("g1", "D.DuD.DuD.DuDuDu"), ("ac", "D.uuD.uuD.uuDuuu")]; G1 = [("ac", "D...d.d.D...d.du")]
s.sec("Bass", VC, drums={"K": "................" * 4 + "x.......x......." * 4, "S": "................" * 4 + "....o.......o..." * 4}, fill=STOP, bass=B1, lead=("so", "r:4 | r:4 | r:4 | r:4 | " + " | ".join(RF.split(" | ")[:4]).replace("/B5:1 F#5:.5 D#5:.5 B4:1", "/A5:1 F#5:.5 D5:.5 A4:1").replace("r:1.5 E5:.5 G5", "r:1.5 C5:.5 E5"), 0, 60, False), vel=.8)
s.sec("Verse 1", VC, drums=D1, fill=STOP, bass=B1, lead=("ld", V1), vel=.8, words="""My uncle's leg stood by the door
He took it off to sleep
We used to hang our coats on it
It had a sock to keep""")
HOOK = "The leg! It grew a leaf\nThe leg! It grew a leaf\nIt's green, it's green, it's green\nIt's coming out the knee"
CH = dict(fill=FILL, bass=B2, strum=G2, words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=D2, lead=[("bv", KIM2, 0, 78, False), ("ld", C1)], vel=1.06, **CH)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B1, strum=G1, lead=[("bv", KIM, 0, 58, False), ("ld", V2)], vel=.82, words="""He said, don't tell your mother, kid
He said, it's only spring
He stood it in a bucket, then
He tied it up with string""")
s.sec("Chorus 2", CC, drums=D2, lead=[("bv", KIM2.replace("C5:4 | B4:4", "G4:4 | G#4:4").replace("E5:4 | E5:4", "G5:4 | G#5:4"), 0, 80, False), ("ld", C2)], vel=1.08, **CH)
s.sec("One string", CC, drums=D3, fill=STOP, bass=B2, strum=G2, lead=("so", SO, 0, 96, False), vel=1.06, crash=True)
s.sec("La pierna", DC, drums={"K": "x.......x.......", "X": "....x.......x...", "s": "x.x.x.x.x.x.x.x."}, bass="0:3:R 4:3:R 8:3:R 12:2:R 14:2:5", strum=[("ac", "D.......d.......")], lead=[("bv", "r:2 B4:.5 G4:.5 E4:1 | r:2 G4:.5 E4:.5 B4:1 | r:2 G4:.5 E4:.5 C4:1 | r:2 E4:.5 G4:.5 C5:1 | r:2 G4:.5 B4:.5 E5:1 | r:2 E5:.5 B4:.5 G4:1 | r:2 C5:.5 A4:.5 F4:1 | r:2 A4:.5 D5:.5 F#5:1", 0, 56, False), ("ld", BR)], vel=.72, words="""La pierna, la pierna
Tiene una hoja
La pierna, la pierna
Tiene una hoja""")
s.sec("Verse 3", VC, drums=D1, fill=STOP, bass=B1, lead=[("so", RF, 0, 56, False), ("ld", V3)], vel=.82, words="""We buried him in two good shoes
The leg's out by the oats
It's eighteen feet. It's full of birds
We hang up all our coats""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, bass=B2, strum=G2, crash=True, vel=1.12, lead=[("bv", KIM2 + " | " + KIM2.replace("C5:4 | B4:4", "E5:4 | G#4:4").replace("F5:4", "A5:4"), 0, 86, False), ("ld", C1 + " | " + C3)], words=HOOK + "\n" + HOOK.replace("It's coming out the knee", "It's taller than the eaves"))
s.sec("Bass again", "G | Eb | C | D", bass=B1, lead=("bv", "B4:3 r:1 | D#5:3 r:1 | E5:3 r:1 | D5:3 r:1", 0, 56, False), vel=.72)
s.end("G", ("ac",), 4)
s.own_drums = True; s.drums_over = 0; s.space = .6; s.ride = {"La pierna": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, dry then screamed, quiet loud, alternative rock"; s.wet = .1
