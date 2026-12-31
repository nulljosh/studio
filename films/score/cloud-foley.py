"""Every sound effect in Zero Percent Chance, made from noise and sine waves: uv run --with numpy python3 score/cloud-foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 96; R = np.random.default_rng(81); out = np.zeros((SR * LEN, 2))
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
# the street at dusk, windows clicking on
bed(0, 9, 200, 1400, .012, .5)
for k in range(5): tick(1 + k * 1.1, .06)
for k, f in ((.6, 3200), (3.3, 2900), (6.2, 3300)): bird(k, f, .5 - k * .12, .014)
tone(9, 3, 180, .008); bed(9, 15, 120, 700, .012, .1)
# drips in the dark
bed(15, 30, 60, 320, .02, .3)
for q in (15.5, 17, 18.5, 20): drip(q, 880, .2)
creak(21.05, .9, 120, 240, .07); tick(22.1, .12); whoosh(24, .8, .05); patter(22.2, 30, 5, .06); flap(27.3, .1); spark(28.5, .14); rumble(28.55, 1.2, .05)
bed(30, 45, 60, 320, .014, .3); patter(30, 45, 4, .045); spark(40.9, .1); spark(41.1, .08)
# the kettle
t = T(4.8); put(45.6, noise(4.8, 1200, 5200) * np.clip(t / 2.5, 0, 1) * np.clip((4.8 - t) / .5, 0, 1), .035); t = T(2.2); put(47.4, np.sin(2 * np.pi * (1050 * t + 60 * t * t)) * np.sin(np.pi * t / 2.2), .022); bed(45, 51, 90, 420, .05, .6)
creak(51.05, .5, 150, 260, .05); patter(51, 54, 3, .05); rain(58.5, 60, .045, .15); patter(58.5, 60, 16, .08)
# one house at a time
for i in range(5): put(60.8 + i * .55, thud(95, .3, .7), .28 - i * .02, i * .4 - .8)
bed(60, 72, 120, 800, .022, 1); rumble(63.3, 3, .1); rumble(66.2, 5.6, .1); rumble(72, 5, .16); rumble(77.5, 5, .08)
for k in range(5): whoosh(66.1 + k * .5, .5, .025)
whoosh(77, 5, .035, 200, 2400)
drip(86.2, 1250, .22); ding(86.22, .035)
rain(90, 96, .06, .3); patter(90, 96, 14, .05); put(90, thud(60, .9, .4), .25)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
