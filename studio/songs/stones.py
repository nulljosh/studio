from band import Song, track, kit
# Two guitars that never quite agree, and a man who owes everyone money and still gets invited.
D1 = {"K": "x.......x.x.....", "S": "....X.......X...", "H": "x.x...x.x.x...x."}
D2 = {"K": "x.......x.x....." "x.x.....x......x", "S": "....X.......X..g" "....X..g....X...", "H": "x.x...x.x.x...x."}
D3 = {"K": "x.x.....x.x...x." "x.......x.x.....", "S": "....X..g....X..." "....X.......X.X.", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................", "T": "..x...x...x...x."}
FILL = {"K": "x...x...x...x...", "S": "....X.XX.XX.XXXX", "3": "..........x....."}
VC, CC, BC = "G | G | C | G | G | F | C | G", "D | C | G | G | D | C | G | D", "Em | C | G | D | Em | C | A7 | D"
V1 = """r:.5 D5:.5 D5:.5 B4:.5 G4:.5 B4:.5 D5:1 | r:1 B4:.5 A4:.5 G4:1 r:1 | r:.5 E5:.5 E5:.5 C5:.5 G4:.5 C5:.5 E5:1 | D5:1 B4:1 G4:1 r:1 | r:.5 B4:.5 D5:.5 G5:.5 D5:.5 B4:.5 G4:1 | A4:.5 C5:.5 F5:1 C5:.5 A4:.5 r:1 | r:.5 G4:.5 C5:.5 E5:.5 G5:1 E5:1 | D5:.5 B4:.5 G4:2 r:1"""
V2 = """G5:.5 G5:.5 D5:.5 B4:.5 r:.5 D5:.5 G5:1 | F#5:.5 D5:.5 B4:1 G4:1 r:1 | r:1 G5:.5 E5:.5 C5:.5 E5:.5 G4:1 | r:.5 B4:.5 D5:1 B4:1 r:1 | r:.5 D5:.5 B4:.5 D5:.5 G5:.5 F#5:.5 D5:1 | F5:1 C5:.5 A4:.5 F4:1 r:1 | E5:.5 E5:.5 G5:.5 E5:.5 C5:.5 G4:.5 C5:1 | B4:1.5 D5:.5 G5:1 r:1"""
V3 = """r:.5 B4:.5 B4:.5 D5:.5 D5:.5 G4:.5 B4:1 | D5:1.5 B4:.5 G4:1 r:1 | C5:.5 E5:.5 G5:.5 A5:.5 G5:1 E5:1 | r:.5 D5:.5 B4:.5 G4:.5 D4:1 r:1 | G4:.5 B4:.5 D5:1 G5:.5 D5:.5 B4:1 | r:.5 F5:.5 A5:1 F5:.5 C5:.5 r:1 | G5:1 E5:.5 C5:.5 E5:1 C5:1 | G4:.5 B4:.5 D5:1.5 B4:.5 r:1"""
C1 = """A5:1 F#5:.5 D5:.5 F#5:1 A5:1 | G5:1.5 E5:.5 C5:1 r:1 | B4:.5 D5:.5 G5:1 D5:.5 B4:.5 D5:1 | G4:2 r:2 | F#5:.5 A5:.5 A5:.5 F#5:.5 D5:1 A4:1 | C5:.5 E5:.5 G5:1.5 E5:.5 r:1 | D5:1 G5:.5 B5:.5 G5:1 D5:1 | F#5:1.5 D5:.5 A4:1 r:1"""
C2 = """D5:.5 F#5:.5 A5:1 D6:.5 A5:.5 F#5:1 | E5:1 G5:1 C6:1 r:1 | B5:1 G5:.5 D5:.5 B4:1 D5:1 | G5:.5 D5:.5 B4:1 r:2 | A5:.5 F#5:.5 D5:1 F#5:.5 A5:.5 D6:1 | C6:1 G5:.5 E5:.5 G5:1 r:1 | D5:.5 B4:.5 D5:.5 G5:.5 B5:1 G5:1 | A5:2 F#5:1 r:1"""
BR = """E5:1 G5:.5 E5:.5 B4:1 E5:1 | C5:.5 E5:.5 G5:1 E5:1 r:1 | r:.5 D5:.5 G5:.5 B5:.5 A5:.5 G5:.5 D5:1 | F#5:1 A4:1 D5:1 r:1 | B4:.5 E5:.5 G5:1 B5:1 G5:1 | E5:1 C5:.5 E5:.5 G5:1 r:1 | C#5:.5 E5:.5 A5:.5 G5:.5 E5:1 C#5:1 | D5:1 F#5:1 A5:1 r:1"""
SOLO = """/D5:.5 G5:.5 /B5:1 G5:.5 D5:.5 B4:1 | r:.5 /D5:.5 E5:.5 G5:.5 /B5:.5 A5:.5 G5:1 | /E5:1 G5:.5 C6:.5 /A5:.5 G5:.5 E5:1 | D5:.25 E5:.25 G5:.5 /B5:1.5 G5:.5 D5:1 | /G5:1 B5:.5 D6:.5 B5:.5 G5:.5 D5:1 | /C6:1 A5:.5 F5:.5 C5:1 A5:1 | /G5:.5 E5:.5 C5:.5 E5:.5 /G5:1.5 E5:.5 | D5:.5 B4:.5 G4:1 /D5:1 r:1"""
LICK = "r:4 | r:2.5 /B4:.5 D5:.5 G5:.5 | r:4 | r:3 /D5:.5 B4:.5 | r:4 | r:2.5 /A4:.5 C5:.5 F5:.5 | r:4 | r:3 /B4:.5 G4:.5"
LICK2 = "r:3 /A5:.5 F#5:.5 | r:4 | r:3 /B5:.5 G5:.5 | r:1 /D5:.5 B4:.5 G4:1 r:1 | r:4 | r:3 /G5:.5 E5:.5 | r:4 | r:2.5 /F#5:.5 A5:.5 D5:.5"
BA = "0:3:R 4:2:R 6:2:5 8:4:R 12:2:6 14:2:A || 0:4:R 4:2:3 6:2:5 8:2:6 10:2:5 12:2:3 14:2:A || 0:2:R 2:2:R 6:2:O 8:4:5 12:4:A"
s = Song("Good for It", 122, {
    "ld": track("The Tune", 54, mix=0), "g1": track("Rhythm Guitar", 29, pan=-.55, mix=-2), "g2": track("Clean Guitar", 27, pan=.55, mix=-5), "so": track("Lead Guitar", 29, pan=.2, mix=-3), "bv": track("Voices", 53, pan=.15, mix=-8),
    "pn": track("Tack Piano", 1, pan=.35, mix=-8), "sx": track("Saxophone", 66, pan=-.2, mix=-5), "bs": track("Bass", 33, mix=1), "dr": kit("Retro Rock Kit", 1, gm=8)}, swing=.08, seed=1971, by="In the spirit of the Rolling Stones")
R1 = [("g1", "D.D..uD...D.D.u." "D.D..u..D.uuD...")]; R2 = [("g1", "D.D..uD..uD.D.uu"), ("g2", "..u.D...u.u.D..u" "..u.D.u...u.Duu.")]; PN = [("pn", "x.x.x.x.x.x.x.x.", 3, 60, 79, 1)]
s.sec("Intro", "G | C | G | D", drums={"K": "................" "x.......x.x.....", "S": "................" "....X.......X..."}, strum=R1, lead=("so", "r:4 | r:2.5 /E5:.5 G5:.5 E5:.5 | /D5:1 B4:.5 G4:.5 /D5:2 | r:2 /F#5:1 A4:1", 0, 80, False), vel=.94)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, strum=R1, lead=[("so", LICK, 0, 70, False), ("ld", V1)], vel=.92, words="""He came in with a Christmas turkey
And a hat two sizes wide
He owed the butcher, he owed the barber
He owed the man who gave him a ride""")
HOOK = "He says, I'm good for it, honey\nI'm good for it, I swear\nIf talk was money, honey\nI'd be a millionaire"
CH = dict(bass=BA, comp=PN, words=HOOK, crash=True, harm=("bv", 88))
s.sec("Chorus 1", CC, drums=D3, fill=FILL, strum=R2, lead=("ld", C1), vel=1.02, **CH)
s.sec("Verse 2", VC, drums=D2, fill=FILL, bass=BA, strum=R2, lead=[("so", LICK.replace("/B4:.5 D5:.5 G5:.5", "/D5:.5 B4:.5 G4:.5").replace("/A4:.5 C5:.5 F5:.5", "/F5:.5 C5:.5 A4:.5"), 0, 72, False), ("ld", V2)], vel=.95, words="""He paid the band in lottery tickets
He tipped the waitress with a wink
He signed the tab with someone's signature
And bought the whole damn room a drink""")
s.sec("Chorus 2", CC, drums=D3, fill=FILL, strum=R2, lead=[("so", LICK2, 0, 72, False), ("ld", C2)], vel=1.04, **CH)
s.sec("Guitar", VC, drums=D3, fill=FILL, bass=BA, strum=R2, comp=PN, lead=("so", SOLO, 0, 90, False), vel=1.04)
s.sec("Bridge", BC, drums=D1, fill=FILL, bass="0:7:R 8:6:5", strum=R1, comp=PN, lead=("ld", BR), vel=.92, words="""The judge said, how do you plead, son?
He said, your honour, what's it pay?
The judge went looking for his wallet
And the wallet had gone away""")
s.sec("Verse 3", VC, drums=D2, fill=FILL, bass=BA, strum=R2, lead=[("sx", LICK.replace("/", ""), 0, 74, False), ("ld", V3)], vel=.97, words="""Now there's a chair outside the courthouse
And there's a hat upon the chair
And every fool he ever borrowed from
Put on a tie, and they were there""")
s.sec("Chorus 3", CC, 2, drums=D3, fill=FILL, strum=R2, lead=[("sx", LICK2.replace("/", "") + " | " + LICK2.replace("/", "").replace("A5:.5 F#5:.5", "F#5:.5 D5:.5").replace("B5:.5 G5:.5", "D5:.5 B4:.5"), 0, 80, False), ("ld", C2 + " | " + C1)], vel=1.08, **{**CH, "words": HOOK + "\n" + HOOK})
s.end("G", ("g1", "pn"), 5)
s.own_drums = True; s.drums_over = -1; s.space = .7; s.ride = {"Chorus 3": 1}
s.tag = "singing, swaggering rock, loose, raspy"; s.wet = .1
