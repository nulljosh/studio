from band import Song, track, kit
# A guitar that talks back. The verse riff asks, the rhythm part answers, and in the middle the drums let go of the song for a while.
D1 = {"K": "x..x..x.x.x....." "x..x....x.x..x..", "S": "....X..g....X..g" "....X..g.g..X...", "H": "x.x.x.x.x.x.x.x.", "O": "..............x."}
D2 = {"K": "x.x...x.x.x...x." "x.x..x..x.x....." "x.x...x.x.x...x." "x..x..x.x.x.x.x.", "S": "....X..g.g..X..." "....X..g....X.g." "....X..g.g..X..." "....X..g....X.XX", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................"}
D3 = {"K": "x.....x...x....." "..x.....x...x...", "S": "g.gXg.g.g.gXg.gg" "gXg.g.Xgg.g.X.gg", "R": "x..x.xx..x.x..x."}
FILL = {"K": "x.x.x.x.x.x.x.x.", "S": "X.gX.gXX....XXXX", "1": "......X.XX......", "3": "..........XX...."}
VC, CC, BC = "E7#9 | E7#9 | G | A | E7#9 | E7#9 | C | D", "A | C | G | D | A | C | Em | Em", "C | G | D | A | C | G | F#m7 | B7"
V1 = """r:1 E4:.5 G4:.5 A4:.5 G4:.5 E4:1 | r:.5 B4:.5 D5:.5 B4:.5 G#4:1 r:1 | r:.5 D4:.5 G4:1 B4:.5 A4:.5 G4:1 | A4:1 C#5:.5 A4:.5 E4:1 r:1 | r:1 E5:.5 D5:.5 B4:.5 G4:.5 E4:1 | r:.5 G#4:.5 B4:.5 D5:.5 E5:1 r:1 | C5:1 G4:.5 E4:.5 G4:1 C5:1 | D5:1.5 A4:.5 F#4:1 r:1"""
V2 = """E5:.5 E5:.5 D5:.5 E5:.5 G5:1 E5:1 | D5:.5 B4:.5 G#4:1 E4:1 r:1 | B4:.5 D5:.5 G5:1 D5:.5 B4:.5 G4:1 | r:.5 A4:.5 C#5:.5 E5:.5 C#5:1 A4:1 | r:.5 B4:.5 E5:1 G5:.5 E5:.5 D5:1 | B4:1.5 G#4:.5 E4:1 r:1 | r:.5 E5:.5 G5:.5 E5:.5 C5:1 G4:1 | F#4:.5 A4:.5 D5:1.5 A4:.5 r:1"""
V3 = """G5:1 E5:.5 D5:.5 B4:1 r:1 | E5:.5 D5:.5 B4:.5 G#4:.5 B4:1 D5:1 | D5:1.5 B4:.5 G4:1 r:1 | E5:.5 C#5:.5 A4:1 C#5:.5 E5:.5 A5:1 | E5:1 r:.5 B4:.5 D5:.5 E5:.5 G5:1 | G#5:1 E5:1 B4:1 r:1 | G5:.5 E5:.5 C5:1 E5:1 G5:1 | A5:1.5 F#5:.5 D5:1 r:1"""
C1 = """E5:1.5 C#5:.5 A4:1 C#5:1 | E5:1 G5:1.5 E5:.5 r:1 | D5:1 B4:.5 D5:.5 G5:1 D5:1 | F#5:2 D5:1 r:1 | A5:1 E5:.5 C#5:.5 E5:2 | G5:1 E5:.5 C5:.5 G4:1 r:1 | B4:.5 E5:.5 G5:1 E5:.5 D5:.5 B4:1 | E5:3 r:1"""
C2 = """A5:1.5 E5:.5 C#5:1 E5:1 | G5:1.5 E5:.5 C5:1 r:1 | G5:.5 B5:.5 D6:1 B5:.5 G5:.5 D5:1 | A5:1 F#5:1 D5:1 r:1 | C#5:.5 E5:.5 A5:1.5 E5:.5 C#5:1 | E5:1 G5:.5 E5:.5 C5:2 | G5:1 B5:1 G5:.5 E5:.5 D5:1 | B4:1 E5:2 r:1"""
SOLO1 = """/B4:1 E5:.5 G5:.5 /A5:1 G5:.5 E5:.5 | D5:.25 E5:.25 D5:.25 B4:.25 G#4:1 /B4:2 | /G5:1.5 D5:.5 B4:.5 D5:.5 G5:1 | /E5:.5 C#5:.5 A4:1 /C#5:1 E5:1 | r:.5 G5:.5 /B5:1 G5:.25 E5:.25 D5:.5 E5:1 | /G#5:1.5 E5:.5 D5:.5 B4:.5 E5:1 | /G5:.5 E5:.5 C5:.5 E5:.5 /G5:1 C6:1 | /D6:2 A5:1 F#5:1"""
SOLO2 = """/E6:2 D6:.5 B5:.5 G5:1 | E5:.25 G5:.25 B5:.5 /D6:1 B5:.5 G#5:.5 E5:1 | /D6:1 B5:.25 A5:.25 G5:.5 D5:1 B5:1 | /C#6:1.5 A5:.5 E5:1 C#5:1 | /B5:.5 D6:.5 E6:1 D6:.25 B5:.25 A5:.25 G5:.25 E5:1 | r:.5 E5:.5 G#5:.5 B5:.5 /D6:1 B5:1 | /E6:1 C6:.5 G5:.5 E5:1 G5:1 | /F#5:.5 A5:.5 D6:1.5 A5:.5 r:1"""
FREE = """/B4:3 r:1 | /D5:1.5 G5:2.5 | r:1 /F#5:3 | /E5:1 C#5:1 A4:2 | r:2 /G5:2 | /B5:3 r:1 | /A5:1 E5:1 C#5:2 | /D#5:4"""
ANS = "r:4 | r:2.5 /G5:.5 E5:.5 D5:.5 | r:4 | r:3 /E5:.5 C#5:.5 | r:4 | r:2.5 B5:.5 /D6:.5 B5:.5 | r:4 | r:3 A5:.5 F#5:.5"
ANS2 = "r:4 | r:3 /E5:.5 G5:.5 | r:4 | r:3 /A5:.5 F#5:.5 | r:4 | r:3 C5:.5 E5:.5 | r:4 | r:3 /G5:.5 B5:.5"
BR = """E5:1 G5:.5 E5:.5 C5:1 E5:1 | D5:1.5 B4:.5 G4:1 r:1 | F#5:1 A5:.5 F#5:.5 D5:1 A4:1 | E5:1 C#5:2 r:1 | G5:1 C6:1 G5:.5 E5:.5 C5:1 | B5:1 G5:1.5 D5:.5 r:1 | A5:.5 F#5:.5 C#5:1 E5:1 A5:1 | F#5:1 D#5:1 B4:1 r:1"""
BA = "0:2:R 3:1:R 4:2:3 6:2:4 8:2:5 10:4:R 14:2:A || 0:3:R 3:3:5 6:2:7 8:2:O 10:2:7 12:2:5 14:2:A || 0:2:R 2:2:3 4:2:5 6:4:R 10:2:6 12:2:5 14:2:A"
BB = "0:3:R 3:1:R 4:2:5 6:2:O 8:4:R 12:2:3 14:2:A || 0:2:R 2:2:R 4:2:3 6:4:5 10:2:6 12:2:5 14:2:A || 0:4:R 4:2:O 6:2:7 8:2:5 10:2:3 12:4:A"
s = Song("Lightning Asked Me In", 112, {
    "ld": track("The Tune", 54, mix=0), "so": track("Lead Guitar", 29, pan=.15, mix=1), "g1": track("Rhythm Guitar", 29, pan=-.45, mix=-4), "g2": track("Clean Guitar", 27, pan=.5, mix=-7),
    "bv": track("Voices", 53, pan=.2, mix=-7), "bs": track("Bass", 33, mix=2), "dr": kit("Retro Rock Kit", 1, gm=8)}, swing=.06, seed=1967, by="In the spirit of Jimi Hendrix")
R1 = [("g1", "D..m.mD.D..muuD." "D..mD.uuD.D.mmD.")]; R2 = [("g1", "D..D.uD.D.uuD.u." "D.uuD.D..uD.D.uu"), ("g2", "..u...u.u...u.u.")]
s.sec("Intro", "E7#9 | G | A | E7#9", drums={"K": "x...............", "H": "x...x...x...x..."}, lead=("so", "/E5:1.5 G5:.5 /B5:1 G5:1 | /D5:1 G5:.5 B5:.5 G5:2 | /C#5:1.5 E5:.5 A5:2 | /G5:.5 E5:.5 D5:.5 B4:.5 E4:2", 0, 84, False), vel=.88)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, strum=R1, lead=[("so", ANS, 0, 72, False), ("ld", V1)], vel=.92, words="""I was changing a tyre on the shoulder
When the sky pulled up behind
Said, boy, you look like weather
Said, boy, you look like mine""")
HOOK = "Lightning asked me in\nShe had the kettle on\nI said I'd stay a minute\nThen a hundred years were gone"
CH = dict(drums=D2, fill=FILL, bass=BB, strum=R2, harm=("bv", 80), words=HOOK, crash=True)
s.sec("Chorus 1", CC, vel=1.02, lead=[("so", ANS2, 0, 74, False), ("ld", C1)], **CH)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=BA, strum=R1, lead=[("so", ANS, 0, 76, False), ("ld", V2)], vel=.95, words="""Her chairs were made of thunder
Her curtains made of rain
She played me one long record
Of a slowly passing train""")
s.sec("Chorus 2", CC, vel=1.04, lead=[("so", ANS2, 0, 76, False), ("ld", C2)], **CH)
s.sec("Guitar", VC, 2, drums=D2, fill=FILL, bass=BB, strum=R1, lead=("so", SOLO1 + " | " + SOLO2), vel=1.05, crash=True)
s.sec("Let go", "Em | G | D | A | Em | G | A | B7", drums=D3, bass="0:8:R 8:4:5 12:4:3 || 0:12:R 12:4:A", hold=[("g2", 3, 55, 74, 48)], lead=("so", FREE, 0, 74, False), vel=.82)
s.sec("Bridge", BC, drums=D1, fill=FILL, bass=BA, strum=R2, lead=("ld", BR), harm=("bv", 74), vel=.96, words="""I said, what do I owe you
For the tea and for the light
She said, play me something
And we'll call it even, all right""")
s.sec("Verse 3", VC, drums=D2, fill=FILL, bass=BA, strum=R1, lead=[("so", ANS, 0, 80, False), ("ld", V3)], vel=1.0, words="""Now the tyre is on the shoulder
And the car has turned to rust
And I'm still up there playing
In a little cloud of dust""")
s.sec("Chorus 3", CC, 2, vel=1.08, lead=[("so", ANS2 + " | " + ANS2.replace("G5:.5 B5:.5", "B5:.5 E6:.5"), 0, 84, False), ("ld", C1 + " | " + C2)], **{**CH, "words": HOOK + "\n" + HOOK})
s.end("E7#9", ("g1",), 6)
s.own_drums = True; s.drums_over = -1; s.space = .8; s.ride = {"Let go": -1, "Chorus 3": 1}
