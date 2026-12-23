#!/usr/bin/env bash
# One picture with stills:   ./preview.sh 01-name 1.5,7,15   ->  work/preview.png (draws those seconds)
# With no seconds: a still for every half second from the frames make.sh has drawn, 30 per picture -> work/preview-1.png, -2, ...
set -euo pipefail
cd "$(dirname "$0")"
if [ -n "${2:-}" ]; then node render.js "$1" sheet "$2"; fi
.venv/bin/python - "$1" "${2:-}" <<'P'
import sys,glob
from PIL import Image,ImageDraw
reel,at=sys.argv[1:]; files=sorted(glob.glob('work/sheet/*.png')) if at else sorted(glob.glob(f'work/{reel}/*.jpg'))[7::15]
sec=[float(x) for x in at.split(',')] if at else [int(f[-8:-4])/30 for f in files]
w,h=(345,614) if at else (300,534); cols=5 if at else 6; per=len(files) if at else 30
for p in range(0,len(files),per):
    F=files[p:p+per]; out=Image.new('RGB',(cols*(w+4),-(-len(F)//cols)*(h+4)),'#888'); d=ImageDraw.Draw(out)
    for i,f in enumerate(F):
        x,y=i%cols*(w+4),i//cols*(h+4); out.paste(Image.open(f).convert('RGB').resize((w,h)),(x,y)); d.rectangle((x,y,x+52,y+16),fill='#000'); d.text((x+4,y+2),f'{sec[p+i]:.2f}s',fill='#fff')
    n='work/preview.png' if at else f'work/preview-{p//per+1}.png'; out.save(n); print(n,out.size,len(F),'stills')
P
