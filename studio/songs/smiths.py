from band import Song, track, kit
# A shy boy takes a hot water bottle to the dance under his coat. By the last verse somebody else is holding it. The guitar never plays a chord it can break into eight pieces.
D1 = {"K": "x.....x.x......." "x..x..x.x.......", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "O": "................" "..............x."}
D2 = {"K": "x.....x.x.x....." "x..x....x.x....." "x.....x.x.x....." "x..x..x.x.......", "S": "....X..g....X..." "....X.......X..g" "....X..g....X..." "....X..g....X.g.", "H": "x.xxx.x.x.xxx.x.", "T": "....x.......x..."}
D3 = {**D2, "T": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
SOFT = {"X": "....x.......x...", "K": "x.......x......." "x.......o...x...", "s": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x.....x.x.......", "S": "....X..x.xX.XxXX", "3": "........x....x.."}
VC, CC, BC = "F#m7 | E | D | A | Bm7 | A/C# | D | E", "A | C#m7 | D | E | F#m7 | C#m7 | D | E", "Bm7 | Bm7 | C#m7 | C#m7 | D | D | Bm7 | E"
V1 = """r:.5 C#4:.5 F#4:.5 A4:.5 A4:.5 F#4:.5 A4:.5 B4:.5 | G#4:.5 B4:.5 B4:.5 E4:1.5 r:1 | r:.5 D4:.5 F#4:1 A4:.5 F#4:.5 D4:.5 E4:.5 | C#4:2.5 r:1.5 | r:.5 A4:.5 D5:.5 D5:.5 D5:.5 B4:.5 A4:1 | C#5:.5 B4:.5 A4:2 r:1 | r:.5 F#4:.5 A4:.5 B4:.5 D5:.5 B4:.5 A4:1 | B4:3 r:1"""
V2 = """r:1 F#4:.5 A4:.5 C#5:1 A4:.5 B4:.5 | G#4:.5 G#4:.5 E4:1 B4:.5 r:1.5 | r:.5 A4:.5 D5:.5 C#5:.5 A4:.5 A4:.5 B4:.5 A4:.5 | E4:2 r:2 | r:.5 B4:.5 D5:1 D5:.5 F#5:.5 D5:.5 B4:.5 | C#5:.5 A4:1.5 r:2 | r:.5 D4:.5 F#4:.5 A4:.5 D5:1 B4:.5 A4:.5 | G#4:2.5 r:1.5"""
V3 = """r:.5 A4:.5 C#5:.5 C#5:.5 E5:1 C#5:.5 B4:.5 | B4:.5 G#4:.5 E4:1.5 r:1.5 | r:.5 F#4:.5 A4:.5 A4:.5 D5:.5 C#5:.5 A4:1 | C#5:2.5 r:1.5 | r:.5 D4:.5 F#4:1 B4:.5 A4:.5 F#4:1 | A4:.5 E4:.5 C#4:1.5 r:1.5 | r:.5 F#4:.5 D5:.5 D5:.5 F#5:1 E5:.5 D5:.5 | B4:3 r:1"""
H = "r:.5 E4:.5 C#5:2 A4:.5 B4:.5 | C#5:1 r:.5 B4:.5 G#4:.5 E4:1.5 | r:.5 A4:.5 D5:.5 E5:.5 F#5:1 D5:.5 C#5:.5 | B4:1 G#4:.5 B4:1.5 r:1"
C1 = H + " | r:.5 E4:.5 E5:2 C#5:.5 B4:.5 | B4:1 r:.5 G#4:.5 B4:.5 C#5:1.5 | r:.5 D5:.5 F#5:.5 E5:.5 D5:.5 B4:.5 A4:.5 B4:.5 | G#4:.5 B4:.5 E4:2 r:1"
C2 = H + " | r:.5 C#5:.5 F#5:2 E5:.5 C#5:.5 | B4:1 r:.5 B4:.5 E5:.5 G#4:1.5 | r:.5 D5:.5 F#5:.5 F#5:.5 F#5:.5 D5:.5 A4:.5 B4:.5 | B4:.5 G#4:.5 B4:2 r:1"
C3 = "r:.5 C#5:.5 E5:2 C#5:.5 D5:.5 | E5:1 r:.5 C#5:.5 B4:.5 G#4:1.5 | r:.5 D5:.5 F#5:.5 F#5:.5 A5:1 F#5:.5 D5:.5 | E5:1 B4:.5 G#4:1.5 r:1 | r:.5 C#5:.5 F#5:2 E5:.5 F#5:.5 | G#5:1 r:.5 E5:.5 C#5:.5 B4:1.5 | r:.5 F#5:.5 A5:.5 F#5:.5 D5:.5 E5:.5 F#5:.5 D5:.5 | B4:.5 G#4:.5 E5:2.5 r:.5"
BR = """r:.5 F#4:.5 B4:1 B4:.5 C#5:.5 D5:1 | B4:.5 A4:.5 F#4:1.5 r:1.5 | r:.5 G#4:.5 C#5:1 B4:.5 G#4:.5 E4:1 | G#4:.5 B4:.5 C#5:1.5 r:1.5 | r:.5 A4:.5 D5:1 D5:.5 E5:.5 F#5:1 | D5:.5 B4:.5 A4:.5 F#4:1.5 r:1 | r:.5 B4:.5 D5:1 F#5:.5 E5:.5 D5:1 | E5:3 r:1"""
RF = """A5:.5 C#5:.5 F#5:.5 E5:.25 F#5:.25 C#5:.5 A4:.5 E5:1 | G#5:.5 B4:.5 E5:.5 F#5:.25 G#5:.25 B5:.5 G#5:.5 E5:1 | F#5:.5 A4:.5 D5:.5 E5:.25 F#5:.25 A5:.5 F#5:.5 D5:1 | E5:.5 C#5:.5 A4:.5 C#5:.25 E5:.25 C#5:.5 B4:.5 A4:1 | B5:.5 F#5:.5 D5:.5 F#5:.25 A5:.25 F#5:.5 D5:.5 B4:1 | A5:.5 E5:.5 C#5:.5 E5:.25 F#5:.25 E5:.5 C#5:.5 A4:1 | D5:.5 F#5:.5 A5:.5 B5:.25 A5:.25 F#5:.5 E5:.5 D5:1 | B4:.5 E5:.5 G#5:.5 F#5:.25 E5:.25 B4:1 r:1"""
RG = """C#5:.25 E5:.25 A5:.5 C#6:.5 A5:.5 E5:.5 F#5:.5 E5:1 | B4:.25 E5:.25 G#5:.5 B5:.5 G#5:.5 E5:.5 C#5:.5 B4:1 | A4:.25 D5:.25 F#5:.5 A5:.5 F#5:.5 D6:.5 A5:.5 F#5:1 | G#5:.25 F#5:.25 E5:.5 G#5:.5 B5:.5 E6:1 B5:1 | A5:.25 C#6:.25 F#5:.5 A5:.5 E5:.5 C#5:.5 E5:.5 F#5:1 | G#5:.25 B5:.25 E5:.5 G#5:.5 C#5:.5 B4:.5 C#5:.5 E5:1 | F#5:.25 A5:.25 D6:.5 A5:.5 F#5:.5 A5:.5 E5:.5 D5:1 | E5:.25 G#5:.25 B5:.5 E6:.5 B5:.5 G#5:1 E5:1"""
AN = "r:2 C#6:.5 A5:.5 F#5:1 | r:2.5 G#5:.5 B5:1 | r:2 A5:.5 F#5:.5 D5:1 | r:2.5 C#5:.5 E5:1 | r:2 F#5:.5 B5:.5 D6:1 | r:2.5 E5:.5 A5:1 | r:2 D5:.5 F#5:.5 A5:1 | r:2.5 E5:.5 G#5:1"
s = Song("Hot Water Bottle at the Dance", 122, {
    "ld": track("The Tune", 54, mix=0), "g1": track("Arpeggio Guitar", 27, pan=-.5, mix=-3), "ac": track("Acoustic Guitar", 25, pan=.5, mix=-5), "so": track("Bright Guitar", 26, pan=.2, mix=-3), "st": track("Strings", 50, pan=-.1, mix=-9),
    "bs": track("Bass", 33, mix=3), "dr": kit("Portland Kit", 0, gm=8)}, swing=.03, seed=1986, by="In the spirit of The Smiths")
B1 = "0:3:R 3:1:5 4:2:O 6:2:5 8:2:3 10:2:5 12:2:R 14:2:A || 0:2:R 2:2:3 4:2:5 6:2:O 8:2:6 10:2:5 12:2:3 14:2:A || 0:3:R 4:2:3 6:2:5 8:2:O 10:2:6 12:2:5 14:2:3 || 0:2:O 2:2:5 4:2:3 6:2:5 8:2:R 10:2:3 12:2:2 14:2:A"
B2 = "0:2:R! 2:2:O 4:2:5 6:2:O 8:2:3 10:2:5 12:2:O 14:2:5 || 0:2:R! 2:2:5 4:2:3 6:2:5 8:2:R 10:2:O 12:2:5 14:2:A || 0:2:O! 2:2:5 4:2:6 6:2:5 8:2:3 10:2:3 12:2:5 14:2:5 || 0:2:R! 2:2:3 4:2:5 6:2:3 8:2:O 10:2:5 12:2:3 14:2:A"
P1 = [("g1", "R 1 2 3 1 2 1 3 || R 2 1 3 2 1 3 1", 2)]; P2 = [("g1", "1 3 2 1 3 1 2 3 || 2 1 3 2 1 3 2 1 || 1 2 3 1 2 3 1 2 || 3 1 2 1 3 2 1 2", 4)]
ST = [("ac", "D.uuD.uuD.uuDuuu")]; ST1 = [("ac", "D...D.u.D.u.D.uu")]
s.sec("Bright guitar", VC, drums=D1, fill=FILL, bass=B1, pick=P1, strum=ST1, lead=("so", RF, 0, 82, False), vel=.88)
s.sec("Verse 1", VC, drums=D1, bass=B1, pick=P1, lead=("ld", V1), vel=.85, words="""I took a hot water bottle to the dance
I wore it under my coat
And I stood beside the sausage rolls
With a muffler at my throat""")
HOOK = "And oh, it was warm, it was warm\nAnd it asked me for nothing at all\nAnd oh, it was warm, it was warm\nAs I leaned on the leisure centre wall"
CH = dict(fill=FILL, bass=B2, strum=ST, crash=True)
s.sec("Chorus 1", CC, drums=D2, pick=P2, lead=("ld", C1), vel=1.0, words=HOOK, **CH)
s.sec("Verse 2", VC, drums=D1, bass=B1, pick=P1, strum=ST1, lead=[("so", AN, 0, 60, False), ("ld", V2)], vel=.88, words="""A boy called Keith said, what's that, then
I said, it's a medical thing
He laughed until his tie came off
And I'm told that he can't sing""")
s.sec("Chorus 2", CC, drums=D2, pick=P2, lead=("ld", C2), hold=[("st", 3, 57, 75, 56)], vel=1.03, words=HOOK, **CH)
s.sec("Mother", BC, drums=SOFT, fill=FILL, bass="0:6:R 8:4:5 12:4:3 || 0:8:R 8:4:3 12:4:A", pick=[("g1", "R 2 1 2 3 2 1 2 || R 3 2 1 2 3 2 1", 2)], hold=[("st", 3, 57, 74, 60)], lead=("ld", BR), vel=.76, words="""My mother filled it from the kettle
She said, be careful how you sit
She said, your father took me dancing
And look what came of it""")
s.sec("Bright guitar again", CC, drums=D3, fill=FILL, bass=B2, strum=ST, pick=P2, lead=("so", RG, 0, 90, False), hold=[("st", 3, 57, 75, 58)], vel=1.02, crash=True)
s.sec("Verse 3", VC, drums={"K": "x.......x.......", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}, fill=FILL, bass="0:6:R 6:2:5 8:6:3 14:2:A", pick=P1, lead=("ld", V3), vel=.82, words="""There was a girl at the last bus stop
With her knuckles raw and red
I said, it's only lukewarm now
That will do me, then, she said""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, bass=B2, strum=ST, pick=P2, crash=True, hold=[("st", 4, 57, 77, 66)], lead=[("so", " | ".join(["r:4"] * 8 + ["r:4", "r:2 G#5:.5 B5:.5 E5:1", "r:4", "r:2 B5:.5 G#5:.5 E5:1", "r:4", "r:2 E5:.5 G#5:.5 C#6:1", "r:4", "r:2.5 B5:.5 G#5:1"]), 0, 70, False), ("ld", C1 + " | " + C3)], vel=1.07, words=HOOK + """
And oh, it was warm, it was warm
And we said next to nothing at all
And oh, it was warm, it was warm
On the forty-one, past the town hall""")
s.sec("Last bus", "F#m7 | E | D | A", drums=SOFT, bass="0:8:R 8:7:5", pick=P1, lead=("so", "A5:.5 F#5:.5 C#5:.5 E5:.5 F#5:2 | G#5:.5 E5:.5 B4:.5 C#5:.5 E5:2 | F#5:.5 D5:.5 A4:.5 B4:.5 D5:2 | C#5:.5 B4:.5 A4:3", 0, 66, False), vel=.74)
s.end("A", ("ac", "g1"), 6)
s.own_drums = True; s.drums_over = -2; s.space = .9; s.ride = {"Mother": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, crooning, wry, mournful, jangle indie, Manchester"; s.wet = .18
