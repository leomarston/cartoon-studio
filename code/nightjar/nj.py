"""nj.py: the ink of NIGHTJAR. Everything lives in one space (metres; x right, y up, z towards us) and is seen by one camera,
but what one sees is flat ink drawing: every body part is a corner shape, black under all of it, two tones, a hard straight shadow, a hard rim of moon.
So a boot stands on the same roof the roof is drawn from, and a hand closes round the same pole the pole is drawn from."""
import sys;sys.path.insert(0,'/home/claude/show/toon')
from toon import *
import toon
INK='#0C0A18';RIM='#FFF0B4'
rad=math.radians
def V(*a): return np.array(a[0] if len(a)==1 else a,float)
def ln(v): return float(np.sqrt((v*v).sum()))
def nz(v): return v/(ln(v)+1e-9)
def perp(p,d): return p-d*float(p@d)
def basis(yaw=0.,pitch=0.,roll=0.):
    """columns: forward, up, left. yaw 0 looks to the right of the picture, 90 away from us, -90 at us; pitch leans forward, roll to her left. degrees"""
    y,p,r=rad(yaw),rad(pitch),rad(roll);F=V(cos(y),0,-sin(y));S=V(-sin(y),0,-cos(y));U=V(0,1,0);F,U=F*cos(p)-U*sin(p),U*cos(p)+F*sin(p);U,S=U*cos(r)+S*sin(r),S*cos(r)-U*sin(r);return np.stack([F,U,S],1)
def ik3(a,b,l1,l2,pole,give=1.10):
    """the joint in space. Bones keep their length; returns joint, end (where the hand really is), stretch"""
    d=b-a;D=ln(d)+1e-9;u=d/D;L=(l1+l2)*.995;k=1.
    if D>L: k=min(give,D/L);D=min(D,L*k);b=a+u*D
    l1,l2=l1*k,l2*k
    if D<abs(l1-l2)+.02: D=abs(l1-l2)+.02;b=a+u*D
    c=(l1*l1+D*D-l2*l2)/(2*D);h=math.sqrt(max(0.,l1*l1-c*c));p=perp(pole,u);n=ln(p);p=p/n if n>1e-4 else nz(perp(V(.3,.9,.2),u));return a+u*c+p*h,b,k
class Cam:
    def __init__(s,pos,tgt,fov=45.,roll=0.,shake=(0,0),up=(0,1,0)):
        s.pos=V(pos);s.f=nz(V(tgt)-s.pos);r=nz(np.cross(s.f,V(up)));u=np.cross(r,s.f);a=rad(roll);s.r,s.u=r*cos(a)+u*sin(a),u*cos(a)-r*sin(a);s.k=540/math.tan(rad(fov)/2);s.sh=shake;s.M=np.stack([s.r,s.u,s.f],1)
    def v(s,P): return (np.atleast_2d(P)-s.pos)@s.M
    def __call__(s,P):
        q=s.v(P);z=np.maximum(q[:,2],.06);return np.stack([960+s.k*q[:,0]/z+s.sh[0],540-s.k*q[:,1]/z+s.sh[1]],1)
    def one(s,p): return s(p)[0]
    def z(s,p): return float((V(p)-s.pos)@s.f)
    def px(s,p): return s.k/max(.06,s.z(p))
    def clip(s,P,near=.12):
        """a polygon in space, cut off at the lens"""
        q=s.v(P);o=[]
        for i in range(len(q)):
            a,b=q[i],q[(i+1)%len(q)]
            if a[2]>=near: o.append(a)
            if (a[2]>=near)!=(b[2]>=near): t=(near-a[2])/(b[2]-a[2]);o.append(a+(b-a)*t)
        if len(o)<3: return None
        q=np.array(o);return np.stack([960+s.k*q[:,0]/q[:,2]+s.sh[0],540-s.k*q[:,1]/q[:,2]+s.sh[1]],1)
def hull(P): return cv2.convexHull(np.asarray(P,np.float32)).reshape(-1,2).astype(float)
def area(P): x,y=P[:,0],P[:,1];return float((x*np.roll(y,-1)-y*np.roll(x,-1)).sum()/2)
def orient(P): return P if area(P)>0 else P[::-1]
def path(*Ps):
    p=skia.Path();p.setFillType(skia.PathFillType.kWinding)
    for P in Ps: p.addPoly([skia.Point(float(x),float(y)) for x,y in P],True)
    return p
def ring(c,d,r,n=6,ref=(0.31,.87,.38),sq=1.,ph=0.):
    d=nz(d);a=nz(perp(V(ref),d));b=np.cross(d,a);w=np.arange(n)*2*pi/n+ph;return c+r*(np.cos(w)[:,None]*a+sq*np.sin(w)[:,None]*b)
class Part:
    """a corner shape: points in space (their outline is drawn), light colour, dark colour, how wide it is (metres, for the shadow), joints where it grows out of the next part [(point, radius)]"""
    def __init__(s,P,c,d,w=.1,j=(),amt=1.,flat=False,over=(),rim=True): s.P=np.asarray(P,float);s.c,s.d,s.w,s.j,s.amt,s.flat,s.over,s.rim=c,d,w,j,amt,flat,over,rim
def limb(a,b,ra,rb,c,d,mid=None,corner=(),j=(),n=6,amt=1.,over=(),sq=1.):
    D=b-a;P=[ring(a,D,ra,n,sq=sq),ring(b,D,rb,n,sq=sq)]+([ring(a+D*mid[0],D,mid[1],n,sq=sq)] if mid else [])+[np.atleast_2d(q) for q in corner];return Part(np.vstack(P),c,d,ra+rb,j,amt,over=over)
class Ink:
    """draws in one light. L: where the moon is (from the figure), tint: what the night does to all colours"""
    def __init__(s,c,cam,L=(.5,.6,-.6),lw=4.,rim=RIM,rimw=1.,tint=None,ink=INK,shade=None):
        s.c,s.cam,s.lw,s.rim,s.rimw,s.ink=c,cam,lw,rim,rimw,ink;L=nz(V(L));x,y=float(L@cam.r),-float(L@cam.u);n=hypot(x,y)+1e-6;s.l=(x/n,y/n) if n>.05 else (.6,-.8);s.back=float(L@cam.f);s.sh=(lerp(.24,.50,(1+s.back)/2) if shade is None else shade);s.tint=tint;s.L=L;s.C={}
    def k(s,h,a=1.):
        if a==1. and h in s.C: return s.C[h]
        g=mixc(h,s.tint[0],s.tint[1]) if s.tint and isinstance(h,str) else h;v=col(g,a)
        if a==1.: s.C[h]=v
        return v
    def paint(s,h,a=1.): return skia.Paint(AntiAlias=True,Color=s.k(h,a))
    def stroke(s,h,w,join=skia.Paint.kMiter_Join,fill=True): p=skia.Paint(AntiAlias=True,Color=s.k(h),Style=skia.Paint.kStrokeAndFill_Style if fill else skia.Paint.kStroke_Style,StrokeWidth=float(w),StrokeJoin=join,StrokeMiter=2.6);return p
    def solid(s,parts,lw=None,rim=True,thick=1.,inner=.62,prev=None,outline=True,bands=None,root=()):
        """one group: black below everything, no seam at the joints, two tones, a rim. prev: the same parts a moment ago (then it's a smear)"""
        c=s.c;lw=lw or s.lw;Q=[]
        for i,p in enumerate(parts):
            if p.flat:
                q=s.cam.clip(p.P)
                if q is None: continue
                q=orient(q)
            else:
                if s.cam.v(p.P)[:,2].min()<.08: continue
                q=s.cam(p.P)
                if prev is not None and i<len(prev): q=np.vstack([q,prev[i]])
                q=orient(hull(q))
            if len(q)>=3 and abs(area(q))>.5: Q.append((p,q))
        if not Q: return None
        U=path(*[q for _,q in Q]);l=s.l
        if bands:
            for w,h in bands: c.drawPath(U,s.stroke(h,w))
        rz=skia.Path()
        for o,r in root: x,y=s.cam.one(o);rz.addCircle(float(x),float(y),float(r*s.cam.px(o)))
        if outline:
            K=s.stroke(s.ink,2*lw);c.save();root and c.clipPath(rz,skia.ClipOp.kDifference,True);c.drawPath(U,K);c.save();c.translate(-l[0]*lw*.85*thick,-l[1]*lw*.85*thick);c.drawPath(U,K);c.restore();c.restore()
        for p,q in Q:
            pp=path(q)
            if len(Q)>1 and inner>0:
                c.save()
                for o,r in p.j: z=skia.Path();x,y=s.cam.one(o);z.addCircle(float(x),float(y),float(r*s.cam.px(o)));c.clipPath(z,skia.ClipOp.kDifference,True)
                c.drawPath(pp,s.stroke(s.ink,2*lw*inner,fill=False));c.restore()
            c.drawPath(pp,s.paint(p.c));px=s.cam.px(p.P.mean(0));m=p.w*px*s.sh*p.amt
            if m>.4 and p.d and p.d!=p.c:
                c.save();c.clipPath(pp,True);z=skia.Path(pp);z.offset(l[0]*m,l[1]*m);c.save();c.clipPath(z,skia.ClipOp.kDifference,True);c.drawPaint(s.paint(p.d));c.restore();c.restore()
            for o in p.over:
                g=s.cam.clip(V(o[0]))
                if g is not None: c.save();c.clipPath(pp,True);c.drawPath(path(g),s.paint(o[1]));c.restore()
        if rim and s.rim:
            w=s.rimw*lw*.8;c.save();c.clipPath(U,True);root and c.clipPath(rz,skia.ClipOp.kDifference,True);z=skia.Path(U);z.offset(-l[0]*w,-l[1]*w);c.clipPath(z,skia.ClipOp.kDifference,True);c.drawPaint(s.paint(s.rim));c.restore()
        return [q for _,q in Q]
    def flat(s,P3,h,a=1.):
        q=s.cam.clip(V(P3));q is not None and s.c.drawPath(path(q),s.paint(h,a))
    def poly2(s,P,h,a=1.): s.c.drawPath(path(P),s.paint(h,a))
    def line2(s,P,w,h=None,t=(.2,.15),pk=.4,a=1.):
        """a stroke with a pen that is pressed: thin, thick, thin. straight pieces, corners stay corners"""
        P=np.asarray(P,float)
        if len(P)<2: return
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];
        if d[-1]<.5: return
        if len(P)==2: P=np.array([P[0],P[0]+(P[1]-P[0])*pk,P[1]]);d=np.array([0,d[-1]*pk,d[-1]])
        u=d/d[-1];r=np.interp(u,[0,pk,1],[t[0],1,t[1]])*w/2;T=np.gradient(P,axis=0);T/=np.hypot(*T.T)[:,None]+1e-9;N=np.stack([-T[:,1],T[:,0]],1)*r[:,None];s.c.drawPath(path(np.vstack([P+N,(P-N)[::-1]])),s.paint(h or s.ink,a))
    def line3(s,P3,w,h=None,t=(.2,.15),pk=.4,a=1.,near=.15):
        q=s.cam.v(V(P3))
        if len(q)==2:
            a_,b_=q
            if a_[2]<near and b_[2]<near: return
            if a_[2]<near: a_=a_+(b_-a_)*(near-a_[2])/(b_[2]-a_[2])
            if b_[2]<near: b_=b_+(a_-b_)*(near-b_[2])/(a_[2]-b_[2])
            q=np.array([a_,b_])
        elif q[:,2].min()<near: return
        s.line2(np.stack([960+s.cam.k*q[:,0]/q[:,2]+s.cam.sh[0],540-s.cam.k*q[:,1]/q[:,2]+s.cam.sh[1]],1),w,h,t,pk,a)
class Rope3:
    """hair, coat tails: hangs, follows, comes last. few pieces, so it has corners"""
    def __init__(s,n,seg,g=.010,drag=.86,stiff=0.): s.n,s.seg,s.g,s.d,s.st=n,seg,g,drag,stiff;s.P=None
    def step(s,root,rest,wind=(0,0,0),floor=None,keep=None):
        """rest: the direction it would like to have; keep: function that pushes points out of the body"""
        root=V(root);rest=nz(V(rest))
        if s.P is None: s.P=root+np.arange(s.n+1)[:,None]*s.seg*rest;s.Q=s.P.copy()
        for _ in range(2):
            v=(s.P-s.Q)*s.d;m=np.sqrt((v*v).sum(1))[:,None];v=v*np.minimum(1,.16/(m+1e-9));s.Q=s.P.copy();k=np.linspace(.4,1,s.n+1)[:,None];s.P=s.P+v+V(0,-s.g,0)*.5+V(wind)*k*.5
            if s.st: T=root+np.arange(s.n+1)[:,None]*s.seg*rest;s.P+=(T-s.P)*s.st*np.linspace(1,.35,s.n+1)[:,None]
            for _k in range(10):
                s.P[0]=root
                for i in range(s.n):
                    e=s.P[i+1]-s.P[i];l=ln(e)+1e-9;q=e*(1-s.seg/l)
                    if i==0: s.P[1]-=q
                    else: s.P[i]+=q*.5;s.P[i+1]-=q*.5
                if floor is not None: s.P[1:,1]=np.maximum(s.P[1:,1],floor)
            if keep: s.P=keep(s.P)
        return s.P.copy()
class Steps3:
    """footfalls in space: (picture it touches down, foot 0 left|1 right, x, y, z[, pictures in the air, lift]). A foot that is down does not move."""
    def __init__(s,F,air=6,lift=.22): s.F=[sorted([f for f in F if f[1]==k],key=lambda f:f[0]) for k in(0,1)];s.air,s.lift=air,lift
    def foot(s,k,t):
        """x,y,z, pitch in degrees (+: heel up), is it down"""
        F=s.F[k];i=max([j for j,f in enumerate(F) if f[0]<=t],default=0);a=F[i]
        if i+1<len(F):
            b=F[i+1];n=min(s.air if len(b)<6 or b[5] is None else b[5],b[0]-a[0]);t0=b[0]-n;L=s.lift if len(b)<7 else b[6]
            if t>t0: u=(t-t0)/n;v=sm(0,1,u)*.55+u*.45;p=V(a[2:5])*(1-v)+V(b[2:5])*v;p[1]+=L*sin(pi*min(1,u**.8));mv=min(1.,hypot(b[2]-a[2],b[4]-a[4])*2);return (*p,(75*sin(pi*min(1,u*1.5+.12))*(u<.6)-24*sin(pi*clamp((u-.5)/.5)))*mv,False)
            if t>t0-2.5 and hypot(b[2]-a[2],b[4]-a[4])>.2: return (*a[2:5],38*(t-t0+2.5)/2.5,True)
        return (*a[2:5],0.,True)
def surf(): S=skia.Surface(W,H);return S,S.getCanvas()
def arr(S): return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]
