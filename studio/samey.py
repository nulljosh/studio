"""How alike are repeated hits of the same drum? 1.00 = the same recording every time. uv run --with numpy samey.py notes.json wav [wav ...]"""
import json, subprocess, sys
import numpy as np
n = sorted(json.load(open(sys.argv[1]))); FS = 44100
for f in sys.argv[2:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); out = []
    for p, name in ((36, "kick"), (38, "snare"), (42, "hat"), (51, "ride")):
        hits = []
        for t, q, v in n:
            if q == p and v > 45 and not any(abs(t - u) < .09 and r != p for u, r, _ in n):
                i = int(t * FS); w = x[max(0, i - 600):i + 4400]
                if len(w) == 5000 and np.abs(w).max() > 1e-4: hits.append(w)
        s = []
        for a, b in zip(hits, hits[1:]):
            A, B = np.fft.rfft(a, 16384), np.fft.rfft(b, 16384); s.append(np.abs(np.fft.irfft(A * B.conj())).max() / np.sqrt((a * a).sum() * (b * b).sum()))
        if len(s) > 3: out.append(f"{name} {np.median(s):.2f} ({len(s)})")
    print(f.split("/")[-1], " ".join(out))
