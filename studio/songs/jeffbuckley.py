from band import Song, track, kit
# A blue button that came off her sleeve on the way out, and what he finally does with it. One clean guitar in slow sixes, a voice that starts in the kitchen and ends on the roof, then goes back in and does up its shirt.
D1 = {"R": "x...x.x...x." "x...x.x.x.x.", "X": "......x.....", "K": "x..........." "x.......x..."}
D2 = {"K": "x....x....x." "x...x.....x.", "S": "......X....." "......X...g.", "R": "x.x.x.x.x.x.", "C": "x..........." "............" "............" "............"}
D3 = {"K": "x...xx..x.x." "x..xx...x...", "S": "......X...g." "..g...X.....", "O": "x...x...x...", "C": "x..........." "............", "2": "............" "..........x.", "3": "............" "...........x"}
TOMS = {"3": "x.....x.....", "2": "....x.....x." "....x...x.x.", "K": "x...........", "C": "o..........." "............" "............" "............"}
SOFT = {"K": "x...........", "R": "x.....x.....", "P": "......x....."}
FILL = {"K": "x.....x.....", "S": "......X.XXXX", "1": "xx..........", "2": "..xx........", "3": "....xx......"}
VC, CC, QC = "Bm9 | Gmaj7 | D/F# | Em9 | Bm9 | Gmaj7 | Em9 | F#7", "D | A/C# | Gmaj7 | Gm6 | D | A/C# | Em7 | F#7", "Bm9 | Gmaj7 | D/F# | Em9 | Bm9 | Gmaj7 | A7sus4 | D"
BC = "Bm | A | G | F#7 | Em7 | Gmaj7 | A7sus4 | A7 | Bm | A/C# | D | Em7 | Gmaj7 | Gm6 | F#7sus4 | F#7"
V1 = """r:.5 F#4:.5 B4:.5 A4:.5 F#4:.5 A4:.5 | B4:.5 A4:.5 D5:1 B4:.5 r:.5 | r:.5 A4:.5 A4:.5 D5:.5 F#5:1 | E5:.5 D5:.5 B4:1 r:1 | r:.5 C#5:.5 D5:.5 C#5:.5 B4:.5 F#4:.5 | G4:.5 A4:.5 B4:1 F#4:.5 r:.5 | r:.5 G4:.5 B4:.5 A4:.5 F#4:1 | E4:1 C#4:1.5 r:.5"""
V2 = """r:.5 B4:.5 D5:.5 D5:.5 F#5:.5 E5:.5 | D5:.5 B4:.5 D5:1 B4:.5 r:.5 | r:.5 A4:.5 F#5:.5 E5:.5 D5:.5 A4:.5 | B4:.5 G4:1.5 r:1 | F#5:.5 F#5:.5 A5:.5 F#5:.5 D5:.5 F#5:.5 | G5:1 D5:1 B4:.5 r:.5 | E5:.5 E5:.5 G5:.5 F#5:.5 E5:.5 D5:.5 | C#5:2 r:1"""
V3 = """r:.5 F#4:.5 B4:.5 C#5:.5 D5:.5 B4:.5 | D5:.5 B4:.5 F#5:1 D5:.5 r:.5 | r:.5 D5:.5 A5:.5 F#5:.5 D5:.5 E5:.5 | F#5:.5 B4:1.5 r:1 | r:.5 B4:.5 F#5:.5 F#5:.5 D5:.5 C#5:.5 | B4:1 D5:1 B4:.5 r:.5 | r:.5 B4:.5 G5:.5 F#5:.5 E5:1 | A#4:.5 C#5:.5 F#4:1.5 r:.5"""
V4 = """r:.5 F#4:.5 B4:.5 A4:.5 F#4:.5 B4:.5 | D5:.5 D5:.5 B4:1 F#4:.5 r:.5 | A4:1 D5:1 F#5:.5 D5:.5 | E5:.5 B4:1.5 r:1 | r:.5 B4:.5 D5:.5 C#5:.5 B4:.5 F#4:.5 | G4:.5 B4:.5 F#5:1 D5:.5 r:.5 | E5:1 D5:1 A4:.5 G4:.5 | F#4:.5 A4:2 r:.5"""
C1 = """F#5:.5 F#5:.5 A5:2 | E5:2 r:1 | r:.5 B4:.5 D5:.5 D5:.5 F#5:.5 D5:.5 | G5:1 E5:.5 D5:1 r:.5 | F#5:.5 A5:.5 D6:2 | C#6:2 r:1 | B4:.5 B4:.5 G5:.5 F#5:.5 E5:.5 D5:.5 | C#5:2 r:1"""
CM = """A5:.5 F#5:.5 D6:2 | A5:2 r:1 | r:.5 D5:.5 G5:.5 B5:.5 F#5:.5 G5:.5 | Bb5:1 G5:.5 E5:1 r:.5 | A5:.5 D6:.5 F#5:2 | E5:2 r:1 | G5:.5 G5:.5 B5:.5 G5:.5 E5:.5 G5:.5 | A#5:2 r:1"""
C2 = """A5:.5 A5:.5 D6:2 | C#6:2 r:1 | r:.5 D5:.5 G5:.5 F#5:.5 D5:.5 F#5:.5 | Bb5:1 G5:.5 E5:1 r:.5 | F#5:.5 A5:.5 D6:2 | A5:2 r:1 | r:.5 B4:.5 G5:.5 E5:.5 D5:1 | E5:.5 C#5:2 r:.5"""
AH = """r:1 F#4:.5 B4:1.5 | C#5:1 E5:2 | D5:1.5 B4:.5 G5:1 | F#5:2.5 r:.5 | G5:1.5 F#5:.5 E5:1 | D5:1 F#5:2 | E5:1 A5:2 | G5:1 E5:1 C#5:1 | B5:2 A5:.5 F#5:.5 | A5:1 E5:2 | F#5:1 A5:1 D6:1 | B5:2 G5:1 | D6:1.5 B5:.5 F#5:1 | Bb5:1 G5:1 E5:1 | F#5:1 B5:2 | A#5:3"""
OUT = """r:1 A5:.5 F#5:1.5 | r:1 B5:1 F#5:1 | A5:1.5 E5:.5 C#5:1 | D5:2.5 r:.5 | r:1 D6:1.5 A5:.5 | Bb5:1 G5:2 | F#5:1 E5:.5 D5:1.5 | A4:3"""
G1 = """r:1.5 /F#5:.5 /A5:1 | /B5:1.5 /F#5:1.5 | r:3 | /G5:1 /F#5:.5 /B4:1.5 | r:1.5 /C#5:.5 /D5:1 | /F#5:1.5 /D5:1.5 | r:1 /G5:1 /E5:1 | /C#5:1 /A#4:2"""
A2 = J2 = " | ".join(["r:3", "r:1.5 /D5:1.5", "r:3", "r:1.5 /F#5:.5 /B4:1", "r:3", "r:2 /B5:.5 /F#5:.5", "r:3", "r:1.5 /E5:.5 /C#5:1"])
A3 = " | ".join(["r:3", "r:2 /E5:1", "r:3", "r:2 /Bb5:.5 /G5:.5", "r:3", "r:2 /A5:.5 /C#6:.5", "r:3", "r:1.5 /F#5:.5 /A#5:1"])
s = Song("One Blue Button", 90, {
    "ld": track("The Tune", 54, mix=1), "bv": track("Himself, Higher", 53, pan=.25, mix=-7), "cl": track("Clean Guitar", 27, pan=-.2, mix=0), "g1": track("Loud Guitar", 29, pan=-.55, mix=-5), "so": track("Bottleneck", 28, pan=.35, mix=-6), "or": track("Harmonium", 18, pan=.2, mix=-10),
    "st": track("Strings", 48, pan=.1, mix=-8), "bs": track("Bass", 33, mix=1), "dr": kit("Portland Kit", 0, gm=8)}, swing=.03, meter=3, seed=1994, by="In the spirit of Jeff Buckley")
PK = [("cl", "R 3 2 1 2 3 || R 2 3 1 3 2 || R 3 1 2 1 3 || R 2 1 3 2 1", 0)]; PK2 = [("cl", "R 3 2 1+2 3 2 || R 3 2 1 2 1+3 || R 2 3 1+2 3 1 || R 3 1 2 3 1+2", 0)]
BA = "0:4:R 4:2:R 6:4:5 10:2:A || 0:4:R 4:2:5 6:4:O 10:2:5 || 0:6:R 6:3:3 9:3:5 || 0:4:R 4:2:3 6:4:5 10:2:A"
BIG = [("g1", "D...D.D..uD." "D...D.D.u.Du")]
s.sec("Kitchen", VC, pick=PK, lead=("so", G1, 0, 58, False), vel=.7)
s.sec("Verse 1", VC, pick=PK, bass="0:11:R", lead=("ld", V1), vel=.78, words="""It came off the night you were leaving
You'd caught your sleeve on the door
I heard it roll under the stove and
Go round, and round once more""")
s.sec("Verse 2", VC, pick=PK2, drums=D1, fill=FILL, bass=BA, lead=[("so", A2, 0, 54, False), ("ld", V2)], hold=[("or", 3, 54, 71, 54)], vel=.85, words="""I found it in March with a ruler
A match and a crust of bread
One blue button with four small windows
And a quarter inch of thread""")
HOOK = "One blue button\nSomewhere your sleeve is open wide\nOne blue button\nDoes the wind get up inside?"
CH = dict(bass=BA, pick=PK2, harm=("bv", 78), crash=True)
s.sec("Chorus 1", CC, drums=D2, fill=FILL, lead=("ld", C1), hold=[("st", 4, 55, 76, 70)], vel=1.0, words=HOOK, **CH)
s.sec("Between", "Bm9 | Gmaj7 | Em9 | F#7", pick=PK, drums=SOFT, bass="0:11:R", lead=("so", "/F#5:2 /D5:1 | /B4:3 | r:1 /G5:1 /B5:1 | /A#5:1.5 /C#5:1.5", 0, 68, False), vel=.78)
s.sec("Verse 3", VC, pick=PK2, drums=D1, fill=FILL, bass=BA, lead=[("so", A2.replace("/D5:1.5", "/A5:1.5").replace("/B5:.5 /F#5:.5", "/D5:.5 /B4:.5"), 0, 54, False), ("ld", V3)], hold=[("or", 3, 54, 71, 58)], vel=.88, words="""I've carried it in every jacket
I've paid a man with it, twice
He held it up to the window
He gave it back. He was nice""")
s.sec("Chorus 2", CC, drums=D3, fill=FILL, strum=BIG, lead=[("so", A3, 0, 62, False), ("ld", CM)], hold=[("st", 4, 55, 77, 76)], vel=1.05, words=HOOK, **CH)
s.sec("Up on the roof", BC, drums=TOMS, fill=FILL, bass=BA, pick=PK2, strum=[("g1", "............" * 4 + "D..........." * 4 + "D.....D....." * 4 + "D...D.D..uD." * 4)], lead=[("st", " | ".join(["D4:3", "E4:3", "D4:3", "C#4:3", "B4:3", "A4:3", "G4:3", "E4:3", "D5:3", "C#5:3", "F#5:3", "G5:3", "F#5:1.5 D5:1.5", "E5:1.5 Bb4:1.5", "B4:3", "C#5:3"]), 0, 78, False), ("ld", AH)], hold=[("or", 3, 54, 72, 74)], vel=1.02)
s.sec("Verse 4", QC, pick=PK, lead=("ld", V4), hold=[("or", 2, 54, 69, 48)], vel=.7, words="""My mother showed me how you do it
Twice through, and wind it tight
It sits third down on my good shirt now
One blue, and six of white""")
s.sec("Chorus 3", CC + " | " + CC.replace("Em7 | F#7", "Em7 | A7"), drums=D3, fill=FILL, strum=BIG, lead=[("so", " | ".join(["r:3"] * 8) + " | " + A3.replace("/A#5:1", "/G5:1"), 0, 66, False), ("ld", C1 + " | " + C2)], hold=[("st", 4, 55, 79, 80)], vel=1.1, words=HOOK + """
One blue button
I do it up, I comb my hair
One blue button
You'd know it anywhere""", **CH)
s.sec("Does it up", "D | Gmaj7 | A7sus4 | D | Gmaj7 | Gm6 | D | D", pick=PK, bass="0:11:R", drums=SOFT, lead=("ld", OUT), hold=[("st", 3, 55, 74, 56)], vel=.74)
s.end("Dmaj9", ("cl", "or"), 6)
s.own_drums = True; s.drums_over = -3; s.space = 1.2; s.feel = "rock"; s.ride = {"Verse 1": -1, "Verse 4": -1, "Chorus 3": 1}
s.tag = "singing, high tenor, falsetto, hushed to soaring, one electric guitar"; s.wet = .26
