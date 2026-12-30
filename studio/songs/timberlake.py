from band import Song, track, kit
# Two strangers in a hotel lift, neither wants to get out. Tight and dry, then it gets stuck and the lift music takes over.
D1 = {"K": "x.....x...x....." "x.....x..x....x." "x.....x...x....." "x..x..x...x..x..", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X..g....X.g.", "s": "..x..x....x..x.." "..x..x...xx....." "..x..x....x..x.." "..x..x..x..x...x", "H": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.xqx.x." "x.xxx.xxx.xxx.xx" "x.xxx.xtx.xxx..."}
D1B = {"K": "x.....x...x....." "x..x......x..x.." "x.....x...x...x." "x.....x.x.......", "s": "..x..x....x..x.." "..x.xx...xx....." "..x..x....x..x.." "..x..x..x..xx..x", "L": "............X..." "....X..........." "............X..." "....X.......X...", "B": "................" "..............o." "................" "......o........."}
D2 = {"K": "x.....x...x..x.." "x..x..x...x....." "x.....x...x..x.." "x..x..x..x....x.", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X..g....X.gX", "L": "....x.......x...", "O": "..x...x...x...x." "..x...x...x....." "..x...x...x...x." "..x...x...x...x.", "H": "x.x.x.x.x.x.x.x."}
PRE = {"K": "x...............", "s": "..x..x..x..x..x.", "H": "x.x.x.x.x.x.x.x."}
BOSSA = {"X": "x..x..x...x..x.." "..x...x..x..x...", "K": "x..x...xx..x...x", "H": "x.o.x.o.x.o.x.o."}
HALF = {"K": "x.........x....." "x......x..x....." "x.........x..x.." "x......x........", "S": "........X......." "........X......." "........X......g" "........X.....gX", "H": "x.x.x.x.x.x.xxx." "x.x.xrx.x.x.x.x." "x.x.x.x.x.x.xxx." "x.x.x.x.xtx.x..."}
FILL = {"K": "x.....x.........", "S": "....X...g.X.XXgX", "s": "..x..x.........."}; STOP = {"K": "x.....x.........", "L": "............X..."}
VC, PC = "Am9 | Am9 | Dm9 | E7#9", "Fmaj9 | G6 | Am9 | E7b9"
CC = "Fmaj9 | Em7 | Am9 | D9 | Fmaj9 | Em7 | Am9 | E7#9"
V1 = """r:.5 A4:.25 A4:.25 C5:.5 A4:.5 G4:.5 A4:1 r:.5 | r:1 E4:.25 G4:.25 A4:.5 G4:.5 E4:1 r:.5 | r:.5 D5:.25 D5:.25 F5:.5 D5:.5 C5:.5 A4:1 r:.5 | r:.5 G#4:.5 B4:.5 D5:.5 B4:1 r:1 |
 r:.5 A4:.25 A4:.25 C5:.5 E5:.5 D5:.5 C5:1 r:.5 | r:1 C5:.25 A4:.25 G4:.5 A4:.5 E4:1 r:.5 | r:.5 D5:.25 F5:.25 A5:.5 F5:.5 D5:.5 C5:1 r:.5 | r:.5 G#4:.5 B4:.5 E5:.5 D5:1 r:1"""
V2 = """A5:.5 G5:.25 E5:.25 r:.5 C5:.5 E5:.5 D5:.5 r:1 | r:.5 C5:.25 D5:.25 E5:.5 D5:.5 C5:.5 A4:1 r:.5 | A5:.5 F5:.25 D5:.25 r:.5 D5:.5 F5:.5 E5:.5 r:1 | r:.5 B4:.25 B4:.25 D5:.5 B4:.5 G#4:1 r:1 |
 A5:.5 G5:.25 E5:.25 r:.5 E5:.5 G5:.5 A5:.5 r:1 | r:.5 C5:.25 D5:.25 E5:.5 G5:.5 E5:.5 C5:1 r:.5 | D5:.25 D5:.25 F5:.5 A5:.5 F5:.5 D5:1 r:1 | r:.5 E5:.5 D5:.5 B4:.5 G#4:1 r:1"""
P = "A4:.5 C5:.5 E5:1 C5:.5 A4:1 r:.5 | B4:.5 D5:.5 E5:1 D5:.5 B4:1 r:.5 | C5:.5 E5:.5 G5:1 E5:.5 C5:1 r:.5 | E5:1 F5:.5 E5:.5 B4:1 r:1"
CH = """E5:.5 E5:.5 C5:.5 A4:1 r:.5 C5:.5 D5:.5 | E5:1 D5:.5 B4:1 r:1.5 | E5:.5 E5:.5 C5:.5 A4:1 r:.5 C5:.5 E5:.5 | F#5:1 E5:.5 D5:1 r:1.5 |
 A5:.5 A5:.5 G5:.5 E5:1 r:.5 C5:.5 D5:.5 | E5:.5 G5:.5 E5:.5 B4:1 r:1.5 | C5:.5 C5:.5 E5:.5 A5:1 r:.5 G5:.5 E5:.5 | D5:.5 B4:.5 G#4:1 E4:1 r:1"""
CH3 = " | ".join(CH.split("|")[:4]) + """ | C6:.5 C6:.5 A5:.5 E5:1 r:.5 G5:.5 A5:.5 | B5:.5 G5:.5 E5:.5 G5:1 r:1.5 | A5:.5 A5:.5 C6:.5 E6:1 r:.5 D6:.5 C6:.5 | B5:.5 G#5:.5 E5:1 A5:1 r:1"""
MUZAK = """r:.5 F5:.5 A5:.5 C6:1 A5:.5 E5:1 | F5:1 E5:.5 D5:.5 B4:1.5 r:.5 | r:.5 E5:.5 G5:.5 B5:1 G5:.5 E5:1 | A5:1 G5:.5 E5:.5 C5:2 | D5:.5 F5:.5 A5:1 D6:1.5 B5:.5 | G#5:1 B5:.5 D6:.5 E5:2 | C6:1.5 B5:.5 A5:1 E5:1 | G#5:1 B5:1 E6:2"""
TOP = """A5:1.5 G5:.5 E5:2 | G5:1 E5:.5 D5:.5 B4:2 | F5:1.5 E5:.5 D5:1 A4:1 | C5:1 E5:3 | A5:1.5 C6:.5 A5:2 | G5:1 B5:.5 G5:.5 E5:2 | F5:1.5 A5:.5 F5:1 D5:1 | C5:1 A4:3"""
HN = """r:2.5 C5:.25' E5:.25' A5:1 | r:4 | r:2.5 E5:.25' G5:.25' A5:.5' r:.5 | r:3 A4:.25' C5:.25' D5:.5' | r:4 | r:2.5 G5:.25' E5:.25' B4:.5' r:.5 | r:4 | r:2 G#4:.25' B4:.25' D5:.5' E5:1"""
BV = "0:3:R 3:1:R 6:3:O 10:2:R 13:2:5 || 0:3:R 6:2:R 9:1:7 10:3:R 14:1:5 || 0:3:R 3:1:R 6:3:O 10:2:R 13:2:3 || 0:3:R 6:2:5 10:2:R 13:1:R 14:2:A"
BC = "0:5:R 6:3:R 10:2:O 13:2:5 || 0:5:R 6:3:5 10:3:R 14:2:A || 0:4:R 4:1:R 6:3:O 10:3:R || 0:5:R 6:2:3 10:2:5 13:3:A"
s = Song("Hold the Elevator", 107, {
    "ld": track("Lead Guitar", 27, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-9), "cl": track("Clavinet", 7, pan=-.4, mix=-6), "ac": track("Nylon Guitar", 24, pan=.4, mix=-5), "fl": track("Flute", 73, mix=-2),
    "ep": track("Electric Piano", 4, pan=.2, mix=-6), "st": track("Strings", 48, mix=-9), "br": track("Horns", 61, pan=-.15, mix=-5), "bs": track("Synth Bass", 38, mix=2), "dr": kit("Neo Soul Kit", -8, gm=25)}, swing=.1, seed=107, by="In the spirit of Justin Timberlake")
CL, CL2 = [("cl", "x..x..x..x.x..x.", 2, 57, 72)], [("cl", ".x.x..xx...x.xx.", 2, 60, 76)]; AC, AC2 = [("ac", "3 . 2 1 . 3 2 .", 3)], [("ac", ". 1 . 2 3 . 2 1", 3)]; EP = [("ep", "x.....x...x.....", 4, 55, 76)]
s.sec("Intro", VC, drums={k: D1[k] for k in "sK"}, pick=AC, fill=STOP, vel=.82)
s.sec("Verse 1", VC, 2, drums=D1, bass=BV, lead=("ld", V1), pick=AC, vel=.9, words="""Lobby light, late again
Shoes in your left hand
Numbers counting to ten
Change of my plan
You said what floor, I said
Any floor at all
Every last button red
We own them all""")
PW = "Slow down the cables\nCut out the small talk\nNobody's waiting\nUp at the top"
s.sec("Pre 1", PC, drums=PRE, fill=STOP, bass="0:15:R", lead=("ld", P), comp=EP, hold=[("st", 3, 57, 76, 64)], vel=.88, words=PW)
HOOK = "Hold the elevator\nHold the door\nI can take it slower\nOne more floor\nHold the elevator\nWe're not done yet\nEvery time it opens\nClose it again"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=BC, lead=("ld", CH), harm=("bv", 78), comp=CL + EP, vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, 2, drums=D1B, bass=BV, lead=("ld", V2), comp=CL2, pick=AC2, vel=.92, words="""Bellman knows, doesn't say
He looks the other way
Your hair smells like the rain
Stuck on a slow train
Music's bad, let it play
Some flute from yesterday
We danced it anyway
Floor twenty-eight""")
s.sec("Pre 2", PC, drums={**PRE, "K": "x...x...x...x..."}, fill=STOP, bass="0:7:R 8:7:5", lead=("ld", P), comp=EP, pick=AC2, hold=[("st", 3, 57, 79, 72)], vel=.92, words=PW)
s.sec("Chorus 2", CC, drums=D2, fill=STOP, bass=BC, lead=[("br", HN, 0, 82, False), ("ld", CH)], harm=("bv", 80), comp=CL2 + EP, vel=1.02, crash=True, words=HOOK)
s.sec("Stuck", "Dm9 | G13 | Cmaj9 | Fmaj9 | Bm7b5 | E7b9 | Am9 | E7#9", drums=BOSSA, fill={"X": "x..x..x........."}, bass="0:6:R 6:2:5 8:6:R 14:2:5", lead=("fl", MUZAK, 0, 82, True), comp=[("ep", "x..x...x..x.x...", 4, 55, 76)], pick=[("ac", ". 2 3 . 1 . 3 2", 3)], vel=.78)
s.sec("Top floor", "Fmaj9 | Em7 | Dm9 | Am9", 2, drums=HALF, fill=FILL, bass="0:9:R 10:5:R || 0:7:R 7:3:5 10:5:R", lead=("ld", TOP), harm=("bv", 74), comp=EP, pick=AC, hold=[("st", 4, 57, 81, 74)], vel=.94, crash=True, words="""Top floor now
City looks small
Doors open up
That's all
We don't move
Neither one wants
To be the first
To fall""")
s.sec("Chorus 3", CC, drums=D2, fill=FILL, bass=BC, lead=[("br", HN, 0, 90, False), ("ld", CH3)], harm=("bv", 84), comp=CL + EP, hold=[("st", 3, 60, 79, 70)], vel=1.08, crash=True, words=HOOK)
s.sec("Going down", VC, 2, drums=D1, fill=STOP, bass=BV, lead=[("br", HN.replace("C5:.25' E5:.25' A5:1", "E5:.25' G5:.25' A5:1").replace("r:3 A4:.25' C5:.25' D5:.5'", "r:3 B4:.25' D5:.25' E5:.5'"), 0, 84, False)], comp=CL2, pick=AC, vel=.95)
s.end("Am9", ("ep",), 4)
s.own_drums = True; s.space = .6; s.ride = {"Stuck": -2, "Chorus 3": 1}
s.tag = "singing, falsetto, smooth, playful"
