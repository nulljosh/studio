from band import Song, track, kit
# Still changing an ex's winter tyres. Dark and slow, then the beat turns over and he just drives.
A0 = {"K": "x.........x.....", "X": "........o......."}
A = {"K": "x.....x...x....." "x......x..x..x.." "x.....x...x....." "x..x......x.....", "X": "....X.......X..." "....X.......X..." "....X.......X..." "....X.......X.g.", "H": "x.xxx.x.xrx.x.x." "x.x.x.xtx.x.xxx." "x.xxx.x.xrx.x.x." "x.x.xqx.x.x.x.xr"}
A2 = {**A, "K": "x......x..x..x.." "x..x......x....." "x......x..x..x.." "x.....x.x.x.....", "L": "....x.......x...", "O": "..............x." "................" "......x........." "..............x."}
B = {"K": "x..x...x..x....." "x..x......x..x.." "x..x...x..x....." "x..x..x...x...x.", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X..g....X.g.", "H": "x.x.x.xxx.x.x.x." "x.x.x.x.x.xxx.x." "x.x.x.xxx.x.x.x." "x.x.xrx.x.x.xtx.", "B": "..........o....." "................" "..o............." "............o..."}
B2 = {**B, "L": "....X.......X...", "O": "..x.......x....." "..........x..x.." "..x.......x....." "..x...x...x....."}
FILL = {"K": "x......x........", "S": "....X.....X.XrXq", "H": "x.x.x.x.x......."}; STOP = {"K": "x.......", "X": "....X..."}
VC, SC = "Ebmaj9 | Dm7 | Gm9 | Cm9", "Cm9 | Gm9 | Ebmaj9 | D7b9"
V1 = """r:.5 G4:.25 G4:.25 Bb4:.5 A4:.5 G4:.5 F4:.5 G4:1 | r:.5 F4:.25 F4:.25 A4:.5 F4:.5 D4:1 r:1 | r:.5 G4:.25 G4:.25 Bb4:.5 D5:.5 C5:.5 Bb4:.5 G4:1 | r:.5 Eb4:.25 G4:.25 Bb4:.5 G4:.5 Eb4:1 r:1 |
 D5:.25 D5:.25 D5:.25 Bb4:.25 D5:.5 C5:.5 Bb4:.5 G4:.5 r:1 | r:.5 F4:.25 A4:.25 C5:.5 A4:.5 F4:1 r:1 | D5:.25 D5:.25 F5:.25 D5:.25 F5:.5 D5:.5 C5:.5 Bb4:.5 r:1 | r:.5 Eb4:.25 G4:.25 C5:.5 Bb4:.5 G4:1 r:1"""
V2 = """Bb4:.25 Bb4:.25 Bb4:.25 C5:.25 D5:.5 r:.5 C5:.25 Bb4:.25 G4:.5 r:1 | r:1 A4:.25 A4:.25 C5:.5 A4:.5 F4:.5 r:1 | Bb4:.25 Bb4:.25 Bb4:.25 D5:.25 F5:.5 r:.5 D5:.25 C5:.25 Bb4:.5 r:1 | r:1 G4:.25 G4:.25 Bb4:.5 G4:.5 Eb4:.5 r:1 |
 D5:.25 D5:.25 F5:.25 D5:.25 G5:.5 r:.5 D5:.25 C5:.25 Bb4:.5 r:1 | r:1 C5:.25 C5:.25 D5:.5 C5:.5 A4:.5 r:1 | D5:.25 D5:.25 F5:.25 D5:.25 F5:.5 r:.5 G5:.25 F5:.25 D5:.5 r:1 | r:1 C5:.25 C5:.25 Eb5:.5 D5:.5 G4:.5 r:1"""
V3 = """r:.5 Eb5:.5 D5:.5 C5:.5 r:.5 C5:.25 D5:.25 Eb5:1 | r:.5 D5:.5 Bb4:.5 G4:.5 r:.5 Bb4:.25 C5:.25 D5:1 | r:.5 Bb4:.5 D5:.5 G5:.5 r:.5 F5:.25 D5:.25 Bb4:1 | r:.5 F#4:.5 A4:.5 C5:.5 Eb5:.5 D5:1 r:.5 |
 r:.5 G5:.5 Eb5:.5 C5:.5 r:.5 Eb5:.25 F5:.25 G5:1 | r:.5 F5:.5 D5:.5 Bb4:.5 r:.5 D5:.25 F5:.25 D5:1 | r:.5 G5:.5 F5:.5 D5:.5 r:.5 Bb4:.25 D5:.25 G5:1 | r:.5 F#5:.5 D5:.5 C5:.5 A4:.5 D5:1 r:.5"""
HK = """G4:1 Bb4:.5 D5:1 C5:.5 Bb4:1 | A4:1 C5:.5 A4:1.5 r:1 | Bb4:1 D5:.5 F5:1 D5:.5 Bb4:1 | G4:.5 Bb4:.5 D5:1 C5:1 r:1 | G4:1 Bb4:.5 D5:1 Eb5:.5 D5:1 | C5:1 A4:.5 F4:1.5 r:1 | D5:.5 D5:.5 F5:1 D5:.5 C5:.5 Bb4:1 | Eb5:.5 D5:.5 C5:1 G4:1 r:1"""
HK2 = """Bb4:1 D5:.5 G5:1 F5:.5 D5:1 | C5:1 F5:.5 D5:1.5 r:1 | D5:1 F5:.5 A5:1 G5:.5 F5:1 | Eb5:.5 G5:.5 F5:1 Eb5:1 r:1 | Bb4:1 D5:.5 G5:1 Bb5:.5 G5:1 | F5:1 D5:.5 A4:1.5 r:1 | D5:.5 D5:.5 F5:1 G5:.5 F5:.5 D5:1 | Eb5:.5 D5:.5 C5:1 Bb4:1 r:1"""
TR = """r:1 G5:1.5 F5:.5 Eb5:1 | D5:2.5 r:.5 Bb4:.5 C5:.5 | D5:1 G5:1 F5:.5 D5:.5 Bb4:1 | A4:1 C5:.5 Eb5:.5 D5:2 | r:.5 Eb5:.5 G5:.5 Bb5:1 G5:.5 Eb5:1 | F5:1.5 D5:.5 Bb4:2 | G5:1 F5:.5 D5:.5 Bb5:1.5 G5:.5 | F#5:1 A5:1 D5:2"""
B8, B9 = "0:6:R 6:3:R 10:5:R || 0:7:R 7:2:5 10:3:R 13:3:R || 0:6:R 6:3:R 10:5:O~ || 0:3:R 3:5:R 10:4:R 14:2:A", "0:7:R 7:2:R 10:4:5 || 0:3:R 3:5:R 10:3:R 13:3:3 || 0:7:R 7:2:R 10:5:O~ || 0:3:R 3:3:5 6:3:R 10:4:R 14:2:A"
s = Song("Winter Tires", 74, {
    "ld": track("Lead Guitar", 27, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-9), "tr": track("Muted Trumpet", 59, pan=.15, mix=-2), "pn": track("Piano", 0, pan=-.2, mix=-4),
    "ep": track("Electric Piano", 4, pan=.25, mix=-6), "pd": track("Pad", 89, mix=-12), "bs": track("808", 39, mix=2), "dr": kit("SoCal Kit", -7, gm=0)}, seed=401, by="In the spirit of Drake")
PN, PN2 = [("pn", "x.....x.....x...", 4, 53, 72)], [("pn", "x..x..x...x..x..", 4, 55, 76)]; EP, EP2 = [("ep", "x...............", 5, 50, 74)], [("ep", "..x..x....x..x..", 3, 58, 76)]
s.sec("Intro", VC, comp=PN, hold=[("pd", 3, 55, 74, 62)], vel=.76)
s.sec("Verse 1", VC, 2, drums={"K": A0["K"], "X": A["X"], "H": A["H"]}, bass=B8, lead=("ld", V1), comp=EP, hold=[("pd", 3, 55, 74, 54)], vel=.86, words="""I still change your winter tires
First night of the snow
You say thanks with just a thumb
Like people I know
Jack in the trunk, lamp on my head
Knees gone cold and red
Neighbour came out, asked was I paid
I said, in a way""")
HOOK = "Drive safe, drive safe now\nCall me home\nDrive safe, drive slow now\nI'm not alone\nGood grip, good grip now\nBlack ice road\nSomeone else warms your seat\nI should have known"
s.sec("Hook 1", VC, 2, drums=A2, fill=STOP, bass=B8, lead=("ld", HK), harm=("bv", 78), comp=PN + EP2, hold=[("pd", 3, 58, 77, 64)], vel=.98, crash=True, words=HOOK)
s.sec("Verse 2", VC, 2, drums=A, bass=B8, lead=[("tr", "r:4 | r:4 | r:4 | r:3 C5:.5 D5:.5 | F5:1 D5:.5 r:2.5 | r:4 | r:4 | r:4", 0, 66, True), ("ld", V2)], comp=EP2, vel=.9, words="""Saw his boots by your door, size ten
I'm more of a twelve
Nice guy, he offered me some tea
Straight off of your shelf
And he's never changed one tire, man
He told me with pride
So I torqued every bolt up twice
And went for a drive""")
s.sec("Half hook", VC, bass="0:15:R", lead=("ld", " | ".join(HK.split("|")[:4])), comp=PN, hold=[("pd", 4, 55, 77, 70)], vel=.8, words="\n".join(HOOK.split("\n")[:4]))
s.tempo.append((s.t, 90)); s.swing = .12
s.sec("The drive", SC, 2, drums=B, fill=FILL, bass=B9, lead=("ld", V3), comp=PN2, vel=.98, crash=True, words="""Four-oh-one, empty lanes
Radio, just the news
Everyone safe in bed
Me and these old shoes
Salt trucks go by in twos
Lights on like a parade
Nobody threw a thing
I waved anyway""")
s.sec("Trumpet", SC, 2, drums=B2, fill=FILL, bass=B9, lead=("tr", TR, 0, 86, True), comp=EP2 + PN, hold=[("pd", 3, 55, 77, 62)], vel=1.0)
s.sec("Hook 2", VC, 2, drums=B2, fill=FILL, bass=B9, lead=[("tr", "r:4 | r:3 A5:.5 F5:.5 | r:4 | r:3 G5:.5 Eb5:.5 | r:4 | r:3 A5:.5 C6:.5 | r:4 | r:2.5 G5:.5 Eb5:.5 C5:.5", 0, 72, True), ("ld", HK2)], harm=("bv", 84), comp=PN2, hold=[("pd", 4, 58, 80, 72)], vel=1.06, crash=True, words=HOOK)
s.sec("Outro", VC, bass="0:15:R", comp=PN, lead=("tr", "r:2 D5:1 Bb4:1 | A4:3 r:1 | r:2 F5:.5 D5:.5 Bb4:1 | C5:1 G4:3", 0, 62, True), vel=.74)
s.end("Gm9", ("pn",), 5)
s.own_drums = True; s.drums_over = 0; s.space = .8; s.ride = {"Half hook": -1, "Hook 2": 1}
s.tag = "low, half singing half talking, tired, calm"
