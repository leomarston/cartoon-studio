"""pen.py: drawn, not modelled. An outline is a list of points put there by hand: (x,y) goes round, (x,y,0) is a corner.
The line is thin, a bit uneven, thins out where it ends. Colour is flat. Backgrounds are water on paper with a brown pen."""
import numpy as np,cv2,skia,math,random
from math import pi,sin,cos
W,H=1920,1080
def rgb(h): h=h.lstrip('#');return tuple(int(h[i:i+2],16) for i in(0,2,4))
def col(h,a=1.): r,g,b=rgb(h);return skia.ColorSetARGB(int(a*255),r,g,b)
def spl(P,closed=False,n=14):
    """Catmull-Rom between corners, straight where two corners meet"""
    P=[(p[0],p[1],len(p)>2) for p in P];N=len(P);out=[]
    segs=range(N if closed else N-1)
    for i in segs:
        p1,p2=P[i],P[(i+1)%N]
        if p1[2] and p2[2]: out+=[(p1[0],p1[1])];continue
        p0=P[i-1] if (i>0 or closed) else p1;p3=P[(i+2)%N] if (i+2<N or closed) else p2
        if p1[2]: p0=p1
        if p2[2]: p3=p2
        A=lambda k:np.array([p0[k],p1[k],p2[k],p3[k]],float)
        X,Y=A(0),A(1);d=lambda a,b:max(1e-3,math.hypot(X[b]-X[a],Y[b]-Y[a])**.5)
        t0=0;t1=t0+d(0,1) if (X[0],Y[0])!=(X[1],Y[1]) else t0;t2=t1+d(1,2);t3=t2+d(2,3) if (X[2],Y[2])!=(X[3],Y[3]) else t2
        def tan(V): 
            a=(V[1]-V[0])/(t1-t0) if t1>t0 else 0;b=(V[2]-V[1])/(t2-t1);c=(V[3]-V[2])/(t3-t2) if t3>t2 else 0
            m1=(b if t1==t0 else (a*(t2-t1)+b*(t1-t0))/(t2-t0));m2=(b if t3==t2 else (b*(t3-t2)+c*(t2-t1))/(t3-t1));return m1*(t2-t1),m2*(t2-t1)
        mx,my=tan(X),tan(Y)
        for j in range(n):
            u=j/n;h1=2*u**3-3*u*u+1;h2=u**3-2*u*u+u;h3=-2*u**3+3*u*u;h4=u**3-u*u;out.append((h1*X[1]+h2*mx[0]+h3*X[2]+h4*mx[1],h1*Y[1]+h2*my[0]+h3*Y[2]+h4*my[1]))
    if not closed: out.append(P[-1][:2])
    return np.array(out,float)
def path(Q,closed=True):
    p=skia.Path();p.moveTo(*map(float,Q[0]));[p.lineTo(float(x),float(y)) for x,y in Q[1:]];closed and p.close();return p
def even(Q,s=3.,closed=False):
    if closed: Q=np.vstack([Q,Q[:1]])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];n=max(2,int(d[-1]/s)+1);t=np.linspace(0,d[-1],n);return np.c_[np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1])],d[-1]
INK='#17131A'
ZOOM=[1.]                                                      # near pictures don't get fatter lines
class Pen:
    def __init__(s,c,w=4.,seed=1,k=1.): s.c=c;s.w=w;s.R=np.random.RandomState(seed);s.k=k
    def noise(s,L,step=70.):
        n=max(4,int(L/step)+3);return lambda t:np.interp(t*(n-1),range(n),s.R.randn(n))
    def fill(s,P,c_,closed=True,raw=False,a=1.):
        Q=P if raw else spl(P,True);s.c.drawPath(path(Q),skia.Paint(AntiAlias=True,Color=col(c_,a)));return Q
    def line(s,P,w=None,ends=(.25,.25),c_=INK,closed=False,raw=False,a=1.,wob=.5,var=.13):
        """ends: how thin it is at its beginning and its end. 1 = cut off, 0 = to nothing"""
        w=(w or s.w)/ZOOM[0]**.72;Q=np.asarray(P,float) if raw else spl(P,closed);Q,L=even(Q,2.6,closed)
        if len(Q)<3: return
        t=np.linspace(0,1,len(Q));d=np.gradient(Q,axis=0);d/=np.hypot(*d.T)[:,None]+1e-6;N=np.c_[-d[:,1],d[:,0]]
        o=s.noise(L)(t)*wob;hw=w/2*(1+var*s.noise(L,46.)(t))
        if not closed:
            r=min(.45,26./max(L,1));e0,e1=ends;hw*=np.where(t<r,e0+(1-e0)*np.sin(np.clip(t/r,0,1)*pi/2),1)*np.where(t>1-r,e1+(1-e1)*np.sin(np.clip((1-t)/r,0,1)*pi/2),1)
        else: o*=np.sin(np.clip(np.minimum(t,1-t)*8,0,1)*pi/2)
        C=Q+N*o[:,None];X=np.vstack([C+N*hw[:,None],(C-N*hw[:,None])[::-1]]);p=skia.Paint(AntiAlias=True,Color=col(c_,a));pt=path(X);pt.setFillType(skia.PathFillType.kWinding);s.c.drawPath(pt,p)
        for i in(0,-1): s.c.drawCircle(float(C[i,0]),float(C[i,1]),float(hw[i]),p)
    def shape(s,P,c_,w=None,closed=True,**k): s.fill(P,c_);s.line(P,w,closed=closed,**k)
    def clip(s,P,f,raw=False):
        s.c.save();s.c.clipPath(path(P if raw else spl(P,True)),doAntiAlias=True);f();s.c.restore()
    def ticks(s,L,l=11,w=None,c_=INK,ang=1.4,a=1.):
        """short hairs: (x,y) or (x,y,angle)"""
        for q in L:
            x,y=q[:2];g=(q[2] if len(q)>2 else ang)+s.R.randn()*.12;m=l*(1+s.R.randn()*.18);s.line([(x-cos(g)*m/2,y-sin(g)*m/2),(x+cos(g)*m/2+1,y+sin(g)*m/2)],w or s.w*.8,(.5,.2),c_,wob=.2,a=a)
# ------------------------------------------------------------------ water and paper
def fbm(seed,s0,o=5,W=None,H=None,asp=1.):
    W=W or globals()['W'];H=H or globals()['H'];R=np.random.RandomState(seed);A=np.zeros((H,W),np.float32);a=1.;t=0;s=s0
    for i in range(o): A+=a*cv2.resize(R.rand(max(3,int(H/s)+3),max(3,int(W/s/asp)+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);t+=a;a*=.55;s/=2.1
    A/=t;return np.clip(.5+(A-A.mean())/(A.std()*4.2),0,1)
class Water:
    def __init__(s,paper='#F4EEDF',seed=3):
        s.sd=seed;s.I=np.ones((H,W,3),np.float32)*np.array(rgb(paper)[::-1],np.float32);R=np.random.RandomState(seed);g=R.randn(H,W).astype(np.float32);s.gr=cv2.GaussianBlur(g,(0,0),1.1)*2.2;s.gr2=cv2.GaussianBlur(R.randn(H,W).astype(np.float32),(0,0),2.6)*4.;s.X,s.Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));s.ex=(fbm(seed+1,60)-.5)*7;s.ey=(fbm(seed+2,60)-.5)*7;s.n=0
    def mask(s,P,rough=1.,raw=False,holes=()):
        S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.drawPath(path(P if raw else spl(P,True)),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));[c.drawPath(path(spl(h,True)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)) for h in holes]
        m=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3].astype(np.float32)/255.;return cv2.remap(m,s.X+s.ex*rough,s.Y+s.ey*rough,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if rough else m
    def wash(s,P,c_,k=1.,var=.35,edge=.28,gran=.05,size=230,rough=1.,fade=None,soft=0.,holes=(),raw=False):
        """one coat: transparent, uneven, darker where it dried at its edge. fade=(x0,y0,x1,y1): strong at the first point, gone at the second"""
        s.n+=1;m=s.mask(P,rough,raw,holes) if not isinstance(P,np.ndarray) else P
        if soft: m=cv2.GaussianBlur(m,(0,0),soft)
        f=fbm(s.sd*31+s.n,size,5);a=k*(1-var+2*var*f)*(1+gran*s.gr)
        if edge and not soft: a=a+edge*k*np.clip(m-cv2.GaussianBlur(m,(0,0),5.),0,1)*1.6
        if fade: x0,y0,x1,y1=fade;t=((s.X-x0)*(x1-x0)+(s.Y-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2);a=a*np.clip(1-t,0,1)
        a=np.clip(a*m,0,1.25)[...,None];cl=np.array(rgb(c_)[::-1],np.float32)/255.;s.I*=np.power(cl,a);return m
    def flat(s,P,c_,k=1.,rough=.6,raw=False): m=(s.mask(P,rough,raw)*k)[...,None];s.I+=(np.array(rgb(c_)[::-1],np.float32)-s.I)*m
    def out(s): return np.clip(s.I*(1+.012*s.gr2[...,None]+.010*s.gr[...,None]),0,255).astype(np.uint8)
def over(bg,f):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255.;return np.clip(a[...,:3]*al+bg*(1-al),0,255).astype(np.uint8)
