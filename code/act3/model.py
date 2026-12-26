"""posed figure -> depth/parts -> ink and two-tone paint. Nothing here is shown as 3D: only its edges and its shadow shapes are used."""
import numpy as np,ctypes,math,cv2,skia,os
from ink import Sheet,curve,path,INK,col
W,H=1920,1080
V=lambda *a:np.array(a if len(a)>1 else a[0],np.float64)
def nz(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-12)
def rot(yaw=0,pitch=0,roll=0):
    """columns = local x,y,z in the parent. yaw + = turns to his left (screen right), pitch + = nods down/forward, roll + = leans to his left"""
    a,b,c=[math.radians(q) for q in(yaw,pitch,roll)]; Y=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); X=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]); Z=np.array([[math.cos(c),math.sin(c),0],[-math.sin(c),math.cos(c),0],[0,0,1]]); return Y@X@Z
def frame(y,zhint):
    """columns x,y,z with y along the limb, z near the hint"""
    y=nz(y); z=np.asarray(zhint,float)-y*np.dot(zhint,y); 
    if np.linalg.norm(z)<1e-4: z=np.cross(y,[1,0,0.3]); 
    z=nz(z); return np.stack([np.cross(y,z),y,z],1)
class CP(ctypes.Structure): _fields_=[(n,ctypes.c_int32) for n in('type','mat','mat2','obj','part','grp','op','pad')]+[('k',ctypes.c_float),('L',ctypes.c_float),('r1',ctypes.c_float),('r2',ctypes.c_float),('a',ctypes.c_float*3),('R',ctypes.c_float*9),('e',ctypes.c_float*3),('bc',ctypes.c_float*3),('br',ctypes.c_float)]
E=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'eng3.so')); assert E.psize()==ctypes.sizeof(CP)
class Mod:
    def __init__(s): s.P=[]; s.names={}; s.pn={}; s.marks=[]; s.decals=[]; s.g=0
    def id(s,n): return s.names.setdefault(n,len(s.names)+1)          # things: at most 255 in a picture
    def pid(s,n): return s.pn.setdefault(n,len(s.pn)+1)                # their parts: as many as it takes
    def grp(s): s.g+=1; return s.g
    def snap(s): return (len(s.P),len(s.decals),len(s.marks))
    def _add(s,t,a,R,e,L,r1,r2,mat,obj,part,g,k,op,mat2,bc,br):
        c=CP(); c.type=t; c.mat=mat; c.mat2=mat2; c.obj=s.id(obj); c.part=s.pid((obj,part)); c.grp=g if g is not None else s.grp(); c.op=op; c.k=k; c.L=L; c.r1=r1; c.r2=r2; c.a[:]=[float(v) for v in a]; c.R[:]=[float(v) for v in np.asarray(R).T.ravel()]; c.e[:]=[float(v) for v in e]; c.bc[:]=[float(v) for v in bc]; c.br=br+k*.5+.5; s.P.append(c); return len(s.P)-1
    def cone(s,a,b,r1,r2,mat,obj,part=0,g=None,k=0,ex=1,ez=1,hint=(0,0,1),op=0,cap=None,mat2=0):
        a=np.asarray(a,float); b=np.asarray(b,float); L=np.linalg.norm(b-a)+1e-5; F=frame(b-a,hint); m=max(ex,ez,1); rr=max(r1,r2)*m
        return s._add(3 if cap is not None else 0,a,F,(ex,cap or 0,ez),L,r1,r2,mat,obj,part,g,k,op,mat2,(a+b)/2,math.hypot(L/2,rr) if cap is not None else L/2+rr)
    def ell(s,c,R,e,mat,obj,part=0,g=None,k=0,op=0): return s._add(1,c,R,e,0,0,0,mat,obj,part,g,k,op,0,c,max(e))
    def box(s,c,R,e,r,mat,obj,part=0,g=None,k=0,tx=0,tz=0,op=0): return s._add(2,c,R,e,tz,r,tx,mat,obj,part,g,k,op,0,c,float(np.linalg.norm([e[0]*(1+abs(tx)),e[1],e[2]*(1+abs(tz))])))
    def chain(s,pts,rs,mat,obj,part=0,g=None,k=0,ex=1,ez=1,hint=(0,0,1),mats=None):
        g=s.grp() if g is None else g
        for i in range(len(pts)-1): s.cone(pts[i],pts[i+1],rs[i],rs[i+1],mats[i] if mats else mat,obj,part,g,k,ex,ez,hint)
    def mark(s,i,pts,w=1.0,off=.15):
        """a line on the surface of solid i: (v 0..1 along, angle, 0 = front hint side)"""
        c=s.P[i]; R=np.array(c.R[:]).reshape(3,3).T; a=np.array(c.a[:]); q=np.array(pts,float); q=curve([tuple(z) for z in q*[100,1]],False,3.0)[0]/[100,1]; v=q[:,0]; an=np.radians(q[:,1]); 
        if c.type==2: raise ValueError
        r=c.r1+(c.r2-c.r1)*v+off; ez=c.e[2]; ex=c.e[0]; P=a+(R@np.stack([np.sin(an)*r*ex,v*c.L,np.cos(an)*r*ez])).T; s.marks.append((P,w))
    def world(s,pts,w=1.0,eps=1.0): s.marks.append((np.asarray(pts,float),w))
    def arr(s): s.P.sort(key=lambda c:c.grp) if False else None; return (CP*len(s.P))(*sorted(s.P,key=lambda c:c.grp))
class Cam:
    def __init__(s,pos,look,fov=35,roll=0,shift=(0,0),near=4):
        s.p=np.asarray(pos,float); f=nz(np.asarray(look,float)-s.p); r=nz(np.cross(f,[0,1,0])); u=np.cross(r,f); a=math.radians(roll); s.r=r*math.cos(a)+u*math.sin(a); s.u=u*math.cos(a)-r*math.sin(a); s.f=f; s.F=H/2/math.tan(math.radians(fov/2)); s.cx=W/2+shift[0]; s.cy=H/2+shift[1]; s.near=near
    def c(s,k=1.0): return np.array([*s.p,*s.r,*s.u,*s.f,s.F*k,1,s.cx*k,s.cy*k,s.near,1e5],np.float32)
    def pr(s,P):
        """world -> screen x,y and distance along the ray"""
        d=np.asarray(P,float)-s.p; z=d@s.f; z=np.where(np.abs(z)<1e-3,1e-3,z); return np.stack([s.cx+s.F*(d@s.r)/z,s.cy-s.F*(d@s.u)/z],-1),np.linalg.norm(d,axis=-1),z
    def ray(s,x,y): d=s.r*(x-s.cx)-s.u*(y-s.cy)+s.f*s.F; return nz(d)
    def at(s,x,y,z): d=s.ray(x,y); return s.p+d*z/np.dot(d,s.f)
def fp(a,t=ctypes.c_float): return a.ctypes.data_as(ctypes.POINTER(t))
def run(arr,n,c,w,h):
    T=np.empty((h,w),np.float32); N=np.zeros((h,w,3),np.float32); M=np.zeros((h,w),np.uint8); O=np.zeros((h,w),np.uint8); Q=np.zeros((h,w),np.uint16); E.render(arr,n,fp(c),w,h,fp(T),fp(N),fp(M,ctypes.c_uint8),fp(O,ctypes.c_uint8),fp(Q,ctypes.c_uint16)); return T,N,M,O,Q
def g1(a,s,wrap):
    n=len(a); 
    if n<4 or s<=0: return a
    k=int(min(max(2,s*3),max(2,n//2-1))); x=np.arange(-k,k+1); w=np.exp(-x*x/(2*s*s)); w/=w.sum(); A=a if a.ndim>1 else a[:,None]; P=np.pad(A,((k,k),(0,0)),mode='wrap' if wrap else 'edge'); o=np.stack([np.convolve(P[:,i],w,'valid') for i in range(A.shape[1])],1); return o if a.ndim>1 else o[:,0]
def ribbon(cv,q,ww,c=INK,a=255):
    t=np.gradient(q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; n=np.stack([-t[:,1],t[:,0]],1); A=q+n*ww[:,None]; B=(q-n*ww[:,None])[::-1]; p=path(np.vstack([A,B])); p.setFillType(skia.PathFillType.kWinding); pt=skia.Paint(Color=col(c,a),AntiAlias=True); cv.drawPath(p,pt); d=(t[2:]*t[:-2]).sum(1); 
    for i in np.where(d<.8)[0][::2]: cv.drawCircle(float(q[i+1][0]),float(q[i+1][1]),float(ww[i+1]),pt)
    for i in(0,-1): cv.drawCircle(float(q[i][0]),float(q[i][1]),float(ww[i]),pt)
class Look:
    """pal: mat -> (light, shade, highlight or None)"""
    def __init__(s,pal,lw=4.6,light=(-.5,.8,.6),thr=.12,hi=None,hithr=.9,g0=5.0,ink=INK,rim=None,wipe=None,ground=None,norim=(),eps=.74,hiset=(),nosh=()): s.eps=eps; s.hiset=hiset; s.nosh=nosh; s.wipe=wipe; s.ground=ground; s.norim=norim; s.pal=pal; s.lw=lw; s.l=nz(light); s.thr=thr; s.hi=nz(hi) if hi is not None else None; s.hithr=hithr; s.g0=g0; s.ink=ink; s.rim=rim
def draw(m,cam,lk,cast=True,lines=True,ss=None):
    """-> RGBA cel, distances, objects. lk.gs = shadow on the road (0..1) when lk.ground is set"""
    lk.gs=None
    arr=m.arr(); n=len(m.P); T,N,M,O,Q=run(arr,n,cam.c(),W,H); hit=O>0
    if not hit.any(): return np.zeros((H,W,4),np.uint8),T,O
    ys,xs=np.where(hit); y0,y1,x0,x1=max(0,ys.min()-6),min(H,ys.max()+7),max(0,xs.min()-6),min(W,xs.max()+7); sl=(slice(y0,y1),slice(x0,x1))
    ndl=(N@lk.l.astype(np.float32)); sh=np.clip((ndl-lk.thr)*14+.5,0,1)
    if cast:
        bc=np.array([p.bc[:] for p in m.P]); br=np.array([p.br for p in m.P]); X=np.stack([bc@v for v in(nz(np.cross(-lk.l,[.02,1,.01])),)],1); r=nz(np.cross(-lk.l,[.02,1,.01])); u=np.cross(r,-lk.l); a=bc@r; b=bc@u; f=bc@(-lk.l); ax,bx=(a-br).min(),(a+br).max(); ay,by=(b-br).min(),(b+br).max(); S=min(1150/max(bx-ax,by-ay),12.0); w2,h2=int((bx-ax)*S)+4,int((by-ay)*S)+4; o=r*(ax+bx)/2+u*(ay+by)/2-lk.l*((f-br).min()-3); c=np.array([*o,*r,*u,*(-lk.l),0,S,w2/2,h2/2,0,1e5],np.float32); T2=run(arr,n,c,w2,h2)[0]
        yy,xx=np.mgrid[y0:y1,x0:x1]; d=(cam.r[None,None]*(xx+.5-cam.cx)[...,None]-cam.u[None,None]*(yy+.5-cam.cy)[...,None]+cam.f*cam.F); d/=np.linalg.norm(d,axis=-1)[...,None]; P=cam.p+d*np.where(hit[sl],T[sl],0)[...,None]; q=P-o; lk.P=P; lk.sl=sl; px=(q@r)*S+w2/2; py=h2/2-(q@u)*S; dp=q@(-lk.l); Z=cv2.remap(T2,px.astype(np.float32),py.astype(np.float32),cv2.INTER_NEAREST,borderValue=1e9); lit=((dp-Z)<1.6).astype(np.float32); lit[~hit[sl]]=1; k=cv2.GaussianBlur(hit[sl].astype(np.float32),(0,0),2.6); lit=cv2.GaussianBlur(lit*hit[sl],(0,0),2.6)/(k+1e-3); lit=np.clip((lit-.5)*3+.5,0,1); t=np.ones((H,W),np.float32); t[sl]=lit; sh=np.minimum(sh,t)
        if lk.ground is not None:
            k=4; yy,xx=np.mgrid[k//2:H:k,k//2:W:k]; d=(cam.r[None,None]*(xx-cam.cx)[...,None]-cam.u[None,None]*(yy-cam.cy)[...,None]+cam.f*cam.F); den=np.where(np.abs(d[...,1])<1e-6,1e-6,d[...,1]); tt=(lk.ground-cam.p[1])/den; q=cam.p+d*np.clip(tt,0,1e4)[...,None]-o; px=(q@r)*S+w2/2; py=h2/2-(q@u)*S; dp=q@(-lk.l); Z=cv2.remap(T2,px.astype(np.float32),py.astype(np.float32),cv2.INTER_NEAREST,borderValue=1e9); g=((dp-Z>1)&(tt>0)&(tt*cam.F>4)).astype(np.float32); lk.gs=np.clip((cv2.GaussianBlur(cv2.resize(cv2.GaussianBlur(g,(0,0),.8),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),2.0)-.5)*5+.5,0,1)
    hl=None
    if lk.hi is not None: hl=np.clip(((N@lk.hi.astype(np.float32))-lk.hithr)*22+.5,0,1)*(sh>.5)
    if lk.wipe is not None and cast:
        for (o_,n_,lv,mp,band) in lk.wipe:                   # colour climbing up the figure
            hgt=(lk.P-V(o_))@nz(n_); hgt=hgt+1.1*np.sin(lk.P[...,0]*.55+lv*.8)+.9*np.sin(lk.P[...,2]*.7-lv*.5); m2=M[sl].copy()
            for a_,b_ in mp.items(): m2[(M[sl]==a_)&(hgt<lv)]=b_; m2[(M[sl]==a_)&(hgt>=lv-band)&(hgt<lv)]=255 if band else b_
            M[sl]=m2
    A=np.zeros((256,3),np.float32); B=A.copy(); C=A.copy(); hh=np.zeros(256,np.float32)
    for k,v in lk.pal.items(): A[k]=col3(v[0]); B[k]=col3(v[1]); C[k]=col3(v[2]) if len(v)>2 and v[2] else 0; hh[k]=1 if len(v)>2 and v[2] else 0
    I=np.zeros((H,W,3),np.float32); mm=M[sl]; s1=sh[sl][...,None]; b=B[mm]*(1-s1)+A[mm]*s1
    if hl is not None: q=(hl[sl]*hh[mm])[...,None]; b=b*(1-q)+C[mm]*q
    if lk.rim is not None:
        rd,rt,rc,ra=lk.rim; e=np.clip(((N[sl]@nz(rd).astype(np.float32))-rt)*16+.5,0,1)*ra; e=e*(~np.isin(mm,list(lk.norim))); e=e[...,None]; b=b*(1-e)+np.array(col3(rc),np.float32)*e
    al=hit[sl].astype(np.float32); ab=cv2.GaussianBlur(al,(0,0),.75); b=cv2.GaussianBlur(b*al[...,None],(0,0),.75)/(ab[...,None]+1e-4); out=np.zeros((H,W,4),np.uint8); out[sl]=np.dstack([np.clip(b,0,255),np.clip(ab*255,0,255)]).astype(np.uint8)
    # premultiply for skia
    out[...,:3]=(out[...,:3].astype(np.uint16)*out[...,3:4]//255).astype(np.uint8)
    info=skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType); sf=skia.Surface.MakeRasterDirect(info,out,W*4); cv=sf.getCanvas()
    for dc in m.decals: decal(m,arr,n,cam,lk,cv,dc,T,O,M,sh,out,N)
    if lines: ink(m,cam,lk,cv,T,N,M,O,Q)
    del cv,sf; return out,T,O
def col3(c): c=c.lstrip('#'); return [int(c[i:i+2],16) for i in(0,2,4)]
def smp(A,x,y,bad): h,w=A.shape[:2]; xi=np.round(x).astype(int); yi=np.round(y).astype(int); ok=(xi>=0)&(yi>=0)&(xi<w)&(yi<h); o=np.full(len(x),bad,A.dtype if A.dtype!=np.uint8 and A.dtype!=np.uint16 else np.int64); o[ok]=A[yi[ok],xi[ok]]; return o,ok
def ink(m,cam,lk,cv,T,N,M,O,Q):
    l2=np.array([lk.l@cam.r,-(lk.l@cam.u)]); l2=l2/(np.linalg.norm(l2)+1e-6)
    def runs(q,w,closed,taper):
        n=len(q); on=w>.06
        if on.all() and closed: ribbon(cv,np.vstack([q,q[:1]]),np.append(w,w[0])*lk.lw/2,lk.ink); return
        if not on.any(): return
        i0=int(np.where(~on)[0][0]) if closed else 0; q=np.roll(q,-i0,0); w=np.roll(w,-i0); on=np.roll(on,-i0); d=np.diff(np.r_[0,on.astype(int),0]); 
        for a,b in zip(np.where(d>0)[0],np.where(d<0)[0]):
            if b-a<9: continue
            u=w[a:b].copy(); L=b-a; tl=min(L*.45,taper); x=np.arange(L); u*=np.clip(.1+.9*(x/tl)**.8,0,1)*np.clip(.1+.9*((L-1-x)/tl)**.8,0,1) if taper>0 else 1; ribbon(cv,q[a:b],u*lk.lw/2,lk.ink)
    def trace(mask,level,idv):
        ys,xs=np.where(mask); 
        if len(ys)<14: return
        y0,x0=max(0,ys.min()-2),max(0,xs.min()-2); sub=mask[y0:ys.max()+3,x0:xs.max()+3].astype(np.uint8); cs,_=cv2.findContours(sub,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        for c in cs:
            if len(c)<16: continue
            p=c[:,0,:].astype(np.float64)+[x0,y0]; a=g1(p,3.0,True); b=g1(p,1.2,True); dv=np.linalg.norm(p-a,axis=1); k=np.clip((g1(dv,2.0,True)-1.0)/1.0,0,1)[:,None]; q=a*(1-k)+b*k; t=np.roll(q,-2,0)-np.roll(q,2,0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; nn=np.stack([t[:,1],-t[:,0]],1)     # opencv: outer contours run so that this points out
            tst=smp(mask.astype(np.uint8),q[:,0]+nn[:,0]*3,q[:,1]+nn[:,1]*3,0)[0]
            if tst.mean()>.5: nn=-nn
            ti,_=smp(T,p[:,0],p[:,1],1e9); oi,_=smp(O,p[:,0],p[:,1],0); mi,_=smp(M,p[:,0],p[:,1],0); X,Y=q[:,0]+nn[:,0]*3,q[:,1]+nn[:,1]*3; to,ok=smp(T,X,Y,1e9); oo,_=smp(O,X,Y,0); po,_=smp(Q,X,Y,0); mo,_=smp(M,X,Y,0); inn=(p[:,0]>1)&(p[:,1]>1)&(p[:,0]<W-2)&(p[:,1]<H-2); gap=np.where(to>1e8,99,to-ti); tw=1+.34*np.clip(-(nn@l2),-1,1)
            if level=='obj': C_=1.1; w=np.where(gap>C_,np.clip(gap/lk.g0,0,1)**.5*.42+.58,0); w=np.where((np.abs(gap)<=C_)&(oi>oo),.62,w); w=np.where((oo==oi)&(gap<.5),0,w)
            else: w=np.where((oo==oi)&(po!=idv),np.clip((gap-.55)/(lk.g0*.8),0,1)**.6*.85,0); w=np.where((oo==oi)&(mo!=mi)&(po!=idv)&(np.abs(gap)<=.9)&(idv>po),.5,w)
            w=np.where(ok&inn,w*tw*np.clip((cam.F/np.maximum(ti,1.)/2.)**.6,.38,1),0); w=g1(np.where(w>0,w,0),3.5 if level=='obj' else 5,True); runs(q,w,True,0 if level=='obj' else 26)
    for o in np.unique(O[O>0]): trace(O==o,'obj',o)
    objp={}
    for (nm,i) in m.names.items():
        if isinstance(nm,tuple): objp.setdefault(nm[0],[]).append(i)
    pres=set(np.unique(Q).tolist())
    for nm,ps in objp.items():
        ps=[i for i in ps if i in pres]
        if len(ps)>1:
            for i in ps: trace(Q==i,'part',i)
    for P,w in m.marks:
        q,d,z=cam.pr(P); t,ok=smp(T,q[:,0],q[:,1],0.); vis=ok&(np.abs(t-d)<1.5)&(z>1); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
        if L[-1]<8: continue
        x=np.arange(0,L[-1],2.0); q2=np.stack([np.interp(x,L,q[:,i]) for i in(0,1)],1); v=np.interp(x,L,vis.astype(float)); runs(q2,(v>.6)*w*.8*min(1,max(.38,(cam.F/max(1.,float(np.median(d)))/2.)**.6)),False,30)
UNP=[0]
def unpaint(c):
    """what is left of a colour in a drawing nobody has coloured in: black stays, the rest is paper"""
    r,g,b=col3(c) if isinstance(c,str) else c; return '#231c2a' if .3*r+.59*g+.11*b<52 else '#f6f1e6'
def decal(m,arr,n,cam,lk,cv,dc,T,O,M,sh,out,N):
    """dc: dict(o,R,prims,draw(sheetlike),obj,mats). points are given on the front plane of the part and pressed on to it"""
    o,R=np.asarray(dc['o'],float),dc['R']; PR=(CP*len(dc['prims']))(*sorted([m.P[i] for i in dc['prims']],key=lambda c:c.grp)); far=dc.get('far',30.); ax=dc.get('axis',(0,0,1))
    def press(q):
        q=np.asarray(q,float)*dc.get('sc',1.); w=dc.get('wrap'); 
        if w: a=q[:,0]/w; O_=np.stack([np.sin(a)*far,q[:,1],np.cos(a)*far-w*0],1); D_=np.stack([-np.sin(a),a*0,-np.cos(a)],1)
        else: O_=np.stack([q[:,0],q[:,1],np.full(len(q),far)],1); D_=np.tile([0,0,-1.],(len(q),1))
        O3=(o+(R@O_.T).T).astype(np.float32).copy(); D3=(R@D_.T).T.astype(np.float32).copy(); t=np.empty(len(q),np.float32); E.cast(PR,len(PR),fp(np.ascontiguousarray(O3)),fp(np.ascontiguousarray(D3)),len(q),ctypes.c_float(far*2),fp(t)); t=np.where(t<0,far,t); P=O3+D3*(t-.12)[:,None]; s,d,z=cam.pr(P); return s,d
    lay=np.zeros((H,W,4),np.uint8); info=skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType); sf=skia.Surface.MakeRasterDirect(info,lay,W*4); c2=sf.getCanvas(); sc=dc.get('sc',1.)*cam.F/max(1e-3,float((o-cam.p)@cam.f))
    class K:
        def fill(s,pts,c,shade=None,a=255):
            q=curve(pts,True,.35)[0]; s_,d=press(q); c=unpaint(c) if dc.get('blank') or UNP[0] else c; c2.drawPath(path(s_),skia.Paint(Color=col(c,a),AntiAlias=True))
        def clip(s,pts): c2.save(); c2.clipPath(path(press(curve(pts,True,.35)[0])[0]),skia.ClipOp.kIntersect,True)
        def end(s): c2.restore()
        def line(s,pts,w,c=None,taper=True):
            s_,d=press(curve(pts,False,.35)[0]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s_,axis=0),axis=1))]
            if L[-1]<2: return
            x=np.arange(0,L[-1],1.5); q=np.stack([np.interp(x,L,s_[:,i]) for i in(0,1)],1); n=len(q); 
            if n<3: return
            e=np.arange(n)/(n-1); u=np.minimum(1,np.minimum(e,1-e)/.32+.12) if taper else np.ones(n); ribbon(c2,q,u*w*sc/2,c or lk.ink)
    dc['draw'](K()); del c2,sf
    ms=np.isin(M,dc['mats'])&(O==m.id(dc['obj']))&((N@np.asarray(R)[:,2].astype(np.float32))>.04); 
    if not ms.any(): return
    ys,xs=np.where(ms); s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)); mf=cv2.GaussianBlur(ms[s].astype(np.float32),(0,0),.7)[...,None]; l=lay[s].astype(np.float32)*mf
    if dc.get('shade') and not (dc.get('blank') or UNP[0]): k=1-(1-np.array(dc['shade'],np.float32))*(1-sh[s])[...,None]; l[...,:3]*=k
    b=out[s].astype(np.float32); out[s]=np.clip(b*(1-l[...,3:4]/255)+l,0,255).astype(np.uint8)
def over(bg,cel):
    a=cel[...,3:4].astype(np.uint16); return np.minimum(255,cel[...,:3].astype(np.uint16)+(bg[...,:3].astype(np.uint16)*(255-a)+127)//255).astype(np.uint8)
