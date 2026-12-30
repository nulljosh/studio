from band import Song, track, kit
F = {"K": "x..x......x..x..", "S": "....x.......x..g", "H": "x.x.x.x.x.x.x.x.", "T": "x.xxx.xxx.xxx.xx", "s": "..x...x...x...x."}
F2 = {"K": "x..x......x..x..", "S": "....X.......X..g", "O": "..x...x...x...x.", "H": "x...x...x...x...", "T": "x.xxx.xxx.xxx.xx"}
FILL = {"K": "x..x......x.....", "S": "....X......xX.XX", "1": "........x.x.....", "T": "x.xxx.xx"}
V = """r:.5 G4:.5 B4:.5 B4:.5 D5:1 B4:.5 A4:.5 | G4:.5 E4:1.5 r:2 | r:.5 G4:.5 A4:.5 B4:.5 A4:1 F#4:.5 A4:.5 | C5:.5 A4:1.5 r:2 | r:.5 G4:.5 B4:.5 B4:.5 E5:1 D5:.5 B4:.5 | A4:.5 G4:1.5 r:2 | r:.5 A4:.5 C5:.5 C5:.5 E5:1 D5:.5 C5:.5 | D5:.5 A4:1.5 r:2"""
VB = """r:.5 B4:.5 D5:.5 D5:.5 G5:1 F#5:.5 D5:.5 | E5:.5 D5:1.5 r:2 | r:.5 C5:.5 E5:.5 E5:.5 D5:1 C5:.5 A4:.5 | B4:.5 A4:1.5 r:2 | r:.5 D5:.5 G5:.5 G5:.5 B5:1 A5:.5 G5:.5 | G5:.5 E5:1.5 r:2 | r:.5 E5:.5 G5:.5 E5:.5 D5:1 C5:.5 B4:.5 | A4:.5 D5:1.5 r:2"""
VX = """r:1 B4:.5 D5:.5 E5:.5 D5:.5 B4:.5 A4:.5 | B4:1 G4:1 r:2 | r:1 C5:.5 C5:.5 E5:.5 D5:.5 C5:.5 B4:.5 | A4:1 F#4:1 r:2 | r:1 D5:.5 D5:.5 F#5:.5 G5:.5 F#5:.5 D5:.5 | B4:1 E5:1 r:2 | r:1 E5:.5 E5:.5 G5:.5 E5:.5 C5:.5 E5:.5 | F#5:.5 D5:1.5 r:2"""
C2 = """G5:1 B5:1.5 A5:.5 G5:1 | F#5:1.5 D5:.5 B4:1 r:1 | G5:1 B5:1.5 C6:.5 B5:1 | A5:2 F#5:1 r:1 | G5:1 B5:1.5 A5:.5 G5:1 | F#5:.5 D5:1.5 B4:1 r:1 | C5:.5 E5:.5 G5:1 G5:.5 E5:.5 D5:1 | B4:1 D5:2 r:1"""
SA = "r:4 | r:2 G5:.5 F#5:.5 D5:1 | r:4 | r:2.5 B4:.5 D5:.5 E5:.5 | r:4 | r:2 B5:.5 A5:.5 G5:1 | r:4 | r:2 E5:.5 F#5:.5 A5:1"
C = """E5:1 G5:1.5 F#5:.5 E5:1 | D5:1.5 B4:.5 A4:1 r:1 | E5:1 G5:1.5 A5:.5 G5:1 | F#5:2 D5:1 r:1 | E5:1 G5:1.5 F#5:.5 E5:1 | D5:.5 B4:1.5 G4:1 r:1 | A4:.5 C5:.5 E5:1 D5:.5 C5:.5 A4:1 | G4:3 r:1"""
SX = """r:2 D5:.5 E5:.5 G5:1 | F#5:.5 E5:.5 D5:1 B4:2 | r:2 E5:.5 F#5:.5 A5:1 | G5:.5 E5:.5 D5:3 | B5:1 A5:.5 G5:.5 E5:1 D5:1 | E5:.5 G5:.5 A5:1 G5:2 | C6:1 B5:.5 A5:.5 G5:.5 E5:.5 D5:1 | E5:.5 D5:3.5"""
VC, CC = "Gmaj7 | Em9 | Am9 | D13 | Gmaj7 | Em9 | Am9 | D13", "Cmaj9 | Bm7 | Am9 | D9 | Cmaj9 | Bm7 | Am9 D7sus4 | Gmaj7"
s = Song("Somebody Call My Mother", 94, {
    "ld": track("Saxophone Tune", 66, mix=0), "bv": track("Voices Behind", 53, pan=.35, mix=-6), "sx": track("Flute", 73, pan=-.25, mix=-2), "ep": track("Electric Piano", 4, pan=.3, mix=-5), "gt": track("Soft Guitar", 27, pan=-.45, mix=-7),
    "st": track("Strings", 48, pan=.1, mix=-7), "vb": track("Vibraphone", 11, pan=.5, mix=-10), "bs": track("Wandering Bass", 33, mix=2), "dr": kit("Motown Revisited Kit", 0, gm=8)}, swing=.12, seed=1971, by="In the spirit of Marvin Gaye")
BV = "0:3:R 3:1:5 4:2:O 6:2:5 8:2:R 10:2:3 12:2:5 14:2:A || 0:2:R 3:3:O 6:2:7 8:3:5 11:1:3 12:2:R 14:2:A"
BW = "0:2:R 2:1:3 3:3:5 6:2:O 9:2:5 11:1:3 12:3:R 15:1:A || 0:3:R 4:1:7 6:2:O 8:2:5 10:1:7 11:2:O 14:2:A || 0:2:R 3:2:5 6:1:7 7:2:O 10:3:3 13:1:5 14:2:A || 0:3:R 3:1:3 4:2:5 7:3:R 10:2:5 12:2:3 14:2:A"
EP = [("ep", "x.....x...x.....", 4, 55, 76)]; EP2 = [("ep", "..x..x..x....x..", 4, 57, 78)]; GT = [("gt", "....u.......u.u.", 4)]
s.sec("Intro", "Gmaj7 | Em9 | Am9 | D13", drums=F, bass=BV, comp=EP, strum=GT, lead=("sx", " | ".join(SX.split("|")[:4])), vel=.86)
s.sec("Verse 1", VC, 2, drums=F, bass=BV, comp=EP, strum=GT, lead=("ld", V + " | " + VB), vel=.9, words="""Somebody's son on the corner
With his hands inside his sleeves
Somebody's light in the window
Waiting till he leaves
I heard the sirens, I heard the preacher
I couldn't tell which one was which
Both of them singing about the river
Neither one in the ditch""")
HOOK = "Somebody call my mother\nTell her I'm all right\nWe've got to hold each other\nIt's a long, long night"
CH = dict(bass=BV, comp=EP, strum=GT, lead=("ld", C), harm=("bv", 84), hold=[("st", 3, 60, 79, 78)], words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=F2, fill=FILL, vel=1.0, **CH)
s.sec("Verse 2", VC, 2, drums=F, bass=BW, comp=EP2, strum=GT, lead=[("sx", SA + " | " + SA.replace("B5:.5 A5:.5", "D6:.5 B5:.5"), 0, 66, True), ("ld", VX + " | " + VB)], hold=[("vb", 2, 66, 83, 56), ("st", 2, 60, 76, 56)], vel=.93, words="""Papers are piled on the doorstep
All of the news is the same
Somebody's rich off the weather
Nobody owns the rain
And there's a girl on the fire escape
Teaching her brother to sing
Two little voices above the traffic
I wouldn't change a thing""")
s.sec("Chorus 2", CC, drums=F2, fill=FILL, vel=1.03, **{**CH, "bass": BW, "comp": EP2})
s.sec("Flute", VC, drums=F, fill=FILL, bass=BW, comp=EP, strum=GT, lead=("sx", SX), hold=[("st", 3, 60, 79, 72)], vel=.98)
s.sec("Chorus 3", CC, 2, drums=F2, fill=FILL, vel=1.07, **{**CH, "bass": BW, "lead": [("sx", "r:4 | r:3 B5:.5 D6:.5 | r:4 | r:3 A5:.5 F#5:.5 | r:4 | r:3 G5:.5 B5:.5 | r:4 | r:3 D6:.5 B5:.5 | " * 1 + SA, 0, 68, True), ("ld", C + " | " + C2)]})
s.sec("Outro", "Gmaj7 | Em9 | Am9 | D13", drums=F, bass=BV, comp=EP, lead=("sx", " | ".join(SX.split("|")[4:])), hold=[("st", 3, 60, 79, 60)], vel=.8)
s.end("Gmaj9", ("ep",), 6)
s.tag = "singing, tender soul, smooth and pleading"; s.wet = .2; s.space = .8; s.ride = {"Chorus 3": 1}
