from band import Song, track, kit
import chop
# One butter knife does every job in the building except butter. The record is our own "Save Me the Corner Piece", an old-time band, up two steps and chopped.
D1 = {"K": "x.x....x..x....." "x......x.xx....." "x.x....x..x..x.." "x..x...x..x.....", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X.g.....X...", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.xxx.x." "x.x.x.x.x.x....."}
D2 = {**D1, "O": "......x........." "..............x." "......x........." "..........x.....", "K": "x..x...x..x....." "x.x....x..x..x.." "x..x...x..x....." "x.x....x.xx...x."}
D3 = {"K": "x.x.......x....." "x......x..x..x..", "S": "....X.......X...", "R": "x..xx..xx..xx..x" "x..xx..xx..x...."}
BR = {"R": "x...x..xx...x..x", "P": "....x.......x..."}
FILL = {"K": "x.x....x........", "S": "....X..g..X.XgXX", "3": "........x......."}
STOP = {"K": "x.x....x........", "S": "....X......."}
J1 = """B4:.5 B4:.5 D5:1 B4:.5 D5:.5 G5:1 | F#5:.5 D#5:.5 B4:1 r:2 | E5:.5 E5:.5 G#5:1 E5:.5 D5:.5 B4:1 | D5:1 G#4:1 r:2 |
 C#5:.5 C#5:.5 E5:1 C#5:.5 E5:.5 G5:1 | F#5:.5 D5:.5 A4:1 r:2 | G5:.5 F#5:.5 D5:1 E5:.5 D5:.5 B4:1 | C#5:.5 E5:.5 A4:1 D5:1 r:1"""
J2 = """D5:.5 D5:.5 G5:1 D5:.5 G5:.5 B5:1 | A5:.5 F#5:.5 D#5:1 r:2 | G#5:.5 G#5:.5 B5:1 G#5:.5 F#5:.5 E5:1 | B4:1 D5:1 r:2 |
 E5:.5 E5:.5 G5:1 E5:.5 G5:.5 A5:1 | C6:.5 A5:.5 F#5:1 r:2 | B5:.5 A5:.5 G5:1 G#5:.5 F#5:.5 E5:1 | G5:.5 E5:.5 C#5:1 F#5:1 r:1"""
SX = """r:1 D5:.5 B4:.5 E5:1 D5:.5 G4:.5 | A4:.5 B4:.5 D#5:1.5 r:1.5 | r:.5 B4:.5 D5:.5 E5:.5 G#5:1 E5:.5 D5:.5 | B4:.5 G#4:.5 E4:1 r:2 |
 r:.5 E5:.5 G5:.5 E5:.5 C#5:1 A4:.5 B4:.5 | C5:.75 A4:.25 F#4:1 r:1 A4:.5 C5:.5 | D5:.5 G5:.5 B5:1 G#5:.5 E5:.5 D5:1 | E5:.5 C#5:.5 A4:1 C5:.5 A4:.5 F#4:1"""
VB = "r:4 | r:3 E5:.5 C#5:.5 | r:4 | r:2.5 B5:.5 G#5:1 | r:4 | r:3 G5:.5 E5:.5 | r:4 | r:2 F#5:.5 A5:.5 C6:1"
VB2 = "r:2.5 D5:.5 G5:1 | r:4 | r:1 E5:.5 G5:.5 C6:1 r:1 | r:4 | r:2.5 B4:.5 D5:1 | r:4 | r:1 C5:.5 E5:.5 F#5:1 r:1 | r:4"
BA = "0:3:R! 4:2:R 7:3:O 10:3:5 14:2:3 || 0:2:R! 2:4:R 7:2:3 10:4:5 || 0:3:R! 3:3:5 7:2:O 10:3:R 14:2:A || 0:5:R! 7:2:3 10:2:5 13:3:7"
BB = "0:4:R! 4:4:3 8:4:5 12:3:O || 0:4:R! 4:4:5 8:4:7 12:4:A || 0:4:O! 4:4:5 8:4:3 12:4:R || 0:4:R! 4:3:3 7:5:5 12:4:A"
s = Song("Butter Knife, Any Purpose", 92, {
    "ld": track("The Jingle", 54, mix=0), "smp": track("Old Dance Band", 53, mix=2), "bv": track("Radio Voices", 53, pan=.3, mix=-6), "sx": track("Saxophone", 66, pan=.2, mix=-3), "vb": track("Vibraphone", 11, pan=-.4, mix=-8),
    "pn": track("Tack Piano", 1, pan=-.25, mix=-8), "bs": track("Bass", 32, mix=5), "dr": kit("Motown Revisited Kit", -1, gm=8)}, swing=.22, seed=2004, by="In the spirit of MF DOOM")
CUT = []
def sec(name, chords, cuts=None, tone="open", db=0, tune=True, **kw):
    if cuts: CUT.append((name, cuts, tone, db, tune))
    s.sec(name, chords, **kw)
# parts of the record: C D E its choruses, T the trumpet, V W the verses, R the bridge. Up two, a chorus runs G, B7, E7, E7, A7, D7, G E7, A7 D7; a verse G, G7, C, Cm6, G, E7, Am7 D7, G; the bridge C, C#dim7, G, E7, A7, A7, D7, D7
CC, VC, RC = "G | B7 | E7 | E7 | A7 | D7 | G E7 | A7 D7", "G | G7 | C | Cm6 | G/D | E7 | Am7 D7 | G D7", "C | C#dim7 | G/D | E7 | C | C#dim7 | A7 | D7"
sec("Tuning the radio", "C | C#dim7 | G/D | E7", "0:16:R0.0 | 0:16:R1.0 | 0:16:R2.0 | 0:4:R3.0 4:4:R3.0 8:4:R3.0 12:4:R3.0r", vel=.76, words="(spoken) Friends, do you own a drawer?")
sec("Verse 1", RC, "0:6:R0.0 6:4:R0.1 10:6:R0.0 | 0:8:R1.0 8:8:R1.2 | 0:3:R2.0 3:3:R2.0 6:10:R2.1 | 0:8:R3.0 8:4:R3.2 12:4:R3.0r | 0:4:R0.0 4:4:R0.0 8:8:R0.2 | 0:6:R1.0 6:6:R1.0 12:4:R1.2 | 0:8:R4.0 8:8:R5.0 | 0:4:R6.0 4:4:R6.0 8:8:R7.0",
    tone="low", db=2, drums=D1, fill=STOP, bass=BA, vel=.9, words="""One butter knife, had it most of his utter life
Popped a stuck gutter twice, never once cut a slice
Flathead for the bathroom, pry bar for the hatch
Got a moose off the hood and a window off the latch
Lost the key in March and it's been doing the lock
Been doing the toaster and the back of the clock
Landlord said, where are your tools? He said, which?
Stirred a little paint with it, scratched a little itch""")
JING = "Butter knife, butter knife, what can't it do?\nGood for your neighbour and it's good for you\nButter knife, butter knife, what's your excuse?\nSome things are tight and some things are loose"
sec("Jingle", CC, "0:6:C0.0 6:10:C0.1 | 0:8:C1.0 8:8:C1.2 | 0:3:C2.0 3:3:C2.0 6:10:C2.2 | 0:8:C3.0 8:8:C3.0r | 0:6:C4.0 6:10:C4.1 | 0:4:C5.0 4:4:C5.0 8:8:C5.2 | 0:8:C6.0 8:8:C6.2 | 0:8:C7.0 8:8:C7.2",
    tune=False, drums=D2, fill=FILL, bass=BB, comp=[("pn", "....x.......x...", 4, 57, 75)], lead=("ld", J1), harm=("bv", 82), vel=1.0, crash=True, words=JING)
sec("Verse 2", VC, "0:3:V0.0 3:3:V0.0 6:10:V0.2 | 0:6:V1.0 6:6:V1.0 12:4:V1.2 | 0:8:V2.0 8:4:V2.2 12:4:V2.2 | 0:6:V3.0 6:10:V3.1 | 0:4:V4.0 4:4:V4.0 8:8:V4.2 | 0:8:V5.0 8:8:V5.0r | 0:8:V6.0 8:4:V6.2 12:4:V6.2 | 0:8:V7.0 8:4:V7.2 12:4:V7.2",
    tone="low", db=2, tune=False, drums=D1, fill=FILL, bass=BA, lead=("vb", VB2, 0, 62, False), vel=.93, words="""Bent at the tip from a jar of old pickle
Lived in a drawer with a dime and a nickel
Came in a dozen, so one got away
Eleven say grace and the twelfth is at play
Opened up mail and a bucket of paint
Held up a shelf for a plaster-cast saint
Rang on a glass at a wedding for hush
Stood with no speech and said, eat, what's the rush?""")
sec("Saxophone", CC, "0:4:T0.0 4:4:T0.0 8:8:T0.2 | 0:16:T1.0 | 0:6:T2.0 6:10:T2.1 | 0:3:T3.0 3:3:T3.0 6:10:T3.2 | 0:8:T4.0 8:8:T4.2 | 0:6:T5.0 6:6:T5.0 12:4:T5.2 | 0:8:T6.0 8:8:T6.2 | 0:8:T7.0 8:8:T7.2",
    tone="low", db=-2, tune=False, drums=D3, fill=FILL, bass=BB, comp=[("pn", "x...x.x.x...x...", 4, 57, 77)], lead=("sx", SX, 0, 88, True), vel=.98)
sec("Household hints", "Am7 | D7 | G/D | E7", "0:8:V6.0 8:8:V6.0 | 0:8:V6.2 8:8:V6.2r | 0:16:V4.0 | 0:4:V5.0 4:4:V5.0 8:8:V5.0r", tone="low", db=2, drums=BR, vel=.72, words="(spoken) It has a handle. It also has another end")
sec("Verse 3", RC, "0:3:R0.0 3:3:R0.0 6:4:R0.0 10:6:R0.2 | 0:4:R1.0 4:4:R1.1 8:8:R1.0 | 0:8:W4.0 8:8:R2.2 | 0:6:W5.0 6:10:R3.1 | 0:8:W2.0 8:8:R0.2r | 0:3:R1.0 3:3:R1.0 6:10:R1.1 | 0:6:R5.0 6:6:R4.0 12:4:R4.2 | 0:8:R7.0 8:4:R6.0 12:4:R6.0",
    tone="low", db=2, drums=D2, fill=STOP, bass=BA, lead=("vb", VB, 0, 58, False), vel=.95, words="""Neighbour came knocking with a drill in a case
Forty-two bits and a light on its face
Battery dead, so it sat like a duck
He lent him the knife and the hinge came unstuck
Tuned up a fiddle, got a radio to speak
Levelled a table with it most of the week
Police came asking, was it him on the roof?
Held it up shining. Said, this look like proof?""")
sec("Verse 4, the drawer", VC, "0:16:W0.0 | 0:10:W1.0 10:6:W1.2 | 0:16:W2.0 | 0:8:W3.0 8:8:W3.0r | 0:16:W4.0 | 0:6:W5.0 6:10:W5.1 | 0:8:W6.0 8:8:W6.2 | 0:8:W7.0 8:8:W7.2",
    tone="low", db=3, tune=False, drums={"X": "....x.......x...", "K": "x.........x....."}, bass="0:14:R || 0:8:R 8:6:5", vel=.82, words="""Came home on Sunday, the drawer was left wide
Eleven in a row and a gap on the side
Set out a plate and some bread, nice and plain
Rain on the glass and then some more rain
Butter in a dish that belonged to his nan
Took a look at the knife, and the knife at the man
Went edge to edge like it knew what to do
Cut it on the corner. The plate was for two""")
sec("Jingle, once more", CC, "0:3:D0.0 3:3:D0.0 6:10:D0.1 | 0:6:D1.0 6:6:D1.0 12:4:D1.3 | 0:8:D2.0 8:8:D2.2 | 0:6:E3.0 6:10:E3.1 | 0:4:D4.0 4:4:D4.1 8:8:E4.2 | 0:10:E5.0 10:6:E5.1 | 0:8:D6.0 8:8:E6.2 | 0:8:E7.0 8:8:D7.2",
    db=1, tune=False, drums=D2, fill=FILL, bass=BB, comp=[("pn", "x...x.x.x.x.x...", 4, 59, 79)], lead=[("sx", "G3:2 B3:2 | D#4:3 r:1 | E4:2 D4:2 | B3:3 r:1 | C#4:2 E4:2 | F#4:3 r:1 | D4:2 E4:2 | C#4:2 C4:2", 0, 66, False), ("ld", J2)], harm=("bv", 88), vel=1.07, crash=True, words=JING)
sec("Radio off", "C | C#dim7 | G/D | G", "0:16:R0.0 | 0:16:R1.0 | 0:16:R2.0 | 0:8:V0.0", tone="low", db=2, comp=[("pn", "x.......x.......", 4, 57, 75)], vel=.7, words="(spoken) Pass the jam")
s.end("G6", ("pn",), 5)
s.record = dict(song="armstrong", up=2, parts={"C": 12, "D": 52, "E": 60, "T": 28, "V": 4, "W": 20, "R": 44}, cuts=CUT); chop.note_in(s)
s.own_drums = True; s.drums_over = 1; s.space = .5; s.ride = {"Household hints": -1, "Jingle, once more": 1}; s.feel = "hiphop"
s.tag = "singing, cheerful, old radio advert, slightly off"; s.rap = "rapping, gravelly, deadpan, conversational, unhurried"; s.wet = .05
