from band import Song, track, kit
# A man on a bus bench who won't quite ask. Horns say what he can't.
D1 = {"K": "x.......x.x.....", "X": "....x.......x...", "H": "x.o.x.o.x.o.x.o."}
D2 = {"K": "x.......x.x....." "x..x....x.....x." "x.......x.x....." "x..x....x.x.....", "S": "....X.......X..." "....X..g....X..." "....X.......X..g" "....X..g....X.g.", "H": "x.o.x.o.x.o.x.o.", "T": "....x.......x..."}
D3 = {**D2, "R": "x.x.x.x.x.x.x.x.", "H": "................"}
FILL = {"K": "x.......x.......", "S": "....X...xxXXXxXX", "1": "........x......."}
VC, CC, BC = "G | B7 | C | A7 | G | E7 | A7 D7 | G", "C | G | C | G | B7 | Em | A7 | D7", "Em | Bm7 | C | G | Em | A7 | Cm6 | D7"
V1 = """r:1 D4:.5 E4:.5 G4:1.5 B4:.5 | A4:1 F#4:2 r:1 | r:.5 E4:.5 G4:.5 C5:.5 B4:1 G4:1 | E4:2.5 r:1.5 | r:1 D4:.5 G4:.5 B4:1.5 D5:.5 | D5:1 B4:.5 G#4:.5 E4:1 r:1 | C#5:1 A4:1 C5:.5 A4:.5 F#4:1 | G4:3 r:1"""
V2 = """D5:1.5 B4:.5 G4:1 r:1 | r:.5 B4:.5 D#5:.5 B4:.5 F#4:2 | E5:1 D5:.5 C5:.5 G4:1 E4:1 | r:1 C#5:.5 E5:.5 A4:2 | B4:.5 D5:.5 G5:1.5 D5:.5 B4:1 | E5:.5 D5:.5 B4:1 G#4:1 r:1 | A4:.5 C#5:.5 E5:1 D5:.5 C5:.5 A4:1 | B4:1 G4:2 r:1"""
V3 = """r:.5 G4:.5 B4:.5 D5:.5 E5:.5 D5:.5 B4:1 | A4:.5 B4:1.5 D#5:1 r:1 | G5:1.5 E5:.5 C5:1 G4:1 | A4:.5 C#5:.5 E5:2 r:1 | r:.5 D5:.5 G5:1 F5:.5 D5:.5 B4:1 | G#4:.5 B4:.5 E5:2 r:1 | E5:1 C#5:1 F#5:1 D5:1 | G5:1.5 D5:.5 B4:1 r:1"""
C1 = """G5:1.5 E5:.5 C5:1 E5:1 | D5:2 B4:1 r:1 | G5:1 A5:.5 G5:.5 E5:1 C5:1 | D5:.5 B4:.5 D5:2 r:1 | F#5:1.5 D#5:.5 B4:1 D#5:1 | E5:1 G5:1 B5:1 r:1 | A5:1 G5:.5 E5:.5 C#5:1 E5:1 | F#5:2 A5:1 r:1"""
C2 = """E5:.5 G5:.5 C6:1.5 G5:.5 E5:1 | B5:1 G5:.5 D5:.5 B4:1 r:1 | C5:.5 E5:.5 G5:1 C6:1 A5:1 | B5:1.5 A5:.5 G5:1 r:1 | B5:1 A5:.5 F#5:.5 D#5:1 F#5:1 | G5:1.5 F#5:.5 E5:1 r:1 | E5:.5 G5:.5 A5:1.5 G5:.5 E5:1 | D5:1 F#5:1 C6:1 A5:1"""
BR = """B4:1 G4:.5 E4:.5 G4:2 | A4:1 F#4:.5 D4:.5 B4:1 r:1 | C5:1 E5:1.5 D5:.5 C5:1 | B4:1 D5:2 r:1 | E5:.5 E5:.5 G5:1 E5:1 B4:1 | C#5:1 E5:.5 G5:.5 A5:2 | G5:1.5 Eb5:.5 C5:1 Eb5:1 | D5:1 F#5:1 A5:2"""
HA = "r:3 D5:.5 B4:.5 | r:2 D#5:1 F#5:1 | r:4 | r:2.5 E5:.5 C#5:1 | r:4 | r:2 G#4:.5 B4:.5 D5:1 | r:4 | r:1 B4:.5 D5:.5 G5:2"
HB = "r:4 | r:2 G5:.5 F#5:.5 D5:1 | r:4 | r:2 D5:.5 G5:.5 B5:1 | r:4 | r:2.5 B4:.5 E5:1 | r:4 | r:2 F#5:.5 A5:.5 C6:1"
END = """G5:1 A5:.5 G5:.5 E5:1 D5:1 | r:.5 D5:.5 G5:.5 B5:.5 G5:2 | C6:1.5 B5:.5 G5:1 E5:1 | D5:1 E5:.5 G5:.5 B4:2 | G5:.5 G5:.5 E5:.5 G5:.5 C6:2 | B5:1 D6:1 B5:.5 G5:.5 D5:1 | E5:1 G5:1 C6:1 E6:1 | D6:2 B5:1 G5:1"""
BA = "0:3:R 4:2:3 6:2:5 8:3:O 12:2:6 14:2:5 || 0:3:R 3:3:R 8:2:5 10:2:7 12:4:O || 0:4:R 4:2:5 6:2:6 8:4:5 12:2:3 14:2:2 || 0:3:R 4:4:3 8:2:5 10:2:3 12:2:R 14:2:A"
BB = "0:2:R 2:2:R 4:2:3 6:2:5 8:2:6 10:2:5 12:2:3 14:2:R || 0:3:R 3:3:5 6:2:6 8:4:O 12:2:5 14:2:A || 0:2:R 2:2:3 4:4:5 8:2:R 10:2:O 12:4:6 || 0:2:O 2:2:7 4:2:5 6:2:3 8:4:R 12:2:2 14:2:A"
s = Song("Save Me the Window Seat", 88, {
    "ld": track("Saxophone", 66, mix=0), "tp": track("Trumpets", 56, pan=.3, mix=-3), "tb": track("Trombones", 57, pan=-.3, mix=-5), "gt": track("Clean Guitar", 27, pan=-.45, mix=-4),
    "or": track("Organ", 16, pan=.35, mix=-9), "pn": track("Piano", 0, pan=.15, mix=-5), "bs": track("Bass", 33, mix=2), "dr": kit("Roots Kit", 0, gm=0)}, swing=.1, seed=1967, by="In the spirit of Otis Redding")
G1, G2 = [("gt", ". 1 2 3 . 2 1 3 || R 3 2 1 . 3 1 2 || . 2 3 1 . 1 2 3 || R 2 1 3 . 3 2 1", 3)], [("gt", "....d.......d.u.")]; PN = [("pn", "x...x...x...x...", 3, 60, 77), ]
s.sec("Intro", "G | B7 | C | D7", drums=D1, bass=BA, pick=G1, lead=("tp", "B4:1 D5:1 G5:2 | F#5:1 D#5:1 B4:2 | C5:1 E5:1 G5:1 E5:1 | D5:3 r:1", 0, 78, False), hold=[("tb", 2, 48, 62, 64)], vel=.88)
s.sec("Verse 1", VC, drums=D1, bass=BA, pick=G1, hold=[("or", 3, 55, 72, 52)], lead=("ld", V1), vel=.86, words="""There's a two-fifteen to nowhere
And I've got the fare in change
I've been sitting on this bench so long
The pigeons know my name""")
s.sec("Verse 2", VC, drums=D1, bass=BA, pick=G1, comp=PN, hold=[("or", 3, 55, 72, 56)], lead=[("tp", HA, 0, 66, False), ("ld", V2)], vel=.92, words="""I ain't asking you to love me
I ain't asking you to stay
I'm just asking if you're getting on
And which way you're facing""")
HOOK = "Save me the window seat, baby\nI want to watch it all go by\nSave me the window seat, maybe\nYou could sit there by my side"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=BB, strum=G2, comp=PN, hold=[("tb", 3, 48, 67, 70), ("or", 3, 57, 74, 60)], lead=[("tp", HB, 0, 76, False), ("ld", C1)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 3", VC, drums=D2, bass=BA, pick=G1, comp=PN, hold=[("or", 3, 55, 72, 56)], lead=[("tp", HA, 0, 70, False), ("ld", V3)], vel=.94, words="""Now I've got one good suit, darling
And I've got one good knee
And I've got a sandwich cut in half
In case you're hungry""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=BB, strum=G2, comp=PN, hold=[("tb", 3, 48, 67, 74), ("or", 3, 57, 74, 62)], lead=[("tp", HB, 0, 80, False), ("ld", C2)], vel=1.03, crash=True, words=HOOK)
s.sec("Bridge", BC, drums=D1, fill=FILL, bass="0:7:R 8:6:5 14:2:A", comp=PN, hold=[("or", 3, 55, 74, 66)], lead=("ld", BR), vel=.88, words="""And if the driver asks me
I'll tell him, I don't mind
I would ride it to the ocean
But I'd come back, you'd find""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, bass=BB, strum=G2, comp=PN, hold=[("tb", 3, 48, 67, 80), ("or", 3, 57, 76, 68)], lead=[("tp", HB + " | " + HB.replace("G5:.5 F#5:.5 D5:1", "D6:.5 B5:.5 G5:1").replace("D5:.5 G5:.5 B5:1", "B5:.5 G5:.5 D5:1").replace("B4:.5 E5:1", "G5:.5 B5:1"), 0, 84, False), ("ld", C1 + " | " + C2)], vel=1.08, crash=True, words=HOOK + "\n" + HOOK)
s.sec("Outro", "C | G | C | G | C | G | C | G", drums=D2, bass=BB, strum=G2, comp=PN, hold=[("tb", 3, 48, 67, 70), ("or", 3, 57, 74, 60)], lead=("ld", END), vel=1.0, words="(nearly shouting) Move over now")
s.end("G6", ("pn", "or"), 5)
s.own_drums = True; s.drums_over = -2; s.space = .8; s.ride = {"Bridge": -1, "Chorus 3": 1}
