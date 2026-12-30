from band import Song, track, kit
# The lighthouse got a timer. The keeper still wakes up at four.
D1 = {"K": "x.......x.o.....", "S": "....x.......x...", "R": "x...x...x...x..."}
D2 = {"K": "x.....x.x......." "x.......x.x.....", "S": "....X.......X..g" "....X.......X...", "R": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.....x.x.....x." "x..x....x.x.....", "S": "....X.......X..g" "....X..g....X...", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.......x.......", "S": "............X.X.", "1": "....X.x.........", "2": "........X.x.....", "3": "............x.XX"}
IC, VC, CC, SC = "Em9 | A7 | Em9 | A7", "Em9 | A7 | Em9 | A7 | Cmaj7 | Bm7 | Am7 | Bm7", "G | D/F# | Em7 | C | G | D/F# | Am7 | B7", "Em9 | A7 | Em9 | A7 | Cmaj7 | Bm7 | Am7 | B7"
V1 = """r:1 B4:.5 D5:.5 E5:1 B4:1 | C#5:1.5 A4:.5 G4:1 r:1 | r:1 G4:.5 B4:.5 D5:1 E5:.5 D5:.5 | C#5:2 A4:1 r:1 | r:.5 E5:.5 G5:1 E5:.5 C5:.5 B4:1 | D5:1.5 B4:.5 F#4:1 r:1 | r:1 C5:.5 E5:.5 G5:1 E5:1 | D5:1 B4:2 r:1"""
V2 = """r:.5 E5:.5 E5:.5 D5:.5 B4:1 G4:1 | A4:1 C#5:1 E5:1 r:1 | r:1 B4:.5 E5:.5 G5:1 F#5:1 | E5:1.5 C#5:.5 A4:1 r:1 | r:1 G5:.5 E5:.5 C5:1 E5:1 | F#5:1 D5:1 B4:1 r:1 | r:.5 A4:.5 C5:.5 E5:.5 A5:1 G5:1 | F#5:1.5 D5:.5 B4:1 r:1"""
V3 = """r:1 G5:1 F#5:.5 E5:.5 B4:1 | r:.5 C#5:.5 E5:1 G5:1 E5:1 | r:1 E5:.5 G5:.5 B5:1 G5:1 | A5:1 E5:.5 C#5:.5 A4:1 r:1 | B4:.5 C5:.5 E5:1 G5:1 E5:1 | r:.5 D5:.5 F#5:.5 A5:.5 F#5:1 D5:1 | E5:1 C5:1 A4:1 C5:1 | D#5:1.5 F#5:.5 B4:1 r:1"""
C1 = """D5:1 G5:2 D5:1 | F#5:1 A5:1.5 F#5:.5 D5:1 | r:1 G5:1 E5:1 B4:1 | C5:1 E5:2 r:1 | D5:1 B5:2 G5:1 | A5:1 F#5:1 D5:1 r:1 | E5:.5 G5:.5 C6:1 A5:1 E5:1 | F#5:1 D#5:2 r:1"""
C2 = """B5:1.5 G5:.5 D5:1 G5:1 | A5:2 D5:1 F#5:1 | G5:1.5 B5:.5 E5:1 r:1 | G5:1 E5:.5 G5:.5 C6:1 r:1 | B5:1 D6:1.5 B5:.5 G5:1 | F#5:1 A5:1 D6:1 r:1 | C6:1 A5:1 G5:.5 E5:.5 A5:1 | B5:2 F#5:1 r:1"""
G1 = """/B5:3 D6:.5 B5:.5 | /A5:1.5 G5:.5 E5:2 | r:1 /G5:.5 B5:.5 /E6:2 | /C#6:1 A5:.5 G5:.5 /E5:1 r:1 | /G5:1 B5:.5 G5:.5 /E5:1 C5:1 | /D6:2 B5:.5 A5:.5 F#5:1 | /C6:1.5 B5:.5 A5:.5 G5:.5 E5:1 | /D#6:1 B5:2 r:1 | /E6:1 D6:.5 B5:.5 G5:1 B5:1 | r:.5 /A5:.5 C#6:.5 E6:.5 /G6:1 E6:1 | /F#6:2 E6:.5 D6:.5 B5:1 | /C#6:.5 E6:.5 A5:1 G5:.5 E5:.5 C#5:1 | /E5:.5 G5:.5 C6:.5 E6:.5 /D6:1 B5:1 | /F#5:1 A5:.5 B5:.5 /D6:1 r:1 | /E6:.5 C6:.5 A5:.5 E5:.5 /G5:1 A5:1 | /F#5:1.5 A5:.5 B5:2"""
SX = """r:1 E5:.5 G5:.5 B5:1.5 G5:.5 | A5:1 G5:.5 E5:.5 C#5:1 r:1 | D5:.5 E5:.5 G5:.5 B5:.5 D6:1 B5:1 | C#6:1 A5:.5 E5:.5 G5:1 r:1 | C6:.5 B5:.5 G5:.5 E5:.5 G5:1 C5:1 | D5:.5 F#5:.5 A5:.5 B5:.5 D6:1 A5:1 | r:.5 G5:.5 E5:.5 C5:.5 A4:1 E5:1 | F#5:.5 A5:.5 B5:1 D#5:1 r:1"""
SL = "r:2 /B4:2 | /C#5:3 r:1 | r:2 /D5:1 E5:1 | /G5:1 E5:2 r:1"; SL2 = "r:4 | r:3 /E5:1 | r:4 | r:2 /G5:1 A5:1 | r:4 | r:3 /D5:1 | r:4 | r:2.5 /F#5:.5 D5:1"
s = Song("Keeper of the Light", 68, {
    "ld": track("The Tune", 54, mix=0), "sl": track("Slide Guitar", 27, pan=.35, mix=-5), "gt": track("Solo Guitar", 29, pan=.1, mix=-1), "ca": track("Clean Guitar", 27, pan=-.45, mix=-6), "ep": track("Electric Piano", 4, pan=-.2, mix=-6), "or": track("Organ", 16, pan=.3, mix=-8),
    "pd": track("Pad", 89, mix=-12), "ch": track("Choir", 52, mix=-9), "sx": track("Saxophone", 65, pan=.1, mix=-2), "bs": track("Bass", 33, mix=2), "dr": kit("Portland Kit", 0, gm=8)}, swing=.04, seed=1975, by="In the spirit of Pink Floyd")
PK = [("ca", "0.2.3.1.2.3.1.2." "0.3.2.1.3.2.1.3.")]; EP = [("ep", "x.....x...x.....", 4, 55, 74)]; EP2 = [("ep", "x.........x..x..", 4, 57, 76)]; BA = "0:6:R 7:1:R 8:4:R 12:2:5 14:2:A || 0:5:R 6:2:O 8:5:R 14:2:A || 0:6:R 8:3:R 11:1:5 12:3:O 15:1:A"
PADS = lambda v: [("pd", 4, 52, 72, v)]
s.sec("The lamp turns", IC, hold=PADS(80) + [("or", 3, 55, 71, 50)], lead=("sl", SL, 0, 66, False), vel=.74)
s.sec("Verse 1", VC, drums=D1, bass=BA, comp=EP, hold=PADS(64), lead=[("sl", SL2, 0, 58, False), ("ld", V1)], vel=.82, words="""They put a timer in the lighthouse
They gave me a handshake and a pen
I still wake up at four each morning
To go and light the thing for them""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=BA, comp=EP2, hold=[("or", 3, 55, 72, 62)], lead=("ld", V2), vel=.86, words="""My wife pretends that she's still sleeping
She's known me long enough to know
I put my coat on over nightclothes
There's nowhere that I need to go""")
HOOK = "And it goes round, and it goes round\nWith nobody up there at the glass\nAnd it goes round without a sound\nI count the seconds as they pass"
CH = dict(bass=BA, hold=[("or", 4, 55, 74, 84), ("ch", 4, 57, 76, 74)], words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=D2, fill=FILL, comp=EP2, lead=("ld", C1), vel=1.0, **CH)
s.sec("Guitar", f"{SC} | {SC}", drums=D2, fill=FILL, bass=BA, comp=EP, hold=[("or", 4, 55, 74, 72)], lead=("gt", G1, 0, 92, False), vel=1.0)
s.sec("Verse 3", SC, drums={"R": "x...x...x...x...", "K": "x..............."}, fill=FILL, bass="0:15:R", hold=PADS(76), comp=[("ep", "x...............", 4, 55, 74)], lead=("ld", V3), vel=.82, words="""There was one night the bulb had broken
And I was halfway up the stair
A match, a can of oil, my slippers
And every ship at sea still there""")
s.sec("Chorus 2", CC, drums=D3, fill=FILL, comp=EP2, lead=("ld", C2), vel=1.06, **CH)
s.sec("Saxophone", SC, drums=D3, fill=FILL, bass=BA, comp=EP, hold=[("or", 4, 55, 74, 80), ("ch", 4, 57, 76, 66)], lead=("sx", SX, 0, 92, False), vel=1.06)
s.sec("Four in the morning", IC, bass="0:15:R", hold=PADS(76), comp=[("ep", "x...............", 4, 55, 74)], lead=("sl", "r:2 /G5:1 E5:1 | /C#5:2 A4:2 | r:2 /B4:1 D5:1 | /E5:4", 0, 58, False), vel=.7, words="(the light goes round)")
s.end("Em9", ("ep", "or"), 8)
s.own_drums = True; s.drums_over = -3; s.space = 1.3; s.ride = {"Verse 1": -1, "Chorus 2": 1}
s.tag = "singing, slow, spacious, tired, soft"; s.wet = .26
