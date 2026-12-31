from band import Song, track, kit
# A man bakes his first loaf and wants a medal for it. Slow piano, tape echo on the voice, a drummer who plays very little and hits it hard.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x.x.....", "S": "....X.......X...", "H": "x...x...x...x..."}
D2 = {"K": "x.......x.x....." "x..x....x.......", "S": "....X.......X..." "....X.......X.x.", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.....x.x.x....." "x..x....x.x...x.", "S": "....X.......X..." "....X..g....X.x.", "R": "x.x.x.x.x.x.x.x.", "T": "....X.......X...", "C": "x..............." "................"}
FILL = {"K": "x.......x.......", "S": "....X.......X.X.", "1": "........x.x.....", "3": "..............XX", "H": "x...x..."}
VC, V2C = "G | Bm7 | C | G | Em | C | A7 | D7", "G | B7 | Em | G7 | C | Cm6 | G/D | D7"
CC, BC = "C | D | G | Em | C | Cm6 | G/D | D7", "Em | Em | Am | Am | F | C | A7 | D7"
V1 = Q("r G4 B4:1 B4 G4 D5 B4 | A4 F#4:1.5 r:2 | r C5 E5:1 E5 D5 C5:1 | B4:2 r:2 | r B4 E5:1 E5 D5 B4 G4 | A4 C5:1.5 r:2 | r A4 C#5:1 E5 G5 E5:1 | D5:2.5 r:1.5")
V2 = Q("r D5 D5 B4 D5:1 B4 D5 | D#5 B4:1.5 r:2 | r E5 G5 E5 B4:1 G4:1 | F5:2 r:2 | r E5 G5:1 E5 C5 E5 D5 | Eb5 C5:1.5 r:2 | r B4 D5 G5 D5:1 B4:1 | C5:2.5 r:1.5")
V3 = Q("B4 B4 D5 G5 D5:1 B4 D5 | F#5:2 r:2 | r E5 E5 C5 G4:1 C5:1 | D5:2 r:2 | B4 E5 E5 G5 E5:1 D5 B4 | C5:2 r:2 | r C#5 E5 E5 G5:1 E5:1 | F#5:2 r:2")
V4 = Q("D5 G5 G5 D5 B4:1 D5 B4 | F#5:2 r:2 | r E5 G5 G5 E5:1 B4:1 | D5:2 r:2 | C5 E5 G5:1 E5 C5 E5 C5 | A4:2 r:2 | r B4 D5 D5 G5:1 D5:1 | A4:2 r:2")
V5 = Q("B4 D5 D5 D5 B4:1 G4 A4 | B4:2 r:2 | r G4 C5 C5 E5:1 C5:1 | D5:2 r:2 | G4 B4 B4 E5 E5:1 G5 E5 | C5:2 r:2 | r E5 G5 E5 C#5:1 E5:1 | D5:3 r:1")
C1 = Q("G5:1 E5 D5 C5:1.5 r | A5:1 F#5 E5 D5:1.5 r | B4 B4 D5 D5 G5:1 D5 r | E5 E5 B4 B4 G4:1.5 r | r E5 G5:1 G5 E5 C5 E5 | C5 Eb5:1.5 r:2 | r B4 D5:1 D5 B4 G4 B4 | A4 F#4:1.5 r:2")
C2 = Q("E5:1 G5 G5 C6:1.5 r | D6:1 A5 F#5 A5:1.5 r | D5 D5 G5 G5 B5:1 G5 r | B5 G5 E5 E5 B4:1.5 r | r G5 C6:1 C6 G5 E5 G5 | A5 G5:1.5 r:2 | r D5 G5:1 G5 B5 G5 D5 | F#5 A5:1.5 r:2")
C3 = Q("C5:1 E5 G5 G5:1.5 r | F#5:1 D5 F#5 A5:1.5 r | G5 G5 B5 B5 D6:1 B5 r | G5 B5 G5 E5 E5:1.5 r | r E5 C6:1 G5 E5 C5 C5 | Eb5 G5:1.5 r:2 | r G5 B5:1 B5 G5 D5 G5 | F#5 D5:1.5 r:2")
BR = Q("r E5 G5:1 G5 E5 B4:1 | r:4 | r E5 A5:1 G5 E5:1.5 | r:4 | C5 F5 F5 A5 F5:1 C5 A4 | E5:1 C5:1 r:2 | r:1 E5 C#5 E5:1 G5 E5 | F#5:3 r:1")
GB = "r:3 /G5:.5 E5:.5 | /B5:1.5 G5:.5 E5:1 r:1 | r:3 /E5:.5 G5:.5 | /A5:1.5 C6:.5 A5:1 r:1 | r:4 | r:2 /G5:.5 E5:.5 C5:1 | r:4 | r:1 /A5:1 F#5:.5 D5:.5 C5:1"
GT = """/B5:1.5 G5:.5 D5:1 G5:1 | /F#5:1 A5:.5 F#5:.5 D#5:1 B4:1 | r:.5 /E5:.5 G5:.5 B5:.5 /E6:1 B5:1 | /D6:1.5 B5:.5 F5:1 G5:1 | /E5:.5 G5:.5 C6:1.5 G5:.5 E5:1 | /Eb5:1 G5:.5 A5:.5 C6:1 A5:1 | /B5:.5 D6:.5 B5:.5 G5:.5 /D5:1 G5:1 | /A5:1 C6:1 F#5:1 D5:1"""
AN = "r:4 | r:2.5 F#5:.5 B4:1 | r:4 | r:2 D5:.5 G5:.5 B5:1 | r:4 | r:2.5 E5:.5 G5:1 | r:4 | r:2.5 A5:.5 F#5:1"
s = Song("I Baked a Loaf of Bread", 88, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=-.25, mix=-6), "pn": track("Piano", 0, pan=-.1, mix=-1), "gt": track("Lead Guitar", 29, pan=.3, mix=-3), "ac": track("Acoustic Guitar", 25, pan=.4, mix=-6), "or": track("Organ", 16, pan=-.35, mix=-9),
    "bs": track("Bass", 33, mix=1), "dr": kit("Garage Kit", 1, gm=8)}, swing=.06, seed=1980, by="In the spirit of John Lennon")
P1 = [("pn", "x...x...x...x...", 3, 57, 74, 1)]; P2 = [("pn", "x...x.x.x...x.x." "x...x...x.x.x...", 3, 59, 77, 1)]; AC = [("ac", "D...D.u.D...D.uu")]
B1 = "0:7:R 8:6:R 14:2:A || 0:7:R 8:4:5 12:4:A"; B2 = "0:4:R 4:4:R 8:4:5 12:2:R 14:2:A || 0:6:R 6:2:R 8:4:3 12:4:5 || 0:4:R 4:4:5 8:4:O 12:2:5 14:2:A"
HOOK = """Flour on my hands, flour on my shirt
Nobody got famous, nobody got hurt
I made a loaf of bread today
It's more than I did yesterday"""
s.sec("Intro", "G | Bm7 | C | D7", comp=P1, lead=("pn", "r:2 D5:.5 G5:.5 B5:1 | A5:1 F#5:1 D5:2 | r:2 E5:.5 G5:.5 C6:1 | A5:1 F#5:1 D5:2", 0, 66, False), vel=.82)
s.sec("Verse 1", VC, comp=P1, bass="0:15:R", lead=("ld", V1), vel=.82, words="""I baked a loaf of bread today
It came out like a brick
I set it on the windowsill
And hit it with a stick""")
s.sec("Verse 2", V2C, comp=P1, bass=B1, drums=D1, lead=("ld", V2), vel=.87, words="""I followed what the packet said
I gave it half the night
I sat down on the kitchen floor
And watched it through the light""")
s.sec("Chorus 1", CC, comp=P2, bass=B2, drums=D2, fill=FILL, strum=AC, lead=("ld", C1), harm=("bv", 78), vel=.99, words=HOOK)
s.sec("Verse 3", VC, comp=P1, bass=B1, drums=D1, lead=[("gt", AN, 0, 56, False), ("ld", V3)], vel=.88, words="""I used to think the world would stop
And ask me what I knew
I've got a timer and a spoon
I've got a pan or two""")
s.sec("Verse 4", V2C, comp=P1, bass=B1, drums=D2, hold=[("or", 3, 55, 72, 50)], lead=("ld", V4), vel=.9, words="""I called her in to see the thing
I'd lit it like a shrine
She said, what is it? I said, bread
She said, it's looking fine""")
s.sec("Chorus 2", CC, comp=P2, bass=B2, drums=D3, fill=FILL, strum=AC, hold=[("or", 3, 57, 74, 64)], lead=("ld", C2), harm=("bv", 86), vel=1.04, words=HOOK)
s.sec("Bridge", BC, comp=[("pn", "X.......X.......", 4, 55, 74, 1)], bass="0:8:R 8:7:R", drums={"K": "X.......X.......", "S": "............X...", "3": "..........x.x.x."}, fill=FILL, lead=[("gt", GB, 0, 84, False), ("ld", BR)], vel=1.0, words="""I want a medal
I want a band
I want my picture in the paper
With the loaf in my hand""")
s.sec("Guitar", V2C, comp=P2, bass=B2, drums=D3, fill=FILL, strum=AC, hold=[("or", 3, 57, 76, 62)], lead=("gt", GT, 0, 92, False), vel=1.04)
s.sec("Verse 5", VC, comp=[("pn", "x.......x.......", 3, 55, 72, 1)], lead=("ld", V5), vel=.76, words="""The boy came in and dropped his bag
He ate it at the door
Two slices, butter, standing up
He said, is there some more""")
s.sec("Chorus 3", CC, comp=P2, bass=B2, drums=D3, fill=FILL, strum=AC, hold=[("or", 3, 57, 76, 66)], lead=("ld", C3), harm=("bv", 90), vel=1.07, crash=True, words=HOOK)
s.sec("Ending", "C | Cm6 | G/D D7 | G", comp=P1, bass="0:15:R", lead=("gt", "/E5:1 G5:.5 E5:.5 C5:2 | /Eb5:1.5 C5:.5 A4:2 | /B4:1 D5:1 F#5:1 A5:1 | G5:4", 0, 60, False), vel=.76)
s.end("G", ("ac", "pn"), 6)
s.own_drums = True; s.drums_over = 0; s.space = 1.0; s.ride = {"Verse 5": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, plain, nasal, direct, short echo on the voice"; s.wet = .2
