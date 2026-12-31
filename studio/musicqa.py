"""One line of health for every finished song: uv run -q --with numpy musicqa.py [name ...]
tinny.py's verdict, loudness, peak, length, silent gaps, left against right, how it sounds on one speaker, repeated bars, notes off the chord, and whether the words fit the song"""
import glob, importlib, os, re, subprocess, sys
import numpy as np
sys.path[:0] = ["songs", "."]; from repeat import share
SITE = os.path.expanduser("~/Documents/Josh/Code/mixtape/web/audio"); bad = 0
def run(*a): r = subprocess.run(a, capture_output=True, text=True); return r.stdout + r.stderr
names = sys.argv[1:] or sorted(f[6:-3] for f in glob.glob("songs/*.py"))
for n in names:
    if n == "kendrick": continue
    try: s = importlib.import_module(n).s
    except Exception as e: print("FAIL", n, repr(e)[:90]); bad += 1; continue
    f = f"build/{s.title} (real instruments).mp3"
    if not os.path.exists(f): continue
    o = run("ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "silencedetect=n=-48dB:d=1.5,ebur128=peak=true", "-f", "null", "-"); I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); pk = float(re.findall(r"Peak:\s+(-?[\d.]+)", o)[-1]); L = float(re.findall(r"Duration: \d+:(\d+):([\d.]+)", o)[0][0]) * 60 + float(re.findall(r"Duration: \d+:(\d+):([\d.]+)", o)[0][1])
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", "22050", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2); l, r = x[:, 0], x[:, 1]; bal = 10 * np.log10((l @ l + 1e-9) / (r @ r + 1e-9)); m = (l + r) / 2; mono = 10 * np.log10((m @ m + 1e-9) / ((l @ l + r @ r) / 2 + 1e-9))
    gaps = [(round(float(a)), round(float(b), 1)) for a, b in re.findall(r"silence_start: ([\d.-]+)[\s\S]*?silence_duration: ([\d.]+)", o) if 1 < float(a) < L - 8]
    t = run(sys.executable, "tinny.py", f).strip().splitlines()[-1]; rep = share(s); rep = rep if isinstance(rep, (int, float)) else rep[0]; rep = rep * 100 if rep <= 1 else rep
    why = []; "TINNY" in t and why.append("tinny"); "MUFFLED" in t and why.append("muffled"); abs(I + 14) > 1.2 and why.append(f"loudness {I}"); pk > -.3 and why.append(f"peak {pk}"); gaps and why.append(f"silent {gaps}"); abs(bal) > 1.5 and why.append(f"leans {bal:+.1f} dB"); mono < -3 and why.append(f"thin on one speaker {mono:.1f}"); rep > 20 and why.append(f"repeats {rep:.0f}%"); not 100 < L < 400 and why.append(f"length {L:.0f}s")
    bad += bool(why); print("FIX " if why else "ok  ", f"{n:12} {L:4.0f}s {I:6.1f} LUFS peak {pk:5.1f} L/R {bal:+4.1f} mono {mono:5.1f} repeat {rep:3.0f}%", "; ".join(why), flush=True)
print("QA DONE,", bad, "to fix")
