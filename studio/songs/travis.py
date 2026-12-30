from band import Song, track, kit
T = {"K": "x.....x...x....." "x..x......x..x.." "x.....x...x....x" "x..x..x.....x...", "S": "............X...", "L": "....X.......X...", "H": "x.xrx.x.xtx.x.xr" + "x.x.xqx.xrx.xtxq"}
T2 = {"K": "x..x..x...x..x.." "x.....x..x....x." "x..x......x.x..." "x.x...x..x...x..", "S": "....X.......X...", "L": "....x.......x...", "H": "xrx.xtx.xqx.xrx." + "x.xqx.xtxrx.xqxq", "O": "..............x."}
OFF = {"P": "x.......x.......", "s": "x.x.x.x.x.x.x.x."}
FILL = {"K": "x.....x.........", "S": "....X...x.x.XqXq", "H": "x.xqxtxq"}
HK = """E5:.5 E5:.25 D5:.25 E5:.5 G5:.5 E5:.5 D5:.5 B4:1 | r:.5 E5:.25 E5:.25 D5:.5 E5:.5 C5:1 r:1 | B4:.5 D5:.5 E5:.5 G5:.5 A5:.5 G5:.5 E5:1 | F5:.5 E5:1.5 r:2 |
 E5:.5 E5:.25 D5:.25 E5:.5 G5:.5 B5:.5 A5:.5 G5:1 | r:.5 G5:.25 G5:.25 E5:.5 G5:.5 C5:1 r:1 | B4:.5 D5:.5 E5:.5 G5:.5 A5:.5 G5:.5 E5:1 | F5:.5 E5:2 r:1.5"""
BELL = """B5:.5 G5:.5 E5:.5 G5:.5 B5:.5 G5:.5 F#5:.5 G5:.5 | C6:.5 G5:.5 E5:.5 G5:.5 B5:.5 G5:.5 E5:.5 G5:.5 | B5:.5 G5:.5 E5:.5 G5:.5 B5:.5 G5:.5 F#5:.5 G5:.5 | C6:.5 A5:.5 F5:.5 A5:.5 E5:.5 A5:.5 F5:.5 A5:.5"""
AD = """r:3 B4:.25 D5:.25 E5:.5 | r:4 | r:3 E5:.25 G5:.25 E5:.5 | r:2 F5:.5 E5:1.5"""
FL = """F#5:1 B5:.5 A5:.5 F#5:1 D5:1 | E5:.5 D5:.5 B4:1 r:2 | G5:1 B5:.5 G5:.5 E5:1 B4:1 | C#5:.5 E5:.5 F#5:1 A#5:1 F#5:1"""
HK2 = """B4:.25 B4:.25 D5:.25 B4:.25 F#5:.5 D5:.5 B4:.25 B4:.25 D5:.25 B4:.25 F#5:.5 E5:.5 | D5:1 B4:.5 G4:.5 r:2 | E5:.25 E5:.25 G5:.25 E5:.25 B5:.5 G5:.5 E5:.25 E5:.25 G5:.25 E5:.25 F#5:.5 E5:.5 | F#5:1 E5:.5 C#5:.5 A#4:1 r:1"""
HKB = """G5:.5 G5:.25 E5:.25 G5:.5 B5:.5 G5:.5 E5:.5 D5:1 | r:.5 C5:.25 D5:.25 E5:.5 G5:.5 E5:1 r:1 | E5:.5 G5:.5 B5:.5 A5:.5 G5:.5 E5:.5 D5:.5 B4:.5 | A5:.5 F5:1.5 r:2 |
 B5:.5 B5:.25 A5:.25 G5:.5 E5:.5 G5:.5 A5:.5 B5:1 | r:.5 B5:.25 B5:.25 G5:.5 E5:.5 G5:1 r:1 | E5:.5 D5:.5 B4:.5 D5:.5 E5:.5 G5:.5 B5:1 | A5:.5 E5:2 r:1.5"""
VS = """r:.5 B4:.25 B4:.25 D5:.5 E5:.5 B4:.5 G4:.5 E4:1 | r:.5 G4:.25 G4:.25 B4:.5 C5:.5 E5:1 D5:.5 B4:.5 | r:1 E5:.25 D5:.25 B4:.5 G4:.5 B4:1.5 | A4:.5 C5:.5 F5:1 E5:1 r:1 |
 B4:.25 B4:.25 B4:.25 D5:.25 E5:.5 r:.5 B4:.25 B4:.25 D5:.25 E5:.25 G5:1 | E5:.5 C5:.5 G4:1 r:1 C5:.25 D5:.25 E5:.5 | G5:.5 E5:.5 B4:.5 E5:.5 D5:.25 B4:.25 G4:.5 r:1 | C5:.25 C5:.25 A4:.5 F4:.5 A4:.5 C5:.5 E5:1.5 |
 r:1 G5:.5 G5:.5 E5:.5 G5:.5 A5:.5 B5:.5 | G5:1 E5:.5 D5:.5 C5:1 r:1 | B5:.5 A5:.25 G5:.25 E5:.5 G5:.5 B4:1 r:1 | r:.5 A5:.5 F5:.5 C5:.5 E5:1 C5:1 |
 E4:.5 G4:.5 B4:.5 E5:.5 r:.5 D5:.25 D5:.25 B4:1 | r:.5 E5:.5 G5:.5 C5:.5 B4:1 G4:1 | E5:.25 E5:.25 D5:.25 E5:.25 G5:.5 E5:.5 B5:1 G5:1 | F5:1 A5:.5 F5:.5 E5:2"""
BB = "E6:1 B5:.5 G5:.5 E5:1 r:1 | r:1 G5:.5 C6:.5 E6:1 D6:1 | B5:1.5 G5:.5 E5:2 | A5:.5 C6:.5 F5:1 E5:2"
BC = "r:2 E5:.5 G5:.5 B5:1 | E6:1 C6:1 G5:2 | r:1 B5:.5 E6:.5 D6:1 B5:1 | C6:1 A5:1 F5:2"
BD = "G5:.5 B5:.5 E6:.5 B5:.5 G5:.5 B5:.5 D6:.5 B5:.5 | G5:.5 C6:.5 E6:.5 C6:.5 G5:.5 B5:.5 E6:.5 B5:.5 | E5:1 G5:1 B5:1 D6:1 | C6:.5 A5:.5 F5:.5 E5:.5 C5:2"
BE = "r:3 B5:.5 E6:.5 | C6:2 r:2 | r:3 G5:.5 B5:.5 | A5:2 r:2"
NB = """F#5:.5 F#5:.25 D5:.25 B4:.5 D5:.5 F#5:.5 A5:.5 F#5:1 | G5:.5 F#5:.5 D5:.5 B4:.5 r:2 | r:.5 G5:.25 G5:.25 E5:.5 D5:.5 B4:.5 D5:.5 E5:1 | C#5:.5 E5:.5 F#5:1 A#5:1 r:1 |
 B5:1 A5:.5 F#5:.5 D5:.25 D5:.25 F#5:.5 B4:1 | r:1 D5:.5 G5:.5 B5:1 A5:.5 F#5:.5 | G5:.5 E5:.5 B4:1 G4:.5 B4:.5 E5:1 | F#5:.5 E5:.5 C#5:1 F#5:1 r:1 |
 r:.5 B4:.25 D5:.25 F#5:.25 D5:.25 B4:.5 D5:.5 F#5:.5 B5:1 | A5:.5 F#5:.5 D5:1 G5:2 | B5:.25 B5:.25 G5:.25 B5:.25 E5:.5 G5:.5 B5:.5 D6:.5 B5:1 | A#5:1 F#5:1 C#5:2"""
FM = "r:2 D6:1 B5:1 | A5:1.5 F#5:.5 D5:2 | r:1 E5:.5 G5:.5 B5:1 D6:1 | C#6:2 A#5:2"
FN = "B5:.5 C#6:.5 D6:1 F#6:2 | r:1 G5:.5 B5:.5 D6:1 B5:1 | G5:1 B5:.5 E6:.5 D6:1 B5:1 | A#5:1 C#6:1 F#5:2"
A, Z = "Em | Cmaj7 | Em | Fmaj7", "Bm | Gmaj7 | Em7 | F#7"
B8 = "0:6:R 6:4:R 10:5:R || 0:3:R 3:7:R~ 10:3:5 13:3:A || 0:6:R~ 6:4:O 10:5:R || 0:3:R 3:3:R 6:6:R 12:4:A"
B9 = "0:3:R 3:3:R 6:4:R 10:3:O~ 13:3:R || 0:6:R 6:3:R 9:5:5 14:2:A || 0:3:R 3:7:R~ 10:2:O 12:4:R || 0:2:R 2:4:R 6:3:R 9:4:R 13:3:A"
s = Song("Ferris Wheel, 4 A.M.", 74, {
    "ld": track("Dream Voice", 54, mix=1), "bv": track("Echo Voice", 54, pan=-.5, mix=-8), "bl": track("Carousel Bells", 11, pan=.35, mix=-5), "fl": track("Flute", 73, pan=-.3, mix=-4),
    "pd": track("Night Pad", 89, mix=-7), "bs": track("808", 39, mix=3), "dr": kit("SoCal Kit", 1, gm=25)}, seed=404, by="In the spirit of Travis Scott")
HOOK = "Round and around, never touching the ground\nWhole city look like a coin that I found\nHold on to me when it stops at the top\nI don't want it to stop"
s.sec("Intro", A, 2, drums=OFF, lead=("bl", BELL + " | " + BB, 0, 74, False), hold=[("pd", 3, 55, 74, 66)], vel=.76)
h = lambda tune, bells: dict(bass=B8, lead=[("bl", bells, 0, 64, False), ("ld", tune)], harm=("bv", 78), hold=[("pd", 3, 55, 74, 72)], words=HOOK)
s.sec("Hook 1", A, 2, drums=T, fill=FILL, vel=1.0, crash=True, **h(HK, BC + " | " + BD))
s.sec("Verse 1", A, 4, drums=T, fill=FILL, bass=B8, lead=[("bl", " | ".join([BE, BC, BE, BB]), -12, 56, False), ("ld", VS, 0, 78)], hold=[("pd", 3, 52, 71, 60)], vel=.92, words="""Paid the man double to leave the lights on
Everybody else in the city long gone
Popcorn on the floor and the music in slow mo
Phone on the dash saying, where did you go?
Up at the top you can see my old street
Same broken light and the same bus seat
I used to look up at this wheel from my room
Now I look back and I wave at him too
Wind pick up and the whole thing sway
You got your eyes closed, you're counting the days
I got my hand on the rail, playing calm
Heart going off like a car alarm
Nobody down there to bring us back in
Fine by me, take me round it again
Sun coming up like it's something we owe
One more time, then I'm letting it go""")
s.sec("Hook 2", A, 2, drums=T2, fill=FILL, vel=1.04, crash=True, **h(HKB, BD + " | " + BB))
s.tempo.append((s.t, 66))
s.sec("The wheel stops", "Bm | Gmaj7 | Bm | F#7", lead=("fl", FL.replace("C#5:.5 E5:.5 F#5:1 A#5:1 F#5:1", "F#5:2 A#5:2").replace("G5:1 B5:.5 G5:.5 E5:1 B4:1", "F#5:1 B5:.5 F#5:.5 D5:1 B4:1")), hold=[("pd", 3, 54, 73, 84)], bass="0:15:R", vel=.72, words="(spoken) Is it broken? No. It's just the end of the night")
s.tempo.append((s.t, 80))
s.sec("New beat", Z, 4, drums=T2, fill=FILL, bass=B9, lead=[("fl", " | ".join(["r:4 | r:4 | r:4 | r:4", FM, FL, FN]), 0, 78, False), ("ld", HK2 + " | " + NB)], hold=[("pd", 3, 54, 73, 70)], vel=1.08, crash=True, words="""Down, down, I'm coming down now
Ground, ground, I hear the ground now
Keep your ticket, keep the stub
Say you were there when the lights came up""")
s.sec("Outro", Z, lead=("fl", FM), hold=[("pd", 3, 54, 73, 70)], vel=.7)
s.end("Bm", ("bl",), 6)
s.tag = "singing, dark, hypnotic, autotuned"; s.wet = .3; s.room = 2.4
