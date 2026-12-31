from band import Song, track, kit
# A good couch zipped up in plastic, for company that never comes. He buys her a new one. She wraps it. He finds the scissors.
D1 = {"K": "x..x..x..x......" "x..x......x..x.." "x..x..x..x....x." "x.x...x...x.....", "S": "....X.......X..." "....X.......X..g" "....X..g....X..." "....X.......X.X.", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x..." "x.x.x.x.x.x.x.x." "x.xxx.x.x.x.x...", "O": "................" "..............x." "................" "..............x."}
D2 = {**D1, "L": "....X.......X...", "T": "..x...x...x...x." "..x...x...x..xx.", "K": "x..x..x..x...x.." "x..x......x..x.." "x..x..x..x....x." "x.x..x....x...x."}
D3 = {"K": "x......x..x....." "x.x....x........", "S": "....X.......X..." "....X..g....X...", "H": "x.xxx.x.x.xxx.x." "x.x.x.xrx.x.x.x.", "s": "x.x.x.x.x.x.x.x."}
LOW = {"X": "....x.......x...", "s": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x..x..x.........", "S": "....X...x.X.XXgX", "2": ".........x......", "3": "...........x...."}
VC, CC = "Cm9 | Cm9 | F9 | F9 | Cm9 | Ebmaj7 | Abmaj7 | G7#9", "Abmaj7 | Gm7 | Cm9 | Bb13 | Abmaj7 | Gm7 | Fm9 | G7"
S1 = """r:1 G4:.5 Bb4:.5 C5:.75 Bb4:.25 G4:1 | r:.5 Eb5:.5 D5:.5 C5:.5 r:2 | A4:.5 C5:.5 Eb5:1 r:.5 D5:.5 C5:.5 A4:.5 | r:2 G4:.5 A4:.5 C5:1 |
 G5:.75 Eb5:.25 D5:.5 C5:.5 r:1 Bb4:.5 G4:.5 | r:1 D5:.5 Eb5:.5 G5:1 F5:.5 Eb5:.5 | C5:1.5 Eb5:.5 r:1 G5:.5 Eb5:.5 | D5:.5 B4:.5 G4:1 Bb4:1 r:1"""
S2 = """C5:.25 D5:.25 Eb5:.5 r:1 G5:.5 Eb5:.5 C5:1 | r:1.5 Bb4:.5 C5:.5 G4:1.5 | r:1 C5:.5 Eb5:.5 A5:1 G5:.5 Eb5:.5 | F5:.75 Eb5:.25 C5:1 r:2 |
 r:.5 C5:.5 Eb5:.5 G5:.5 Bb5:1 G5:1 | G5:.5 F5:.5 D5:.5 Bb4:.5 r:2 | r:1 Ab5:.5 G5:.5 Eb5:.5 C5:.5 Ab4:1 | B4:.5 D5:.5 F5:.5 G5:.5 B5:.5 G5:.5 r:1"""
S3 = "r:2 G4:1 Eb4:1 | r:4 | r:2 A4:1 C5:1 | r:4 | r:2 Eb5:.5 D5:.5 C5:1 | r:4 | r:2 C5:1 Eb5:1 | D5:1 B4:1 G4:2"
H1 = """C5:.5 C5:.5 Eb5:.5 G5:.5 r:1 Eb5:.5 C5:.5 | D5:.75 F5:.25 D5:.5 Bb4:.5 G4:1 r:1 | Eb5:.5 D5:.5 C5:.5 G4:.5 C5:.5 D5:.5 Eb5:.5 D5:.5 | D5:1.5 Bb4:.5 F4:1 r:1 |
 Eb5:.5 Eb5:.5 G5:.5 Ab5:.5 r:1 G5:.5 Eb5:.5 | F5:.75 D5:.25 Bb4:.5 D5:.5 G5:1 r:1 | F5:.5 Eb5:.5 C5:.5 Ab4:.5 r:.5 C5:.5 Eb5:.5 F5:.5 | D5:1 B4:.5 D5:.5 G4:1 r:1"""
H2 = """Eb5:.5 Eb5:.5 G5:.5 C6:.5 r:1 G5:.5 Eb5:.5 | F5:.75 G5:.25 Bb5:.5 G5:.5 D5:1 r:1 | G5:.5 F5:.5 Eb5:.5 C5:.5 Eb5:.5 F5:.5 G5:.5 Eb5:.5 | F5:1.5 D5:.5 Bb4:1 r:1 |
 G5:.5 G5:.5 Ab5:.5 C6:.5 r:1 Bb5:.5 G5:.5 | Bb5:.75 G5:.25 F5:.5 D5:.5 F5:1 r:1 | Ab5:.5 G5:.5 F5:.5 Eb5:.5 r:.5 Eb5:.5 F5:.5 Ab5:.5 | G5:1 F5:.5 D5:.5 B4:1 r:1"""
H3 = """Eb5:.5 C5:.5 Ab4:.5 C5:.5 r:1 Eb5:.5 G5:.5 | D5:.75 Bb4:.25 D5:.5 F5:.5 D5:1 r:1 | C5:.5 D5:.5 Eb5:.5 G5:.5 Bb5:.5 G5:.5 Eb5:.5 C5:.5 | F5:1.5 G5:.5 D5:1 r:1 |
 C5:.5 Eb5:.5 G5:.5 Eb5:.5 r:1 Ab5:.5 G5:.5 | G5:.75 F5:.25 D5:.5 F5:.5 Bb5:1 r:1 | C6:.5 Ab5:.5 F5:.5 G5:.5 r:.5 F5:.5 Eb5:.5 C5:.5 | B4:1 D5:.5 F5:.5 G5:1 r:1"""
SOL = """G5:1 Eb5:.5 C5:.5 D5:.25 Eb5:.25 D5:.5 C5:1 | r:.5 Bb4:.5 C5:.5 Eb5:.5 G5:1.5 r:.5 | A5:.75 G5:.25 Eb5:.5 C5:.5 A4:.5 C5:.5 Eb5:1 | F5:1 r:1 C5:.25 Eb5:.25 F5:.5 A5:1 |
 Bb5:1.5 G5:.5 Eb5:.5 D5:.5 C5:1 | D5:.5 Eb5:.5 G5:.5 Bb5:.5 D6:1 Bb5:1 | C6:.5 Bb5:.5 Ab5:.5 G5:.5 Eb5:1 C5:1 | B4:.5 D5:.5 F5:.5 G5:.5 Bb5:1 G5:1"""
VX = "r:2.5 G4:.5 Eb5:1 | r:4 | r:2.5 D5:.5 C5:1 | r:3 F5:.5 D5:.5 | r:2.5 C5:.5 Eb5:1 | r:4 | r:2 Ab4:.5 C5:.5 F5:1 | r:3 D5:.5 B4:.5"
BA = "0:3:R! 3:3:R 7:2:O 9:2:7 12:2:5 14:2:R || 0:2:R! 3:2:5 6:3:7 10:3:O 14:2:A || 0:3:R! 3:2:R 6:1:3 7:3:5 11:2:7 14:2:O || 0:4:R! 6:2:R 8:2:5 10:4:7 14:2:A"
BB = "0:3:R! 3:3:3 7:2:5 9:3:O 13:3:7 || 0:3:R! 3:3:5 8:3:7 12:4:A || 0:2:R! 3:3:R 7:2:5 10:2:7 12:2:O 14:2:5 || 0:4:R! 5:3:O 9:2:5 12:2:R 14:2:A"
s = Song("The Good Couch", 92, {
    "ld": track("The Hook", 54, mix=0), "bv": track("Smooth Voices", 53, pan=.3, mix=-5), "sy": track("Funk Synth", 81, pan=.15, mix=-10), "ep": track("Electric Piano", 4, pan=-.3, mix=-4), "cg": track("Clean Guitar", 28, pan=.5, mix=-9),
    "st": track("Synth Strings", 50, mix=-10), "bs": track("Slippery Bass", 34, mix=4), "dr": kit("SoCal Kit", -1, gm=8)}, swing=.16, seed=1972, by="In the spirit of The Notorious B.I.G.")
E1 = [("ep", "x.....x.........|..x...x...x.....|x.....x......x..|..x...x...x...x.".replace("|", ""), 4, 56, 75)]; E2 = [("ep", "x..x......x..x..|x.....x...x.....|x..x......x..x..|x..x..x.........".replace("|", ""), 4, 58, 77)]
G = [("cg", "....u..u....u..." "....u.......u.uu", 5)]
s.sec("Intro", "Cm9 | Cm9 | F9 | G7#9", comp=E1, drums=LOW, lead=("sy", " | ".join(S1.split("|")[:3]) + " | r:2 D5:.5 B4:.5 G4:1", 0, 76, False), vel=.8)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, comp=E1, lead=("sy", S1, -12, 62, False), vel=.9, words="""Living room, no living. Look, but don't touch
Cream-coloured sofa, and we didn't sit much
Zipped up in plastic from the arms to the feet
July in short pants, you could cook on that seat
Get up too quick and it's keeping some skin
Company only, and nobody came in
I asked her who it's for. She said, somebody nice
I looked around the table. It was four of us and rice""")
HOOK = "Save the good couch for the company\nFluff up the pillow, put the big lamp on\nSave the good couch, and it's sticking to me\nSomebody's coming, and they won't be long"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=BB, comp=E2, strum=G, lead=[("bv", VX, 0, 74, False), ("ld", H1)], hold=[("st", 3, 58, 75, 62)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums={**D1, "s": "x.x.x.x.x.x.x.x."}, fill=FILL, bass=BA, comp=E2, lead=("sy", S2, -12, 64, False), vel=.94, words="""Money came quick and it came in a stack
Bought her a house with a yard in the back
Man brought the sofa in, white as a tooth
Eleven feet long like a limousine roof
I said, now you sit there, you put up your feet
You earned every inch of that Italian seat
Next Sunday I come with a pie and some wine
Whole thing was wrapped. It was nineteen eighty-nine""")
s.sec("Hook 2", CC, drums=D2, fill=FILL, bass=BB, comp=E1, strum=G, lead=[("sy", S2.replace("C5:.25 D5:.25 Eb5:.5 r:1 G5:.5", "r:2 G5:.5"), 0, 54, False), ("ld", H2)], harm=("bv", 82), hold=[("st", 3, 58, 77, 68)], vel=1.04, crash=True, words=HOOK)
s.sec("Synth solo", VC, drums=D3, fill=FILL, bass=BA, comp=E2, strum=G, lead=("sy", SOL, 0, 88, True), hold=[("st", 3, 55, 74, 60)], vel=1.0)
s.sec("The living room", "Cm9 | Ebmaj7 | Abmaj7 | G7#9", drums={"s": "x...x...x...x..."}, bass="0:15:R", comp=[("ep", "x...............", 4, 55, 74)], vel=.72, words="(spoken) Ma. Take that off. No. It's new")
s.sec("Verse 3", VC, drums=LOW, fill=FILL, bass="0:10:R 11:4:5 || 0:14:R", comp=[("ep", "x.........x.....", 4, 55, 74)], lead=("bv", S3, 0, 56, False), vel=.84, words="""I stood there a minute and I put down the pie
Scissors in the kitchen, and I held them up high
She said, boy, don't. Somebody might call
I said, Ma, who? It's just us. That's all
One long cut from the arm to the end
She sat on the edge like you sit with a friend
Then she sat back and she let out some air
Said, so that's what it's like. And she slept right there""")
HOOK3 = "Sit on the good couch, you're the company\nKick off your slippers, leave the big lamp on\nSit on the good couch, it's just her and me\nCompany's here, and she's snoring a song"
s.sec("Hook 3", CC, 2, drums=D2, fill=FILL, bass=BB, comp=E2, strum=G, lead=[("sy", S1.replace("r:1 G4:.5 Bb4:.5 C5:.75 Bb4:.25 G4:1", "r:2 C5:.75 Eb5:.25 G5:1") + " | " + S2, 0, 56, False), ("ld", H3 + " | " + H2)], harm=("bv", 88), hold=[("st", 3, 58, 79, 74)], vel=1.08, crash=True, words=HOOK3)
s.sec("Outro", "Abmaj7 | Gm7 | Fm9 | Cm9", drums=LOW, bass="0:15:R", comp=E1, lead=("sy", "r:2 C5:.5 Eb5:.5 G5:1 | F5:.5 D5:.5 Bb4:1 r:2 | r:2 Ab5:.5 G5:.5 F5:.5 Eb5:.5 | D5:.5 C5:3.5", 0, 66, False), vel=.7)
s.end("Cm9", ("ep",), 5)
s.own_drums = True; s.drums_over = 1; s.space = .6; s.ride = {"The living room": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing, smooth, warm, late night, easy"; s.rap = "rapping, deep, slow and heavy, relaxed, funny"; s.wet = .09
