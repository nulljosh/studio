from band import Song, track, kit
G = {"K": "x.......x.x.....", "S": "....X.......X...", "H": "x...x...x...x..."}
G2 = {"K": "x.....x.x.......", "S": "....X.......X...", "O": "x...x...x...x...", "T": "....x.......x..."}
FILL = {"K": "x.......x.......", "S": "....X.x.........", "1": "........x.x.....", "3": "............X.X.", "H": "x...x..."}
V = """r:.5 E4:.5 A4:.5 A4:.5 B4:.5 C#5:.5 B4:.5 A4:.5 | G#4:.5 B4:.5 E5:1 C#5:1 r:1 | r:.5 C#5:.5 C#5:.5 C#5:.5 E5:.5 C#5:.5 B4:.5 A4:.5 | B4:.5 A4:.5 G4:2 r:1 |
 r:.5 F#4:.5 A4:.5 A4:.5 B4:.5 D5:.5 C#5:.5 B4:.5 | A4:.5 B4:.5 F5:1 D5:1 r:1 | r:.5 C#5:.5 C#5:.5 B4:.5 A4:.5 C#5:.5 B4:.5 A4:.5 | B4:.5 A4:.5 G#4:2 r:1"""
C = """D5:.5 D5:.5 F#5:1 F#5:.5 E5:.5 D5:1 | E5:3 r:1 | r:1 E5:.5 E5:.5 E5:.5 C#5:.5 B4:1 | C#5:3 r:1 |
 B4:.5 B4:.5 D5:.5 D5:.5 D5:.5 E5:.5 F#5:1 | F5:1 D5:1 r:1 D5:.5 C#5:.5 | C#5:1 B4:.5 C#5:1 B4:.5 A4:1 | r:4"""
M = """r:.5 F#4:.5 A4:.5 A4:.5 C#5:.5 C#5:.5 B4:.5 A4:.5 | G#4:.5 B4:.5 C#5:.5 E5:.5 C#5:1 r:1 | r:.5 F#4:.5 A4:.5 A4:.5 D5:.5 D5:.5 C#5:.5 B4:.5 | C#5:.5 B4:.5 A4:.5 E5:.5 C#5:1 r:1 |
 r:.5 B4:.5 D5:1 D5:.5 F#5:1.5 | r:.5 E5:.5 G#5:1 F#5:.5 E5:1.5 | F5:3 r:1 | G5:3 r:1"""
GT = """/E5:1 C#5:.5 A4:.5 B4:.5 C#5:.5 E5:1 | /G#5:1 E5:.5 C#5:.5 B4:1 r:1 | /A5:1 F#5:.5 E5:.5 C#5:.5 E5:.5 F#5:1 | G5:.5 E5:.5 C#5:.5 A4:.5 /G4:1 r:1 |
 /F#5:1 A5:.5 F#5:.5 D5:.5 F#5:.5 A5:1 | /F5:1 D5:.5 B4:.5 A4:.5 B4:.5 D5:1 | C#5:.5 E5:.5 A5:1 E5:.5 C#5:.5 A4:1 | B4:.5 D5:.5 /G#5:1.5 E5:.5 r:1"""
RIFF = "E5:.5 C#5:.5 A4:.5 C#5:.5 E5:1 F#5:1 | F5:.5 D5:.5 B4:.5 D5:.5 F5:2 | E5:.5 C#5:.5 A4:.5 C#5:.5 B4:1 G#4:1 | A4:3 r:1"
VC, CC, MC, RC = "A | C#m7 | F#m7 | A7 | D | Dm6 | A | E7", "D | E | C#m | F#m | Bm7 | Dm6 | A | A7", "F#m | C#m | D | A | Bm7 | E | F | G", "A | Dm6 | A E7 | A"
WALK = "0:4:R 4:4:3 8:4:5 12:4:3 || 0:4:R 4:4:5 8:4:O 12:4:A"
BOUNCE = [("pn", "x...x...x...x...", 3, 59, 76, 1)]
s = Song("Postman's Holiday", 116, {
    "ld": track("Brass Band", 56, mix=2), "bv": track("Second voice", 53, pan=.3, mix=-5), "gt": track("Lead Guitar", 27, pan=.4, mix=-2), "pn": track("Piano", 0, pan=-.4, mix=-3), "ac": track("Acoustic Guitar", 25, pan=.45, mix=-7),
    "st": track("String Quartet", 48, pan=-.1, mix=-8), "bs": track("Bass", 32, mix=0), "dr": kit("Liverpool Kit", 0, gm=8)}, swing=.22, unit=8, seed=64, by="In the spirit of The Beatles")
s.sec("Intro", RC, drums=G, bass=WALK, lead=("gt", RIFF), comp=BOUNCE, vel=.9)
s.sec("Verse 1", VC, drums=G, bass=WALK, lead=("ld", V), comp=BOUNCE, vel=.9, words="""He's walking up the lane without a letter
The dogs have all forgotten how to bark
He says the view is really so much better
When nobody is waiting in the dark""")
HOOK = "On a postman's holiday\nThe whole world's on its way\nAnd I've got nothing to deliver\nBut a lovely, lovely day"
CH = dict(drums=G2, fill=FILL, bass=WALK, lead=("ld", C), harm=("bv", 84), comp=BOUNCE, strum=[("ac", "D...D.u.D...D.u.")], crash=True, words=HOOK)
s.sec("Chorus 1", CC, vel=1.0, **CH)
s.sec("Verse 2", VC, drums=G, bass=WALK, lead=("ld", V), comp=BOUNCE, hold=[("st", 3, 57, 76, 58)], vel=.93, words="""He tips his hat to every iron gatepost
He whistles at the numbers on the doors
He's had a cup of tea and buttered toast
With Auntie Vera, just along the shore""")
s.sec("Chorus 2", CC, vel=1.02, hold=[("st", 3, 59, 79, 66)], **CH)
s.sec("Middle eight", MC, drums={"K": "x.......x.......", "T": "....x.......x..."}, fill=FILL, bass="0:15:R", lead=("ld", M), harm=("bv", 76), comp=[("pn", "x.......x.......", 3, 57, 76, 1)], hold=[("st", 3, 57, 79, 72)], vel=.9, words="""And in the morning he will wear the bag again
And bring the bills and birthday cards and summer rain
But not today, but not today
Today, today""")
s.sec("Guitar", VC, drums=G2, fill=FILL, bass=WALK, lead=("gt", GT), comp=BOUNCE, strum=[("ac", "D...D.u.D...D.u.")], vel=1.0, crash=True)
s.sec("Verse 3", VC, bass="0:15:R", lead=("ld", V), comp=[("pn", "x.......x.......", 3, 57, 76, 1)], hold=[("st", 3, 57, 76, 66)], vel=.82, words="""There's one he never opened in his pocket
The stamp is from a hundred years ago
He wrote it to a girl who wore a locket
He never sent it. Now the roses know""")
s.sec("Chorus 3, up a key", "E | F# | D#m | G#m | C#m7 | Em6 | B | B7", vel=1.08, hold=[("st", 3, 59, 80, 76)], **{**CH, "lead": ("ld", C, 2)})
s.sec("Ending", "B | Em6 | B F#7 | B", drums=G2, fill=FILL, bass=WALK, lead=("gt", RIFF, 2), comp=BOUNCE, strum=[("ac", "D...D.u.D...D.u.")], hold=[("st", 3, 59, 80, 70)], vel=1.02)
s.end("B6", ("ac", "pn"), 6)
s.tag = "singing brightly, cheerful, sixties pop"
