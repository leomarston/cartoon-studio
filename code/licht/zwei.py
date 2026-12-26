"""zwei.py: the other way of drawing, for when it's night and somebody's in trouble. Two tones on everything, a hard edge between them, a thin line, and whatever glows has no line at all.
How the action shows do it: the dark side's nearly as big as the light one, and it's a colour, not grey"""
import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../park')]
from tusche import *
import cv2
rad=math.radians
def hx(h): return tuple(int(h[i:i+2],16) for i in(1,3,5))
def hh(r): return '#%02X%02X%02X'%tuple(int(min(255,max(0,v))) for v in r)
def mix(a,b,u): return hh(tuple(p+(q-p)*u for p,q in zip(hx(a),hx(b))))
def drehen(P,a,o=(0,0),l=1.):
    ca,sa=cos(rad(a)),sin(rad(a));return [(o[0]+((p[0]-o[0])*ca-(p[1]-o[1])*sa)*l,o[1]+((p[0]-o[0])*sa+(p[1]-o[1])*ca)*l)+tuple(p[2:]) for p in P]
def dunkel(cl): r,g,b=hx(cl);return hh((r*.46+14,g*.36+8,b*.52+34))
def schieb(p,dx,dy): m=skia.Matrix.Translate(float(dx),float(dy));q=skia.Path();p.transform(m,q);return q
def ohne(a,b): return skia.Op(a,b,skia.PathOp.kDifference_PathOp) or skia.Path()
def und(a,b): return skia.Op(a,b,skia.PathOp.kIntersect_PathOp) or skia.Path()
def oder(L):
    u=L[0]
    for p in L[1:]: u=skia.Op(u,p,skia.PathOp.kUnion_PathOp) or u
    return u
class Zt(Tu):
    """li: where the light comes from (x,y, length 1). tief: how far the dark reaches in, as a part of the form's size. rand: a thin edge of light on the other side"""
    def __init__(s,c,lw=3.4,li=(-.62,-.78),tief=.30,rand=None,ink='#07060F',nacht=0.): Tu.__init__(s,c,lw,ink);s.li,s.tief,s.rand,s.nacht=li,tief,rand,nacht
    def ton(s,cl): return mix(cl,'#141A3E',s.nacht) if s.nacht else cl
    def form(s,T,innen=(),lw=None,offen=None,dk=(),tief=None,rand=None,hell=(),flach=0):
        """T: [(path,colour[,dark colour])]. dk: dark patches drawn by hand. hell: light ones. flach: no second tone"""
        lw=s.lw if lw is None else lw;c=s.c
        if lw>0:
            c.save()
            if offen: [c.clipPath(ell(*o[:2],o[2]),skia.ClipOp.kDifference,True) for o in offen]
            k=skia.Paint(AntiAlias=True,Color=col(s.ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*2,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap);[c.drawPath(t[0],k) for t in T];c.restore()
        for t in T: s.f(t[0],s.ton(t[1]))
        u=oder([t[0] for t in T])
        if innen: c.save();c.clipPath(u,skia.ClipOp.kIntersect,True);[i(c) if callable(i) else s.f(i[0],s.ton(i[1])) for i in innen];c.restore()
        if not flach:
            tf_=s.tief if tief is None else tief
            for t in T:
                b=t[0].getBounds();d=min(b.width(),b.height())*tf_;d=min(d,90.);sh=ohne(t[0],schieb(t[0],s.li[0]*d,s.li[1]*d));dc=t[2] if len(t)>2 else dunkel(t[1]);c.save();c.clipPath(t[0],skia.ClipOp.kIntersect,True);s.f(sh,s.ton(dc))
                if innen:
                    for i in innen:
                        if not callable(i): s.f(und(und(sh,i[0]),t[0]),s.ton(i[2] if len(i)>2 else dunkel(i[1])))
                c.restore()
        if dk: c.save();c.clipPath(u,skia.ClipOp.kIntersect,True);[s.f(p,s.ton(cl)) for p,cl in dk];c.restore()
        if hell: c.save();c.clipPath(u,skia.ClipOp.kIntersect,True);[s.f(p,cl) for p,cl in hell];c.restore()
        r=rand if rand is not None else s.rand
        if r: w,cl=r[:2];v=r[2] if len(r)>2 else (-s.li[0],-s.li[1]);s.f(ohne(u,schieb(u,-v[0]*w,-v[1]*w)),cl)
def schein(c,x,y,r,cl='#FFC24A',a=.55,mitte=.0):
    """light in the air. it adds up"""
    g=skia.GradientShader.MakeRadial(center=(float(x),float(y)),radius=float(r),colors=[col(cl,a),col(cl,a*.42),col(cl,0.)],positions=[mitte,.42,1.]);c.drawCircle(float(x),float(y),float(r),skia.Paint(AntiAlias=True,Shader=g,BlendMode=skia.BlendMode.kPlus))
def kegel_licht(c,P,cl='#FFC24A',a=.20): c.drawPath(pfad(P),skia.Paint(AntiAlias=True,Color=col(cl,a),BlendMode=skia.BlendMode.kPlus))
def zackig(P,seed=1,h=(8,26),s=(18,46),zu=True):
    """an edge like a flame or a splash: points, never the same twice"""
    R=random.Random(seed);P=np.asarray([p[:2] for p in P],float);Q=np.vstack([P,P[:1]]) if zu else P;d=np.hypot(*np.diff(Q,axis=0).T);S=np.concatenate([[0],np.cumsum(d)]);L=S[-1];f=lambda u:np.array([np.interp(u%L if zu else u,S,Q[:,0]),np.interp(u%L if zu else u,S,Q[:,1])]);ar=sum(Q[i][0]*Q[i+1][1]-Q[i+1][0]*Q[i][1] for i in range(len(Q)-1));sg=1 if ar>0 else -1;u=0;o=[]
    while u<L: w=R.uniform(*s);a,b=f(u),f(min(L-1e-3,u+w*.5));t=b-a;l=hypot(*t)+1e-6;n=np.array([t[1],-t[0]])/l*sg;o+=[(*a,),(*(b+n*R.uniform(*h)+t/l*R.uniform(-6,14)),0)];u+=w
    return o
def strahlkranz(c,x,y,cl,n=26,seed=1,r0=140,W=1920,H=1080,breit=.05,a=1.):
    """what's behind one when it gets serious: wedges out of the middle"""
    R=random.Random(seed)
    for i in range(n): w=2*pi*i/n+R.uniform(-.1,.1);b=R.uniform(.3,1.)*breit;q=R.uniform(.8,2.2)*r0;c.drawPath(pfad([pol((x,y),w,q),pol((x,y),w-b,2400),pol((x,y),w+b,2400)]),skia.Paint(AntiAlias=True,Color=col(cl,a)))
