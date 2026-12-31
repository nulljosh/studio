import math
from band import Song, track, kit
# No words. A tumble dryer runs at night with one wet shoe in it: it thumps, it rattles, it gets far too excited, and then it cools and ticks. The low drum lands every six steps against the four, which is the shoe going round. A slow tune for piano that never notices the drums.
KNOCK = {"X": "x.........x..x.." "................" "...x..x........." "............x.x.", "3": "x.....x.....x..." "..x.....x.....x." "....x.....x....." "x.....x.....x...", "s": "................" "......o.o.oooo.." "................" "....o.ooo......."}
TICKS = {"X": "x..............." "......x........." "............x..." "................", "B": "................" "..........o....." "................" "...o............"}
LATE = {"B": "x..............." "................" "......o........." "................", "X": "..........o....." "................" "................" "............o..."}
BREAK = {"K": "x.x.......x..x..", "S": "....X..g.g..X..g", "H": "x.xxx.xxx.xxx.x.", "O": "..............x."}  # one bar of ordinary drumming, cut into eight pieces and dealt out again below
EXTRA = {"r": {"S": "qq"}, "t": {"H": "tt", "K": "x."}, "h": {"H": "qr"}, "b": {"1": "x.", "3": ".x"}, "k": {"K": "xx", "H": "x."}, "-": {}, "n": {"S": "X.", "L": "x."}}
def cut(*bars):
    out = {k: "" for k in "KSHO13L"}
    for b in bars:
        assert len(b) == 8, b
        for q in b:
            for k in out: out[k] += (BREAK.get(k, "." * 16)[int(q) * 2:int(q) * 2 + 2] if q.isdigit() else EXTRA[q].get(k, "..")).ljust(2, ".")
    return out
HALF = cut("0-2-5-6-", "0--12-6h", "0-2-5t6-", "01-26-n-", "0-2-5-6-", "03-t2-6-", "0-2h5-6b", "012-6rn-")
DRILL = cut("01230567", "0123t56r", "01520562", "0h23r5n7", "01230k67", "50215t6h", "0122056r", "k123brnr")
DRILL2 = cut("0r2t0k6h", "01250n6r", "0t2h51n7", "k12rrr6-", "02215h62", "0b2n0t6r", "51k2h067", "0r-rtrnr")
WILD = cut("k12h0n6t", "01r2k56r", "0t25h1nr", "012rb06h", "k1h25t6r", "0r2n01rn", "50t2k5h7", "rrrrtrnb")
LAST = {"K": "x...............", "S": "........q.r.q.qq", "X": "....x..........."}
A = "Bbm9 | Bbm9 | Gbmaj7#11 | Gbmaj7#11 | Ebm9 | Ebm9 | Ab6 | F7sus4"; B = "Dbmaj9 | Dbmaj9 | Bbm9 | Bbm9 | Gbmaj7#11 | Ab6 | Ebm9 | F7sus4"
TA = "F5:3 r:.5 Ab5:.5 | C6:2 Bb5:1 Ab5:1 | F5:3 r:1 | r:1 Db5:1 C5:1 Bb4:1 | Gb5:3 r:.5 F5:.5 | Eb5:1 Db5:1 F5:1 Bb4:1 | C5:3 Eb5:1 | F5:2.5 r:1.5"
TB = "r:.5 Ab5:.5 Db6:2 C6:1 | Ab5:1.5 F5:.5 Eb5:2 | r:.5 F5:.5 C6:2 Ab5:1 | Bb5:1.5 F5:.5 Db5:2 | r:.5 Bb5:.5 F5:1 Gb5:1 C6:1 | Ab5:1.5 C6:.5 Eb5:2 | r:.5 Gb5:.5 Bb5:1 Db6:1 F5:1 | C6:2 Bb5:1 F5:1"
TA2 = "F5:1.5 C5:.5 F5:1 Ab5:1 | C6:1.5 Db6:.5 Bb5:2 | r:.5 F5:.5 Gb5:.5 F5:.5 Db5:2 | C5:1 Db5:1 F5:1 Bb5:1 | Gb5:2 Bb5:1 Db6:1 | F5:1 Eb5:.5 Db5:.5 Bb4:2 | C5:1.5 Eb5:.5 Ab5:2 | C6:1 Bb5:1 F5:2"
TB2 = "Db6:1 Ab5:1 C6:1 F5:1 | Eb5:1 F5:.5 Ab5:.5 Db6:2 | C6:1 F5:1 Ab5:1 Db5:1 | F5:1.5 Ab5:.5 Bb5:2 | r:1 C6:1 Bb5:1 Gb5:1 | F5:1 Eb5:1 C6:2 | Bb5:1 Gb5:1 F5:1 Eb5:1 | F5:3 r:1"
PA = """Bb3:.5 F4:.5 C5:.5 Db5:.5 Ab4:1 F4:1 | r:.5 F4:.5 Ab4:.5 C5:.5 F5:1 r:1 | Gb3:.5 Db4:.5 F4:.5 Bb4:.5 C5:1 Bb4:1 | r:.5 Db4:.5 F4:.5 Gb4:.5 Bb4:1 r:1 |
 Eb3:.5 Bb3:.5 Gb4:.5 Bb4:.5 F4:1 Db4:1 | r:.5 Bb3:.5 Db4:.5 F4:.5 Gb4:1 r:1 | Ab3:.5 Eb4:.5 F4:.5 C5:.5 Ab4:1 Eb4:1 | F3:.5 C4:.5 Eb4:.5 Bb4:.5 C5:1 r:1"""
PB = """Db4:.5 Ab4:.5 C5:.5 F5:.5 Eb5:1 Ab4:1 | r:.5 F4:.5 Ab4:.5 Db5:.5 C5:1 r:1 | Bb3:.5 F4:.5 Ab4:.5 C5:.5 Db5:1 F4:1 | r:.5 Db4:.5 F4:.5 Ab4:.5 C5:1 r:1 |
 Gb3:.5 Db4:.5 Bb4:.5 C5:.5 F5:1 Bb4:1 | Ab3:.5 Eb4:.5 C5:.5 F5:.5 Eb5:1 C5:1 | Eb4:.5 Gb4:.5 Bb4:.5 F5:.5 Db5:1 Bb4:1 | F4:.5 Bb4:.5 C5:.5 Eb5:.5 F5:1 r:1"""
SQ = """F5:.25' r:.25 C6:.25' Ab5:.25' r:.5 Db5:.25' F5:.25' r:1 Bb5:.25' Ab5:.25' r:.5 | r:1.5 C5:.25' Db5:.25' F5:.25' r:.75 Ab5:.25' C6:.25' r:.5 | F5:.25' r:.25 Bb5:.25' Gb5:.25' r:.5 C5:.25' Db5:.25' r:1 F5:.25' Gb5:.25' r:.5 | r:1 Bb5:.25' C6:.25' Db6:.25' C6:.25' r:.5 F5:.25' r:.25 Db5:.25' Bb4:.25' r:.5 |
 Gb5:.25' r:.25 Bb5:.25' F5:.25' r:.5 Db5:.25' Eb5:.25' r:1 Gb5:.25' Bb5:.25' r:.5 | r:1.5 Db6:.25' Bb5:.25' Gb5:.25' r:.75 F5:.25' Eb5:.25' r:.5 | C6:.25' r:.25 Ab5:.25' Eb5:.25' r:.5 F5:.25' Ab5:.25' r:1 C6:.25' Eb6:.25' r:.5 | F5:.25' C6:.25' Bb5:.25' Eb5:.25' F5:.25' C6:.25' Bb5:.25' Eb5:.25' F5:.5' r:1.5"""
SQ2 = """r:.75 Ab5:.25' C6:.25' r:.25 Eb5:.5' r:.75 F5:.25' Db6:.25' r:.25 C6:.5' | Ab5:.25' F5:.25' Db5:.25' r:1.25 C5:.25' Eb5:.25' Ab5:.25' r:1.25 | r:.75 F5:.25' Ab5:.25' r:.25 C6:.5' r:.75 Db5:.25' Bb5:.25' r:.25 Ab5:.5' | C6:.25' Ab5:.25' F5:.25' r:1.25 Db5:.25' F5:.25' Bb5:.25' r:1.25 |
 r:.75 Gb5:.25' Bb5:.25' r:.25 F5:.5' r:.75 C5:.25' Db6:.25' r:.25 Bb5:.5' | Eb5:.25' Ab5:.25' C6:.25' r:1.25 F5:.25' Ab5:.25' Eb6:.25' r:1.25 | r:.75 Bb5:.25' Db6:.25' r:.25 Gb5:.5' r:.75 Eb5:.25' F5:.25' r:.25 Bb5:.5' | C6:.25' Bb5:.25' F5:.25' Eb5:.25' C6:.25' Bb5:.25' F5:.25' Eb5:.25' C5:.5' r:1.5"""
DR = "r:2 F6:.5 r:1.5 | r:4 | r:3 C6:.5 r:.5 | r:4 | r:1 Db6:.5 r:2.5 | r:4 | r:2.5 Eb6:.5 r:1 | r:4"
ACID = "0:1:R! 2:1:O 3:1:R 5:1:7~ 6:2:R 9:1:O 10:1:5 12:1:R 14:1:O~ 15:1:7 || 0:2:R! 3:1:R 4:1:O 7:1:3~ 8:1:R 10:1:R 11:1:O 13:2:5~ || 0:1:R! 1:1:R 3:1:O~ 6:1:R 7:1:7 8:2:5 11:1:R 12:1:O 14:2:3~ || 0:2:R! 4:1:O 5:1:7 6:1:5 9:1:R 10:1:O~ 12:1:R 13:1:R 15:1:A || 0:1:R! 2:1:R 4:2:O~ 7:1:5 8:1:R 9:1:7 12:2:R 14:1:3 15:1:5 || 0:1:R! 3:2:5~ 6:1:O 8:1:R 9:1:R 11:1:7 12:1:O 14:1:R || 0:2:R! 2:1:O 5:1:R 6:2:3~ 9:1:5 10:1:R 13:1:O 14:1:7 || 0:1:R! 1:1:O 2:1:R 3:1:O 4:1:5 5:1:7 6:1:R 7:1:O 8:4:R~"
SUB = "0:12:R || 0:6:R 10:4:5 || 0:12:R || 0:8:R 12:3:A"
s = Song("One Shoe in the Dryer", 148, {
    "ld": track("The Slow Tune", 81, mix=-4), "pn": track("Upstairs Piano", 0, pan=-.2, mix=-1), "sq": track("Loose Button", 81, pan=.45, mix=-11), "vb": track("Drip", 11, pan=.5, mix=-7), "ep": track("Warm Keys", 4, pan=.25, mix=-7),
    "pd": track("Cold Pad", 89, mix=-8), "st": track("Synth Strings", 50, pan=-.15, mix=-9), "ch": track("Choir", 52, mix=-9), "bs": track("Acid Bass", 39, mix=1), "dr": kit("Roots Kit", -4, gm=25)}, swing=0, seed=1971, by="In the spirit of Aphex Twin")
s.sec("Door shut", A, lead=[("pn", PA, 0, 72, False), ("vb", DR, 0, 52, False)], vel=.76)
s.sec("One shoe", A, drums=KNOCK, lead=[("pn", PA.replace("Ab4:1 F4:1", "F4:1 Ab4:1").replace("C5:1 Bb4:1", "Bb4:1 F4:1"), 0, 72, False), ("ld", TA, 0, 70)], hold=[("pd", 4, 52, 72, 58)], vel=.82)
s.sec("Warming up", B, drums=HALF, bass=SUB, lead=[("pn", PB, 0, 76, False), ("ld", TB, 0, 80)], hold=[("pd", 4, 52, 73, 66)], vel=.92)
s.sec("Loose change", A, drums=DRILL, bass=ACID, lead=[("sq", SQ, 0, 80, False)], hold=[("ep", 4, 53, 74, 62)], vel=1.0, crash=True)
s.sec("The slow tune, not noticing", A, drums=DRILL2, bass=ACID, lead=[("sq", SQ, -12, 58, False), ("ld", TA2, 0, 88)], hold=[("st", 4, 55, 77, 72)], vel=1.03)
s.sec("It stops to think", B, drums=TICKS, lead=[("pn", PB.replace("Eb5:1 Ab4:1", "C5:1 Eb5:1").replace("Db5:1 F4:1", "Ab4:1 C5:1"), 0, 70, False), ("vb", DR.replace("C6:.5", "Ab5:.5").replace("F6:.5", "Eb6:.5").replace("Db6:.5", "F6:.5").replace("r:2.5 Eb6:.5", "r:2.5 Bb5:.5"), 0, 50, False)], hold=[("pd", 4, 52, 73, 70), ("ch", 3, 55, 72, 46)], vel=.74)
s.sec("Buttons", A, drums=HALF, bass=ACID, lead=("ep", "r:3 Ab4:.5' C5:.5' | r:4 | r:3 F4:.5' Bb4:.5' | r:4 | r:3 Gb4:.5' Db5:.5' | r:4 | r:3 C5:.5' Eb5:.5' | C5:.25' r:.5 Bb4:.25' F4:.5' r:2.5", 0, 78, False), vel=.94)
s.sec("Far too hot", B, drums=WILD, bass=ACID, lead=[("sq", SQ2, 0, 78, False), ("ld", TB2, 0, 90)], hold=[("st", 4, 57, 79, 76)], vel=1.06, crash=True)
s.sec("Far too hot, with neighbours", A, drums=DRILL, fill=LAST, bass=ACID.replace("0:1:R! 2:1:O 3:1:R", "0:1:R! 1:1:7 3:1:R"), lead=[("sq", SQ, 0, 74, False), ("pn", PA, 12, 84, False), ("ld", TA, 0, 92)], hold=[("ch", 4, 55, 77, 80), ("st", 4, 57, 79, 72)], vel=1.09, crash=True)
s.sec("Somebody opens the door", B, drums=HALF, fill=LAST, bass=SUB, lead=[("pn", PB, 0, 74, False), ("ld", TB, -12, 76)], hold=[("pd", 4, 52, 73, 66), ("ch", 3, 55, 72, 52)], vel=.9)
s.sec("Cooling", A, drums=TICKS, lead=[("pn", PA.replace("F5:1 r:1", "C5:1 r:1").replace("Gb4:1 r:1", "Bb4:1 r:1"), 0, 68, False), ("vb", TA.replace("r:.5 Ab5:.5", "r:1"), 0, 48, False)], hold=[("pd", 4, 52, 72, 52)], vel=.74)
s.sec("Last tick", "Bbm9 | Gbmaj7#11 | Dbmaj9 | Dbmaj9", drums=LATE, lead=("pn", "Bb3:.5 F4:.5 C5:.5 Db5:.5 F5:2 | Gb3:.5 Db4:.5 Bb4:.5 C5:.5 F5:2 | Db4:.5 Ab4:.5 C5:.5 Eb5:.5 Ab5:2 | r:1 C5:.5 Eb5:.5 F5:2", 0, 62, False), vel=.7)
s.end("Dbmaj9", ("pn", "pd"), 8)
for b in range(int(s.t * 2)): s.pb.append(("pd", b / 2, int(8192 + 260 * math.sin(b * .19) + 120 * math.sin(b * .53))))  # the pad sits a little out of tune and never stays put
s.own_drums = True; s.drums_over = -1; s.space = 1.1; s.ride = {"It stops to think": -1, "Far too hot": 1}
s.feel = "hiphop"; s.tag = "instrumental, no singing"; s.wet = .2
