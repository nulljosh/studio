from band import Song, track, kit
# He keeps putting coins in a stranger's parking meter. Three players and a lot of holes: guitar on the off beat, bass that skips the one, busy hats, and a chorus that drives straight.
D1 = {"K": "........x......." "........x.x....." "........x......." "..x.....x.....x.", "X": "....x.......x..." "....x.......x..x", "H": "x.xxx.x.x.xxx.xx" "x.x.xrx.x.xxx.x." "x.xxx.xxx.x.x.xx" "x.x.x.xrx.xxx.x.", "C": "................" "................" "................" "..............o."}
D2 = {"K": "x.....x.x.x....." "x.x.....x.x...x." "x.....x.x.x....." "x..x..x.x.......", "S": "....X.......X..." "....X..g....X..." "....X.......X..." "....X..g....X.x.", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.xrx.", "C": "x..............." "................" "......x........." "................", "O": "................" "..............x."}
D3 = {**D2, "R": "x.x.x.x.x.x.x.x.", "D": "................" "..........x....." "................" "..x............."}
DOWN = {"X": "........x.......", "H": "x...x.x.x...x.xx" "x.x.x...x.xrx...", "K": "x..............." "..........x....."}
FILL = {"K": "x.......x.......", "S": "..x.X.xx..x.X.XX", "1": "............x...", "2": "........xx......", "3": ".............x.."}
STOP = {"K": "x.....x.........", "S": "......X.....rrXX", "C": "......x........."}
VC, CC, BC = "Bm7 | F#m7 | A | Gmaj7 | Bm7 | F#m7 | A | Gmaj7 | Bm7 | Gmaj7 | Em7 | F#m7 | G | A | Bm7 | A", "D | A | Em7 | G | D | A | G | A", "Gmaj7 | F#m7 | Em7 | Em7 | Gmaj7 | F#m7 | Em7 | A"
V1 = """r:1 F#4:.5 A4:.5 B4:.5 A4:.5 D5:.5 B4:.5 | A4:.5 A4:1.5 r:2 | r:1 C#5:.5 C#5:.5 E5:1 C#5:.5 B4:.5 | B4:.5 G4:1.5 r:2 | r:1 D5:.5 D5:.5 F#5:1 D5:.5 B4:.5 | C#5:2 r:2 | r:1 E5:.5 D5:.5 C#5:.5 B4:.5 A4:.5 B4:.5 | B4:.5 D5:.5 G4:1 r:2 |
 r:.5 F#5:.5 F#5:.5 E5:.5 D5:.5 E5:.5 F#5:1 | D5:.5 B4:1.5 r:2 | r:1 E5:.5 D5:.5 B4:1 E5:.5 G5:.5 | F#5:.5 C#5:1.5 r:2 | r:1 D5:.5 D5:.5 G5:.5 F#5:.5 D5:.5 B4:.5 | C#5:.5 E5:1.5 r:2 | r:1 F#5:.5 D5:.5 B4:1 D5:.5 E5:.5 | E5:.5 C#5:1.5 r:2"""
V2 = """r:.5 B4:.5 B4:.5 A4:.5 F#4:.5 A4:.5 B4:.5 A4:.5 | C#5:.5 A4:1.5 r:2 | r:1 A4:.5 B4:.5 C#5:1 E5:.5 D5:.5 | D5:.5 B4:1.5 r:2 | r:1 F#5:.5 E5:.5 D5:.5 B4:.5 A4:.5 B4:.5 | E5:.5 F#5:1.5 r:2 | r:1 C#5:.5 E5:.5 A5:1 E5:.5 C#5:.5 | D5:.5 B4:1.5 r:2 |
 r:1 D5:.5 E5:.5 F#5:1 E5:.5 D5:.5 | F#5:.5 D5:.5 B4:1 r:2 | r:1 G5:.5 E5:.5 D5:.5 B4:.5 G4:.5 B4:.5 | A4:2 r:2 | r:.5 B4:.5 D5:.5 D5:.5 G5:1 D5:.5 B4:.5 | C#5:.5 A4:1.5 r:2 | r:1 D5:.5 F#5:.5 A5:.5 F#5:.5 D5:.5 E5:.5 | C#5:2.5 r:1.5"""
V3 = """r:.5 B4:.5 D5:.5 D5:.5 F#5:1 D5:.5 B4:.5 | A4:.5 F#4:1.5 r:2 | r:1 C#5:.5 E5:.5 A4:1 C#5:.5 B4:.5 | D5:.5 B4:.5 G4:1 r:2 | r:.5 B4:.5 F#5:.5 F#5:.5 D5:.5 E5:.5 F#5:1 | C#5:.5 A4:2.5 r:1 | r:1 E5:.5 E5:.5 C#5:1 A4:.5 B4:.5 | G5:.5 F#5:.5 D5:1 r:2"""
H = "A5:1 F#5:.5 F#5:.5 D5:1 r:1 | E5:1 C#5:.5 C#5:.5 A4:1 r:1 | E5:.5 E5:.5 G5:1 E5:.5 D5:.5 B4:1 | D5:3 r:1"
C1 = H + " | F#5:1 A5:.5 A5:.5 F#5:1 r:1 | C#5:1 E5:.5 E5:.5 A5:1 r:1 | r:.5 B4:.5 D5:.5 D5:.5 G5:.5 F#5:.5 D5:.5 D5:.5 | E5:3 r:1"
C2 = H + " | A5:1 A5:.5 A5:.5 D6:1 r:1 | C#6:1 A5:.5 A5:.5 E5:1 r:1 | r:.5 D5:.5 G5:.5 G5:.5 B5:.5 A5:.5 G5:.5 F#5:.5 | E5:3 r:1"
C3 = "D6:1 A5:.5 A5:.5 F#5:1 r:1 | C#6:1 E5:.5 E5:.5 A5:1 r:1 | G5:.5 G5:.5 B5:1 G5:.5 F#5:.5 E5:1 | G5:3 r:1 | F#5:1 D5:.5 D5:.5 A5:1 r:1 | E5:1 A5:.5 A5:.5 C#6:1 r:1 | r:.5 G5:.5 B5:.5 A5:.5 G5:.5 F#5:.5 D5:.5 E5:.5 | A5:3 r:1"
BR = """r:.5 F#4:.5 B4:.5 B4:.5 D5:1 B4:.5 A4:.5 | F#4:.5 A4:.5 C#5:1 r:2 | r:.5 G4:.5 B4:1 D5:.5 B4:.5 G4:1 | E4:2 r:2 | r:.5 B4:.5 D5:.5 D5:.5 F#5:1 D5:.5 B4:.5 | A4:.5 C#5:.5 E5:1 r:2 | r:1 D5:.5 E5:.5 G5:1 E5:.5 D5:.5 | C#5:.5 E5:2.5 r:1"""
A9 = """F#5:.5 D5:.5 A5:.5 r:.5 F#5:.5 B4:.5 D5:1 | r:.5 E5:.5 C#5:.5 A4:.5 r:1 C#5:1 | E5:.5 C#5:.5 A5:.5 r:.5 E5:.5 B4:.5 C#5:1 | r:.5 B5:.5 F#5:.5 D5:.5 r:1 B4:1 | A5:.5 F#5:.5 D5:.5 r:.5 B5:.5 A5:.5 F#5:1 | r:.5 A5:.5 E5:.5 C#5:.5 r:1 E5:1 | C#6:.5 A5:.5 E5:.5 r:.5 A5:.5 C#5:.5 E5:1 | r:.5 D6:.5 B5:.5 F#5:.5 A5:2"""
SO = """/F#5:1.5 E5:.5 /D5:1 r:1 | r:.5 /B5:.5 A5:.5 F#5:.5 D5:1 r:1 | /G5:1 E5:.5 G5:.5 /B5:1.5 A5:.5 | /D6:2 B5:1 r:1 | r:.5 A5:.5 D6:.5 F#6:.5 /E6:1 D6:1 | /C#6:1 A5:.5 E5:.5 r:1 A5:1 | /B5:.5 D6:.5 G5:.5 B5:.5 /D6:1 B5:1 | /C#6:1 B5:.5 A5:.5 E5:2"""
AN = "r:4 | r:2.5 D5:.5 F#5:.5 A5:.5 | r:4 | r:2.5 E5:.5 A5:.5 C#5:.5"; AN2 = "r:4 | r:2 B5:.5 F#5:.5 D5:1 | r:4 | r:2 A5:.5 E5:.5 C#5:1"; AN3 = "r:4 | r:2.5 A5:.5 F#5:.5 B5:.5 | r:4 | r:2 C#5:.5 E5:.5 A5:1"; AN4 = "r:4 | r:2.5 E5:.5 A5:.5 C#6:.5 | r:4 | r:2 E5:.5 C#5:.5 A4:1"
s = Song("Change for the Meter", 142, {
    "ld": track("The Tune", 54, mix=0), "bv": track("High Voices", 53, pan=.25, mix=-6), "g1": track("Off Beat Guitar", 27, pan=-.4, mix=-3), "g2": track("Wide Guitar", 28, pan=.45, mix=-4), "so": track("Lead Guitar", 28, pan=.15, mix=-2), "pd": track("Pad", 90, mix=-12), "pn": track("Piano", 0, pan=-.2, mix=-9),
    "bs": track("Bass", 33, mix=4), "dr": kit("Motown Revisited Kit", 1, gm=8)}, swing=.04, seed=1981, by="In the spirit of The Police")
BD = "2:2:R 4:3:R 8:2:3 10:2:5 12:2:R || 2:2:R 4:2:3 6:3:5 12:2:O 14:2:A || 0:3:R 4:2:5 6:2:R 10:3:3 14:2:5 || 2:2:5 4:3:3 8:4:R 14:2:A"
B2 = "0:2:R! 2:2:R 4:2:R 6:2:R 8:2:R 10:2:R 12:2:5 14:2:5 || 0:2:R! 2:2:R 4:2:R 6:2:R 8:2:5 10:2:5 12:2:3 14:2:A || 0:2:R! 2:2:R 4:2:3 6:2:3 8:2:5 10:2:5 12:2:O 14:2:5 || 0:2:R! 2:2:R 4:2:5 6:2:3 8:2:R 10:2:R 12:2:3 14:2:A"
T = lambda a: " | ".join(a.split(" | ")[i] for i in (0, 3, 2, 1))  # the same answers, over the chords the other way round
SK = [("g1", "..x...x...x...x." "..x...x...x..xx.", 3, 59, 77)]
P2 = [("g2", "R 3 2 1 2 3 1 2 || 1 2 3 1 3 2 1 3 || R 2 1 3 1 2 3 1 || 2 1 3 2 1 3 2 1", 2)]
s.sec("Wide guitar", "Bm7 | F#m7 | A | Gmaj7 | Bm7 | F#m7 | A | Gmaj7", drums=D1, fill=STOP, bass=BD, lead=("so", A9, 0, 76, False), vel=.84)
s.sec("Verse 1", VC, drums=D1, fill=STOP, bass=BD, comp=SK, lead=[("so", " | ".join([T(AN), T(AN2), AN3, AN4]), 0, 56, False), ("ld", V1)], vel=.85, words="""There's a blue car on the corner
And the meter's running down
There's a warden by the baker's
He is working through the town
And I don't know whose it is, but
There's a blanket on the seat
There's a ticket on the next one
So I walk across the street""")
HOOK = "Got any change, got any change\nTen more minutes on the dial\nGot any change, got any change\nIt only buys a little while"
CH = dict(bass=B2, strum=[("g1", "D.DuD.DuD.DuD.uu")], crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=D2, fill=FILL, pick=P2, lead=("ld", C1), harm=("bv", 82), vel=1.02, **CH)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=BD, comp=SK, lead=[("so", " | ".join([T(AN3), T(AN4), AN2, AN]), 0, 58, False), ("ld", V2)], hold=[("pd", 3, 57, 74, 46)], vel=.88, words="""Now I do it every Tuesday
There's a jar beside my bed
And a woman comes out running
With a scarf around her head
It's the hospital across there
And they keep her until four
And she looks up at the meter
And she looks at it once more""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, pick=P2, lead=("ld", C2), harm=("bv", 86), vel=1.05, **CH)
s.sec("Lead guitar", CC, drums=D3, fill=STOP, bass=B2, comp=SK, pick=P2, lead=("so", SO, 0, 92, False), vel=1.02, crash=True)
s.sec("The warden", BC, drums=DOWN, fill=FILL, bass="0:8:R 10:5:5 || 0:6:R 8:6:3", pick=[("g2", "R . 2 1 . 3 2 1 || R 1 . 2 3 . 1 2", 2)], hold=[("pd", 4, 55, 74, 66)], lead=("ld", BR), vel=.75, words="""The warden says it's not my business
He says it with a grin
He writes the number of the next one
And I put another in""")
s.sec("Verse 3", "Bm7 | F#m7 | A | Gmaj7 | Bm7 | F#m7 | A | Gmaj7", drums=D1, fill=STOP, bass=BD, comp=SK, lead=[("so", T(AN4).replace("E5:.5 A5:.5 C#6:.5", "D5:.5 A5:.5 F#5:.5") + " | " + T(AN2), 0, 54, False), ("ld", V3)], vel=.84, words="""One day I left my car all morning
I came running through the rain
There was half an hour on the meter
And I never got her name""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, pick=P2, comp=[("pn", "x...x...x...x...", 3, 60, 77)], lead=("ld", C1 + " | " + C3), harm=("bv", 94), hold=[("pd", 4, 55, 76, 62)], vel=1.09, **{**CH, "words": HOOK + "\n" + HOOK.replace("It only buys a little while", "Somebody bought a little while")})
s.sec("Wide guitar, going", "Bm7 | F#m7 | A | Gmaj7", drums=D1, bass=BD, lead=("so", "F#5:.5 D5:.5 A5:.5 r:.5 D5:.5 B4:.5 F#5:1 | r:.5 E5:.5 C#5:.5 A4:.5 E5:2 | A5:.5 E5:.5 C#5:.5 r:.5 E5:.5 A4:.5 C#5:1 | r:.5 D5:.5 B4:.5 F#4:.5 B4:2", 0, 66, False), vel=.76)
s.end("Bm7", ("g2",), 5)
s.own_drums = True; s.drums_over = -1; s.space = .9; s.ride = {"The warden": -1, "Chorus 3": 1}
s.feel = "rock"; s.tag = "singing, high tenor, urgent, reggae rock, new wave trio"; s.wet = .14
