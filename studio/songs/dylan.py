from band import Song, track, kit
# three beats to the bar, five verses, one line that keeps coming back
W = {"K": "x...........", "X": "....x...x...", "H": "x.o.x.o.x.o."}
W2 = {"K": "x.......x...", "S": "....x...x...", "R": "x.o.x.o.x.o."}
FILL = {"K": "x...........", "S": "....x.x.xxXX"}
V = """r:1 G4:.5 G4:.5 A4:.5 B4:.5 | B4:1 A4:.5 G4:.5 E4:1 | r:.5 E4:.5 G4:.5 A4:.5 G4:.5 E4:.5 | D4:2 r:1 |
 r:1 G4:.5 G4:.5 A4:.5 B4:.5 | D5:1 B4:.5 A4:.5 G4:1 | r:.5 B4:.5 A4:.5 A4:.5 G4:.5 A4:.5 | F#4:2 r:1 |
 r:1 E5:.5 E5:.5 D5:.5 C5:.5 | E5:1 D5:.5 C5:.5 G4:1 | r:.5 B4:.5 D5:.5 D5:.5 B4:.5 G4:.5 | E4:2 r:1 |
 r:.5 C5:.5 C5:.5 C5:.5 B4:.5 A4:.5 | F#4:1 A4:1 D4:1 | r:.5 B4:.5 A4:.5 G4:.5 F#4:.5 G4:.5 | G4:2 r:1"""
VB = """r:1 B4:.5 B4:.5 A4:.5 G4:.5 | E5:1 D5:.5 B4:.5 G4:1 | r:.5 C5:.5 E5:.5 E5:.5 D5:.5 C5:.5 | B4:2 r:1 | r:1 D5:.5 D5:.5 E5:.5 D5:.5 | G5:1 E5:.5 D5:.5 B4:1 | r:.5 C#5:.5 C#5:.5 E5:.5 D5:.5 C#5:.5 | A4:2 r:1 |
 r:1 G4:.5 G4:.5 A4:.5 C5:.5 | E5:1 G5:.5 E5:.5 C5:1 | r:.5 D5:.5 B4:.5 B4:.5 D5:.5 B4:.5 | G4:2 r:1 | r:.5 E5:.5 E5:.5 D5:.5 C5:.5 E5:.5 | D5:1 C5:1 A4:1 | r:.5 D5:.5 C5:.5 A4:.5 G4:.5 A4:.5 | G4:2 r:1"""
VX = """r:1 D4:.5 D4:.5 G4:.5 A4:.5 | G4:1 F#4:.5 E4:.5 E4:1 | r:.5 G4:.5 C5:.5 C5:.5 B4:.5 A4:.5 | G4:2 r:1 | r:1 B4:.5 A4:.5 G4:.5 D4:.5 | E4:1 G4:.5 B4:.5 E5:1 | r:.5 E5:.5 C#5:.5 C#5:.5 B4:.5 A4:.5 | D5:2 r:1 |
 r:1 C5:.5 C5:.5 E5:.5 D5:.5 | C5:1 A4:.5 G4:.5 E4:1 | r:.5 G4:.5 B4:.5 B4:.5 D5:.5 B4:.5 | B4:2 r:1 | r:.5 A4:.5 C5:.5 E5:.5 D5:.5 C5:.5 | A4:1 F#4:1 A4:1 | r:.5 C5:.5 B4:.5 A4:.5 D5:.5 C5:.5 | B4:2 r:1"""
VL = """r:1 G5:.5 G5:.5 E5:.5 D5:.5 | E5:1 G5:.5 E5:.5 B4:1 | r:.5 E5:.5 E5:.5 G5:.5 E5:.5 C5:.5 | D5:2 r:1 | r:1 B4:.5 D5:.5 G5:.5 D5:.5 | B5:1 G5:.5 E5:.5 D5:1 | r:.5 E5:.5 G5:.5 E5:.5 C#5:.5 E5:.5 | D5:2 r:1 |
 r:1 E5:.5 G5:.5 E5:.5 D5:.5 | C5:1 E5:.5 D5:.5 C5:1 | r:.5 D5:.5 G5:.5 D5:.5 B4:.5 D5:.5 | E5:2 r:1 | r:.5 C5:.5 E5:.5 E5:.5 D5:.5 C5:.5 | A4:1 D5:1 F#5:1 | r:.5 F#5:.5 E5:.5 D5:.5 C5:.5 A4:.5 | G4:2 r:1"""
FF = " | ".join(["r:3"] * 3 + ["r:1.5 D5:.5 G5:.5 B5:.5"] + ["r:3"] * 3 + ["r:1.5 F#5:.5 A5:.5 D6:.5"] + ["r:3"] * 3 + ["r:1.5 B5:.5 G5:.5 E5:.5"] + ["r:3"] * 3 + ["r:1.5 A5:.5 G5:1"])
FG = " | ".join(["r:3"] * 3 + ["r:1 B5:.5 A5:.5 G5:1"] + ["r:3"] * 3 + ["r:1 D5:.5 E5:.5 F#5:1"] + ["r:3"] * 3 + ["r:1 E5:.5 F#5:.5 G5:1"] + ["r:3"] * 3 + ["r:1 G5:.5 B5:.5 D6:1"])
HM2 = "B4:.5 D5:.5 G5:.5 B5:.5 A5:.5 G5:.5 | E5:.5 G5:.5 B5:1 G5:1 | C6:1 B5:.5 G5:.5 E5:1 | D5:2 B4:1 | G5:1 A5:.5 B5:.5 D6:1 | B5:.5 G5:.5 E5:2 | F#5:.5 A5:.5 C6:1 A5:1 | G5:2.5 r:.5"
HM3 = "G5:1.5 F#5:.5 G5:1 | B5:1 G5:.5 E5:.5 B4:1 | E5:.5 G5:.5 C6:1 B5:1 | D6:3 | B5:.5 A5:.5 G5:1 D5:1 | G5:.5 E5:.5 B4:2 | C5:.5 D5:.5 F#5:1 A5:1 | G5:2.5 r:.5"
BW = "0:4:R 4:4:3 8:4:5 || 0:4:R 4:4:5 8:4:A"
HM = """D5:1 B4:.5 D5:.5 G5:1 | E5:1.5 D5:.5 B4:1 | C5:1 E5:.5 D5:.5 C5:1 | D5:3 | B4:.5 D5:.5 G5:1 F#5:.5 E5:.5 | E5:1 D5:1 B4:1 | A4:1 C5:.5 B4:.5 A4:1 | G4:2.5 r:.5"""
VC = "G | Em | C | G | G | Em | A7 | D | C | C | G | Em | C | D | D7 | G"
HC = "G | Em | C | G | G | Em | D7 | G"
BV = "0:7:R 8:4:5 || 0:7:R 8:4:A"
AC, AC2, AC3 = [("ac", "D...d.u.d.u.")], [("ac", "D..ud.u.d.ud")], [("ac", "D.......d...")]
s = Song("The Ferryman's Receipt", 126, {
    "ld": track("Clarinet", 71, mix=1), "vi": track("Fiddle", 40, pan=.3, mix=0), "ac": track("Acoustic Guitar", 25, pan=-.25, mix=-1), "or": track("Organ", 16, pan=.35, mix=-8), "pn": track("Tack Piano", 1, pan=-.4, mix=-8),
    "bs": track("Upright Bass", 32, mix=0), "dr": kit("Roots Kit", -3, gm=32)}, meter=3, swing=.06, seed=65, by="In the spirit of Bob Dylan")
hd = [("or", 3, 55, 71, 58)]; PN = [("pn", "....x...x...", 3, 59, 76)]
s.sec("Intro", HC, strum=AC, bass=BV, lead=("vi", HM), vel=.86)
WORDS = ["""Well, the ferryman asked for a coin or a story
I told him that I'd spent the both of them today
He said, son, there's a banker, a priest and a jury
And not one of them could find the words to pay
So I gave him my watch and he threw it in the river
He said, time is a thing that the water has got
And he wrote me a paper and he signed it with a feather
It said, paid in full for what you're not""",
"""Now the banker was counting the waves as they came in
He had them all entered in columns of two
He said, somebody owes me for each one that's breaking
I said, mister, I believe that it's you
And the priest had a ticket for somebody holy
He'd held it so long that the ink had run dry
And he asked me the time, and I told him, it's over
Paid in full, and he started to cry""",
"""And the jury was twelve empty chairs in the moonlight
They'd all reached a verdict and gone home to bed
They had pinned it with care to the back of the witness
Who read it, and shook his old head
It said, guilty of standing where everyone stood once
And guilty of leaving the way that they came
And the fine for the crime is a song, if you've got one
Paid in full, and sign here with your name""",
"""So if you come down where the lanterns are hanging
And you see an old boat with no oar and no sail
Don't you offer him silver, don't offer him sorrow
He's a drawer full of both, and they're stale
Just you tell him the truth, if you happen to have it
And if you do not, then just hold out your hand
And he'll write you a paper and sign with a feather
Paid in full, and you'll step on the land"""]
s.sec("Verse 1", VC, 2, strum=AC, bass=BV, lead=("ld", V + " | " + VB), vel=.84, words=WORDS[0])
s.sec("Verse 2", VC, 2, strum=AC, bass=BV, drums=W, lead=[("vi", FF + " | " + FG, 0, 62, True), ("ld", VB + " | " + VX)], hold=hd, vel=.9, words=WORDS[1])
s.sec("Fiddle 1", HC, strum=AC, bass=BV, drums=W, fill=FILL, lead=("vi", HM), hold=hd, comp=PN, vel=.96)
s.sec("Verse 3", VC, 2, strum=AC3, bass="0:11:R", lead=("ld", VX + " | " + VB), hold=[("or", 3, 52, 69, 66)], vel=.86, words=WORDS[2])
s.sec("Fiddle 2", HC, strum=AC2, bass=BW, drums=W2, fill=FILL, lead=("vi", HM2), hold=hd, comp=PN, vel=1.02)
s.sec("Verse 4", VC, 2, strum=AC2, bass=BW, drums=W2, fill=FILL, lead=[("vi", FG + " | " + FF, 0, 70, True), ("ld", VL + " | " + V)], hold=hd, comp=PN, vel=1.0, words=WORDS[3])
s.sec("Ending", HC, strum=AC, bass=BV, drums=W, lead=("vi", HM3), hold=hd, vel=.92)
s.end("G", ("ac",), 6)
s.tag = "singing, wry, nasal folk storyteller"; s.wet = .08; s.space = .6; s.ride = {"Verse 3": -1, "Verse 4": 1}
s.air = 1
