from band import Song, track, kit
# The judge never mentioned the dog. A nylon guitar that wanders ahead of the band, brushes, an upright bass, and a singer who is never in a hurry.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x.......", "X": "....x.......x...", "H": "x..ox..ox..ox..o"}
D2 = {"K": "x.......x..x...." "x..x....x.......", "S": "....x.......x..g" "....x..g....x...", "H": "x..ox..ox..ox..o", "P": "....x.......x..."}
D3 = {"K": "x..x....x..x...." "x.....x.x..x....", "S": "....X.......X..g" "....X..g..g.X...", "R": "x..xx..xx..xx..x", "P": "....x.......x..."}
FILL = {"K": "x.......x.......", "S": "....x..g..x.xxxX", "2": "........x......."}
VC, V2C = "D | D7 | G | D | A7 | A7 | D | A7", "D | F#m | Gmaj7 | D | G | E7 | D A7 | D"
CC, CL, BC = "G | D | A7 | D | G | D/F# | E7 | A7", "G | D | A7 | D | G | D/F# | E7 A7 | D", "G | G | D | B7 | Em7 | A7 | D | D7"
V1 = Q("r F#5 D5 D5 F#5:1 D5 A4 | C5:1 D5 F#5 A4:1 r:1 | r B4 D5 B4 G4:1 B4 D5 | A4:2 r:2 | E4 A4 C#5 E5 C#5:1 A4 B4 | C#5:1 C#5 B4 A4:1 r:1 | F#4 A4 D5 D5 A4 D5 F#5 D5 | E5:2 r:2")
V2 = Q("A4 D5 D5 E5 F#5:1 D5 A4 | C#5:1 C#5 B4 A4:1 F#4 r | B4 D5 D5 C#5 B4:1 D5 E5 | F#5:2 r:2 | D5 B4 B4 D5 G5:1 D5 B4 | B4:1 D5 E5 G#4:1 r:1 | A4 D5 F#5 D5 C#5:1 E5 C#5 | D5:2 r:2")
V3 = Q("D5 F#5 F#5 D5 A4:1 A4 D5 | C#5:1 E5 C#5 A4:1 r:1 | D5 F#5 D5 B4 G4:1 B4 D5 | A4:2 r:2 | B4 D5 D5 B4 G4:1 B4 D5 | E5:1 D5 B4 G#4:1 r:1 | F#4 A4 D5 D5 E5 C#5 A4 C#5 | D5:2 r:2")
V4 = Q("A4 D5 D5 A4 F#4:1 A4 D5 | F#5:1 D5 C5 A4:1 r:1 | B4 D5 D5 B4 G4:1 G4 B4 | D5:2 r:2 | C#5 E5 E5 C#5 A4:1 C#5 E5 | G5:1 E5 C#5 A4:1 r:1 | F#4 A4 D5 D5 F#5 D5 D5 C#5 | A4:2 r:2")
C1 = Q("r B4 D5:1.5 G5 D5 B4 | F#5:2.5 r:1.5 | C#5 E5 G5:1 E5 E5 C#5 E5 | D5:2.5 r:1.5 | D5 G5 G5 D5 B4:1 D5 E5 | F#5:1 D5 B4 A4:1 r:1 | B4 B4 E5 E5 D5 G#4 B4 D5 | C#5:2.5 r:1.5")
C2 = Q("r D5 G5:1.5 B5 G5 D5 | A5:2.5 r:1.5 | E5 G5 A5:1 G5 E5 C#5 A4 | F#5:2.5 r:1.5 | G5 B5 B5 A5 G5:1 D5 G5 | A5:1 F#5 E5 D5:1 r:1 | D5 D5 G#5 B5 G#5 E5 D5 B4 | E5:2.5 r:1.5")
C3 = Q("r G4 B4:1.5 D5 B4 D5 | D5:2.5 r:1.5 | A4 C#5 C#5:1 E5 G5 E5 C#5 | F#5:2.5 r:1.5 | B4 D5 D5 B4 G5:1 D5 B4 | A4:1 D5 F#5 A5:1 r:1 | E5 E5 G#5 E5 C#5 A4 C#5 E5 | D5:3 r:1")
BR = Q("B4 D5 G5:1 D5 B4 D5 G5 | D5:2 r:2 | r A4 D5:1.5 F#5 D5:1 | B4:2 r:2 | B4 D5 E5 G5 E5:1 D5 B4 | C#5:1 C#5 B4 A4:1 r:1 | A4 A4 D5 D5 F#5 A5 F#5 D5 | C5:2.5 r:1.5")
IN = "r:.5 D5:.25 E5:.25 F#5:.5 A5:.5 F#5:1 D5:1 | r:.5 F#5:.25 E5:.25 D5:.5 C5:.5 A4:2 | r:.5 B4:.5 D5:.5 G5:.5 B5:1.5 A5:.5 | A5:.5 G5:.25 F#5:.25 E5:.5 C#5:.5 A4:1 r:1"
GT = """r:.5 F#5:.5 A5:.5 D6:.5 C#6:.5 A5:.5 F#5:1 | r:1 E5:.25 F#5:.25 E5:.5 C#5:.5 A4:.5 F#4:1 | r:.5 B4:.25 C#5:.25 D5:.5 F#5:.5 B5:1.5 A5:.5 | A5:.5 F#5:.5 D5:.5 F#5:.5 A4:1 r:1 |
 r:.5 B4:.5 D5:.5 G5:.5 B5:.25 A5:.25 G5:.5 D5:1 | r:.5 B4:.5 D5:.5 E5:.5 G#5:1 B5:1 | A5:.5 F#5:.25 A5:.25 D5:1 C#5:.5 E5:.5 G5:.5 E5:.5 | F#5:.5 D5:.5 A4:1 D5:2"""
FD = """F#5:2 E5:1 D5:1 | F#5:1.5 E5:.5 C#5:2 | D5:1 F#5:1 B5:2 | A5:1.5 F#5:.5 D5:2"""
AN = "r:4 | r:3 D5:.25 E5:.25 F#5:.5 | r:4 | r:2.5 F#5:.25 G5:.25 A5:.5 D5:.5 | r:4 | r:3 E5:.25 G5:.25 E5:.5 | r:4 | r:2.5 A5:.25 G5:.25 E5:.5 C#5:.5"
AN2 = "r:4 | r:3 A4:.25 C#5:.25 E5:.5 | r:4 | r:2.5 A5:.5 F#5:.25 D5:.25 A4:.5 | r:4 | r:3 G#5:.25 E5:.25 D5:.5 | r:4 | r:2.5 D5:.25 F#5:.25 A5:.5 F#5:.5"
FA = "D5:4 | A4:4 | E5:4 | D5:3 F#5:1 | G5:4 | A5:2 F#5:2 | G#5:4 | E5:4"
s = Song("The Dog Won't Take a Side", 82, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-6), "ny": track("Nylon Guitar", 24, pan=.15, mix=0), "ac": track("Rhythm Guitar", 25, pan=-.35, mix=-4), "vi": track("Fiddle", 40, pan=.4, mix=-6),
    "pn": track("Piano", 0, pan=-.3, mix=-5), "or": track("Organ", 16, pan=.25, mix=-12), "bs": track("Upright Bass", 32, mix=2), "dr": kit("Roots Kit", -4, gm=32)}, swing=.16, seed=1975, by="In the spirit of Willie Nelson")
A1 = [("ac", "p...d...p...d.u." "p...d...p..ud.u.")]; A2 = [("ac", "D..ud.u.D..ud.uu")]; P1 = [("pn", "....x.......x...", 3, 57, 74)]; P2 = [("pn", "x...x..xx...x.x.", 3, 57, 76, 1)]
B1 = "0:7:R 8:7:5 || 0:6:R 6:2:5 8:4:R 12:4:A"; B2 = "0:4:R 4:4:3 8:4:5 12:4:A || 0:7:R 8:4:3 12:4:5 || 0:4:R 4:4:5 8:4:6 12:4:5"
HOOK = """The dog won't take a side
I've asked him and he's thought it through
He looks up at me with his head to the left
And I reckon he does it to you"""
s.sec("Guitar, by itself", "D | D7 | G | A7", lead=("ny", IN, 0, 84, False), strum=[("ac", "D...............")], vel=.84)
s.sec("Verse 1", VC, strum=A1, bass=B1, lead=[("ny", AN, 0, 60, False), ("ld", V1)], vel=.83, words="""You got the house and the good china plates
I got the truck and the phone
The judge never mentioned the dog in the yard
So the dog's had to judge on his own""")
s.sec("Verse 2", V2C, strum=A1, bass=B1, drums=D1, comp=P1, lead=[("ny", AN2, 0, 62, False), ("ld", V2)], vel=.87, words="""He sleeps in my kitchen on Monday through Wednesday
He walks himself over to you
He's wearing a track in the Hendersons' lawn
The mailman is using it too""")
s.sec("Chorus 1", CC, strum=A2, bass=B2, drums=D2, fill=FILL, comp=P2, lead=("ld", C1), harm=("bv", 74), vel=.98, words=HOOK)
s.sec("Verse 3", V2C, strum=A1, bass=B1, drums=D1, lead=[("vi", "r:4 | r:2 C#5:1 E5:1 | r:4 | r:2 A5:1 F#5:1 | r:4 | r:2 B4:1 D5:1 | r:4 | r:2 F#5:1 A5:1", 0, 58, False), ("ld", V3)], comp=P1, vel=.88, words="""I bought him a steak and a bed with his name
You bought him a blue rubber ball
He carried the ball over here in his mouth
And he dragged the whole bed down your hall""")
s.sec("Chorus 2", CC, strum=A2, bass=B2, drums=D3, fill=FILL, comp=P2, hold=[("or", 3, 57, 74, 54)], lead=[("vi", FA, 0, 60, False), ("ld", C2)], harm=("bv", 80), vel=1.02, words=HOOK)
s.sec("Guitar", V2C, strum=A2, bass=B2, drums=D2, fill=FILL, comp=P1, hold=[("or", 3, 57, 74, 48)], lead=("ny", GT, 0, 98, False), vel=.98)
s.sec("Bridge", BC, strum=[("ac", "D.......d.......")], bass="0:15:R", comp=[("pn", "x.......x.......", 3, 57, 74, 1)], hold=[("vi", 1, 62, 76, 52)], lead=("ld", BR), vel=.84, words="""Now he's gone grey around the chin
He takes that hill slow
There's a spot halfway, by the Hendersons' gate
Where he stops, and he don't want to go""")
s.sec("Verse 4", VC, strum=[("ac", "p.......d.......")], lead=[("ny", "r:4 | r:3 C5:.5 D5:.5 | r:4 | r:2.5 F#5:.5 A5:1 | r:4 | r:3 C#5:.5 E5:.5 | r:4 | r:2.5 G5:.25 E5:.25 C#5:1", 0, 58, False), ("ld", V4)], vel=.78, words="""On Sunday I walked him as far as the gate
You'd come with a bowl in your hand
He lay himself down in between us to sleep
And we sat in the road, as he'd planned""")
s.sec("Chorus 3", CL, strum=A2, bass=B2, drums=D2, fill=FILL, comp=P2, hold=[("or", 3, 57, 74, 52)], lead=[("vi", FA.replace("G#5:4 | E5:4", "G#5:2 E5:2 | F#5:4"), 0, 60, False), ("ld", C3)], harm=("bv", 80), vel=1.0, words="""The dog won't take a side
It's dark, and he's snoring clean through
He's got his old head on the toe of my boot
And his tail's keeping time on your shoe""")
s.sec("Fiddle and guitar", "D | F#m | Gmaj7 | D | G | E7 | D A7 | D", strum=A1, bass=B1, drums=D1, lead=[("vi", FD + " | r:4 | r:4 | r:4 | F#5:4", 0, 74, False), ("ny", "r:4 | r:4 | r:4 | r:4 | r:.5 D5:.5 G5:.5 B5:.5 D6:1 B5:1 | r:.5 G#5:.5 E5:.5 D5:.5 B4:2 | A4:.5 D5:.5 F#5:1 E5:.5 C#5:.5 A4:1 | D5:4", 0, 78, False)], vel=.84)
s.end("D", ("ac", "ny"), 6)
s.own_drums = True; s.drums_over = -4; s.space = .7; s.ride = {"Verse 4": -1, "Chorus 2": 1}
s.feel = "soul"; s.tag = "singing, behind the beat, dry, plain, Texas"; s.wet = .1
