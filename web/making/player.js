// Plays a film and shows its workings while it runs. The sound is the clock; every picture is drawn for that moment.
(async () => {
  const $ = id => document.getElementById(id), id = new URLSearchParams(location.search).get("film") in FILMS ? new URLSearchParams(location.search).get("film") : Object.keys(FILMS)[0], F = FILMS[id];
  const cv = $("film"), c = cv.getContext("2d"), screen = $("screen"), reel = $("reel"), sound = new Audio(`audio/${id}.mp3`); sound.preload = "auto";
  let now = 0, playing = false, rig = false, shot = null, line = -1, drag = false, idle = 0, last = 0, music = { tracks: [] };
  const root = document.documentElement; H = F.h || 700; screen.style.aspectRatio = `${W}/${H}`; root.style.setProperty("--shape", W / H); if (H < 500) document.body.classList.add("wide"); for (const k in F.page || {}) root.style.setProperty("--" + k, F.page[k]); document.querySelector("meta[name=theme-color]").content = (F.page || {}).bg || "#f2b5b0";
  const time = t => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, "0")}`, find = t => F.shots.findLast(s => s.at <= t) || F.shots[0];
  document.title = `${F.title}: Matinee`; $("title").textContent = F.title; $("like").textContent = `An original short in the style of ${F.like}. ${time(F.len)}.`; $("n1").textContent = F.shots.length; reel.setAttribute("aria-valuemax", F.len);
  await Promise.race([Promise.all(["600 30px Jost", ...Object.values(FILMS).flatMap(f => f.fonts || [])].map(x => document.fonts.load(x))), new Promise(r => setTimeout(r, 1500))]);

  // the reel: one picture for each shot, as wide as the shot is long
  for (const s of F.shots) { const i = document.createElement("i"), k = document.createElement("canvas"); k.width = 160; k.height = 160 * H / W; const g = k.getContext("2d"); g.scale(1 / 6, 1 / 6); s.draw(g, s.d * .62); i.style.flexGrow = s.d; i.style.backgroundImage = `url(${k.toDataURL("image/jpeg", .8)})`; i.title = s.name; reel.append(i); s.el = i; }
  // the other films, each with a frame of its own
  for (const [k, f] of Object.entries(FILMS)) { const a = document.createElement("a"), p = document.createElement("canvas"), keep = H; a.href = "?film=" + k; if (k === id) a.setAttribute("aria-current", "page"); H = f.h || 700; p.width = 640; p.height = 640 * 402 / W; const g = p.getContext("2d"), s = f.shots.findLast(s => s.at <= f.poster); captions = false; g.scale(2 / 3, 2 / 3); g.translate(0, (402 - H) * .62); s.draw(g, f.poster - s.at); captions = true; H = keep; a.append(p, Object.assign(document.createElement("b"), { textContent: f.title }), Object.assign(document.createElement("span"), { textContent: `In the style of ${f.like}` })); $("films").append(a); }
  stills.clear(); const head = document.createElement("u"); reel.append(head);
  // the script
  const rows = F.script.map(r => { const li = document.createElement("li"); if (r.shot) { li.className = "head"; li.textContent = r.shot; } else { if (r.who) { const b = document.createElement("b"); b.textContent = r.who + " "; li.append(b); } li.append(r.text); } li.onclick = () => { seek(r.t + .01); play(); }; $("script").append(li); return li; });
  // the palette, measured from the picture
  if (F.stat) $("symwhat").textContent = F.stat.label;
  const pal = F.colours.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16))), chips = F.colours.map(h => { const i = document.createElement("i"); i.style.background = h; $("chips").append(i); return i; });
  const eye = document.createElement("canvas"); eye.width = 48; eye.height = 35; const e = eye.getContext("2d", { willReadFrequently: true });
  function measure() {
    e.drawImage(cv, 0, 0, 48, 35); const d = e.getImageData(0, 0, 48, 35).data, n = pal.map(() => 0); let same = 0, all = 0;
    for (let y = 0; y < 35; y++) for (let x = 0; x < 48; x++) { const i = (y * 48 + x) * 4; let best = 0, far = 1e9; pal.forEach((p, k) => { const q = (p[0] - d[i]) ** 2 + (p[1] - d[i + 1]) ** 2 + (p[2] - d[i + 2]) ** 2; if (q < far) far = q, best = k; }); n[best]++; if (x < 24) { const j = (y * 48 + 47 - x) * 4; all++; if (Math.abs(d[i] - d[j]) + Math.abs(d[i + 1] - d[j + 1]) + Math.abs(d[i + 2] - d[j + 2]) < 60) same++; } }
    chips.forEach((x, k) => x.style.flexGrow = n[k] / 1680); $("sym").textContent = F.stat ? F.stat.get(now, F) : Math.round(same / all * 100) + "%";
  }
  function size() { const r = cv.getBoundingClientRect(), k = Math.min(2, devicePixelRatio || 1), w = Math.min(1920, Math.round(r.width * k)); if (w && cv.width !== w) { cv.width = w; cv.height = Math.round(w * H / W); stills.clear(); } const q = $("score"), b = q.getBoundingClientRect(); q.width = b.width * k; q.height = b.height * k; }
  function overlay() {
    c.save(); c.setLineDash([10, 8]); line_([[480, 0], [480, H]], "#fff", 3); c.setLineDash([]); for (const x of [W / 3, W * 2 / 3]) line_([[x, 0], [x, H]], "rgba(255,255,255,.5)", 1.500); for (const y of [H / 3, H * 2 / 3]) line_([[0, y], [W, y]], "rgba(255,255,255,.5)", 1.500);
    for (const [x, y] of [[0, 0], [W, 0], [0, H], [W, H]]) line_([[x, y], [480, H / 2]], "rgba(255,226,122,.85)", 2); oval(c, 480, H / 2, 9, 9, null, "#ffe27a", 3); round(c, 34, 26, W - 68, H - 52, 3, null, "rgba(255,255,255,.75)", 2);
    const s = shot, n = F.shots.indexOf(s) + 1, tag = `SHOT ${n} / ${F.shots.length}   ${(now - s.at).toFixed(1)}s of ${s.d}s   ${s.lens}`; c.font = "600 19px Jost, sans-serif"; c.letterSpacing = "0px"; const w = c.measureText(tag).width + 26; round(c, 34, 26, w, 34, 0, "#101526"); type(c, tag, 47, 44, 19, "#ffe27a", { align: "left" }); c.restore();
  }
  function line_(p, s, w) { c.beginPath(); c.moveTo(...p[0]); c.lineTo(...p[1]); c.strokeStyle = s; c.lineWidth = w; c.stroke(); }
  // the score: each instrument on its own row, four seconds at a time
  function score() {
    const q = $("score"), g = q.getContext("2d"), k = q.width / q.clientWidth || 1, w = q.clientWidth, h = q.clientHeight, n = music.tracks.length; g.setTransform(k, 0, 0, k, 0, 0); g.clearRect(0, 0, w, h); if (!n) return; const rh = h / n, x0 = 92, pw = w - x0, from = now - .8, px = pw / 4;
    g.textBaseline = "middle"; g.font = "600 11.500px Jost, sans-serif"; music.tracks.forEach((t, i) => { const y = i * rh; let on = false; g.save(); g.beginPath(); g.rect(x0, 0, pw, h); g.clip();
      for (let j = t.from || 0; j < t.notes.length; j += 3) { const a = t.notes[j] / 100, d = t.notes[j + 1] / 100, p = t.notes[j + 2]; if (a > from + 4) break; if (a + d < from) continue; const hit = a <= now && a + d > now; on = on || hit; g.globalAlpha = hit ? 1 : .42; g.fillStyle = t.colour; g.beginPath(); g.roundRect(x0 + (a - from) * px, y + 1.500 + (1 - (p - t.lo) / Math.max(1, t.hi - t.lo)) * (rh - 6), Math.max(3, d * px - 1.500), 3.500, 1.500); g.fill(); } g.restore(); g.globalAlpha = on ? 1 : .6; g.fillStyle = on ? t.colour : "#333c50"; g.fillText(t.name, 0, y + rh / 2); });
    g.globalAlpha = 1; g.fillStyle = "#c93b26"; g.fillRect(x0 + .8 * px - 1, 0, 2, h);
  }
  function draw(stamp = 0) {
    if (screen.classList.contains("begun")) captions = true;
    const s = find(now); c.setTransform(cv.width / W, 0, 0, cv.width / W, 0, 0); c.clearRect(0, 0, W, H); c.save(); c.beginPath(); c.rect(0, 0, W, H); c.clip(); s.draw(c, now - s.at); grain(c, now); c.restore();
    if (s !== shot) { shot?.el.classList.remove("on"); shot = s; s.el.classList.add("on"); $("shot").textContent = s.name; $("lens").textContent = `Shot ${F.shots.indexOf(s) + 1} of ${F.shots.length}. ${s.lens}.`; idle = 0; }
    if (stamp - idle > 180 || !stamp) { idle = stamp; measure(); } if (rig) overlay();
    const n = F.script.findLastIndex(r => r.t <= now + .001); if (n !== line) { rows[line]?.classList.remove("on"); line = n; const li = rows[n], ol = $("script"); if (li) { li.classList.add("on"); ol.scrollTop = li.offsetTop - ol.offsetTop - ol.clientHeight / 2 + li.clientHeight / 2; } }
    head.style.left = now / F.len * 100 + "%"; $("clock").textContent = `${time(now)} / ${time(F.len)}`; reel.setAttribute("aria-valuenow", Math.floor(now)); reel.setAttribute("aria-valuetext", `${time(now)}, ${s.name}`); score();
  }
  // a sound clock moves in steps, so the picture's own clock runs between them
  function tick(stamp) { if (!playing) return; const step = Math.min(.1, (stamp - (last || stamp)) / 1000); last = stamp; now = Math.min(F.len, now + step); const off = sound.currentTime - now; if (!sound.paused && sound.readyState > 2) now += Math.abs(off) > .12 ? off : off * .06; if (now >= F.len - .02 || sound.ended) { stop(); now = F.len - .02; screen.classList.remove("begun"); return draw(); } draw(stamp); requestAnimationFrame(tick); }
  function play() { if (playing) return; if (now >= F.len - .1) seek(0); if (!screen.classList.contains("begun") && now === poster) now = 0; screen.classList.add("begun", "playing"); playing = true; last = 0; sound.currentTime = now; sound.play().catch(() => {}); $("play").setAttribute("aria-label", "Pause"); requestAnimationFrame(tick); }
  function stop() { playing = false; screen.classList.remove("playing"); sound.pause(); $("play").setAttribute("aria-label", "Play"); }
  function seek(t) { now = clamp(t, 0, F.len - .02); screen.classList.add("begun"); try { sound.currentTime = now; } catch {} last = 0; if (!playing) draw(); }
  const poster = F.poster; now = poster; const toggle = () => playing ? stop() : play();
  cv.onclick = $("play").onclick = $("big").onclick = toggle; $("rig").onclick = () => { rig = !rig; $("rig").setAttribute("aria-pressed", rig); $("rig").textContent = rig ? "Hide the rig" : "Show the rig"; if (!playing) draw(); };
  $("full").onclick = () => document.fullscreenElement ? document.exitFullscreen() : (screen.requestFullscreen || screen.webkitRequestFullscreen)?.call(screen); if (!screen.requestFullscreen && !screen.webkitRequestFullscreen) $("full").hidden = true;
  const place = ev => { const r = reel.getBoundingClientRect(); seek((ev.clientX - r.left) / r.width * F.len); }; reel.onpointerdown = ev => { drag = true; reel.setPointerCapture(ev.pointerId); place(ev); }; reel.onpointermove = ev => drag && place(ev); reel.onpointerup = reel.onpointercancel = () => drag = false;
  addEventListener("keydown", ev => { if (ev.metaKey || ev.ctrlKey || ev.altKey) return; if (ev.key === " " && !/BUTTON|A/.test(document.activeElement.tagName)) { ev.preventDefault(); toggle(); } if (ev.key === "ArrowRight") seek(now + 2); if (ev.key === "ArrowLeft") seek(now - 2); if (ev.key === "r") $("rig").click(); if (ev.key === "f") $("full").click(); });
  if (matchMedia("(hover: none)").matches) screen.classList.add("touch"); addEventListener("resize", () => { size(); if (!playing) draw(); }); document.addEventListener("fullscreenchange", () => { size(); if (!playing) draw(); });
  size(); captions = false; draw(); window.film = { seek, play, stop, draw, F, get now() { return now; }, get playing() { return playing; } };
  music = await (await fetch(`audio/${id}.json`)).json();  $("n2").textContent = music.tracks.reduce((a, t) => a + t.notes.length / 3, 0).toLocaleString("en"); if (!playing) draw(); window.ready = true;
})();
