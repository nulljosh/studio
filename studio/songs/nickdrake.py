from band import Song, track, kit
# A boy's red kite went up into the beech tree in June. One guitar picked in low, open shapes; an oboe, a small string section; hardly any drums.
Q = lambda t: " ".join(k if ":" in k or k == "|" else k + ":.5" for k in t.split())
D1 = {"s": "o...x...o...x.o.", "3": "x.........o....."}
D2 = {"s": "o.o.x.o.o.o.x.o.", "3": "x.....o...x....." "x.........x...o.", "2": "............o..." "......o........."}
VC, V2C = "Dmaj9 | Am7/D | G6 | Gm6 | Dmaj9 | Bm7 | Em9 | A7sus4", "Dmaj9 | Cmaj7 | G6 | Gm6 | F#m7 | Bm7 | Em9 | A7"
CC, BC = "Bm7 | F#m7 | G6 | Dmaj7 | Bm7 | E9 | Gm6 | D", "Fmaj7 | C | Gm7 | D | Bbmaj7 | F | Em7 | A7"
V1 = Q("""A4:1 F#4 A4 C#5:1 C#5 r | E5:1 C5 A4 G4:1 r:1 | B4:1 B4 D5 D5:1 B4 A4 | Bb4:2 r:2 | F#4 A4 A4 B4 C#5:1 C#5 D5 | F#5:1 D5 C#5 B4:1 r:1 | E4 G4 B4 B4 G4 D5 B4 G4 | A4:2 r:2""")
V2 = Q("""F#5:1 F#5 E5 C#5:1 A4 C#5 | B4:1 G4 A4 E4:1 r:1 | B4 D5 D5 E5 D5:1 B4 D5 | Bb4:2 r:2 | A4 C#5 C#5 E5 C#5:1 A4 C#5 | D5:1 B4 C#5 F#4:1 r:1 | G4 B4 D5 D5 E5 F#5:1 D5 | C#5:2 r:2""")
V3 = Q("""A4:1 D5 C#5 F#5:1 E5 C#5 | E5:1 C5 B4 G4:1 r:1 | D5 B4 B4 D5 E5:1 D5 B4 | G4:2 r:2 | E5 F#5 A5 F#5 C#5:1 A4 C#5 | D5:1 F#5 E5 B4:1 r:1 | B4 D5 G5 F#5 E5 D5 B4 D5 | E5:2 r:2""")
V4 = Q("""A4 C#5:1 C#5 E5:1 C#5 A4 | C5:1 C5 B4 G4:1 r:1 | G4 B4 B4 D5 G5:1 E5 D5 | Bb4:2 r:2 | A4 F#4 F#4 A4 C#5:1 E5 C#5 | F#5:1 D5 B4 D5:1 r:1 | B4 D5 B4 G4 F#4 G4 B4 D5 | A4:2 r:2""")
C1 = Q("""F#5:1.5 E5 D5:2 | C#5:1 A4 F#4:1.5 r:1 | B4:1 B4 D5 G5:1 E5 D5 | F#5:2.5 r:1.5 | F#5 F#5 D5 B4 D5:1.5 F#5 | E5:1 G#5:1.5 r:1.5 | r Bb4 D5 G5:1 E5 D5:1 | A4:2.5 r:1.5""")
C2 = Q("""B4:1.5 D5 F#5:2 | A5:1 F#5 C#5:1.5 r:1 | D5:1 D5 E5 G5:1 B5 G5 | F#5:2.5 r:1.5 | D5 F#5 A5 F#5 B5:1.5 A5 | G#5:1 E5:1.5 r:1.5 | r G5 G5 E5:1 D5 Bb4:1 | F#4:2.5 r:1.5""")
BR = Q("""C5 F5 F5 E5 C5:1 A4 C5 | E5:1 C5 r:2.5 | Bb4 C5 D5 D5 F5 D5 D5 C5 | F#5:2 r:2 | D5 D5 F5 A5 F5:1 D5 Bb4 | A5:1 F5 r:2.5 | B4 D5 E5 E5 G5 E5 D5 B4 | C#5:2 r:2""")
OB = """r:2 F#5:1 A5:1 | G5:1.5 E5:.5 C5:2 | r:1 B4:1 D5:1 G5:1 | E5:1 D5:.5 Bb4:.5 G4:2"""
OV = "F#5:1.5 E5:.5 C#5:1 A4:1 | C5:1 E5:1 G5:2 | B5:1.5 A5:.5 G5:1 D5:1 | Bb5:1 G5:1 E5:1 D5:1 | C#5:.5 E5:.5 A5:1.5 F#5:.5 E5:1 | D5:1 F#5:1 B5:2 | G5:1 F#5:.5 E5:.5 D5:1 B4:1 | C#5:1 E5:1 A4:2"
CE = "A3:2 F#3:2 | C4:2 G3:2 | B3:1 D4:1 G3:2 | Bb3:2 D4:1 E4:1 | C#4:2 A3:2 | B3:1 D4:1 F#4:2 | G3:2 B3:2 | A3:2 C#4:2"; CE2 = "F#3:1 A3:1 D4:2 | A3:2 E4:2 | D4:2 B3:1 G3:1 | D4:2 Bb3:2 | F#3:2 C#4:2 | D4:1 A3:1 B3:2 | E4:2 G3:2 | E4:1 D4:1 A3:2"
s = Song("Kite in the Beech Tree", 84, {
    "ld": track("The Tune", 54, mix=0), "gt1": track("Lead Picked Guitar", 25, pan=-.2, mix=1), "ob": track("Oboe", 68, pan=.3, mix=-6), "fl": track("Flute", 73, pan=-.35, mix=-7), "vc": track("Cello", 48, pan=.2, mix=-6), "st": track("Strings", 48, pan=-.1, mix=-8),
    "vb": track("Celeste", 11, pan=.4, mix=-12), "bs": track("Upright Bass", 32, mix=1), "dr": kit("Portland Kit", -6, gm=0)}, swing=.03, seed=1971, by="In the spirit of Nick Drake")
A = [("gt1", "R 2 3 1 . 2 R 3 1 2 . 3 R 1 2 3 || R 3 . 2 1 3 R 2 . 1 3 2 R 3 1 2")]; B = [("gt1", "R 1 3 2 R 1 . 2 R 3 1 2 R 2 1 3 || R 2 1 . R 3 2 1 R 1 2 3 R . 1 2")]; C = [("gt1", "R . 3 2 1 . 2 3 R . 2 1 3 . 1 2 || R . 2 3 . 1 2 . R . 1 3 2 . 3 1")]
B1 = "0:7:R 8:7:R || 0:7:R 8:4:5 12:4:A"; B2 = "0:6:R 6:2:5 8:6:O 14:2:5 || 0:6:R 6:4:3 10:4:5 14:2:A"
s.sec("Guitar", "Dmaj9 | Am7/D | G6 | Gm6", pick=A, vel=.8)
s.sec("Verse 1", VC, pick=A, lead=("ld", V1), vel=.82, words="""Kite in the beech tree, red as a coat
Up since the last week of June
A boy with a bicycle threw up his shoe
And he went home without them at noon""")
s.sec("Verse 2", V2C, pick=B, bass=B1, lead=[("vc", CE, 0, 58, False), ("ld", V2)], vel=.85, words="""All through the summer the leaves had it hid
You'd only have known by the string
It came to the height of a tall fellow's hand
And I never once touched the thing""")
s.sec("Chorus 1", CC, pick=C, bass=B2, drums=D1, hold=[("st", 4, 55, 76, 66)], lead=("ld", C1), vel=.96, words="""Who goes there, who goes by
Down on the ground in the rain
Someone left a bit of the sky
On the road to the train""")
s.sec("Oboe", "Dmaj9 | Am7/D | G6 | Gm6", pick=A, bass=B1, drums=D1, hold=[("st", 3, 55, 72, 46)], lead=("ob", OB, 0, 80, False), vel=.88)
s.sec("Verse 3", VC, pick=B, bass=B1, lead=[("vc", CE2, 0, 60, False), ("vb", "r:3 F#5:1 | r:4 | r:3 D5:1 | r:4 | r:3 A5:1 | r:4 | r:3 B4:1 | r:4", 0, 46, False), ("ld", V3)], vel=.86, words="""Then came October and took off the leaves
And there it was, plain as a door
It had one wing gone, and it pulled at the branch
Like a dog who has been there before""")
s.sec("Chorus 2", CC, pick=C, bass=B2, drums=D2, hold=[("st", 4, 57, 78, 76)], lead=[("fl", "r:4 | r:2 A5:1 C#6:1 | r:4 | r:3 F#5:.5 A5:.5 | r:4 | r:2.5 E5:.5 G#5:.5 B5:.5 | r:4 | r:1 F#5:1 A5:2", 0, 62, False), ("ld", C2)], vel=1.02, words="""Who goes there, who goes by
Collar turned up for the rain
Someone left a bit of the sky
On the road to the train""")
s.sec("Bridge", BC, pick=A, bass="0:15:R", hold=[("st", 4, 53, 74, 72)], lead=("ld", BR), vel=.88, words="""The council came out with a lorry
And a man with a saw and a cough
He looked at it there for a minute
And he said, I'll be blowed, and drove off""")
s.sec("Flute and strings", V2C, pick=B, bass=B2, drums=D2, hold=[("st", 4, 55, 77, 74)], lead=[("vc", CE, 0, 64, False), ("fl", OV, 0, 84, False)], vel=1.0)
s.sec("Verse 4", VC, pick=A, lead=("ld", V4), vel=.78, words="""The string came down in the night, by itself
I wound it all up in my hand
There's beans in the garden that want tying in
And the knot's one a boy understands""")
s.sec("Chorus 3", CC, pick=C, bass=B2, drums=D1, hold=[("st", 4, 55, 76, 62)], lead=[("ob", "r:4 | r:3 E5:1 | r:4 | r:3 A5:1 | r:4 | r:3 B4:1 | r:4 | r:1 A5:1 F#5:2", 0, 58, False), ("ld", C1.replace("A4:2.5", "D5:2.5"))], vel=.95, words="""Who goes there, who goes by
Beans to the top of the cane
Someone left a bit of the sky
On the road to the train""")
s.sec("Guitar, going home", "Dmaj9 | Am7/D | G6 | Gm6", pick=A, bass=B1, lead=("ob", "A5:2 F#5:1 C#5:1 | E5:1 C5:3 | D5:2 B4:2 | Bb4:4", 0, 56, False), vel=.7)
s.end("Dmaj9", ("gt1",), 6)
s.own_drums = True; s.drums_over = -2; s.space = 1.0; s.ride = {"Verse 4": -1, "Flute and strings": 1}
s.feel = "pop"; s.tag = "singing, low, soft, breathy, English, unhurried"; s.wet = .12
