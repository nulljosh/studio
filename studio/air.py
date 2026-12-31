"""Opens up a mix that is darker than any real band's: air.py mix.wav [least dB]. Adds only as much top as it needs, 14 dB at most, so tinny.py doesn't call it muffled."""
import json, os, subprocess, sys
from tinny import feel
f, least = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 0
most = max(r["warmth"] for r in json.load(open("build/real-bands.json"))) - 1.5
def shelf(g):
    o = f + ".air.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-af", f"treble=g={g:.1f}:f=2600:width_type=q:width=0.7", "-c:a", "pcm_f32le", o], check=True); return o
g, was = least, feel(f)["warmth"]; g = max(g, min(14, was - most)) if was > most else g
if g <= 0: print(f"air: bright enough ({was:.1f})"); sys.exit()
for _ in range(3):
    o = shelf(g); now = feel(o)["warmth"]
    if now <= most or g >= 14: break
    g = min(14, g + (now - most) * 1.3 + .3)
os.replace(o, f); print(f"air: +{g:.1f} dB of top, warmth {was:.1f} -> {now:.1f}")
