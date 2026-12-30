"""python3 song.py mayer [crows ...]: score -> marks -> level test in GarageBand -> faders -> coloured project, WAV and MP3 in ~/Music/Songs
python3 song.py --check mayer: marks only"""
import hashlib, importlib, json, os, re, subprocess, sys, time
sys.path.insert(0, "songs")
from band import check, thicken
from human import human
import qa
from ride import ride
out = os.path.expanduser("~/Music/Songs"); os.makedirs(out, exist_ok=True)
def gb(*a):
    """one GarageBand step, tried three times: someone may be typing in another app"""
    for i in range(3):
        r = subprocess.run(["./gb.sh", *a], capture_output=True, text=True)
        if not r.returncode: return r.stdout
        print(f"  GarageBand missed '{a[0]}': {r.stderr.strip()[-160:]}", flush=True); subprocess.run(["osascript", "-e", 'tell application "GarageBand" to activate']); time.sleep(3)
        if a[0] == "export": subprocess.run(["osascript", "-e", 'tell application "System Events" to tell process "GarageBand" to click button "Cancel" of window "Export Song to Disk"'], capture_output=True)
    sys.exit(f"  GarageBand would not {a[0]}")
def loud(f, a, z):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(a), "-t", str(z - a), "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
def levels(s, tag):
    """how loud each track really is in GarageBand, next to what the score asks for"""
    slots = s.solo(f"{out}/{tag}.mid"); gb("open", f"{out}/{tag}.mid"); gb("export", out, tag); gb("discard")
    got = {k: loud(f"{out}/{tag}.wav", a, z) for k, a, z in slots}
    for x in ("mid", "wav"): os.remove(f"{out}/{tag}.{x}")
    return got
names = [a for a in sys.argv[1:] if a[0] != "-"]
for n in names:
    s = importlib.import_module(n).s; t0 = time.time()
    ok = check(s); human(s); thicken(s)
    if "--check" in sys.argv: continue
    if not ok: sys.exit("fix the faults first")
    key = hashlib.sha256(json.dumps([(k, t["gm"], t["mix"], [e[1:] for e in s.ev if e[0] == k][:400]) for k, t in s.tracks.items()]).encode()).hexdigest()
    known = json.load(open("build/levels.json")) if os.path.exists("build/levels.json") else {}
    gb("close"); fresh = known.get(n, {}).get("key") != key; got = levels(s, "level test") if fresh else known[n]["got"]
    if min(got.values()) < -50: sys.exit(f"  a track is silent in the level test: {got}")
    need = {k: s.tracks[k]["mix"] - got[k] for k in got}; top = max(need.values())
    s.fader = {k: max(12, round(118 * 10 ** ((v - top) / 40))) for k, v in need.items()}  # GarageBand's fader: 40 log10(cc / 90) dB
    print("  heard", {k: round(v, 1) for k, v in got.items()}, "faders", s.fader, flush=True)
    off = known.get(n, {}).get("off")
    if fresh:
        g2 = levels(s, "level test"); off = {k: round(g2[k] - g2["ld"] - (s.tracks[k]["mix"] - s.tracks["ld"]["mix"]), 1) for k in g2}
        print("  after the faders, dB away from the plan:", off, flush=True)
        known[n] = {"key": key, "got": got, "off": off}; json.dump(known, open("build/levels.json", "w"))
    f = f"{out}/{s.title}"
    subprocess.run(["rm", "-rf", f + ".band"], check=True)
    s.midi(f + ".mid"); s.words(f + ".txt"); gb("open", f + ".mid"); gb("export", out, s.title); gb("save", out, s.title)  # sound first: nothing done to the project later can reach it
    subprocess.run(["python3", "colour.py", n], check=True); gb("look", f"build/{n}.jpg"); gb("resave"); gb("hide")
    os.makedirs("build/wav", exist_ok=True); os.replace(f + ".wav", f"build/wav/{n}.wav"); band_wav = mix = f"build/wav/{n}.wav"
    if getattr(s, "own_drums", False):  # GarageBand's kit stays quiet underneath, ours goes on top
        print("  " + subprocess.run(["uv", "run", "-q", "--with", "numpy", "ownkit.py", n, band_wav, f"build/wav/{n}-own.wav"], check=True, capture_output=True, text=True).stdout.strip(), flush=True); band_wav = mix = f"build/wav/{n}-own.wav"
    print("  " + subprocess.run(["uv", "run", "-q", "--with", "numpy", "room.py", band_wav, f"build/wav/{n}-room.wav", str(getattr(s, "space", 1.0))], check=True, capture_output=True, text=True).stdout.strip(), flush=True); band_wav = mix = f"build/wav/{n}-room.wav"; ride(s, band_wav)
    if any(w.strip() for *_, w in s.sheet) and "--voice" in sys.argv:  # off until there is a voice Joshua wants
        print(subprocess.run(["uv", "run", "-q", "--with", "numpy", "--with", "pyworld", "--with", "setuptools<81", "vox.py", n], check=True, capture_output=True, text=True).stdout.rstrip(), flush=True)
        mix = f"build/wav/{n}-sung.wav"; import mixdown; print("  " + mixdown.mix(s, band_wav, f"build/vox/{n}-dry.wav", f"build/vox/{n}-wet.wav", mix), flush=True)
    print("  " + subprocess.run(["uv", "run", "-q", "--with", "numpy", "master.py", mix, f + ".mp3", s.title, "Songs for Joshua"], check=True, capture_output=True, text=True).stdout.strip().replace("\n", " | "), flush=True)
    ok, bad = qa.mark(s, mix, f + ".mp3", off, voice=f"build/vox/{n}.json" if mix != band_wav else None)
    book = json.load(open("songs.json")) if os.path.exists("songs.json") else {}
    book[n] = {"title": s.title, "by": s.by, "ok": ok, "bad": bad, "seconds": round(time.time() - t0)}; json.dump(book, open("songs.json", "w"), indent=1)
    print(f"  took {time.time() - t0:.0f}s", flush=True)
