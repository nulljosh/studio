"""Fails if the site is missing something: every listed song needs its MP3, notes and MIDI, and the README must list the same songs. --write fixes the README list."""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); songs = json.load(open("web/songs/index.json")); bad = []
table = "| Song | In the style of | Length |\n|---|---|---|\n" + "\n".join(f"| [{s['title']}](web/songs/{s['id']}.mp3) | {s['like']} | {s['seconds'] // 60}:{s['seconds'] % 60:02d} |" for s in songs)
r = open("README.md").read(); new = re.sub(r"(<!-- songs -->\n).*?(<!-- /songs -->)", lambda m: m[1] + table + "\n" + m[2], r, flags=re.S)
if "--write" in sys.argv: open("README.md", "w").write(new)
elif new != r: bad.append("README song list is out of date: run python3 tools/check.py --write")
for s in songs:
    for e in ("mp3", "json", "mid"):
        p = f"web/songs/{s['id']}.{e}"
        if not os.path.exists(p) or os.path.getsize(p) < 500: bad.append(f"missing {p}")
        elif os.path.getsize(p) > 24e6: bad.append(f"{p} is over Cloudflare's 25 MB limit")
allowed = {"README.md", "LICENSE", "NOTICE", "CLAUDE.md", ".gitignore"}
bad += [f"loose file in the root: {f}" for f in os.listdir(".") if os.path.isfile(f) and f not in allowed and f != ".DS_Store"]
bad += [f"README links to nothing: {p}" for p in re.findall(r'(?:\]\(|src=")(?!http)([^)"#]+)', open("README.md").read()) if not os.path.exists(p)]
print("\n".join(bad) or f"{len(songs)} songs, all there"); sys.exit(bool(bad))
