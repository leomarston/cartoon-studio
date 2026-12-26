"""the drawing itself. The posed figure is only the layout underneath: everything that reaches the picture is redrawn as flat shapes with chosen corners, straights and curves."""
import numpy as np,cv2,skia,ctypes,math,os
import model
from model import *
TR=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'trace.so'))
_P=np.empty((1200000,2),np.int16); _A=np.empty((9000,7),np.int32)
def wob(p,a=1.):
    x,y=p[:,0],p[:,1]; return np.stack([x+a*(2.6*np.sin(y/61.+x/173.+.7)+1.5*np.sin(y/27.-x/88.+2.1)),y+a*(2.6*np.sin(x/67.-y/151.+1.9)+1.5*np.sin(x/29.+y/97.+.4))],1)
def arcs(L):
    h,w=L.shape; L=np.ascontiguousarray(L.astype(np.uint16)); n=TR.trace(L.ctypes.data_as(ctypes.c_void_p),w,h,_P.ctypes.data_as(ctypes.c_void_p),len(_P),_A.ctypes.data_as(ctypes.c_void_p),len(_A)); return _P,_A[:n]
def dp(p,e):
    """keep only the points that matter"""
    keep=np.zeros(len(p),bool); keep[0]=keep[-1]=True; st=[(0,len(p)-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        q=p[a+1:b]; d=p[b]-p[a]; l=math.hypot(*d); r=q-p[a]
        dist=np.abs(r[:,0]*d[1]-r[:,1]*d[0])/l if l>1e-6 else np.hypot(r[:,0],r[:,1]); i=int(dist.argmax())
        if dist[i]>e: k=a+1+i; keep[k]=True; st+=[(a,k),(k,b)]
    return np.where(keep)[0]
ROUND=[0]
def redraw(p,closed,e,sg=2.4,cor=40.):
    """a run of pixels -> a confident line: few points, real corners, long pulls"""
    n=len(p)
    if n<4: t_=np.linspace(0,1,3)[:,None]; return p[0]*(1-t_)+p[-1]*t_
    if closed and ROUND[0] and 10<n<420:                      # a small round thing is simply round
        (ex,ey),(ea,eb),et=cv2.fitEllipse(np.asarray(p,np.float32).reshape(-1,1,2)); c_,s_=math.cos(math.radians(et)),math.sin(math.radians(et)); d_=p-[ex,ey]; u_=(d_[:,0]*c_+d_[:,1]*s_)/(ea/2+1e-6); v_=(-d_[:,0]*s_+d_[:,1]*c_)/(eb/2+1e-6); r_=np.hypot(u_,v_)
        if ea>2 and np.abs(r_-1).max()<.22+1.6/max(ea,1): t_=np.linspace(0,2*math.pi,max(16,n//4)); return np.stack([ex+np.cos(t_)*ea/2*c_-np.sin(t_)*eb/2*s_,ey+np.cos(t_)*ea/2*s_+np.sin(t_)*eb/2*c_],1)
    if closed:
        q=p[:-1] if np.allclose(p[0],p[-1]) else p; q=g1(q,sg,True); c=q.mean(0); i=int(np.hypot(*(q-c).T).argmax()); q=np.roll(q,-i,0); q=np.vstack([q,q[:1]])
    else:
        q=g1(p,sg,False); u=np.minimum(np.arange(n),np.arange(n)[::-1])/(sg*2.5); u=np.clip(u,0,1)[:,None]; q=p*(1-u)+q*u
    k=dp(q,e); V_=q[k]
    if len(V_)<(4 if closed else 3):
        if closed: return q[::2]
        t_=np.linspace(0,1,max(3,int(np.hypot(*(V_[-1]-V_[0]))/2)))[:,None]; return V_[0]*(1-t_)+V_[-1]*t_
    if closed: V_=V_[:-1]; a=np.roll(V_,1,0); b=np.roll(V_,-1,0)
    else: a=np.vstack([V_[:1],V_[:-1]]); b=np.vstack([V_[1:],V_[-1:]])
    # a corner is a turn that happens at once; a round thing turns slowly and stays round
    kk=k[:-1] if closed else k; wn=int(3.2*e+5); nq=len(q)-(1 if closed else 0); ix=lambda z:(z%nq) if closed else np.clip(z,0,nq-1); ta=q[ix(kk)]-q[ix(kk-wn)]; tb=q[ix(kk+wn)]-q[ix(kk)]; an=np.degrees(np.abs(np.arctan2(ta[:,0]*tb[:,1]-ta[:,1]*tb[:,0],(ta*tb).sum(1)))); C=an>cor
    if not closed: C[0]=C[-1]=False
    pts=[]; N_=len(V_)
    for i in range(N_):
        pts.append((V_[i][0],V_[i][1],1) if C[i] else (V_[i][0],V_[i][1]))
        if (closed or i<N_-1):                                # a long pull stays nearly straight: two helpers keep the curve from swinging
            w=V_[(i+1)%N_]-V_[i]; l=np.hypot(*w)
            dv=0
            if l>e*10 and i+1<len(k): g_=q[k[i]:k[i+1]+1]-V_[i]; dv=np.abs(g_[:,0]*w[1]-g_[:,1]*w[0]).max()/l
            if l>e*10 and dv<l*.045: t0=V_[i]+w*.30; t1=V_[i]+w*.70; j=(i+1)%N_; mid=k[i]+(k[i+1]-k[i])//2 if (i+1<len(k)) else None; bow=(q[mid]-(V_[i]+V_[j])/2)*.75 if mid is not None else 0; pts+= [tuple(t0+bow*.84),tuple(t1+bow*.84)]
    return curve(pts,closed,2.0)[0]
def clean(m,a,r=0):
    """no crumbs, no pinholes. only looks where there is something"""
    ys_=np.flatnonzero(m.any(1)); out_=np.zeros(m.shape,bool)
    if not len(ys_): return out_
    xs_=np.flatnonzero(m[ys_[0]:ys_[-1]+1].any(0)); p_=2*r+3; h_,w_=m.shape; ya,yb,xa,xb=max(0,ys_[0]-p_),min(h_,ys_[-1]+1+p_),max(0,xs_[0]-p_),min(w_,xs_[-1]+1+p_)
    m=m[ya:yb,xa:xb].astype(np.uint8)
    if r: k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,k),cv2.MORPH_CLOSE,k)
    for v in(1,0):
        n,lb,st,_=cv2.connectedComponentsWithStats((m==v).astype(np.uint8),connectivity=4); sm=st[:,4]<a; sm[0]=False
        if v==0:                                             # what reaches out of this window goes on outside it
            for edge,cut in((lb[0],ya>0),(lb[-1],yb<h_),(lb[:,0],xa>0),(lb[:,-1],xb<w_)):
                if cut: sm[np.unique(edge)]=False
        if sm.any(): m[sm[lb]]=1-v
    out_[ya:yb,xa:xb]=m>0
    return out_
def draw(m,cam,lk,cast=True,lines=True):
    lk.gs=None; arr=m.arr(); n=len(m.P); T,N,M,O,Q=run(arr,n,cam.c(),W,H); hit=O>0; out=np.zeros((H,W,4),np.uint8)
    if not hit.any(): return out,T,O
    ys,xs=np.where(hit); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; sl=(slice(y0,y1),slice(x0,x1)); hs=hit[sl]; Ts,Ns,Ms,Os,Qs=T[sl],N[sl],M[sl].copy(),O[sl],Q[sl]; F=cam.F; sc=float(np.median(F/Ts[hs])); r_=int(np.clip(sc*.9,1,9))
    # one shadow shape: which way the form faces, rounded off, plus what the head and the lid throw
    Nb=cv2.GaussianBlur(np.where(hs[...,None],Ns,0),(0,0),max(1.,sc*.7)); ndl=Nb@lk.l.astype(np.float32); sh=ndl<lk.thr*np.linalg.norm(Nb,axis=-1)
    P=None
    if cast:
        bc=np.array([p.bc[:] for p in m.P]); br=np.array([p.br for p in m.P]); r=nz(np.cross(-lk.l,[.02,1,.01])); u=np.cross(r,-lk.l); a=bc@r; b=bc@u; f=bc@(-lk.l); ax,bx=(a-br).min(),(a+br).max(); ay,by=(b-br).min(),(b+br).max(); S=min(700/max(bx-ax,by-ay),7.0); w2,h2=int((bx-ax)*S)+4,int((by-ay)*S)+4; o=r*(ax+bx)/2+u*(ay+by)/2-lk.l*((f-br).min()-3); T2=run(arr,n,np.array([*o,*r,*u,*(-lk.l),0,S,w2/2,h2/2,0,1e5],np.float32),w2,h2)[0]
        yy,xx=np.mgrid[y0:y1,x0:x1]; d=(cam.r[None,None]*(xx+.5-cam.cx)[...,None]-cam.u[None,None]*(yy+.5-cam.cy)[...,None]+cam.f*F); d/=np.linalg.norm(d,axis=-1)[...,None]; P=cam.p+d*np.where(hs,Ts,0)[...,None]; q=P-o; px=(q@r)*S+w2/2; py=h2/2-(q@u)*S; dp_=q@(-lk.l); Z=cv2.remap(T2,px.astype(np.float32),py.astype(np.float32),cv2.INTER_NEAREST,borderValue=1e9); c_=((dp_-Z)>3.2)&hs; c_=cv2.GaussianBlur(c_.astype(np.float32),(0,0),max(1.5,sc*1.1))>.5; sh=sh|c_
        if lk.ground is not None: lk.gs=blob_shadow(T2,o,r,u,S,w2,h2,cam,lk)
    big=max(120.,sc*sc*14.); 
    if lk.wipe is not None and P is not None:
        for (o_,n_,lv,mp,band) in lk.wipe:
            hgt=(P-V(o_))@nz(n_); hgt=hgt+1.1*np.sin(P[...,0]*.55+lv*.8)+.9*np.sin(P[...,2]*.7-lv*.5); m2=Ms.copy()
            for a_,b_ in mp.items(): m2[(Ms==a_)&(hgt<lv)]=b_; m2[(Ms==a_)&(hgt>=lv-band)&(hgt<lv)]=255 if band else b_
            Ms=m2; M=M.copy(); M[sl]=Ms
    # faces stay flat: a drawn face gets no computed shading, the neck under it is always dark
    nm={i:k for k,i in m.names.items() if isinstance(k,str)}; faces=[i for i,k in nm.items() if k.endswith('head') or k.endswith('egg')]; necks=[i for i,k in nm.items() if k.endswith('neck')]
    if faces: sh=sh&~(np.isin(Os,faces)&np.isin(Ms,(1,37,64,65,67,81)))
    if necks: sh=sh|np.isin(Os,necks)
    fl=np.zeros(hs.shape,np.uint8); nosh=np.isin(Ms,list(getattr(lk,'nosh',()))); 
    for ob in np.unique(Os[hs]): k=Os==ob; s_=clean(sh&k,big,r_)&k; fl[s_]=1
    fl[nosh]=0
    if lk.hi is not None and getattr(lk,'hiset',None): 
        hl=((Nb@lk.hi.astype(np.float32))>lk.hithr*np.linalg.norm(Nb,axis=-1))&np.isin(Ms,list(lk.hiset))&(fl==0); hl=clean(hl,big*.9,r_); fl[hl&(fl==0)]=2
    for (nm_,o_,R_) in getattr(m,'band',()):                    # one ring of light round the hair, broken by the locks
        if P is None: break
        k=(Os==m.id(nm_))
        if not k.any(): continue
        v=(P-o_)@R_; el=np.arctan2(v[...,1],np.hypot(v[...,0],v[...,2])); az=np.arctan2(v[...,0],v[...,2]); z=np.abs(((az*2.1)%1)-.5)*.34; b_=(el>.50+z*.55)&(el<.80+z)&(np.abs(az)<1.5)&(np.hypot(v[...,0],np.hypot(v[...,1],v[...,2]))<17.5); b_=clean(b_&k,big*.35,0); fl[b_&k]=2
    if lk.rim is not None:
        rd,rt,rc,ra=lk.rim; rm=((Nb@nz(rd).astype(np.float32))>(rt+.04)*np.linalg.norm(Nb,axis=-1))&~np.isin(Ms,list(lk.norim))&hs; rm=clean(rm,big*.6,max(1,r_//2)); fl[rm&hs]=3
    key=(Os.astype(np.int64)<<34)|(Qs.astype(np.int64)<<12)|(Ms.astype(np.int64)<<3)|fl; key[~hs]=0; uk,inv=np.unique(key,return_inverse=True); L=inv.reshape(key.shape).astype(np.uint16)+(0 if uk[0]==0 else 1); uk=np.concatenate([[0],uk]) if uk[0]!=0 else uk; dec=[((int(k)>>34),(int(k)>>12)&0x3fffff,(int(k)>>3)&255,int(k)&7) for k in uk]
    PT,AR=arcs(L); info=skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType); sf=skia.Surface.MakeRasterDirect(info,out,W*4); cv=sf.getCanvas(); Tp=np.full((hs.shape[0]+6,hs.shape[1]+6),1e9,np.float32); Tp[3:-3,3:-3]=np.where(hs,Ts,1e9); by_={}; ink_=[]
    for i,(st,ln,l,r,n0,n1,cl) in enumerate(AR.copy()):
        p=PT[st:st+ln].astype(np.float64); A_,B_=dec[l],dec[r]; same=A_[0]==B_[0]; kind='sil' if not same else 'part' if A_[1]!=B_[1] else 'mat' if A_[2]!=B_[2] else 'tone'
        k=len(p)//2; pm=p[k].astype(int); lt=Tp[max(0,pm[1]-1):pm[1]+7,max(0,pm[0]-1):pm[0]+7].min(); s_=F/lt if lt<1e8 else sc; e=float(np.clip(s_*lk.eps,1.1,6.5))*(1.0 if kind!='tone' else 1.7); c=wob(redraw(p+[x0-.0,y0-.0],bool(cl),e,sg=2.2 if kind!='tone' else 3.6),float(np.clip(s_*.3,.35,1.))); by_.setdefault(l,[]).append((n0,n1,c,cl)); by_.setdefault(r,[]).append((n1,n0,c[::-1],cl))
        if lines and kind!='tone': ink_.append((kind,p,c,A_,B_,s_,cl))
    dz={}
    for i in by_:
        if i: k=L==i; dz[i]=float(np.median(Ts[k])) if k.any() else 1e9
    for i in sorted(dz,key=lambda q:-dz[q]):
        ob,pt,mt,t_=dec[i]; pal=lk.pal.get(mt)
        if model.UNP[0] and pal is not None: pal=('#f6f1e6','#f6f1e6',None); t_=0
        if pal is None: continue
        c=pal[1] if t_==1 else (pal[2] or pal[0]) if t_==2 else pal[0]
        if t_==3: a=np.array(col3(pal[0]),float); b=np.array(col3(lk.rim[2]),float); c='#%02x%02x%02x'%tuple(int(v) for v in a*(1-lk.rim[3])+b*lk.rim[3])
        ph=skia.Path(); ph.setFillType(skia.PathFillType.kEvenOdd); segs=by_[i]; used=[False]*len(segs); st={}
        for j,s in enumerate(segs): st.setdefault(s[0],[]).append(j)
        for j in range(len(segs)):
            if used[j]: continue
            used[j]=True; run_=[segs[j][2]]; end=segs[j][1]; beg=segs[j][0]
            while not segs[j][3] and end!=beg:
                nx=[q for q in st.get(end,()) if not used[q]]
                if not nx: break
                used[nx[0]]=True; run_.append(segs[nx[0]][2]); end=segs[nx[0]][1]
            z=np.vstack(run_); ph.addPoly([skia.Point(float(x),float(y)) for x,y in z],True)
        pt_=skia.Paint(Color=col(c),AntiAlias=True,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.1); cv.drawPath(ph,pt_)
    shf=np.ones((H,W),np.float32); shf[sl]=(fl!=1).astype(np.float32)
    for dc in m.decals: model.decal(m,arr,n,cam,lk,cv,dc,T,O,M,shf,out,N)
    if lines:
        for kind,p,c,A_,B_,s_,cl in ink_:
            wd=lk.lw*float(np.clip((s_/2.)**.6,.42,1)); nn=len(c)
            if nn<3: continue
            # how deep is the step, along the way
            t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; no=np.stack([t[:,1],-t[:,0]],1); g=lambda k: Tp[np.clip((p[:,1]+no[:,1]*k+3).astype(int),0,Tp.shape[0]-1),np.clip((p[:,0]+no[:,0]*k+3).astype(int),0,Tp.shape[1]-1)]
            a,b=g(3.),g(-3.); gap=np.where((a>1e8)|(b>1e8),99,np.abs(a-b)); gap=np.minimum(gap,99)
            if kind=='sil': w=np.where(gap>1.,1.,.72)
            elif kind=='mat': w=np.full(len(p),.72)
            else: w=np.clip((g1(gap,5,bool(cl))-.7)/(lk.g0*.7),0,1)**.55*.95; w=g1(w,9,bool(cl))
            q=p+[x0,y0]; edge=(q[:,0]<=1)|(q[:,1]<=1)|(q[:,0]>=W-1)|(q[:,1]>=H-1); w=np.where(edge,0,w); w=np.interp(np.linspace(0,1,nn),np.linspace(0,1,len(w)),w)
            if kind=='part':
                on=w>.10; d=np.diff(np.r_[0,on.astype(int),0])
                for s0,s1 in zip(np.where(d>0)[0],np.where(d<0)[0]):
                    if s1-s0<14 and s1-s0<nn*.8: continue
                    ribbon(cv,c[s0:s1],w[s0:s1]*wd/2,lk.ink)
            else:
                on=w>.05; d=np.diff(np.r_[0,on.astype(int),0])
                for s0,s1 in zip(np.where(d>0)[0],np.where(d<0)[0]):
                    if s1-s0>=2: ribbon(cv,c[s0:s1],w[s0:s1]*wd/2,lk.ink)
        for P_,w in m.marks:
            q,d,z=cam.pr(P_); t,ok=smp(T,q[:,0],q[:,1],0.); vis=ok&(np.abs(t-d)<1.5)&(z>1); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
            if L_[-1]<8: continue
            x=np.arange(0,L_[-1],2.0); q2=np.stack([np.interp(x,L_,q[:,i]) for i in(0,1)],1); v=np.interp(x,L_,vis.astype(float))>.6; dd=np.diff(np.r_[0,v.astype(int),0]); f_=min(1,max(.42,(F/max(1.,float(np.median(d)))/2.)**.6))
            for s0,s1 in zip(np.where(dd>0)[0],np.where(dd<0)[0]):
                if s1-s0<5: continue
                k=np.arange(s1-s0)/(s1-s0-1.); ribbon(cv,q2[s0:s1],np.minimum(1,np.minimum(k,1-k)/.3+.15)*w*.8*lk.lw*f_/2,lk.ink)
    if model.UNP[0]: lk.gs=None
    del cv,sf; return out,T,O
def blob_shadow(T2,o,r,u,S,w2,h2,cam,lk):
    """a pool of shadow on the road, not a cut-out of the figure"""
    k=6; yy,xx=np.mgrid[k//2:H:k,k//2:W:k]; d=(cam.r[None,None]*(xx-cam.cx)[...,None]-cam.u[None,None]*(yy-cam.cy)[...,None]+cam.f*cam.F); den=np.where(np.abs(d[...,1])<1e-6,1e-6,d[...,1]); tt=(lk.ground-cam.p[1])/den; q=cam.p+d*np.clip(tt,0,1e4)[...,None]-o; px=(q@r)*S+w2/2; py=h2/2-(q@u)*S; dp_=q@(-lk.l); Z=cv2.remap(T2,px.astype(np.float32),py.astype(np.float32),cv2.INTER_NEAREST,borderValue=1e9); g=((dp_-Z>1)&(tt>0)&(tt*cam.F>4)).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(cv2.dilate(g,np.ones((3,3),np.uint8))); a=np.zeros((H,W),np.uint8)
    for i in range(1,n):
        if st[i,4]<26: continue
        c=max(cv2.findContours((lb==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len); h_=cv2.convexHull(c)[:,0,:].astype(np.float64)*k+k/2; h_=cv2.approxPolyDP(h_.astype(np.float32).reshape(-1,1,2),14,True)[:,0,:]; 
        if len(h_)<3: continue
        z=curve([tuple(v) for v in h_],True)[0]; cv2.fillPoly(a,[np.round(z*16).astype(np.int32)],255,cv2.LINE_AA,4)
    return a.astype(np.float32)/255
