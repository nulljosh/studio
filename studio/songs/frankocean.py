from band import Song, track, kit
# He puts a tent up in the living room and six-year-old sand falls out. One guitar and an organ, hardly any drums, then the song turns into another song and comes back carrying a parcel.
D0 = {"K": "x...............", "s": "....o.......o..."}
D1 = {"K": "x.........x....." "x......x........", "X": "........x......." "........x......g", "H": "..o...o...o...o."}
SW = {"K": "x..x......x....x" "x......x.....x.." "x..x......x....x" "x.x....x.......x", "S": "....X.......X..." "....X..g....X..." "....X.......X..g" "....X.......X.g.", "H": "xoxoxoxrxoxoxoxo" "xoxoxoxoxrxoxtx." "xoxoxoxrxoxoxoxo" "xoxqxoxoxoxox...", "L": "....o.......o..."}
D2 = {"K": "x......xx.....x." "x..x......x....x" "x......xx.....x." "x..x..x....x....", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X..g.g..X...", "R": "x.x.x.x.x.x.x.x.", "s": "..o...o...o...o."}
FILL = {"K": "x......x........", "S": "....X.......XgXX", "3": "........x.x....."}; STOP = {"K": "x......x........"}
VC, CC, PC = "Gmaj9 | Em9 | Cmaj7 | Am9 | Gmaj9 | Bm7 | Cmaj7 | D7sus4", "Cmaj7 | D6 | Bm7 | Em9 | Cmaj7 | D6 | Gmaj9 | Gmaj9", "Bbmaj9 | Am7 | Gm9 | Fmaj7 | Bbmaj9 | Am7 | Gm9 | D7sus4"
V1 = """r:1 B4:.25 B4:.25 D5:.5 B4:.25 A4:.25 G4:.25 A4:.25 B4:.5 D5:.5 | r:1 B4:.25 B4:.25 E5:.5 D5:.5 B4:.25 A4:.25 B4:.5 G4:.25 F#4:.25 | r:.5 G4:.25 G4:.25 B4:.5 C5:.25 B4:.25 E5:.5 E5:.25 D5:.25 B4:.5 G4:.5 | A4:.5 C5:.5 E5:.75 B4:.25 C5:.25 B4:.25 E5:.5 C5:.25 B4:.25 A4:.5 |
 r:.5 B4:.25 D5:.25 D5:.25 F#5:.75 r:.5 D5:.25 B4:.25 D5:.25 A4:.75 | r:.25 B4:.25 D5:.25 D5:.25 F#5:.5 D5:.25 B4:.25 D5:.25 F#5:.5 E5:.25 D5:.5 B4:.25 D5:.25 | r:.5 E5:.25 E5:.25 G5:.5 E5:.5 E5:.25 D5:.25 E5:.25 D5:.25 B4:.25 C5:.75 | r:.25 A4:.25 C5:.25 C5:.25 A4:.25 C5:.25 D5:.5 D5:.25 C5:.25 D5:.25 C5:.25 G5:.5 D5:.5"""
V2 = """r:.5 D5:.25 D5:.25 F#5:.25 A5:.25 F#5:.25 D5:.25 D5:.25 E5:.25 F#5:.5 D5:1 | r:.5 B4:.25 D5:.25 E5:.5 D5:.5 B4:.5 A4:.25 B4:.25 G4:1 | r:.25 G4:.25 B4:.25 C5:.25 E5:.5 D5:.25 E5:.25 G5:.5 E5:.25 D5:.25 E5:.25 B4:.75 | r:.25 E5:.25 E5:.25 D5:.25 C5:.25 B4:.25 A4:.5 r:.25 C5:.25 C5:.25 B4:.25 C5:.25 E5:.75 |
 D5:.25 D5:.25 F#5:.25 A5:.25 B5:.5 A5:.5 r:.5 D5:.25 E5:.25 F#5:.5 D5:.5 | r:.5 D5:.25 D5:.25 F#5:.25 D5:.25 B4:.25 D5:.25 F#5:.5 E5:.25 D5:.25 B4:1 | r:.5 E5:.25 G5:.25 G5:.25 E5:.75 G5:.25 G5:.25 E5:.25 D5:.25 G5:.5 B4:.5 | r:.5 C5:.25 D5:.25 G5:.5 D5:.25 C5:.25 D5:.5 C5:.25 A4:.25 D5:1"""
H1 = """E5:1.5 G5:.5 E5:.5 D5:.5 B4:1 | D5:1.5 F#5:.5 D5:.5 B4:.5 A4:1 | r:.5 F#5:.5 F#5:.5 E5:.5 D5:.5 B4:.5 D5:.5 A4:.5 | r:.5 G4:.5 B4:.5 E5:1 D5:.5 B4:.5 G4:.5 |
 G5:1.5 B5:.5 G5:.5 D5:.5 E5:1 | r:.5 A4:.5 D5:.5 E5:.5 F#5:.5 A5:1 F#5:.5 | r:.5 B4:.5 D5:.5 D5:.5 A5:1 F#5:1 | r:.5 D5:.25 D5:.25 B4:1 A4:.5 G4:1.5"""
H2 = """G5:1 E5:1 G5:.5 E5:.5 B4:1 | F#5:1 D5:1 F#5:.5 D5:.5 A4:1 | r:.5 D5:.5 F#5:.5 A5:.5 F#5:.5 E5:.5 D5:.5 B4:.5 | r:.5 B4:.5 D5:.5 G5:1 F#5:.5 E5:.5 D5:.5 |
 B5:1.5 G5:.5 E5:.5 G5:.5 C5:1 | r:.5 D5:.5 F#5:.5 A5:.5 B5:.5 A5:1 D5:.5 | r:.5 D5:.5 F#5:.5 A5:.5 B5:1 A5:1 | r:.5 B4:.25 D5:.25 F#5:1 E5:.5 D5:1.5"""
H3 = """G5:1.5 E5:.5 G5:.5 B5:.5 G5:1 | F#5:1.5 A5:.5 F#5:.5 D5:.5 B4:1 | r:.5 D5:.25 F#5:.25 F#5:.5 E5:.25 D5:.25 F#5:.5 D5:.5 B4:.5 r:.5 | r:.5 B4:.5 E5:.5 G5:1 F#5:.5 E5:.5 B4:.5 |
 B5:1.5 G5:.5 E5:.5 D5:.5 G5:1 | r:.5 A4:.5 D5:.5 F#5:.5 B5:.5 A5:.25 F#5:.25 D5:1 | r:.5 B4:.5 D5:.5 F#5:.5 A5:1 F#5:.5 D5:.5 | D5:.5 B4:.5 A4:.5 G4:2.5"""
LD = """D6:1.5 C6:.5 A5:1 F5:1 | r:.5 C5:.5 E5:.5 G5:.5 C6:1.5 r:.5 | A5:1.5 Bb5:.5 D6:1 A5:1 | r:1 G5:.5 E5:.5 C5:1 A4:1 | r:.5 D5:.5 F5:.5 A5:.5 C6:1 D6:1 | C6:1.5 G5:.5 E5:2 | r:.5 F5:.5 A5:1 Bb5:.5 A5:.5 F5:1 | G5:1.5 A5:.5 D5:2"""
AN = "r:4 | r:3 E5:.25 C5:.25 A4:.5 | r:4 | r:2.5 C5:.5 E5:1 | r:4 | r:3 G5:.25 E5:.25 C5:.5 | r:4 | r:2 C5:.5 D5:.5 G5:1"
s = Song("Sand in the Tent", 72, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices, Far Back", 52, pan=.3, mix=-8), "g1": track("Clean Guitar", 27, pan=-.4, mix=-2), "g2": track("High Guitar", 28, pan=.45, mix=-8), "or": track("Church Organ", 18, pan=.15, mix=-10), "ep": track("Electric Piano", 4, pan=.25, mix=-6),
    "pd": track("Pad", 89, mix=-12), "sy": track("Glass Lead", 81, pan=.2, mix=-11), "st": track("Strings", 48, mix=-9), "bs": track("Synth Bass", 38, mix=1), "dr": kit("Neo Soul Kit", -8, gm=25)}, swing=.1, seed=2012, by="In the spirit of Frank Ocean")
G1 = [("g1", "R . 3 2 . 1 2 3 || R . 2 1 . 3 2 . || R 3 . 2 . 1 3 . || R . 3 1 2 . 1 2")]; G2 = [("g2", ". . 2 . 1 . . 3 || . 1 . . 2 . 3 . || . . 1 . 3 . 2 . || . 2 . 1 . . 3 .", 5)]; GS = [("g1", "D.....uD..u....." "D.....uD....u.u.")]
B0 = "0:10:R 12:4:5 || 0:14:R || 0:10:R 11:4:3 || 0:8:R 8:6:5"; B1 = "0:6:R 7:3:R 12:3:5 || 0:9:R 10:4:O 14:2:A || 0:6:R 7:5:3 12:3:5 || 0:9:R 10:3:5 14:2:A"
BS = "0:3:R! 3:6:R 10:3:O 13:3:5 || 0:6:R! 7:3:7 10:5:R || 0:3:R! 3:6:R 10:3:5 13:3:3 || 0:6:R! 7:3:R 10:3:5 14:2:A"
s.sec("Poles", "Gmaj9 | Em9 | Cmaj7 | D7sus4", pick=G1, lead=("g2", "r:2 D5:.5 F#5:1.5 | r:2.5 B4:.5 G5:1 | r:2 E5:.5 B5:1.5 | r:1 C5:1 G5:2", 0, 62, False), vel=.74)
s.sec("Verse 1", VC, pick=G1, hold=[("pd", 4, 52, 72, 60)], lead=("ld", V1), vel=.8, words="""Put the tent up in the living room
It's November and it's raining, so
Pushed the couch against the radiator
One pole's bent from where you stood on it, though
Unzipped the door and there it was
About a cup of it, still warm-looking, I swear
You'd think six years would get rid of a beach
It came out of the corners like it lived in there""")
HOOK = "There's sand in the tent\nThere's sand in the tent\nI slept on it anyway\nI could feel where we went\nThere's sand in the tent\nI should get the vacuum\nI've got a whole coast\nIn a one-bedroom"
s.sec("Hook 1", CC, drums=D0, bass=B0, strum=GS, hold=[("or", 4, 52, 74, 74)], lead=("ld", H1), harm=("bv", 66), vel=.92, words=HOOK)
s.sec("Verse 2", VC, drums=D1, fill=STOP, bass=B0, pick=G1 + G2, comp=[("ep", "x.........x.....", 4, 55, 75)], lead=("ld", V2), vel=.88, words="""You burned the noodles and you blamed the wind
We ate them with a pair of pens
Your brother's dog got in and shook himself dry
That's three of us, you said. No one else gets in
You said the stars looked fake, like a ceiling
I said that's 'cause you're looking through the net
You fell asleep halfway through a sentence
I haven't heard the end of it yet""")
s.sec("Hook 2", CC, drums=D1, fill=FILL, bass=B1, strum=GS, pick=G2, hold=[("or", 4, 52, 74, 80), ("st", 3, 59, 79, 62)], lead=("ld", H2), harm=("bv", 74), vel=1.0, words=HOOK)
s.sec("The other song", "Bbmaj9 | Am7 | Gm9 | Fmaj7", drums=SW, fill=STOP, bass=BS, comp=[("ep", "x..x......x.....", 4, 55, 76)], lead=("sy", " | ".join(LD.split("|")[:4]), 0, 84, False), vel=.98, crash=True)
s.sec("Fourteenth floor", PC, drums=SW, fill=STOP, bass=BS, comp=[("ep", "x.....x...x....." "x..x......x..x..", 4, 55, 76)], lead=[("g2", AN, 0, 72, False)], hold=[("pd", 4, 52, 72, 64)], vel=.94, words="""Rent went up, I'm on the fourteenth floor
Three locks and a view, and there's nobody next door
Called you Sunday, got your mother on the line
She said you're good, got a girl now, she just turned five
She said, he's at the beach, he'll be gone till they're done
She said, you want me to tell him that you rang him, hun?
I said, tell him that I found it. She said, found what, dear?
I looked down at my socks. I said, it's all still here""")
s.sec("Glass", PC, drums=SW, fill=FILL, bass=BS, comp=[("ep", "x.....x...x....." "x..x......x..x..", 4, 55, 76)], lead=("sy", LD, 0, 88), hold=[("st", 4, 57, 77, 70), ("bv", 3, 57, 74, 60)], vel=1.02, crash=True)
s.sec("Hook 3", CC, drums=D2, fill=STOP, bass=B1, strum=GS, pick=G2, hold=[("or", 4, 52, 74, 86), ("st", 4, 59, 80, 74)], lead=("ld", H3), harm=("bv", 88), vel=1.06, crash=True, words="""There's sand in the tent
There's sand in the tent
I folded it up with it in
I looked up where you went
There's sand in the tent
It's got your name on the tag
Your kid's going to ask you
What's in the bag""")
s.sec("Post office", "Gmaj9 | Em9 | Cmaj7 | Gmaj9", pick=G1, hold=[("or", 3, 52, 70, 56)], lead=("bv", "r:1 D5:1 B4:2 | r:1 G4:1 B4:2 | r:1 E5:1 G5:2 | D5:4", 0, 60, False), vel=.7, words="(spoken) Anything fragile, liquid or perishable?\nNo. Sort of. No")
s.end("Gmaj9", ("g1", "or"), 6)
s.own_drums = True; s.drums_over = -2; s.space = 1.1; s.ride = {"Verse 1": -1, "Hook 3": 1}
s.feel = "hiphop"; s.tag = "singing, close, falsetto, unhurried, tender"; s.wet = .2; s.rap = "half rapping, half singing, quiet, tired"
