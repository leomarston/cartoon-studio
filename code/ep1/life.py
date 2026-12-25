"""How they move. Learned frame by frame from Teen Titans Go! and The Amazing World of Gumball (animators' own reels), 25 December:
  - a pose, one or two drawings, the next pose. Never a glide
  - a little too far, back in two or three drawings, and then: nothing. Really nothing
  - whoever isn't acting doesn't move at all
  - the camera stands, or it whips. It never creeps
Everything here works on what the shots already say, so no shot has to know about it."""
import math,sys
import fluff2 as _f
from toon import ez as _ez0
ON=[True]
# ---------------------------------------------------------------- easing: the same keys, the same frames, but the way between them is short
def steep(k,u,L=None):
    u=min(1.,max(0.,u))
    if L is not None and L<=5: return _ez0(k,u)
    if k=='io':
        p=2.4 if L is None else 3.1 if L<=26 else 2.
        a=u**p;return a/(a+(1-u)**p)
    if k=='out': return 1-(1-u)**(2.8 if L is None else 3.4 if L<=26 else 2.4)
    if k=='in': return u**(2.4 if L is None or L>26 else 2.7)
    return _ez0(k,u)
def mixv(a,b,u): return tuple(mixv(x,y,u) for x,y in zip(a,b)) if isinstance(a,(tuple,list)) else a+(b-a)*u if isinstance(a,(int,float)) and not isinstance(a,bool) and isinstance(b,(int,float)) else a if u<.5 else b
def camlike(v): return isinstance(v,tuple) and len(v)==3 and all(isinstance(q,(int,float)) for q in v) and abs(v[0])+abs(v[1])>150 and .3<v[2]<6.5
def creeps(a,b,n): return max(abs(a[0]-b[0]),abs(a[1]-b[1]))*b[2]/max(1.,n)<1.7 and abs(math.log(a[2]/b[2]))/max(1.,n)<.0021
def still(ks):
    """a camera that only creeps stands still. What comes after starts from there"""
    if len(ks)<2 or not camlike(ks[0][1]): return ks
    O=[ks[0]]
    for q in ks[1:]:
        p=O[-1];O.append((q[0],p[1],*q[2:]) if camlike(q[1]) and creeps(p[1],q[1],q[0]-p[0]) else q)
    return O
def KF(t,ks):
    if ON[0]: ks=still(ks)
    if t<=ks[0][0]: return ks[0][1]
    for a,b in zip(ks,ks[1:]):
        if t<=b[0]:
            L=b[0]-a[0];k=b[2] if len(b)>2 else 'io';u=(t-a[0])/(L+1e-9);return mixv(a[1],b[1],steep(k,u,L) if ON[0] else _ez0(k,u))
    return ks[-1][1]
def cutsw(g):
    def w(t,L):
        if ON[0]:
            M=[]
            for i,q in enumerate(L):
                e=L[i+1][0] if i+1<len(L) else q[0]+75
                if len(q)==3 and creeps(q[1],q[2],e-q[0]): m=tuple((a+b)/2 for a,b in zip(q[1],q[2]));q=(q[0],m,m)
                M.append(q)
            L=M
        return g(t,L)
    w._life=1;return w
# ---------------------------------------------------------------- what swings after, and when it is over
#          name: (how hard it is pulled, what is left of the swing, what counts as nothing)
EAR=(.75,.34,.05);BOD=(.90,.20,.016);HND=(.95,.13,3.2);RIG=(.86,.24,.03)
RU_={'fluff':dict(earN=EAR,earF=EAR,lean=BOD,bend=BOD,sx=(.90,.20,.016),sy=(.90,.20,.016),hN=HND,hF=HND,look=(1.,0.,.07),thread=(1.,0.,.5),brow=(1.,0.,.03),browa=(1.,0.,.05),rot=(1.,0.,.02),fN=(1.,0.,3.),fF=(1.,0.,3.),nod=(1.,0.,.05),puff=(1.,0.,.05),sway=(1.,0.,.6),eye=(1.,0.,.03),lid=(1.,0.,.04),up=(1.,0.,2.),m=(1.,0.,.06)),
     'mote':dict(tuft=(.72,.38,.06),lean=BOD,bend=BOD,sx=BOD,sy=BOD,hN=(.95,.13,2.),hF=(.95,.13,2.),look=(1.,0.,.08),rot=(1.,0.,.02),tilt=(1.,0.,.03),eye=(1.,0.,.04),sway=(1.,0.,.6),up=(1.,0.,1.6),puff=(1.,0.,.05),slant=(1.,0.,.05)),
     'vac':dict(hr=RIG,pole=(.7,.42,.03),bag=(.72,.38,.03),bagsway=(.7,.42,.04),lean=BOD,sx=BOD,sy=BOD,jaw=(.95,.12,.02),hx=(1.,0.,3.),hy=(1.,0.,3.),look=(1.,0.,.06),lid=(1.,0.,.04),lida=(1.,0.,.05),low=(1.,0.,.04),pup=(1.,0.,.05))}
HOLDS={'rest','open','flat'}
SCREEN=[1.]
_M={};_K=[None,None,{}]
def _key(kind):
    c=_f.CLK
    if _K[0]!=c[0] or _K[1]!=c[1]: _K[0],_K[1]=c[0],c[1];_K[2]={}
    n=_K[2].get(kind,0);_K[2][kind]=n+1;return (kind,n)
def _num(v): return isinstance(v,(int,float)) and not isinstance(v,bool)
# ---------------------------------------------------------------- reading ahead: what is he about to do?
LOG=[None];PLAN={};DEFS={}
WGT={'fluff':dict(hN=1/60.,hF=1/60.,earN=1/.5,earF=1/.5,lean=1/.15,bend=1/.15,sy=1/.12,sx=1/.12,look=1/.7),'mote':dict(hN=1/26.,hF=1/26.,tuft=1/.5,lean=1/.15,sy=1/.12,sx=1/.12,look=1/.7),'vac':dict(hx=1/90.,hy=1/90.,hr=1/.25,jaw=1/.45,look=1/.7,sy=1/.1,lean=1/.12)}
def _nums(v): return [float(q) for q in v if _num(q)] if isinstance(v,(tuple,list)) else [float(v)] if _num(v) else []
def _dist(kind,a,b):
    d=0.
    for n,w in WGT[kind].items():
        if n in a and n in b:
            A,B=_nums(a[n]),_nums(b[n]);m=2 if n in('hN','hF','earN','earF','tuft') else 9
            if len(A)==len(B): d+=w*math.sqrt(sum((p-q)**2 for p,q in zip(A[:m],B[:m])))
    return d
def prepare(m,name,n):
    """the whole shot once, behind a closed window: who is where, and how"""
    import toon,numpy as np,skia
    I=toon.Frame.__init__;A=toon.Frame.arr;Z=np.zeros((1080,1920,3),np.uint8);L=[];PLAN.clear();LASTB.clear();_M.clear()
    def shut(s,bg='#000000'): s.s=skia.Surface(16,16);s.c=s.s.getCanvas();s.c.clipRect(skia.Rect(0,0,.001,.001))
    toon.Frame.__init__=shut;toon.Frame.arr=lambda s:Z;LOG[0]=L
    try:
        for t in range(0,n,2): _f.CLK[:]=[name,t,0];getattr(m,name)(t)
    finally: toon.Frame.__init__=I;toon.Frame.arr=A;LOG[0]=None;_f._ST.clear();_f.CLK[:]=[None,0,0]
    by={}
    for t,key,x,y,flip,k,p in L: by.setdefault(key,[]).append((t,x,y,flip,k,p))
    for key,T in by.items():
        R=[[T[0]]]
        for q in T[1:]:
            o=R[-1][-1];new=q[0]-o[0]>2 or q[3]!=o[3] or (q[5] and o[5] and abs(math.log(max(.05,abs(q[5][0]))/max(.05,abs(o[5][0]))))>.03) or abs(q[1]-o[1])>420
            R.append([q]) if new else R[-1].append(q)
        for r in R: _plan(key,r)
def _add(key,t,**k): P=PLAN.setdefault((key,t),{});[P.__setitem__(n,P.get(n,0.)+v) for n,v in k.items()]
def _plan(key,r):
    kind=key[0];N=len(r)
    if N<4: return
    X=[q[1] for q in r];K=[q[4] for q in r];sc=[abs(K[i].get('_s',1.)) or 1. for i in range(N)]
    step=[0.]+[_dist(kind,K[i-1],K[i])+abs(X[i]-X[i-1])/70. for i in range(1,N)];busy=[]
    # a) the ground does not carry anybody: who gets from here to there hops
    if kind in('fluff','mote'):
        i=1;big=sc[0]*(1. if kind=='fluff' else .42)
        while i<N:
            if abs(X[i]-X[i-1])>9*big:
                a=i-1
                while i<N and abs(X[i]-X[i-1])>2.5*big and (X[i]-X[i-1])*(X[a+1]-X[a])>0: i+=1
                b=i-1;D=X[b]-X[a];U=[abs(_g(K[j],'up')) for j in range(a,b+1)];F=[_nums(K[j].get('fN',(0,0)))[:2]+_nums(K[j].get('fF',(0,0)))[:2] for j in range(a,b+1)]
                walks=any(max(abs(p-q) for p,q in zip(F[j],F[0]))>7 for j in range(1,len(F))) if len({len(f) for f in F})==1 else True
                if 34*big<abs(D)<900*big and b-a<=13 and max(U)<9*big and not walks:
                    held=any(isinstance(K[j].get(h),(tuple,list)) and len(K[j][h])>2 and K[j][h][2] not in HOLDS for j in range(a,b+1) for h in('hN','hF'))
                    n=max(1,int(round(abs(D)/(230.*big))));H=(min(80.,24+.22*abs(D)/n/big))*(.45 if held else 1.);fl=1 if r[a][3]>=0 else -1;dr=(1 if D>0 else -1)*fl
                    for j in range(a,b+1):
                        u=(X[j]-X[a])/D*n;f=u-int(min(u,n-1e-6)) if u<n else 1.;arc=4*f*(1-f)
                        if 0<u<n: _add(key,r[j][0],up=H*arc,sy=.13*arc-.10*(1-arc),sx=-.10*arc+.08*(1-arc),lean=.10*dr*arc,ear=-.40*dr*arc)
                    a>=1 and _add(key,r[a][0],sy=-.17,sx=.12,lean=-.08*dr,ear=.18*dr);a>=2 and _add(key,r[a-1][0],sy=-.09,sx=.06,lean=-.05*dr)
                    b+1<N and _add(key,r[b+1][0],sy=-.19,sx=.14,lean=.05*dr,ear=.45*dr);_add(key,r[b][0],sy=-.10,sx=.08);busy+=list(range(a-1,b+3))
            i+=1
    # b) a breath against it before it goes off, and shut eyes on the way
    for i in range(1,N-1):
        go=_dist(kind,K[i],K[min(N-1,i+3)]);before=sum(step[max(1,i-2):i+1])
        if go>(2.2 if kind!='vac' else 1.7) and before<.35 and i not in busy and step[i+1]>.25:
            g=min(1.,(go-1.2)/4.)
            if kind=='vac': _add(key,r[i][0],hr=-.09*g*(1 if _g(K[min(N-1,i+3)],'hr')>=_g(K[i],'hr') else -1),sy=-.05*g,sx=.04*g,pole=.10*g)
            else: _add(key,r[i][0],sy=-.13*g,sx=.10*g,ear=.16*g);i>=1 and _add(key,r[i-1][0],sy=-.06*g,sx=.05*g)
            busy+=[i-1,i]
    for i in range(1,N):
        if 'look' in K[i] and 'look' in K[i-1] and kind!='vac':
            a_,b_=_nums(K[i-1]['look']),_nums(K[i]['look']);d=math.hypot(a_[0]-b_[0],a_[1]-b_[1])
            e=_nums(K[i].get('eye',(1.,1.)))
            if d>.42 and min(e)>.6 and not PLAN.get((key,r[max(0,i-1)][0]),{}).get('shut') and not PLAN.get((key,r[max(0,i-2)][0]),{}).get('shut') and r[i][0]-LASTB.get(key,-99)>=20: _add(key,r[i][0],shut=1.);LASTB[key]=r[i][0]       # and not every time: whoever blinks at every thought looks nervous
LASTB={}
def _g(k,n): v=_nums(k.get(n,0.));return v[0] if v else 0.
def act(kind,key,t,k):
    """what the shot says, plus what the plan knows"""
    P=PLAN.get((key,t if (key,t) in PLAN else t-1))
    if kind=='fluff':
        for n,f in(('lean',1.30),('bend',1.30)):
            if n in k: k[n]=max(-.55,min(.55,k[n]*f))
        for n in('sx','sy'):
            if n in k: k[n]=max(.62,min(1.42,1+(k[n]-1)*1.30))
    if not P: return k
    k=dict(k);D=_f.BASE if kind=='fluff' else DEF[kind]
    for n in('sx','sy','lean','hr','pole','up'):
        if n in P and n in D: k[n]=k.get(n,D[n])+P[n]
    for n in('sx','sy'):
        if n in k and _num(k[n]): k[n]=max(.58,min(1.45,k[n]))
    if 'ear' in P:
        for n,m in((('earN',1.),('earF',1.)) if kind=='fluff' else (('tuft',1.),)):
            v=k.get(n,D.get(n))
            if v: k[n]=(v[0]+P['ear']*m,v[1]+abs(P['ear'])*.5,*v[2:])
    if P.get('shut') and 'eye' in D: k['eye']=(.06,.06)
    return k
def alive(kind,x,y,flip,k,c=None):
    """(x,y,parameters) as they are drawn. State goes from drawing to drawing inside one shot"""
    ck=_f.CLK
    key=_key(kind)
    if not ON[0] or ck[0] is None: return x,y,k,0.
    if LOG[0] is not None:
        p=None
        if c is not None: m=c.getTotalMatrix();q=m.mapXY(float(x),float(y));p=(m.getScaleX(),q.x(),q.y())
        LOG[0].append((ck[1],key,x,y,flip,dict(k,_s=k.get('_s',1.)),p));return x,y,k,0.
    k=act(kind,key,ck[1],k)
    t=ck[1];o=_M.get(key);R=RU_[kind]
    if o and o['shot']==ck[0] and o['t']==t: return o['out']
    pos=None
    if c is not None:
        m=c.getTotalMatrix();p=m.mapXY(float(x),float(y));pos=(p.x(),p.y(),m.getScaleX())
    fresh=not(o and o['shot']==ck[0] and 1<=t-o['t']<=2 and o['flip']==flip and (pos is None or o['pos'] is None or abs(math.log(max(.05,abs(pos[2]))/max(.05,abs(o['pos'][2]))))<.03))
    if fresh:
        _M[key]=dict(shot=ck[0],t=t,flip=flip,pos=pos,xy=(x,y),s={n:k[n] for n in R if n in k},v={},out=(x,y,k,0.));return x,y,k,0.
    dt=(t-o['t'])/2.;S={};V={};out=dict(k)
    for n,(kk,dd,eps) in R.items():
        if n not in k: continue
        T=k[n];s0=o['s'].get(n);v0=o['v'].get(n)
        tup=isinstance(T,(tuple,list))
        if s0 is None or isinstance(s0,(tuple,list))!=tup or (tup and len(s0)!=len(T)): S[n]=T;continue
        if n in('hN','hF') and (len(T)<3 or T[2] not in HOLDS): kk,dd=1.,0.
        a=1-(1-kk)**dt if kk<1 else 1.;d=dd**dt if dd else 0.
        A=list(T) if tup else [T];B=list(s0) if tup else [s0];Vv=list(v0) if v0 is not None else [0.]*len(A);O=[]
        big=False
        for i,(q,b) in enumerate(zip(A,B)):
            if not(_num(q) and _num(b)): O.append(q);Vv[i]=0.;big|=q!=b;continue
            e=eps if not(n in('hN','hF','fN','fF') and i>=2) else .06
            vv=Vv[i]*d+a*(q-b);nb=b+vv
            if abs(q-b)>e or abs(vv)>e: big=True
            O.append(nb);Vv[i]=vv
        if not big: O=B;Vv=[0.]*len(A)                           # nothing worth a new drawing: the old one stays
        S[n]=tuple(O) if tup else O[0];V[n]=tuple(Vv);out[n]=S[n]
    X,Y=x,y
    if math.hypot(x-o['xy'][0],y-o['xy'][1])<1.8: X,Y=o['xy']
    sp=0.
    if pos and o['pos']: sp=(pos[0]-o['pos'][0],pos[1]-o['pos'][1])
    r=(X,Y,out,sp);_M[key]=dict(shot=ck[0],t=t,flip=flip,pos=pos,xy=(X,Y),s=S,v=V,out=r);return r
def smear(c,x,y,h,sp,s):
    """so fast that one sees a stripe: the one drawing between two places is as long as the way"""
    if not sp or not isinstance(sp,tuple): return False
    d=math.hypot(*sp)
    if not 120<d<900: return False
    k=min(.42,(d-120)/900.+.08);a=math.degrees(math.atan2(sp[1],sp[0]));c.translate(x,y-h);c.rotate(a);c.scale(1+k,1-.55*k);c.rotate(-a);c.translate(-x,-(y-h));return True
def wrap(kind,g):
    def w(c,x,y,*a,**k):
        if kind=='vac': pos=['s','w','flip','rotb','seed']
        else: pos=['s','w','flip','seed']
        q=dict(zip(pos,a));k={**k,**q};flip=k.get('flip',1);D=_f.BASE if kind=='fluff' else DEF[kind]
        P={n:k.get(n,D.get(n)) for n in RU_[kind] if n in k or n in D};P={n:v for n,v in P.items() if v is not None}
        if kind=='fluff': P={n:v for n,v in P.items() if n in k or n in('earN','earF','hN','hF','lean','sx','sy','look')}
        P['_s']=k.get('s',1.);X,Y,out,sp=alive(kind,x,y,flip,P,c);out.pop('_s',None);k={**k,**out};s=k.get('s',1.);c.save();smear(c,X,Y,(110 if kind=='fluff' else 36 if kind=='mote' else 150)*s,sp,s) if kind!='vac' else None
        r=g(c,X,Y,**k);c.restore();return r
    w._life=1;return w
DEF={}
def install(mods):
    import mote,vrumm2,toon
    DEF.update(mote=mote.MB,vac=vrumm2.VB);O={'fluff':_f.fluff,'mote':mote.mote,'vac':vrumm2.vac}
    for m in mods:
        if getattr(m,'__name__','') in('looks','looks_b','stage') or getattr(m,'__name__','').startswith('acts'): continue               # B's new angles already hold and snap by themselves
        for n,g in O.items():
            h=getattr(m,n,None)
            if h is g and not(m is _f and n=='fluff' and 0): setattr(m,n,_W.setdefault(n,wrap(n,g)))
        if getattr(m,'KF',None) is toon.KF: m.KF=KF
        if getattr(m,'ez',None) is toon.ez: m.ez=lambda k,u: steep(k,u) if ON[0] else _ez0(k,u)
        h=getattr(m,'cuts',None)
        if callable(h) and not getattr(h,'_life',0) and not getattr(h,'_twos',0): m.cuts=cutsw(h)
_W={}
