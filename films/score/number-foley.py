"""Every sound effect in Now Serving, made from noise and sine waves: uv run --with numpy python3 score/number-foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 96; R = np.random.default_rng(237); out = np.zeros((SR * LEN, 2))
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
# the lights hum everywhere the walls are white
for a, z in ((0, 16), (20, 44), (52, 56), (72, 92)): bed(a, z, 90, 420, .014, .3); tone(a, z - a, 120, .012)
for k in range(8): step(k + .1, .15 if k % 2 else .13, .1 if k % 2 else -.1)
put(10, noise(1, 700, 4200) * (.4 + .6 * np.sign(np.sin(2 * np.pi * 17 * T(1)))), .06); flap(11, .16); t = T(.35); put(13.2, noise(.35, 1500, 6000) * np.sin(np.pi * t / .35), .09)
put(16, thud(52, 1.4, .5), .6)
for k in range(22, 44, 2): tick(k, .035)
ding(24.2, .05); creak(29, .7, 90, 180, .025)
for k in range(8): tick(44 + k, .11)
for k in (44, 48): put(k, thud(70, .9, .5), .35)
bed(52, 64, 40, 170, .05, .3); t = T(12); put(52, np.sin(2 * np.pi * (52 * t + .35 * t * t)) * (t / 12) ** 2, .12)
for k in range(12): put(52 + k, thud(58, .4, .4), .1 + k * .018); put(52.28 + k, thud(50, .34, .4), .07 + k * .012)
put(65.7, thud(90, .6, .5), .4); creak(64.9, .9, 110, 260, .05); bed(66, 72, 45, 190, .06, .3)
for k in range(6): step(66 + k + .1, .2, .1 if k % 2 else -.1)
for k in range(72, 84, 2): tick(k, .035)
ding(84.4, .05)
for k in range(7): flap(86.500 + k * .14, .14)
ding(88, .16); put(92, thud(52, 1.4, .5), .55)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
