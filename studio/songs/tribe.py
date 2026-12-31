from band import Song, track, kit
# An orange extension cord comes down out of Miss Pearl's window to run a block party. Years later it goes back up. Upright bass, vibes, two friends trading lines.
D1 = {"K": "x......x..x....." "x.x....x..x....." "x......x..x..x.." "x.x...x...x.....", "S": "....X..g....X..." "....X....g..X..g" "....X..g....X..." "....X..g.g..X...", "H": "x.x.x.x.x.x.x.x." "x.x.x.x.x.xxx.x." "x.x.x.x.x.x.x.x." "x.xxx.x.x.x.x..."}
D2 = {**D1, "O": "..............x." "................" "......x........." "..............x.", "T": "....x.......x...", "K": "x......x..x..x.." "x.x....x..x....." "x..x...x..x....." "x.x...x...x...x."}
D3 = {"R": "x.x.x.xxx.x.x.x." "x.xxx.x.x.x.xxx.", "P": "....x.......x...", "K": "x......x..x....." "x.x.......x..x..", "X": "....x.......x..." "....x....o..x..."}
D0 = {"X": "....x.......x...", "H": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x......x..x.....", "S": "....X..g.gX.XgXX", "H": "x.x.x.x."}
VC, CC = "Ebm9 | Ab13 | Ebm9 | Ab13 | Gbmaj9 | Fm7 | Ebm9 | Ab13", "Gbmaj9 | Fm7 | Ebm9 | Ab13 | Gbmaj9 | Fm7 | Ebm9 Ab13 | Dbmaj9"
BR = "Gbmaj9 | Bbm9 | Gbmaj9 | Ab7sus4"
R1 = """Bb5:.5 F5:.5 Db5:.5 F5:.5 r:2 | r:.5 C5:.5 Eb5:.5 Gb5:1 F5:.5 r:1 | Bb5:.5 F5:.5 Db5:.5 Eb5:.5 Gb5:.5 F5:.5 r:1 | r:2 C5:.5 Eb5:.5 F5:1 | Db5:.5 F5:.5 Ab5:.5 F5:.5 Bb5:1 r:1 | r:.5 Ab5:.5 F5:.5 Eb5:.5 C5:1 r:1 | Gb5:.5 F5:.5 Db5:.5 Bb4:.5 r:1 Db5:.5 F5:.5 | Eb5:.5 C5:.5 r:3"""
R2 = """r:1 Gb5:.5 Bb5:.5 Db6:.5 Bb5:.5 F5:1 | C5:.5 Eb5:.5 r:1 Gb5:.5 Eb5:.5 r:1 | r:.5 F5:.5 Bb5:1 Gb5:.5 F5:.5 Db5:1 | r:3 Eb5:.5 Gb5:.5 | Ab5:1 F5:.5 Db5:.5 r:2 | C5:.5 Eb5:.5 Ab5:1 r:1 F5:.5 Eb5:.5 | r:1 Bb5:.5 Gb5:.5 Eb5:1 r:1 | r:.5 C6:.5 Ab5:.5 Gb5:.5 F5:1 r:1"""
H1 = """Db5:.75 Bb4:.25 F4:1 r:.5 F4:.25 Ab4:.25 Bb4:1 | C5:.75 Ab4:.25 F4:1 r:1 Eb5:.5 C5:.5 | r:.5 Bb4:.5 Db5:.5 Eb5:.5 F5:.5 Db5:.5 Bb4:.5 Ab4:.5 | C5:1 Ab4:1 r:2 |
 Db5:.75 Bb4:.25 F4:1 r:.5 F5:.25 Db5:.25 Bb4:1 | C5:.75 Eb5:.25 F5:1 r:1 Eb5:.5 C5:.5 | Bb4:.5 Bb4:.5 Db5:.5 F5:.5 Eb5:.5 C5:.5 Ab4:.5 Gb4:.5 | F4:1 Ab4:1 r:2"""
H2 = """F5:.75 Db5:.25 Bb4:1 r:.5 Db5:.25 F5:.25 Ab5:1 | Ab5:.75 F5:.25 C5:1 r:1 F5:.5 Eb5:.5 | r:.5 Db5:.5 F5:.5 Gb5:.5 Bb5:.5 Gb5:.5 F5:.5 Db5:.5 | Eb5:1 C5:1 r:2 |
 F5:.75 Db5:.25 Ab4:1 r:.5 Bb4:.25 Db5:.25 F5:1 | Eb5:.75 F5:.25 Ab5:1 r:1 C5:.5 Eb5:.5 | Gb5:.5 F5:.5 Db5:.5 Bb4:.5 C5:.5 Eb5:.5 F5:.5 Gb5:.5 | F5:1 Db5:1 r:2"""
H3 = """Bb4:.75 Db5:.25 F5:1 r:.5 F5:.25 Db5:.25 F5:1 | C5:.75 Eb5:.25 Ab5:1 r:1 Ab5:.5 F5:.5 | r:.5 F5:.5 Gb5:.5 F5:.5 Db5:.5 Bb4:.5 Db5:.5 Eb5:.5 | F5:1 Eb5:1 r:2 |
 Bb5:.75 Ab5:.25 F5:1 r:.5 Db5:.25 F5:.25 Db5:1 | C5:.75 Eb5:.25 F5:1 r:1 Ab5:.5 F5:.5 | Gb5:.5 Gb5:.5 F5:.5 Db5:.5 Eb5:.5 Gb5:.5 C5:.5 Bb4:.5 | Ab4:1 Db5:1 r:2"""
VB = """r:.5 F5:.5 Ab5:.5 Bb5:.5 Db6:1 Bb5:.5 Ab5:.5 | F5:.75 Eb5:.75 C5:.5 Ab4:1 r:1 | Bb4:.5 Db5:.5 F5:.5 Gb5:.5 Bb5:.5 Ab5:.5 Gb5:.5 F5:.5 | Eb5:1.5 C5:.5 Gb4:1 r:1 | r:1 Bb5:.5 Ab5:.5 F5:.5 Db5:.5 Bb4:1 | C5:.5 Eb5:.5 Ab5:1.5 F5:.5 C5:1 | Db5:.33 F5:.33 Bb5:.34 Db6:1 C6:.5 Bb5:.5 Ab5:1 | F5:1 Db5:.5 Ab4:.5 C5:2"""
TR = "r:4 | r:2.5 Ab5:.25 F5:.25 C5:1 | r:4 | r:2 Eb5:.5 Gb5:.5 F5:1 | r:4 | r:2.5 Eb5:.25 F5:.25 Ab5:1 | r:4 | r:2 F5:.5 Ab5:.5 C6:1"
BA = "0:3:R! 3:3:5 7:3:O 10:3:7 14:2:5 || 0:3:R! 3:1:R 6:2:3 8:4:5 13:3:A || 0:4:R! 5:2:2 7:3:3 10:4:5 14:2:7 || 0:3:R! 4:3:O 8:2:7 10:2:5 13:3:A"
BB = "0:4:R! 4:3:3 8:3:5 11:2:7 14:2:A || 0:3:R! 3:3:O 7:2:7 9:3:5 13:3:A || 0:4:R! 4:4:5 8:4:O 12:4:3 || 0:4:R! 4:4:3 8:4:5 12:4:A"
s = Song("Long Orange Cord", 94, {
    "ld": track("The Hook", 54, mix=0), "bv": track("The Other One", 53, pan=.35, mix=-6), "vb": track("Vibraphone", 11, pan=.4, mix=-3), "ep": track("Electric Piano", 4, pan=-.3, mix=-5), "tp": track("Muted Trumpet", 59, pan=-.15, mix=-4),
    "jg": track("Jazz Guitar", 26, pan=-.5, mix=-9), "bs": track("Upright Bass", 32, mix=4), "dr": kit("Speakeasy Kit", -1, gm=8)}, swing=.2, seed=1991, by="In the spirit of A Tribe Called Quest")
E1, E2 = [("ep", "x..x......x....." "..x...x...x....." "x..x......x..x.." "..x.......x.x...", 4, 56, 75)], [("ep", "x.....x...x....." "x..x....x....x.." "..x..x....x....." "x.....x..x......", 4, 58, 77)]
G = [("jg", "....u.......u..." "....u..u....u...", 5)]
s.sec("Intro", "Ebm9 | Ab13 | Ebm9 | Ab13", bass=BA, drums=D0, lead=("vb", " | ".join(R1.split("|")[:4]), 0, 80, False), vel=.78)
s.sec("Verse 1", VC, drums=D1, fill=FILL, bass=BA, comp=E1, lead=("vb", R1, -12, 70, False), vel=.88, words="""Speakers on the sidewalk, crates by the gate
Not one plug on the street, and it's quarter past eight
Miss Pearl, third floor, put her head out to see
Said, what do you need? I said, power, if it's free
Down came a cord, it was orange and thick
Past the second-floor window with a knot and a brick
Plugged in the table and it started to hum
Block came out, and the next block come""")
HOOK = "Long orange cord, how long?\nThree floors down and it's still going strong\nLong orange cord, go on\nPearl got the power and we got the song"
s.sec("Hook 1", CC, drums=D2, fill=FILL, bass=BB, comp=E2, strum=G, lead=[("tp", TR, 0, 70, False), ("ld", H1)], harm=("bv", 78), vel=1.0, crash=True, words=HOOK)
s.sec("Verse 2", VC, drums=D1, fill=FILL, bass=BA, comp=E2, lead=("vb", R2, 0, 66, False), vel=.92, words="""Only one rule: when she's ironing, wait
'Cause the iron and the amp couldn't both operate
Nine o'clock sharp, all the music went dead
She's pressing one collar and she sticks out her head
Sorry, go ahead. And the record went round
Low as a cow till it came up to sound
Paid her in chicken and a song she could pick
Always a slow one, and always for Vic""")
s.sec("Hook 2", CC, drums=D2, fill=FILL, bass=BB, comp=E1, strum=G, lead=[("tp", TR.replace("Ab5:.25 F5:.25 C5:1", "C5:.25 Eb5:.25 F5:1"), 0, 76, False), ("ld", H2)], harm=("bv", 82), vel=1.03, crash=True, words=HOOK)
s.sec("Vibes", CC, drums=D3, fill=FILL, bass="0:4:R! 4:4:3 8:4:5 12:4:A || 0:4:R! 4:4:5 8:4:7 12:4:A || 0:4:O! 4:4:7 8:4:5 12:4:3", comp=E1, lead=("vb", VB, 0, 90, True), vel=.98)
s.sec("The iron is on", BR, bass="0:14:R || 0:8:R 10:4:5", comp=[("ep", "x...............", 4, 56, 75)], lead=("tp", "r:1 Db5:1 F5:1.5 Ab5:.5 | F5:1 Db5:1 C5:2 | r:1 Bb4:1 F5:1 Db5:1 | Eb5:3 r:1", 0, 66, True), vel=.72, words="(spoken) Miss Pearl? You ironing?")
s.sec("Verse 3", VC, drums={k: D1[k] for k in "KS"}, fill=FILL, bass=BA, comp=E1, lead=("vb", R1.replace("Bb5:.5 F5:.5 Db5:.5 F5:.5 r:2", "r:2 Db5:.5 F5:.5 Bb5:1").replace("Db5:.5 F5:.5 Ab5:.5 F5:.5 Bb5:1 r:1", "r:1 Bb5:.5 Ab5:.5 F5:.5 Db5:.5 r:1"), 0, 62, False), vel=.86, words="""Went by in the winter, her window was black
Bill on the door with a stamp on the back
Said she was fine, had a candle, a shawl
Said it was nice with no TV at all
I live there now, second floor, by the stair
Looked in the closet and the cord was still there
Ran it back up the same way it came down
One lamp came on, and a slow one went round""")
HOOK3 = "Long orange cord, how long?\nOne floor up and it's still going strong\nLong orange cord, go on\nWe got the power and Pearl got the song"
s.sec("Hook 3", CC, 2, drums=D2, fill=FILL, bass=BB, comp=E2, strum=G, lead=[("vb", R2.replace("Gb5:.5 Bb5:.5 Db6:.5 Bb5:.5 F5:1", "F5:.5 Bb5:.5 Db6:.5 Bb5:.5 F5:1") + " | " + TR, 0, 64, False), ("ld", H3 + " | " + H2)], harm=("bv", 86), vel=1.07, crash=True, words=HOOK3)
s.sec("Outro", "Gbmaj9 | Fm7 | Ebm9 | Dbmaj9", drums=D0, bass=BA, comp=[("ep", "x...............", 4, 56, 75)], lead=("vb", "Bb5:.5 F5:.5 Db5:1 r:2 | r:2 C5:.5 Eb5:.5 Ab5:1 | Gb5:.5 F5:.5 Db5:1 r:2 | F5:1 Ab5:3", 0, 70, False), vel=.7)
s.end("Dbmaj9", ("ep",), 5)
s.own_drums = True; s.drums_over = 0; s.space = .6; s.ride = {"The iron is on": -1, "Hook 3": 1}; s.feel = "hiphop"
s.tag = "singing, relaxed, friendly, jazzy"; s.rap = "rapping, laid back, conversational, warm, a little nasal"; s.wet = .08
