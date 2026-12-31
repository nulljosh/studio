#!/bin/sh
# score/mix.sh <film> <folder with the score's tracks>: score + sound effects -> web/audio/<film>.mp3, exactly as long as the picture
set -e; EQ=${EQ:-anull}; LOW=${LOW:-anull}; cd "$(dirname "$0")/.."; export PATH=$HOME/.local/bin:$PATH; film=$1; from=$2; len=${3:-96}; in=""; n=0
for f in "$from"/*.json; do t="${f%.json}.wav"; [ -f "$t" ] || { echo "Missing $t: run score/$film.py again"; exit 1; }; in="$in -i $t"; n=$((n+1)); done
[ $n -gt 1 ] || { echo "No tracks in $from"; exit 1; }
# each film's own tone: cut what is harsh, add weight
[ -f score/$film.eq ] && . "./score/$film.eq"
uv run -q --with numpy python3 score/$film-foley.py shots/foley.wav
# the engine starts a quarter of a second late; cut that so the cuts land on the bar
ffmpeg -y -v error $in -i shots/foley.wav -filter_complex "amix=inputs=$n:normalize=0:duration=longest[m0];[m0]atrim=0.25,asetpts=N/SR/TB,highpass=f=30,$EQ,acompressor=threshold=-18dB:ratio=1.8:attack=20:release=200,loudnorm=I=-20:TP=-3:LRA=12,aresample=44100[m];[$n:a]volume=1.0[f];[m][f]amix=inputs=2:normalize=0:duration=longest,volume=4dB,$LOW,alimiter=limit=.84:level=false,atrim=0:$len,afade=t=out:st=$((len-1)):d=1" -c:a pcm_s16le shots/$film.wav
ffmpeg -y -v error -i shots/$film.wav -c:a libmp3lame -b:a 192k ${OUT:-web/audio}/$film.mp3; ffmpeg -hide_banner -i ${OUT:-web/audio}/$film.mp3 -af ebur128 -f null - 2>&1 | grep -E "I:|LRA:|Duration" | tail -3
# a silent stretch means a track went missing
ffmpeg -hide_banner -i ${OUT:-web/audio}/$film.mp3 -t $((len-2)) -af silencedetect=n=-55dB:d=1.5 -f null - 2>&1 | grep silence_start && { echo "SILENT STRETCH"; exit 1; } || echo "MIXED $n tracks, no silence"
