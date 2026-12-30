"""Tone of a mix: energy per octave band next to what finished records average. uv run --with numpy tone.py file ..."""
import subprocess, sys
import numpy as np
FS = 44100; EDGE = [30, 60, 120, 250, 500, 1000, 2000, 4000, 8000, 16000]
# my own guess, corrected against four real bands' recordings (compare.py), dB per octave band next to the 500-1000 band
WANT = [1.0, 5.5, 4.0, 2.5, 0.0, -2.5, -5.5, -9.0, -15.0]
def bands(f, a=None, d=None):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *(["-ss", str(a), "-t", str(d)] if d else []), "-i", f, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    n = 16384; w = np.hanning(n); P = np.zeros(n // 2 + 1); k = 0
    for i in range(0, len(x) - n, n // 2): P += np.abs(np.fft.rfft(x[i:i + n] * w)) ** 2; k += 1
    fr = np.fft.rfftfreq(n, 1 / FS); e = [10 * np.log10(P[(fr >= lo) & (fr < hi)].sum() / k + 1e-12) for lo, hi in zip(EDGE, EDGE[1:])]
    return np.array(e) - e[4], P / k, fr
if __name__ == "__main__":
    print("band      ", *[f"{lo:>6}" for lo in EDGE[:-1]]); print("records   ", *[f"{v:6.1f}" for v in WANT])
    for f in sys.argv[1:]:
        b, P, fr = bands(f); print(f.split("/")[-1][:28]); print("  this    ", *[f"{v:6.1f}" for v in b]); print("  off by  ", *[f"{v - t:+6.1f}" for v, t in zip(b, WANT)])
        lo = (fr > 25) & (fr < 200); top = fr[lo][np.argsort(P[lo])[-6:]]; print("  strongest lows, Hz:", sorted(round(float(v)) for v in top))
