from band import Song, track, kit
import chop
# He sold socks off a folding table. Now he owns the building, and the table is in the lobby. The record is our own "Save Me the Window Seat", up three steps.
D1 = {"K": "x..x......x.x..." "x......x..x....." "x..x......x.x..x" "x...x..x..x.....", "S": "....X.......X..." "....X..g....X..g" "....X.......X..." "....X..g....X.X.", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.xrx." "x.x.x.x.x.x.x.x." "x.x.xxx.x.x....."}
D2 = {**D1, "L": "....X.......X...", "T": "x.x.x.x.x.x.x.x." "x.x.x.x.x.xxx.x.", "C": "x..............." "................" "................" "................", "K": "x..x...x..x.x..." "x......x..x..x.." "x..x...x..x.x..x" "x...x..x..x...x."}
D3 = {"K": "x......x........" "x..x....x.......", "S": "....X.......X..." "....X......gX...", "R": "x...x...x...x...", "O": "..x...x...x...x."}
CLAP = {"L": "....X.......X..X", "K": "x.........x....."}
FILL = {"K": "x..x....x.......", "S": "....X..XgXXgXXXX", "1": "........x......."}
STOP = {"K": "x..x......x.....", "S": "....X......."}
H1 = """Eb5:.75 Eb5:.25 G5:1 Eb5:.75 Eb5:.25 Bb4:1 | D5:1 F5:.5 D5:.5 Bb4:1 r:1 | Eb5:.5 G5:.5 G5:.5 Eb5:.5 C5:.5 Bb4:.5 G4:1 | F4:.5 Bb4:.5 D5:1 r:2 |
 F#5:.75 F#5:.25 A5:1 F#5:.75 D5:.25 A4:1 | Bb4:1 D5:.5 F5:.5 G5:1 r:1 | E5:.5 G5:.5 E5:.5 C5:.5 Bb4:.5 C5:.5 E5:1 | F5:1 C5:.5 A4:.5 F4:1 r:1"""
H2 = """G5:.75 G5:.25 Bb5:1 G5:.75 Eb5:.25 Eb5:1 | F5:1 D5:.5 F5:.5 Bb5:1 r:1 | G5:.5 Bb5:.5 G5:.5 F5:.5 Eb5:.5 F5:.5 G5:1 | F5:.5 D5:.5 Bb4:1 r:2 |
 A5:.75 A5:.25 F#5:1 A5:.75 F#5:.25 C5:1 | D5:1 G5:.5 A5:.5 Bb5:1 r:1 | G5:.5 E5:.5 G5:.5 Bb5:.5 C6:.5 Bb5:.5 G5:1 | A5:1 F5:.5 Eb5:.5 C5:1 r:1"""
H3 = """Bb4:.75 Eb5:.25 G5:1 Bb5:.75 G5:.25 Eb5:1 | F5:1 Bb5:.5 F5:.5 D5:1 r:1 | Bb5:.5 G5:.5 Eb5:.5 G5:.5 Bb5:.5 C6:.5 Bb5:1 | D5:.5 F5:.5 Bb5:1 r:2 |
 C6:.75 A5:.25 F#5:1 D5:.75 F#5:.25 A5:1 | G5:1 F5:.5 D5:.5 Bb4:1 r:1 | C5:.5 E5:.5 G5:.5 E5:.5 G5:.5 A5:.5 Bb5:1 | C6:1 A5:.5 F5:.5 Eb5:1 r:1"""
BR = "r:1 Bb5:.25' r:.25 G5:.5' r:1 Eb5:.5' G5:.5' | F5:1 D5:.5' r:2.5 | r:1 G5:.25' r:.25 Bb5:.5' r:2 | r:2.5 D5:.5' F5:.5' Bb5:.5' | A5:1 F#5:.5' r:2.5 | r:1 Bb5:.5' G5:.5' D5:1 r:1 | r:1.5 G5:.25' G5:.25' Bb5:.5' G5:.5' r:1 | A5:.5' C6:.5' Eb5:.5' F5:.5' A5:1 r:1"
HN = """G5:1 Bb5:.5 G5:.5 F5:.5 D5:.5 Bb4:1 | r:.5 F5:.5 A5:1 F5:.5 D5:.5 A4:1 | Bb4:.5 Eb5:.5 G5:.5 Bb5:1 G5:.5 Eb5:1 | D5:.5 F5:.5 Bb5:2 r:1 | D6:1 Bb5:.5 G5:.5 D5:.5 F5:.5 G5:1 | E5:1 G5:.5 Bb5:.5 C6:1.5 r:.5 | Gb5:1 Bb5:.5 C6:.5 Eb5:.5 Gb5:.5 Bb5:1 | A5:.5 C6:.5 Eb5:1 F5:1 r:1"""
TB = "G3:3 r:1 | F3:2 A3:1 r:1 | G3:2 Bb3:2 | D4:3 r:1 | Bb3:2 D4:2 | C4:3 r:1 | Bb3:2 Gb3:2 | A3:2 C4:2"
BA = "0:3:R! 3:3:R 7:3:5 10:3:O 14:2:7 || 0:5:R! 6:2:3 8:2:5 10:4:R 14:2:A || 0:3:R! 3:3:5 8:2:6 10:3:5 13:3:3 || 0:4:R! 6:2:R 7:1:5 10:3:O 14:2:A"
BB = "0:3:R! 3:1:R 4:3:3 8:3:5 11:3:6 14:2:A || 0:4:R! 4:2:5 7:3:O 10:3:6 13:3:5 || 0:3:R! 3:3:R 8:4:3 12:4:5 || 0:4:R! 5:2:5 8:2:3 10:3:R 14:2:A"
s = Song("The Folding Table", 90, {
    "ld": track("The Hook", 54, mix=0), "smp": track("Old Soul Record", 53, mix=2), "br": track("Horns", 61, pan=.2, mix=-3), "tb": track("Trombones", 57, pan=-.25, mix=-7), "ch": track("Crowd", 52, mix=-8),
    "pn": track("Grand Piano", 0, pan=-.3, mix=-6), "or": track("Organ", 16, pan=.35, mix=-10), "bs": track("Bass", 33, mix=3), "dr": kit("Retro Rock Kit", -3, gm=8)}, swing=.12, seed=444, by="In the spirit of JAY-Z")
CUT = []
def sec(name, chords, cuts=None, tone="open", db=0, tune=True, **kw):
    if cuts: CUT.append((name, cuts, tone, db, tune))
    s.sec(name, chords, **kw)
# parts of the record: C D E its choruses, R the bridge. Up three, the bridge runs Gm, Dm7, Eb, Bb, Gm, C7, Ebm6, F7 and a chorus Eb, Bb, Eb, Bb, D7, Gm, C7, F7
VC, CC = "Gm7 | Dm7 | Eb | Bb | Gm7 | C7 | Ebm6 | F7", "Eb | Bb | Eb | Bb | D7 | Gm | C7 | F7"
sec("The record", "Gm7 | Dm7 | Eb | Bb", "0:16:R0.0 | 0:16:R1.0 | 0:8:R2.0 8:8:R2.2 | 0:4:R3.0 4:4:R3.0 8:2:R3.0 10:2:R3.0 12:2:R3.0 14:2:R3.0", tone="low", db=2, vel=.74, words="(spoken) How much for the table?")
sec("Verse 1", VC, "0:3:R0.0 3:3:R0.0 6:10:R0.1 | 0:6:R1.0 6:6:R1.0 12:4:R1.3 | 0:8:R2.0 8:4:R2.2 12:4:R2.2 | 0:4:R3.0 6:4:R3.1 12:4:R3.0r | 0:3:R4.0 3:3:R4.0 6:10:R4.2 | 0:8:R5.0 8:8:R5.2 | 0:10:R6.0 10:6:R6.0 | 0:2:R7.0 2:2:R7.0 4:4:R7.1 8:8:R7.2r",
    tune=False, drums=D1, fill=FILL, bass=BA, vel=.92, words="""Folding table, two bucks at a yard sale
One leg bent so I shimmed it with some junk mail
Corner of Fulton, set up by eight
Socks by the dozen, got them right off the freight
Three pair for five and I'll tell you what's free
Talk for the grown folks, candy on me
Cop said, move it. So I moved it one block
Same socks, new corner, I was open round the clock""")
HOOK = "Set it up, set it up, one more time\nThree good legs and a spot in the line\nSet it up, set it up, rain or shine\nNothing on it's fancy, but the table is mine"
sec("Hook 1", CC, "0:6:C0.0 6:4:C0.1 10:6:C0.2 | 0:8:C1.0 8:4:C1.2 12:4:C1.2 | 0:3:C2.0 3:3:C2.0 6:10:C2.1 | 0:10:C3.0 10:2:C3.2 12:4:C3.2 | 0:6:C4.0 6:10:C4.1 | 0:4:C5.0 4:4:C5.0 8:8:C5.2 | 0:8:C6.0 8:4:C6.2 12:4:C6.2 | 0:10:C7.0 10:6:C7.0r",
    tune=False, drums=D2, fill=STOP, bass=BB, comp=[("pn", "x..x..x...x.x...", 3, 60, 77, 1)], lead=[("br", BR, -12, 80, False), ("ld", H1)], vel=1.0, crash=True, words=HOOK)
sec("Verse 2", VC, "0:4:R0.2 4:4:R0.0 8:8:R4.0 | 0:3:R1.2 3:3:R1.2 8:8:R1.0 | 0:6:R2.0 6:6:R2.1 12:4:R2.0r | 0:8:R3.0 8:8:R3.0 | 0:8:R4.0 8:2:R4.2 10:2:R4.2 12:4:R4.2 | 0:3:R5.0 3:3:R5.0 6:10:R5.1 | 0:6:R6.0 6:10:R6.2 | 0:8:R7.0 8:8:R7.2",
    tone="low", db=2, drums={**D1, "T": "..x...x...x...x."}, fill=FILL, bass=BA, comp=[("pn", "x.......x.x....." "......x...x.....", 3, 55, 74)], lead=("tb", TB, 0, 66, False), vel=.95, words="""Now it's a room with a view of the bridge
Table's as long as a truck, with a fridge
Nine men in ties and they slide me a sheet
I'm looking at the legs and I'm watching their feet
They said, what's your number? I said, give it a rest
First one to talk is the second one best
They went up twice while I stirred me some tea
Learned that from Dot, who bought socks off of me""")
sec("Hook 2", CC, "0:3:D0.0 3:3:D0.0 6:10:D0.1 | 0:6:D1.0 6:6:D1.0 12:4:D1.3 | 0:8:D2.0 8:8:D2.2 | 0:6:D3.0 6:6:D3.1 12:4:D3.0r | 0:4:D4.0 4:4:D4.1 8:8:D4.2 | 0:10:D5.0 10:6:D5.1 | 0:8:D6.0 8:3:D6.2 11:3:D6.2 14:2:D6.2 | 0:16:D7.0",
    tune=False, drums=D2, fill=FILL, bass=BB, comp=[("pn", "x..x..x..x..x.x.", 3, 60, 79, 1)], hold=[("or", 3, 57, 74, 62)], lead=[("br", BR.replace("Bb5:.25' r:.25 G5:.5'", "G5:.25' r:.25 Bb5:.5'"), 0, 84, False), ("ld", H2)], harm=("ch", 76), vel=1.04, crash=True, words=HOOK)
sec("Horns", VC, "0:16:R0.0 | 0:8:R1.0 8:8:R1.2r | 0:16:R2.0 | 0:8:R3.0 8:8:R3.2 | 0:16:R4.0 | 0:8:R5.0 8:4:R5.0 12:4:R5.0 | 0:16:R6.0 | 0:4:R7.0 4:4:R7.0 8:4:R7.0 12:4:R7.0", db=-3, tune=False,
    drums=D3, fill=FILL, bass="0:4:R! 4:4:3 8:4:5 12:4:A || 0:6:R! 6:2:O 8:4:5 12:4:3", hold=[("or", 3, 57, 74, 66)], lead=[("tb", TB.replace("G3:3 r:1", "D4:2 Bb3:2").replace("C4:3 r:1", "E4:2 C4:2"), 0, 76, False), ("br", HN, 0, 92, True)], vel=1.02, crash=True)
sec("Everybody clap", "Gm7 | Gm7 | Ebm6 | F7", "0:8:R0.0 8:8:R0.0r | 0:8:R4.0 8:8:R4.2 | 0:16:R6.0 | 0:8:R7.0", tone="low", db=3, drums=CLAP, vel=.74, words="(spoken) Watch the leg. Watch the leg")
sec("Verse 3", VC, "0:6:R0.0 6:10:R0.2 | 0:4:R1.0 4:4:R1.0 8:8:R1.1 | 0:3:R2.0 3:3:R2.0 6:4:R2.1 10:6:R2.2 | 0:8:R3.0 8:4:R3.2 12:4:R3.2r | 0:4:R4.0 4:4:R4.1 8:8:R4.0 | 0:6:R5.0 6:6:R5.2 12:4:R5.0 | 0:8:R6.0 8:8:R6.0r | 0:6:R7.0 6:2:R7.0 8:8:R7.2",
    tone="low", db=2, tune=False, drums={k: D1[k] for k in "KS"}, fill=STOP, bass=BA, comp=[("pn", "x...............", 4, 53, 72, 1)], vel=.88, words="""They wanted some art for the lobby downstairs
I sent for the table. Got a couple of stares
Put it by the marble with a light shining down
Little brass plate, and it's crooked, and it's brown
Monday my niece had a jug and a sign
Lemonade, a dollar. There was nineteen in line
I said, that's an exhibit. She said, it's a shelf
Dollar please, mister, and pour it yourself""")
HOOK3 = "Set it up, set it up, one more time\nThree good legs and a girl with a sign\nSet it up, set it up, rain or shine\nI'm standing with my dollar at the end of the line"
sec("Hook 3", CC + " | " + CC, "0:3:E0.0 3:3:E0.0 6:4:E0.1 10:6:E8.2 | 0:8:E1.0 8:4:E9.2 12:4:E9.2 | 0:6:E2.0 6:10:E10.1 | 0:10:E3.0 10:2:E11.2 12:4:E11.2 | 0:6:E4.0 6:10:E12.1 | 0:4:E5.0 4:4:E5.0 8:8:E13.2 | 0:8:E6.0 8:8:E14.2 | 0:10:E7.0 10:6:E15.0 | "
    "0:8:E8.0 8:8:E8.2 | 0:3:E9.0 3:3:E9.0 6:10:E9.2 | 0:4:E10.0 4:4:E10.0 8:8:E10.2 | 0:6:E11.0 6:10:E11.1 | 0:16:E12.0 | 0:6:E13.0 6:6:E13.0 12:4:E13.2 | 0:8:E14.0 8:8:E14.0 | 0:16:E15.0",
    tune=False, drums=D2, fill=FILL, bass=BB, comp=[("pn", "x..x..x...x.x.x.", 3, 62, 81, 1)], hold=[("or", 3, 57, 76, 72)], lead=[("br", BR + " | " + BR.replace("Bb5:.25' r:.25 G5:.5' r:1 Eb5:.5' G5:.5'", "Eb5:.25' r:.25 G5:.5' r:1 Bb5:.5' C6:.5'"), 0, 88, False), ("ld", H3 + " | " + H2)], harm=("ch", 84), vel=1.09, crash=True, words=HOOK3)
sec("Closing up", "Gm7 | Dm7 | Eb | Bb", "0:3:R0.0 3:3:R0.0 6:10:R0.1 | 0:16:R1.0 | 0:16:R2.0 | 0:12:R3.0", tone="low", db=3, bass="0:14:R", vel=.7, words="(spoken) Keep the change")
s.end("Bb", ("pn",), 5)
s.record = dict(song="otis", up=3, parts={"C": 20, "D": 36, "E": 52, "R": 44}, cuts=CUT); chop.note_in(s)
s.own_drums = True; s.drums_over = 1; s.space = .8; s.ride = {"Everybody clap": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing, confident, easy, big and warm"; s.rap = "rapping, confident, conversational, unhurried, smiling"; s.wet = .07
