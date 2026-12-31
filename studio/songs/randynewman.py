from band import Song, track, kit
# A mayor explains his statue. A lazy shuffle on the piano, clarinet and low brass keeping a straight face, strings that take him more seriously than he deserves.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x.......", "X": "....x.......x...", "R": "x...x.x.x...x.x."}
D2 = {"K": "x.......x.x....." "x...x...x.....x.", "S": "....x.......x..." "....x.......x.g.", "R": "x...x.x.x...x.x.", "P": "....x.......x..."}
D3 = {"K": "x.....x.x.....x." "x.....x.x...x...", "S": "....X.g.....X..." "....X.g...g.X.x.", "R": "x...x.x.x...x.x.", "P": "....x.......x...", "C": "x..............." "................"}
FILL = {"K": "x.......x.......", "S": "....x...x.x.x.X.", "3": "..........x...x.", "R": "x...x.x."}
VC, V2C = "Bb | Bb7 | Eb | Edim7 | Bb/F | G7 | C7 | F7", "Bb | D7 | Gm | Bb7 | Eb | Ebm6 | Bb/F G7 | C7 F7"
CC, BC = "Eb | Edim7 | Bb/F | G7 | C7 | F7 | Bb G7 | C7 F7", "Gm | D7 | Gm | C7 | Eb | Bb/D | C7 | F7"
V1 = Q("F4 Bb4 D5 Bb4 D5:1 Bb4 C5 | D5:1.5 r:2.5 | r G4 Bb4 Eb5 G5:1 Eb5 C5 | Db5:1.5 r:2.5 | r F4:.25 F4:.25 Bb4 Bb4:.25 C5:.25 D5:1 r D5:.25 D5:.25 | B4 D5:.25 F5:.25 D5:1.5 r:1.5 | C5 C5 E5:1 G5 E5:1 C5 | A4:1.5 r:2.5")
V2 = Q("D5 D5 F5:1 D5 Bb4 D5 r | F#5:1 D5:1 r:2 | r Bb4 D5:1 G5:1 D5 Bb4 | Ab4:1.5 r:2.5 | G4 Bb4 Bb4 Eb5 Eb5:1 Bb4 C5 | C5:1.5 r:2.5 | D5 D5 F5:1 D5 B4:1 D5 | C5:1.5 r:2.5")
V3 = Q("r F4 Bb4:1 D5 Bb4:1 D5 | F5:1 D5 r:2.5 | Bb4 C5 Eb5:1 G5 Eb5:1 C5 | Bb4:1.5 r:2.5 | Bb4 D5 F5 D5 F5:.25 F5:.25 D5:1 Bb4 | D5:1.5 r:2.5 | C5 D5 E5:1 G5 E5:1 C5 | A4:1.5 r:2.5")
V4 = Q("r D5 D5 Bb4 D5:1 F5:1 | Ab4:1 F4 r:2.5 | G4 G4 Bb4:1 Eb5 Bb4:1 G4 | Bb4:1.5 r:2.5 | D5 D5 D5 F5 D5:1 Bb4 D5 | B4:1.5 r:2.5 | r C5 E5:1 C5 r G4 C5 | A4:1.5 r:2.5")
V5 = Q("Bb4 D5 D5 F5 D5:1 Bb4 C5 | A4:1.5 r:2.5 | r Bb4 D5:1 D5 Bb4:1 G4 | D5:1.5 r:2.5 | Bb4 Eb5 Eb5 G5 Eb5:1 Bb4 Eb5 | C5:1.5 r:2.5 | D5 D5 F5:1 F5 D5:1 B4 | C5:1.5 r:2.5")
C1 = Q("Bb4 G5:1 Eb5 G5 C5 Bb4 Eb5 | G5:1.5 r:2.5 | r D5 F5:1 D5 Bb4:1 D5 | B4:2 r:2 | C5 E5 E5 G5 G5 E5 C5 E5 | Eb5:2 r:2 | Bb4 Bb4 D5:1 F5 D5:1 B4 | C5:2 r:2")
C2 = Q("Eb5 Bb5:1 G5 Bb5 G5 Eb5 G5 | Bb5:1.5 r:2.5 | r F5 Bb5:1 F5 D5:1 F5 | D5:2 r:2 | E5 G5 G5 Bb5 G5 E5:.25 D5:.25 C5 E5 | A5:2 r:2 | Bb4 D5 F5:1 G5 F5:1 D5 | E5:2 r:2")
C3 = Q("G4 Eb5:1 Bb4 Eb5 G5 Eb5 C5 | Db5:1.5 r:2.5 | r D5 F5:1 Bb5 F5:1 D5 | F5:2 r:2 | E5 G5 E5:.25 E5:.25 G5 E5:.25 D5:.25 C5 E5 D5 | Eb5:2 r:2 | D5 F5:1 D5 B4:1 D5 G5 | C5:2 r:2")
BR = Q("r D5 G5:1 D5 Bb4:1 D5 | F#5:1 D5 r:2.5 | D5 G5 G5 Bb5 G5:1 D5 G5 | E5:2 r:2 | Bb4 Eb5 r Eb5 G5 Eb5 Bb5 G5 | F5:2 r:2 | r G4 C5:1 E5 G5:1 E5 | C5:2.5 r:1.5")
CL = """r:.5 F5:.5 D5:.5 F5:.5 Bb5:1.5 F5:.5 | F#5:1 A5:.5 C6:.5 A5:1 r:1 | Bb5:.5 G5:.5 D5:.5 G5:.5 Bb5:1 D6:1 | D6:.5 Bb5:.5 Ab5:1.5 F5:.5 D5:1 | Eb5:.5 G5:.5 Bb5:1 G5:.5 Eb5:.5 Bb4:1 | C5:.5 Eb5:.5 Gb5:1.5 Eb5:.5 C5:1 | F5:1 D5:.5 Bb4:.5 B4:.5 D5:.5 G5:1 | E5:.5 G5:.5 C6:1 A5:.5 F5:.5 Eb5:1"""
AN = "r:4 | r:2 F5:.5 Ab5:.5 D5:1 | r:4 | r:2 G5:.5 E5:.5 Db5:1 | r:4 | r:2.5 F5:.5 D5:.5 B4:.5 | r:4 | r:2 Eb5:.5 C5:.5 A4:1"
AN2 = "r:4 | r:2 Bb4:.5' Db5:.5' E5:1 | r:4 | r:2.5 D5:.5' B4:.5' G4:.5' | r:4 | r:2.5 C5:.5' Eb5:.5' A5:.5' | r:4 | r:2.5 G4:.5' A4:.5' F5:.5'"
TB = "G3:2 Bb3:2 | Db4:2 Bb3:2 | F3:2 D4:2 | B3:2 F3:2 | E3:2 C4:1 Bb3:1 | A3:2 Eb4:2 | D4:2 B3:2 | C4:2 A3:2"
s = Song("My Statue Faces the Car Wash", 96, {
    "ld": track("The Tune", 54, mix=0), "pn": track("Piano", 0, pan=-.2, mix=0), "cl": track("Clarinet", 71, pan=.3, mix=-4), "tb": track("Trombone", 57, pan=-.35, mix=-7), "tp": track("Muted Trumpet", 59, pan=.4, mix=-8), "st": track("Strings", 48, pan=-.1, mix=-6),
    "hn": track("French Horn", 60, pan=.2, mix=-9), "bs": track("Upright Bass", 32, mix=2), "dr": kit("Speakeasy Kit", -2, gm=32)}, swing=.3, unit=8, seed=1974, by="In the spirit of Randy Newman")
P1 = [("pn", "x...x.x.x...x.x.", 3, 57, 73, 1)]; P2 = [("pn", "x.x.x.x.x.x.x.x." "x...x.x.x.x.x.x.", 3, 58, 75, 1)]; P0 = [("pn", "x.......x.......", 3, 55, 73, 1)]
B1 = "0:7:R 8:4:5 12:4:3 || 0:7:R 8:6:5 14:2:A"; B2 = "0:4:R 4:4:3 8:4:5 12:4:A || 0:6:R 6:2:R 8:4:5 12:2:3 14:2:A || 0:4:R 4:4:5 8:4:6 12:4:A"
s.sec("Piano", "Eb | Edim7 | Bb/F G7 | C7 F7", comp=P1, lead=("pn", "G5:.5 Bb5:.5 G5:.5 Eb5:.5 Bb4:1 Eb5:1 | E5:.5 G5:.5 Bb5:1 G5:.5 Db5:.5 Bb4:1 | D5:1 F5:.5 D5:.5 B4:1 G4:1 | C5:.5 E5:.5 G5:1 F5:.5 Eb5:.5 C5:1", 0, 78, False), vel=.86)
s.sec("Verse 1", VC, comp=P1, bass=B1, lead=("ld", V1), vel=.84, words="""When I was mayor of this town
I gave you people a park
With a pond and a bench and a light on a pole
So you'd sit there after dark""")
s.sec("Verse 2", V2C, comp=P1, bass=B1, drums=D1, lead=[("cl", AN.replace("Ab5:.5 D5:1", "A5:.5 D5:1").replace("G5:.5 E5:.5 Db5:1", "F5:.5 Ab5:.5 D5:1").replace("F5:.5 D5:.5 B4:.5", "Eb5:.5 Gb5:.5 C5:.5"), 0, 56, False), ("ld", V2)], vel=.87, words="""So they voted me a statue
Eleven feet of bronze
I asked for City Hall, the steps
They've got rules about their lawns""")
s.sec("Chorus 1", CC, comp=P2, bass=B2, drums=D2, fill=FILL, hold=[("st", 4, 56, 77, 72)], lead=[("tb", TB, 0, 60, False), ("ld", C1)], vel=.98, words="""My statue faces the car wash
My arm is out like so
I look like a man directing cars
To the hot wax, nice and slow""")
s.sec("Verse 3", VC, comp=P1, bass=B1, drums=D1, lead=[("tp", AN, 0, 58, False), ("ld", V3)], vel=.88, words="""They say I took some money
That's a thing that people say
It was a loan, and the bridge is fine
If you go the other way""")
s.sec("Chorus 2", CC, comp=P2, bass=B2, drums=D3, fill=FILL, hold=[("st", 4, 58, 80, 78), ("hn", 2, 55, 70, 52)], lead=[("tb", TB, 0, 66, False), ("tp", AN2, 0, 64, False), ("ld", C2)], vel=1.03, words="""My statue faces the car wash
There's soap up to my knee
On Saturdays they're lined up to the road
And not one looks up at me""")
s.sec("Bridge", BC, comp=P0, bass="0:8:R 8:7:5", hold=[("st", 4, 55, 77, 74)], lead=[("hn", "r:4 | r:2 A4:1 C5:1 | r:4 | r:2 Bb4:1 G4:1 | r:4 | r:2 D5:1 Bb4:1 | r:4 | r:2.5 Eb5:.5 A4:1", 0, 62, False), ("ld", BR)], vel=.88, words="""My wife drove through in April
She had the station wagon done
She waved. I think she waved at me
It may have been the sun""")
s.sec("Clarinet", V2C, comp=P2, bass=B2, drums=D3, fill=FILL, hold=[("st", 3, 56, 76, 58)], lead=[("tb", "F3:2 D4:2 | C4:2 A3:2 | Bb3:2 D4:2 | F3:2 Ab3:2 | G3:2 Bb3:2 | C4:2 Gb3:2 | D4:2 B3:2 | E3:2 F3:2", 0, 58, False), ("cl", CL, 0, 88, False)], vel=1.0)
s.sec("Verse 4", VC, comp=P0, lead=("ld", V4), vel=.78, words="""It snowed the week of Christmas
And I drove by in the car
Somebody'd put a scarf on him
A red one. There we are""")
s.sec("Verse 5", V2C, comp=P0, bass="0:15:R", hold=[("st", 3, 55, 74, 54)], lead=("ld", V5), vel=.82, words="""I drove around the block again
I drove around it twice
It wasn't even a good scarf
It was tied on pretty nice""")
s.sec("Chorus 3", CC, comp=P2, bass=B2, drums=D2, fill=FILL, hold=[("st", 4, 58, 80, 80), ("hn", 2, 55, 70, 56)], lead=[("tb", TB, 0, 62, False), ("cl", AN2, 0, 60, False), ("ld", C3)], vel=1.02, words="""My statue faces the car wash
His arm is out like so
He looks like a man who's been handed a scarf
By someone he ought to know""")
s.sec("Piano, going home", "Eb | Ebm6 | Bb/F G7 | C7 F7 | Bb", comp=P0, bass="0:15:R", hold=[("st", 3, 55, 74, 56)], lead=("cl", "G5:1.5 Eb5:.5 Bb4:2 | Gb5:1.5 Eb5:.5 C5:2 | F5:1 D5:1 B4:1 D5:1 | E5:1 G5:1 Eb5:1 C5:1 | Bb4:4", 0, 60, False), vel=.76)
s.end("Bb6", ("pn",), 5)
s.own_drums = True; s.drums_over = -3; s.space = .8; s.ride = {"Verse 4": -1, "Chorus 2": 1}
s.feel = "neworleans"; s.tag = "singing, froggy, lazy drawl, deadpan, half talking"; s.wet = .1
