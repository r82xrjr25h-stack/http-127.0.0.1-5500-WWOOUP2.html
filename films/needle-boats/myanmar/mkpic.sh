# mkpic.sh : the last river frame becomes the painting in the old book (pic = as filmed, pic_old = faded pigments on papyrus with ink lines)
set -e; F=$(python3 -c "import json;print(int(json.load(open('work/time.json'))['T'][18][0][0]+.5)-6)"); cd film; rm -rf work/pp; mkdir -p work/pp; PORT=$(cat PORT) SC=1 Q=0.97 node render.mjs work/pp $F story | tail -1; cp work/pp/f*.jpg work/pic.jpg
../.venv/bin/python - <<'P'
from PIL import Image,ImageFilter,ImageOps; import numpy as np
from scipy.ndimage import gaussian_filter,median_filter
im=Image.open('work/pic.jpg').convert('RGB'); a=np.asarray(im.filter(ImageFilter.MedianFilter(7))).astype(float)/255; g=a.mean(2); q=np.round(a*7)/7; a=.55*q+.45*a
s=.5; a=g[...,None]*(1-s)+a*s; pap=np.array([.95,.83,.60]); a=pap*(.18+.95*a); r=np.random.default_rng(4); H,W=g.shape
gr=gaussian_filter(r.normal(size=(H,W)),(.7,26))*5+gaussian_filter(r.normal(size=(H,W)),(26,.7))*5; bl=gaussian_filter(r.normal(size=(H,W)),40)*40; a*=1+.10*np.clip(gr,-1.5,1.5)[...,None]*.5+.05*np.clip(bl,-2,2)[...,None]
wear=np.clip(gaussian_filter(r.normal(size=(H,W)),5)*5+gaussian_filter(r.normal(size=(H,W)),60)*60*.35-1.55,0,1)[...,None]*1.6; a=a*(1-np.clip(wear,0,.8))+pap*np.clip(wear,0,.8)
e=np.hypot(*np.gradient(gaussian_filter(g,1.6))); e=np.clip((e-.018)/.03,0,1)[...,None]*.75; a=a*(1-e)+np.array([.30,.16,.17])*e
Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save('work/pic_old.jpg',quality=94)
P
ls -la work/pic*.jpg
