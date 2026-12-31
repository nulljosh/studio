"""Every film has its picture code, its sound and its notes, and nothing private is in the site: python3 tools/check.py"""
import glob, json, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); bad = []; page = open("web/index.html").read()
films = [os.path.basename(f)[:-3] for f in sorted(glob.glob("web/films/*.js"))]
for f in films:
    js = open(f"web/films/{f}.js").read()
    for e in ("mp3", "json"): os.path.exists(f"web/audio/{f}.{e}") or bad.append(f"{f}: no audio/{f}.{e}")
    f"films/{f}.js" in page or bad.append(f"{f}: not on the page"); f"FILMS.{f}" in js or bad.append(f"{f}: not in FILMS")
    beats = [float(x) for x in re.findall(r"\bd: ([\d.]+),", js)]; bar = float((re.search(r'bar: ([\d.]+)', js) or [0, 2])[1]); at = 0
    for b in beats:
        at += b; at % bar and bad.append(f"{f}: a cut at {at}s is not on a bar line")
    sum(beats) % bar and bad.append(f"{f}: {sum(beats)}s does not end on a bar line")
    len(json.load(open(f"web/audio/{f}.json"))["tracks"]) or bad.append(f"{f}: empty score")
for f in glob.glob("web/**/*.js", recursive=True) + glob.glob("web/*.html"):
    s = open(f).read(); re.search(r"/Users/|@gmail|localhost", s) and bad.append(f"{f}: private or local text"); "\u2014" in s and bad.append(f"{f}: em dash")
    if f.endswith(".js") and not f.endswith("worker.js"): r = subprocess.run(["node", "--check", f], capture_output=True, text=True); r.returncode and bad.append(f"{f}: {r.stderr[:200]}")
print("\n".join(bad) or f"{len(films)} film{'s' * (len(films) != 1)}, all there"); sys.exit(bool(bad) or not films)
