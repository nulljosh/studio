"""Every sound effect in Soft Boiled, made from noise and sine waves: uv run --with numpy python3 score/egg-foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 102; R = np.random.default_rng(237); out = np.zeros((SR * LEN, 2))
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
def boil(a, z, vol, slow=1):   # a rolling pan; slowed down it turns into something much bigger
    bed(a, z, 180 * slow, 900 * slow, vol, .1); n = int((z - a) * 16 * slow)
    for k in range(n): d = .09 / slow; t = T(d); f = (260 + 420 * R.random()) * slow; put(a + R.random() * (z - a - d), np.sin(2 * np.pi * (f * t + f * 2.2 * t * t / d * .5)) * np.sin(np.pi * t / d) ** 2, vol * 1.6, R.random() - .5)
def step(at, v, p=0): put(at, thud(105, .16, .6), v, p); put(at + .16, thud(105, .16, .6), v * .3, -p)
for a, z in ((0, 8), (8, 16)): boil(a, z, .03 if a == 0 else .012)
put(1.5, thud(130, .4, .3), .4); put(1.52, noise(.5, 400, 4200) * np.exp(-T(.5) * 9), .1)
for k in range(98):   # one tick a second at the top. Further down the same tick arrives late and low.
    if k < 28 or 36 <= k < 40 or 48 <= k < 52: tick(k, .1 if 4 <= k < 8 else .04, k % 2 == 0)
for k in range(8): put(28 + k, thud(420, .12, .7), .06)
for k in range(4): put(40 + k * 2, thud(210, .5, .5), .11)
for k in range(3): put(52 + k * 4, thud(70, 1.4, .25), .26)
for k in range(48): tick(64 + k / 3, .03 + k * .0014, k % 2 == 0)
put(16, thud(42, 1.8, .4), .8); whoosh(20.6, 1.5, .1, 100, 1500)
bed(22, 32, 60, 260, .02, .2); bed(28, 36, 90, 500, .02, .2)
for k in range(24): step(32 + k * .33, .16, -.2 if k % 2 else .2) if 32 + k * .33 < 40 else None
boil(40, 44, .05, .35); bed(44, 52, 40, 200, .05, .4)
for k in range(9): step(44.3 + k * .85, .07)
boil(52, 56, .04, .3); bed(56, 68, 220, 1300, .03, .8); bed(56, 68, 40, 140, .05, .8)   # wind over salt
for k in range(16): put(56.5 + k * .7, noise(.12, 1500, 5200) * np.exp(-T(.12) * 30), .03, -.2 if k % 2 else .2)
for k in range(26): step(76 + k * .3, .1 + k * .005, -.3 if k % 2 else .3)
whoosh(82.4, 1.6, .16, 200, 5000)
t = T(1.25); put(84, band(np.sign(np.sin(2 * np.pi * 21 * t)) * (np.sin(2 * np.pi * 2350 * t) + .7 * np.sin(2 * np.pi * 3170 * t)), 900, 7000) * np.exp(-t * 1.1), .1)   # the timer
bed(84, 98, 90, 260, .012, .2); put(85.9, thud(190, .12, .9), .3)
t = T(2.2); put(95.7, noise(2.2, 4200, 9000) * (.5 + .5 * R.random(len(t))) * np.sin(np.pi * t / 2.2), .025)   # salt
tick(98, .14); tick(99, .14, False); put(99.5, thud(52, 1, .3), .6)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
