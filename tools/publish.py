"""Puts finished songs on the site: python3 tools/publish.py [folder with the MP3s] [--hold name ...]
For each song in studio/songs it copies the MP3 and writes the notes, sections and words the player draws. A song with no finished MP3, or named after --hold, is left out."""
import importlib, json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ARGS = sys.argv[1:]; HOLD = ARGS[ARGS.index('--hold') + 1:] if '--hold' in ARGS else []; ARGS = ARGS[:ARGS.index('--hold')] if '--hold' in ARGS else ARGS; SRC = os.path.abspath(ARGS[0]) if ARGS else f"{HERE}/studio/build"
os.chdir(f"{HERE}/studio"); sys.path[:0] = ["songs", "."]; OUT = f"{HERE}/web/songs"; os.makedirs(OUT, exist_ok=True); LATE = .25  # each recording starts a quarter second in
BLURB = {"mayer": "Late-night drive, clean guitar.", "drake": "Slow, cold and a bit lonely.", "dylan": "Waltz-time folk with a clarinet.", "toliver": "Hazy, late and smooth.", "polite": "Hard drums, tense strings.", "wilco": "Soft and sad, in a nice way.", "prince": "Scratchy funk guitar and synths.", "stevie": "Clavinet, horns, sax solo.", "beatles": "Bright, bouncy, slightly silly.", "crows": "A bridge about two coffee cups.", "sugarray": "Sunny, and about a cat.", "clairo": "Quiet bedroom pop.", "timberlake": "Built for a dance floor.", "bieber": "Waiting on a text.", "radiohead": "Uneasy guitars that keep climbing.", "marvin": "Warm soul with a sax lead.", "kanye": "Chopped soul and church chords.", "mac": "Lazy Sunday, jazzy keys.", "fleetwood": "Two exes, two cars, one road.", "travis": "A carnival after closing time.", "bowie": "A postcard from the moon.", "joni": "Open guitar and a flute.", "miles": "No words. Trumpet, sax, piano.",
    "marley": "Slow reggae for a porch.", "otis": "Horns, organ and a train seat.", "neil": "A wrench passed down.", "nirvana": "Quiet, then very loud.", "hendrix": "Lightning pulls over and offers a ride.", "simon": "Two voices and a bus across the prairies.", "sinatra": "Last call with a big band.",
    "michael": "A payphone that keeps ringing.", "stones": "He owes everybody money.", "zeppelin": "Starts on a porch, ends in a storm.", "floyd": "A lighthouse keeper, replaced.", "beachboys": "No ocean, just a garden hose.", "velvet": "He took the wrong coat home.", "armstrong": "One pan, one corner piece."}
def kind(k, t):
    g = t["gm"]
    if k == "ld": return "lead"
    if k == "dr": return "drums"
    if 32 <= g < 40: return "bass"
    if 24 <= g < 32: return "guitar"
    if 52 <= g <= 54: return "voices"
    if 8 <= g < 16: return "bells"
    if g < 8 or 16 <= g < 24 or g >= 80: return "keys"
    return "horns"
index = []
for f in sorted(os.listdir("songs")):
    if not f.endswith(".py"): continue
    n = f[:-3]
    if n in HOLD:
        for e in ('mp3', 'json', 'mid'):
            if os.path.exists(f"{OUT}/{n}.{e}"): os.remove(f"{OUT}/{n}.{e}")
        continue
    s = importlib.import_module(n).s; mp3 = next((p for p in (f"{SRC}/{s.title} (real instruments).mp3", f"{SRC}/{n}.mp3") if os.path.exists(p)), None)
    if not mp3: continue
    if not os.path.exists(f"{HERE}/web/covers/{n}-s.jpg"): print("no cover yet, left out:", n); continue
    tmp = f"{OUT}/{n}.mp3"
    if os.path.abspath(mp3) != tmp: subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-map", "0:a", "-c", "copy", "-map_metadata", "-1", "-metadata", f"title={s.title}", "-metadata", "artist=Mixtape", "-metadata", "album=Mixtape", tmp], check=True)
    sec = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", tmp], capture_output=True, text=True).stdout); at = lambda b: round((s.sec_of(b) + LATE) * 100)
    tracks = []
    for k, t in s.tracks.items():
        ns = sorted([at(b), max(4, at(b + d) - at(b)), p] for kk, b, d, p, v in s.ev if kk == k)
        if ns: tracks.append({"name": t["name"], "kind": kind(k, t), "notes": [x for y in ns for x in y]})
    parts, words = [], []
    for (t0, bars, name, _), (_, _, w) in zip(s.secs, s.sheet):
        parts.append([at(t0), name]); lines = [x.strip() for x in w.strip().splitlines() if x.strip() and not x.strip().startswith("(")]
        for i, x in enumerate(lines): words.append([at(t0 + i * bars * s.m / len(lines)), at(t0 + (i + 1) * bars * s.m / len(lines)), x])
    who = s.by.replace("In the spirit of ", ""); json.dump({"tracks": tracks, "parts": parts, "words": words}, open(f"{OUT}/{n}.json", "w"), separators=(",", ":")); s.midi(f"{OUT}/{n}.mid")
    index.append({"id": n, "title": s.title, "like": who, "about": BLURB.get(n, ""), "seconds": round(sec), "bpm": round(s.bpm)}); print(f"{n:11} {s.title} ({who}) {sec:.0f}s, {len(tracks)} tracks, {len(words)} lines")
ORDER = ["mayer", "drake", "dylan", "wilco", "stevie", "toliver", "beatles", "polite", "prince", "radiohead", "crows", "clairo"]; index.sort(key=lambda x: ORDER.index(x["id"]) if x["id"] in ORDER else 99)
json.dump(index, open(f"{OUT}/index.json", "w"), indent=1); print(len(index), "songs")
