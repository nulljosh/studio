"""Our own drum kit: every sound is made from sine waves and noise, no samples, and no two hits are the same.
uv run --with numpy drums.py demo out.wav"""
import subprocess, sys
import numpy as np
FS = 44100; R = np.random.default_rng(12)
T = lambda s: np.arange(int(s * FS)) / FS
def band(x, lo, hi):
    f = np.fft.rfftfreq(len(x), 1 / FS); return np.fft.irfft(np.fft.rfft(x) / (1 + (lo / np.maximum(f, 1)) ** 6) ** .5 / (1 + (f / hi) ** 6) ** .5, len(x))
j = lambda v, k=.03: v * (1 + R.normal(0, k))
def kick(v):
    t = T(.42); f = j(48, .01) + 95 * np.exp(-t * j(34)) + 210 * np.exp(-t * 190); x = np.sin(2 * np.pi * np.cumsum(f) / FS) * np.exp(-t * j(8.5))
    return np.tanh(2.4 * (x + .22 * band(R.normal(size=len(t)), 1800, 6500) * np.exp(-t * 260))) * v
def snare(v):
    t = T(.3); p = j(186, .015); x = (np.sin(2 * np.pi * p * t) + .6 * np.sin(2 * np.pi * p * 1.72 * t)) * np.exp(-t * 27)
    n = band(R.normal(size=len(t)), 900, 9500) * np.exp(-t * j(17 + 14 * (1 - v))); return np.tanh(1.9 * (.75 * x + .95 * n)) * v
def clap(v):
    t = T(.32); e = sum(np.where(t >= d, np.exp(-(t - d) * 150), 0) for d in np.sort(R.uniform(0, .024, 3))) + np.where(t > .026, np.exp(-(t - .026) * 17), 0) * .8; return np.tanh(1.5 * band(R.normal(size=len(t)), 850, 5200) * e) * v
def metal(t, base): return sum(np.sign(np.sin(2 * np.pi * base * r * t + R.uniform(0, 6))) for r in (1, 1.342, 1.505, 1.782, 2.193, 2.61)) / 6
def hat(v): t = T(.09); return band(.6 * metal(t, j(540)) + .5 * R.normal(size=len(t)), 6500, 14500) * np.exp(-t * j(62, .12)) * v
def ohat(v): t = T(.4); return band(.7 * metal(t, j(520)) + .5 * R.normal(size=len(t)), 5500, 14000) * np.exp(-t * 11) * v
def rim(v): t = T(.07); return (np.sin(2 * np.pi * j(1710) * t) + .6 * np.sin(2 * np.pi * 820 * t)) * np.exp(-t * 85) * v
def tom(v, f=92): t = T(.45); return np.tanh(1.7 * np.sin(2 * np.pi * np.cumsum(f * (1 + .6 * np.exp(-t * 22))) / FS) * np.exp(-t * 8)) * v
def crash(v): t = T(2.2); return band(.6 * metal(t, 410) + R.normal(size=len(t)), 3200, 13500) * np.exp(-t * 2.3) * v
KIT = {"K": (kick, .95, 0), "S": (snare, .62, 0), "L": (clap, .5, .08), "H": (hat, .3, .22), "O": (ohat, .24, -.25), "X": (rim, .3, -.3), "1": (tom, .55, .25), "C": (crash, .2, .1)}
def play(hits, secs):
    """hits: (seconds, sound, strength 0-1) -> stereo"""
    y = np.zeros((int(secs * FS) + 3 * FS, 2)); duck = np.ones(len(y))
    for t, k, v in hits:
        fn, g, pan = KIT[k]; x = fn(max(.05, min(1, v + R.normal(0, .03)))) * g; i = max(0, int((t + R.normal(0, .0025)) * FS)); p = (pan + R.normal(0, .03) + 1) * np.pi / 4; y[i:i + len(x), 0] += x * np.cos(p) * 1.41; y[i:i + len(x), 1] += x * np.sin(p) * 1.41
    n = int(.5 * FS); q = np.arange(n) / FS; m = 1 << int(np.ceil(np.log2(len(y) + n)))
    for c in range(2): h = R.normal(size=n) * np.exp(-q * 13); h /= np.sqrt((h ** 2).sum()); y[:, c] += .13 * np.fft.irfft(np.fft.rfft(band(y[:, c], 250, 9000), m) * np.fft.rfft(h, m), m)[:len(y)]
    return np.tanh(1.25 * y / 1.1)[:int(secs * FS)]
def part(bars, bpm, seed=3, start=0.0):
    """A hard rap part that keeps moving: the backbeat holds, everything round it changes each bar."""
    r = np.random.default_rng(seed); st = 60 / bpm / 4; out = []; last = None
    kicks = [[0, 3, 10], [0, 6, 7, 10], [0, 3, 6, 11], [0, 7, 10, 13], [0, 2, 10, 11], [0, 5, 6, 14], [0, 3, 9, 10, 15]]
    for b in range(bars):
        at = lambda q, late=0.0: start + (b * 16 + q) * st + (st * .09 if int(q) % 2 else 0) + late
        turn, drop = b % 8 == 7, b % 8 == 3
        k = r.choice([i for i in range(len(kicks)) if i != last]); last = k
        out += [(at(q), "K", 1 if q == 0 else .84) for q in kicks[k] if not (drop and q > 7) and not (turn and q > 9)]
        for q in (4, 12):
            if turn and q == 12: continue
            out += [(at(q, .009), "S", .95), (at(q, .014), "L", .8 if b % 4 > 1 else .45)]
        out += [(at(q, .006), "S", r.uniform(.1, .2)) for q in (7, 9, 15) if r.random() < .4 and not drop]
        roll = r.choice([5, 7, 11, 13]) if r.random() < .7 else -1
        for q in range(16):
            if drop and q > 9 or turn and q > 11: continue
            if q == roll: m = int(r.choice([2, 3, 4])); out += [(at(q) + h * st / m, "H", .45 + .4 * h / m) for h in range(m)]
            elif q % 2 == 0 or r.random() < .2: out.append((at(q), "O" if q == 14 and r.random() < .35 else "H", (.85 if q % 4 == 0 else .55) * r.uniform(.8, 1.05)))
        if r.random() < .35: out.append((at(int(r.choice([2, 6, 11]))), "X", .7))
        if turn:
            f = [[(12, "S"), (13, "S"), (14, "1"), (14.5, "1"), (15, "S")], [(10, "1"), (12, "S"), (12.67, "S"), (13.33, "S"), (14, "S"), (15, "K")], [(12, "L"), (14, "L"), (15, "K"), (15.5, "K")]][int(r.integers(3))]
            out += [(at(q), k_, .6 + .4 * (q - 9) / 7) for q, k_ in f]
        if b % 8 == 0: out.append((at(0), "C", .8))
    return out
if __name__ == "__main__":
    bpm, bars = 88, 16; h = part(bars, bpm); st = 60 / bpm / 4; y = play(h, bars * 16 * st + 1.5); y *= .9 / np.abs(y).max()
    pats = [tuple(sorted((k, round((t - b * 16 * st) / st)) for t, k, v in h if b * 16 * st - .01 <= t < (b + 1) * 16 * st - .01)) for b in range(bars)]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(FS), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-13:TP=-1", "-ar", "44100", "-b:a", "256k", sys.argv[2]], input=y.tobytes(), check=True); print(len(h), "hits,", len(set(pats)), "different bars out of", bars)
