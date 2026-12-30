"""Marks a finished song from its audio and its score. qa.mark(song, wav, mp3, level_errors) -> (passed, total, [problems])"""
import array, math, re, subprocess

def syllables(line):
    n = 0
    for w in re.findall(r"[a-z']+", line.lower().replace("(spoken)", "")):
        w = w.replace("'", "")
        k = len(re.findall(r"[aeiouy]+", w))
        if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and k > 1: k -= 1
        if w.endswith("ed") and len(w) > 3 and w[-3] not in "td" and k > 1: k -= 1
        if w.endswith("les") and k > 1 and w[-4] not in "aeiou": pass
        n += max(1, k)
    return n

def env(f, rate=20):
    """loudness of each twentieth of a second, left and right, in dB"""
    a = array.array("f", subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", "8000", "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout)
    n = 8000 // rate * 2; db = lambda x: 10 * math.log10(sum(v * v for v in x) / max(1, len(x)) + 1e-12)
    return [(db(a[i:i + n:2]), db(a[i + 1:i + n:2])) for i in range(0, len(a) - n, n)], rate

def mark(s, wav, mp3, off, voice=None):
    e, r = env(wav); m = [10 * math.log10((10 ** (a / 10) + 10 ** (b / 10)) / 2) for a, b in e]
    end = s.sec_of(s.t); bad, marks = [], []
    def ck(name, ok, note=""): marks.append(ok); ok or bad.append(f"{name} {note}".strip())
    mean = lambda a, z: 10 * math.log10(sum(10 ** (x / 10) for x in m[int(a * r):max(int(a * r) + 1, int(z * r))]) / max(1, int(z * r) - int(a * r)))
    ck("length", 120 <= end <= 330, f"{end:.0f}s")
    ck("levels", max(map(abs, off.values())) <= 1.5, str(off))
    gap = run = 0
    for x in m[int(.5 * r):int((end - 4) * r)]: run = run + 1 if x < -50 else 0; gap = max(gap, run)
    ck("silence inside", gap / r <= 1.2, f"{gap / r:.1f}s")
    ck("starts on time", max(m[:int(1.5 * r)]) > -45)
    ck("rings out", m[-2] < -35, f"ends at {m[-2]:.0f} dB")
    l, q = (10 * math.log10(sum(10 ** (x[i] / 10) for x in e) / len(e)) for i in (0, 1)); ck("left and right even", abs(l - q) <= 1.6, f"{l - q:+.1f} dB")
    sec = [(n, mean(s.sec_of(t) + .1, s.sec_of(t + k * s.m)), v) for t, k, n, v in s.secs]
    ho = [x[1] for x in sec if re.search("Chorus|Hook|Fiddle|Head|New beat", x[0])]; ve = [x[1] for x in sec if re.match("Verse|Solo|Intro", x[0])]
    lift = sum(ho) / max(1, len(ho)) - sum(ve) / max(1, len(ve)); ck("chorus lifts", lift >= 1.2, f"{lift:.1f} dB")
    ck("sections differ", max(x[1] for x in sec) - min(x[1] for x in sec) >= 4, f"{max(x[1] for x in sec) - min(x[1] for x in sec):.1f} dB")
    hooks = [tuple(p for _, _, p in g) for g in s.leads if len(g) > 7]; ck("tune comes back", max((sum(h[:12] == k[:12] for k in hooks) for h in hooks), default=0) >= 2)
    st = [(t, d, p) for g in s.leads for t, d, p in g if t % 1 == 0]
    on = sum(p % 12 in next(c for c in s.chords if c[0] <= t + 1e-6 < c[0] + c[1])[3] for t, d, p in st if t < s.chords[-1][0] + s.chords[-1][1]) / max(1, len(st)); ck("tune fits the chords", on >= .72, f"{on:.0%}")
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", mp3, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i, lra, pk = (float(re.findall(x, o)[-1]) for x in (r"I:\s+(-?[\d.]+) LUFS", r"LRA:\s+([\d.]+) LU", r"Peak:\s+(-?[\d.]+) dBFS"))
    ck("loudness", abs(i + 14) <= .6, f"{i}"); ck("no clipping", pk <= -.8, f"{pk}")
    fit = []
    for (t, k, n, v), (_, _, w) in zip(s.secs, s.sheet):
        if not w.strip() or "spoken" in w: continue
        sung = sum(t <= x[0] < t + k * s.m for g in s.leads for x in g); y = sum(map(syllables, w.strip().splitlines()))
        if sung > y * .5: fit.append((n, y, sung))
    off_ = [f for f in fit if not .72 <= f[2] / max(1, f[1]) / max(1, round(f[2] / max(1, f[1]))) <= 1.4]  # a hook may be sung twice; ck("words fit the tune", not off_, str(off_))
    t = subprocess.run(["uv", "run", "-q", "--with", "numpy", "python", "-c", f"import tone,sys; print(*[round(float(v-w),1) for v,w in zip(tone.bands(sys.argv[1])[0], tone.WANT)])", mp3], capture_output=True, text=True).stdout.split()
    t = [float(x) for x in t]; ck("bass is there", min(t[1:4]) >= -3, f"60 to 500 Hz off by {t[1:4]}"); ck("not tinny", max(t[5:8]) <= 3, f"1 to 8 kHz off by {t[5:8]}")
    if voice:
        import json; v = json.load(open(voice)); low = [x for x in v if x[2] < .6]; av = sum(x[2] for x in v) / max(1, len(v))
        ck("every part of the voice is clear", not low, str(low)); ck("words understood overall", av >= .75, f"{av:.0%}")
    print(f"  QA {sum(marks)}/{len(marks)}  {i} LUFS, range {lra}, lift {lift:.1f} dB", "A+" if all(marks) else "| " + "; ".join(bad), flush=True)
    return all(marks), bad
