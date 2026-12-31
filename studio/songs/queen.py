from band import Song, track, kit, chord
from engine import notes
# A purple paper crown out of a Christmas cracker, and the man who won't take it off. A piano ballad, then a bus full of choir, then the guitars, then a hospital window.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
N = "C C# D Eb E F F# G Ab A Bb B".split()
def under(text, chords, k=1, m=4):
    """the same tune on the k-th chord note below: how one guitar becomes three"""
    bars = [b.split() for b in chords.split("|")]; out, t = [], 0.0
    for tok in text.split():
        if tok == "|": out.append(tok); continue
        n, d = tok.split(":"); L = float(d.rstrip("'"))
        if n == "r": out.append(tok)
        else:
            bar = bars[int(t // m) % len(bars)]; pcs = chord(bar[int((t % m) / (m / len(bar)))])[0]; p = notes(n.strip("/") + ":1")[0][2]
            for _ in range(k): p = next(x for x in range(p - 2, p - 14, -1) if x % 12 in pcs)
            out.append(("/" if n[0] == "/" else "") + f"{N[p % 12]}{p // 12 - 1}:{d}")
        t += L
    return " ".join(out)
D1 = {"K": "x.........x....." "x.....o...x.....", "X": "........x......."}
D2 = {"K": "x.....x.x.......", "S": "....X.......X..." "....X.......X..g", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x..x..x.x.x....." "x.....x.x..x..x.", "S": "....X.......X..." "....X..g....X.x.", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................"}
VD = {"K": "x.......x......." "x...o...x.......", "X": "....x.......x...", "H": "..x...x...x...x."}
ROCK = {"K": "x.x...x.x.x....." "x.x...x...x.x.x.", "S": "....X.......X..." "....X.......X..X", "O": "x...x...x...x...", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.......x.......", "S": "....X...xxXX....", "1": "............XX..", "3": "..............XX", "C": "x..............."}; TOMS = {"K": "x...x...x...x...", "1": "x.xxX...........", "2": "......xxX.x.....", "3": "...........xXxXX"}
VC, V3C = "G | B7/F# | Em7 | Cm6 | G/D | E7 | Am7 D7 | G D7", "G | B7/F# | Em7 | Cm6 | G/D | E7 | Am7 D7 | G C7"
CC, CF = "Eb | Bb/D | Cm7 | Ab | Eb/Bb | G7 | Ab Abm6 | Bb7 D7", "F | C/E | Dm7 | Bb | F/C | A7 | Bb Bbm6 | C7"
BUS, WHO, RC, GC = "F | D7 | Gm | C7 | F | D7 | G7 | C7", "Dm | A7 | Dm | Bb | Gm | Edim7 | A7 | A7", "Dm | Dm | Bb | C | Dm | Dm | Gm | A7", "Dm | Bb | F | C | Gm | Dm/F | E7 | A7 | Dm | Bb | F | A7 | Bb | Gm | A7 | D7"
V1 = """r:.5 D5:.25 D5:.25 D5:.5 B4:.25 D5:.25 G5:.75 D5:.25 B4:.5 B4:.5 | F#5:1 D#5:.5 F#5:.5 B4:1.5 r:.5 | r:1 E5:1 D5:.5 G5:1 E5:.5 | r:.5 Eb5:.5 C5:.5 A4:.5 Eb5:.5 G4:1.5 |
 r:.5 B4:.5 D5:.5 D5:.5 G5:1 B5:1 | r:.5 B4:.25 B4:.25 D5:.75 B4:.25 G#4:.5 E5:.75 B4:.75 | r:.5 A4:.5 C5:.5 E5:.5 F#5:1 D5:.5 C5:.5 | B4:.5 D5:.75 B4:.25 G4:1.5 r:1"""
V2 = """r:.25 B4:.25 D5:.5 D5:.5 B4:.25 D5:.25 G5:.5 B5:.75 G5:.25 D5:.5 | D#5:1 B4:.5 D#5:.5 F#5:1.5 r:.5 | r:.5 E5:.5 G5:.75 E5:.25 D5:.5 E5:.5 B4:1 | r:.5 C5:.5 Eb5:.5 C5:.5 A5:1.5 r:.5 |
 r:.5 D5:.5 D5:.5 B4:.5 D5:.5 B4:.5 G5:1 | D5:.5 B4:.5 G#5:1 r:.25 E5:.25 D5:.5 B4:1 | C5:.25 C5:.25 E5:.5 C5:.5 A4:.5 C5:.5 F#5:1 D5:.5 | B4:1 D5:.5 G5:1.5 r:1"""
V3 = """r:.25 B4:.25 B4:.25 D5:.25 D5:1 B4:.25 A4:.25 B4:.5 G4:.5 B4:.25 D5:.25 | F#5:1 D#5:.5 B4:.5 F#4:1.5 r:.5 | r:.5 B4:.5 E5:.5 B4:.25 D5:.25 E5:.25 G5:.75 E5:1 | r:1 C5:.5 Eb5:.5 C5:1.5 r:.5 |
 r:.25 B4:.25 D5:.5 B4:.25 D5:.5 D5:.25 G5:1 D5:.5 D5:.5 | E5:1 D5:.5 B4:.5 G#4:1.5 r:.5 | r:.25 A4:.25 C5:.5 A4:.25 E5:.5 C5:.75 D5:.75 F#5:.75 | B4:.5 D5:.5 B4:.5 A4:.5 G4:1.5 r:.5"""
C1 = """Bb5:1 G5:.5 Bb5:.5 Eb5:.5 G5:.25 G5:.25 Bb5:.5 G5:.5 | r:.5 F5:.5 D6:1 Bb5:.25 F5:.25 D5:.5 F5:1 | C5:.5 Eb5:.5 C5:.25 Eb5:.25 G5:.5 Bb5:1 G5:.5 Eb5:.5 | Ab4:.25 C5:.25 Eb5:.75 C5:.25 Ab5:.5 Eb5:.5 C5:1 r:.5 |
 G5:.5 Bb5:.5 G5:.5 Bb5:1 G5:.25 Eb5:.5 G5:.25 Bb5:.5 | r:.5 G5:.5 B5:.75 G5:.25 D5:.5 F5:.5 G5:1 | C5:.5 Eb5:.5 C5:.5 Ab5:.5 F5:.25 B5:1 Ab5:.75 | r:.25 Bb4:.25 D5:.5 F5:.25 D5:.25 F5:.5 F#5:.25 A5:.25 F#5:.5 D5:1"""
C2 = """A5:1 C6:.5 A5:.5 C6:.5 A5:.25 F5:.25 A5:.5 C6:.5 | r:.5 G5:.5 C6:1 G5:.25 E5:.25 G5:.5 C6:1 | D5:.5 F5:.5 A5:.5 F5:.5 D5:.5 A5:.75 F5:.75 | F5:.25 F5:.25 Bb5:.75 F5:.25 D6:.5 Bb5:.5 F5:1 r:.5 |
 A5:.5 C6:.5 A5:.5 F5:1 A5:.25 C6:.5 A5:.25 C6:.5 | r:.5 A5:.5 C#6:.75 A5:.25 E5:.5 G5:.5 A5:1 | D5:.5 F5:.5 D5:.5 Bb5:.5 G5:.25 C#6:1 Bb5:.75 | r:.25 C5:.25 E5:.5 G5:.25 E5:.25 Bb5:.5 G5:.25 E5:.25 G5:.5 C6:1"""
B1 = Q("""r C5 F5 C5 A4 F5 C5 C5 | C5 D5:1 A4 F#5 D5:1 r | D5 D5 G5 D5 Bb4 D5 D5 Bb4 | C5:1 E5 G5 E5:1 r:1 |
 C5 F5 F5 A5 F5 C5:.25 F5:.25 A5 C5 | F#5 A5:1 F#5 D5 A4:1 r | B4 B4 D5 F5 D5 B4 G5 F5 | E5 C5 E5 G5 C5:1 r:1""")
CALL = "D5:1 F5:1 A5:1.5 r:.5 | r:4 | D5:.5 F5:.5 A5:1 D6:1 A5:.5 r:.5 | r:4 | G5:1 D5:1 Bb5:1.5 r:.5 | r:4 | E5:.5 C#5:.5 E5:.5 A5:1.5 r:1 | r:4"
ANS = "r:4 | A5:1 E5:1 C#6:1.5 r:.5 | r:4 | F5:.5 D5:.5 Bb5:1 D6:1 F5:.5 r:.5 | r:4 | Bb5:1 G5:1 C#6:1.5 r:.5 | r:4 | A5:.5 E5:.5 C#6:1 A5:1 E5:1"
RK = Q("r D5 F5 D5 A5:1.5 r | F5 F5 D6:1 A5:1 r:1 | r F5 Bb5 F5 D6:1 Bb5:1 | G5 E5 C6:2 r:1 | r A5 D6 A5 F5:1.5 r | D5 F5:1 A5 D6:1 r:1 | r D5 G5 Bb5 D6:1.5 r | A5 C#6:1 A5 E5:1 r:1")
GT = """/A5:1.5 D6:.5 F6:1.5 D6:.5 | /D6:1 Bb5:.5 F5:.5 /Bb5:2 | /C6:1.5 A5:.5 F5:.5 A5:.5 /C6:1 | /E6:1 C6:.5 G5:.5 /C6:1.5 r:.5 | /Bb5:.5 D6:.5 G6:1 F6:.5 D6:.5 Bb5:1 | /A5:.5 D6:.5 F6:1.5 D6:.5 A5:1 | /G#5:.5 B5:.5 D6:.5 E6:.5 /G#6:1 E6:1 | /E6:1 C#6:.5 A5:.5 /C#6:1.5 r:.5 |
 F6:.5 E6:.5 D6:.5 A5:.5 /F6:1 A5:1 | F6:.5 D6:.5 Bb5:.5 F5:.5 /D6:1 Bb5:1 | A5:.5 C6:.5 F6:.5 A6:.5 /F6:1 C6:1 | /E6:.5 G6:.5 E6:.5 C#6:.5 A5:1 E6:1 | /D6:1.5 F6:.5 Bb5:.5 D6:.5 F6:1 | /G6:1 D6:.5 Bb5:.5 /D6:1 G5:1 | /A5:.5 C#6:.5 E6:.5 G6:.5 /E6:1 C#6:1 | /D6:1 A5:1 F#5:1.5 r:.5"""
s = Song("Paper Crown on Boxing Day", 72, {
    "ld": track("The Tune", 54, mix=0), "pn": track("Piano", 0, pan=-.15, mix=-1), "bv": track("Choir", 53, pan=.3, mix=-4), "b2": track("Choir Low", 52, pan=-.35, mix=-6), "gt": track("Solo Guitar", 29, pan=0, mix=-2), "so": track("Solo Guitar Two", 29, pan=-.45, mix=-5), "fz": track("Solo Guitar Three", 30, pan=.45, mix=-6),
    "el": track("Riff Guitar", 29, pan=.6, mix=-3), "st": track("Strings", 48, mix=-9), "bs": track("Bass", 33, mix=1), "dr": kit("Retro Rock Kit", 1, gm=8)}, swing=.03, seed=1976, by="In the spirit of Queen")
P1, P2 = [("pn", "x.x.x.x.x.x.x.x.", 3, 57, 74, 1)], [("pn", "x...x.x.x...x.xo", 4, 58, 78, 1)]; OOM = [("pn", "..x...x...x...x.", 3, 60, 77)]; PR = [("pn", "x.....x.x.....x.", 3, 57, 75, 1)]
BA = "0:6:R 6:2:R 8:4:5 12:2:3 14:2:A || 0:4:R 4:4:5 8:6:O 14:2:A"; BB = "0:3:R 3:1:R 4:4:O 8:3:5 11:1:3 12:2:5 14:2:A || 0:6:R 6:2:3 8:4:5 12:2:6 14:2:A"; BO = "0:3:R 8:3:5 || 0:3:R 8:3:5 12:2:3 14:2:A"
BR = "0:2:R 2:2:R 6:2:R 8:2:R 10:2:5 12:2:O 14:2:R || 0:2:R 2:2:R 6:2:O 8:2:R 10:2:5 12:2:3 14:2:A"
def fast(b): s.tempo.append((s.t, b))
s.sec("Christmas night", "G | Cm6 | G/D | D7", lead=("pn", "D5:.5 G5:.5 B5:1 A5:.5 G5:.5 D5:1 | Eb5:.5 G5:.5 A5:.5 C6:.5 G5:1 Eb5:1 | B5:.5 D6:.5 G5:1 B5:.5 D5:.5 G5:1 | F#5:.5 A5:.5 C6:.5 A5:.5 D5:2", 0, 74, False), comp=[("pn", "x.......x.......", 3, 50, 66, 1)], vel=.76)
s.sec("Verse 1", VC, comp=P1, lead=("ld", V1), vel=.8, words="""It came out of a cracker with a comb and a joke
Purple tissue, split along one side
They all took theirs off by the end of the pudding
I wore mine home. It was a windy ride""")
s.sec("Verse 2", VC, comp=P1, bass=BA, drums=D1, fill=FILL, hold=[("b2", 3, 55, 71, 52)], lead=("ld", V2), vel=.87, words="""This morning I went out in it for milk and the news
The lady with the pug said, Merry day
I gave a little wave, just the wrist, like they do
And a van stopped dead and gave me right of way""")
s.sec("Chorus 1", CC, comp=P2, bass=BA, drums=D2, fill=FILL, hold=[("b2", 4, 55, 73, 74)], strum=[("el", "D.......D.....D.")], lead=[("gt", "r:4 | r:3 /D6:.5 Bb5:.5 | r:4 | r:3 /Eb6:.5 C6:.5 | r:4 | r:3 /B5:.5 D6:.5 | r:4 | r:3 /F#5:.5 A5:.5", 0, 80, False), ("ld", C1)], harm=("bv", 90), vel=1.02, crash=True, words="""Oh, I'm king until it's bin day
I reign until it rains
There's nobody to bow to me
But the lad who does the trains
Oh, long live me, and long live toast
And long live Boxing Day
It's only made of paper
But nobody's taken it away""")
fast(132)
s.sec("On the bus", BUS, comp=OOM, bass=BO, drums=VD, lead=[("b2", "r:4 | r:2 A4:.5' D5:.5' r:1 | r:4 | r:2 G4:.5' C5:.5' E5:1' | r:4 | r:2 F#4:.5' A4:.5' D5:1' | r:4 | r:2 Bb4:.5' G4:.5' E4:1'", 0, 72, False), ("ld", B1)], vel=.86, words="""I rode on the top deck of the number nineteen
I sat there at the front like a king on a coin
The driver said, your majesty, that's two pounds seventeen
And a small girl with a scooter asked if she could join""")
s.sec("The whole top deck", WHO, comp=[("pn", "x...x...x...x...", 4, 57, 77, 1)], bass="0:3:R 4:3:R 8:3:R 12:3:R", drums={"K": "x...x...x...x...", "1": "................" "x...x...x.x....."}, fill=TOMS, hold=[("st", 3, 57, 74, 60)],
    lead=[("bv", ANS, 0, 100, False), ("bv", under(ANS, WHO), 0, 92, False), ("b2", under(ANS, WHO, 2), 0, 92, False), ("b2", under(ANS, WHO, 3), 0, 90, False), ("ld", CALL)], vel=.98, words="""Who goes there? (Who goes there?)
One adult single! (One adult single!)
Where's your horse? (Where's your horse?)
It's in the wash! (In the wash, the wash!)""")
s.sec("Demands", RC, drums=ROCK, fill=FILL, bass=BR, strum=[("el", "D.mmD.mmD.D.mmDu" "D.mmD.mmD.mmD.Du")], lead=[("fz", "D4:.5' A4:.5 D4:.5' F4:.5 E4:1 D4:1 | r:2 A4:.5 G4:.5 F4:1 | Bb3:.5' Bb3:.5' D4:.5 Bb3:.5' F4:1 D4:1 | C4:.5' C4:.5' E4:1 G4:1 E4:1 | D4:.5' A4:.5 D4:.5' C5:.5 A4:1 F4:1 | r:2 D4:.5 F4:.5 A4:1 | G4:.5' G4:.5' Bb4:.5 G4:.5' D4:1 G4:1 | A4:1 G4:1 E4:1 C#4:1", 0, 84, False), ("ld", RK)], harm=("bv", 88), vel=1.05, crash=True, words="""I want a flag on the chip shop!
I want a trumpet at the door!
I want the swans to know my name!
I want one sprout, and not one more!""")
s.sec("Guitars", GC, drums=ROCK, fill=TOMS, bass=BR, comp=[("pn", "x...x...x...x...", 4, 57, 77, 1)], strum=[("el", "D.....D.D.....Du" "D.....D.D...D.uu")], lead=[("gt", GT, 0, 96, False), ("so", under(GT, GC), 0, 90, False), ("fz", under(GT, GC, 2), 0, 86, False)], vel=1.06, crash=True)
fast(68)
s.sec("Verse 3, by the window", V3C, comp=PR, lead=("ld", V3), vel=.76, words="""They've put my nan by the window with a cup and a straw
She looked at me a long time, and she sighed
I took it off my head and I set it on hers
She said, about time, and she tipped it to one side""")
fast(72)
s.sec("Chorus 2", CF, comp=P2, bass=BB, drums=D3, fill=TOMS, hold=[("b2", 4, 55, 74, 82), ("st", 4, 60, 81, 80)], strum=[("el", "D.....D.D.....D." "D.....D.D...D.Du")], lead=[("gt", "/C6:3 A5:1 | r:2 /E6:1 C6:1 | /D6:3 A5:1 | r:2 /F6:1 D6:1 | /C6:3 F5:1 | r:2 /C#6:1 E6:1 | /D6:2 /C#6:2 | r:2 /G5:.5 Bb5:.5 E6:1", 0, 82, False), ("ld", C2)], harm=("bv", 98), vel=1.09, crash=True, words="""Oh, she's boss until it's bin day
She reigns until it rains
She's knighted both the nurses
And the man who mends the drains
Oh, long live her, and long live toast
And long live Boxing Day
It's only made of paper
But nobody's taken it away""")
OUT = "F | A7 | Bb | Bbm6"
s.sec("Long live toast", OUT, comp=P2, bass=BB, drums=D3, hold=[("b2", 4, 55, 74, 86), ("st", 4, 60, 81, 78)], lead=[("gt", "/F6:1.5 C6:.5 A5:1 C6:1 | /E6:1.5 C#6:.5 A5:2 | /D6:1.5 F6:.5 D6:1 Bb5:1 | /C#6:2 Bb5:1 G5:1", 0, 94, False), ("so", under("/F6:1.5 C6:.5 A5:1 C6:1 | /E6:1.5 C#6:.5 A5:2 | /D6:1.5 F6:.5 D6:1 Bb5:1 | /C#6:2 Bb5:1 G5:1", OUT), 0, 88, False), ("fz", under("/F6:1.5 C6:.5 A5:1 C6:1 | /E6:1.5 C#6:.5 A5:2 | /D6:1.5 F6:.5 D6:1 Bb5:1 | /C#6:2 Bb5:1 G5:1", OUT, 2), 0, 84, False)], vel=1.08, crash=True)
s.sec("Lights out", "F/C | C7 | F | F", comp=PR, hold=[("b2", 3, 55, 71, 56)], lead=("ld", "r:.5 C5:.5 F5:.5 C5:.5 A4:.5 C5:1 A4:.5 | r:.5 C5:.25 E5:.25 G5:.5 E5:.5 C5:.5 Bb4:.5 E5:1 | r:4 | C5:1 A4:1 F4:2"), vel=.74, words="""It's only made of paper
Goodnight, your majesty

Two pounds seventeen""")
s.end("F", ("pn",), 6)
s.own_drums = True; s.drums_over = -2; s.space = .9; s.ride = {"Verse 1": -1, "Verse 3, by the window": -1, "Chorus 2": 1}
s.feel = "rock"; s.tag = "singing, theatrical, stacked choir, grand, playful"; s.wet = .18
