from band import Song, track, kit
# A milk crate nailed to a light pole for a hoop, and a letter from a school tucked in behind it for thirty years.
D1 = {"K": "x.x.......x....." "x......x.xx....." "x.x.......x..x.." "x..x.....xx.....", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X..g....X.X.", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.xxx." "x.x.x.x.x.x.x.x." "x.x.xxx.x.x.x..."}
D2 = {**D1, "R": "x...x...x...x...", "O": "..............x." "..........x....." "..............x." "......x.........", "K": "x.x....x..x....." "x......x.xx..x.." "x.x....x..x....." "x..x.....xx...x."}
D0 = {"K": "x.x.......x.....", "H": "x...x...x...x..."}
DB = {"H": "x.x.x.x.x.x.x.x.", "X": "....x.......x..o"}
FILL = {"K": "x.x.....x.......", "S": "....X..g.gX.X.XX", "3": "...........x.x.."}
VC, CC = "Bm9 | Gmaj7 | Bm9 | F#7 | Em9 | Gmaj7 | C#m7b5 | F#7b9", "Gmaj7 | A6 | F#m7 | Bm7 | Gmaj7 | A6 | F#7 | Bm7"
P1 = """r:.5 F#4:.25 B4:.25 D5:.5 C#5:.5 r:.5 B4:.5 F#4:1 | r:1 G4:.5 B4:.5 F#5:1.5 D5:.5 | C#5:.5 B4:.5 F#4:1 r:.5 D5:.5 C#5:.5 A4:.5 | A#4:.75 C#5:.25 E5:1 r:2 |
 r:.5 B4:.25 E5:.25 G5:.5 F#5:.5 r:.5 D5:.5 B4:1 | D5:.5 B4:.5 G4:.5 F#4:.5 r:1 B4:.5 D5:.5 | r:1 E5:.5 G5:.5 B5:1 G5:.5 E5:.5 | F#5:.5 E5:.5 C#5:.5 A#4:.5 G4:1 F#4:1"""
P2 = """B3:.5 D4:.5 F#4:.5 C#5:1 B4:.5 F#4:1 | r:1.5 D5:.5 B4:.5 F#4:.5 G4:1 | r:.5 F#5:.5 D5:.5 B4:.5 C#5:1 r:1 | E5:.5 C#5:.5 A#4:1 r:1 F#4:.5 A#4:.5 |
 G4:.5 B4:.5 E5:1 r:.5 F#5:.5 E5:.5 D5:.5 | B4:1 r:1 D5:.25 F#5:.25 D5:.5 B4:1 | G5:.5 E5:.5 C#5:.5 B4:.5 r:2 | r:.5 A#4:.5 C#5:.5 E5:.5 G5:1 F#5:1"""
P3 = """r:2 F#5:.5 D5:.5 C#5:.5 B4:.5 | r:4 | r:2 D5:.5 C#5:.5 A4:.5 F#4:.5 | r:1 A#4:.5 C#5:.5 F#5:2 | r:2 G5:.5 F#5:.5 D5:.5 B4:.5 | r:4 | r:2 E5:.5 G5:.5 B4:1 | r:1 C#5:.5 A#4:.5 F#4:2"""
H1 = """B4:.25 D5:.25 D5:.5 B4:1 r:.5 B4:.25 D5:.25 F#5:1 | E5:1.5 C#5:.5 A4:1 r:1 | F#5:.5 F#5:.25 E5:.25 C#5:1 r:.5 C#5:.25 E5:.25 C#5:.5 A4:.5 | B4:1 F#4:1 r:2 |
 D5:.5 D5:.25 B4:.25 G4:1 D5:.5 D5:.5 F#5:.5 D5:.5 | E5:.5 F#5:.5 A5:1.5 r:1.5 | A#4:.5 C#5:.5 E5:.5 C#5:.5 F#5:1 E5:.5 C#5:.5 | D5:1.5 C#5:.5 B4:1 r:1"""
H2 = """D5:.25 F#5:.25 F#5:.5 D5:1 r:.5 D5:.25 F#5:.25 G5:1 | A5:1.5 F#5:.5 E5:1 r:1 | A5:.5 A5:.25 F#5:.25 E5:1 r:.5 E5:.25 F#5:.25 A5:.5 F#5:.5 | F#5:1 D5:1 r:2 |
 B5:.5 B5:.25 G5:.25 D5:1 G5:.5 G5:.5 B5:.5 G5:.5 | C#5:.5 E5:.5 F#5:1.5 r:1.5 | C#5:.5 E5:.5 F#5:.5 E5:.5 A#5:1 F#5:.5 E5:.5 | F#5:1.5 D5:.5 B4:1 r:1"""
H3 = """G5:.25 F#5:.25 D5:.5 B4:1 r:.5 D5:.25 F#5:.25 B5:1 | A5:1.5 E5:.5 C#5:1 r:1 | C#5:.5 E5:.25 F#5:.25 A5:1 r:.5 F#5:.25 E5:.25 F#5:.5 C#5:.5 | D5:1 F#5:1 r:2 |
 B4:.5 D5:.25 F#5:.25 G5:1 F#5:.5 D5:.5 B4:.5 D5:.5 | F#5:.5 E5:.5 A5:1.5 r:1.5 | F#5:.5 E5:.5 C#5:.5 E5:.5 F#5:1 A#5:.5 C#6:.5 | B5:1.5 F#5:.5 B4:1 r:1"""
TP = """r:1 F#5:1 E5:.5 D5:.5 C#5:.5 B4:.5 | D5:2 r:.5 G4:.5 B4:.5 D5:.5 | F#5:1.5 A5:.5 F#5:1 D5:1 | r:.5 C#5:.5 E5:.5 G5:.5 F#5:2 | G5:.5 F#5:.5 E5:.5 B4:.5 D5:1 r:1 | B5:1.5 A5:.5 F#5:.5 D5:.5 B4:1 | r:.5 G5:.5 E5:1 C#5:.5 E5:.5 B4:1 | A#4:1 E5:1 C#5:2"""
AN = "r:4 | r:2.5 E5:.25 F#5:.25 A5:1 | r:4 | r:2 F#5:.5 D5:.5 B4:1 | r:4 | r:2.5 A5:.25 F#5:.25 E5:1 | r:4 | r:2 D5:.5 F#5:.5 B5:1"
BA = "0:3:R! 4:2:R 9:1:5 10:4:O 14:2:7 || 0:4:R! 7:2:5 9:1:R 10:3:R 14:2:A || 0:3:R! 4:2:3 8:2:5 10:3:R || 0:3:R! 3:3:5 9:1:R 10:2:3 13:3:A"
BB = "0:4:R! 4:3:5 7:3:O 10:4:3 14:2:A || 0:3:R! 3:5:3 10:3:5 14:2:R || 0:4:R! 6:2:7 8:4:5 12:2:R 14:2:A || 0:6:R! 6:2:O 9:1:5 10:2:3 12:4:A"
s = Song("Milk Crate on the Pole", 86, {
    "ld": track("The Hook", 54, mix=0), "bv": track("The Block", 52, pan=.3, mix=-8), "pn": track("Dusty Piano", 0, pan=-.25, mix=-2), "tp": track("Muted Trumpet", 59, pan=.2, mix=-3), "st": track("Strings", 48, pan=.1, mix=-8),
    "vb": track("Vibraphone", 11, pan=.45, mix=-9), "bs": track("Upright Bass", 32, mix=4), "dr": kit("Roots Kit", -1, gm=8)}, swing=.18, seed=1994, by="In the spirit of Nas")
VP = [("vb", "x.......x......." "......x.....x...", 2, 66, 81)]
s.air = 3
s.sec("Intro", "Bm9 | Gmaj7 | C#m7b5 | F#7b9", lead=("pn", " | ".join([P1.split("|")[0], P1.split("|")[1], P1.split("|")[6], P1.split("|")[7]]), 0, 80, False), hold=[("st", 2, 57, 74, 50)], vel=.76)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, lead=("pn", P1, 0, 76, False), vel=.9, words="""Man climbed the light pole with a hammer and a nail
Milk crate, bottom cut, blue going pale
Ten foot high there, give it or take
No net, no glass, every bounce a mistake
Ball like an onion with the skin coming loose
Score kept by Reggie on a carton of juice
Played till the bulb overhead came alive
First to eleven, then best out of five""")
HOOK = "Up on the pole, up on the pole\nTen foot of air and a square for a hole\nNobody scouting, nobody paid\nYou should have seen all the shots that we made"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=BB, comp=VP, hold=[("st", 3, 57, 76, 62)], lead=[("tp", AN, 0, 72, False), ("ld", H1)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=BA, lead=[("vb", "r:3 F#5:1 | r:4 | r:3 C#5:1 | r:4 | r:3 B4:1 | r:4 | r:3 E5:1 | r:4", 0, 56, False), ("pn", P2, 0, 76, False)], vel=.93, words="""Reggie had a jumper like a key in a door
Left hand, quiet, never told you the score
They sent him a letter from a school upstate
He folded it small, stuck it up by the crate
Said, leave it right there till I'm ready to go
Then it was winter and the block filled with snow
Then it was spring and his mother moved south
Never heard a word of it out of his mouth""")
s.sec("Hook 2", CC, drums=D2, fill=FILL, bass=BB, comp=VP, hold=[("st", 3, 57, 78, 70)], lead=[("tp", AN.replace("E5:.25 F#5:.25 A5:1", "A5:.25 F#5:.25 C#5:1").replace("D5:.5 F#5:.5 B5:1", "B5:.5 F#5:.5 D5:1"), 0, 76, False), ("ld", H2)], harm=("bv", 78), vel=1.04, crash=True, words=HOOK)
s.sec("Trumpet", VC, drums=D1, fill=FILL, bass=BB, comp=[("pn", "x.....x...x....." "..x...x...x..x..", 3, 55, 74)], hold=[("st", 3, 57, 74, 56)], lead=("tp", TP, 0, 88, True), vel=.97)
s.sec("Night, no drums", "Em9 | Gmaj7 | C#m7b5 | F#7b9", hold=[("st", 3, 52, 71, 78)], bass="0:15:R", lead=("pn", "B4:1 F#5:1 r:2 | r:2 D5:1 B4:1 | E5:1 G5:1 r:2 | r:1 E5:1 C#5:1 A#4:1", 0, 66, False), vel=.7, words="(spoken) Who's got next?")
s.sec("Verse 3", VC, drums=D0, fill=FILL, bass="0:6:R 10:5:R || 0:8:R 10:4:5", hold=[("st", 2, 52, 69, 56)], lead=("pn", P3, 0, 70, False), vel=.84, words="""Came back at fifty in a good wool coat
City man up on a ladder, and a note
Wedged in behind it, gone soft, gone brown
He handed it over as he brought the crate down
I drove down to Georgia with the crate in the back
Reggie read it slow on the porch in his slacks
Got a grandson there. He's seven, he's small
We nailed it up low and we passed him the ball""")
HOOK3 = "Up on the pole, up on the pole\nSeven foot of air and a square for a hole\nNobody scouting, nobody paid\nYou should have seen all the shots that he made"
s.sec("Hook 3", CC, 2, drums=D2, fill=FILL, bass=BB, comp=VP, hold=[("st", 4, 57, 79, 78)], lead=[("pn", P2.replace("C#5:1 B4:.5 F#4:1", "D5:1 B4:.5 G4:1") + " | " + P3, 0, 60, False), ("ld", H3 + " | " + H1)], harm=("bv", 84), vel=1.08, crash=True, words=HOOK3)
s.sec("Outro", "Bm9 | Gmaj7 | Em9 | Bm9", drums=DB, bass="0:14:R", lead=("pn", P3.split("|")[0] + " | r:1 G4:.5 B4:.5 D5:2 | r:2 G5:.5 F#5:.5 D5:.5 B4:.5 | F#4:1 B4:3", 0, 66, False), vel=.7)
s.end("Bm9", ("pn",), 5)
s.own_drums = True; s.drums_over = 1; s.space = .7; s.ride = {"Night, no drums": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing, low, street corner, serious and warm"; s.rap = "rapping, focused, vivid, steady, storytelling"; s.wet = .08
