"""Does it sound tinny? Compares a finished song with real bands' recordings. uv run --with numpy tinny.py song.mp3 ...
Three things make a mix tinny: little warmth (120-500 Hz) against the bite (2-6 kHz), a hard peak in the bite, and a tune that sits too high."""
import glob, json, os, subprocess, sys
import numpy as np
FS = 32000
def feel(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); n = 8192; w = np.hanning(n)
    e = np.array([(np.abs(np.fft.rfft(x[i:i + n] * w)) ** 2) for i in range(0, len(x) - n, n * 2)]); loud = e.sum(1) > np.median(e.sum(1)) * .25; P = e[loud].mean(0); fr = np.fft.rfftfreq(n, 1 / FS)
    b = lambda lo, hi: 10 * np.log10(P[(fr >= lo) & (fr < hi)].sum() + 1e-12); th = [b(f / 1.122, f * 1.122) for f in (1600, 2000, 2500, 3150, 4000, 5000)]; S = e[loud]; c = (S * fr).sum(1) / S.sum(1)
    return {"warmth": b(120, 500) - b(2000, 6000), "low end": b(40, 120) - b(300, 2000), "hard peak": max(th[i] - (th[i - 1] + th[i + 1]) / 2 for i in range(1, 5)), "centre Hz": float(np.median(c))}
if __name__ == "__main__":
    bank = "build/real-bands.json"; refs = sorted(glob.glob("/private/tmp/claude-502/s/360201384845/scratchpad/refs/*.mp3"))
    if not os.path.exists(bank): json.dump([feel(f) for f in refs], open(bank, "w"))
    R = json.load(open(bank)); lim = {k: (min(r[k] for r in R), float(np.median([r[k] for r in R])), max(r[k] for r in R)) for k in R[0]}
    print(f"{len(R)} real bands: " + ", ".join(f"{k} {a:.1f} to {z:.1f}" for k, (a, m, z) in lim.items()))
    fails = 0
    for f in sys.argv[1:]:
        v = feel(f); bad = [k for k, up in (("warmth", 0), ("low end", 0), ("hard peak", 1), ("centre Hz", 1)) if (v[k] > lim[k][2] if up else v[k] < lim[k][0])]
        dull = v["warmth"] > lim["warmth"][2] + 1
        fails += bool(bad or dull)
        print(("TINNY " + "+".join(bad) if bad else "MUFFLED" if dull else "ok   "), os.path.basename(f)[:44], " ".join(f"{k} {x:.1f}" for k, x in v.items()), flush=True)
    sys.exit(1 if fails else 0)
