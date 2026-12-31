"""Plays a song on properly recorded instruments instead of the sounds GarageBand picks for a MIDI file, with the electrics through recorded amp speakers.
python3 real.py mayer  -> build/wav/<song>-real.wav, then the room, the faders and the master"""
import glob, importlib, json, math, os, random, re, statistics, subprocess, sys
try: import numpy
except ImportError: os.execvp("uv", ["uv", "run", "-q", "--with", "numpy", "python", *sys.argv])  # start again with numpy, whoever called us
sys.path.insert(0, "songs"); import band as B; from human import human; import kits, synth, numpy as np; from ride import ride
LIB, CAB = B.LIB, "/Library/Audio/Impulse Responses/Apple/05 Warped/06 Speakers/Amp Cabinet Speaker {}.SDIR"
def find(*words):
    f = [x for x in glob.glob(LIB + "**/*.exs", recursive=True) if all(w.lower() in x.lower() for w in words)]; return sorted(f, key=len)[0] if f else None
BASS = find("02 Electric Bass", "finger") or find("02 Electric Bass", "p-bass") or find("02 Electric Bass"); PIANO = find("Steinway Grand Piano 2"); AC = find("Classical Acoustic Guitar")  # "Acoustic Guitar.exs" will not load outside Logic
REAL = {0: "Acoustic Pianos/Yamaha Grand Piano", 1: "Acoustic Pianos/Yamaha Grand Piano", 2: "Keyboard Collection/Amplified Piano", 3: "Keyboard Collection/Rusty Piano", 4: "Keyboard Collection/Flea Market Wurli", 5: "Producer Packs/Shimmering Electric Piano", 7: "Keyboard Collection/Different Phases Clav", 19: "Pipe Organ/Full Organ", 11: "Mallets/Vibraphone", 48: "09 Strings/String Ensemble", 49: "09 Strings/String Ensemble", 52: "Choir/Classical Ensemble+", 53: "Choir/Chamber Ensemble+", 54: "Producer Packs/Mellotron Flutes", 56: "Brass/Trumpets+", 57: "Brass/Trombones+", 59: "Vision and Verse/Midtown Summer Trumpet", 60: "Brass/French Horns+", 61: "Brass/Full Brass+", 65: "Woodwinds/Alto Sax", 66: "Woodwinds/Alto Sax", 73: "Woodwinds/Flute Solo+", 68: "Woodwinds/Oboe Solo+", 71: "Woodwinds/Clarinet Solo+"}
TR808 = find("Electronic Drum Kits/Modern 808"); SWAP = {53: (51, 1), 50: (47, 1), 70: (42, .5), 48: (47, 1), 35: (36, 1)}  # drums this machine does not have
def voice(k, t):
    """(instrument, amp speaker or None, effects) for a track"""
    g, n = t["gm"], t["name"].lower()
    if k == "dr": return (TR808 if t["gm"] == 25 else t["exs"]), None, "highpass=f=32,equalizer=f=350:t=q:w=1:g=-2,acompressor=threshold=-22dB:ratio=3.5:attack=14:release=110:makeup=2"
    if g in synth.CAN: return None, None, "highpass=f=32" if g in (38, 39) else "highpass=f=90"
    if 32 <= g < 38: return BASS, None, "highpass=f=36,asoftclip=type=tanh,acompressor=threshold=-24dB:ratio=4:attack=12:release=140:makeup=2,lowpass=f=4500"
    if g in (24, 25): return AC, None, "highpass=f=85,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=2600:t=q:w=1.2:g=-1.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120"
    if 26 <= g < 32:
        lead = k in ("ld", "so", "gt", "fz"); drive = 9 if g >= 29 else 4.5 if lead else 2
        return (B.WARM if lead or k.endswith("2") else B.STRAT), 14 if lead else 13 if k.endswith("2") else 7, f"highpass=f=80,acompressor=threshold=-26dB:ratio=3:attack=5:release=150:makeup=3,volume={drive}dB,asoftclip=type=tanh:oversample=4"
    if g < 4: return find(REAL[g] + ".exs"), None, "highpass=f=60,acompressor=threshold=-24dB:ratio=2:attack=20:release=200"
    if 16 <= g < 19: return None, None, "highpass=f=90,lowpass=f=5000"
    return (find(REAL[g] + ".exs") if g in REAL else None), None, "highpass=f=90,lowpass=f=10000,acompressor=threshold=-24dB:ratio=2:attack=20:release=200"
def ff(*a): subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)
def lufs(f): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
def sections(s):
    """quiet verses, louder choruses: GarageBand's faders do this on their own, these stems need it added"""
    base = getattr(s, "ride", {}) or {}; s.ride = {w[0]: base.get(w[0], 0) + max(-7, 45 * math.log10(x[3])) for x, w in zip(s.secs, s.sheet)}
SONGS = os.path.expanduser("~/Music/Songs")  # GarageBand always exports to the folder it used last
def gb(*a): subprocess.run(["./gb.sh", *a], check=True, stdout=subprocess.DEVNULL)
def t_name(s, k): return f"{s.tracks[k]['name']} (sound {s.tracks[k]['gm']})"
def stem(s, k, wav):
    """one track played by GarageBand on its own: its drum kits and its organ are the real thing, and will not load anywhere else"""
    keep = s.tracks, s.fader; s.tracks, s.fader = {k: s.tracks[k]}, {}; m = os.path.abspath(f"{os.path.dirname(wav)}/{k} alone.mid"); s.midi(m); s.tracks, s.fader = keep; key = m + ".key"
    now = open(m, "rb").read().hex(); mark = wav + ".key"
    if os.path.exists(wav) and os.path.exists(mark) and open(mark).read() == now: return
    if not os.environ.get("OPEN_GARAGEBAND"): sys.exit(f"  {k}: no instrument here for {t_name(s, k)}, and GarageBand stays shut")
    gb("discard"); gb("open", m); gb("export", SONGS, f"{k} alone"); gb("discard"); gb("hide"); ff("-i", f"{SONGS}/{k} alone.wav", "-af", "adelay=250:all=1", "-ar", "44100", "-c:a", "pcm_f32le", wav); open(mark, "w").write(now); os.remove(f"{SONGS}/{k} alone.wav")
def hands(s, k, ns, bends):
    """a tune played by a hand: notes run into each other, some are slid into, long ones get a slow wobble that comes in late"""
    rnd = random.Random(3); ns = sorted(ns); out = []; pb = [[k, 0.0, 8192]] if not bends else []; last = None
    for q, (b, d, p, v) in enumerate(ns):
        nxt = ns[q + 1][0] if q + 1 < len(ns) else b + d + 4; gap = nxt - b - d
        if 0 < gap < .3: d = nxt - b - .01  # let it ring until the next one
        a = s.sec_of(b) + .25; z = s.sec_of(b + d) + .25; out.append((b, d, p, v))
        if not bends:
            step = p - last[2] if last and b - (last[0] + last[1]) < .1 else 0
            if 1 <= abs(step) <= 2 and z - a > .22 and rnd.random() < .45: pb += [[k, round(a + u * .011, 4), int(8192 - step * 4096 * .9 * (1 - u / 7) ** 1.5)] for u in range(8)]
            elif z - a > .5 and rnd.random() < .3: pb += [[k, round(a + u * .012, 4), int(8192 - 1500 * (1 - u / 7))] for u in range(8)]
            else: pb.append([k, round(max(0, a - .004), 4), 8192])
            if z - a > .6:
                f, dep, on = rnd.uniform(4.6, 5.6), rnd.uniform(450, 850), a + .32 * (z - a); u = on
                while u < z - .02: pb.append([k, round(u, 4), int(8192 + dep * min(1, (u - on) / .35) * math.sin(2 * math.pi * f * (u - on)))]); u += .014
                pb.append([k, round(z - .015, 4), 8192])
        last = (b, d, p)
    return out, sorted(pb, key=lambda x: x[1])
def play(n):
    s = importlib.import_module(n).s; human(s); B.thicken(s); d = f"build/real/{n}"; os.makedirs(d, exist_ok=True); L = s.sec_of(s.t) + 4; used = []
    for k, t in s.tracks.items():
        ns = [(b, dd, p, v) for i, b, dd, p, v in s.ev if i == k]
        if not ns: continue
        exs, cab, fx = voice(k, t); down = -12 if k == "ld" and 24 <= t["gm"] < 32 and statistics.median(x[2] for x in ns) > 65 else 0; used.append(k)
        j = {"length": L, "band": {k: [t["gm"], 0, 1]}, "samples": {k: exs} if exs else {}, "lift": {k: t["lift"]}, "wet": 0, "room": 0, "cc": [], "pb": [[i, round(s.sec_of(max(0, b)) + .25, 4), x] for i, b, x in s.pb if i == k],
             "notes": [[k, round(s.sec_of(b) + .25, 4), round(max(.05, s.sec_of(b + dd) - s.sec_of(b)), 4), p + down, v] for b, dd, p, v in ns]}
        if k == "dr" and t["gm"] == 25: j["notes"] = [[a, b, max(c, .5) if p in (35, 36) else c, SWAP.get(p, (p, 1))[0], max(1, int(v * SWAP.get(p, (p, 1))[1]))] for a, b, c, p, v in j["notes"]]
        if k == "dr" and t["gm"] != 25:  # a real kit, hit by hit; 25 is the 808, which should sound like a machine
            hits = [[round(s.sec_of(b) + .25, 4), p, v] for b, dd, p, v in ns]; y, miss, seen = kits.play(os.path.basename(t["exs"])[:-4], hits, L, s.bpm); y *= min(1, .9 / np.abs(y).max())
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", f"{d}/{k}-dry.wav"], input=y.astype(np.float32).tobytes(), check=True)
            for old in (f"{d}/{k}-dry.wav.key",): os.path.exists(old) and os.remove(old)
            open(f"{d}/{k}.json", "w").write(json.dumps(j)); print(f"  {len(hits)} drum hits from {len(seen)} recordings" + (f", none for {miss}" if miss else "")); exs = t["exs"]
        if k == "smp":  # a sample of one of our own songs
            import chop; made = chop.stem(s, f"{d}/{k}-dry.wav", L); open(f"{d}/{k}.json", "w").write(json.dumps(j)); print(f"  {made[0]} cuts from our own record, {made[1]} different"); exs = "our own record"
        made = k != "smp" and k != "dr" and t["gm"] in synth.CAN  # an organ or a synth: worked out here, see synth.py
        alone = not exs and not made  # anything without a recording of its own: only this still opens GarageBand
        if alone: stem(s, k, f"{d}/{k}-dry.wav"); open(f"{d}/{k}.json", "w").write(json.dumps(j)); exs = "GarageBand's own"
        if k in ("ld", "so", "sx") and (24 <= t["gm"] < 32 or 64 <= t["gm"] < 68) and not alone:
            hn, pb = hands(s, k, ns, j["pb"]); j["pb"] = j["pb"] or pb; j["notes"] = [[k, round(s.sec_of(b) + .25, 4), round(max(.05, s.sec_of(b + dd) - s.sec_of(b)), 4), p + down, v] for b, dd, p, v in hn]
        new = json.dumps(j); same = os.path.exists(f"{d}/{k}-dry.wav") and os.path.exists(f"{d}/{k}.json") and open(f"{d}/{k}.json").read() == new
        if made and not (same and os.path.exists(f"{d}/{k}-dry.wav.syn")): open(f"{d}/{k}.json", "w").write(new); synth.play(j, t["gm"], f"{d}/{k}-dry.wav"); open(f"{d}/{k}-dry.wav.syn", "w"); same = True
        same = same or made; exs = exs or made and "our own synth"
        for go in range(3):  # the player sometimes dies part way: a broken take is thrown away, never kept for next time
            if same: break
            os.path.exists(f"{d}/{k}-dry.wav") and os.remove(f"{d}/{k}-dry.wav"); open(f"{d}/{k}.json", "w").write(new); r = subprocess.run(["build/render", f"{d}/{k}.json", f"{d}/{k}-part.wav"], capture_output=True, text=True)
            if not r.returncode: os.replace(f"{d}/{k}-part.wav", f"{d}/{k}-dry.wav"); break
            print(f"  {k}: take {go + 1} stopped ({r.returncode}) {r.stderr.strip()[-160:]}"); os.path.exists(f"{d}/{k}-part.wav") and os.remove(f"{d}/{k}-part.wav")
        if not same and r.returncode or not same and "fallback" in r.stdout: sys.exit(f"  {k}: {exs} did not load")
        if cab: ff("-i", CAB.format(cab), "-af", "aformat=channel_layouts=stereo,atrim=start=0:end=0.12", "-ar", "44100", f"{d}/cab.wav"); ff("-i", f"{d}/{k}-dry.wav", "-i", f"{d}/cab.wav", "-filter_complex", f"[0]{fx}[a];[a][1]afir=dry=1:wet=1,lowpass=f=6500[o]", "-map", "[o]", "-ar", "44100", "-c:a", "pcm_f32le", f"{d}/{k}-fx.wav")
        else: ff("-i", f"{d}/{k}-dry.wav", "-af", fx, "-ar", "44100", "-c:a", "pcm_f32le", f"{d}/{k}-fx.wav")
        guitar = 26 <= t["gm"] < 32
        if (guitar or k == "ld" or t["gm"] == 11) and not alone:
            subprocess.run(["uv", "run", "-q", "--with", "numpy", "smooth.py", f"{d}/{k}-fx.wav", f"{d}/{k}-smooth.wav"] + ([] if guitar else ["cut"]), check=True, stdout=subprocess.DEVNULL); os.replace(f"{d}/{k}-smooth.wav", f"{d}/{k}-fx.wav")
        if lufs(f"{d}/{k}-fx.wav") < -60: sys.exit(f"  {k} came out silent")
        g = (3 if k == "dr" and getattr(s, "own_drums", False) else max(2.5, t["mix"]) if k == "ld" else t["mix"] - 4 * (k == "bv")) - 24 - lufs(f"{d}/{k}-fx.wav"); pan = t["pan"]; l, r_ = math.cos((pan + 1) * math.pi / 4) * 1.414, math.sin((pan + 1) * math.pi / 4) * 1.414
        ff("-i", f"{d}/{k}-fx.wav", "-af", f"volume={g:.2f}dB,pan=stereo|c0={l:.3f}*c0|c1={r_:.3f}*c1", "-c:a", "pcm_f32le", f"{d}/{k}.wav"); print(f"  {k:4} {os.path.basename(exs or 'built-in sound')}{f', amp {cab}' if cab else ''}{', an octave down' if down else ''}", flush=True)
    print("  " + subprocess.run(["uv", "run", "-q", "--with", "numpy", "duck.py", d, *used], check=True, stdout=subprocess.PIPE, text=True).stdout.strip())
    out = f"build/wav/{n}-real.wav"; ff(*sum((["-i", f"{d}/{k}.wav"] for k in used), []), "-filter_complex", f"amix=inputs={len(used)}:normalize=0,volume=-3dB", "-c:a", "pcm_f32le", out); return s, out
if __name__ == "__main__":
    uv = lambda *a: subprocess.run(["uv", "run", "-q", "--with", "numpy", *a], check=True, stdout=subprocess.PIPE, text=True).stdout.strip().splitlines()[-1]
    for n in sys.argv[1:]:
        s, w = play(n); room = f"build/wav/{n}-real-room.wav"; mp3 = f"build/{s.title} (real instruments).mp3"
        print("  " + uv("room.py", w, room, ".7")); sections(s); ride(s, room); print("  " + uv("air.py", room, str(getattr(s, "air", 0)))); print("  " + uv("tame.py", room)); print("  " + uv("master.py", room, mp3, s.title, "Songs for Joshua"))
