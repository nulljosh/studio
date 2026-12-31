"""Draws frames of a film on one sheet: python3 tools/sheet.py umbrellas out.jpg [seconds ...]. No seconds: one frame from the middle of each shot."""
import functools, http.server, json, os, subprocess, sys, threading
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); tool = f"{HERE}/shots/shoot"; os.makedirs(f"{HERE}/shots", exist_ok=True)
if not os.path.exists(tool): subprocess.run(["swiftc", "-O", f"{HERE}/tools/shoot.swift", "-o", tool], check=True)
film, out, *ts = sys.argv[1:]; cols = 2 if ts and len(ts) <= 4 else 3
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path != "/sheet": return super().do_GET()
        b = f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:Jost;src:url(/fonts/jost.woff2);font-weight:400 700}}@font-face{{font-family:'Alfa Slab One';src:url(/fonts/alfa.woff2)}}body{{margin:0;background:#111;display:grid;grid-template-columns:repeat({cols},1fr);gap:6px}}canvas{{width:100%;display:block}}</style><script src=/stage.js></script><script src=/films/{film}.js></script>
<script>window.err='';addEventListener('error',e=>err+=e.message+' '+e.lineno+';');(async()=>{{const f=FILMS['{film}'];H=f.h||700;for(const x of ['600 30px Jost',...(f.fonts||[])])await document.fonts.load(x);const ts={json.dumps([float(x) for x in ts])};for(const t of ts.length?ts:f.shots.map(s=>s.at+s.d*.62)){{const s=f.shots.findLast(s=>s.at<=t),k=document.createElement('canvas');k.width={1440 // cols * 2 // 2 * 1};k.height=k.width*H/W;document.body.append(k);const c=k.getContext('2d');c.scale(k.width/960,k.width/960);try{{s.draw(c,t-s.at);grain(c,t)}}catch(e){{err+=s.name+': '+e.message+';'}}}}window.done=1}})()</script>""".encode()
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=f"{HERE}/web")); threading.Thread(target=srv.serve_forever, daemon=True).start()
p = subprocess.Popen([tool], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1); n = 0
def ask(op, **k):
    global n; n += 1; p.stdin.write(json.dumps({"n": n, "op": op, "page": 1, **k}) + "\n"); return json.loads(p.stdout.readline())
import math; import re; js = open(f"{HERE}/web/films/{film}.js").read(); tall = int(re.search(r'HH = (\d+)', js)[1]) if 'HH = ' in js else 700; count = len(ts) or len(re.findall(r'\{ name: "', js)); rows = math.ceil(count / cols)
ask("open", url=f"http://127.0.0.1:{srv.server_port}/sheet", w=1440, h=int(rows * (1440 / cols * tall / 960 + 6)), zoom=1, script="")
r = ask("eval", js="new Promise(r=>{const i=setInterval(()=>{if(window.done){clearInterval(i);setTimeout(()=>r(err||'clean'),200)}},50)})"); print(r.get("value"), r.get("error", "")); ask("shot", out=os.path.abspath(out)); p.stdin.close()
