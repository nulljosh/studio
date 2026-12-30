"""Small orchestra: turns chords in Roman numerals and written tunes into parts."""
import itertools, json, math, random, re, struct

#        program, label, low, high, pan, gain
BAND = {
 "fl": (73, "Flute", 60, 98, -.15, .80), "ob": (68, "Oboe", 58, 91, .10, .62),
 "cl": (71, "Clarinet", 50, 91, -.10, .75), "bn": (70, "Bassoon", 34, 74, .15, .70),
 "hn": (60, "French Horns", 41, 77, -.35, .80), "tp": (56, "Trumpets", 54, 86, .30, .55),
 "tb": (57, "Trombones", 34, 72, .40, .60), "tm": (47, "Timpani", 38, 57, .05, .95),
 "hp": (46, "Harp", 28, 100, -.50, .80), "pc": (0, "Cymbals", 0, 127, .20, .55),
 "v1": (48, "Violins I", 55, 100, -.45, .95), "v2": (48, "Violins II", 55, 93, -.20, .75),
 "va": (48, "Violas", 48, 84, .20, .78), "vc": (48, "Cellos", 36, 77, .40, .90),
 "cb": (43, "Double Basses", 28, 60, .50, .85), "pz": (45, "Pizzicato Strings", 36, 91, .0, .90),
}
CH = {n: i for i, n in enumerate(["fl","ob","cl","bn","hn","tp","tb","tm","hp","pc","v1","v2","va","vc","cb","pz"])}
PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
MAJ, MIN = [0,2,4,5,7,9,11], [0,2,3,5,7,8,10]
DEG = dict(i=0, ii=1, iii=2, iv=3, v=4, vi=5, vii=6)


def pitch(s):
    m = re.fullmatch(r"([A-G])([#b]*)(-?\d)", s)
    return 12 * (int(m[3]) + 1) + PC[m[1]] + m[2].count("#") - m[2].count("b")


def keyof(k):
    return (PC[k[0].upper()] + k.count("#") - k[1:].count("b")) % 12, k[0].islower()


def roman(name, key):
    """-> (pitch classes root first, bass pitch class)"""
    tonic, minor = key
    if "/" in name:
        name, rel = name.split("/")
        pcs, _ = roman(rel, key)
        return roman(name, (pcs[0], rel.strip("b#").islower()))
    if name == "V(64)":
        p = [(tonic + x) % 12 for x in (0, 3 if minor else 4, 7)]
        return p, p[2]
    if name.startswith("Ger"):
        p = [(tonic + x) % 12 for x in (8, 0, 3, 6)]
        return p, p[0]
    acc, n, form, fig = re.fullmatch(r"([b#]*)([ivIV]+)([o%+M]?)(\d*)", name).groups()
    up = n.isupper()
    root = tonic + (MIN if minor else MAJ)[DEG[n.lower()]] + acc.count("#") - acc.count("b")
    third, fifth = (4 if up else 3), {"o": 6, "%": 6, "+": 8}.get(form, 7)
    ch = [0, third, fifth]
    if fig in ("7", "65", "43", "2"):
        ch.append({"o": 9, "M": 11}.get(form, 10))
    p = [(root + x) % 12 for x in ch]
    return p, p[{"": 0, "6": 1, "64": 2, "7": 0, "65": 1, "43": 2, "2": 3}[fig]]


def notes(text):
    """'D5:1.5 E5:.5 r:2' -> [(start, dur, pitch or None, staccato)]"""
    t, out = 0.0, []
    for tok in text.replace("|", " ").split():
        n, d = tok.split(":")
        st = d.endswith("'")
        d = float(d.rstrip("'"))
        out.append((t, d, None if n == "r" else pitch(n), st))
        t += d
    return out


def pattern(name, d):
    """(offset, length, accent) hits filling d beats"""
    if name == "sus": return [(0, d, 0)]
    if name == "8": return [(i / 2, .42, 0 if i % 2 == 0 else -8) for i in range(int(d * 2))]
    if name == "16": return [(i / 4, .24, 0 if i % 4 == 0 else -10) for i in range(int(d * 4))]
    if name == "q": return [(i, .8, 0) for i in range(int(d))]
    if name == "off": return [(i + .5, .4, 0) for i in range(int(d))]
    if name == "after": return [(i, .6, -4) for i in range(1, int(d))] or [(0, .6, -4)]
    if name == "sync":
        return ([(0, .5, 0)] + [(i + .5, .95, 4) for i in range(int(d) - 1)] + [(d - .5, .5, -4)]) if d >= 2 else [(0, d, 0)]
    if name == "hem0": return [(0, .8, 4), (2, .8, 4)]
    if name == "hem1": return [(1, .8, 4)]
    if name == "hit": return [(0, .5, 8)]
    if name == "dot": return [(i, x, a) for k in range(int(d // 2)) for i, x, a in ((2*k, 1.3, 4), (2*k + 1.5, .4, 0))] or [(0, d, 4)]
    raise ValueError(name)


class Movement:
    def __init__(s, title, key, meter, bpm, seed=1):
        s.title, s.key, s.m, s.bar = title, key, meter, 0
        s.tempo, s.ev, s.chords, s.leads, s.pads, s.secs, s.lines = [(0, bpm)], [], [], [], [], [], []
        s.rng, s.prev, s.soft = random.Random(seed), {}, 98  # soft: where loud notes start to be held back

    def at(s, bar): return bar * s.m

    def note(s, inst, t, d, p, v):
        lo, hi = BAND[inst][2:4]
        if inst not in ("pc", "tm"):
            while p < lo: p += 12
            while p > hi: p -= 12
        if v > s.soft: v = s.soft + (v - s.soft) * .4
        s.ev.append((inst, t, d, p, max(12, min(124, round(v)))))

    def rit(s, b0, b1, x0, x1, back=None):
        n = max(2, int((b1 - b0) * s.m))
        for i in range(n):
            s.tempo.append((s.at(b0) + i * (b1 - b0) * s.m / n, x0 + (x1 - x0) * i / (n - 1)))
        if back: s.tempo.append((s.at(b1), back))

    def line(s, inst, bar, text, shift=0, v=(80, 80), lead=False, beat=0):
        t0, ns = s.at(bar) + beat, notes(text)
        total = ns[-1][0] + ns[-1][1]
        for t, d, p, st in ns:
            if p is None: continue
            arch = 7 * math.sin(math.pi * ((t % (4 * s.m)) / (4 * s.m)))
            acc = 5 if (t0 + t) % s.m == 0 else 0
            vel = v[0] + (v[1] - v[0]) * t / total + arch + acc
            s.note(inst, t0 + t, d * (.5 if st else .98), p + shift, vel)
        rec = [(t0 + t, d, p + shift) for t, d, p, _ in ns if p is not None]
        s.lines.append((inst, rec))
        if lead: s.leads.append(rec)

    def voice(s, tag, pcs, bass, n, lo, hi):
        prev = s.prev.get(tag)
        pool = [p for p in range(lo, hi + 1) if p % 12 in pcs]
        need = set() if n == 1 else set(pcs[1:2] + pcs[3:4]) if n < len(pcs) else set(pcs)
        lt_dbl = pcs[1] if len(pcs) == 4 else None
        best = None
        for c in itertools.combinations(pool, n):
            have = [p % 12 for p in c]
            if len(set(have) & need) < min(len(need), n) or any(b - a > 12 for a, b in zip(c, c[1:])): continue
            cost = .15 * abs(sum(c) / n - (lo + hi) / 2) + 4 * (lt_dbl is not None and have.count(lt_dbl) > 1)
            cost += 2 * sum(b - a < 3 for a, b in zip(c, c[1:]))
            if prev and len(prev[0]) == n:
                old, ob = prev
                cost += sum(abs(a - b) for a, b in zip(old, c))
                a_, b_ = (ob,) + old, (bass,) + c
                for i in range(n + 1):
                    for j in range(i + 1, n + 1):
                        x, y = (a_[j] - a_[i]) % 12, (b_[j] - b_[i]) % 12
                        if x == y and x in (0, 7) and a_[i] % 12 != b_[i] % 12: cost += 120
            if best is None or cost < best[0]: best = (cost, c)
        if best is None: raise ValueError((tag, pcs, n, lo, hi))
        s.prev[tag] = (best[1], bass)
        return best[1]

    def sec(s, chords, mel=None, lead=(), pads=(), bass=None, bassin=("vc", "cb"), timp=None,
            crash=(), dyn=(70, 70), shift=0, key=None, pedal=None, harp=False, name=None):
        """One passage. chords: 'd:i | V65 | i V7'; pads: [('va v2', voices, pattern, lo, hi, offset)]"""
        b0, bars = s.bar, [b.split() for b in chords.split("|")]
        n, k = len(bars), keyof(key or s.key)
        v = lambda t: dyn[0] + (dyn[1] - dyn[0]) * (t - s.at(b0)) / (n * s.m)
        s.secs.append((b0, n, name or "", dyn, tuple(sorted({x for x, _ in lead} | {i for p in pads for i in p[0].split()} | ({"brass"} if timp else set())))))
        for i, bar in enumerate(bars):
            t = s.at(b0 + i)
            split = {1: [s.m], 2: [2, s.m - 2]}.get(len(bar)) or [s.m / len(bar)] * len(bar)
            for name_, d in zip(bar, split):
                if ":" in name_:
                    kk, name_ = name_.split(":"); k = keyof(kk)
                pcs, bp = roman(name_, k)
                if pedal is not None: bp_play = pedal % 12
                else: bp_play = bp
                s.chords.append((t, d, k, name_, pcs, bp_play))
                low = 36 + (bp_play - 0) % 12
                if low > 45: low -= 12
                low += 12 if low < 36 else 0
                for ins, vn, pat, lo, hi, off in pads:
                    c = s.voice(ins, pcs, low, vn, lo, hi)
                    s.pads.append((t, ins, c, low))
                    names = ins.split()
                    for o, l, a in pattern(pat + str(i % 2) if pat == "hem" else pat, d):
                        for j, p in enumerate(c):
                            s.note(names[min(len(names) - 1, j * len(names) // vn)], t + o, l, p, v(t + o) - 12 + off + a)
                if bass:
                    for o, l, a in ([(0, d, 0)] if bass == "sus" else pattern("q", d) if bass == "q" else
                                    [(x, .9, 0) for x in range(0, int(d), 2)] if bass == "h" else pattern(bass + str(i % 2) if bass == "hem" else bass, d)):
                        for bi in bassin:
                            p = low - 12 if bi == "cb" else low
                            if bi in ("bn", "pz", "vc") and p < BAND[bi][2]: p += 12
                            s.note(bi, t + o, l * .97, p, v(t + o) - 3 + a)
                if harp:
                    tones = [p for p in range(low, low + 40) if p % 12 in pcs][:int(d * 2)]
                    for j in range(int(d * 2)):
                        up = tones + tones[-2:0:-1]
                        s.note("hp", t + j / 2, 1.2, up[j % len(up)], v(t) - 14)
                if timp and any(x % 12 in pcs for x in (45, 50)):
                    q = 50 if bp_play == 2 or 9 not in pcs else 45
                    if timp == "roll":
                        for j in range(int(d * 8)): s.note("tm", t + j / 8, .12, q, v(t + j / 8) - 16 - 3 * (j % 2))
                    elif timp == "hit": s.note("tm", t, .8, q, v(t) + 2)
                    else:
                        for o, l, a in pattern(timp, d): s.note("tm", t + o, l, q, v(t + o) - 6 + a)
                t += d
        for i in crash: s.note("pc", s.at(b0 + i), 3, 49, dyn[1] - 4)
        if mel:
            for j, (ins, sh) in enumerate(lead):
                s.line(ins, b0, mel, shift + sh, (dyn[0] + 6, dyn[1] + 6), lead=(j == 0))
        s.bar += n
        return b0


def seconds(mv):
    tm = sorted(mv.tempo)
    def f(b):
        t = 0.0
        for (b0, x), nxt in zip(tm, tm[1:] + [(1e9, 0)]):
            if b <= b0: break
            t += (min(b, nxt[0]) - b0) * 60 / x
        return t
    return f


def swells(mv):
    """Expression (CC11): long notes grow and fade like a bow or a breath."""
    out = {}
    for ins in ("fl", "ob", "cl", "bn", "hn", "tp", "tb", "v1", "v2", "va", "vc", "cb"):
        best = {}
        for x, t, d, p, v in mv.ev:
            if x == ins and d >= 1.4:
                for k in range(round(t * 4), round((t + d) * 4)):
                    if k not in best or d > best[k][1]: best[k] = (t, d)
        cc, last = [], 108
        for k in range(mv.bar * mv.m * 4):
            val = 108
            if k in best:
                t, d = best[k]; val = round(92 + 32 * math.sin(math.pi * min(1, (k / 4 - t) / d) ** .8))
            if val != last: cc.append((k / 4, val)); last = val
        out[ins] = [(0, 108)] + cc
    return out


LOGIC = "/Library/Application Support/Logic/Sampler Instruments/09 Orchestral/"
_ST = "09 Strings/String Ensemble"
#        recorded sound, lift in dB so every section starts level (from soundcheck.py)
REAL = {"fl": ("01 Woodwinds/Flute Solo Legato", 0), "ob": ("01 Woodwinds/Oboe Solo Legato", 0), "cl": ("01 Woodwinds/Clarinet Solo Legato", 3), "bn": ("01 Woodwinds/Bassoon Solo Legato", 0),
        "hn": ("02 Brass/French Horns Legato", 1), "tp": ("02 Brass/Trumpets Legato", 0), "tb": ("02 Brass/Trombones Legato", 4), "hp": ("06 Harp/Harp", 0),
        "v1": (_ST, 10), "v2": (_ST, 9), "va": (_ST, 9), "vc": (_ST, 7), "cb": (_ST, 5)}
BITE = {"v1": .34, "v2": .28, "va": .28, "vc": .32, "cb": .36}  # a little of the plain bank under the strings, for quick attacks


def write_midi(path, mvs, gap=2.5, garageband=False):
    """garageband=True swaps what its orchestra lacks: timpani -> bass drum, pizzicato -> harp."""
    TPQ, tempos, meters, tr, off = 480, [], [], {k: [] for k in BAND}, 0.0
    cc, rng = {k: [] for k in BAND}, random.Random(3)
    for mv in mvs:
        meters.append((off, mv.m))
        tempos += [(off + b, x) for b, x in sorted(mv.tempo)]
        for ins, t, d, p, v in mv.ev:
            tr[ins].append((off + t, d, p, v))
        for ins, c in swells(mv).items(): cc[ins] += [(off + t, v) for t, v in c]
        end = mv.bar * mv.m
        off += end + round(gap * mv.tempo[-1][1] / 60 / mv.m + .49) * mv.m
    def vl(n):
        out = [n & 127]; n >>= 7
        while n: out.insert(0, n & 127 | 128); n >>= 7
        return bytes(out)
    def chunk(evs, name):
        data, last = b"\0\xff\x03" + vl(len(name)) + name.encode(), 0
        for t, _, b in sorted(evs, key=lambda e: (e[0], e[1])):
            data += vl(t - last) + b; last = t
        data += b"\0\xff\x2f\0"
        return b"MTrk" + struct.pack(">I", len(data)) + data
    head = [(round(b * TPQ), 0, b"\xff\x51\x03" + struct.pack(">I", round(6e7 / x))[1:]) for b, x in tempos]
    head += [(round(b * TPQ), 0, bytes([255, 88, 4, m, 2, 24, 8])) for b, m in meters]
    chunks = [chunk(head, "Can You?")]
    for ins, ns in tr.items():
        if not ns: continue
        c = CH[ins]; pr, lab, _, _, pan, g = BAND[ins]
        if garageband:
            if ins == "tm": lab, ns = "Bass Drum (timpani part)", [(t, d, 36, v) for t, d, p, v in ns]
            if ins == "pc": c, pr = CH["tm"], 47
            if ins == "pz": lab, pr = "Harp (pizzicato part)", 46
        ev = [(0, 0, bytes([0xC0 | c, pr])), (0, 0, bytes([0xB0 | c, 10, round(64 + 60 * pan)])), (0, 0, bytes([0xB0 | c, 7, round(100 * g)]))]
        ev += [(round(t * TPQ), 0, bytes([0xB0 | c, 11, v])) for t, v in cc[ins]]
        busy = {}
        for t, d, p, v in sorted(ns):
            a, z = max(0, round(t * TPQ + rng.gauss(0, 5))), round((t + d) * TPQ)
            if p in busy and busy[p][0] > a: busy[p][1][0] = a  # re-strike ends the old note
            cell = [max(z, a + 10)]; busy[p] = (cell[0], cell)
            ev.append((a, 2, bytes([0x90 | c, p, v]))); ev.append([cell, 1, bytes([0x80 | c, p, 0])])
        ev = [(e[0][0] if isinstance(e[0], list) else e[0], e[1], e[2]) for e in ev]
        chunks.append(chunk(ev, lab))
    with open(path, "wb") as f:
        f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), TPQ) + b"".join(chunks))


def write_events(path, mv, seed=7):
    """Seconds, with small human timing, for render.swift"""
    f, rng, out = seconds(mv), random.Random(seed), []
    for ins, t, d, p, v in mv.ev:
        a = max(0, f(t) + rng.gauss(0, .006) + .3)
        out.append([ins, round(a, 4), round(max(.06, f(t + d) - f(t)), 4), p, max(10, min(127, v + rng.randint(-3, 3)))])
    out += [["+" + n[0]] + n[1:] for n in out if n[0] in BITE]
    band = {k: [v[0], v[4], v[5]] for k, v in BAND.items()} | {"+" + k: [BAND[k][0], BAND[k][4], g] for k, g in BITE.items()}
    json.dump({"samples": {k: LOGIC + v[0] + ".exs" for k, v in REAL.items()}, "lift": {k: v[1] for k, v in REAL.items()}, "length": f(mv.bar * mv.m) + 4.5, "band": band, "cc": [[i, round(f(t) + .3, 3), v] for j, c in swells(mv).items() for i in ([j, "+" + j] if j in BITE else [j]) for t, v in c], "notes": out}, open(path, "w"))
