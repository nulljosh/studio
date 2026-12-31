"""Every sound effect in The Deep End, made from noise and sine waves: uv run --with numpy python3 score/deep-foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 108; R = np.random.default_rng(237); out = np.zeros((SR * LEN, 2))
T = lambda d: np.arange(int(SR * d)) / SR
def band(x, lo, hi):   # keep only the part of a sound between two pitches
    n = len(x); F = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(F * g, n)
def noise(d, lo, hi): x = band(R.standard_normal(int(SR * d)), lo, hi); return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
def put(at, x, vol=1, pan=0):
    i = int(at * SR); x = x[: len(out) - i]; a = (pan + 1) * np.pi / 4; out[i:i + len(x), 0] += x * vol * np.cos(a); out[i:i + len(x), 1] += x * vol * np.sin(a)
def curve(d, pts): t = T(d); return np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
def thud(f, d=.18, click=.3): t = T(d); return np.sin(2 * np.pi * f * (t + .012 * (1 - np.exp(-t * 60)))) * np.exp(-t * 26) + click * noise(d, 900, 5000) * np.exp(-t * 130)
def bell(f, d=2.4): t = T(d); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in [(1, 1, 1.9), (2.01, .5, 3), (2.76, .35, 4.5), (5.4, .16, 9), (.5, .3, 1.5)]) * (1 - np.exp(-t * 900))

def bed(a, z, lo, hi, vol, fade=.05):   # a steady background between two times
    d = z - a
    for ch in (0, 1): i = int(a * SR); x = noise(d, lo, hi) * vol * np.clip(T(d) / fade, 0, 1) * np.clip((d - T(d)) / fade, 0, 1); out[i:i + len(x), ch] += x
def engine(a, z, vol, f=52): d = z - a; t = T(d); w = f * (1 + .02 * np.sin(2 * np.pi * .23 * t)); p = 2 * np.pi * np.cumsum(w) / SR; x = sum(np.sin(p * n + n) / n ** .8 for n in (1, 2, 3, 4, 6)) * (1 + .25 * np.sin(p / 2)); put(a, x * np.clip(t / .3, 0, 1) * np.clip((d - t) / .15, 0, 1), vol)
def whoosh(at, d=.35, vol=.12, lo=300, hi=5000): t = T(d); put(at, noise(d, lo, hi) * np.sin(np.pi * t / d) ** 2, vol)
def creak(at, d, f0, f1, vol): t = T(d); w = np.interp(t, [0, d], [f0, f1]); x = sum(np.sin(2 * np.pi * np.cumsum(w * n) / SR) / n for n in range(1, 16)); put(at, band(x, 300, 2600) * np.sin(np.pi * t / d) ** .6, vol)
def slam(at, v=1): put(at, thud(58, .5, .5), .8 * v); put(at + .01, noise(.25, 80, 900) * np.exp(-T(.25) * 16), .2 * v); put(at + .02, thud(310, .12, .9), .16 * v)
def tick(at, v=.05, hi=True): put(at, thud(1600 if hi else 1250, .03, .8), v, .2)
def bird(at, f, p, v=.02):
    for k in range(3): t = T(.09); put(at + k * .13, np.sin(2 * np.pi * (f * (1 + .06 * k) * t + 2400 * t * t)) * np.sin(np.pi * t / .09) ** 2, v, p)
def bub(a, z, n, v=.03, lo=380, hi=1100):
    for k in range(n): d = .05 + R.random() * .07; t = T(d); f = lo + (hi - lo) * R.random(); put(a + R.random() * (z - a - d), np.sin(2 * np.pi * (f * t + f * 3 * t * t)) * np.sin(np.pi * t / d) ** 2, v, R.random() * 1.4 - .7)
def ping(at, v=.06): t = T(2.2); put(at, np.sin(2 * np.pi * 1180 * t) * np.exp(-t * 2.6) * (1 - np.exp(-t * 300)), v)
def clang(at, f, v): t = T(.9); put(at, sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, k in ((1, 6), (2.32, 9), (3.87, 13), (5.1, 18))) + noise(.9, 900, 6000) * np.exp(-t * 60), v)
def breath(at, v=.03): t = T(1.1); put(at, noise(1.1, 500, 2400) * np.sin(np.pi * t / 1.1) ** 2, v); put(at + 1.3, noise(1.1, 300, 1500) * np.sin(np.pi * t / 1.1) ** 2, v * .8)
bed(0, 16, 120, 900, .014, .4); bub(0, 16, 40, .012, 500, 1400)
for a, z in ((16, 22), (32, 64), (70, 76)): bed(a, z, 40, 260, .05, .3); bub(a, z, int((z - a) * 6), .02)
whoosh(15.7, 1.4, .16, 80, 1800)
for k in range(5):
    a = 22 + k * 2
    if k in (0, 1): t = T(1.8); put(a, noise(1.8, 2500, 9000) * (R.random(len(t)) > .4) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 50 * t))), .035)
    elif k == 2: [clang(a + q * .145, 620 + q * 14, .05) for q in range(12)]
    elif k == 3: put(a + .4, thud(140, .25, .5), .2); put(a + 1.1, thud(140, .25, .5), .2)
    else: put(a, thud(44, 1.6, .4), .7); clang(a + .05, 180, .16)
    clang(a, 260 + k * 30, .12)
put(32, thud(60, .9, .7), .5); ping(35); ping(39)
for a in (40.2, 43.2, 46.2): breath(a)
for k in range(8): put(50 + k, thud(62, .5, .4), .13)
ping(50.5, .09); ping(54.5, .07)
engine(58, 60, .06, 70); engine(62, 63, .09, 96); creak(60.1, 1.9, 60, 210, .07); [clang(60.5 + q * .4, 900 + q * 90, .05) for q in range(4)]
clang(63, 340, .4); whoosh(63, .7, .3, 200, 6000); put(64, thud(38, 1.8, .4), .8); bub(64, 66, 60, .04)
for k in range(4): t = T(.22); put(64 + k * .5, np.sign(np.sin(2 * np.pi * 640 * t)) * np.sin(np.pi * t / .22), .03)
bed(66, 72, 30, 120, .05, .3); breath(66.6, .04); breath(69.4, .04); clang(67.8, 1500, .02)
def song(at, d, a, b, v): t = T(d); w = np.interp(t, [0, d * .4, d], [a, b, a * .92]); p = 2 * np.pi * np.cumsum(w) / SR; put(at, (np.sin(p) + .4 * np.sin(2 * p) + .2 * np.sin(3 * p)) * np.sin(np.pi * t / d) ** .8 * (1 + .2 * np.sin(2 * np.pi * 5 * t)), v)
song(72.4, 2.6, 110, 165, .1); song(76.4, 3, 98, 196, .1); song(81, 2.4, 147, 220, .08); bed(76, 84, 40, 260, .05, .3); bub(76, 84, 40, .02)
bub(84, 92, 170, .035); bed(84, 92, 100, 1800, .05, .3); whoosh(90.4, 1.7, .22, 150, 5000)
put(92, thud(46, 1.4, .8), .9); t = T(5); put(92, noise(5, 400, 7500) * np.exp(-t * .9), .22); bed(94, 98, 700, 5000, .02, .6)
bed(98, 104, 120, 900, .014, .4); bub(98, 104, 16, .012); bird(98.5, 3000, .6); bird(101.6, 3300, -.5); bird(103, 2900, .4); put(104, thud(52, 1, .4), .5)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
