from band import Song, track, kit
import chop
# The stove clock runs four minutes fast and nobody is allowed to fix it. The record is our own "Sunday Shoes on Monday", up three steps and cut up.
# The drums are meant to be off: hats on the grid, snare a hair early, kick a hair late.
D1 = {"K": "x.....xx..x....." "x..x......x..x.." "x.....xx..x....." "x..x...x....x...", "S": "....X.......X..." "....X.......X..." "....X.......X..g" "....X.......X...", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.x.x." "x.x.x.x.x.x.xxx." "x.x.x.x.x.x....."}
D2 = {"K": "x..x.......x.x.." "x.x....x..x....." "x..x.......x.x.." "x.x..x....x...x.", "S": "....X..g....X..." "....X.......X.g." "....X..g....X..." "....X.......X..X", "H": "x.x.x.x.x.x.x.x.", "L": "....x.......x...", "s": "..x...x...x...x."}
D3 = {"K": "x......xx.......", "S": "....X.......X...", "R": "x.x.x.x.x.x.x.x.", "O": "......x......." "..", "T": "..x...x...x...x."}
KS, HS = {k: D1[k] for k in "KS"}, {"H": "x.x.x.x.x.x.x.x.", "L": "....x.......x..."}
FILL = {"K": "x.....xx........", "S": "....X..g..X..XgX", "H": "x.x.x.x."}
STOP = {"K": "x.....x.........", "S": "....X......."}
H1 = """C5:.5 C5:.5 Eb5:.5 C5:1.5 r:1 | B4:.5 D5:.5 F5:.5 D5:1.5 r:1 | r:.5 C5:.25 D5:.25 Eb5:.5 D5:.5 C5:.5 Bb4:.5 G4:1 | A4:1.5 C5:.5 F4:1 r:1 |
 C5:.5 Eb5:.25 C5:.25 Ab4:1 r:.5 C5:.25 Eb5:.25 F5:1 | D5:1 Bb4:.5 Ab4:.5 F4:1 r:1 | r:.5 G4:.25 Bb4:.25 D5:.5 Eb5:.5 D5:.5 Bb4:.5 G4:1 | Bb4:.5 C5:1.5 r:2"""
H2 = """Eb5:.5 Eb5:.5 G5:.5 Eb5:1.5 r:1 | D5:.5 F5:.5 G5:.5 F5:1.5 r:1 | r:.5 Eb5:.25 F5:.25 G5:.5 F5:.5 Eb5:.5 D5:.5 C5:1 | F5:1.5 Eb5:.5 A4:1 r:1 |
 Ab5:.5 G5:.25 F5:.25 C5:1 r:.5 F5:.25 G5:.25 Ab5:1 | F5:1 D5:.5 F5:.5 G5:1 r:1 | r:.5 Bb4:.25 D5:.25 F5:.5 G5:.5 Bb5:.5 G5:.5 F5:1 | E5:.5 G5:1.5 r:2"""
H3 = """G5:.5 G5:.5 Eb5:.5 C5:1.5 r:1 | G5:.5 F5:.5 D5:.5 B4:1.5 r:1 | r:.5 G5:.25 F5:.25 Eb5:.5 C5:.5 D5:.5 Eb5:.5 G5:1 | C5:1.5 Eb5:.5 F5:1 r:1 |
 F5:.5 Eb5:.25 C5:.25 Eb5:1 r:.5 Ab4:.25 C5:.25 Eb5:1 | F5:1 Ab5:.5 F5:.5 D5:1 r:1 | r:.5 Eb5:.25 F5:.25 G5:.5 F5:.5 D5:.5 Bb4:.5 Eb5:1 | Db5:.5 C5:1.5 r:2"""
M1 = "r:2 Eb5:.5 C5:.5 r:1 | r:4 | r:1.5 G5:.5 F5:.5 D5:.5 r:1 | r:3 A4:.5 C5:.5 | r:4 | r:2.5 Bb4:.5 D5:1 | r:1 Eb5:.5 D5:.5 Bb4:1 r:1 | r:4"
M2 = "F5:1.5 Eb5:.5 C5:1 r:1 | r:.5 Ab4:.5 C5:.5 Eb5:.5 F5:2 | Ab5:1 F5:.5 Eb5:.5 C5:1 r:1 | D5:1.5 F5:.5 Bb4:1 r:1 | r:1 C5:.5 Eb5:.5 Ab5:1 G5:1 | F5:.5 Eb5:.5 C5:1 r:2 | Eb5:.5 F5:.5 Ab5:.5 F5:.5 C5:2 | r:1 Ab5:1 F5:.5 D5:.5 Bb4:1"
BA = "0:3:R! 6:1:R 7:3:O 11:2:7 14:2:5 || 0:3:R! 3:3:5 8:2:R 10:3:O 14:2:A || 0:4:R! 7:2:5 10:4:R || 0:2:R! 3:3:3 7:3:5 12:2:7 14:2:A"
BB = "0:3:R! 3:4:R 11:2:5 13:2:O || 0:2:R! 2:4:7 7:2:R 10:4:5 || 0:3:R! 3:2:3 8:2:5 11:2:O 13:3:A || 0:5:R! 5:3:O 10:2:R 14:2:A"
s = Song("Four Minutes Fast", 88, {
    "ld": track("The Hook", 54, mix=0), "smp": track("Old Soul Record", 53, mix=2), "bv": track("Voices", 53, pan=.35, mix=-8), "mg": track("Little Synth", 81, pan=.2, mix=-11), "ep": track("Electric Piano", 4, pan=-.35, mix=-7),
    "vb": track("Vibraphone", 11, pan=.5, mix=-10), "bs": track("Round Bass", 33, mix=4), "dr": kit("Neo Soul Kit", -1, gm=8)}, swing=.2, seed=313, by="In the spirit of J Dilla")
CUT = []
def sec(name, chords, cuts=None, tone="open", db=0, tune=True, **kw):
    if cuts: CUT.append((name, cuts, tone, db, tune))
    s.sec(name, chords, **kw)
# parts of the record: A, B, C its choruses, K the breakdown, S the saxophone. Up three, a chorus runs Ab, G7, Cm, F, Fm, Bb, Eb, C7
CC = "Abmaj9 | G7#9 | Cm9 | F9 | Fm9 | Bb13 | Ebmaj9 | C7b9"
VC = "Cm9 | Abmaj9 | Cm9 | F9 | Fm9 | Fm9 | Ebmaj9 | G7#9"
sec("The record", "Dbmaj9 | Cm7 | Bbm9 | Eb13", "0:16:K0.0 | 0:16:K1.0 | 0:16:K2.0 | 0:6:K3.0 6:2:K3.0 8:2:K3.0 10:2:K3.0 12:4:K3.0r", vel=.7)
sec("Loop one", "Abmaj9 | Cm9 | Fm9 | Bb13", "0:3:A0.0 3:3:A0.0 6:6:A0.2 12:4:A0.0r | 0:4:A2.0 6:6:A2.1 12:4:A2.0 | 0:3:A4.0 3:5:A4.1 8:8:A4.2 | 0:6:A5.0 6:4:A5.2 10:2:A5.0 12:4:A5.3", drums=D1, bass=BA, vel=.92, crash=True)
sec("Verse 1", VC, "0:6:B2.0 8:4:B2.2 12:4:B2.2 | 0:3:B0.0 3:3:B0.0 8:8:B0.2 | 0:4:A2.2 4:4:A2.0 10:6:B2.0 | 0:8:B3.0 8:4:B3.2 12:4:B3.2r | 0:3:B4.0 3:3:B4.0 6:10:B4.2 | 0:6:A4.0 8:8:B4.1 | 0:6:B6.0 6:6:B6.1 12:4:B6.0 | 0:4:B1.0 4:4:B1.0 8:8:B1.2r",
    tone="low", db=2, tune=False, drums=KS, bass=BA, lead=("mg", M1, 0, 64, False), vel=.86, words="""Clock on the stove said a quarter past eight
World outside said you ain't even late
Mama set it fast so we'd run for the bus
Knew it and forgot it every day, all of us
Toast in my teeth and one shoe on my feet
Out on the corner in the snow and the sleet
Nobody there yet, just me and the pole
Tapped it with a pencil till it took on a roll""")
HOOK = "Four minutes fast, four minutes fast\nThat's how she made a morning last\nDon't you touch it, leave it alone\nFour more minutes and we all still home"
sec("Hook 1", CC, "0:6:A0.0 6:4:A0.1 10:6:A0.2 | 0:8:A1.0 8:8:A1.2 | 0:3:A2.0 3:3:A2.0 6:10:A2.1 | 0:10:A3.0 10:2:A3.2 12:4:A3.2 | 0:6:A4.0 6:10:A4.1 | 0:4:A5.0 4:4:A5.0 8:8:A5.2 | 0:8:A6.0 8:4:A6.2 12:4:A6.2 | 0:10:A7.0 10:6:A7.0r",
    tune=False, drums=D2, fill=STOP, bass=BB, lead=("ld", H1), harm=("bv", 74), vel=1.0, crash=True, words=HOOK)
sec("Loop two", "Fm7 | Fm7 | Fm7 | Bb9 | Fm7 | Fm7 | Fm7 | Bb9", "0:2:S0.0 2:2:S0.0 4:4:S0.2 8:8:S1.0 | 0:3:S1.0 3:3:S1.0 6:10:S2.0 | 0:2:S0.0 2:2:S0.0 4:4:S2.1 8:8:S0.0r | 0:6:S3.0 6:6:S3.0 12:4:S3.2 | 0:4:S4.0 4:2:S4.0 6:10:S5.1 | 0:6:S6.0 8:2:S6.0 10:6:S6.2 | 0:2:S4.0 2:2:S4.0 4:4:S4.0 8:8:S7.0 | 0:4:S3.0 4:4:S3.1 8:8:S3.0r",
    db=1, drums=D3, fill=FILL, bass="0:2:R! 3:2:O 7:2:R 9:1:7 10:3:5 14:2:R || 0:4:R! 6:2:5 8:4:O 13:2:7", lead=("mg", M2, 0, 74, True), vel=.98)
sec("Verse 2", VC, "0:3:C2.0 3:3:C2.0 6:10:C2.2 | 0:8:C0.0 8:2:C0.2 10:2:C0.2 12:4:C0.2 | 0:6:C10.0 6:6:C10.0 12:4:C10.2 | 0:4:C3.0 4:4:C3.0 8:8:C3.2 | 0:6:C4.0 6:4:C4.1 10:6:C4.0r | 0:3:C12.0 3:3:C12.0 6:10:C12.1 | 0:8:C6.0 8:8:C6.2 | 0:4:C1.0 4:2:C1.0 6:2:C1.0 8:8:C9.0",
    tone="low", db=2, tune=False, drums=D1, fill=FILL, bass=BA, comp=[("ep", "..x.......x....." "......x.....x...", 3, 60, 77)], vel=.92, words="""Power went out in the big July storm
Everything blinking and the milk getting warm
Twelve, twelve, twelve on the stove and the wall
Daddy said, I'll set it. She said, not at all
Looked at her watch and she counted by hand
Put in four extra, he don't understand
Laughed in his eggs and he turned the page
Said, that's how your mother's gonna beat old age""")
sec("Hook 2", CC, "0:3:B0.0 3:3:B0.0 6:10:B0.1 | 0:6:B1.0 6:6:B1.0 12:4:B1.3 | 0:8:B2.0 8:8:B2.2 | 0:6:B3.0 6:6:B3.1 12:4:B3.0r | 0:4:B4.0 4:4:B4.1 8:8:B4.2 | 0:10:B5.0 10:6:B5.1 | 0:8:B6.0 8:3:B6.2 11:3:B6.2 14:2:B6.2 | 0:16:B7.0",
    tune=False, drums=D2, fill=FILL, bass=BB, comp=[("ep", "x.....x...x.....", 4, 58, 77)], lead=[("vb", M1, 12, 60, False), ("ld", H2)], harm=("bv", 80), vel=1.04, crash=True, words=HOOK)
sec("No drums", "Dbmaj9 | Cm7 | Gm7b5 | C7b9", "0:8:K4.0 8:8:K4.2 | 0:12:K5.0 12:4:K5.3 | 0:8:K6.0 8:8:K6.0r | 0:4:K7.0 4:4:K7.0 8:2:K7.0 10:2:K7.0 12:2:K7.0", tone="low", db=2, vel=.7, words="(spoken) What time you got? I got eleven-oh-three")
sec("Verse 3", VC, "0:10:A2.0 10:6:A2.2 | 0:10:A0.0 10:6:A0.3 | 0:6:C10.0 6:10:C10.1 | 0:8:C11.0 8:8:C11.0r | 0:16:C12.0 | 0:3:C12.2 3:3:C12.2 6:10:C12.0 | 0:8:C14.0 8:8:C14.2 | 0:6:C9.0 6:10:C9.1",
    tune=False, drums={**HS, "K": "x.....x........."}, bass="0:10:R 10:4:5 || 0:14:R", vel=.84, words="""House got sold and we boxed it all out
Three grown kids and not one of us loud
Man on the porch and he's wanting the key
Clock on the stove says eleven-oh-three
Brother said, come on, he's been out there since ten
I said, it's fast. So he sat down again
Nobody talking, three on the floor
We had four minutes and we took all four""")
sec("Hook 3", CC, "0:3:C0.0 3:3:C0.0 6:4:C0.1 10:6:C8.2 | 0:8:C1.0 8:4:C9.2 12:4:C9.2 | 0:6:C2.0 6:10:C10.1 | 0:10:C3.0 10:2:C11.2 12:2:C11.2 14:2:C11.2 | 0:6:C4.0 6:10:C12.1 | 0:4:C5.0 4:4:C5.0 8:8:C13.2 | 0:8:C6.0 8:8:C14.2 | 0:10:C7.0 10:6:C15.0",
    tune=False, db=1, drums=D2, fill=FILL, bass=BB, comp=[("ep", "x..x......x..x..", 4, 58, 79)], lead=("ld", H3), harm=("bv", 86), vel=1.07, crash=True, words=HOOK)
sec("Tape runs out", "Abmaj9 | Cm9 | Abmaj9 | Cm9", "0:3:A0.0 3:3:A0.0 6:6:A0.2 12:4:A0.0r | 0:4:A2.0 6:6:A2.1 12:4:A2.0 | 0:6:A0.0 6:10:A0.1 | 0:12:A2.0", tone="low", db=2, drums=KS, bass="0:14:R", vel=.72)
s.end("Ebmaj9", ("ep",), 5)
s.ev = [(k, max(0, t + (-.045 if p in (38, 39) and v > 45 else .03 if p == 36 and t % 1 > .1 else 0)), d, p, v) if k == "dr" else (k, t, d, p, v) for k, t, d, p, v in s.ev]
s.record = dict(song="stevie", up=3, parts={"A": 12, "B": 28, "C": 52, "K": 36, "S": 44}, cuts=CUT); chop.note_in(s)
s.own_drums = True; s.drums_over = 1; s.space = .5; s.ride = {"No drums": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing softly, warm, a little behind the beat"; s.rap = "rapping, relaxed, plain, neighbourly"; s.wet = .08
