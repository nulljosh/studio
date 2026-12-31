"""The sounds nobody recorded: a drawbar organ through a spinning speaker, and an analogue synth. Built from sine waves, so nothing buzzes or whistles that should not.
python3 synth.py <part.json> <out.wav>    part.json is what real.py writes for a track"""
import json, subprocess, sys
import numpy as np
FS = 44100
#        waves (cents apart), octave under, attack, release, filter: rest Hz, opens to Hz, fall in seconds, bite, one note at a time, chorus, width
BODY = ((285, 60, 1.1), (460, 80, 1.5), (560, 90, 1.2), (980, 220, .8), (1500, 450, 1.1), (2700, 1000, 2.4), (4200, 1400, 1.0))  # where the wood of a fiddle rings: Hz, width, how much
PATCH = {40: ((0, 3), 0, .06, .16, 7000, 9500, .5, .8, False, 0, .1), 41: ((0, 3), 0, .07, .18, 2800, 4200, .5, .8, False, 0, .1), 42: ((0, 3), 0, .08, .2, 2200, 3400, .5, .8, False, 0, .1), 38: ((-4, 5), .55, .004, .07, 170, 2100, .22, 1.6, True, 0, 0), 39: ((-7, 7), .5, .004, .08, 180, 2400, .16, 1.9, True, 0, 0),
         50: ((-9, 0, 8), 0, .09, .38, 4200, 6000, 1.2, .9, False, .8, .8), 51: ((-11, 0, 10), .15, .14, .5, 1700, 2600, 1.6, .9, False, .9, .9),
         80: ((-3, 4), .2, .006, .12, 900, 3200, .5, 1.2, True, .2, .3), 81: ((-8, 0, 7), .3, .008, .14, 1300, 5600, .55, 1.2, True, .25, .4),
         87: ((-6, 6), .5, .006, .1, 500, 2600, .3, 1.7, True, .1, .2), 88: ((-7, 0, 9), 0, .25, 1.1, 1100, 1900, 2.5, .9, False, .9, 1),
         89: ((-8, 0, 7), .25, .35, .9, 850, 1600, 2.5, .9, False, .9, 1), 90: ((-10, -3, 4, 11), .2, .012, .28, 1100, 5200, .6, 1.1, False, .6, .8),
         91: ((-6, 6), 0, .3, 1.0, 1200, 1900, 2, .8, False, .8, 1), 62: ((-7, 0, 7), .15, .03, .16, 700, 4200, .5, 1.1, False, .3, .6), 63: ((-9, 0, 9), .15, .05, .22, 600, 3200, .6, 1.1, False, .4, .7), 94: ((-9, 9), .1, .4, 1.2, 900, 1500, 2.5, 1, False, .9, 1), 95: ((-8, 0, 8), .1, .3, 1.0, 700, 2600, 3, 1.4, False, .9, 1)}
BARS = {16: ((8, 8, 8, 0, 0, 0, 0, 0, 0), 1.2, .9), 17: ((8, 0, 8, 4, 0, 0, 0, 0, 0), .8, 1.6), 18: ((8, 8, 8, 6, 0, 0, 0, 0, 3), 2.4, 0)}  # drawbars, drive, the tick of the percussion stop
FEET = (.5, 1.5, 1, 2, 3, 4, 5, 6, 8)
CAN = set(PATCH) | set(BARS)
def line(points, n, start):
    """a value that jumps at set times (the pitch wheel), smoothed over a few milliseconds"""
    if not points: return None
    t = np.arange(0, n, 64) / FS + start; ts = np.array([p[0] for p in points]); vs = np.array([p[1] for p in points], float)
    k = np.searchsorted(ts, t, "right") - 1; return np.interp(np.arange(n), np.arange(0, n, 64), np.where(k < 0, 8192, vs[np.maximum(k, 0)]))
def env(n, on, a, r, sus=.8, fall=.5):
    t = np.arange(n) / FS; up = 1 - np.exp(-t / (a / 3)); body = sus + (1 - sus) * np.exp(-t / fall); e = up * body; k = int(on * FS)
    if k < n: e[k:] = e[k] * np.exp(-(t[k:] - t[k]) / (r / 4))
    m = min(200, n); e[-m:] *= np.linspace(1, 0, m); return e
def delay(x, d):
    """x heard through a delay that keeps moving: d in samples"""
    i = np.clip(np.arange(len(x)) - d, 0, len(x) - 1); return np.interp(i, np.arange(len(x)), x)
def split(x, f):
    """low and high halves"""
    X = np.fft.rfft(x, len(x) + FS); w = np.fft.rfftfreq(len(x) + FS, 1 / FS); lo = np.fft.irfft(X / (1 + (w / f) ** 4), len(x) + FS)[:len(x)]; return lo, x - lo
def analogue(notes, bends, gm, length):
    waves, sub, a, r, rest, peak, fall, bite, mono, cho, wide = PATCH[gm]; N = int((length + 2) * FS); y = np.zeros((2, N)); rnd = np.random.default_rng(gm); notes = sorted(notes); was = None
    for q, (t, d, p, v) in enumerate(notes):
        nxt = notes[q + 1][0] if mono and q + 1 < len(notes) else 1e9; d = min(d, max(.03, nxt - t)); n = int((d + r * 1.6) * FS); i = int(t * FS); n = min(n, N - i)
        if n < 400: continue
        tt = np.arange(n) / FS; w = line(bends, n, t); cents = np.zeros(n) if w is None else (w - 8192) / 4096 * 100
        if mono and was and t - was[1] < .06 and was[0] != p: cents = cents + (was[0] - p) * 100 * np.exp(-tt / .022)  # slides from the last note
        if gm in (40, 41, 42): cents = cents + 17 * np.sin(2 * np.pi * (5.5 + rnd.uniform(-.3, .3)) * tt) * np.clip((tt - .16) / .3, 0, 1) - 45 * np.exp(-tt / .025) * (q % 3 == 0)  # a finger that rocks, and now and then slides up to the note
        elif mono and gm > 40: cents = cents + 14 * np.sin(2 * np.pi * 5.1 * tt) * np.clip((tt - .35) / .4, 0, 1)
        was = (p, t + d); drift = rnd.uniform(-2.5, 2.5, len(waves)); f0 = 440 * 2 ** ((p - 69) / 12); hit = (v / 127); cut = rest + (peak - rest) * hit ** 1.3 * np.exp(-tt / fall); cut = np.maximum(cut, f0 * 1.05); amp = env(n, d, a, r) * hit ** 1.2
        grid = np.arange(0, n, 128); cg = cut[grid]; K = int(min(15000 / f0, 70)); idx = np.arange(n)
        for m, c in enumerate(waves):
            ph = np.cumsum(f0 * 2 ** ((cents + c + drift[m]) / 1200)) / FS + rnd.random(); z = np.exp(2j * np.pi * (ph % 1)).astype(np.complex64); zk = np.ones(n, np.complex64); o = np.zeros(n)
            for k in range(1, K + 1):
                zk *= z; x = k * f0 / cg; g = 1 / np.sqrt((1 - x ** 2) ** 2 + (x / bite) ** 2)   # how much the filter lets through at this pitch
                if g.max() / k < 2e-4 and gm not in (40, 41, 42): break
                if gm in (40, 41, 42): g = g * (.12 + sum(h / (1 + ((k * f0 * 2 ** (cents[grid] / 1200) - c0) / wd) ** 2) for c0, wd, h in BODY))
                o += np.interp(idx, grid, g) / k * zk.imag
            if gm in (40, 41, 42) and m == 0: b = rnd.normal(0, 1, n); b = np.convolve(b - np.convolve(b, np.ones(9) / 9, "same"), np.ones(3) / 3, "same"); o += b * (.02 + .12 * np.exp(-tt / .03))  # the hair on the string
            pan = 0 if len(waves) < 2 else wide * (m / (len(waves) - 1) * 2 - 1); o *= amp / len(waves)
            y[0, i:i + n] += o * np.sqrt((1 - pan) / 2) * 1.2; y[1, i:i + n] += o * np.sqrt((1 + pan) / 2) * 1.2
        if sub: ph = np.cumsum(f0 / 2 * 2 ** (cents / 1200)) / FS; o = (np.sin(2 * np.pi * ph) + .22 * np.sin(6 * np.pi * ph)) * amp * sub * .6; y[:, i:i + n] += o
    if cho:  # the three slow delays of an old string machine
        t = np.arange(N) / FS; out = y * (1 - cho * .4)
        for s, (r1, ph) in enumerate(((.53, 0), (.71, 2.1), (.62, 4.2))):
            dl = FS * (.011 + .0022 * np.sin(2 * np.pi * r1 * t + ph) + .00012 * np.sin(2 * np.pi * 5.7 * t + ph)); g = cho * .42; out[0] += g * (1.2 - .5 * s) * delay(y[0], dl); out[1] += g * (.2 + .5 * s) * delay(y[1], dl)
        y = out
    return np.tanh(y * 1.1)
def organ(notes, bends, gm, length):
    bars, drive, tick = BARS[gm]; N = int((length + 2) * FS); y = np.zeros(N); rnd = np.random.default_rng(gm); T = np.arange(N) / FS; hold = np.zeros(N); last = -9
    for t, d, p, v in sorted(notes):
        i = int(t * FS); n = min(int((d + .03) * FS), N - i)
        if n < 300: continue
        f0 = 440 * 2 ** ((p - 69) / 12); tt = T[i:i + n]; o = np.zeros(n)
        for b, ft in zip(bars, FEET):
            if not b: continue
            f = f0 * ft
            while f > 5900: f /= 2
            o += 10 ** ((b - 8) * 3 / 20) * np.sin(2 * np.pi * f * tt + f)  # every wheel turns all the time, so its place depends on the clock and not on the key
        if tick and t - last > .1: o += tick * np.sin(2 * np.pi * min(f0 * 3, 5900) * tt) * np.exp(-np.arange(n) / FS / .16)
        last = t; m = min(int(.004 * FS), n // 3); e = np.ones(n); e[:m] = np.linspace(0, 1, m); k = min(int(.02 * FS), n // 2); e[-k:] = np.linspace(1, 0, k)
        cl = min(int(.006 * FS), n); o[:cl] += rnd.normal(0, .35, cl) * np.linspace(1, 0, cl); y[i:i + n] += o * e * (.55 + .45 * v / 127); d > 1.6 and hold.__setitem__(slice(i + int(.5 * FS), i + n), 1)
    y /= max(1e-9, np.sqrt(np.mean(y[np.abs(y) > 1e-4] ** 2)) if np.any(np.abs(y) > 1e-4) else 1) * 3.2; y = np.tanh(y * drive) / np.tanh(drive) if drive > 0 else y
    g = np.arange(0, N, 441); h = hold[g]; sp = np.zeros(len(g)); s = 0.  # the speaker speeds up on long chords and takes a while about it
    for q in range(len(g)): s += (h[q] - s) * (.012 if h[q] > s else .007); sp[q] = s
    sp = np.interp(np.arange(N), g, sp); lo, hi = split(y, 800); a = 2 * np.pi * np.cumsum(.8 + 5.8 * sp) / FS; b = 2 * np.pi * np.cumsum(.68 + 5.0 * sp) / FS; out = []
    for side in (-.8, .8): out.append(delay(hi, FS * (.0012 + .00042 * np.sin(a + side))) * (.72 + .28 * np.sin(a + side + 1.5)) + lo * (.85 + .15 * np.sin(b + side)))
    return np.array(out)
def play(j, gm, out):
    N = int(j["length"] * FS); notes = [(n[1], n[2], n[3], n[4]) for n in j["notes"]]; bends = [(b[1], b[2]) for b in j.get("pb", [])]; y = (organ if gm in BARS else analogue)(notes, bends, gm, j["length"])[:, :N]
    y *= .5 / max(1e-6, np.abs(y).max()); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", out], input=y.T.astype(np.float32).tobytes(), check=True)
if __name__ == "__main__": j = json.load(open(sys.argv[1])); play(j, int(sys.argv[3]) if len(sys.argv) > 3 else int(list(j["band"].values())[0][0]), sys.argv[2])
