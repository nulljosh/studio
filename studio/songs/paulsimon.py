from band import Song, track, kit
# A neighbour borrowed the ladder in March. Bright picked guitars, a sliding bass, shaker and toms.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.....x...x....." "x..x......x...x.", "X": "....x..x....x..." "....x.....x.x...", "s": "xoxxxoxxxoxxxoxx"}
D2 = {"K": "x..x....x.x....." "x.....x.x..x..x.", "S": "....X.......X..g" "....X..g....X...", "s": "xoxxxoxxxoxxxoxx", "1": "..............x." "................", "3": "................" "..........x....."}
D3 = {"K": "x...x...x...x...", "S": "....X.......X..g" "....X..g..g.X...", "T": "..x...x...x...x.", "s": "xoxxxoxxxoxxxoxx", "2": "...........x...." "...x...........x"}
FILL = {"K": "x.......x.......", "1": "x..x..x.........", "2": "......x.x..x....", "3": "..........x.x.xx", "s": "xoxxxoxxxoxxxoxx"}
VC, V2C, CC, BC = "A | D | A | E | F#m | D | E7 | A", "A | D | A | E7 | D | A | Bm7 | E", "D | A | E | F#m | D | A | Bm7 E7 | A", "F#m | C#m | D | A | F#m | C#m | Bm7 | E7"
V1 = Q("""C#5 C#5 A4 C#5:1 A4 A4 B4 | A4 F#4 A4 D5:1.5 r:1 | r B4 C#5 B4 C#5:1 A4 F#4 | B4 A4 G#4 A4 B4 E4:1.5 | C#5 C#5 A4 A4 C#5 C#5 A4 B4 | A4 F#4 A4 D5 F#5:1 r:1 | E5 E5 E5 D5:1 B4 B4 B4 | C#5 B4 A4 B4 A4 A4:1 r""")
V2 = Q("""r E5 E5 C#5 C#5 B4 A4 B4 | A4 B4 A4 F#5:1.5 r:1 | E5 E5 C#5 C#5 E5:1 C#5 B4 | B4 E5 D5 B4 G#4:1 r:1 | F#5 F#5 F#5 E5 D5 D5 A4 B4 | C#5 B4 C#5 E5 C#5 A4:1 r | r B4 D5 D5 F#5 D5 B4 B4 | B4 D5 B4 G#4 B4 E5:1 r""")
V3 = Q("""E5 E5 C#5 A4 E5:1 C#5 B4 | D5 A4 F#4 A4:1.5 r:1 | r C#5 C#5 B4 A4 A4 C#5:1 | B4 B4 E5 B4 G#4 E4:1 r | A4 C#5 C#5 A4 F#4 A4 C#5 B4 | A4 D5 D5 A4 F#4 A4:1 r | B4 E5 E5 D5 B4 D5 B4 G#4 | A4 C#5 C#5 B4 A4 A4:1 r""")
V4 = Q("""A4 B4 C#5 A4 A4 B4 C#5 A4 | D5 F#5 D5 A4 D5:1 r:1 | E5 C#5 r C#5 C#5 E5 E5 C#5 | B4 B4 G#4 B4 E5:1 r:1 | A4 A4 F#5 E5 C#5 C#5 A4 A4 | F#4 A4 D5 E5 D5 F#5:1 r | B4 B4 E5 D5 B4 E5 B4 G#4 | C#5 E5 C#5 B4 C#5 A4:1 r""")
C1 = Q("""A5:1 F#5 D5:1 E5 F#5:1 | E5:1.5 C#5:1 r:1.5 | r E5 G#5 G#5:1 F#5 E5:1 | C#5:1.5 A4:1 r:1.5 | r D5 F#5 D5 F#5:1 E5 D5 | E5 C#5:1 B4 A4:1.5 r | B4 D5 F#5:1 G#4 B4 D5 B4 | A4:2.5 r:1.5""")
C2 = Q("""F#5:1 A5 F#5:1 D5 F#5:1 | C#5 E5:2 r:1.5 | r B4 E5 G#5:1 B5 G#5:1 | A5:1.5 F#5:1 r:1.5 | r F#5 A5 A5 F#5:1 D5 A4 | C#5 E5:1 C#5 E5:1.5 r | D5 F#5 D5:1 B4 G#4 B4 D5 | C#5:2.5 r:1.5""")
C3 = Q("""D5:1 F#5 A5:1 F#5 A5:1 | A5:1.5 E5:1 r:1.5 | r E5 G#5 G#5:1 E5 G#5:1 | F#5:1.5 C#5:1 r:1.5 | r F#5 A5:1.5 F#5 A5:1 | E5 A5:1 E5 C#5:1.5 r | B4 D5 F#5:1 E5 G#5 B5 D5 | A5:2.5 r:1.5""")
BR = Q("""r:1 C#5 F#5:1 E5 C#5:1 | E5 E5 G#5:1 E5 C#5:1 r | r:1 A4 D5:1 C#5 A4:1 | C#5 C#5 E5:2 r:1 | r F#5 F#5 E5 C#5:1 A4 C#5 | E5 C#5 G#4 E5:1 C#5 r:1 | r B4 D5:1 D5 B4 F#5 D5 | B4:2.5 r:1.5""")
RF = """E5:.5 C#5:.25 E5:.25 A5:.5 E5:.5 C#5:.5 E5:.5 r:1 | F#5:.5 D5:.25 F#5:.25 A5:.5 F#5:.5 D5:.5 A4:.5 r:1 | A5:.5 E5:.25 A5:.25 C#6:.5 A5:.5 E5:.5 C#5:.5 r:1 | B5:.5 G#5:.25 B5:.25 E5:.5 G#5:.5 B4:1 r:1"""
GT = """A5:.5 C#6:.25 A5:.25 E5:.5 C#5:.5 E5:.5 A5:.5 C#6:1 | D6:.5 A5:.25 F#5:.25 A5:.5 D5:.5 F#5:.5 A5:.5 F#5:1 | E5:.25 A5:.25 E5:.25 C#5:.25 E5:.5 A5:.5 C#6:.5 E6:.5 C#6:1 | B5:.5 G#5:.5 E5:.25 G#5:.25 B5:.5 G#5:1 r:1 |
 C#6:.5 A5:.25 F#5:.25 A5:.5 C#6:.5 F#5:1 A5:1 | F#5:.5 A5:.5 D6:.5 A5:.5 F#5:.25 A5:.25 F#5:.5 D5:1 | E5:.5 G#5:.25 B5:.25 D6:.5 B5:.5 G#5:.5 E5:.5 D5:1 | C#5:.5 E5:.5 A5:.5 C#6:.5 A5:1 r:1"""
AN = """r:4 | r:3 F#5:.25 A5:.25 D6:.5 | r:4 | r:3 G#5:.25 B5:.25 E5:.5 | r:4 | r:3 A5:.25 F#5:.25 D5:.5 | r:4 | r:3 C#5:.25 E5:.25 A5:.5"""
AN2 = """r:4 | r:3 D6:.25 A5:.25 F#5:.5 | r:4 | r:3 B5:.25 G#5:.25 D5:.5 | r:4 | r:3 E5:.25 A5:.25 C#6:.5 | r:4 | r:3 E5:.25 G#5:.25 B5:.5"""
HN = """F#5:.5' r:1 A5:.5' F#5:.5' r:1.5 | r:2.5 E5:.5' C#5:.5' E5:.5' | G#5:.5' r:1 B5:.5' G#5:.5' r:1.5 | r:2.5 A5:.5' F#5:.5' C#5:.5' | F#5:.5' r:1 D5:.5' F#5:.5' r:1.5 | r:2.5 A5:.5' E5:.5' A5:.5' | r:2 G#5:.5' B5:.5' D6:.5' B5:.5' | C#6:.5' r:.5 A5:.5' r:2.5"""
s = Song("Raymond Still Has My Ladder", 112, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=.25, mix=-5), "hl": track("Lead High Guitar", 27, pan=.4, mix=-3), "ac": track("Acoustic Guitar", 25, pan=-.35, mix=-4), "ck": track("Skank Guitar", 28, pan=-.5, mix=-6),
    "or": track("Organ", 16, pan=.3, mix=-10), "hn": track("Horns", 61, pan=.15, mix=-6), "bs": track("Sliding Bass", 33, mix=2), "dr": kit("Roots Kit", 0, gm=8)}, swing=.05, seed=1986, by="In the spirit of Paul Simon")
B1 = "0:3:R 3:2:5 6:3:O 10:2:5 12:2:3 14:2:A || 0:3:R 4:2:R 6:2:5 9:3:O~ 14:2:A || 0:2:R 3:3:3 6:4:5 11:1:5 12:2:O 14:2:5 || 0:4:R~ 6:2:R 8:2:3 10:3:5 14:2:A"
B2 = "0:3:R 3:3:O 6:2:5 8:2:R 11:3:5 14:2:A || 0:3:R 3:3:5 6:2:O 8:3:O~ 12:2:5 14:2:3 || 0:2:R 2:2:R 6:2:5 8:2:O 10:2:5 12:2:3 14:2:A"
CK = [("ck", "..u...u...u...u." "..u..u....u.u...")]; AC = [("ac", "D..u..D.u.D...u." "D..u..D...D.u.u.")]; PK = [("ac", "R 2 1 3 . 2 1 . R 1 3 2 . 1 2 3 || R 1 2 . 3 1 . 2 R 2 . 1 3 2 1 .", 2)]
HOOK = "Raymond still has my ladder\nIt doesn't really matter\nI only need it when the leaves come down\nAnd the leaves are all over town"
s.sec("Intro", "A | D | A | E", drums={"s": "xoxxxoxxxoxxxoxx", "3": "x.....x...x....." "x..x......x...x."}, lead=("hl", RF, 0, 84, False), strum=CK, vel=.86)
s.sec("Verse 1", VC, drums=D1, bass=B1, pick=PK, lead=("ld", V1), vel=.86, words="""Raymond came by in the second week of March
He said the rain was coming through the kitchen arch
I said, it's an eight-foot, it's behind the cellar door
It's October. I don't have a ladder anymore""")
s.sec("Verse 2", V2C, drums=D1, bass=B1, pick=PK, strum=CK, lead=[("hl", AN, 0, 58, False), ("ld", V2)], vel=.89, words="""I can see it from the bathroom when I shave
He's up on the third rung, and he gives me a wave
My gutters are a garden, there's a maple coming through
I could ask about it. I say, Raymond, how are you""")
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B2, strum=AC + CK, lead=("ld", C1), harm=("bv", 82), vel=1.0, words=HOOK)
s.sec("Verse 3", VC, drums={"X": "....x..x....x...", "s": "xoxxxoxxxoxxxoxx"}, bass=B1, strum=CK, hold=[("or", 3, 57, 73, 52)], lead=[("hl", AN2.replace("D6:.25 A5:.25 F#5:.5", "F#5:.25 A5:.25 F#5:.5"), 0, 54, False), ("ld", V3)], vel=.85, words="""His wife took the car and the good set of chairs
I heard it through the hedge, and I stood on the stairs
And Raymond took the ladder up and sat there half the night
He wasn't fixing anything. The gutters were all right""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=B2, strum=AC + CK, lead=[("hn", HN, 0, 66, False), ("ld", C2)], harm=("bv", 86), vel=1.03, words=HOOK)
s.sec("Bridge", BC, drums={"K": "x...............", "3": "......x...x.....", "s": "x.o.x.o.x.o.x.o."}, bass="0:14:R", pick=PK, hold=[("or", 3, 55, 74, 64)], lead=("ld", BR), vel=.86, words="""In fairness, I have his wheelbarrow
In fairness, I have his rake
I've had a dish of his mother's since August
That came with a carrot cake""")
s.sec("Guitar", VC, drums=D3, fill=FILL, bass=B2, strum=CK + AC, lead=("hl", GT, 0, 92, False), hold=[("or", 3, 57, 74, 56)], vel=1.0)
s.sec("Verse 4", VC, bass="0:4:R 6:2:5 8:6:O", drums={"s": "x.o.x.o.x.o.x.o."}, pick=PK, lead=("ld", V4), vel=.8, words="""So I went round on Sunday, and I knocked, and I said
Raymond, there's a maple tree growing on my head
He said, grab the other end, and we walked it down the drive
He went up, and I held it. It was quarter after five""")
s.sec("Chorus 3", CC, drums=D3, fill=FILL, bass=B2, strum=AC + CK, lead=[("hn", HN, 0, 74, False), ("ld", C3)], harm=("bv", 92), hold=[("or", 3, 57, 74, 60)], vel=1.07, words="""Raymond's up on my ladder
We don't say what's the matter
I hold it while the leaves come down
And the leaves are all over town""")
s.sec("All over town", "D | A | Bm7 E7 | A | D | A | Bm7 E7 | A", drums=D3, fill=FILL, bass=B2, strum=AC + CK, harm=("bv", 90), hold=[("or", 3, 57, 74, 60)], vel=1.04,
      lead=[("hl", "r:4 | A5:.5 C#6:.25 A5:.25 E5:.5 C#5:.5 E5:.5 A5:.5 r:1 | r:4 | r:1 E5:.25 A5:.25 C#6:.5 A5:.5 E5:.5 C#5:1 | r:4 | C#6:.5 A5:.25 E5:.25 A5:.5 C#6:.5 E6:.5 C#6:.5 r:1 | r:4 | A5:.5 E5:.25 C#5:.25 E5:.5 C#5:.5 A4:1 r:1", 0, 78, False),
            ("ld", Q("D5 D5 F#5:1 A5 F#5 D5 F#5 | E5:2.5 r:1.5 | D5 F#5 D5:1 B4 G#4 B4 D5 | C#5:2.5 r:1.5 | F#5 F#5 A5:1 F#5 D5 A5 F#5 | A5:2.5 r:1.5 | B4 D5 F#5:1 E5 G#5 E5 D5 | A4:3 r:1"))], words="""And the leaves are all over town
And the leaves are all over town
And the leaves are all over town
And the leaves are all over town""")
s.end("A", ("ac", "hl"), 6)
s.own_drums = True; s.drums_over = -1; s.space = .7; s.ride = {"Verse 4": -1, "Chorus 3": 1}
s.feel = "afrobeat"; s.tag = "singing, light, conversational, amused, quick on the words"; s.wet = .1
