"""toon.py: clean TV cartoon look. Thick black ink outside, thinner inside, flat colour, one hard shadow. No grain, no paper."""
import skia,math,random,sys,os,subprocess,time
import numpy as np,cv2
from math import sin,cos,pi,atan2,hypot
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit2d import curve,poly,circle,rect,tf,pop,ribbon,rgb,bounds
W,H,FPS=1920,1080,24
INK='#120E16'
def C(h,a=1.): r=rgb(h) if isinstance(h,str) else h;return skia.Color(int(r[0]),int(r[1]),int(r[2]),int(round(255*a)))
def fillp(h,a=1.): return skia.Paint(AntiAlias=True,Color=C(h,a))
def strokep(h,w,a=1.,cap=True): return skia.Paint(AntiAlias=True,Color=C(h,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap)
def ez(k,u):
    u=min(1.,max(0.,u))
    return {'lin':u,'io':u*u*(3-2*u),'in':u*u,'in3':u**3,'out':1-(1-u)**2,'out3':1-(1-u)**3,'back':1+2.7*(u-1)**3+1.7*(u-1)**2,'anti':2.7*u**3-1.7*u*u,'el':1 if u>=1 else 1-math.exp(-6*u)*cos(u*14)}[k]
def mixv(a,b,u):
    if isinstance(a,dict): return {k:mixv(a[k],b[k],u) if k in a and k in b else a.get(k,b.get(k)) for k in {**a,**b}}
    if isinstance(a,(tuple,list)) and isinstance(b,(tuple,list)): return tuple(mixv(x,y,u) for x,y in zip(a,b))
    if isinstance(a,(str,bool,type(None))) or isinstance(b,(str,bool,type(None))): return b if u>=.5 else a
    return a+(b-a)*u
def KF(t,ks):
    """[(frame,value[,ease into it])]"""
    if t<=ks[0][0]: return ks[0][1]
    for a,b in zip(ks,ks[1:]):
        if t<=b[0]: return mixv(a[1],b[1],ez(b[2] if len(b)>2 else 'io',(t-a[0])/(b[0]-a[0]+1e-9)))
    return ks[-1][1]
def hs(*a): return (math.sin(sum(x*k for x,k in zip(a,(127.1,311.7,74.7,41.3))))*43758.5453)%1
def shift(p,dx,dy): q=skia.Path();p.offset(dx,dy,q);return q
def mix(a,b,t): a,b=(rgb(x) if isinstance(x,str) else x for x in(a,b));return tuple(int(round(x+(y-x)*t)) for x,y in zip(a,b))
class Ink:
    """draws on a skia canvas; w = outline of a medium figure in world units"""
    def __init__(s,c,w=11.): s.c=c;s.w=w
    def line(s,pts,w,c=INK,a=1.,closed=False): s.c.drawPath(curve(pts,closed) if len(pts)>2 else poly(pts,0,False),strokep(c,w,a));return s
    def brush(s,pts,w,c=INK,a=1.): s.c.drawPath(ribbon(pts,w),fillp(c,a));return s        # a line that swells and thins
    def out(s,p,w=None):
        """the black behind a shape: thicker below right, like a brush pressed down"""
        w=s.w if w is None else w;s.c.drawPath(p,strokep(INK,2*w));s.c.drawPath(shift(p,w*.22,w*.30),strokep(INK,2*w));return s
    def body(s,p,c,sh=None,d=(-14,-18),hi=None):
        """flat colour with one hard shadow at the lower right (d = how far the light part is moved)"""
        if sh is None: s.c.drawPath(p,fillp(c));return s
        s.c.save();s.c.clipPath(p,doAntiAlias=True);s.c.drawPath(p,fillp(sh));s.c.drawPath(shift(p,*d),fillp(c));s.c.restore();return s
    def shape(s,p,c,sh=None,w=None,d=(-14,-18)): s.out(p,w);s.body(p,c,sh,d);return s
    def group(s,L,w=None):
        """parts of one colour that grow together: first all black, then all colour. L = [(path,colour,shadow)]"""
        for q in L: s.out(q[0],w)
        for q in L: s.body(q[0],*q[1:])
        return s
class Frame:
    def __init__(s,bg='#000000'): s.s=skia.Surface(W,H);s.c=s.s.getCanvas();s.c.clear(C(bg))
    def world(s,cam,par=1.):
        """cam=(x,y,zoom,roll); par<1 further away"""
        x,y,z=cam[:3];r=cam[3] if len(cam)>3 else 0.;z=1+(z-1)*par if par!=1 else z;s.c.save();s.c.translate(W/2,H/2);s.c.rotate(math.degrees(r));s.c.scale(z,z);s.c.translate(-(W/2+(x-W/2)*par),-(H/2+(y-H/2)*par));return s
    def end(s): s.c.restore();return s
    def arr(s): return s.s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]
def sheet(frames,out,cols=4,w=480):
    T=[cv2.resize(a,(w,w*a.shape[0]//a.shape[1]),interpolation=cv2.INTER_AREA) for a in frames]
    while len(T)%cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)])[...,::-1])
