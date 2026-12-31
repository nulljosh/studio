from band import Song, track, kit
# A shopping cart called Denise that only turns left. He sings to it, and it squeaks back. In the end left is the right way.
D1 = {"K": "x...x..x..x....." "x..x...x..x..x.." "x...x..x..x...x." "x.x....x.x......", "S": "....X.......X..." "....X..g....X..." "....X.......X..g" "....X..g.g..X.X.", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.x....."}
D2 = {**D1, "T": "x.x.x.x.x.x.x.xx" "x.x.x.xxx.x.x.x.", "L": "....X.......X..." "....X.......X.XX", "O": "..............x." "..x............." "..............x." "......x........."}
D3 = {"1": "x..x..x.x..x..x." "x..x..x.x.x.x.x.", "K": "x...x...x...x...", "S": "....X.......X..g" "....X..X....X.XX", "C": "x..............." "................" "................" "................", "T": "x.x.x.x.x.x.x.x."}
SLOW = {"K": "x.....x...x....." "x.......x.x.....", "X": "........x......." "........x.....o.", "H": "x..xx..xx..xx..x"}
CLOP = {"L": "....x.......x...", "3": "x.....x.x......."}
FILL = {"K": "x...x..x........", "S": "....X..XX.XXgXXX", "3": ".........x......"}
CRASHY = {"K": "x...x...........", "S": "....X.XX.XqX....", "1": "........x.x.....", "2": "..........x.x...", "3": "............x.xx"}
VC, CC, BC = "Am7 | Am7 | Dm7 | E7 | Am7 | F7 | Dm7 | E7", "Am7 | F7 | Dm7 | E7 | Am7 | F7 | B7 E7 | Am7", "Cmaj7 | Am7 | Dm7 | G7 | Cmaj7 | E7 | Fmaj7 | G7"
P1 = """A3:.5 E4:.5 C4:.25 D4:.25 E4:.5 r:1 A4:.5 G4:.5 | E4:.5 C4:.5 A3:1 r:.5 C4:.25 D4:.25 E4:1 | D4:.5 A4:.5 F4:.5 D4:.5 r:1 C5:.5 A4:.5 | G#4:1 E4:.5 D4:.5 B3:1 r:1 |
 r:.5 A4:.5 C5:.5 A4:.5 G4:.5 E4:.5 C4:1 | A3:.5 C4:.5 Eb4:1 r:.5 F4:.5 Eb4:.5 C4:.5 | F4:.25 F4:.25 A4:.5 D5:1 C5:.5 A4:.5 F4:1 | E4:.5 G#4:.5 B4:.5 D5:.5 E5:1 r:1"""
P2 = """r:1 C5:.5 A4:.5 E4:.5 G4:.5 A4:1 | A3:.5 A3:.5 C4:.5 E4:.5 G4:1 r:1 | r:.5 F4:.5 D4:.5 F4:.5 A4:.5 C5:.5 D5:1 | B4:.5 G#4:.5 E4:1 r:2 |
 E4:.5 E4:.25 G4:.25 A4:.5 C5:.5 r:1 E5:.5 C5:.5 | Eb5:1 C5:.5 A4:.5 F4:1 r:1 | D4:.5 F4:.5 A4:.5 F4:.5 D4:1 r:1 | G#4:.5 B4:.5 D5:.5 B4:.5 G#4:.5 E4:.5 r:1"""
P3 = """A3:1 r:1 E4:.5 G4:.5 A4:1 | r:2 C5:.5 A4:.5 E4:1 | D4:1 r:1 F4:.5 A4:.5 C5:1 | r:2 D5:.5 B4:.5 G#4:1 | A3:1 r:1 C5:.5 B4:.5 A4:1 | r:2 Eb5:.5 C5:.5 A4:1 | D4:1 r:1 A4:.5 F4:.5 D4:1 | E4:1 G#4:1 B4:1 r:1"""
SQ = "r:3.5 E6:.25 F6:.25 | r:4 | r:3.5 D6:.25 Eb6:.25 | r:3 E6:.25 F6:.25 r:.5 | r:3.5 E6:.25 F6:.25 | r:4 | r:1.5 F6:.25 E6:.25 r:2 | r:3.5 E6:.25 F6:.25"
H1 = """A4:.5 C5:.5 E5:1 r:.5 E5:.25 D5:.25 C5:.5 A4:.5 | Eb5:.5 C5:.5 A4:1 r:2 | D5:.5 F5:.5 A5:1 r:.5 F5:.25 E5:.25 D5:.5 C5:.5 | B4:.5 D5:.5 E5:1 r:2 |
 A5:.5 A5:.5 G5:1 r:.5 E5:.25 D5:.25 C5:.5 D5:.5 | Eb5:.5 F5:.5 A5:1 r:2 | A5:.5 F#5:.5 D#5:1 E5:.5 D5:.5 B4:1 | C5:1 A4:1 r:2"""
H2 = """E5:.5 E5:.5 A5:1 r:.5 G5:.25 A5:.25 G5:.5 E5:.5 | F5:.5 Eb5:.5 C5:1 r:2 | A5:.5 A5:.5 F5:1 r:.5 D5:.25 E5:.25 F5:.5 A5:.5 | G#5:.5 F5:.5 D5:1 r:2 |
 C5:.5 E5:.5 G5:1 r:.5 A5:.25 G5:.25 E5:.5 G5:.5 | A5:.5 C6:.5 A5:1 r:2 | B5:.5 A5:.5 F#5:1 G#5:.5 B5:.5 E5:1 | A5:1 E5:1 r:2"""
H3 = """C5:.5 E5:.5 A5:1 r:.5 C6:.25 B5:.25 A5:.5 G5:.5 | A5:.5 F5:.5 Eb5:1 r:2 | F5:.5 A5:.5 C6:1 r:.5 A5:.25 G5:.25 F5:.5 D5:.5 | E5:.5 G#5:.5 B5:1 r:2 |
 A5:.5 E5:.5 C5:1 r:.5 E5:.25 G5:.25 A5:.5 E5:.5 | C6:.5 A5:.5 F5:1 r:2 | D#5:.5 F#5:.5 A5:1 B5:.5 G#5:.5 D5:1 | E5:1 A5:1 r:2"""
BL = """G5:1.5 E5:.5 G5:.5 B5:1.5 | A5:1 G5:.5 E5:.5 C5:1 r:1 | F5:1.5 A5:.5 F5:.5 D5:1.5 | B4:1 D5:.5 F5:.5 G5:1 r:1 |
 E5:1.5 G5:.5 B5:.5 G5:1.5 | G#5:1 B5:.5 G#5:.5 E5:1 r:1 | A5:1.5 C6:.5 A5:.5 F5:.5 E5:1 | D5:1 F5:1 G5:1 r:1"""
CALL = "A5:.5 A5:.5 E5:1 r:2 | C5:.5 C5:.5 G5:1 r:2 | D5:.5 D5:.5 A5:1 r:2 | E5:.5 G#5:.5 B5:1 r:2"
HN = "r:2 A5:.5' C6:.5' r:1 | r:2 C5:.5' Eb5:.5' F5:.5' r:.5 | r:2 F5:.5' A5:.5' r:1 | r:2 B4:.5' D5:.5' G#5:1' | r:2 E5:.5' G5:.5' A5:1' | r:2 A5:.5' F5:.5' r:1 | r:4 | r:2 A5:.25' A5:.25' C6:.5' A5:1'"
BA = "0:4:R! 4:3:R 7:3:5 10:4:O || 0:3:R! 3:4:R 8:2:7 10:3:5 14:2:A || 0:4:R! 4:2:R 7:3:3 10:3:5 14:2:R || 0:5:R! 7:2:O 9:3:5 13:3:A"
BB = "0:3:R! 4:3:3 8:3:5 12:3:O || 0:4:R! 4:4:5 8:4:7 12:4:A || 0:3:R! 4:4:5 8:3:O 12:2:5 14:2:3 || 0:4:R! 4:3:3 7:5:5 12:4:A"
s = Song("One Bad Wheel", 96, {
    "ld": track("The Tune", 54, mix=0), "bv": track("People on the Street", 53, pan=.35, mix=-6), "pn": track("Broken Piano", 1, pan=-.25, mix=-2), "sq": track("The Wheel", 73, pan=.5, mix=-13), "br": track("Horns", 61, pan=.2, mix=-5),
    "tb": track("Trombone", 57, pan=-.35, mix=-6), "or": track("Church Organ", 16, pan=.3, mix=-10), "bs": track("Bass", 33, mix=3), "dr": kit("Barn Kit", -1, gm=8)}, swing=.2, seed=1995, by="In the spirit of Ol' Dirty Bastard")
HOOK = "One bad wheel, and it pull to the left\nI push to the right till I'm all out of breath\nOne bad wheel, and it squeak like a mouse\nSomebody tell it I'm going to my house"
s.sec("Wrong start", "Am7 | E7", lead=[("sq", "r:3 E6:.25 F6:.25 r:.5 | r:1 E6:.25 F6:.25 r:.5 E6:.25 F6:.25 r:1.5", 0, 70, False), ("pn", "A3:.5 E4:.5 C4:.5 A4:.5 r:2 | E4:.5 G#4:.5 B4:1 r:2", 0, 80, False)], drums=CLOP, vel=.8, words="(spoken) Hold on. Hold on. It's stuck. All right, go")
s.sec("Hook 1", CC, drums=D1, fill=FILL, bass=BB, lead=[("pn", P1.split("|")[0] + "|" + " F4:.5 A4:.5 C5:.5 Eb5:.5 r:2 |" + "|".join(P1.split("|")[2:4]) + "|" + P1.split("|")[4] + "|" + P1.split("|")[5] + "| r:4 | A3:.5 E4:.5 A4:1 r:2", 0, 76, False), ("ld", H1)], harm=("bv", 72), vel=.98, crash=True, words=HOOK)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, lead=("pn", P1, 0, 80, False), vel=.92, words="""Hey! Excuse me! Coming through with the cart!
Got it off the lot and it's got a good heart
Got a lamp, got a ham, got a fan, got a hat
Got a door with no house, what you think about that?
Lady said, sir, does that belong to the store?
I said, lady, I don't belong to nobody no more
It was cold, it was old, it was out in the rain
It was squeaking by the curb, so I gave it a name""")
s.sec("Calling her", "Am7 | Am7 | Dm7 | E7", drums=CLOP, bass="0:4:R! 8:4:R || 0:4:R! 8:4:5", lead=[("bv", "r:2 A4:.5 A4:.5 E4:1 | r:2 C5:.5 C5:.5 G4:1 | r:2 D5:.5 D5:.5 A4:1 | r:2 E4:.5 G#4:.5 B4:1", 0, 88, False), ("ld", CALL)], vel=.96, words="Come on, Denise\nCome on, Denise\nTurn right, Denise\nTurn right, please")
s.sec("Verse 2", VC, drums={**D1, "T": "..x...x...x...x."}, fill=CRASHY, bass=BA, lead=[("sq", SQ, 0, 66, False), ("pn", P2, 0, 80, False)], vel=.95, words="""Down on the avenue, me and Denise
She rolled in the road and she stopped the police
Officer said, who's in charge of that thing?
I said, that's Denise, man, I'm just here to sing
Left at the light and then left at the park
Left at the barber, and now it's gone dark
Left and left and left, and I looked up, and then
I'm back at the store where I got her again""")
s.sec("Hook 2", CC, drums=D2, fill=FILL, bass=BB, comp=[("pn", "x..x..x.x..x..x.", 3, 57, 76, 1)], lead=[("br", HN, 0, 84, False), ("ld", H2)], harm=("bv", 84), vel=1.05, crash=True, words=HOOK)
s.sec("Love song", BC, drums=SLOW, fill={"K": "x...............", "X": "........x......."}, bass="0:8:R 8:4:3 12:4:5 || 0:8:R 8:6:5 14:2:A", comp=[("pn", "x...x...x...x...", 3, 55, 74)], hold=[("or", 3, 55, 72, 62)], lead=[("tb", "E4:3 r:1 | C4:3 r:1 | D4:2 F4:2 | B3:3 r:1 | G4:3 r:1 | E4:2 D4:2 | C4:3 r:1 | B3:2 D4:2", 0, 60, False), ("ld", BL)], vel=.76, words="""Denise, Denise, don't you roll down the hill
I only let go 'cause I'm paying the bill
Denise, Denise, if you roll, baby, roll slow
Got my whole house in you, and you know""")
s.sec("Verse 3", VC, drums={k: D1[k] for k in "KS"}, fill=FILL, bass="0:4:R! 8:4:R 12:3:5 || 0:6:R! 8:6:5", lead=[("sq", SQ, 0, 54, False), ("pn", P3, 0, 78, False)], vel=.88, words="""Snow coming down and the bus wouldn't come
Miss Ruby on the bench and her feet gone numb
Eighty-one years and a bag on each knee
I said, get in, Ruby, you're riding with me
I put down the lamp and I handed her the ham
She said, boy, you're crazy. I said, yes, ma'am
And the wheel pulled left, and you know what I found?
Her street's on the left, so we never turned round""")
HOOK3 = "One bad wheel, and it pull to the left\nRuby hold the lamp and I'm all out of breath\nOne bad wheel, and it squeak like a mouse\nLeft and then left, and we're right at her house"
s.sec("Hook 3, the whole street", CC, 2, drums=D3, fill=CRASHY, bass=BB, comp=[("pn", "x..x..x.x..x..x.", 4, 57, 79, 1)], hold=[("or", 3, 57, 76, 72)], lead=[("tb", "A3:2 C4:2 | C4:3 r:1 | D4:2 A3:2 | B3:3 r:1 | E4:2 C4:2 | A3:3 r:1 | D#4:2 B3:2 | A3:2 r:2 | C4:2 E4:2 | F4:2 C4:2 | F4:2 D4:2 | E4:3 r:1 | A3:4 | Eb4:2 C4:2 | F#4:2 G#4:2 | A4:3 r:1", 0, 78, False), ("br", HN + " | " + HN.replace("A5:.5' C6:.5' r:1", "E5:.5' G5:.5' A5:1'"), 0, 88, False), ("ld", H3 + " | " + H2)], harm=("bv", 92), vel=1.1, crash=True, words=HOOK3)
s.sec("Parked", "Am7 | F7 | Dm7 | Am7", drums=CLOP, lead=[("sq", "r:3.5 E6:.25 F6:.25 | r:4 | r:2 E6:.25 F6:.25 r:1.5 | r:4", 0, 56, False), ("pn", "A3:.5 E4:.5 C5:1 r:2 | C5:.5 A4:.5 Eb4:1 r:2 | D4:.5 A4:.5 F4:1 r:2 | E4:1 A3:3", 0, 68, False)], vel=.72, words="(spoken) Sit, Denise. Sit")
s.end("Am7", ("pn",), 5)
s.own_drums = True; s.drums_over = 1; s.space = .6; s.ride = {"Love song": -1, "Hook 3, the whole street": 1}; s.feel = "hiphop"
s.tag = "singing, wild, loose, off key, laughing, loud"; s.rap = "shouting on the beat, wild, slurred, hilarious"; s.wet = .07
