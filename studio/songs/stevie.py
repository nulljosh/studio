from band import Song, track, kit
F = {"K": "x..x..x...x..x..", "S": "....X..g.g..X..g", "H": "x.xxx.xxx.xxx.xo"}
F2 = {"K": "x..x..x...x..xx.", "S": "....X..g.g..X.g.", "H": "x.xxx.xxx.xxx.xo", "T": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x..x..x...x.....", "S": "....X..gx.xgXgXX", "1": "........x.......", "3": "..........x...x.", "H": "x.xxx.xx"}
SOFT = {"K": "x.......x.......", "X": "....x.......x...", "H": "x.o.x.o.x.o.x.o."}
V = """r:.5 A4:.25 C5:.25 D5:.5 D5:.5 C5:.25 A4:.25 G4:.5 A4:1 | r:1 F4:.25 G4:.25 A4:.5 C5:.5 A4:.25 G4:.25 F4:.5 D4:.5 | r:.5 A4:.25 C5:.25 D5:.5 F5:.5 D5:.25 C5:.25 A4:.5 C5:1 | B4:.75 A4:.25 G4:1 r:2 |
 r:.5 A4:.25 C5:.25 D5:.5 D5:.5 C5:.25 A4:.25 G4:.5 A4:1 | r:1 F4:.25 G4:.25 A4:.5 C5:.5 D5:.25 C5:.25 A4:.5 G4:.5 | r:.5 D5:.25 D5:.25 F5:.5 D5:.5 G5:.5 F5:.25 D5:.25 C5:.5 A4:.5 | C5:.5 D5:1.5 r:2"""
C = """F5:1.5 E5:.5 C5:1 A4:.5 C5:.5 | G#4:.5 B4:.5 D5:1 E5:1.5 r:.5 | E5:1.5 D5:.5 C5:1 A4:.5 B4:.5 | F#5:1 E5:.5 C5:.5 D5:1 r:1 |
 D5:.5 F5:.5 A5:1 G5:.5 F5:.5 D5:1 | F5:.5 E5:.5 D5:.5 B4:.5 G4:1 r:1 | E5:1.5 G5:.5 E5:1 C5:1 | C#5:.5 E5:.5 G5:1 A5:1.5 r:.5"""
CLAV = "x.xx.xx.x.xx.x.x"
HORN = """r:2 A4:.25' r:.25 C5:.25' D5:1.25 | r:4 | r:2 D5:.25' r:.25 C5:.25' A4:1.25 | B4:.25' r:.5 B4:.25' r:1 D5:.25' F5:.25' G5:1.5 | r:2 A4:.25' r:.25 C5:.25' D5:1.25 | r:4 | r:2 F5:.25' r:.25 D5:.25' C5:1.25 | A4:.25 C5:.25 D5:.25' r:.25 F5:.25 G5:.25 A5:.25' r:2.25"""
SOLO = """/D5:.5 F5:.25 G5:.25 A5:.5 G5:.25 F5:.25 D5:.5 C5:.5 D5:1 | F5:.25 D5:.25 C5:.25 A4:.25 G4:.5 A4:.5 C5:.5 D5:.5 r:1 | A5:.75 C6:.25 A5:.5 G5:.5 F5:.25 G5:.25 F5:.25 D5:.25 C5:1 | B4:.5 D5:.5 F5:.5 G5:.5 B5:1 A5:.5 G5:.5 |
 D6:1 C6:.5 A5:.5 G5:.25 A5:.25 G5:.25 F5:.25 D5:1 | F5:.33 G5:.33 A5:.34 C6:.5 A5:.5 G5:.33 F5:.33 D5:.34 C5:1 | D5:.25 F5:.25 G5:.25 A5:.25 D5:.25 F5:.25 G5:.25 A5:.25 C6:1 A5:1 | G5:.5 F5:.5 D5:1 r:2"""
VC, CC = "Dm7 | Dm7 | Dm7 | G9 | Dm7 | Dm7 | Dm7 | Dm7", "Fmaj9 | E7#9 | Am9 | D9 | Dm9 | G13 | Cmaj9 | A7b9"
BV = "0:2:R 3:1:R 4:2:O 6:2:7 8:1:R 10:2:R 13:1:5 14:2:7 || 0:2:R 3:1:R 4:2:O 6:2:7 8:2:5 11:2:7 13:1:R 14:2:A"
BC = "0:3:R 3:3:5 6:2:O 8:3:R 11:3:5 14:2:A"
s = Song("Sunday Shoes on Monday", 98, {
    "ld": track("Lead Guitar", 27, mix=1), "bv": track("Second voice", 53, pan=.35, mix=-6), "cl": track("Clavinet", 7, pan=-.35, mix=-3), "ep": track("Electric Piano", 4, pan=.3, mix=-5),
    "sx": track("Saxophone", 65, pan=.2, mix=-1), "br": track("Horns", 61, pan=-.15, mix=-3), "bs": track("Synth Bass", 38, mix=1), "dr": kit("Motown Revisited Kit", 2, gm=8)}, swing=.18, seed=50, by="In the spirit of Stevie Wonder")
CLV = [("cl", CLAV, 2, 57, 72)]; EPC = [("ep", "x..x..x...x.....", 4, 55, 76)]
s.sec("Intro", "Dm7 | Dm7 | Dm7 | G9", drums=F, bass=BV, comp=CLV, vel=.86)
s.sec("Verse 1", VC, drums=F, bass=BV, lead=("ld", V), comp=CLV, vel=.9, words="""Got my Sunday shoes on Monday morning
Nobody told me that I can't
Bus came late and the sky is pouring
I do my dance
Lady at the stop gave me half her paper
Held it up over both our heads
Said, joy don't come from the boss man, baby
Here's what she said""")
HOOK = "Every day is somebody's birthday\nEvery street is somebody's song\nIf you're only gonna dance on the worthy days\nYou're gonna wait too long"
CH = dict(bass=BC, lead=("ld", C), harm=("bv", 82), comp=EPC, crash=True, words=HOOK)
s.sec("Chorus 1", CC, drums=F2, fill=FILL, vel=1.0, **CH)
s.sec("Verse 2", VC, drums=F, bass=BV, lead=[("br", HORN, 0, 88, False), ("ld", V)], comp=CLV, vel=.94, words="""Got a hole in the left and a squeak in the other
Walk in the room and they know it's me
Belonged to my father, and to his brother
That makes three
Rent man knocking and the light bill's laughing
Kettle on the boil and it's right on key
You can call that noise, I can call that backing
Sing it with me""")
s.sec("Chorus 2", CC, drums=F2, fill=FILL, vel=1.03, **CH)
s.sec("Breakdown", "Bbmaj9 | Am7 | Gm9 | C13 | Bbmaj9 | Am7 | Em7b5 | A7b9", drums=SOFT, fill=FILL, bass="0:7:R 8:6:R", lead=("ld", "D5:1.5 C5:.5 A4:1 F4:1 | G4:1 C5:2 r:1 | D5:1.5 C5:.5 Bb4:1 A4:1 | Bb4:.5 A4:.5 E5:2 r:1 | D5:1.5 F5:.5 A5:1 F5:1 | G5:1 E5:2 r:1 | D5:1 E5:1 G5:1 Bb5:1 | A5:3 r:1"), harm=("bv", 76), comp=[("ep", "x.....x.x.......", 4, 55, 76)], vel=.84, words="Lace them up, lace them up\nSlow it down now\nLace them up, lace them up\nBring it round now")
s.sec("Saxophone", VC, drums=F2, fill=FILL, bass=BV, lead=[("br", HORN, 0, 86, False), ("sx", SOLO)], comp=CLV, vel=1.02, crash=True)
s.sec("Chorus 3", CC, 2, drums=F2, fill=FILL, vel=1.08, bass=BC, lead=[("br", (HORN + " | " + HORN).replace("B4", "C5"), 0, 80, False), ("ld", C + " | " + C)], harm=("bv", 84), comp=EPC + CLV, crash=True, words=HOOK)
s.sec("Outro", "Dm7 | Dm7 | Dm7 | G9", drums=F, bass=BV, lead=("br", " | ".join(HORN.split("|")[:4]), 0, 90, False), comp=CLV, vel=.95)
s.end("Dm9", ("ep",), 4)
s.tag = "singing joyfully, soulful, big smile"
s.own_drums = True; s.drums_over = 0; s.space = .7; s.ride = {"Breakdown": -1, "Chorus 3": 1}
