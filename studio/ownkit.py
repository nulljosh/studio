"""Lays our own drums (made from sine waves and noise, no samples) over a GarageBand export, hit for hit with the score.
uv run --with numpy ownkit.py song band.wav out.wav"""
import importlib, random, subprocess, sys
import numpy as np
sys.path.insert(0, "songs"); import drums as D
from drums import FS, R, T, band, j
from human import human
def clank(v): t = T(.35); p = j(612, .02); return sum(np.sin(2 * np.pi * p * r * t) * np.exp(-t * q) for r, q in ((1, 14), (1.53, 19), (2.31, 26), (3.77, 40))) / 3 * v
def bottle(v): t = T(.16); return np.sin(2 * np.pi * np.cumsum(j(980) * (1 + .25 * np.exp(-t * 60))) / FS) * np.exp(-t * 34) * v
def snap(v): t = T(.12); return band(R.normal(size=len(t)), 1500, 4200) * (np.exp(-t * 90) + .3 * np.exp(-(t - .012) ** 2 * 60000)) * v
D.KIT.update({"A": (clank, .3, -.45), "B": (bottle, .26, .5), "N": (snap, .5, -.3), "2": (lambda v: D.tom(v, 128), .42, -.3), "3": (lambda v: D.tom(v, 66), .55, .1)})
MAP = {36: "K", 38: "S", 39: "L", 37: "X", 42: "H", 46: "O", 44: "H", 49: "C", 57: "C", 50: "2", 47: "1", 43: "3", 53: "B", 54: "A", 70: "N", 51: "H"}
read = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(FS), "-f", "f64le", "-"], capture_output=True, check=True).stdout, np.float64).reshape(-1, 2).copy()
def lay(n, wav, out, over=1.5):
    """over: how many dB our kit sits above the rest of the band where both play"""
    s = importlib.import_module(n).s; over = getattr(s, "drums_over", over); human(s); x = read(wav); L = len(x) / FS
    hits = [(s.sec_of(t), MAP[p], (v / 112) ** 1.35) for k, t, d, p, v in s.ev if k == "dr"]; y = D.play(hits, L)[:len(x)]
    y = .8 * y + .3 * np.tanh(3.5 * y); h = FS // 2; e = lambda a: (a[:len(a) // h * h].reshape(-1, h, 2) ** 2).mean((1, 2)); a, b = e(x[:len(y)]), e(y); on = b > b.max() * .05
    g = np.sqrt(np.median(a[on]) / np.median(b[on])) * 10 ** ((over - 3) / 20); duck = np.ones(len(x))
    for t, k, v in hits:
        if k == "K": i = int(t * FS); m = min(int(.11 * FS), len(duck) - i); duck[i:i + m] = np.minimum(duck[i:i + m], np.linspace(1 - .45 * min(1, v), 1, m)) if m > 0 else 1
    z = x * duck[:, None]; z[:len(y)] += g * y; z *= min(1, .98 / np.abs(z).max())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", out], input=z.tobytes(), check=True); return f"{len(hits)} drum hits of our own, {20 * np.log10(g):+.1f} dB"
if __name__ == "__main__": print(lay(*sys.argv[1:4]))
