"""aquarell.py: watercolour, the way it behaves. Pigment lies in the valleys of the paper, pools at the edge of a wash, changes its hue on the way, and runs where it's still wet.
A place is painted once, bigger than the picture, and then the camera moves over it. Figures are never painted: they're ink and flat colour (tusche.py)"""
import numpy as np,cv2,math,random
def hexf(h): return np.array([int(h[i:i+2],16)/255. for i in(1,3,5)],np.float32)
_nc={}
def rausch(h,w,s,seed):
    """soft noise, about -1..1, blobs s pixels wide"""
    k=(h,w,s,seed)
    if k not in _nc:
        R=np.random.RandomState(seed);a=R.randn(max(3,int(h/s)+3),max(3,int(w/s)+3)).astype(np.float32);b=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC);_nc[k]=b/(b.std()+1e-6)
        if len(_nc)>60: _nc.pop(next(iter(_nc)))
    return _nc[k]
def fbm(h,w,s,seed,o=4,g=.55): return sum(rausch(h,w,max(1.5,s/2.**i),seed*7+i)*g**i for i in range(o))/sum(g**i for i in range(o))
class Blatt:
    def __init__(b,w,h,seed=1,ton='#FBFAF3'):
        b.w,b.h=w,h;R=np.random.RandomState(seed);n=R.randn(h,w).astype(np.float32);g=cv2.GaussianBlur(n,(0,0),1.5);g/=g.std();g2=cv2.GaussianBlur(R.randn(h,w).astype(np.float32),(0,0),3.4);g2/=g2.std();b.korn=np.clip((.62*g+.5*g2),-2.4,2.4);k=b.korn;b.relief=np.clip((k-np.roll(np.roll(k,2,0),2,1))*.5,-1.6,1.6);b.im=np.ones((h,w,3),np.float32)*hexf(ton);b.seed=seed;b.n=0;b.tusche=np.zeros((h,w),np.float32);b.tf=np.zeros((h,w,3),np.float32)
    def maske(b,P,zitter=2.6,weich=0.,loch=()):
        """P: a list of outlines (points). zitter: how unsteady the hand is"""
        m=np.zeros((b.h,b.w),np.uint8);[cv2.fillPoly(m,[np.round(np.asarray(p,np.float32)*16).astype(np.int32)],255,cv2.LINE_AA,4) for p in P];[cv2.fillPoly(m,[np.round(np.asarray(p,np.float32)*16).astype(np.int32)],0,cv2.LINE_AA,4) for p in loch]
        if zitter: b.n+=1;s=b.n*13+b.seed;dx=(fbm(b.h,b.w,46,s,3)*zitter+rausch(b.h,b.w,7,s+1)*zitter*.22).astype(np.float32);dy=(fbm(b.h,b.w,46,s+2,3)*zitter+rausch(b.h,b.w,7,s+3)*zitter*.22).astype(np.float32);X,Y=np.meshgrid(np.arange(b.w,dtype=np.float32),np.arange(b.h,dtype=np.float32));m=cv2.remap(m,X+dx,Y+dy,cv2.INTER_LINEAR)
        m=m.astype(np.float32)/255.
        if weich: m=cv2.GaussianBlur(m,(0,0),weich)
        return m
    def lasur(b,P,farben,st=1.,fleck=.32,gr=.16,rand=.30,rb=3.2,wolke=150.,zitter=2.6,weich=0.,verlauf=None,loch=(),blueten=0,nass=0.,M=None):
        """a wash. farben: one to three pigments that run into each other. fleck: how blotchy, gr: how much lies in the paper, rand: the dark edge, verlauf: (x0,y0,x1,y1,a,b) more here, less there, blueten: where a drop fell in"""
        m=M if M is not None else b.maske(P,zitter,weich,loch);ys,xs=np.where(m>.004)
        if len(ys)==0: return m
        y0,y1,x0,x1=max(0,ys.min()-2),min(b.h,ys.max()+3),max(0,xs.min()-2),min(b.w,xs.max()+3);S=(slice(y0,y1),slice(x0,x1));b.n+=1;s=b.n*31+b.seed*3;mm=m[S];H,W=b.h,b.w
        D=1.+fleck*fbm(H,W,wolke,s,4)[S]+fleck*.35*rausch(H,W,wolke*.16,s+5)[S]
        if verlauf: vx0,vy0,vx1,vy1,a,c=verlauf;Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);d2=(vx1-vx0)**2+(vy1-vy0)**2;t=np.clip(((X-vx0)*(vx1-vx0)+(Y-vy0)*(vy1-vy0))/d2,0,1);D*=a+(c-a)*t
        if rand and not weich:
            d=cv2.distanceTransform((mm>.5).astype(np.uint8),cv2.DIST_L2,3);e=np.exp(-d/rb)*(.55+.45*np.clip(rausch(H,W,38,s+9)[S]+.4,0,1.6));D+=rand*e
        for i in range(blueten):
            R=random.Random(s*17+i);j=R.randrange(len(ys));cx,cy=xs[j],ys[j];r=R.uniform(.25,.55)*wolke;Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.sqrt((X-cx)**2+((Y-cy)*1.15)**2)+rausch(H,W,17,s+20+i)[S]*r*.10+rausch(H,W,50,s+40+i)[S]*r*.12;D+=-.30*np.clip(1-d/r,0,1)**.6+.26*np.exp(-((d-r)/(3.+r*.025))**2)
        D+=gr*b.korn[S]*-1.;D=np.clip(D,.04,2.6)*st*mm
        F=[hexf(f) for f in farben];C=np.ones(mm.shape+(3,),np.float32)*F[0]
        for i,f in enumerate(F[1:]): u=1/(1+np.exp(-(fbm(H,W,wolke*(1.3-.4*i),s+60+i*9,3)[S]*2.6+(0. if i==0 else -.9))));C=C*(1-u[...,None])+f*u[...,None]
        T=np.exp(np.log(np.clip(C,.02,1))*D[...,None]);b.im[S]*=T;return m
    def frei(b,P,zitter=0.,loch=(),k=1.):
        """what's in front keeps its paper white: nothing from behind runs into it"""
        m=b.maske(P,zitter,0,loch)*k;b.im=b.im*(1-m[...,None])+hexf('#FBFAF3')*m[...,None];return m
    def heben(b,P,k=.5,weich=6.,zitter=3.,M=None):
        """lift it off again with a dry brush"""
        m=M if M is not None else b.maske(P,zitter,weich);m=np.clip(m*(.8+.35*fbm(b.h,b.w,40,b.n+77,3)),0,1)*k;b.im=b.im*(1-m[...,None])+hexf('#FBFAF3')*m[...,None]
    def feder(b,L,w=2.5,cl='#3A3A2E',a=.86,seed=None,luecken=0.,druck=.35):
        """a thin pen with a tinted ink. L: lines of points (already smooth). it presses more here and less there, and sometimes there's no ink"""
        q=4;R=random.Random(seed if seed is not None else b.n*3+1);lay=np.zeros((b.h,b.w),np.float32)
        for P in L:
            P=np.asarray(P,np.float32)
            if len(P)<2: continue
            d=np.hypot(*np.diff(P,axis=0).T);s=np.concatenate([[0],np.cumsum(d)]);n=max(2,int(s[-1]/3.5));LU=[(g,g+R.uniform(5,15)) for g in (R.uniform(20,max(21,s[-1]-20)) for _ in range(int(s[-1]*luecken/26.+R.random()*.8)))] if luecken else [];u=np.linspace(0,s[-1],n);P=np.stack([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])],1);ph=R.uniform(0,9);x0,y0=np.floor(P.min(0)-w-3).astype(int);x1,y1=np.ceil(P.max(0)+w+3).astype(int);x0,y0=max(0,x0),max(0,y0);x1,y1=min(b.w,x1),min(b.h,y1)
            if x1<=x0 or y1<=y0: continue
            t=np.zeros(((y1-y0)*q//2,(x1-x0)*q//2),np.uint8);k=q/2.
            for i in range(n-1):
                v=i/(n-1.);e=min(1.,min(v,1-v)*n*3.5/14.+.35);ww=w*(1+druck*(.6*math.sin(u[i]*.021+ph)+.4*math.sin(u[i]*.063+ph*2)))*e
                if any(g0<u[i]<g1 for g0,g1 in LU): continue
                cv2.line(t,tuple(int(z*16) for z in((P[i][0]-x0)*k,(P[i][1]-y0)*k)),tuple(int(z*16) for z in((P[i+1][0]-x0)*k,(P[i+1][1]-y0)*k)),255,max(1,int(round(ww*k))),cv2.LINE_AA,4)
            t=cv2.resize(t,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)/255.;lay[y0:y1,x0:x1]=np.maximum(lay[y0:y1,x0:x1],t)
        lay*=a*np.clip(1-.16*b.korn,.5,1.);c=hexf(cl);b.im=b.im*(1-lay[...,None])+c*b.im**.25*lay[...,None]
    def fertig(b,relief=.030):
        """and the paper shows through everything"""
        x=np.clip(b.im*(1+relief*b.relief[...,None]),0,1);return (x*255+.5).astype(np.uint8)
# ------------------------------------------------------------------ lines
def bogen(P,n=10,zu=False):
    """a smooth line through points. (x,y,0) is a corner"""
    Q=[p[:2] for p in P];E=[len(p)>2 for p in P];N=len(P);o=[]
    rng=range(N) if zu else range(N-1)
    for i in rng:
        a,b=np.array(Q[i],float),np.array(Q[(i+1)%N],float);p=np.array(Q[(i-1)%N],float) if (zu or i>0) else a;q=np.array(Q[(i+2)%N],float) if (zu or i<N-2) else b;l=np.hypot(*(b-a))
        def tg(u,v,w_): d=(w_-u);m=np.hypot(*d)+1e-6;return d/m*l*.36
        t1=np.zeros(2) if E[i] else tg(p,a,b);t2=np.zeros(2) if E[(i+1)%N] else tg(a,b,q)
        if E[i]: t1=(b-t2-a)*.33
        if E[(i+1)%N]: t2=(b-(a+t1))*.33
        k=max(n,int(l/9))
        for j in range(k): t=j/k;o.append(a*(1-t)**3+3*(a+t1)*t*(1-t)**2+3*(b-t2)*t*t*(1-t)+b*t**3)
    if not zu: o.append(np.array(Q[-1],float))
    return np.array(o)
def zacken(P,seed=1,s=(13,26),h=(7,15),rund=.45,zu=True,lappen=.0):
    """leaves along a line: no two alike, some round, some with a point. returns the outline"""
    R=random.Random(seed);P=np.asarray(P,float);Q=np.vstack([P,P[:1]]) if zu else P;d=np.hypot(*np.diff(Q,axis=0).T);S=np.concatenate([[0],np.cumsum(d)]);L=S[-1];f=lambda u:np.array([np.interp(u%L if zu else u,S,Q[:,0]),np.interp(u%L if zu else u,S,Q[:,1])]);ar=sum(Q[i][0]*Q[i+1][1]-Q[i+1][0]*Q[i][1] for i in range(len(Q)-1));sg=1 if ar>0 else -1;u=0;o=[]
    while u<L-1:
        w=R.uniform(*s)*(.62+.76*(.5+.5*math.sin(u*.031+seed*1.7)*math.cos(u*.0117+seed)));v=min(L,u+w);
        if L-v<s[0]*.6: v=L
        a,b=f(u),f(v-1e-3);t=b-a;l=np.hypot(*t)+1e-6;t/=l;n=np.array([t[1],-t[0]])*sg;hh=R.uniform(*h)*min(1.25,l/s[0]);sh=R.uniform(-.22,.30);tip=(a+b)/2+n*hh+t*l*sh
        if R.random()<rund: c1=a+n*hh*1.05-t*l*.10;c2=b+n*hh*1.05+t*l*.10;C=[(a,c1,c2,b)]
        else: C=[(a,a+n*hh*.72-t*l*.12,tip-t*l*.16-n*hh*.05,tip),(tip,tip+t*l*.10-n*hh*.30,b+n*hh*.45+t*l*.05,b)]
        for p0,p1,p2,p3 in C:
            for j in range(7): q=j/7.;o.append(p0*(1-q)**3+3*p1*q*(1-q)**2+3*p2*q*q*(1-q)+p3*q**3)
        u=v
    return np.array(o)
def laubstriche(cx,cy,R,s=1.,n=2):
    """what somebody scribbles into a tree so that one sees it's leaves"""
    a=R.choice((0,0,.5,-.4,1.2));o=[];x=0
    for i in range(n): w=R.uniform(13,22)*s;h=R.uniform(9,17)*s*R.choice((1,1,1,-.7));k=R.uniform(-.2,.35);o+=[(x+w*(1-math.cos(math.pi*t/8.))/2+k*w*math.sin(math.pi*t/8.),h*math.sin(math.pi*t/8.)) for t in range(9)];x+=w*R.uniform(.72,.95)
    c,d=math.cos(a),math.sin(a);return np.array([(cx+u*c-v*d,cy+u*d+v*c) for u,v in o])
