from band import Song, track, kit
# Two men, one chessboard, and a salt shaker standing in for the missing bishop. Six quick notes a beat on a nylon guitar.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())  # a note with no length is an eighth
W1 = {"K": "x...........", "X": "......x....."}
W2 = {"K": "x.....x....." "x........x..", "X": "......x....." "......x...x.", "s": "x.o.o.x.o.o."}
FILL = {"K": "x.....x.....", "X": "......x.x.xx", "3": "........x..."}
VC = "Am | Am | Dm | Am | F | C | E7 | E7 | Am | G | F | C | Dm | Am | E7 | Am"
V2C = "Am | Am | F | C | Dm | Am | E7 | E7 | F | G | Am | Am | Dm | Am | E7 | Am"
CC = "F | C | G | Am | F | C | E7 | Am"
V1 = Q("""r:1 E4 A4 A4 B4 | C5 B4 A4 E4:1.5 | r:.5 A4 A4 F4 A4 B4 | C5 B4 A4 E4:1.5 | r:1 A4 C5 C5 A4 | G4 A4 C5 E5:1 D5 | r:1 B4 D5 B4 G#4 | B4 A4 G#4 E4:1.5 |
 r:1 A4 C5 C5 B4 | B4 A4 G4 D4:1.5 | r:1 A4 C5 C5 D5 | E5 D5 C5 G4:1.5 | r:1 A4 D5 D5 C5 | C5 B4 A4 C5:1 B4 | r:1 B4 B4 G#4 B4 | A4 B4 C5 A4:1.5""")
V2 = Q("""r:1 A4 E5 E5 D5 | C5 B4 A4 C5:1 B4 | r:1 A4 C5 A4 F4 | G4 A4 G4 E4:1.5 | r:1 D4 F4 F4 A4 | A4 C5 A4 E5:1 C5 | r:1 E4 G#4 G#4 B4 | D5 C5 B4 G#4:1.5 |
 r:1 A4 C5 C5 A4 | B4 A4 G4 D5:1 B4 | r:1 C5 E5 E5 D5 | C5 B4 A4 E4:1.5 | r:1 D5 F5 D5 A4 | C5 D5 C5 A4:1 G4 | r:1 E4 B4 B4 A4 | A4 G4 E4 A4:1.5""")
C1 = Q("""r:1 C5 F5 E5 D5 | E5 D5 C5 G4:1.5 | r:.5 B4 B4 D5 D5 C5 | C5 B4 A4 E4:1.5 | r:.5 A4 A4 C5 C5 D5 | E5 D5 C5 E5:1.5 | r:.5 D5 B4 E5:1 G#4 | A4:1 B4 C5:1 A4""")
C2 = Q("""r:1 F5 A5 G5 F5 | G5 F5 E5 C5:1.5 | r:.5 D5 D5 G5 G5 F5 | E5 D5 C5 A4:1.5 | r:.5 C5 C5 F5 F5 D5 | E5 D5 C5 G5:1.5 | r:.5 E5 D5 G#5:1 E5 | E5:1 C5 B4:1 A4""")
C3 = Q("""r:1 A4 C5 D5 C5 | C5 D5 E5 G5:1.5 | r:.5 G5 F5 D5 B4 D5 | E5 D5 C5 E5:1.5 | r:.5 F5 F5 A5 A5 F5 | G5 F5 E5 C5:1.5 | r:.5 B4 B4 E5:1 B4 | C5:1 B4 C5:1 A4""")
V3 = Q("""r:1 C5 E5 E5 C5 | A4 B4 C5 E4:1 A4 | r:.5 F4 A4 D5 D5 C5 | C5 B4 A4 E5:1.5 | r:1 C5 A4 C5 F5 | E5 D5 C5 G4:1 C5 | r:1 B4 G#4 B4 D5 | E5 D5 B4 G#4:1.5 |
 r:1 E4 A4 A4 C5 | B4 B4 A4 G4:1 D4 | r:1 F4 A4 A4 C5 | G4 G4 A4 C5:1.5 | r:1 D5 F5 D5 A4 | E5 D5 C5 A4:1 C5 | r:1 B4 D5 D5 B4 | A4 B4 C5 A4:1.5""")
V4 = Q("""r:.5 A4 A4 C5 C5 B4 | A4 B4 C5 E4:1.5 | r:.5 F4 A4 D5 D5 C5 | A4 B4 C5 A4:1.5 | r:1 F5 F5 E5 C5 | E5 D5 C5 E5:1 D5 | r:.5 B4 B4 D5 B4 G#4 | B4 A4 G#4 E4:1.5 |
 r:1 C5 E5 E5 D5 | D5 C5 B4 G4:1 B4 | r:1 C5 A4 C5 A4 | G4 A4 C5 G4:1.5 | r:.5 A4 A4 D5:1 C5 | C5 B4 A4 E4:1 A4 | r:.5 B4 G#4 B4 B4 D5 | C5 B4 A4 A3:1.5""")
GT = Q("""A4 C5 E5 A5:1.5 | G5 E5 D5 B4:1.5 | r:.5 A4 C5 F5 E5 C5 | E5:1.5 C5 G4:1 | D5 F5 A5 F5 E5 D5 | C5 E5 A5 E5:1.5 | G#4 B4 D5 E5 G#5 B5 | A5:1.5 E5 C5:1""")
OB = Q("""r:3 | r:1.5 C5 B4 A4 | r:3 | r:1.5 E5 D5 C5 | r:3 | r:1.5 G5 E5 C5 | r:3 | r:1.5 D5 B4 G#4 | r:3 | r:1.5 B4 D5 G5 | r:3 | r:1.5 E5 C5 G4 | r:3 | r:1.5 A5 E5 C5 | r:3 | r:1.5 C5 E5 A5""")
s = Song("The Salt Was the Bishop", 88, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Women", 53, pan=.25, mix=-4), "ny": track("Nylon Guitar", 24, pan=-.2, mix=0), "gs": track("Second Nylon", 24, pan=.35, mix=-3), "vi": track("Fiddle", 40, pan=.35, mix=-7),
    "st": track("Strings", 48, pan=-.1, mix=-9), "ch": track("Choir", 52, mix=-10), "bs": track("Upright Bass", 32, mix=0), "dr": kit("Roots Kit", -5, gm=32)}, meter=3, swing=0, seed=1934, by="In the spirit of Leonard Cohen")
P1 = [("ny", "R 3 2 1 2 3 R 3 2 1 2 3 || R 2 3 1 3 2 R 2 1 3 1 2")]; P2 = [("ny", "R 3 1 2 3 1 R 2 1 3 2 1 || R 1 2 3 2 1 R 3 2 1 3 2 || R 3 2 1 3 1 R 3 1 2 1 3")]
B1 = "0:6:R 6:6:5 || 0:6:R 6:4:5 10:2:A"; B2 = "0:6:R 6:4:3 10:2:5 || 0:4:R 4:2:3 6:4:5 10:2:A || 0:6:O 6:6:5"
HOOK = "So pass me the bishop, my friend\nPass him over the soup and the bread\nThere's a light on the stairs until ten\nAnd it's your move, your move, he said"
s.sec("Intro", "Am | Dm | E7 | Am", pick=P1, lead=("gs", "r:3 | r:1.5 A4:.5 D5:.5 F5:.5 | E5:1.5 D5:.5 B4:1 | A4:3", 0, 62, False), vel=.76)
s.sec("Verse 1", VC, pick=P1, lead=("ld", V1), vel=.8, words="""He lived on the third floor with maps
And on Thursdays I brought up the board
The bishop went missing near Warsaw
The salt did the work of the Lord
He played in his coat and his hat
He gave me the white every time
He'd pour us a glass of the red one
And whistle, and take what was mine""")
s.sec("Verse 2", V2C, pick=P2, bass=B1, lead=[("vi", OB.replace("D5:.5 B4:.5 G#4:.5", "E5:.5 D5:.5 B4:.5"), 0, 48, False), ("ld", V2)], vel=.85, words="""His wife had been gone for nine winters
He still laid a fork on her side
The queen, he said, goes where she pleases
The king has one step, and his pride
I lost every game until April
I lost in the rain and the heat
He'd pick up the bishop at supper
And salt the tomatoes we'd eat""")
s.sec("Chorus 1", CC, pick=P2, bass=B2, drums=W1, lead=("ld", C1), harm=("bv", 82), hold=[("ch", 3, 57, 74, 58)], vel=.98, words=HOOK)
s.sec("Two guitars", "Am | G | F | C | Dm | Am | E7 | Am", pick=P1, bass=B1, drums=W1, lead=("gs", GT, 0, 82, False), vel=.9)
s.sec("Verse 3", VC, pick=P1, bass="0:12:R", lead=("ld", V3), hold=[("st", 3, 52, 71, 46)], vel=.78, words="""On Thursday a woman was up there
She was folding the maps in a case
She asked, are you him with the chessboard
She had his old rook of a face
She said, there was this in his pocket
She opened her hand by the door
The bishop, as black as an olive
He'd had him since, God knows, the war""")
s.sec("Chorus 2", CC, pick=P2, bass=B2, drums=W2, fill=FILL, lead=("ld", C2), harm=("bv", 88), hold=[("st", 3, 55, 76, 70), ("ch", 3, 57, 74, 62)], vel=1.04, words=HOOK)
s.sec("Verse 4", V2C.replace("Am | Am | F | C | Dm | Am | E7 | E7", "Am | Am | Dm | Am | F | C | E7 | E7").replace("F | G | Am | Am | Dm", "Am | G | F | C | Dm"), pick=P2, bass=B1, drums={"K": "x...........", "s": "x...o...o..."}, lead=[("vi", OB, 0, 54, False), ("ld", V4)], vel=.86, words="""So I've got the whole set now, complete
Thirty-two in a box on the shelf
And Thursdays I lay out the pieces
And I play the two sides by myself
I leave the old bishop in velvet
I put out the salt in his place
It's your move, I say to the window
And I give him till ten, just in case""")
s.sec("Chorus 3", CC, pick=P1, bass=B2, drums=W2, fill=FILL, lead=("ld", C3), harm=("bv", 90), hold=[("st", 3, 55, 77, 76), ("ch", 3, 57, 76, 66)], vel=1.05, words=HOOK)
s.sec("The board alone", "Am | Dm | E7 | Am", pick=P1, lead=("vi", "E5:1.5 C5:.5 A4:1 | F5:1.5 D5:.5 A4:1 | B4:1 D5:1 G#4:1 | A4:3", 0, 58, False), vel=.7)
s.end("Am", ("ny",), 6)
s.own_drums = True; s.drums_over = -2; s.space = .9; s.ride = {"Verse 3": -1, "Chorus 3": 1}
s.feel = "pop"; s.tag = "singing, very low and close, half spoken, unhurried, dry"; s.wet = .1
