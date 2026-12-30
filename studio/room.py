"""Puts a finished GarageBand export in a real room, on tape. Next to real bands our exports are too empty between notes, and the treble and bass jump about too much (compare.py).
uv run --with numpy room.py band.wav out.wav [amount 1.0]"""
import glob, subprocess, sys
import numpy as np
FS = 44100; IR = "/Library/Audio/Impulse Responses/Apple/"
read = lambda f, ch=2: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", str(ch), "-ar", str(FS), "-f", "f64le", "-"], capture_output=True, check=True).stdout, np.float64).reshape(-1, ch).copy()
def eq(x, lo=None, hi=None, bell=()):
    M = 1 << int(np.ceil(np.log2(len(x) + 8192))); f = np.fft.rfftfreq(M, 1 / FS); g = np.ones(len(f))
    if lo: g /= (1 + (lo / np.maximum(f, 1)) ** 4) ** .5
    if hi: g /= (1 + (f / hi) ** 4) ** .5
    for c, db, w in bell: g *= 10 ** (db / 20 * np.exp(-(np.log2(np.maximum(f, 1) / c) / w) ** 2))
    return np.stack([np.fft.irfft(np.fft.rfft(x[:, c], M) * g, M)[:len(x)] for c in range(x.shape[1])], 1)
def conv(x, h):
    m = 1 << int(np.ceil(np.log2(len(x) + len(h)))); return np.stack([np.fft.irfft(np.fft.rfft(x[:, c], m) * np.fft.rfft(h[:, c], m), m)[:len(x)] for c in range(2)], 1)
rms = lambda a: np.sqrt((a ** 2).mean()) + 1e-12
def ir(path, secs):
    h = read(path)[:int(secs * FS)]; k = int(np.argmax(np.abs(h).max(1))); h = h[max(0, k - 20):]; h[:int(.004 * FS)] *= 0  # keep the room, drop the direct sound
    h *= np.minimum(1, np.linspace(6, 0, len(h)))[:, None]
    if rms(h[:, 0] - h[:, 1]) < .1 * rms(h): h[:, 1] = np.roll(h[:, 1], 311)  # a mono space gets two ears
    return h / np.sqrt((h ** 2).sum(0).mean())
def place(src, out, amount=1.0, small=None, plate=None):
    x = read(src); n = len(x); r = np.random.default_rng(4)
    m, s = x.mean(1, keepdims=True), (x - x.mean(1, keepdims=True)); s = s + (10 ** (1.0 * amount / 20) - 1) * eq(s, lo=220); x = m + s  # pull the sides apart, leave the bass alone
    send = eq(x, lo=170, hi=6500); room = eq(conv(send, ir(small, 1.1)), lo=140, hi=7000); halo = eq(conv(np.roll(send, int(.022 * FS), 0), ir(plate, 2.4)), lo=320, hi=5200)
    b = rms(x); y = x + room * (b / rms(room)) * 10 ** ((-9.0 + 3 * (amount - 1)) / 20) + halo * (b / rms(halo)) * 10 ** ((-16 + 3 * (amount - 1)) / 20)
    y = even(y)
    # tape: speed drifts a hair, peaks round off, the very top softens as it gets louder
    t = np.arange(n) / FS; slow = np.convolve(r.normal(size=n // 4410 + 40), np.hanning(21), "same"); slow = np.interp(t, np.arange(len(slow)) * .1, slow / np.abs(slow).max()); shift = (.00055 * np.sin(2 * np.pi * .55 * t) + .0009 * slow + .000035 * np.sin(2 * np.pi * 6.3 * t)) * FS * .5; at = np.clip(np.arange(n) + shift, 0, n - 1)
    y = np.stack([np.interp(at, np.arange(n), y[:, c]) for c in range(2)], 1); p = np.percentile(np.abs(y), 99.8); y = np.tanh(1.25 * y / p + .06) - np.tanh(.06); y = eq(y, lo=26, hi=15500, bell=((3300, -1.8, .7), (240, 1.0, .8)))
    hiss = eq(r.normal(size=(n, 2)), lo=300, hi=9000); on = np.convolve((np.abs(x).max(1) > 1e-4).astype(float)[::441], np.ones(60) / 60, "same"); y += hiss / rms(hiss) * rms(y) * 10 ** (-50 / 20) * np.interp(np.arange(n), np.arange(len(on)) * 441, on)[:, None]
    y *= .7 / np.abs(y).max(); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", out], input=y.tobytes(), check=True)
    w = lambda a: 10 * np.log10(((a[:, 0] - a[:, 1]) ** 2).mean() / ((a[:, 0] + a[:, 1]) ** 2).mean() + 1e-12); return f"width {w(read(src)):.1f} -> {w(y):.1f} dB"
def even(x):
    "Steadies the bass and the treble the way a mix engineer's compressors do. Quiet passages are left quiet."
    lo = eq(x, hi=170); hi = eq(x, lo=1500); mid = x - lo - hi; h = 441
    def hold(b, k, ms):
        e = np.sqrt((b[:len(b) // h * h] ** 2).mean(1).reshape(-1, h).mean(1)) + 1e-9; w = np.hanning(ms // 10 + 2); e = np.convolve(e, w / w.sum(), "same"); ref = np.median(e[e > e.max() * .03])
        g = np.clip(-k * 20 * np.log10(e / ref), -7, 5) * np.clip((20 * np.log10(e / ref) + 30) / 12, 0, 1); return b * 10 ** (np.interp(np.arange(len(b)), np.arange(len(g)) * h + h / 2, g) / 20)[:, None]
    return hold(lo, .4, 120) + mid + hold(hi, .45, 70)
def pick(sub, *words):
    f = sorted(glob.glob(IR + sub + "/**/*.*", recursive=True)); return next((x for w in words for x in f if w.lower() in x.lower()), f[0])
if __name__ == "__main__":
    a = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; sm = pick("03 Small Spaces/01 Rooms", "Wooden Studio", "Wooden Room"); pl = pick("02 Medium Spaces/03 Plate Reverbs", "Golden Era", "Soft Plate"); print(place(sys.argv[1], sys.argv[2], a, sm, pl), "|", sm.split("/")[-1], "|", pl.split("/")[-1])
