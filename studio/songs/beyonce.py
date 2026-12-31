from band import Song, track, kit
# She pulls the cord on the lawn mower herself. A drum line comes down the street, the horns fall in behind, and the last chorus goes up a step because she can.
D1 = {"K": "x.....x...x....." "x..x......x..x.." "x.....x...x....." "x..x..x...x.....", "L": "....X.......X...", "S": "..g.g.r.g.g.t.g." "g.g.r.g...g.r.gg" "..g.g.r.g.g.t.g." "g.g.r.t.g.g.q.gg"}
PRE = {"K": "x...x...x...x...", "S": "g.ggr.ggg.ggt.gg" "g.ggr.ggr.r.t.t."}
D2 = {"K": "x..x..x...x..x.." "x..x..x.x.x....." "x..x..x...x..x.." "x..x..x..x..x...", "S": "....X..r....X.t." "....X.g.r...X..g" "....X..r....X.t." "....X.g.r...X.q.", "L": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "O": "..x...x...x...x."}
D3 = {**D2, "1": "........x......." "................" "..........x.x..." "................", "3": "x.......x......." "x.......x...x...", "T": "x.x.x.x.x.x.x.x."}
HALF = {"K": "x.........x....." "x......x........", "X": "........x......." "........x.....o.", "s": "x.o.x.o.x.o.x.o."}
SPOT = {"L": "............o...", "K": "x..............."}
FILL = {"K": "x.....x.x.......", "S": "r.g.X.r.t.t.XXXX", "L": "....X.......X..."}; STOP = {"K": "x.....x.........", "L": "....X...", "S": "..g.g.X."}
VC, VC2, PC = "Bbm7 | Bbm7 | Ebm7 | F7#9 | Bbm7 | Gbmaj7 | Ebm7 | F7#9", "Gbmaj7 | Ab | Bbm7 | Bbm7 | Gbmaj7 | Ab | Ebm7 | F7sus4", "Gbmaj7 | Ab | Bbm7 | F7sus4"
CC, CU, BC = "Db | Fm7 | Gbmaj7 | Ebm7 Ab7sus4 | Db | Fm7 | Gbmaj7 Ab | Db", "Eb | Gm7 | Abmaj7 | Fm7 Bb7sus4 | Eb | Gm7 | Abmaj7 Bb | Eb", "Gbmaj7 | Gbmaj7 | Fm7 | Bbm7 | Ebm7 | Ebm7 | Ab7sus4 | Ab7sus4"
V1 = """Db5:.25 Db5:.25 Bb4:.25 Db5:.5 Bb4:.25 r:.25 Ab4:.25 Bb4:.5 Db5:.5 Bb4:.25 F4:.75 | r:.5 F4:.25 F4:.25 Bb4:.5 Ab4:.25 Ab4:.25 Db5:.5 Bb4:.25 Ab4:.25 F4:.5 r:.5 | Eb5:.25 Eb5:.25 Db5:.25 Bb4:.25 Db5:.5 Bb4:.25 Bb4:.25 Gb4:.25 Bb4:.25 Db5:.25 Eb5:1 r:.25 | r:.5 C5:.25 C5:.25 Eb5:.5 C5:.25 A4:.25 C5:.5 A4:.25 Ab4:.25 F4:.75 r:.25 |
 F5:.5 Db5:.25 Bb4:.25 Db5:.5 Bb4:.5 r:.25 Ab4:.25 Bb4:.25 Ab4:.25 Db5:.5 F5:.5 | r:.5 Db5:.25 Db5:.25 F5:.5 Db5:.25 Bb4:.25 Db5:.5 Bb4:.25 Gb4:1 r:.25 | Gb5:.25 Gb5:.25 Eb5:.25 Db5:.25 Eb5:.5 Db5:.25 Db5:.25 Bb4:.25 Db5:.25 Eb5:.5 Gb5:1 | F5:.5 Eb5:1 r:.5 C5:.25 C5:.25 Eb5:.5 C5:.25 A4:.75"""
V2 = """F5:.5 F5:.25 Db5:.25 F5:.5 Db5:.25 Bb4:.25 Db5:.5 Bb4:.25 Ab4:.25 Bb4:.75 r:.25 | r:.5 F4:.25 Ab4:.25 Bb4:.5 Db5:.25 Bb4:.25 F5:.5 Db5:.25 Bb4:1 r:.25 | Gb4:.25 Gb4:.25 Bb4:.25 Db5:.25 Eb5:.5 Db5:.25 Bb4:.25 Db5:.5 Eb5:.25 Db5:.25 Gb5:1 | r:.5 F5:.25 Eb5:.25 C5:.5 C5:.25 Eb5:.25 F5:.5 C5:.25 A4:1 r:.25 |
 Ab4:.25 Bb4:.25 Db5:.5 Bb4:.25 Db5:.25 F5:.5 Db5:.25 Db5:.25 Ab5:.5 F5:.25 Db5:.75 | r:.5 Bb4:.25 Db5:.25 F5:.5 Db5:.25 Bb4:.25 Db5:.5 Gb5:.25 Db5:1 r:.25 | r:.25 Eb5:.25 Gb5:.25 Eb5:.25 Gb5:.75 Eb5:.25 Db5:.25 Db5:.25 Bb4:.25 Db5:.25 Eb5:1 | r:.5 C5:.25 Eb5:.25 F5:.5 Eb5:.25 C5:.25 Eb5:.25 F5:.25 A5:1 r:.5"""
V3 = """Db5:.25 Db5:.25 Bb4:.25 Bb4:.25 Db5:.75 Bb4:.25 Gb4:.25 Bb4:.25 Db5:.25 Db5:.25 Bb4:1 | r:.5 Eb5:.25 Eb5:.25 C5:.5 C5:.25 Eb5:.25 Ab5:.5 Eb5:.25 C5:1 r:.25 | r:.25 F5:.25 F5:.25 Db5:.25 Db5:.25 F5:.5 Db5:.25 Bb4:.25 Db5:.5 F5:.25 Db5:.25 Bb4:.75 | r:.5 Bb4:.25 Db5:.25 F5:.5 Db5:.25 F5:.25 Ab5:.5 F5:.25 Db5:.25 Bb4:1 |
 F5:.25 F5:.25 Db5:.25 Db5:.25 Gb5:.5 Db5:.25 Db5:.25 F5:.5 Db5:.25 Bb4:.25 Db5:1 | r:.5 C5:.25 Eb5:.25 Ab5:.5 Eb5:.25 C5:.25 Eb5:.5 C5:.25 Ab4:1 r:.25 | Eb5:.25 Eb5:.25 Gb5:.25 Eb5:.25 Gb5:.75 r:.25 Bb4:.25 Db5:.25 Eb5:.25 Db5:.25 Bb4:.25 Db5:.75 | r:.5 F5:.25 Eb5:.25 C5:.5 Bb4:.25 C5:.25 Eb5:.5 C5:.25 F5:1 r:.25"""
P1 = "r:.5 Db5:.5 Db5:.5 Bb4:.25 Db5:.25 F5:1 Db5:.5 r:.5 | r:.5 Eb5:.5 Eb5:.5 C5:.25 Eb5:.25 Ab5:1 Eb5:.5 r:.5 | r:.5 F5:.25 F5:.25 Db5:.25 Db5:.25 Bb4:.5 Db5:.25 Db5:.25 F5:1 r:.5 | C5:.5 Eb5:.5 F5:1 r:2"
P2 = "r:.5 F5:.5 F5:.5 Db5:.25 F5:.25 Bb5:1 F5:.5 r:.5 | r:.5 Ab5:.5 Ab5:.5 Eb5:.25 Ab5:.25 C6:1 Ab5:.5 r:.5 | r:.5 Ab5:.25 F5:.25 Db5:.25 F5:.25 Ab5:.5 F5:.25 Db5:.25 Bb4:1 r:.5 | Bb4:.5 C5:.5 F5:1 r:2"
C1 = """Ab4:.5 Db5:.5 F5:1.25 Eb5:.25 Db5:1 r:.5 | Ab5:.5 F5:.25 Eb5:.25 C5:.75 r:.25 Ab5:.5 F5:.25 Eb5:.25 C5:1 | Bb4:.5 Db5:.5 Gb5:1.25 F5:.25 Db5:1 r:.5 | Gb5:.25 Gb5:.25 Eb5:.25 Bb4:.75 r:.5 Eb5:.25 Eb5:.25 Db5:.5 Gb5:.25 Eb5:.25 Ab4:.5 |
 F5:.5 F5:.25 Db5:.25 F5:.5 Ab5:.5 r:.25 F5:.25 Ab5:.5 F5:.25 Db5:.25 Eb5:.5 | Eb5:.25 Eb5:.25 Ab5:.5 F5:.25 Eb5:.25 F5:.5 C5:.25 Eb5:.25 F5:.5 Eb5:.25 C5:.25 F5:.5 | Bb4:.5 Db5:.5 Bb5:1 Ab5:.5 Eb5:1 r:.5 | Ab4:.25 Ab4:.25 F5:.5 Db5:1 F5:.25 Ab5:.75 Db5:1"""
C2 = """Db5:.5 F5:.5 Ab5:1.25 F5:.25 Db5:1 r:.5 | C6:.5 Ab5:.25 F5:.25 Eb5:.75 r:.25 C6:.5 Ab5:.25 F5:.25 Ab5:1 | Db5:.5 F5:.5 Bb5:1.25 Ab5:.25 Gb5:1 r:.5 | Bb5:.25 Bb5:.25 Gb5:.25 Eb5:.75 r:.5 Gb5:.25 Gb5:.25 Eb5:.5 Ab5:.25 Gb5:.25 Eb5:.5 |
 Ab5:.5 Ab5:.25 F5:.25 Ab5:.5 Db6:.5 r:.25 Ab5:.25 Db6:.5 Ab5:.25 F5:.25 Ab5:.5 | C6:.25 Ab5:.25 C6:.5 Ab5:.25 F5:.25 Ab5:.5 F5:.25 Eb5:.25 F5:.5 Ab5:.25 F5:.25 C5:.5 | Db5:.5 F5:.5 Bb5:1 C6:.5 Ab5:1 r:.5 | F5:.25 F5:.25 Ab5:.5 F5:1 Ab5:.25 F5:.75 Db5:1"""
C3 = """Ab4:.5 F5:.5 Ab5:1.25 F5:.25 F5:1 r:.5 | Ab5:.25 Ab5:.25 F5:.5 C5:.75 r:.25 C6:.25 C6:.25 Ab5:.5 F5:1 | r:.5 Db5:.25 F5:.25 Bb5:1.5 F5:.25 Gb5:.75 r:.5 | Gb5:.25 Gb5:.25 Bb5:.25 Gb5:.75 r:.5 Ab5:.25 Ab5:.25 Gb5:.5 Ab5:.25 Gb5:.25 Ab5:.5 |
 F5:.25 Ab5:.5 F5:.25 Ab5:.5 F5:.5 r:.25 Ab5:.25 F5:.5 Ab5:.25 Bb5:.25 Ab5:.5 | C6:.25 C6:.25 Ab5:.5 F5:.25 Ab5:.25 C6:.5 Ab5:.25 F5:.25 Ab5:.5 F5:.25 Eb5:.25 F5:.5 | Db5:.5 F5:.5 Bb5:1 C6:.75 Ab5:.75 r:.5 | Ab5:.25 Ab5:.25 F5:.5 Ab5:1 F5:.25 Ab5:.75 F5:1"""
BR = """Bb4:.5 F5:.5 Db5:.5 Bb4:1 Db5:.5 Db5:1 | Bb4:.5 Gb5:.5 F5:.5 Db5:1.5 r:1 | C5:.5 Eb5:1 C5:.5 Ab4:1 r:1 | Bb4:.5 Db5:.5 F5:.5 Db5:1.5 r:1 |
 Eb5:.5 Gb5:1 Eb5:.25 Db5:.25 Bb4:.5 Db5:.5 r:1 | r:.5 Bb4:.5 Db5:.5 Eb5:.5 Gb5:.5 Bb5:1 r:.5 | Ab5:.25 Gb5:.25 Eb5:.25 Gb5:.25 Eb5:.25 Db5:.5 Db5:.25 Eb5:.5 Ab5:1 r:.5 | Ab4:.5 Db5:.5 Eb5:.5 Ab5:2 r:.5"""
HI = "Bb4:.25' r:.25 Bb4:.25' Db5:.75' r:.5 Ab4:.25' Bb4:.25' r:1.5 | r:2.5 F4:.25' Ab4:.25' Bb4:1 | Eb5:.25' r:.25 Eb5:.25' Gb5:.75' r:2.5 | C5:.5' Eb5:.5' A5:1 r:2"
HC = "r:3 F5:.25' F5:.25' Ab5:.5' | r:4 | r:3 Gb5:.25' F5:.25' Db5:.5' | r:1.5 Bb5:.5' r:2 | Db5:.5' r:3.5 | r:3 Ab5:.25' Ab5:.25' C6:.5' | Gb5:1.5 r:.5 Ab5:1.5 r:.5 | r:3 Ab5:.25' F5:.25' Db5:.5'"
HC3 = "r:2.5 Db5:.25' F5:.25' Ab5:.5' Db6:.5' | r:2 F5:.25' r:.5 F5:.25' C5:1 | r:2.5 Db5:.25' Gb5:.25' Bb5:.5' Db6:.5' | Gb5:.5' r:1 Bb5:.5' Ab5:.5' r:1.5 | F5:.5' r:3 Ab5:.5' | r:1.5 C6:.5' r:1 Ab5:.5' F5:.5' | Bb5:1.5 r:.5 C6:1.5 r:.5 | Db5:.25' F5:.25' Ab5:.5' r:2 Db6:1"
s = Song("I Cut My Own Grass", 100, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Sisters", 53, pan=.3, mix=-5), "pn": track("Piano", 0, pan=-.3, mix=-5), "cl": track("Clavinet", 7, pan=.45, mix=-9), "br": track("Marching Brass", 61, pan=-.1, mix=-3), "tb": track("Low Brass", 57, pan=.2, mix=-5),
    "st": track("Strings", 48, mix=-9), "bs": track("808 Bass", 39, mix=2), "dr": kit("Roots Kit", -7, gm=25)}, swing=.08, seed=81, by="In the spirit of Beyoncé")
P0, PG, PS = [("pn", "x.....x...x.....", 3, 53, 72, 1)], [("pn", "x..x..x...x.x..." "x..x..x.x...x.x.", 4, 57, 77, 1)], [("pn", "x.......x.......", 4, 55, 75, 1)]
CL = [("cl", "..x..x....x..x.x" "..x..x.x..x..x..", 2, 60, 74)]
B1 = "0:5:R! 6:3:R 10:4:5 || 0:3:R! 3:3:R 10:2:7 13:2:A || 0:5:R! 6:3:R 10:2:5 12:3:3 || 0:3:R! 3:3:R 6:4:5 10:4:A"
B2 = "0:3:R! 3:3:R 6:4:R 10:3:5 13:3:O || 0:3:R! 3:3:R 6:2:5 8:2:R 10:5:R || 0:3:R! 3:3:3 6:4:R 10:3:5 13:3:A || 0:3:R! 3:3:R 6:3:R 9:3:5 12:3:O"
s.sec("Down the street", "Bbm7 | Bbm7 | Ebm7 | F7#9", drums=D1, fill=FILL, lead=("br", HI, 0, 92), vel=.86)
s.sec("Verse 1", VC, drums=D1, bass=B1, comp=CL, lead=("ld", V1), vel=.88, words="""Saturday morning, the whole street's asleep
In my robe and your boots in the dew
They're two sizes big so I stuffed up the feet
With a letter I got once from you
Neighbour leaned over, said, honey, hold on
Let me send my boy with the truck
I pulled on the cord and the engine came on
Third time. And it wasn't luck""")
PW = "Who's going to do it?\nWho's going to do it?\nI counted the hands in the house\nI had two"
s.sec("Pre 1", PC, drums=PRE, fill=STOP, bass="0:14:R", comp=P0, lead=("ld", P1), harm=("bv", 70), hold=[("st", 3, 57, 76, 66)], vel=.92, words=PW)
HOOK = "I cut my own grass\nStraight up and back, straight up and back\nI cut my own grass\nLook at that line, look at that, look at that\nI never called, so I don't have to wait\nI got gas in the can and a key to the gate\nI cut my own grass\nAnd it looks good, it looks good"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B2, comp=PG, lead=[("br", HC, 0, 84, False), ("ld", C1)], harm=("bv", 86), vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B1, comp=CL + P0, lead=[("tb", "Bb3:1.5' r:2.5 | r:2 Db4:.5' F4:.5' Bb3:1 | Eb4:1.5' r:2.5 | r:2 C4:.5' Eb4:.5' F3:1 | Bb3:1.5' r:2.5 | r:2 Db4:.5' Bb3:.5' Gb3:1 | Eb4:1.5' r:2.5 | F3:1 A3:1 C4:1 r:1", 0, 80, False), ("ld", V2)], vel=.92, words="""Found your old ball in the back by the wall
I found me a ring in the weeds
The kids down the street got the use of the ball
The ring bought me two bags of seed
My mama came by with a chair and a hat
She sat in the shade like a queen
Said, your daddy's yard never looked like that
And his had a riding machine""")
s.sec("Pre 2", PC, drums=PRE, fill=STOP, bass="0:7:R 8:6:R", comp=P0, lead=("ld", P2), harm=("bv", 80), hold=[("st", 3, 60, 79, 76)], vel=.98, words=PW)
s.sec("Chorus 2", CC, drums=D3, fill=STOP, bass=B2, comp=PG, lead=[("br", HC3, 0, 86, False), ("ld", C2)], harm=("bv", 90), hold=[("st", 3, 60, 79, 70)], vel=1.05, crash=True, words=HOOK)
s.sec("You missed a spot", BC, drums=SPOT, comp=PS, lead=("ld", BR), hold=[("st", 4, 56, 77, 56)], vel=.76, words="""You missed a spot, they said
You missed a spot
I know I did
I went around
There's one little flower
Come up by itself
I know a thing or two about that
I went around""")
s.sec("Verse 3", VC2, drums=HALF, fill=STOP, bass="0:9:R 10:5:R || 0:7:R 7:8:5", comp=PS, lead=("ld", V3), hold=[("st", 3, 56, 76, 62)], vel=.84, words="""You came by in June with your hat in your hand
You said that your mower was through
I walked you on back to the shed where it stands
I said, bring it back full when you do
You looked at the yard and you looked at your feet
I looked at the boots that I wore
I gave you them too. They were never for me
I got my own size at the store""")
s.sec("Chorus 3", CC.replace("Gbmaj7 Ab | Db", "Gbmaj7 Ab | Bb7sus4"), drums=D3, fill=FILL, bass=B2, comp=PG, lead=[("br", HC.replace("F5:.25' Db5:.5'", "F5:.25' Bb4:.5'").replace("r:3 Ab5:.25' F5:.25' Bb4:.5'", "r:2 Bb4:.5' Eb5:.5' F5:1"), 0, 88, False), ("ld", C1.replace("Ab4:.25 Ab4:.25 F5:.5 Db5:1 F5:.25 Ab5:.75 Db5:1", "Bb4:.25 Bb4:.25 F5:.5 Eb5:1 F5:.25 Bb5:.75 Eb5:1"))], harm=("bv", 92), hold=[("st", 4, 57, 79, 76)], vel=1.06, crash=True, words=HOOK)
s.sec("Chorus 4, up a step", CU, drums=D3, fill=FILL, bass=B2, comp=PG + CL, lead=[("br", HC3, 2, 92, False), ("tb", "Eb4:2 Bb3:2 | D4:2 G3:2 | C4:2 Eb4:2 | C4:2 Bb3:2 | Bb3:2 Eb4:2 | Bb3:2 D4:2 | C4:2 D4:2 | Eb4:3 r:1", 0, 88, False), ("ld", C3, 2)], harm=("bv", 98), hold=[("st", 4, 57, 80, 84)], vel=1.1, crash=True, words=HOOK)
s.sec("Put it back in the shed", "Cm7 | Cm7 | Fm7 | G7#9", drums=D1, fill=STOP, bass=B1, lead=("br", HI, 2, 92), vel=.94, words="(spoken) Tank's full. Leave it by the gate")
s.end("Cm7", ("pn",), 4)
s.own_drums = True; s.drums_over = 1; s.space = .7; s.ride = {"You missed a spot": -1, "Chorus 4, up a step": 1}
s.feel = "pop"; s.tag = "singing, powerful, proud, belting, playful"; s.wet = .12
