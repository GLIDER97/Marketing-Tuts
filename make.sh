#!/usr/bin/env bash
# Makes one finished reel and its cover:   ./make.sh 01-name   ->  finished/01-name.mp4 and finished/01-name-cover.png
# After a small fix, redraw only some frames:   ./make.sh 01-name 400-525
set -euo pipefail
cd "$(dirname "$0")"
r=${1:?which reel, for example 01-sabke-liye}; mkdir -p work finished
.venv/bin/python audio/prepare.py "$r"
node render.js "$r" cues
.venv/bin/python audio/mix.py "$r"
node render.js "$r" frames ${2:-}
dur=$(node -p "JSON.parse(require('fs').readFileSync('work/cues-$r.json')).dur")
q=17; [ -f "reels/$r/scene3d.js" ] && q=20   # 3D pictures have film grain, which makes big files
ffmpeg -nostdin -y -v error -framerate 30 -i "work/$r/%04d.jpg" -i "work/$r.wav" \
  -af "loudnorm=I=-14.5:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.75:attack=3:release=60:level=false" \
  -c:v libx264 -preset medium -crf "$q" -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -t "$dur" -movflags +faststart "finished/$r.mp4"
if [ -f "reels/$r/cover.js" ] || [ -f "reels/$r/cover3d.js" ]; then node render.js "$r" cover "finished/$r-cover.png"; fi
./check.sh "finished/$r.mp4"
