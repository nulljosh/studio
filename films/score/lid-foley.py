"""Every sound effect in With the Lid, made from noise and sine waves: uv run --with numpy python3 score/lid-foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 117; R = np.random.default_rng(237); out = np.zeros((SR * LEN, 2))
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
for a in (0, 102):   # inside the boot, then out in the open air
    bed(a + (1 if a == 0 else 0), a + (9 if a == 0 else 7.4), 200, 1400, .012, .4); bird(a + 3.4, 2900, .6); bird(a + 5.9, 3300, -.5)
put(.8, thud(240, .09, .9), .3); creak(.92, .62, 60, 150, .035); slam(109.36, 1.1)
engine(9, 18, .05, 58); bed(9, 18, 300, 2400, .02, .4); whoosh(11.9, .5, .16); slam(12.3, .8)
for at in (18, 51, 90): slam(at, .7)
engine(21, 43.6, .028, 44); engine(43.6, 51, .034, 47); bed(21, 51, 100, 900, .016, .2)
for k in range(20): put(21.7 + k * 1.5, thud(70, .1, .1), .06); put(21.82 + k * 1.5, thud(66, .1, .1), .05)   # joints in the road
whoosh(43.68, .46, .2, 500, 7000); put(44.08, thud(75, .3, .3), .4)
for k in range(9): put(54 + k * .375, thud(150 if k % 2 else 128, .1, .7), .26, -.3 if k % 2 else .3); put(54.02 + k * .375, noise(.1, 1500, 6000) * np.exp(-T(.1) * 45), .05, -.3 if k % 2 else .3)
bed(54, 57, 300, 1600, .01, .1); bird(54.8, 3100, .7)
for x in (.24, .59, .94): put(57 + x, thud(145, .16, .55), .6); put(57 + x, thud(420, .06, .6), .2)
put(58.45, thud(300, .06, .9), .12); creak(58.5, .45, 95, 170, .04)
put(60.45, thud(900, .05, 1.2), .3); put(60.5, noise(.08, 1500, 7000) * np.exp(-T(.08) * 50), .12); whoosh(60.68, .28, .12)
bed(63, 67.5, 90, 220, .02, .1); bed(72, 90, 90, 220, .026, .1)
for k in range(24): t = 72 + k * .75; tick(t, .035 if t < 81 or t >= 84 else .09, k % 2 == 0)
for a in (67.5, 69, 70.5): whoosh(a - .1, .2, .1)
put(82.9, np.sin(2 * np.pi * 1450 * T(.12) * (1 + T(.12) * 3)) * np.exp(-T(.12) * 40), .06)   # one drop
for at, f in ((89.5, 2600), (89.58, 3400), (89.74, 2900)): put(at, sum(np.sin(2 * np.pi * f * r * T(.5)) * np.exp(-T(.5) * k) for r, k in ((1, 9), (1.48, 14), (2.3, 22))), .035)
t = T(4.5); talk = sum(noise(4.5, f, f * 2.2) * np.clip(np.interp(t, np.linspace(0, 4.5, 26), R.random(26)) - .35, 0, 1) for f in (240, 420, 700)); put(93, talk, .035); bird(93.6, 3300, -.6); bird(95.8, 2900, .6)
d = .5; t = T(d); w = 500 + 2600 * np.abs(np.sin(2 * np.pi * 2.6 * t)) * (1 - t / d); put(97.46, band(np.sign(np.sin(2 * np.pi * np.cumsum(w) / SR)), 500, 5000) * np.exp(-t * 5) + noise(d, 1000, 7000) * .3 * np.exp(-t * 7), .11)   # the record stops
for a, d in ((97.7, .5), (98.3, .16), (98.5, .1)): t = T(d); put(a, noise(d, 2300, 3800) * (.6 + .4 * np.sin(2 * np.pi * 38 * t)), .05)   # a felt pen
whoosh(111, .35, .16); slam(111.3, .7)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
