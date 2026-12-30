from band import Song, track, kit
V = """r:.5 D4:.5 F#4:.5 A4:.5 B4:1 A4:.5 F#4:.5 | E4:.5 F#4:.5 A4:1.5 r:1.5 | r:.5 B4:.5 D5:.5 C#5:.5 B4:.5 A4:.5 F#4:.5 E4:.5 | F#4:2.5 r:1.5 |
 r:.5 F#4:.5 A4:.5 B4:.5 D5:1.5 C#5:.5 | B4:.5 A4:.5 E5:1.5 D5:.5 r:1 | r:.5 B4:.5 A4:.5 G4:.5 B4:.5 A4:.5 F#4:.5 E4:.5 | D4:2.5 r:1.5"""
C = """F#5:1.5 E5:.5 D5:1 B4:1 | C#5:.5 E5:1.5 A4:1 r:1 | B4:1 D5:.5 F#5:.5 E5:1 D5:1 | A4:3 r:1 | G5:1.5 F#5:.5 D5:1 B4:1 | C#5:.5 E5:1.5 F#5:1 r:1 | E5:1 D5:.5 B4:.5 A4:1 E4:1 | D4:3 r:1"""
VB = """A4:1 F#4:.5 E4:.5 D4:1 F#4:1 | r:.5 C#5:.5 B4:.5 A4:.5 E5:1 C#5:1 | D5:1.5 B4:.5 G4:1 A4:1 | A4:.5 F#4:1.5 r:2 | B4:.5 D5:.5 F#5:1 E5:.5 D5:.5 B4:1 | E5:1 D5:1 A4:2 | r:1 G4:.5 A4:.5 B4:.5 D5:.5 B4:.5 A4:.5 | F#4:3 r:1"""
VX = """r:1 F#5:.5 E5:.5 D5:.5 A4:.5 F#4:1 | A4:.5 C#5:.5 E5:1 F#5:.5 E5:.5 C#5:1 | B4:1 D5:1 B4:.5 A4:.5 G4:1 | A4:1 F#4:1 D4:1 r:1 | r:.5 B4:.5 F#4:.5 B4:.5 D5:1 E5:1 | D5:.5 E5:.5 A5:1 G5:.5 E5:.5 D5:1 | B4:1.5 D5:.5 G5:1 F#5:.5 D5:.5 | A4:1 B4:1 D5:1 r:1"""
VD = """D5:1.5 E5:.5 F#5:1 D5:1 | C#5:1 A4:.5 B4:.5 C#5:1 r:1 | r:.5 D5:.5 G5:.5 F#5:.5 D5:1 B4:1 | A4:.5 D5:.5 F#5:2 r:1 | F#5:1 D5:.5 B4:.5 A4:.5 B4:.5 D5:1 | E5:1.5 D5:.5 G4:1 A4:1 | B4:.5 A4:.5 G4:1 D5:1 B4:1 | A4:1 F#4:.5 E4:.5 D4:2"""
CB = """D5:1 F#5:1.5 E5:.5 D5:1 | E5:1.5 C#5:.5 B4:1 A4:1 | G5:1 F#5:.5 D5:.5 B4:1 D5:1 | F#5:2 A5:1 r:1 | B5:1 A5:.5 G5:.5 F#5:1 D5:1 | E5:1 C#5:.5 A4:.5 C#5:1 r:1 | G5:1.5 F#5:.5 E5:1 B4:1 | D5:3 r:1"""
CD = """A5:1.5 F#5:.5 D5:1 C#5:1 | E5:.5 A5:1.5 C#5:1 B4:1 | D5:1 G5:.5 A5:.5 B5:1 A5:1 | F#5:1 E5:1 D5:1 A4:1 | B5:1.5 A5:.5 F#5:1 D5:1 | A5:.5 F#5:1.5 E5:1 C#5:1 | B4:1 E5:.5 F#5:.5 G5:1 E5:1 | F#5:1 D5:3"""
VC, CC = "Dmaj9 | A6 | Gmaj9 | Dmaj9 | Bm11 | A7sus4 | Gmaj9 | D6", "Bm9 | Aadd9 | Gmaj9 | Dmaj9 | Gmaj9 | F#m7 | Em9 | Dmaj9"
s = Song("Map of the Lake Road", 86, {
    "ld": track("Flute", 73, mix=0), "ac": track("Open Guitar", 25, pan=-.25, mix=0), "a2": track("High Guitar", 24, pan=.4, mix=-5), "pn": track("Piano", 0, pan=.2, mix=-7), "vb": track("Vibraphone", 11, pan=.5, mix=-9),
    "bs": track("Singing Bass", 35, mix=-1), "dr": kit("Roots Kit", -7, gm=32)}, swing=.04, seed=71, by="In the spirit of Joni Mitchell")
AC = [("ac", "R 3 2 1 3 2 4 1 || R 2 3 1 2 4 1 2 || R 1 2 3 1 4 2 3 || R 4 2 1 3 1 2 4")]; ST = [("ac", "D..u.uD...uuD.u.")]; ST2 = [("ac", "D.uu.uD.D.uuD.uu")]; HI = [("a2", ". 1 . 2 1 . 3 .", 5)]
BR = {"H": "x.o.x.o.x.o.x.o.", "X": "........x......."}
BV = "0:6:R 6:4:5 10:6:O || 0:7:R 8:3:3 12:4:A || 0:3:R 3:5:O~ 8:4:5 12:4:3 || 0:6:R 6:6:7 12:2:5 14:2:A"
s.sec("Intro", "Dmaj9 | A6 | Gmaj9 | Dmaj9", pick=AC, vel=.82)
s.sec("Verse 1", VC, 2, pick=AC, lead=("ld", V + " | " + VB), vel=.84, words="""I stitched the lake road on a blanket
Blue for the water, green for the hill
I put a cross where the canoe goes
And a circle where you're standing still
I sewed the pines like a choir there
Leaning in to hear the shore
I sewed the wind as a signature
I don't sign that name any more""")
HOOK = "Oh, the map is never the water\nThe line is never the land\nI can fold you into a quarter\nBut I can't hold you in my hand"
s.sec("Chorus 1", CC, strum=ST, pick=HI, bass=BV, lead=("ld", C), hold=[("vb", 2, 66, 83, 60)], vel=.96, words=HOOK)
s.sec("Verse 2", VC, 2, pick=AC + HI, bass=BV, drums=BR, lead=("ld", VX + " | " + VD), vel=.88, words="""You sent a card from the desert
All that sky with no lid
You said that silence was better
I said it always is
And I went walking on thin ice
In your brother's borrowed boots
It drew a map underneath me
Blue lines running down like roots""")
s.sec("Chorus 2", CC, strum=ST2, pick=HI, bass=BV, drums=BR, lead=("ld", CB), hold=[("vb", 2, 66, 83, 66)], vel=1.0, words=HOOK)
s.sec("Bridge", "Fmaj9 | Cadd9 | Gmaj9 | Dmaj9 | Fmaj9 | Cadd9 | Em9 | A7sus4", comp=[("pn", "x.....x.x...x...", 4, 57, 76, 1)], bass="0:15:R", lead=("ld", "A4:1 C5:.5 E5:.5 G5:1 E5:1 | D5:.5 E5:1.5 C5:1 r:1 | B4:1 D5:.5 F#5:.5 A5:1 F#5:1 | E5:3 r:1 | A4:1 C5:.5 E5:.5 G5:1 A5:1 | G5:.5 E5:1.5 D5:1 r:1 | B4:1 D5:.5 E5:.5 F#5:1 G5:1 | E5:3 r:1"), vel=.86, words="""Somebody's daughter, somebody's stranger
Somebody rowing alone
I was the lantern, I was the danger
I was the long way home""")
s.sec("Chorus 3", CC, 2, strum=ST2, pick=HI, bass=BV, drums=BR, lead=("ld", C + " | " + CD), hold=[("vb", 2, 66, 83, 72)], comp=[("pn", "x.......x.......", 3, 57, 76)], vel=1.05, words=HOOK)
s.sec("Outro", "Dmaj9 | A6 | Gmaj9 | Dmaj9", pick=AC, lead=("ld", "F#5:2 E5:1 D5:1 | C#5:1.5 B4:.5 A4:2 | B4:1 D5:1 G4:2 | A4:3 r:1", 0, 66, False), vel=.74)
s.end("Dmaj9", ("ac",), 6)
s.own_drums = True; s.drums_over = -4; s.space = .8
s.tag = "singing, clear high folk soprano, wistful"; s.wet = .18
