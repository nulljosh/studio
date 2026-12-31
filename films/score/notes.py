"""python3 score/notes.py umbrellas: writes the notes of a film's score for the page to draw"""
import json, os, runpy, sys
n = sys.argv[1]; here = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s = runpy.run_path(f"{here}/score/{n}.py", run_name="notes")["s"]
COL = {"lo": "#7d8fb3", "ld": "#c93b26", "mb": "#d0567a", "gl": "#c98a10", "mr": "#a85d3a", "hp": "#7a8f1f", "pz": "#2f7a55", "cl": "#1f7075", "bn": "#2b6fb3", "bl": "#4a86c8", "tu": "#20304f", "st": "#5b7f95", "g2": "#a0522d", "bs": "#20304f", "or": "#c98a10", "vb": "#1f7075", "tp": "#d0567a", "dr": "#5b6472"}; HEARD = ["ld", "g2", "tp", "or", "vb", "bs", "dr"]; out = []
for k, t in sorted(s.tracks.items(), key=lambda x: HEARD.index(x[0]) if n == 'lid' else 0):
    ns = sorted((round(s.sec_of(max(0, a)) * 100), max(4, round((s.sec_of(a + d) - s.sec_of(a)) * 100)), p) for i, a, d, p, v in s.ev if i == k)
    if ns: out.append(dict(name=t["name"].replace("Bassoon, long notes", "Bassoon, slow"), colour=COL[k], lo=min(x[2] for x in ns), hi=max(x[2] for x in ns), notes=[y for x in ns for y in x]))
json.dump(dict(tracks=out), open(f"{here}/web/audio/{n}.json", "w"), separators=(",", ":")); print(len(out), "instruments", sum(len(t["notes"]) // 3 for t in out), "notes")
