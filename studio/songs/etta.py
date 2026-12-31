from band import Song, track, kit
# A blue dress that zips up the back, and nobody in the house to zip it. Six slow eighths to the bar, a big string section, and the woman next door.
D1 = {"K": "x.....o....." "x.....o...o." "x.....o....." "x...o.o.....", "X": "......X.....", "H": "x.x.x.x.x.x."}
D2 = {"K": "x.....x...x." "x...x.x....." "x.....x...x." "x...x.x...o.", "S": "......X....." "......X....g" "......X....." "......X..g.g", "R": "x.x.x.x.x.x.", "T": "......x....."}
D3 = {**D2, "R": "x.x.x.x.x.x." "x.xxx.x.x.x.", "T": "x.x.x.x.x.x."}
HUSH = {"X": "......o.....", "R": "x...o.x...o."}
FILL = {"K": "x.....x.....", "S": "......X.xxXX", "1": "..x.x.......", "3": "........x.x."}; STOP = {"K": "x.....x.....", "S": "......X....."}
VC = "Bb | D7/F# | Gm7 | Bb7/F | Ebmaj7 | Ebm6 | Bb/F | F7sus4 F7"; CC = "Ebmaj7 | Edim7 | Bb/F | G7 | C9 | F7sus4 F7 | Bb | F7sus4"
BC = "Gm7 | D7 | Ebmaj7 | Bb | C9 | C9 | F7sus4 | F7#9"; V3C = "Gm7 | D7/F# | Bb/F | Edim7 | Ebmaj7 | Bb/D | C9 | F7sus4 F7"
V1 = """r:.5 D5:.5 D5:.5 C5:.5 D5:.5 F5:.5 | r:.25 C5:.25 F#5:.5 D5:.5 C5:.5 A4:1 | r:.5 D5:.5 G5:.5 F5:.5 D5:.5 Bb4:.5 | r:.5 D5:.25 D5:.25 F5:.5 Ab5:.5 F5:1 | r:.5 G4:.5 Bb4:.5 Bb4:.5 D5:.5 Eb5:.5 | r:.5 C5:.25 C5:.25 Eb5:.5 C5:.5 Bb4:.5 Gb4:.5 | r:.5 F4:.5 Bb4:.5 C5:.5 D5:.5 F5:.5 | r:.5 Eb5:.25 Eb5:.25 C5:.5 Bb4:.5 C5:.5 A4:.5 |
 D5:.5 F5:.5 D5:.5 G5:.5 F5:.5 D5:.5 | r:.5 F#5:.5 A5:.5 F#5:.5 D5:.5 C5:.5 | Bb5:.5 G5:.5 F5:.5 G5:.5 D5:.5 F5:.5 | r:.5 D5:.5 F5:.5 D5:.25 F5:.25 Bb4:1 | r:.5 G5:.5 G5:.5 Bb5:.5 G5:.5 Eb5:.5 | r:.5 Eb5:.25 Eb5:.25 Gb5:.5 Eb5:.5 C5:.5 Bb4:.5 | D5:.5 D5:.5 F5:.5 D5:.5 Bb4:.5 C5:.5 | r:.5 C5:.5 Eb5:.5 C5:.25 Eb5:.25 F5:1"""
V2 = """F5:.5 D5:.5 D5:.5 F5:.5 Bb5:1 | r:.5 A5:.25 A5:.25 F#5:.5 A5:.5 F#5:.5 D5:.5 | D5:.5 G5:.5 G5:.5 Bb5:.5 G5:.5 F5:.5 | r:.5 D5:.5 F5:.5 Ab5:.5 F5:.5 D5:.5 | Bb4:.5 G5:.5 G5:.5 F5:.5 G5:1 | r:.5 Eb5:.25 Eb5:.25 Gb5:1 Eb5:.25 C5:.25 Eb5:.5 | D5:.5 F5:.5 D5:.5 Bb4:.5 F5:.5 D5:.5 | r:.5 C5:.5 Eb5:.5 C5:.5 A4:.5 C5:.5 |
 D5:.5 Bb5:.5 Bb5:.5 F5:.5 D5:1 | r:.5 C5:.25 C5:.25 D5:.5 F#5:.5 A5:.5 F#5:.5 | D5:.5 F5:.5 G5:.5 F5:.5 D5:.5 Bb4:.5 | r:.5 F5:.5 Ab5:.5 F5:.25 D5:.25 F5:1 | G5:.5 Bb5:.5 G5:.5 F5:.5 Eb5:1 | r:.5 C5:.25 Eb5:.25 Gb5:.5 Bb5:.5 Gb5:.5 Eb5:.5 | Bb4:.5 D5:.5 F5:.5 D5:.5 F5:1 | r:.5 C5:.25 C5:.25 F5:.5 Eb5:.5 C5:.5 F5:.5"""
V3 = """r:.5 Bb4:.25 Bb4:.25 D5:.5 D5:.5 G4:1 | r:.5 A4:.25 A4:.25 D5:.5 C5:.5 A4:.5 F#4:.5 | r:.5 F4:.5 Bb4:.5 D5:.5 F5:.5 D5:.5 | r:.5 Db5:.25 Db5:.25 E5:.5 G5:.5 E5:.5 Db5:.5 | G5:.5 G5:.5 Eb5:.5 D5:.5 Bb4:1 | r:.5 F5:.25 F5:.25 D5:.5 F5:.5 Bb5:.5 F5:.5 | E5:.5 G5:.5 Bb5:.5 G5:.5 E5:1 | r:.5 Eb5:.25 Eb5:.25 C5:.5 Bb4:.5 C5:.5 A4:.5"""
C1 = "Bb5:1 G5:.25 G5:.25 Eb5:.5 G5:1 | r:.5 G5:.5 Bb5:1.25 G5:.75 | F5:1 D5:.25 D5:.25 Bb4:.5 D5:1 | F5:.5 G5:2 r:.5 | r:.5 E5:.5 G5:.5 E5:.5 D5:.5 C5:.5 | Eb5:1.5 C5:1 r:.5 | D5:.5 D5:.5 F5:.5 D5:.5 F5:.5 D5:.5 | C5:.5 Bb4:.5 C5:1.5 r:.5"
C2 = "D6:1 Bb5:.25 Bb5:.25 G5:.5 Bb5:1 | r:.5 G5:.5 C#6:1.25 Bb5:.75 | Bb5:1 F5:.25 F5:.25 D5:.5 F5:1 | B5:.5 D6:2 r:.5 | r:.5 C6:.5 Bb5:.5 G5:.5 E5:.5 G5:.5 | Bb5:1.5 A5:1 r:.5 | F5:.5 F5:.5 D5:.5 F5:.5 Bb5:.5 F5:.5 | Eb5:.5 C5:.5 F5:1.5 r:.5"
C3 = "G5:.5 Bb5:.5 D6:.25 Bb5:.25 G5:.5 Bb5:1 | r:.5 Bb5:.5 C#6:1.5 G5:.5 | F5:.5 Bb5:.5 F5:.25 D5:.25 F5:.5 Bb5:1 | A5:.5 B5:1.5 G5:.5 r:.5 | r:.5 G5:.5 C6:.5 Bb5:.5 G5:.5 E5:.5 | C6:1.5 A5:1 r:.5 | Bb5:.5 F5:.5 D5:.5 F5:.5 D5:.5 F5:.5 | Eb5:.5 F5:.5 Bb5:1.5 r:.5"
BR = "r:.5 D5:.25 D5:.25 G5:1 F5:.5 D5:.5 | F#5:2 r:1 | r:.5 Eb5:.25 Eb5:.25 Bb5:.5 G5:.5 Eb5:.5 G5:.5 | F5:2 r:1 | r:.5 G5:.25 G5:.25 C6:.5 Bb5:.5 G5:.5 E5:.5 | D5:.5 E5:.5 G5:1.5 r:.5 | C5:.5 F5:.5 F5:.5 Eb5:.5 C5:1 | F5:2.5 r:.5"
SX = "r:.5 G5:.5 Bb5:.5 D6:1.5 | C#6:.5 Bb5:.5 G5:.5 E5:.5 G5:1 | F5:.33 D5:.33 F5:.34 Bb5:1.5 A5:.25 F5:.25 | D5:.5 F5:.5 B5:1 G5:1 | E5:.25 G5:.25 Bb5:.5 C6:.5 D6:.5 E6:1 | Eb6:.5 C6:.5 Bb5:.5 A5:.5 F5:.5 C5:.5 | D5:1 F5:.25 G5:.25 F5:.5 D5:.5 Bb4:.5 | C5:.5 Eb5:.5 F5:1.5 r:.5"
ST1 = "D5:3 | C5:3 | Bb4:3 | D5:1.5 Ab4:1.5 | G4:3 | Gb4:3 | F4:3 | Bb4:1.5 A4:1.5"; ST2 = "r:1 G5:1 Bb5:1 | Db6:2 Bb5:1 | F5:3 | r:1 B5:1 D6:1 | E6:2 D6:1 | C6:1.5 A5:1.5 | Bb5:3 | r:1 C6:1 F6:1"
AN = "r:3 | r:2 A5:.5 F#5:.5 | r:3 | r:2.5 F5:.5 | r:3 | r:2.25 /Eb5:.25 C5:.5 | r:3 | r:2.5 Eb5:.5"; AN2 = "r:2.5 F5:.5 | r:3 | r:2.5 Bb4:.5 | r:2.5 Ab4:.25 Bb4:.25 | r:2.5 G4:.5 | r:3 | r:2.5 D5:.5 | r:3"
s = Song("Who's Going to Do My Zipper", 84, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=.3, mix=-7), "pn": track("Piano", 0, pan=-.3, mix=-4), "so": track("Answer Guitar", 27, pan=.4, mix=-5), "sx": track("Saxophone", 66, pan=.1, mix=0), "or": track("Organ", 16, pan=.25, mix=-9),
    "st": track("Strings", 48, pan=-.1, mix=-4), "br": track("Horns", 61, pan=.15, mix=-6), "bs": track("Upright Bass", 32, mix=3), "dr": kit("Motown Revisited Kit", -2, gm=8)}, swing=0, meter=3, seed=1961, by="In the spirit of Etta James")
TR, TR2, PQ = [("pn", "x.x.x.x.x.x.", 3, 57, 74)], [("pn", "x.x.x.x.x.x." "x.x.xxx.x.x.", 4, 58, 79)], [("pn", "x.....x.....", 4, 53, 73)]
B1 = "0:5:R! 6:3:R 10:2:5 || 0:5:R! 6:4:3 10:2:A || 0:5:R! 6:3:3 10:2:5 || 0:3:R! 4:2:3 6:3:5 10:2:A"; B2 = "0:3:R! 4:2:R 6:3:5 10:2:3 || 0:3:R! 4:2:3 6:4:O 10:2:A || 0:3:R! 4:2:3 6:3:5 9:1:6 10:2:5 || 0:5:R! 6:2:5 8:2:3 10:2:A"
s.sec("The mirror", "Bb | D7/F# | Ebmaj7 | F7sus4 F7", bass="0:11:R", comp=PQ, lead=[("st", "D5:1.5 F5:1.5 | F#5:2 A5:1 | G5:1.5 Bb5:1.5 | C6:1.5 A5:1.5", 0, 78, False)], vel=.8)
s.sec("Verse 1", f"{VC} | {VC}", drums=D1, fill=STOP, bass=B1, comp=TR, lead=[("so", AN + " | " + AN2, 0, 66, False), ("ld", V1)], vel=.86, words="""I got a blue dress for Saturday night
It zips up the back and it zips up tight
I get it as far as the middle, and then
I stand in the hall and I start it again
I've tried with a coat hook, I've tried with some string
I've tried on the doorknob, that beats everything
I'm fifty years old and I drive my own car
I can't get this zipper to go up that far""")
HOOK = "Who's going to do my zipper?\nWho's going to say, hold still?\nIt only takes a second\nI've been here since seven, holding still"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B2, comp=TR2, lead=[("st", ST2, 0, 80, False), ("ld", C1)], hold=[("or", 3, 55, 74, 62)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", f"{VC} | {VC}", drums=D1, fill=FILL, bass=B1, comp=TR, lead=[("st", ST1 + " | " + ST1.replace("D5:3 | C5:3", "F5:3 | F#5:3").replace("G4:3 | Gb4:3", "Bb4:3 | C5:3"), 0, 62, False), ("so", AN2 + " | " + AN, 0, 64, False), ("ld", V2)], vel=.92, words="""You used to come in with the soap on your chin
You'd do it one-handed and button me in
You'd say, there you go, and go back to the game
I never said thank you. I thought it just came
I had it let out and I had it took in
I bought one with buttons. It isn't the thing
The girl in the store said, there's one with a side
I said, honey, no, and I went home and tried""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=B2, comp=TR2, lead=[("st", ST2, 0, 84, False), ("ld", C2)], harm=("bv", 78), hold=[("or", 3, 55, 74, 70)], vel=1.04, crash=True, words=HOOK)
s.sec("Saxophone", CC, drums=D3, fill=STOP, bass=B2, comp=TR2, lead=("sx", SX, 0, 98), hold=[("or", 3, 55, 74, 66), ("br", 3, 53, 72, 62)], vel=1.03, crash=True)
s.sec("Bridge", BC, drums=D1, fill=STOP, bass="0:5:R! 6:5:5", comp=PQ, lead=[("st", "r:3 | r:1 A5:1 F#5:1 | r:3 | r:1 F5:1 D5:1 | r:3 | r:2 E5:1 | F5:3 | Eb5:1 C5:1 A4:1", 0, 72, False), ("ld", BR)], hold=[("or", 4, 55, 75, 58)], vel=.94, words="""I could stay in my robe
I could call and say I'm sick
I could wear my good coat all night long
And tell them that I'm cold""")
s.sec("Verse 3, next door", V3C, drums=HUSH, fill=FILL, bass="0:10:R", comp=PQ, lead=("ld", V3), vel=.78, words="""So I went next door with my coat on my arm
She's eighty years old and her hands aren't warm
She did it in one, and she turned herself round
She said, now do mine. It was velvet, and brown""")
s.sec("Chorus 3", CC, drums=D3, fill=FILL, bass=B2, comp=TR2, lead=[("st", ST2, 0, 88, False), ("br", "Bb4:3 | G4:3 | F4:3 | r:1 F4:.5' G4:.5' B4:1 | C5:3 | Bb4:1.5 A4:1.5 | Bb4:3 | r:1 F4:.5' A4:.5' C5:1", 0, 82, False), ("ld", C3)], harm=("bv", 88), hold=[("or", 3, 55, 74, 78)], vel=1.08, crash=True, words="""I'm going to do your zipper
I'm going to say, hold still
It only takes a second
That cab's been out front there, waiting still""")
s.sec("Chorus 4", CC.replace("Bb | F7sus4", "Bb | Bb"), drums=D3, fill=STOP, bass=B2, comp=TR2, lead=[("st", ST2.replace("r:1 C6:1 F6:1", "D6:3"), 0, 90, False), ("sx", "r:3 | r:2 G5:.5 Bb5:.5 | r:3 | r:2 D5:.5 G5:.5 | r:3 | r:3 | r:3 | r:2 F5:.5 Bb5:.5", 0, 80, False), ("ld", C2.replace("Eb5:.5 C5:.5 F5:1.5 r:.5", "F5:.5 D5:.5 Bb5:1.5 r:.5"))], harm=("bv", 92), hold=[("or", 3, 55, 74, 80)], vel=1.1, crash=True, words="""Who's going to do my zipper?
She's going to say, hold still
It only takes a second
Look at us two there, holding still""")
s.sec("Down the stairs", "Ebmaj7 | Ebm6 | Bb/F | F7sus4", drums=HUSH, bass="0:10:R", comp=PQ, lead=("ld", "r:1 G5:.5 F5:1.5 | r:1 Gb5:.5 Eb5:1.5 | r:1 D5:.5 F5:1.5 | C5:2.5 r:.5"), hold=[("st", 3, 57, 77, 62)], vel=.76, words="Hold still\nHold still\nHold still\nThere")
s.end("Bb", ("pn", "st"), 6)
s.own_drums = True; s.drums_over = -3; s.space = 1.1; s.ride = {"Verse 3, next door": -1, "Chorus 3": 1}
s.feel = "soul"; s.tag = "singing, powerful, big warm soul, slow, aching"; s.wet = .2
