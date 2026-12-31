from band import Song, track, kit
# A second-hand waterbed from a yard sale. It burps, it floods the man downstairs, and it ends up as a very good rectangle of grass. A dusty break, a slide guitar that can't be bothered, junk percussion, and a lounge band that turns up in the wrong song.
D1 = {"K": "x..x......x.x..." "x..x..x...x....." "x..x......x.x.x." "x.....x..xx.....", "S": "....X..g.g..X..." "....X..g....X.g." "....X..g.g..X..." "....X..g..g.X..g", "H": "x.x.x.x.x.x.x.x.", "T": "......x........." "................" "..............x." "................"}
D2 = {"K": "x..x......x.x..." "x..x..x...x....." "x..x..x...x.x..." "x.x...x..xx.....", "S": "....X..g.g..X..." "....X..g....X.gg" "....X..g.g..X..." "....X.g...g.X.X.", "O": "..x...x...x...x.", "H": "x...x...x...x...", "L": "....x.......x...", "T": "......x......x.." "...x......x....."}
D3 = {**D2, "C": "x..............." "................" "................" "................", "s": "x.xxx.xxx.xxx.xx"}
LOUNGE = {"R": "x..x..x.x..x..x.", "X": "...x..x....x.x..", "K": "x.....x.x.....x.", "s": "x.x.x.x.x.x.x.x."}
DUSTY = {"X": "....x.......x...", "K": "x.........x.....", "T": "............x..." "......x........."}
FILL = {"K": "x..x......x.....", "S": "....X..g.gXgXXXX", "2": "......x.........", "3": "........x......."}
VC, VC3, HC = "E7 | E7 | G | A7 | E7 | E7 | C | B7", "E7 | E7 | G | A7 | Em7 | A7 | C | B7", "A | E | D | E | A | E | F#m | B7"
LC = "Cmaj7 | Bm7 | Am7 | D9 | Gmaj7 | Cmaj7 | F#m7b5 | B7"
H1 = """C#5:1 E5:.5 C#5:1 r:.5 C#5:.5 B4:.5 | G#4:2 r:2 | F#4:.5 F#4:.5 A4:.5 D5:.5 A4:.5 F#4:.5 D5:1 | B4:1 E4:2 r:1 | E5:1 C#5:.5 A4:1 r:.5 A4:.5 B4:.5 | G#4:1 B4:2 r:1 | A4:.5 A4:.5 C#5:.5 F#5:.5 C#5:.5 A4:.5 C#5:1 | A4:1 B4:2 r:1"""
H2 = """E5:1 A5:.5 E5:1 r:.5 E5:.5 C#5:.5 | B4:2 r:2 | A4:.5 A4:.5 D5:.5 F#5:.5 D5:.5 A4:.5 F#5:1 | E5:1 G#4:2 r:1 | A5:1 E5:.5 C#5:1 r:.5 C#5:.5 E5:.5 | B4:1 G#5:2 r:1 | C#5:.5 C#5:.5 F#5:.5 A5:.5 F#5:.5 C#5:.5 A4:1 | F#5:1 D#5:2 r:1"""
SL1 = """/E5:1 r:.5 /G5:.5 E5:.5 D5:.5 B4:1 | r:2 /G#4:1 /B4:1 | /D5:1.5 B4:.5 G4:2 | r:1.5 /C#5:.5 /E5:1 A4:1"""
SL2 = """r:3 /G5:.5 /E5:.5 | r:2.5 /D5:.5 /E5:1 | r:3 /B4:.5 /D5:.5 | r:2 /C#5:.5 /A4:1.5 | r:3 /B5:.5 /G5:.5 | r:2.5 /G#4:.5 /B4:1 | r:3 /E5:1 | r:2 /F#5:.5 /D#5:.5 /B4:1"""
BURP = "r:4 | r:3 E3:.5 G#3:.5 | r:4 | r:3 A3:1 | r:4 | r:4 | r:3 C4:.5 E3:.5 | r:2 B3:.5 A3:.5 D#4:1"
SL3 = """r:2.5 /E5:1.5 | r:4 | r:2 /G5:.5 /D5:.5 /B4:1 | r:3 /E5:1 | r:4 | r:2.5 /G5:.5 /E5:1 | r:3 /C5:.5 /G4:.5 | r:2 /A4:1 /F#4:1"""
SL4 = """r:2 /C#6:1 /A5:1 | /G#5:1.5 /B5:2.5 | r:2 /A5:1 /F#5:1 | /E5:3 r:1 | r:2 /E6:1 /C#6:1 | /B5:2 /G#5:2 | r:2 /F#5:1 /A5:1 | /D#6:1 /B5:3"""
BL = ["E3:.75 E3:.25 r:.5 G3:.25 G#3:.25 r:.5 B3:.25 D4:.25 E4:.5 D4:.5", "E3:.75 E3:.25 r:1 D4:.25 B3:.25 r:.5 G3:.5 E3:.5", "G3:.75 G3:.25 r:.5 B3:.5 D4:.5 r:.25 E4:.25 D4:.5 B3:.5", "A3:.75 A3:.25 r:.5 C#4:.5 E4:.5 G4:.25 E4:.25 C4:.25 A3:.75",
      "E3:.5 r:.25 E3:.25 E4:.5 D4:.5 r:.5 B3:.5 G3:.5 F#3:.5", "E3:.75 G3:.25 r:.5 E3:.5 r:1 B3:.5 D4:.5", "C4:.75 C4:.25 r:.5 E4:.5 G3:.5 r:.25 C4:.25 E4:.5 C4:.5", "B3:.75 B3:.25 r:.5 D#4:.5 F#3:.5 A3:.25 B3:.25 A3:.5 F#3:.5"]
BL2 = [BL[4], BL[1], BL[2].replace("E4:.25 D4:.5", "D4:.25 E4:.5"), BL[3].replace("G4:.25 E4:.25", "E4:.25 G4:.25"), BL[0], BL[5], BL[6].replace("G3:.5 r", "A3:.5 r"), BL[7].replace("D#4:.5", "B3:.5")]
J = " | ".join
HB = "0:3:R 3:1:R 6:2:5 8:2:R 11:1:6 12:2:5 14:2:A || 0:3:R 4:2:3 7:1:5 8:3:O 12:2:5 14:2:A || 0:3:R 3:1:R 6:2:6 8:3:5 12:2:3 14:2:2 || 0:2:R 3:1:R 4:2:O 8:2:5 10:2:3 12:4:R"
s = Song("Waterbed, Five Dollars", 94, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-5), "ac": track("Dusty Acoustic", 24, pan=-.4, mix=-4), "sl": track("Slide Guitar", 27, pan=.35, mix=-2), "cv": track("Clavinet", 7, pan=-.25, mix=-7), "ep": track("Lounge Piano", 4, pan=.2, mix=-6),
    "fl": track("Thrift Shop Flute", 73, pan=-.15, mix=-6), "sy": track("The Burp", 81, pan=.1, mix=-10), "st": track("Lounge Strings", 48, pan=.3, mix=-9), "bs": track("Bass", 33, mix=3), "dr": kit("Neo Soul Kit", 1, gm=0)}, swing=.18, seed=1996, by="In the spirit of Beck")
A1 = [("ac", "D..u..u.D.u...uu" "D..u..uuD...m.u.")]; A2 = [("ac", "D..uD.u.D.uuD.u." "D.uuD.u.D..uD.uu")]; CV = [("cv", "..x..x....x..x.." "..x....x..x.x...", 3, 55, 72)]; CV2 = [("cv", "x..x..x...x..x.." "..x..x.xx....x..", 3, 55, 72)]
s.sec("Blanket on the lawn", "E7 | E7 | G | A7", strum=A1, drums={"T": "........x......." "................"}, lead=("sl", SL1, 0, 78, False), vel=.76)
s.sec("Intro", "E7 | E7 | G | A7", drums=D1, fill=FILL, strum=A1, lead=[("bs", J(BL[:4]), -24, 90, False), ("sl", SL1.replace("/E5:1 r:.5 /G5:.5", "/B5:1 r:.5 /G5:.5"), 0, 72, False)], vel=.92, crash=True)
s.sec("Verse 1", VC, drums=D1, strum=A1, lead=[("bs", J(BL), -24, 90, False), ("sl", SL2, 0, 66, False), ("sy", BURP, 0, 72, False)], vel=.86, words="""Saturday morning, a blanket on the lawn
Man in a bathrobe with one slipper gone
Lamp made of seashells, a fondue set
And a waterbed, still a little bit wet
I said, how much? He said, what have you got?
I had five dollars and a cinnamon knot
He said, she's a queen and she's never been lazy
She burps around midnight, it drove my wife crazy""")
HOOK = "Five dollars, waterbed\nGot the whole ocean under my head\nFive dollars, take it away\nRoll over Sunday, wake up in May"
CH = dict(fill=FILL, bass=HB, strum=A2, harm=("bv", 86), crash=True)
s.sec("Hook 1", HC, drums=D2, comp=CV, lead=("ld", H1), vel=1.02, words=HOOK, **CH)
s.sec("Verse 2", VC, drums=D1, fill=FILL, comp=CV, lead=[("bs", J(BL2), -24, 92, False), ("fl", "r:4 | r:3 G#5:.5 B5:.5 | r:4 | r:2.5 A5:.5' G5:.5' E5:.5' | r:4 | r:3 D5:.5 E5:.5 | r:4 | r:2 B5:.5' A5:.5' F#5:1", 0, 64, False), ("sy", "r:3 E3:.5 G#3:.5 | r:4 | r:3 G3:.5 B3:.5 | r:2.5 A3:.5 C#4:1 | r:4 | r:3 D4:.5 E3:.5 | r:3 C4:.5 E4:.5 | r:2 B3:.5 D#4:.5 A3:1", 0, 70, False)], vel=.9, words="""Took four of us to walk it up to my floor
It hugged every banister, it kissed every door
Filled it with a saucepan, it took till two
The downstairs neighbour said, is that you?
I lay there floating like a pea in a soup
Rolled to the left and I went for a loop
Dreamed I was a sailor, dreamed I was a trout
Woke with my socks on the shore, hanging out""")
s.sec("Hook 2", HC, drums=D3, comp=CV2, lead=[("sl", SL4, 0, 60, False), ("ld", H2)], vel=1.05, words=HOOK, **CH)
s.sec("Lounge", LC, drums=LOUNGE, bass="0:3:R 3:3:5 6:2:R 8:3:R 11:3:5 14:2:A || 0:3:R 3:3:5 6:2:O 8:3:5 11:3:R 14:2:A", comp=[("ep", "x..x..x...x..x..", 4, 55, 74)], hold=[("st", 3, 60, 79, 70)], lead=("fl", "B5:1.5 G5:.5 E5:2 | r:.5 D5:.5 F#5:.5 A5:.5 B5:1.5 A5:.5 | G5:1 E5:1 C5:1.5 E5:.5 | F#5:2 r:.5 A5:.5 E5:1 | D5:1.5 F#5:.5 B5:2 | r:.5 C6:.5 B5:.5 G5:.5 E5:1 G5:1 | A5:1 C6:1 E6:1.5 C6:.5 | B5:1 A5:1 D#5:2", 0, 80, False), vel=.84, words="(spoken) Sold. To the gentleman with the wet socks")
s.sec("Verse 3", VC3, drums=DUSTY, fill=FILL, strum=A1, lead=[("bs", J([BL[5], BL[1], BL[2], BL[3], BL[0], "A3:.75 A3:.25 r:.5 E3:.5 G3:.5 r:.25 A3:.25 C#4:.5 E4:.5", BL[6], BL[7]]), -24, 86, False), ("sl", SL3, 0, 66, False)], vel=.82, words="""Got back in April, it had sprung a leak
It'd been raining downstairs for most of a week
Dragged it to the lawn and I pulled the plug
It let out a sigh like a dog on a rug
Went for a walk and I came back in May
Now there's a green rectangle, right where it lay
Clover and daisies and two kinds of bee
Queen-size meadow, and all of it free""")
s.sec("Hook 3", HC, 2, drums=D3, comp=CV2, lead=[("fl", J(["r:4"] * 8 + ["r:4", "r:2 G#5:.5 B5:.5 E6:1", "r:4", "r:3 B5:1", "r:4", "r:3 E6:.5 B5:.5", "r:4", "r:2 F#5:.5 A5:.5 B5:1"]), 0, 74, False), ("sl", J(["r:4"] * 8) + " | " + SL4, 0, 58, False), ("ld", H1 + " | " + H2)], vel=1.09, words=HOOK + """
Five dollars, waterbed
I've got a lawn chair parked at the head
Five dollars, take it away
Roll over Sunday, wake up in May""", **CH)
s.sec("Nice bit of lawn", "E7 | E7 | G | A7", strum=A1, drums={"T": "........x......." "................", "s": "x.xxx.xxx.xxx.xx"}, lead=("sl", "/B4:1 r:.5 /D5:.5 /E5:2 | r:2 /G5:1 /E5:1 | /B4:1.5 /D5:.5 G4:2 | r:1 /C#5:1 /A4:2", 0, 70, False), vel=.74)
s.end("E7", ("ac", "ep"), 5)
s.own_drums = True; s.drums_over = 1; s.space = .6; s.feel = "hiphop"; s.ride = {"Verse 1": 1, "Lounge": -1, "Hook 3": 1}
s.tag = "rap, lazy, mumbled, funny, folk hip hop, sung hook"; s.wet = .08
