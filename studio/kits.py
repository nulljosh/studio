"""Plays drums on Apple's studio-recorded Drum Kit Designer kits, straight from the recordings: every drum was hit at many strengths, and no two hits in a row use the same one.
uv run --with numpy kits.py "SoCal Kit" notes.json out.wav    notes: [[seconds, midi note, force 1-127], ...], or: kits.py --list "SoCal Kit" """
import collections, json, os, struct, subprocess, sys
import numpy as np
EXS = "/Library/Application Support/Logic/Sampler Instruments/03 Drums & Percussion/04 Drum Kit Designer/"; FS = 44100
def zones(name):
    b = open(EXS + ("" if "/" in name else "Drum Kit Designer/Stereo/") + name + ".exs", "rb").read(); i = 0; B = collections.defaultdict(list)
    while i + 84 <= len(b):
        sig, size, _ = struct.unpack("<III", b[i:i + 12]); B[(sig >> 24) & 15].append((b[i + 20:i + 84].split(b"\0")[0].decode("latin1"), b[i + 84:i + 84 + size])); i += 84 + size
    files = []
    for n, d in B[3]: parts = [x.decode("latin1") for x in d.split(b"\0") if len(x) > 12]; files.append(os.path.join(next(p for p in parts if p.startswith("/")), n))
    sg = lambda x: x - 256 if x > 127 else x; out = []
    for n, d in B[1]:
        start, end = struct.unpack("<II", d[12:20]); grp, smp = struct.unpack("<ii", d[88:96]); g = B[2][grp] if 0 <= grp < len(B[2]) else ("", b"\0" * 8)
        out.append(dict(key=(d[6], d[7]), vel=(d[9], d[10]), at=(start, end), file=files[smp], group=g[0], gain=sg(d[4]) + sg(g[1][0]), pan=sg(d[3])))
    for z in out:  # a long name is stored cut short, "Kit Snare_#001468.caf": the real file is "Kit Snare_consolidated.caf"
        if not os.path.exists(z["file"]) and "_#" in z["file"]: z["file"] = z["file"].rsplit("_#", 1)[0] + "_consolidated.caf"
    return out
def pick(zs, key): return [z for z in zs if z["key"][0] <= key <= z["key"][1]]
def load(name, keys):
    """only the recordings these notes can use, kept on disk so the next song is quick"""
    zs = [z for k in keys for z in pick(zones(name), k)]; os.makedirs("build/kits", exist_ok=True); got = {}
    for f in sorted({z["file"] for z in zs}):
        raw = f"build/kits/{os.path.basename(f)[:-4]}.s16"
        if not os.path.exists(raw): subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-f", "s16le", "-ac", "2", "-ar", str(FS), raw + ".part"], check=True); os.replace(raw + ".part", raw)
        got[f] = np.memmap(raw, np.int16, "r").reshape(-1, 2)
    return zs, got
NAME = {"Garage Kit": "Detroit Garage Kit", "Barn Kit": "Blue Ridge Kit"}; SAME = {35: 36, 50: 48, 45: 47, 41: 43, 53: 53}
HAND = {39: ("Claps", "tight", -2), 54: ("Tambourine", "hit", -3), 70: ("Shaker", "", -4), 56: ("Cowbell", "open", -4), 75: ("Sticks", "", -4)}
CHOKE = {42: 1, 44: 1, 46: 1}
def play(name, notes, length, bpm=100, seed=5):
    rnd = np.random.default_rng(seed); notes = sorted((t, SAME.get(p, p), v) for t, p, v in notes); keys = sorted({p for _, p, _ in notes}); name = NAME.get(name, name); zs, wav = load(name, [k for k in keys if k not in HAND]); by = {k: pick(zs, k) for k in keys}
    for k in set(keys) & set(HAND):  # hand percussion comes from its own recordings, taken near this tempo
        what, word, db = HAND[k]; z2, w2 = load(f"Drum Kit Designer {what}/Stereo/AP v1 {what}", [k]); wav.update(w2); z2 = [z for z in z2 if word in z["group"]] or z2
        tempo = min((60, 100, 140), key=lambda x: abs(x - bpm)); by[k] = [{**z, "gain": z["gain"] + db} for z in ([z for z in z2 if f"tempo{tempo}" in z["group"]] or z2)]
    miss = [k for k in keys if not by[k]]
    y = np.zeros((int(length * FS) + FS, 2), np.float32); last = {}; turn = {}; ring = {}; used = collections.Counter()
    for t, p, v in notes:
        if p in miss: continue
        fit = [z for z in by[p] if z["vel"][0] <= v <= z["vel"][1]] or [min(by[p], key=lambda z: abs(sum(z["vel"]) / 2 - v))]
        if p == 70: way = "Forward" if turn.get(p) else "Backward"; turn[p] = not turn.get(p); fit = [z for z in fit if way in z["group"]] or fit  # a shaker goes out and back
        fresh = [z for z in fit if z["at"] != last.get(p)]
        if not fresh:  # one recording at this force: borrow the neighbour just above or below, as a hand would
            near = sorted((z for z in by[p] if z["at"] != last.get(p)), key=lambda z: abs(sum(z["vel"]) / 2 - v))[:2]; fresh = near or fit
        z = fresh[rnd.integers(len(fresh))]; last[p] = z["at"]; used[p, z["at"]] += 1; a, b = z["at"]; x = wav[z["file"]][a:b].astype(np.float32) / 32768
        x = x * 10 ** (z["gain"] / 20) * (v / 127) ** .8; i = int(t * FS)
        if CHOKE.get(p) and 1 in ring:  # a closed hat shuts the open one
            j, e = ring[1]; k = min(int(.03 * FS), e - i)
            if j < i and k > 0: y[i:i + k] -= tail[i - j:i - j + k] * np.linspace(0, 1, k)[:, None]; y[i + k:e] -= tail[i - j + k:e - j]
        e = min(i + len(x), len(y)); y[i:e] += x[:e - i]
        if CHOKE.get(p): ring[1] = (i, e); tail = x[:e - i]
    return y, miss, used
if __name__ == "__main__":
    if sys.argv[1] == "--list":
        zs = zones(sys.argv[2])
        for k in range(24, 100):
            p = pick(zs, k)
            if p: v = 100; print(k, len(p), "recordings,", sum(z["vel"][0] <= v <= z["vel"][1] for z in p), "at force 100,", sorted({z["group"] for z in p})[:3], "gain", {z["gain"] for z in p if z["vel"][1] > 90})
    else:
        n = json.load(open(sys.argv[2])); y, miss, used = play(sys.argv[1], n, max(t for t, *_ in n) + 4); y *= min(1, .9 / np.abs(y).max())
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", sys.argv[3]], input=y.astype(np.float32).tobytes(), check=True)
        c = collections.Counter(p for p, _ in used); print(f"{len(n)} hits from {len(used)} recordings {dict(c)}" + (f", no sound for {miss}" if miss else ""))
