"""ink.py: hand-inked look. Flat colour, a brush line that swells and thins, open creases. Every point can go through a warp, so whole drawings bend and squash."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from toon import *
INK='#17131C'
def cr(P,closed,n=7):
    """Catmull-Rom through points; a point with a third value 0 is a corner. Returns an array of points"""
    Q=[(float(p[0]),float(p[1]),(p[2] if len(p)>2 else 1)) for p in P];N=len(Q);out=[]
    if N==2: return np.array([[Q[0][0]+(Q[1][0]-Q[0][0])*t,Q[0][1]+(Q[1][1]-Q[0][1])*t] for t in np.linspace(0,1,n*2)])
    T=[]
    for i in range(N):
        a,b=Q[(i-1)%N] if closed or i>0 else Q[i],Q[(i+1)%N] if closed or i<N-1 else Q[i];T.append(((b[0]-a[0])*.5,(b[1]-a[1])*.5))
    u=np.linspace(0,1,n,endpoint=False)[:,None];h1=2*u**3-3*u**2+1;h2=u**3-2*u**2+u;h3=-2*u**3+3*u**2;h4=u**3-u**2
    for i in range(N if closed else N-1):
        a,b=Q[i],Q[(i+1)%N];A,B=np.array(a[:2]),np.array(b[:2]);d=B-A;L=np.hypot(*d)+1e-9
        def tan(q,k,o):
            if q[2]==0: return d*.55
            t=np.array(T[k]);l=np.hypot(*t)+1e-9;return t*min(1.,1.15*L/l)
        out.append(h1*A+h2*tan(a,i,0)+h3*B+h4*tan(b,(i+1)%N,1))
    r=np.vstack(out);return r if closed else np.vstack([r,[Q[-1][:2]]])
def light2(c,X,dark,light,kd=.4,kl=.5,sh=(24,-20),rim=(0,9)):
    """two more tones for a closed shape X: what is turned away from the light (the shape minus itself moved by sh), and a thin bright rim (moved by rim)"""
    B=topath(np.asarray(X)[:,:2])
    for (dx,dy),col,k in((sh,dark,kd),(rim,light,kl)):
        if k<=0: continue
        A=skia.Path();A.addPath(B);A.offset(dx,dy);q=skia.Op(B,A,skia.PathOp.kDifference_PathOp);q and c.drawPath(q,skia.Paint(AntiAlias=True,Color=C(col,k)))
def even(X,step,closed):
    Y=np.vstack([X,X[:1]]) if closed else X;d=np.hypot(*(np.diff(Y,axis=0)).T);s=np.r_[0,np.cumsum(d)];n=max(4,int(s[-1]/step));t=np.linspace(0,s[-1],n+1);t=t[:-1] if closed else t;return np.c_[np.interp(t,s,Y[:,0]),np.interp(t,s,Y[:,1])],s[-1]
def topath(X,closed=True): p=skia.Path();p.addPoly([skia.Point(float(a),float(b)) for a,b in X],closed);return p
def wob(s,seed): return .5*np.sin(s*.021+seed*2.1)+.3*np.sin(s*.057+seed*4.7)+.2*np.sin(s*.131+seed)
class Pen:
    """w = average width of the outline in the units of the drawing"""
    def __init__(s,c,w=4.5,warp=None,seed=0,light=(-.55,-.83)): s.c=c;s.w=w;s.warp=warp;s.seed=seed;s.L=light;s.k=0
    def pts(s,P,closed=True,n=7): X=cr(P,closed,n);return s.warp(X) if s.warp else X
    def stroke(s,X,w=None,closed=True,taper=(0.,0.),col=INK,a=1.,swell=1.):
        """a brush line along the points X; taper = share of the length that thins out at start and end"""
        w=(w or s.w);s.k+=1;L0=float(np.hypot(*np.diff(np.asarray(X),axis=0).T).sum());Y,L=even(X,min(4.,max(.5,L0/120.)),closed);n=len(Y)
        if n<4: return s
        d=(np.roll(Y,-1,0)-np.roll(Y,1,0)) if closed else np.gradient(Y,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9;nx,ny=d[:,1]/l,-d[:,0]/l
        if closed and np.sum(Y[:,0]*np.roll(Y[:,1],-1)-np.roll(Y[:,0],-1)*Y[:,1])<0: nx,ny=-nx,-ny     # outwards
        t=np.linspace(0,1,n);S=t*L;sh=np.clip(-(nx*s.L[0]+ny*s.L[1]),-1,1) if closed else np.zeros(n);W=w*(.86+.34*sh*swell+.16*wob(S/s_(s),s.seed+s.k))
        if not closed:
            W=w*(.95+.12*wob(S,s.seed+s.k))
            if taper[0]: W=W*np.clip(t/taper[0],.08,1)**.8
            if taper[1]: W=W*np.clip((1-t)/taper[1],.08,1)**.8
        h=np.maximum(W,.35)*.5;A=np.c_[Y[:,0]+nx*h,Y[:,1]+ny*h];B=np.c_[Y[:,0]-nx*h,Y[:,1]-ny*h]
        if closed: p=topath(A);p.addPath(topath(B[::-1]));p.setFillType(skia.PathFillType.kEvenOdd);s.c.drawPath(p,fillp(col,a))
        else: s.c.drawPath(topath(np.vstack([A,B[::-1]])),fillp(col,a));[s.c.drawCircle(float(Y[i][0]),float(Y[i][1]),float(h[i]),fillp(col,a)) for i in(0,-1)]
        return s
    def shape(s,P,col,w=None,closed=True,sh=None,d=(-9,-12),line=True,n=7):
        """flat colour, then its line. sh = one small hard shadow colour"""
        X=s.pts(P,True,n);p=topath(X);s.c.drawPath(p,fillp(col))
        if sh: s.c.save();s.c.clipPath(p,doAntiAlias=True);q=skia.Op(p,shift(p,*d),skia.kDifference_PathOp);q and s.c.drawPath(q,fillp(sh));s.c.restore()
        line and s.stroke(X,w,True);return X
    def fill(s,P,col,a=1.,clip=None): X=s.pts(P);s.clip(clip,lambda:s.c.drawPath(topath(X),fillp(col,a)));return X
    def clip(s,X,f):
        if X is None: return f()
        s.c.save();s.c.clipPath(topath(X),doAntiAlias=True);f();s.c.restore()
    def line(s,P,w=None,taper=(.35,.45),col=INK): X=s.pts(P,False);s.stroke(X,w or s.w*.85,False,taper,col);return X
    def tube(s,P,w,col,lw=None,ends=(True,True),n=6):
        """arm or leg: colour and two side lines, open at the ends (ends = close it there)"""
        X=s.pts(P,False,n);Y,L=even(X,5.,False);m=len(Y);t=np.linspace(0,1,m);W=np.interp(t,np.linspace(0,1,len(w)),w)*.5 if hasattr(w,'__len__') else np.full(m,w*.5);d=np.gradient(Y,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9;nx,ny=d[:,1]/l,-d[:,0]/l;A=np.c_[Y[:,0]+nx*W,Y[:,1]+ny*W];B=np.c_[Y[:,0]-nx*W,Y[:,1]-ny*W];s.c.drawPath(topath(np.vstack([A,B[::-1]])),fillp(col));[s.c.drawCircle(float(Y[i][0]),float(Y[i][1]),float(W[i]),fillp(col)) for i in(0,-1)]
        s.stroke(A,lw or s.w*.9,False,(0. if ends[0] else .05,0.));s.stroke(B,lw or s.w*.9,False,(0. if ends[0] else .05,0.));return A,B
def s_(p): return 1.
def bender(k,h=200.,y0=0.,sx=1.,sy=1.,taper=0.,lean=0.,x0=0.):
    """squash around the ground, then bend the upright axis into an arc: k = angle at height h; taper>0 = heavier below"""
    def f(X):
        x=(X[:,0]-x0)*sx;y=(y0-X[:,1])*sy;x=x*(1+taper*(.5-y/h));x=x+lean*y
        if abs(k)<1e-4: return np.c_[x+x0,y0-y]
        R=h/k;a=y/h*k;return np.c_[R-(R-x)*np.cos(a)+x0,y0-(R-x)*np.sin(a)]
    return f
def chain(*F):
    def f(X):
        for g in F: X=g(X) if g else X
        return X
    return f
