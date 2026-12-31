import math
from band import Song, track, kit
# A face drawn with a finger on a kitchen window. It comes back every time the kettle boils. Guitars that lean in and out of tune like warm glass, a flute carrying the hook, and a voice that doesn't get up off the sofa.
D1 = {"K": "x.....x.x......." "x.....x...x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "s": "..o...o...o...o."}
D2 = {"K": "x..x..x.x..x...." "x..x.x....x..x..", "S": "....X..g....X..." "....X..g..g.X..g", "O": "x...x...x...x...", "H": "..x...x...x...x.", "T": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x..x..x.x..x..x." "x..x.x....x..x.." "x..x..x.x..x...." "x..x..x.x.x.x...", "S": "....X..g....X..." "....X..g..g.X..g" "....X..g....X..." "....X.......XrXX", "R": "x.x.x.x.x.x.x.x.", "T": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x...x...x...x...", "S": "X.rrX.rrXrrrXXXX", "2": "..........x.....", "3": "............x.x."}
HC, VC, CC = "E | Gmaj7 | Dadd9 | A | E | Gmaj7 | Dadd9 | Am6", "Emaj7 | F#/E | Amaj7 | B | Emaj7 | F#/E | Amaj7 | Am6", "C#m7 | Amaj7 | E | B | C#m7 | Amaj7 | F#m7 | B"
V1 = """B4:1 G#4:.5 B4:.5 D#5:1 B4:1 | A#4:1 F#4:2 r:1 | r:1 C#5:.5 C#5:.5 E5:1 C#5:.5 B4:.5 | D#5:1 B4:2 r:1 | G#4:1 B4:.5 G#4:.5 D#5:1 B4:.5 G#4:.5 | C#5:1 A#4:2 r:1 | A4:.5 C#5:.5 E5:1.5 C#5:.5 A4:1 | C5:1 E4:2 r:1"""
V2 = """r:.5 D#5:.5 E5:.5 D#5:.5 B4:1 G#4:.5 B4:.5 | C#5:1 F#4:2 r:1 | r:1 E5:1 C#5:.5 B4:.5 A4:1 | F#4:.5 B4:.5 D#5:2 r:1 | r:1 G#5:.5 F#5:.5 E5:1 D#5:.5 B4:.5 | C#5:1 C#5:.5 A#4:1.5 r:1 | C#5:.5 B4:.5 A4:1 C#5:1 E5:.5 C#5:.5 | F#4:3 r:1"""
V3 = """r:.5 B4:.5 B4:.5 E5:.5 G#5:1 E5:.5 B4:.5 | C#5:1 A#4:1 r:2 | C#5:.5 C#5:.5 E5:1 G#5:.5 E5:.5 C#5:1 | D#5:3 r:1 | r:.5 G#4:.5 B4:1 E5:.5 D#5:.5 B4:1 | C#5:.5 A#4:.5 F#4:2 r:1 | r:1 A4:.5 C#5:.5 E5:1.5 C#5:.5 | E5:.5 C5:.5 A4:2 r:1"""
V4 = """B4:1 B4:1 G#5:1.5 E5:.5 | C#5:.5 C#5:.5 F#5:2 r:1 | r:1 C#5:.5 E5:.5 G#5:1 E5:.5 C#5:.5 | D#5:1 B4:2 r:1 | r:.5 B4:.5 B4:.5 E5:.5 G#5:1 E5:.5 B4:.5 | A#4:1 C#5:2 r:1 | C#5:.5 E5:.5 A5:1.5 G#5:.5 E5:1 | F#5:1 E5:2 r:1"""
C1 = """G#4:.5 B4:.5 E5:1 C#5:.5 B4:1.5 | G#4:.5 C#5:.5 E5:1 C#5:.5 A4:1.5 | r:1 G#5:.5 F#5:.5 E5:1 B4:1 | D#5:.5 D#5:.5 F#5:2 r:1 | B4:.5 C#5:.5 G#5:1 E5:.5 C#5:1.5 | C#5:.5 E5:.5 A5:1 G#5:.5 E5:1.5 | r:1 C#5:.5 E5:.5 F#5:1 E5:.5 C#5:.5 | D#5:1 B4:2 r:1"""
C2 = """E5:.5 G#5:.5 B5:1 G#5:.5 E5:1.5 | E5:.5 G#5:.5 C#6:1 A5:.5 G#5:1.5 | r:1 B5:.5 G#5:.5 E5:1 G#5:1 | F#5:.5 F#5:.5 D#5:2 r:1 | G#5:.5 B5:.5 C#6:1 B5:.5 G#5:1.5 | A5:.5 G#5:.5 E5:1 C#5:.5 E5:1.5 | r:1 A5:.5 G#5:.5 F#5:1 C#5:.5 E5:.5 | F#5:1 B5:2 r:1"""
H1 = """B5:1.5 G#5:.5 E5:1 F#5:1 | D5:1.5 F#5:.5 B5:2 | A5:1.5 F#5:.5 D5:1 E5:1 | C#5:1 E5:3 | B5:1.5 C#6:.5 G#5:1 E5:1 | F#5:1 D5:.5 F#5:.5 G5:2 | A5:1 D6:1.5 A5:.5 F#5:1 | E5:1.5 F#5:.5 C5:2"""
H2 = """E6:2 B5:1 G#5:1 | F#5:.5 G5:.5 B5:1 D6:2 | A5:1 E5:1 F#5:1 D5:1 | E5:1.5 C#5:.5 A5:2 | G#5:.5 B5:.5 E6:1.5 B5:.5 G#5:1 | D6:1.5 B5:.5 F#5:2 | F#5:1 A5:1 E5:1 D5:1 | C5:.5 E5:.5 F#5:1 A5:2"""
S1 = """/E5:3 /G#5:1 | /B5:2 /F#5:2 | /A5:3 /F#5:1 | /E5:4 | /G#5:2 /B5:2 | /D6:3 /B5:1 | /A5:2 /D5:2 | /C5:2 /E5:2"""
S2 = """r:2 /G#5:2 | r:4 | r:2 /E5:1 /C#5:1 | r:4 | r:3 /B4:1 | /F#5:2 r:2 | r:4 | /C5:2 /A4:1 r:1"""
NOISE = """/E5:2 /F#5:2 | /F#5:1 /G#5:1 /A#5:2 | /A5:2 /E5:1 /C#5:1 | /D#5:3 r:1 | /B5:.5 B5:.5 /B5:.5 B5:.5 /E6:2 | /C#6:2 /A#5:2 | /E6:1 /C#6:1 /A5:1 /E5:1 | /F#5:2 /B5:2"""
s = Song("You Drew on the Window", 112, {
    "ld": track("The Tune", 54, mix=-1), "bv": track("Second Voice", 53, pan=.25, mix=-5), "fl": track("Flute Hook", 73, pan=.15, mix=-3), "sy": track("Glass Synth", 81, pan=-.2, mix=-11), "g1": track("Leaning Guitar", 30, pan=-.6, mix=-3), "g2": track("Leaning Guitar Two", 29, pan=.6, mix=-4),
    "so": track("Long Slide", 29, pan=.1, mix=-5), "ac": track("Bedroom Acoustic", 25, pan=-.35, mix=-8), "pd": track("Steam", 89, mix=-10), "bs": track("Bass", 33, mix=1), "dr": kit("Garage Kit", -1, gm=8)}, swing=.05, seed=1988, by="In the spirit of my bloody valentine")
def lean(ins, bars, deep, every=2):
    """the hand never leaves the whammy bar: each strum starts a little flat and comes up to pitch"""
    for i in range(int(bars * s.m / every)):
        for k in range(9): s.pb.append((ins, s.t + i * every + k * every / 10, int(8192 - 4096 * deep * math.sin(math.pi * k / 8) * (1 if i % 2 else .6))))
    s.pb.append((ins, s.t + bars * s.m, 8192))
B1 = "0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:R || 0:2:R 2:2:R 4:2:R 6:2:5 8:4:R 12:2:R 14:2:A"
B2 = "0:4:R 4:2:R 6:2:O 8:4:5 12:2:R 14:2:A || 0:2:R 2:2:R 4:4:3 8:2:R 10:2:5 12:4:O || 0:4:O 4:2:R 6:2:R 8:4:3 12:2:5 14:2:A"
WALL = [("g1", "D..uD.uDu.uDu.uu" "D.uuD.uDu.uDuDuu"), ("g2", "D.D.D.uuD.D.uDuu" "D.D.uDuuD.uuD.uu"), ("ac", "D.uuDuuuD.uuDuuu")]; HAZE = [("ac", "D..uD.u.D.uuD.u." "D.uuD.u.D..uD.uu")]; HALF = HAZE + [("g2", "D.......D......." "D.........D.....")]
lean("g1", 8, .32); lean("g2", 8, .26, 4)
s.sec("Intro", HC, drums=D2, fill=FILL, bass=B1, strum=WALL, lead=[("fl", H1, 0, 84, False), ("so", S1, 0, 70, False)], hold=[("pd", 3, 52, 71, 60)], vel=.94, crash=True)
s.sec("Verse 1", VC, drums=D1, bass=B1, strum=HAZE, hold=[("pd", 4, 52, 71, 64)], lead=("ld", V1), vel=.8, words="""Kettle on, the glass goes white
There's the face you drew last spring
One eye bigger than the other
And a hat, or some such thing""")
lean("g2", 8, .3, 4)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B2, strum=HALF, hold=[("pd", 4, 52, 71, 60)], lead=[("so", S2, 0, 60, False), ("ld", V2)], vel=.86, words="""Every time I boil the pasta
You come back and look at me
Then the kitchen cools and dries you
And it's only the plum tree""")
HOOK = "Put the water on, put the water on\nLet it rattle, let it hum\nPut the water on, put the water on\nThere's the hat, now here you come"
CH = dict(drums=D3, fill=FILL, strum=WALL, harm=("bv", 84), crash=True)
lean("g1", 8, .32); lean("g2", 8, .26, 4)
s.sec("Chorus 1", CC, bass=B2, lead=("ld", C1), hold=[("sy", 2, 64, 80, 60)], vel=1.02, words=HOOK, **CH)
lean("g1", 8, .36); lean("g2", 8, .3, 4)
s.sec("Flute hook", HC, drums=D3, fill=FILL, bass=B1, strum=WALL, lead=[("fl", H2, 0, 92, False), ("so", S1, 0, 74, False)], hold=[("sy", 2, 64, 80, 56)], vel=1.04, crash=True)
s.sec("Verse 3", VC, drums=D1, fill=FILL, bass=B1, strum=HALF, lead=[("fl", "r:4 | r:2 C#6:1 A#5:1 | r:4 | r:3 F#5:1 | r:4 | r:2 A#5:1 F#5:1 | r:4 | r:3 E5:1", 0, 56, False), ("ld", V3)], vel=.86, words="""Someone came to wash the windows
With a squeegee, soap and all
I said, do the ones in front, please
Not the one beside the wall""")
lean("g1", 8, .45, 1); lean("g2", 8, .4)
s.sec("The kettle", "Esus2 | F#/E | Asus2 | Bsus4 | Esus2 | F#/E | Asus2 | Bsus4", drums={"K": "x.x.x.x.x.x.x.x.", "S": "x.x.x.x.x.x.x.x." "x.x.x.x.x.xxx.xx", "C": "x.......x......."}, fill=FILL, bass="0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R || 0:2:R 2:2:R 4:2:R 6:2:R 8:2:O 10:2:R 12:2:5 14:2:A", strum=[("g1", "DuDuDuDuDuDuDuDu"), ("g2", "D.DuD.DuD.DuDuDu")], hold=[("pd", 4, 52, 74, 84), ("sy", 2, 64, 82, 66)], lead=("so", NOISE, 0, 84, False), vel=1.06, crash=True)
s.sec("Verse 4", VC, strum=HAZE, bass="0:15:R", hold=[("pd", 4, 52, 71, 66)], drums={"s": "..o...o...o...o.", "K": "x..............."}, fill=FILL, lead=("ld", V4), vel=.76, words="""Now there's two of us up there
I drew mine with half a grin
When it clears there's just the garden
When it boils we both come in""")
lean("g1", 16, .32); lean("g2", 16, .26, 4)
s.sec("Chorus 2", CC, 2, bass=B2, lead=[("fl", " | ".join(["r:4"] * 8) + " | r:2.5 E6:.5 B5:1 | r:3 C#6:1 | B5:2 r:2 | r:3 D#6:1 | r:2.5 G#5:.5 C#6:1 | r:3 A5:1 | E6:2 r:2 | r:2 D#6:1 B5:1", 0, 74, False), ("ld", C1 + " | " + C2)], hold=[("sy", 2, 64, 80, 62)], vel=1.08, words=HOOK + "\n" + HOOK, **CH)
lean("g2", 8, .3, 4)
s.sec("The glass dries", HC, strum=HALF, bass="0:15:R", drums={"T": "x...x...x...x...", "K": "x.......x......."}, lead=("fl", H1.replace("B5:1.5 C#6:.5", "G#5:1.5 F#5:.5"), 0, 64, False), hold=[("pd", 3, 52, 71, 60)], vel=.72)
s.end("Emaj9", ("ac", "g2", "pd"), 6)
s.own_drums = True; s.drums_over = -3; s.space = 1.2; s.feel = "rock"; s.ride = {"Verse 1": -1, "Verse 4": -1, "Flute hook": 1}
s.tag = "singing, soft, breathy, sleepy, behind loud hazy guitars"; s.wet = .3
