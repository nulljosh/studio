"""Films a film: draws every frame in a hidden Safari view and adds the sound. python3 tools/film.py umbrellas out.mp4 [--gif from to]"""
import base64, functools, http.server, json, os, subprocess, sys, threading, time
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); film, out = sys.argv[1:3]; gif = "--gif" in sys.argv; a, b = map(float, sys.argv[-2:]) if gif else (0, 0)
FPS, WIDE = (10, 560) if gif else (24, 1200)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path != "/set": return super().do_GET()
        page = f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:Jost;src:url(/fonts/jost.woff2);font-weight:400 700}}@font-face{{font-family:'Alfa Slab One';src:url(/fonts/alfa.woff2)}}</style><p style="font-family:Jost">.</p><script src=/stage.js></script><script src=/films/{film}.js></script><script>
const F=FILMS['{film}'],k=document.createElement('canvas'),c=k.getContext('2d');H=F.h||700;k.width={WIDE};k.height=Math.round({WIDE}*H/W/2)*2;
window.shoot=(from,n)=>{{const o=[];for(let i=from;i<from+n;i++){{const t=Math.min(F.len-.01,i/{FPS}),s=F.shots.findLast(s=>s.at<=t);c.setTransform({WIDE}/960,0,0,{WIDE}/960,0,0);c.save();c.beginPath();c.rect(0,0,W,H);c.clip();s.draw(c,t-s.at);grain(c,t);c.restore();o.push(k.toDataURL('image/jpeg',.93).slice(23))}}return o}};Promise.all(['600 30px Jost',...(F.fonts||[])].map(x=>document.fonts.load(x))).then(()=>window.done=F.len)</script>""".encode()
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.send_header("Content-Length", str(len(page))); self.end_headers(); self.wfile.write(page)
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=f"{HERE}/web")); threading.Thread(target=srv.serve_forever, daemon=True).start()
p = subprocess.Popen([f"{HERE}/shots/shoot"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1); n = 0
def ask(op, **k):
    global n; n += 1; p.stdin.write(json.dumps({"n": n, "op": op, "page": 1, **k}) + "\n"); r = json.loads(p.stdout.readline())
    if "error" in r: sys.exit(r["error"])
    return r.get("value")
ask("open", url=f"http://127.0.0.1:{srv.server_port}/set", w=300, h=200, zoom=1, script="")
while not (length := ask("eval", js="window.done || 0")): time.sleep(.1)
first, last = (int(a * FPS), int(b * FPS)) if gif else (0, int(length * FPS)); src = ["-f", "mjpeg", "-framerate", str(FPS), "-i", "-"]
made = ["-vf", "split[x][y];[x]palettegen=max_colors=128:stats_mode=diff[p];[y][p]paletteuse=dither=none:diff_mode=rectangle"] if gif else ["-i", f"{HERE}/web/audio/{film}.mp3", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest"]
part = f"{os.path.splitext(out)[0]}.{os.getpid()}{os.path.splitext(out)[1]}"   # its own file until it is finished and checked
v = subprocess.Popen(["ffmpeg", "-y", "-v", "error", *src, *made, part], stdin=subprocess.PIPE); t0 = time.time()
for i in range(first, last, 12):
    for f in ask("eval", js=f"shoot({i},{min(12, last - i)})"): v.stdin.write(base64.b64decode(f))
    if i % 240 == 0: print(f"{i - first}/{last - first} frames, {time.time() - t0:.0f}s", flush=True)
v.stdin.close(); v.wait(); p.stdin.close()
got = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", part], capture_output=True, text=True)
if got.stderr.strip() or (not gif and int(got.stdout.strip().strip(",")) != last - first): sys.exit(f"BROKEN {part}: {got.stdout.strip()} frames of {last - first} {got.stderr[:200]}")
os.replace(part, out); print("FILMED", out, f"{os.path.getsize(out) / 1e6:.1f} MB")
