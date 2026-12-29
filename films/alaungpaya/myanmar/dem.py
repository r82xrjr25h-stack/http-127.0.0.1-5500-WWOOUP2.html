import numpy as np, json; from PIL import Image
X=range(96,101); Y=range(53,61); W=np.zeros((256*8,256*5))
for i,x in enumerate(X):
    for j,y in enumerate(Y):
        a=np.asarray(Image.open(f'{x}-{y}.png').convert('RGB')).astype(float); W[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
n=128*256
def px(lon,lat): return (lon+180)/360*n-96*256, (1-np.log(np.tan(np.radians(lat))+1/np.cos(np.radians(lat)))/np.pi)/2*n-53*256
print(W.shape,W.min(),W.max()); print({k:tuple(round(v,1) for v in px(*q)) for k,q in dict(shwebo=(95.70,22.57),ava=(95.98,21.86),yangon=(96.15,16.80),pegu=(96.48,17.33),tl=(91.6,28.6),br=(101.6,10)).items()})
d=json.load(open('rivers.json')); R=[]
for f in d['features']:
    g=f['geometry']; nm=f['properties'].get('name') or f['properties'].get('name_en')
    if not g: continue
    L=g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]
    for l in L:
        l=[(a,b) for a,b,*_ in l if 91<a<103 and 9<b<29]
        if len(l)>3: R.append((nm,f['properties'].get('strokeweig') or f['properties'].get('scalerank'),l))
from collections import Counter
print(Counter((r[0]) for r in R).most_common(40))
np.save('../work/dem.npy',W)
json.dump([dict(n=r[0],w=r[1],p=[[round(a,3),round(b,3)] for a,b in r[2]]) for r in R if r[0] and any(k in r[0] for k in ('Irrawaddy','Ayeyar','Chindwin','Salween','Sittang','Sittaung','Sittoung','Mu','Myit','Nu'))],open('../work/riv.json','w'))
