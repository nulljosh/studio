from band import Song, track, kit
# A key to a kitchen that belongs to somebody else now. Two quiet guitars, one voice sung twice, chords that slide down by half steps.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"K": "x.........x.....", "X": "....x.......x...", "H": "o...o...o...o..."}
D2 = {"K": "x.....x...x....." "x..x......x.x...", "S": "....X.......X..." "....X.......X..g", "H": "x.x.x.x.x.x.x.x."}
D3 = {"K": "x.....x.x....x.." "x..x....x.x...x.", "S": "....X..g....X..." "....X.......X.g.", "R": "x.x.x.x.x.x.x.x.", "C": "x..............." "................" "................" "................"}
FILL = {"K": "x.......x.......", "S": "....X...x.x.xxXX", "2": "..........x.x..."}
VC, V2C = "C | E7/B | Am | C7/G | F | Fm6 | C/G | G7", "C | B7 | Am | C7/G | F | Fm6 | C/G | G7"
CC, BC = "Am | D7/A | F/A | Fm6 | C | B7 | Em | A7", "Ab | Eb/G | Bb | F | Ab | Eb/G | Fm | G7"
V1 = Q("""E5:1 C5 D5 G4:1 G4 B4 | B4:1 B4 A4 G#4:1 E4 r | C5:1 C5 B4 A4:1 A4 B4 | C5:1 Bb4 A4 G4:1 r E4 | F4 F4 A4 A4 C5:1 A4 C5 | D5:1 C5 Ab4 F4 r F4 F4 | G4:1 G4 C5 E5:1 C5 D5 | D5:1 B4 A4 G4:1.5 r""")
V2 = Q("""G4:1 C5 D5 E5:1 E5 G5 | F#5:1 D#5 C#5 B4:1 B4 r | C5:1 E5 D5 C5:1 A4 B4 | C5:1 G4 A4 Bb4:1 r G4 | A4:1 C5 D5 C5:1 A4 F4 | Ab4:1 D5 C5 F4:1 r F4 | E4 G4 G4 G4 E5:1 C5 D5 | D5:1 B4 D5 B4:1.5 r""")
V3 = Q("""C5:1 G4 A4 C5:1 C5 D5 | B4:1 E5 D5 B4:1 G#4 r | A4:1 A4 B4 C5:1 E5 D5 | C5:1 E5 D5 C5:1.5 r | F5 F5 C5 A4 C5:1 A4 F4 | F5:1 D5 C5 Ab4 r F4 F4 | G4:1 E4 G4 C5:1 E5 D5 | D5:1 B4 A4 G4:1.5 r""")
V4 = Q("""E4 G4 G4 E4 C5:1 C5 A4 | G#4:1 B4 B4 E5:1 B4 r | A4 C5 C5 B4 A4:1 A4 B4 | C5:1 Bb4 A4 G4:1 r:1 | C5 A4 A4 G4 F4:1 A4 C5 | D5:1 Ab4 Ab4 C5:1 F4 r | G4 G4 C5 D5 E5 C5 G4 G4 | B4:1 D5 B4 G4:1.5 r""")
C1 = Q("""C5 E5 E5 D5 E5:1 E5 G5 | F#5:1 D5 C5 A4:1 D5 r | C5 F5 F5 E5 C5:1 A4 C5 | D5:1 D5 C5 Ab4:1 r:1 | E5 E5 G5 G5 G5 E5 E5 G5 | F#5:1 D#5 B4 D#5:1 r:1 | B4 B4 E5 F#5 G5 F#5 G5 E5 | C#5:2.5 r:1.5""")
C2 = Q("""E5 A5 A5 G5 E5:1 C5 E5 | D5:1 F#5 E5 D5:1 A4 r | C5 A5 A5 G5 F5:1 F5 A5 | F5:1 D5 C5 D5:1 r:1 | G5 G5 E5 D5 C5 C5 E5 F#5 | A5:1 F#5 E5 D#5:1 r:1 | B4 B4 G5 G5 B5 A5 G5 F#5 | E5:2.5 r:1.5""")
C3 = Q("""C5 C5 E5 D5 E5 A5:1 E5 | F#5:1 D5 E5 F#5:1 D5 r | C5 F5 F5 G5 A5:1 A5 C6 | F5:1 D5 C5 Ab4:1.5 r | G5 G5 E5 D5 E5:1 C5 G5 | F#5:1 D#5 C#5 B4:1.5 r | B4 E5 E5 F#5 G5:1 E5 F#5 | C#5:2.5 r:1.5""")
BR = Q("""r C5 Eb5:1 Eb5 C5 Ab4 C5 | Bb4:1 G4 Bb4:1 r:1.5 | r Bb4 D5:1 D5 F5 D5 Bb4 | C5:1 A4:2 r:1 | r C5 Eb5:1 r C5 Eb5 F5 | G5:1 Eb5 Bb4:1 Bb4 r:1 | r C5 F5:1 F5 C5 Ab4 F4 | B4:1 D5:2 r:1""")
G1 = "G5:.5 E5:.5 C5:1 E5:.5 D5:.5 C5:1 | B4:.5 D5:.5 G#5:1.5 E5:.5 B4:1 | C5:.5 E5:.5 A5:1 G5:.5 E5:.5 C5:1 | Bb4:.5 C5:.5 E5:2 r:1"
G2 = "A5:1.5 G5:.5 F5:.5 C5:.5 A4:1 | Ab5:1.5 F5:.5 D5:.5 C5:.5 Ab4:1 | G5:1 E5:.5 C5:.5 E5:1 G5:1 | F5:1 D5:.5 B4:.5 G4:2"
OG = "C5:.5 E5:.5 G5:1 E5:1 C5:1 | D#5:.5 F#5:.5 B5:1.5 A5:.5 F#5:1 | E5:1 C5:.5 B4:.5 A4:1 C5:1 | Bb4:1 E5:.5 C5:.5 G4:2 | A4:.5 C5:.5 F5:1 E5:.5 C5:.5 A4:1 | Ab4:.5 C5:.5 D5:1 F5:1 D5:1 | E5:1.5 D5:.5 C5:1 G4:1 | B4:1 D5:1 G4:2"
s = Song("Key to Somebody's Kitchen", 86, {
    "ld": track("The Tune", 54, mix=0), "dv": track("Same Voice Again", 53, pan=.2, mix=-6), "bv": track("High Voices", 53, pan=-.25, mix=-6), "ac": track("Acoustic Guitar", 25, pan=-.35, mix=-1), "ny": track("Second Guitar", 24, pan=.4, mix=-4), "el": track("Lead Clean Guitar", 26, pan=.3, mix=-5),
    "pn": track("Upright Piano", 1, pan=.2, mix=-7), "or": track("Organ", 16, pan=-.3, mix=-11), "bs": track("Bass", 33, mix=1), "dr": kit("Garage Kit", -2, gm=8)}, swing=.04, seed=1997, by="In the spirit of Elliott Smith")
P1 = [("ac", "R 3 2 1 3 2 1 2 R 2 3 1 2 3 1 3 || R 2 1 3 2 1 3 1 R 3 1 2 3 1 2 1")]; P2 = [("ac", "R 1 2 3 1 2 3 1 R 3 2 1 3 1 2 3 || R 3 1 2 R 1 3 2 R 2 1 3 R 3 2 1")]; ST = [("ac", "D...D.uuD.u.D.uu" "D..uD.u.D.uuD.u.")]; NY = [("ny", "D.......d...d..." "D.......d.....u.")]
B1 = "0:7:R 8:6:R 14:2:A || 0:6:R 6:2:5 8:6:R 14:2:A"; B2 = "0:6:R 6:2:5 8:4:R 12:2:3 14:2:A || 0:4:R 4:4:5 8:3:O 11:3:5 14:2:A || 0:3:R 3:3:R 6:2:3 8:4:5 12:4:A"
PN = [("pn", "x.......x...x...", 3, 57, 74, 1)]; PN2 = [("pn", "x...x...x...x.x.", 3, 60, 77, 1)]
s.sec("Intro", "C | E7/B | Am | C7/G", pick=P1, lead=("el", G1, 0, 54, False), vel=.74)
s.sec("Verse 1", VC, pick=P1, lead=[("dv", V1, 0, 66, False), ("ld", V1)], vel=.8, words="""Still got a key on the ring that I carry
Brass, with a chip, and a ribbon of red
It used to let me in round the back by the trash
Now it opens the mail on the side of the bed""")
s.sec("Verse 2", V2C, pick=P2, bass=B1, drums=D1, lead=[("dv", V2, 0, 66, False), ("ld", V2)], vel=.84, words="""Somebody nice has a bike in the hallway
Somebody nice has new paint on the door
She's put up a plant where the smoke alarm was
I know, 'cause I've walked by a few times before""")
HOOK = "It's only a key, it's a small bit of metal\nIt doesn't weigh much, I forget that it's there\nBut it cuts a small moon in the top of my leg\nWhen I sit down on somebody's stair"
s.sec("Chorus 1", CC, strum=ST, bass=B2, drums=D2, comp=PN, lead=("ld", C1), harm=("bv", 76), vel=.98, words=HOOK)
s.sec("Link", "F | Fm6 | C/G | G7", pick=P1, strum=NY, bass=B1, drums=D1, lead=("el", G2, 0, 76, False), vel=.88)
s.sec("Verse 3", VC, pick=P1, strum=NY, bass="0:15:R", hold=[("or", 3, 55, 71, 44)], lead=[("dv", V3, 0, 66, False), ("ld", V3)], vel=.82, words="""I could have left it the day that I left there
I had it out, had it flat in my hand
You said, keep the lamp, and I carried the lamp
And my brother was waiting for me in the van""")
s.sec("Chorus 2", CC, strum=ST + NY, bass=B2, drums=D3, fill=FILL, comp=PN2, lead=("ld", C2), harm=("bv", 84), hold=[("or", 3, 57, 74, 58)], vel=1.03, words=HOOK)
s.sec("Bridge", BC, pick=P2, comp=[("pn", "x...............", 4, 55, 74, 1)], bass="0:8:R 8:7:R", lead=[("dv", BR, 0, 60, False), ("ld", BR)], hold=[("bv", 3, 60, 75, 46)], vel=.8, words="""I tried it just once, it was raining
It went in as far as the teeth
They'd changed it. Of course they had changed it
There was a new mat underneath""")
s.sec("Loud part", V2C, strum=ST, bass=B2, drums=D3, fill=FILL, comp=PN2, hold=[("or", 3, 57, 76, 66)], lead=("el", OG, 0, 92, False), vel=1.06, crash=True)
s.sec("Verse 4", VC, pick=P1, lead=[("dv", V4, 0, 62, False), ("ld", V4)], vel=.76, words="""So Tuesday I put it in somebody's mailbox
A plain envelope, with no name and no note
It made the small sound that a key makes on paper
And I walked to the bus with my hands in my coat""")
s.sec("Chorus 3", CC, strum=ST + NY, bass=B2, drums=D2, fill=FILL, comp=PN, lead=("ld", C3), harm=("bv", 84), hold=[("or", 3, 57, 74, 54)], vel=1.0, words="""It was only a key, a small bit of metal
It didn't weigh much, I forget that it's gone
There's still a small moon on the top of my leg
I'm told that it fades before long""")
s.sec("Outro", "F | Fm6 | C/G | C", pick=P1, lead=("el", "A4:1 C5:1 F5:2 | D5:1 C5:.5 Ab4:.5 F4:2 | E4:1 G4:1 C5:1 D5:1 | E5:4", 0, 54, False), vel=.7)
s.end("C", ("ac",), 6)
s.own_drums = True; s.drums_over = -3; s.space = .6; s.ride = {"Verse 4": -1, "Loud part": 1}
s.feel = "pop"; s.tag = "singing, very soft, close to the microphone, doubled, breathy"; s.wet = .08
