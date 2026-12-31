from band import Song, track, kit
# A powder-blue rental, due back Monday at noon. He wears it to the dentist. Upright bass and a silly piano for the talking, a synth bass and claps when he sings.
D1 = {"K": "x.....x..x......" "x..x......x..x.." "x.....x..x......" "x..x..x...x....x", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X.g..g..X.g.", "R": "x...x.x.x...x.x." "x...x.x.x.x.x..."}
D1B = {"K": "x..x..x...x....." "x.....x..x...x.." "x..x..x...x....." "x.x...x..x..x...", "X": "....X.......X..." "....X..x....X..." "....X.......X..." "....X..x..x.X...", "H": "x.xxx.xxx.xxx.x." "x.xxx.xxx.xtx..."}
D2 = {"K": "x..x..x.x.....x." "x..x..x.x.x....." "x..x..x.x.....x." "x..x..x.x.x..x..", "L": "....X.......X..." "....X.......X.x." "....X.......X..." "....X..x....X.xx", "S": "....x.......x...", "H": "x.x.x.x.x.x.x.x.", "O": "..x...x...x...x.", "T": "x.xxx.xxx.xxx.xx"}
D3 = {**D2, "1": "................" "..........x....." "................" "..........x.x...", "3": "................" "............x..." "................" "..............x."}
SOFT = {"X": "x..x..x...x.x...", "s": "x.o.x.o.x.o.x.o."}
FILL = {"K": "x..x..x.x.......", "S": "....X..g.xxXXqXX", "L": "....X.......X..."}; STOP = {"K": "x.....x.........", "S": "....X...", "L": "..........x...x."}
VC, CC, BC = "Fmaj7 | D7#9 | Gm9 | C13 | Fmaj7 | D7#9 | Gm9 | C13", "Dbmaj7 | Eb6 | Fm9 | Fm9 | Dbmaj7 | Eb6 | Fmaj7 | C7#9", "Bbmaj7 | Am7 | Gm9 | C13 | Bbmaj7 | Am7 | Abmaj7 | C7#9"
H1 = """F5:.5 F5:.5 Ab5:.5 C6:1 Ab5:1 r:.5 | G5:.5 G5:.5 Eb5:.5 Bb5:1.5 r:1 | r:.5 C5:.25 Eb5:.25 F5:.5 Ab5:.5 F5:.5 Eb5:.5 G5:.5 F5:.5 | r:.5 Eb5:.25 Eb5:.25 F5:.25 Eb5:.25 C5:.5 Eb5:.25 F5:.25 Ab5:1 r:.5 |
 Ab5:.5 Ab5:.5 F5:.5 C6:1 F5:1 r:.5 | G5:.5 Bb5:.5 G5:.5 Eb5:.5 C6:1.5 r:.5 | A5:.5 A5:.25 F5:.25 A5:.5 C6:.25 A5:.25 F5:.5 E5:.5 C5:.5 r:.5 | r:.5 E5:.25 G5:.25 Bb5:.5 G5:.5 Eb5:.5 C5:1 r:.5"""
H2 = """Ab5:.5 Ab5:.5 C6:.5 Db6:1 C6:1 r:.5 | Bb5:.5 Bb5:.5 G5:.5 C6:1.5 r:1 | r:.5 Eb5:.25 F5:.25 Ab5:.5 C6:.5 Ab5:.5 F5:.5 Ab5:.5 G5:.5 | r:.5 F5:.25 F5:.25 Ab5:.25 F5:.25 Eb5:.5 F5:.25 Ab5:.25 C6:1 r:.5 |
 F5:.5 Ab5:.5 C6:.5 Ab5:1 C6:1 r:.5 | Bb5:.5 G5:.5 Bb5:.5 C6:.5 G5:1.5 r:.5 | C6:.5 C6:.25 A5:.25 C6:.5 A5:.25 F5:.25 A5:.5 C6:.5 A5:.5 r:.5 | r:.5 G5:.25 Bb5:.25 C6:.5 Bb5:.5 G5:.5 E5:1 r:.5"""
H3 = """r:.5 F5:.5 Ab5:.5 F5:.5 C6:.5 Ab5:1 r:.5 | r:.5 Eb5:.25 G5:.25 Bb5:.5 G5:.5 C6:1 r:1 | r:.5 F5:.25 F5:.25 Ab5:.5 G5:.5 F5:.5 C5:.5 Eb5:.5 F5:.5 | r:.5 C5:.25 Eb5:.25 F5:.25 Ab5:.25 G5:.5 F5:.25 Eb5:.25 F5:1 r:.5 |
 r:.5 C6:.5 Ab5:.5 F5:.5 Ab5:1 C6:.5 r:.5 | r:.5 C6:.5 Bb5:.5 G5:.5 Bb5:.5 C6:1 r:.5 | F5:.5 A5:.25 A5:.25 C6:.5 A5:.25 C6:.25 E6:.5 C6:.5 A5:.5 r:.5 | r:.25 E5:.25 G5:.25 E5:.25 Bb5:.5 G5:.5 C5:1.5 r:.5""".replace("E6:.5 C6:.5", "C6:.5 F5:.5")
BR = "D5:1 F5:.5 D5:.5 A5:1 r:1 | E5:1 G5:.5 E5:.5 C5:1 r:1 | D5:1 F5:.5 D5:.5 Bb4:1 r:1 | E5:.5 A5:1 G5:1.5 r:1 | D5:.5 F5:.5 A5:.5 F5:.5 D5:1 r:1 | r:.5 C5:.5 E5:.5 C5:.5 G5:.5 E5:.5 C5:.5 r:.5 | Eb5:1 G5:.5 Ab5:.5 C6:1 r:1 | Bb5:.5 G5:.5 E5:2 r:1"
PA = """F4:.5' A4:.25' C5:.25' E5:.5' C5:.5' r:.5 A4:.25' C5:.25' D5:.5' r:.5 | F#4:.5' C5:.25' D5:.25' F5:.5' D5:.5' r:2 | G4:.5' Bb4:.25' D5:.25' F5:.5' A5:.5' r:.5 F5:.25' D5:.25' Bb4:.5' r:.5 | E4:.5' Bb4:.25' A4:.25' E5:.5' D5:.5' r:2 |
 A4:.5' C5:.25' E5:.25' G5:.5' E5:.5' r:.5 C5:.25' A4:.25' F4:.5' r:.5 | F#4:.25' A4:.25' C5:.25' D5:.25' F5:.5' F#5:.5' r:2 | Bb4:.5' A4:.25' G4:.25' D5:.5' Bb4:.5' r:.5 D5:.25' F5:.25' G5:.5' r:.5 | C5:.5' E5:.5' A5:.5' G5:.5' E5:.25' C5:.25' Bb4:.25' A4:.25' r:1"""
PB = """r:.5 C5:.25' E5:.25' A5:.5' r:.5 C5:.25' E5:.25' G5:.5' r:1 | r:.5 C5:.25' F5:.25' A5:.5' r:.5 F#5:.25' D5:.25' C5:.5' r:1 | r:.5 D5:.25' F5:.25' Bb5:.5' r:.5 A5:.25' F5:.25' D5:.5' r:1 | r:.5 E5:.25' G5:.25' A5:.5' r:.5 Bb5:.25' A5:.25' G5:.5' r:1 |
 E5:.25' F5:.25' r:.5 A4:.5' r:1.5 C5:.25' E5:.25' F5:.5' | D5:.25' F5:.25' r:.5 C5:.5' r:1.5 A4:.25' C5:.25' F#4:.5' | F5:.25' G5:.25' r:.5 Bb4:.5' r:1.5 D5:.25' Bb4:.25' G4:.5' | C5:.25' D5:.25' E5:.5' G5:.5' A5:.5' C6:.5' r:1.5"""
CL = "r:4 | r:3 A5:.25 F#5:.25 D5:.5 | r:4 | r:2.5 C6:.5' A5:.5' E5:.5' | r:4 | r:3 C5:.25 F5:.25 A5:.5 | r:4 | r:2 G5:.5' E5:.5' Bb5:1"
CL2 = "r:3 C6:.5' A5:.5' | r:4 | r:3 A5:.5' Bb5:.5' | r:3 E5:.25 G5:.25 A5:.5 | r:4 | r:2.5 F5:.5' D5:.5' C5:.5' | r:4 | r:3 Bb5:.5' C6:.5'"
FL = """r:.5 A5:.5 C6:.5 E6:1 C6:.5 A5:1 | F5:.5 F#5:.5 A5:.5 C6:.5 D6:1 r:1 | r:.5 D6:.5 Bb5:.5 A5:.5 G5:.5 F5:.5 D5:1 | E5:.33 G5:.33 Bb5:.34 A5:1 G5:.5 E5:.5 r:1 |
 F5:.25 G5:.25 A5:.25 C6:.25 E6:1.5 D6:.5 C6:1 | r:.5 C6:.5 A5:.5 F#5:.5 F5:.5 D5:.5 C5:1 | D5:.5 G5:.5 Bb5:.5 D6:.5 F6:1.5 D6:.5 | E6:.5 C6:.5 Bb5:.5 G5:.5 A5:1 r:1"""
HN = "r:2.5 F5:.25' Ab5:.25' C6:.5' r:.5 | r:2.5 G5:.25' Bb5:.25' C6:.5' r:.5 | r:4 | r:3 Ab5:.5' G5:.5' | Db5:.5' r:3.5 | r:2.5 Bb5:.25' G5:.25' Eb5:.5' r:.5 | r:3 A5:.5' C6:.5' | E5:1 G5:1 Bb5:1 r:1"
s = Song("Tuxedo Due on Monday", 116, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Bridesmaids", 53, pan=.3, mix=-6), "pn": track("Parlour Piano", 1, pan=-.25, mix=-3), "ac": track("Acoustic Guitar", 25, pan=-.45, mix=-6), "cl": track("Clarinet", 71, pan=.4, mix=-5), "fl": track("Flute", 73, pan=.1, mix=-1),
    "tp": track("Muted Trumpet", 59, pan=.2, mix=-5), "sy": track("Synth Strings", 50, mix=-10), "bs": track("Synth Bass", 38, mix=1), "up": track("Upright Bass", 32, mix=2), "dr": kit("Neo Soul Kit", -3, gm=8)}, swing=.16, seed=3000, by="In the spirit of André 3000")
W1 = ("up", "0:3:R! 4:3:3 8:3:5 12:2:6 14:2:5 || 0:3:R! 4:3:5 8:3:7 12:3:A || 0:3:R! 4:3:3 8:3:5 11:1:5 12:3:O || 0:3:R! 4:2:5 6:2:3 8:3:R 12:2:5 14:2:A")
W2 = ("up", "0:2:R! 3:3:R 8:3:5 12:3:3 || 0:2:R! 3:3:5 8:2:O 10:2:7 12:3:A || 0:2:R! 3:3:R 8:3:3 12:3:5 || 0:3:R! 4:3:3 8:3:5 12:2:7 14:2:A")
SB = "0:2:R! 3:2:R 6:2:O 8:2:R 11:2:5 14:2:O || 0:2:R! 3:2:R 6:2:5 8:2:R 10:3:3 14:2:A || 0:2:R! 3:2:R 6:2:O 8:2:R 11:2:7 14:2:5 || 0:2:R! 3:2:5 6:2:O 8:2:7 10:2:5 13:3:A"
ST, ST2 = [("ac", "D..uD.uuD..uDuu." "D..uD.uuD.uuD.u.")], [("ac", "D.uuDuuuD.uuDudu" "D.uuDuuuD.uuD.uu")]
s.sec("Fitting room", "Fmaj7 | D7#9 | Gm9 | C13", drums=SOFT, fill=STOP, bass=W1, lead=[("pn", " | ".join(PA.split("|")[:4]), 0, 84, False), ("cl", "r:2 C6:1 A5:1 | r:4 | r:2 Bb5:1 A5:1 | E5:1 G5:1 A5:2", 0, 72)], vel=.84)
s.sec("Verse 1", VC, drums=D1, fill=STOP, bass=W1, lead=[("pn", PA, 0, 80, False), ("cl", CL, 0, 68, False)], vel=.9, words="""Rented me a tux for a wedding on a Saturday
Powder blue, ruffle front, somebody else's name in it
Cousin said I do, and she did, and they ran away
Sunday I still had it on, I vacuumed the whole place in it
Went to get the mail and the mailman took his hat off
Walked into the bank and the teller called me sir in it
Lady at the gas pump turned the radio and the chat off
Ate a peach over the sink and got zero on the shirt in it""")
HOOK = "It's due back Monday\nMonday by noon\nI got the dentist on Monday\nI'm going to go in the blue\nIt's due back Monday\nDon't tell me the time\nNobody looks at me crazy\nWhen I'm dressed like it's mine"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=SB, strum=ST, lead=("ld", H1), harm=("bv", 82), hold=[("sy", 3, 57, 75, 60)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1B, fill=STOP, bass=W2, lead=[("pn", PB, 0, 82, False), ("tp", CL2, 0, 74, False)], vel=.93, words="""Monday, nine a.m., I'm at the dentist in a cummerbund
He said, what's the occasion? I said, molars, number twenty-one
Nurse gave me a flower off the front desk, it was plastic
Opened wide and held it like a high note. It was fantastic
Taxman in the hallway fixed his tie and tucked his shirt in
Said, which of you is getting married? Everybody's certain
I told him, it's my taxes. He said, then I owe you money
Nobody ever said that to me. Must be the ruffles, honey""")
s.sec("Hook 2", CC, drums=D3, fill=STOP, bass=SB, strum=ST2, lead=[("tp", HN, 0, 82, False), ("ld", H2)], harm=("bv", 86), hold=[("sy", 3, 57, 77, 66)], vel=1.04, crash=True, words=HOOK)
s.sec("Read the ticket", BC, drums=SOFT, fill=STOP, bass=("up", "0:7:R 8:6:5"), comp=[("pn", "x.......x.......", 4, 53, 74, 1)], lead=[("cl", "r:4 | r:3 G5:.5 A5:.5 | r:4 | r:3 E5:.5 G5:.5 | r:4 | r:4 | r:3 Eb5:.5 C5:.5 | r:3 G5:1", 0, 62, False), ("ld", BR)], hold=[("sy", 3, 55, 74, 54)], vel=.8, words="""Fifty dollars, two-day rental
Comes with cufflinks, comes with pants
Nobody told me the walk was included
Comes with someone else's dance""")
s.sec("Flute, in socks", VC, drums=D1, fill=FILL, bass=W2, lead=[("pn", PB, 0, 66, False), ("fl", FL, 0, 94)], vel=1.0)
s.sec("Verse 3", VC, drums={"X": "....x.......x...", "K": "x.......x......."}, fill=STOP, bass=W1, lead=("pn", PA.replace("F4:.5' A4:.25' C5:.25' E5:.5' C5:.5'", "A4:.5' C5:.25' E5:.25' A5:.5' E5:.5'").replace("G4:.5' Bb4:.25' D5:.25' F5:.5' A5:.5'", "D5:.5' F5:.25' A5:.25' Bb5:.5' F5:.5'").replace("C5:.5' E5:.5' A5:.5' G5:.5'", "E5:.5' G5:.5' C6:.5' A5:.5'"), 0, 74, False), vel=.84, words="""Eleven fifty-eight, I'm at the shop and I'm still in it
The clerk is counting buttons, says, you got about a minute
There's a boy there with his mother, he's all elbows, he's all collar
Prom is Friday, she's got thirty and the thing is fifty dollars
So I took it off right there, I'm in my undershirt and socks
Put a twenty in the pocket and a peppermint in the box
He put it on. He stood up straight. His mama took a seat
I walked home in my undershirt like I owned the street""")
s.sec("Hook 3", CC, drums=D3, fill=FILL, bass=SB, strum=ST2, lead=[("tp", HN.replace("F5:.25' Ab5:.25' C6:.5'", "Ab5:.25' C6:.25' F5:.5'"), 0, 86, False), ("ld", H1.replace("F5:.5 F5:.5 Ab5:.5 C6:1 Ab5:1", "C6:.5 C6:.5 Ab5:.5 F5:1 Ab5:1"))], harm=("bv", 90), hold=[("sy", 4, 57, 79, 72)], vel=1.07, crash=True, words="""It's due back Monday
He's got it till noon
He's got a dance on a Friday
He's going to go in the blue
It's due back Monday
I'm doing just fine
Nobody looks at me crazy
I'm still dressed like it's mine""")
s.sec("Hook 4", CC, drums=D3, fill=FILL, bass=SB, strum=ST2, comp=[("pn", "x..x..x.x..x..x.", 3, 60, 79)], lead=[("fl", "r:4 | r:3 C6:.5 Eb6:.5 | r:4 | r:3 C6:.5 G5:.5 | r:4 | r:3.5 G5:.5 | r:3.5 C6:.5 | r:3 G5:.5 E5:.5", 0, 80, False), ("tp", HN.replace("Db5:.5' r:3.5", "Ab5:.5' r:3.5"), 0, 84, False), ("ld", H3)], harm=("bv", 94), hold=[("sy", 4, 57, 79, 76)], vel=1.1, crash=True, words="""He's due back Monday
And that's Monday by noon
He's got a dance on a Friday
Stand up straight in that blue
He's due back Monday
I'm doing just fine
Nobody looks at me crazy
I'm dressed like it's mine""")
s.sec("Lost ticket", "Fmaj7 | D7#9 | Gm9 | C13", drums=SOFT, bass=W1, lead=[("pn", " | ".join(PB.split("|")[4:]), 0, 72, False), ("cl", "r:1 A5:1 C6:2 | r:1 F5:1 D5:2 | r:1 Bb5:1 A5:2 | G5:1 E5:3", 0, 66)], vel=.76, words="(spoken) It comes in brown?")
s.end("Fmaj7", ("pn", "ac"), 5)
s.own_drums = True; s.drums_over = 0; s.space = .7; s.ride = {"Verse 3": -1, "Hook 4": 1}
s.feel = "hiphop"; s.tag = "singing, playful, falsetto, theatrical, funky"; s.wet = .1; s.rap = "rapping, nimble, conversational, amused"
