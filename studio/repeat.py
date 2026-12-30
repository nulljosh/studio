"""How much of a song has been heard before? A bar counts as a repeat when its chords, bass and tune all match an earlier bar. python3 repeat.py kanye mac"""
import importlib, sys; from collections import defaultdict
def share(s):
    bars = defaultdict(set)
    for k, t, d, p, v in s.ev:
        if k != "dr": bars[int((t + .06) // s.m)].add((k, round(((t + .06) % s.m) * 2), p))
    seen, n = set(), 0
    for b in sorted(bars): f = frozenset(x[1:] for x in bars[b]); n += f in seen; seen.add(f)
    chords, m = set(), 0
    for b in sorted(bars): f = frozenset(p % 12 for _, _, p in bars[b]); m += f in chords; chords.add(f)
    return n / len(bars), m / len(bars)
if __name__ == "__main__":
    sys.path[:0] = ["songs", "build/keep"]
    for n in sys.argv[1:]: a, b = share(importlib.import_module(n).s); print(f"{n}: {a:.0%} of bars are exact repeats, {b:.0%} reuse the same set of notes")
