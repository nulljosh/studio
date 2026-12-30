from band import Song, track, kit
# A payphone rings at two in the morning and he knows better than to answer. Everything is a drum: the bass, the guitar, even the breath between the words.
D1 = {"K": "x.........x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "s": "..x...x...x...x."}
D2 = {"K": "x.....x...x....." "x..x......x...x.", "S": "....X.......X..g" "....X..g....X...", "H": "x.xxx.x.x.xxx.x.", "O": "................" "..............x."}
D3 = {"K": "x...x...x...x...", "S": "....X.......X..g" "....X..g....X.X.", "H": "..x...x...x...x." "..x...x...x.x.x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x...x...x...x...", "S": "....X..X..X.XXXX", "2": "......x.x......."}
VC, CC, BC = "F#m7 | B7 | F#m7 | B7 | F#m7 | B7 | Dmaj7 | C#7", "Bm7 | C#m7 | Dmaj7 | E | Bm7 | C#m7 | Dmaj7 | C#7", "A | E/G# | D | A | Bm7 | C#m7 | D | C#7"
V1 = """r:.5 F#4:.5 A4:.5 C#5:.5 A4:.5 F#4:.5 r:1 | r:.5 D#5:.5 C#5:.5 A4:.5 B4:1 r:1 | r:.5 C#5:.5 C#5:.5 A4:.5 E4:.5 F#4:.5 r:1 | r:.5 B4:.5 A4:.5 F#4:.5 D#4:1 r:1 | r:.5 A4:.5 C#5:.5 E5:.5 C#5:1 r:1 | D#5:.5 B4:.5 r:.5 A4:.5 F#4:1 r:1 | r:.5 F#4:.5 A4:.5 D5:.5 C#5:1 A4:1 | C#5:.5 B4:.5 G#4:1 E#4:1 r:1"""
V2 = """r:.5 C#5:.5 E5:.5 C#5:.5 A4:.5 C#5:.5 r:1 | F#5:.5 D#5:.5 B4:.5 A4:.5 B4:1 r:1 | r:.5 A4:.5 A4:.5 C#5:.5 F#4:1 r:1 | r:.5 F#4:.5 B4:.5 D#5:.5 F#5:1 r:1 | r:.5 E5:.5 E5:.5 C#5:.5 A4:.5 F#4:.5 r:1 | r:.5 A4:.5 B4:.5 D#5:.5 A4:1 r:1 | r:.5 D5:.5 F#5:.5 D5:.5 A4:1 C#5:1 | G#4:.5 B4:.5 C#5:1 E#5:1 r:1"""
V3 = """F#5:.5 E5:.5 C#5:.5 A4:.5 r:2 | r:1 F#5:.5 D#5:.5 A5:.5 F#5:.5 r:1 | r:.5 A5:.5 F#5:.5 E5:.5 C#5:1 r:1 | B4:.5 D#5:.5 F#5:1 D#5:.5 B4:.5 r:1 | r:1 C#5:.5 E5:.5 A5:1 E5:1 | r:.5 F#5:.5 D#5:.5 B4:.5 A4:1 r:1 | F#5:.5 F#5:.5 D5:.5 A4:.5 C#5:1 D5:1 | E#5:1 C#5:.5 B4:.5 G#4:1 r:1"""
C1 = """F#5:.5 F#5:.5 D5:.5 B4:.5 r:.5 A4:.5 B4:1 | G#5:.5 G#5:.5 E5:.5 C#5:.5 r:.5 B4:.5 C#5:1 | A5:1 F#5:.5 E5:.5 D5:1 C#5:1 | B4:.5 E5:.5 G#5:1 E5:1 r:1 | F#5:.5 F#5:.5 D5:.5 B4:.5 r:.5 D5:.5 F#5:1 | G#5:.5 E5:.5 G#5:.5 B5:.5 r:.5 G#5:.5 E5:1 | A5:1 C#6:.5 A5:.5 F#5:1 D5:1 | C#5:1.5 E#5:.5 G#5:1 r:1"""
C2 = """B5:.5 B5:.5 F#5:.5 D5:.5 r:.5 F#5:.5 A5:1 | B5:.5 B5:.5 G#5:.5 E5:.5 r:.5 E5:.5 G#5:1 | F#5:.5 A5:.5 C#6:1 A5:.5 F#5:.5 D5:1 | E5:1 B4:.5 E5:.5 G#5:1 r:1 | D5:.5 F#5:.5 B5:.5 A5:.5 r:.5 F#5:.5 D5:1 | E5:.5 G#5:.5 C#6:.5 B5:.5 r:.5 G#5:.5 E5:1 | F#5:1 A5:1 D6:1 A5:1 | G#5:1 E#5:.5 C#5:.5 B4:1 r:1"""
BR = """r:1 E5:1 C#5:2 | r:1 B4:1 G#4:2 | r:1 F#5:1 D5:1 A4:1 | C#5:3 r:1 | r:.5 D5:.5 F#5:1 A5:1 F#5:1 | G#5:1.5 E5:.5 C#5:1 r:1 | A5:1 F#5:.5 D5:.5 A4:1 D5:1 | E#5:2 G#5:1 r:1"""
SOLO = """/F#5:1 A5:.5 F#5:.5 /E5:.5 C#5:.5 B4:.5 A4:.5 | B4:.25 C#5:.25 D#5:.5 /F#5:1 A5:.5 F#5:.5 D#5:1 | /C#6:1.5 A5:.5 F#5:.25 A5:.25 F#5:.25 E5:.25 C#5:1 | D#5:.5 F#5:.5 /B5:1.5 A5:.5 F#5:1 | /A5:.5 C#6:.5 E6:1 C#6:.5 A5:.5 F#5:1 | /D#6:1 B5:.5 A5:.5 F#5:.5 D#5:.5 B4:1 | /D6:.5 A5:.5 F#5:.5 A5:.5 /C#6:1 A5:1 | G#5:.25 B5:.25 C#6:.5 /E#6:1 C#6:1 r:1"""
ANS = "r:4 | r:3 F#5:.25' A5:.25' r:.5 | r:4 | r:2.5 D#5:.25' F#5:.25' B5:.5' r:.5 | r:4 | r:3 A5:.25' F#5:.25' r:.5 | r:4 | r:3 C#5:.25' E#5:.25' G#5:.5'"
BA = "0:2:R 3:1:R 6:2:O 8:1:R 10:2:7 13:1:5 14:2:A || 0:2:R 3:1:R 6:2:5 9:1:7 10:2:O 14:2:A || 0:3:R 4:1:O 6:2:7 8:1:R 10:2:5 12:1:7 14:2:A"
s = Song("Payphone at Two", 116, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=.2, mix=-7), "g1": track("Scratch Guitar", 27, pan=-.5, mix=-6), "so": track("Solo Guitar", 30, pan=.15, mix=-2), "ep": track("Electric Piano", 4, pan=.4, mix=-7),
    "hr": track("Horns", 61, pan=-.2, mix=-6), "st": track("Synth Strings", 50, mix=-9), "bs": track("Synth Bass", 38, mix=2), "dr": kit("SoCal Kit", 1, gm=8)}, swing=.05, seed=1982, by="In the spirit of Michael Jackson")
G1 = [("g1", "..m.D.m...muD.m." "m.D...muD..m..u.")]; G2 = [("g1", "D.muD..mu.D.mmuD" "..muD.D.m.uuD.m.")]; EP = [("ep", "x..x......x..x..", 4, 57, 76)]; EP2 = [("ep", "..x...x..x....x.", 4, 57, 76)]
s.sec("Intro", "F#m7 | B7 | F#m7 | B7", drums=D1, bass=BA, strum=G1, lead=("ep", "r:4 | r:4 | r:2 C#5:.5 E5:.5 F#5:1 | r:3 D#5:.5 B4:.5", 0, 70, False), vel=.84)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, strum=G1, lead=("ld", V1), vel=.88, words="""There's a payphone on my corner
Rings at two o'clock
Nobody lives on my corner
Just a laundromat and a lock
I pull the blanket up higher
I count the rings to ten
It stops when I touch the window
It starts when I lie down again""")
HOOK = "Don't pick it up, don't pick it up\nIt knows what you're going to say\nDon't pick it up, don't pick it up\nIt's long distance from yesterday"
CH = dict(bass=BA, strum=G2, words=HOOK, crash=True, harm=("bv", 86), hold=[("st", 4, 57, 78, 70)])
s.sec("Chorus 1", CC, drums=D3, fill=FILL, comp=EP, lead=("ld", C1), vel=1.0, **CH)
s.sec("Verse 2", VC, drums=D2, fill=FILL, bass=BA, strum=G1, comp=EP2, lead=[("hr", ANS, 0, 74, False), ("ld", V2)], vel=.92, words="""I went down there in my slippers
I had a dime in my hand
The cord was swinging so easy
Like somebody just ran
I put my ear to the metal
I heard a kitchen, I heard a chair
I heard me laughing at something
And you were already there""")
s.sec("Chorus 2", CC, drums=D3, fill=FILL, comp=EP2, lead=("ld", C2), vel=1.03, **CH)
s.sec("Bridge", BC, drums=D1, fill=FILL, bass="0:14:R", hold=[("st", 4, 55, 76, 84)], comp=[("ep", "x...............", 4, 57, 76)], lead=("ld", BR), vel=.84, words="""And I said hello
And I said hello
And the boy on the line said
Who's this?""")
s.sec("Guitar", VC, drums=D2, fill=FILL, bass=BA, strum=G2, comp=EP, lead=("so", SOLO, 0, 88, False), vel=1.02)
s.sec("Half a chorus", "Bm7 | C#m7 | Dmaj7 | C#7", drums={"S": "....X.......X...", "K": "x...x...x...x..."}, lead=("ld", "F#5:.5 F#5:.5 D5:.5 B4:.5 r:2 | G#5:.5 G#5:.5 E5:.5 C#5:.5 r:2 | D5:1 F#5:1 A5:1 F#5:1 | G#5:2 r:2"), vel=.86, words="Don't pick it up\nDon't pick it up")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, comp=EP, lead=[("hr", ANS.replace("F#5:.25' A5:.25'", "E5:.25' G#5:.25'").replace("D#5:.25' F#5:.25' B5:.5'", "E5:.25' G#5:.25' B5:.5'") + " | " + ANS.replace("F#5:.25' A5:.25'", "B4:.25' E5:.25'").replace("D#5:.25' F#5:.25' B5:.5'", "G#5:.25' E5:.25' B4:.5'"), 0, 80, False), ("ld", C2 + " | " + C1)], vel=1.08, **{**CH, "words": HOOK + "\n" + HOOK})
s.sec("Verse, fading", "F#m7 | B7 | F#m7 | B7", drums=D1, bass=BA, strum=G1, lead=("ld", " | ".join(V3.split(" | ")[:4]), 0, 72), vel=.78, words="(the phone rings)\n(the phone rings)")
s.end("F#m7", ("ep",), 4)
s.own_drums = True; s.drums_over = 1; s.space = .5; s.ride = {"Verse 1": -1, "Chorus 3": 1}
s.tag = "singing, tight pop funk, breathy, urgent"; s.wet = .14
