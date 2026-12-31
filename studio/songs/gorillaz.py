from band import Song, track, kit
# A bathtub in the canal, with a heron on the end of it. A tired singer has the outside view; the rapper is the bathtub. Dub bass, a wheezy reed, and a council man who writes it down as a pond.
D1 = {"K": "x.........x....." "x......x..x....." "x.........x..x.." "x..x...x..x.....", "X": "....X.......X..." "....X.......X..x" "....X.......X..." "....X..x....X...", "H": "x.x.x.xxx.x.x.x." "x.x.x.x.x.x.x..." "x.x.x.xxx.x.x.x." "x.xrx.x.x.x.x...", "O": "................" "..............x."}
D2 = {"K": "x..x......x...x." "x..x....x..x...." "x..x......x...x." "x...x...x...x...", "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X..g..g.X.g.", "H": "x.x.x.x.x.x.x.x.", "O": "..x.......x....." "..x.......x...x.", "L": "....o.......o..."}
RAP = {"K": "x..x....x......." "..x....xx.....x." "x..x....x......." "..x.x..xx.x.....", "S": "....X.......X..." "....X..g....X..." "....X.......X..g" "....X....g..X.X.", "H": "x.xxx.xxx.xxx.x." "x.xxx.xtx.x.x..." "x.xxx.xxx.xxx.x." "x.xrx.xxx.xxx...", "T": "....o.......o..."}
DUB = {"K": "x..............." "..........x....." "x.......x......." "......x...x.....", "X": "....X..x..x....." "............X..." "....X..x..x....." "....X...........", "B": "..x...x...x...x."}
FILL = {"K": "x.....x.........", "S": "....X..g.gX.XrXX", "3": "........x....x.."}; STOP = {"K": "x.....x.........", "S": "....X..."}
VC, CC, RC, RC2 = "Bm7 | Bm7 | Em7 | F#m7 | Bm7 | Bm7 | Gmaj7 | F#7", "Gmaj7 | A | F#m7 | Bm7 | Gmaj7 | A | D | F#7", "Bm7 | Em7 | Bm7 | F#7 | Bm7 | Em7 | Gmaj7 | F#7", "Bm7 | A | Gmaj7 | F#7 | Bm7 | A | Em7 | F#7"
V1 = """r:.5 D5:.25 D5:.25 B4:.5 D5:.5 B4:.25 A4:.25 B4:.5 F#4:1 | F#5:.5 E5:.25 D5:.25 r:.5 B4:.25 B4:.25 D5:.5 B4:.25 A4:.25 B4:.5 F#4:.5 | r:.5 E5:.5 G5:.5 E5:.25 D5:.25 E5:.5 D5:.25 B4:1 r:.25 | r:.25 C#5:.25 C#5:.25 A4:.25 C#5:.25 E5:.5 C#5:.25 A4:.5 C#5:.5 F#4:1 |
 D5:.5 F#5:.5 B4:.5 r:.25 B4:.25 D5:.25 F#5:.5 E5:.25 D5:1 | D5:.5 B4:.5 D5:.5 B4:.5 F#4:1 r:1 | r:.25 B4:.25 D5:.25 D5:.25 G5:.5 F#5:.5 r:.25 B4:.25 D5:.25 D5:.25 B4:1 | r:.5 A#4:.5 C#5:.5 C#5:.25 A#4:.25 C#5:.5 F#4:1 r:.5"""
V2 = """F#5:.5 D5:.25 B4:.25 D5:.5 r:.25 B4:.25 B4:.25 D5:.5 B4:.25 A4:.25 B4:.75 | D5:.5 B4:.25 D5:.25 F#5:.75 r:.25 B4:.25 B4:.25 D5:.25 A4:.25 F#4:1 | r:.25 E5:.25 E5:.25 D5:.25 G5:.5 E5:.25 D5:.25 r:.25 E5:.5 D5:.25 B4:1 | r:.5 C#5:.25 C#5:.25 E5:1 C#5:.25 C#5:.25 A4:1 r:.5 |
 F#5:.5 D5:.5 B4:.5 r:.25 B4:.25 D5:.25 D5:.5 F#5:.25 B5:1 | A5:.5 F#5:.25 E5:.25 D5:.5 F#5:.5 D5:.5 B4:1 r:.5 | r:.25 D5:.25 G5:.25 G5:.25 B5:.5 G5:.5 r:.25 D5:.25 F#5:.25 F#5:.25 D5:1 | r:.5 C#5:.5 E5:.5 C#5:.5 A#4:.25 C#5:.25 F#4:1 r:.5"""
C1 = """G5:.5 F#5:.25 D5:.25 B4:.75 r:.25 G5:.5 F#5:.25 D5:.25 B4:1 | r:.25 C#5:.25 E5:.25 E5:.25 A5:.5 E5:.25 C#5:.25 E5:.5 C#5:.25 A4:1 r:.25 | F#5:.5 E5:.25 C#5:.25 A4:.75 r:.25 F#5:.5 E5:.25 C#5:.25 A4:1 | r:.25 B4:.25 D5:.25 D5:.25 F#5:.5 D5:.5 B4:.5 D5:.5 F#5:1 |
 r:.25 D5:.25 D5:.25 D5:.25 G5:.5 F#5:.5 r:.25 D5:.25 F#5:.25 G5:.25 B5:1 | r:.25 C#5:.25 E5:.25 E5:.25 A5:.5 E5:.5 C#5:.25 E5:.25 A4:1 r:.5 | r:.25 F#5:.25 F#5:.25 D5:.25 A5:.5 F#5:.5 r:.25 D5:.25 F#5:.25 E5:.25 F#5:1 | r:.5 C#5:.25 C#5:.25 F#5:.5 E5:.5 C#5:.5 A#4:.5 F#4:1"""
C2 = """D5:.5 G5:.25 F#5:.25 G5:.75 r:.25 D5:.5 G5:.25 B5:.25 G5:1 | r:.25 E5:.25 A5:.25 A5:.25 C#6:.5 A5:.25 E5:.25 C#5:.5 E5:.25 A5:1 r:.25 | C#5:.5 F#5:.25 E5:.25 F#5:.75 r:.25 C#5:.5 F#5:.25 A5:.25 F#5:1 | r:.25 F#5:.25 F#5:.25 D5:.25 B5:.5 A5:.5 F#5:.5 D5:.5 B4:1 |
 r:.25 B4:.25 D5:.25 G5:.25 B5:.5 G5:.5 r:.25 F#5:.25 G5:.25 F#5:.25 D5:1 | r:.25 A4:.25 C#5:.25 E5:.25 C#5:.5 E5:.5 A5:.25 G5:.25 E5:1 r:.5 | r:.25 D5:.25 F#5:.25 A5:.25 F#5:.5 D5:.5 r:.25 A5:.25 A5:.25 B5:.25 A5:1 | r:.5 F#5:.25 E5:.25 C#5:.5 E5:.5 F#5:.5 A#5:.5 C#6:1"""
C3 = """B5:.5 G5:.25 F#5:.25 D5:.75 r:.25 B5:.5 G5:.25 F#5:.25 D5:1 | C#5:.5 E5:.25 E5:.25 A5:.75 r:.25 E5:.5 A5:.25 E5:.25 C#5:1 | A5:.5 F#5:.25 E5:.25 C#5:.75 r:.25 A5:.5 F#5:.25 E5:.25 C#5:1 | r:.25 D5:.25 F#5:.25 F#5:.25 A5:.5 F#5:.5 D5:.5 F#5:.5 B5:1 |
 r:.25 G5:.25 G5:.25 F#5:.25 B5:.5 G5:.5 r:.25 F#5:.25 G5:.25 B5:.25 D6:1 | r:.25 E5:.25 A5:.25 A5:.25 C#6:.5 A5:.5 E5:.25 C#5:.25 E5:1 r:.5 | r:.25 A5:.25 A5:.25 F#5:.25 D6:.5 A5:.5 r:.25 F#5:.25 A5:.25 G5:.25 F#5:1 | r:.5 E5:.25 E5:.25 A#5:.5 F#5:.5 E5:.5 C#5:.5 F#5:1"""
REED = "r:.5 F#5:.5 A5:1 F#5:.5 E5:.25 D5:.25 B4:1 | r:2 D5:.5 E5:.5 F#5:1 | r:.5 G5:.5 B5:1 G5:.5 F#5:.25 E5:.25 D5:1 | r:1 C#5:1 E5:.5 C#5:.5 A4:1"
REED2 = "B5:1 A5:.5 F#5:.5 D5:1 r:1 | r:2.5 B4:.25 D5:.25 F#5:1 | E5:1 G5:.5 B5:.5 D6:1 r:1 | r:1 A5:.5 F#5:.5 E5:1 C#5:1"
DU = "F#5:.5' r:.25 F#5:.25' r:.5 F#5:.25' r:.25 A5:1 F#5:1 | r:1 D5:.25' r:.5 D5:.25' r:2 | G5:.5' r:.25 G5:.25' r:.5 B5:1.5 A5:.5 G5:.5 | r:1 E5:.25' r:.5 E5:.25' r:2 | D5:.5 F#5:.5 B5:2 r:1 | r:2 F#5:.25' r:.5 F#5:.25' r:1 | D6:1 B5:.5 G5:.5 F#5:1 D5:1 | r:.5 C#5:.5 E5:.5 A#5:.5 F#5:2"
PA = "r:.5 D4:.25' F#4:.25' A4:.5' r:1.5 F#4:.5' D4:.5' | r:.5 E4:.25' G4:.25' B4:.5' r:2.5 | r:.5 F#4:.25' B4:.25' D5:.5' r:1.5 A4:.5' F#4:.5' | r:.5 E4:.25' A#4:.25' C#5:.5' r:1 E5:.5' C#5:.5' r:.5 | r:.5 A4:.25' B4:.25' F#5:.5' r:1.5 D5:.5' B4:.5' | r:.5 G4:.25' B4:.25' E5:.5' r:2.5 | r:.5 F#4:.25' G4:.25' D5:.5' r:1.5 B4:.5' G4:.5' | A#4:.5' C#5:.5' E5:.5' F#5:.5' r:2"
PB = "B4:.25' r:.5 B4:.25' D5:.5' r:1.5 F#5:.25' E5:.25' D5:.5' | A4:.25' r:.5 A4:.25' C#5:.5' r:2.5 | G4:.25' r:.5 G4:.25' B4:.5' r:1.5 D5:.25' B4:.25' F#4:.5' | A#4:.25' r:.5 A#4:.25' C#5:.5' r:1.5 E5:.5' r:.5 | D5:.25' r:.5 D5:.25' F#5:.5' r:1.5 A5:.25' F#5:.25' B4:.5' | C#5:.25' r:.5 C#5:.25' E5:.5' r:2.5 | E5:.25' r:.5 E5:.25' G5:.5' r:1.5 B5:.25' G5:.25' D5:.5' | C#5:.25' E5:.25' A#5:.5' F#5:1 r:2"
s = Song("Bathtub in the Canal", 87, {
    "ld": track("The Tune", 54, mix=0), "bv": track("Children on the Bridge", 53, pan=.3, mix=-7), "re": track("Wheezy Reed", 68, pan=.2, mix=-3), "g1": track("Skank Guitar", 28, pan=-.45, mix=-7), "pn": track("Broken Piano", 1, pan=.35, mix=-6), "or": track("Organ", 16, pan=-.2, mix=-9),
    "st": track("Strings", 48, mix=-9), "sy": track("Toy Synth", 81, pan=.4, mix=-13), "bs": track("Dub Bass", 38, mix=4), "dr": kit("Portland Kit", -3, gm=8)}, swing=.16, seed=2001, by="In the spirit of Gorillaz")
SK, SK2, OR = [("g1", "..u...u...u...u." "..u...uu..u...u.", 5)], [("g1", "..u.u.u...u.u.uu" "..u...uu..u.uuu.", 5)], [("or", "..x...x...x...x." "..x...xx..x...x.", 3, 57, 74)]
B1 = "0:3:R! 3:3:R 8:2:5 10:4:7 || 2:4:R 7:1:R 8:4:O 14:2:5 || 0:3:R! 3:3:3 8:2:5 10:5:R || 2:2:5 4:4:R 10:2:7 12:3:A"
B2 = "0:3:R! 3:3:5 6:2:O 10:3:R 14:2:5 || 0:3:R! 3:5:R 8:2:3 10:3:5 14:2:A || 0:3:R! 3:3:5 6:2:7 10:3:R 13:2:3 || 0:3:R! 4:3:5 8:3:O 12:3:A"
BD = "0:4:R! 4:3:R 7:1:5 8:6:O || 6:2:R 8:2:7 10:5:5 || 0:4:R! 4:3:3 7:1:5 8:6:R || 6:2:5 8:3:7 12:3:A"
s.sec("Towpath", "Bm7 | Bm7 | Em7 | F#m7", drums=D1, fill=STOP, bass=B1, comp=OR, lead=("re", REED, 0, 84), vel=.82)
s.sec("Verse 1", VC, drums=D1, fill=STOP, bass=B1, strum=SK, lead=("ld", V1), vel=.86, words="""There's a bathtub in the canal
Right way up with a heron on the end
Been there since the Jubilee
Someone's left it a duck for a friend
Fills up slow when the rain comes by
Right up to the brim
Nobody's knocking, nobody's late
No one to get back in""")
HOOK = "Pull out the plug, pull out the plug\nAnd all of the day goes round and down\nPull out the plug, pull out the plug\nWhere would it go to, now I'm drowned?\nI was a good one, I held my heat\nI had a baby, kicking feet\nNow I've a heron who won't get in\nAnd the moon up to its chin"
s.sec("Chorus 1", CC, drums=D2, fill=FILL, bass=B2, strum=SK2, comp=OR, lead=("ld", C1), harm=("bv", 72), hold=[("st", 3, 57, 76, 60)], vel=1.0, crash=True, words=HOOK)
s.sec("The bath speaks", RC, drums=RAP, fill=STOP, bass=B1, lead=("pn", PA, 0, 80, False), vel=.92, words="""Cast iron, claw feet, top floor of the flats
Four men and a rope, and they took off their hats
Did your dad, did the dog, did the baby, your nan
Kept a carp for one Christmas, a quiet young man
I know who sang flat and who brought in his tea
And who ran both the taps so you'd think it was me
Then the man with the shower came, white little box
And they stood me outside with the bins and the locks""")
s.sec("Down the hill", RC2, drums=RAP, fill=FILL, bass=B2, lead=[("pn", PB, 0, 84, False), ("sy", "r:4 | r:3 E5:.5 A5:.5 | r:4 | r:2 C#6:.5 A#5:.5 F#5:1 | r:4 | r:3 C#6:.5 E6:.5 | r:4 | F#5:.5 A#5:.5 C#6:.5 E6:.5 F#6:2", 0, 70, False)], hold=[("st", 3, 57, 76, 64)], vel=.98, words="""Then some lad, half eleven, three cans in, took a notion
Put his mate in the tub and then put me in motion
Down the hill, past the chippy, no brakes and no plan
I did thirty, I swear it. I passed a whole van
Best night of my life. They were screaming, I sang
Hit the kerb by the lock and the whole city rang
He got out, he was laughing. He looked for me, once
Then I sat with my taps in the mud for nine months""")
s.sec("Chorus 2", CC, drums=D2, fill=STOP, bass=B2, strum=SK2, comp=OR, lead=[("re", "r:4 | r:3 E5:.5 C#5:.5 | r:4 | r:4 | r:4 | r:3 E5:.5 G5:.5 | r:4 | r:4", 0, 70, False), ("ld", C2)], harm=("bv", 78), hold=[("st", 3, 57, 77, 68)], vel=1.03, crash=True, words=HOOK)
s.sec("Under the bridge", VC, drums=DUB, fill=FILL, bass=BD, strum=[("g1", "......u.........", 5)], lead=("re", DU, 0, 86), vel=.86)
s.sec("Verse 2", VC, drums={"X": "....o.......o...", "K": "x..............."}, fill=STOP, bass="0:10:R", comp=[("pn", "x.......x.......", 4, 54, 74, 1)], lead=("ld", V2), vel=.78, words="""Council man came with a hook and a rope
Had a good look and he had a smoke
Said, there's a nest in it, can't move that on
Wrote me down as a pond
Fills up slow when the rain comes by
Green up to the taps by now
Nobody's knocking, nobody's late
I'm somewhere, anyhow""")
s.sec("Chorus 3", CC, drums=D2, fill=FILL, bass=B2, strum=SK2, comp=OR, lead=[("sy", "r:3 D6:.5 B5:.5 | r:4 | r:3 C#6:.5 A5:.5 | r:4 | r:4 | r:3.5 A5:.5 | r:4 | r:4", 0, 66, False), ("ld", C3)], harm=("bv", 88), hold=[("st", 4, 57, 79, 78)], vel=1.08, crash=True, words="""Pull out the plug, pull out the plug
You'd have to let out half of the town
Pull out the plug, pull out the plug
I'm full, and I won't be let down
I was a good one, I held my heat
I had a baby, kicking feet
Now I've nine ducklings, they all get in
And the moon up to its chin""")
s.sec("The last boat", "Bm7 | A | Gmaj7 | F#m7 | Bm7 | A | Gmaj7 | F#m7", drums=D1, fill=STOP, bass=B1, strum=SK, lead=[("bv", "D5:1 B4:3 | r:4 | D5:1 B4:3 | r:4 | F#5:1 D5:3 | r:4 | D5:1 G5:3 | r:4", 0, 64, False), ("re", "r:4 | E5:1 C#5:.5 A4:2.5 | r:4 | r:1 E5:1 C#5:2 | r:4 | A5:1 E5:.5 C#5:2.5 | r:4 | r:1 A5:1 F#5:2", 0, 78)], vel=.8, words="Get in\nGet in\nGet in")
s.end("Bm7", ("or", "pn"), 5)
s.own_drums = True; s.drums_over = -1; s.space = 1.0; s.ride = {"Verse 2": -1, "Chorus 3": 1}
s.feel = "hiphop"; s.tag = "singing, weary, laconic, lo-fi, melancholy"; s.wet = .18; s.rap = "rapping, gravelly, comic, storyteller"
