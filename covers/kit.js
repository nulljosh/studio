// The drawing kit for the covers. Everything is drawn on a 600 by 600 square.
const TAU = Math.PI * 2, COVERS = {};
const rnd = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
let c;
const box = (x, y, w, h, f) => { c.fillStyle = f; c.fillRect(x, y, w, h); };
const paint = (f, s, lw) => { if (f) { c.fillStyle = f; c.fill(); } if (s) { c.strokeStyle = s; c.lineWidth = lw || 4; c.lineCap = c.lineJoin = "round"; c.stroke(); } };
const round = (x, y, w, h, r, f, s, lw) => { c.beginPath(); c.roundRect(x, y, w, h, r); paint(f, s, lw); };
const oval = (x, y, a, b, f, s, lw, turn = 0) => { c.beginPath(); c.ellipse(x, y, a, b, turn, 0, TAU); paint(f, s, lw); };
const dot = (x, y, r, f, s, lw) => oval(x, y, r, r, f, s, lw);
const poly = (p, f, s, lw) => { c.beginPath(); for (let i = 0; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); c.closePath(); paint(f, s, lw); };
const line = (p, s, lw = 4) => { c.beginPath(); for (let i = 0; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); paint(null, s, lw); };
const path = (d, f, s, lw) => { const p = new Path2D(d); if (f) { c.fillStyle = f; c.fill(p); } if (s) { c.strokeStyle = s; c.lineWidth = lw || 4; c.lineCap = c.lineJoin = "round"; c.stroke(p); } };
const at = (x, y, k, turn, fn) => { c.save(); c.translate(x, y); c.rotate(turn * Math.PI / 180); Array.isArray(k) ? c.scale(...k) : c.scale(k, k); fn(); c.restore(); };
const clip = (d, fn) => { c.save(); c.clip(new Path2D(d)); fn(); c.restore(); };
const fade = (y0, y1, ...cols) => { const g = c.createLinearGradient(0, y0, 0, y1); cols.forEach((k, i) => g.addColorStop(i / (cols.length - 1), k)); return g; };
const sky = (...cols) => box(0, 0, 600, 600, fade(0, 600, ...cols));
const glow = (x, y, r, col) => { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col); g.addColorStop(1, col.slice(0, 7) + "00"); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); };
const rays = (x, y, n, col, off = 0) => { for (let i = 0; i < n; i++) { const a = (i + off) / n * TAU, b = a + TAU / n / 2; poly([x, y, x + 900 * Math.cos(a), y + 900 * Math.sin(a), x + 900 * Math.cos(b), y + 900 * Math.sin(b)], col); } };
const stars = (n, col, h = 600, seed = 0) => { for (let i = 0; i < n; i++) dot(rnd(i + seed) * 600, rnd(i + 50 + seed) * h, .8 + rnd(i + 99) * 2, col); };
const hills = (y, amp, col, seed = 1) => { let d = `M0 600V${y}`; for (let x = 0; x <= 600; x += 10) d += `L${x} ${y + Math.sin(x / 90 + seed) * amp + Math.sin(x / 41 + seed * 3) * amp * .35}`; path(d + "V600Z", col); };
const shade = (a = .25) => { const g = c.createRadialGradient(300, 280, 220, 300, 300, 440); g.addColorStop(0, "rgba(10,10,30,0)"); g.addColorStop(1, `rgba(10,10,30,${a})`); c.fillStyle = g; c.fillRect(0, 0, 600, 600); };
// Title lettering. o: a align, turn degrees, ls letter spacing, max width, s outline colour, lw outline width
const text = (s, x, y, size, f, font, o = {}) => { c.save(); c.translate(x, y); c.rotate((o.turn || 0) * Math.PI / 180); c.textAlign = o.a || "center"; c.textBaseline = "alphabetic"; c.letterSpacing = `${o.ls || 0}px`;
  const set = z => c.font = font.includes("$") ? font.replace("$", z + "px") : `${o.w || 700} ${z}px "${font}"`; set(size); const w = c.measureText(s).width, max = o.max || 540; if (w > max) set(size * max / w);
  if (o.s) { c.strokeStyle = o.s; c.lineWidth = o.lw || 10; c.lineJoin = "round"; c.strokeText(s, 0, 0); } c.fillStyle = f; c.fillText(s, 0, 0); c.restore(); };
const grain = (a = .055) => { const g = c.getImageData(0, 0, c.canvas.width, c.canvas.height), d = g.data; for (let i = 0; i < d.length; i += 4) { const v = (rnd(i * .0137) - .5) * 255 * a; d[i] += v; d[i + 1] += v; d[i + 2] += v; } c.putImageData(g, 0, 0); };
