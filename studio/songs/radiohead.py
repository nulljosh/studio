from band import Song, track, kit
# five beats to the bar until the chorus stops counting
A5 = {"K": "x.....x...x...x.....", "S": "....x.......x.......", "H": "x.x.x.x.x.x.x.x.x.x."}
B5 = {"K": "x.....x...x.x.....x.", "S": "....X..g....X...X...", "R": "x.x.x.x.x.x.x.x.x.x.", "O": "..................x."}
FILL = {"K": "x.....x...x.........", "S": "....X...x.x.XxXxXXXX", "H": "x.x.x.x."}
V = """r:1 E4:.5 G4:.5 A4:1 B4:1 A4:1 | G4:1 E4:1.5 D4:.5 E4:1 r:1 | r:1 E4:.5 G4:.5 A4:1 C5:1 B4:1 | A4:1 G4:2 r:2 | r:1 G4:.5 B4:.5 D5:1 E5:1 D5:1 | B4:1 F#4:1.5 A4:.5 B4:1 r:1 | r:1 A4:.5 B4:.5 C5:1 B4:1 A4:1 | F#4:1 E4:3 r:1"""
VB = """r:1 B4:.5 D5:.5 E5:1 F#5:1 E5:1 | D5:1 B4:1.5 A4:.5 B4:1 r:1 | r:1 C5:.5 E5:.5 G5:1 E5:1 D5:1 | E5:1 B4:2 r:2 | r:1 D5:.5 B4:.5 G4:1 B4:1 D5:1 | F#5:1 D5:1.5 B4:.5 A4:1 r:1 | r:1 C5:.5 B4:.5 A4:1 C5:1 E5:1 | D5:1 B4:3 r:1"""
VX = """r:1 G5:.5 F#5:.5 E5:1 B4:1 D5:1 | E5:1 D5:1.5 B4:.5 G4:1 r:1 | r:1 E5:.5 D5:.5 C5:1 A4:1 B4:1 | C5:1 E5:2 r:2 | r:1 D5:.5 D5:.5 G5:1 F#5:1 D5:1 | F#5:1 A5:1.5 F#5:.5 D5:1 r:1 | r:1 E5:.5 E5:.5 G5:1 E5:1 C5:1 | B4:1 E5:3 r:1"""
C2 = """E5:3 D5:1 C5:1 | B4:2 G4:2 r:1 | C5:3 B4:1 A4:1 | G4:3 r:2 | E5:3 F#5:1 G5:1 | A5:2 F#5:2 r:1 | G5:1 A5:1 B5:1 G5:1 F#5:1 | E5:4 r:1"""
FL = "B5:3 A5:1 G5:1 | F#5:3 D5:2 | E5:2 G5:2 A5:1 | B5:4 r:1 | G5:2 B5:2 A5:1 | F#5:1 A5:1 B5:3 | C6:3 B5:1 G5:1 | E5:4 r:1 | E6:3 D6:1 B5:1 | D6:2 B5:1 F#5:2 | A5:2 C6:2 E6:1 | B5:5"
C = """G5:3 F#5:1 E5:1 | D5:2 B4:2 r:1 | E5:3 D5:1 C5:1 | B4:3 r:2 | G5:3 A5:1 G5:1 | F#5:2 D5:2 r:1 | E5:1 F#5:1 G5:1 E5:1 D#5:1 | E5:4 r:1"""
ARP = [("el", "R 3 2 1 3 2 1 2 3 1", 0)]; ARP3 = [("el", "R 1 2 3 2 1 3 2 3 1", 0)]; ARP2 = [("e2", "1 . 2 3 . 1 2 . 3 .", 5)]
VC, CC = "Em9 | Em7 | Am9 | Cmaj7 | G | Bm7 | Am7 | Em", "C | G | Am7 | Em | C | D | Am7 | Em"
s = Song("Quiet Alarm", 132, {
    "ld": track("Lead Guitar", 27, mix=0), "el": track("Clean Arpeggio", 27, pan=-.4, mix=-2), "e2": track("High Arpeggio", 26, pan=.45, mix=-6), "nz": track("Loud Guitar", 29, pan=.2, mix=-3), "pd": track("Cloud Pad", 90, mix=-6),
    "pn": track("Piano", 0, pan=.15, mix=-6), "bs": track("Bass", 34, mix=0), "dr": kit("Roots Kit", 1, gm=32)}, meter=5, swing=0, seed=97, by="In the spirit of Radiohead")
BW = "0:3:R 4:2:R 6:4:5 10:3:O 13:3:7 16:4:5 || 0:6:R 6:4:3 10:4:5 14:3:R 17:3:A"
BV = "0:6:R 6:4:R 10:4:5 14:6:R"
s.sec("Intro", "Em9 | Em7 | Am9 | Cmaj7", pick=ARP, vel=.74)
s.sec("Verse 1", VC, 2, pick=ARP, lead=("ld", V + " | " + VB), hold=[("pd", 3, 52, 71, 52)], vel=.8, words="""There's an alarm but it's quiet
It's the colour of the wall
Everybody signed for it
Nobody heard it at all
It says remain where you are now
It says you're doing so well
And the lift goes on without you
Like a swallowed bell""")
HOOK = "Oh, let me out slowly\nLeave a light on\nOh, let me down slowly\nI was never gone"
CH = dict(fill=FILL, bass=BV, lead=("ld", C), hold=[("pd", 4, 55, 76, 80)], pick=ARP + ARP2, words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=A5, vel=.96, **CH)
s.sec("Verse 2", VC, 2, drums={**A5, "X": "..........x.........", "S": "....x..............."}, bass=BW, pick=ARP3 + ARP2, lead=("ld", VX + " | " + VB), hold=[("pd", 3, 52, 71, 60)], vel=.88, words="""I put my face on this morning
It was still warm from the drawer
It told me how was your evening
I said I don't any more
There's a green man in the doorway
He is running, he is thin
He has been leaving for ages
And they keep him in""")
s.sec("Chorus 2", CC, drums=B5, strum=[("nz", "D.....D...D.....D...")], vel=1.04, **{**CH, "bass": BW, "pick": ARP3 + ARP2})
s.sec("The flood", "Cmaj7 | Bm7 | Am9 | Em", 3, drums=B5, fill=FILL, bass=BW, strum=[("nz", "D.D.D.D.D.D.D.D.D.D.")], pick=ARP2, hold=[("pd", 4, 57, 79, 92)], lead=("ld", FL, 0, 90), vel=1.1, crash=True, words="(spoken) Remain where you are")
s.sec("Last chorus", CC, comp=[("pn", "x.........x.........", 4, 55, 76, 1)], lead=("ld", C2), hold=[("pd", 3, 55, 74, 56)], vel=.76, words=HOOK)
s.sec("Outro", "Em9 | Em7 | Am9 | Cmaj7", pick=ARP3, lead=("ld", "r:5 | r:2 B4:1 D5:1 E5:1 | r:5 | r:1 E5:1 B4:3"), vel=.7)
s.end("Em9", ("el",), 8)
s.tag = "singing, fragile falsetto, mournful"; s.wet = .3; s.room = 2.8; s.ride = {"The flood": 1}
