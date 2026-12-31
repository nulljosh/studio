"""Opens the site in a hidden Safari view, plays a song (muted) and checks it: python3 tools/qa.py [address]. No address: serves web/ itself. Pictures go to shots/.
--gif also films docs/demo.gif, --card makes web/og.png and web/touch.png"""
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
QUIET = "window.errs=[];addEventListener('error',e=>errs.push(e.message||'load '+(e.target.src||e.target.href)),true);addEventListener('unhandledrejection',e=>errs.push(String(e.reason)));addEventListener('DOMContentLoaded',()=>document.querySelectorAll('audio,video').forEach(a=>a.muted=true));"
bad = []
def check(ok, what): print(("ok   " if ok else "FAIL ") + what, flush=True); ok or bad.append(what)
def until(page, js, seconds=12):
    end = time.time() + seconds
    while time.time() < end:
        if ask("eval", page, js=js): return True
        time.sleep(.15)
    return False
E = "document.getElementById"; READY = f"document.querySelectorAll('.tape button').length > 5 && {E}('part').textContent.length > 0"
def visit(n, w, h, dark=False, zoom=1): ask("open", n, url=url, w=w, h=h, zoom=zoom, script=QUIET, dark=dark); return until(n, READY)
for n, name, w, h, dark in ((1, "desk", 1280, 860, False), (2, "phone", 390, 844, True)):
    J = lambda js: ask("eval", n, js=js); shot = lambda i: ask("shot", n, out=f"{SHOTS}/{name}-{i}.jpg"); now = lambda: J(f"{E}('audio').currentTime")
    check(visit(n, w, h, dark), f"{name}: songs load"); shot(1)
    J(f"{E}('play').click()"); check(until(n, f"{E}('audio').currentTime > .4"), f"{name}: play works ({now():.1f}s)")
    J(f"{E}('audio').currentTime = 62"); check(until(n, f"{E}('audio').currentTime > 62.3 && !{E}('audio').seeking"), f"{name}: jumping ahead works ({now():.1f}s)")
    check(until(n, f"{E}('line').textContent.trim().length > 0", 5), f"{name}: words light up: {J(E + chr(40) + chr(39) + 'line' + chr(39) + ').textContent')!r}"); shot(2)
    low = J("document.getElementById('play').getBoundingClientRect().bottom"); check(low <= (664 if name == "phone" else h), f"{name}: the play button shows without scrolling ({low:.0f} px down)")
    small = J("[...document.querySelectorAll('button,nav a,.dir a,input')].filter(b => b.offsetParent && b.getBoundingClientRect().height < 43.5).map(b => b.id || b.textContent)"); check(not small, f"{name}: every button is big enough to tap {small[:4]}")
    mute = J("[...document.querySelectorAll('button,a,input')].filter(b => !(b.getAttribute('aria-label') || b.textContent.trim())).length"); check(not mute, f"{name}: every button has a name")
    type_ = lambda w: J(f"(document.getElementById('look').value = '{w}', document.getElementById('look').oninput())"); type_("wilco paper"); check(J("[...document.querySelectorAll('.tape li:not([hidden]) b')].map(b => b.textContent).join()") == "Paper Weather", f"{name}: search finds a song"); type_("zzz"); check(J("!document.getElementById('none').hidden"), f"{name}: an empty search says so"); J("document.getElementById('all').click()")
    J("document.getElementById('look').value = '', document.getElementById('look').oninput()"); few = J("document.querySelectorAll('.tape li:not([hidden])').length"); J("document.getElementById('more').click()"); every = J("document.querySelectorAll('.tape li:not([hidden])').length"); check(few in (12, 20) and every == J("document.querySelectorAll('.tape li').length") and J("document.getElementById('rest').hidden"), f"{name}: the list starts short ({few}) and opens to all {every}")
    J("[...document.querySelectorAll('.shelves button')].find(b => b.textContent === 'Hip-hop').click()"); hip = J("document.querySelectorAll('.tape li:not([hidden])').length"); J("document.querySelector('.shelves button').click()"); check(0 < hip < J("document.querySelectorAll('.tape li:not([hidden])').length"), f"{name}: the shelves work ({hip} hip-hop songs)")
    J("document.querySelectorAll('.tape button')[3].click()"); want = J("document.querySelectorAll('.tape button b')[3].textContent"); check(until(n, f"{E}('title').textContent === {json.dumps(want)} && {E}('audio').currentTime > .2"), f"{name}: picking a song plays it ({want})")
    J("document.getElementById('songs').scrollIntoView()"); J("document.querySelectorAll('.tape img').forEach(i => i.loading = 'eager')"); check(until(n, "[...document.querySelectorAll('.tape img')].every(i => i.complete && i.naturalWidth === 400)"), f"{name}: every song has its cover"); time.sleep(.5); shot(7)
    J("document.querySelector('.how').scrollIntoView({block:'end'})"); check(until(n, "document.body.classList.contains('playing-away')", 4), f"{name}: small player shows when the big one is off screen"); time.sleep(.5); shot(3)
    J("document.getElementById('films').scrollIntoView()"); time.sleep(.8); shot(5); V = f"{E}('film-lid')"; J(f"{V}.play()"); check(until(n, f"{V}.currentTime > .4 && {E}('audio').paused"), f"{name}: a film plays and the song stops"); J(f"{V}.currentTime = 80"); check(until(n, f"{V}.currentTime > 80.2"), f"{name}: jumping ahead in a film works"); shot(6); J(f"{E}('play').click()"); check(until(n, f"{V}.paused && !{E}('audio').paused"), f"{name}: a song stops the film")
    J("scrollTo(0, 99999)"); time.sleep(.6); shot(4); check(J("document.documentElement.scrollWidth <= innerWidth"), f"{name}: nothing hangs off the side"); e = J("errs"); check(not e, f"{name}: no errors {e[:3]}"); ask("close", n)
if "--card" in sys.argv:
    visit(3, 1200, 630); J = lambda js: ask("eval", 3, js=js); J("document.querySelector('nav').remove()"); J("document.querySelector('.hero').style.margin = '24px 0'"); J("document.body.style.zoom = .92"); J(f"{E}('play').click()"); J(f"{E}('audio').currentTime = 75"); until(3, f"{E}('audio').currentTime > 75.6"); ask("shot", 3, out=f"{SHOTS}/og.png"); subprocess.run(["sips", "-z", "630", "1200", f"{SHOTS}/og.png", "--out", f"{HERE}/web/og.png"], check=True, stdout=subprocess.DEVNULL); ask("close", 3)
    ask("open", 4, url=url + "icon.svg", w=512, h=512, zoom=1, script=""); ask("shot", 4, out=f"{SHOTS}/touch.png"); subprocess.run(["sips", "-z", "512", "512", f"{SHOTS}/touch.png", "--out", f"{HERE}/web/touch.png"], check=True, stdout=subprocess.DEVNULL); ask("close", 4)
if "--gif" in sys.argv:
    visit(5, 860, 600); J = lambda js: ask("eval", 5, js=js); J("document.getElementById('deck').style.cssText = 'position:fixed;top:0;left:0;right:0;border-radius:0;z-index:9'"); J(f"{E}('play').click()"); J(f"{E}('audio').currentTime = 74"); until(5, f"{E}('audio').currentTime > 74.2"); d = f"{SHOTS}/gif"; subprocess.run(["rm", "-rf", d]); os.makedirs(d); t0 = time.time(); times = []
    high = J("document.getElementById('deck').offsetHeight")
    while time.time() - t0 < 9: times.append(time.time() - t0); ask("shot", 5, out=f"{d}/{len(times):03}.jpg")
    open(f"{d}/list.txt", "w").write("".join(f"file '{i + 1:03}.jpg'\nduration {b - a:.3f}\n" for i, (a, b) in enumerate(zip(times, times[1:]))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", f"{d}/list.txt", "-vf", f"scale=860:-1:flags=lanczos,crop=860:{high}:0:0,fps=12,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none", f"{HERE}/docs/demo.gif"], check=True); print(f"demo.gif: {len(times)} pictures, {os.path.getsize(HERE + '/docs/demo.gif') / 1e6:.1f} MB")
safari.stdin.close(); print("QA PASSED" if not bad else f"QA FAILED: {len(bad)}"); sys.exit(bool(bad))
