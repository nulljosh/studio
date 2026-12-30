from band import Song, track, kit
# a voice from an old record argues with the man rapping over it. The church chords only arrive when he stops bragging.
B = {"K": "x......x..x....." "x..x......x....." "x......x..x....x" "x..x....x.......", "S": "....X.......X..." "....X..g....X..." "....X.......X..." "....X.......X..g",
     "L": "....x.......x...", "H": "x.x.x.x.x.x.x.x." "x.x.x.xxx.x.x..." "x.x.x.x.x.x.x.x." "x.xxx.x.x.x....."}
BARE = {k: B[k] for k in "KS"}
B2 = {**B, "T": "..x...x...x...x." "..x...x...x..xx.", "O": "................" "..............x."}
FILL = {"K": "x......x........", "S": "....X.......XqXX", "3": "........x.x....."}
STOP = {"K": "x......x..x.....", "S": "....X......."}
CLAP = {"L": "....X.......X...", "T": "..x...x...x...x."}
CP = """r:4 | r:2 G5:.5 Bb5:.5 G5:.25' G5:.25' G5:.25' G5:.25' | r:4 | r:2 Eb5:.5 G5:.5 Eb5:.25' Eb5:.25' Eb5:.25' Eb5:.25'"""
HK = """G4:.5 G4:.5 G4:.5 Bb4:.5 r:.5 F4:.5 G4:.5 F4:.5 | Eb4:1.5 r:2.5 | Ab4:.5 Ab4:.5 G4:.5 Eb4:.5 r:.5 C5:.5 Bb4:.5 Ab4:.5 | Bb4:1.5 r:2.5 |
 G4:.5 G4:.5 G4:.5 Bb4:.5 r:.5 Db5:.5 C5:.5 Bb4:.5 | G4:1.5 r:2.5 | Ab4:.5 C5:.5 Eb5:.5 C5:.5 r:.5 Cb5:.5 Bb4:.5 Ab4:.5 | Bb4:1.5 r:2.5"""
ANS = "r:4 | r:4 | r:4 | r:1 G5:.25' G5:.25' Bb5:.5 r:.5 C6:.25' C6:.25' G5:.5 Eb5:.5"
STAB = "r:4 | G5:.25' r:.25 G5:.25' r:1.25 Eb5:.5' D5:.5' r:1"
CV, CH = "Cm9 | Abmaj7 G7 | Cm9 | Abmaj7 G7", "Ebmaj7 | Eb7/Db | Abmaj7/C | Abm6/Cb | Ebmaj7 | Eb7/Db | Abmaj7/C | Bb7sus4"
BV = "0:5:R 7:2:R 10:3:5 14:2:A || 0:6:R 8:3:R 11:2:O 13:3:A"
GOS, SOFT = [("pn", "x..x..x...x.x...", 3, 60, 77, 1)], [("pn", "x.......x.......", 3, 58, 75, 1)]
s = Song("Good Shoes for Church", 88, {
    "ld": track("The Hook", 54, mix=0), "cp": track("Old Record Voice", 53, pan=.2, mix=-2), "ch": track("Choir", 52, mix=-5), "pn": track("Church Piano", 0, pan=-.3, mix=-3), "or": track("Church Organ", 18, pan=.3, mix=-9),
    "br": track("Horns", 61, pan=.15, mix=-5), "st": track("Strings", 48, pan=-.15, mix=-7), "fz": track("Broken Lead", 30, pan=.1, mix=-6), "bs": track("Bass", 33, mix=2), "dr": kit("Motown Revisited Kit", -9, gm=8)}, swing=.18, seed=84, by="In the spirit of Kanye West")
HOOK = "Good shoes, good shoes, walk me on home\nShine them on Saturday, Sunday we go\nGood shoes, good shoes, never alone\nMama was right about dressing for church"
HOOK2 = "Good shoes, good shoes, walk me on home\nMud on the leather, I let it show\nNobody's looking, nobody knows\nI took them off at the door, I'm home"
# nothing here comes round more than twice: each verse half has its own chords, bass and beat, and the song ends somewhere it has never been
V1B, V2A, V2B = "Abmaj7 | Fm9 | Dbmaj7 | G7sus4 G7", "Fm9 | Cm7 | Dbmaj7 | Bb7sus4", "Abmaj7 | G7 | Cm9 | Fm9"
BW = "0:4:R 4:4:5 8:4:7 12:3:A || 0:4:R 4:4:3 8:4:5 12:3:A"
LONG = "0:10:R 12:3:A || 0:7:R 8:6:5"
HALFTIME = {"K": "x.....x........." "x..x......x.....", "S": "........X......." "........X.....g.", "H": "x.xxx.x.x.x.xrx." "x.x.x.xxx.x.x.x."}
SWITCH = {"K": "x..x..x...x..x.." "x..x..x...x....." "x..x..x...x..x.." "x.x...x.x.......", "S": "....X.......X..." "....X.......X..g" "....X.......X..." "....X.......XXXX", "T": "..x...x...x...x.", "O": "..............x."}
HK2 = " | ".join(HK.replace("\n", " ").split("|")[:4]) + """ | G4:.5 Bb4:.5 Eb5:.5 D5:.5 r:.5 Bb4:.5 G4:.5 F4:.5 | G4:1.5 r:2.5 | Eb5:.5 Eb5:.5 C5:.5 Ab4:.5 r:.5 C5:.5 Eb5:.5 F5:.5 | Eb5:1.5 r:2.5"""
s.sec("Intro", CV, drums=CLAP, comp=SOFT, lead=("cp", "r:2 G5:.5 Bb5:.5 G5:.25' G5:.25' G5:.25' G5:.25' | r:4 | r:2 G5:.5 Bb5:.5 C6:.25' C6:.25' G5:.5 | r:4", 0, 92, False), vel=.82)
s.sec("Verse 1", CV, drums=BARE, bass=BV, lead=("cp", ANS, 0, 84, False), vel=.88, words="""Grandmama had two pair of shoes to her name
One pair for working and one for the Lord when He came
The work pair had holes you could post letters through
But Sunday, that woman walked in like the pews were brand new""")
s.sec("Verse 1, piano", V1B, drums=B, fill=STOP, bass=BW, comp=GOS, hold=[("or", 3, 55, 70, 56)], vel=.95, words="""She said, baby, dress like you got somewhere to be
So I wore a tie to the bus stop at quarter to three
Practised my speech in a drive-through in the rain
I'd like to thank God, and can I get fries with the same""")
s.sec("Hook 1", CH, drums=B2, fill=FILL, bass=BV, comp=GOS, hold=[("or", 3, 55, 72, 66)], lead=[("cp", CP + " | " + CP, 0, 84, False), ("ld", HK)], vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", V2A, drums=HALFTIME, bass=LONG, lead=[("st", STAB + " | " + STAB, 0, 88, False)], vel=.92, words="""Now I got a room for the shoes and the room's got a key
And not one pair in it that she would have picked out for me
They light up, they glow, there's a couple that charge
I got feet like a king and a heart like a parking garage""")
s.sec("Verse 2, the truth", V2B, comp=SOFT, hold=[("st", 3, 58, 76, 64)], bass="0:14:R", vel=.8, words="""I wore my best pair to the church where she'd been
And I walked nice and slow so they'd all see me in
Preacher said, bow. I looked down at the floor
And I saw them, and saw what I bought them all for""")
s.sec("Just the choir", "Abmaj7 | Bb | Cm7 | Ebmaj7 | Abmaj7 | Bb | G7sus4 | G7", hold=[("ch", 4, 55, 77, 92), ("or", 3, 48, 67, 60)], lead=("ld", "C5:.5 C5:.5 Eb5:.5 C5:1.5 r:1 | D5:.5 D5:.5 F5:.5 D5:1.5 r:1 | G5:.5 G5:.5 Eb5:.5 D5:.5 C5:1 r:1 | Bb4:.5 Eb5:.5 F5:.5 Eb5:1.5 r:1 | Eb5:.5 Eb5:.5 Ab5:.5 G5:1.5 r:1 | F5:.5 F5:.5 D5:.5 F5:1.5 r:1 | D5:.5 D5:.5 F5:.5 D5:.5 C5:1 r:1 | D5:1 F5:.5 G5:1.5 r:1"), vel=.8, words="Walk me on home, walk me on home\nSlow as you need to, I'm not alone\nWalk me on home, walk me on home\nLeave the shoes by the door, I'm home")
s.sec("The stop", "G7", comp=[("pn", "x...............", 3, 58, 75, 1)], drums={"L": "............X..."}, vel=.9)
s.sec("Hook 2", CH, drums=B2, fill=FILL, bass=BW, comp=GOS, hold=[("ch", 4, 55, 75, 88), ("or", 3, 55, 72, 74), ("st", 3, 62, 82, 80)], lead=[("br", STAB + " | " + STAB + " | " + STAB + " | " + STAB, -12, 88, False), ("ld", HK2)], vel=1.08, crash=True, words=HOOK2)
s.sec("The switch", "Cm9 | Cm9 | Abmaj7 | Bb", drums=SWITCH, bass="0:3:R 3:3:R 6:4:O 10:3:R 13:3:A", hold=[("fz", 1, 36, 50, 62)], vel=1.02, crash=True, words="""Took off the left one, I took off the right
Cold on the tile but it felt alright
Usher said, sir. I said, sir, I'm fine
I came to get in, not to stand in a line""")
s.sec("Barefoot", "Abmaj7 | Bb | Cm7 | Abmaj7 | Abmaj7 | Bb | Cm7 | Cm7", drums=SWITCH, bass="0:3:R 3:3:R 6:4:O 10:3:R 13:3:A", hold=[("ch", 4, 55, 77, 84), ("st", 3, 62, 82, 76)], lead=("fz", "C5:1.5 Bb4:.5 Ab4:2 | D5:3 r:1 | Eb5:1 D5:1 C5:1 Bb4:1 | C5:3 r:1 | C5:1.5 Eb5:.5 G5:2 | F5:3 r:1 | Eb5:4 | C5:3 r:1", 0, 90, False), vel=1.05)
s.sec("Alone at the piano", "Abmaj7 | Abm6/Cb | Ebmaj7 | Ebmaj7", comp=SOFT, lead=("cp", "r:4 | r:4 | r:2 G5:.5 Bb5:.5 G5:.5 Eb5:.5 | r:4", 0, 66, False), vel=.66)
s.end("Ebmaj7", ("pn",), 6)
s.tag = "singing, soulful, warm, low and relaxed"; s.wet = .06; s.space = .7; s.own_drums = True; s.chant = True
s.voice = "liam"  # stock voice, already on the site
