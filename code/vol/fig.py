"""fig.py: a figure with construction. Points and balls in space, from which every drawing gets its outline anew. Looks flat, turns round.
x right, y up, z towards us. A pose is a dictionary; nothing in here knows about time."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ink')]
from ink import *
import numpy as np,math,contourpy
from math import sin,cos,pi
V=lambda *a:np.array(a,float)
def unit(v): return v/(np.linalg.norm(v)+1e-9)
def rot(ax,a):
    x,y,z=unit(np.asarray(ax,float));c,s=cos(a),sin(a);C_=1-c
    return np.array([[c+x*x*C_,x*y*C_-z*s,x*z*C_+y*s],[y*x*C_+z*s,c+y*y*C_,y*z*C_-x*s],[z*x*C_-y*s,z*y*C_+x*s,c+z*z*C_]])
RY=lambda a:rot((0,1,0),a)
class View:
    """where we look from. pitch>0: from above. s = pixels per unit, (ox,oy) = where the floor point (0,0,0) is in the picture"""
    def __init__(s,ox=960,oy=900,s_=1.,pitch=.12,yaw=0.,persp=0.): s.o=(ox,oy);s.s=s_;s.M=rot((1,0,0),pitch)@RY(yaw);s.p=persp
    def __call__(s,p): q=s.M@np.asarray(p,float);k=s.s/(1-s.p*q[2]);return V(s.o[0]+q[0]*k,s.o[1]-q[1]*k,q[2])
    def k(s,p): q=s.M@np.asarray(p,float);return s.s/(1-s.p*q[2])
    def n(s,v): return (s.M@np.asarray(v,float))
def blob(B,k=18.,grow=0.,step=None):
    """outline of a handful of circles (x,y,r) that flow into each other. k = how softly. Returns the largest contour"""
    B=np.array([b[:3] for b in B],float);x0,y0=(B[:,:2]-B[:,2:]).min(0)-30;x1,y1=(B[:,:2]+B[:,2:]).max(0)+30;st=step or max(1.5,min(6.,(max(x1-x0,y1-y0))/130.));X=np.arange(x0,x1+st,st);Y=np.arange(y0,y1+st,st);D=np.full((len(Y),len(X)),1e9)
    for x,y,r in B:
        d=np.hypot(X[None]-x,Y[:,None]-y)-r
        if k>0: h=np.clip(.5+.5*(D-d)/k,0,1);D=np.where(D>1e8,d,D*(1-h)+d*h-k*h*(1-h))
        else: D=np.minimum(D,d)
    L=contourpy.contour_generator(X,Y,D).lines(grow);return max(L,key=len)[:-1]
def smooth(X,n=2.,closed=True):
    w=np.exp(-.5*(np.arange(-9,10)/n)**2);w/=w.sum();Y=np.vstack([X[-9:],X,X[:9]]) if closed else np.vstack([np.repeat(X[:1],9,0),X,np.repeat(X[-1:],9,0)]);return np.c_[np.convolve(Y[:,0],w,'valid'),np.convolve(Y[:,1],w,'valid')]
class Ink(Pen):
    """the line: thick where the shadow is, thin where the light is"""
    def go(s,X,w=None,closed=True,taper=(0,0),col=INK): s.stroke(np.asarray(X)[:,:2],w or s.w,closed,taper,col,swell=1.75 if closed else 1.)
    def flat(s,X,col,a=1.): s.c.drawPath(topath(np.asarray(X)[:,:2]),fillp(col,a))
    def shade(s,X,col,d,a=1.,clip=None):
        """what is turned away from the light: the shape minus itself, moved"""
        p=topath(np.asarray(X)[:,:2]);q=skia.Op(p,shift(p,*d),skia.kDifference_PathOp);q and s.c.drawPath(q,fillp(col,a))
def curve3(P,n=18):
    """a smooth line through points in space"""
    P=[np.asarray(p,float) for p in P];Q=np.array(P);N=len(P)
    if N==2: return np.array([P[0]+(P[1]-P[0])*t for t in np.linspace(0,1,n)])
    T=np.gradient(Q,axis=0);out=[]
    m=max(2,n//(N-1))
    for i in range(N-1):
        for t in np.linspace(0,1,m,endpoint=i==N-2):
            h1=2*t**3-3*t**2+1;h2=t**3-2*t*t+t;h3=-2*t**3+3*t*t;h4=t**3-t*t;out.append(h1*Q[i]+h2*T[i]+h3*Q[i+1]+h4*T[i+1])
    return np.array(out)
def tube2(c,I,vw,P3,W,col,sh=None,ends=(0,1),lw=None,extra=(),kk=3.):
    """arm, leg, finger: a soft hose through points in space. Its beginning grows out of something and has no line there"""
    C=curve3(P3,24);Q=np.array([vw(p) for p in C]);K=np.array([vw.k(p) for p in C]);w=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,len(W)),W)*K*.5
    X=smooth(blob(np.vstack([np.c_[Q[:,:2],w]]+[[e] for e in extra]),kk*vw.s,step=max(1.2,float(w.mean())/7.)),1.5);I.flat(X,col);p=topath(X)
    st=None
    if not ends[0]: st=skia.Path();st.addCircle(float(Q[0,0]),float(Q[0,1]),float(w[0]*1.18))
    if sh:
        c.save();c.clipPath(p,doAntiAlias=True);st and c.clipPath(st,skia.ClipOp.kDifference,True);I.shade(X,sh,(-.40*float(w.mean()),-.60*float(w.mean())));c.restore()
    c.save();st and c.clipPath(st,skia.ClipOp.kDifference,True);I.go(X,lw);c.restore()
    return Q
def ell_(x,y,a,b,n=20): return [(x+a*cos(t),y+b*sin(t)) for t in np.linspace(0,2*pi,n,endpoint=False)]
