from band import Song, track, kit
# She lent him a library book on her own card. It isn't about him, there's a girl of eleven on the waiting list. Sung verse, rapped verse, and a hush in the middle because it's a library.
D1 = {"K": "x.....x..xx....." "x..x...x..x..x.." "x.....x..xx....." "x..x.....xx.x...", "S": "....X..g....X..." "....X....g..X..g" "....X..g....X..." "....X..g....X.g.", "H": "x.x.x.xxx.x.x.x." "x.x.x.x.x.xxx.x." "x.x.x.xxx.x.x.x." "x.xrx.x.x.x.x..."}
D2 = {**D1, "T": "....x.......x..." "....x.......x.x.", "O": "................" "..............x." "................" "......x........."}
RAP = {"K": "x..x....x.x....." "x......x.xx....x" "x..x....x.x....." "x.x....x..x.....", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X....g..X.X.", "H": "x.x.x.x.x.x.x.x." "x.x.xrx.x.x.x..." "x.x.x.x.x.x.x.x." "x.x.x.x.xtx.x...", "L": "....o.......o..."}
BARE = {"K": RAP["K"], "S": RAP["S"]}
HUSH = {"X": "....o.......o...", "s": "x.o.x.o.x.o.x.o."}
FILL = {"K": "x.....x.........", "S": "....X..g.gX.XXgX", "H": "x.x.x.x."}; STOP = {"K": "x.....x.........", "S": "....X..."}
VC, CC = "Amaj9 | G#m7 | C#m9 | F#m9 B13 | Amaj9 | G#m7 | C#m9 | F#m9 B13", "F#m9 | G#m7 | Amaj9 | B7sus4 | F#m9 | G#m7 | C#m9 | C#m9"
RC, RC2, BC = "C#m9 | Amaj9 | F#m9 | G#7#9 | C#m9 | Amaj9 | F#m9 | G#7#9", "C#m9 | B6 | Amaj9 | G#7#9 | C#m9 | B6 | Amaj9 | G#7#9", "Emaj9 | D#m7b5 | G#7b9 | C#m9 | Amaj9 | G#m7 | F#m9 | B7sus4"
V1 = """r:.5 C#5:.5 C#5:.25 B4:.25 C#5:.5 E5:.5 C#5:.25 B4:.25 G#4:.5 E4:.5 | r:.5 D#5:.25 D#5:.25 B4:.5 B4:.25 G#4:.25 F#4:.5 G#4:.25 B4:.25 G#4:.5 r:.5 | E5:.5 D#5:.25 C#5:.25 B4:.5 C#5:.25 E5:.25 G#5:.5 E5:.25 C#5:.25 B4:.5 r:.5 | r:.5 A4:.25 C#5:.25 E5:.5 C#5:.25 A4:.25 B4:.5 A4:.25 F#4:.25 G#4:.5 r:.5 |
 G#5:.5 E5:.25 C#5:.25 B4:.5 C#5:.5 r:.5 E5:.25 C#5:.25 B4:.5 G#4:.5 | D#5:.5 D#5:.25 B4:.25 F#5:1 r:.5 D#5:.25 B4:.25 D#5:.5 G#4:.5 | r:.25 E5:.25 E5:.25 D#5:.25 C#5:.25 E5:.5 C#5:.25 r:.25 C#5:.25 E5:.25 D#5:.25 C#5:.25 B4:.75 | E5:.25 E5:.25 C#5:.25 A4:.25 C#5:.5 A4:.25 F#4:.25 r:.25 F#4:.25 A4:.25 B4:.25 A4:.25 F#4:.75"""
C1 = """r:.5 C#5:.5 E5:.5 C#5:.25 A4:.25 C#5:.5 G#5:1 E5:.5 | D#5:.5 D#5:.5 B4:.5 F#5:1.5 r:1 | r:.5 E5:.5 E5:.5 C#5:.5 B4:.5 E5:1 C#5:.5 | E5:.5 F#5:.5 E5:.5 B4:.5 A4:.5 B4:1 r:.5 |
 r:.5 C#5:.5 E5:.5 C#5:.25 E5:.25 G#5:.5 A5:1 G#5:.5 | F#5:.5 D#5:.5 F#5:.5 D#5:.5 B4:.5 D#5:1 r:.5 | r:.5 C#5:.5 C#5:.5 E5:.5 D#5:.25 C#5:.25 B4:.5 C#5:1 | r:.25 G#4:.25 B4:.25 C#5:.25 E5:.5 C#5:.5 r:.25 B4:.25 D#5:.25 B4:.25 G#4:.25 C#5:.75"""
C2 = """r:.5 E5:.5 G#5:.5 E5:.25 C#5:.25 E5:.5 A5:1 G#5:.5 | F#5:.5 F#5:.5 D#5:.5 B5:1.5 r:1 | r:.5 G#5:.5 G#5:.5 E5:.5 C#5:.5 B5:1 G#5:.5 | A5:.5 F#5:.5 E5:.5 F#5:.5 E5:.5 B4:1 r:.5 |
 r:.5 A5:.5 A5:.5 G#5:.25 E5:.25 C#5:.5 E5:1 G#5:.5 | B5:.5 F#5:.5 B5:.5 F#5:.5 D#5:.5 F#5:1 r:.5 | r:.5 E5:.5 E5:.5 G#5:.5 B5:.25 G#5:.25 E5:.5 G#5:1 | r:.25 C#5:.25 E5:.25 G#5:.25 B5:.5 G#5:.5 r:.25 E5:.25 G#5:.25 E5:.25 D#5:.25 C#5:.75"""
C3 = """r:.5 G#5:.5 A5:.5 G#5:.25 E5:.25 A5:.5 C#6:1 A5:.5 | B5:.5 G#5:.5 F#5:.5 D#5:1.5 r:1 | r:.5 B5:.5 C#6:.5 B5:.5 G#5:.5 E5:1 C#5:.5 | r:.5 E5:.5 F#5:.5 A5:.5 F#5:.5 E5:1 F#5:.5 |
 r:.5 A5:.5 C#6:.5 A5:.25 G#5:.25 E5:1 r:1 | F#5:.5 G#5:.5 B5:.5 G#5:.5 F#5:.5 D#5:1 r:.5 | r:.5 E5:.5 G#5:.5 B5:.5 G#5:.5 E5:.5 D#5:.5 C#5:.5 | r:.5 B4:.5 C#5:.5 E5:.5 G#5:.5 D#5:.25 C#5:1.25"""
BR = """G#5:.5 F#5:.5 B4:1 G#5:.5 F#5:.5 E5:1 | A4:.5 C#5:.25 D#5:.25 F#5:.5 D#5:.25 C#5:.25 A4:1 r:1 | D#5:.5 F#5:.5 C5:1.5 r:1.5 | r:.5 G#4:.5 C#5:.5 B4:.25 C#5:.25 E5:1 r:1 |
 C#5:.5 B4:.5 E5:1 C#5:.5 E5:.5 G#5:1 | F#5:.5 D#5:.5 B4:.5 D#5:.5 B4:.5 G#4:.5 r:1 | A4:.5 C#5:.5 E5:1.5 C#5:.5 r:1 | A4:.5 B4:.5 E5:1.5 F#5:.5 r:1"""
VP = """r:.5 A5:.5 G#5:.5 E5:1.5 r:1 | r:.5 F#5:.5 D#5:.5 B4:1.5 r:1 | r:.5 C#6:.5 B5:.5 G#5:.5 E5:1 r:1 | r:.5 F#5:.5 E5:.5 B4:1.5 r:1 | r:.5 E5:.5 G#5:.5 A5:.5 C#6:1 r:1 | B5:1 G#5:.5 F#5:.5 D#5:1 r:1 | r:.5 E5:.5 D#5:.5 C#5:.5 B4:.5 G#4:1 r:.5 | r:.5 G#4:.5 B4:.5 C#5:2 r:.5"""
RA = """r:.5 G#4:.25 B4:.25 C#5:.5 E5:.5 D#5:.5 B4:.5 G#4:1 | r:.5 E4:.25 G#4:.25 B4:.5 C#5:.5 B4:1 r:1 | r:.5 A4:.25 C#5:.25 E5:.5 G#5:.5 E5:.5 C#5:.5 A4:1 | r:.5 F#4:.25 C5:.25 D#5:.5 B4:.5 F#4:1 r:1 |
 r:.5 G#4:.25 B4:.25 E5:.5 D#5:.5 C#5:1 G#4:1 | r:.5 C#5:.25 B4:.25 G#4:.5 E4:.5 G#4:1 r:1 | r:.5 C#5:.25 E5:.25 A5:.5 G#5:.5 E5:1 C#5:1 | D#5:.5 C5:.5 F#4:.5 G#4:.5 r:2"""
RB = """C#4:.5 G#4:.5 r:.5 B4:.25 C#5:.25 E5:1 r:1 | D#5:.5 B4:.5 r:.5 G#4:.25 F#4:.25 B4:1 r:1 | C#5:.5 E5:.5 r:.5 G#4:.25 B4:.25 E5:1 r:1 | C5:.5 D#5:.5 r:.5 F#5:.25 D#5:.25 C5:1 r:1 |
 G#5:.5 E5:.5 r:.5 D#5:.25 C#5:.25 B4:1 r:1 | F#5:.5 D#5:.5 r:.5 B4:.25 D#5:.25 G#5:1 r:1 | E5:.5 C#5:.5 r:.5 B4:.25 A4:.25 C#5:1 r:1 | B4:.5 C5:.5 r:.5 D#5:.25 F#5:.25 G#5:1.5 r:.5"""
MU = "r:4 | r:3 E5:.25 G#5:.75 | r:4 | r:2.5 D#5:.25 C5:.25 F#5:1 | r:4 | r:3 C#5:.25 B4:.75 | r:4 | r:2 F#5:.5 D#5:.5 C5:1"
MU2 = "r:3 G#5:.5 E5:.5 | r:4 | r:3 E5:.5 C#5:.5 | r:3 B4:.25 C5:.75 | r:3 E5:.25 D#5:.25 C#5:.5 | r:4 | r:3 G#5:.25 E5:.75 | r:2 D#5:1 F#5:1"
s = Song("Overdue Since April", 92, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-7), "ac": track("Nylon Guitar", 24, pan=-.4, mix=-3), "ep": track("Electric Piano", 4, pan=.25, mix=-4), "tp": track("Muted Trumpet", 59, pan=.35, mix=-5),
    "or": track("Organ", 16, pan=-.25, mix=-11), "st": track("Strings", 48, mix=-9), "bs": track("Bass", 33, mix=3), "dr": kit("Neo Soul Kit", -4, gm=8)}, swing=.2, seed=1998, by="In the spirit of Lauryn Hill")
E1, E2, E3 = [("ep", "x.....x....x...." "x.........x..x..", 4, 56, 75)], [("ep", "x..x......x....." "x.....x...x.x...", 4, 57, 77)], [("ep", "x...............", 4, 54, 73)]
A1 = [("ac", ". 3 2 1 . 2 3 . || . 2 3 . 1 . 2 3 || . 3 1 2 . 3 2 . || . 1 2 3 . 2 1 2", 4)]
B1 = "0:5:R 6:2:R 9:1:5 10:4:R || 0:3:R 3:3:O 7:3:5 10:3:7 14:2:A || 0:5:R 6:3:3 9:1:5 10:4:O || 0:3:R 3:4:R 8:3:R 12:2:5 14:2:A"
B2 = "0:3:R 3:3:R 6:3:5 10:2:7 12:4:O || 0:5:R 6:2:3 8:2:5 10:4:R 14:2:A || 0:3:R 3:3:5 6:3:O 10:4:7 || 0:6:R 7:2:5 10:3:3 13:3:A"
BR_ = "0:3:R! 3:5:R 8:2:R 10:4:5 || 0:6:R! 7:2:R 9:1:R 10:5:3 || 0:3:R! 3:5:R 8:2:O 10:4:7 || 0:5:R! 7:3:5 10:2:R 14:2:A"
s.sec("The shelf", "Amaj9 | G#m7 | C#m9 | F#m9 B13", pick=A1, comp=E3, lead=("bv", "r:1 C#5:.5 E5:.5 G#5:2 | F#5:.5 D#5:.5 B4:2 r:1 | r:1 E5:.5 G#5:.5 B5:1 G#5:1 | A5:1 E5:1 D#5:2", 0, 76), vel=.76)
s.sec("Verse 1", VC, drums=D1, bass=B1, comp=E1, pick=A1, lead=("ld", V1), vel=.86, words="""I took out a book on my own card
You said, let me hold it for a week
That was the spring with the rain in the yard
You put it on top of the TV
Now there's a letter, it's got my name
Ten cents a day and it don't sleep
Librarian knows me, she's keeping it plain
Said, who did you lend it to? I looked at my feet""")
HOOK = "It's overdue since April\nTen cents a day\nYou can keep the story\nBring the book back my way\nIt's overdue since April\nI don't want you to pay\nI just want it on the shelf\nWhere somebody else can take it away"
s.sec("Chorus 1", CC, drums=D2, fill=STOP, bass=B2, comp=E2, lead=("ld", C1), harm=("bv", 80), hold=[("or", 3, 57, 74, 62)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", RC, drums=BARE, bass=BR_, lead=[("ac", RA, 0, 80, False), ("tp", MU, 0, 70, False)], vel=.88, words="""Page one, you were fun, had your thumb on the spine
Page ten, you said when, I said then, you said fine
Forty-one, you were done, but you told me a lie
Said the ending was something. I said, something like why?
You don't lend what you love to a man with no shelf
Keeps his gloves in the stove and one fork for himself
I was raised on the bus with a book on my knees
And my mother said, trust, but you get it back, please""")
s.sec("Verse 2, the waiting list", RC2, drums=RAP, fill=FILL, bass=BR_, comp=E1, lead=[("ac", RB, 0, 78, False), ("tp", MU2, 0, 74, False)], hold=[("st", 3, 56, 76, 62)], vel=.95, words="""Now the lady at the desk got a stamp and a stare
She been there since before they put a ramp on the stair
She said, miss, there's a list, and a girl on it waits
She's eleven, comes in every Tuesday at eight
So it's not about me and it's not about you
It's a kid with a card and a chair with a view
I can pay what it cost, I got change in my coat
But the thing that got lost was the margin I wrote""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=B2, comp=E2, pick=A1, lead=[("tp", "r:4 | r:3 D#5:.5 F#5:.5 | r:4 | r:3 A5:.5 F#5:.5 | r:4 | r:3 B4:.5 D#5:.5 | r:4 | r:4", 0, 74, False), ("ld", C2)], harm=("bv", 82), hold=[("or", 3, 57, 74, 66), ("st", 3, 59, 78, 66)], vel=1.03, crash=True, words=HOOK)
s.sec("Quiet, please", BC, drums=HUSH, bass="0:14:R", comp=E3, lead=("ld", BR), hold=[("st", 4, 56, 78, 58)], vel=.76, words="""Quiet, please, quiet, please
Somebody's on the good part
Quiet, please
She's moving her lips
Quiet, please, quiet, please
Don't tell her how it ends
Let her turn it
Let her turn it""")
s.sec("Verse 3", RC, drums=RAP, fill=STOP, bass=BR_, comp=E3, lead=[("ac", RA.replace("r:.5 G#4:.25 B4:.25 C#5:.5", "r:.5 E5:.25 D#5:.25 C#5:.5").replace("r:.5 E4:.25 G#4:.25 B4:.5", "r:.5 B4:.25 C#5:.25 E5:.5"), 0, 80, False), ("tp", MU2.replace("B4:.25 C5:.75", "F#5:.25 D#5:.75").replace("D#5:1 F#5:1", "C5:1 D#5:1"), 0, 66, False)], vel=.9, words="""Came home on a Thursday, the rain coming down
There's a thump at the slot and a thump on the ground
No note and no knock and no car at the light
Blue cover, still stiff. You had kept it all right
There's a fold on page nine. It was small, it was neat
You had underlined where I'd said, save me a seat
So you got to page nine, and you stopped, and you knew
And I walked it on over. The girl was there too""")
s.sec("Chorus 3", CC, drums=D2, fill=FILL, bass=B2, comp=E2, lead=[("tp", MU.replace("C5:.25 F#5:1", "B4:.25 A4:1").replace("E5:.25 G#5:.75", "F#5:.25 G#5:.75").replace("F#5:.5 D#5:.5 C5:1", "G#5:.5 E5:.5 D#5:1").replace("C#5:.25 B4:.75", "D#5:.25 B4:.75"), 0, 76, False), ("ld", C3)], harm=("bv", 86), hold=[("or", 3, 57, 74, 72), ("st", 4, 59, 80, 78)], vel=1.08, crash=True, words="""It was overdue since April
Ten cents a day
She can keep the story
She can take it away
Overdue since April
She don't have to pay
And I left my note for her there
Page nine, by the way""")
s.sec("Read it slow", CC, drums=D2, fill=STOP, bass=B1, comp=E1, pick=A1, lead=("ld", VP), harm=("bv", 84), hold=[("or", 3, 57, 74, 64)], vel=1.02, words="""Read it slow
Read it slow
Go on and turn it
Read it slow
Turn it, turn it, girl
Page nine, by the way
Go on, it's your turn now
It's your turn""")
s.sec("Closing time", "Amaj9 | G#m7 | F#m9 | B7sus4", pick=A1, comp=E3, lead=("tp", "r:1 E5:1 G#5:1 B5:1 | F#5:1 D#5:3 | r:1 C#5:1 E5:1 A5:1 | F#5:1 E5:3", 0, 66), vel=.7, words="(spoken) Ten minutes, everybody. Ten minutes")
s.end("C#m9", ("ep", "ac"), 6)
s.own_drums = True; s.drums_over = 0; s.space = .8; s.ride = {"Quiet, please": -1, "Chorus 3": 1}
s.feel = "hiphop"; s.tag = "singing, warm, raspy, soulful, close"; s.wet = .12; s.rap = "rapping, clear, quick, teaching"
