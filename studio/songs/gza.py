from band import Song, track, kit
# A locksmith who listens to locks. The last one is his father's, and he runs out of other people's birthdays.
D1 = {"K": "x......xx......." "x..x......x....." "x......xx....x.." "x..x......x..x..", "S": "....X.......X..." "....X..g....X..." "....X.......X..." "....X.......X.g.", "H": "x...x...x...x..." "x...x...x.x.x..." "x...x...x...x..." "x...x.x.x...x..."}
D2 = {**D1, "R": "x.x.x.x.x.x.x.x.", "K": "x......xx..x...." "x..x......x..x.." "x......xx..x.x.." "x..x..x...x..x..", "O": "................" "..............x." "................" "......x........."}
D3 = {"3": "x.......x..x....", "K": "x.........x....." "x......x........", "S": "............X..." "....X.......X...", "B": "..x...x...x...x."}
DIAL = {"X": "o.o.o.x.o.o.o.x." "o.o.x...o.o.o.x."}
TICK = {"X": "o..o..x...o..o.." "x.....o..o....x.", "K": "x..............." "x.......x......."}
FILL = {"K": "x......xx.......", "S": "....X....g.X..XX", "3": "..........x....."}
VC, CC = "Ebm9 | Bmaj7 | Ebm9 | Bb7b9 | Abm9 | Ebm9 | Bmaj7 | Bb7b9", "Ebm9 | Bmaj7 | Abm9 | Bb7b9 | Ebm9 | Bmaj7 | Abm7 Bb7 | Ebm9"
P1 = """Eb3:.5 Bb3:.5 Gb4:.5 F4:.5 r:1 Eb4:.5 Bb3:.5 | r:1 B3:.5 Eb4:.5 Gb4:1.5 Bb4:.5 | F4:.5 Eb4:.5 Bb3:1 r:.5 Db4:.5 Eb4:1 | D4:.75 F4:.25 Ab4:.5 B4:.5 Bb4:2 |
 Ab3:.5 Eb4:.5 B4:.5 Bb4:.5 r:1 Gb4:.5 Eb4:.5 | r:.5 Bb3:.5 Db4:.5 F4:.5 Gb4:1 r:1 | Bb4:.5 Gb4:.5 Eb4:.5 B3:.5 r:2 | F4:.5 D4:.5 B3:.5 Ab3:.5 Bb3:1 r:1"""
P2 = """r:1 Gb4:.25 F4:.25 Eb4:.5 Bb3:.5 Eb4:.5 Gb4:1 | B3:.5 Gb4:.5 r:1 Bb4:.5 Gb4:.5 Eb4:1 | r:.5 F4:.5 Gb4:.5 Bb4:.5 Db5:1 r:1 | B4:.5 Bb4:.5 Ab4:.5 F4:.5 D4:1 r:1 |
 Eb4:.25 Gb4:.25 Ab4:.5 r:.5 B4:.5 Ab4:.5 Gb4:.5 Eb4:1 | Bb3:1 Eb4:.5 F4:.5 r:2 | r:1 Eb4:.5 Gb4:.5 B4:.5 Bb4:.5 Gb4:1 | D4:1 r:.5 F4:.5 B4:1 Bb4:1"""
P3 = "Eb3:1 Gb4:1 r:2 | r:2 Eb4:1 B3:1 | Eb3:1 F4:1 r:2 | r:1 D4:1 B3:1 Bb3:1 | Ab3:1 B4:1 r:2 | r:2 Gb4:1 Eb4:1 | B3:1 Bb4:1 r:2 | r:4"
H1 = """Eb4:.5 Gb4:.5 Bb4:1 r:.5 Ab4:.5 Bb4:.5 Gb4:.5 | Eb4:1 Gb4:1 r:2 | Ab4:.5 B4:.5 Ab4:1 r:.5 Gb4:.5 Ab4:.5 B4:.5 | Bb4:1 F4:1 r:2 |
 Eb4:.5 Gb4:.5 Bb4:1 Db5:.5 Bb4:.5 Gb4:1 | B4:.5 Bb4:.5 Gb4:.5 Ab4:.5 Bb4:1 r:1 | Ab4:.5 B4:.5 Eb5:1 D5:.5 Bb4:.5 Ab4:.5 F4:.5 | Gb4:1 Eb4:1 r:2"""
H2 = """Bb4:.5 Db5:.5 Eb5:1 r:.5 Db5:.5 Bb4:.5 Gb4:.5 | Gb4:1 B4:1 r:2 | Eb5:.5 Gb5:.5 Eb5:1 r:.5 B4:.5 Bb4:.5 Ab4:.5 | F4:1 D5:1 r:2 |
 Gb5:.5 F5:.5 Eb5:1 Bb4:.5 Db5:.5 Eb5:1 | Gb5:.5 Eb5:.5 B4:.5 Bb4:.5 Gb4:1 r:1 | Eb5:.5 B4:.5 Ab4:1 F5:.5 D5:.5 Bb4:.5 Ab4:.5 | Bb4:1 Eb5:1 r:2"""
H3 = """Gb4:.5 Bb4:.5 Eb5:1 r:.5 F5:.5 Gb5:.5 Eb5:.5 | B4:1 Eb5:1 r:2 | B4:.5 Eb5:.5 Gb5:1 r:.5 Eb5:.5 Gb5:.5 Ab5:.5 | F5:1 B4:1 r:2 |
 Bb5:.5 Gb5:.5 Eb5:1 Gb5:.5 F5:.5 Db5:1 | Eb5:.5 Gb5:.5 Bb5:.5 Gb5:.5 Eb5:1 r:1 | Gb5:.5 Eb5:.5 B4:1 Bb4:.5 D5:.5 F5:.5 D5:.5 | Eb5:1 Bb4:1 r:2"""
OB = """Bb5:2 Gb5:1 F5:1 | Eb5:1.5 B4:.5 Gb4:1 r:1 | r:1 F5:.5 Gb5:.5 Bb5:1 Db6:1 | B5:1 Ab5:.5 F5:.5 D5:1 r:1 | B5:1.5 Bb5:.5 Ab5:.5 Gb5:.5 Eb5:1 | r:.5 Eb5:.5 F5:.5 Gb5:.5 Db5:1 Bb4:1 | Eb5:1 Gb5:1 Bb5:1.5 Gb5:.5 | F5:1 D5:1 B4:1 Bb4:1"""
VB = "r:3 Bb5:.5 Gb5:.5 | r:4 | r:3 B5:.5 Ab5:.5 | r:4 | r:3 Db6:.5 Bb5:.5 | r:4 | r:3 D5:.5 F5:.5 | r:2 Eb5:.5 Bb5:.5 Gb5:1"
BA = "0:5:R! 7:2:R 8:4:R 14:2:5 || 0:3:R! 3:5:3 10:4:5 || 0:5:R! 7:2:O 8:4:7 13:3:5 || 0:3:R! 3:4:R 10:3:3 14:2:A"
BB = "0:6:R! 7:1:R 8:3:R 11:3:O 14:2:7 || 0:3:R! 3:4:R 8:2:5 10:4:3 14:2:A || 0:6:R! 7:3:5 11:2:R 13:3:3 || 0:3:R! 3:3:5 6:4:O 10:3:R 14:2:A"
s = Song("Three Turns Right", 88, {
    "ld": track("The Hook", 54, mix=0), "bv": track("Low Voices", 52, pan=.25, mix=-6), "pn": track("Cold Piano", 0, pan=-.2, mix=-2), "ss": track("Thin Strings", 50, pan=.2, mix=-9), "ob": track("Oboe", 68, pan=.3, mix=-3),
    "vb": track("Vibraphone", 11, pan=-.45, mix=-8), "bs": track("Bass", 33, mix=4), "dr": kit("Garage Kit", -1, gm=8)}, swing=.12, seed=36124, by="In the spirit of GZA")
s.sec("Intro, the dial", "Ebm9 | Bmaj7 | Ebm9 | Bb7b9", drums=DIAL, lead=("pn", " | ".join(P1.split("|")[:4]), 0, 78, False), vel=.76)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, lead=("pn", P1, 0, 76, False), vel=.9, words="""Thirty-six, twelve, then a four on the dial
Three turns right, let it settle a while
Once round left and you pass the first one
School hall empty and the last class done
Ear on the steel, I could hear every gate
Click on a six and a thud on an eight
Never took a thing, not a coin, not a snack
Left them a note and I locked them all back""")
HOOK = "Three turns right, and once back round\nHold your breath, don't make a sound\nRight to the end and you pull at last\nEverything opens, so don't go fast"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=BB, hold=[("ss", 3, 58, 75, 64)], lead=[("vb", VB, 0, 66, False), ("ld", H1)], harm=("bv", 74), vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums={**D1, "B": "..o...o...o...o."}, fill=FILL, bass=BA, hold=[("ss", 2, 63, 78, 46)], lead=("pn", P2, 0, 76, False), vel=.93, words="""Got me a van and a licence to prove it
Safe in a wall, I can read it, not move it
Widow on Maple with a box in the floor
Husband went sudden with the code from before
Two hours in with a pencil and graph
Plotted each contact and cut it by half
Opened on June ninth. The day that they met
They all use a date they're afraid to forget""")
s.sec("Hook 2", CC, drums=D2, fill=FILL, bass=BB, comp=[("pn", "x.....x...x.....", 3, 51, 68)], hold=[("ss", 3, 58, 77, 70)], lead=[("vb", VB.replace("Bb5:.5 Gb5:.5", "Gb5:.5 Bb5:.5"), 0, 70, False), ("ld", H2)], harm=("bv", 80), vel=1.04, crash=True, words=HOOK)
s.sec("Oboe", VC, drums=D3, fill=FILL, bass=BB, comp=[("pn", "x...x...x...x...", 3, 48, 66)], hold=[("ss", 3, 55, 73, 72)], lead=("ob", OB, 0, 90, True), vel=.98)
s.sec("Listening", "Ebm9 | Bmaj7 | Abm9 | Bb7b9", drums=TICK, hold=[("ss", 2, 63, 80, 50)], bass="0:15:R", vel=.7, words="(spoken) Turn that radio off a minute")
s.sec("Verse 3", VC, drums={k: D1[k] for k in "KS"}, fill={"K": "x...............", "X": "o.o.o.o.o.o....."}, bass="0:14:R || 0:8:R 10:5:5", lead=("pn", P3, 0, 70, False), vel=.84, words="""Storage on Ninth Street, a unit, a chain
Dad had been gone since the January rain
Hadn't been speaking for years, I'd say ten
I knelt on the concrete and started again
Tried out his birthday, I tried out my mother's
Tried out the dog's and I tried out my brother's
Nothing was left but to try my own day
Three turns right, and the shackle gave way""")
s.sec("Hook 3", CC, 2, drums=D2, fill=FILL, bass=BB, comp=[("pn", "x..x..x...x..x..", 3, 51, 70)], hold=[("ss", 4, 58, 80, 78)], lead=[("ob", "r:4 | r:3 Bb5:1 | r:4 | r:2 D5:1 F5:1 | r:4 | r:3 Gb5:1 | r:4 | r:2 Bb5:1 Gb5:1 | Eb5:4 | Gb5:2 Eb5:2 | B5:4 | Ab5:2 F5:2 | Gb5:4 | Bb5:2 Gb5:2 | Ab5:2 F5:2 | Eb5:3 r:1", 0, 68, False), ("ld", H3 + " | " + H2)], harm=("bv", 86), vel=1.08, crash=True, words=HOOK)
s.sec("Inside", "Ebm9 | Bmaj7 | Abm9 | Ebm9", drums={"X": "o.o.o.o........."}, bass="0:15:R", lead=("pn", "Eb4:1 Bb4:1 Gb5:2 | Gb4:1 B4:1 Eb5:2 | Eb4:1 B4:1 Bb4:2 | Gb4:1 Eb4:3", 0, 66, False), vel=.7, words="(spoken) Baseball gloves. Two of them")
s.end("Ebm9", ("pn",), 5)
s.own_drums = True; s.drums_over = 1; s.space = .6; s.ride = {"Listening": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing, low, steady, quiet, menacing"; s.rap = "rapping, precise, calm, cold, exact"; s.wet = .07
