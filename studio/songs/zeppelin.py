from band import Song, track, kit
# A rooster on a barn roof that points at the storm. Starts on a porch with one acoustic guitar, ends with the roof off.
D1 = {"K": "x..x......x..x.." "x..x......xx....", "S": "....X.......X...", "H": "x...x...x...x..."}
D2 = {"K": "x.x...x..x.x...." "x..x..x...x..x..", "S": "....X..g....X..g" "....X.g.....X...", "O": "x...x...x...x..."}
D3 = {"K": "x.x...x..x.x...." "x..x..x...x..xx.", "S": "....X..g....X..g" "....X.g.....X.XX", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.....x.....x...", "S": "X.XX..X.XX......", "1": "....XX..........", "2": "..........XX....", "3": "............XXXX"}
VA, VC, CC, SC = "Em | G | D | A | Em | C | D | Em", "Em | Em | A | A | Em | Em | C | D", "C | G | D | Em | C | G | A | B7", "Em | D | A | Em | Em | G | A | B7"
R1 = "E3:.5 E3:.5 r:.5 G3:.5 A3:.5 r:.5 D4:.5 B3:.5 | r:.5 E3:.5 G3:.5 E3:.5 A3:.5 Bb3:.5 A3:.5 G3:.5"
R2 = "E3:.5 E3:.5 r:.5 G3:.5 A3:.5 r:.5 D4:.5 E4:.5 | D4:.5 B3:.5 A3:.5 G3:.5 E3:1 r:.5 D3:.5"
R3 = "A3:.5 A3:.5 r:.5 C4:.5 D4:.5 r:.5 G4:.5 E4:.5 | r:.5 A3:.5 C4:.5 A3:.5 D4:.5 Eb4:.5 D4:.5 C4:.5"
R4 = "C3:1 C4:.5 G3:.5 r:.5 C3:.5 E3:.5 G3:.5 | D3:1 D4:.5 A3:.5 r:.5 D3:.5 F#3:.5 A3:.5"
R5 = "E3:.5 G3:.5 A3:.5 E3:.5 r:.5 B3:.5 D4:.5 B3:.5 | A3:.5 G3:.5 E3:.5 r:.5 E3:.5 D3:.5 E3:1"
RV = f"{R1} | {R3} | {R2} | {R4}"; RW = f"{R5} | {R3} | {R1} | {R4}"
low = lambda r: r.replace("C3:", "C4:").replace("D3:", "D4:")  # a bass stops at E
def both(r, v=88): return [("fz", r, -12, v, False), ("bs", low(r), -24, v + 4, False)]
V1 = """r:1 E4:.5 G4:.5 B4:1 B4:.5 G4:.5 | D5:1.5 B4:.5 G4:1 r:1 | r:.5 A4:.5 D5:.5 F#5:.5 D5:1 A4:1 | C#5:1.5 A4:.5 E4:1 r:1 | r:1 B4:.5 E5:.5 G5:1 E5:.5 B4:.5 | C5:1 E5:.5 C5:.5 G4:1 r:1 | r:.5 D5:.5 F#5:.5 D5:.5 A4:1 D5:1 | B4:.5 G4:.5 E4:2 r:1"""
V2 = """r:.5 E5:.5 G5:.5 E5:.5 D5:.5 B4:.5 G4:1 | B4:.5 D5:.5 E5:1.5 B4:.5 r:1 | r:.5 E5:.5 A5:.5 G5:.5 E5:.5 C#5:.5 A4:1 | C#5:.5 E5:.5 A5:1 E5:1 r:1 | G5:.5 G5:.5 E5:.5 B4:.5 D5:1 E5:1 | r:.5 B4:.5 G5:1 E5:.5 D5:.5 B4:1 | r:.5 C5:.5 E5:.5 G5:.5 E5:1 C5:1 | D5:.5 F#5:.5 A5:1.5 F#5:.5 r:1"""
V3 = """B4:.5 E5:.5 E5:.5 G5:.5 E5:1 r:1 | r:.5 D5:.5 B4:.5 G4:.5 E4:1 B4:1 | A4:.5 C#5:.5 E5:1 A5:.5 E5:.5 C#5:1 | E5:1.5 C#5:.5 A4:1 r:1 | r:.5 G5:.5 B5:.5 G5:.5 E5:.5 D5:.5 B4:1 | E5:1 G5:.5 E5:.5 B4:1 r:1 | G5:.5 E5:.5 C5:1 E5:1 G5:1 | A5:1 F#5:.5 D5:.5 A4:1 r:1"""
C1 = """E5:1 G5:2 E5:.5 C5:.5 | D5:1 B4:.5 D5:.5 G5:1 r:1 | F#5:1 D5:.5 F#5:.5 A5:1 F#5:1 | G5:1.5 E5:.5 B4:1 r:1 | G5:1 C6:2 G5:.5 E5:.5 | B5:1 G5:.5 B5:.5 D5:1 r:1 | C#5:.5 E5:.5 A5:1 G5:.5 E5:.5 C#5:1 | D#5:1 F#5:1 B5:1 r:1"""
C2 = """C6:1.5 G5:.5 E5:1 G5:1 | B5:1 G5:1 D5:1 r:1 | A5:1 F#5:.5 A5:.5 D6:1 A5:1 | B5:1.5 G5:.5 E5:1 r:1 | E5:.5 G5:.5 C6:1.5 G5:.5 E5:1 | D5:.5 G5:.5 B5:1.5 G5:.5 r:1 | A5:1 C#6:.5 A5:.5 G5:.5 E5:.5 C#5:1 | B4:.5 D#5:.5 F#5:1 A5:1 r:1"""
SOLO = """/E5:.5 G5:.5 /B5:1 G5:.25 B5:.25 G5:.25 E5:.25 D5:.5 B4:.5 | /F#5:1 A5:.5 D6:.5 /A5:.5 F#5:.5 D5:1 | C#5:.25 E5:.25 A5:.5 /C#6:1 A5:.25 G5:.25 E5:.5 C#5:1 | r:.5 /B5:1 G5:.5 E5:.5 G5:.5 B4:1 | /E6:1.5 D6:.25 B5:.25 G5:.5 B5:.5 E5:1 | /D6:.5 B5:.5 G5:.5 D5:.5 /B5:1 G5:1 | A5:.25 C#6:.25 E6:.5 /C#6:.5 A5:.5 G5:.5 E5:.5 C#5:1 | D#5:.25 F#5:.25 A5:.25 B5:.25 /D#6:1 B5:1 r:1"""
s = Song("Weathervane", 90, {
    "ld": track("The Tune", 54, mix=0), "ac": track("Acoustic Guitar", 25, pan=-.4, mix=-5), "a2": track("Twelve String", 25, pan=.45, mix=-8), "fz": track("Loud Guitar", 30, pan=-.3, mix=-2), "g2": track("Second Guitar", 29, pan=.55, mix=-5),
    "gt": track("Lead Guitar", 30, pan=.1, mix=-2), "or": track("Organ", 16, pan=.25, mix=-10), "bs": track("Bass", 33, mix=2), "dr": kit("Barn Kit", 2, gm=8)}, swing=.06, seed=1970, by="In the spirit of Led Zeppelin")
A1 = [("ac", "D..uD.uuD..uD.u." "D.uuD..uD.uuD.uu")]; A2 = A1 + [("a2", "D.......D.....u." "D.......D...D...")]; G2 = [("g2", "D.....D...D.D..." "D..D....D.D...uu")]; G3 = [("g2", "D.D...D..uD.D.u." "D..D..uuD.D.D.uu"), ("a2", "D...D...D...D...")]
s.sec("Porch", "Em | G | D | A", strum=A1, lead=("a2", "r:2 B4:.5 E5:.5 G5:1 | D5:1 B4:1 r:2 | r:2 A4:.5 D5:.5 F#5:1 | E5:1 C#5:1 A4:2", 0, 66, False), vel=.72)
s.sec("Verse 1", VA, strum=A2, bass="0:15:R", lead=("ld", V1), vel=.78, words="""My father nailed a rooster to the barn roof
To tell us which way to be afraid
It pointed at the river all that summer
We ate our dinner in the shade""")
s.sec("The riff", "Em | Em | Em | Em", drums=D2, fill=FILL, lead=both(f"{R1} | {R2}", 96), strum=[("g2", "D.......D......." "D...........D.D.")], crash=True, vel=1.05)
s.sec("Verse 2", VC, drums=D1, fill=FILL, lead=both(RV, 78) + [("ld", V2)], vel=.96, words="""The wind came up the valley like a freight train
It took the fence, it took the apple tree
It took the door and stood there in the kitchen
And that old rooster turned and looked at me""")
HOOK = "Which way, which way, weathervane?\nTell me where it's coming from\nWhich way, which way, weathervane?\nTell me, and I'll run"
CH = dict(bass="0:2:R 3:1:R 6:2:R 10:2:5 12:2:R 14:2:A || 0:3:R 4:2:R 7:1:R 8:2:O 10:2:5 13:1:5 14:2:A", hold=[("or", 3, 52, 71, 78)], words=HOOK, crash=True)
s.sec("Chorus 1", CC, drums=D2, fill=FILL, strum=G2, lead=("ld", C1), vel=1.04, **CH)
s.sec("The riff again", "Em | Em | A | A", drums=D3, fill=FILL, lead=both(f"{R5} | {R3}", 96) + [("gt", "r:4 | r:2 /B5:1 G5:.5 E5:.5 | r:4 | r:2 /C#6:.5 A5:.5 E5:1", 0, 76, False)], vel=1.06)
s.sec("Guitar", SC, drums=D3, fill=FILL, bass=CH["bass"], strum=G3, lead=("gt", SOLO, 0, 94, False), hold=[("or", 3, 52, 71, 66)], vel=1.08)
s.sec("Verse 3", VC, drums={"K": "x...............", "H": "x...x...x...x..."}, fill=FILL, lead=[("bs", low(RW), -24, 80, False), ("ld", V3)], strum=[("ac", "D..uD.uuD..uD.u.")], vel=.86, words="""I found it in the mud a half mile over
One wing was gone, the arrow bent in two
I nailed it up on top of my own kitchen
It only points at home now. It'll do""")
s.sec("Chorus 2", CC, 2, drums=D3, fill=FILL, strum=G3, lead=[("gt", "r:4 | r:3 /D6:.5 B5:.5 | r:4 | r:3 /E6:.5 B5:.5 | r:4 | r:3 /G5:.5 B5:.5 | r:4 | r:3 /F#5:.5 A5:.5 | r:4 | r:3 /B5:.5 D6:.5 | r:4 | r:3 /G5:.5 E5:.5 | r:4 | r:2.5 /D6:.5 B5:.5 G5:.5 | r:4 | r:2.5 /B5:.5 A5:.5 F#5:.5", 0, 80, False), ("ld", C2 + " | " + C1)], vel=1.12, **{**CH, "words": HOOK + "\n" + HOOK})
s.sec("Last riff", "Em | Em | Em | Em", drums=D3, fill=FILL, lead=both(f"{R5} | {R2}", 98), strum=[("g2", "D.......D......." "D...........D.D.")], crash=True, vel=1.12)
s.end("Em", ("ac", "g2"), 6)
s.own_drums = True; s.drums_over = 1; s.space = 1.0; s.ride = {"Verse 1": -1, "Verse 3": -2, "Chorus 2": 1}
s.tag = "singing, huge blues rock, wailing, acoustic to electric"; s.wet = .16
