"""Every sound effect in The Office of Lost Umbrellas, made from noise and sine waves: uv run --with numpy python3 score/foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 96; R = np.random.default_rng(412); out = np.zeros((SR * LEN, 2))
T = lambda d: np.arange(int(SR * d)) / SR
def band(x, lo, hi):   # keep only the part of a sound between two pitches
    n = len(x); F = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(F * g, n)
def noise(d, lo, hi): x = band(R.standard_normal(int(SR * d)), lo, hi); return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
def put(at, x, vol=1, pan=0):
    i = int(at * SR); x = x[: len(out) - i]; a = (pan + 1) * np.pi / 4; out[i:i + len(x), 0] += x * vol * np.cos(a); out[i:i + len(x), 1] += x * vol * np.sin(a)
def curve(d, pts): t = T(d); return np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
def thud(f, d=.18, click=.3): t = T(d); return np.sin(2 * np.pi * f * (t + .012 * (1 - np.exp(-t * 60)))) * np.exp(-t * 26) + click * noise(d, 900, 5000) * np.exp(-t * 130)
def bell(f, d=2.4): t = T(d); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in [(1, 1, 1.9), (2.01, .5, 3), (2.76, .35, 4.5), (5.4, .16, 9), (.5, .3, 1.5)]) * (1 - np.exp(-t * 900))
# rain, all through the wet part: loud outside, muffled inside, gone after 86-87.2
lvl = curve(LEN, [(0, 0), (3.6, 0), (4, 1), (11.95, 1), (12.02, .22), (26.9, .22), (27.9, .85), (31.95, .85), (32.02, .26), (43.9, .26), (44.1, .1), (57.9, .1), (58.1, .05), (69.9, .05), (70.1, .24), (83.95, .24), (84.02, 1), (86, .9), (87.3, 0), (96, 0)])
dull = curve(LEN, [(0, 0), (11.95, 0), (12.02, 1), (26.9, 1), (27.9, .2), (31.95, .2), (32.02, 1), (83.95, 1), (84.02, 0), (96, 0)])
for ch in (0, 1): out[:, ch] += lvl * (noise(LEN, 1400, 9000) * (1 - dull) * .034 + noise(LEN, 250, 1500) * (.026 + .05 * dull))
for _ in range(1500):   # single drops
    at = R.uniform(3.8, 87); v = lvl[int(at * SR)]
    if v > .15: f = R.uniform(900, 3200) * (1 - .5 * dull[int(at * SR)]); t = T(.03); put(at, np.sin(2 * np.pi * f * t * (1 + 2 * t)) * np.exp(-t * 190), .035 * v * R.uniform(.2, 1), R.uniform(-.9, .9))
# the train goes by in the first 2.8 seconds of shot two
t = T(3.6); e = np.clip(t / .25, 0, 1) * np.clip((3.3 - t) / .9, 0, 1); x = (noise(3.6, 40, 240) * .16 + noise(3.6, 300, 1600) * .035) * e; pan = np.clip(-1 + t / 1.4, -.7, .8); i = int(3.9 * SR); a = (pan + 1) * np.pi / 4; out[i:i + len(x), 0] += x * np.cos(a); out[i:i + len(x), 1] += x * np.sin(a)
for k in range(13):
    at = 4 + k * .226
    for j in (0, .075): put(at + j, thud(95, .12, .5), .16 * (1 - k / 18), -.6 + k * .1)
t = T(.95); w = sum(np.sin(2 * np.pi * f * (1 + .004 * np.sin(2 * np.pi * 5 * t)) * t) for f in (698.5, 880, 1046.5)) * np.clip(t / .06, 0, 1) * np.clip((.95 - t) / .3, 0, 1) + noise(.95, 1500, 5000) * .25 * np.clip((.95 - t) / .5, 0, 1); put(5.75, w, .022, .5)
def stamp(at, v=1): put(at, thud(82, .3, .5), .62 * v); put(at + .004, noise(.09, 300, 2600) * np.exp(-T(.09) * 60), .16 * v); put(at + .24, noise(.05, 1200, 6000) * np.exp(-T(.05) * 90), .035 * v)
stamp(22.1); stamp(93.1, 1.1)
for k in range(5): put(22.62 + k * .07, thud(420 + k * 30, .05, .9), .07, .15)   # the counter turns over
put(23, thud(300, .09, .8), .12, .15)
for k in range(4): put(26 + k * .5, bell(587.33), .075, 0)   # four o'clock
t = T(1); c = sum(np.sin(2 * np.pi * np.cumsum((70 + 34 * np.sin(np.pi * t)) * n) / SR) / n for n in range(1, 14)); put(27, band(c, 350, 2200) * np.sin(np.pi * t) ** .7 * (R.random(len(t)) > .02), .03); put(27, thud(160, .1, .8), .15); put(27.06, bell(1864.7, 1.1), .03, .3); put(27.24, bell(1864.7, .9), .018, .3)
def step(at, f, v, pan=0, wet=0): put(at, thud(f, .09, .55), v, pan); wet and put(at + .01, noise(.12, 1500, 7000) * np.exp(-T(.12) * 38), v * wet, pan)
for k in range(1, 24): step(44 + k * .5, 190 if k % 2 else 172, .11 + .012 * (k % 2), -.08 if k % 2 else .08)
for k in range(12): t = T(.05); put(44.75 + k, np.sin(2 * np.pi * (2300 + 300 * (k % 2)) * t) * np.exp(-t * 70), .008, .1)   # the lamp swings
t = T(1.4); sp = np.sin(np.pi * np.clip(t / 1.4, 0, 1)) ** .8; put(58.5, (noise(1.4, 120, 700) * .09 + noise(1.4, 900, 3000) * .02) * sp * (1 + .5 * np.sin(2 * np.pi * 23 * t)), 1); put(59.86, thud(110, .22, .4), .3)
for k in range(12): put(64 + k * .5, thud(1500 if k % 2 else 1150, .03, .8), .045, .25)   # a clock, while she thinks
put(70.12, thud(150, .16, .5), .24, -.1); put(70.2, thud(210, .1, .5), .1, -.1)
for k in range(1, 15): step(84 + k * .5, 120 if k % 2 else 108, .12, k * .045, .22 if k < 9 else .12)
for at, f, p in [(87.6, 3300, -.6), (87.78, 3700, -.6), (88.6, 2900, .5), (88.72, 3400, .5), (88.84, 3000, .5), (90.1, 3500, -.3), (90.25, 3900, -.3), (91.2, 3000, .6), (91.33, 3500, .6)]:   # birds, once it is dry
    t = T(.1); put(at, np.sin(2 * np.pi * (f * t + 2600 * t * t)) * np.sin(np.pi * t / .1) ** 2, .028, p)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
