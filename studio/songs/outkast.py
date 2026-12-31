from band import Song, track, kit
# One box fan, four cousins on the floor. He grows up, buys eighteen vents, and drives back for the fan.
D1 = {"K": "x..x...x..x....." "x......x..x..x.." "x..x...x..x....." "x.x....x.x....x.", "S": "....X..g....X..g" "....X.......X.g." "....X..g....X..g" "....X..g.g..X...", "H": "x.x.x.xxx.x.x.x." "x.x.x.x.x.xrx.x." "x.x.x.xxx.x.x.x." "x.xxx.x.x.x.x...", "s": "..x...x...x...x."}
D2 = {**D1, "L": "....x.......x...", "O": "..............x." "......x........." "..............x." "..........x.....", "T": "x.x.x.x.x.x.x.xx" "x.x.x.xxx.x.x.x."}
D3 = {"K": "x.....x...x....." "x..x......x..x.." "x.....x........x" "x..x..x.........", "S": "........X......." "........X....g.." "........X......." "........X..g..X.", "R": "x...x...x...x.x.", "T": "..x...x...x...x."}
D4 = {"L": "....x.......x...", "s": "x.xxx.xxx.xxx.xx", "K": "x.........x....."}
FILL = {"K": "x..x...x........", "S": "....X..g.gXqXrXX", "1": "........x.......", "3": "...........x...."}
A1 = """E3:.5 G3:.25 A3:.25 r:.5 B3:.5 D4:.25 B3:.25 A3:.5 G3:.5 E3:.5 | r:.5 C#4:.5 E4:.5 C#4:.25 A3:.25 r:.5 G3:.5 A3:1 | E3:.25 E3:.25 G3:.5 r:.5 A3:.25 B3:.25 D4:.5 B3:.5 r:1 | A3:.5 r:.5 C#4:.5 E4:.5 G4:.5 E4:.25 C#4:.25 A3:1 |
 r:.5 E4:.5 D4:.25 B3:.25 A3:.5 G3:.5 B3:.5 E3:1 | A3:.25 A3:.25 C#4:.5 r:1 E4:.5 C#4:.5 G3:.5 A3:.5 | E3:.5 B3:.5 r:.5 D4:.25 E4:.25 G4:.5 E4:.5 D4:.25 B3:.75 | r:1 A3:.5 G3:.25 E3:.25 C#4:.5 A3:.5 r:1"""
A2 = """B3:.25 D4:.25 E4:.5 r:1 G3:.5 A3:.5 B3:.5 G3:.5 | r:.5 A3:.25 C#4:.25 E4:.5 r:.5 A3:.5 B3:.25 A3:.25 G3:1 | E4:.5 r:.5 D4:.5 B3:.5 r:.5 G3:.25 A3:.25 B3:1 | C#4:.25 E4:.25 G4:.5 r:.5 E4:.5 A3:1 r:1 |
 E3:.5 r:.5 E3:.25 G3:.25 B3:.5 r:.5 D4:.5 E4:.5 D4:.5 | A3:1 r:.5 E4:.25 C#4:.25 B3:.5 A3:.5 r:1 | r:.5 G4:.5 E4:.5 D4:.5 B3:.5 A3:.25 G3:.25 E3:1 | A3:.5 C#4:.25 A3:.25 r:.5 G4:.5 E4:.5 C#4:.5 A3:.5 r:.5"""
H1 = """E5:.5 E5:.25 D5:.25 B4:1 r:.5 G4:.25 B4:.25 C5:.5 B4:.5 | A4:1 F#4:1 r:2 | D5:.5 D5:.25 B4:.25 F#5:1 r:.5 D5:.25 E5:.25 D5:.5 B4:.5 | G4:.5 B4:.5 E4:1 r:2 |
 G5:.5 G5:.25 E5:.25 C5:1 r:.5 E5:.5 E5:.5 D5:.5 | F#5:1 D5:.5 C5:.5 A4:1 r:1 | D#5:.5 F#5:.5 A5:1 F#5:.5 D#5:.5 B4:1 | B4:.5 D5:.5 E5:2 r:1"""
H2 = """E5:.5 G5:.25 E5:.25 B5:1 r:.5 B4:.25 D5:.25 E5:.5 G5:.5 | F#5:1 D5:1 r:2 | A5:.5 F#5:.25 E5:.25 D5:1 r:.5 F#5:.25 F#5:.25 A5:.5 F#5:.5 | G5:.5 E5:.5 B4:1 r:2 |
 B5:.5 B5:.25 G5:.25 E5:1 r:.5 G5:.5 G5:.5 E5:.5 | A5:1 F#5:.5 E5:.5 D5:1 r:1 | F#5:.5 A5:.5 B5:1 A5:.5 F#5:.5 D#5:1 | E5:.5 G5:.5 B5:2 r:1"""
H3 = """C5:1 E5:.5 G5:.5 r:.5 E5:.5 D5:.5 B4:.5 | A4:.5 C5:.5 D5:1 r:2 | B4:1 D5:.5 F#5:.5 r:.5 A5:.5 F#5:.5 E5:.5 | D5:.5 B4:.5 G4:1 r:2 |
 E5:1 G5:.5 B5:.5 r:.5 G5:.5 E5:.5 D5:.5 | F#5:.5 E5:.5 A4:1 D5:1 r:1 | F#5:1 D#5:.5 B4:.5 A4:.5 B4:.5 D#5:1 | E5:3 r:1"""
HN = """r:.5 C5:.5 E5:.5 G5:1 E5:.5 C5:1 | D5:.5 F#5:1.5 r:1 A5:.5 F#5:.5 | G5:2 F#5:.5 D5:.5 B4:1 | r:1 E5:.5 G5:.5 B5:1.5 r:.5 | C6:.5 B5:.5 G5:1 E5:.5 G5:.5 A5:1 | F#5:1 D5:.5 F#5:.5 A5:2 | G5:.5 B5:1 G5:.5 E5:1 C5:1 | D#5:1 F#5:.5 A5:.5 B5:2"""
ST = "r:4 | r:2 G5:.25' r:.25 F#5:.25' r:.25 A5:.5' r:.5 | r:4 | r:1.5 B5:.25' G5:.25' E5:.5' r:1.5 | r:4 | r:2 D5:.25' r:.25 F#5:.5' A5:.5' r:.5 | r:4 | r:2.5 E5:.25' G5:.25' B5:.5' r:.5"
VC, CC, HC = "Em7 | A9 | Em7 | A9 | Em7 | A9 | G6 | A9", "Cmaj7 | D9 | Bm7 | Em7 | Cmaj7 | D9 | B7 | Em7", "Am9 | Bm7 | Em9 | Em9 | Am9 | Bm7 | Cmaj7 | B7"
BA = "0:2:R! 3:1:R 5:2:7 7:3:O 12:2:5 14:2:A || 0:3:R! 4:1:R 7:2:3 10:2:5 13:2:7 || 0:2:R! 3:1:R 6:2:O 9:1:7 10:2:5 14:2:R || 0:4:R! 6:1:R 7:2:5 10:1:3 11:2:R 14:2:A"
BB = "0:3:R! 3:3:R 7:3:5 10:3:O 14:2:A || 0:5:R! 6:2:3 8:4:5 14:2:R || 0:3:R! 3:2:5 6:4:O 11:2:7 14:2:5 || 0:6:R! 7:1:5 8:3:R 12:2:3 14:2:A"
s = Song("Box Fan in the Window", 102, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Cousins", 53, pan=.35, mix=-6), "ac": track("Porch Guitar", 25, pan=-.4, mix=-3), "cv": track("Clavinet", 7, pan=.4, mix=-7), "or": track("Organ", 16, pan=-.2, mix=-9),
    "br": track("Horns", 61, pan=.15, mix=-4), "tb": track("Trombone", 57, pan=-.25, mix=-6), "bs": track("Bass", 33, mix=2), "dr": kit("Neo Soul Kit", -2, gm=8)}, swing=.14, seed=404, by="In the spirit of Outkast")
CV = [("cv", "..x..x..x..x..x." "x..x..x...x..x.." "..x..x....x.xx.." "x.....x..x..x...", 3, 60, 76)]
CV2 = [("cv", "x..x..x..x..x.x." "..x...x..x.x..x." "x..x....x..x..x." "..x.x..x..x...x.", 3, 62, 79)]
OUT = {k: D1[k] for k in "Ks"}
s.sec("Intro", "Em7 | A9 | Em7 | A9", drums={"s": "x.xxx.xxx.xxx.xx", "L": "............x..."}, lead=("ac", " | ".join(A1.split("|")[:4]), 0, 84, False), vel=.8)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, lead=("ac", A1, 0, 84, False), vel=.88, words="""Big Mama had a box fan propped with a book
One blade bent, so it clicked and it shook
Four of us flat on a cold floor sheet
Fighting for the spot where it blew on your feet
Ice cube sliding down the back of a shirt
Auntie at the door saying, somebody'll get hurt
Hundred and two and the milk gone sour
So we pulled up close for the best half hour""")
HOOK = "Talk in the fan, make your voice go funny\nSay what you'd buy if you had some money\nTalk in the fan till the street lights on\nEverything you say come out like a song"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=BB, comp=CV, lead=[("br", ST, -12, 78, False), ("ld", H1)], harm=("bv", 80), vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums={**D1, "T": D2["T"]}, fill=FILL, bass=BA, comp=CV, lead=[("br", ST, 0, 74, False), ("ac", A2, 0, 80, False)], vel=.92, words="""I told that fan I was off to the moon
Told it in May and I'm leaving in June
It told me the same thing, chopped up in slices
Cousin puts his order in, calling out prices
Boat for my daddy and a coat for the dog
House with a stair and a pond with a frog
Big Mama rocking with her eyes shut tight
Said, put me down for one quiet night""")
s.sec("Hook 2", CC, drums=D2, fill=FILL, bass=BB, comp=CV2, hold=[("or", 3, 57, 74, 60)], lead=[("tb", "C4:3 r:1 | D4:2 A3:1 r:1 | B3:3 r:1 | E4:2 B3:1 r:1 | G3:2 C4:2 | A3:3 r:1 | B3:1 D#4:1 F#4:2 | E4:3 r:1", 0, 72, False), ("ld", H2)], harm=("bv", 84), vel=1.05, crash=True, words=HOOK)
s.sec("Horns, half time", HC, drums=D3, fill=FILL, bass="0:6:R! 6:3:5 10:4:O 14:2:A || 0:8:R! 10:3:3 14:2:5", hold=[("or", 3, 55, 72, 62)], lead=[("tb", "A3:2 C4:2 | B3:3 r:1 | G3:2 B3:2 | E4:3 r:1 | C4:2 E4:2 | D4:2 B3:2 | C4:1 G3:1 E4:2 | D#4:2 B3:2", 0, 78, False), ("br", HN, 0, 92, True)], vel=.98, crash=True)
s.sec("Verse 3", "Em7 | Em7 | Am9 | Am9 | Cmaj7 | Cmaj7 | B7 | B7", drums=D4, bass="0:10:R 12:3:5 || 0:13:R", hold=[("or", 3, 55, 72, 54)], lead=("ac", "r:2 B4:.5 G4:.5 E4:1 | D4:.5 E4:.5 r:3 | r:2 C5:.5 B4:.5 A4:1 | G4:.5 E4:1.5 r:2 | r:2 G4:.5 B4:.5 E5:1 | D5:.5 B4:.5 r:3 | r:2 F#4:.5 A4:.5 D#4:1 | B3:1 r:3", 0, 72, False), vel=.8, words="""Now I got air coming out of the wall
Eighteen vents and I sleep none at all
Set it to sixty and lie there and stare
House so quiet I can hear my own hair
So I drove to her place where the porch boards peel
Same bent blade, bit of tape on the steel
Same fat book with the cover gone brown
Picked up the book and the window came down""")
HOOK3 = "Talk in the fan, make my voice go funny\nTold it what I bought when I got some money\nTalk in the fan, it's a quarter past two\nHere's that quiet night I was owing you"
s.sec("Hook 3", CC, 2, drums=D2, fill=FILL, bass=BB, comp=CV2, hold=[("or", 3, 57, 76, 72)], lead=[("br", ST + " | " + ST.replace("G5:.25' r:.25 F#5:.25'", "A5:.25' r:.25 F#5:.25'").replace("B5:.25' G5:.25' E5:.5'", "G5:.25' B5:.25' D6:.5'"), 0, 84, False), ("ld", H3 + " | " + H2)], harm=("bv", 88), vel=1.09, crash=True, words=HOOK3)
s.sec("Outro", "Em7 | A9 | Em7 | A9", drums={"s": "x.xxx.xxx.xxx.xx"}, lead=("ac", " | ".join(A2.split("|")[4:]), 0, 76, False), vel=.72, words="(spoken) Say something. It's on")
s.end("Em7", ("ac",), 5)
s.own_drums = True; s.drums_over = 1; s.space = .7; s.ride = {"Verse 3": -1, "Hook 3": 1}; s.feel = "funk"
s.tag = "singing, playful, southern, loose and funky"; s.rap = "rapping, southern drawl, quick, grinning"; s.wet = .1
