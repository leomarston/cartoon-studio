"""Ink-and-paint drawing kit. Every drawing is a set of hand-placed outlines.
Outline points: (x,y) smooth, (x,y,1) corner. Line is a brush: thick-thin, tapered."""
import math, random, numpy as np, skia
W,H=1920,1080
INK=(0x12,0x0a,0x12)
def col(c,a=255):
    if isinstance(c,str):
        c=c.lstrip('#'); c=tuple(int(c[i:i+2],16) for i in(0,2,4))
    return skia.Color(c[0],c[1],c[2],a)
def _cr(p0,p1,p2,p3,n):
    t=np.linspace(0,1,n,endpoint=False)[:,None]
    p0,p1,p2,p3=[np.asarray(p,float) for p in(p0,p1,p2,p3)]
    d1=np.linalg.norm(p1-p0)**.5+1e-6; d2=np.linalg.norm(p2-p1)**.5+1e-6; d3=np.linalg.norm(p3-p2)**.5+1e-6
    m1=(p1-p0)/d1-(p2-p0)/(d1+d2)+(p2-p1)/d2; m2=(p2-p1)/d2-(p3-p1)/(d2+d3)+(p3-p2)/d3
    m1*=d2; m2*=d2
    a=2*p1-2*p2+m1+m2; b=-3*p1+3*p2-2*m1-m2
    return a*t**3+b*t**2+m1*t+p1
def curve(pts,close=False,step=2.0):
    """-> (N,2) dense polyline, index of each control point, corner flags"""
    n=len(pts); P=[np.array(p[:2],float) for p in pts]; C=[len(p)>2 and bool(p[2]) for p in pts]
    out=[]; idx=[]; tot=0
    for i in range(n if close else n-1):
        p1=P[i]; p2=P[(i+1)%n]
        p0=P[(i-1)%n] if (close or i>0) else 2*p1-p2
        p3=P[(i+2)%n] if (close or i+2<n) else 2*p2-p1
        if C[i]: p0=p1-(p2-p1)*.6
        if C[(i+1)%n]: p3=p2+(p2-p1)*.6
        m=max(2,int(np.linalg.norm(p2-p1)/step))
        idx.append(tot); o=_cr(p0,p1,p2,p3,m); out.append(o); tot+=len(o)
    if not close: idx.append(tot); out.append(P[-1][None,:])
    return np.vstack(out),idx,C
def tube(sp,wd,step=2.0):
    q,idx,_=curve(sp,False,step); s=np.zeros(len(q)); s[1:]=np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))
    if np.isscalar(wd): wd=[wd]*len(idx)
    if len(wd)!=len(idx): wd=list(np.interp(np.linspace(0,1,len(idx)),np.linspace(0,1,len(wd)),wd))
    w=np.interp(s,[s[i] for i in idx],wd)/2
    t=np.gradient(q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9
    n=np.stack([-t[:,1],t[:,0]],1)
    out=[]
    for sg in(1,-1):                               # drop the points that fall back inside the limb at a tight elbow
        a=q+sg*n*w[:,None]; d=np.sqrt(((a[:,None,:]-q[None,:,:])**2).sum(-1)); ok=(d>=w[None,:]*.985).all(1); ok[0]=ok[-1]=True
        a=a[ok]
        if not ok.all():                           # soften the crease where the two halves meet
            for _ in range(3): a[1:-1]=(a[:-2]+2*a[1:-1]+a[2:])/4
        out.append(a)
    return out[0],out[1]
def path(q,close=True):
    p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in q],close); return p
class Sheet:
    def __init__(s,w=W,h=H,bg=None):
        s.w,s.h=w,h; s.a=np.zeros((h,w,4),np.uint8)
        if bg is not None: s.a[:]=bg
        s.sf=skia.Surface(s.a,colorType=skia.kRGBA_8888_ColorType)
        s.c=s.sf.getCanvas(); s.seed=1; s.lw=1.0
    def at(s,x=0,y=0,r=0,sx=1,sy=None): return _At(s,x,y,r,sx,sx if sy is None else sy)
    def inside(s,pts,close=True,raw=False): return _Clip(s,path(pts if raw else curve(pts,True)[0]))
    def _paint(s,c,a=255): return skia.Paint(Color=col(c,a),AntiAlias=True)
    def brush(s,q,w,closed=False,t0=1,t1=1,corner=(),c=INK,a=255,cal=.30):
        """variable width ink line along dense polyline q. t0/t1: 1 = taper to a point"""
        n=len(q); w=w*s.lw
        if n<2: return
        if closed: q=np.vstack([q,q[:1]]); n+=1
        d=np.zeros(n); d[1:]=np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1)); L=d[-1]+1e-6
        t=np.gradient(q,axis=0)
        if closed: t[0]=t[-1]=(q[1]-q[-2])
        t/=np.linalg.norm(t,axis=1)[:,None]+1e-9
        nr=np.stack([-t[:,1],t[:,0]],1)
        ang=np.arctan2(t[:,1],t[:,0]); m=1+cal*np.sin(2*(ang-0.35))
        r=random.Random(s.seed*7919+int(L*3)); ph=r.random()*6.28; ph2=r.random()*6.28
        if closed: k1=max(1,round(L/550)); m*=1+.07*np.sin(d/L*6.283*k1+ph)
        else: m*=1+.06*np.sin(d/120+ph)
        nk=int(max(1,min(n/3,13))); k=np.ones(nk)/nk
        mm=np.convolve(np.pad(m,nk,mode='wrap' if closed else 'edge'),k,'same')[nk:-nk]
        ww=w*.5*mm
        if not closed:
            T=min(L*.48,w*16)
            if t0: ww=ww*np.clip(.12+.88*(d/T)**.75,0,1)
            if t1: ww=ww*np.clip(.12+.88*((L-d)/T)**.75,0,1)
        A=q+nr*ww[:,None]; B=(q-nr*ww[:,None])[::-1]
        p=path(np.vstack([A,B])); p.setFillType(skia.PathFillType.kWinding); pt=s._paint(c,a)
        s.c.drawPath(p,pt)
        s.c.drawCircle(float(q[0][0]),float(q[0][1]),float(ww[0]),pt); s.c.drawCircle(float(q[-1][0]),float(q[-1][1]),float(ww[-1]),pt)
        for i in corner:
            if i<n: s.c.drawCircle(float(q[i][0]),float(q[i][1]),float(ww[i]),pt)
    def shape(s,pts,fill=None,w=8,ink=None,c=INK,close=True):
        """fill + outline. ink=[(i,j),..] = only draw the line from control point i to j"""
        q,idx,C=curve(pts,close)
        if fill is not None: s.c.drawPath(path(q),s._paint(fill))
        if w:
            cr=[idx[i] for i in range(len(pts)) if C[i] and i<len(idx)]
            if ink is None: s.brush(q,w,closed=close,corner=cr,c=c)
            else:
                for i,j in ink:
                    a=idx[i]; b=idx[j] if j<len(idx) else len(q)
                    seg=q[a:b+1] if b>a else np.vstack([q[a:],q[:b+1]])
                    s.brush(seg,w,corner=[k-a for k in cr if a<k<b],c=c)
        s.seed+=1
    def line(s,pts,w=6,t0=1,t1=1,c=INK,a=255):
        q,_,_=curve(pts); s.brush(q,w,t0=t0,t1=t1,c=c,a=a); s.seed+=1
    def limb(s,sp,wd,fill,w=8,c=INK,join=0,end=0):
        """tube. join>0: the root melts into the body (fill wipes the body line there, lines fade in)"""
        A,B=tube(sp,wd); s.c.drawPath(path(np.vstack([A,B[::-1]])),s._paint(fill))
        if join>1: s.c.drawCircle(float(sp[0][0]),float(sp[0][1]),(wd if np.isscalar(wd) else wd[0])*.5*join,s._paint(fill))
        k=int(len(A)*.0)
        if w: e=len(A)-(1 if end else 0); f=len(B)-(1 if end else 0); s.brush(A[k:e],w,t0=1 if join else 0,t1=0,c=c); s.brush(B[k:f],w,t0=1 if join else 0,t1=0,c=c)
        s.seed+=1
    def flat(s,pts,c,a=255):
        s.c.drawPath(path(curve(pts,True)[0]),s._paint(c,a))
    def form(s,pts,fill,sh=None,shc=None,w=8,ink=None,c=INK,hi=None,hic=None):
        """cel: fill, hard shadow and light shapes clipped to it, then the line"""
        q,idx,C=curve(pts,True); s.c.drawPath(path(q),s._paint(fill))
        if sh or hi:
            s.c.save(); s.c.clipPath(path(q),skia.ClipOp.kIntersect,True)
            for z in (sh or ()): s.c.drawPath(path(curve(z,True)[0]),s._paint(shc))
            for z in (hi or ()): s.c.drawPath(path(curve(z,True)[0]),s._paint(hic))
            s.c.restore()
        if w: s.shape(pts,None,w,ink,c)
    def ell(s,x,y,rx,ry,fill=None,w=8,rot=0,c=INK):
        th=np.linspace(0,2*math.pi,int(max(24,(rx+ry)/2)),endpoint=False); cr,sr=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        ex,ey=rx*np.cos(th),ry*np.sin(th); q=np.stack([x+ex*cr-ey*sr,y+ex*sr+ey*cr],1)
        if fill is not None: s.c.drawPath(path(q),s._paint(fill))
        if w: s.brush(q,w,closed=True,c=c,cal=.1)
        s.seed+=1
        return q
    def png(s,f):
        import cv2; cv2.imwrite(f,cv2.cvtColor(s.a[:,:,:3],cv2.COLOR_RGB2BGR))
class _At:
    def __init__(s,sh,x,y,r,sx,sy): s.v=(sh,x,y,r,sx,sy)
    def __enter__(s):
        sh,x,y,r,sx,sy=s.v; sh.c.save(); sh.c.translate(x,y); sh.c.rotate(r); sh.c.scale(sx,sy); return sh
    def __exit__(s,*a): s.v[0].c.restore()
class _Clip:
    def __init__(s,sh,p): s.sh,s.p=sh,p
    def __enter__(s): s.sh.c.save(); s.sh.c.clipPath(s.p,skia.ClipOp.kIntersect,True); return s.sh
    def __exit__(s,*a): s.sh.c.restore()
