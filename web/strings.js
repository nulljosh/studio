// The footer is a guitar: run a finger or the mouse across the strings and they ring.
(() => {
  const canvas = document.getElementById("strings"), pen = canvas.getContext("2d"), style = getComputedStyle(document.documentElement);
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const strings = [["bass", 82.41], ["horns", 110], ["keys", 146.83], ["lead", 196], ["guitar", 246.94], ["drums", 329.63]].map(([kind, pitch], i) => ({ colour: style.getPropertyValue("--" + kind).trim(), pitch, thick: 5 - i * .6, hit: -9, x: .5 }));
  let sound = null, last = null, frame = 0;
  const place = i => canvas.clientHeight * (i + 1) / (strings.length + 1);

  function draw() {
    const ratio = devicePixelRatio || 1, w = canvas.clientWidth, h = canvas.clientHeight, now = performance.now() / 1000;
    if (canvas.width !== Math.round(w * ratio)) { canvas.width = Math.round(w * ratio); canvas.height = Math.round(h * ratio); }
    pen.setTransform(ratio, 0, 0, ratio, 0, 0); pen.clearRect(0, 0, w, h);
    let moving = false;
    strings.forEach((s, i) => {
      const age = now - s.hit, bend = still.matches || age > 1.6 ? 0 : 11 * Math.exp(-age * 3.2) * Math.cos(age * (46 + i * 7)), y = place(i);
      if (bend) moving = true;
      pen.strokeStyle = s.colour; pen.lineWidth = s.thick; pen.beginPath(); pen.moveTo(0, y); pen.quadraticCurveTo(s.x * w, y + bend * 2, w, y); pen.stroke();
    });
    frame = moving ? requestAnimationFrame(draw) : 0;
  }
  function pluck(i, x) {
    const s = strings[i]; s.hit = performance.now() / 1000; s.x = x / canvas.clientWidth;
    if (!frame) frame = requestAnimationFrame(draw);
    if (!sound || sound.state !== "running") return;
    // a plucked string: a short burst of noise going round a loop that softens it each time
    const rate = sound.sampleRate, size = Math.round(rate / s.pitch), data = new Float32Array(Math.round(rate * 1.8)), loop = Float32Array.from({ length: size }, () => Math.random() * 2 - 1);
    for (let n = 0; n < data.length; n++) { const a = n % size, b = (a + 1) % size; data[n] = loop[a]; loop[a] = (loop[a] + loop[b]) * .498; }
    const buffer = sound.createBuffer(1, data.length, rate); buffer.copyToChannel(data, 0);
    const source = sound.createBufferSource(), level = sound.createGain(); level.gain.setValueAtTime(.22, sound.currentTime); level.gain.linearRampToValueAtTime(0, sound.currentTime + 1.8);
    source.buffer = buffer; source.connect(level).connect(sound.destination); source.start();
  }
  function wake() { sound ||= new (window.AudioContext || window.webkitAudioContext)(); return sound.resume(); }
  const y = e => e.clientY - canvas.getBoundingClientRect().top, x = e => e.clientX - canvas.getBoundingClientRect().left;
  canvas.addEventListener("pointerdown", async e => { const py = y(e), px = x(e); await wake(); last = py; pluck(strings.reduce((best, _, i) => Math.abs(place(i) - py) < Math.abs(place(best) - py) ? i : best, 0), px); });
  canvas.addEventListener("pointermove", e => { const py = y(e); if (last !== null) strings.forEach((_, i) => { const p = place(i); if ((last < p) !== (py < p)) pluck(i, x(e)); }); last = py; });
  for (const name of ["pointerleave", "pointerup"]) canvas.addEventListener(name, e => { if (name === "pointerleave" || e.pointerType !== "mouse") last = null; });
  addEventListener("resize", draw);
  draw();
})();
