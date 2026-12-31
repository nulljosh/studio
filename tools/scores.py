"""Writes web/scores/<id>.json for every song on the site: the score in beats, with its chords and sections. The apps open these as projects and learn an artist's style from them. python3 tools/scores.py"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(f"{HERE}/studio"); sys.path[:0] = ["songs", "."]; OUT = f"{HERE}/web/scores"; os.makedirs(OUT, exist_ok=True); T = 96   # ticks in a beat
ids = [x["id"] for x in json.load(open(f"{HERE}/web/songs/index.json"))]
for n in ids:
    s = importlib.import_module(n).s; seen = [t["kind"] for t in json.load(open(f"{HERE}/web/songs/{n}.json"))["tracks"]]; tracks = []
    for k, t in s.tracks.items():
        ns = sorted([round(b * T), max(3, round(d * T)), p, v] for kk, b, d, p, v in s.ev if kk == k)
        if ns: tracks.append({"name": t["name"], "gm": t["gm"], "pan": round(float(t["pan"]), 2), "mix": round(float(t["mix"]), 1), "notes": [x for y in ns for x in y]})
    assert len(tracks) == len(seen), n
    for t, k in zip(tracks, seen): t["kind"] = k
    chords = [{"start": round(t * T), "length": round(d * T), "root": pcs[0], "bass": b, "mask": sum({1 << ((x - pcs[0]) % 12) for x in pcs})} for t, d, _, pcs, b in s.chords]
    json.dump({"id": n, "bpm": s.bpm, "meter": s.m, "parts": [{"name": name, "start": round(t0 * T), "bars": bars} for t0, bars, name, _ in s.secs], "chords": chords, "tracks": tracks}, open(f"{OUT}/{n}.json", "w"), separators=(",", ":"))
for f in os.listdir(OUT):
    if f[:-5] not in ids: os.remove(f"{OUT}/{f}")
print(len(ids), "scores")
