from band import Song, track, kit
# Acoustic pop about being bad at saying sorry by text. Starts as one guitar, ends as a dance floor.
D1 = {"K": "x.......x.......", "s": "....x.......x...", "H": "..x...x...x...x."}
D2 = {"K": "x..x..x...x....." "x..x..x...x...x." "x..x..x...x....." "x..x..x..x..x...", "L": "....X.......X...", "s": "......x.......x." "......x......x.x" "......x.......x." "..x...x...x...x.", "H": "x.xxx.xxx.xxx.xx" "x.xxx.xxx.xqx.x." "x.xxx.xxx.xxx.xx" "x.xxx.xtx.xxx.x."}
D3 = {**D2, "K": "x..x..x.x..x..x." "x..x..x.x..x...." "x..x..x.x..x..x." "x..x..x.x.x.x.x.", "S": "....X..g....X..." "....X.......X.g." "....X..g....X..." "....X..g....X.gX", "O": "..x...x...x...x."}
DROP = {"K": "x...x...x...x...", "s": "..x..x....x..x..", "L": "....X.......X...", "O": "..x...x...x...x.", "B": "...o.....o....o." "......o....o...." "...o.....o....o." "......o..o..o..."}
FILL = {"K": "x..x..x.........", "S": "....X...X.X.XXXX", "H": "x.xxx.xx........"}; STOP = {"K": "x..x..x.........", "L": "....X..........."}
VC = "Cadd9 | G | Am7 | Fmaj7"; PC = "Dm7 | Em7 | Fmaj7 | Gsus4"; CC = "Fmaj7 | G | Am7 | C | Fmaj7 | G | Am7 | G"
V1 = """r:.5 E4:.5 G4:.5 G4:.5 A4:.5 G4:.5 E4:1 | r:.5 D4:.5 G4:.5 B4:.5 A4:.5 G4:.5 D4:1 | r:.5 E4:.5 A4:.5 A4:.5 C5:.5 B4:.5 A4:1 | G4:.5 A4:.5 E4:1 C4:1 r:1 |
 r:.5 E4:.5 G4:.5 G4:.5 A4:.5 C5:.5 G4:1 | r:.5 B4:.5 B4:.5 A4:.5 G4:.5 A4:.5 B4:1 | r:.5 C5:.5 C5:.5 B4:.5 A4:.5 G4:.5 E4:1 | A4:.5 G4:.5 E4:1 F4:.5 E4:.5 r:1"""
V2 = """G4:.25 G4:.25 E5:.5 D5:.5 C5:.5 G4:1 r:1 | G4:.25 G4:.25 D5:.5 B4:.5 A4:.5 G4:1 r:1 | A4:.25 A4:.25 E5:.5 D5:.5 C5:.5 A4:.5 C5:.5 r:1 | r:.5 A4:.5 C5:.5 A4:.5 G4:1 r:1 |
 G4:.25 G4:.25 E5:.5 D5:.5 C5:.5 E5:1 r:1 | G4:.25 G4:.25 D5:.5 D5:.5 B4:.5 G4:1 r:1 | A4:.25 A4:.25 E5:.5 E5:.5 D5:.5 C5:.5 A4:.5 r:1 | r:.5 C5:.5 D5:.5 C5:.5 A4:1 r:1"""
P = "F4:.5 A4:.5 D5:1 C5:.5 A4:.5 r:1 | G4:.5 B4:.5 E5:1 D5:.5 B4:.5 r:1 | A4:.5 C5:.5 F5:1 E5:.5 C5:.5 r:1 | D5:1 G5:2 r:1"
CH = """r:.5 C5:.5 C5:.5 E5:.5 D5:.5 C5:.5 A4:1 | B4:.5 D5:1 G4:1.5 r:1 | r:.5 C5:.5 C5:.5 E5:.5 G5:.5 E5:.5 C5:1 | E5:.5 D5:1 C5:1.5 r:1 |
 r:.5 C5:.5 C5:.5 E5:.5 D5:.5 C5:.5 A5:1 | G5:.5 D5:1 B4:1.5 r:1 | r:.5 A4:.5 C5:.5 E5:.5 D5:.5 C5:.5 A4:1 | B4:.5 A4:1 G4:1.5 r:1"""
RIFF = """C5:.25 r:.25 A4:.25 C5:.5 r:.25 E5:.5 D5:.25 C5:.25 r:.25 A4:.25 C5:1 | B4:.25 r:.25 G4:.25 B4:.5 r:.25 D5:.5 G5:.5 D5:.5 B4:1 | C5:.25 r:.25 A4:.25 E5:.5 r:.25 C5:.5 A5:.5 G5:.25 E5:.25 C5:1 | E5:.5 D5:.25 C5:.5 r:.25 G4:.5 C5:.5 E5:.5 G5:1 |
 C5:.25 r:.25 A4:.25 C5:.5 r:.25 F5:.5 E5:.25 C5:.25 r:.25 A4:.25 F5:1 | D5:.25 r:.25 B4:.25 D5:.5 r:.25 G5:.5 F5:.5 D5:.5 B4:1 | A5:.5 G5:.25 E5:.5 r:.25 C5:.5 E5:.5 C5:.5 A4:1 | B4:.5 D5:.5 G5:1 D5:1 r:1"""
BR = """A4:1.5 G4:.5 E4:1 r:1 | G4:1 A4:.5 B4:.5 G4:1 r:1 | C5:1.5 B4:.5 A4:1 E4:1 | F4:.5 A4:.5 C5:2 r:1 | A4:1.5 C5:.5 E5:1 r:1 | D5:1 E5:.5 D5:.5 B4:1 r:1 | F5:1.5 E5:.5 C5:1 A4:1 | D5:1 C5:.5 D5:2 r:.5"""
CH3 = " | ".join(CH.split("|")[:4]) + """ | r:.5 E5:.5 E5:.5 G5:.5 A5:.5 G5:.5 C6:1 | B5:.5 G5:1 D5:1.5 r:1 | r:.5 C5:.5 E5:.5 A5:.5 G5:.5 E5:.5 C5:1 | D5:.5 E5:1 G5:1.5 r:1"""
BV, BC = "0:7:R 8:3:R 12:3:5", "0:3:R 3:3:R 6:4:5 10:3:R 14:2:A || 0:3:R 3:3:R 6:2:O 10:4:R || 0:3:R 3:3:R 6:4:3 10:3:5 14:2:R || 0:3:R 3:3:R 6:4:5 10:2:3 12:3:R"
BD = "2:2:R! 6:2:R 10:2:5 14:2:R || 2:2:R! 6:2:O 10:2:R 13:3:A || 2:2:R! 6:2:R 10:2:3 14:2:5 || 2:2:R! 5:1:R 6:2:O 10:2:5 14:2:A"
s = Song("Three Dots", 100, {
    "ld": track("Lead Guitar", 27, mix=0), "bv": track("Second Voice", 53, pan=.3, mix=-9), "ac": track("Acoustic Guitar", 25, pan=-.35, mix=-2), "gt": track("Muted Guitar", 28, pan=.45, mix=-6),
    "ep": track("Electric Piano", 4, pan=.2, mix=-6), "rf": track("Flute Hook", 73, mix=-1), "st": track("Strings", 48, mix=-10), "bs": track("Bass", 33, mix=1), "dr": kit("SoCal Kit", -7, gm=0)}, swing=.06, seed=100, by="In the spirit of Justin Bieber")
A1, A2 = [("ac", "1 . 3 2 . 3 1 2", 3)], [("ac", ". 2 1 3 2 . 3 1", 3)]; AS = [("ac", "x..xx.xx.x.xx.x.", 5, 45, 74)]; EP = [("ep", "x..x..x...x.....", 4, 55, 76)]
s.sec("Intro", VC, pick=A1, vel=.8)
s.sec("Verse 1", VC, 2, drums=D1, bass=BV, lead=("ld", V1), pick=A1, vel=.86, words="""Three dots on my phone again
Then you put the thing away
I wrote it out in my head
But couldn't say
I said I was stuck at work
I was sitting in the car
You were only up the stairs
And it felt so far""")
PW = "Typing, stopping\nDraft one, dropping\nDraft ten, talking\nTo you"
s.sec("Pre 1", PC, drums={"K": "x.......x.......", "H": "x.x.x.x.x.x.x.x."}, fill=STOP, bass="0:15:R", lead=("ld", P), comp=EP, hold=[("st", 3, 57, 76, 60)], vel=.9, words=PW)
HOOK = "Tell me that you're still awake\nI'm outside\nEvery word I had to say\ncame out wrong\nTell me it is not too late\nto say it right\nThree dots and a big mistake\nall night long"
s.sec("Chorus 1", CC, drums=D2, fill=STOP, bass=BC, lead=("ld", CH), harm=("bv", 76), comp=AS + EP, vel=1.0, crash=True, words=HOOK)
s.sec("Drop 1", CC, drums=DROP, fill=FILL, bass=BD, lead=("rf", RIFF, 0, 88, False), comp=[("gt", "x..x..x...x..x..", 3, 55, 72)], vel=1.0, crash=True)
s.sec("Verse 2", VC, 2, drums=D2, bass=BC, lead=("ld", V2), pick=A2, vel=.9, words="""Now your sister's mad at me
And she doesn't text at all
And your dog still sits with me out
in the front hall
And I brought you back your key
And I brought a bag of limes
And I practised sorry with him
like nine times""")
s.sec("Pre 2", PC, drums={"K": "x...x...x...x...", "H": "x.x.x.x.x.x.x.x.", "s": "..x..x....x..x.."}, fill=STOP, bass="0:7:R 8:7:5", lead=("ld", P), comp=EP, pick=A2, hold=[("st", 3, 57, 79, 68)], vel=.94, words=PW)
s.sec("Chorus 2", CC, drums=D3, fill=FILL, bass=BC, lead=("ld", CH), harm=("bv", 80), comp=AS + EP + [("gt", "..x...x...x...x.", 3, 60, 76)], vel=1.03, crash=True, words=HOOK)
s.sec("Bridge", "Am7 | G | Fmaj7 | C | Am7 | G | Dm7 | Gsus4", bass="0:15:R", lead=("ld", BR), pick=A1, hold=[("st", 3, 57, 76, 66)], vel=.8, words="""Put it down
Come out here now
Say my name out
loud to me
I got nothing
clever to say now
Only this sorry
in the street""")
s.sec("Chorus 3", CC, drums=D3, fill=FILL, bass=BC, lead=("ld", CH3), harm=("bv", 84), comp=AS + EP, hold=[("st", 3, 60, 79, 70)], vel=1.07, crash=True, words=HOOK)
s.sec("Drop 2", CC, drums={**DROP, "S": "....X..g....X.gX"}, bass=BD, lead=[("rf", RIFF, 0, 90, False), ("st", "A5:4 | B5:4 | C6:4 | G5:4 | A5:4 | B5:4 | C6:4 | D6:4", 0, 66, True)], comp=AS + [("gt", "x..x..x...x..x..", 3, 55, 72)], vel=1.05, crash=True)
s.sec("Outro", VC, pick=A2, lead=("ld", "r:.5 E4:.5 G4:.5 G4:.5 A4:.5 G4:.5 E4:1 | r:4 | r:2 C5:.5 B4:.5 A4:1 | G4:.5 E4:1 C4:2 r:.5"), vel=.75)
s.end("Cadd9", ("ac",), 4)
s.own_drums = True; s.space = .6; s.ride = {"Bridge": -1, "Chorus 3": 1}
s.tag = "singing, young, warm, sincere pop"
