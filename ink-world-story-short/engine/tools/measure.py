import sys,cv2,numpy as np,json
def run(p,tag):
    c=cv2.VideoCapture(p); prev=None; R=[]
    while True:
        ok,f=c.read()
        if not ok: break
        g=cv2.cvtColor(cv2.resize(f,(360,640),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY); hs=cv2.cvtColor(cv2.resize(f,(90,160)),cv2.COLOR_BGR2HSV)
        h=cv2.calcHist([hs],[0,1],None,[24,16],[0,180,0,256]); cv2.normalize(h,h); row=dict(sat=float(hs[...,1].mean()),val=float(hs[...,2].mean()))
        if prev is not None:
            pg,ph=prev; m=np.full(pg.shape,255,np.uint8); m[425:480]=0
            pt=cv2.goodFeaturesToTrack(pg,400,.01,7,mask=m); dx=dy=0;z=1;rot=0;inl=0
            if pt is not None and len(pt)>12:
                q,st,_=cv2.calcOpticalFlowPyrLK(pg,g,pt,None,winSize=(21,21),maxLevel=4); ok2=st.ravel()==1
                if ok2.sum()>10:
                    A,i=cv2.estimateAffinePartial2D(pt[ok2],q[ok2],ransacReprojThreshold=1.5)
                    if A is not None:
                        z=float(np.hypot(A[0,0],A[1,0])); rot=float(np.degrees(np.arctan2(A[1,0],A[0,0]))); cx=A@np.array([180,320,1.]); dx,dy=float(cx[0]-180),float(cx[1]-320); inl=float(i.mean())
                        w=cv2.warpAffine(pg,A,(360,640),borderMode=cv2.BORDER_REPLICATE); d=cv2.absdiff(w,g); d[425:480]=0; row['res']=float((d>28).mean()*100)
            row.update(dx=dx*2,dy=dy*2,z=(z-1)*100,rot=rot,inl=inl,diff=float(cv2.absdiff(pg,g).mean()),hc=float(cv2.compareHist(ph,h,cv2.HISTCMP_CORREL)))
        R.append(row); prev=(g,h)
    json.dump(R,open(tag+'.json','w')); return R
for a in sys.argv[1:]:
    p,t=a.split('::'); R=run(p,t); r=R[1:]; sp=np.array([np.hypot(x['dx'],x['dy']) for x in r]); z=np.array([x['z'] for x in r]); res=np.array([x.get('res',0) for x in r]); d=np.array([x['diff'] for x in r]); hc=np.array([x['hc'] for x in r])
    mv=(sp>5)|(np.abs(z)>1.2); b=[];i=0
    while i<len(mv):
        if mv[i]:
            j=i
            while j<len(mv) and mv[j]: j+=1
            if j-i>=4: b.append((i+1,j-i,round(float(sp[i:j].max()),1),round(float(np.abs(z[i:j]).max()),1)))
            i=j
        else: i+=1
    cuts=[k+1 for k in range(2,len(d)-2) if hc[k]<.75 and d[k]>3*max(d[k-1],d[k+1],1)]
    print(t,len(R),'cuts',cuts); print('  median speed px/f@720',round(float(np.median(sp)),2),'median |zoom|%/f',round(float(np.median(np.abs(z))),3),'static%',round(float(np.mean((sp<.5)&(np.abs(z)<.08))*100)),'sat',round(np.mean([x['sat'] for x in R])),'val',round(np.mean([x['val'] for x in R])))
    print('  residual(character/object motion) % pixels: median',round(float(np.median(res)),2),'p75',round(float(np.percentile(res,75)),2),'frames with res<0.15%:',round(float((res<.15).mean()*100)),'%'); print('  bursts',len(b),'len median',np.median([x[1] for x in b]) if b else 0,b)
