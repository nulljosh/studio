"""A rock band in code: chord names in, strummed guitars, bass, drums, keys and a lead line out.

song = Song("Title", bpm=84, kit="Roots Kit", swing=.12, tracks={...})
song.sec("verse", "D | F#m7 | Gmaj7 | Em7 A7", drums=GROOVE, bass="...", strum={"ac": "D..DU.."}, lead=("ld", "D5:1 ..."), words="...")
Grids have 16 steps to a 4/4 bar (12 to a 3/4 or 6/8 bar). '|' and spaces in grids are ignored.
"""
import json, math, os, random, re, struct, subprocess
from engine import notes, PC

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = "/Library/Application Support/Logic/Sampler Instruments/"
KITS = LIB + "03 Drums & Percussion/04 Drum Kit Designer/Drum Kit Designer/Stereo/"
OPEN = [40, 45, 50, 55, 59, 64]  # guitar strings
QUAL = {"": (0,4,7), "m": (0,3,7), "5": (0,7), "7": (0,4,7,10), "maj7": (0,4,7,11), "m7": (0,3,7,10), "sus2": (0,2,7), "sus4": (0,5,7), "7sus4": (0,5,7,10),
        "add9": (0,4,7,2), "madd9": (0,3,7,2), "9": (0,4,7,10,2), "maj9": (0,4,7,11,2), "m9": (0,3,7,10,2), "6": (0,4,7,9), "m6": (0,3,7,9), "69": (0,4,7,9,2), "dim": (0,3,6), "dim7": (0,3,6,9),
        "m7b5": (0,3,6,10), "aug": (0,4,8), "7#9": (0,4,7,10,3), "7b9": (0,4,7,10,1), "13": (0,4,7,10,9), "11": (0,5,7,10,2), "m11": (0,3,7,10,5), "mmaj7": (0,3,7,11), "maj7#11": (0,4,7,11,6)}
DRUM = {"K": 36, "S": 38, "G": 38, "X": 37, "H": 42, "O": 46, "P": 44, "R": 51, "B": 53, "C": 49, "D": 57, "T": 54, "L": 39, "1": 50, "2": 47, "3": 43, "s": 70}
VEL = {"x": 86, "X": 108, "o": 58, ".": 0, "-": 0, "g": 34}
#        sound file or None, GM number (for GarageBand), pan, gain dB, lift dB, reverb wet %, ffmpeg chain
AC = LIB + "08 Guitars/Acoustic Guitar.exs"
STRAT, WARM = LIB + "08 Guitars/Vintage Strat.exs", LIB + "08 Guitars/Warm Electric.exs"
CRUNCH = "highpass=f=90,volume=26dB,asoftclip=type=tanh:oversample=4,highpass=f=110,lowpass=f=4200:p=2,equalizer=f=2400:t=q:w=1:g=3,volume=-17dB"
EDGE = "highpass=f=90,volume=16dB,asoftclip=type=atan:oversample=4,lowpass=f=5200,equalizer=f=2600:t=q:w=1.2:g=2,volume=-11dB"
FUZZ = "highpass=f=80,volume=38dB,asoftclip=type=tanh:oversample=4,equalizer=f=700:t=q:w=1:g=-4,lowpass=f=3800:p=2,volume=-20dB"


def chord(name):
    m = re.fullmatch(r"([A-G][#b]?)([^/]*)(?:/([A-G][#b]?))?", name)
    pc = lambda s: (PC[s[0]] + s.count("#") - s.count("b")) % 12
    r = pc(m[1])
    pcs = [(r + x) % 12 for x in QUAL[m[2]]]
    return pcs, pc(m[3]) if m[3] else r


def shape(pcs, bass, lo=0):
    """A playable guitar chord: bass on the lowest string struck, four frets at most, most of the notes covered."""
    best = None
    for f in range(lo, 10):
        for b in range(0, 4):
            low = [x for x in ([0] if lo == 0 else []) + list(range(max(1, f), f + 4)) if (OPEN[b] + x) % 12 == bass]
            for lf in low[:2]:
                frets = [None] * 6; frets[b] = lf
                for s in range(b + 1, 6):
                    opt = [x for x in ([0] if f <= 2 and lo == 0 else []) + list(range(max(1, f), f + 4)) if (OPEN[s] + x) % 12 in pcs]
                    have = {(OPEN[i] + y) % 12 for i, y in enumerate(frets) if y is not None}
                    if opt: frets[s] = min(opt, key=lambda x: ((OPEN[s] + x) % 12 in have, x))
                got = {(OPEN[i] + y) % 12 for i, y in enumerate(frets) if y is not None}
                miss = sum(3 if i in (1, 3) else 1 for i, p in enumerate(pcs) if p not in got)
                fingers = len([y for y in frets if y]) - (3 if min([y for y in frets if y is not None], default=0) > 0 else 0)
                cost = miss * 6 + f * .8 + b * .7 + max(0, fingers - 4) * 3 + sum(y is None for y in frets[b:]) * 2
                if best is None or cost < best[0]: best = (cost, [None if y is None else OPEN[i] + y for i, y in enumerate(frets)])
    return [n for n in best[1] if n is not None]


class Song:
    def __init__(s, title, bpm, tracks, kit="SoCal Kit", kit_gm=0, swing=0.0, meter=4, unit=16, seed=1, by=""):
        s.title, s.bpm, s.tracks, s.kit, s.kit_gm, s.swing, s.m, s.unit = title, bpm, tracks, kit, kit_gm, swing, meter, unit
        s.fader = {}; s.t, s.ev, s.pb, s.rng, s.sheet, s.secs, s.prev, s.tempo, s.leads, s.chords, s.by = 0.0, [], [], random.Random(seed), [], [], {}, [(0, bpm)], [], [], by

    # --- helpers
    def add(s, ins, t, d, p, v): s.ev.append((ins, max(0, t), max(.04, d), int(p), max(8, min(124, round(v)))))
    def sw(s, t):
        """push the off-beat sixteenths (or eighths when unit == 8) late"""
        g = 4 / s.unit * 2; x = t % g
        return t - x + (x * (1 + s.swing) if x <= g / 2 else g / 2 * (1 + s.swing) + (x - g / 2) * (1 - s.swing))
    def near(s, tag, pcs, n, lo, hi):
        """closest chord voicing to the last one"""
        import itertools
        pool = [p for p in range(lo, hi + 1) if p % 12 in pcs]; prev = s.prev.get(tag); best = None
        for c in itertools.combinations(pool, n):
            if len({p % 12 for p in c}) < min(n, len(pcs)) or c[-1] - c[0] > 16 or any(b - a < 2 and i == 0 for i, (a, b) in enumerate(zip(c, c[1:]))): continue
            keep = {1, 3} if len(pcs) > 3 and n < len(pcs) else set()
            miss = sum(pcs[k] not in [p % 12 for p in c] for k in keep)
            cost = miss * 9 + (sum(abs(a - b) for a, b in zip(prev, c)) if prev and len(prev) == n else 0) + .3 * abs(sum(c) / n - (lo + hi) / 2)
            if best is None or cost < best[0]: best = (cost, c)
        s.prev[tag] = best[1]; return best[1]

    def sec(s, name, chords, times=1, drums=None, fill=None, bass=None, strum=(), pick=(), comp=(), hold=(), lead=(), words="", vel=1.0, crash=False, stop=False, capo_lo=0, harm=()):
        bars = [b.split() for b in chords.split("|")] * times
        t0, n, st = s.t, len(bars), 4 / 16
        steps = round(s.m / st); s.secs.append((t0, n, name, vel))
        seq = []
        for i, bar in enumerate(bars):
            d = s.m / len(bar)
            for j, c in enumerate(bar): seq.append((t0 + i * s.m + j * d, d, c, *chord(c)))
        s.chords += seq
        def at(t): return next((x for x in seq if x[0] <= t + 1e-6 < x[0] + x[1]), seq[-1])
        def grid(g): g = re.sub(r"[ |]", "", g); return g
        J = lambda x: s.rng.gauss(0, x)
        if drums:
            for i in range(n):
                src = fill if fill and i == n - 1 else drums
                for k, g in src.items():
                    g = grid(g); g = g[(i * steps) % len(g):][:steps] if len(g) > steps else g
                    for q, ch in enumerate(g):
                        if ch in "rtq":
                            m = {"r": 2, "t": 3, "q": 4}[ch]
                            for h in range(m): s.add("dr", t0 + i * s.m + (q + h / m) * st, .06, DRUM[k], (62 + 26 * h / m) * vel + J(2))
                            continue
                        v = VEL.get(ch, 0)
                        if v:
                            if k == "G": v = 30
                            if k in "HRs" and q % 4: v *= .82
                            late = .012 * s.bpm / 60 if k in "SX" else 0
                            s.add("dr", s.sw(t0 + i * s.m + q * st) + late + J(.004), .2, DRUM[k], v * vel + J(4))
            if crash: s.add("dr", t0, 2, DRUM["C"], 96 * vel)
        if bass:
            ins, pat = bass if isinstance(bass, tuple) else ("bs", bass)
            for i in range(n):
                pats = pat.split("||"); 
                for tok in pats[i % len(pats)].split():
                    q, l, deg = tok.split(":"); q, l = float(q), float(l)
                    t = t0 + i * s.m + q * st; _, _, _, pcs, bp = at(t); r = 28 + (bp - 28) % 12
                    if r > 38: r -= 12 if r - 12 >= 28 else 0
                    nx = at(min(t0 + n * s.m - .01, (i + 1) * s.m + t0))[4]; nr = 28 + (nx - 28) % 12
                    p = {"R": r, "O": r + 12, "5": r + (7 if (bp + 7) % 12 in pcs or len(pcs) < 3 else 7), "3": r + ((pcs[1] - bp) % 12 or 12), "6": r + 9, "7": r + ((pcs[3] - bp) % 12 if len(pcs) > 3 else 10), "4": r + 5, "2": r + 2,
                         "A": nr - 1 if nr > 28 else nr + 11, "a": nr + 2, "L": r - 5 if r - 5 >= 28 else r + 7}[deg.rstrip("!~")]
                    if "~" in deg:
                        for h in range(9): s.pb.append((ins, s.sw(t) + h * .03, int(8192 - 8191 * (1 - h / 8))))
                    s.add(ins, s.sw(t) + J(.005), l * st * .93, p, (90 if q % 4 == 0 else 78) * vel + (12 if "!" in deg else 0) + J(4))
        for ins, g, *o in strum:
            g = grid(g); lo = o[0] if o else capo_lo
            for i in range(n):
                gg = g[(i * steps) % len(g):][:steps] if len(g) > steps else g
                for q, ch in enumerate(gg):
                    if ch in ".-": continue
                    t = t0 + i * s.m + q * st; x = at(t); sh = shape(x[3], x[4], lo)
                    nxt = next((k for k in range(q + 1, steps) if gg[k] not in "-"), steps); nxt = next((k for k in range(q + 1, steps) if gg[k] != "-" and gg[k] != "."), steps)
                    d = (nxt - q) * st
                    if ch in "Uu": sh = sh[-4:][::-1]
                    if ch == "m": sh, d = sh[:5], .07  # palm mute
                    if ch == "p": sh, d = sh[:3], .16
                    base = {"D": 92, "d": 70, "U": 78, "u": 58, "m": 52, "p": 84}[ch]
                    for k, p in enumerate(sh):
                        s.add(ins, s.sw(t) + k * .011 * s.bpm / 60 + J(.003), d * .97, p, base * vel - 2 * k + J(5))
        for ins, g, *o in pick:
            pats = [p.split() for p in g.split("||")]; lo = o[0] if o else capo_lo
            for i in range(n):
                toks = pats[i % len(pats)]; w = s.m / len(toks)
                for q, tok in enumerate(toks):
                    if tok == ".": continue
                    t = t0 + i * s.m + q * w; x = at(t); sh = shape(x[3], x[4], lo)
                    for one in tok.split("+"):
                        p = sh[0] if one == "R" else sh[min(len(sh) - 1, max(0, len(sh) - int(one)))]
                        s.add(ins, s.sw(t) + J(.006), max(w * 2.5, .6), p, (84 if one == "R" else 70) * vel + (6 if q == 0 else 0) + J(5))
        for ins, g, nv, lo, hi, *o in comp:
            g = grid(g)
            for i in range(n):
                gg = g[(i * steps) % len(g):][:steps] if len(g) > steps else g
                for q, ch in enumerate(gg):
                    if ch in ".-": continue
                    t = t0 + i * s.m + q * st; x = at(t)
                    nxt = next((k for k in range(q + 1, steps) if gg[k] != "-"), steps)
                    for p in s.near(ins, x[3], nv, lo, hi): s.add(ins, s.sw(t) + J(.006), (nxt - q) * st * .95, p, VEL[ch] * .9 * vel + J(5))
                    if o and q in (0, 8): s.add(ins, s.sw(t) + J(.005), 8 * st * .95, 36 + x[4] - (12 if x[4] > 7 else 0) + (0 if x[4] > 7 else 0), 74 * vel + J(4))
        for ins, nv, lo, hi, v in hold:
            last = None
            for t, d, c, pcs, bp in seq:
                for p in s.near(ins, pcs, nv, lo, hi): s.add(ins, t + J(.01), d * 1.0, p, v * vel)
        for item in (lead if isinstance(lead, list) else [lead] if lead else []): s.line(item[0], item[1], t0, *(item[2:]))
        if harm:  # a second voice: the next chord note below the tune
            for t, d, p in s.leads[-1]:
                c = at(t)[3]; q = next(x for x in range(p - 3, p - 13, -1) if x % 12 in c)
                s.add(harm[0], s.sw(t) + .01 + J(.006), d * .95, q, harm[1] * vel + J(3))
        s.sheet.append((name, chords if times == 1 else f"({chords}) x{times}", words))
        s.t += n * s.m
        return s

    def line(s, ins, text, t0=None, shift=0, v=92, real=True):
        """Lead line. '/D5:1' slides in from below; long notes get vibrato."""
        t0 = s.t if t0 is None else t0; slides = [k.startswith("/") for k in text.replace("|", " ").split()]
        for i, bar in enumerate(text.split("|")):
            d = sum(float(re.match(r"[\d.]+", k.split(":")[1])[0]) for k in bar.split())
            assert abs(d - s.m) < 1e-6, f"{s.title}: lead bar {i + 1} holds {d} beats: {bar.strip()}"
        bend = 24 <= s.tracks[ins]["gm"] < 48  # only strings slide and shake
        ns = notes(text.replace("/", "")); got = []
        for (t, d, p, st), sl in zip(ns, slides):
            if p is None: continue
            tt = s.sw(t0 + t) + s.rng.gauss(.008, .008)
            s.add(ins, tt, d * (.5 if st else .96), p + shift, v + (7 if t % 2 == 0 else 0) + s.rng.gauss(0, 4)); got.append((t0 + t, d, p + shift))
            if sl and bend:
                for k in range(9): s.pb.append((ins, tt - .01 + k * .02, int(8192 - 8191 * (1 - k / 8) ** 1.5)))
            if d >= 1.25 and bend:
                for k in range(int(d * .9 / .04)):
                    x = k * .04
                    if x > .45: s.pb.append((ins, tt + x, int(8192 + min(1, (x - .45) * 2) * 520 * math.sin(2 * math.pi * 5.4 * x * 60 / s.bpm))))
                s.pb.append((ins, tt + d * .96, 8192))
        if real: s.leads.append(got)

    def end(s, chord_name, ins=("ac",), beats=8):
        """let the last chord ring"""
        pcs, b = chord(chord_name)
        for i in ins:
            for k, p in enumerate(shape(pcs, b)): s.add(i, s.t + k * .03, beats, p, 84 - 2 * k)
        s.t += beats

    # --- output
    def sec_of(s, b):
        tm = sorted(s.tempo); t = 0.0
        for (b0, x), nx in zip(tm, tm[1:] + [(1e9, 0)]):
            if b <= b0: break
            t += (min(b, nx[0]) - b0) * 60 / x
        return t

    def midi(s, path):
        TPQ = 480
        def vl(n):
            o = [n & 127]; n >>= 7
            while n: o.insert(0, n & 127 | 128); n >>= 7
            return bytes(o)
        def chunk(evs, name):
            nm = name.encode(); data, last = b"\0\xff\x03" + vl(len(nm)) + nm, 0
            for t, _, b in sorted(evs, key=lambda e: (e[0], e[1])): data += vl(t - last) + b; last = t
            data += b"\0\xff\x2f\0"; return b"MTrk" + struct.pack(">I", len(data)) + data
        num, den = (s.m, 2) if s.m == int(s.m) else (int(s.m * 2), 3)
        out = [chunk([(round(b * TPQ), 0, b"\xff\x51\x03" + struct.pack(">I", round(6e7 / x))[1:]) for b, x in s.tempo] + [(0, 0, bytes([255, 88, 4, int(num), den, 24, 8]))], s.title)]
        ch = 0
        for k, tr in s.tracks.items():
            ns = [e for e in s.ev if e[0] == k]
            if not ns: continue
            c = 9 if k == "dr" else ch; ch += k != "dr"; ch += ch == 9
            ev = [(0, 0, bytes([0xC0 | c, tr["gm"]])), (0, 0, bytes([0xB0 | c, 7, s.fader.get(k, 90)])), (0, 0, bytes([0xB0 | c, 10, round(64 + 60 * tr["pan"])]))]; busy = {}
            if s.fader:  # verses sit back, choruses lift: 1.5 dB of fader for each dB of playing
                ev += [(round(x[0] * TPQ), 0, bytes([0xB0 | c, 7, max(1, min(127, round(s.fader[k] * min(1.08, x[3]) ** .75 * (.56 if k in ("ld", "bv") and w[2].strip() else 1))))])) for x, w in zip(s.secs, s.sheet)]  # the tune steps back 10 dB where a voice sings it
            early = .09 * s.bpm / 60 if 40 <= tr["gm"] < 54 or 55 <= tr["gm"] < 62 or 71 < tr["gm"] < 80 else 0  # slow speakers start early
            for _, t, d, p, v in sorted(ns, key=lambda e: e[1]):
                p += 12 * (tr["gm"] in (38, 39))  # GarageBand's synth basses sound an octave low
                a, z = round(max(0, t - early) * TPQ), round((t + d - early / 2) * TPQ)
                if p in busy and busy[p][0] > a: busy[p][0] = a
                cell = [max(z, a + 10)]; busy[p] = cell
                ev += [(a, 2, bytes([0x90 | c, p, max(1, min(127, v))])), (cell, 1, bytes([0x80 | c, p, 0]))]
            ev += [(max(0, round(t * TPQ)), 0, bytes([0xE0 | c, x & 127, x >> 7])) for i, t, x in s.pb if i == k]
            out.append(chunk([(e[0][0] if isinstance(e[0], list) else e[0], e[1], e[2]) for e in ev], tr["name"]))
        with open(path, "wb") as f: f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(out), TPQ) + b"".join(out))

    def solo(s, path):
        """Every track alone, one after another, each in the eight bars where it plays most. Returns [(track, start s, end s)]."""
        used = [k for k in s.tracks if any(e[0] == k for e in s.ev)]; L = 8 * s.m; keep = (s.ev, s.pb, s.tempo, s.secs); ev, pb, out = [], [], []
        for i, k in enumerate(used):
            a = max((x[0] for x in keep[3]), key=lambda a: sum(e[4] * min(e[3 - 1], 4) for e in keep[0] if e[0] == k and a <= e[1] < a + L)); at = i * (L + 4) - a
            ev += [(k, t + at, d, p, v) for q, t, d, p, v in keep[0] if q == k and a <= t < a + L]; pb += [(k, t + at, x) for q, t, x in keep[1] if q == k and a <= t < a + L]
        s.ev, s.pb, s.tempo, s.secs = ev, pb, keep[2][:1], []; s.midi(path)
        for i, k in enumerate(used): out.append((k, s.sec_of(i * (L + 4)), s.sec_of(i * (L + 4) + L)))
        s.ev, s.pb, s.tempo, s.secs = keep; return out

    def words(s, path):
        with open(path, "w") as f:
            f.write(f"{s.title}\n{s.by}\n{s.bpm} beats a minute\n")
            for n, c, w in s.sheet: f.write(f"\n[{n}]\n{c}\n" + ("\n" + "\n".join(x.strip() for x in w.strip().splitlines()) + "\n" if w.strip() else ""))

    def render(s, outdir, build):
        """each track to its own stem, through its own effects, then one mix"""
        os.makedirs(build, exist_ok=True); stems = []
        length = s.sec_of(s.t) + 4
        for k, tr in s.tracks.items():
            ns = [[k, round(s.sec_of(t) + .25, 4), round(max(.05, s.sec_of(t + d) - s.sec_of(t)), 4), p, v] for i, t, d, p, v in s.ev if i == k]
            if not ns: continue
            j = {"length": length, "band": {k: [tr["gm"], 0, 1]}, "samples": {k: tr["exs"]} if tr["exs"] else {}, "lift": {k: tr["lift"]}, "wet": tr["wet"], "room": tr.get("room", 1), "cc": [],
                 "pb": [[i, round(s.sec_of(max(0, t)) + .25, 4), x] for i, t, x in s.pb if i == k], "notes": ns}
            json.dump(j, open(f"{build}/{k}.json", "w"))
            r = subprocess.run([f"{HERE}/build/render", f"{build}/{k}.json", f"{build}/{k}-dry.wav"], capture_output=True, text=True)
            if r.returncode or "fallback" in r.stdout: print("  !", k, r.stdout.strip()[-200:], r.stderr.strip()[-200:])
            stems.append(k)
        for k in stems:
            tr = s.tracks[k]; pan = tr["pan"]; l, r_ = math.cos((pan + 1) * math.pi / 4) * 1.414, math.sin((pan + 1) * math.pi / 4) * 1.414
            fx = (tr["fx"] + "," if tr["fx"] else "")
            def level(f): 
                o = subprocess.run(["ffmpeg", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
                return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{build}/{k}-dry.wav", "-af", f"{fx}anull", "-c:a", "pcm_f32le", f"{build}/{k}-fx.wav"], check=True)
            gain = tr["mix"] - 22 - level(f"{build}/{k}-fx.wav")  # every stem starts at -22 LUFS, then mix moves it
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{build}/{k}-fx.wav", "-af", f"volume={gain:.2f}dB,pan=stereo|c0={l:.3f}*c0|c1={r_:.3f}*c1", "-c:a", "pcm_f32le", f"{build}/{k}.wav"], check=True)
        args = sum((["-i", f"{build}/{k}.wav"] for k in stems), [])
        mp3 = f"{outdir}/{s.title}.mp3"
        chain = f"amix=inputs={len(stems)}:normalize=0,highpass=f=28,acompressor=threshold=-16dB:ratio=2:attack=25:release=180:makeup=1.5,loudnorm=I=-14:TP=-1.2:LRA=11,afade=t=out:st={length - 3:.2f}:d=3"
        subprocess.run(["ffmpeg", "-y", "-v", "error", *args, "-filter_complex", chain, "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "256k", "-metadata", f"title={s.title}", mp3], check=True)
        for k in stems: os.remove(f"{build}/{k}-dry.wav"); os.remove(f"{build}/{k}-fx.wav")
        return mp3, length


def thicken(s):
    """Rhythm guitars are played twice, left and right, like on a record: same part, slightly different hands."""
    r = random.Random(7)
    for k in [k for k, t in s.tracks.items() if 25 <= t["gm"] <= 30 and k not in ("ld", "so", "nz", "dr") and not t["name"].startswith(("Lead", "Solo", "Answer", "Glam"))]:
        t = s.tracks[k]; p = max(.55, abs(t["pan"])) * (1 if t["pan"] >= 0 else -1); t["pan"] = p; t["mix"] -= 1.5
        s.tracks[k + "2"] = {**t, "name": t["name"] + " Double", "pan": -p, "gm": {25: 25, 26: 27, 27: 26, 29: 30, 30: 29}.get(t["gm"], t["gm"])}
        s.ev += [(k + "2", max(0, b + r.gauss(.012, .012)), d, p_, max(20, min(120, round(v + r.gauss(0, 6))))) for i, b, d, p_, v in s.ev if i == k]
    s.tracks = {k: s.tracks[k] for k in sorted(s.tracks, key=lambda k: (k == "dr", ))}


def track(name, gm, exs=None, pan=0.0, mix=0.0, wet=8, fx="", lift=0, room=1):
    return dict(name=name, gm=gm, exs=exs, pan=pan, mix=mix, wet=wet, fx=fx, lift=lift, room=room)


def kit(name, mix=1.0, wet=9, fx="acompressor=threshold=-20dB:ratio=3:attack=12:release=120", gm=0): return track("Drums", gm, KITS + name + ".exs", 0, mix, wet, fx)


KEYRANGE = {"ac": (40, 81), "ld": (40, 88), "el": (40, 88), "bs": (28, 60), "up": (28, 60)}


def check(s):
    """The marks for a song: tune on the chord, in range, a hook that returns, and no dead air."""
    bad, strong, ok = [], 0, 0
    for rec in s.leads:
        for t, d, p in rec:
            c = next((x for x in s.chords if x[0] <= t + 1e-6 < x[0] + x[1]), None)
            if c and t % 1 == 0:
                strong += 1; ok += p % 12 in c[3]
            if c and d >= 1.5 and p % 12 not in c[3] and (p - c[3][0]) % 12 not in (2, 9, 5): bad.append(f"bar {int(t // s.m) + 1}: long {p} over {c[2]}")
    ts = sorted(e[1] for e in s.ev); gaps = [round(a / s.m, 1) for a, b in zip(ts, ts[1:]) if b - a > s.m]
    for i, t, d, p, v in s.ev:
        lo, hi = KEYRANGE.get(i, (0, 127))
        if not lo <= p <= hi: bad.append(f"{i} plays {p} at bar {int(t // s.m) + 1}")
    print(f"{s.title}: {len(s.ev)} notes, {s.sec_of(s.t):.0f}s, tune on the chord {ok / max(1, strong):.0%}, silent gaps {gaps}, faults {len(bad)}")
    for b in bad[:12]: print("   ", b)
    return not bad
