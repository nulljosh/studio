"""Every sound effect in Four Minutes Fast, made from noise and sine waves: uv run --with numpy python3 score/clock-foley.py out.wav"""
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
def hum(a, z, vol): d = z - a; t = T(d); put(a, sum(np.sin(2 * np.pi * 60 * n * t + n) / n ** 1.1 for n in (1, 2, 3, 4, 6, 8)) * np.clip(t / .04, 0, 1) * np.clip((d - t) / .04, 0, 1), vol)
def pen(at, d): t = T(d); put(at, noise(d, 1800, 5200) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 7 * t))), .02, .2)
hum(1.2, 1.32, .05); hum(1.55, 1.64, .05); hum(1.9, 6, .022); hum(15, 24, .02)   # strip lights
for x in (1.2, 1.55, 1.9): put(x, thud(1900, .05, 1.2), .07)
bed(0, 6, 60, 240, .016, .4); bed(15, 24, 60, 300, .016, .1); bed(30, 42, 50, 180, .02, .1)
for k in range(96):   # the clock. It is always there; close up it is a machine.
    loud = .11 if 6 <= k < 15 else .15 if 75 <= k < 84 else .07 if k < 6 or 66 <= k < 75 else .025
    tick(k, loud, k % 2 == 0)
    if 6 <= k < 15: put(k, thud(95, .3, .25), .22); put(k + .5, thud(700, .05, .8), .05, -.3)
    if 66 <= k < 75:
        for q in range(5): tick(k + .04 + q * .06, .035 / (1 + q * .4), q % 2 == 0)
pen(24.1, 5.8); bed(51, 57, 500, 5000, .012, .1); bed(57, 69 - 3, 400, 4200, .014, .3)   # rain
for k in range(5): put(51 + k * 1.2, thud(120, .16, .8), .2); put(51.03 + k * 1.2, noise(.14, 900, 5000) * np.exp(-T(.14) * 30), .07)   # another folder on the pile
bed(42, 51, 60, 320, .018, .3); bed(66, 75, 50, 260, .04, .6); whoosh(75.4, 1.3, .06, 200, 2400); hum(75, 84, .008); hum(84, 89.9, .02); put(90, thud(48, .9, .3), .7)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
