"""wob.py: a line that can't sit still. Every shape is redrawn on threes, a little differently, like somebody tracing it again and again.
W=Wob(c,t); W.sh(path,fill,..) one shape; W.gr([(path,fill)..],[(path,fill)..]) several with one outline and shades inside; W.ln(points,w)"""
import sys;sys.path[:0]=['/home/claude/show/toon']
from toon import *
from math import hypot
INK='#3A1430'                               # aubergine, never black
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def lp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def sm(a,b,t): u=clamp((t-a)/float(b-a)) if b!=a else float(t>=a);return u*u*(3-2*u)
def one(P,R):
    for i in range(6):
        try: return tube([(x+.31*i*(j%2),y+.17*i) for j,(x,y) in enumerate(P)],R)
        except RuntimeError: pass
    return tube([P[0],P[-1]],[R[0],R[-1]])
class Wob:
    def __init__(s,c,t=0,lw=7.,ink=INK,dev=1.9,seg=34.,on=3): s.c,s.t,s.lw,s.ink,s.dev,s.seg,s.k,s.i=c,int(t)//on,lw,ink,dev,seg,int(t)//on%4,0
    def w(s,p,dev=None):
        """the same path, a little off. four versions go round"""
        s.i+=1;d=s.dev if dev is None else dev
        if d<=0: return p
        b=p.getBounds();sg=max(4.,min(s.seg,(b.width()+b.height())/5.5));d=d*min(1.,sg/s.seg+.15);q=skia.Path();pa=skia.Paint(PathEffect=skia.PathEffect.MakeCompose(skia.CornerPathEffect.Make(sg*.9),skia.DiscretePathEffect.Make(sg,d,s.i*7+s.k*131)));pa.getFillPath(p,q);q.setFillType(p.getFillType());return q
    def rd(s,p,w=None,cl=None,a=1.): s.c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl or s.ink,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w or s.lw,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
    def sh(s,p,fill,line=True,lw=None,dev=None): q=s.w(p,dev);F(s.c,q,fill);line and s.rd(q,lw);return q
    def gr(s,parts,shade=(),lw=None,dev=None,root=()):
        """first all outlines, then all fills: one body"""
        Q=[(s.w(p,dev),f) for p,f in parts];lw=lw or s.lw
        for p,_ in Q: s.rd(p,lw*2)
        for p,f in Q: F(s.c,p,f)
        if shade:
            u=Q[0][0]
            for p,_ in Q[1:]: u=skia.Op(u,p,skia.PathOp.kUnion_PathOp) or u
            s.c.save();s.c.clipPath(u,True)
            for p,f in shade: F(s.c,s.w(p,dev),f)
            s.c.restore()
        return Q
    def wo(s,P,dev=None,smooth=True):
        """an open line that trembles"""
        s.i+=1;d=min(s.dev,1.6) if dev is None else dev;Q=[]
        if smooth: Q=[(float(x),float(y)) for x,y in spline([tuple(map(float,p)) for p in P],12.)]
        else:
            for a,b in zip(P[:-1],P[1:]): n=max(1,int(hypot(b[0]-a[0],b[1]-a[1])/12.));Q+=[lp(a,b,j/float(n)) for j in range(n)]
            Q.append(tuple(P[-1]))
        R=random.Random(s.i*7+s.k*131);n=len(Q)//4+3;N=[(R.uniform(-d,d),R.uniform(-d,d)) for _ in range(n)];p=skia.Path()
        for j,(x,y) in enumerate(Q): u=j/4.;i=int(u);f=u-i;o=lp(N[i],N[i+1],f);(p.moveTo if j==0 else p.lineTo)(x+o[0],y+o[1])
        return p
    def ln(s,P,w=None,cl=None,a=1.,smooth=False): s.rd(s.wo(P,None,smooth),w,cl,a)
    def clip(s,p,f): s.c.save();s.c.clipPath(p,True);f();s.c.restore()
def blob_open(P):
    Q=spline([tuple(map(float,p)) for p in P],10.);p=skia.Path();p.moveTo(float(Q[0][0]),float(Q[0][1]));[p.lineTo(float(x),float(y)) for x,y in Q[1:]];return p
def dots(c,clip,x0,y0,x1,y1,cl,sp=22.,r0=2.,r1=8.,a=1.,vert=True):
    """printed shade: the dots grow downwards (or to the right)"""
    c.save();clip is not None and c.clipPath(clip,True);p=skia.Path();j=0;y=y0
    while y<y1:
        x=x0+(sp/2 if j%2 else 0)
        while x<x1: u=(y-y0)/(y1-y0) if vert else (x-x0)/(x1-x0);r=r0+(r1-r0)*u;r>.4 and p.addCircle(x,y,r);x+=sp
        y+=sp*.5;j+=1
    F(c,p,cl,a);c.restore()
