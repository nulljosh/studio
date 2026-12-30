"""python3 words.py song ...: does each sung part have about as many notes as syllables?"""
import importlib, sys
sys.path.insert(0, "songs"); from qa import syllables
for n in sys.argv[1:]:
    s = importlib.import_module(n).s
    for (t, k, nm, v), (_, _, w) in zip(s.secs, s.sheet):
        if not w.strip() or "spoken" in w: continue
        y = sum(map(syllables, w.strip().splitlines())); m = sum(t <= x[0] < t + k * s.m for g in s.leads for x in g); r = m / y
        if r > .5 and not .72 <= r / max(1, round(r)) <= 1.4: print(n, nm, y, "syllables", m, "notes  <- fix")
