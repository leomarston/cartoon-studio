"""gouache: opaque shapes with brushstrokes in them, light along the upper edge, no outlines. so that the people stand out"""
import sys; sys.path[:0]=['/home/claude/show/bus']
from ink import *
OUT='/home/claude/show/bus/'
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in(0,2,4))
def mx(a,b,t): a,b=hx(a),hx(b); return '#%02x%02x%02x'%tuple(int(p+(q-p)*t) for p,q in zip(a,b))
def lt(c,d): return mx(c,'#ffffff',d) if d>=0 else mx(c,'#000010',-d)
def rough(q,w,seed):
    r=np.random.RandomState(seed); n=len(q); 
    if n<8 or not w: return q
    k=max(4,n//14); f=lambda:np.interp(np.arange(n),np.linspace(0,n,k+1),np.append(v:=r.randn(k),v[0])); return q+np.stack([f(),f()],1)*w*.55
class Gou:
    def __init__(s,w,h,cut=0): s.w,s.h=w,h; s.a=np.zeros((h,w,4),np.uint8); s.sf=skia.Surface(s.a,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType); s.c=s.sf.getCanvas(); s.n=1; s.g=random.Random(5)
    def _p(s,pts,wob,raw=0): s.n+=1; q=np.array(pts,float) if raw else curve(pts,True,6)[0]; return path(rough(q,wob,s.n))
    def sh(s,pts,c,c2=None,n=0,L=120,wd=14,d=.10,ang=0.,jit=.25,rim=None,wob=3.,raw=0,al=110,hue=None,bend=.12):
        """c at the top, c2 at the bottom. n strokes, L long, wd wide, d lighter or darker. rim=(colour,dx,dy): light on the side it comes from"""
        p=s._p(pts,wob,raw); b=p.getBounds(); c2=c2 or c; k=s.c; k.save(); k.clipPath(p,skia.ClipOp.kIntersect,True)
        P=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,b.top()),skia.Point(0,b.bottom())],[col(c),col(c2)])); 
        if rim: k.drawPath(p,s.P(rim[0])); q=skia.Path(p); q.offset(rim[1],rim[2]); k.drawPath(q,P)
        else: k.drawPath(p,P)
        x0,x1,y0,y1=max(-200,b.left()),min(s.w+200,b.right()),max(-200,b.top()),min(s.h+200,b.bottom())
        for _ in range(n):
            x,y=s.g.uniform(x0,x1),s.g.uniform(y0,y1); a=ang+s.g.uniform(-jit,jit); l=L*s.g.uniform(.5,1.4); t=(y-b.top())/max(1.,b.height()); cc=mx(c,c2,max(0,min(1,t))); cc=lt(cc,s.g.uniform(-d,d)); cc=mx(cc,hue,s.g.uniform(0,.3)) if hue else cc
            q=skia.Path(); q.moveTo(x-math.cos(a)*l/2,y-math.sin(a)*l/2); q.quadTo(x-math.sin(a)*l*bend*s.g.uniform(-1,1),y+math.cos(a)*l*bend*s.g.uniform(-1,1),x+math.cos(a)*l/2,y+math.sin(a)*l/2); k.drawPath(q,s.P(cc,al,wd*s.g.uniform(.5,1.4)))
        k.restore()
    def P(s,c,a=255,w=0): p=skia.Paint(Color=col(c,a),AntiAlias=True); w and (p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(w),p.setStrokeCap(skia.Paint.kRound_Cap),p.setStrokeJoin(skia.Paint.kRound_Join)); return p
    def flat(s,pts,c,a=255,wob=2.,raw=0,blur=0):
        p=s.P(c,a); blur and p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur)); s.c.drawPath(s._p(pts,wob,raw),p)
    def ell(s,x,y,rx,ry,c,a=255,wob=2.,blur=0): s.flat([(x+math.cos(t)*rx,y+math.sin(t)*ry) for t in np.linspace(0,6.283,21)[:-1]],c,a,wob,0,blur)
    def line(s,pts,w,c,a=255): 
        q=curve(pts,False,6)[0]; s.c.drawPath(path(q,False),s.P(c,a,w))
    def hole(s,pts,raw=0): p=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear); s.c.drawPath(s._p(pts,0,raw),p)
    def grad(s,stops,n=300,L=500,wd=26,d=.05,al=60,ang=0.):
        y=np.arange(s.h); C_=np.stack([np.interp(y,[a for a,_ in stops],[hx(c)[q] for _,c in stops]) for q in range(3)],1); s.a[:,:,:3]=C_[:,None,:].astype(np.uint8); s.a[:,:,3]=255
        for _ in range(n): x,yy=s.g.uniform(-200,s.w+200),s.g.uniform(0,s.h-1); c='#%02x%02x%02x'%tuple(int(v) for v in C_[int(yy)]); l=L*s.g.uniform(.4,1.5); a=ang+s.g.uniform(-.06,.06); s.c.drawLine(x-l/2*math.cos(a),yy-l/2*math.sin(a),x+l/2*math.cos(a),yy+l/2*math.sin(a),s.P(lt(c,s.g.uniform(-d,d)),al,wd*s.g.uniform(.4,1.6)))
    def out(s,gr=.022):
        a=s.a.astype(np.float32); al=a[:,:,3:]/255; rgb_=a[:,:,:3]/np.maximum(al,1e-3); r=np.random.RandomState(3); g=cv2.GaussianBlur(r.randn(s.h,s.w).astype(np.float32),(0,0),1.); g/=g.std(); b=cv2.resize(r.randn(s.h//90+2,s.w//90+2).astype(np.float32),(s.w,s.h),interpolation=cv2.INTER_CUBIC); rgb_*=(1+gr*g+.022*b)[...,None]; o=np.dstack([np.clip(rgb_,0,255),a[:,:,3:]]).astype(np.uint8); return o
    def save(s,n,cut=0): o=s.out(); cv2.imwrite(OUT+f'bg_{n}.png',cv2.cvtColor(o,cv2.COLOR_RGBA2BGRA) if cut else cv2.cvtColor(o[:,:,:3],cv2.COLOR_RGB2BGR)); print(n,o.shape,flush=True)
import cv2
el=lambda x,y,rx,ry,n=21:[(x+math.cos(t)*rx,y+math.sin(t)*ry) for t in np.linspace(0,6.283,n)[:-1]]
q4=lambda x0,y0,x1,y1:[(x0,y0,1),(x1,y0,1),(x1,y1,1),(x0,y1,1)]
def blobt(g,x,y,rx,ry,n=11,j=.14): return [(x+math.cos(a)*rx*g.uniform(1-j,1+j),y+math.sin(a)*ry*g.uniform(1-j,1+j)) for a in np.linspace(0,6.283,n+1)[:-1]]
