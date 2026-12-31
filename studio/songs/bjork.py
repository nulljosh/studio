from band import Song, track, kit
# A potato in the kitchen drawer has put out a hand. Eight strings, a choir, bells and a beat that walks in threes like something with too many legs. It ends up on the table with butter, all but one.
M1 = {"K": "x.....o...x....." "x..o......x..o..", "X": "...x..x.......x." "......x..x......", "s": "xoxxoxoxxoxxoxox" "oxxoxxoxoxrxoxox"}
D1 = {"K": "x..x..x.x..x..x." "x..x..x...x..x.." "x..x..x.x..x..x." "x..x..x.x.x.x...", "S": "......X.......g." "......X......X.." "......X.......g." "......X...g.X.X.", "s": "x.xx.xx.x.xx.xx." "x.xx.xx.x.xrx.t."}
D2 = {"K": "X..x..X.X..x..X." "X..x..X...X..x.x" "X..x..X.X..x..X." "X..x..X.X.x.X.x.", "S": "....g.X..g....X." "......X..g...X.." "....g.X..g....X." "......X...r.X.t.", "L": "......X.......X." "......X.......X.", "3": "x..x..x.x..x..x." "x..x..x...x..x..", "O": "..............x." "................", "H": "xoxoxoxoxoxoxoxo"}
D3 = {**D2, "1": "................" "...........x.x.." "................" "........x.x..x..", "H": "xxoxxoxxxxoxxoxx" "xxoxxoxxrxoxtxox"}
FILL = {"K": "X..x..X.X.......", "S": "......X.g.r.t.q.", "3": "x..x..x.x..x.xxx"}; STOP = {"K": "x..x..x.........", "S": "......X."}
VC, CC, BC = "Fmaj7#11 | G6 | Am9 | Em7 | Fmaj7#11 | G6 | Dm9 | Em7", "Fmaj9 | Cmaj7/E | Dm9 | Bbmaj7#11 | Fmaj9 | Cmaj7/E | Dm9 | Am9", "Dbmaj7#11 | Cm7 | Bbm9 | Fm9 | Dbmaj7#11 | Cm7 | Bbm9 | C7sus4"
V1 = """r:.5 A4:.5 E5:.5 E5:.25 C5:.25 B4:1 C5:.25 C5:.25 F5:.5 | r:.5 D5:.25 D5:.25 B4:.5 D5:.25 G4:.25 G5:1.5 D5:.5 | E5:.25 E5:.25 C5:.5 B4:.5 C5:.5 r:.5 C5:.25 B4:.25 A5:1 | r:.5 G4:.25 G4:.25 B4:.5 D5:.5 B4:.5 E5:1.5 |
 C6:1 r:.5 A5:.25 A5:.25 F5:.25 E5:.25 C5:.5 E5:.5 C5:.5 | D5:.75 B4:.25 D5:.5 G5:.5 D5:.5 E5:1 r:.5 | r:.25 D5:.25 F5:.25 D5:.25 A5:.5 F5:.25 E5:.25 F5:.5 E5:.25 C5:.25 A4:1 | r:.25 B4:.25 B4:.25 D5:.25 B4:.25 D5:.25 E5:.5 D5:.25 D5:.25 G5:1.5"""
V2 = """r:.5 C5:.5 A5:.5 F5:.25 E5:.25 C5:1 B4:.25 C5:.25 A4:.5 | r:.5 G4:.25 B4:.25 D5:1 B4:.25 D5:.25 G5:.5 E5:1 | C5:.25 C5:.25 E5:.5 C5:.25 A5:.5 G5:.25 E5:.5 C5:.25 B4:.25 E5:1 | r:.5 B4:.25 B4:.25 G5:.5 D5:.25 B4:.25 E5:.75 D5:.25 B4:1 |
 r:.5 C5:.5 C6:.5 A5:.25 F5:.25 E5:.25 E5:.25 A5:1 F5:.5 | r:.5 D5:.5 G5:1 E5:.25 D5:.25 B4:.5 D5:1 | D5:.25 D5:.25 A5:.5 F5:1 E5:.25 E5:.25 C6:.5 A5:1 | r:.5 B4:.25 D5:.25 G5:.5 E5:.25 D5:.25 B5:1.5 r:.5"""
V3 = """r:.25 A4:.25 C5:.25 E5:.25 C5:.25 C5:.25 B4:.5 A5:.5 F5:.5 E5:1 | r:.5 D5:.25 D5:.25 B5:1 G5:.25 E5:.25 D5:1 r:.5 | r:.5 E5:.5 C6:.5 r:.25 G5:.25 B5:.5 G5:.25 E5:.25 A5:1 | r:.5 B4:.5 E5:.5 G5:1 D5:.25 B4:.25 E5:1 |
 r:.5 C5:.25 F5:.25 E5:.25 C5:.25 A5:.5 F5:.5 E5:.5 C6:.5 A5:.5 | D5:.5 G5:.5 E5:.5 D5:.5 G5:.5 B5:1 r:.5 | D5:.25 F5:.25 A5:.5 F5:.25 E5:.25 A5:.5 F5:.5 r:.25 D5:.25 C6:.5 A5:.5 | B4:1 D5:.25 D5:.25 E5:.5 B4:.5 G4:1.5"""
C1 = """A5:1.5 G5:.5 F5:.5 G5:.5 C6:1 | B4:.5 G5:1 r:.5 C5:.5 E5:1.5 | r:.5 D5:.25 F5:.25 A5:1 F5:.25 E5:.25 F5:.25 D5:.25 C6:1 | A4:.5 F5:1 r:.5 D5:.5 E5:1.5 |
 C6:1.5 G5:.5 A5:.5 C6:.5 F5:1 | E5:.5 C6:1 r:.5 G5:.5 B5:1.5 | r:.5 D5:.25 F5:.25 A5:.5 F5:.25 A5:.25 F5:.5 E5:.25 D5:.25 A5:1 | E5:.5 B5:3 r:.5"""
C2 = """C6:1.5 A5:.5 E5:.5 G5:.5 A5:1 | G5:.5 B5:1 r:.5 E5:.5 C6:1.5 | r:.5 F5:.25 A5:.25 C6:1 A5:.25 F5:.25 E5:.25 D5:.25 A5:1 | D5:.5 A5:1 r:.5 F5:.5 D6:1.5 |
 A5:1.5 C6:.5 A5:.5 G5:.5 C6:1 | C6:.5 E5:1 r:.5 B5:.5 G5:1.5 | r:.5 F5:.25 A5:.25 D6:.5 C6:.25 A5:.25 F5:.5 E5:.25 F5:.25 C6:1 | G5:.5 C6:3 r:.5"""
C3 = """r:.5 A5:1 C6:.5 A5:.5 F5:.5 C6:1 | r:.5 E5:.5 B5:1 r:.5 G5:.5 C6:1 | D5:.25 E5:.25 F5:.5 A5:.5 r:.25 D5:.25 F5:.25 A5:.5 C6:.25 D6:1 | r:.5 D5:.5 A5:1 r:.5 F5:.5 Bb5:1 |
 r:.5 C6:1 A5:.5 C6:.5 A5:.5 G5:1 | r:.5 B5:.5 E5:1 r:.5 B5:.5 C6:1 | D5:.25 E5:.25 A5:.5 D6:.25 C6:.25 A5:.5 F5:.5 E5:.25 A5:.25 F5:1 | A5:1 C6:2.5 r:.5"""
BR = "Ab5:.5 F5:.5 G5:1 F5:.5 C5:1 r:.5 | r:1 G4:.5 Bb4:.5 Eb5:1 C5:1 | F5:.5 Db5:.5 C5:1 Db5:.5 Bb4:1 r:.5 | r:1 C5:.5 Eb5:.5 G5:1.5 r:.5 | r:.5 F5:.5 Ab5:.5 G5:.5 C6:1 Ab5:1 | G5:.5 Eb5:.5 C5:.5 Bb4:1.5 r:1 | r:.5 Bb4:.5 C5:.5 F5:.5 Db5:.5 Ab5:1.5 | G5:1 F5:1 C6:1.5 r:.5"
HP = """F4:.25 A4:.25 C5:.25 E5:.25 B5:.5 r:1 A4:.25 C5:.25 E5:.25 A5:.75 | G4:.25 B4:.25 D5:.25 E5:.25 G5:.5 r:2.5 | A4:.25 C5:.25 E5:.25 G5:.25 B5:.5 r:1 E5:.25 G5:.25 C6:.25 B5:.75 | E4:.25 G4:.25 B4:.25 D5:.25 G5:.5 r:2.5 |
 C5:.25 E5:.25 F5:.25 A5:.25 C6:.5 r:1 B5:.25 A5:.25 F5:.25 E5:.75 | B4:.25 D5:.25 E5:.25 G5:.25 B5:.5 r:2.5 | D5:.25 F5:.25 A5:.25 C6:.25 E6:.5 r:1 C6:.25 A5:.25 F5:.25 D5:.75 | B5:.25 G5:.25 E5:.25 D5:.25 B4:.5 r:2.5"""
S1 = """E4:.75' E4:.75' A4:.5' E4:.75' E4:.75' C5:.5' | D4:.75' D4:.75' G4:.5' B4:2 | E4:.75' G4:.75' C5:.5' E4:.75' G4:.75' B4:.5' | D4:.75' G4:.75' B4:.5' E5:2 | A4:.75' A4:.75' C5:.5' E5:.75' C5:.75' A4:.5' | G4:.75' B4:.75' D5:.5' E5:2 | F4:.75' A4:.75' D5:.5' C5:.75' A4:.75' F4:.5' | G4:.75' B4:.75' D5:.5' G5:2"""
S2 = """C5:.75 F5:.75 A5:.5 C6:.75 A5:.75 G5:.5 | E5:.75 G5:.75 B5:.5 C6:2 | F5:.75 A5:.75 D6:.5 C6:.75 A5:.75 F5:.5 | D5:.75 F5:.75 A5:.5 E6:2 | A5:.75 C6:.75 E6:.5 F6:.75 E6:.75 C6:.5 | B5:.75 G5:.75 E5:.5 G5:2 | D6:.75 C6:.75 A5:.5 F5:.75 A5:.75 D6:.5 | C6:.75 B5:.75 A5:.5 E6:2"""
s = Song("Something in the Kitchen Drawer", 84, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Choir", 52, pan=.25, mix=-6), "st": track("Strings", 48, pan=-.2, mix=-4), "s2": track("High Strings", 48, pan=.3, mix=-7), "vb": track("Bells", 11, pan=.4, mix=-6), "hn": track("Horns", 60, pan=-.3, mix=-6),
    "or": track("Church Organ", 18, mix=-12), "pd": track("Pad", 89, mix=-12), "bs": track("Deep Synth", 39, mix=3), "dr": kit("Roots Kit", -5, gm=25)}, swing=.02, seed=1965, by="In the spirit of Björk")
B1 = "0:3:R! 3:3:R 6:2:5 8:3:R 11:5:O || 0:6:R! 6:2:R 10:3:5 13:3:A || 0:3:R! 3:3:5 6:2:R 8:3:3 11:5:R || 0:6:R! 6:2:5 8:3:7 11:5:R"; B2 = "0:3:R! 3:3:O 6:2:R 8:3:5 11:3:R 14:2:O || 0:3:R! 3:3:R 6:4:5 10:3:3 13:3:A || 0:3:R! 3:3:O 6:2:7 8:3:R 11:3:5 14:2:R || 0:3:R! 3:3:R 6:4:O 10:3:5 13:3:A"
s.sec("The drawer", "Fmaj7#11 | G6 | Am9 | Em7", drums=M1, lead=("vb", " | ".join(HP.split("|")[:4]), 0, 74, False), hold=[("pd", 4, 52, 72, 56)], vel=.78)
s.sec("Verse 1", VC, drums=M1, fill=STOP, bass="0:11:R || 0:14:R", lead=[("vb", HP, 0, 58, False), ("ld", V1)], hold=[("pd", 4, 52, 72, 54)], vel=.84, words="""I opened the drawer for the string
And there was a potato
It had been in there since the spring
It had put out a hand
White, and a little bit purple
Feeling along the wood
Nobody told it the window was there
It was going the way that it could""")
HOOK = "Oh, which way is up?\nIt knows, it knows\nWith no eyes and a hundred eyes\nIt goes, it goes\nOh, which way is up?\nIt knows, it knows\nIn between the scissors and the tape\nIt grows"
s.sec("Chorus 1", CC, drums=D1, fill=FILL, bass=B1, lead=[("st", S1.replace("E4:.75' E4:.75' A4:.5' E4:.75' E4:.75' C5:.5'", "F4:.75' A4:.75' C5:.5' E5:.75' C5:.75' A4:.5'").replace("D4:.75' D4:.75' G4:.5' B4:2", "E4:.75' G4:.75' C5:.5' E5:2").replace("E4:.75' G4:.75' C5:.5' E4:.75' G4:.75' B4:.5'", "D4:.75' F4:.75' A4:.5' E5:.75' D5:.75' C5:.5'").replace("D4:.75' G4:.75' B4:.5' E5:2", "D4:.75' F4:.75' Bb4:.5' D5:2").replace("G4:.75' B4:.75' D5:.5' E5:2", "G4:.75' B4:.75' E5:.5' C5:2").replace("G4:.75' B4:.75' D5:.5' G5:2", "A4:.75' C5:.75' E5:.5' G5:2"), 0, 82, False), ("ld", C1)], hold=[("bv", 4, 55, 76, 66)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B1, lead=[("st", S1, 0, 70, False), ("vb", "r:4 | r:3 B5:.25 G5:.75 | r:4 | r:3 D5:.25 G5:.75 | r:4 | r:3 D6:.25 B5:.75 | r:4 | r:3 E5:.25 B5:.75", 0, 62, False), ("ld", V2)], vel=.9, words="""I sat on the floor in my coat
I was late, I was late for the boat
It had pushed a thimble out of the way
It had lifted a battery
I turned it round in the morning
By night it had turned back
I said, all right, I said, all right
And I cleared it a track""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=B2, lead=[("s2", S2, 0, 74, False), ("hn", "F4:2 A4:2 | E4:4 | D4:2 F4:2 | Bb3:4 | A4:2 F4:2 | G4:4 | F4:2 A4:2 | E4:4", 0, 76, False), ("ld", C2)], hold=[("bv", 4, 55, 77, 74)], vel=1.04, crash=True, words=HOOK)
s.sec("Everything has a handle", BC, lead=("ld", BR), bass="0:14:R", hold=[("or", 4, 52, 73, 66), ("bv", 3, 53, 72, 52)], vel=.74, words="""All of my things here have a handle
All of my things here have a plug
And this had nothing, nothing at all
And it gave the whole drawer a tug""")
s.sec("Legs", "Fmaj9 | Cmaj7/E | Dm9 | Bbmaj7#11 | Fmaj9 | Cmaj7/E | Dm9 | Am9", drums=D3, fill=STOP, bass=B2, lead=[("s2", "C6:1.5 A5:1.5 G5:1 | B5:1.5 E5:1.5 G5:1 | A5:1.5 F5:1.5 E5:1 | D5:1.5 F5:1.5 A5:1 | E6:1.5 C6:1.5 A5:1 | C6:1.5 B5:1.5 G5:1 | F5:1.5 A5:1.5 D6:1 | E6:1.5 C6:1.5 B5:1", 0, 86), ("st", S1.replace("G4", "A4").replace("B4:2", "C5:2").replace("D4", "E4").replace("E4:.75' A4:.75' B4:.5' E5:2", "D4:.75' F4:.75' A4:.5' D5:2"), 0, 72, False), ("hn", "r:2 C5:1.5 A4:.5 | G4:3 r:1 | r:2 D5:1.5 A4:.5 | F4:3 r:1 | r:2 A4:1.5 C5:.5 | E5:3 r:1 | r:2 F4:1.5 A4:.5 | C5:3 r:1", 0, 84, False)], vel=1.02, crash=True)
s.sec("Verse 3", VC, drums=M1, fill=FILL, bass="0:6:R 6:8:5 || 0:14:R", lead=[("vb", HP.replace("B5:.5 r:1 A4:.25 C5:.25 E5:.25 A5:.75", "A5:.5 r:1 E5:.25 C5:.25 B4:.25 A4:.75"), 0, 60, False), ("ld", V3)], hold=[("pd", 4, 52, 72, 60), ("st", 3, 55, 74, 50)], vel=.86, words="""So I've got it in a bucket now
On the step by the door
There's leaves as big as my ear
I'm not late anymore
I dug with my fingers in August
I counted up to ten
I put nine on the table with butter
One in the drawer again""")
s.sec("Chorus 3", CC, drums=D3, fill=FILL, bass=B2, lead=[("s2", S2.replace("C5:.75 F5:.75 A5:.5", "E5:.75 G5:.75 C6:.5"), 0, 82, False), ("hn", "A4:2 C5:2 | G4:4 | F4:2 A4:2 | D5:4 | C5:2 A4:2 | B4:4 | A4:2 D5:2 | C5:4", 0, 84, False), ("ld", C3)], hold=[("bv", 4, 57, 79, 84), ("or", 4, 50, 72, 62)], vel=1.09, crash=True, words=HOOK)
s.sec("One in the dark", "Fmaj7#11 | G6 | Am9 | Fmaj9", drums={"s": "x.o..x..o.x..o.."}, lead=[("vb", " | ".join(HP.split("|")[4:7] + ["F5:.5 A5:.5 C6:3"]).replace("D5:.25 F5:.25 A5:.25 C6:.25 E6:.5", "C5:.25 E5:.25 G5:.25 B5:.25 E6:.5").replace("C6:.25 A5:.25 F5:.25 D5:.75", "C6:.25 A5:.25 E5:.25 C5:.75"), 0, 62, False), ("ld", "r:1 A5:1 E5:1.5 r:.5 | r:4 | r:1 C6:1 B5:1.5 r:.5 | r:4")], hold=[("bv", 4, 55, 74, 54)], vel=.72, words="It knows\nIt knows")
s.end("Fmaj9", ("vb", "st"), 6)
s.own_drums = True; s.drums_over = -1; s.space = 1.2; s.ride = {"Everything has a handle": -1, "Chorus 3": 1}
s.feel = "pop"; s.tag = "singing, wide leaps, wild, childlike, full of wonder"; s.wet = .2
