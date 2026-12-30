"""Mix in, record out: bass you can hear on a phone, tone matched to finished records, then loudness.
uv run --with numpy master.py mix.wav out.mp3 "Title" "Album" [--classical]"""
import os, subprocess, sys
import numpy as np
from tone import WANT, EDGE, FS
src, out, title, album = sys.argv[1:5]
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "2", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
N = len(x); M = 1 << int(np.ceil(np.log2(N + 32768))); fr = np.fft.rfftfreq(M, 1 / FS)
def shape(sig, g): return np.stack([np.fft.irfft(np.fft.rfft(sig[:, c], M) * g, M)[:N] for c in range(sig.shape[1])], 1)
ramp = lambda lo, hi: np.clip((np.log2(np.maximum(fr, 1)) - np.log2(lo)) / (np.log2(hi) - np.log2(lo)), 0, 1)
low = shape(x.mean(1, keepdims=True), (1 - ramp(130, 220)) * ramp(24, 34)); r = np.sqrt((low ** 2).mean()) + 1e-9
dirt = np.tanh(2.2 * low / r / 1.4) + .35 * np.tanh(1.5 * low / r) ** 2; dirt = shape(dirt, ramp(75, 110) * (1 - ramp(420, 900))); dirt *= r / (np.sqrt((dirt ** 2).mean()) + 1e-9)
x = x + .55 * dirt  # overtones of the bass: the ear fills in the note below them
n = 16384; w = np.hanning(n); m = x.mean(1); fq = np.fft.rfftfreq(n, 1 / FS); P = np.zeros(len(fq)); blocks = [m[i:i + n] for i in range(0, N - n, n // 2)]; e = np.array([(b ** 2).mean() for b in blocks]); gate = e > e.max() * 10 ** -2.5
for b, g in zip(blocks, gate): P += (np.abs(np.fft.rfft(b * w)) ** 2 if g else 0)
c = 31.5 * 2 ** (np.arange(28) / 3); have = np.array([10 * np.log10(P[(fq >= f / 2 ** (1 / 6)) & (fq < f * 2 ** (1 / 6))].sum() + 1e-9) for f in c])
mid = [np.sqrt(a * z) for a, z in zip(EDGE, EDGE[1:])]; want = np.interp(np.log2(c), np.log2(mid), WANT)
if "--classical" in sys.argv: want = want + np.interp(np.log2(c), np.log2([31, 60, 120, 250, 4000, 16000]), [-14, -7, -2, 0, -1, -4])
ref = (c > 250) & (c < 1100); d = want - have; d -= d[ref].mean(); d = np.convolve(np.pad(d, 1, "edge"), [.25, .5, .25], "valid").clip(-14, 8); d[c < 38] = np.minimum(d[c < 38], -3)
# Only nudge. Matching the chart exactly took the warmth out and pushed dull recordings up 8 dB on top: Joshua heard it as "tinny" on every song.
full = d.copy(); d = .4 * d; body, bite, air = (c >= 80) & (c < 500), (c >= 1500) & (c < 6000), c >= 6000
d[body] = np.clip(.8 * full[body], -3, 1); d[bite] = np.minimum(.9 * full[bite] + .9, 3); d[air] = np.minimum(d[air], 2.5); d = np.convolve(np.pad(d, 1, "edge"), [.25, .5, .25], "valid"); d[c < 38] = -3
gain = 10 ** (np.interp(np.log2(np.maximum(fr, 1)), np.log2(c), d) / 20) * ramp(24, 32); y = shape(x, gain)
mono = shape(y.mean(1, keepdims=True), 1 - ramp(90, 150)); side = shape(y, ramp(90, 150)); y = side + mono  # bass down the middle
y *= .5 / (np.abs(y).max() + 1e-9)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", f"build/toned-{os.getpid()}.wav"], input=y.tobytes(), check=True)
print("tone moves, dB:", " ".join(f"{int(f)}:{v:+.0f}" for f, v in list(zip(c, d))[::3]))
print(subprocess.run(["./master.sh", f"build/toned-{os.getpid()}.wav", out, title, album], check=True, capture_output=True, text=True).stdout.strip().replace("\n", " | "))
os.remove(f"build/toned-{os.getpid()}.wav")
