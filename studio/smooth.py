"""Takes the whistle out of one recorded part: measures it, and evens its treble to a gentle downward slope like a real guitar's. uv run --with numpy smooth.py in.wav out.wav"""
import subprocess, sys
import numpy as np
FS = 44100; src, out = sys.argv[1:3]  # a third word, cut: only take away, for a sax or a vibraphone
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "2", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
n = 8192; w = np.hanning(n); m = x.mean(1); e = np.array([np.abs(np.fft.rfft(m[i:i + n] * w)) ** 2 for i in range(0, len(m) - n, n)]); s = e.sum(1); P = e[s > s.max() * .02].mean(0); fr = np.fft.rfftfreq(n, 1 / FS)
c = 1000 * 2 ** (np.arange(0, 18) / 6); lev = lambda f, k=1.09: 10 * np.log10(P[(fr >= f / k) & (fr < f * k)].sum() + 1e-15)
have = np.array([lev(f) for f in c]); base = np.mean([lev(f) for f in (630, 700, 800, 900, 1000, 1120, 1250)]); want = base - 2 - 5.0 * np.log2(c / 1000) - 2.0 * np.maximum(0, np.log2(c / 4000)) * 3
g = np.clip(want - have, -14, 0 if 'cut' in sys.argv[3:] else 7); g = np.convolve(np.pad(g, 1, "edge"), [.2, .6, .2], "valid"); g[0] *= .5
M = 1 << int(np.ceil(np.log2(len(x) + 8192))); F = np.fft.rfftfreq(M, 1 / FS); gain = 10 ** (np.interp(np.log2(np.maximum(F, 1)), np.log2(np.r_[800, c, 9000]), np.r_[0, g, min(0, g[-1])]) / 20)
y = np.stack([np.fft.irfft(np.fft.rfft(x[:, k], M) * gain, M)[:len(x)] for k in (0, 1)], 1)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", out], input=y.tobytes(), check=True)
print("smoothed, dB:", " ".join(f"{int(f)}:{v:+.0f}" for f, v in list(zip(c, g))[::2]))
