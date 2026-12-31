// Plays a song and draws its real notes, one row for each instrument.
(() => {
  const $ = id => document.getElementById(id), audio = $("audio"), roll = $("roll"), pen = roll.getContext("2d");
  const still = matchMedia("(prefers-reduced-motion: reduce)"), style = getComputedStyle(document.documentElement);
  const KINDS = ["lead", "voices", "guitar", "keys", "bells", "horns", "bass", "drums"];
  const COLOUR = Object.fromEntries(KINDS.map(k => [k, style.getPropertyValue("--" + k).trim()]));
  const SPAN = 7, HEAD = .3; // seconds on screen, and where "now" sits
  let songs = [], at = 0, score = null, wanted = 0, frame = 0;

  const clock = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
  const icon = (button, name) => button.querySelector("use").setAttribute("href", "#i-" + name);
  // the last entry that has started, found by halving
  const latest = (list, t) => { let lo = 0, hi = list.length; while (lo < hi) { const m = (lo + hi) >> 1; if (list[m][0] <= t) lo = m + 1; else hi = m; } return lo - 1; };

  function prepare(data) {
    for (const track of data.tracks) {
      const flat = track.notes, notes = [];
      let low = 127, high = 0, longest = 0;
      for (let i = 0; i < flat.length; i += 3) {
        notes.push([flat[i], flat[i + 1], flat[i + 2]]);
        low = Math.min(low, flat[i + 2]); high = Math.max(high, flat[i + 2]); longest = Math.max(longest, flat[i + 1]);
      }
      Object.assign(track, { notes, low, high: Math.max(high, low + 6), longest });
    }
    data.tracks.sort((a, b) => KINDS.indexOf(a.kind) - KINDS.indexOf(b.kind));
    return data;
  }

  function draw() {
    const ratio = Math.min(devicePixelRatio || 1, 2), w = roll.clientWidth, h = roll.clientHeight;
    if (roll.width !== Math.round(w * ratio) || roll.height !== Math.round(h * ratio)) { roll.width = Math.round(w * ratio); roll.height = Math.round(h * ratio); }
    pen.setTransform(ratio, 0, 0, ratio, 0, 0);
    pen.clearRect(0, 0, w, h);
    if (!score) return;
    const now = audio.currentTime, from = still.matches ? Math.floor(now / SPAN) * SPAN : now - SPAN * HEAD, to = from + SPAN;
    const gap = 3, row = (h - gap * (score.tracks.length - 1)) / score.tracks.length, x = t => (t / 100 - from) / SPAN * w;
    score.tracks.forEach((track, i) => {
      const top = i * (row + gap), colour = COLOUR[track.kind];
      pen.globalAlpha = .13; pen.fillStyle = colour; pen.fillRect(0, top, w, row);
      const thick = Math.max(2.5, Math.min(6, (row - 8) / (track.high - track.low + 1)));
      for (let n = latest(track.notes, to * 100); n >= 0; n--) {
        const [start, length, pitch] = track.notes[n];
        if (start + track.longest < from * 100) break;
        if (start + length < from * 100) continue;
        const sounding = start <= now * 100 && now * 100 < start + Math.max(length, 12), left = x(start);
        const y = top + 4 + (row - 8 - thick) * (1 - (pitch - track.low) / (track.high - track.low));
        pen.globalAlpha = sounding ? 1 : start / 100 < now ? .38 : .78;
        pen.fillStyle = sounding ? "#fff" : colour;
        pen.beginPath(); pen.roundRect(left, y, Math.max(3, x(start + length) - left - 1), thick, thick / 2); pen.fill();
      }
    });
    pen.globalAlpha = 1;
    pen.fillStyle = "#fff"; pen.fillRect(x(now * 100) - 1, 0, 2, h);
    pen.font = "600 12px " + style.getPropertyValue("--font"); pen.textBaseline = "middle";
    score.tracks.forEach((track, i) => { // names sit on a dark tab, so notes never run through them
      const top = i * (row + gap), wide = pen.measureText(track.name).width + 16, tall = Math.min(20, row - 2);
      pen.globalAlpha = .82; pen.fillStyle = "#14161d"; pen.beginPath(); pen.roundRect(6, top + (row - tall) / 2, wide, tall, 6); pen.fill();
      pen.globalAlpha = 1; pen.fillStyle = COLOUR[track.kind]; pen.fillText(track.name, 14, top + row / 2 + .5);
    });
  }

  function tell() {
    const now = audio.currentTime, song = songs[at], full = song.seconds, t = now * 100;
    $("clock").textContent = `${clock(now)} / ${clock(full)}`;
    if (document.activeElement !== $("seek") || !dragging) $("seek").value = now / full * 1000;
    $("seek").style.setProperty("--at", `${now / full * 100}%`); $("mini").style.setProperty("--at", `${now / full * 100}%`);
    $("seek").setAttribute("aria-valuetext", `${clock(now)} of ${clock(full)}`);
    if (!score) return;
    const part = score.parts[Math.max(0, latest(score.parts, t))]; $("part").textContent = part[1];
    const i = latest(score.words, t), on = i >= 0 && t < score.words[i][1], line = on ? score.words[i][2] : "", next = score.words[i + 1];
    const soon = next && next[0] - t < 1200 ? next[2] : "";
    if ($("line").textContent !== (line || "\u00a0")) $("line").textContent = line || "\u00a0";
    if ($("next").textContent !== (soon || "\u00a0")) $("next").textContent = soon || "\u00a0";
  }
  const show = () => { draw(); tell(); };
  function run() { show(); frame = audio.paused ? 0 : requestAnimationFrame(run); }

  const small = song => `/covers/${song.id}-s.jpg`;
  async function choose(i, start) {
    at = (i + songs.length) % songs.length;
    const song = songs[at], ticket = ++wanted;
    score = null; audio.src = `/songs/${song.id}.mp3`; dragging = false;
    $("title").textContent = song.title; $("like").textContent = `In the style of ${song.like}`; $("mini-title").textContent = song.title; $("mini-like").textContent = `In the style of ${song.like}`; $("cover").src = $("mini-cover").src = small(song);
    $("line").textContent = "\u00a0"; $("next").textContent = song.about || "\u00a0"; $("part").textContent = "";
    document.querySelectorAll(".tape button").forEach(b => b.setAttribute("aria-current", +b.dataset.i === at));
    if (start) { audio.play().catch(stopped); history.replaceState(null, "", `?song=${song.id}`); } // so the address can be shared
    if ("mediaSession" in navigator) navigator.mediaSession.metadata = new MediaMetadata({ title: song.title, artist: `In the style of ${song.like}`, album: "Studio", artwork: [{ src: `/covers/${song.id}.jpg`, sizes: "800x800", type: "image/jpeg" }] });
    const answer = await fetch(`/songs/${song.id}.json`);
    if (!answer.ok) throw new Error(`no notes for ${song.id}`);
    const data = prepare(await answer.json());
    if (ticket === wanted) { score = data; show(); if (!start) $("next").textContent = song.about; }
  }
  function stopped(error) { if (error.name !== "AbortError") { $("line").textContent = "This song wouldn't play."; $("next").textContent = "Check your connection and press play again."; } }

  // Finding a song: words typed in the box, and one kind of music. Next and back stay inside what is showing.
  let shelf = "", shown = [], open = false;  // the full list starts folded so the films are not a mile down the page
  const plain = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  function find() {
    const words = plain($("look").value).split(/\s+/).filter(Boolean);
    shown = songs.map((_, i) => i).filter(i => { const s = songs[i], all = plain(`${s.title} ${s.like} ${s.about} ${s.shelf}`); return (!shelf || s.shelf === shelf) && words.every(w => all.includes(w)); });
    const fold = matchMedia("(min-width:760px)").matches ? 20 : 12, folded = !open && !shelf && !words.length && shown.length > fold;
    const see = new Set(folded ? shown.slice(0, fold) : shown); $("rest").hidden = !folded; $("more").textContent = `Show all ${shown.length} songs`;
    [...$("tape").children].forEach((li, i) => { li.hidden = !see.has(i); });
    for (const b of $("shelves").children) b.setAttribute("aria-pressed", b.dataset.shelf === shelf);
    $("none").hidden = shown.length > 0; $("count").textContent = shown.length ? `${shown.length} ${shown.length === 1 ? "song" : "songs"}` : "";
  }
  function step(by) { const list = shown.length ? shown : songs.map((_, i) => i), i = list.indexOf(at); return i < 0 ? list[0] : list[(i + by + list.length) % list.length]; }
  $("look").oninput = find;
  $("more").onclick = () => { const first = $("tape").querySelector("li[hidden] button"); open = true; find(); if (first) first.focus({ preventScroll: true }); };
  $("all").onclick = () => { $("look").value = ""; shelf = ""; find(); $("look").focus(); };
  $("any").onclick = () => { const list = (shown.length > 1 ? shown : songs.map((_, i) => i)).filter(i => i !== at); choose(list[Math.floor(Math.random() * list.length)], true); };
  $("share").onclick = async () => {
    const s = songs[at], link = { title: s.title, text: `${s.title}. In the style of ${s.like}.`, url: `${location.origin}/?song=${s.id}` };
    try { if (navigator.share) return await navigator.share(link); await navigator.clipboard.writeText(link.url); $("next").textContent = "Link copied."; $("share").setAttribute("aria-label", "Link copied"); setTimeout(() => $("share").setAttribute("aria-label", "Share this song"), 2500); } catch {}
  };

  const toggle = () => audio.paused ? audio.play().catch(stopped) : audio.pause();

  let dragging = false;
  $("seek").addEventListener("input", e => { dragging = true; audio.currentTime = e.target.value / 1000 * songs[at].seconds; show(); });
  $("seek").addEventListener("change", () => { dragging = false; });
  for (const id of ["play", "mini-play"]) $(id).onclick = toggle;
  for (const id of ["skip", "mini-skip"]) $(id).onclick = () => choose(step(1), true);
  $("back").onclick = () => { if (audio.currentTime > 4) { audio.currentTime = 0; show(); } else choose(step(-1), !audio.paused); };
  roll.onclick = toggle;
  const deck = $("deck"); let away = false;
  const mini = () => document.body.classList.toggle("playing-away", away && !audio.paused);
  new IntersectionObserver(([e]) => { away = !e.isIntersecting; mini(); }).observe(deck);
  const films = [...document.querySelectorAll(".films video")];  // one thing plays at a time
  films.forEach(v => v.addEventListener("play", () => { v.classList.add("seen"); audio.pause(); films.forEach(o => o !== v && o.pause()); }));
  audio.addEventListener("play", () => films.forEach(v => v.pause()));
  audio.addEventListener("play", () => { for (const id of ["play", "mini-play"]) { icon($(id), "pause"); $(id).setAttribute("aria-label", "Pause"); } mark(); mini(); if (!frame) run(); });
  audio.addEventListener("pause", () => { for (const id of ["play", "mini-play"]) { icon($(id), "play"); $(id).setAttribute("aria-label", "Play"); } mark(); mini(); });
  audio.addEventListener("seeked", show);
  audio.addEventListener("ended", () => choose(step(1), true));
  audio.addEventListener("error", () => { if (audio.currentSrc) stopped({ name: "load" }); });
  const mark = () => document.querySelectorAll(".tape button").forEach(b => icon(b, +b.dataset.i === at && !audio.paused ? "pause" : "play"));
  addEventListener("resize", draw);
  addEventListener("keydown", e => { if (e.code === "Space" && e.target === document.body) { e.preventDefault(); toggle(); } });
  if ("mediaSession" in navigator) { navigator.mediaSession.setActionHandler("nexttrack", () => choose(step(1), true)); navigator.mediaSession.setActionHandler("previoustrack", () => choose(step(-1), true)); }

  fetch("/songs/index.json").then(r => r.json()).then(list => {
    songs = list;
    songs.forEach((song, i) => {
      const li = document.createElement("li"), b = document.createElement("button");
      b.dataset.i = i;
      b.innerHTML = `<i><img alt="" width="400" height="400" loading="lazy"><svg aria-hidden="true"><use href="#i-play"/></svg></i><b></b><small></small>`;
      b.querySelector("img").src = small(song); b.querySelector("b").textContent = song.title; b.querySelector("small").textContent = `In the style of ${song.like}`;
      b.onclick = () => i === at && (audio.currentTime || !audio.paused) ? toggle() : choose(i, true);
      li.append(b); $("tape").append(li);
    });
    for (const name of ["", ...new Set(songs.map(s => s.shelf).sort())]) { const b = document.createElement("button"); b.dataset.shelf = name; b.textContent = name || "All"; b.onclick = () => { shelf = name; find(); }; $("shelves").append(b); }
    find();
    return choose(Math.max(0, songs.findIndex(s => s.id === new URLSearchParams(location.search).get("song"))), false);
  }).catch(() => { $("title").textContent = "The songs didn't load"; $("like").textContent = "Reload the page to try again."; });
})();
