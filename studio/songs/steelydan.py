from band import Song, track, kit
# Uncle Des ran off with the tip jar and left the safe shut. The parrot heard every turn of the dial. Dry drums, an electric piano with better chords than anyone deserves, polite horns, and a narrator who keeps saying he wasn't there.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x..x....x.x....." "x..x......x..x..", "S": "....X..g.g..X..g" "....X..g.g..X.g.", "H": "x.x.x.x.x.x.x.xo"}
D2 = {"K": "x..x..x...x..x.." "x..x....x.x.....", "S": "....X..g.g..X..g" "....X.g..g..X..x", "H": "x.x.x.x.x.x.x.x.", "O": "..............x." "................"}
D3 = {"K": "x..x..x.x.x..x.." "x.x...x...x..x..", "S": "....X..g.g..X.g." "....X..g.gx.X..g", "R": "x.xxx.xxx.xxx.xx", "B": "x...x...x...x...", "C": "x..............." "................" "................" "................"}
LOW = {"K": "x.........x....." "x......x..x.....", "X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x..x....x.......", "S": "....X..gx.xx..XX", "1": "............xx..", "O": "..............x."}
VC, CC = "Em9 | A13 | Em9 | A13 | Cmaj7 | B7#9 | Em9 | A13", "Gadd9/B | Cmaj7 | Am7 | D7sus4 | Fmaj7 | E7#9 | Am9 | B7#9"
BC, SC = "Bbmaj7 | A7 | Abmaj7 | G13 | Gbmaj7 | F13 | Em9 | B7#9", "Em9 | A13 | Cmaj7 | B7#9 | Em9 | A13 | Fmaj7 | E7#9 | Am9 | D13 | Gmaj7 | Cmaj7 | F#m7b5 | B7#9 | Em9 | B7#9"
V1 = Q("""B4 D5 E5 D5 B4 D5 G4 B4 | C#5 E5 C#5 A4 E5 C#5:1 r | r B4 D5 G5 F#5 D5 B4 G4 | A4 C#5 E5 C#5 F#5:1 r:1 | E5:.25 E5:.25 G5 E5 C5 B4 C5 E5 G5 | F#5 D#5 F#5 A5 F#5 D#5:1 r | E5 E5 G5 D5 B4 D5 E5 D5 | C#5:1 E5 A4:1.5 r:1""")
V2 = Q("""G5 F#5 E5 D5 B4 D5 E5 G5 | F#5 E5 C#5 E5 A5:1 r:1 | B4 D5 G5 F#5 D5 B4 G5 D5 | E5 E5 G5:1 C#5:1 r:1 | G4:.25 C5:.25 E5 C5 G4 B4 E5 G5 E5 | D#5 F#5 D#5 B4 F#5:1 r:1 | B4 B4 D5 G5 F#5 D5 B4 D5 | E5:1 C#5 F#5:1.5 r:1""")
V3 = Q("""B4:.25 B4:.25 D5 B4 G4 B4 E5 D5 B4 | C#5 E5 G5 E5 F#5:1 r:1 | r D5 E5 G5 B5 G5 F#5 D5 | A4 C#5 E5:2 r:1 | E5:.25 E5:.25 G5 B5 G5 E5 C5 E5 B4 | A5 F#5 D#5 F#5 B4:1 r:1 | E5 G5 F#5 B5 r D5 G5 D5 | C#5:1 F#5 E5:1.5 r:1""")
V4 = Q("""B4 D5 E5 B4 D5 B4 G4 B4 | C#5 A4 C#5 E5 C#5:1 r:1 | B4 B4 E5 D5 B4 G5:1 F#5 | E5 C#5 A4:2 r:1 | G4:.25 G4:.25 C5 E5 C5 B4 G4 C5 E5 | D#5 F#5 A5 F#5 D#5:1 r:1 | G4 B4 E5 D5 B4 D5 G5 F#5 | E5:1 C#5 A4:1.5 r:1""")
C1 = Q("r D5 G5:1 D5 B5:1 A5 | G5:1 E5:1.5 r:1.5 | C5 E5 A5:1 G5 E5:1 C5 | D5:2.5 r:1.5 | r C5 F5:1 A5 C6:1 A5 | G#5:1 B5 E5:1.5 r:1 | r A4 C5 E5 E5 G5 B5:1 | A5:1 F#5:1.5 r:1.5")
C2 = Q("r B4 D5:1 G5 A5:1 B5 | B5:1 G5:1.5 r:1.5 | E5 G5 C6:1 A5 G5:1 E5 | A5:2.5 r:1.5 | r E5 A5:1 C6 F5:1 A5 | B5:1 G#5 D5:1.5 r:1 | r C5 E5 B5 B5 A5 C6:1 | B5:1 D#5:1.5 r:1.5")
C3 = Q("r G5 B5:1 A5 D6:1 B5 | C6:1 B5:1.5 r:1.5 | A5 C6 G5:1 A5 C6:1 A5 | G5:2.5 r:1.5 | r A5 C6:1 A5 E5:1 C5 | D5:1 E5 G#5:1.5 r:1 | r E5 G5 C6 C6 B5 A5:1 | F#5:1 B5:1.5 r:1.5")
BR = Q("r D5 F5:1 A5 D5:1 F5 | E5:1 G5 C#5:1.5 r:1 | Eb5 G5 C6:1 G5:1 r:1 | F5:1 E5 B4:1.5 r:1 | Db5:1 F5 Bb5:1 F5 Db5:1 | C5:1 Eb5 A5:1.5 r:1 | E5 G5 B5:1.5 D5 G5 D5 | D#5 F#5:1.5 r:2")
SOLO = Q("""r /B5:1 D6 /F#6 E6 D6 B5 | /C#6:.25 D6:.25 C#6 A5 F#5 G5 E5 C#5:1 | r G5 /B5 E6 D6 B5 A5 G5 | /D#6:1.5 F#6 D6 A5 F#5:1 | G5:.25 A5:.25 B5 D6 E6 /F#6:1.5 D6 | /E6 C#6 A5 F#5 /G5 A5 C#6 E6 | r /C6 E6 G6 E6 C6 A5 F5 | /G#5:1 B5 D6 /G6 E6 D6 B5 |
 /C6:.33 B5:.33 A5:.34 E5 G5 /B5:1.5 A5 | F#5 A5 B5 C6 /E6 D6 B5 A5 | /B5:1 D6 G5 F#5 A5 D6:1 | E5 G5 B5 D6 /C6:1.5 B5 | A5 C6 E6 /A6 G6 E6 C6 A5 | /F#5 A5 B5 D6 /D#6:1 F#6 A6 | /G6:1.5 F#6 D6 B5 G5 F#5 | /D#5 F#5 A5 D6 /B5:1.5 r""")
OUTG = Q("/D6 B5 G5 B5 /E6:1.5 D6 | /C#6 E6 F#6 E6 /C#6 A5 F#5:1 | r /G5 B5 D6 /F#6 D6 B5 G5 | /A5:.25 B5:.25 C#6 E6 G6 /F#6:1.5 r | /E6 G6 E6 D6 B5 D6 /E6:1 | /G6 E6 C#6 A5 /C#6:1 E6 F#6 | /B5:1.5 D6 F#6 E6 D6 B5 | /C#6:1 A5 F#5 /E5:1.5 r")
HRN = Q("r:2.5 A5:.5' B5:.5' D6:.5' | r:2 G5:1 E5:1 | r:2.5 G5:.5' A5:.5' C6:.5' | r:1 C6:1 A5:2 | r:2.5 A5:.5' C6:.5' E6:.5' | r:2 G#5:1 D6:1 | r:2.5 G5:.5' B5:.5' C6:.5' | A5:.5' r:.5 F#5:.5' r:.5 D#5:1 A5:1")
HRL = Q("r:2.5 D5:.5' G5:.5' B5:.5' | r:2 E5:1 B4:1 | r:2.5 C5:.5' E5:.5' G5:.5' | r:1 A5:1 G5:2 | r:2.5 F5:.5' A5:.5' C6:.5' | r:2 E5:1 G#5:1 | r:2.5 E5:.5' G5:.5' A5:.5' | F#5:.5' r:.5 D#5:.5' r:.5 B4:1 F#5:1")
AN = Q("r:4 | r:3 /G5 E5 | r:4 | r:2.5 /C#6 A5 G5 | r:4 | r:3 /D6 A5 | r:4 | r:2.5 /E5 G5 B5")
AN2 = Q("r:4 | r:2.5 /F#5 A5 C#6 | r:4 | r:3 /E6 C#6 | r:4 | r:3 /F#5 D#5 | r:4 | r:2.5 /B5 G5 E5")
s = Song("The Parrot Knows the Number", 112, {
    "ld": track("The Tune", 54, mix=0), "ep": track("Electric Piano", 4, pan=-.2, mix=-2), "cv": track("Clavinet", 7, pan=.45, mix=-8), "g1": track("Clean Guitar", 27, pan=-.5, mix=-6), "so": track("Lead Guitar", 28, pan=.15, mix=-1), "tp": track("Trumpet", 56, pan=.35, mix=-7),
    "sx": track("Saxophone", 65, pan=-.3, mix=-7), "vb": track("Vibraphone", 11, pan=.4, mix=-9), "bv": track("Voices", 53, pan=.2, mix=-6), "bs": track("Bass", 34, mix=2), "dr": kit("Portland Kit", 0, gm=8)}, swing=.12, seed=1977, by="In the spirit of Steely Dan")
E1, E2, E0 = [("ep", "x..x..x...x..x.." "..x...x.x..x....", 4, 55, 75)], [("ep", "x.....x..x..x..." "x..x..x...x...x.", 4, 57, 77)], [("ep", "x.........x.....", 4, 55, 74)]
G1 = [("g1", "....m..u....m.u." "....m..u..u.m...")]; CV = [("cv", "..x..x....x..x.." "x..x....x..x..x.", 3, 57, 74)]
B1 = "0:3:R! 3:1:R 6:2:O 10:2:R 12:2:5 14:2:7 || 0:3:R! 3:1:5 6:3:R 10:2:3 12:2:5 14:2:A || 0:2:R! 3:2:O 6:2:7 8:2:5 11:1:R 12:2:3 14:2:R || 0:3:R! 4:2:5 7:1:6 8:3:R 12:2:3 14:2:A"
B2 = "0:3:R! 3:3:R 6:2:5 8:3:O 11:1:5 12:2:3 14:2:A || 0:3:R! 4:2:3 6:2:5 8:2:7 10:2:5 12:2:3 14:2:A || 0:2:R! 3:1:R 4:2:5 7:1:R 8:3:O 12:2:7 14:2:5"
HIT = "r:4 | r:2.5 G4:.5' A4:.5' C#5:.5' | r:4 | r:4 | r:4 | r:2.5 A4:.5' B4:.5' D#5:.5' | r:4 | r:3 C#5:.5' F#5:.5'"
s.sec("Office hours", "Em9 | A13 | Cmaj7 | B7#9", comp=E1, bass=B1, drums=LOW, fill=FILL, lead=[("so", Q("r /B5 G5 F#5 /D5:1.5 r | r:2 /C#5 E5 F#5 A5 | /B5:1 G5 E5 /D5:1 r:1 | r:1.5 /F#5 A5 D6 /D#6:1"), 0, 78, False), ("vb", "r:4 | F#5:2 r:2 | r:4 | D5:1 F#5:1 r:2", 0, 60, False)], vel=.84)
s.sec("Verse 1", VC, comp=E1, bass=B1, drums=D1, strum=G1, lead=("ld", V1), vel=.86, words="""Uncle Des kept the books for a dinner club in Reno
He kept a parrot in the office by the safe
He'd say the numbers softly while he turned the dial slowly
And the parrot only blinked and held its place""")
s.sec("Verse 2", VC, comp=E1 + CV, bass=B1, drums=D1, fill=FILL, strum=G1, lead=[("sx", HIT, 0, 68, False), ("so", AN, 0, 62, False), ("ld", V2)], vel=.89, words="""Then Des went out for limes and he turned up in Belize
With the dancer and the hostess and the tip jar
The owners sent for locksmiths and a man with a degree
And the bird said, what a lovely set you are""")
HOOK = "The parrot knows the number\nBut he won't say it for bread\nHe'll do the phone, he'll do the door\nHe'll do the last thing that Des said"
CH = dict(bass=B2, fill=FILL, crash=True)
s.sec("Chorus 1", CC, comp=E2, drums=D2, strum=G1, lead=[("tp", HRN, 0, 70, False), ("sx", HRL, 0, 68, False), ("ld", C1)], harm=("bv", 88), vel=1.0, words=HOOK, **CH)
s.sec("Verse 3", VC, comp=E1 + CV, bass=B2, drums=D2, fill=FILL, strum=G1, lead=[("so", AN2, 0, 64, False), ("tp", HIT.replace("G4:.5' A4:.5' C#5:.5'", "A4:.5' C#5:.5' G5:.5'"), 0, 62, False), ("ld", V3)], vel=.91, words="""They tried him with a mirror, and they tried him with a cheese
They tried him with a woman from the coast
He did a perfect pouring of a double over ice
He did my laugh. That bothered me the most""")
s.sec("Chorus 2", CC, comp=E2 + CV, drums=D3, strum=G1, lead=[("tp", HRN.replace("A5:.5' B5:.5' D6:.5'", "B5:.5' A5:.5' G5:.5'"), 0, 74, False), ("sx", HRL, 0, 70, False), ("ld", C2)], harm=("bv", 92), vel=1.03, words=HOOK, **CH)
s.sec("My statement", BC, comp=E0, bass="0:6:R 8:4:5 14:2:A", drums=LOW, fill=FILL, hold=[("bv", 4, 55, 73, 50)], lead=[("vb", "r:3 F5:1 | r:2.5 C#5:.5 E5:.5 G5:.5 | r:3 C5:1 | r:2.5 D5:.5 F5:.5 B5:.5 | r:4 | r:2.5 A4:.5 C5:.5 Eb5:.5 | r:4 | r:2 D#5:.5 F#5:.5 A5:.5 D6:.5", 0, 58, False), ("ld", BR)], vel=.86, words="""I'm just the man who does the lights
I was never in the room
Ask anyone who's still in town
That's a bird. What could he assume?""")
s.sec("Guitar", SC, comp=E2 + CV, bass=B2, drums=D3, fill=FILL, strum=G1, lead=[("tp", " | ".join(["r:4"] * 8) + " | r:4 | r:2.5 F#5:.5' A5:.5' B5:.5' | r:4 | r:2.5 G5:.5' B5:.5' C6:.5' | r:4 | r:3 A5:.5' D#5:.5' | r:4 | r:1 D5:.5' F#5:.5' A5:2", 0, 70, False), ("so", SOLO, 0, 94, False)], vel=1.03, crash=True)
s.sec("Verse 4, balcony", VC, comp=E0, bass="0:6:R 7:1:R 8:4:5 14:2:A || 0:10:R 14:2:A", drums=LOW, lead=[("vb", "r:4 | r:3 E5:.5 G5:.5 | r:4 | r:3 C#5:.5 F#5:.5 | r:4 | r:3 A5:.5 D#5:.5 | r:4 | r:3 G5:.5 F#5:.5", 0, 54, False), ("ld", V4)], vel=.79, words="""Now I've got a little place here, balcony and pool
And a cage with the best view of the bay
I bought him at the auction, I was only being kind
And I'm up to the third digit as of May""")
s.sec("Chorus 3", CC, 2, comp=E2 + CV, drums=D3, strum=G1, lead=[("tp", HRN + " | " + HRN.replace("G5:1 E5:1", "B5:1 G5:1").replace("C6:1 A5:2", "D5:1 C6:2"), 0, 78, False), ("sx", HRL + " | " + HRL.replace("E5:1 B4:1", "G5:1 E5:1"), 0, 74, False), ("so", " | ".join(["r:4"] * 9) + " | r:2.5 /G5:.5 B5:.5 E6:.5 | r:4 | r:2.5 /A5:.5 C6:.5 D6:.5 | r:4 | r:2.5 /B5:.5 D6:.5 G6:.5 | r:4 | r:2.5 /D#6:.5 A5:.5 F#5:.5", 0, 72, False), ("ld", C3 + " | " + C2)], harm=("bv", 98), vel=1.07, words=HOOK + "\n" + HOOK, **CH)
s.sec("Third digit", VC, comp=E1 + CV, bass=B1, drums=D2, fill=FILL, strum=G1, lead=[("so", OUTG, 0, 88, False), ("bv", "r:4 | C#5:1 E5:1.5 r:1.5 | r:4 | A4:1 C#5:1.5 r:1.5 | r:4 | D#5:1 F#5:1.5 r:1.5 | r:4 | E5:1 C#5:1.5 r:1.5", 0, 80, False), ("sx", "r:4 | A4:1 C#5:1.5 r:1.5 | r:4 | F#4:1 A4:1.5 r:1.5 | r:4 | B4:1 D#5:1.5 r:1.5 | r:4 | C#5:1 A4:1.5 r:1.5", 0, 62, False)], vel=.98, words="""(he knows) (he knows)
(spoken) Left. No. The other left""")
s.end("Em9", ("ep", "vb"), 6)
s.own_drums = True; s.drums_over = -3; s.space = .5; s.ride = {"Verse 1": -1, "Verse 4, balcony": -1, "Chorus 3": 1}
s.feel = "funk"; s.tag = "singing, dry, sardonic, jazz pop, close"; s.wet = .08
