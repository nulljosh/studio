from band import Song, track, kit
G = {"K": "x.......x.x....." "x.....x.x......." "x.......x.x..x.." "x..x....x.....x.", "S": "....X.......X...", "H": "x.x.x.x.x.x.x.x."}
G2 = {"K": "x.....x.x.x....." "x.x.....x..x...." "x.....x.x.x...x." "x..x..x.x.......", "S": "....X.......X...", "R": "x...x...x...x...", "T": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x.......x.......", "S": "....X...x.xxXXXX", "3": "..........x.x..."}
SOFT = {"K": "x.........x.....", "X": "........x......."}
V = """r:.5 E4:.5 G4:.5 C5:.5 B4:1 G4:1 | A4:1.5 G4:.5 E4:1 r:1 | r:.5 F4:.5 A4:.5 C5:.5 D5:1 C5:1 | B4:1.5 A4:.5 G4:1 r:1 | r:.5 E4:.5 G#4:.5 B4:.5 D5:1 B4:1 | C5:1.5 B4:.5 A4:1 r:1 | r:.5 A4:.5 C5:.5 D5:.5 F5:1 D5:1 | Ab4:1.5 C5:.5 D5:1 r:1"""
C = """G5:2 E5:1 C5:1 | B4:1 D#5:1 F#5:2 | A5:2 G5:1 E5:1 | F5:3 r:1 | E5:1.5 D5:.5 C5:1 E5:1 | D5:1 Ab5:2 F5:1 | E5:2 D5:1 B4:1 | C5:3 r:1"""
VB = """C5:1 E5:.5 D5:.5 C5:1 G4:1 | r:.5 C5:.5 A4:.5 E4:.5 G4:2 | F4:.5 A4:.5 C5:1 F5:1.5 E5:.5 | D5:1 B4:1 G4:1 r:1 | B4:.5 B4:.5 E5:1 D5:.5 B4:.5 G#4:1 | A4:2 C5:1 E5:1 | r:1 F5:.5 E5:.5 D5:1 A4:1 | Ab4:1 C5:1 F5:1 D5:1"""
VX = """r:1 G4:.5 E4:.5 C5:1.5 D5:.5 | E5:1 C5:.5 A4:.5 G4:1 r:1 | A4:.5 C5:.5 F5:.5 C5:.5 A4:1 F4:1 | G4:1.5 B4:.5 D5:2 | r:.5 D5:.5 B4:.5 G#4:.5 E4:1 B4:1 | C5:.5 D5:.5 E5:1.5 C5:.5 A4:1 | D5:.5 F5:.5 A5:1 F5:1 D5:1 | C5:2 Ab4:1 r:1"""
VD = """E5:1 G5:1 E5:.5 D5:.5 C5:1 | C5:.5 B4:.5 A4:1 E5:1 r:1 | F5:1 A5:.5 F5:.5 C5:1 A4:1 | B4:.5 D5:.5 G5:1.5 D5:.5 B4:1 | G#4:.5 B4:.5 E5:1 G#5:1 E5:1 | A5:1 E5:.5 C5:.5 A4:1 r:1 | F5:.5 D5:.5 A4:1 C5:1 D5:1 | F5:1.5 D5:.5 Ab5:2"""
CB = """G5:1.5 A5:.5 G5:1 E5:1 | F#5:1.5 D#5:.5 B4:2 | C5:1 E5:1 A5:1 G5:1 | F5:1 A5:1 C6:1 r:1 | G5:1 B5:1.5 G5:.5 E5:1 | Ab5:1.5 F5:.5 D5:1 C5:1 | D5:1 F5:.5 G5:.5 B5:1 G5:1 | E5:1 G5:2 r:1"""
CD = """C6:2 B5:1 G5:1 | F#5:1 A5:1 B5:2 | E6:1.5 C6:.5 A5:1 E5:1 | F5:1 A5:1 C6:2 | B5:1 G5:.5 E5:.5 G5:2 | D6:1.5 C6:.5 Ab5:1 F5:1 | G5:1 B5:1 D6:1.5 B5:.5 | C6:4"""
GA = "r:4 | r:2 B5:1 A5:1 | r:4 | r:2 F5:.5 A5:.5 C6:1 | r:4 | r:2 Ab5:1 F5:1 | r:4 | r:1 G5:1 E5:2 | r:2 E5:1 G5:1 | /D#5:2 F#5:2 | r:4 | /A5:3 r:1 | r:2 G5:1 E5:1 | /F5:2 D5:2 | B5:2 G5:2 | /E5:4"
VC, CC = "C | Am7 | F | G | E7 | Am | Dm7 | Fm6", "C | B7 | Am7 | F | Cmaj7 | Fm6 | G7 | C"
s = Song("Postcard from the Moon Hotel", 78, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Voices", 53, pan=-.3, mix=-5), "ac": track("Twelve String", 25, pan=-.4, mix=-4), "pn": track("Piano", 0, pan=.3, mix=-2), "gt": track("Glam Guitar", 29, pan=.35, mix=-3), "st": track("Strings", 48, mix=-5),
    "bs": track("Bass", 34, mix=0), "dr": kit("Retro Rock Kit", 1, gm=8)}, swing=.03, seed=1972, by="In the spirit of David Bowie")
BV = "0:6:R 6:2:R 8:4:5 12:4:A || 0:4:R 4:4:3 8:4:5 12:2:O 14:2:A || 0:6:R 6:2:5 8:6:R 14:2:A || 0:4:R 4:2:5 6:2:O 8:4:5 12:2:3 14:2:A"
PN = [("pn", "x...x...x...x...", 3, 60, 77, 1)]; ST = [("ac", "D...D.uuD.u.D.uu")]; ST2 = [("ac", "D.uuD.u.D.uuDuuu")]
s.sec("Intro", "C | Am7 | Fm6 | C", strum=ST, lead=("st", "r:2 G5:1 E5:1 | C5:2 E5:2 | Ab5:2 F5:1 D5:1 | E5:4", 0, 62, False), vel=.76)
s.sec("Verse 1", VC, 2, strum=ST, bass="0:15:R", drums=SOFT, lead=("ld", V + " | " + VB), vel=.84, words="""The porter took my gravity
And hung it on the wall
The lady at reception said
We don't get dark at all
There's coffee in the crater, dear
There's dancing after nine
And everybody asks me here
If everyone down there is fine""")
HOOK = "Oh, send my love to the weather\nSend my love to the rain\nI'm lighter than a feather\nAnd I can't come down again"
CH = dict(bass=BV, comp=PN, harm=("bv", 88), hold=[("st", 4, 57, 79, 84)], words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=G, fill=FILL, vel=1.0, strum=ST, lead=("ld", C), **CH)
s.sec("Verse 2", VC, 2, strum=ST, comp=PN, bass=BV, drums=G, lead=("ld", VX + " | " + VD), hold=[("st", 3, 57, 76, 58)], vel=.9, words="""I saw your house from the balcony
No bigger than a tear
I waved until my glove came off
It's still in orbit here
The band wears silver on their eyes
They only know one song
It goes: you're looking well tonight
It goes: it won't be long""")
s.sec("Chorus 2", CC, drums=G2, fill=FILL, vel=1.04, strum=ST2, lead=("ld", CB), **CH)
s.sec("Guitar", "Am7 | F | C | G | Am7 | F | Fm6 | G7", drums=G2, fill=FILL, bass=BV, comp=PN, hold=[("st", 4, 57, 79, 90)], lead=("gt", "/A5:2 G5:1 E5:1 | /C6:3 A5:1 | /G5:2 E5:1 G5:1 | /D6:3 B5:1 | /C6:2 A5:1 E5:1 | F5:1 A5:1 /C6:2 | Ab5:2 F5:1 D5:1 | /G5:4"), vel=1.04, crash=True)
s.sec("Chorus 3", CC, 2, drums=G2, fill=FILL, vel=1.09, strum=ST2, lead=[("gt", GA, 0, 70, False), ("ld", C + " | " + CD)], **CH)
s.sec("Outro", "C | Am7 | Fm6 | C", strum=ST, lead=("gt", "/G5:3 E5:1 | C5:2 A4:2 | /Ab4:2 D5:2 | C5:4", 0, 62, False), hold=[("st", 3, 57, 76, 60)], vel=.74, words="(spoken) Checking out is at noon. It's always noon")
s.end("C", ("ac", "pn"), 6)
s.own_drums = True; s.drums_over = -2; s.space = .9; s.ride = {"Verse 1": -1, "Chorus 3": 1}
s.tag = "singing, theatrical, glam rock, dramatic"; s.wet = .2
