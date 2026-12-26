"""tusche.py: the figures. One black line, the same width all the way round, flat colour, no shadow anywhere. Where two colours meet inside a figure there's no line. Where an arm comes out of a body the line's open"""
import skia,numpy as np,math,random,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from aquarell import bogen
from math import sin,cos,pi,atan2,hypot
SW='#0E0D0E'
def col(h,a=1.): return skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),int(255*min(1.,max(0.,a))))
def pfad(P,zu=True):
    p=skia.Path();p.moveTo(*map(float,P[0]));[p.lineTo(float(x),float(y)) for x,y in P[1:]];zu and p.close();return p
def glatt(P,zu=True):
    """points to outline. (x,y,0) is a corner"""
    Q=[p[:2] for p in P];E=[len(p)>2 for p in P];N=len(P);p_=skia.Path();p_.moveTo(*map(float,Q[0]))
    for i in (range(N) if zu else range(N-1)):
        a,b=np.array(Q[i],float),np.array(Q[(i+1)%N],float);p=np.array(Q[(i-1)%N],float) if (zu or i>0) else a;q=np.array(Q[(i+2)%N],float) if (zu or i<N-2) else b;l=hypot(*(b-a))
        def tg(u,w): d=w-u;return d/(hypot(*d)+1e-6)*l*.36
        t1=np.zeros(2) if E[i] else tg(p,b);t2=np.zeros(2) if E[(i+1)%N] else tg(a,q)
        if E[i]: t1=(b-t2-a)*.33
        if E[(i+1)%N]: t2=(b-(a+t1))*.33
        p_.cubicTo(*map(float,a+t1),*map(float,b-t2),*map(float,b))
    zu and p_.close();return p_
def ell(x,y,a,b=None,r=0.):
    b=a if b is None else b;p=skia.Path();p.addOval(skia.Rect.MakeLTRB(-a,-b,a,b));m=skia.Matrix();m.setRotate(math.degrees(r));m.postTranslate(float(x),float(y));q=skia.Path();p.transform(m,q);return q
def schlauch(P,R,rund=(1,1)):
    """a tube along points. R: one radius or several. that's what their arms are"""
    Q=bogen(P,14) if len(P)>2 else np.linspace(P[0][:2],P[1][:2],24);n=len(Q);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(R)),R) if isinstance(R,(list,tuple)) else np.full(n,float(R));d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([-d[:,1],d[:,0]],1);A,B=Q+N*r[:,None],Q-N*r[:,None];o=list(A)
    if rund[1]: a=atan2(N[-1][1],N[-1][0]);o+=[Q[-1]+r[-1]*np.array([cos(a-k*pi/9),sin(a-k*pi/9)]) for k in range(1,9)]
    o+=list(B[::-1])
    if rund[0]: a=atan2(-N[0][1],-N[0][0]);o+=[Q[0]+r[0]*np.array([cos(a-k*pi/9),sin(a-k*pi/9)]) for k in range(1,9)]
    return pfad(o)
def pol(p,a,r): return (p[0]+r*cos(a),p[1]+r*sin(a))
class Tu:
    def __init__(s,c,lw=4.6,ink=SW): s.c,s.lw,s.ink=c,lw,ink
    def f(s,p,cl,a=1.): s.c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
    def form(s,T,innen=(),lw=None,offen=None):
        """T: [(path,colour)], one line round all of them. innen: colours on them, no line. offen: [(x,y,r)] places where there's no line, because it goes on into something else"""
        lw=lw or s.lw;c=s.c;c.save()
        if offen: [c.clipPath(ell(*o[:2],o[2]),skia.ClipOp.kDifference,True) for o in offen]
        k=skia.Paint(AntiAlias=True,Color=col(s.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*2,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap);[c.drawPath(p,k) for p,_ in T];c.restore();[s.f(p,cl) for p,cl in T]
        if innen:
            u=T[0][0]
            for p,_ in T[1:]: u=skia.Op(u,p,skia.PathOp.kUnion_PathOp) or u
            c.save();c.clipPath(u,skia.ClipOp.kIntersect,True);[i(c) if callable(i) else s.f(i[0],i[1]) for i in innen];c.restore()
    def strich(s,P,w=None,cl=None,spitz=(.5,.5),glatt_=True):
        """a line. its ends get thinner, a bit"""
        w=w or s.lw*.86;Q=bogen(P,12) if glatt_ and len(P)>2 else np.linspace(P[0][:2],P[-1][:2],20) if len(P)==2 else np.array([p[:2] for p in P],float);n=len(Q);u=np.linspace(0,1,n);r=w/2*np.minimum(1.,np.minimum(spitz[0]+(1-spitz[0])*u/.22,spitz[1]+(1-spitz[1])*(1-u)/.22));s.f(schlauch_(Q,r),cl or s.ink)
    def clip(s,p,f): s.c.save();s.c.clipPath(p,skia.ClipOp.kIntersect,True);f();s.c.restore()
def schlauch_(Q,r):
    d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([-d[:,1],d[:,0]],1);A,B=Q+N*r[:,None],Q-N*r[:,None];a=atan2(N[-1][1],N[-1][0]);b=atan2(-N[0][1],-N[0][0]);return pfad(list(A)+[Q[-1]+r[-1]*np.array([cos(a-k*pi/5),sin(a-k*pi/5)]) for k in range(1,5)]+list(B[::-1])+[Q[0]+r[0]*np.array([cos(b-k*pi/5),sin(b-k*pi/5)]) for k in range(1,5)])
def haende(W,a,art='offen',s=1.,sg=1):
    """the end of an arm: small, four fingers, not much of a palm. returns paths and the little lines between"""
    T=lambda u,v:(W[0]+(u*cos(a)-v*sg*sin(a))*s,W[1]+(u*sin(a)+v*sg*cos(a))*s);P=[];L=[]
    if art=='offen': P=[schlauch([T(2,v0),T(16,v1),T(l,v2)],[7.6*s,6.8*s,5.4*s]) for v0,v1,v2,l in((-9,-19,-30,27),(-4,-8,-12,39),(3,4,5,40),(8,15,21,32))]
    elif art=='haengt': P=[schlauch([T(2,v0),T(16,v1),T(l,v2)],[7.4*s,6.6*s,5.2*s]) for v0,v1,v2,l in((-9,-13,-15,24),(-4,-5,-6,36),(3,4,3,37),(8,12,12,29))]
    elif art=='flach': P=[schlauch([T(0,v),T(18,v*1.1),T(l,v*1.15)],[7.2*s,6.6*s,5.4*s]) for v,l in((-12,32),(-4,40),(4,40),(11,33))]+[schlauch([T(-6,-10),T(4,-24),T(15,-30)],[7*s,6.2*s,5*s])]
    elif art=='faust': P=[glatt([T(-8,-14),T(6,-19),T(22,-14),T(27,0),T(22,14),T(6,18),T(-8,14)])];L=[[T(12,-6),T(25,-5)],[T(12,3),T(25,4)],[T(4,-17),T(10,-8),T(4,-2)]]
    elif art=='zeig': P=[glatt([T(-8,-14),T(6,-19),T(20,-15),T(24,0),T(20,14),T(6,18),T(-8,14)]),schlauch([T(8,-11),T(28,-13),T(48,-13)],[7*s,6.4*s,5.2*s])];L=[[T(10,1),T(23,2)],[T(10,9),T(21,10)]]
    return P,L
def arm(G,P,r,cl,hand='offen',ha=None,hs=1.,sg=1,offen=26.,mal=(),lw=None):
    """a hose with a hand on it. offen: how far in there's no line"""
    e=P[-1];q=P[-2];a=ha if ha is not None else atan2(e[1]-q[1],e[0]-q[0]);H,L=haende(e[:2],a,hand,hs,sg);G.form([(schlauch(P,r),cl)]+[(h,cl) for h in H],mal,lw,offen=[(P[0][0],P[0][1],max(offen,(max(r) if isinstance(r,(list,tuple)) else r)*1.05+G.lw*1.3))] if offen else None);[G.strich(l,G.lw*.62) for l in L]
def auge(G,x,y,r,px=0.,py=0.,lid=0.,unten=0.,cl='#8A6A4A',zu='',pu=.17,lw=None):
    """a circle, and a dot that leans against the edge"""
    lw=lw or G.lw*.92;E=ell(x,y,r)
    if zu=='froh': G.form([(E,cl)],lw=lw);G.strich([(x-r*.62,y+r*.22),(x,y-r*.30),(x+r*.62,y+r*.22)],lw*1.15);return
    if lid>.95: G.form([(E,cl)],lw=lw);G.strich([(x-r*.9,y+r*.12),(x,y+r*.34),(x+r*.9,y+r*.12)],lw*1.0);return
    def in_(c):
        h=hypot(px,py);k=min(1.,1/(h+1e-6)) if h>1 else 1.;G.f(ell(x+px*k*r*(1-pu*1.05),y+py*k*r*(1-pu*1.05),r*pu),G.ink)
        if lid>0: yy=y-r+2*r*lid;G.f(pfad([(x-r*2,y-r*2),(x+r*2,y-r*2),(x+r*2,yy),(x-r*2,yy)]),cl);G.strich([(x-r*1.2,yy),(x+r*1.2,yy)],lw,spitz=(1,1))
        if unten>0: yy=y+r-2*r*unten;G.f(glatt([(x-r*1.4,yy+6),(x,yy-r*.12),(x+r*1.4,yy+6),(x+r*1.4,y+r*2,0),(x-r*1.4,y+r*2,0)]),cl);G.strich([(x-r*1.2,yy+5),(x,yy-r*.12),(x+r*1.2,yy+5)],lw,spitz=(1,1))
    G.form([(E,'#FFFFFF')],[in_],lw=lw)
def bild(f,bg=None,w=1920,h=1080):
    a=np.zeros((h,w,4),np.uint8);
    if bg is not None: a[...,:3]=bg;a[...,3]=255
    else: a[:]=(238,236,228,255)
    s=skia.Surface(a,colorType=skia.kRGBA_8888_ColorType);f(s.getCanvas());return a[...,:3]
