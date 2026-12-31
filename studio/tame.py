"""Turns down one hard spot in the bite (1.6-5 kHz), if the mix has one: uv run --with numpy tame.py mix.wav. Uses the same measure as tinny.py, so a small cut here is the one it would ask for."""
import os, subprocess, sys
import numpy as np
from tinny import FS
F = (1600, 2000, 2500, 3150, 4000, 5000); f = sys.argv[1]; LIMIT = 1.6  # tinny.py stops at 2.1
def bands():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); n = 8192; w = np.hanning(n)
    e = np.array([np.abs(np.fft.rfft(x[i:i + n] * w)) ** 2 for i in range(0, len(x) - n, n * 2)]); P = e[e.sum(1) > np.median(e.sum(1)) * .25].mean(0); fr = np.fft.rfftfreq(n, 1 / FS)
    return [10 * np.log10(P[(fr >= c / 1.122) & (fr < c * 1.122)].sum() + 1e-12) for c in F]
cuts = []
for _ in range(4):
    b = bands(); hard = [b[i] - (b[i - 1] + b[i + 1]) / 2 for i in range(1, 5)]; i = int(np.argmax(hard))
    if hard[i] <= LIMIT: break
    g = min(6, (hard[i] - LIMIT) * 1.25 + .3); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-af", f"equalizer=f={F[i + 1]}:t=o:w=.45:g=-{g:.2f}", "-c:a", "pcm_f32le", f + ".tame.wav"], check=True); os.replace(f + ".tame.wav", f); cuts.append(f"{F[i + 1]} Hz -{g:.1f} dB")
print("tamed: " + (", ".join(cuts) or "nothing to do"))
