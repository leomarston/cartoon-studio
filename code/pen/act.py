"""act.py: how they move. Poses are what they were (body.py, small.py); this decides when which part of a pose arrives.
* the eyes go first, then the body, the head after it, the forearm after the upper arm, the hand last, the ear when everybody else is there already
* arms turn in their joints, so a hand goes round a corner and not through the chest
* nothing stops dead: back a bit before it goes, over it, and back
* somebody who stands still breathes
* fast: every picture is a new drawing. slow: every second one"""
from body import *
from small import small,MP,S0
def mix(a,b,u):
    if a is b: return a
    if isinstance(a,dict): return {k:(mix(a[k],b[k],u) if k in a and k in b else a.get(k,b.get(k))) for k in {**a,**b}}
    if isinstance(a,(int,float)) and not isinstance(a,bool) and isinstance(b,(int,float)): return a+(b-a)*u
    if isinstance(a,(tuple,list)) and isinstance(b,(tuple,list)) and len(a)==len(b): return type(a)(mix(x,y,u) for x,y in zip(a,b))
    return b if u>=.5 else a
def curve(K):
    X=np.array([k[0] for k in K],float);Y=np.array([k[1] for k in K],float);h=np.diff(X);s=np.diff(Y)/h;m=np.r_[0,[(0 if s[i]*s[i+1]<=0 else 2*s[i]*s[i+1]/(s[i]+s[i+1])) for i in range(len(s)-1)],0]
    def f(t):
        t=min(1.,max(0.,t));i=min(len(h)-1,int(np.searchsorted(X,t,side='right'))-1);u=(t-X[i])/h[i];return float((2*u**3-3*u*u+1)*Y[i]+(u**3-2*u*u+u)*h[i]*m[i]+(3*u*u-2*u**3)*Y[i+1]+(u**3-u*u)*h[i]*m[i+1])
    return f
EASE=dict(soft=curve([(0,0),(1,1)]),pop=curve([(0,0),(.26,-.15),(.58,1.12),(.80,.96),(1,1)]),snap=curve([(0,0),(.12,-.05),(.45,1.10),(.72,.97),(1,1)]),big=curve([(0,0),(.40,-.30),(.68,1.16),(.86,.95),(1,1)]),out=lambda t:1-(1-min(1,max(0,t)))**3,fall=lambda t:min(1,max(0,t))**2,lin=lambda t:min(1,max(0,t)))
class Track:
    """keys: (frame, pose, how long it takes, how)"""
    def __init__(s,K): s.K=[(k+(10,'soft')[len(k)-2:]) if len(k)<4 else k for k in K]
    def at(s,t):
        g=lambda p:p(t) if callable(p) else p
        P=g(s.K[0][1])
        for f,p,d,e in s.K[1:]:
            if t<=f: break
            u=EASE[e]((t-f)/d);P=g(p) if u==1. else mix(P,g(p),u)
        return P
# ------------------------------------------------------------------ the big one
def pol(A,ref=None):
    (sx,sy),(ex,ey),(wx,wy)=[a[:2] for a in A[:3]];a1=math.degrees(math.atan2(ey-sy,ex-sx));a2=math.degrees(math.atan2(wy-ey,wx-ex));h=A[4]-a2
    r=dict(s=(sx,sy),l1=math.hypot(ex-sx,ey-sy),a1=a1,l2=math.hypot(wx-ex,wy-ey),a2=a2,h=h,k=A[3])
    if ref:
        for k in('a1','a2','h'): r[k]=ref[k]+(r[k]-ref[k]+180)%360-180
    return r
def car(r): sx,sy=r['s'];a,b=math.radians(r['a1']),math.radians(r['a2']);ex,ey=sx+r['l1']*cos(a),sy+r['l1']*sin(a);return ((sx,sy),(ex,ey),(ex+r['l2']*cos(b),ey+r['l2']*sin(b)),r['k'],r['a2']+r['h'])
def ears(q):
    a,b=EL[q['ear']]
    if q.get('ear2'): a2,b2=EL[q['ear2']];a,b=lp(a,a2,q['eu']),lp(b,b2,q['eu'])
    return a,b
def norm(p,ref=None):
    """a pose from the sheet, ready to be mixed with any other"""
    q={**P0,**p};h={**F0,'px':0.,'pr':6.6,'pop':1.,'jaw':0.,'cap':True,**q['h']};h['lid']=tuple(max(-1.3,x) for x in h['lid']);h['earP']=ears(h);h['ear2']=None;h['ear']='arch';bd=B_[q['b']] if isinstance(q['b'],str) else q['b']
    if q['b2']: bd=lp(bd,B_[q['b2']],q['u'])
    return dict(b=bd,b2=None,u=1.,neck=tuple(q['neck']),rot=q['rot'],sq=tuple(q['sq']),h=h,la=pol(q['la'],ref and ref['la']),ra=pol(q['ra'],ref and ref['ra']),lf=tuple(q['lf'][:4]),rf=tuple(q['rf'][:4]),shift=tuple(q['shift']))
class Fluff:
    def __init__(s,K,x=None,y=None,alive=1.,seed=7,late=1.,wind=0.):
        s.K=[];r=None
        for k in K:
            if callable(k[1]): p=(lambda f,q:lambda t:norm(f(t),q))(k[1],r);r=r or norm(k[1](k[0]))
            else: p=norm(k[1],r);r=p
            s.K.append((k[0],p)+tuple(k[2:]))
        s.T=Track(s.K);s.x=x or (lambda t:0.);s.y=y or (lambda t:0.);s.al=alive;s.seed=seed;s.late=late;s.wind=wind;s.S={}
    def raw(s,t):
        L=s.late;B=s.T.at(t);E=s.T.at(t+2*L);H=s.T.at(t-1.5*L);A1=s.T.at(t-1*L);A2=s.T.at(t-2.6*L);A3=s.T.at(t-4.2*L);p=dict(B);h=dict(H['h']);[h.__setitem__(k,E['h'][k]) for k in('px','py','pr')];[h.__setitem__(k,B['h'][k]) for k in('brow','lid','pop')];p['rot']=H['rot'];p['sq']=H['sq']
        for k in('la','ra'): p[k]=dict(s=B[k]['s'],l1=B[k]['l1'],a1=A1[k]['a1'],l2=A2[k]['l2'],a2=A2[k]['a2'],h=A3[k]['h'],k=A2[k]['k'])
        a=s.al
        if a:
            b=sin(2*pi*t/46.);p['neck']=(p['neck'][0]+a*1.2*sin(2*pi*t/71.),p['neck'][1]-a*3.2*b);p['rot']+=a*.9*sin(2*pi*(t-6)/46.);cx=np.mean([q[0] for q in p['b']]);p['b']=[(cx+(q[0]-cx)*(1+.010*a*b),q[1]-a*2.4*b*(1 if q[1]<-250 else 0))+tuple(q[2:]) for q in p['b']]
            for k,f in(('la',0.),('ra',1.)): p[k]['a1']+=a*1.1*sin(2*pi*t/46.+f);p[k]['a2']+=a*1.8*sin(2*pi*(t-4)/46.+f);p[k]['h']+=a*2.*sin(2*pi*(t-8)/46.+f);p[k]['s']=(p[k]['s'][0],p[k]['s'][1]-a*2.6*b)
        p['h']=h;p['at']=(s.x(t),s.y(t));p['seed']=s.seed;return p
    def run(s,f0,f1):
        """the ears are simulated, so they need everything that happened before"""
        pre=8;w=w2=v=v2=0.;last=None;wr=None
        for t in range(f0-pre,f1):
            p=s.raw(t);ox,oy=p['shift'][0]+p['at'][0],p['shift'][1]+p['at'][1];hx,hy=p['neck'][0]+ox,p['neck'][1]+oy;th=math.radians(p['rot']);tip=(hx-90*sin(-th)-120*cos(th),hy-300*cos(th)-90*sin(th))
            vx,vy=(tip[0]-last[0],tip[1]-last[1]) if last else (0.,0.);vr=math.degrees(th-(last[2] if last else th));last=(tip[0],tip[1],th);wd=s.wind(t) if callable(s.wind) else s.wind
            tg=max(-1.1,min(1.1,-.017*vx+.013*vy-.03*vr-wd));tg2=max(-.8,min(.8,-.012*vx-.02*vr-wd*.7))
            v+=.30*(tg-w)-.30*v;w+=v;v2+=.42*(tg2-w2)-.42*v2;w2+=v2;p['h']['sw']=w;p['h']['sw2']=w2
            c={k:car(p[k]) for k in('la','ra')};W_={k:(c[k][2][0]+ox,c[k][2][1]+oy) for k in c};p['va']={k:((W_[k][0]-wr[k][0],W_[k][1]-wr[k][1]) if wr else (0,0)) for k in W_};wr=W_;p.update(c)
            if t>=f0: s.S[t]=p
        return s
    def pose(s,t): return s.S[t]
    def draw(s,c,t,sc=1.,**k): p={**s.S[t],**k};c.save();c.translate(*map(float,p['at']));c.scale(sc,sc);full(c,p);c.restore()
# ------------------------------------------------------------------ the small one
class Mote:
    def __init__(s,K,x=None,y=None,alive=1.,seed=5,wind=0.):
        P=[]
        fz=lambda q:{a:(float(b) if isinstance(b,int) and a not in('thumb','behind') else b) for a,b in {**S0,**q}.items()}
        for k in K: P.append((k[0],(lambda f:lambda t:fz(f(t)))(k[1]) if callable(k[1]) else fz(k[1]))+tuple(k[2:]))
        s.T=Track(P);s.x=x or (lambda t:0.);s.y=y or (lambda t:0.);s.al=alive;s.seed=seed;s.wind=wind;s.S={}
    def run(s,f0,f1):
        w=v=0.;last=None
        for t in range(f0-8,f1):
            B=s.T.at(t);E=s.T.at(t+2);A=s.T.at(t-2);p=dict(B);p['btn']=E['btn'];p['la']=A['la'];p['ra']=A['ra'];b=sin(2*pi*t/34.)*s.al;p['h']*=1+.018*b;p['wm']*=1-.012*b;x,y=s.x(t),s.y(t);tx,ty=x+p['bend'],y-p['up']-200*p['h'];vx,vy=(tx-last[0],ty-last[1]) if last else (0,0);last=(tx,ty);wd=s.wind(t) if callable(s.wind) else s.wind
            tg=max(-1.2,min(1.2,-.02*vx+.02*vy-wd));v+=.34*(tg-w)-.32*v;w+=v;p['sw']=w;p['vb']=(vx,vy);p['at']=(x,y);p['seed']=s.seed
            if t>=f0: s.S[t]=p
        return s
    def pose(s,t): return s.S[t]
    def draw(s,c,t,sc=1.,**k): p={**s.S[t],**k};c.save();c.translate(*map(float,p['at']));c.scale(sc,sc);small(c,p);c.restore()
# ------------------------------------------------------------------ running
def loop(K):
    """a closed path through (phase, x, y, angle)"""
    n=len(K);X=[k[0] for k in K]
    def f(p):
        p%=1.;i=max(j for j in range(n) if X[j]<=p) if p>=X[0] else n-1;a,b,c_,d=K[i-1],K[i],K[(i+1)%n],K[(i+2)%n];x0=X[i];x1=X[(i+1)%n];x1+=1 if x1<=x0 else 0;u=((p-x0)%1.)/(x1-x0);o=[]
        for k in range(1,len(K[0])): P0_,P1,P2,P3=a[k],b[k],c_[k],d[k];o.append(P1+.5*u*(P2-P0_+u*(2*P0_-5*P1+4*P2-P3+u*(3*(P1-P2)+P3-P0_))))
        return o
    return f
FR=loop([(0.,160,-78,-34),(.10,110,-48,-2),(.24,-10,-48,0),(.36,-130,-60,32),(.48,-226,-140,84),(.62,-176,-226,112),(.76,0,-206,60),(.90,140,-140,-16)])
def knee(H,F,l,sg=1):
    dx,dy=F[0]-H[0],F[1]-H[1];d=math.hypot(dx,dy)+1e-6;h=math.sqrt(max(0.,l*l-(d/2)**2))*sg;return (H[0]+dx/2+dy/d*-h*-1,H[1]+dy/2-dx/d*h)
def turnP(P,o,a,dx=0.,dy=0.): a=math.radians(a);return [(o[0]+(p[0]-o[0])*cos(a)-(p[1]-o[1])*sin(a)+dx,o[1]+(p[0]-o[0])*sin(a)+(p[1]-o[1])*cos(a)+dy)+tuple(p[2:]) for p in P]
def frun(ph,lean=22.,amp=1.,reach=1.,h=None,hy=0.):
    """the big one runs. ph: how many steps (pairs) he has done"""
    y=30*cos(4*pi*(ph-.20))*amp-10;sq=sin(4*pi*(ph-.12))*.05*amp;o=(0,-150);bd=[(p[0]*(1+sq),p[1]*(1-sq)+(-150)*sq)+tuple(p[2:]) for p in B_['reach']];bd=turnP(bd,o,lean);nk=turnP([(10,-478)],o,lean)[0];s1,s2=turnP([(-6,-440),(30,-440)],o,lean)
    def leg(hx,p): x,yy,a=FR(p);x*=amp;yy=-48+(yy+48)*amp;H_=(hx,-150);F=(x,yy);return (H_,knee((hx,-150+y),F,104.),F,a)
    g=sin(2*pi*ph);g2=cos(4*pi*(ph-.30));wa=(s1[0]+230*reach+46*g,s1[1]+30-26*g2);wb=(s2[0]+250*reach-46*g,s2[1]-36-26*g2);ea=((s1[0]+wa[0])/2-10,(s1[1]+wa[1])/2+54+10*g2);eb=((s2[0]+wb[0])/2-10,(s2[1]+wb[1])/2+58-10*g2)
    return dict(b=bd,neck=(nk[0]+16,nk[1]+8+hy),rot=6+5*sin(4*pi*(ph-.34))*amp,h={**dict(lid=(-.25,-.3),px=20.,py=6.,mouth='grit',brow=(12.,12.),ear='up'),**(h or {})},la=(s1,ea,wa,'grab',-10.+14*g),ra=(s2,eb,wb,'grab',-24.-14*g),lf=leg(20,ph+.5),rf=leg(-14,ph),shift=(0.,y))
MR=loop([(0.,58,58,-24),(.14,40,62,0),(.30,-8,62,0),(.44,-52,56,30),(.58,-74,26,70),(.74,-22,6,50),(.88,44,24,-10)])
def mrun(ph,**k):
    """the small one runs, the thing over his head"""
    y=9*cos(4*pi*(ph-.2));a,b=MR(ph),MR(ph+.5);L=lambda hx,q:((hx,-14),((hx+q[0])/2+16,(q[1]+y-14)/2+4),(q[0],q[1]));lg=5*cos(4*pi*(ph-.42))
    p=dict(h=1.-.05*cos(4*pi*(ph-.2)),wb=.92,wm=1.02,wt=1.04,bend=26.,sp=1.3,up=14.-y,btn=(34.,-2.,6.),rim=-11.,l=1.1,r=1.1,legs=(L(-22,a),L(26,b)),ft=(a[2],b[2]),la=((-60,-120),(-118,-190),(-70,-262-lg),-60.),ra=((66,-130),(136,-196),(112,-268-lg),-90.),bis=(26.,-318.-lg*1.6,.06*sin(4*pi*(ph-.42)),'whole'));p.update(k);return p
