from band import Song, track, kit
H = "x.x.xrx.x.x.xtx."
T = {"K": "x......x..x.....", "S": "....X.......X...", "L": "....x.......x...", "H": H + "x.x.x.xqx.xrx.x."}
T2 = {"K": "x......x..x...x.", "S": "....X.......X...", "L": "....x.......x...", "H": "xrx.x.xtx.xrx.xq", "O": "......x........."}
OFF = {"H": "x...x...x...x.r.", "L": "............x..."}
FILL = {"K": "x......x........", "S": "....X.......XrXq", "H": "x.x.xrx.xtxqx.x."}
CH = "Fm9 | Dbmaj9 | Bbm9 | Cm7 C7b9"
HK = """C5:.5 C5:.25 C5:.25 Eb5:.5 C5:.5 r:.25 Ab4:.25 Bb4:.5 Ab4:.5 G4:.5 | F4:1.5 r:.5 F5:.5 Eb5:.25 C5:.25 Eb5:1 | Db5:.5 Db5:.25 Db5:.25 F5:.5 Db5:.5 r:.25 C5:.25 Bb4:.5 Ab4:.5 Bb4:.5 | C5:1.5 r:.5 G4:.5 Bb4:.5 C5:1 |
 C5:.5 Ab5:1 r:.5 C5:.5 G5:1 r:.5 | r:.5 F5:.5 Eb5:.5 C5:.5 Eb5:.5 C5:.5 Ab4:1 | r:.5 Bb4:.25 C5:.25 Db5:.5 F5:.5 Eb5:.5 Db5:.5 C5:.5 Bb4:.5 | C5:2.5 r:1.5"""
V1 = """F4:.25 F4:.25 Ab4:.25 Ab4:.25 C5:.5 Ab4:.5 r:.25 F4:.25 Ab4:.25 C5:.25 Bb4:.5 Ab4:.5 | F4:.5 Ab4:.25 F4:.75 r:2.5 | F4:.25 F4:.25 Ab4:.25 Bb4:.25 Db5:.5 Bb4:.5 r:.25 Ab4:.25 Bb4:.25 Db5:.25 C5:.5 Bb4:.5 | G4:.5 Bb4:.25 G4:.75 r:1.5 C5:.5 Eb5:.5 |
 C5:.33 C5:.33 C5:.34 Eb5:.33 C5:.33 Ab4:.34 C5:.33 C5:.33 C5:.34 Eb5:.5 C5:.5 | F5:1 Eb5:.5 C5:.5 r:2 | Db5:.33 Db5:.33 Db5:.34 F5:.33 Db5:.33 Bb4:.34 Db5:.33 Db5:.33 Db5:.34 F5:.5 Eb5:.5 | C5:1.5 Bb4:.5 G4:1 r:1"""
V2 = """r:.5 C5:.5 Eb5:.5 F5:1 Eb5:.5 C5:1 | r:.5 Ab4:.25 C5:.25 Eb5:.5 C5:.5 Ab4:.5 F4:1.5 | Db5:.25 Db5:.25 C5:.25 Bb4:.25 Db5:.5 F5:.5 Db5:.25 C5:.25 Bb4:1.5 | G4:.5 Bb4:.5 C5:1 r:.5 E5:.5 G5:1 |
 Ab5:.75 G5:.25 F5:.5 Eb5:.5 r:.5 C5:.5 Eb5:.5 F5:.5 | F5:.33 Eb5:.33 C5:.34 Ab4:1 r:.5 C5:.5 Db5:.5 Eb5:.5 | F5:1 Db5:.5 Bb4:.5 r:.5 Db5:.5 F5:.5 Ab5:.5 | G5:1.5 Eb5:.5 C5:1 r:1"""
HALF = " | ".join(HK.split("|")[:3]) + " | C5:.5 Eb5:.5 C5:1 r:2"
LAST = " | ".join(HK.split("|")[:4]) + """ | C5:.5 Ab5:1 r:.5 Eb5:.5 C6:1 r:.5 | r:.5 F5:.5 Ab5:.5 F5:.5 Eb5:.5 F5:.5 Ab5:1 | r:.5 F5:.25 F5:.25 Ab5:.5 F5:.5 Bb5:.5 Ab5:.5 F5:.5 Db5:.5 | C6:2 Bb5:.5 G5:.5 r:1"""
BR = """Ab5:1.5 G5:.5 F5:1 Eb5:1 | F5:3 r:1 | F5:1.5 Eb5:.5 Db5:1 C5:1 | F5:2 C5:1 r:1 | Ab5:1.5 G5:.5 F5:1 C6:1 | Ab5:3 r:1 | F5:1 Db5:.5 F5:.5 Ab5:1 F5:1 | G5:2.5 r:1.5"""
B8 = "0:6:R 7:3:R 10:5:R || 0:6:R 7:3:O~ 10:4:R 14:2:A"
s = Song("Keys to the Valet", 68, {
    "ld": track("Dream Voice", 54, mix=2), "bv": track("Second Voice", 54, pan=-.35, mix=-5), "ep": track("Electric Piano", 4, pan=.2, mix=-5), "gt": track("Night Guitar", 27, pan=.45, mix=-8),
    "pd": track("Pad", 89, mix=-10), "bs": track("808", 39, mix=2), "dr": kit("SoCal Kit", 1, gm=25)}, seed=68, by="In the spirit of Don Toliver")
EP = [("ep", "x.......x..x....", 4, 53, 74)]; GT = [("gt", ". 2 3 1 . 2 1 3", 3)]
HOOK = "Keys to the valet, I'm not coming home (all night, all night)\nCity on silent, you light up my phone (my phone)\nSlow down, slow down\nWe got all night and nowhere to go"
s.sec("Intro", CH, comp=EP, pick=GT, hold=[("pd", 3, 60, 79, 60)], vel=.8)
hk = dict(bass=B8, lead=("ld", HK), harm=("bv", 82), comp=EP, hold=[("pd", 3, 60, 79, 66)], words=HOOK)
s.sec("Hook 1", CH, 2, drums=T, fill=FILL, vel=1.0, crash=True, **hk)
s.sec("Verse 1", CH, 2, drums=T, fill=FILL, bass=B8, lead=("ld", V1), comp=EP, pick=GT, vel=.92, words="""Left the light on in the kitchen, took the long way
Sky look purple
Every song on in the whip is your song, babe
Drive in circles
Told my mama I'd be careful with the late nights
She just laughed at me
Red light, green light, every one a brake light
You keep asking me""")
s.sec("Hook 2", CH, drums=T2, fill=FILL, vel=1.02, crash=True, pick=GT, **{**hk, "lead": ("ld", HALF), "words": "\n".join(HOOK.split("\n")[:2])})
s.sec("Verse 2", CH, 2, drums=OFF, fill=FILL, bass="0:3:R 6:4:5 11:4:R || 0:6:R 7:3:O~ 10:4:R 14:2:A", lead=("ld", V2), pick=GT, hold=[("pd", 3, 60, 79, 58)], vel=.9, words="""Valet knows my name
Keeps it by the front door
Came for one song, I stayed for like four
Moon on the dashboard
Feet up, reading me the signs
Every exit looks like mine
Nobody's on our time
We're just fine""")
s.sec("Float", "Dbmaj9 | Eb6 | Bbm9 | C7sus4 | Dbmaj9 | Eb6 | Bbm9 | C7", drums=OFF, bass="0:15:R", lead=("ld", BR), harm=("bv", 80), comp=[("ep", "x...............", 4, 53, 74)], pick=GT, hold=[("pd", 4, 58, 80, 80)], vel=.82, words="""Hold on, let it ride
Every window open wide
I don't need a place to be
Long as you're awake with me""")
s.sec("Hook 3", CH, 2, drums=T2, fill=FILL, vel=1.06, crash=True, pick=GT, **{**hk, "lead": ("ld", LAST)})
s.sec("Outro", CH, bass="0:15:R", lead=("ld", "r:2 C5:.5 Eb5:.5 F5:1 | r:1 Eb5:.5 C5:.5 Ab4:2 | r:2 Db5:.5 C5:.5 Bb4:1 | G4:1 C5:3"), comp=EP, pick=GT, hold=[("pd", 3, 60, 79, 60)], vel=.75)
s.end("Fm9", ("gt",), 6)
s.tag = "singing, smooth melodic R&B, dreamy"; s.wet = .24; s.own_drums = True; s.ride = {"Float": -1, "Hook 3": 1.5}
