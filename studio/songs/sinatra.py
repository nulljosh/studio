from band import Song, track, kit
# Closing time in a hotel bar. The band swings like it's still ten o'clock; the man at the piano knows better.
D1 = {"R": "x...x.x.x...x.x.", "P": "....x.......x...", "K": "o.......o......."}
D2 = {"R": "x...x.x.x...x.x.", "P": "....x.......x...", "K": "x.......x.o.....", "S": "......g...g...g." "..g...g.......g." "..g.......g...g." "......x...g...x."}
D3 = {"R": "x...x.x.x...x.x.", "P": "....x.......x...", "K": "x..x....x.....x." "x.......x.x.....", "S": "....X.g.....X.g." "....X.g...g.X.x.", "C": "x..............." "................"}
FILL = {"K": "x.......x.......", "S": "..x.x.x.x.x.XxXX", "2": "......x...x....."}
VC, CC, BC = "Cmaj7 | A7 | Dm7 | G7 | Em7 | A7 | Dm7 | G7", "Fmaj7 | Fm6 | Em7 | A7 | Dm7 | G7 | Cmaj7 | C7", "Fmaj7 | F#dim7 | C/G | A7 | D7 | D7 | Dm7 | G7"
V1 = """r:1 E4:.5 G4:.5 B4:1 G4:1 | A4:1.5 G4:.5 E4:1 r:1 | r:.5 F4:.5 A4:.5 C5:.5 A4:1 F4:1 | D4:2 r:2 | r:1 G4:.5 B4:.5 D5:1.5 B4:.5 | C#5:1 A4:.5 G4:.5 E4:1 r:1 | F4:.5 A4:.5 D5:1 C5:1 A4:1 | B4:1.5 G4:.5 F4:1 r:1"""
V2 = """G4:1 C5:.5 E5:.5 D5:1 C5:1 | r:.5 A4:.5 C#5:.5 E5:.5 G5:1 E5:1 | F5:1.5 D5:.5 A4:1 r:1 | B4:.5 D5:.5 F5:1 D5:1 B4:1 | r:.5 B4:.5 D5:1 G5:.5 D5:.5 B4:1 | E5:1.5 C#5:.5 A4:1 r:1 | r:.5 D5:.5 C5:.5 A4:.5 F4:1 A4:1 | G4:1 B4:1 D5:1 r:1"""
V3 = """r:.5 E5:.5 E5:.5 D5:.5 B4:1 G4:1 | E5:1 C#5:1 A4:1 r:1 | A4:.5 D5:.5 F5:1.5 E5:.5 D5:1 | D5:.5 B4:.5 G4:2 r:1 | G5:1 E5:.5 D5:.5 B4:1 r:1 | r:.5 C#5:.5 E5:.5 G5:.5 A5:1 G5:1 | F5:1 D5:1 C5:.5 A4:.5 D5:1 | F5:1.5 D5:.5 B4:1 r:1"""
C1 = """C5:1 E5:1.5 C5:.5 A4:1 | Ab4:1 C5:1 D5:1 r:1 | B4:1.5 D5:.5 G5:1 E5:1 | C#5:2 A4:1 r:1 | D5:1 F5:.5 D5:.5 A4:1 C5:1 | B4:.5 D5:.5 F5:1.5 D5:.5 r:1 | E5:1.5 G5:.5 E5:1 C5:1 | Bb4:2 G4:1 r:1"""
C2 = """A5:1.5 G5:.5 E5:1 C5:1 | F5:1 D5:.5 C5:.5 Ab4:1 r:1 | G5:1 B5:1 G5:.5 E5:.5 D5:1 | E5:1.5 G5:.5 C#5:1 r:1 | F5:.5 A5:.5 C6:1.5 A5:.5 F5:1 | D5:1 F5:1 B4:1 r:1 | G5:1 E5:1 D5:.5 E5:.5 B4:1 | C5:2 E5:1 r:1"""
BR = """A4:1 C5:1 E5:1.5 C5:.5 | C5:1 A4:.5 C5:.5 Eb5:1 r:1 | E5:1.5 G5:.5 E5:1 C5:1 | C#5:1 E5:2 r:1 | F#5:1 D5:.5 F#5:.5 A5:1 F#5:1 | E5:.5 D5:.5 C5:1 A4:1 r:1 | D5:1 F5:1 A5:1 F5:1 | G5:1.5 F5:.5 D5:1 r:1"""
TP = """r:.5 G5:.5 E5:.5 G5:.5 B5:1 G5:1 | A5:.5 G5:.5 E5:.5 C#5:.5 A4:1 r:1 | D5:.5 F5:.5 A5:.5 C6:.5 A5:1 F5:1 | r:.5 B5:.5 A5:.5 G5:.5 F5:.5 D5:.5 B4:1 | r:1 D5:.5 E5:.5 G5:.5 B5:.5 D6:1 | C#6:1 A5:.5 G5:.5 E5:1 r:1 | F5:.5 A5:.5 D5:.5 F5:.5 C6:1 A5:1 | G5:.5 F5:.5 D5:.5 B4:.5 G4:1 r:1"""
SH1 = "r:4 | r:2 G5:.5' E5:.5' C#5:1 | r:4 | r:2.5 F5:.5' D5:.5' B4:.5 | r:4 | r:2.5 E5:.5' G5:1 | r:4 | r:2 D5:.5' F5:.5' B5:1"
SH2 = "r:3 A5:.5' C6:.5' | r:4 | r:3 G5:.5' D6:.5 | r:2 E5:.5' G5:1.5 | r:3 F5:.5' A5:.5' | r:4 | r:2 G5:.5' B5:.5' G5:1 | r:1 Bb5:.5' G5:.5' E5:1 r:1"
WALK = "0:4:R 4:4:3 8:4:5 12:4:A || 0:4:R 4:4:2 8:4:3 12:4:A || 0:4:R 4:4:5 8:4:O 12:4:A || 0:4:O 4:4:7 8:4:5 12:4:A || 0:4:R 4:4:6 8:4:5 12:4:3"
B = ("up", WALK)
s = Song("Leave the Bottle, Close the Blinds", 126, {
    "ld": track("The Tune", 66, mix=0), "tp": track("Trumpets", 56, pan=.35, mix=-4), "tb": track("Trombones", 57, pan=-.35, mix=-5), "st": track("Strings", 48, pan=-.1, mix=-7), "vb": track("Vibraphone", 11, pan=.5, mix=-11),
    "pn": track("Piano", 0, pan=-.25, mix=-4), "up": track("Upright Bass", 32, mix=2), "dr": kit("Speakeasy Kit", -1, gm=32)}, swing=.32, unit=8, seed=1958, by="In the spirit of Frank Sinatra")
P1 = [("pn", "..x...x.......x.", 4, 55, 74)]; P2 = [("pn", "x..x....x..x....", 4, 57, 77), ("tb", "..x...........x.", 3, 48, 65)]
s.sec("Intro", "Fmaj7 | Fm6 | Em7 A7 | Dm7 G7", drums=D1, bass=B, comp=P1, lead=("tp", "C6:1.5 A5:.5 E5:2 | D5:1 Ab5:1 F5:2 | G5:1 E5:1 C#5:1 E5:1 | F5:1 D5:1 B4:2", 0, 78, False), hold=[("st", 4, 57, 76, 66)], vel=.9)
s.sec("Verse 1", VC, drums=D1, bass=B, comp=P1, lead=("ld", V1), vel=.84, words="""The barman's stacking chairs up
The band is packing brass
There's one more song in the piano
And a half an inch in my glass""")
s.sec("Verse 2", VC, drums=D2, bass=B, comp=P1, lead=[("tp", SH1, 0, 66, False), ("ld", V2)], hold=[("st", 3, 57, 74, 52)], vel=.9, words="""She left me for a dentist
A fella with a boat
I hope he gets her laughing
I hope the damn thing floats""")
HOOK = "So leave the bottle, close the blinds\nDon't let me see the time\nI've lost my hat, I've lost my mind\nBut the walk home's still all mine"
CH = dict(bass=B, comp=P2, words=HOOK, crash=True, hold=[("st", 4, 57, 79, 74)])
s.sec("Chorus 1", CC, drums=D2, fill=FILL, vel=.98, lead=[("tp", SH2, 0, 78, False), ("ld", C1)], **CH)
s.sec("Trumpet", VC, drums=D3, fill=FILL, bass=B, comp=P2, lead=("tp", TP, 0, 90, False), hold=[("vb", 3, 60, 77, 46)], vel=1.0)
s.sec("Bridge", BC, drums=D1, fill=FILL, bass=B, comp=P1, lead=("ld", BR), hold=[("st", 4, 57, 79, 78), ("tb", 3, 48, 65, 52)], vel=.9, words="""And if the moon asks after me
Tell it I went by the shore
I've got nobody waiting up
So I can't be late any more""")
s.sec("Verse 3", VC, drums=D2, bass=B, comp=P1, lead=[("tp", SH1, 0, 70, False), ("ld", V3)], hold=[("vb", 2, 64, 79, 44)], vel=.92, words="""Here's to the ones who loved us
Here's to the ones who quit
Here's to the fella playing
He never missed a bit""")
s.sec("Chorus 2", CC, drums=D3, fill=FILL, vel=1.06, lead=[("tp", SH2, 0, 88, False), ("ld", C2)], **CH)
s.sec("One more time", CC, drums=D3, fill=FILL, vel=1.1, lead=[("tp", SH2.replace("A5:.5' C6:.5'", "C6:.5' A5:.5'").replace("G5:.5' D6:.5", "B5:.5' G5:.5"), 0, 92, False), ("ld", C1.replace("E5:1.5 G5:.5 E5:1 C5:1 | Bb4:2 G4:1 r:1", "G5:1.5 B5:.5 G5:1 E5:1 | E5:2 C5:1 r:1"))], **{**CH, "words": "So leave the bottle, close the blinds\nI'll see myself to the door\nI've lost my hat, I'll be just fine\nI didn't look good in it anyhow"})
s.end("C6", ("pn", "tb"), 5)
s.own_drums = True; s.drums_over = -4; s.space = .9; s.ride = {"Verse 1": -1, "One more time": 1}
