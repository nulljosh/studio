"""Sits the voice in the band: same loudness as the band under it, minus a little, and the band dips 2 dB while someone sings."""
import json, math, re, subprocess
VOICE = "highpass=f=130,equalizer=f=260:t=q:w=1:g=-4.5,equalizer=f=3200:t=q:w=1.1:g=3,equalizer=f=9500:t=q:w=.8:g=2,deesser=i=.35,acompressor=threshold=-22dB:ratio=3.2:attack=6:release=110:makeup=1"
def lufs(f, af="anull"):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", af + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
def mix(s, band, dry, wet, out, over=-2.0):
    parts = [(s.sec_of(t), s.sec_of(t + n * s.m)) for (t, n, _, _), (_, _, w) in zip(s.secs, s.sheet) if w.strip()]
    pick = "aselect='" + "+".join(f"between(t,{a:.2f},{z:.2f})" for a, z in parts) + "',asetpts=N/SR/TB"
    b, v = lufs(band, pick), lufs(dry, VOICE)   # the meter skips silence, so this is the voice while it sings
    g = b + over - v
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", band, "-i", wet, "-filter_complex",
        f"[1]{VOICE},volume={g:.2f}dB,asplit[v][k];[0]volume=-1.5dB[b];[b][k]sidechaincompress=threshold=.05:ratio=1.8:attack=12:release=220:knee=6[d];[d][v]amix=inputs=2:normalize=0:duration=first,volume=-3dB[o]",
        "-map", "[o]", "-ar", "44100", "-c:a", "pcm_f32le", out], check=True)
    return f"voice set {g:+.1f} dB to sit {over} dB over the band ({b:.1f} LUFS)"
