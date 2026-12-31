"""Opens the site in a hidden Safari view, plays a film (muted) and checks it: python3 tools/qa.py [address]. No address: serves web/ itself. Pictures go to shots/.
--card also makes web/og.png and web/touch.png, --gif films docs/film.gif"""
import functools, http.server, json, os, re, subprocess, sys, threading, time
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SHOTS = f"{HERE}/shots"; os.makedirs(SHOTS, exist_ok=True); args = [a for a in sys.argv[1:] if not a.startswith("--")]
class Serve(http.server.SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def do_GET(self):
        r = re.match(r"bytes=(\d+)-(\d*)", self.headers.get("Range", "")); p = self.translate_path(self.path)
        if not r or not os.path.isfile(p): return super().do_GET()
        d = open(p, "rb").read(); a = int(r[1]); z = min(int(r[2] or len(d) - 1), len(d) - 1); self.send_response(206); self.send_header("Content-Type", self.guess_type(p)); self.send_header("Accept-Ranges", "bytes"); self.send_header("Content-Range", f"bytes {a}-{z}/{len(d)}"); self.send_header("Content-Length", str(z - a + 1)); self.end_headers()
        try: self.wfile.write(d[a:z + 1])
        except (BrokenPipeError, ConnectionResetError): pass
if args: url = args[0].rstrip("/") + "/"
else:
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Serve, directory=f"{HERE}/web")); threading.Thread(target=srv.serve_forever, daemon=True).start(); url = f"http://127.0.0.1:{srv.server_port}/"
tool = f"{SHOTS}/shoot"
if not os.path.exists(tool) or os.path.getmtime(tool) < os.path.getmtime(f"{HERE}/tools/shoot.swift"): subprocess.run(["swiftc", "-O", f"{HERE}/tools/shoot.swift", "-o", tool], check=True)
safari = subprocess.Popen([tool], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1); count = 0
def ask(op, page, **k):
    global count; count += 1; safari.stdin.write(json.dumps({"n": count, "op": op, "page": page, **k}) + "\n"); a = json.loads(safari.stdout.readline())
    if "error" in a: raise RuntimeError(f"{op}: {a['error']}")
    return a.get("value")
QUIET = "window.errs=[];addEventListener('error',e=>errs.push(e.message||'load '+(e.target.src||e.target.href)),true);addEventListener('unhandledrejection',e=>errs.push(String(e.reason)));addEventListener('DOMContentLoaded',()=>document.querySelectorAll('audio').forEach(a=>a.muted=true));"
bad = []
def check(ok, what): print(("ok   " if ok else "FAIL ") + what, flush=True); ok or bad.append(what)
def until(page, js, seconds=12):
    end = time.time() + seconds
    while time.time() < end:
        if ask("eval", page, js=js): return True
        time.sleep(.15)
    return False
E = "document.getElementById"
def visit(n, w, h, film="umbrellas", zoom=1): ask("open", n, url=f"{url}?film={film}", w=w, h=h, zoom=zoom, script=QUIET); return until(n, "window.ready === true", 20)
FAST = "(()=>{const t=[],f=film,n=60;for(let i=0;i<n;i++){const a=performance.now();f.seek(%s+i/30);t.push(performance.now()-a)}t.sort((a,b)=>a-b);return Math.round(t[n*.9|0]*10)/10})()"
TEST = {"butter": (11.8, "Virgil It's a cow, Dale.", 60, (4, 21, 45, 70, 90), 7, 17), "fork": (28.6, "Ilse It never looks any closer.", 40, (6, 20, 44, 72, 90), 8, 23), "cloud": (37.6, "Juno Are you lost?", 80, (3, 25, 47, 76, 93), 9, 24), "umbrellas": (37.5, "Pym It was my wife's.", 48, (6, 14, 48, 86), 9, 22), "lid": (79.8, "Loretta Which Sunday, Glen?", 64, (3, 13, 30, 76), 8, 20), "clock": (18.4, "Marrow What time is it?", 86, (3, 12, 46, 68), 8, 20), "egg": (14.8, "Ada Four minutes.", 60, (3, 18, 34, 78), 5, 9), "deep": (12.8, "Roz Pim. That's the deep end.", 60, (3, 25, 79, 88), 5, 9), "number": (36.8, "Voss Then you're next.", 47, (3, 30, 50, 88), 7, 20)}
for n, (film, name, w, h) in enumerate([(f, d, w, h) for f in TEST for d, w, h in (("desk", 1280, 900), ("phone", 390, 844))], 10):
    jump, words, rig, busy, row, past = TEST[film]; name = f"{film}-{name}"
    J = lambda js: ask("eval", n, js=js); shot = lambda i: ask("shot", n, out=f"{SHOTS}/{name}-{i}.jpg"); now = lambda: J("film.now")
    check(visit(n, w, h, film), f"{name}: the film loads"); time.sleep(.3); shot(1)
    J(f"{E}('play').click()"); check(until(n, "film.now > .5 && film.now < 5"), f"{name}: plays from the start ({now():.1f}s)")
    J(f"film.seek({jump})"); check(until(n, f"film.now > {jump + .3} && film.now < {jump + 4}"), f"{name}: jumping ahead works ({now():.1f}s)"); check(J("document.querySelector('#script .on').textContent") == words, f"{name}: the script follows"); shot(2)
    J(f"{E}('rig').click()"); J(f"film.seek({rig})"); time.sleep(.5); shot(3); check(int(J(f"parseInt({E}('sym').textContent)")) > 2, f"{name}: the live number moves ({J(E + chr(40) + chr(39) + 'sym' + chr(39) + ').textContent')})"); J("film.stop()"); J(f"{E}('rig').click()")
    for t in busy: ms = J(FAST % t); check(ms < 33, f"{name}: a frame at {t}s takes {ms} ms")
    J("film.seek(film.F.len - .8)"); J("film.play()"); check(until(n, "!film.playing", 4), f"{name}: stops at the end"); J("film.play()"); check(until(n, "film.playing && film.now < 3", 3), f"{name}: plays again after the end"); J("film.stop()")
    J("document.querySelectorAll('#script li')[%d].click()" % row); check(until(n, f"film.playing && film.now > {past}", 3), f"{name}: a script line jumps to its place"); J("film.stop()")
    J("scrollTo(0, 99999)"); time.sleep(.5); shot(4); check(J("document.documentElement.scrollWidth <= innerWidth"), f"{name}: nothing hangs off the side"); e = J("errs"); check(not e, f"{name}: no errors {e[:3]}"); ask("close", n)
if "--card" in sys.argv:
    ask("open", 4, url=url + "icon.svg", w=512, h=512, zoom=1, script=""); ask("shot", 4, out=f"{SHOTS}/touch.png"); subprocess.run(["sips", "-z", "512", "512", f"{SHOTS}/touch.png", "--out", f"{HERE}/web/touch.png"], check=True, stdout=subprocess.DEVNULL)
    visit(3, 1200, 630); J = lambda js: ask("eval", 3, js=js); J("(()=>{const s=document.getElementById('screen');document.body.style.visibility='hidden';s.style.cssText='visibility:visible;position:fixed;z-index:9;right:40px;top:40px;width:754px;height:550px;border-radius:12px';document.querySelector('.bar').style.display='none';const d=document.createElement('div');d.style.cssText='visibility:visible;position:fixed;z-index:9;left:44px;top:0;bottom:0;width:340px;display:flex;flex-direction:column;justify-content:center';d.innerHTML='<b style=\"font-size:66px;line-height:1;letter-spacing:-.02em\">Studio</b><p style=\"font-size:29px;line-height:1.25;margin-top:16px\">Short films they never made, drawn in code.</p>';document.body.append(d);dispatchEvent(new Event('resize'))})()"); time.sleep(.6); ask("shot", 3, out=f"{SHOTS}/og.png"); subprocess.run(["sips", "-z", "630", "1200", f"{SHOTS}/og.png", "--out", f"{HERE}/web/og.png"], check=True, stdout=subprocess.DEVNULL)
safari.stdin.close(); print("QA PASSED" if not bad else f"QA FAILED: {len(bad)}"); sys.exit(bool(bad))
