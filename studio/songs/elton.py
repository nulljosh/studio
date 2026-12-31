from band import Song, track, kit
# A projectionist and the usherette who walked everybody to their seats with a little torch. The cinema is a gym now. The torch still works. Big rolling piano, strings, a gospel choir at the back.
D1 = {"K": "x.........x....." "x.......o.x...o.", "X": "........x.......", "H": "x.x.x.x.x.x.x.x."}
D2 = {"K": "x.....x...x....." "x.....x...x..x..", "S": "........X......." "........X......g", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x..x..x.x.x....." "x..x..x...x..x..", "S": "....X.......X..g" "....X.......X.x.", "R": "x.x.x.x.x.x.x.x.", "T": "....x.......x...", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.......x.......", "S": "....X.......xxXX", "1": "........xx......", "2": "..........xx....", "C": "x..............."}
VC, V4C, CC = "Bb | F/A | Gm7 | Eb | Bb/F | C7/E | Eb F | Bb F7", "Bb | F/A | Gm7 | Eb | Bb/F | C7/E | Eb F | Bb G7", "Eb | F/Eb | Dm7 | Gm7 | Cm7 | F7 | Bb | Bb7"
CU, BC = "F | G/F | Em7 | Am7 | Dm7 | G7 | C | C7", "Gb | Db/F | Ab | Eb/G | Gb | Ab | F7sus4 | F7"
V1 = """r:.25 D5:.25 D5:.5 D5:.25 F5:.5 D5:.25 F5:.5 D5:.25 Bb4:.75 Bb4:.5 | C5:.5 C5:.25 A4:.25 C5:.5 F5:1.5 r:1 | r:.5 G4:.25 Bb4:.25 D5:1 Bb4:.25 D5:.25 F5:.5 D5:1 | Bb4:.5 G4:.5 Bb4:.5 Eb5:1.5 r:1 |
 r:.25 D5:.25 F5:.5 F5:.25 Bb5:.5 F5:.25 D5:.25 F5:.75 D5:.25 D5:.5 F5:.25 | G5:.5 E5:.25 C5:.25 E5:.5 G5:1.5 r:1 | Eb5:.25 Eb5:.25 G5:.5 Eb5:.5 Bb4:.25 Eb5:.25 F5:1 C5:1 | D5:.5 C5:.5 Bb4:2 r:1"""
V2 = """r:.25 F5:.25 F5:.5 D5:.25 F5:.5 Bb5:.25 F5:.5 D5:.5 F5:.5 D5:.5 | C5:.5 F5:.25 F5:.25 C5:.5 A4:1.5 r:1 | r:.25 D5:.25 G5:.75 F5:.25 D5:.5 D5:.25 G5:1 F5:.75 | Eb5:.5 G5:.5 Bb4:2 r:1 |
 r:.25 D5:.25 D5:.5 F5:.25 D5:.5 Bb4:.25 D5:.5 F5:.25 Bb5:.75 F5:.5 | E5:.5 G5:.25 E5:.25 G5:.5 C5:1.5 r:1 | Bb4:.25 Bb4:.25 Eb5:.5 Eb5:.25 G5:.5 Eb5:.25 F5:1 A4:1 | D5:1 F5:.5 Bb4:1.5 r:1"""
V3 = """r:.25 Bb4:.25 D5:.5 D5:.25 F5:.5 D5:.25 Bb5:.75 F5:.25 D5:.5 D5:.5 | F5:.5 C5:.25 C5:.25 A4:.5 C5:1.5 r:1 | G4:.25 Bb4:.25 D5:.5 Bb4:.25 D5:.5 Bb4:.25 G5:.75 F5:.25 D5:.5 F5:.5 | Eb5:2 r:2 |
 r:.25 F5:.25 F5:.5 D5:.25 F5:.25 D5:.25 F5:.5 D5:.25 Bb5:1 F5:.5 | E5:.5 C5:.25 E5:.25 G5:.5 E5:1.5 r:1 | r:.25 G4:.25 Bb4:.5 Bb4:.25 Eb5:.75 F5:.75 C5:.25 A4:1 | Bb4:.5 C5:.5 D5:2 r:1"""
V4 = """r:.25 D5:.25 D5:.5 Bb4:.25 D5:.5 D5:.25 F5:.5 D5:.25 Bb4:1 Bb4:.25 | C5:.5 C5:.5 F5:.75 C5:.25 A4:1 r:1 | r:.25 D5:.25 D5:.5 Bb4:.5 G4:.5 Bb4:.25 D5:.75 Bb4:1 | Bb4:.5 G4:.5 Eb5:2 r:1 |
 r:.25 D5:.25 F5:.5 D5:.25 D5:.25 D5:.25 F5:.5 D5:.5 F5:.75 D5:.5 | E5:1 r:.25 C5:.25 E5:.5 C5:.5 G4:1 r:.5 | Eb5:.25 Eb5:.25 G5:.5 Eb5:.25 Bb4:.5 Eb5:.25 F5:1 C5:1 | D5:1 Bb4:.5 D5:1.5 r:1"""
C1 = """G5:1 Eb5:.5 Bb5:1 G5:.25 Bb5:.75 G5:.5 | A5:.5 F5:.5 C6:2 r:1 | r:.5 D5:.5 A5:1 F5:.25 A5:.25 C6:1.5 | Bb5:.5 F5:.5 G5:2 r:1 |
 Eb5:.5 Eb5:.5 G5:1 Eb5:.5 C6:1 Bb5:.5 | A5:.75 F5:.25 Eb5:.5 C5:1.5 r:1 | r:.5 D5:.5 F5:.75 D5:.25 Bb5:1 F5:1 | F5:2.5 r:1.5"""
C2 = """Bb5:1 G5:.5 Eb5:1 G5:.25 Bb5:.75 Bb5:.5 | A5:.5 C6:.5 F5:2 r:1 | r:.5 F5:.5 C6:1 A5:.25 F5:.25 D5:1.5 | D5:.5 F5:.5 Bb5:2 r:1 |
 G5:.5 G5:.5 C6:1 G5:.5 Eb5:1 G5:.5 | C6:.75 A5:.25 F5:.5 Eb5:1.5 r:1 | r:.5 F5:.5 Bb5:.75 F5:.25 D6:1 Bb5:1 | Ab5:2.5 r:1.5"""
C3 = """A5:1 F5:.5 C6:1 A5:.25 C6:.75 A5:.5 | B5:.5 G5:.5 D6:2 r:1 | r:.5 E5:.5 B5:1 G5:.25 B5:.25 D6:1.5 | C6:.5 G5:.5 A5:2 r:1 |
 F5:.5 F5:.5 A5:1 F5:.5 D6:1 C6:.5 | B5:.75 G5:.25 F5:.5 D5:1.5 r:1 | r:.5 G5:.5 C6:.75 G5:.25 E5:1 G5:1 | C6:2.5 r:1.5"""
BR = """r:.25 Db5:.25 Db5:.5 Db5:.25 Gb5:.5 Db5:.25 Gb5:.5 Db5:.25 Bb5:.75 Gb5:.5 | Ab5:.5 F5:.25 F5:.25 Db5:.5 Ab5:1.5 r:1 | r:.5 Eb5:.5 Ab5:.5 Eb5:.5 C5:.5 Eb5:.5 Ab5:.5 Eb5:.5 | Bb5:1 G5:.5 Eb5:1.5 r:1 |
 r:.25 Gb5:.25 Bb5:.5 Gb5:.25 Db5:.5 Gb5:.25 Bb5:.5 Gb5:.25 Db5:.75 Db5:.5 | Eb5:.5 C5:.5 Eb5:.5 Ab5:.5 C6:1 r:1 | r:.5 F5:.25 Bb5:.5 F5:.25 C6:.5 Bb5:.25 F5:.75 Eb5:.25 C5:.75 | Eb5:.5 F5:.5 A5:2 r:1"""
AN = "r:4 | r:2.5 /C5:.5 F5:.5 A5:.5 | r:4 | r:2.5 /G5:.5 Bb5:.5 Eb5:.5 | r:4 | r:2.5 /E5:.5 G5:.5 Bb5:.5 | r:4 | r:3 /F5:.5 D5:.5"
ST1 = "G4:4 | A4:4 | F5:4 | D5:3 r:1 | Eb5:4 | A4:2 C5:2 | D5:2 F5:2 | Ab5:3 r:1"; ST2 = "r:2 Eb6:1 D6:1 | C6:2 A5:2 | r:2 F6:1 D6:1 | Bb5:2 D6:2 | r:2 Eb6:1 G6:1 | F6:1.5 Eb6:.5 C6:2 | D6:2 F6:2 | Ab6:1.5 F6:.5 D6:1 r:1"
s = Song("The Usherette's Torch", 76, {
    "ld": track("The Tune", 54, mix=0), "pn": track("Piano", 0, pan=-.1, mix=0), "ac": track("Acoustic Guitar", 25, pan=-.45, mix=-6), "so": track("Answer Guitar", 27, pan=.4, mix=-6), "st": track("Strings", 48, pan=.1, mix=-5), "ob": track("Oboe", 68, pan=.3, mix=-8),
    "bv": track("Choir", 53, pan=.25, mix=-6), "b2": track("Choir Low", 52, pan=-.3, mix=-8), "or": track("Organ", 16, pan=.35, mix=-9), "bs": track("Bass", 33, mix=2), "dr": kit("SoCal Kit", 0, gm=8)}, swing=.05, seed=1973, by="In the spirit of Elton John")
P1 = [("pn", "x...o.x.x..xo.x." "x..xo.x.x...o.xx", 3, 57, 74, 1)]; P2 = [("pn", "x..xx.x.x.xxx.x." "x.xxx.x.x..xx.xx", 4, 58, 79, 1)]; P0 = [("pn", "x...o...x...o...", 3, 55, 72, 1)]
AG = [("ac", "D...d.uuD.u.d.uu")]
B1 = "0:6:R 6:2:R 8:4:R 12:2:5 14:2:A || 0:5:R 6:2:O 8:5:R 14:2:A"; B2 = "0:3:R 3:1:R 6:2:O 8:3:R 11:1:5 12:2:3 14:2:A || 0:4:R 4:2:5 6:2:O 8:3:5 11:1:3 14:2:A || 0:3:R 4:2:3 6:2:5 8:4:O 12:2:5 14:2:A"
s.sec("Piano, house lights", "Eb | F/Eb | Dm7 | Gm7", comp=P0, lead=("pn", "Bb5:.5 G5:.25 Eb5:.25 G5:1 Bb5:.5 Eb6:.5 D6:1 | C6:.5 A5:.25 F5:.25 A5:1 C6:2 | A5:.5 F5:.25 D5:.25 F5:1 A5:.5 C6:.5 D6:1 | Bb5:1 F5:.5 D5:.5 G5:2", 0, 80, False), vel=.8)
s.sec("Verse 1", VC, comp=P1, lead=("ld", V1), vel=.82, words="""She wore a little woollen coat with buttons down the side
And a torch about the size of a cigar
She'd walk you down in the dark as if you'd come to be a bride
And she'd shine it on the seat and there you are""")
s.sec("Verse 2", VC, comp=P1, bass=B1, drums=D1, fill=FILL, strum=AG, lead=[("ob", "r:4 | r:2 F5:.5 A5:.5 C5:1 | r:4 | r:2 G5:.5 Bb5:.5 Eb5:1 | r:4 | r:2 Bb5:.5 G5:.5 E5:1 | r:4 | r:3 D5:.5 F5:.5", 0, 58, False), ("ld", V2)], vel=.87, words="""I ran the reels upstairs behind a little square of glass
I never saw a picture to the end
I watched a little spot of light and counted every pass
And I'd spill the tea and start the reel again""")
HOOK = "Mind the step, she said, and follow me\nThere's one on the end, if you're tall\nAnd I walked behind that circle of light\nDown every stair and hall"
s.sec("Chorus 1", CC, comp=P2, bass=B2, drums=D2, fill=FILL, strum=AG, hold=[("b2", 4, 55, 74, 70)], lead=[("st", ST1, 12, 72, False), ("ld", C1)], harm=("bv", 88), vel=1.0, crash=True, words=HOOK)
s.sec("Verse 3", VC, comp=P1, bass=B1, drums=D2, fill=FILL, strum=AG, hold=[("or", 3, 56, 73, 56)], lead=[("so", AN, 0, 66, False), ("ld", V3)], vel=.9, words="""They've gone and put a gym in there with mirrors on the wall
And a woman running nowhere in the stalls
They let us take one thing away. I could have had it all
She had the torch already in her shawl""")
s.sec("Chorus 2", CC, comp=P2, bass=B2, drums=D3, fill=FILL, strum=AG, hold=[("b2", 4, 55, 75, 76), ("or", 3, 57, 74, 60)], lead=[("st", ST2, 0, 78, False), ("ld", C2)], harm=("bv", 92), vel=1.05, crash=True, words=HOOK)
s.sec("Thirty years", BC, comp=P2, bass="0:7:R 8:5:5 14:2:A", drums={"K": "x.......x.x.....", "S": "........X.......", "R": "x...x...x...x..."}, fill=FILL, hold=[("st", 4, 57, 78, 76), ("b2", 3, 54, 71, 60)], lead=[("ob", "r:4 | r:2 Ab5:.5 Db6:.5 F5:1 | r:4 | r:2 G5:.5 Bb5:.5 Eb6:1 | r:4 | r:3 Ab5:.5 C6:.5 | r:4 | r:3 C6:.5 A5:.5", 0, 66, False), ("ld", BR)], vel=.95, words="""We put it in the kitchen drawer with batteries and string
And thirty years went by the way they do
The children put on shows with it, the curtain, everything
And sold me half a chocolate ice, or two""")
s.sec("Verse 4, the lights go", V4C, comp=[("pn", "x.......x.......", 3, 55, 72)], lead=("ld", V4), vel=.75, words="""Last night the power went at ten, the whole road black as slate
I stood there on the landing, eighty-two
I heard her in the kitchen, heard the drawer, I heard her wait
And a light came up the stair and found my shoe""")
s.sec("Chorus 3", CU, comp=P2, bass=B2, drums=D3, fill=FILL, strum=AG, hold=[("b2", 4, 57, 76, 84), ("or", 4, 57, 76, 66)], lead=[("st", "r:2 F6:1 E6:1 | D6:2 B5:2 | r:2 G6:1 E6:1 | C6:2 E6:2 | r:2 F6:1 A6:1 | G6:1.5 F6:.5 D6:2 | E6:2 G6:2 | Bb6:1.5 G6:.5 E6:1 r:1", 0, 84, False), ("so", "/C6:2 A5:2 | r:2 /B5:1 D6:1 | /E6:2 B5:2 | r:2 /C6:1 E6:1 | /D6:2 A5:2 | r:2 /B5:1 G5:1 | /C6:2 G5:2 | r:2 /E6:1 C6:1", 0, 74, False), ("ld", C3)], harm=("bv", 98), vel=1.09, crash=True, words=HOOK)
s.sec("End of the row", "F | Fm6 | C/G | G7 | C", comp=P0, bass="0:14:R", hold=[("st", 3, 57, 76, 60)], lead=[("pn", "A5:.5 C6:.5 F6:1 r:2 | Ab5:.5 C6:.5 D6:1 r:2 | r:4 | r:2 B5:.5 D6:.5 F6:1 | r:4", 0, 66, False), ("ld", "r:2 C5:1 A4:.5 C5:.5 | D5:2 r:2 | r:.5 E5:.5 E5:.5 C5:.5 G4:1 C5:1 | B4:1 D5:.5 G4:1.5 r:1 | r:4")], vel=.76, words="""Mind the step, she said
There's one on the end. That's me""")
s.end("C", ("pn", "st"), 6)
s.own_drums = True; s.drums_over = -3; s.space = 1.0; s.ride = {"Verse 1": -1, "Verse 4, the lights go": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, piano ballad, warm, storyteller, full voice"; s.wet = .2
