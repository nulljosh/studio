from band import Song, track, kit
# A hand-me-down Ford with one good hubcap, always parked with that side to the kerb. Two-string guitar, a boogie that never sits down, and a piano that thinks it's in charge.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.......x......." "x.......x...x...", "S": "....X.......X...", "R": "x...x.x.x...x.x."}
D2 = {"K": "x.......x.x....." "x.....x.x.......", "S": "....X.......X..." "....X.......X.x.", "R": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x...x...x...x...", "S": "....X.......X.g." "....X..g....X.X.", "O": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
STOP = {"K": "x...............", "S": "x...............", "P": "....x...x...x..."}
FILL = {"K": "x.......x.......", "S": "x.xxX.xxX.X.XXXX"}
VC, CC = "Bb | Bb | Bb7 | Bb7 | Eb7 | Eb7 | Bb | Bb | F7 | Eb7 | Bb | F7", "Eb7 | Eb7 | Bb | Bb | Eb7 | Eb7 | Bb | G7 | C7 | F7 | Bb | F7"
V1 = Q("""D5 D5 D5 Bb4 D5 D5 F5 D5 | D5 D5 F5 D5 Bb4 Bb4:1 r | F5 F5 F5 D5 F5 F5 Ab5:1 | F5 F5 Ab5 F5 D5 Bb4:1 r | G5 G5 G5 Eb5 G5 G5 Bb5 G5 | G5 G5 Bb5 G5 Eb5 Db5:1 r |
 r D5 D5 D5 Bb4 D5 F5 D5 | D5 D5 F5 D5 Bb4 Bb4:1 r | r C5 C5 Eb5 Eb5 F5:1 r | Eb5 Eb5 G5 Eb5 Eb5 Db5:1 r | r Bb4 D5 D5 F5 D5:1 r | C5 C5 Eb5 C5:1.5 r:1""")
V2 = Q("""r F5 F5 F5 D5 F5 Bb5 F5 | F5 F5 D5 D5 F5 D5:1 r | D5 D5 F5 D5 F5 F5 Ab5 F5 | D5 F5 D5 D5 Bb4:1 r:1 | Eb5 Eb5 G5 G5 G5 Bb5:1 r | G5 G5 Db5 Eb5 G5 Eb5:1 r |
 r D5 F5 F5 D5 D5 Bb4:1 | D5 D5 F5 D5 D5 Bb4:1 r | C5 C5 F5 F5 Eb5 C5 A4 r | Eb5 Eb5 G5 G5 Eb5 Db5:1 r | r Bb4 D5 D5 F5 F5 D5 D5 | C5 C5 Eb5 F5 C5:1 r:1""")
V3 = Q("""Bb4 Bb4 D5 D5 F5 D5 Bb4:1 | D5 D5 F5 F5 D5 F5:1 r | D5 D5 F5 F5 D5 Ab5:1 r | F5 F5 Ab5 F5 F5 D5:1 r | Eb5 Eb5 G5:1 G5 G5 Bb5:1 | Bb5 G5 G5 Eb5 G5 Eb5:1 r |
 D5 D5 F5 D5 F5 F5 Bb5 F5 | D5 D5 F5 D5 D5 Bb4:1 r | r C5 C5 C5 Eb5 F5 C5:1 | r Eb5 G5 Eb5 Eb5 Db5:1 r | Bb4 D5 F5 D5 D5 F5 D5 Bb4 | C5 C5 Eb5 C5 F5:1 r:1""")
V4 = Q("""F5 F5 D5 D5 Bb4:1 r:1 | D5 D5 F5 D5 D5 Bb4:1 r | F5 F5 Ab5 F5 D5 F5 D5 r | F5 F5 D5 Bb4 D5 F5:1 r | G5 G5 Bb5 G5 G5 Eb5:1 r | G5 G5 Bb5 Bb5 G5 Eb5:1 r |
 r D5 F5 D5 D5 F5 D5:1 | D5 D5 F5 D5 Bb4:1 r:1 | r C5 C5 A4 C5 C5 F5 C5 | r Eb5 Eb5 G5 Eb5 Db5:1 r | r D5 D5 F5 F5 D5 Bb4 Bb4 | C5 C5 A4 C5 Eb5:1 r:1""")
C1 = Q("""G5:1 Bb5:1 G5 Eb5:1 r | G5 G5 Bb5 G5 G5:1 r:1 | F5:1 D5:1 F5 D5:1 r | D5 F5 D5 D5 Bb4 D5:1 r | r G5 G5 G5 Bb5 G5 Eb5:1 | G5 G5 Bb5 G5 G5 Eb5:1 r |
 D5 D5 F5 D5 F5 F5 D5 D5 | r B4 D5 F5 D5:1 r:1 | E5 E5 G5 E5 E5 Bb4:1 r | F5 F5 A5 F5 F5 Eb5:1 r | r D5 F5 F5 Bb5 F5:1 r | C5 Eb5 F5 Eb5 C5:1 r:1""")
C2 = Q("""Bb5:1 G5:1 Bb5 Db6:1 r | Bb5 Bb5 G5 Bb5 Bb5:1 r:1 | Bb5:1 F5:1 D5 F5:1 r | F5 D5 F5 F5 D5 Bb4:1 r | r Bb5 Bb5 Bb5 G5 Bb5 Db6:1 | Bb5 Bb5 G5 Eb5 G5 Bb5:1 r |
 Bb5 Bb5 F5 F5 D5 F5 Bb5 F5 | r D5 G5 F5 B4:1 r:1 | G5 G5 Bb5 G5 E5 G5:1 r | A5 A5 C6 A5 F5 A5:1 r | r F5 Bb5 F5 D5 F5:1 r | A5 F5 Eb5 C5 F5:1 r:1""")
C3 = Q("""Eb5:1 G5:1 Bb5 G5:1 r | Bb5 G5 Eb5 G5 Bb5:1 r:1 | D5:1 F5:1 Bb5 F5:1 r | F5 F5 D5 F5 F5 Bb5:1 r | r Eb5 G5 G5 Bb5 Bb5 G5:1 | Db6 Bb5 G5 G5 Bb5 G5:1 r |
 F5 F5 Bb5 Bb5 F5 D5 F5 D5 | r F5 D5 B4 G4:1 r:1 | C5 C5 E5 G5 Bb5 G5:1 r | C5 C5 F5 A5 C6 A5:1 r | r Bb5 F5 D5 F5 Bb5:1 r | F5 F5 A5 F5 C5:1 r:1""")
C4 = Q("""Bb5:1 Db6:1 Bb5 G5:1 r | G5 G5 Bb5 G5 G5 Eb5:1 r | Bb5:1 F5:1 Bb5 D5:1 r | F5 F5 D5 F5:1.5 r:1 | r G5 Bb5 G5 G5 Bb5:1 r | Bb5 G5 G5 Eb5 G5 Bb5:1 r |
 D5 D5 F5 F5 Bb5 F5 D5 D5 | r D5 F5 D5 D5 B4:1 r | E5 E5 G5 E5 E5 G5:1 r | F5 F5 A5 F5 F5 C6:1 r | r F5 Bb5 F5 D5 Bb4:1 r | F5 A5 C6 A5 F5:1 r:1""")
# the solo: two strings at once, hammered, then single notes that run away
S1 = Q("""/F5 F5 F5 F5 /F5 D5 Bb4:1 | r /D5 F5 D5 F5 G5 F5:1 | /Ab5 F5 Ab5 F5 /Ab5 F5 D5 F5 | r /Bb5:1 Ab5 F5 D5 Bb4:1 | /G5 G5 r G5 G5 r G5 G5 | /Bb5 G5 Eb5 G5 Db5:1 r:1 |
 /D5:.25 F5:.25 Bb5 F5 D5 /F5:.25 G5:.25 F5 D5 Bb4 | r:1 /F5 F5 D5 F5 /Bb5:1 | /C6 A5 F5 A5 C6 A5 F5 Eb5 | /Bb5 G5 Eb5 G5 Bb5 G5 Db5 Eb5 | /D5 F5 Bb5 D6 Bb5 F5 D5 F5 | /A5:1 C6 A5 F5:1 r:1""")
S1L = Q("""D5 D5 D5 D5 D5 r r:1 | r:4 | r:4 | r /F5:1 r:2.5 | Db5 Db5 r Db5 Db5 r Db5 Db5 | r:4 | r:4 | r:1 D5 D5 r D5 /F5:1 | /F5 r F5 r F5 r r:1 | Eb5 r Eb5 r Eb5 r r:1 | r:4 | /F5:1 F5 F5 A4:1 r:1""")
S2 = Q("""/Bb5 D6 Bb5 F5 /Bb5 D6 Bb5 F5 | /Bb5 D6 F5 D5 Bb4:1 r:1 | r /Ab5 Bb5 D6 F6 D6 Bb5 Ab5 | F5 Ab5 F5 D5 Bb4 D5 F5:1 | /Db6 Db6 Db6 Bb5 /Db6 Db6 Bb5 G5 | /Eb6:1 Db6 Bb5 G5 Eb5 r:1 |
 /F5 D5 F5 Bb5 r F5 Bb5 D6 | /F6:1.5 D6 Bb5 F5 r:1 | /A5 A5 C6 C6 /Eb6 C6 A5 F5 | /G5 G5 Bb5 Bb5 /Db6 Bb5 G5 Eb5 | r /D5 F5 D5 /Bb5 F5 D5 Bb4 | C5 Eb5 F5 A5 /C6:1 r:1""")
PNO = Q("""D6:.25 F6:.25 D6 Bb5 F5 D6:.25 F6:.25 D6 Bb5 F5 | G5:.25 F5:.25 D5 Bb4 D5 F5:1 r:1 | F6 F6 F6 D6 F6 F6 D6 Bb5 | Ab5:.25 Bb5:.25 Ab5 F5 D5 Bb4:1 r:1 | G5 Bb5 Db6 Eb6 G6:1 Eb6 Db6 | Bb5:.25 C6:.25 Bb5 G5 Eb5 G5 Eb5 Db5:1 |
 r D6 F6 D6 Bb5 D6 F6:1 | G6:.33 F6:.33 D6:.34 Bb5 F5 D5 F5 Bb5:1 | C6 A5 F5 A5 C6 Eb6 F6 Eb6 | Db6 Bb5 G5 Bb5 Db6 Eb6 G6 Eb6 | F6:.33 D6:.33 Bb5:.34 F6:.33 D6:.33 Bb5:.34 F5 D5 Bb4:1 | A5 C6 Eb6 C6 F6:1 r:1""")
LICK = Q("r:4 | r:4 | r:4 | r:3 /D6 Bb5 | r:4 | r:4 | r:4 | r:3 /F5 D5 | r:4 | r:4 | r:4 | r:3 /A5 C6")
def boogie(chords, turn=0):
    """root and fifth, root and sixth, now and then the seventh: the two lines of a rock and roll rhythm guitar"""
    from band import chord
    N = "C C# D Eb E F F# G Ab A Bb B".split(); lo, hi = [], []; name = lambda p: f"{N[p % 12]}{p // 12 - 1}"
    for i, c in enumerate(x.strip() for x in chords.split("|")):
        r = 43 + (chord(c)[1] - 43) % 12; w = [7, 7, 9, 9, 10, 9, 7, 7] if (i + turn) % 4 == 3 else [7, 7, 9, 9, 7, 7, 9, 7] if (i + turn) % 4 == 1 else [7, 7, 9, 9, 7, 7, 9, 9]
        lo.append(" ".join(name(r) + ":.5'" for _ in w)); hi.append(" ".join(name(r + x) + ":.5'" for x in w))
    return " | ".join(lo), " | ".join(hi)
BG = lambda c, v, k=0: [("g1", x, 0, v, False) for x in boogie(c, k)]
s = Song("One Good Hubcap", 166, {
    "ld": track("The Tune", 54, mix=0), "g1": track("Boogie Guitar", 27, pan=-.4, mix=-3), "so": track("Lead Guitar", 28, pan=.3, mix=-1), "bv": track("Voices", 53, pan=.2, mix=-9), "pn": track("Tack Piano", 1, pan=.4, mix=-4),
    "sx": track("Saxophone", 66, pan=-.3, mix=-8), "bs": track("Upright Bass", 32, mix=2), "dr": kit("Motown Revisited Kit", 0, gm=8)}, swing=.14, unit=8, seed=1957, by="In the spirit of Chuck Berry")
W1 = "0:4:R 4:4:3 8:4:5 12:4:6 || 0:4:O 4:4:6 8:4:5 12:4:3 || 0:4:R 4:4:5 8:4:6 12:4:5 || 0:4:R 4:4:3 8:4:5 12:4:A"; W2 = "0:4:R 4:4:R 8:4:3 12:4:5 || 0:4:6 4:4:5 8:4:3 12:4:A || 0:4:O 4:4:5 8:4:6 12:4:3"
P1, P2, P3 = [("pn", "....x.x.....x.x.", 3, 62, 79)], [("pn", "x.x.x.x.x.x.x.x.", 3, 65, 82)], [("pn", "x...............", 3, 60, 77, 1)]
s.sec("Guitar, alone", "Bb | Eb7 | F7 | Bb", lead=[("so", Q("/F5 F5 /G5 F5 D5 F5 Bb4 D5 | /G5 Bb5 G5 Eb5 /Db5 Eb5 G5:1 | /A5 A5 C6 A5 /Eb5 F5 A5 C6 | /D6:1 Bb5 F5 D5 Bb4 r:1"), 0, 94, False), ("so", Q("D5 D5 r D5 r:2 | r:4 | F5 F5 A5 F5 r:2 | /F5:1 r:3"), 0, 86, False)], drums={"K": "................" "................" "................" "x.......x.......", "S": "................" "................" "................" "..x.X.xxX.X.XXXX"}, vel=.96)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=W1, lead=BG(VC, 70) + [("so", LICK, 0, 70, False), ("ld", V1)], vel=.9, words="""Well my brother went to Tulsa and he left me his Ford
With a blanket on the seat and a hole in the floor
There was rust on the fender, there was gum on the dash
I got it for a haircut and a promise of cash
It had four bald tires and a door tied with wire
And one good hubcap shining like fire""")
HOOK = """One good hubcap on the right-hand side
One good hubcap, honey, come for a ride
I pull up to the curb so it catches your eye
Don't walk around the back of it, honey, don't try
It's a mess from the left, it's a mess from behind
But one good hubcap and you won't much mind"""
CH = dict(fill=FILL, words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=D2, bass=W2, comp=P1, lead=BG(CC, 78, 1) + [("ld", C1)], harm=("bv", 80), vel=1.0, **CH)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=W2, comp=P1, lead=BG(VC, 70, 2) + [("ld", V2)], vel=.91, words="""I washed it on a Friday with a rag and some soap
And I polished up that hubcap till it gave me hope
I could see my whole face and the half of my street
I combed my hair in it, I was looking so neat
And Lorraine on the corner with her Coke and her straw
Said that's the best half of a car I ever saw""")
s.sec("Chorus 2", CC, drums=D2, bass=W1, comp=P2, lead=BG(CC, 78) + [("ld", C2)], harm=("bv", 84), vel=1.03, **CH)
s.sec("Guitar", f"{VC} | {VC}", drums=D3, fill=FILL, bass=W1, comp=P2, lead=BG(f"{VC} | {VC}", 78, 3) + [("so", S1 + " | " + S2, 0, 98, False), ("so", S1L + " | " + " | ".join(["r:4"] * 12), 0, 90, False)], vel=1.05, crash=True)
s.sec("Verse 3", VC, drums=D1, fill=FILL, bass=W1, comp=P1, lead=[("sx", "Bb3:2' D4:2' | r:4 | Ab3:2' D4:2' | r:4 | G3:2' Bb3:2' | r:4 | F3:2' Bb3:2' | r:4 | A3:2' C4:2' | G3:2' Bb3:2' | F3:2' D4:2' | r:4", 0, 74, False), ("ld", V3)], vel=.92, words="""We were doing forty-five coming down Miller Hill
And I heard something ring and it's ringing there still
It was round, it was bright, it was passing my door
It was running down the center line at sixty or more
It went by the depot, it went by the bank
And the sheriff took his hat off and he told it thanks""")
s.sec("Chorus 3", CC, drums=D3, bass=W2, comp=P2, lead=BG(CC, 80, 2) + [("ld", C3)], harm=("bv", 86), vel=1.05, **CH)
s.sec("Piano", VC, drums=D2, fill=FILL, bass=W1, lead=BG(VC, 66, 1) + [("pn", PNO, 0, 92, False)], vel=.98)
s.sec("Verse 4, the band stops", VC, drums=STOP, fill=FILL, bass="0:2:R!", comp=P3, lead=[("ld", V4)], vel=.82, words="""Now the Ford's long gone and the depot is too
There's a car in the driveway that is quiet and new
And there's something that shines on the wall by the stair
Lorraine does her lipstick and I comb my hair
It's dented on the one side, it's round as a pie
She ran three blocks to catch it and she won't say why""")
s.sec("Chorus 4", CC, drums=D3, bass=W1, comp=P2, lead=BG(CC, 82, 3) + [("sx", "Bb3:4 | Db4:3 r:1 | F3:4 | D4:3 r:1 | G3:4 | Bb3:3 r:1 | D4:4 | B3:3 r:1 | E3:2 G3:2 | A3:2 C4:2 | D4:2' Bb3:2' | A3:3 r:1", 0, 72, False), ("ld", C4)], harm=("bv", 90), vel=1.09, **{**CH, "words": """One good hubcap, now it hangs in the hall
One good hubcap, honey, that's all
We sold that old Ford for the price of a tire
And the man said the rest of it was held up with wire
But it rolls when it's dropped and the kids chase it round
One good hubcap, best wheel in this town"""})
s.sec("Rolling away", "Eb7 | F7 | Bb | Bb", drums=D3, fill=FILL, bass=W2, comp=P1, lead=[("so", Q("/G5 Bb5 G5 Bb5 /Db6 Bb5 G5 Eb5 | /A5 C6 A5 C6 /Eb6 C6 A5 F5 | /D6 Bb5 F5 D5 /F5 D5 Bb4 D5 | /F5:1 D5:1 Bb4:2"), 0, 96, False)], vel=1.06)
s.end("Bb6", ("pn", "g1"), 4)
s.own_drums = True; s.drums_over = -3; s.space = .6; s.ride = {"Verse 1": -1, "Guitar": 1}
s.feel = "neworleans"; s.tag = "singing, quick clear storyteller, rock and roll, grinning"; s.wet = .1
