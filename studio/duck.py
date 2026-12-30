"""Makes room, as a mix engineer does: the backing dips a little while the tune plays, and the bass dips under each kick drum.
uv run --with numpy duck.py stem-folder part part ...   (rewrites those stems in place; real.py makes them fresh each time)"""
import subprocess, sys
import numpy as np
FS = 44100; HOP = 220  # 5 ms
d, parts = sys.argv[1], sys.argv[2:]
def read(k): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{d}/{k}.wav", "-ac", "2", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def write(k, x): subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", f"{d}/{k}.wav"], input=x.astype(np.float32).tobytes(), check=True)
def follow(m, attack, release):
    """how busy a sound is, moment by moment, from 0 to 1"""
    r = np.sqrt(np.add.reduceat(m.astype(np.float64) ** 2, np.arange(0, len(m), HOP)) / HOP); top = np.percentile(r[r > r.max() * .02], 80) if r.max() > 0 else 1
    a, z = np.exp(-HOP / FS / attack), np.exp(-HOP / FS / release); e = 0.0; out = np.empty(len(r))
    for i, v in enumerate(np.clip(r / top, 0, 1)): e = v + (a if v > e else z) * (e - v); out[i] = e
    return out
def dip(k, e, db):
    x = read(k); g = 10 ** (-db * np.interp(np.arange(len(x)) / HOP, np.arange(len(e)), e, right=0) / 20); write(k, x * g[:, None]); return -20 * np.log10(g.mean())
said = []
tune = [k for k in ("ld", "so") if k in parts]; back = [k for k in parts if k not in ("ld", "so", "bv", "bs", "dr")]
if tune and back:
    t = [read(k).mean(1) for k in tune]; n = max(map(len, t)); e = follow(sum(np.pad(x, (0, n - len(x))) for x in t), .03, .35)
    said.append(f"backing dips {np.mean([dip(k, e, 2.0) for k in back]):.1f} dB on average under the tune")
if "dr" in parts and "bs" in parts:
    m = read("dr").mean(1); F = np.fft.rfft(m); f = np.fft.rfftfreq(len(m), 1 / FS); F[f > 110] = 0; e = follow(np.fft.irfft(F, len(m)), .004, .09)
    said.append(f"bass dips {dip('bs', e, 2.5):.1f} dB on average under the kick")
print("; ".join(said) or "nothing to make room for")
