"""timing, cloth, weather: everything that makes the drawings move"""
import numpy as np,math,cv2,skia,random
from model import *
from cast import *
from flat2d import draw
from sets import street,FOG
def tint(pal,a=(1.0,.95,.96),b=(.86,.76,.98)):
    f=lambda c,k:'#%02x%02x%02x'%tuple(int(min(255,v*q)) for v,q in zip(col3(c),k)) if c else None
    return {k:(f(v[0],a) if k not in(LAMP,EMB) else v[0],f(v[1],b) if k not in(LAMP,EMB) else v[1],f(v[2],a) if len(v)>2 else None) for k,v in pal.items()}
DUSK=tint(PAL)
def E_(k,t):
    t=min(1,max(0,t))
    if k=='lin': return t
    if k=='in': return t**2.4
    if k=='out': return 1-(1-t)**2.6
    if k=='io': t=min(1,max(0,(t-.16)/.60)); return t*t*(3-2*t)          # wait, go, be there: poses are held, not floated through
    if k=='snap': return 1-(1-t)**4.5
    if k=='back': return 1+2.7*(t-1)**3+1.7*(t-1)**2
    if k=='hold': return 0. if t<1 else 1.
    return t
def mix(a,b,t):
    if isinstance(a,dict):
        o={}
        for k in set(a)|set(b): o[k]=mix(a[k],b[k],t) if k in a and k in b else (b.get(k,a.get(k)))
        return o
    if isinstance(a,(str,type(None))) or isinstance(b,(str,type(None))): return b if t>=.5 else a
    if isinstance(a,(list,tuple)) and len(a)==len(b): return type(a)(mix(x,y,t) for x,y in zip(a,b))
    if isinstance(a,np.ndarray) or np.isscalar(a): return a+(b-a)*t
    return b if t>=.5 else a
def keys(f,K):
    """K: [(frame,value,ease into it)]"""
    if f<=K[0][0]: return K[0][1]
    for a,b in zip(K[:-1],K[1:]):
        if f<b[0]: return mix(a[1],b[1],E_(b[2] if len(b)>2 else 'io',(f-a[0])/(b[0]-a[0])))
    return K[-1][1]
def P(base,**k): d=dict(base); d.update(k); return d
class Cloth:
    """the scarf's loose end"""
    def __init__(s,a,d,n=7,l=12.): s.n=n; s.l=l; s.x=np.array([V(a)+nz(d)*l*i for i in range(n)]); s.v=s.x.copy()
    def step(s,a,wind,dt=1/24.,g=520.,drag=3.2,t=0,floor=2.):
        for _ in range(4):
            h=dt/4; vel=(s.x-s.v)/h; i=np.arange(s.n)[:,None]; w=V(wind)*(1+.45*np.sin(t*9-i*1.1))+np.c_[np.zeros(s.n),np.sin(t*13-i[:,0]*1.25)*70,np.cos(t*11-i[:,0]*.9)*50]*np.linalg.norm(wind)/260.; acc=V(0,-g,0)+(w-vel)*drag; nx=s.x+(s.x-s.v)*.985+acc*h*h; s.v=s.x; s.x=nx; s.x[0]=a
            for _ in range(8):
                d=s.x[1:]-s.x[:-1]; L=np.linalg.norm(d,axis=1)[:,None]+1e-9; c=d*(1-s.l/L)*.5; s.x[1:]-=c; s.x[:-1]+=c; s.x[0]=a
            s.x[:,1]=np.maximum(s.x[:,1],floor)
        tg=np.gradient(s.x,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]+1e-9; up=np.cross(tg,[0,0,1.]); up/=np.linalg.norm(up,axis=1)[:,None]+1e-6; i=np.arange(s.n); am=min(1,np.linalg.norm(wind)/140.)*7.5*(i/(s.n-1.))**1.1*(s.l/12.); wv=np.sin(t*15.-i*1.25)*am; w2=np.cos(t*12.-i*1.05)*am*.7; o=s.x+up*wv[:,None]+np.cross(tg,up)*w2[:,None]; o[:,1]=np.maximum(o[:,1],floor); return [v.copy() for v in o]
def anchor(p,hero=False):
    q=dict(HD if hero else D); q.update(p); root=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*q['che'])
    return (root+Rp@V(0,13,0)+Rc@V(0,27,1)+Rc@V(-9,21,-10)) if hero else (root+Rp@V(0,9,0)+Rc@V(0,17,1)+Rc@V(-6,13,-7.5))
class Loose:
    """runs scarf and hair through a shot in advance"""
    def __init__(s,pose,n,hero=False,wind=(120,20,-160),d=(-.3,-.2,-1),pre=16,g=520.):
        s.t=[]; s.l=[]; a0=anchor(pose(0),hero); c=Cloth(a0,d,7 if not hero else 8,12. if not hero else 16.); w=wind if callable(wind) else (lambda f:wind)
        for i in range(pre): c.step(a0,w(0),t=i/24.-1,g=g)
        lag=np.zeros(3); lv=np.zeros(3); pa=a0
        for f in range(n+1): a=anchor(pose(f),hero); s.t.append(c.step(a,w(f),t=f/24.,g=g)); v=a-pa; pa=a; tg=-np.clip(v*1.1,-11,11)+V(w(f))*.012; lv=lv*.62+(tg-lag)*.34; lag=lag+lv; s.l.append(lag.copy())
    def __call__(s,p,f): return dict(p,tail=s.t[f],lag=tuple(s.l[f]))
# ------------------------------------------------ effects, all drawn flat
class Fx:
    def __init__(s): s.a=np.zeros((H,W,4),np.uint8); s.sf=skia.Surface(s.a,colorType=skia.kRGBA_8888_ColorType) if False else skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),s.a,W*4); s.c=s.sf.getCanvas()
    def poly(s,q,c,a=255): s.c.drawPath(path(np.asarray(q,float)),skia.Paint(Color=col(c,a),AntiAlias=True))
    def blob(s,pts,c,a=255): s.poly(curve(pts,True)[0],c,a)
    def ink(s,q,w,c=INK,a=255): ribbon(s.c,np.asarray(q,float),np.asarray(w,float) if not np.isscalar(w) else np.full(len(q),w/2.),c,a)
def drop(x,y,dx,dy,r,wob=0,k=0):
    """tongue of flame: round at the bottom, a bent point at the top"""
    L=math.hypot(dx,dy)+1e-6; ux,uy=dx/L,dy/L; nx,ny=-uy,ux; b=math.sin(k)*wob; return [(x-ux*r*.75,y-uy*r*.75),(x+nx*r*.95,y+ny*r*.95),(x+ux*L*.45+nx*(r*.62+b),y+uy*L*.45+ny*(r*.62+b)),(x+ux*L+nx*b*1.6,y+uy*L+ny*b*1.6,1),(x+ux*L*.42-nx*(r*.5-b),y+uy*L*.42-ny*(r*.5-b)),(x-nx*r*.95,y-ny*r*.95)]
FIRE=(('#c9341f',1.0),('#ff7a22',.80),('#ffc04a',.55),('#fff3bd',.30))
def flames(fx,src,f,rise=(0,-1),size=1.,seed=0,cols=FIRE,wind=(0,0),n=2):
    """src: [(x,y,r)] burning points on screen. Big licks with a few loose tongues that break off the top"""
    T_=[]; L_=[]; ux,uy=rise; nx,ny=-uy,ux
    for j,(x,y,r) in enumerate(src):
        for i in range(n):
            ph=random.Random(seed*991+j*37+i*7).random(); q=(f/12.)*.95+ph; u=q%1.0; cyc=int(q); g=random.Random(seed+j*131+i*17+cyc*53); big=g.random()<.42; ox=g.uniform(-.55,.55)*r; hh=(3.4 if big else 1.9)*r*size*(.45+math.sin(min(1,u*1.25)*math.pi)*.75)*g.uniform(.8,1.2); rr=r*(1.0 if big else .72)*(1.05-.45*u); X=x+ox+wind[0]*u*r; Y=y+wind[1]*u*r; T_.append((X,Y,ux*hh+wind[0]*hh*.45,uy*hh+wind[1]*hh*.45,rr,g.uniform(0,6.3)+f*.45))
            if big and u>.45: v=(u-.45)/.55; k=hh*(.95+v*.9); L_.append((X+ux*k+wind[0]*k*.5+nx*math.sin(f*.6+ph*6)*r*.5,Y+uy*k+wind[1]*k*.5+ny*math.sin(f*.6+ph*6)*r*.5,ux*r*1.1,uy*r*1.1,r*.30*(1-v),ph*6))
    for c,k in cols:
        for X,Y,dx,dy,rr,ph in T_:
            if rr*k<1.2: continue
            fx.blob(drop(X,Y+rr*(1-k)*.45,dx*k*(.96 if k>.9 else .9),dy*k*(.96 if k>.9 else .9),rr*k,rr*.75*k,ph),c)
        if k>.5:
            for X,Y,dx,dy,rr,ph in L_:
                if rr*k>1.5: fx.blob(drop(X,Y,dx*k,dy*k,rr*k,rr*.4*k,ph),c)
class Puff:
    """dust or smoke that rolls outward, thins and breaks up"""
    def __init__(s,x,y,z,n=9,r=26,v=120,up=.35,life=20,seed=1,c=('#c9b4b8','#8b7690'),dirs=(0,360),line=True,born=0,flat=.35):
        g=random.Random(seed); s.p=[]; s.c=c; s.life=life; s.line=line; s.born=born; n=int(n*2.4); r=r*.60
        for i in range(n): a=math.radians(g.uniform(*dirs)); sp=v*g.uniform(.45,1.1); s.p.append((V(x+math.cos(a)*r*.5,y+r*.3*g.random(),z+math.sin(a)*r*.5),V(math.cos(a)*sp,sp*up*g.uniform(.4,1.6),math.sin(a)*sp),r*g.choice((.45,.6,.8,1.,1.25)),g.uniform(.6,1.15),g.uniform(0,6.3)))
    def draw(s,fx,cam,f):
        t=f-s.born
        if t<0 or t>=s.life*1.15: return
        B=[]
        for x,v,r,l,ph in s.p:
            u=t/(s.life*l)
            if u>=1: continue
            k=(1-math.exp(-3.2*u))/3.2; pos=x+v*k*s.life/24.*2.2+V(0,14*u*u,0); q,d,z=cam.pr(pos); 
            if z<20: continue
            R_=r*(.55+1.1*min(1,u*2.4))*(1-max(0,u-.35)/.65)**.8*cam.F/z; 
            if R_>1.5: B.append((q[0],q[1],R_,ph,u))
        sh=lambda R_,ph,o=0,k=1.:[(math.cos(a)*R_*k*(1+.10*math.sin(3*a+ph)),math.sin(a)*R_*k*(1+.08*math.sin(2*a+ph*2))) for a in np.linspace(0,2*math.pi,15)[:-1]]
        if s.line:
            for X,Y,R_,ph,u in B: fx.blob([(X+a,Y+b) for a,b in sh(R_+2.4,ph)],INK)
        for X,Y,R_,ph,u in B: fx.blob([(X+a,Y+b) for a,b in sh(R_,ph)],s.c[1])
        for X,Y,R_,ph,u in B: fx.blob([(X+a-R_*.14,Y+b-R_*.24) for a,b in sh(R_,ph,k=.78)],s.c[0])
        if s.line:
            for X,Y,R_,ph,u in B:
                if R_>14 and math.sin(ph*7)>.45: a=np.linspace(ph,ph+1.5,12); fx.ink(np.stack([X+np.cos(a)*R_*.93,Y+np.sin(a)*R_*.93],1),np.sin(np.linspace(0,math.pi,12))*1.5+.1)
class Bits:
    """broken pieces that fly and fall"""
    def __init__(s,x,y,z,n=12,v=260,r=7,seed=1,cols=('#8b7690','#5a4a66','#c0a8a4'),born=0,up=1.1,dirs=(0,360),g=620,life=30):
        q=random.Random(seed); s.b=born; s.g=g; s.life=life; s.p=[]
        for i in range(n): a=math.radians(q.uniform(*dirs)); sp=v*q.uniform(.35,1.1); s.p.append((V(x,y,z),V(math.cos(a)*sp,sp*up*q.uniform(.5,1.4),math.sin(a)*sp),r*q.uniform(.4,1.4),q.choice(cols),q.uniform(-22,22),[q.uniform(.6,1.2) for _ in range(5)]))
    def draw(s,fx,cam,f):
        t=(f-s.b)/24.
        if t<0 or t*24>s.life: return
        for x,v,r,c,w,sh in s.p:
            pos=x+v*t-V(0,s.g*t*t/2,0)
            if pos[1]<1: pos[1]=1
            q,d,z=cam.pr(pos)
            if z<15: continue
            R_=r*cam.F/z
            if R_<1: continue
            P_=[(q[0]+math.cos(i*1.2566+w*t)*R_*sh[i],q[1]+math.sin(i*1.2566+w*t)*R_*sh[i]) for i in range(5)]; fx.poly([(a+(a-q[0])/R_*2.4,b+(b-q[1])/R_*2.4) for a,b in P_],INK); fx.poly(P_,c)
def rays(fx,cx,cy,f,n=46,r0=260,r1=1400,c='#fff3d8',w=(5,26),seed=0,a=255):
    """lines that rush to one point, new on every drawing"""
    g=random.Random(seed+f*17)
    for i in range(n):
        an=(i+g.uniform(-.4,.4))/n*6.283; R0=r0*g.uniform(.85,1.7); ww=g.uniform(*w); ca,sa=math.cos(an),math.sin(an); fx.poly([(cx+ca*R0,cy+sa*R0*.75),(cx+ca*r1-sa*ww,cy+sa*r1+ca*ww),(cx+ca*r1+sa*ww,cy+sa*r1-ca*ww)],c,a)
def star(fx,x,y,R,f=0,n=11,cols=(('#ff7a22',1.),('#ffd45a',.74),('#fffbe6',.48)),seed=0):
    g=random.Random(seed); o=[(g.uniform(.8,1.25),g.uniform(.34,.5),g.uniform(-.12,.12)) for _ in range(n)]
    for c,k in cols:
        P_=[]
        for i,(a,b,d) in enumerate(o): t=(i+d)/n*6.283+seed; t2=(i+.5)/n*6.283+seed; P_+=[(x+math.cos(t)*R*a*k,y+math.sin(t)*R*a*k),(x+math.cos(t2)*R*b*k,y+math.sin(t2)*R*b*k)]
        fx.poly(P_,c)
def glow(im,x,y,r,c,a=.6):
    k=8; yy,xx=np.mgrid[k//2:H:k,k//2:W:k].astype(np.float32); m=np.exp(-((xx-x)**2+(yy-y)**2)/(r*r))*a; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; b=im[...,:3].astype(np.float32); return np.clip(255-(255-b)*(1-m*np.array(col3(c),np.float32)/255),0,255).astype(np.uint8)
def soft(im,cel,r=26,a=.7):
    """light spilling from an effect layer on to everything"""
    s_=cv2.resize(cel,(W//8,H//8),interpolation=cv2.INTER_AREA); s_=cv2.GaussianBlur(s_,(0,0),r/8.); s_=cv2.resize(s_,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)[...,:3]*a; b=im[...,:3].astype(np.float32); return np.clip(255-(255-b)*(255-s_)/255,0,255).astype(np.uint8)
VIG=None
def grade(im,shake=(0,0),vig=.30):
    global VIG
    if VIG is None: yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=np.clip((((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.66))**2)-.35,0,1)[...,None]
    b=im.astype(np.float32); b=b*(1-VIG*vig*np.array([1.,1.05,.85],np.float32)); b=np.clip(b,0,255).astype(np.uint8)
    if shake!=(0,0): dx,dy=shake; m=12; M=np.float32([[1+2*m/W,0,dx-m],[0,1+2*m/H,dy-m]]); b=cv2.warpAffine(b,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return b
def shake(f,f0,amp=16,n=12,seed=0):
    t=f-f0
    if t<0 or t>=n: return (0,0)
    g=random.Random(seed+t); k=(1-t/n)**1.6*amp; return (g.choice((-1,1))*k*.6,(1 if t%2==0 else -1)*k)
def steam(fx,P_,c=('#fff3e4','#dcb9bd')):
    """one soft body made of many rounds: (x,y,r)"""
    P_=[p for p in P_ if p[2]>2]; sh=lambda r,k,o:[(math.cos(a)*r*k*(1+.09*math.sin(3*a+o)),math.sin(a)*r*k*(1+.07*math.sin(2*a+o))) for a in np.linspace(0,2*math.pi,15)[:-1]]
    for x,y,r in P_: fx.blob([(x+a,y+b) for a,b in sh(r+2.2,1,x*.01)],'#3a2038')
    for x,y,r in P_: fx.blob([(x+a,y+b) for a,b in sh(r,1,x*.01)],c[1])
    for x,y,r in P_: fx.blob([(x+a-r*.08,y+b-r*.18) for a,b in sh(r,.82,x*.01)],c[0])
def jet(x,y,dx,dy,L,f,n=9,r0=9,r1=58,seed=0):
    o=[]
    for i in range(n): u=((f*.075+i/n)%1); o.append((x+dx*(6+u*L)+math.sin(i*2.1+u*5+seed)*12*u,y+dy*(6+u*L)+math.cos(i*1.7+u*4+seed)*16*u,(r0+(r1-r0)*u**.7)*(1 if u<.6 else (1-u)/.4)))
    return sorted(o,key=lambda q:q[2])
SUN=((-.25,.35,-.9),.62,'#ffa86a',.85)
HISET=()
def look(l=(-.5,.72,.55),lw=4.4,rim=None,pal=None,**k): l=np.array(l,float); return Look(pal or DUSK,lw=lw,light=l,thr=.08,hi=l,hithr=.90,rim=rim,ground=k.pop('ground',0.),norim=(LAMP,EMB,HOLE,CHROME,255),hiset=HISET,**k)
FAST=False; LAST=[None]
def comp(bg,m,cam,lk,shc=(.50,.44,.66)):
    if FAST and LAST[0] is not None: return tuple(x.copy() for x in LAST[0])
    LAST[0]=_comp(bg,m,cam,lk,shc); return tuple(x.copy() for x in LAST[0])
def _comp(bg,m,cam,lk,shc):
    cel,T,O=draw(m,cam,lk); o=bg
    if lk.gs is not None: g=lk.gs[...,None]*(1-np.array(shc,np.float32)); o=(bg.astype(np.float32)*(1-g)).astype(np.uint8)
    return over(o,cel),cel,T
def lay(im,fx,s=0): 
    b=im
    if s: b=soft(b,fx.a,60,s)
    return over(b,fx.a)
def lines(im,ang,L):
    """a painted background streaked along the movement"""
    k=np.zeros((L,L),np.float32); cv2.line(k,(int(L/2-math.cos(ang)*L/2),int(L/2-math.sin(ang)*L/2)),(int(L/2+math.cos(ang)*L/2),int(L/2+math.sin(ang)*L/2)),1,1); return cv2.filter2D(im,-1,k/k.sum())

HOT={}
def hot(f,c=('#ffcf5a','#f0672a','#8e1e34'),n=15,cx=W/2,cy=H/2,spin=.6,ph=0):
    """heat behind a figure: painted rays that crawl round"""
    if 'g' not in HOT:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); HOT['yy'],HOT['xx']=yy,xx; r=np.random.default_rng(5); b=cv2.GaussianBlur(cv2.resize(r.normal(0,1,(68,120)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),6); HOT['g']=b/b.std()
    xx,yy=HOT['xx'],HOT['yy']; d=np.hypot(xx-cx,yy-cy)/1050.+HOT['g']*.018; a=np.arctan2(yy-cy,xx-cx)+math.radians(f*spin)+ph; w=np.clip(np.sin(a*n+np.sin(a*3)*1.3)*6+.5,0,1); c0,c1,c2=[np.array(col3(q),np.float32) for q in c]; t=np.clip(d*1.25,0,1)[...,None]; b=np.where(t<.45,c0*(1-t/.45)+c1*(t/.45),c1*(1-(t-.45)/.55)+c2*((t-.45)/.55)); b=b*(1-.17*w[...,None]*np.clip(t*2.2,0,1))*(1+.03*HOT['g'][...,None]); return np.clip(b,0,255).astype(np.uint8)
def sil(cel,c,edge=None):
    o=cel.copy(); a=cel[...,3:4].astype(np.uint16); o[...,:3]=(np.array(col3(c),np.uint16)*a//255); 
    if edge: k=cv2.dilate(cel[...,3],np.ones((3,3),np.uint8),iterations=edge[1]); e=np.zeros_like(cel); e[...,3]=k; e[...,:3]=np.array(col3(edge[0]),np.uint16)*k[...,None].astype(np.uint16)//255; o=np.dstack([over(e,o),k])
    return o

def place(p,x=0,z=0,yaw=0,dy=0,base=None):
    """turn a whole pose round and put it somewhere"""
    q=dict(D if base is None else base); q.update(p); R=rot(yaw); T=V(x,dy,z); o=dict(q)
    for k in('root','Rh','Lh','Ra','La'):
        if k in q: o[k]=tuple(R@V(q[k])+T)
    for k in('Rf','Rp','Lf','Lp','tailh'):
        if q.get(k) is not None: o[k]=tuple(R@V(q[k]))
    for k in('pel','che','hea','Rft','Lft','rot'):
        if k in q: a=q[k]; o[k]=(a[0]+yaw,a[1],a[2])
    return o
