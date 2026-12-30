from band import Song, track, kit
# no words: a head, two solos that answer it, and the head again
R = {"R": "x...x.o.x...x.o.", "P": "....x.......x...", "K": "x.........o....."}
R2 = {"R": "x...x.o.x...x.o.", "P": "....x.......x...", "K": "x.....o...x.....", "G": ".......g..g....g", "X": "............x..."}
HEAD = """r:1 D5:.5 F5:.5 G5:2 | A5:1.5 G5:.5 F5:1 D5:1 | C5:.5 D5:3.5 | r:4 | r:1 D5:.5 F5:.5 G5:1 A5:1 | C6:1.5 A5:.5 G5:1 F5:1 | D5:.5 E5:.5 D5:3 | r:4"""
HEAD2 = """r:1 Eb5:.5 Gb5:.5 Ab5:2 | Bb5:1.5 Ab5:.5 Gb5:1 Eb5:1 | Db5:.5 Eb5:3.5 | r:4 | r:1 D5:.5 F5:.5 G5:1 A5:1 | C6:1.5 A5:.5 G5:1 F5:1 | D5:.5 E5:.5 D5:3 | r:4"""
S1 = """r:2 A5:1 G5:.5 F5:.5 | D5:3 r:1 | r:1 F5:.5 G5:.5 A5:.5 C6:.5 A5:1 | G5:1.5 E5:.5 D5:2 | r:3 C5:.5 D5:.5 | F5:.5 D5:.5 A5:2 r:1 | G5:.5 A5:.5 G5:.5 F5:.5 D5:.5 C5:.5 A4:1 | D5:3 r:1 |
 r:1 Bb5:1 Ab5:.5 Gb5:.5 Eb5:1 | r:1 Db5:.5 Eb5:.5 Gb5:1 Ab5:1 | Bb5:.5 Db6:.5 Bb5:1 Ab5:2 | r:2 Gb5:.5 Ab5:.5 Bb5:1 | A5:1 C6:.5 A5:.5 G5:1 F5:1 | E5:.5 F5:.5 G5:.5 A5:.5 D5:2 | r:1 F5:.5 D5:.5 C5:1 A4:1 | D5:3.5 r:.5"""
S2 = """D4:.5 F4:.5 A4:.5 C5:.5 E5:.5 D5:.5 C5:.5 A4:.5 | F4:1 G4:.5 A4:.5 C5:1 r:1 | r:.5 A4:.5 C5:.5 D5:.5 F5:.5 E5:.5 D5:.5 C5:.5 | A4:1.5 G4:.5 E4:1 r:1 | D5:.5 E5:.5 F5:.5 G5:.5 A5:1 G5:.5 F5:.5 | E5:.5 C5:.5 A4:1 r:2 | r:.5 G4:.5 A4:.5 C5:.5 D5:.5 E5:.5 G5:1 | F5:.5 D5:1.5 r:2 |
 Eb5:.5 Gb5:.5 Bb5:.5 Ab5:.5 Gb5:.5 Eb5:.5 Db5:.5 Bb4:.5 | Ab4:1 Bb4:.5 Db5:.5 Eb5:1 r:1 | r:.5 Gb5:.5 F5:.5 Eb5:.5 Db5:.5 C5:.5 Bb4:.5 Ab4:.5 | Gb4:2 r:2 | A4:.5 C5:.5 D5:.5 F5:.5 G5:.5 A5:.5 C6:1 | A5:.5 G5:.5 F5:.5 D5:.5 C5:1 A4:1 | r:1 D5:.5 C5:.5 A4:.5 G4:.5 F4:.5 E4:.5 | D4:3 r:1"""
S3 = """r:1 A4:.5 C5:.5 D5:1 F5:1 | E5:.5 D5:.5 C5:1 A4:2 | r:2 G4:.5 A4:.5 C5:.5 D5:.5 | F5:1.5 E5:.5 C5:1 r:1 | A5:.5 G5:.5 E5:.5 C5:.5 D5:1 A4:1 | r:.5 F4:.5 A4:.5 C5:.5 E5:1.5 D5:.5 | C5:.5 A4:.5 G4:.5 F4:.5 E4:1 G4:1 | A4:1 D4:2 r:1"""
HEAD3 = """r:.5 C5:.5 D5:.5 F5:.5 G5:1 A5:1 | A5:1 C6:.5 G5:.5 F5:1 D5:1 | C5:.5 D5:2.5 A4:.5 C5:.5 | D5:2 r:2 | r:1 D5:.5 F5:.5 G5:.5 A5:.5 C6:1 | D6:1.5 C6:.5 A5:1 F5:1 | D5:.5 E5:.5 D5:2 F5:1 | D5:2 r:2"""
s = Song("Blue Hour, Fourth Floor", 126, {
    "ld": track("Trumpet", 56, mix=1), "sx": track("Saxophone", 65, pan=.25, mix=0), "pn": track("Piano", 0, pan=-.3, mix=-3), "vb": track("Vibraphone", 11, pan=.4, mix=-8),
    "bs": track("Upright Bass", 32, mix=1), "dr": kit("Roots Kit", -4, gm=0)}, swing=.32, unit=8, seed=59, by="In the spirit of Miles Davis")
A = "Dm11 | Dm7 | Dm11 | Dm9"; B = "Ebm11 | Ebm7 | Ebm11 | Ebm9"
W = "0:3.6:R 4:3.6:2 8:3.6:5 12:3.6:7 || 0:3.6:O 4:3.6:7 8:3.6:5 12:3.6:A || 0:3.6:R 4:3.6:5 8:3.6:O 12:3.6:5 || 0:3.6:7 4:3.6:5 8:3.6:2 12:3.6:A"
PN = [("pn", "......x.....x...", 4, 53, 72)]; PN2 = [("pn", "..x.....x.....x.", 4, 55, 76)]
s.sec("Intro", A, bass=W, comp=PN, vel=.78)
s.sec("Head", f"{A} | {A}", drums=R, bass=W, lead=("ld", HEAD), comp=PN, vel=.92)
s.sec("Head, up a half step", f"{B} | {A}", drums=R, bass=W, lead=("ld", HEAD2), comp=PN, vel=.94)
s.sec("Solo, trumpet", f"{A} | {A} | {B} | {A}", drums=R2, bass=W, lead=("ld", S1), comp=PN2, vel=.98)
s.sec("Solo, saxophone", f"{A} | {A} | {B} | {A}", drums=R2, bass=W, lead=("sx", S2), comp=PN2, hold=[("vb", 2, 65, 82, 56)], vel=1.04)
s.sec("Solo, piano", f"{A} | {A}", drums=R, bass=W, lead=("pn", S3, 12, 88), vel=.86)
s.sec("Head again", f"{A} | {A}", drums=R2, bass=W, lead=[("sx", HEAD3, -12, 74, False), ("ld", HEAD3)], comp=PN2, vel=1.06)
s.sec("Head, last time", f"{B} | {A}", drums=R2, bass=W, lead=[("sx", HEAD2, -12, 74, False), ("ld", HEAD2)], comp=PN2, vel=1.08)
s.sec("Outro", A, bass="0:15:R", comp=PN, vel=.7)
s.end("Dm9", ("pn",), 6)
