from band import Song, track, kit
# Six friends carry a brown fridge up the stairs in 1999, and then for twenty years. It starts as a drum machine and a cowbell and adds one person at a time until everybody has a corner.
K4 = "x...x...x...x..."
D0 = {"K": K4, "B": "..x..x....x..x.." "..x..x..x...x..."}
D1 = {"K": K4, "B": "..x..x....x..x.." "..x..x..x...x...", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.xrx.", "L": "............X..."}
D2 = {"K": "x...x...x...x.x." "x...x...x..xx..." "x...x...x...x.x." "x...x..xx...x...", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X..g....X.g.", "O": "..x...x...x...x.", "H": "x.x.x.x.x.x.x.x.", "B": "..o..o....o..o.."}
D3 = {"K": "x...x...x..xx..." "x...x...x...x.x." "x...x...x..xx..." "x..xx...x...x...", "S": "....X..g....X..g" "....X.......X.xx" "....X..g....X..g" "....X.g.x...XXXX", "O": "..x...x...x...x.", "T": "x.xxx.xxx.xxx.xx", "B": "x..x..x...x.x..." "x..x..x.x...x...", "3": "................" "........x.....x." "................" "......x...x....."}
DOWN = {"K": "x...............", "X": "............o...", "s": "x.o.x.o.x.o.x.o."}
BUILD = {"K": K4, "S": "................" "............x.x." "....x.......x.x." "x...x...x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "xxxxxxxxxxxxxxxx" "rrrrrrrrrrrrtttt", "B": "..x..x....x..x.."}
FILL = {"K": "x...x...x.......", "S": "....X..x.xX.XXXX", "3": "........x...x..."}; STOP = {"K": "x...x...x.......", "L": "....X.......X..."}
VC, CC, BC = "E | E | A | A | C#m7 | C#m7 | B | B", "A | E | C#m7 | B | A | E | B | B", "C#m7 | C#m7 | A | A | E | E | B7sus4 | B7sus4"
V1 = """r:.5 B4:.25 B4:.25 B4:.25 B4:.25 E5:.5 r:.25 B4:.25 B4:.25 B4:.25 G#4:.25 B4:.75 | r:.5 B4:.25 B4:.25 E5:.5 r:.25 B4:.25 G#4:.25 B4:.5 G#4:.25 G#4:.25 E4:.75 | r:.5 C#5:.25 C#5:.25 E5:.25 C#5:.25 C#5:.5 r:.25 A4:.25 C#5:.25 C#5:.25 C#5:.25 A4:.75 | r:.5 A4:.25 C#5:.25 C#5:.25 C#5:.25 C#5:.25 C#5:.25 E5:.5 C#5:.5 A4:1 |
 E5:.25 E5:.25 G#5:.5 E5:.25 C#5:.25 E5:.5 r:.5 E5:.25 C#5:.25 B4:.5 C#5:.5 | r:.5 C#5:.25 C#5:.25 E5:.5 C#5:.5 r:.5 B4:.25 B4:.25 G#5:1 | r:.5 B4:.25 B4:.25 D#5:.5 F#5:.5 r:.25 D#5:.25 C#5:.25 D#5:.25 D#5:.25 B4:.75 | r:.5 B4:.25 B4:.25 D#5:.25 B4:.25 B4:.5 r:.25 F#4:.25 B4:.25 C#5:.25 B4:.25 F#4:.75"""
V2 = """r:.5 G#4:.25 B4:.25 E5:.5 B4:.25 B4:.25 E5:.25 G#5:.5 E5:.25 r:1 | r:.5 G#4:.25 B4:.25 E5:.5 B4:.5 r:.25 B4:.25 B4:.25 G#4:.25 B4:.25 E4:.75 | C#5:.25 C#5:.25 E5:.25 C#5:.25 C#5:.25 E5:.25 C#5:.5 r:.25 A4:.25 C#5:.25 E5:.25 C#5:.25 A4:.75 | r:.5 A4:.25 A4:.25 C#5:.5 C#5:.25 A4:.25 E5:.25 C#5:.25 r:.25 C#5:.25 A4:1 |
 C#5:.25 C#5:.25 E5:.25 E5:.25 C#5:.25 G#5:.25 E5:.25 C#5:.25 E5:.5 E5:.5 G#5:.5 E5:.5 | r:.5 C#5:.25 C#5:.25 E5:.5 C#5:.25 C#5:.25 G#5:.5 E5:.25 C#5:.25 B4:1 | D#5:.25 D#5:.25 F#5:.25 D#5:.25 D#5:.25 B4:.5 r:.25 B4:.25 D#5:.25 F#5:.25 D#5:.25 B4:1 | r:.5 F#4:.25 B4:.25 D#5:.25 B4:.25 F#5:.5 D#5:.5 C#5:.5 B4:1"""
V3 = """E5:.5 B4:.25 B4:.25 G#5:.5 r:.25 B4:.25 B4:.25 E5:.5 B4:.25 B4:.25 G#4:.75 | r:.5 B4:.25 B4:.25 B4:.5 E5:.5 r:.25 B4:.25 B4:.25 B4:.25 E5:.5 B4:.5 | r:.5 A4:.25 C#5:.25 E5:.5 C#5:.25 E5:.25 C#5:.5 E5:.25 C#5:.25 r:1 | r:.5 A4:.25 A4:.25 C#5:.5 C#5:.5 r:.5 A4:.25 C#5:.25 E5:.5 A4:.5 |
 G#5:.25 E5:.25 C#5:.25 E5:.25 G#5:.5 B5:.5 r:.25 E5:.25 C#5:.25 E5:.25 C#5:1 | C#5:.25 C#5:.25 E5:.5 C#5:.5 r:.5 C#5:.25 C#5:.25 E5:.25 C#5:.25 G#5:.25 E5:.75 | D#5:.25 D#5:.25 F#5:.25 D#5:.25 D#5:.25 F#5:.25 D#5:.25 r:.25 B4:.25 D#5:.25 D#5:.25 B4:.25 F#5:.5 D#5:.5 | B4:.25 B4:.25 D#5:.25 B4:.25 B4:.25 D#5:.5 r:.25 F#4:.25 B4:.25 D#5:.25 C#5:.25 B4:1"""
V4 = """r:.25 B4:.25 B4:.25 E5:.25 E5:.25 G#5:.5 r:.25 B4:.25 B4:.25 E5:.5 B4:.25 B4:.25 G#4:.5 | r:.5 B4:.25 B4:.25 E5:.25 B4:.25 B4:.25 E5:.25 r:.5 G#5:.5 B5:1 | r:.5 C#5:.25 C#5:.25 E5:.25 C#5:.25 E5:.5 r:.25 C#5:.25 E5:.25 C#5:.25 A5:1 | r:.5 A4:.25 C#5:.25 C#5:.25 E5:.25 C#5:.25 C#5:.25 A5:.5 E5:.5 r:1 |
 r:.25 C#5:.25 E5:.25 G#5:.25 E5:.25 C#5:.5 r:.25 C#5:.25 E5:.25 E5:.25 E5:.25 G#5:1 | r:.5 C#5:.25 E5:.25 G#5:.5 E5:.25 E5:.25 G#5:.5 E5:.5 B5:1 | D#5:.25 D#5:.25 F#5:.25 D#5:.25 D#5:.25 F#5:.5 r:.25 D#5:.25 D#5:.25 F#5:.25 D#5:.25 D#5:.25 B5:.75 | B4:.25 D#5:.25 F#5:.25 D#5:.25 F#5:.25 D#5:.25 B5:.5 D#5:.25 F#5:.25 B5:1.5"""
C1 = """E5:.5 E5:.25 C#5:.25 E5:.5 A5:.5 E5:.5 C#5:.5 E5:1 | E5:.5 E5:.25 B4:.25 E5:.5 G#5:.25 E5:.25 B5:.5 G#5:.5 r:1 | C#5:.25 E5:.25 E5:.25 G#5:.25 E5:.25 C#5:.5 r:.25 C#5:.25 E5:.25 E5:.25 G#5:.25 E5:.25 C#5:.75 | D#5:.5 D#5:.25 B4:.25 D#5:.5 F#5:.25 D#5:.25 B5:.5 F#5:.5 r:1 |
 A5:.5 E5:.5 A5:.5 E5:.5 A5:.5 C#5:.5 E5:.5 r:.5 | G#5:.25 G#5:.25 E5:1 r:.5 G#5:.25 E5:.25 B4:1 r:.5 | F#5:.5 F#5:.25 D#5:.25 F#5:.5 B5:.5 F#5:.5 D#5:.5 F#5:1 | r:.5 F#5:.5 D#5:.5 B4:.25 D#5:.25 F#5:.5 B4:1 r:.5"""
C2 = """A5:.5 A5:.25 E5:.25 A5:.5 C#6:.5 A5:.5 E5:.5 A5:1 | G#5:.5 G#5:.25 E5:.25 G#5:.5 B5:.25 G#5:.25 E5:.5 B5:.5 r:1 | E5:.25 G#5:.25 G#5:.25 B5:.25 G#5:.25 E5:.5 r:.25 E5:.25 G#5:.25 G#5:.25 B5:.25 C#6:.25 G#5:.75 | F#5:.5 F#5:.25 D#5:.25 F#5:.5 B5:.25 F#5:.25 B5:.5 D#5:.5 r:1 |
 C#6:.5 A5:.5 C#6:.5 A5:.5 C#6:.5 E5:.5 A5:.5 r:.5 | B5:.25 B5:.25 G#5:1 r:.5 B5:.25 G#5:.25 E5:1 r:.5 | B5:.5 B5:.25 F#5:.25 B5:.5 F#5:.5 B5:.5 D#5:.5 B5:1 | r:.5 B5:.5 F#5:.5 D#5:.25 F#5:.25 B5:.5 B5:1 r:.5"""
BR = "C#5:.5 B4:.25 C#5:.25 E5:1 r:2 | E5:.5 C#5:.25 E5:.25 G#4:1 r:2 | C#5:.5 A4:.25 C#5:.25 E5:1 r:2 | r:1 C#5:.5 C#5:.5 A4:1 r:1 | G#4:.5 B4:.25 B4:.25 E5:1 r:2 | B4:.5 G#4:.25 B4:.25 E4:1 r:2 | B4:.5 E5:.25 F#5:.25 A5:1 r:2 | r:1 F#5:.5 E5:.5 B4:1 r:1"
N = {"E": "E5 G#5 B5 E6 F#5", "A": "E5 A5 C#6 E6 B5", "C#m7": "C#5 E5 G#5 B5 F#5", "B": "D#5 F#5 B5 D#6 C#5", "B7sus4": "E5 F#5 A5 B5 C#5"}
def arp(chords, shapes, d=.5):
    """a machine going round: each bar reads the chord in its own order"""
    out = []
    for i, c in enumerate(chords.split(" | ")):
        n = N[c].split(); out.append(" ".join("r:%s" % d if k == "-" else f"{n[int(k)]}:{d}'" for k in shapes[i % len(shapes)]))
    return " | ".join(out)
SA = ["0-2-1-20", "0-21-120", "02-1-012", "0-1-2-31", "1-20-210", "012-1-20", "0-2-13-2", "3-2-1-02"]; SB = ["0120-120-210-120", "01-201-2013-2010", "2-102-10-21-0120", "0-120-1201-2-310", "12-012-01-20-121", "0201-210-1-20-12", "210-012-201-3-21", "0-31-20-1-210-12"]
s = Song("Everybody Carried That Fridge", 126, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Friends", 53, pan=.3, mix=-5), "pn": track("Hammered Piano", 0, pan=-.3, mix=-5), "g1": track("Dry Guitar", 27, pan=-.55, mix=-6), "sy": track("Round and Round", 81, pan=.35, mix=-13), "sb": track("Big Synth", 62, pan=.1, mix=-8),
    "ep": track("Little Keyboard", 4, pan=.5, mix=-8), "pd": track("Pad", 90, mix=-11), "bs": track("Bass", 33, mix=3), "dr": kit("Garage Kit", 1, gm=8)}, swing=.03, seed=2005, by="In the spirit of LCD Soundsystem")
B0 = "0:2:R! 2:2:R 6:2:R 8:2:R 10:2:O 14:2:5 || 0:2:R! 2:2:R 6:2:R 8:2:5 10:2:R 12:2:3 14:2:5 || 0:2:R! 2:2:R 6:2:R 8:2:R 10:2:5 14:2:O || 0:2:R! 2:2:R 6:2:5 8:2:3 10:2:R 14:2:A"
B1 = "0:2:R! 2:2:O 4:2:R 6:2:O 8:2:R 10:2:O 12:2:5 14:2:O || 0:2:R! 2:2:O 4:2:R 6:2:5 8:2:R 10:2:O 12:2:3 14:2:5 || 0:2:R! 2:2:O 4:2:R 6:2:O 8:2:5 10:2:O 12:2:R 14:2:O || 0:2:R! 2:2:O 4:2:5 6:2:O 8:2:R 10:2:5 12:2:3 14:2:A"
G1, G2 = [("g1", "m.m.m.m.m.m.m.mm" "m.m.m.mmm.m.m.m.")], [("g1", "D.DuD.DuD.DuD.uu" "D.DuD.uuD.DuDuDu")]; P1, P2 = [("pn", "x.x.x.xxx.x.x.x." "x.x.x.x.x.xxx.x.", 3, 59, 76)], [("pn", "x.xxx.xxx.xxx.xx" "x.xxx.xxx.x.xxxx", 4, 59, 80, 1)]
s.sec("One of us", VC, drums=D0, fill=STOP, bass=B0, lead=("ep", arp(VC, SA), 0, 60, False), vel=.8)
s.sec("Verse 1", VC, drums=D1, bass=B0, lead=[("ep", arp(VC, SA[3:] + SA[:3]), 0, 54, False), ("ld", V1)], vel=.85, words="""It was ninety-nine and it weighed a ton
It was brown and it came with the flat
There were six of us, we were twenty-one
And we got it up the stairs like that
Someone's dad had a van, someone had rope
Someone stood there and said, left
And it got stuck on the second floor
And we opened it, and had what was left""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B0, strum=G1, lead=[("sy", arp(VC, SB, .25), 0, 56, False), ("ld", V2)], vel=.89, words="""Then it moved across the river
Then it moved back, because of the rent
And a couple got married and it held the cake
And the one on the bottom, he went
And we carried it up to a fourth floor walk-up
For a girl that I knew for a week
And there's five of us now and we're thirty-one
And somebody's knee starts to speak""")
HOOK = "Everybody carried that fridge\nEverybody had a corner\nYou take the heavy end, I'll take the heavy end\nEverybody had a corner\nTurn it, turn it, turn it, stop\nPut it down, put it down\nEverybody carried that fridge\nAll the way across town"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B1, strum=G2, comp=P1, lead=("ld", C1), harm=("bv", 84), vel=1.0, crash=True, words=HOOK)
s.sec("Round and round", VC, drums=D2, fill=STOP, bass=B1, strum=G1, comp=P1, lead=[("sy", arp(VC, SB[4:] + SB[:4], .25), 0, 72, False), ("sb", "B4:3 G#4:1 | B4:4 | C#5:3 E5:1 | A4:4 | E5:3 C#5:1 | G#4:4 | B4:2 D#5:2 | F#5:3 r:1", 0, 66)], vel=.98)
s.sec("Verse 3", VC, drums=D1, fill=STOP, bass=B0, strum=G1, lead=[("ep", arp(VC, SA[5:] + SA[:5]), 0, 58, False), ("ld", V3)], hold=[("pd", 3, 56, 73, 52)], vel=.88, words="""Now there's an app and it sends you two men
And they come with blankets, they come with a strap
It's eleven minutes, and then
He takes a picture for the app
One of them said, nice fridge, where'd you get it?
And I started with the van and the stairs
And he looked at his phone, so I said, hey, forget it
And I went round after them, straightening the chairs""")
s.sec("Chorus 2", CC, drums=D2, fill=STOP, bass=B1, strum=G2, comp=P1, lead=[("sb", "r:3 A4:.5' C#5:.5' | r:4 | r:3 C#5:.5' E5:.5' | r:4 | A4:1' A4:1' A4:1' r:1 | r:4 | r:3 B4:.5' D#5:.5' | r:3 F#5:.5' D#5:.5'", 0, 78, False), ("ld", C2)], harm=("bv", 88), vel=1.03, crash=True, words=HOOK)
s.sec("Who had what", BC, drums=DOWN, lead=[("ep", "r:4 | r:2.5 G#5:.5' E5:.5' B5:.5' | r:4 | r:3 E5:.5' A5:.5' | r:4 | r:2.5 B5:.5' G#5:.5' E5:.5' | r:4 | r:3 A5:.5' B5:.5'", 0, 54, False), ("ld", BR)], hold=[("pd", 4, 52, 73, 66)], vel=.74, words="""Dan had the front
Kim had the back
Raj had the door
With his foot
Jo had the map
Lou had the snacks
Al had the van
In reverse""")
s.sec("Build", VC, drums=BUILD, bass="0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:R 14:2:R || 0:2:R 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:A", strum=G1, lead=[("sy", arp(VC, SB[2:] + SB[:2], .25), 0, 62, False), ("ld", V4)], hold=[("pd", 4, 54, 75, 66)], vel=.94, words="""So I called up Dan, he's a dad, he's in bed
He said, what do you mean, both ends?
I said, bring your back and bring your kid
I said, it's going to yours, then
It's too big for here and you've got the wall
He said, how would we get it down?
And there's four of us there by a quarter to ten
And we're carrying it back across town""")
s.sec("Chorus 3", CC, drums=D3, fill=FILL, bass=B1, strum=G2, comp=P2, lead=[("sy", arp(CC, SB[1:] + SB[:1], .25), 0, 58, False), ("ld", C1)], harm=("bv", 94), hold=[("pd", 4, 54, 75, 60)], vel=1.07, crash=True, words=HOOK)
s.sec("Chorus 4", CC, drums=D3, fill=FILL, bass=B1, strum=G2, comp=P2, lead=[("sb", "E5:3 C#5:1 | B4:4 | C#5:3 E5:1 | D#5:4 | E5:2 A5:2 | G#5:4 | F#5:2 B5:2 | D#5:3 r:1", 0, 80, False), ("ld", C2)], harm=("bv", 98), hold=[("pd", 4, 54, 77, 66)], vel=1.1, crash=True, words="""Everybody carried that fridge
Everybody had a corner
You take the heavy end, I'll take the heavy end
Someone's kid had a corner
Turn it, turn it, turn it, stop
Put it down, put it down
Everybody carried that fridge
All the way across town""")
s.sec("Plug it in", VC, drums=D0, fill=STOP, bass=B0, lead=[("ep", arp(VC, SA[2:] + SA[:2]), 0, 58, False), ("bv", "r:2 E5:2 | r:2 B4:2 | r:2 C#5:2 | r:2 E5:2 | r:2 G#5:2 | r:2 E5:2 | r:2 D#5:2 | B4:4", 0, 60)], vel=.8, words="(spoken) It doesn't fit\nIt fits. Turn it\nIt doesn't fit\nPlug it in")
s.end("E", ("pn", "ep"), 5)
s.own_drums = True; s.drums_over = 1; s.space = .5; s.ride = {"Who had what": -1, "Chorus 4": 1}
s.feel = "rock"; s.tag = "singing, half talking, wry, building, dance punk"; s.wet = .08
