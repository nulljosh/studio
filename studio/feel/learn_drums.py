"""Measures how real drummers sit against the click and how hard they hit each beat, by style: python3 learn_drums.py <groove folder> out.json
Source: Groove MIDI Dataset (Google Magenta), CC BY 4.0. Only averages are kept, no beats."""
import sys, csv, json, os
import mido, numpy as np
from collections import defaultdict
root, out = sys.argv[1:3]
KIND = {36: "K", 38: "S", 40: "S", 37: "S", 42: "H", 22: "H", 44: "H", 46: "O", 26: "O", 51: "R", 59: "R", 53: "R", 48: "T", 50: "T", 45: "T", 47: "T", 43: "T", 58: "T"}
rows = [r for r in csv.DictReader(open(f"{root}/info.csv")) if r["beat_type"] == "beat" and r["time_signature"] == "4-4" and float(r["duration"]) > 12]
data = defaultdict(lambda: defaultdict(list)); chain = defaultdict(list); hv = defaultdict(list); takes = defaultdict(int)
for r in rows:
    st = r["style"].split("/")[0]; bpm = float(r["bpm"]); m = mido.MidiFile(f"{root}/{r['midi_filename']}"); t = 0; hits = []
    for e in mido.merge_tracks(m.tracks):
        t += e.time
        if e.type == "note_on" and e.velocity and e.note in KIND: hits.append((t / m.ticks_per_beat * 4, KIND[e.note], e.velocity))
    if len(hits) < 60: continue
    ms = 60000 / bpm / 4; dev = [(round(q), (q - round(q)) * ms, k, v) for q, k, v in hits]
    mid = np.median([d for q, d, k, v in dev if q % 4 == 0]); top = {k: np.percentile([v for *_, kk, v in dev if kk == k], 85) for k in {x[2] for x in dev}}; takes[st] += 1
    seq = defaultdict(list)
    for q, d, k, v in dev: data[st][k, q % 16].append((d - mid, v / top[k])); seq[k].append((d - mid, v / top[k], q % 16))
    for k, xs in seq.items():
        if len(xs) > 40:
            mu = defaultdict(list); [mu[p].append((d, v)) for d, v, p in xs]; a = np.array([(d - np.mean([z[0] for z in mu[p]]), v - np.mean([z[1] for z in mu[p]])) for d, v, p in xs])
            if a.std(0).min() > 0: chain[k].append([np.corrcoef(a[:-1, i], a[1:, i])[0, 1] for i in (0, 1)]); hv[k].append(np.corrcoef(a[:, 0], a[:, 1])[0, 1])
feel = {}
for st, tab in data.items():
    if takes[st] < 8: continue
    feel[st] = {k: [None] * 16 for k in "KSHORT"}
    for (k, p), xs in tab.items():
        if len(xs) >= 12: d, v = np.array(xs).T; feel[st][k][p] = [round(float(np.median(d)), 1), round(float(np.percentile(d, 75) - np.percentile(d, 25)) / 1.35, 1), round(float(np.mean(v)), 2), round(float(np.std(v)), 2), len(xs)]
feel["memory"] = {k: [round(float(x), 2) for x in np.nanmean(c, 0)] for k, c in chain.items()}; feel["takes"] = dict(takes)
json.dump(feel, open(out, "w"), separators=(",", ":"))
print("takes", dict(takes)); print("memory (time, force)", feel["memory"])
for st in ("rock", "funk", "hiphop", "soul", "jazz"):
    for k in "KSH": print(f"{st:7}{k} ms ", " ".join(f"{x[0]:5.0f}" if x else "    ." for x in feel[st][k])); print(f"{'':8} hit", " ".join(f"{x[2]:5.2f}" if x else "    ." for x in feel[st][k]))
print("spread ms", {st: {k: round(float(np.median([x[1] for x in feel[st][k] if x] or [0])), 1) for k in "KSH"} for st in feel if st not in ("memory", "takes")})
