from band import Song, track, kit
# a man does his laundry and gets a little better at being himself. Jazz chords that finally come home in the chorus, a bass that talks, drums that lean back
G = {"K": "x......x..x....." "x..x......x....." "x......x..x..x.." "x.....x...x.....", "S": "....X.......X..." "....X....g..X..g" "....X.......X..." "....X..g....X...", "H": "x.x.x.x.x.x.x.x." "x.x.x.xxx.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.xrx.x."}
G2 = {**G, "H": "x.x.x.x.x.x.x..." "x.x.x..xx.x.x.x." "x.x.x.x.x.x.x..." "x.x.x...x.xrx.x.", "O": ("..............x." "......x.........") * 2, "s": "..x...x...x...x.", "L": "....o.......o..."}
SOFT = {"K": "x.........x.....", "X": "....x.......x...", "H": "x...x...x...x..."}
FILL = {"K": "x......x........", "S": "....X..g.g.XX.Xg", "H": "x.x.x.x.x."}
CV, CC, CB = "Dbmaj9 | Gb13 | Abmaj9/C | Bdim7 Bbm9", "Abmaj9 | Cm7 | Dbmaj9 | Dbm6 | Abmaj9 | Cm7 | Dbmaj9 Eb7sus4 | Abmaj9", "Fm9 | Bb13 | Dbmaj9 | Dbm6 | Fm9 | Bb13 | Dbmaj9 | Eb7sus4"
HALF = "Abmaj9 | Cm7 | Dbmaj9 | Dbm6"
BV = "0:5:R 7:1:5 10:4:O || 0:3:R 6:2:7 10:3:5 14:2:A || 0:6:R 7:1:O 10:4:7 || 0:6:R 8:4:R 12:2:5 14:2:A"
BC = "0:7:R 8:6:R 14:2:A || 0:7:R 8:3:5 11:3:7 14:2:A || 0:7:R 8:4:R 12:4:5 || 0:6:R 8:6:5"
T = "r:.5 Ab4:.5 C5:.5 C5:.5 Eb5:.75 C5:.75 Bb4:.25 Ab4:.25 | Bb4:1 G4:1 r:2"
C1 = T + " | r:.5 Ab4:.5 C5:.5 F5:1 Eb5:.5 Db5:.5 C5:.5 | Bb4:2 r:2"
C = C1 + " | " + T + " | r:.5 Ab4:.5 C5:.5 C5:.25 Bb4:.25 Eb5:.75 Db5:.75 Bb4:.5 | Ab4:2 r:2"
C3 = C1 + " | r:.5 C5:.5 Eb5:.5 Eb5:.5 G5:.75 Eb5:.75 C5:.25 Bb4:.25 | Eb5:1 C5:1 r:2 | r:.5 C5:.5 F5:.5 Eb5:.25 Db5:.25 Eb5:.75 Db5:.75 Bb4:.5 | Ab4:2 r:2"  # the last chorus goes up instead of round again
BR = """C5:1 C5:.5 Eb5:.75 C5:.75 F5:1 | r:.5 D5:.5 D5:1 Bb4:1 r:1 | r:.5 Ab4:.5 C5:.5 C5:.5 Eb5:2 | E5:1 Db5:1 r:2 |
 r:.5 C5:.5 C5:1 Eb5:.25 Eb5:.25 C5:.5 F5:1 | r:.5 D5:.5 D5:2 r:1 | r:1 C5:.5 C5:.5 Eb5:1.5 Db5:.5 | Eb5:1 Bb4:1 r:2"""
SX = "r:1 F5:.75 Eb5:.75 C5:.5 Ab4:1 | Bb4:1.5 r:1 Db5:.5 Eb5:.5 E5:.5 | Eb5:.75 C5:.75 Bb4:.5 G4:1.5 r:.5 | Ab4:1 B4:.5 D5:.5 Db5:1 C5:1"
ANS = "r:4 | r:2 G4:.5 Bb4:.5 Eb5:1 | r:4 | r:4"
EP = [("ep", "x-----x---------|x---------x--x--|x-----x---------|x-------x-------".replace("|", ""), 4, 58, 77)]
EP2 = [("ep", "x-----x---x-----|x---------x-----|x-----x-x-------|x---------------".replace("|", ""), 4, 58, 77)]; GT = [("gt", "....u..u....u...", 5)]
s = Song("Laundry on a Sunday", 78, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices Behind", 53, pan=.35, mix=-7), "tp": track("Muted Horn", 59, pan=-.3, mix=-4), "ep": track("Electric Piano", 4, pan=.2, mix=-3), "vb": track("Vibraphone", 11, pan=.5, mix=-10),
    "gt": track("Lazy Guitar", 27, pan=-.45, mix=-9), "st": track("Strings", 48, pan=.1, mix=-9), "bs": track("Talking Bass", 33, mix=3), "dr": kit("Roots Kit", -9, gm=32)}, swing=.16, seed=1992, by="In the spirit of Mac Miller")
TWO = "It's only laundry on a Sunday\nI'm not done, I'm just on spin"
HOOK = TWO + "\nIt's only laundry on a Sunday\nStill warm when I carry it in"
s.sec("Intro", "Dbmaj9 | Dbm6 | Cm7 | Bbm9 Eb7sus4", comp=EP2, hold=[("vb", 2, 66, 84, 54)], vel=.78)
s.sec("Verse 1", "Dbmaj9 | Gb13 | Abmaj9/C | Bdim7 Bbm9 | Dbmaj9 | Dbm6 | Cm7 | Bbm9 Eb7sus4", drums=G, bass=BV, comp=EP, vel=.9, words="""Noon. One sock on. Nothing left I can wear
Got a chair in here. I'm told it's a chair
Said I'd get to it, I said that in June
Now it's October. It's got its own room
Six bucks in quarters to sit in the heat
I'm up on the dryer, swinging my feet
Lady beside me is folding a sheet
She says, you look tired. I say, that's just me""")
s.sec("Chorus 1", CC, drums=G2, bass=BC, comp=EP2, strum=GT, lead=("ld", C), vel=1.0, words=HOOK)
s.sec("Horn", CV, drums=G2, bass=BV, comp=EP, lead=("tp", SX), vel=.95)
s.sec("Verse 2", "Bbm9 | Eb13 | Abmaj9 | Fm9", drums=G, bass=BC, comp=EP, strum=GT, vel=.93, words="""Found a receipt in my pocket, gone soft
Two coffees. One was yours. The rest washed off
Says I had thirty days to bring it back
I fold it too and put it in the stack""")
s.sec("Verse 2, phone", "Dbmaj9 | Cm7 | Bbm9 | Eb7sus4", bass="0:14:R", comp=EP, hold=[("vb", 2, 66, 84, 50)], vel=.82, words="""Mom calls. She goes, are you eating? I'm eating
I'm holding one cracker. I say it with feeling
She laughs 'cause she knows, and I laugh 'cause she knew
Her soup's in the freezer. The label says June""")
s.sec("Chorus 2", HALF, drums=G2, fill=FILL, bass=BC, comp=EP2, strum=GT, lead=("ld", C1), harm=("bv", 78), hold=[("st", 3, 58, 77, 70)], vel=1.02, words=TWO)
s.sec("Bridge", CB, drums=SOFT, bass="0:7:R 8:6:5", comp=EP2, lead=("ld", BR), hold=[("st", 3, 60, 79, 70), ("vb", 2, 66, 84, 52)], vel=.86, words="""This shirt has a stain. I wear it
It was a good dinner
I don't have to be new. I just
Need a coat for winter""")
s.sec("Chorus 3", CC, drums=G2, bass=BC, comp=EP2, strum=GT, lead=[("tp", ANS + " | " + ANS, 0, 80, False), ("ld", C3)], harm=("bv", 78), hold=[("st", 3, 60, 79, 80)], vel=1.07, crash=True, words=TWO + "\nIt's only Sunday, only laundry\nI fold it up and I'm alright")
s.sec("Outro", "Dbmaj9 | Dbm6 | Abmaj9/C | Abmaj9", bass="0:14:R", comp=EP2, lead=("tp", "Ab4:1 C5:1 Eb5:2 | E5:2 Db5:2 | C5:1 Bb4:1 G4:2 | Ab4:4"), vel=.76, words="(spoken) Found the other sock")
s.end("Abmaj9", ("ep",), 6)
s.tag = "singing softly, relaxed, warm, half smiling"; s.wet = .14; s.own_drums = True; s.rap = "rapping, laid back, playful, conversational"; s.drums_over = -1; s.space = .9
