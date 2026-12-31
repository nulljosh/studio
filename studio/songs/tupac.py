from band import Song, track, kit
# Two boys share one gold bike: one pedals, one rides the handlebars. Years later the other boy's daughter takes it round the corner.
D1 = {"K": "x..x......x....." "x..x..x...x....." "x..x......x..x.." "x.....x...x.x...", "S": "....X.......X...", "L": "....x.......x...", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.xxx.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x..."}
D2 = {**D1, "T": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.x.x.x.", "O": "..............x." "......x........." "..............x." "..............x.", "K": "x..x...x..x....." "x..x..x...x..x.." "x..x...x..x..x.." "x.....x.x.x...x."}
D3 = {"K": "x......x..x....." "x..x....x.x.....", "S": "....X.......X..g" "....X..g....X...", "R": "x.x.x.x.x.x.x.x.", "B": "................" "......x........."}
SOFT = {"X": "....x.......x...", "s": "x.xxx.xxx.xxx.xx", "K": "x.........x....."}
FILL = {"K": "x..x..x.........", "S": "....X..g..XxXgXX", "1": "........x.......", "2": ".........x......"}
STOP = {"K": "x..x......x.....", "S": "....X......."}
VA, CC, BC = "Fm9 | Bbm9 | Eb13 | Abmaj7 | Dbmaj7 | Bbm9 | C7sus4 | C7", "Dbmaj7 | Eb | Cm7 | Fm7 | Dbmaj7 | Eb | Abmaj7 C7 | Fm7", "Abmaj7 | Eb/G | Fm7 | Dbmaj7 | Abmaj7 | Eb/G | Dbmaj7 | C7"
S1 = """r:2 C6:1 Ab5:.5 G5:.5 | F5:2 r:2 | r:2 Bb5:1 G5:.5 F5:.5 | Eb5:1.5 C5:.5 r:2 | r:2 F5:.5 Ab5:.5 C6:1 | Bb5:1.5 Db6:.5 F5:1 r:1 | r:1 C6:1 Bb5:.5 G5:.5 F5:1 | E5:2 r:1 G5:.5 Bb5:.5"""
S2 = """C6:1 r:2 G5:.5 Ab5:.5 | Bb5:.5 Ab5:.5 F5:1 r:2 | r:1 G5:.5 Bb5:.5 C6:1.5 r:.5 | C6:.5 Bb5:.5 G5:1 r:2 | Ab5:1 r:2 F5:.5 C6:.5 | Db6:1 C6:.5 Bb5:.5 F5:1 r:1 | r:1 G5:.5 Bb5:.5 C6:2 | Bb5:.5 G5:.5 E5:1 r:2"""
P1 = """F4:.5 C5:.5 Ab4:.5 C5:.5 G5:1 Eb5:.5 C5:.5 | Db5:.5 F5:.5 C5:1 r:1 Bb4:.5 Ab4:.5 | G4:.5 Bb4:.5 Eb5:.5 C5:.5 Db5:1 r:1 | C5:.5 Eb5:.5 G5:1 r:.5 Eb5:.5 C5:1 |
 F4:.5 Ab4:.5 C5:.5 F5:.5 Ab5:1 r:1 | F5:.5 Db5:.5 Bb4:.5 Ab4:.5 F4:1 r:1 | r:.5 F4:.5 G4:.5 Bb4:.5 C5:1 F5:1 | E5:.5 C5:.5 Bb4:.5 G4:.5 E4:1 r:1"""
P2 = """r:1 Ab4:.5 C5:.5 Eb5:.5 G5:.5 F5:1 | F4:.5 Ab4:.5 Db5:1 r:.5 C5:.5 Bb4:1 | Eb5:.5 Db5:.5 Bb4:.5 G4:.5 F4:1 C5:1 | r:.5 Eb5:.5 C5:.5 Ab4:.5 G4:1 r:1 |
 C5:.5 Ab4:.5 F4:1 Db5:.5 F5:.5 C5:1 | r:1 Bb4:.5 Db5:.5 F5:1 Ab5:1 | G5:.5 F5:.5 C5:1 Bb4:.5 G4:.5 F4:1 | G4:1 Bb4:.5 C5:.5 E5:1 r:1"""
P3 = "F4:1 C5:1 Ab5:2 | r:1 Bb4:1 F5:2 | G4:1 Eb5:1 Db5:2 | r:1 C5:1 G5:2 | F4:1 Ab4:1 C5:2 | r:1 Db5:1 Bb4:2 | C5:1 F5:1 G5:2 | r:1 E5:1 Bb4:2"
H1 = """F5:1 F5:.5 Ab5:.5 F5:1.5 r:.5 | G5:.5 Eb5:.5 Bb4:1 r:2 | Eb5:.5 Eb5:.25 G5:.25 Eb5:.5 C5:.5 Bb4:.5 C5:.5 Eb5:1 | C5:.5 Ab4:.5 F4:1 r:2 |
 F5:1 F5:.5 Ab5:.5 C6:1.5 r:.5 | Bb5:.5 G5:.5 Eb5:1 r:2 | C5:.5 Eb5:.25 Eb5:.25 G5:.5 Eb5:.5 E5:.5 G5:.5 Bb5:1 | Ab5:1.5 G5:.5 F5:1 r:1"""
H2 = """Ab5:1 Ab5:.5 C6:.5 Ab5:1.5 r:.5 | Bb5:.5 G5:.5 Eb5:1 r:2 | G5:.5 G5:.25 Bb5:.25 G5:.5 Eb5:.5 C5:.5 Eb5:.5 G5:1 | F5:.5 Eb5:.5 C5:1 r:2 |
 Db5:1 F5:.5 Ab5:.5 F5:1.5 r:.5 | G5:.5 Bb5:.5 G5:1 r:2 | Eb5:.5 G5:.25 G5:.25 C6:.5 Bb5:.5 G5:.5 E5:.5 C5:1 | F5:1.5 Eb5:.5 C5:1 r:1"""
BL = """Eb5:1.5 C5:.5 Ab4:1 C5:1 | Bb4:1 Eb5:1.5 r:1.5 | Ab4:.5 C5:.5 Eb5:1 F5:.5 Eb5:.5 C5:1 | Ab4:1 F4:1 r:2 |
 G5:1.5 Eb5:.5 C5:1 Eb5:1 | G5:1 Bb5:1.5 r:1.5 | F5:.5 Ab5:.5 C6:1 Ab5:.5 F5:.5 Ab5:1 | G5:1 E5:1 r:2"""
SX = """C5:.5 F5:.5 Ab5:1 G5:.5 F5:.5 C5:1 | Db5:1.5 F5:.5 Ab5:.5 F5:.5 Bb4:1 | Eb5:.5 G5:.5 Bb5:1 C6:.5 Bb5:.5 G5:1 | Ab5:2 G5:.5 Eb5:.5 C5:1 | r:.5 Ab5:.5 C6:1 Db6:.5 C6:.5 Ab5:1 | F5:1 Db5:.5 F5:.5 Bb5:1.5 r:.5 | C6:1 Bb5:.5 G5:.5 F5:1 G5:1 | Bb5:.5 G5:.5 E5:1 C5:2"""
BA = "0:3:R! 3:3:R 7:2:R 10:3:5 14:2:O || 0:3:R! 3:2:R 6:3:7 10:4:5 14:2:A || 0:4:R! 5:2:5 8:2:R 10:2:3 13:3:5 || 0:6:R! 6:2:O 8:2:7 10:3:5 14:2:A"
BB = "0:3:R! 3:4:R 7:3:O 11:2:7 14:2:5 || 0:3:R! 3:3:5 8:2:R 10:4:3 14:2:A || 0:2:R! 3:3:R 7:2:5 10:2:O 12:3:7 || 0:4:R! 6:4:5 10:2:3 12:4:A"
s = Song("Two Boys, One Bike", 90, {
    "ld": track("The Hook", 54, mix=0), "bv": track("Choir", 52, pan=.3, mix=-6), "pn": track("Piano", 0, pan=-.25, mix=-3), "sy": track("High Synth", 81, pan=.2, mix=-14), "sx": track("Saxophone", 65, pan=.15, mix=-2),
    "wg": track("Wah Guitar", 28, pan=.5, mix=-10), "st": track("Strings", 48, pan=-.1, mix=-9), "bs": track("Synth Bass", 38, mix=2), "dr": kit("SoCal Kit", -2, gm=25)}, swing=.1, seed=1996, by="In the spirit of 2Pac")
W = [("wg", "..u...u...u..u.." "..u..u....u...uu", 5)]; ST = lambda v: [("st", 3, 56, 75, v)]
s.sec("Intro", "Fm9 | Bbm9 | C7sus4 | C7", drums=SOFT, lead=("pn", "F4:.5 C5:.5 Ab5:1 G5:.5 F5:.5 C5:1 | Db5:.5 F5:.5 Bb4:1 r:2 | C5:.5 F5:.5 G5:1 r:2 | E5:.5 G5:.5 Bb5:1 r:2", 0, 76, False), hold=ST(60), vel=.78, words="(spoken) That's my bike. No, it's our bike")
s.sec("Verse 1", VA, drums=D1, fill=FILL, bass=BA, lead=("pn", P1, 0, 74, False), vel=.88, words="""One bike between us, gold paint over rust
One of us pedalled, the other would trust
You on the handlebars, arms to the sky
Me standing up on it, getting us by
Found in an alley with the chain hanging low
Painted it twice and we taught it to go
Nobody could tell you whose bike it had been
We took turns falling and took turns to win""")
s.sec("Verse 1, summer", VA, drums=D1, fill=FILL, bass=BA, strum=W, lead=[("sy", S1, 0, 64, False), ("pn", P2, 0, 70, False)], vel=.94, words="""Summer of hydrants, we were ten, we were kings
Two dollars, one soda and a box of hot wings
Your sister on the step doing braids, counting beads
Slow down, she said, and you hollered, full speed
Said, when we're grown I'ma buy me a truck
And the bike's going with me, in the back, for luck
I said, where do I ride? And you looked at me strange
Said, up on the front, man. What's gonna change?""")
HOOK = "Two on one bike, hold on, hold tight\nDown to the water and we beat the light\nTwo on one bike, no brakes, no hands\nOne of us steering and one of us stands"
s.sec("Hook 1", CC, drums=D2, fill=STOP, bass=BB, strum=W, hold=ST(66), lead=[("sy", "r:4 | r:2 Bb5:1 G5:1 | r:4 | r:2 C6:1 Ab5:1 | r:4 | r:2 G5:1 Bb5:1 | r:4 | r:2.5 C6:.5 Bb5:.5 Ab5:.5", 0, 62, False), ("ld", H1)], harm=("bv", 80), vel=1.02, crash=True, words=HOOK)
s.sec("Verse 2", "Fm9 | Bbm9 | Eb13 | Abmaj7", drums=D1, fill=STOP, bass=BA, lead=("pn", " | ".join(P1.split("|")[4:6]).replace("F4:.5 Ab4:.5 C5:.5 F5:.5 Ab5:1 r:1", "Ab4:.5 C5:.5 F5:.5 G5:.5 Ab5:1 r:1") + " | " + " | ".join(P2.split("|")[2:4]), 0, 72, False), vel=.92, words="""Seventeen. Somebody's cousin had words
On a corner I'd left just a minute, I heard
Two pops, like a tire, and I thought it was that
I thought, there he goes, man, he's got him a flat""")
s.sec("Verse 2, the corner", "Dbmaj7 | Bbm9 | C7sus4 | C7", hold=ST(74), bass="0:15:R", lead=("pn", "F4:1 C5:1 r:2 | Db5:1 F5:1 r:2 | C5:1 G5:1 r:2 | E5:1 r:3", 0, 60, False), vel=.7, words="""I ran with a pump in my hand like a fool
It was warm out. It was the last day of school
They moved all the cars and they taped off the street
And the bike on its side with the sun on the seat""")
s.sec("Saxophone", VA, drums=D3, fill=FILL, bass=BA, comp=[("pn", "x.....x...x....." "..x...x...x..x..", 3, 56, 75)], hold=ST(64), lead=("sx", SX, 0, 92, True), vel=.96)
s.sec("Bridge", BC, drums=SOFT, bass="0:8:R 8:6:5 14:2:A || 0:14:R", comp=[("pn", "x...x...x...x...", 3, 56, 75, 1)], lead=("ld", BL), harm=("bv", 86), vel=.86, words="""I still take the long way, down past the school
Past where the hydrant kept everyone cool
I still keep a pump in the trunk of my car
For any kid's bike, I don't care whose they are""")
s.sec("Verse 3", VA, drums=D1, fill=STOP, bass=BB, lead=[("sy", S2, 0, 56, False), ("pn", P3, 0, 74, False)], vel=.92, words="""Your girl had a daughter. She came in the fall
Got your same elbows, no fear at all
Six, and she asked could she ride what's outside
I'd tightened the chain and I'd painted the side
I ran right behind with my hand on the seat
She hollered, hold on, and we flew down the street
I let go at the corner and she went right on through
Both of her arms in the air, just like you""")
HOOK3 = "One on the bike, hold on, hold tight\nDown to the water and she beat the light\nOne on the bike, no brakes, no hands\nOne of us riding and one of us stands"
s.sec("Hook 3", CC, 2, drums=D2, fill=FILL, bass=BB, strum=W, hold=[("st", 4, 56, 78, 80)], lead=[("sx", "r:4 | r:2 G5:.5 Bb5:.5 Eb5:1 | r:4 | r:2 Ab5:.5 F5:.5 C5:1 | r:4 | r:2 Bb5:.5 G5:.5 Eb5:1 | r:4 | r:2 C5:.5 F5:.5 Ab5:1 | Ab4:4 | Bb4:2 Eb5:2 | G4:4 | C5:2 Ab4:2 | F5:4 | Eb5:2 G5:2 | C5:2 E5:2 | F5:3 r:1", 0, 68, False), ("ld", H2 + " | " + H1)], harm=("bv", 90), vel=1.09, crash=True, words=HOOK3)
s.sec("Outro", "Dbmaj7 | Eb | Abmaj7 | Fm9", drums=SOFT, bass="0:15:R", lead=("pn", "F4:.5 Ab4:.5 C5:1 F5:2 | G5:.5 Eb5:.5 Bb4:1 r:2 | C5:.5 Eb5:.5 G5:2 r:1 | Ab5:1 F5:3", 0, 66, False), vel=.7, words="(spoken) Again? All right. Again")
s.end("Fm9", ("pn",), 6)
s.own_drums = True; s.drums_over = 0; s.space = .8; s.ride = {"Verse 2, the corner": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing, soulful, strong, west coast, warm"; s.rap = "rapping, urgent, heartfelt, storytelling, strong"; s.wet = .1
