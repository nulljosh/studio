from band import Song, track, kit
import chop
# No words. A box of records is sitting on a basement floor and the water is coming in; somebody carries it up the stairs. The record is our own "Map of the Lake Road", down two steps.
DRIP = {"X": "..........o....." "......o........." "............o..." "...o......o.....", "B": "................" "..............o." "......o........." "................"}
D1 = {"K": "x..x..x........." "x.x....x..x..x.." "x..x..x....x...." "x..x...x.x....x.", "S": "....X..g....X.g." "....X..g....X.g." "....X.g.....X..g" "....X.g.....X.Xg", "R": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x...", "O": "................" "..............x." "................" "..........x....."}
D2 = {"K": "x..x..x...x..x.." "..x...x..xx....." "x..x..x...x..x.x" "..x..x...x..x...", "S": "....X..g.gX.X..g" "g...X..X.g..X.gg" "....X..g.gX.X..g" "g.X.X..g.gX..XqX", "H": "x.x.x.xxx.x.x.x." "x.xxx.x.x.x.x.x." "x.x.x.xxx.x.x.x." "x.x.x.x.x.xrx...", "C": "x..............." "................" "................" "................"}
D3 = {"K": "x.....x..x......" "x.x......x.x....", "S": "........X......g" "........X..g..g.", "H": "x.xxx.x.x.xxx.x." "x.x.x.xtx.x.x.x.", "3": "...........x...." "................"}
SOLO = {"K": "x..x..x....x...." "x..x..x...x..x.." "x.x..x.x..x....." "x...x...x.......", "S": "....X..g.gX.X..g" "g.X.X.gX.g..X.Xg" "....X.gg.gX.XqXX" "..XX..XX..XqXrXt", "R": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x........." "................", "1": "................" "................" "................" "x...............", "2": "................" "................" "................" "....x..........."}
D4 = {**D2, "T": "x.x.x.x.x.x.x.x.", "R": "x...x...x...x...", "K": "x..x..x...x..x.." "x.x...x..xx..x.." "x..x..x..xx..x.x" "x.x..x...x..x.x."}
FILL = {"K": "x.x...x.........", "S": "....X..g.gXqX.XX", "1": "........x.......", "3": "...........x.x.."}
FILL2 = {"K": "x..x..x..x..x...", "S": "g.X.g.X.XqXqXrXt", "C": "x..............."}
AC, BC = "Am9 | Gadd9 | Fmaj9 | Cmaj9 | Fmaj9 | Em7 | Dm9 | Cmaj9", "Ebmaj9 | Bbadd9 | Fmaj9 | Cmaj9 | Ebmaj9 | Bbadd9 | Dm9 | G7sus4"
VB1 = """r:1.5 E6:.5 r:2 | r:.5 B5:.5 r:2 D6:1 | r:2.5 C6:.5 r:1 | r:1 G5:.5 r:1.5 B5:1 | r:.5 A5:.5 r:1 E6:1 r:1 | r:3 B5:.5 G5:.5 | r:1 F5:.5 C6:.5 r:2 | r:.5 D6:.5 r:1 G5:.5 E5:1.5"""
VB2 = """A5:.5 E5:.5 C6:.5 B5:.5 r:2 | r:1 G5:.5 D5:.5 B5:1 r:1 | r:.5 C6:.5 A5:.5 E5:.5 F5:1 r:1 | r:2 G5:.5 E5:.5 D5:1 | F5:.5 A5:.5 E6:1 r:2 | D6:.5 B5:.5 G5:.5 E5:.5 r:2 | r:1 D5:.5 F5:.5 A5:.5 C6:.5 E6:1 | D6:.5 B5:.5 G5:1 r:2"""
T1 = """r:1 E5:1.5 D5:.5 C5:1 | B4:2.5 r:.5 D5:.5 G5:.5 | A5:1.5 G5:.5 E5:1 C5:1 | D5:1 E5:2 r:1 | r:.5 C5:.5 F5:1 E5:.5 C5:.5 A4:1 | B4:1.5 D5:.5 G5:1 E5:1 | F5:1 A5:1.5 G5:.5 E5:1 | D5:1 C5:2 r:1"""
T2 = """C6:1.5 B5:.5 A5:1 E5:1 | r:.5 D5:.5 G5:1 B5:1.5 A5:.5 | A5:1 C6:1 E5:1 F5:1 | G5:2.5 r:1.5 | A5:.5 C6:.5 A5:1 F5:.5 E5:.5 C5:1 | E5:1 G5:.5 B5:.5 D6:1 B5:1 | A5:1.5 F5:.5 D5:1 r:1 | E5:1 G5:1 C5:1.5 r:.5"""
T3 = """E5:.5 A5:.5 C6:1.5 B5:.5 E5:1 | D5:.5 G5:.5 B5:2 r:1 | C6:1 A5:.5 G5:.5 F5:1 A5:1 | B5:1 G5:.5 E5:.5 D5:1 r:1 | C5:.5 E5:.5 A5:1 C6:1 E5:1 | D6:1.5 B5:.5 G5:1 E5:1 | F5:.5 A5:.5 D6:1 C6:.5 A5:.5 F5:1 | E5:3 r:1"""
T4 = """G5:2 F5:.5 D5:.5 Eb5:1 | D5:1.5 F5:.5 Bb5:1 r:1 | A5:1.5 C6:.5 A5:.5 G5:.5 E5:1 | G5:2 E5:.5 D5:.5 B4:1 | Bb4:.5 Eb5:.5 G5:1 Bb5:1.5 G5:.5 | F5:1 D5:.5 C5:.5 Bb4:1 r:1 | A4:.5 D5:.5 F5:1 E5:.5 F5:.5 A5:1 | G5:1.5 F5:.5 D5:1 C5:1"""
FZ = """A3:1.5 G3:.5 A3:.5 C4:.5 E4:1 | D4:1 B3:.5 A3:.5 G3:2 | F3:1.5 A3:.5 C4:.5 E4:.5 C4:1 | E4:.5 D4:.5 B3:1 G3:2 | F3:.5 F3:.5 A3:1 C4:.5 A3:.5 E4:1 | E3:1 G3:.5 B3:.5 D4:1 B3:1 | D4:1.5 C4:.5 A3:.5 F3:.5 D3:1 | G3:1 E4:1 D4:.5 B3:.5 C4:1"""
FL = "r:4 | r:2 B5:.5 D6:.5 G5:1 | r:4 | r:1.5 G5:.5 B5:.5 D6:.5 E6:1 | r:4 | r:2 G5:.5 B5:.5 E5:1 | r:4 | r:2.5 E5:.5 G5:1"
BA = "0:3:R! 3:4:R 10:2:5 12:2:7 14:2:A || 0:3:R! 3:3:5 7:3:O 10:5:R || 0:3:R! 3:4:R 8:2:3 11:3:5 14:2:R || 0:4:R! 7:2:5 10:2:3 13:3:A"
BB = "0:3:R! 3:3:R 6:4:O 10:3:5 13:3:7 || 2:4:R! 6:2:3 9:3:5 12:4:R || 0:3:R! 3:3:5 6:4:R 10:3:O 13:3:3 || 0:2:R! 2:3:R 5:4:5 9:3:R 12:4:A"
s = Song("Water in the Basement", 84, {
    "ld": track("Saxophone", 66, pan=.1, mix=-2), "smp": track("Old Folk Record", 53, mix=3), "vb": track("Dripping Pipe", 11, pan=.45, mix=-7), "fl": track("Flute", 73, pan=-.35, mix=-6), "ch": track("Choir", 52, mix=-8),
    "or": track("Organ", 18, pan=.25, mix=-11), "st": track("Strings", 48, pan=-.1, mix=-7), "fz": track("Fuzz Guitar", 30, pan=.2, mix=-6), "bs": track("Bass", 33, mix=3), "dr": kit("Liverpool Kit", 2, gm=8)}, swing=.1, seed=1996, by="In the spirit of DJ Shadow")
CUT = []
def sec(name, chords, cuts=None, tone="open", db=0, tune=True, **kw):
    if cuts: CUT.append((name, cuts, tone, db, tune))
    s.sec(name, chords, **kw)
# parts of the record: C D E its choruses, B the bridge, V its first verse. Down two, a chorus runs Am9, G, Fmaj9, Cmaj9, Fmaj9, Em7, Dm9, Cmaj9; the bridge Ebmaj9, Bb, Fmaj9, Cmaj9, Ebmaj9, Bb, Dm9, G7sus4
sec("Down the stairs", "Cmaj9 | G6 | Fmaj9 | Cmaj9", "0:16:V0.0 | 0:16:V1.0 | 0:16:V2.0 | 0:4:V3.0 4:4:V3.0 8:4:V3.0 12:4:V3.0r", tone="low", db=3, drums=DRIP, vel=.68)
sec("Water on the floor", AC, "0:6:C0.0 6:10:C0.1 | 0:8:C1.0 8:8:C1.2 | 0:16:C2.0 | 0:8:C3.0 8:8:C3.0r | 0:6:C4.0 6:6:C4.0 12:4:C4.3 | 0:16:C5.0 | 0:8:C6.0 8:8:C6.2 | 0:4:C7.0 4:4:C7.0 8:8:C7.2r",
    tone="low", db=3, tune=False, drums=DRIP, fill={"S": "............XqXr", "K": "x..............."}, bass="0:10:R 12:4:5 || 0:14:R", lead=("vb", VB1, 0, 78, False), vel=.8)
sec("First break", AC, "0:3:D0.0 3:3:D0.0 6:10:D0.2 | 0:6:D1.0 6:10:D1.1 | 0:4:D2.0 4:4:D2.0 8:8:D2.2 | 0:10:D3.0 10:6:D3.2 | 0:3:D4.0 3:5:D4.0 8:8:D4.1 | 0:8:D5.0 8:8:D5.0 | 0:6:D6.0 6:4:D6.1 10:6:D6.2r | 0:8:D7.0 8:4:D7.2 12:4:D7.2",
    tune=False, db=1, drums=D1, fill=FILL, bass=BA, lead=("vb", VB2, 0, 70, False), vel=.98, crash=True)
sec("The box", AC, "0:16:C0.0 | 0:8:C1.0 8:8:C1.0 | 0:8:C2.0 8:8:C2.2 | 0:16:C3.0 | 0:16:C4.0 | 0:8:C5.0 8:8:C5.2 | 0:16:C6.0 | 0:8:C7.0 8:8:C7.0r",
    tune=False, db=-2, drums=D1, fill=FILL2, bass=BA, hold=[("st", 3, 55, 74, 66)], lead=("ld", T1), vel=.96)
sec("Drums, alone", "Am9 | Am9 | Am9 | Am9", "0:2:C0.0 | 0:2:C0.0 10:2:C0.1 | 0:2:C0.0 3:2:C0.0 6:2:C0.0 | 0:1:C0.0 1:1:C0.0 2:1:C0.0 3:1:C0.0 4:4:C0.2r", drums=SOLO, vel=1.04, crash=True)
sec("What was in it", BC, "0:16:B0.0 | 0:8:B1.0 8:8:B1.2 | 0:16:B2.0 | 0:8:B3.0 8:8:B3.2r | 0:16:B4.0 | 0:6:B5.0 6:10:B5.1 | 0:16:B6.0 | 0:4:B7.0 4:4:B7.0 8:8:B7.2",
    tune=False, drums=D3, fill=FILL, bass="0:6:R! 6:3:R 9:5:5 14:2:A || 0:8:R! 10:3:3 13:3:O", hold=[("ch", 4, 55, 76, 78), ("or", 3, 48, 67, 60)], lead=("ld", T4), vel=.92)
sec("Second break", AC, "0:2:E0.0 2:2:E0.0 4:4:E0.2 8:8:E8.0 | 0:3:E1.0 3:3:E1.0 6:10:E9.1 | 0:4:E2.0 4:4:E10.0 8:8:E10.2r | 0:6:E3.0 6:6:E3.0 12:4:E11.2 | 0:2:E4.0 2:2:E4.0 4:4:E4.0 8:8:E12.2 | 0:8:E5.0 8:8:E13.0r | 0:3:E6.0 3:3:E6.0 6:10:E14.1 | 0:4:E7.0 4:4:E7.0 8:8:E15.2",
    tune=False, db=2, drums=D2, fill=FILL2, bass=BB, lead=[("fl", FL, 0, 74, False), ("fz", FZ, 0, 82, False)], vel=1.05, crash=True)
sec("Under water", BC, "0:16:B0.0r | 0:16:B1.0 | 0:16:B2.0r | 0:16:B3.0 | 0:8:B4.0r 8:8:B4.0 | 0:16:B5.0 | 0:16:B6.0r | 0:16:B7.0",
    tone="low", db=4, tune=False, bass="0:15:R", hold=[("st", 3, 55, 73, 70)], lead=("vb", "r:2 G5:.5 r:1.5 | r:1 F5:.5 r:2.5 | r:3 C6:1 | r:1.5 G5:.5 r:1 B5:1 | r:1 D6:.5 r:2.5 | r:2 Bb5:.5 F5:.5 r:1 | r:1 A5:1 r:1 E6:1 | r:2 D5:1 C5:1", 0, 64, False), vel=.7)
sec("Carrying it up", AC + " | " + AC, "0:16:E0.0 | 0:8:E1.0 8:8:E1.2 | 0:16:E2.0 | 0:6:E3.0 6:10:E3.1 | 0:16:E4.0 | 0:8:E5.0 8:8:E5.0 | 0:16:E6.0 | 0:8:E7.0 8:8:E7.2 | 0:3:E8.0 3:3:E8.0 6:10:E8.1 | 0:6:E9.0 6:6:E9.0 12:4:E9.3 | 0:8:E10.0 8:4:E10.2 12:4:E10.2 | 0:16:E11.0 | 0:4:E12.0 4:4:E12.0 8:8:E12.2 | 0:6:E13.0 6:10:E13.1 | 0:8:E14.0 8:8:E14.2 | 0:16:E15.0",
    tune=False, drums=D4, fill=FILL2, bass=BB, hold=[("ch", 4, 57, 79, 84), ("st", 4, 57, 78, 78), ("or", 3, 48, 67, 64)], lead=[("fl", FL + " | " + VB2.replace("A5:.5 E5:.5 C6:.5 B5:.5 r:2", "r:2 C6:.5 B5:.5 E5:1"), 0, 66, False), ("ld", T2 + " | " + T3)], vel=1.08, crash=True)
sec("Drying on the line", "Cmaj9 | G6 | Fmaj9 | Cmaj9 | Am11 | G7sus4 | Fmaj9 | Cmaj9", "0:16:V8.0 | 0:16:V9.0 | 0:16:V10.0 | 0:8:V11.0 8:8:V11.2 | 0:16:V12.0 | 0:16:V13.0 | 0:16:V14.0 | 0:12:V3.0",
    db=1, drums=DRIP, bass="0:14:R || 0:14:R || 0:8:R 8:6:5", lead=("ld", "r:2 G5:1 E5:1 | D5:3 r:1 | r:2 A5:1 G5:1 | E5:3 r:1 | r:1 C5:1 E5:1 A5:1 | G5:2 D5:1 r:1 | C5:1 F5:1 A5:1 G5:1 | E5:4", 0, 74), vel=.74)
s.end("Cmaj9", ("st",), 6)
s.record = dict(song="joni", up=-2, parts={"V": 4, "C": 20, "D": 44, "B": 52, "E": 60}, cuts=CUT); chop.note_in(s)
s.own_drums = True; s.drums_over = 2; s.space = 1.1; s.ride = {"Under water": -1, "Drums, alone": 1, "Carrying it up": 1}; s.feel = "hiphop"
s.tag = "instrumental, dark, dusty, slow, huge drums"; s.wet = .1
