"""move.py: from pose to pose. A key is a drawing. How one gets from one to the next is a list of spacings, chosen by hand, and the ears arrive later than the rest"""
from fluff import *
import copy
SP=dict(cut=[1.],
 snap=[.10,.58,.94,1.05,1.0],            # leaves slowly, is there at once, a little too far, back
 whip=[-.10,.42,1.10,.97,1.0],           # goes back a little first
 soft=[.06,.22,.50,.78,.94,1.0],
 slow=[.03,.10,.22,.38,.56,.73,.86,.95,1.0],
 drop=[.08,.30,.72,1.0],
 pop=[-.14,-.18,.60,1.16,1.06,.97,1.0],
 even=[.25,.5,.75,1.])
def mix_(a,b,u,k=None):
    if a is None or b is None: return b if u>=.5 else a
    if isinstance(a,dict): return {q:mix_(a[q],b[q],u,q) for q in a}
    if isinstance(a,(tuple,list,np.ndarray)):
        if any(isinstance(z,str) for z in a) or any(isinstance(z,str) for z in b): return tuple((y if u>=.5 else x) if isinstance(x,str) else mix_(x,y,u) if not(k=='mouth') else mix_(x,y,min(1.,max(0,u))) for x,y in zip(a,b))
        return tuple(mix_(x,y,u) for x,y in zip(a,b))
    if a is None or b is None: return b if u>=.5 else a
    if isinstance(a,str): return b if u>=.5 else a
    return a+(b-a)*u
def full(p): q=copy.deepcopy(D0);q.update(copy.deepcopy(p));q['eye']=(q['eye'],q['eye']) if np.isscalar(q['eye']) else q['eye'];return q
def play(K):
    """K: list of (pose, spacing name or list, hold in drawings). Returns one pose per drawing"""
    cur=full(K[0][0]);out=[cur]*max(1,K[0][2])
    for p,sp,hold in K[1:]:
        nx=full(p);S=SP[sp] if isinstance(sp,str) else sp
        for u in S: out.append(mix_(cur,nx,u))
        # a hold isn't dead: it settles
        for i in range(hold): out.append(nx)
        cur=nx
    return [copy.deepcopy(o) for o in out]
def follow(F,k=.34,d=.62,g=.0040):
    """the ears are on springs. They stay behind when the head goes, and swing past when it stops"""
    S={s:np.zeros(2) for s in('earL','earR')};Vv={s:np.zeros(2) for s in('earL','earR')};pv=None;vel=np.zeros(3)
    for i,p in enumerate(F):
        q,G=solve(p);top=G['hc']+G['H']@V(0,80,0)
        if pv is None: pv=top
        v=top-pv;pv=top;l=G['H'].T@v                               # how the head's top moved, seen from the head
        for n,s,f in(('earL',1,1.),('earR',-1,.86)):
            tgt=np.array([l[2]*g*2.6,-l[0]*g*2.2*s]);tgt=np.clip(tgt,-.9,.9);dv=np.clip(-l[1]*g*1.6,-.6,.6)
            Vv[n]=Vv[n]*d+(tgt-S[n])*k*f;S[n]=S[n]+Vv[n];e=dict(p[n]);e['bk']+=S[n][0]*.55;e['bb']+=S[n][0]*1.25;e['sp']+=S[n][1]*.45-dv*.0;e['bo']+=S[n][1]*1.1;e['l']*=1+np.clip(l[1]*.0012,-.10,.12);p[n]=e
    return F
def world(p,L=None,R=None):
    """feet that stand still in the world: give their place on the floor (x, y, z), and the body goes over them"""
    q={**D0,**p};B=RY(q['yaw']);r=np.asarray(q['pos'],float);p=dict(p)
    for n,w in(('footL',L),('footR',R)):
        if w is not None: f=p.get(n,D0[n]);p[n]=(tuple(B.T@(np.asarray(w[:3],float)-r)),w[3]-q['yaw'] if len(w)>3 else f[1],w[4] if len(w)>4 else f[2])
    return p
def hands(p,L=None,R=None):
    """hands that rest on something in the world: place, and the direction the fingers point"""
    q={**D0,**p};B=RY(q['yaw']);r=np.asarray(q['pos'],float);p=dict(p)
    for n,w in(('handL',L),('handR',R)):
        if w is not None: f=p.get(n,D0[n]);p[n]=(tuple(B.T@(np.asarray(w[0],float)-r)),f[1],tuple(B.T@np.asarray(w[1],float)),f[3])
    return p
