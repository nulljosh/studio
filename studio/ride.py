"""Rides the faders: s.ride = {"section name": dB} turns whole sections up or down, with a short slide between them."""
import os, subprocess
def ride(s, wav):
    moves = getattr(s, "ride", {}); names = [n for _, _, n, _ in s.secs]; assert all(k in names for k in moves), (moves, names)
    if not moves: return
    pts = [(s.sec_of(t), moves.get(n, 0)) for t, _, n, _ in s.secs]; ex = f"{pts[0][1]}"
    for (_, a), (t, b) in zip(pts, pts[1:]):
        if a != b: ex += f"+({b - a})*clip((t-{t - .12:.3f})/.12\\,0\\,1)"
    out = wav[:-4] + "-ride.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", f"volume='pow(10\\,({ex})/20)':eval=frame", "-c:a", "pcm_f32le", out], check=True); os.replace(out, wav)
