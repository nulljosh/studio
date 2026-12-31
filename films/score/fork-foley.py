"""Every sound effect in The Tuner, made from noise and sine waves: uv run --with numpy python3 score/fork-foley.py out.wav"""
import sys, wave
import numpy as np
SR, LEN = 44100, 96; R = np.random.default_rng(93); out = np.zeros((SR * LEN, 2))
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
def wind(a, z, v, f=1):   # air over flat ground, rising and falling
    d = z - a; t = T(d); g = .55 + .45 * np.sin(2 * np.pi * .11 * f * t + a)
    for ch in (0, 1): i = int(a * SR); x = (noise(d, 140, 700) + .35 * noise(d, 700, 2200)) * v * g * np.clip(t / .3, 0, 1) * np.clip((d - t) / .15, 0, 1); out[i:i + len(x), ch] += x
def crunch(at, v): t = T(.22); put(at, noise(.22, 700, 4200) * np.exp(-t * 20) * (.5 + .5 * R.random(len(t))), v); put(at, thud(70, .2, .2), v * 1.6)
def fork(at, d, f, v, k=.3, pan=0): t = T(d); put(at, (np.sin(2 * np.pi * f * t) + .22 * np.sin(2 * np.pi * f * 6.27 * t) * np.exp(-t * 6)) * np.exp(-t * k) * np.clip(t * 200, 0, 1) * np.clip((d - t) / .4, 0, 1), v, pan)
def swell(at, d, f, v, pan=0): t = T(d); put(at, sum(np.sin(2 * np.pi * f * n * t * (1 + .0007 * n)) / n ** 1.5 for n in (1, 2, 3, 4, 5)) * np.clip(t / .7, 0, 1) * np.clip((d - t) / 2.5, 0, 1) * (.8 + .2 * np.sin(2 * np.pi * 3.1 * t)), v, pan)
wind(0, 24, .05); wind(24, 32, .028); wind(32, 40, .03)
for k in np.arange(1, 12, .98): crunch(k, .022)
for k in (12.2, 13.2, 14.2, 15.2): crunch(k, .2)
rumble(16, 8, .13)
for a, z in ((25.4, 26.9), (81.4, 83.3)): put(a, thud(1500, .03, .8), .07); bed(a, z, 900, 2600, .02, .03); put(z, thud(1300, .03, .8), .06)
# a very heavy door
rumble(32.8, 3, .2); creak(33, 2.3, 46, 62, .1); put(35.5, thud(44, 1.2, .3), .4)
bed(40, 64, 50, 260, .03, .5)
for k in range(12): put(40.4 + k, thud(190, .3, .6), .06, -.4 + k * .06); put(40.62 + k, thud(170, .3, .3), .018, .4)
flap(48.8, .2); flap(49.1, .1); creak(49.1, 1, 160, 240, .03); whoosh(52.3, .5, .05, 900, 5000)
# the note, and the world's answer to it
put(58, thud(900, .05, .6), .16); fork(58, 6.2, 440, .2, .28)
put(64.3, thud(40, 2.5, .2), .6); swell(64.3, 11.6, 55, .2); swell(64.5, 11.4, 110, .12)
for i, (f, p) in enumerate(((220, -.6), (146.8, .5), (277.2, -.3), (329.6, .7), (220, .2), (440, -.8), (369.99, .4), (554.4, -.1), (293.7, .8), (659.3, -.5))): swell(66.5 + i * .5, 9.4 - i * .5, f, .034, p)
whoosh(64.3, 5, .09, 160, 1800); wind(64, 80, .03); wind(80, 88, .02); wind(88, 96, .045)
fork(86, 2, 436, .03, .8)
for k in np.arange(88.6, 95, .98): crunch(k, .03)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes()); w.close(); print("sound effects ok, loudest", round(float(np.abs(out).max()), 2))
