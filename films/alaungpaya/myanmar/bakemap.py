# bakemap.py — relief map of Burma from public elevation tiles: heights, colours' masks, arrival times of the gold (from Shwebo) and of the blue (from Pegu), river lines
import numpy as np, json; from scipy import ndimage as nd; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra; from PIL import Image
W=np.load('work/dem.npy'); n=128*256
def px(lon,lat): return (lon+180)/360*n-96*256, (1-np.log(np.tan(np.radians(lat))+1/np.cos(np.radians(lat)))/np.pi)/2*n-53*256
x0,y0=px(91.7,28.6); x1,y1=px(101.7,10.6); x0,y0,x1,y1=[int(v) for v in (x0,y0,x1,y1)]; H=W[y0:y1,x0:x1]; print('crop',H.shape)
big=(768,int(768*H.shape[0]/H.shape[1])); h=nd.gaussian_filter(H,.8); Z=nd.zoom(h,(big[1]/h.shape[0],big[0]/h.shape[1]),order=1); print(Z.shape,big)
riv=json.load(open('work/riv.json')); R=json.load(open('dem/rivers.json'))
want={'Ayeyarwady':1.0,'Nmai':.5,'Chindwin':.7,'Sittong':.55,'Nu':.7,'Salween':.7,'Mytitha':.35,'Mytinge':.4,'Irrawaddy Delta':.45,'Kaladan':.45}
L=[]
for f in R['features']:
    nm=f['properties'].get('name') or f['properties'].get('name_en'); g=f['geometry']
    if not g or nm not in want: continue
    for l in (g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]):
        q=[px(a,b) for a,b,*_ in l if 91.7<a<101.7 and 10.6<b<28.6]
        if len(q)>2: L.append((nm,want[nm],[((a-x0)/(x1-x0),(b-y0)/(y1-y0)) for a,b in q]))
print([(a,len(c)) for a,_,c in L]); sx,sy=big
# river distance (pixels) on the big grid
from PIL import ImageDraw
im=Image.new('L',(sx*2,sy*2)); d=ImageDraw.Draw(im)
for nm,w,l in L: d.line([(a*sx*2,b*sy*2) for a,b in l],fill=255,width=max(2,int(7*w)),joint='curve')
rv=np.asarray(im.resize((sx,sy),Image.LANCZOS))/255.; 
sea=nd.gaussian_filter((Z<1.0).astype(float),.6); lab,_=nd.label(Z<1.0); s=np.bincount(lab.ravel()); keep=np.isin(lab,[i for i in range(1,len(s)) if s[i]>400]); sea=nd.gaussian_filter(keep.astype(float),.7)
Image.fromarray((np.clip(rv,0,1)*255).astype('u1')).save('work/rv.png')
# the country: outline of today, softened
D=json.load(open('dem/adm.json')); mm=[f for f in D['features'] if f['properties'].get('ADM0_A3')=='MMR'][0]['geometry']; ci=Image.new('L',(sx,sy)); cd=ImageDraw.Draw(ci)
for poly in (mm['coordinates'] if mm['type']=='MultiPolygon' else [mm['coordinates']]): cd.polygon([((px(a,b)[0]-x0)/(x1-x0)*sx,(px(a,b)[1]-y0)/(y1-y0)*sy) for a,b,*_ in poly[0]],fill=255)
own=np.asarray(ci)/255.; own=np.maximum(own,0); ownS=nd.gaussian_filter(own,2.2)
# arrival: cheap along rivers and plains, dear over mountains, sea closed
g=(192,int(192*sy/sx)); z=nd.zoom(Z,(g[1]/sy,g[0]/sx),order=1); r=nd.zoom(rv,(g[1]/sy,g[0]/sx),order=1); se=nd.zoom(sea,(g[1]/sy,g[0]/sx),order=1); gy,gx=np.gradient(z); sl=np.hypot(gx,gy)
ow=nd.zoom(own,(g[1]/sy,g[0]/sx),order=1); cost=(1+3.0*(ow<.4)+np.clip(z,0,None)/260+sl/55)*(1-.62*np.clip(r*1.6,0,1))+400*(se>.5); cost*=np.random.default_rng(3).uniform(.8,1.25,cost.shape); cost=nd.gaussian_filter(cost,.6)
idx=np.arange(z.size).reshape(z.shape); I=[];J=[];V=[]
for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
    a=idx[:z.shape[0]-dy,max(0,-dx):z.shape[1]-max(0,dx)]; b=idx[dy:,max(0,dx):z.shape[1]+min(0,dx)]; c=(cost.ravel()[a]+cost.ravel()[b])/2*np.hypot(dx,dy); I+=[a.ravel(),b.ravel()];J+=[b.ravel(),a.ravel()];V+=[c.ravel()]*2
G=coo_matrix((np.concatenate(V),(np.concatenate(I),np.concatenate(J))),shape=(z.size,)*2).tocsr()
def arr(lon,lat):
    a,b=px(lon,lat); i=int((a-x0)/(x1-x0)*g[0]); j=int((b-y0)/(y1-y0)*g[1]); return dijkstra(G,indices=idx[j,i]).reshape(z.shape)
P=dict(shwebo=(95.70,22.57),ava=(95.98,21.86),yangon=(96.15,16.80),pegu=(96.48,17.33),bagan=(94.86,21.17),toungoo=(96.43,18.94),prome=(95.22,18.82),mergui=(98.6,12.4),bhamo=(97.23,24.26),negrais=(94.2,16.0))
A=arr(*P['shwebo']); B=arr(*P['pegu'])
def at(M,k): a,b=px(*P[k]); return M[int((b-y0)/(y1-y0)*g[1]),int((a-x0)/(x1-x0)*g[0])]
print('gold',{k:round(float(at(A,k)),1) for k in P}); print('blue',{k:round(float(at(B,k)),1) for k in P})
up=lambda M:nd.gaussian_filter(nd.zoom(np.clip(M,0,500),(sy/g[1],sx/g[0]),order=1),2.0); A8=np.clip(up(A)/500,0,1); B8=np.clip(up(B)/500,0,1)
# files: rgb = gold arrival, blue arrival, river; second: height 16 bit + sea
upx=lambda M:nd.gaussian_filter(nd.zoom(255*(1-np.exp(-np.clip(M,0,2000)/170)),(sy/g[1],sx/g[0]),order=1),2.0)[:sy,:sx]; A8=np.clip(upx(A),0,255); B8=np.clip(upx(B),0,255); Image.fromarray(np.dstack([A8,B8,np.clip(rv,0,1)*255]).astype('u1')).save('film/web/map_a.png'); Image.fromarray((ownS*255).astype('u1')).convert('RGB').save('film/web/map_c.png')
hh=np.clip((Z+100)/7600,0,1)*65535; Image.fromarray(np.dstack([(hh//256),hh%256,sea*255]).astype('u1')).save('film/web/map_h.png')
uv=lambda k:[round((px(*P[k])[0]-x0)/(x1-x0),4),round((px(*P[k])[1]-y0)/(y1-y0),4)]
json.dump(dict(w=sx,h=sy,P={k:uv(k) for k in P},gold={k:round(float(at(A,k)),1) for k in P},blue={k:round(float(at(B,k)),1) for k in P},riv=[[nm,w,[[round(a,4),round(b,4)] for a,b in l]] for nm,w,l in L]),open('film/web/map.json','w'))
import colorsys
q=np.zeros((sy,sx,3)); print('gold inside',np.percentile(A8[own>.5],[50,80,90,95,99])); q[...,1]=np.clip(Z/2500,0,1); q[...,0]=A8/255*own; q[...,2]=rv; Image.fromarray((q*255).astype('u1')).save('work/mapcheck.png')
