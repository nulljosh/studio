from band import Song, track, kit
# Kids a long way from any ocean, with a garden hose and total faith.
D1 = {"K": "x.......x.x.....", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
D2 = {"K": "x.....x.x......." "x.x.....x.x.....", "S": "....X.X.....X..." "....X.......X.X.", "H": "x.x.x.x.x.x.x.x.", "T": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.....x.x.x....." "x.x...x.x.......", "S": "....X.X.....X..." "....X.......XXXX", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................", "T": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x...x...x...x...", "S": "X.XXX.XX........", "1": "........XXX.....", "2": "............XX..", "3": "..............XX"}
VC, CC, BC = "F | Dm7 | Gm7 | C7 | F | Dm7 | Bb | C7", "Bb | C/Bb | Am7 | Dm7 | Gm7 | C7 | F | C7", "Ab | Fm7 | Dbmaj7 | Eb7 | Ab | Cm7 | Dbmaj7 | C7"
V1 = """r:.5 C5:.5 C5:.5 A4:.5 F4:.5 A4:.5 C5:1 | D5:1 C5:.5 A4:.5 F4:1 r:1 | r:.5 D5:.5 D5:.5 Bb4:.5 G4:.5 Bb4:.5 D5:1 | E5:1 C5:.5 Bb4:.5 G4:1 r:1 | F5:.5 F5:.5 C5:.5 A4:.5 C5:1 F5:1 | r:.5 D5:.5 F5:.5 D5:.5 C5:.5 A4:.5 F4:1 | r:.5 Bb4:.5 D5:.5 F5:.5 D5:.5 Bb4:.5 F4:1 | G4:.5 C5:.5 E5:1 C5:1 r:1"""
V2 = """A4:.5 C5:.5 F5:.5 C5:.5 A4:1 C5:1 | r:.5 F5:.5 D5:.5 A4:.5 C5:1 A4:1 | Bb4:.5 D5:.5 G5:.5 D5:.5 Bb4:1 D5:1 | C5:.5 E5:.5 G5:1 E5:1 r:1 | r:.5 F5:.5 A5:.5 F5:.5 C5:1 A4:1 | D5:.5 D5:.5 F5:.5 A5:.5 F5:1 D5:1 | D5:.5 F5:.5 Bb5:1 F5:.5 D5:.5 Bb4:1 | E5:1 G5:.5 E5:.5 C5:1 r:1"""
C1 = """D5:1 F5:1 Bb5:1.5 F5:.5 | E5:1 G5:1 E5:1 r:1 | r:.5 E5:.5 G5:1 E5:.5 C5:.5 A4:1 | F5:1 D5:1 A4:1 r:1 | Bb4:.5 D5:.5 G5:1 F5:.5 D5:.5 Bb4:1 | C5:.5 E5:.5 Bb5:1 G5:1 E5:1 | A5:1.5 F5:.5 C5:1 F5:1 | E5:1 G5:1 C5:1 r:1"""
C2 = """F5:1 Bb5:1 D6:1.5 Bb5:.5 | G5:1 C6:1 G5:1 r:1 | C6:.5 G5:.5 E5:1 G5:.5 E5:.5 C5:1 | A5:1 F5:1 D5:1 r:1 | G5:.5 Bb5:.5 D6:1 Bb5:.5 G5:.5 D5:1 | E5:.5 G5:.5 C6:1 Bb5:1 G5:1 | F5:1.5 A5:.5 C6:1 A5:1 | G5:1 E5:1 C5:1 r:1"""
BR = """C5:2 Eb5:1 Ab5:1 | Ab5:1.5 F5:.5 C5:1 r:1 | F5:2 Ab5:1 C6:1 | Bb5:1.5 G5:.5 Eb5:1 r:1 | r:1 Eb5:1 Ab5:1 C6:1 | Bb5:1 G5:1 Eb5:1 r:1 | Ab5:1 F5:1 Db5:1 F5:1 | E5:2 G5:1 r:1"""
OR = """r:1 A5:.5 C6:.5 F6:.5 C6:.5 A5:1 | F5:.5 A5:.5 D6:1 C6:.5 A5:.5 F5:1 | r:.5 G5:.5 Bb5:.5 D6:.5 F6:.5 D6:.5 Bb5:1 | C6:.5 Bb5:.5 G5:.5 E5:.5 C5:1 r:1 | F5:.5 A5:.5 C6:.5 F6:.5 A5:1 C6:1 | D6:1 A5:.5 F5:.5 D5:1 A5:1 | Bb5:.5 D6:.5 F6:1 D6:.5 Bb5:.5 F5:1 | E5:.5 G5:.5 Bb5:.5 C6:.5 E6:1 r:1"""
OOH = lambda v: [("bv", 4, 57, 77, v)]
BA = "0:3:R 4:3:5 8:3:O 12:3:5 || 0:3:R 4:3:3 8:3:5 12:2:3 14:2:A || 0:3:O 4:3:5 8:3:3 12:3:5 || 0:3:R 4:3:5 8:2:3 10:2:5 12:2:6 14:2:A"
s = Song("Ninety Miles from the Beach", 126, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=.2, mix=-5), "b2": track("Voices Behind", 53, pan=-.35, mix=-6), "gt": track("Clean Guitar", 27, pan=-.45, mix=-5), "or": track("Organ", 16, pan=.35, mix=-6), "gl": track("Carousel Bells", 11, pan=.5, mix=-11),
    "pn": track("Tack Piano", 1, pan=-.2, mix=-7), "fl": track("Flute", 73, pan=.1, mix=-8), "bs": track("Bass", 34, mix=2), "dr": kit("Liverpool Kit", 0, gm=8)}, swing=.1, seed=1966, by="In the spirit of the Beach Boys")
PN = [("pn", "x...x...x...x...", 4, 57, 76)]; PN2 = [("pn", "x.x.x.x.x.x.x.x.", 4, 57, 76, 1)]; GT = [("gt", "..D...D...D...Du" "..D...D...D.D...")]
ECHO = "r:4 | r:2 A4:.5 C5:.5 F5:1 | r:4 | r:2 G4:.5 C5:.5 E5:1 | r:4 | r:2 F4:.5 A4:.5 D5:1 | r:4 | r:2 E5:.5 C5:.5 G4:1"
ECH2 = "r:3 F5:.5 D5:.5 | r:3 G5:.5 E5:.5 | r:3 C5:.5 E5:.5 | r:3 D5:.5 F5:.5 | r:3 D5:.5 G5:.5 | r:3 E5:.5 G5:.5 | r:3 C5:.5 A4:.5 | r:3 E5:.5 G5:.5"
s.sec("Intro", "F | Dm7 | Gm7 | C7", hold=OOH(72) + [("b2", 3, 53, 69, 60)], comp=PN, lead=("gl", "C6:1 A5:.5 F5:.5 C5:2 | D6:1 A5:.5 F5:.5 D5:2 | Bb5:1 G5:.5 D5:.5 G5:2 | E5:.5 G5:.5 C6:1 Bb5:1 r:1", 0, 58, False), vel=.8)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, strum=GT, comp=PN, lead=[("b2", ECHO, 0, 56, False), ("ld", V1)], vel=.9, words="""Bobby's got a surfboard leaning on the fence
He's never seen a wave, it doesn't make much sense
He waxes it on Saturdays and stands there on the lawn
And Judy turns the sprinkler on""")
HOOK = "We're ninety miles from the beach\nBut the garden hose will reach\nKick your shoes off, shut your eyes\nMom says dinner's at high tide"
CH = dict(bass=BA, strum=GT, comp=PN2, words=HOOK, crash=True, harm=("bv", 92), hold=[("or", 3, 57, 74, 70)])
s.sec("Chorus 1", CC, drums=D2, fill=FILL, lead=[("b2", ECH2, 0, 66, False), ("ld", C1)], vel=1.02, **CH)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=BA, strum=GT, comp=PN, hold=OOH(52), lead=[("fl", ECHO, 12, 60, False), ("ld", V2)], vel=.93, words="""My sister's selling seashells from a catalogue
My dad put up a lifeguard chair to supervise the dog
The weatherman says sunny with a zero chance of tide
So grab a towel and get in line""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, lead=[("b2", ECH2.replace("F5:.5 D5:.5", "D5:.5 F5:.5"), 0, 68, False), ("ld", C2)], vel=1.04, **CH)
s.sec("Organ", VC, drums=D2, fill=FILL, bass=BA, strum=GT, comp=PN2, hold=OOH(66), lead=("or", OR, 0, 86, False), vel=1.0)
s.sec("Just voices", BC, bass="0:7:R 8:7:5", hold=OOH(86) + [("b2", 3, 52, 69, 78)], comp=[("pn", "x...............", 4, 55, 74)], lead=("ld", BR), vel=.8, words="""And one day I'll go and see it
They say it goes on and on
But I bet that it's cold, and I bet that it's loud
And nobody leaves the porch light on""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, lead=[("b2", ECH2 + " | " + ECH2.replace("G5:.5 E5:.5", "E5:.5 G5:.5"), 0, 72, False), ("gl", "r:4 | " * 8 + OR.replace("6", "5").replace("A5", "A4"), 12, 50, False), ("ld", C1 + " | " + C2)], vel=1.08, **{**CH, "words": HOOK + "\n" + HOOK})
s.sec("Last ones in", "F | Dm7 | Gm7 | C7", drums=D1, bass=BA, hold=OOH(84) + [("b2", 3, 53, 69, 74)], comp=PN, lead=("ld", "A5:1 F5:1 C5:2 | F5:1 D5:1 A4:2 | D5:1 G5:1 Bb5:2 | G5:1 E5:1 C5:2"), vel=.86, words="(ooh)\nNinety miles from the beach")
s.end("F", ("pn", "bv"), 5)
s.own_drums = True; s.drums_over = -2; s.space = .9; s.ride = {"Verse 1": -1, "Chorus 3": 1}
s.tag = "singing, bright stacked harmonies, sunny, sweet"; s.wet = .2
