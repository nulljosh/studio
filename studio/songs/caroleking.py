from band import Song, track, kit
# One yellow chair, found in the rain, that doesn't match the others. A piano that does most of the talking, a warm small band, friends on the last chorus.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x......xx.......", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x......xx.x....." "x..x...xx.......", "S": "....X.......X..g" "....X..g....X...", "H": "x.x.x.x.x.x.x.x.", "T": "............x..."}
D3 = {"K": "x..x...xx.x....." "x......xx.x...x.", "S": "....X..g....X..g" "....X..g.g..X.x.", "R": "x.x.x.x.x.x.x.x.", "T": "..x...x...x...x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.......x.......", "S": "....X..g..x.x.xX", "2": "........x.......", "H": "x.x.x.x."}
VC, V2C = "Eb | Gm7 | Ab | Ab/Bb | Cm7 | Fm7 | Ab | Bb7sus4", "Eb | Gm7 | Ab | Bb | Cm7 | F7 | Ab | Bb7sus4"
CC, BC = "Ab | Bb | Gm7 | Cm7 | Fm7 | Ab/Bb | Eb | Eb7", "Cm | Gm7 | Ab | Eb/G | Cm | F7 | Ab | Bb7"
V1 = Q("G4 Bb4 Bb4 G4 Bb4 Eb5 Bb4 G4 | F4 Bb4 D5 Bb4 D5 Bb4:1.5 | Ab4 C5 C5 Bb4:.25 C5:.25 Eb5 C5 Ab4 C5 | Eb5:2 r:2 | G4 C5 C5 Bb4 C5 Eb5 C5 D5 | Eb5:1 C5 Bb4 Ab4:1 r:1 | Eb4 Ab4 C5 Bb4 C5 Eb5 C5:.25 Bb4:.25 Ab4 | Bb4:2 r:2")
V2 = Q("Bb4 Eb5 Eb5 D5:.25 Eb5:.25 G5 Eb5 Bb4 Bb4 | D5:1 Bb4 C5 D5:1 r:1 | C5 Eb5 Eb5 C5 Ab4:1 C5 Eb5 | D5:2 r:2 | C5 Eb5 Eb5 G5 Eb5:1 C5 Eb5 | F5 Eb5 Eb5 C5 A4:1 r:1 | Ab4 C5 C5 Eb5 C5:1 Eb5 C5 | Bb4:2 r:2")
V3 = Q("Eb5 Bb4 Bb4 C5 Eb5 G5 Eb5 C5 | Bb4 D5 F5 D5 Bb4 D5:1.5 | C5 Eb5 Eb5 C5 Ab4 Bb4:.25 C5:.25 Eb5 C5 | Ab4:2 r:2 | C5 Eb5 G5 Eb5 C5 D5 Eb5 C5 | Bb4 Ab4 C5 Eb5 F5:1 r:1 | Ab4 Ab4 C5 C5 Eb5 C5:.25 Bb4:.25 Ab4 C5:.25 Ab4:.25 | Bb4:2 r:2")
V4 = Q("Eb4 G4 Bb4 G4 Bb4 Eb5 Eb5:.25 C5:.25 Bb4 | D5:1 D5 C5 Bb4:1 r:1 | Ab4 Ab4 C5 Bb4 Ab4 C5 Eb5 C5 | Eb5:2 r:2 | G4 C5 C5 Eb5 G5 Eb5 C5 Eb5 | F5 F5 Eb5 C5 Ab4:1 r:1 | Ab4 C5 Eb5 C5:.25 Bb4:.25 Ab4 C5 Ab4 C5 | Bb4:2 r:2")
C1 = Q("Eb5 Eb5 C5 Eb5 Ab5:1 Eb5 C5 | D5:2.5 r:1.5 | r D5 D5 F5:1 D5 Bb4 D5 | C5:2.5 r:1.5 | r C5 C5 Eb5:1 C5 Ab4 C5 | Eb5:2.5 r:1.5 | r G4 Bb4 Eb5:1 Eb5 Bb4 D5 | Eb5:2.5 r:1.5")
C2 = Q("Ab5 Ab5 Eb5 Ab5 C6:1 Ab5 Eb5 | F5:2.5 r:1.5 | r G5 F5 Bb5:1 F5 D5 F5 | Eb5:2.5 r:1.5 | r F5 Ab5 C6:1 Ab5 F5 Ab5 | C6:2.5 r:1.5 | r Bb5 G5 Bb5:1 G5 Eb5 F5 | G5:2.5 r:1.5")
C3 = Q("C5 Eb5 Ab5 Ab5 Eb5:1 C5 Eb5 | F5:2.5 r:1.5 | r D5 F5 G5:1 F5 D5 Bb4 | G4:2.5 r:1.5 | r Ab4 C5 F5:1 Eb5 C5 Eb5 | C5:2.5 r:1.5 | r Eb5 Eb5 G5:1 F5 Eb5 Bb4 | Db5:2.5 r:1.5")
C4 = Q("Ab5 C6 C6 Ab5 Eb5:1 Ab5 C6 | Bb5:2.5 r:1.5 | r Bb5 D6 Bb5:1 F5 G5 Bb5 | G5:2.5 r:1.5 | r C6 C6 Ab5:1 F5 Ab5 C6 | Ab5:2.5 r:1.5 | r G5 Bb5 Eb5:1 G5 Bb5 F5 | Eb5:3 r:1")
BR = Q("r G4 C5 Eb5:1 D5 C5:1 | r Bb4 D5 F5 D5 Bb4:1 r | Eb5 Eb5 C5 Ab4 C5:1 Eb5 C5 | Bb4:2 r:2 | r G4 C5 Eb5 G5:1 Eb5:1 | F5:1 C5:1 r:2 | C5 Eb5 Ab5 Ab5 Eb5:1 C5 Eb5 | D5:2.5 r:1.5")
SX = """r:.5 Bb4:.5 Eb5:.5 G5:.5 Bb5:1.5 G5:.5 | F5:1 D5:.5 Bb4:.5 F5:1 r:1 | Eb5:.5 Ab5:.5 C6:1 Bb5:.5 Ab5:.5 Eb5:1 | F5:1.5 D5:.5 Bb4:1 r:1 | C5:.5 Eb5:.5 G5:.5 Bb5:.5 G5:1 Eb5:1 | A5:1 G5:.5 F5:.5 Eb5:1 C5:1 | r:.5 Ab5:.5 C6:.5 Eb6:.5 C6:1 Ab5:1 | F5:1 Eb5:.5 F5:.5 Bb4:2"""
IN = "G5:.5 Bb5:.5 Eb5:1 G5:.5 F5:.5 Eb5:1 | D5:.5 F5:.5 Bb4:1 D5:1 F5:1 | C5:.5 Eb5:.5 Ab5:1.5 G5:.5 Eb5:1 | F5:1 Eb5:1 C5:1 Bb4:1"
AN = "r:4 | r:2.5 F5:.5 D5:.5 Bb4:.5 | r:4 | r:2.5 C5:.5 Eb5:.5 Ab5:.5 | r:4 | r:3 C5:.5 Eb5:.5 | r:4 | r:2.5 F5:.5 Eb5:.5 C5:.5"
s = Song("The Chair That Doesn't Match", 90, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Friends", 53, pan=.3, mix=-5), "pn": track("Piano", 0, pan=-.15, mix=0), "ep": track("Electric Piano", 4, pan=.35, mix=-8), "ac": track("Acoustic Guitar", 25, pan=.4, mix=-6), "el": track("Lead Clean Guitar", 27, pan=.35, mix=-7),
    "sx": track("Saxophone", 65, pan=.1, mix=-2), "st": track("Strings", 48, pan=-.2, mix=-10), "bs": track("Bass", 33, mix=2), "dr": kit("Motown Revisited Kit", 0, gm=8)}, swing=.08, seed=1970 + 1, by="In the spirit of Carole King")
P1 = [("pn", "x..x..x.x..x..x." "x..x..x.x.x...x.", 3, 57, 74, 1)]; P2 = [("pn", "x..xx.x.x..xx.x." "x..xx.x.x.x.x.x.", 4, 57, 77, 1)]; P0 = [("pn", "x.......x.....x.", 3, 55, 74, 1)]; AC = [("ac", "D..uD.u.D..uD.uu")]
B1 = "0:6:R 7:1:R 8:5:R 14:2:A || 0:6:R 7:1:5 8:4:5 12:2:3 14:2:A"; B2 = "0:3:R 3:3:R 7:1:5 8:3:O 12:2:5 14:2:A || 0:4:R 4:2:3 7:1:5 8:4:R 12:2:O 14:2:5 || 0:3:R 3:3:5 7:1:R 8:3:R 11:3:3 14:2:A"
HOOK = """Pull up the chair that doesn't match
Put your feet up on the rung
We don't have to say a thing
Till the radio is done"""
s.sec("Piano", "Eb | Gm7 | Ab | Ab/Bb", comp=P0, lead=("pn", IN, 0, 78, False), vel=.84)
s.sec("Verse 1", VC, comp=P1, lead=("ld", V1), vel=.84, words="""I found it on the corner with a sign that said it's free
It's yellow and the others are all brown
I carried it six blocks on my head in the rain
So there'd be a place for you to sit down""")
s.sec("Verse 2", V2C, comp=P1, drums=D1, bass=B1, lead=("ld", V2), vel=.88, words="""You came by with a suitcase and a plant in a pot
You said, it's only for a night
I said, the soup is on, the heat's a little loud
And the yellow one's yours, that's right""")
s.sec("Chorus 1", CC, comp=P2, strum=AC, drums=D2, fill=FILL, bass=B2, lead=("ld", C1), harm=("bv", 80), vel=1.0, words=HOOK)
s.sec("Verse 3", VC, comp=P1, drums=D1, bass=B1, hold=[("ep", 3, 58, 74, 48)], lead=[("el", AN, 0, 60, False), ("ld", V3)], vel=.89, words="""You sat there through the winter and you sat there through the spring
You picked the yellow paint off with your thumb
You laughed at something stupid on a Tuesday in May
And you asked was there a cookie or a crumb""")
s.sec("Chorus 2", CC, comp=P2, strum=AC, drums=D3, fill=FILL, bass=B2, hold=[("st", 3, 58, 77, 66)], lead=("ld", C2), harm=("bv", 86), vel=1.03, words=HOOK)
s.sec("Saxophone", V2C, comp=P2, strum=AC, drums=D3, fill=FILL, bass=B2, hold=[("ep", 3, 58, 75, 54)], lead=("sx", SX, 0, 92, False), vel=1.0)
s.sec("Bridge", BC, comp=P0, bass="0:8:R 8:7:5", drums={"K": "x...............", "X": "....x.......x...", "H": "x...x...x...x..."}, fill=FILL, hold=[("st", 4, 55, 75, 62)], lead=("ld", BR), vel=.87, words="""Now there's mail on it, there's mittens on it
When company comes, they can choose
If they go for the yellow
I say, don't sit there, that one's used""")
s.sec("Verse 4", VC, comp=P0, lead=("ld", V4), vel=.78, words="""So Saturday I put it in the back of the car
With the legs sticking out in the wind
You've got your own apartment now, you've got your own door
And I knocked with a chair leg, and went in""")
s.sec("Chorus 3", CC, comp=P1, drums=D2, fill=FILL, bass=B1, hold=[("st", 3, 56, 75, 54)], lead=("ld", C3), harm=("bv", 76), vel=.97, words="""I brought the chair that doesn't match
To a kitchen that had none
We took turns at sitting down
Till the pizza came at one""")
s.sec("Chorus 4", CC, comp=P2, strum=AC, drums=D3, fill=FILL, bass=B2, hold=[("st", 4, 58, 80, 74), ("ep", 3, 58, 76, 52)], lead=[("sx", "r:4 | r:2.5 F5:.5 D5:.5 Bb4:.5 | r:4 | r:2.5 Eb5:.5 G5:.5 C5:.5 | r:4 | r:2.5 Eb5:.5 C5:.5 Ab5:.5 | r:4 | r:3 G5:.5 Bb5:.5", 0, 72, False), ("ld", C4)], harm=("bv", 92), vel=1.07, crash=True, words=HOOK)
s.sec("Piano again", "Ab | Ab/Bb | Eb | Eb", comp=P0, bass="0:15:R", lead=("pn", "C5:.5 Eb5:.5 Ab5:1.5 G5:.5 Eb5:1 | F5:1 Eb5:1 C5:2 | Bb4:.5 Eb5:.5 G5:1 Bb5:1 G5:1 | Eb5:4", 0, 72, False), vel=.76)
s.end("Eb", ("pn",), 6)
s.own_drums = True; s.drums_over = -1; s.space = .7; s.ride = {"Verse 4": -1, "Chorus 4": 1}
s.feel = "soul"; s.tag = "singing, warm, a little rough at the edges, friendly"; s.wet = .1
