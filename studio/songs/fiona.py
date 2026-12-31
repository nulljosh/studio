from band import Song, track, kit
# He packed her things in a box and wrote one word on the side. The piano stamps about like somebody upstairs, the drums are mostly kitchen, the words come too fast for the bar, and by the end the box has a better job.
D1 = {"K": "x.....x...x....." "x.....x.....x.x.", "X": "....x..x....x..." "....x.......x..x", "T": "..x.......x....." "..x...x.........", "3": "................" "..........x....."}
D2 = {"K": "x....xx...x..x.." "x.....x...x.x...", "S": "....X..g....X..." "....X.......X..g", "T": "x.x.x.x.x.x.x.x.", "L": "....x.......x...", "3": "................" "..............x."}
D3 = {"K": "x....xx...x..x.." "x..x..x...x.x..." "x....xx...x..x.." "x.x...x.x...x...", "S": "....X..g....X..g" "....X....g..X.g." "....X..g....X..g" "....X..g..g.X.X.", "R": "x.x.x.x.x.x.x.x.", "L": "....x.......x...", "C": "x..............." "................" "................" "................", "3": "................" "..............x."}
POTS = {"T": "x..x..x.x..x..x." "x..x..x...x.x.x.", "X": "....x..x....x..." "....x.....x.x...", "2": "..x.......x....." "..x.....x.......", "3": "x.......x......." "x.......x.....x."}
FILL = {"K": "x.....x.....x...", "S": "....X.xXx.X.XXXX", "2": "..x.......x....."}
VC, BC, QC, TC = "Dm | Gm6 | Dm | A7 | Dm | Gm6 | Bb7 | A7", "D | F#m7 | G | Gm6 | D | Bm7 | Em7 | A7sus4", "D6 | Gm6 | D6 | A7 | Bm7 | Gm6 | Em7 | A7", "G | D | Em7 | A7 | G | D | A7 | D"
CC = "Bb | F | Gm7 | A7 | Bb | F/A | Gm7 | A7 | Bb | C | Am7 | Dm | Gm7 | Dm/F | Em7b5 | A7"
V1 = """D4:.5 F4:.5 A4:.5 A4:.5 D5:.5 A4:.5 F4:.5 A4:.5 | Bb4:.5 A4:.5 G4:.5 E4:.5 D4:1 r:1 | r:.5 A4:.5 D5:.5 D5:.5 F5:.5 E5:.5 D5:.5 A4:.5 | r:.5 C#5:.5 E5:1 C#5:.5 A4:1.5 | r:.5 F4:.5 A4:.5 A4:.5 D5:.5 A4:.5 F4:.5 F4:.5 | G4:1 Bb4:.5 A4:.5 G4:1 r:1 | r:.5 Bb4:.5 D5:.5 D5:.5 F5:.5 D5:.5 Bb4:.5 D5:.5 | C#5:.5 C#5:.5 G4:1 A4:1 r:1"""
V2 = """A4:.5 D5:.5 F5:.5 D5:.5 A4:.5 D5:.5 F5:.5 D5:.5 | E5:1 D5:.5 Bb4:.5 G4:1 r:1 | r:.5 A4:.5 D5:.5 F5:.5 A5:.5 F5:.5 D5:.5 F5:.5 | E5:.5 C#5:.5 E5:.5 C#5:.5 A4:1 r:1 | r:1 F5:.5 F5:.5 D5:.5 F5:.5 A5:.5 F5:.5 | D5:.5 D5:.5 Bb4:.5 D5:.5 G5:1 r:1 | r:1 D5:.5 D5:.5 F5:.5 D5:.5 Ab5:.5 F5:.5 | E5:.5 C#5:.5 G4:1 A4:1 r:1"""
V3 = """r:.5 D4:.5 F4:.5 F4:.5 A4:.5 A4:.5 F4:.5 A4:.5 | Bb4:.5 A4:.5 G4:1 D5:1 r:1 | r:.5 D5:.5 D5:.5 A4:.5 D5:.5 F5:.5 D5:.5 A4:.5 | C#5:.5 C#5:.5 E5:1 A4:1 r:1 | A4:.5 A4:.5 D5:.5 A4:.5 F5:.5 D5:.5 A4:.5 D5:.5 | E5:1 D5:.5 Bb4:.5 G4:1 r:1 | r:.5 D5:.5 F5:.5 D5:.5 Bb4:.5 D5:.5 F5:.5 D5:.5 | E5:.5 C#5:.5 G4:1 A4:1 r:1"""
BR = """A4:.5 F#4:.5 F#4:.5 D5:1 A4:.5 r:1 | C#5:.5 A4:.5 A4:.5 E5:1.5 r:1 | B4:.5 G4:.5 G4:.5 D5:1 B4:.5 G4:.5 r:.5 | Bb4:.5 G4:.5 G4:.5 E4:1.5 r:1 | A4:.5 F#4:.5 F#4:.5 D5:1 D5:.5 A4:.5 r:.5 | F#5:.5 D5:.5 D5:.5 B4:1.5 r:1 | G4:.5 G4:.5 B4:.5 E5:1 D5:.5 B4:.5 r:.5 | D5:.5 D5:.5 E5:.5 A4:1.5 r:1"""
V4 = """r:.5 A4:.5 A4:.5 F#4:.5 D5:.5 D5:.5 B4:.5 A4:.5 | r:.5 G4:.5 Bb4:.5 D5:.5 E5:1 r:1 | A4:.5 A4:.5 D5:.5 D5:.5 B4:.5 F#5:.5 D5:.5 D5:.5 | E5:1 C#5:1 A4:1 r:1 | F#4:.5 A4:.5 D5:.5 D5:.5 F#5:.5 D5:.5 B4:.5 r:.5 | G4:.5 Bb4:.5 D5:.5 Bb4:.5 G4:1 r:1 | r:.5 B4:.5 B4:.5 E5:.5 D5:.5 E5:1 r:.5 | C#5:.5 C#5:.5 E5:1 C#5:.5 A4:1.5"""
C1 = """D5:.5 D5:.5 F5:1.5 D5:.5 F5:.5 D5:.5 | C5:1 A4:2 r:1 | r:.5 Bb4:.5 D5:.5 D5:.5 F5:.5 D5:.5 Bb4:.5 D5:.5 | E5:1 G5:1 E5:1 r:1 | r:.5 D5:.5 Bb5:1.5 F5:.5 D5:.5 F5:.5 | A5:1 F5:2 r:1 | D5:.5 F5:.5 G5:1 F5:.5 D5:.5 Bb4:.5 D5:.5 | E5:3 r:1 |
 F5:.5 F5:.5 Bb5:1.5 F5:.5 D5:.5 F5:.5 | E5:1 G5:2 r:1 | E5:.5 E5:.5 G5:1 E5:.5 C5:.5 E5:.5 D5:.5 | A4:3 r:1 | r:.5 D5:.5 Bb5:1.5 G5:.5 F5:.5 D5:.5 | F5:1 D5:2 r:1 | r:.5 E5:.5 G5:.5 G5:.5 Bb5:.5 G5:.5 E5:.5 D5:.5 | C#5:1 E5:1 A4:1 r:1"""
C2 = C1.split(" |\n")[0].split("| r:.5 D5:.5 Bb5:1.5")[0] + """| r:.5 F5:.5 D6:1.5 Bb5:.5 F5:.5 Bb5:.5 | C6:1 A5:2 r:1 | Bb5:.5 Bb5:.5 G5:1 D5:.5 F5:.5 G5:.5 F5:.5 | E5:3 r:1 |
 D5:.5 F5:.5 D6:1.5 Bb5:.5 F5:.5 D5:.5 | G5:1 E5:2 r:1 | C5:.5 E5:.5 A5:1 G5:.5 E5:.5 G5:.5 E5:.5 | F5:3 r:1 | r:.5 G5:.5 D6:1.5 Bb5:.5 G5:.5 F5:.5 | A5:1 F5:2 r:1 | r:.5 G5:.5 Bb5:.5 Bb5:.5 D6:.5 Bb5:.5 G5:.5 E5:.5 | E5:1 C#5:1 A4:1 r:1"""
TG = """D5:.5 D5:.5 B4:.5 G5:1.5 D5:.5 r:.5 | F#5:2 r:2 | r:.5 B4:.5 E5:.5 E5:.5 G5:.5 E5:.5 B4:.5 E5:.5 | E5:1 C#5:1 A4:1 r:1 | D5:.5 D5:.5 G5:.5 B5:1.5 G5:.5 r:.5 | A5:2 r:2 | C#5:.5 E5:.5 G5:1 r:.5 E5:.5 E5:.5 C#5:.5 | D5:.5 F#5:.5 D5:2 r:1"""
J = " | ".join
# left hand: somebody walking up and down upstairs
L = {"Dm": "D3:.5 A3:.5 r:.5 D3:.5 F3:.5 r:.5 A3:.5 C#4:.5", "Dm2": "D3:.5 r:.5 F3:.5 A3:.5 r:.5 D4:.5 C4:.5 A3:.5", "Gm": "G3:.5 D4:.5 r:.5 G3:.5 Bb3:.5 r:.5 E4:.5 D4:.5", "Gm2": "G3:.5 r:.5 Bb3:.5 D4:.5 r:.5 E4:.5 Bb3:.5 G3:.5",
     "A": "A3:.5 E4:.5 r:.5 A3:.5 C#4:.5 r:.5 G3:.5 E3:.5", "A2": "A3:.5 r:.5 C#4:.5 E4:.5 G4:1 E4:.5 C#4:.5", "Bb": "Bb3:.5 F4:.5 r:.5 Bb3:.5 D4:.5 r:.5 Ab3:.5 F3:.5"}
LH, LH2 = J(L[k] for k in "Dm Gm Dm2 A Dm Gm2 Bb A2".split()), J(L[k] for k in "Dm2 Gm2 Dm A2 Dm2 Gm Bb A".split())
RH = J(["r:4", "r:2.5 G5:.5' E5:.5' D5:.5'", "r:4", "r:3 G5:.5' C#5:.5'", "r:4", "r:3 Bb5:.5' E5:.5'", "r:4", "r:3 C#5:.5' E5:.5'"])
CLR = J(["r:3 F5:.5 D5:.5", "r:1 F5:1 C5:2", "r:4", "r:3 C#5:.5 E5:.5", "r:3 D5:.5 F5:.5", "r:1 C5:1 F5:2", "r:3 G5:.5 Bb5:.5", "A5:1 G5:.5 E5:.5 C#5:2", "r:4", "r:2 C5:1 E5:1", "r:4", "D5:1 F5:1 A5:2", "r:4", "r:1 A5:1 F5:2", "r:4", "r:3 G5:.5 E5:.5"])
s = Song("You Wrote Miscellaneous", 104, {
    "ld": track("The Tune", 54, mix=1), "bv": track("Her Again", 53, pan=.3, mix=-6), "pn": track("Upstairs Piano", 0, pan=-.1, mix=0), "vb": track("Vibraphone", 11, pan=.35, mix=-8), "cl": track("Clarinet", 71, pan=.4, mix=-7), "tb": track("Trombone", 57, pan=-.35, mix=-8),
    "st": track("Low Strings", 48, pan=.15, mix=-8), "bs": track("Upright Bass", 32, mix=2), "dr": kit("Speakeasy Kit", 0, gm=8)}, swing=.16, unit=8, seed=1996, by="In the spirit of Fiona Apple")
BA = "0:4:R 6:2:R 8:4:5 14:2:A || 0:3:R 4:4:3 10:2:5 12:4:A || 0:4:R 6:2:5 8:2:R 12:4:3 || 0:3:R 4:2:5 8:4:R 12:2:3 14:2:A"
PN = [("pn", "x..x..x.x..x..x." "x.x...x.x..x....", 4, 57, 76, 1)]; PN2 = [("pn", "x.xx..x.x.x...x." "x..x..x.x.x.x...", 4, 58, 78, 1)]
s.sec("Upstairs", "Dm | Gm6 | Dm | A7", lead=[("pn", J([L["Dm"], L["Gm"], L["Dm2"], L["A2"]]), -12, 84, False), ("pn", "r:2 A5:.5' G#5:.5' A5:1 | r:3 G5:.5' E5:.5' | r:2 F5:.5' E5:.5' D5:1 | r:3 C#5:.5' G5:.5'", 0, 74, False)], drums={"T": "................" * 2 + "..x.......x....." "..x...x...x.x...", "3": "x...............", "X": "................" * 2 + "....x..x....x..." * 2}, vel=.78)
s.sec("Verse 1", VC, drums=D1, bass="0:6:R 8:6:5 || 0:6:R 8:4:3 14:2:A", lead=[("pn", LH, -12, 76, False), ("ld", V1)], vel=.84, words="""You packed up my things in a box from the liquor store
And you folded the sweaters, I'll give you that
You put in the lamp and the good frying pan
And the wheel from my bike, which you'd let go flat""")
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=BA, lead=[("pn", LH2, -12, 80, False), ("pn", RH, 0, 66, False), ("ld", V2)], hold=[("st", 2, 48, 64, 58)], vel=.89, words="""Then you took out a marker, you took off the lid
And you stood there, I know you, you stood there a while
You could have put kitchen, you could have put hers
You could have put fragile. That's more your style""")
HOOK = """But you wrote Miscellaneous
In capital letters, and spelled it right
You wrote Miscellaneous
And I carried it home that night
Seven years and a roll of tape
And one word to cover it all
You wrote Miscellaneous
You ran out of box, so the S is small"""
CH = dict(fill=FILL, bass=BA, harm=("bv", 82), crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=D2, comp=PN, lead=[("cl", CLR, 0, 64, False), ("ld", C1)], hold=[("st", 3, 53, 72, 66)], vel=1.02, **CH)
s.sec("Pots and pans", "Dm | Gm6 | Bb7 | A7", drums=POTS, lead=[("pn", J([L["Dm2"], L["Gm2"], L["Bb"], L["A"]]), -12, 92, False), ("tb", "D4:1 F4:.5 D4:.5 A3:2 | Bb3:1 D4:.5 E4:.5 D4:2 | Ab3:1 Bb3:.5 D4:.5 F4:2 | E4:.5 C#4:.5 A3:3", 0, 84, False), ("vb", "r:2 A5:.5 F5:.5 D5:1 | r:2 E5:.5 G5:.5 Bb5:1 | r:2 Ab5:.5 F5:.5 D5:1 | r:2 G5:.5 E5:.5 C#5:1", 0, 78, False)], vel=.98)
s.sec("Verse 3", VC, drums={**D1, "T": "................", "P": "....x.......x..."}, fill=FILL, bass=BA, lead=[("pn", LH, -12, 74, False), ("vb", RH.replace("'", ""), 0, 62, False), ("ld", V3)], vel=.86, words="""My sister came over and opened it up
She said, this is all good stuff, this is all good
There's a lamp and a pan and a jar full of screws
I turned it around, and she sat where she stood""")
s.sec("Bridge", BC, comp=[("pn", "x.......x......." "x.......x...x...", 4, 57, 76, 1)], hold=[("st", 4, 50, 71, 70)], bass="0:15:R", lead=[("vb", "r:3 A5:.5 F#5:.5 | r:4 | r:3.5 B5:.5 | r:3 G5:.5 E5:.5 | r:4 | r:3 F#5:.5 A5:.5 | r:4 | r:3 D5:.5 E5:.5", 0, 54, False), ("ld", BR)], vel=.76, words="""I was the pan and I was the light
I was the key to the top of the stairs
I was the tall one who reached for the plates
I was the one who cut everyone's hair""")
s.sec("Chorus 2", CC, drums=D3, comp=PN2, lead=[("tb", J(["Bb3:2 D4:2", "C4:2 A3:2", "Bb3:2 G3:2", "A3:1 C#4:1 E4:2", "D4:2 F4:2", "C4:2 F4:2", "D4:2 Bb3:2", "C#4:1 E4:3", "F4:2 D4:2", "E4:2 C4:2", "C4:2 E4:2", "D4:1 F4:3", "Bb3:2 D4:2", "A3:2 F3:2", "G3:2 Bb3:2", "C#4:2 A3:2"]), 0, 70, False), ("cl", CLR.replace("A5:2 | r:4 | r:1 A5:1 F5:2", "F5:2 | r:4 | r:1 F5:1 A5:2"), 0, 70, False), ("ld", C2)], hold=[("st", 4, 53, 74, 76)], vel=1.09, **CH)
s.sec("Verse 4", QC, comp=[("pn", "x.....x.x......." "x.....x...x.....", 4, 57, 74)], bass="0:6:R 8:6:5", drums={"X": "....x.......x...", "K": "x.........x....."}, fill=FILL, lead=[("cl", "r:4 | r:3 E5:.5 D5:.5 | r:4 | r:3 G5:.5 E5:.5 | r:4 | r:3 D5:.5 Bb4:.5 | r:4 | r:4", 0, 56, False), ("ld", V4)], vel=.8, words="""So I bought my own marker, the big fat kind
And I crossed out the word with a nice straight line
It's got Christmas lights in it, it lives in the hall
I wrote Christmas lights. That's the word. That's all""")
s.sec("Last chorus", TC, drums=D3, fill=FILL, bass=BA, comp=PN2, lead=[("vb", "r:3 B5:.5 D6:.5 | r:2 A5:.5 F#5:.5 D5:1 | r:4 | r:3 E5:.5 G5:.5 | r:3 D6:.5 B5:.5 | r:2 F#5:.5 A5:.5 D6:1 | r:4 | r:3 A5:.5 D6:.5", 0, 74, False), ("ld", TG)], harm=("bv", 82), hold=[("st", 4, 55, 74, 76)], vel=1.06, crash=True, words="""Now it says Christmas Lights
In capital letters, and spelled it right
Now it says Christmas Lights
And they work. I plugged them in last night""")
s.end("D6", ("pn", "vb"), 6)
s.own_drums = True; s.drums_over = -2; s.space = .6; s.feel = "rock"; s.ride = {"Verse 1": -1, "Bridge": -1, "Chorus 2": 1}
s.tag = "singing, low dry female voice, fast wordy piano song, sharp"; s.wet = .08
