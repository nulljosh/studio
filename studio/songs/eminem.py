from band import Song, track, kit
# A smoke alarm wants a nine volt battery. He fights it for five nights, wins, and has to take over its job. The high synth is the alarm: it chirps until he fits the battery.
D1 = {"K": "x.....x...x....." "x..x......x..x.." "x.....x...x....." "x.x...x..x......", "S": "....X.......X..." "....X.......X..." "....X.......X..." "....X..g....X.g.", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x..x..x...x..x.." "x.x...x..x....x." "x..x..x...x..x.." "x.x..x...x..x...", "S": "....X..g....X..g" "....X..g....X..." "....X..g....X..g" "....X..g.g..X.X.", "H": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.xrx.xx" "x.xxx.xxx.xxx.xx" "x.xxx.xtx.xxx..."}
D3 = {"K": "x.....x...x....." "x.....x...x.x..." "x.....x...x....." "x..x....x.x...x.", "S": "....X.......X...", "L": "....X.......X...", "C": "x..............." "................", "O": "..x...x...x...x.", "R": "x...x...x...x..."}
TIP = {"X": "....o.......o...", "s": "x...x...x...x..."}
FILL = {"K": "x.....x.........", "S": "....X..g.gXqXrXq", "1": "........x......."}
FILL2 = {"K": "x...x...x.x.x.x.", "S": "xxxxxxxxXXXXXXXX"}
VA, VB_, CC = "F#m | Dmaj7 | Bm7 | C#7 | F#m | E | Bm7 | C#7b9", "F#m | F#m | Dmaj7 | Dmaj7 | Bm7 | Bm7 | C#7 | C#7", "D | A | E | F#m | D | A | C#7 | F#m"
M1 = """F#5:.5 A5:.5 C#6:.5 A5:.5 r:1 G#5:.5 F#5:.5 | D5:.5 F#5:.5 C#6:1 r:1 A5:.5 F#5:.5 | B4:.5 D5:.5 A5:.5 F#5:.5 r:1 D5:1 | E#5:.5 G#5:.5 B5:1 r:2 |
 C#6:.5 A5:.5 F#5:.5 A5:.5 r:.5 C#5:.5 F#5:1 | G#5:.5 B5:.5 E5:1 r:1 B4:.5 E5:.5 | D5:.5 B4:.5 F#5:1 A5:.5 F#5:.5 D5:1 | D6:.5 B5:.5 G#5:.5 E#5:.5 C#5:1 r:1"""
M2 = """r:.5 C#5:.5 F#5:.5 A5:.5 C#6:1 r:1 | F#5:.25 G#5:.25 A5:.5 F#5:1 r:2 | r:.5 D5:.5 F#5:.5 C#6:.5 A5:1 r:1 | D5:.25 E5:.25 F#5:.5 A4:1 r:2 |
 r:.5 B4:.5 D5:.5 F#5:.5 A5:1 r:1 | B5:.25 A5:.25 F#5:.5 D5:1 r:2 | r:.5 C#5:.5 E#5:.5 G#5:.5 B5:1 r:1 | G#5:.5 E#5:.5 C#5:.5 B4:.5 r:2"""
M3 = """A5:.5 F#5:.5 C#5:.5 F#5:.5 r:2 | C#6:.5 D6:.5 C#6:.5 A5:.5 r:2 | F#5:.5 D5:.5 B4:.5 D5:.5 r:2 | r:.5 B5:.5 G#5:.5 E#5:.5 C#5:2 |
 r:1 F#5:.5 G#5:.5 A5:.5 C#6:.5 r:1 | E5:.5 G#5:.5 B5:1 r:2 | A5:.5 F#5:.5 D5:1 B4:.5 D5:.5 r:1 | r:1 G#5:.5 B5:.5 D6:1 C#6:1"""
P1 = """F#3:.5 C#4:.5 F#4:.5 C#4:.5 A4:.5 C#4:.5 F#4:.5 C#4:.5 | D3:.5 A3:.5 F#4:.5 A3:.5 C#4:.5 A3:.5 F#4:1 | B3:.5 F#4:.5 D4:.5 F#4:.5 A4:.5 F#4:.5 D4:.5 B3:.5 | C#4:.5 G#4:.5 E#4:.5 G#4:.5 B4:1 G#4:.5 E#4:.5"""
P2 = """r:.5 F#3:.25 F#3:.25 A3:.5 C#4:.5 F#4:1 r:.5 C#4:.5 | F#3:.5 r:.5 A3:.5 C#4:.5 A4:.5 F#4:.5 C#4:1 | r:.5 D4:.25 D4:.25 F#3:.5 A3:.5 C#4:1 r:.5 F#4:.5 | D4:.5 r:.5 A3:.5 D4:.5 F#4:.5 C#4:.5 A3:1 |
 r:.5 B3:.25 B3:.25 D4:.5 F#4:.5 A4:1 r:.5 F#4:.5 | B3:.5 r:.5 F#4:.5 D4:.5 B4:.5 A4:.5 F#4:1 | r:.5 C#4:.25 C#4:.25 E#4:.5 G#4:.5 B4:1 r:.5 G#4:.5 | C#4:.5 C#4:.5 E#4:.5 E#4:.5 G#4:.5 G#4:.5 B4:.5 C#5:.5"""
P3 = "F#3:1 C#4:1 A4:2 | D4:1 A4:1 F#4:2 | B3:1 F#4:1 D5:2 | C#4:1 G#4:1 E#5:2 | A3:1 F#4:1 C#5:2 | G#3:1 E4:1 B4:2 | B3:1 D4:1 A4:2 | C#4:1 B4:1 G#4:2"
H1 = """D5:.75 D5:.25 F#5:.5 A5:1 F#5:.5 E5:.5 D5:.5 | E5:.75 C#5:.25 A4:1 C#5:1 r:1 | B4:.5 B4:.5 E5:.5 G#5:1 F#5:.5 E5:1 | C#5:1 A4:1 r:2 |
 D5:.75 D5:.25 F#5:.5 A5:1 B5:.5 A5:.5 F#5:.5 | A5:.75 E5:.25 C#5:1 E5:1 r:1 | G#5:.5 G#5:.5 E#5:.5 C#5:1 E#5:.5 B4:1 | A4:1 F#4:2 r:1"""
H2 = """F#5:.75 F#5:.25 A5:.5 D6:1 A5:.5 F#5:.5 E5:.5 | A5:.75 E5:.25 C#5:1 E5:1 r:1 | G#5:.5 G#5:.5 B5:.5 E5:1 G#5:.5 B5:1 | A5:1 C#5:1 r:2 |
 A5:.75 A5:.25 F#5:.5 D5:1 F#5:.5 A5:.5 B5:.5 | C#6:.75 A5:.25 E5:1 A5:1 r:1 | B5:.5 B5:.5 G#5:.5 E#5:1 G#5:.5 B5:1 | C#6:1 A5:2 r:1"""
H3 = """A4:.75 D5:.25 F#5:.5 D5:1 F#5:.5 A5:.5 F#5:.5 | C#5:.75 E5:.25 A5:1 E5:1 r:1 | E5:.5 E5:.5 G#5:.5 B5:1 G#5:.5 E5:1 | F#5:1 C#5:1 r:2 |
 F#5:.75 D5:.25 A4:.5 D5:1 E5:.5 F#5:.5 A5:.5 | E5:.75 C#5:.25 A4:1 C#5:1 r:1 | E#5:.5 G#5:.5 B5:.5 G#5:1 E#5:.5 C#5:1 | F#5:1 A5:2 r:1"""
CH = "r:4 | r:4 | r:4 | r:3.5 F#6:.25' r:.25"; CH2 = "r:4 | r:3.5 F#6:.25' r:.25 | r:4 | r:3.5 F#6:.25' r:.25"
CK = "r:2 F#6:.25' r:.75 F#6:.25' r:.75 | r:2 E6:.25' r:1.75 | r:2 E6:.25' r:.75 E6:.25' r:.75 | r:2 F#6:.25' r:1.75"
BA = "0:5:R! 6:2:R 8:2:5 10:5:R || 0:3:R! 3:3:R 8:2:3 10:3:5 14:2:A || 0:5:R! 6:3:5 10:3:R 14:2:3 || 0:4:R! 6:2:R 9:3:5 13:3:A"
BB = "0:2:R! 3:2:R 6:2:R 8:2:R 10:2:5 13:3:R || 0:2:R! 2:2:R 6:2:O 9:1:R 10:2:7 12:4:5 || 0:2:R! 3:2:R 6:2:3 8:2:R 10:2:5 14:2:A"
BC = "0:4:R! 4:2:R 6:4:R 10:3:5 14:2:O || 0:4:R! 4:4:3 8:4:5 12:2:R 14:2:A || 0:4:R! 4:2:5 6:4:O 10:4:R 14:2:A"
s = Song("Nine Volt Battery", 84, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-7), "mb": track("Music Box", 11, pan=.35, mix=-5), "sy": track("Smoke Alarm", 81, pan=-.5, mix=-14), "pn": track("Piano", 0, pan=-.2, mix=-2),
    "st": track("Strings", 48, pan=.1, mix=-8), "dg": track("Chug Guitar", 29, pan=.45, mix=-10), "bs": track("Bass", 33, mix=3), "dr": kit("SoCal Kit", 0, gm=8)}, swing=.05, seed=313, by="In the spirit of Eminem")
C4 = lambda x, n: " | ".join([x] * n)
s.sec("Intro", "F#m | Dmaj7 | Bm7 | C#7", drums=TIP, lead=[("sy", CH, 0, 78, False), ("mb", " | ".join(M1.split("|")[:4]), 0, 76, False)], vel=.76)
s.sec("Verse 1", VA, drums=D1, fill=FILL, bass=BA, lead=[("sy", C4(CH, 2), 0, 74, False), ("mb", M1, 0, 64, False)], hold=[("st", 2, 54, 70, 44)], vel=.9, words="""Three in the morning, a chirp in the hall
Little round bug on the top of the wall
Every forty seconds, I'm counting, it's tight
Waits till I'm under and it gives me a bite
I got work at six and I'm stood on a chair
In one sock and boxers with paint in my hair
I got double A, triple A, C and a D
It wants a nine volt. Who sells those at three?""")
s.sec("Verse 1, louder", VB_, drums=D2, fill=FILL2, bass=BB, lead=[("sy", C4(CH2, 2), 0, 80, False), ("pn", P2, 0, 78, False)], vel=.98, crash=True, words="""So I yell at the ceiling, I'm calling it names
I'm telling it, nothing's on fire, no flames
The rent is on fire, the truck is on fire
My boss is a match and my phone is a wire
I'm standing here sweating, I'm swinging a broom
I'm fighting a button in my own living room
And it waits. And it waits. And I'm thinking I've won
And it chirps, and I swear that it does it for fun""")
HOOK = "Nothing is burning, nothing is burning\nIt only wants a little more power\nNothing is burning, I'm tossing and turning\nAt this unforgivable hour"
s.sec("Hook 1", CC, drums=D3, fill=FILL, bass=BC, comp=[("pn", "x...x...x...x.x.", 3, 57, 76, 1)], hold=[("st", 3, 57, 76, 74)], lead=[("sy", C4(CK, 2), 0, 58, False), ("ld", H1)], vel=1.04, crash=True, words=HOOK)
s.sec("Verse 2", VA, drums=D1, fill=FILL, bass=BA, lead=[("sy", C4(CH, 2), 0, 74, False), ("mb", M3, 0, 62, False)], comp=[("pn", "x...............", 3, 50, 69)], vel=.92, words="""Day two, I forgot it. I drove to the store
Came back with some milk and forgot what for
Day three, I'm a zombie, I'm talking in beeps
I answered the phone with a chirp in my sleep
The neighbour is banging, he thinks it's a bird
Landlord says, what smoke alarm? Never heard
I buried it under a coat in a drawer
It chirped through the coat and it chirped through the door""")
s.sec("Verse 2, faster", VB_, drums=D2, fill=FILL2, bass=BB, strum=[("dg", "m.mmm.mmm.mmm.mm" "D.......m.mmm.mm", 2)], lead=[("sy", C4(CH2, 2), 0, 82, False), ("pn", P2.replace("r:.5 F#3:.25 F#3:.25 A3:.5", "F#4:.5 F#3:.25 F#3:.25 A3:.5").replace("r:.5 B3:.25 B3:.25", "B4:.5 B3:.25 B3:.25"), 0, 82, False)], vel=1.02, crash=True, words="""I wrapped it in towels and I put it outside
It chirped on the step like a dog that got tied
I put it in the freezer, I put it in the truck
I slept like a baby for an hour, then I'm up
It's quiet. Too quiet. I'm lying there stiff
I'm smelling for smoke now, I'm having a sniff
I'm out on the driveway in slippers and snow
I'm bringing it in and I'm saying hello""")
s.sec("Hook 2", CC, drums=D3, fill=FILL, bass=BC, comp=[("pn", "x...x...x...x.x.", 3, 59, 78, 1)], strum=[("dg", "D.......D.....D.", 2)], hold=[("st", 4, 57, 79, 80)], lead=[("sy", C4(CK, 2), 0, 62, False), ("ld", H2)], harm=("bv", 82), vel=1.08, crash=True, words=HOOK)
s.sec("Verse 3, the battery", "F#m | Dmaj7 | Bm7 | C#7", drums={"K": D1["K"], "X": "....x.......x..."}, bass="0:14:R", lead=[("sy", "r:3.5 F#6:.25' r:.25 | r:4 | r:4 | r:4", 0, 74, False), ("pn", P1, 0, 66, False)], vel=.86, words="""Day five, I got paid and I bought the nine volt
Clicked it in place like I'm throwing a bolt
Little green light and no sound from the hall
First time in a week I hear nothing at all""")
s.sec("Verse 3, the voice", VA, hold=[("st", 2, 57, 73, 50)], lead=("pn", P3, 0, 64, False), vel=.7, words="""Then feet on the carpet, a voice by my bed
Dad, is it broken? It's quiet, she said
I can't sleep without it, I count when it's on
It tells me you're up and that nobody's gone
I looked at the ceiling, I looked at her bear
I stood in the dark with a hand in my hair
And every forty seconds, till quarter past four
I chirped like a fool on the side of her door""")
HOOK3 = "Nothing is burning, nothing is burning\nI'm out in the hall in one sock\nNothing is burning, she's tossing and turning\nAnd I'll do it all round the clock"
s.sec("Hook 3", CC, 2, drums=D3, fill=FILL, bass=BC, comp=[("pn", "x...x.x.x...x.x.", 3, 59, 79, 1)], strum=[("dg", "D.......D.....D." "D.....D.D.......", 2)], hold=[("st", 4, 59, 81, 86)], lead=[("mb", "r:2 A5:.5 F#5:.5 D5:1 | r:2 E5:.5 A5:.5 C#6:1 | r:2 B5:.5 G#5:.5 E5:1 | r:2 C#6:.5 A5:.5 F#5:1 | r:2 F#5:.5 A5:.5 D6:1 | r:2 C#6:.5 A5:.5 E5:1 | r:2 G#5:.5 B5:.5 C#6:1 | r:2 A5:.5 F#5:.5 C#5:1 | r:4 | r:2 A5:.5 C#6:.5 E6:1 | r:4 | r:2 F#5:.5 A5:.5 C#6:1 | r:4 | r:2 E5:.5 C#5:.5 A4:1 | r:4 | r:2 C#6:.5 A5:.5 F#5:1", 0, 66, False), ("ld", H3 + " | " + H2)], harm=("bv", 88), vel=1.1, crash=True, words=HOOK3)
s.sec("Outro, the hall", "F#m | Dmaj7 | Bm7 | F#m", drums=TIP, lead=("mb", "F#5:.5 A5:.5 C#6:1 r:2 | D5:.5 F#5:.5 C#6:1 r:2 | B4:.5 D5:.5 A5:1 r:2 | C#5:1 F#5:3", 0, 62, False), vel=.7, words="(spoken) Chirp")
s.end("F#m", ("pn",), 6)
s.own_drums = True; s.drums_over = 1; s.space = .7; s.ride = {"Verse 3, the voice": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing, big, tired, desperate, pop rock chorus"; s.rap = "rapping, fast, tense, sharp, angry and funny"; s.wet = .08
