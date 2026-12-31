"""Every sound effect in Unsalted, made from noise and sine waves: uv run --with numpy python3 score/butter-foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 96; R = np.random.default_rng(113); out = np.zeros((SR * LEN, 2))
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
def tone(at, d, f, v, k=0): t = T(d); put(at, np.sin(2 * np.pi * f * t) * np.minimum(1, np.minimum(t, d - t) * 12) * np.exp(-t * k), v)
def step(at, v=.13, pan=0): put(at, thud(120, .16, .5), v, pan); t = T(.05); put(at + .012, noise(.05, 1200, 4500) * np.exp(-t * 90), v * .35, pan)
def tick(at, v=.05): t = T(.05); put(at, noise(.05, 1800, 5200) * np.exp(-t * 130), v); t = T(.08); put(at, np.sin(2 * np.pi * 900 * t) * np.exp(-t * 70), v * .6)
def flap(at, v=.12): t = T(.06); put(at, noise(.06, 500, 3800) * np.exp(-t * 80), v); put(at, thud(210, .08, .5), v * .8)
def ding(at, v=.12): t = T(2.4); put(at, sum(np.sin(2 * np.pi * 660 * r * t) * np.exp(-t * k) * a for r, k, a in ((1, 2, 1), (2.01, 3.4, .35), (2.99, 6, .14))), v)
def drip(at, f=900, v=.12, pan=0): t = T(.16); put(at, np.sin(2 * np.pi * (f * t + 2600 * t * t)) * np.exp(-t * 32), v, pan)
def rain(a, z, v, fade=.4): bed(a, z, 500, 5200, v, fade); bed(a, z, 180, 900, v * .5, fade)
def patter(a, z, per, v):
    for q in np.arange(a, z, 1 / per): drip(q + R.random() * .1, 700 + R.random() * 900, v * (.4 + .6 * R.random()), R.random() * 1.6 - .8)
def rumble(at, d, v): t = T(d); put(at, noise(d, 28, 130) * np.sin(np.pi * np.minimum(1, t / d)) ** .7 * (.6 + .4 * np.sin(2 * np.pi * 1.7 * t)), v)
def spark(at, v=.12): t = T(.3); put(at, noise(.3, 900, 6000) * np.exp(-t * 26), v)
def cicada(a, z, v): d = z - a; t = T(d); put(a, noise(d, 3800, 6200) * (.55 + .45 * np.sin(2 * np.pi * 13 * t)) * (.6 + .4 * np.sin(2 * np.pi * .3 * t)) * np.clip(t / .2, 0, 1) * np.clip((d - t) / .1, 0, 1), v, .3)
def splat(at, v=.12, pan=0): t = T(.13); put(at, noise(.13, 250, 2200) * np.exp(-t * 38), v, pan); drip(at + .015, 420, v * .7, pan)
# the road
bed(0, 8, 160, 900, .018, .3); cicada(0, 8, .012); t = T(8); put(0, noise(8, 60, 400) * (t / 8) ** 4 * np.clip((8 - t) / .05, 0, 1), .16); engine(2, 8, .05)
# the diner
bed(8, 18, 150, 800, .012, .1); put(8.4, thud(1900, .12, .5), .05, -.4); put(13.5, thud(1700, .12, .5), .04, .5); ding(17, .03)
tone(18, 6, 120, .02); bed(18, 24, 90, 420, .016, .1)
for k in range(5): step(24.3 + k * .75, .1, (-1) ** k * .2)
for k in range(9): creak(28.1 + k * .43, .22, 900 + 90 * (k % 2), 1300, .03)
bed(24, 32, 80, 400, .014, .3)
engine(32, 40, .11, 58); bed(32, 40, 90, 700, .04, .05); 
for k in np.arange(34, 40, 1.45): put(k, thud(75, .18, .4), .14)
for k in np.arange(40.1, 43, .23): splat(k, .1, R.random() * 1.6 - .8)
engine(40, 48, .06, 58); bed(43, 48, 90, 900, .035, .05)
for k in np.arange(43.2, 48, .55): splat(k, .05, -.3)
cicada(48, 51, .014); bed(48, 51, 200, 1000, .012); tick(48.3, .1); bed(51, 53, 120, 600, .01); cicada(53, 56, .014); splat(53.6, .1, -.6)
cicada(56, 66, .013); bed(56, 66, 200, 1000, .012, .2); put(56.4, thud(110, .35, .8), .3, -.3); splat(60.4, .07)
for k in range(28): put(66 + k * .29, noise(.2, 90, 500) * np.sin(np.pi * T(.2) / .2) ** 2, .035)
for k in np.arange(66.1, 74, .35): whoosh(k, .2, .018, 400, 2600)
for k in np.arange(66.3, 74, .62): splat(k, .06, R.random() - .5)
for k in (74.4, 74.8, 75.2): put(k, thud(165, .16, .9), .42)
cicada(76, 80, .01); bed(80, 88, 90, 420, .014, .1)
for k in (80.8, 82.6, 86.3): splat(k, .09)
put(87.4, noise(.35, 200, 1800) * np.sin(np.pi * T(.35) / .35) ** 2, .12); splat(87.5, .16)
bed(88, 91.5, 250, 1600, .04, .1); t = T(1.6); put(89, noise(1.6, 900, 4200) * (R.random(len(t)) > .86) * np.sin(np.pi * t / 1.6), .22); ding(89.1, .06)
engine(91.5, 96, .07, 54); bed(91.5, 96, 90, 800, .03, .05)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
