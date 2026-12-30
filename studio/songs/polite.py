from band import Song, track, kit
# "Sorry" three ways: manners, then fear, then a threat. Slow and heavy at 76, then the same pulse in threes becomes 114.
A = {"K": "x..x..x...x....x" "x..x..x...x....." "x.....x..xx....x" "x.....x.x..x....",
     "S": "....X.......X..g" "....X..g....X..." "....X.......X..g" "....X.......X.x.",
     "H": "x.x.x.xxx.x.x.x." "x.x.xrx.x.x.x..." "x.x.x.xxx.xtx.x." "x.x.x.x.xx..x...",
     "s": "..o.......o....." "......o......o.." "..o.......o....." "............o...", "B": "................" "...........x...." "................" ".......x........"}
A0 = {k: v for k, v in A.items() if k in "KS"}                       # verse one starts with kick and snare only
AH = {**A, "L": "....x.......x...", "C": "x..............." "................" "................" "................"}
STOP = {"K": "x..x..x...x.....", "S": "....X......."}                 # everything out from beat four
B = {"K": "x......x..x....." "x......x..x..x.." "x......x..x....." "x..x...x..x.....", "L": "....X.......X..." "....X.......X..." "....X.......X..." "....X.......X.xX",
     "s": "..x...x...x...x.", "H": "x.x.x.x.x.x.x.x." "x.xrx.x.x.x.xtx." "x.x.x.x.x.x.x.x." "x.x.x.xqx.x.x.x.", "B": "...o............" "................" "...........o...." "......o........."}
B2 = {**B, "S": "....X..g....X..g", "1": "................" "................" "................" "..........x.xx.."}
BF = {"K": "x......x........", "L": "....X.......", "S": "........XqXq", "3": "............x.x."}
RF = "F3:.5 Gb3:.5 F3:.5 C3:.5 r:2 | F3:.5 Gb3:.5 F3:.5 C3:.5 r:2 | F3:.5 Gb3:.5 F3:.5 Ab3:.5 r:2 | Gb3:.5 F3:.5 Eb3:.5 C3:.5 r:2"
RIFF = {"a": RF,
    "b": "F3:.5 Gb3:.5 F3:.5 C3:.5 r:1 Ab3:.5 Gb3:.5 | F3:.5 r:.5 F3:.25 Gb3:.25 F3:.5 C3:.5 r:1.5 | Db4:.5 C4:.5 Ab3:.5 F3:.5 r:2 | Gb3:.5 F3:.5 Eb3:.5 C3:.5 r:1 Db3:.5 C3:.5",  # it answers itself
    "c": "F4:1 r:1 C4:.5 Db4:.5 r:1 | r:2 Gb3:.5 F3:.5 r:1 | F4:1 r:1 Ab4:.5 Gb4:.5 r:1 | Gb4:.5 F4:.5 Eb4:.5 C4:.5 r:2",  # full of holes
    "d": "F3:.25 C4:.25 Gb3:.25 C4:.25 F3:.25 C4:.25 C3:.25 C4:.25 r:1.5 C4:.5 | F3:.25 C4:.25 Gb3:.25 C4:.25 F3:.5 C3:.5 r:2 | F3:.25 C4:.25 Gb3:.25 C4:.25 Ab3:.25 C4:.25 F3:.25 C4:.25 r:2 | Gb3:.25 Db4:.25 F3:.25 Db4:.25 Eb3:.25 Db4:.25 C3:.5 r:2",  # nervous
    "e": "F3:.5 Eb3:.5 C3:1 r:2 | Ab3:.5 Gb3:.5 F3:.5 Eb3:.5 r:2 | C4:.5 Ab3:.5 Gb3:.5 F3:.5 r:2 | Gb3:.5 Db4:.5 C4:.5 Gb3:.5 F3:2"}  # sinking
rf = lambda n, v=80, shift=0, p="ab": ("rf", " | ".join(RIFF[p[i % len(p)]] for i in range(n)), shift, v, False)
SX = "r:4 | r:2.5 C5:.25 Eb5:.25 F5:.5 Eb5:.5 | r:4 | Db5:.5 C5:.5 Ab4:1 r:2 | r:4 | r:2 F4:.25 Ab4:.25 C5:.5 Eb5:1 | r:4 | r:1 Gb5:.5 F5:.5 Db5:.25 C5:.25 Ab4:1.5"
SX2 = "r:3 C5:.25 Db5:.25 C5:.5 | Ab4:2 r:2 | r:2 F5:.5 Eb5:.25 C5:.25 F5:1 | r:4 | r:3.5 Ab5:.5 | Gb5:.5 F5:.5 C5:1 r:2 | r:4 | Db5:.25 Gb5:.25 Ab5:.5 Gb5:.5 F5:.5 r:2"
SX3 = "C5:3 Eb5:1 | F5:2 Db5:1 C5:1 | Ab4:3 C5:.5 Eb5:.5 | Gb5:3 Db5:1 | Ab5:3 F5:1 | C5:1.5 Eb5:.5 Ab4:2 | F5:2 Eb5:1 C5:1 | Db5:1 Gb5:3"
HK = """F4:1 F4:1 r:.5 Ab4:.5 F4:.5 Eb4:.5 | F4:2 r:2 | F4:1 F4:1 r:.5 Ab4:.5 Bb4:.5 Ab4:.5 | Db5:2 r:2 | F4:1 F4:1 r:.5 C5:.5 Bb4:.5 Ab4:.5 | Gb4:2 r:2 | F4:1 F4:1 r:.5 Gb4:.5 F4:.5 Eb4:.5 | F4:2.5 r:1.5"""
HK2 = " | ".join(HK.split("|")[:2]) + "| C5:1 C5:1 r:.5 Db5:.5 Eb5:.5 Db5:.5 | Gb5:2 r:2 | F5:1 F5:1 r:.5 Eb5:.5 Db5:.5 C5:.5 | Db5:2 r:2 | C5:1 C5:1 r:.5 Db5:.5 C5:.5 Ab4:.5 | F4:2.5 r:1.5"
SR = "C6:4 | Db6:4 | C6:4 | Gb5:2 F5:2"
R4, H8 = "F5 | F5 | F5 | Gb5", "Fm | Fm | Fm | Gb | Fm | Gb | Fm | Fm"; RM = "Fm | Fm | Fm | Gb"
BA = "0:3:R! 3:2:R 6:4:R || 0:3:R! 3:2:R 6:3:R 10:2:2 || 0:5:R! 9:1:R 10:4:R || 0:5:R! 8:2:R 11:3:O~"
BA2 = "0:2:R! 3:3:R 10:2:5 13:2:O~ || 0:3:R! 6:2:3 10:3:R || 0:2:R! 3:2:R 7:1:2 8:4:R || 0:5:R! 6:3:5 10:3:R 14:2:A"
BB2 = "0:1:R! 2:2:R 6:2:5 9:1:R 10:2:3 || 2:1:R! 3:1:R 6:2:O 10:2:5 14:1:R || 0:1:R! 2:2:R 7:2:3 10:3:R || 2:2:R! 5:1:O 6:2:5 9:2:3 12:1:R 14:2:A"
BB = "2:2:R! 6:2:R 10:2:3 14:1:R || 2:2:R! 6:1:R 7:2:O 10:3:R || 2:2:R! 6:2:R 10:2:3 14:1:R || 2:2:R! 5:1:R 6:2:5 11:1:A 14:2:A"
s = Song("Polite", 76, {
    "ld": track("The Hook", 54, mix=1), "rf": track("Felt Piano Riff", 0, pan=-.2, mix=-2), "sx": track("Saxophone", 66, pan=.25, mix=-4), "br": track("Low Brass", 57, pan=.15, mix=-5), "sy": track("Siren", 81, pan=.4, mix=-13),
    "st": track("Low Strings", 48, mix=-8), "ch": track("Choir", 52, mix=-9), "bs": track("808", 39, mix=2), "b2": track("Rubber Bass", 38, mix=1), "dr": kit("Roots Kit", -9, gm=25)}, swing=.1, seed=114, by="In the spirit of Kendrick Lamar")
s.sec("Intro", R4.split("|")[0] + "|" + R4.split("|")[3], lead=("rf", " | ".join(RF.split("|")[i] for i in (0, 3)), 0, 74, False), vel=.8)
s.sec("Verse 1", R4, 2, drums=A0, fill=STOP, lead=rf(2, 80, 0, "ab"), bass=("bs", "0:15:. ".replace(".", "R")), vel=.88, words="""Sorry to the man who stepped on my shoe
Sorry to the rain like I caused that too
Held every door from the bridge to the bay
Nobody walked in, I stood there all day
Mama said manners would carry me far
They carried me home in the back of a car
Cop asked my name and I said, excuse me
He wrote that down like the word was a bruise, see""")
s.sec("Verse 1, heavier", RM, 2, drums=A, fill=STOP, lead=[rf(2, 80, 0, "da"), ("sx", SX, 0, 78, True)], bass=("bs", BA), hold=[("st", 2, 41, 56, 58)], vel=.95, words="""Thank you for nothing, I said it, I meant it
Landlord took half and I asked how he spent it
Nicely. So nicely. He raised it again
I signed with his pen and I gave back the pen
Smile like a lock on a house with no floor
Everyone's knocking and there is no door
I'm good, I'm all right, I'm okay, I'm fine
Four different lies and I said them in line""")
HOOK = "Sorry. That is my name\nSorry. Wore it like a chain\nSorry. Say it to me plain\nSorry never sounds the same"
s.sec("Hook 1", H8, drums=AH, fill=STOP, lead=[rf(2, 88, 12, "ae"), ("ld", HK)], harm=("ch", 70), bass=("bs", BA), hold=[("br", 2, 41, 56, 84)], vel=1.04, crash=True, words=HOOK)
s.sec("Verse 2, the argument", R4, 2, drums={**A, "H": "x...x...x...x..."}, fill=STOP, lead=rf(2, 72, 0, "cb"), bass=("bs", BA2), vel=.94, words="""Speak up. I'm speaking. Man, no one can hear
I said it, I said it for twenty-nine years
You're soft. I'm polite. That's the same, but with shoes
I know what I'm holding. Then what can you lose?
You sorry for breathing? A little. You see?
You'd hand them the rope and say, this one's on me
You bow to the bank and you bow to the bus
And who's gonna bow when they're burying us?""")
s.sec("Verse 2, no snare", RM, 2, drums={"K": A["K"], "B": "..x...x...x..x.."}, fill={"K": "x..............."}, lead=[("sy", " | ".join([SR] * 2), -12, 60, False), ("sx", SX2, 0, 80, True)], bass=("bs", BA2), hold=[("st", 3, 41, 60, 66), ("ch", 3, 53, 68, 50)], vel=.98, words="""I practised it, practised it, mouth in the mirror
The sorry got smaller, the mirror got clearer
There's somebody in there, he's grinding his teeth
There's manners on top and there's weather beneath
Don't wake him. I won't. But he's already up
He's washing his hands and he's rinsing the cup
He's folding the towel, he's putting it back
He's thanking the kitchen. He's dressing in black""")
s.sec("Half hook", H8.rsplit(" | ", 4)[0], drums={"K": A["K"]}, fill={"K": "x..............."}, lead=[("ld", " | ".join(HK.split("|")[:4]))], bass=("bs", BA), vel=.92, words="Sorry. That is my name\nSorry. Wore it like a chain")
s.sec("Alone", "F5", lead=("rf", "F3:.667 Gb3:.667 F3:.667 C3:.667 F3:.667 Gb3:.665", 0, 78, False), vel=.8, words="(spoken) Excuse me")
s.tempo.append((s.t, 114)); s.swing = 0
s.sec("The switch", R4, drums=B, bass=("b2", BB), lead=rf(1, 90, 12), vel=1.0, crash=True)
s.sec("Verse 3", R4, 2, drums=B, bass=("b2", BB), lead=rf(2, 84, 0, "bd"), vel=1.0, words="""Now I'm sorry you took all my quiet for weak
Sorry you slept through the sound of my feet
Sorry I counted, I kept the receipts
Every excuse me is stacked by the street
Sorry, your honour, your highness, your grace
Sorry I'm standing in front of your place
Pardon my shadow, it's long on the lawn
Pardon the light, I was here before dawn""")
s.sec("Verse 3, louder", R4, 2, drums=B2, fill=BF, bass=("b2", BB2), lead=[rf(2, 90, 12, "ce"), ("sy", " | ".join([SR] * 2), 0, 62, False)], hold=[("br", 2, 41, 56, 88)], vel=1.06, crash=True, words="""I said it so soft that you leaned in to hear
Now lean a bit closer, I'm right by your ear
I ate every word and I never got full
You pushed and you pushed and you taught me to pull
I'm courteous, courteous, wiping my feet
Courteous, taking the head of the seat
Courteous, asking you, are you all right?
Courteous, courteous, turning the light""")
s.sec("Verse 3, falling", RM, 2, drums={"K": "x..............." "................", "s": "..x...x...x...x."}, fill=BF, bass=("bs", "0:15:R"), lead=[rf(2, 66, 0, "ec"), ("sx", SX3, 0, 84, True)], hold=[("ch", 3, 53, 68, 62)], vel=.9, words="""And I am still sorry, and that is the joke
I'd carry you out of a room full of smoke
I'd hand you my coat and I'd say, are you warm?
I learned to be gentle by standing in storms
But gentle's a hand and a hand can be closed
And you never asked me, and nobody knows
I held the door open. You never came through
So this is me letting it go on you""")
s.sec("Hook 2", H8, drums=B2, fill=BF, bass=("b2", BB2), lead=[rf(2, 92, 12, "db"), ("ld", HK2)], harm=("ch", 84), hold=[("br", 3, 41, 60, 92), ("st", 3, 60, 77, 74)], vel=1.1, crash=True, words=HOOK)
s.sec("Outro", RM, lead=[("rf", RIFF["e"], 0, 66, False), ("sx", "r:4 | r:2 C5:1 Ab4:1 | r:4 | F4:1 Gb4:3", 0, 70, True)], bass=("bs", "0:15:R"), vel=.72, words="(spoken) No, please. After you")
s.end("F5", ("rf",), 5)
s.own_drums = True
s.tag = "low, chanting, menacing, calm"
