from band import Song, track, kit
# Bedroom pop: someone crops you out of their photo. Close, dry, a bit wobbly, nothing louder than it has to be.
D0 = {"X": "....o.......o...", "H": "x...x...x...x..."}
D1 = {"K": "x......x..x....." "x......x........" "x..x...x..x....." "x......x..x...x.", "X": "....X.......X..." "....X.......X..." "....X.......X..." "....X......gX...", "H": "x.o.x.o.x.o.x.oo" "x.o.x.o.x.oxx.o." "x.o.x.o.x.o.x.o." "x.oxx.o.x.o.x..."}
D2 = {"K": "x......x..x....." "x..x......x..x.." "x......x..x....." "x..x...x..x....x", "S": "....X..g....X..." "....X.......X.g." "....X..g....X..." "....X.......X..g", "H": "xoxoxoxoxoxoxoxo" "xoxoxoxoxoxoxo.." "xoxoxoxoxoxoxoxo" "xoxoxo.oxoxoxoxo", "B": "..........o....." "................" "..........o....." "......o........."}
FILL = {"K": "x......x........", "S": "....X.....g.X.gX", "H": "x.o.x.o.x.o....."}
VC = "Dmaj9 | F#m7 | Bm7 | Gmaj7 | Dmaj9 | F#m7 | Em9 | A7sus4"
CC = "Gmaj7 | A6 | F#m7 | Bm7 | Em9 | A7sus4 | Dmaj9 | Dmaj9"
V1 = """r:.5 F#4:.5 F#4:.5 E4:.5 D4:.5 E4:.5 F#4:1 | r:.5 A4:.5 A4:.5 F#4:.5 E4:1 C#4:1 | r:.5 D4:.5 D4:.5 F#4:.5 E4:.5 D4:.5 B3:1 | B3:.5 D4:.5 E4:.5 F#4:.5 D4:1 r:1 |
 r:.5 F#4:.5 F#4:.5 E4:.5 D4:.5 E4:.5 A4:1 | r:.5 A4:.5 C#5:.5 A4:.5 F#4:1 E4:1 | r:.5 G4:.5 G4:.5 F#4:.5 E4:.5 D4:.5 E4:1 | E4:.5 F#4:.5 E4:.5 D4:.5 E4:1 r:1"""
V2 = """D5:.5 C#5:.5 A4:.5 F#4:1 r:1.5 | C#5:.5 A4:.5 F#4:.5 E4:1 r:1.5 | r:.5 B3:.25 D4:.25 F#4:.5 F#4:.5 E4:.5 D4:.5 F#4:1 | r:.5 D4:.5 G4:.5 F#4:.5 D4:1 r:1 |
 D5:.5 C#5:.5 A4:.5 A4:1 r:1.5 | C#5:.5 A4:.5 F#4:.5 A4:1 r:1.5 | r:.5 B3:.25 D4:.25 G4:.5 G4:.5 F#4:.5 E4:.5 G4:1 | r:.5 E4:.5 G4:.5 A4:.5 D5:1 r:1"""
CH = """B4:1 A4:.5 B4:1 D5:1 r:.5 | C#5:.5 B4:.5 A4:1 E4:1 r:1 | A4:.5 A4:.5 C#5:1 A4:.5 F#4:1 r:.5 | D4:.5 F#4:.5 B4:1 A4:.5 F#4:1 r:.5 |
 B4:1 A4:.5 B4:1 D5:1 r:.5 | D5:.5 B4:.5 A4:1 G4:1 r:1 | F#4:.5 F#4:.5 A4:1 F#4:.5 E4:1 r:.5 | D4:.5 E4:.5 F#4:1 E4:.5 D4:1 r:.5"""
CH2 = " | ".join(CH.split("|")[:3]) + """ | F#4:.5 B4:.5 D5:1 B4:.5 A4:1 r:.5 | D5:1 B4:.5 D5:1 E5:1 r:.5 | D5:.5 B4:.5 A4:1 D5:1 r:1 | C#5:.5 C#5:.5 F#5:1 C#5:.5 A4:1 r:.5 | A4:.5 B4:.5 D5:1 B4:.5 A4:1 r:.5"""
BR = """D5:1.5 C#5:.5 B4:1 F#4:1 | A4:1 C#5:1.5 r:1.5 | D5:1 B4:.5 A4:.5 G4:1 B4:1 | A4:2 F#4:1 r:1 | G4:.5 B4:.5 D5:1 E5:1 D5:1 | C#5:1.5 A4:1 r:1.5 | B4:.5 D5:.5 F#5:1 E5:1 D5:1 | E5:2 D5:1 r:1"""
FS = """r:1 A5:.5 F#5:.5 E5:1 D5:1 | C#5:1.5 E5:.5 A5:2 | r:.5 F#5:.5 B5:1 A5:.5 F#5:.5 D5:1 | G5:1 F#5:.5 D5:.5 B4:2 | r:1 F#5:.5 A5:.5 C#6:1 A5:1 | E5:.5 F#5:.5 A5:1 C#5:2 | G5:.5 F#5:.5 E5:1 B5:1.5 A5:.5 | D5:1 E5:1 A5:2"""
FA = "r:4 | r:3 E5:.5 A5:.5 | r:4 | r:3 D5:.5 F#5:.5 | r:4 | r:3 G5:.5 E5:.5 | r:3 A5:.5 F#5:.5 | r:2.5 A5:.5 B5:.5 F#5:.5"
BA = "0:5:R 7:2:5 10:5:R || 0:6:R 7:3:R 12:3:5 || 0:5:R 7:2:3 10:5:R || 0:6:R 8:4:5 13:3:A"
BB = "0:3:R 3:3:R 7:2:5 10:3:R 14:2:5 || 0:3:R 4:2:O 7:3:R 11:4:5 || 0:3:R 3:3:R 7:2:3 10:3:5 14:2:R || 0:3:R 4:2:5 7:3:R 10:2:3 13:3:A"
s = Song("Soft Launch", 84, {
    "ld": track("Lead Guitar", 27, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-9), "fl": track("Flute", 73, pan=.2, mix=-4), "ep": track("Electric Piano", 4, pan=-.25, mix=-3),
    "gt": track("Chorus Guitar", 27, pan=.5, mix=-6), "st": track("Strings", 48, mix=-11), "bs": track("Bass", 33, mix=1), "dr": kit("Roots Kit", -6, gm=0)}, swing=.12, seed=18, by="In the spirit of Clairo")
E1, E2, E3 = [("ep", "x......x..x.....", 4, 54, 72)], [("ep", "x...x..x....x...", 4, 55, 76)], [("ep", "x...............", 5, 52, 76)]
G1, G2 = [("gt", ". 1 2 3 . 2 3 1", 3)], [("gt", ". 3 2 1 2 3 1 2", 3)]
s.sec("Intro", "Dmaj9 | F#m7 | Bm7 | Gmaj7", drums=D0, comp=E3, lead=("fl", "r:2 F#5:.5 E5:.5 D5:1 | A4:3 r:1 | r:2 D5:.5 E5:.5 F#5:1 | D5:3 r:1", 0, 70, True), vel=.78)
s.sec("Verse 1", VC, drums=D1, bass=BA, lead=("ld", V1), comp=E1, vel=.86, words="""You posted my elbow
No name, just a heart
My friends all zoomed in close
And took it apart
It's only half a sleeve
It's only a knee
And anyone who looks
Can tell that it's me""")
HOOK = "Soft launch, baby\nNice and slowly\nCrop me out again\nSay you're with a friend\nSoft launch, baby\nDon't you tell them\nI'll hold still for you\nA thumb in the view"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=BB, lead=("ld", CH), harm=("bv", 74), comp=E2, pick=G1, vel=.98, words=HOOK)
s.sec("Verse 2", VC, drums=D1, bass=BA, lead=("ld", V2), comp=E1, pick=G2, vel=.88, words="""Tuesday, your place
One fork, one plate
Your mum rang, you said no one
And that was fun
I'm not angry
I'm just hungry
For one whole face, one whole name
Inside the frame""")
s.sec("Chorus 2", CC, drums=D2, fill=FILL, bass=BB, lead=[("fl", FA, 0, 72, True), ("ld", CH)], harm=("bv", 76), comp=E2, pick=G1, vel=1.0, words=HOOK)
s.sec("Bridge", "Bm7 | F#m7 | Gmaj7 | Dmaj9 | Em9 | F#m7 | Gmaj7 | A7sus4", drums=D0, fill=FILL, bass="0:15:R", lead=("ld", BR), comp=E3, hold=[("st", 3, 57, 76, 62)], vel=.82, words="""Hard launch, hard launch
One day
Both of us squinting
All day
Terrible haircuts
Bad light
Nobody cropped out
All right""")
s.sec("Flute", VC, drums=D1, fill=FILL, bass=BB, lead=("fl", FS, 0, 86, True), comp=E2, pick=G2, hold=[("st", 3, 57, 74, 54)], vel=.95)
s.sec("Chorus 3", CC, drums=D2, fill=FILL, bass=BB, lead=[("fl", FA, 0, 78, True), ("ld", CH2)], harm=("bv", 80), comp=E2, pick=G2, hold=[("st", 3, 60, 79, 66)], vel=1.05, crash=True, words=HOOK.replace("Crop me out again\nSay you're with a friend", "Put me in again\nNot just as a friend"))
s.sec("Outro", "Gmaj7 | A6 | F#m7 | Bm7", drums=D0, bass="0:15:R", comp=E3, lead=("fl", "r:2 B5:.5 A5:.5 F#5:1 | E5:3 r:1 | r:2 A5:.5 F#5:.5 C#5:1 | D5:3 r:1", 0, 66, True), vel=.74)
s.end("Dmaj9", ("ep",), 5)
s.own_drums = True; s.drums_over = 0; s.space = .6; s.ride = {"Bridge": -1, "Chorus 3": 1}
s.tag = "singing softly, close, breathy, a little shy"
