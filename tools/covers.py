"""Draws the song covers: python3 tools/covers.py [id ...] makes web/covers/<id>.jpg (800) and <id>-s.jpg (400). --sheet a,b,c out.jpg draws a contact sheet to look at.
A cover is one function in covers/covers.js, drawn in code; system lettering is fine because only the picture ships."""
import functools, http.server, json, os, subprocess, sys, threading, time
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = f"{HERE}/web/covers"; os.makedirs(OUT, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=f"{HERE}/covers")); threading.Thread(target=srv.serve_forever, daemon=True).start(); url = f"http://127.0.0.1:{srv.server_port}/index.html"; BRAVE = "&brave=1" if os.environ.get("CI") else ""  # big pieces only on a GitHub Mac: they hang the graphics chip of an old iMac
s = subprocess.Popen([f"{HERE}/shots/shoot"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1); n = 0
def ask(op, page, **k):
    global n; n += 1; s.stdin.write(json.dumps({"n": n, "op": op, "page": page, **k}) + "\n"); a = json.loads(s.stdout.readline())
    if "error" in a: raise SystemExit(f"{op}: {a['error']}")
    return a.get("value")
def draw(page, q, w, h, out):
    ask("open", page, url=url + q + BRAVE, w=w, h=h, zoom=1, script="window.errs=[];addEventListener('error',e=>errs.push(e.message))")
    was, t0 = "", time.time()
    for _ in range(20000):
        now = ask("eval", page, js="document.title")
        if now != was: print(f"{time.time() - t0:6.1f}s {now}", file=sys.stderr, flush=True); was = now
        if now == "ready": print("        shots/piece size:", ask("eval", page, js="window.took || ''"), file=sys.stderr, flush=True); break
        if now == "failed": raise SystemExit(f"{q}: {ask('eval', page, js='why')}")
        time.sleep(.1)
    else: raise SystemExit(f"{q}: {ask('eval', page, js='errs')}")
    ask("shot", page, out=out); ask("close", page)
if "--sheet" in sys.argv:
    ids = sys.argv[2].split(","); rows = -(-len(ids) // 6); draw(1, "?all=" + ",".join(ids), 1200, rows * 200, sys.argv[3])
else:
    ids = sys.argv[1:] or [x["id"] for x in json.load(open(f"{HERE}/web/songs/index.json"))]
    for i, d in enumerate(ids):
        big = f"{HERE}/shots/cover.png"; draw(i + 1, "?id=" + d, 600, 600, big)
        for size, end in ((800, ""), (400, "-s")): subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "70", "-z", str(size), str(size), big, "--out", f"{OUT}/{d}{end}.jpg"], check=True, stdout=subprocess.DEVNULL)
    print(len(ids), "covers")
s.stdin.close()
