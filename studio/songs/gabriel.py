from band import Song, track, kit
# When something happens in the family, somebody has to go down and tell the bees. No cymbals until the last chorus, all drums and shaker, a low hum under everything, and a flute where a guitar would be.
D0 = {"3": "x.....x...x....." "x.....x...x..x..", "s": "x.xxx.xxx.xxx.xx"}
D1 = {"3": "x.....x...x....." "x..x......x..x..", "2": "....x.......x..." "....x..x....x...", "s": "x.xxx.xxx.xxx.xx", "K": "x.........x....."}
D2 = {"K": "x.....x...x....." "x.....x.x.x....." "x.....x...x....." "x..x..x...x..x..", "S": "....X.......X..." "....X..g....X..g", "2": "......x.......x." "...x......x....." "......x.......x." "..x...x...x.....", "3": "..........x....." "..............xx", "s": "x.xxx.xxx.xxx.xx", "L": "............x..."}
D3 = {**D2, "C": "x..............." "................" "................" "................", "T": "x.x.x.x.x.x.x.x.", "1": "................" "..............x." "................" "........x.x.x..."}
DOWN = {"3": "x..............." "x.........x.....", "X": "............o..."}
FILL = {"K": "x.......x.......", "1": "....x.x.........", "2": "x.x.....x.xx....", "3": "..........x.XXXX", "S": "............X.X."}
VC, CC, IC = "Dm | Dm | Bb | F | Gm7 | Dm | Bb | C", "F | C | Bb | Dm7 | F | C | Gm7 | Bb", "Dm | Bb | F | C | Dm | Bb | Gm7 | C"
V1 = """r:.5 D4:.5 F4:1 F4:.5 D4:.5 F4:.5 G4:.5 | A4:.5 F4:1.5 r:2 | r:.5 F4:.5 Bb4:1 F4:.5 G4:.5 F4:1 | A4:2 r:2 | r:.5 G4:.5 Bb4:.5 Bb4:.5 D5:.5 Bb4:.5 G4:1 | F4:.5 A4:1.5 r:2 | r:.5 F4:.5 D5:1 Bb4:.5 C5:.5 D5:1 | C5:2 r:2"""
V2 = """r:.5 A4:.5 D5:1 A4:.5 G4:.5 F4:1 | A4:.5 D4:1.5 r:2 | r:.5 D4:.5 F4:1 F4:.5 D4:.5 Bb4:1 | C5:2 r:2 | r:.5 D5:.5 D5:.5 C5:.5 Bb4:.5 C5:.5 D5:1 | A4:.5 F4:1.5 r:2 | r:.5 D4:.5 F4:1 Bb4:.5 A4:.5 F4:1 | G4:2 r:2"""
V3 = """r:.5 D5:.5 D5:1 C5:.5 A4:.5 F4:.5 G4:.5 | A4:.5 A4:1.5 r:2 | r:.5 Bb4:.5 D5:1 D5:.5 C5:.5 Bb4:1 | A4:2 r:2 | r:.5 G4:.5 D5:1 r:.5 F4:.5 G4:.5 A4:.5 | F4:.5 D4:.5?""".replace(" D4:.5?", " A4:1.5 r:2") + """ | r:.5 F4:.5 F4:1 D5:.5 C5:.5 Bb4:1 | E5:2 r:2"""
V4 = """r:.5 D4:.5 A4:1 A4:.5 G4:.5 F4:.5 G4:.5 | A4:.5 D5:1.5 r:2 | r:.5 F4:.5 D5:1 Bb4:.5 A4:.5 F4:1 | C5:2 r:2 | r:.5 D4:.5 G4:.5 A4:.5 Bb4:1 A4:.5 G4:.5 | A4:.5 F4:1.5 r:2 | r:.5 D4:.5 Bb4:1 F4:.5 G4:.5 Bb4:1 | G4:3 r:1"""
H = "C5:.5 C5:.5 A4:1 F5:1 C5:1 | E5:3 r:1 | D5:1 F5:1 D5:1 Bb4:.5 C5:.5 | A4:3 r:1"
C1 = H + " | A4:1 C5:.5 C5:.5 F5:1 A5:1 | G5:3 r:1 | r:1 D5:1 Bb4:.5 C5:.5 D5:1 | F5:3 r:1"
C2 = H + " | C5:1 F5:.5 F5:.5 A5:1 C6:1 | G5:3 r:1 | r:1 F5:1 D5:.5 C5:.5 Bb4:1 | D5:3 r:1"
C3 = "F5:.5 F5:.5 C5:1 A5:1 F5:1 | G5:3 r:1 | F5:1 D5:1 F5:1 Bb5:.5 A5:.5 | F5:3 r:1 | C6:1 A5:.5 A5:.5 F5:1 A5:1 | G5:3 r:1 | Bb5:1 G5:1 F5:.5 E5:.5 D5:1 | F5:3 r:1"
FL = """D5:1.5 E5:.25 F5:.25 A5:1 G5:.5 F5:.5 | D5:.5 F5:.5 Bb4:1 r:1 F5:1 | A5:1.5 G5:.25 F5:.25 C5:1 F5:1 | G5:.5 E5:.5 C5:1 r:1 G5:.5 A5:.5 | A5:.75 C6:.25 D6:1.5 C6:.5 A5:1 | Bb5:.5 A5:.5 F5:1 D5:1 r:1 | G5:.5 A5:.5 Bb5:.5 D6:.5 F5:1 D5:1 | E5:1.5 F5:.25 G5:.25 C5:1 r:1"""
FI = "A5:1.5 G5:.25 F5:.25 D5:2 | r:4 | F5:1 D5:.5 F5:.5 Bb4:2 | r:4 | r:1 A5:.5 C6:.5 A5:2 | r:4 | D5:.5 F5:.5 G5:.5 Bb5:.5 D5:2 | r:4"
AN = "r:4 | r:2 D5:.25 F5:.25 A5:.5 D5:1 | r:4 | r:2 C5:.25 F5:.25 A5:.5 C5:1 | r:4 | r:2 F5:.25 A5:.25 D6:.5 A5:1 | r:4 | r:2 G5:.25 E5:.25 G5:.5 C5:1"
AN2 = "r:4 | r:2.5 A5:.5 F5:.5 D5:.5 | r:4 | r:2.5 C6:.5 A5:.5 F5:.5 | r:4 | r:2.5 D6:.5 A5:.5 F5:.5 | r:4 | r:2.5 C6:.5 G5:.5 E5:.5"
HN = "F4:4 | G4:4 | F4:2 D4:2 | F4:4 | A4:4 | G4:4 | F4:2 G4:2 | Bb4:3.5 r:.5"; HN2 = "C5:4 | C5:2 G4:2 | Bb4:4 | A4:4 | C5:2 A4:2 | E5:4 | D5:4 | D5:3.5 r:.5"
PN = "D4:.5 A4:.5 D5:.5 A4:.5 F4:.5 A4:.5 E5:1"
s = Song("Somebody Tell the Bees", 92, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Family", 53, pan=.25, mix=-5), "hm": track("The Hum", 52, pan=-.1, mix=-8), "fl": track("Flute", 73, pan=.2, mix=-3), "pn": track("Piano", 0, pan=-.25, mix=-4), "g1": track("Soft Guitar", 27, pan=.5, mix=-8), "hn": track("Horns", 60, pan=-.3, mix=-6), "pd": track("Pad", 89, mix=-11),
    "bs": track("Bass", 34, mix=3), "dr": kit("Neo Soul Kit", 1, gm=8)}, swing=.03, seed=1986, by="In the spirit of Peter Gabriel")
B1 = "0:5:R 6:4:R 10:5:5 || 0:5:R 6:2:5 8:2:O 10:4:R 14:2:A"; B2 = "0:3:R! 3:3:R 6:4:O 10:2:5 12:2:3 14:2:5 || 0:3:R! 3:3:5 6:4:R 10:4:O 14:2:A || 0:3:R! 3:3:R 6:2:5 8:2:3 10:4:5 14:2:O || 0:3:O! 3:3:5 6:4:3 10:2:R 12:2:5 14:2:A"
P1 = [("pn", "x.....x...x.....", 3, 57, 74, 1)]; P2 = [("pn", "x..x..x...x..x.." "x..x..x.x.x.....", 4, 57, 77, 1)]; GT = [("g1", "R . 2 1 . 3 1 . || R 1 . 2 3 . 2 1", 2)]
HU = lambda v: [("hm", 3, 48, 65, v)]
s.sec("The hum", IC, drums=D0, fill=FILL, hold=HU(74), lead=("fl", FI, 0, 70, False), vel=.8)
s.sec("Verse 1", VC, drums=D0, bass="0:15:R", hold=HU(56), lead=[("pn", " | ".join(["D4:1 A4:1 F4:2", "A4:1 F4:1 D4:2", "D4:1 Bb4:1 F4:2", "A4:1 C5:1 F4:2", "D4:1 G4:1 Bb4:2", "A4:1 D5:1 F4:2", "F4:1 Bb4:1 D4:2", "E4:1 G4:1 C5:2"]), 0, 60, False), ("ld", V1)], vel=.82, words="""My grandmother kept seven hives
Behind the garden wall
She said, you have to tell them, child
They need to hear it all""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=B1, pick=GT, comp=P1, lead=[("fl", AN, 0, 52, False), ("ld", V2)], vel=.86, words="""A wedding, or a baby born
A letter, or a loss
You knock three times, you say it plain
They hum it back across""")
HOOK = "Somebody tell the bees\nGo on down with a light\nKnock on the wood three times\nShe went in the night"
CH = dict(fill=FILL, bass=B2, comp=P2)
s.sec("Chorus 1", CC, drums=D2, pick=GT, lead=[("hn", HN, 0, 66, False), ("ld", C1)], harm=("bv", 82), vel=.99, words=HOOK, **CH)
s.sec("Verse 3", VC, drums=D1, fill=FILL, bass=B1, pick=GT, comp=P1, lead=[("fl", AN2, 0, 54, False), ("ld", V3)], hold=HU(58), vel=.88, words="""I had my good black jacket on
I didn't have a veil
I said her name, I said the day
They settled on the rail""")
s.sec("Chorus 2", CC, drums=D2, pick=GT, lead=[("hn", HN2, 0, 72, False), ("ld", C2)], harm=("bv", 86), hold=[("pd", 3, 55, 74, 56)], vel=1.03, words=HOOK, **CH)
s.sec("Flute", IC, drums={**D2, "S": "................" "............x..."}, fill=FILL, bass=B2, comp=P1, pick=GT, hold=HU(76) + [("pd", 3, 55, 74, 56)], lead=("fl", FL, 0, 92, False), vel=.96)
s.sec("Verse 4", VC, drums=DOWN, fill=FILL, hold=HU(60), comp=[("pn", "x...............", 4, 55, 74, 1)], lead=("ld", V4), vel=.74, words="""My daughter came home Saturday
With news that couldn't wait
I put the lamp into her hand
And showed her to the gate""")
s.sec("Chorus 3", CC, 2, drums=D3, pick=GT, lead=[("fl", " | ".join(["r:4"] * 8) + " | r:4 | r:1 C6:.5 G5:.5 E5:2 | r:4 | r:1 D6:.5 C6:.5 A5:2 | r:4 | r:1 E5:.5 G5:.5 C6:2 | r:4 | r:1 D6:.5 Bb5:.5 F5:2", 0, 70, False), ("hn", HN + " | " + HN2, 0, 80, False), ("ld", C1 + " | " + C3)], harm=("bv", 96), hold=[("pd", 4, 55, 77, 66)], vel=1.09, crash=True, words="""Somebody tell the bees
Go on down with a light
Knock on the wood three times
They'll be up half the night
Somebody tell the bees
Go on down with a light
Knock on the wood three times
Due when the apples are white""", **CH)
s.sec("They hum it back", "Dm | Bb | F | C", drums=D0, hold=HU(80), lead=("fl", "D5:1 F5:.5 A5:.5 D5:2 | r:4 | C5:1 F5:.5 G5:.5 A5:2 | r:2 G5:.5 E5:.5 C5:1", 0, 60, False), vel=.74)
s.end("F", ("pn",), 7)
s.own_drums = True; s.drums_over = 0; s.space = 1.1; s.ride = {"Verse 4": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, husky, tender, building, art pop, tribal drums"; s.wet = .2
