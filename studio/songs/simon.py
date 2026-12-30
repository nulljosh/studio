from band import Song, track, kit
# Two voices a third apart, one guitar that never stops walking, and a long-distance bus at night.
D1 = {"X": "....x.......x...", "s": "x.xxx.xxx.xxx.xx"}
D2 = {"K": "x.......x.......", "X": "....x.......x..x", "s": "x.xxx.xxx.xxx.xx", "T": "............x..."}
D3 = {"K": "x.....x.x......." "x.......x.x.....", "S": "....x.......x...", "s": "x.xxx.xxx.xxx.xx", "T": "....x.......x..."}
FILL = {"K": "x.......x.......", "S": "....x.....x.x.xx", "3": "..........x...x."}
VC, CC, BC = "C | G/B | Am | F | C | Em | F | G", "F | C | G | Am | F | C | D7 | G", "Am | Em | F | C | Am | Em | F | Gsus4 G"
V1 = """r:.5 E4:.5 G4:.5 G4:.5 C5:.5 B4:.5 G4:1 | B4:1 A4:.5 G4:.5 D4:1 r:1 | r:.5 C5:.5 C5:.5 B4:.5 A4:.5 G4:.5 E4:1 | A4:1 F4:2 r:1 | r:.5 G4:.5 C5:.5 D5:.5 E5:1 C5:1 | B4:1 G4:.5 A4:.5 B4:1 r:1 | A4:.5 A4:.5 C5:1 A4:.5 G4:.5 F4:1 | G4:1 D4:2 r:1"""
V2 = """E5:.5 E5:.5 D5:.5 C5:.5 G4:1 E4:1 | r:.5 D4:.5 G4:.5 B4:.5 D5:1 B4:1 | C5:1.5 B4:.5 A4:1 r:1 | r:.5 F4:.5 A4:.5 C5:.5 A4:1 F4:1 | G4:1 E4:.5 G4:.5 C5:1.5 r:.5 | r:.5 E5:.5 D5:.5 B4:.5 G4:1 B4:1 | C5:1 A4:1 F4:.5 A4:.5 C5:1 | B4:1.5 A4:.5 G4:1 r:1"""
V3 = """r:1 C5:.5 D5:.5 E5:.5 D5:.5 C5:1 | D5:.5 B4:.5 G4:1 B4:1 D5:1 | E5:1 C5:.5 A4:.5 E4:1 r:1 | F4:.5 G4:.5 A4:1 C5:1.5 A4:.5 | G4:.5 C5:.5 E5:1 G5:1 E5:1 | D5:.5 B4:.5 G4:1 E4:1 r:1 | r:.5 A4:.5 C5:.5 D5:.5 F5:1 C5:1 | D5:2 B4:1 r:1"""
C1 = """A4:1 C5:1.5 A4:.5 F4:1 | G4:1 C5:1 E5:1 r:1 | D5:1.5 B4:.5 G4:1 B4:1 | C5:1 A4:2 r:1 | C5:.5 A4:.5 F5:1 E5:.5 C5:.5 A4:1 | E5:1 C5:1.5 G4:.5 r:1 | F#4:.5 A4:.5 D5:1 C5:1 A4:1 | B4:2 D5:1 r:1"""
C2 = """F5:1.5 E5:.5 C5:1 A4:1 | E5:.5 D5:.5 C5:1 G4:1 r:1 | B4:.5 D5:.5 G5:1 D5:1 B4:1 | E5:1.5 C5:.5 A4:1 r:1 | A4:1 C5:.5 F5:.5 A5:1 F5:1 | G5:1 E5:1 C5:1 r:1 | A4:.5 D5:.5 F#5:1.5 D5:.5 A4:1 | G4:1 B4:1 D5:1 r:1"""
BR = """C5:1 E5:1.5 D5:.5 C5:1 | B4:1 G4:1 E4:1 r:1 | A4:.5 C5:.5 F5:1 E5:.5 C5:.5 A4:1 | G4:2 E4:1 r:1 | E5:1 A5:1 G5:.5 E5:.5 C5:1 | B4:.5 D5:.5 E5:1 B4:1 r:1 | F5:1 E5:.5 C5:.5 A4:1 C5:1 | C5:1 D5:1 B4:1 D5:1"""
FL = """G5:2 E5:1 C5:1 | D5:1.5 G5:.5 B5:2 | A5:1 E5:.5 C5:.5 E5:2 | F5:1 A5:1 C6:1 r:1 | G5:.5 E5:.5 C5:1 E5:1 G5:1 | B5:1.5 G5:.5 E5:2 | A5:.5 F5:.5 C5:1 F5:1 A5:1 | G5:1 D5:1 B4:2"""
AN = "r:4 | r:2 D5:.5 G5:.5 B5:1 | r:4 | r:2.5 C5:.5 F5:1 | r:4 | r:2 B5:.5 G5:.5 E5:1 | r:4 | r:2 D5:1 G5:1"
BA = "0:8:R 8:4:5 12:4:R || 0:8:R 8:6:R 14:2:A || 0:6:R 6:2:5 8:8:R || 0:8:R 8:4:3 12:4:5"
BB = "0:6:R 6:2:R 8:4:5 12:4:3 || 0:4:R 4:4:5 8:6:R 14:2:A || 0:6:R 6:2:3 8:4:5 12:2:O 14:2:A || 0:4:R 4:4:3 8:4:5 12:4:A"
P1 = [("ac", "R . 1 2 3 . 2 1 || R 3 . 1 2 . 3 2 || R . 2 1 3 2 . 1 || R 1 . 3 2 . 1 2", 3)]
P2 = [("ac", "R 2 1 3 2 1 3 2 || R 3 1 2 3 1 2 1 || R 1 2 3 1 3 2 3 || R 2 3 1 2 3 1 2", 3)]
s = Song("Last Bus to Saskatoon", 104, {
    "ld": track("First Voice", 54, mix=0), "bv": track("Second Voice", 53, pan=.25, mix=-3), "ac": track("Fingerpicked Guitar", 25, pan=-.3, mix=0), "ac2": track("Second Guitar", 24, pan=.4, mix=-6),
    "fl": track("Flute", 73, pan=.2, mix=-5), "st": track("Strings", 48, pan=-.1, mix=-9), "up": track("Upright Bass", 32, mix=1), "dr": kit("Barn Kit", -4, gm=0)}, swing=.02, seed=1966, by="In the spirit of Simon & Garfunkel")
B = lambda p: ("up", p)
s.sec("Intro", "C | G/B | Am | F", pick=P1, lead=("fl", "r:4 | r:2 D5:.5 G5:.5 B5:1 | A5:1.5 E5:.5 C5:2 | F5:1 C5:3", 0, 58, False), vel=.76)
s.sec("Verse 1", VC, pick=P1, bass=B(BA), lead=("ld", V1), harm=("bv", 66), vel=.82, words="""There's a light on in the depot
And a man asleep on his coat
I've got a sandwich and a window
And a half-remembered quote""")
s.sec("Verse 2", VC, drums=D1, pick=P2, bass=B(BA), lead=[("fl", AN, 0, 54, False), ("ld", V2)], harm=("bv", 70), vel=.86, words="""The driver knows the radio
By every hiss and hum
He says it's nine more hours of nothing
And then some more to come""")
HOOK = "And the wheat bows down for miles\nLike it's sorry that we're through\nOn the last bus to Saskatoon\nEvery field looks just like you"
CH = dict(bass=B(BB), strum=[("ac2", "D...D.u.D...D.uu" "D...D.uuD.u.D.u.")], harm=("bv", 84), words=HOOK, crash=False)
s.sec("Chorus 1", CC, drums=D2, fill=FILL, pick=P2, vel=.96, lead=("ld", C1), **CH)
s.sec("Verse 3", VC, drums=D1, pick=P1, bass=B(BA), lead=[("fl", AN.replace("B5:1", "D5:1"), 0, 56, False), ("ld", V3)], harm=("bv", 72), hold=[("st", 2, 57, 74, 50)], vel=.88, words="""A kid across the aisle is drawing
Every barn that we go by
She gives each one a chimney
And a smile, and I don't know why""")
s.sec("Chorus 2", CC, drums=D3, fill=FILL, pick=P2, vel=.99, lead=("ld", C2), hold=[("st", 3, 57, 76, 62)], **CH)
s.sec("Flute", VC, drums=D3, pick=P2, bass=B(BB), lead=("fl", FL), hold=[("st", 3, 57, 76, 58)], vel=.92)
s.sec("Bridge", BC, pick=P1, bass=B("0:16:R"), lead=("ld", BR), harm=("bv", 78), hold=[("st", 3, 55, 74, 66)], vel=.82, words="""I wrote your name in the window
With the breath I'd been saving for you
And I watched it go, one letter slow
Till the prairie came through""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, pick=P2, vel=1.03, lead=[("fl", " | ".join(["r:4"] * 8) + " | " + AN, 0, 62, False), ("ld", C1 + " | " + C2)], hold=[("st", 3, 57, 79, 70)], **{**CH, "words": HOOK + "\n" + HOOK})
s.sec("Outro", "C | G/B | Am | F | C | C", pick=P1, lead=("ld", "E5:1 C5:3 | D5:1 B4:3 | C5:1 A4:3 | F4:1 A4:3 | G4:4 | E4:4"), harm=("bv", 62), vel=.7, words="Saskatoon, Saskatoon\nEvery field looks just like you")
s.end("C", ("ac",), 6)
s.own_drums = True; s.drums_over = -5; s.space = .9; s.ride = {"Bridge": -1, "Chorus 3": 1}
