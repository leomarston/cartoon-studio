"""How somebody gets from here to there by himself: crouch, one stretched drawing, land too flat, back up, still. No cycles.
JUMP(t,[(t0,x0,x1,height,air,crouch)...]) gives where he is and how he is squashed. Between the jumps nothing moves at all."""
import math
def jump(t,J,x=None):
    """J: list of (start of the crouch, from x, to x, height, frames in the air, frames of crouch). returns dict(x,up,sy,sx,phase,u,i,d)
    phase: 'still' 'crouch' 'air' 'land'"""
    r=dict(x=J[0][1] if x is None else x,up=0.,sy=1.,sx=1.,phase='still',u=0.,i=-1,d=1)
    for i,(a,x0,x1,h,air,cr) in enumerate(J):
        if t<a: break
        d=1 if x1>=x0 else -1;big=min(1.,.45+abs(h)/260.);v=t-a
        if v<cr: k=min(1.,(v+2)/max(2.,cr*.6));r=dict(x=x0,up=0.,sy=1-.32*big*k,sx=1+.20*big*k,phase='crouch',u=k,i=i,d=d)
        elif v<cr+air:
            u=(v-cr+1)/float(air+1);w=u**.72;k=4*w*(1-w);st=1 if u<.45 else .25 if u<.75 else .7          # fast away, hangs, falls fast
            r=dict(x=x0+(x1-x0)*u,up=h*k,sy=1+.26*big*st,sx=1-.17*big*st,phase='air',u=u,i=i,d=d)
        else:
            v-=cr+air;S=((-.40,.27),(-.22,.15),(.09,-.06),(.03,-.02))
            q=S[int(v//2)] if v<8 else (0.,0.);r=dict(x=x1,up=0.,sy=1+q[0]*big,sx=1+q[1]*big,phase='land' if v<8 else 'still',u=v,i=i,d=d)
    return r
def ears(r,flip=1,rest=((-.36,.3,1.),(.24,.2,1.))):
    """the ears are late: forward in the crouch, back in the air, over the eyes on landing"""
    n,f=rest;p=r['phase'];d=r['d']*flip
    if p=='crouch': o=.30*d;b=.3
    elif p=='air': o=(-.75 if r['u']<.6 else .35)*d;b=-.5 if r['u']<.6 else .2
    elif p=='land': o=(.85,.45,-.18,-.06)[int(r['u']//2)]*d;b=(.9,.5,-.1,0.)[int(r['u']//2)]
    else: o=b=0.
    return dict(earN=(n[0]+o,n[1]+b,n[2]+(.12 if p=='air' else 0)),earF=(f[0]+o*.9,f[1]+b,f[2]+(.12 if p=='air' else 0)))
def step(t,L):
    """L: [(frame, value)...]: from that frame on this value. A pose is a pose"""
    r=L[0][1]
    for a,v in L:
        if t>=a: r=v
    return r
# used by acts.py. One jump each: never the same jump twice in a row
