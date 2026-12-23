#!/usr/bin/env bash
# Size, length, loudness (aim: about -14 LUFS, peak below -1) and any black gaps in a finished video.
set -euo pipefail
for f in "$@"; do
  echo "$f"
  ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of csv=p=0 "$f" | tr '\n' ' '
  ffmpeg -nostdin -hide_banner -nostats -i "$f" -vf "scale=270:-2,blackdetect=d=0.08:pix_th=0.06:pic_th=0.98" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|^ +I:|Peak:" | tr '\n' ' '; echo
done
