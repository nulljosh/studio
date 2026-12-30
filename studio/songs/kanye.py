from band import Song, track, kit
import chop
# The sample is our own soul record, "Somebody Call My Mother", pitched up three steps and cut to pieces. It argues with the man rapping over it, and wins.
B = {"K": "x......x..x....." "x..x......x....." "x......x..x....x" "x..x....x.......", "S": "....X.......X..." "....X..g....X..." "....X.......X..." "....X.......X..g",
     "L": "....x.......x...", "H": "x.x.x.x.x.x.x.x." "x.x.x.xxx.x.x..." "x.x.x.x.x.x.x.x." "x.xxx.x.x.x....."}
BARE = {k: B[k] for k in "KS"}
B2 = {**B, "T": "..x...x...x...x." "..x...x...x..xx.", "O": "................" "..............x."}
FILL = {"K": "x......x........", "S": "....X.......XqXX", "3": "........x.x....."}
STOP = {"K": "x......x..x.....", "S": "....X......."}
CLAP = {"L": "....X.......X...", "T": "..x...x...x...x."}
HALFTIME = {"K": "x.....x........." "x..x......x.....", "S": "........X......." "........X.....g.", "H": "x.xxx.x.x.x.xrx." "x.x.x.xxx.x.x.x."}
SWITCH = {"K": "x..x..x...x..x.." "x..x..x...x....." "x..x..x...x..x.." "x.x...x.x.......", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X.......XXXX", "T": "..x...x...x...x.", "O": "..............x."}
HK = """G4:.5 G4:.5 G4:.5 Bb4:.5 r:.5 F4:.5 G4:.5 F4:.5 | F4:.5 D4:1 r:2.5 | C5:.5 C5:.5 Bb4:.5 G4:.5 r:.5 Eb5:.5 D5:.5 C5:.5 | A4:.5 C5:1 r:2.5 |
 G4:.5 G4:.5 G4:.5 Bb4:.5 r:.5 D5:.5 C5:.5 Bb4:.5 | A4:1.5 r:.5 Bb4:.5 D5:.5 r:1 | C5:.5 Eb5:.5 G5:.5 Eb5:.5 r:.5 D5:.5 C5:.5 A4:.5 | Bb4:1.5 r:2.5"""
HK2 = """G4:.5 G4:.5 G4:.5 Bb4:.5 r:.5 Eb5:.5 D5:.5 Bb4:.5 | D5:.5 A4:1 r:2.5 | C5:.5 C5:.5 Eb5:.5 C5:.5 r:.5 G5:.5 Eb5:.5 C5:.5 | A4:.5 F5:1 r:2.5 |
 G5:.5 Bb4:.5 Eb5:.5 D5:.5 r:.5 F5:.5 D5:.5 Bb4:.5 | A4:.5 F4:1 r:.5 D5:.5 F5:.5 r:1 | G5:.5 G5:.5 Eb5:.5 C5:.5 r:.5 Eb5:.5 F5:.5 A5:.5 | Bb5:2 r:2"""
STAB = "r:4 | G5:.25' r:.25 G5:.25' r:1.25 D5:.5' Bb4:.5' r:1"
BV = "0:5:R 7:2:R 10:3:5 14:2:A || 0:6:R 8:3:R 11:2:O 13:3:A"
BW = "0:4:R 4:4:5 8:4:7 12:3:A || 0:4:R 4:4:3 8:4:5 12:3:A"
LONG = "0:10:R 12:3:A || 0:7:R 8:6:5"
GOS, SOFT = [("pn", "x..x..x...x.x...", 3, 60, 77, 1)], [("pn", "x.......x.......", 3, 58, 75, 1)]
s = Song("Good Shoes for Church", 88, {
    "ld": track("The Hook", 54, mix=0), "smp": track("Old Soul Record", 53, mix=2), "ch": track("Choir", 52, mix=-6), "pn": track("Church Piano", 0, pan=-.3, mix=-4), "or": track("Church Organ", 18, pan=.3, mix=-10),
    "br": track("Horns", 61, pan=.15, mix=-6), "st": track("Strings", 48, pan=-.15, mix=-8), "fz": track("Broken Lead", 30, pan=.1, mix=-6), "bs": track("Bass", 33, mix=2), "dr": kit("Motown Revisited Kit", -9, gm=8)}, swing=.18, seed=84, by="In the spirit of Kanye West")
HOOK = "Good shoes, good shoes, walk me on home\nShine them on Saturday, Sunday we go\nGood shoes, good shoes, never alone\nMama was right about dressing for church"
HOOK2 = "Good shoes, good shoes, walk me on home\nMud on the leather, I let it show\nNobody's looking, nobody knows\nI took them off at the door, I'm home"
# parts of the record: A, B, C are its three choruses, V its second verse, F the flute. Up three steps, a chorus runs Eb, D minor, C minor, F and a verse Bb, G minor, C minor, F.
CUT = []
def sec(name, chords, cuts=None, tone="open", db=0, tune=True, **kw):
    if cuts: CUT.append((name, cuts, tone, db, tune))
    s.sec(name, chords, **kw)
CC = "Ebmaj9 | Dm7 | Cm9 | F9 | Ebmaj9 | Dm7 | Cm9 F7sus4 | Bbmaj7"
sec("The record", "Ebmaj9 | Dm7 | Cm9 | F9", "0:16:A0.0 | 0:16:A1.0 | 0:16:A2.0 | 0:8:A3.0 8:2:A3.0 10:2:A3.0 12:1:A3.0 13:1:A3.0 14:1:A3.0 15:1:A3.0", vel=.7)
sec("The chop", "Cm9 | Gm9 | Ebmaj9 | F9", "0:3:A2.0 3:3:A2.0 6:6:A2.1 12:4:A2.3 | 0:6:V1.0 6:4:V1.2 10:6:V5.1 | 0:3:B0.0 3:3:B0.0 6:4:B0.1 10:6:B4.2 | 0:6:B3.0 6:2:B3.0 8:8:B3.2r", drums=CLAP, vel=.85)
sec("Verse 1", "Cm9 | Gm9 | Cm9 | F13", "0:6:V2.0 6:6:V2.2 12:4:V6.0 | 0:6:V1.0 6:4:V5.2 10:6:V5.0 | 0:4:V6.0 4:4:V6.0 8:8:V10.2 | 0:6:V3.0 6:6:V7.2 12:2:V7.2 14:2:V7.2", tone="low", db=1, drums=BARE, bass=BV, vel=.88, words="""Grandmama had two pair of shoes to her name
One pair for working and one for the Lord when He came
The work pair had holes you could post letters through
But Sunday, that woman walked in like the pews were brand new""")
sec("Verse 1, piano", "Bbmaj7 | Gm9 | Ebmaj9 | Dm7", "0:10:V8.0 10:6:V12.2 | 0:3:V9.0 3:3:V9.0 6:10:V9.1 | 0:6:B0.0 6:6:B0.1 12:4:B4.3 | 0:8:B1.0 8:4:B5.0 12:4:B5.0r", tune=False, db=-1, drums=B, fill=STOP, bass=BW, comp=GOS, vel=.95, words="""She said, baby, dress like you got somewhere to be
So I wore a tie to the bus stop at quarter to three
Practised my speech in a drive-through in the rain
I'd like to thank God, and can I get fries with the same""")
sec("Hook 1", CC, "0:6:C0.0 6:4:C0.1 10:6:C0.2 | 0:8:C1.0 8:4:C1.2 12:4:C1.2 | 0:3:C2.0 3:3:C2.0 6:10:C2.1 | 0:10:C3.0 10:2:C3.2 12:2:C3.2 14:2:C3.2 | 0:6:C4.0 6:10:C4.1 | 0:4:C5.0 4:4:C5.0 8:8:C5.2 | 0:8:C6.0 8:4:C6.2 12:4:C6.2 | 0:10:C7.0 10:6:C7.0r",
    tune=False, drums=B2, fill=FILL, bass=BV, comp=GOS, hold=[("or", 3, 55, 72, 60)], lead=("ld", HK), vel=1.0, crash=True, words=HOOK)
sec("Verse 2", "Gm9 | F13 | Gm9 | F13", "0:4:V13.0 6:4:V13.1 12:4:V13.0r | 0:6:V11.0 8:2:V11.2 10:2:V11.2 12:2:V11.2 | 0:3:V5.0 3:3:V5.0 8:8:V5.2 | 0:4:V15.0 4:2:V15.1 6:2:V15.1 8:8:V15.0r", tone="low", db=2, drums=HALFTIME, bass=LONG, lead=[("br", STAB + " | " + STAB, 0, 84, False)], vel=.92, words="""Now I got a room for the shoes and the room's got a key
And not one pair in it that she would have picked out for me
They light up, they glow, there's a couple that charge
I got feet like a king and a heart like a parking garage""")
sec("Verse 2, the truth", "Ebmaj9 | Cm7 | Abmaj7 | Bb7sus4", comp=SOFT, hold=[("st", 3, 58, 76, 64)], bass="0:14:R", vel=.8, words="""I wore my best pair to the church where she'd been
And I walked nice and slow so they'd all see me in
Preacher said, bow. I looked down at the floor
And I saw them, and saw what I bought them all for""")
sec("Just the choir", "Abmaj7 | Bb | Cm7 | Ebmaj7 | Ebmaj9 | Dm7 | Cm9 | F9", hold=[("ch", 4, 55, 77, 92), ("or", 3, 48, 67, 60)], lead=("ld", "C5:.5 C5:.5 Eb5:.5 C5:1.5 r:1 | D5:.5 D5:.5 F5:.5 D5:1.5 r:1 | G5:.5 G5:.5 Eb5:.5 D5:.5 C5:1 r:1 | Bb4:.5 Eb5:.5 F5:.5 Eb5:1.5 r:1 | Eb5:.5 Eb5:.5 G5:.5 F5:1.5 r:1 | F5:.5 F5:.5 D5:.5 F5:1.5 r:1 | D5:.5 D5:.5 Eb5:.5 D5:.5 C5:1 r:1 | C5:1 F5:.5 A5:1.5 r:1"), vel=.8, words="Walk me on home, walk me on home\nSlow as you need to, I'm not alone\nWalk me on home, walk me on home\nLeave the shoes by the door, I'm home")
sec("The stop", "F7sus4", "0:4:A6.2 4:2:A6.2 6:2:A6.2 8:1:A6.2 9:1:A6.2 10:1:A6.2 11:1:A6.2", drums={"L": "............X..."}, vel=.9)
sec("Hook 2", CC, "0:3:B0.0 3:3:B0.0 6:10:B0.1 | 0:6:B1.0 6:6:B1.0 12:4:B1.3 | 0:8:C10.0 8:8:C10.2 | 0:6:C11.0 6:6:C11.1 12:4:C11.0r | 0:4:C12.0 4:4:C12.1 8:8:C12.2 | 0:10:B5.0 10:6:B5.1 | 0:8:B6.0 8:3:B6.2 11:3:B6.2 14:2:B6.2 | 0:16:B7.0",
    db=1, drums=B2, fill=FILL, bass=BW, comp=GOS, hold=[("ch", 4, 55, 75, 84), ("or", 3, 55, 72, 68)], lead=[("br", STAB + " | " + STAB + " | " + STAB + " | " + STAB, -12, 84, False), ("ld", HK2)], tune=False, vel=1.08, crash=True, words=HOOK2)
sec("The switch", "Cm9 | Gm9 | Cm9 | F13", "0:2:F2.0 2:2:F2.0 4:4:F2.2 8:8:F6.0 | 0:3:F1.0 3:3:F1.0 6:10:F5.0 | 0:2:F6.0 2:2:F6.0 4:4:F6.1 8:8:F2.0r | 0:6:F3.0 6:6:F7.0 12:4:F7.0r", drums=SWITCH, bass="0:3:R 3:3:R 6:4:O 10:3:R 13:3:A", hold=[("fz", 1, 36, 50, 60)], vel=1.02, crash=True, words="""Took off the left one, I took off the right
Cold on the tile but it felt alright
Usher said, sir. I said, sir, I'm fine
I came to get in, not to stand in a line""")
sec("Barefoot", "Ebmaj9 | Dm7 | Cm9 | F9 | Ebmaj9 | Dm7 | Cm9 | Bbmaj7", "0:16:C8.0 | 0:8:C9.0 8:8:C9.2 | 0:6:C10.0 6:10:C10.1 | 0:12:C11.0 12:2:C11.3 14:2:C11.3 | 0:3:C12.0 3:3:C12.0 6:10:C12.1 | 0:16:C13.0 | 0:4:C2.0 4:4:C2.1 8:8:C2.2 | 0:16:C15.0", db=1, drums=SWITCH, bass="0:3:R 3:3:R 6:4:O 10:3:R 13:3:A",
    hold=[("ch", 4, 55, 77, 76)], lead=("fz", "G4:1.5 F4:.5 Eb4:2 | D5:3 r:1 | Eb5:1 D5:1 C5:1 G4:1 | A4:3 r:1 | G4:1.5 Bb4:.5 Eb5:2 | F5:3 r:1 | Eb5:2 D5:2 | Bb4:3 r:1", 0, 80, False), vel=1.05)
sec("The needle", "Ebmaj9 | Dm7 | Cm9 | Bbmaj7", "0:16:A4.0 | 0:16:A5.0 | 0:16:A2.0 | 0:14:A7.0", tone="low", db=3, comp=SOFT, vel=.66)
s.end("Bbmaj7", ("pn",), 5)
s.record = dict(song="marvin", up=3, parts={"A": 20, "B": 44, "C": 60, "V": 28, "F": 52}, cuts=CUT); chop.note_in(s)
s.tag = "singing, soulful, warm, low and relaxed"; s.wet = .06; s.space = .7; s.own_drums = True; s.chant = True
s.voice = "liam"  # stock voice, already on the site
