"""THE LONG WAY HOME: the tools"""
import sys; sys.path[:0]=['/home/claude/show/bus','/home/claude/show/sock']
import ink
import os,math,random,cv2,numpy as np,skia
from s0 import C,Tr,Play,burst,blurred,tintg,vign
import td_cast
from td_cast import tb,spr,glow,over
from t0 import pic,g,gl,S,T,memo
from ink import Sheet,curve,tube,path,INK,W,H,col
B_='/home/claude/show/bus/'
def kb(k):
    n='lb:'+k
    if n not in td_cast._b: a=cv2.imread(B_+f'bg_{k}.png',-1); td_cast._b[n]=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB)
    return n
im=lambda k:tb(kb(k)); im3=lambda k:tb(kb(k))[:,:,:3]
import s0; s0.kb=kb; s0.im3=im3
ST=lambda i:i//2*2
lerp9=lambda a,b,t:a+(b-a)*t
lp2=lambda a,b,t:tuple(p+(q-p)*t for p,q in zip(a,b))
el9=lambda x,y,rx,ry,n=33,r=0.:[(x+math.cos(a)*rx*math.cos(r)-math.sin(a)*ry*math.sin(r),y+math.cos(a)*rx*math.sin(r)+math.sin(a)*ry*math.cos(r)) for a in np.linspace(0,6.283,n)[:-1]]
rr=lambda x0,y0,x1,y1,r=8:[(x0+r,y0),(x1-r,y0),(x1,y0+r),(x1,y1-r),(x1-r,y1),(x0+r,y1),(x0,y1-r),(x0,y0+r)]
qd=lambda *p:[(a,b,1) for a,b in p]
def hand_(s,x,y,a,k='open',f=1,sz=1.0,c=None,sh=None):
    """four fingers, chunky. pointing along +x"""
    c=c or '#fbf6ea'
    with s.at(x,y,a,sz,sz*f):
        if k=='fist': s.form([(-6,-22),(18,-32),(46,-28),(56,-6),(50,18),(24,28),(-4,22)],c,[[(-20,8,1),(60,6,1),(60,40,1),(-20,40,1)]] if sh else None,sh,7); [s.line([(30,v),(54,v+1)],4.5,1,0) for v in(-10,6)]; s.shape([(4,-6),(26,-12),(38,-2),(28,10),(6,10)],c,6,ink=[(0,4)])
        if k=='open': s.form([(-6,-18),(16,-26),(18,-52),(32,-54),(36,-28),(66,-34),(74,-22),(50,-10),(78,-2),(78,12),(48,10),(64,26),(54,36),(30,24),(4,22)],c,None,None,7)
        if k=='point': s.form([(-6,-20),(20,-28),(44,-28),(92,-26),(96,-12),(52,-8),(56,6),(48,24),(20,28),(-4,20)],c,None,None,7); s.line([(30,4),(54,4)],4.5)
        if k=='hold': s.form([(-6,-20),(20,-30),(46,-24),(56,-4),(48,18),(20,26),(-4,20)],c,None,None,7); [s.line([(26+q*2,-14+q*12),(54,-12+q*12)],4.5,1,0) for q in range(3)]
        if k=='flat': s.form([(-6,-16),(20,-22),(70,-18),(80,-6),(66,6),(20,16),(-6,14)],c,None,None,7); s.shape([(6,-14),(20,-40),(34,-38),(30,-14)],c,6.5,ink=[(0,3)])
class lwk:
    """lines keep their weight, nearly, however big the thing is drawn"""
    def __init__(s,sh,k): s.sh,s.k=sh,k
    def __enter__(s): s.o=s.sh.lw; s.sh.lw=s.o/max(.05,abs(s.k))**.60
    def __exit__(s,*a): s.sh.lw=s.o
def hnd(s,x,y,a,kind='open',f=1,c='#fbf6ea',k=.62):
    with lwk(s,k): hand_(s,x,y,a,kind,f,k,c=c)
def ik(sx,sy,hx,hy,l,b=1):
    """an elbow for a shoulder and a hand. l: half an arm. it stretches when it has to"""
    dx,dy=hx-sx,hy-sy; d=math.hypot(dx,dy)+1e-6; h=math.sqrt(max(0.,l*l-d*d/4)); return sx+dx/2-dy/d*h*b,sy+dy/2+dx/d*h*b
def limb2(s,A,H_,l,b,wd,c,w=8,join=1.):
    e=ik(*A,*H_,l,b); m0=lp2(A,e,.55); m1=lp2(e,H_,.45); s.limb([A,m0,(e[0]*.92+.04*(A[0]+H_[0]),e[1]*.92+.04*(A[1]+H_[1])),m1,H_],wd,c,w,join=join,end=0); d=np.array(H_,float)-np.array(m1); d/=np.linalg.norm(d)+1e-6; q=(wd if np.isscalar(wd) else wd[-1])/2.; s.line([(H_[0]-d[1]*q,H_[1]+d[0]*q),(H_[0]+d[0]*3,H_[1]+d[1]*3),(H_[0]+d[1]*q,H_[1]-d[0]*q)],w,0,0); return e
def cutc(i,*T_):
    r=T_[0][1]
    for f,v in T_:
        if f<=i: r=v
    return r()
def shw(s,x,y,rx,ry=None,a=80,c='#101a34'): ry=ry or rx*.18; s.flat(el9(x,y,rx,ry,25),c,a)
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8); cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3); return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
