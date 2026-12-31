from band import Song, track, kit
# A half-price cake with somebody else's name on it. Ugly synth bass for the shop, the prettiest chords he knows for the hook, and he finds out who Kevin is.
D1 = {"K": "x..x...xx......." "x......x.xx....." "x..x...xx......." "x.x....x.xx.....", "S": "....X.......X..." "....X..g....X..g" "....X.......X..." "....X..g..g.X.g.", "H": "x.x.x.x.x.x.x.x." "x.x.xrx.x.x.x..." "x.x.x.x.x.x.x.x." "x.x.x.x.xtx.x..."}
D1B = {"K": "x.....x...xx...." "x..x......x...x." "x.....x...xx...." "x..x..x...x.....", "L": "....X.......X..." "....X.......X..x" "....X.......X..." "....X.....x.X...", "s": "x.xox.xox.xox.xo", "B": "..x.....x..x...." "......x.....x..." "..x.....x..x...." "......x....x..x."}
D2 = {"K": "x......x.x......" "x..x...x.x...x.." "x......x.x......" "x..x...x.xx.....", "S": "....X..g....X..." "....X..g....X.g." "....X..g....X..." "....X.g..g..X..g", "R": "x.x.x.x.x.x.x.x.", "O": "..............x." "................"}
D3 = {"K": "x.x...x.x..x..x." "x.x...x...x.x..." "x.x...x.x..x..x." "x.x...x.x.x.x.x.", "S": "....X.......X..." "....X.......X.xx" "....X.......X..." "....X..X....XqXq", "L": "....X.......X...", "C": "x...x...x...x..." "x...x...x......."}
FILL = {"K": "x......x........", "S": "....X..g.X.XXqXX", "1": "........x.......", "3": "..........x.x..."}; STOP = {"K": "x..x...x........", "S": "....X..."}
VC, V2C, V3C = "Fm9 | Fm9 | Dbmaj7#11 | C7#9 | Fm9 | Fm9 | Dbmaj7#11 | C7#9", "Cm9 | Fm9 | Bbm9 | Eb13 | Cm9 | Fm9 | Dbmaj9 | G7#9", "Fm9 | Gbmaj7 | Fm9 | C7#9 | Fm9 | Gbmaj7 | Bbm9 | C7#9"
CC, BC = "Abmaj9 | Gm7 | Fm9 | Bb13 | Abmaj9 | Gm7 | Dbmaj9 | Ebmaj9", "Bmaj9 | A#m7 | G#m9 | F#maj7 | Emaj9 | D#m7 | Fm9 | Bb7sus4"
H1 = """Eb5:.5 Eb5:.5 G5:.5 C6:1 Bb5:.5 G5:.5 r:.5 | r:.5 D5:.25 F5:.25 G5:.5 F5:.5 Bb5:1.5 r:.5 | r:.5 C5:.25 C5:.25 Eb5:.5 F5:.5 Eb5:.25 C5:.25 Ab5:.5 G5:1 | r:.5 D5:.25 D5:.25 F5:.5 D5:.5 F5:.25 G5:.25 Ab5:1.5 |
 G5:.5 G5:.5 Bb5:.5 C6:1 G5:.5 Eb5:.5 r:.5 | r:.5 F5:.5 D5:.5 F5:.5 D6:1.5 r:.5 | C6:.25 Ab5:.25 F5:.5 Ab5:.5 F5:.25 Eb5:.25 Ab5:1 F5:.5 r:.5 | r:.5 Eb5:.25 F5:.25 G5:.5 F5:.25 Eb5:.25 D5:.5 Eb5:1 r:.5"""
H2 = """C6:.5 C6:.5 Bb5:.5 G5:1 Bb5:.5 Eb5:.5 r:.5 | r:.5 F5:.25 G5:.25 Bb5:.5 G5:.5 D6:1.5 r:.5 | r:.5 Eb5:.25 F5:.25 Ab5:.5 G5:.5 F5:.25 Eb5:.25 C6:.5 Ab5:1 | r:.5 F5:.25 G5:.25 Bb5:.5 G5:.5 F5:.25 D5:.25 F5:1.5 |
 Bb5:.5 Bb5:.5 C6:.5 D6:1 C6:.5 G5:.5 r:.5 | r:.5 G5:.5 Bb5:.5 D6:.5 Bb5:1.5 r:.5 | Ab5:.25 C6:.25 Ab5:.5 F5:.5 Ab5:.25 C6:.25 Eb5:1 F5:.5 r:.5 | r:.5 G5:.25 Bb5:.25 D6:.5 Bb5:.25 G5:.25 F5:.5 G5:1 r:.5"""
H3 = """r:.5 G5:.5 Bb5:.5 C6:.5 Bb5:.5 G5:.5 C6:.5 r:.5 | r:.25 D5:.25 G5:.25 Bb5:.25 D6:2 r:1 | r:.5 F5:.25 F5:.25 G5:.5 Ab5:.5 C6:.25 Ab5:.25 G5:.5 F5:1 | r:.5 F5:.25 F5:.25 Ab5:.5 F5:.5 G5:.25 Ab5:.25 Bb5:1.5 |
 r:.5 Eb5:.5 G5:.5 Bb5:.5 C6:.5 D6:.5 C6:.5 r:.5 | r:.5 D6:.5 Bb5:.5 G5:.5 F5:1.5 r:.5 | F5:.25 Ab5:.25 C6:.5 Ab5:.5 F5:.25 Ab5:.25 C6:1 Ab5:.5 r:.5 | r:.5 D6:.25 Bb5:.25 G5:.5 Bb5:.25 G5:.25 F5:.5 Eb5:1 r:.5"""
BR = """D#5:.5 F#5:.5 A#5:1 D#5:.5 F#5:.5 B5:1 | r:.5 C#5:.5 C#5:.5 F5:.5 G#5:.5 C#5:1 r:.5 | r:.5 B4:.25 D#5:.25 F#5:.5 A#5:.5 F#5:.25 D#5:.25 F#5:.5 D#5:.5 r:.5 | A#4:.5 A#4:.5 C#5:.5 F5:.5 F#5:1.5 r:.5 |
 E5:.5 G#5:.5 B5:1 D#5:.5 E5:.5 G#5:1 | r:.5 D#5:.5 F#5:.5 A#5:.5 C#6:.5 A#5:.5 F#5:.5 r:.5 | r:.5 C5:.25 Eb5:.25 F5:.5 Ab5:.5 G5:.25 F5:.25 Ab5:.5 C6:.5 r:.5 | r:.5 Eb5:.5 F5:.5 Ab5:.5 F5:.5 Eb5:.5 Bb4:1"""
RA = """F4:.5 r:.25 Ab4:.25 C5:.5 Eb5:.25 C5:.25 r:.5 G4:.5 Ab4:.5 r:.5 | r:.5 F4:.25 Ab4:.25 G5:.5 Eb5:.25 C5:.25 r:2 | F4:.5 r:.25 Ab4:.25 C5:.5 G5:.25 F5:.25 r:.5 C5:.5 Db5:.5 r:.5 | r:.5 E4:.25 G4:.25 Eb5:.5 C5:.25 Bb4:.25 r:2 |
 Ab4:.5 r:.25 C5:.25 Eb5:.5 G5:.25 F5:.25 r:.5 C5:.5 Eb5:.5 r:.5 | r:.5 Ab4:.25 C5:.25 F5:.5 G5:.25 Ab5:.25 r:2 | Db5:.5 r:.25 F5:.25 G5:.5 C6:.25 Ab5:.25 r:.5 F5:.5 G5:.5 r:.5 | E5:.25 G5:.25 Bb5:.5 Eb5:.5 C5:.5 r:2"""
RB = """r:1 G5:.25 Eb5:.25 D5:.5 r:1 C5:.5 Eb5:.5 | r:1 Ab5:.25 G5:.25 Eb5:.5 r:2 | r:1 F5:.25 Db5:.25 C5:.5 r:1 Bb4:.5 Db5:.5 | r:1 G5:.25 F5:.25 C5:.5 r:2 |
 r:1 Bb5:.25 G5:.25 Eb5:.5 r:1 D5:.5 G5:.5 | r:1 C6:.25 Ab5:.25 G5:.5 r:2 | r:1 Ab5:.25 F5:.25 Eb5:.5 r:1 C5:.5 F5:.5 | r:1 B4:.25 D5:.25 F5:.5 A#5:1 r:1"""
ST = """F4:.25' r:.5 F4:.25' r:.5 Ab4:.25' C5:.25' r:2 | Gb4:.25' r:.5 Gb4:.25' r:.5 Bb4:.25' F5:.25' r:2 | F4:.25' r:.5 F4:.25' r:.5 C5:.25' Eb5:.25' r:1 G5:.5' F5:.5' | E4:.5' G4:.5' C5:.5' Eb5:1 r:1.5 |
 Ab4:.25' r:.5 Ab4:.25' r:.5 C5:.25' F5:.25' r:2 | Bb4:.25' r:.5 Bb4:.25' r:.5 Db5:.25' Gb5:.25' r:2 | Db5:.25' r:.5 Db5:.25' r:.5 F5:.25' Ab5:.25' r:1 C5:.5' Bb4:.5' | C5:.5' E5:.5' G5:.5' Bb5:1 r:1.5"""
SO = """r:1 G5:.5 Bb5:.5 C6:1 Eb6:1 | D6:1.5 Bb5:.5 G5:2 | r:.5 F5:.25 G5:.25 Ab5:.5 C6:.5 Eb6:1 C6:1 | D6:1 Bb5:.5 G5:.5 F5:1 r:1 | Eb6:.5 D6:.5 C6:.5 Bb5:.5 G5:1 Eb5:1 | F5:.5 G5:.5 Bb5:.5 D6:.5 F6:2 | Eb6:1 C6:.5 Ab5:.5 F5:1 C6:1 | Bb5:1.5 G5:.5 Eb5:2"""
s = Song("Kevin's Birthday Cake", 86, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Party", 53, pan=.3, mix=-6), "ep": track("Electric Piano", 4, pan=-.25, mix=-3), "sb": track("Synth Brass", 62, pan=.2, mix=-6), "sy": track("Wobbly Lead", 81, pan=.3, mix=-10), "vb": track("Vibraphone", 11, pan=-.4, mix=-8),
    "st": track("Synth Strings", 50, mix=-9), "or": track("Organ", 16, pan=-.15, mix=-10), "gt": track("Guitar", 27, pan=.45, mix=-9), "bs": track("Ugly Bass", 39, mix=3), "dr": kit("Neo Soul Kit", -5, gm=25)}, swing=.18, seed=1991, by="In the spirit of Tyler, The Creator")
B1 = "0:2:R! 3:2:R 7:1:R 8:4:7 14:2:5 || 0:2:R! 3:3:R 7:1:O 10:4:R || 0:2:R! 3:2:R 7:1:R 8:4:5 13:3:3 || 0:3:R! 4:2:3 7:1:7 10:3:R 14:2:A"; BV = "0:6:R! 7:3:R 10:2:7 13:3:5 || 0:3:R! 3:4:R 8:3:5 12:4:A || 0:6:R! 7:3:O 10:5:5 || 0:3:R! 3:4:3 8:4:7 13:3:A"
B2 = "0:6:R! 7:3:R 10:4:5 14:2:O || 0:3:R! 3:4:R 7:3:3 10:3:5 14:2:A || 0:6:R! 7:3:5 10:4:R || 0:3:R! 3:4:R 7:2:7 10:3:5 14:2:A"; B3 = "0:3:R! 3:3:R 6:2:O 8:3:R 11:3:R 14:2:5 || 0:3:R! 3:3:R 6:2:5 10:2:R 12:2:3 14:2:A"
E1, E2, E3 = [("ep", "x......x..x....." "x..x...x....x...", 4, 55, 76)], [("ep", "x...x..x..x.x..." "x..x..x.x...x.x.", 4, 57, 79)], [("ep", "x.......x.......", 5, 53, 76)]
s.sec("The bakery case", "Abmaj9 | Gm7 | Dbmaj9 | Ebmaj9", comp=E3, lead=[("vb", "C6:.5 Bb5:.5 G5:1 r:2 | D5:.5 F5:.5 Bb5:1 r:2 | C6:.5 Ab5:.5 F5:1 r:2 | G5:.5 F5:.5 D5:1 r:2", 0, 72), ("sy", "r:2 Eb5:1 C5:1 | r:2 G5:1 D5:1 | r:2 Ab5:1 Eb5:1 | r:2 Bb5:2", 0, 58, False)], vel=.8)
s.sec("Verse 1", VC, drums=D1, fill=STOP, bass=B1, lead=("sb", RA, 0, 78, False), vel=.93, words="""Grocery store, nine at night, I need milk and a light bulb, too
Cake in the case says Happy Birthday Kevin in light blue
Half off. I said, what's wrong with it? Lady said, not a thing
Nobody came to get it. We gave the number a ring
Vanilla, two layers, got a plastic ball on the green
One shoe on the ball, it's the best little foot I have seen
I don't know a Kevin. I live by myself with a plant
She said, how many candles? I said, as many as stand""")
HOOK = "Happy birthday, Kevin\nWherever you are\nI got your cake on the front seat\nWith a belt on, in the car\nHappy birthday, Kevin\nI did the lights\nSomebody ought to be singing\nSo I sang it to you twice"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=B2, comp=E2, lead=("ld", H1), harm=("bv", 80), hold=[("st", 4, 57, 77, 66)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", V2C, drums=D1B, fill=STOP, bass=BV, comp=E1, lead=("vb", RB, 0, 74, False), vel=.88, words="""Put it on the table and I gave him the good chair
Set him out a fork and a napkin like he was there
Told him about work and the lady who runs my floor
Kevin's a listener. Kevin don't look at the door
Had me a slice and I cut him the one with the K
Then I cut one for his mom in case she was on the way
Quarter to twelve and the icing is starting to sweat
I said, you're missing your party. It isn't tomorrow yet""")
s.sec("Hook 2", CC, drums=D2, fill=STOP, bass=B2, comp=E2, strum=[("gt", "..u..u....u..u.." "..u..u..u...u.u.", 5)], lead=[("sy", "r:4 | r:3 D6:.5 Bb5:.5 | r:4 | r:3 G5:.5 F5:.5 | r:4 | r:3 F5:.5 G5:.5 | r:4 | r:4", 0, 62, False), ("ld", H2)], harm=("bv", 84), hold=[("st", 4, 57, 79, 72)], vel=1.04, crash=True, words=HOOK)
s.sec("Bridge", BC, comp=E3, bass="0:14:R", drums={"s": "..o...o...o...o."}, lead=("ld", BR), harm=("bv", 64), hold=[("or", 4, 52, 73, 72)], vel=.78, words="""Did you move? Did you grow?
Did they spell it wrong?
Did you turn ten or eleven?
Did it take too long?
Did you move? Did you know
They got your colour right?
I don't turn nothing till April
But I blew out the light""")
s.sec("Out of tune", CC, drums=D3, fill=FILL, bass=B3, comp=E2, lead=("sy", SO, 0, 92), hold=[("st", 4, 57, 79, 74), ("or", 3, 53, 72, 60)], vel=1.04, crash=True)
s.sec("Verse 3", V3C, drums=D3, fill=STOP, bass=B3, lead=("sb", ST, 0, 88, False), vel=.98, words="""Next week, same store, I was just in there for some bread
Cake in the case, same ball, same shoe, and it said
Kevin. I said, lady. She said, I know. It's the same
He calls every week and he pays and he spells me the name
Old man, by the voice. Says he's coming to get it. He won't
I can't give out no address, she said, so I don't
She turned the book round and went to go find me some string
Third floor. I knocked with my elbow and started to sing""")
s.sec("Hook 3", CC, drums=D2, fill=FILL, bass=B2, comp=E2, strum=[("gt", "..u..u....u..u.." "..u..u..u...u.u.", 5)], lead=[("sb", "Eb5:.5' r:3 G5:.5' | r:4 | C5:.5' r:3 Eb5:.5' | r:4 | C5:.5' r:3 G5:.5' | r:4 | F5:.5' r:3 Ab5:.5' | r:3 Bb5:.5' G5:.5'", 0, 80, False), ("ld", H3)], harm=("bv", 92), hold=[("st", 4, 57, 80, 80), ("or", 3, 53, 72, 64)], vel=1.09, crash=True, words="""Happy birthday, Kevin
So that's where you are
I had your cake on the front seat
With a belt on, in the car
Happy birthday, Kevin
You get the lights
Somebody ought to be singing
He said, you could sing it twice""")
s.sec("Second slice", "Abmaj9 | Gm7 | Dbmaj9 | Ebmaj9", comp=E3, bass="0:14:R", lead=("ld", "r:.5 G5:.5 Bb5:.5 C6:1 G5:1 r:.5 | r:4 | r:.5 F5:.5 Ab5:.5 C6:1 Ab5:1 r:.5 | r:4"), hold=[("bv", 3, 57, 74, 58)], vel=.74, words="Sing it to him\nSing it to him\n(spoken) There's a ball on it. I like the shoe")
s.end("Abmaj9", ("ep", "vb"), 5)
s.own_drums = True; s.drums_over = 0; s.space = .8; s.ride = {"Bridge": -1, "Hook 3": 1}
s.feel = "hiphop"; s.tag = "singing, falsetto, tender, off-kilter, bright"; s.wet = .14; s.rap = "rapping, deep, deadpan, curious"
