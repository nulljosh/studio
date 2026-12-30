"""Makes the band play like people: each player drifts a little against the click, phrases swell and fall, no two bars are struck alike,
the drummer answers himself, and the tempo breathes. Run after check(), before thicken()."""
import json, os, random, re
from collections import defaultdict
FEEL = {"dr": 0, "bs": .006, "up": .010, "ld": .014, "sx": .016}  # seconds behind the click, by player
# How real drummers sit against the click and how hard they hit each step, measured from 390 takes (feel/learn_drums.py; Groove MIDI Dataset, Google, CC BY 4.0)
REAL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "feel/drums.json")))
STYLE = {"Bieber": "pop", "Clairo": "soul", "Drake": "hiphop", "Kanye": "hiphop", "Kendrick": "hiphop", "Mac Miller": "hiphop", "Marley": "soul", "Marvin": "soul", "Mayer": "soul", "Miles": "jazz", "Joni": "jazz", "Otis": "soul",
         "Prince": "funk", "Stevie": "funk", "Michael": "funk", "Sugar": "pop", "Timberlake": "hiphop", "Toliver": "hiphop", "Travis": "hiphop", "Armstrong": "jazz", "Sinatra": "jazz"}
LIMB = {36: "K", 38: "S", 37: "S", 39: "S", 42: "H", 44: "H", 70: "H", 46: "O", 51: "R", 53: "R", 54: "H"}
def drummer(style, own):
    """for one hit: how far off the click in milliseconds, and how hard, compared with what is written"""
    tab = REAL[style]; odd = [x[0] for p, x in enumerate(tab["H"]) if x and p % 2]; swing = sum(odd) / max(1, len(odd))  # the score has its own swing
    def hit(p, pos, v):
        k = LIMB.get(p); x = tab[k][pos] if k else None
        if not x or x[4] < 30: return own.gauss(0, 4.5), own.gauss(1, .07)
        ms = 0 if style == "jazz" or k == "S" and pos in (4, 12) else max(-14, min(14, x[0] - swing * (pos % 2))) * .7
        beat = [tab[k][q][2] for q in (0, 4, 8, 12) if tab[k][q]]; loose = min(.2, .6 * x[3] / max(.3, x[2]))
        if k in "HRO": force = (x[2] / (sum(beat) / len(beat))) ** .8 / (.82 if pos % 4 and k != "O" and p != 54 else 1)  # hats lean on two and four and brush the steps between
        elif v < 50: force, loose = 1, .2
        else: force = (x[2] / max(beat)) ** .5
        return ms + own.gauss(0, 4.5), force * own.gauss(1, loose)
    return hit
def human(s, seed=11):
    r = random.Random(seed); m = s.m; end = s.t; sec = lambda ms: ms * s.bpm / 60  # seconds -> beats
    where = lambda t: next((x for x in reversed(s.secs) if x[0] <= t + 1e-6), s.secs[0]); out = []; by = defaultdict(list)
    for e in s.ev: by[e[0]].append(e)
    mood = {b: r.gauss(1, .035) for b in range(int(end // m) + 3)}  # the whole band leans in or out together
    style = getattr(s, "feel", None) or next((v for w, v in STYLE.items() if w in getattr(s, "by", "")), "rock"); hit = drummer(style, random.Random(seed + 7)); lean, sway, wave = {}, 0.0, random.Random(seed + 9)
    for b in range(int((end + 8) * 4)): sway = .86 * sway + wave.gauss(0, 3.6); lean[b] = sway / 1000  # the drummer drifts early and late in long waves, about 7 ms, and the band goes along
    for k, ev in by.items():
        go = 1 if k == "dr" else .75 if k in ("bs", "up") else .5
        g = s.tracks[k]["gm"]; strings = 24 <= g < 32; feel = FEEL.get(k, .004 if strings else .008); loose = .0035 if k == "dr" else .006; own = random.Random(seed + sum(map(ord, k)))
        hits = defaultdict(list)
        for e in ev: hits[round(e[1] * 8) / 8].append(e)
        drift, seen = 0.0, {}
        for q in sorted(hits):
            drift = .86 * drift + own.gauss(0, loose * .5); t0, n, name, _ = where(q); bar = int((q - t0) // m); pos = (q - t0) % m; tail = bar % 4 + pos / m
            push0 = go * lean.get(round(q * 4), 0)
            arc = .95 + .10 * (1 - abs(tail / 4 - .62) / .62)  # four bars: grow, peak late, let go
            v = arc * mood[int(q // m)] * own.gauss(1, .03 if k == "dr" else .045); push = push0 + feel + drift + (-.006 if bar == n - 1 and pos >= m / 2 else 0)  # lean into the next section
            weak = strings and k not in ("ld", "so") and len(hits[q]) > 2 and abs(pos - round(pos)) > .1
            if weak and own.random() < .05: continue  # a strum that never lands
            if weak and own.random() < .09: v *= .6
            roll = own.uniform(.6, 1.7) if strings and len(hits[q]) > 2 else 1; first = min(e[1] for e in hits[q])
            for e in hits[q]:
                acc = own.gauss(0, 2.5)
                if k == "dr":
                    grid = pos * 4; near = abs(grid - round(grid)) < .3; ms, force = hit(e[3], round(grid) % 16, e[4]) if m == 4 and near else (own.gauss(0, 3), 1)
                    out.append((k, max(0, e[1] + sec(push + ms / 1000)), max(.04, e[2]), e[3], int(max(6, min(124, e[4] * v * force + acc))))); continue
                out.append((k, max(0, first + (e[1] - first) * roll + sec(push)), max(.04, e[2] * own.uniform(.93, 1.0)), e[3], int(max(8, min(124, e[4] * v + acc)))))
    # the drummer: ghost notes he did not plan, an open hat now and then, a small answer every eighth bar
    d = [e for e in out if e[0] == "dr"]; bars = defaultdict(list); [bars[int(e[1] // m)].append(e) for e in d]; drop, new = set(), []
    for b, es in sorted(bars.items()):
        kinds = {e[3] for e in es}; t0, n, name, vel = where(b * m); last = int(t0 // m) + n - 1 == b
        if 38 in kinds and 42 in kinds and m == 4:
            busy = {round(e[1] * 4) for e in es if e[3] == 38}
            for q in r.sample([3, 5, 7, 9, 11, 15], 2):
                if r.random() < .3 and not {b * 16 + q} & busy: new.append(("dr", b * m + q / 4 + sec(r.gauss(.004, .004)), .1, 38, int(r.uniform(18, 30) * vel)))
            if r.random() < .16:
                e = next((e for e in es if e[3] == 42 and abs(e[1] % m - 3.5) < .1), None)
                if e: drop.add(e); new.append(("dr", e[1], .4, 46, int(e[4] * .85)))
            if b % 8 == 7 or last:
                have = [e for e in es if e[1] % m >= 3 - .05 and e[3] in (38, 50, 47, 43)]
                if len(have) < 3:
                    for q, p, v in r.choice([[(3.5, 38, 60), (3.75, 38, 78)], [(3, 38, 70), (3.25, 38, 48), (3.5, 47, 80), (3.75, 43, 88)], [(3.25, 38, 44), (3.5, 38, 72), (3.75, 47, 84)]]): new.append(("dr", b * m + q + sec(r.gauss(.003, .004)), .2, p, int(v * vel)))
    out = [e for e in out if e not in drop] + new
    # the lead player reaches for some long notes from the step below
    strike = [e for e in out if e[0] == "ld" and e[2] >= 1.2]
    for e in strike:
        if r.random() < .22: out.append(("ld", max(0, e[1] - sec(.075)), sec(.07), e[3] - r.choice([1, 2]), int(e[4] * .7)))
    s.ev = sorted(out, key=lambda e: e[1])
    # tempo: choruses push, verses sit, the last bar before a change leans, the very end slows
    if len(s.tempo) == 1:
        tm = [(0, s.bpm)]; wander = 0
        for t0, n, name, vel in s.secs:
            base = 1.010 if re.search("Chorus|Hook|Drive|Solo", name) else .996
            for b in range(0, n, 2): wander = .7 * wander + r.gauss(0, .0022); tm.append((t0 + b * m, round(s.bpm * (base + wander), 3)))
        last = s.secs[-1]; close = last[0] + last[1] * m; tm += [(close - m, round(s.bpm * .975, 3)), (close - m / 2, round(s.bpm * .945, 3))]
        s.tempo = sorted(dict(tm).items())
