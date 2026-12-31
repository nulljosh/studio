"""Samples our own songs the way soul records get sampled: no drums, pitched up, cut into pieces and played back in a new order, with the crackle of the record.
In a score: s.record = dict(song="marvin", up=3, cuts=[(section, "0:8:A0.0 8:8:A2.0r | ...", "low" or "open", dB, tune or not)]); a cut is step:length:where, where = part letter, bar, beat.
r plays it backwards. note_in(s) puts the cuts in the score so they show in GarageBand and on the site; stem(s, out, length) makes the sound."""
import importlib, os, re, subprocess
try: import numpy as np
except ImportError: np = None  # only the sound needs it, not the score
FS = 44100; NOTE = "C Db D Eb E F Gb G Ab A Bb B".split()
def source(name): s = importlib.import_module(name).s; return s
def parse(s):
    r = s.record; o = source(r["song"]); starts = r["parts"]; start = {n: t for t, n, *_ in [(x[0], x[2]) for x in s.secs]}; out = []
    for name, pat, tone, db, tune in r["cuts"]:
        for i, bar in enumerate(pat.split("|")):
            for tok in bar.split():
                q, l, w = tok.split(":"); part, b, beat, flag = re.match(r"([A-Z])(\d+)\.([\d.]+?)(r?)$", w).groups(); out.append(dict(t=start[name] + i * s.m + float(q) / 4, d=float(l) / 4, src=(starts[part] + int(b)) * o.m + float(beat), back=flag == "r", tone=tone, db=db, tune=tune, sec=name, bar=i))
    return o, out
def chord_at(o, t): return next(c for c in reversed(o.chords) if c[0] <= t + 1e-6)
def note_in(s):
    o, cuts = parse(s); up = s.record["up"]; odd = []
    for c in cuts:
        src = chord_at(o, c["src"]); mine = chord_at(s, c["t"]); pcs = [(p + up) % 12 for p in src[3]]
        if len(set(pcs) & set(mine[3])) < 3: odd.append(f"{c['sec']} bar {c['bar'] + 1}: record has {src[2]} up {up}, score says {mine[2]}")
        for p in pcs[:4]: s.add("smp", c["t"], c["d"] * .96, 60 + (p - 60) % 12 + (12 if (p - 60) % 12 < 3 else 0), 84)
    if odd: raise SystemExit("the record and the score disagree:\n  " + "\n  ".join(odd))
def read(f, af="anull"): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", af, "-ac", "2", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
def stem(s, out, length):
    from human import human
    r = s.record; o, cuts = parse(s); human(o); d = f"build/real/{r['song']}"; slow = s.bpm / o.bpm; pitch = 2 ** (r["up"] / 12); src = {}
    for tune in {c["tune"] for c in cuts}:
        mix = {"bv": 6, "st": 3, "sx": 0, "ep": 0, "gt": -2, "gt2": -2, "vb": 2, **({"ld": 0} if tune else {})}
        if r["song"] != "marvin": mix = {k: mix.get(k, -1) for k in o.tracks if k not in ("dr", "bs", "up", "smp") and (tune or k != "ld") and os.path.exists(f"{d}/{k}.wav")}
        files = [k for k in mix]
        graph = ";".join(f"[{i}]volume={mix[k]}dB[a{i}]" for i, k in enumerate(files)) + ";" + "".join(f"[a{i}]" for i in range(len(files))) + f"amix=inputs={len(files)}:normalize=0,highpass=f=150,rubberband=tempo={slow}:pitch={pitch}:formant=shifted:pitchq=quality,acompressor=threshold=-24dB:ratio=3:attack=10:release=160:makeup=3[o]"
        subprocess.run(["ffmpeg", "-y", "-v", "error", *sum((["-i", f"{d}/{k}.wav"] for k in files), []), "-filter_complex", graph, "-map", "[o]", "-ar", str(FS), "-c:a", "pcm_f32le", "build/record.wav"], check=True)
        src[tune, "open"] = read("build/record.wav", "lowpass=f=9500,equalizer=f=1500:t=q:w=1:g=1.5"); src[tune, "low"] = read("build/record.wav", "lowpass=f=1500:p=2,volume=3dB")
    y = np.zeros((int(length * FS), 2), np.float32); rnd = np.random.default_rng(9)
    for c in cuts:
        x = src[c["tune"], c["tone"]]; a = int((o.sec_of(c["src"]) + .25) / slow * FS); t0, t1 = s.sec_of(c["t"]), s.sec_of(c["t"] + c["d"]); n = int((t1 - t0) * FS); w = x[a:a + n].copy()
        if c["back"]: w = w[::-1].copy()
        n = len(w); f = min(200, n // 4); w[:f] *= np.linspace(0, 1, f)[:, None]; e = min(500, n // 3); w[-e:] *= np.linspace(1, 0, e)[:, None]; i = int((t0 + .25) * FS); w = w[:max(0, len(y) - i)]; y[i:i + len(w)] += w * 10 ** (c["db"] / 20)
    t = np.arange(len(y)) / FS; at = np.arange(len(y)) + FS * .0011 * np.sin(2 * np.pi * .55 * t) + FS * .00025 * np.sin(2 * np.pi * 5.1 * t)  # the record is not quite flat
    y = np.stack([np.interp(at, np.arange(len(y)), y[:, k]) for k in (0, 1)], 1); y = np.tanh(1.6 * y / (np.abs(y).max() + 1e-9)) / 1.6
    on = np.zeros(len(y)); 
    for c in cuts: on[int(s.sec_of(c["t"]) * FS):int((s.sec_of(c["t"] + c["d"]) + .4) * FS)] = 1
    dust = np.zeros(len(y)); k = rnd.choice(len(y), int(length * 7), replace=False); dust[k] = rnd.exponential(.012, len(k)) * rnd.choice([-1, 1], len(k)); ker = np.exp(-np.arange(40) / 6) * np.cos(np.arange(40) * .7); dust = np.convolve(dust, ker)[:len(y)] + rnd.normal(0, .0009, len(y))
    y += (dust * on)[:, None]; subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", out], input=y.astype(np.float32).tobytes(), check=True); return len(cuts), len({(c["src"], c["back"]) for c in cuts})
