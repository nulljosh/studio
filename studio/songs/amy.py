from band import Song, track, kit
# He left one thing in the bathroom and she cleans the taps with it. A sixties girl-group beat, a rude baritone sax, and a joke that stops being one near the end.
D1 = {"K": "x.......x.x....." "x..x....x......." "x.......x.x....." "x.......x..x..x.", "S": "....X.......X..g" "....X.......X..." "....X..g....X..." "....X.......X.x.", "H": "x.x.x.x.x.x.x.x.", "T": "....x.......x..."}
D2 = {"K": "x.......x.x..x.." "x..x....x......." "x.......x.x..x.." "x..x....x.x...x.", "S": "x...X...x...X..." "x...X...x...X.g." "x...X...x...X..." "x...X...x.g.X.xx", "T": "x.x.x.x.x.x.x.x.", "H": "x...x...x...x..."}
SOFT = {"X": "....x.......x...", "K": "x.......x.......", "R": "x...x.x.x...x.x."}
FILL = {"K": "x.....x.x.......", "S": "x...X..xx.xxX.Xq", "3": "..........x...x."}; STOP = {"K": "x.....x.........", "S": "x...X...", "T": "....x..."}
VC = "Cm | Cm | Dm7b5 | G7 | Cm | Cm/Bb | Abmaj7 | G7 | Cm | Cm | Dm7b5 | C7 | Fm7 | Cm | Dm7b5 G7 | Cm"
CC, BC, V3C = "Abmaj7 | G7#9 | Cm9 | F13 | Abmaj7 | Fm7 | Dm7b5 G7b9 | Cm", "Ebmaj7 | D7 | Gm7 | C7b9 | Fm7 | Bb9 | Ebmaj7 | G7b9", "Cm | Cm | Dm7b5 | G7 | Abmaj7 | Fm7 | Dm7b5 | G7b9"
V1 = """r:.5 C5:.5 G4:.5 C5:.5 Eb5:1 C5:.5 r:.5 | r:.5 G4:.25 G4:.25 C5:1 C5:.5 Bb4:.5 G4:1 | r:.5 C5:.5 Ab4:.5 C5:.5 F5:1 r:1 | r:.5 D5:.25 D5:.25 B4:1 B4:.5 A4:.5 G4:1 | r:.5 C5:.5 Eb5:.5 C5:.5 G5:.5 Eb5:.5 C5:1 | r:.5 Bb4:.5 C5:.5 Bb4:.5 G4:1 Eb4:1 | r:.5 C5:.5 C5:.5 Eb5:.5 Ab5:.5 G5:.5 r:1 | r:.5 F5:.25 F5:.25 D5:1 B4:.5 D5:.5 G4:1 |
 r:.5 G4:.5 C5:.5 Bb4:.5 C5:.5 G5:1 r:.5 | r:.5 G5:.25 F5:.25 Eb5:.5 D5:.5 C5:.5 Eb5:1 r:.5 | r:.5 C5:.25 C5:.25 Ab4:.5 C5:.5 F5:1 C5:1 | r:.5 C5:.5 E5:.5 C5:.5 G5:1 E5:.5 C5:.5 | r:.5 F5:.25 F5:.25 Ab5:1 F5:.5 Eb5:.5 C5:1 | r:.5 Eb5:.25 Eb5:.25 G5:1 Eb5:.5 D5:.5 C5:1 | r:.5 D5:.5 F5:.5 Ab5:.5 G5:1 r:1 | r:.5 B4:.25 B4:.25 C5:1 Eb5:.5 C5:.5 G4:1"""
V2 = """G5:1 Eb5:.5 C5:1 Eb5:.5 r:1 | r:.5 Eb5:.25 D5:.25 C5:.5 G4:.5 C5:.5 Eb5:1 r:.5 | Ab5:1 F5:.5 D5:1 F5:.5 r:1 | r:.5 F5:.25 F5:.25 D5:.5 B4:.5 D5:.5 G5:1 r:.5 | r:.5 C5:.25 C5:.25 Eb5:.5 C5:.5 G5:.25 F5:.25 Eb5:.5 r:1 | r:.5 C5:.5 C5:.5 Eb5:.5 C5:.5 Bb4:1 r:.5 | r:.5 Eb5:.5 C5:.5 Eb5:.5 G5:.5 Eb5:.5 C5:1 | r:.5 B4:.25 C5:.25 D5:.5 F5:.5 D5:1 B4:1 |
 r:.5 G4:.5 Eb5:.5 D5:.5 C5:.5 Eb5:.5 C5:.5 r:.5 | r:.5 C5:.5 G5:.5 Eb5:.5 C5:.5 Eb5:1 r:.5 | r:.5 Ab4:.5 F5:.5 D5:.5 C5:.5 F5:.25 F5:.25 D5:.5 r:.5 | G5:.5 E5:.5 C5:.5 E5:1.5 r:1 | r:.5 F5:.5 Ab5:.5 F5:.5 C5:.5 Eb5:.25 Eb5:.25 C5:.5 r:.5 | Eb5:.5 C5:.5 G4:.5 C5:.5 Eb5:1 r:1 | r:.5 D5:.25 D5:.25 Ab5:.5 r:.5 F5:.5 D5:.5 B4:.5 G4:.5 | r:.5 C5:.5 Eb5:.5 C5:.5 G5:.5 C5:1 r:.5"""
V3 = """C5:1 C5:.5 G4:.5 C5:.5 Eb5:1 r:.5 | r:.5 D5:.5 C5:.5 G4:.5 G4:.5 Eb4:1 r:.5 | r:.5 F4:.5 Ab4:.5 C5:.25 D5:.25 F5:.5 D5:.5 r:1 | r:.5 D5:.25 D5:.25 B4:.5 D5:.5 B4:.5 G4:1 r:.5 |
 r:.5 C5:.25 C5:.25 Eb5:1 C5:.5 Eb5:.5 G5:1 | r:.5 Eb5:.25 Eb5:.25 F5:1 C5:.5 Eb5:.5 Ab4:1 | r:.5 D5:.25 F5:.25 Ab5:1 F5:.5 D5:.5 C5:1 | D5:.5 B4:.5 G4:1 r:.5 B4:.25 D5:.25 G5:1"""
C1 = """Eb5:.5 Eb5:.5 C5:.5 Eb5:.5 G5:.5 Eb5:.5 C5:.5 Bb4:.5 | r:.5 B4:.5 D5:.5 F5:.5 D5:.5 B4:.5 G4:1 | D5:.5 D5:.5 Bb4:.5 D5:.5 Eb5:.5 D5:.5 C5:.5 G4:.5 | r:.5 A4:.5 C5:.5 Eb5:.5 D5:.25 C5:.25 A4:.5 C5:1 |
 Eb5:.5 G5:.5 Eb5:.5 G5:.5 Ab5:.5 G5:.5 Eb5:.5 C5:.5 | r:.5 C5:.5 Eb5:.5 C5:.5 Ab5:.5 G5:.5 F5:1 | r:.5 D5:.5 F5:.5 Ab5:.5 G5:.5 F5:.5 D5:.5 B4:.5 | r:.5 C5:.25 C5:.25 Eb5:.5 C5:.5 G4:.5 C5:.25 D5:.25 C5:1"""
C2 = """C5:.5 Eb5:.5 G5:.5 Ab5:.5 G5:.5 Eb5:.5 C5:.5 Eb5:.5 | r:.5 F5:.5 G5:.5 F5:.5 D5:.5 B4:.5 D5:1 | G5:.5 G5:.5 Eb5:.5 G5:.5 Bb5:.5 G5:.5 Eb5:.5 D5:.5 | r:.5 C5:.5 Eb5:.5 G5:.5 A5:.25 Eb5:.25 C5:.5 Eb5:1 |
 Ab5:.5 G5:.5 Eb5:.5 C5:.5 G5:.5 Ab5:.5 C6:.5 G5:.5 | r:.5 F5:.5 Ab5:.5 F5:.5 C6:.5 Bb5:.5 Ab5:1 | r:.5 F5:.5 Ab5:.5 C6:.5 B5:.5 G5:.5 F5:.5 D5:.5 | r:.5 Eb5:.25 Eb5:.25 G5:.5 Eb5:.5 C5:.5 Eb5:.25 D5:.25 C5:1"""
BR = "Bb4:1 G4:.5 Bb4:.5 D5:1 r:.5 Bb4:.5 | A4:3 r:1 | D5:1 Bb4:.5 D5:.5 F5:1 r:.5 D5:.5 | E5:3 r:1 | F5:1 C5:.5 Eb5:.5 Ab5:1 r:.5 F5:.5 | D5:1 C5:.5 Bb4:1.5 r:1 | r:.5 Bb4:.5 G5:1 Eb5:.5 D5:.5 Bb4:.5 r:.5 | B4:3 r:1"
SX = """r:.5 Eb5:.5 G5:.5 Ab5:.5 C6:1.5 G5:.5 | B5:.5 G5:.5 F5:.5 D5:.5 Bb4:.5 G4:.5 r:1 | r:.5 D5:.5 Eb5:.5 G5:.5 Bb5:.33 G5:.33 Eb5:.34 D5:1 | Eb5:.5 C5:.5 A4:1 r:.5 A5:.5 G5:.5 Eb5:.5 | G5:1.5 Eb5:.5 C5:.5 Eb5:.5 G5:.5 Ab5:.5 | C6:.33 Ab5:.33 F5:.34 Eb5:.5 C5:.5 Ab4:1 r:1 | D5:.5 F5:.5 Ab5:.5 C6:.5 B5:1 G5:.5 F5:.5 | Eb5:.5 C5:.5 G4:.5 C5:2 r:.5"""
R1 = "r:.5 C3:.5' C3:.5' r:.5 Eb3:.5' C3:.5' r:1 | r:2.5 G3:.5' Bb3:.5' G3:.5' | r:.5 F3:.5' F3:.5' r:.5 Ab3:.5' F3:.5' r:1 | r:2 B3:.5' G3:.5' F3:.5' D3:.5'"; R2 = "r:.5 C3:.5' C3:.5' r:.5 G3:.5' C3:.5' r:1 | r:2.5 Eb3:.5' C3:.5' Bb2:.5' | r:.5 Ab3:.5' C4:.5' r:.5 Ab3:.5' Ab3:.5' r:1 | r:2 G3:.5' F3:.5' D3:.5' B2:.5'"
R3 = "C3:.5' r:3.5 | r:1.5 C3:.5' Eb3:.5' G3:.5' C4:1 | F3:.5' r:3.5 | r:2 D3:.5' G3:.5' B3:1 | r:.5 C3:.5' Eb3:.5' r:.5 G3:.5' C3:.5' r:1 | r:.5 Eb3:.5' G3:.5' r:.5 C4:.5' Eb3:.5' r:1 | Ab3:1' C4:1' Eb4:1' C4:1' | B3:.5' G3:.5' F3:.5' D3:.5' r:2"
HC = "r:4 | r:3 D5:.5' F5:.5' | r:4 | r:3 C5:.5' Eb5:.5' | r:4 | r:3.5 C5:.5' | C5:2 B4:2 | Eb5:.5' r:2.5 C5:.5' G4:.5'"; HC2 = "Eb5:.5' r:2.5 C5:.5' Eb5:.5' | F5:.5' r:3.5 | G5:.5' r:2.5 D5:.5' G5:.5' | A5:.5' r:3.5 | Eb5:.5' r:2.5 G5:.5' Eb5:.5' | F5:.5' r:2 Eb5:.5' F5:1 | Ab5:2 G5:2 | G5:.5' r:1.5 C5:.5' Eb5:.5' G5:.5' r:.5"
OO = "C5:2 Eb5:2 | D5:2 B4:2 | D5:2 G4:2 | C5:2 A4:2 | Eb5:2 C5:2 | C5:2 Ab4:2 | F4:2 G4:2 | G4:3 r:1"
s = Song("Green Toothbrush", 134, {
    "ld": track("The Tune", 54, mix=0), "bv": track("The Girls", 53, pan=.3, mix=-6), "pn": track("Piano", 0, pan=-.25, mix=-5), "g1": track("Tremolo Guitar", 27, pan=.5, mix=-7), "bx": track("Baritone Sax", 66, pan=-.35, mix=-3), "sx": track("Saxophone", 65, pan=.15, mix=-1),
    "br": track("Horns", 61, pan=.1, mix=-5), "st": track("Strings", 48, mix=-9), "bs": track("Bass", 33, mix=2), "dr": kit("Motown Revisited Kit", 0, gm=8)}, swing=.14, unit=8, seed=2006, by="In the spirit of Amy Winehouse")
PN, PN2, PQ = [("pn", "x...x...x...x..." "x...x...x..xx...", 3, 57, 74, 1)], [("pn", "x..xx...x..xx..." "x..xx...x.x.x.x.", 4, 57, 77, 1)], [("pn", "x.......x.......", 4, 53, 73, 1)]
GT = [("g1", "....u.......u...", 5)]; GC = [("g1", "....U.......U.u.", 5)]
B1 = "0:4:R! 4:4:R 8:2:5 10:2:3 12:4:5 || 0:4:R! 4:4:3 8:4:5 12:2:O 14:2:A || 0:4:R! 4:4:5 8:2:R 10:2:R 12:4:3 || 0:4:R! 4:4:5 8:2:3 10:2:R 12:4:A"
B2 = "0:3:R! 3:1:R 4:4:3 8:3:O 11:1:5 12:4:3 || 0:4:R! 4:4:5 8:3:R 11:1:R 12:4:A || 0:3:R! 3:1:R 4:4:3 8:4:5 12:2:3 14:2:R || 0:4:R! 4:4:3 8:4:5 12:2:O 14:2:A"
s.sec("Rubber gloves", "Cm | Cm/Bb | Abmaj7 | G7", drums=D1, fill=STOP, bass=B1, comp=PN, lead=("bx", R2, 0, 92, False), vel=.88)
s.sec("Verse 1", VC, drums=D1, fill=STOP, bass=B1, comp=PN, strum=GT, lead=[("bx", " | ".join([R1, R2, "r:4 | r:4 | r:4 | r:2 E3:.5' G3:.5' Bb3:1 | r:4 | r:4 | r:2 G3:.5' F3:.5' D3:1 | C3:.5' r:3.5"]), 0, 76, False), ("ld", V1)], vel=.87, words="""You took the records and the good frying pan
You took the lamp and you left me the stand
You took your mother's side, you took the last train
You left your toothbrush in the cup by the drain
It's green and it's splayed like it slept on its head
I ought to have binned it, I cleaned the taps instead
And the grout round the bath, and the wheels of my bike
You'd not believe what a toothbrush gets white""")
HOOK = "I do the taps with your toothbrush\nThey've never looked so good\nI do the sink and the kettle\nI'd do the car if I could\nI do the taps with your toothbrush\nI'm on my knees by ten\nThe whole flat's shining, darling\nCome round and spill something again"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B2, comp=PN2, strum=GC, lead=[("bv", OO, 0, 84, False), ("br", HC, 0, 86, False), ("ld", C1)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B1, comp=PN, strum=GT, lead=[("bx", " | ".join([R3, R1.replace("B3:.5' G3:.5' F3:.5' D3:.5'", "C4:.5' Bb3:.5' G3:.5' E3:.5'"), "r:4 | r:2 Eb3:.5' G3:.5' C4:1 | D3:.5' r:1.5 G3:.5' r:1.5 | C3:.5' r:3.5"]), 0, 82, False), ("ld", V2)], vel=.92, words="""Your mate came round for your coat and your keys
I gave him tea and I gave him your cheese
He said, is that everything? I looked at the cup
I said, that's the lot, love, and I put the chain up
My mum says to buy one that runs off the mains
My nan says that vinegar lifts all the stains
The dentist says, somebody's looking after you
I said, no, that's my bathroom. He said, that's clean too""")
s.sec("Chorus 2", CC, drums=D2, fill=STOP, bass=B2, comp=PN2, strum=GC, lead=[("bv", OO, 0, 88, False), ("br", HC2, 0, 86, False), ("ld", C2)], hold=[("st", 3, 57, 77, 66)], vel=1.04, crash=True, words=HOOK)
s.sec("Two in a cup", BC, drums=SOFT, bass="0:7:R 8:6:5 || 0:7:R 8:4:3 12:4:A", comp=PQ, lead=[("bv", "r:4 | r:1 Gb4:1 A4:1 C5:1 | r:4 | r:1 G4:1 Bb4:1 C5:1 | r:4 | r:2 Ab4:1 F4:1 | r:4 | r:1 D4:1 F4:1 G4:1", 0, 70, False), ("ld", BR)], hold=[("st", 4, 57, 77, 64)], vel=.8, words="""Two in a cup, they lean
Two in a cup, they lean
One on its own goes round and round
And ends up where it's been""")
s.sec("Saxophone", CC, drums=D2, fill=FILL, bass=B2, comp=PN2, strum=GC, lead=[("bv", OO, 0, 80, False), ("sx", SX, 0, 96)], vel=1.02, crash=True)
s.sec("Verse 3", V3C, drums={"X": "....x.......x...", "K": "x..............."}, fill=STOP, bass="0:14:R", comp=PQ, lead=("ld", V3), vel=.78, words="""Last night I ran out of things in the flat
I'd done every corner, I'd done under the mat
So I rinsed it in hot, and I gave it a shake
And I put it back in next to mine. For the shape""")
s.sec("Chorus 3", CC, drums=D2, fill=FILL, bass=B1, comp=PN2, strum=GC, lead=[("bv", OO, 0, 92, False), ("br", HC, 0, 90, False), ("ld", C1.replace("Eb5:.5 Eb5:.5 C5:.5 Eb5:.5 G5:.5 Eb5:.5 C5:.5 Bb4:.5", "C5:.5 C5:.5 G5:.5 Eb5:.5 C5:.5 Eb5:.5 G5:.5 Eb5:.5"))], hold=[("st", 3, 57, 77, 72)], vel=1.05, crash=True, words=HOOK)
s.sec("Chorus 4", CC, drums=D2, fill=FILL, bass=B2, comp=PN2, strum=GC, lead=[("bv", OO.replace("G4:3 r:1", "C5:3 r:1"), 0, 96, False), ("br", HC2, 0, 94, False), ("bx", "r:4 | r:2 G3:.5' F3:.5' D3:1 | r:4 | r:2 A3:.5' F3:.5' Eb3:1 | r:4 | r:2 C4:.5' Ab3:.5' F3:1 | D3:2 G3:2 | C3:.5' r:.5 Eb3:.5' G3:.5' C4:1 r:1", 0, 86, False), ("ld", C2)], hold=[("st", 4, 57, 79, 80)], vel=1.09, crash=True, words="""I did the taps with your toothbrush
They've never looked so good
I did the sink and the kettle
I'd do the car if I could
Now there's a cup in the bathroom
There's two in it again
The whole flat's shining, darling
Come round and spill something, then""")
s.sec("Lights off", "Cm | Cm/Bb | Abmaj7 | G7b9", drums=SOFT, bass=B1, comp=PQ, lead=("bx", R1.replace("r:.5 F3:.5' F3:.5' r:.5 Ab3:.5' F3:.5' r:1", "r:.5 Ab3:.5' G3:.5' r:.5 Eb3:.5' Ab3:.5' r:1"), 0, 74, False), vel=.76)
s.end("Cm9", ("pn", "g1"), 5)
s.own_drums = True; s.drums_over = 0; s.space = .9; s.ride = {"Verse 3": -1, "Chorus 4": 1}
s.feel = "soul"; s.tag = "singing, smoky, jazzy, wry, retro soul"; s.wet = .14
