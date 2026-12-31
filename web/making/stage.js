// The drawing kit every film shares. A frame is a pure function of time, so a film can be played, scrubbed or filmed one frame at a time.
const W = 960, TAU = Math.PI * 2;
let H = 700;   // each film sets its own height
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, k) => a + (b - a) * k;
const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); }, span = (t, a, b) => clamp((t - a) / (b - a));
const rnd = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const stills = new Map();
// Things that never move are drawn once and kept.
function still(key, w, h, c, paint) {
  const k = Math.min(3, Math.ceil((Math.abs(c.getTransform().a) || 1) * 2) / 2), id = `${key}@${k.toFixed(2)}`; let s = stills.get(id);
  if (!s) { s = document.createElement("canvas"); s.width = Math.ceil(w * k); s.height = Math.ceil(h * k); const g = s.getContext("2d"); g.scale(k, k); paint(g); stills.set(id, s); if (stills.size > 90) stills.delete(stills.keys().next().value); }
  return s;
}
const put = (c, key, x, y, w, h, paint) => c.drawImage(still(key, w, h, c, paint), x, y, w, h);
const box = (c, x, y, w, h, f) => { c.fillStyle = f; c.fillRect(x, y, w, h); };
function round(c, x, y, w, h, r, f, s, lw = 2) { c.beginPath(); c.roundRect(x, y, w, h, r); if (f) { c.fillStyle = f; c.fill(); } if (s) { c.strokeStyle = s; c.lineWidth = lw; c.stroke(); } }
function oval(c, x, y, a, b, f, s, lw = 2, turn = 0) { c.beginPath(); c.ellipse(x, y, Math.max(0, a), Math.max(0, b), turn, 0, TAU); if (f) { c.fillStyle = f; c.fill(); } if (s) { c.strokeStyle = s; c.lineWidth = lw; c.stroke(); } }
function shape(c, d, f, s, lw = 2) { const p = new Path2D(d); if (f) { c.fillStyle = f; c.fill(p); } if (s) { c.strokeStyle = s; c.lineWidth = lw; c.lineCap = c.lineJoin = "round"; c.stroke(p); } }
function line(c, pts, s, lw = 2, cap = "round") { c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.strokeStyle = s; c.lineWidth = lw; c.lineCap = cap; c.lineJoin = "round"; c.stroke(); }
const at = (c, x, y, k, turn, fn) => { c.save(); c.translate(x, y); if (turn) c.rotate(turn); if (Array.isArray(k)) c.scale(k[0], k[1]); else c.scale(k, k); fn(c); c.restore(); };
function type(c, s, x, y, size, f, o = {}) { c.font = `${o.w || 600} ${size}px Jost, Futura, "Century Gothic", sans-serif`; c.textAlign = o.align || "center"; c.textBaseline = "middle"; if ("letterSpacing" in c) c.letterSpacing = `${o.gap ?? 0}px`; if (o.stroke) { c.strokeStyle = o.stroke; c.lineWidth = o.lw || 5; c.lineJoin = "round"; c.strokeText(s, x, y); } c.fillStyle = f; c.fillText(s, x, y); if ("letterSpacing" in c) c.letterSpacing = "0px"; }
const tint = (hex, k) => { const n = parseInt(hex.slice(1), 16), f = v => Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k); return `rgb(${f(n >> 16)},${f(n >> 8 & 255)},${f(n & 255)})`; };
// Rain falls the same way every time the film plays.
function rain(c, t, n, a = .5, x0 = 0, y0 = 0, w = W, h = H, col = "#fff") {
  c.save(); c.beginPath(); c.rect(x0, y0, w, h); c.clip(); c.strokeStyle = col; c.lineCap = "round";
  for (let i = 0; i < n; i++) { const s = .8 + rnd(i + 9) * .7, y = y0 + ((rnd(i) * 1.3 + t * 1.55 * s) % 1.2) * h - h * .1, x = x0 + rnd(i + 77) * (w + 60) - (y - y0) * .06; c.globalAlpha = a * (.35 + .65 * rnd(i + 5)); c.lineWidth = 1.1 + s * .7; c.beginPath(); c.moveTo(x, y); c.lineTo(x - 1.6, y + 15 * s); c.stroke(); }
  c.restore();
}
let speck;
function grain(c, t, amount = .07) {
  if (!speck) { speck = document.createElement("canvas"); speck.width = speck.height = 256; const g = speck.getContext("2d"), d = g.createImageData(256, 256); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (rnd(i * .37) - .5) * 210; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); }
  const f = Math.floor(t * 12); c.save(); c.globalCompositeOperation = "overlay"; c.globalAlpha = amount;
  const ox = rnd(f) * 256, oy = rnd(f + 3) * 256; for (let x = -ox; x < W; x += 256) for (let y = -oy; y < H; y += 256) c.drawImage(speck, x, y); c.restore();
  const v = c.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * .92); v.addColorStop(0, "rgba(20,20,45,0)"); v.addColorStop(1, "rgba(20,20,45,.2)"); c.fillStyle = v; c.fillRect(0, 0, W, H);
}
let captions = true;   // off for the still picture before the film starts
const FILMS = {};
