"""python3 collect.py: copies every finished song into one folder, a folder per artist, with the MP3, the GarageBand project, the notes and the words"""
import importlib, os, shutil, sys
sys.path[:0] = ["songs", "."]
SRC, OUT = os.path.expanduser("~/Music/Songs"), os.path.expanduser("~/Documents/Josh/Songs"); os.makedirs(OUT, exist_ok=True); index = []
def put(a, b):
    if os.path.isdir(a): shutil.rmtree(b, ignore_errors=True); shutil.copytree(a, b)
    else: shutil.copy2(a, b)
for f in sorted(os.listdir("songs")):
    if not f.endswith(".py"): continue
    n = f[:-3]
    try: s = importlib.import_module(n).s
    except Exception as e: print("skipped, not finished:", n, repr(e)[:80]); continue
    mp3 = f"{SRC}/{s.title}.mp3"; who = s.by.replace("In the spirit of ", "")
    r = f"build/{s.title} (real instruments).mp3"
    if not os.path.exists(mp3) and not os.path.exists(r): continue
    d = f"{OUT}/{'Old drafts/' if n == 'kendrick' else ''}{who} - {s.title}"; os.makedirs(d, exist_ok=True)
    for e in ("mp3", "band", "mid"):
        if os.path.exists(f"{SRC}/{s.title}.{e}"): put(f"{SRC}/{s.title}.{e}", f"{d}/{s.title}.{e}")
    if os.path.exists(f"{SRC}/{s.title}.txt"): put(f"{SRC}/{s.title}.txt", f"{d}/{s.title} (words and chords).txt")
    if os.path.exists(r): put(r, f"{d}/{s.title} (NEW SOUND).mp3" if os.path.exists(mp3) else f"{d}/{s.title}.mp3")
    if n != "kendrick": index.append(f"{who}: {s.title}")
open(f"{OUT}/Song list.txt", "w").write("\n".join(index) + "\n"); print("\n".join(index))
