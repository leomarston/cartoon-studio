"""toon.py: figures that hold together.
Every figure is made of GROUPS. Inside a group all parts are welded: first one black shape under everything, then all colours on top, so there is no seam at a joint, ever.
A group that lies in front of another one (an arm over a belly) is welded on at its root: no line is drawn inside the circle `root`.
Feet are pinned to the ground by footfalls, hands by targets, bones keep their length. `Lint` writes down whatever breaks that.
Light: a Scene has one light. Figures get its colour, throw their own silhouette as a shadow, and touch the ground where they stand."""
import math,random,subprocess,sys,os,numpy as np,cv2,skia
from math import sin,cos,pi,hypot,atan2
W,H=1920,1080;INK='#14121C'
def col(h,a=1.):
    if not isinstance(h,str): return skia.Color(int(h[0]),int(h[1]),int(h[2]),int(255*a*(h[3] if len(h)>3 else 1)))
    h=h.lstrip('#');return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(255*max(0.,min(1.,a))))
def mixc(a,b,u): A=[int(a.lstrip('#')[i:i+2],16) for i in(0,2,4)];B=[int(b.lstrip('#')[i:i+2],16) for i in(0,2,4)];return '#%02x%02x%02x'%tuple(int(round(p+(q-p)*u)) for p,q in zip(A,B))
lerp=lambda a,b,u:a+(b-a)*u
def add(p,q): return (p[0]+q[0],p[1]+q[1])
def rot(p,a,o=(0,0)): c,s=cos(a),sin(a);x,y=p[0]-o[0],p[1]-o[1];return (o[0]+x*c-y*s,o[1]+x*s+y*c)
def polar(o,a,r): return (o[0]+r*cos(a),o[1]+r*sin(a))
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
# ------------------------------------------------------------------ shapes
def blob(P,closed=True,k=.5):
    """a smooth outline through points; (x,y,0) is a corner"""
    n=len(P);p=skia.Path();Q=[tuple(map(float,q[:2])) for q in P];C=[len(q)>2 and q[2]==0 for q in P];p.moveTo(*Q[0]);R=range(n if closed else n-1)
    def tan(i):
        if C[i] or (not closed and i in(0,n-1)): return (0.,0.)
        a,b=Q[(i-1)%n],Q[(i+1)%n];return ((b[0]-a[0])*k,(b[1]-a[1])*k)
    for i in R:
        a,b=Q[i],Q[(i+1)%n];ta,tb=tan(i),tan((i+1)%n);d=hypot(b[0]-a[0],b[1]-a[1])
        f=lambda t:(lambda l:min(1.,d*1.15/l) if l>1e-6 else 1.)(hypot(*t));fa,fb=f(ta),f(tb);p.cubicTo(a[0]+ta[0]*fa/3*1.0*1.33,a[1]+ta[1]*fa/3*1.33,b[0]-tb[0]*fb/3*1.33,b[1]-tb[1]*fb/3*1.33,*b)
    if closed: p.close()
    return p
def ell(x,y,a,b,r=0.):
    p=skia.Path();p.addOval(skia.Rect.MakeXYWH(-a,-b,2*a,2*b));m=skia.Matrix();m.setRotate(math.degrees(r));m.postTranslate(float(x),float(y));p.transform(m);return p
def poly(P,closed=True): p=skia.Path();p.moveTo(*map(float,P[0][:2]));[p.lineTo(*map(float,q[:2])) for q in P[1:]];closed and p.close();return p
def rrect(x,y,w,h,r,a=0.,o=None): p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r);o=o or (x+w/2,y+h/2);m=skia.Matrix();m.setRotate(math.degrees(a),*o);p.transform(m);return p
def spline(P,step=5.):
    """dense points on a smooth line through P (centripetal, no overshoot)"""
    P=np.array([q[:2] for q in P],float)
    if len(P)==2: n=max(2,int(hypot(*(P[1]-P[0]))/step));return np.linspace(P[0],P[1],n+1)
    P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(P)-2):
        a,b,c_,d=P[i-1:i+3];t0=0;t1=t0+max(1e-3,hypot(*(b-a)))**.5;t2=t1+max(1e-3,hypot(*(c_-b)))**.5;t3=t2+max(1e-3,hypot(*(d-c_)))**.5;n=max(2,int(hypot(*(c_-b))/step))
        for t in np.linspace(t1,t2,n,endpoint=False):
            A1=(t1-t)/(t1-t0)*a+(t-t0)/(t1-t0)*b;A2=(t2-t)/(t2-t1)*b+(t-t1)/(t2-t1)*c_;A3=(t3-t)/(t3-t2)*c_+(t-t2)/(t3-t2)*d;B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3;o.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    o.append(P[-2]);return np.array(o)
def tube(P,R,sm=True,cap=(1,1)):
    """a limb: a round brush drawn along a line. It can bend as tightly as it likes, a brush never crosses itself"""
    Q=spline(P) if sm else np.array([q[:2] for q in P],float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];u=d/(d[-1]+1e-9);r=np.interp(u,np.linspace(0,1,len(R)),R);p=skia.Path();p.setFillType(skia.PathFillType.kWinding)
    for i in range(len(Q)-1):
        a,b=Q[i],Q[i+1];l=hypot(*(b-a))
        if l<1e-6: continue
        n=np.array([-(b-a)[1],(b-a)[0]])/l;A,B=a+n*r[i],b+n*r[i+1];C_,D=b-n*r[i+1],a-n*r[i];p.moveTo(*map(float,A));p.lineTo(*map(float,B));p.lineTo(*map(float,C_));p.lineTo(*map(float,D));p.close()
        if i>0 or cap[0]: p.addCircle(float(a[0]),float(a[1]),float(r[i]),skia.PathDirection.kCCW)
    if cap[1]: p.addCircle(float(Q[-1][0]),float(Q[-1][1]),float(r[-1]),skia.PathDirection.kCCW)
    return p
def move(p,x=0.,y=0.,a=0.,s=1.,sy=None,o=(0,0)):
    q=skia.Path(p);m=skia.Matrix();m.setTranslate(-o[0],-o[1]);m.postScale(float(s),float(sy if sy is not None else s));m.postRotate(math.degrees(a));m.postTranslate(float(x+o[0]),float(y+o[1]));q.transform(m);return q
# ------------------------------------------------------------------ groups
class Pic:
    """draws groups. lw: how thick the line is, off: thicker away from the light"""
    def __init__(s,c,lw=5.,off=(1.1,1.6),ink=INK): s.c,s.lw,s.off,s.ink=c,lw,off,ink
    def pt(s,c_,a=1.): return skia.Paint(AntiAlias=True,Color=col(c_,a))
    def group(s,parts,shade=(),lw=None,root=None,ink=None,fillink=True):
        """parts: [(path,colour)], shade: [(path,colour[,alpha])] only seen on the parts. root: [(x,y,r)] where it's welded on"""
        c=s.c;lw=s.lw if lw is None else lw;ink=ink or s.ink
        if lw>0:
            c.save()
            for x,y,r in root or (): q=skia.Path();q.addCircle(float(x),float(y),float(r));c.clipPath(q,skia.ClipOp.kDifference,True)
            k=skia.Paint(AntiAlias=True,Color=col(ink),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2*lw,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap)
            for p,_ in parts: c.drawPath(p,k)
            if s.off!=(0,0): c.translate(s.off[0]*lw/5.,s.off[1]*lw/5.);[c.drawPath(p,k) for p,_ in parts]
            c.restore()
        B=skia.Rect.MakeEmpty()
        for p,_ in parts: B.join(p.getBounds())
        c.saveLayer(B.makeOutset(3,3),None)                        # only as big as it has to be: 3 to 5 times faster
        for p,cl in parts: c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl)))
        for q in shade: c.drawPath(q[0],skia.Paint(AntiAlias=True,Color=col(q[1],q[2] if len(q)>2 else 1.),BlendMode=skia.BlendMode.kSrcATop))
        c.restore()
    def fill(s,p,c_,a=1.): s.c.drawPath(p,s.pt(c_,a))
    def line(s,P,w=None,c_=None,taper=(.35,.35),a=1.,sm=True):
        """a line with a thick middle, as with a brush"""
        w=w or s.lw;Q=spline(P,4.) if sm else np.array([q[:2] for q in P],float);n=len(Q);u=np.linspace(0,1,n);r=np.interp(u,[0,.35,.7,1],[taper[0],1,1,taper[1]])*w/2;s.c.drawPath(tube(Q,r,False),s.pt(c_ or s.ink,a))
    def clip(s,p,f): s.c.save();s.c.clipPath(p,True);f();s.c.restore()
# ------------------------------------------------------------------ bones
def ik(a,b,l1,l2,bend=1,stretch=1.12):
    """the joint between a and b. Bones keep their length; if it's too far they give a little, then the hand doesn't arrive. returns joint, end, how much they had to give"""
    dx,dy=b[0]-a[0],b[1]-a[1];d=hypot(dx,dy)+1e-9;L=l1+l2;k=1.
    if d>L*.985: k=min(stretch,d/(L*.985));b=(a[0]+dx/d*min(d,L*.985*k),a[1]+dy/d*min(d,L*.985*k));d=min(d,L*.985*k)
    l1,l2=l1*k,l2*k
    if d<abs(l1-l2)+1: d=abs(l1-l2)+1
    c=clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1);g=atan2(dy,dx)+bend*math.acos(c);return (a[0]+l1*cos(g),a[1]+l1*sin(g)),b,k
def curve(K):
    X=np.array([k[0] for k in K],float);Y=np.array([k[1] for k in K],float);h=np.diff(X);s=np.diff(Y)/h;m=np.r_[0,[(0 if s[i]*s[i+1]<=0 else 2*s[i]*s[i+1]/(s[i]+s[i+1])) for i in range(len(s)-1)],0]
    def f(t):
        t=min(X[-1],max(X[0],t));i=min(len(h)-1,int(np.searchsorted(X,t,side='right'))-1);u=(t-X[i])/h[i];return float((2*u**3-3*u*u+1)*Y[i]+(u**3-2*u*u+u)*h[i]*m[i]+(3*u*u-2*u**3)*Y[i+1]+(u**3-u*u)*h[i]*m[i+1])
    return f
EASE=dict(soft=curve([(0,0),(1,1)]),pop=curve([(0,0),(.24,-.13),(.58,1.12),(.80,.97),(1,1)]),snap=curve([(0,0),(.12,-.05),(.45,1.10),(.72,.97),(1,1)]),big=curve([(0,0),(.40,-.28),(.68,1.14),(.86,.96),(1,1)]),out=lambda t:1-(1-clamp(t))**3,fall=lambda t:clamp(t)**2,lin=clamp,hold=lambda t:0. if t<1 else 1.)
def mixv(a,b,u):
    if isinstance(a,dict): return {k:mixv(a[k],b[k],u) if k in a and k in b else a.get(k,b.get(k)) for k in {**a,**b}}
    if isinstance(a,(int,float)) and isinstance(b,(int,float)) and not isinstance(a,bool): return a+(b-a)*u
    if isinstance(a,(tuple,list)) and isinstance(b,(tuple,list)) and len(a)==len(b): return type(a)(mixv(x,y,u) for x,y in zip(a,b))
    return b if u>=.5 else a
class Ch:
    """one control over time. keys: (frame it begins, value or function of t, how long, ease)"""
    def __init__(s,*K): s.K=[tuple(k)+(8,'soft')[len(k)-2:] if len(k)<4 else k for k in K]
    def __call__(s,t):
        g=lambda v:v(t) if callable(v) else v;P=g(s.K[0][1])
        for f,v,d,e in s.K[1:]:
            if t<=f: break
            u=EASE[e]((t-f)/max(1e-6,d));P=g(v) if (t-f)>=d else mixv(P,g(v),u)
        return P
def sm(a,b,t): u=clamp((t-a)/(b-a));return u*u*(3-2*u)
def lin(a,b,t): return clamp((t-a)/(b-a))
class Steps:
    """footfalls. falls: [(frame it touches down, which foot 0|1, x, y)] sorted. A foot that is down does not move, not by a pixel."""
    def __init__(s,falls,air=8,lift=40.,roll=.5): s.F=[sorted([f for f in falls if f[1]==k]) for k in(0,1)];s.air,s.lift,s.roll=air,lift,roll
    def foot(s,k,t):
        """x, y, angle of the sole (radians), is it down"""
        F=s.F[k];i=max([j for j,f in enumerate(F) if f[0]<=t],default=0);a=F[i]
        if i+1<len(F):
            b=F[i+1];n=min(s.air if len(b)<5 else b[4],b[0]-a[0]);t0=b[0]-n
            if t>t0:
                u=(t-t0)/n;v=sm(0,1,u)*.6+u*.4;L=(s.lift if len(b)<6 else b[5]);d=1 if b[2]>=a[2] else -1;return lerp(a[2],b[2],v),lerp(a[3],b[3],v)-L*sin(pi*u**.85),d*(.75*sin(pi*min(1,u*1.6))*(u<.625)-.45*sin(pi*clamp((u-.55)/.45)))*s.roll*1.6,False
            if t>t0-3 and b[2]!=a[2]: return a[2],a[3],(1 if b[2]>=a[2] else -1)*.35*s.roll*(t-t0+3)/3.,True
        return a[2],a[3],0.,True
class Rope:
    """a scarf, a tail, a string: hangs, follows, comes last"""
    def __init__(s,n,seg,grav=1.5,drag=.88,stiff=0.,wind=None): s.n,s.seg,s.g,s.d,s.st,s.w=n,seg,grav,drag,stiff,wind;s.P=None
    def step(s,root,t,dirn=None,floor=None):
        root=np.array(root,float)
        if s.P is None: dv=np.array(dirn if dirn is not None else (0,1.));s.P=root+np.arange(s.n+1)[:,None]*s.seg*dv;s.Q=s.P.copy()
        for _ in range(2):
            V=(s.P-s.Q)*s.d;s.Q=s.P.copy();w=np.array(s.w(t)) if s.w else 0.;s.P=s.P+V+np.array([0,s.g*.5])+w*np.linspace(.3,1,s.n+1)[:,None]*.5
            if dirn is not None and s.st: s.P[1:4]+=((root+np.arange(1,4)[:,None]*s.seg*np.array(dirn))-s.P[1:4])*s.st*np.array([1,.6,.3])[:,None]
            for _k in range(12):
                s.P[0]=root
                for i in range(s.n):
                    e=s.P[i+1]-s.P[i];l=hypot(*e)+1e-9;c=e*(1-s.seg/l)
                    if i==0: s.P[1]-=c
                    else: s.P[i]+=c*.5;s.P[i+1]-=c*.5
                if floor is not None: s.P[1:,1]=np.minimum(s.P[1:,1],floor)
        return [tuple(p) for p in s.P]
# ------------------------------------------------------------------ hands: a palm, three fingers and a thumb, all with bones
HA=dict( # curl of the fingers (0 straight .. 1 fist), how far apart, the thumb (angle, curl)
 ruhe=((.45,.5,.55),.16,(-.75,.3)),offen=((.02,.0,.04),.42,(-1.15,0.)),faust=((1.,1.,1.),.02,(-.35,.9)),zeig=((0.,1.,1.),.02,(-.5,.9)),griff=((.62,.62,.62),.08,(-1.1,.55)),flach=((.0,.0,.0),.05,(-.9,.1)),sanft=((.2,.3,.42),.22,(-.95,.15)))
def handp(w,a,kind='ruhe',s=1.,fl=1):
    """paths of a hand at the wrist w, pointing to a. fl=-1: the other side"""
    cu,sp,th=HA[kind] if isinstance(kind,str) else kind;P=[];pc=polar(w,a,15*s);P.append(ell(*pc,17*s,14.5*s,a))
    for i,c in enumerate(cu):
        k=(i-1);b=add(polar(w,a,26*s),(-sin(a)*k*9*s*fl,cos(a)*k*9*s*fl));g=a+k*sp*fl;l=(14 if i!=1 else 15.5)*s
        if c>.95: P.append(ell(*polar(b,a,1*s),8.5*s,6.6*s,a));continue
        m=polar(b,g+c*1.0*fl,l*(1-.25*c));e=polar(m,g+c*2.3*fl,l*(.9-.25*c));P.append(tube([b,m,e],[6.6*s,6.4*s,5.4*s]))
    b=add(polar(w,a,10*s),(sin(a)*9*s*fl,-cos(a)*9*s*fl));g=a+th[0]*fl;m=polar(b,g,12*s);e=polar(m,g+th[1]*1.6*fl,10*s);P.append(tube([b,m,e],[7*s,6.6*s,5.6*s]));return P
# ------------------------------------------------------------------ light
class Scene:
    """bg: picture of the place. tint: colour of the light on the figures (multiply), shadow: (dx per height, squeeze, colour, alpha), floor: where shadows may fall (path or None), rim: (dx,dy,colour,alpha)"""
    def __init__(s,bg,tint='#ffffff',shadow=(.55,.26,'#1c1630',.38),rim=None,wall=None): s.bg,s.tint,s.sh,s.rim,s.wall=bg,tint,shadow,rim,wall
    def view(s,cam):
        k,cx,cy=cam[:3];kb=s.bg.shape[1]/W if False else 1.;return np.float32([[k,0,960-cx*k],[0,k,540-cy*k]])
    def frame(s,cam,layers,bgscale=1.,shake=(0,0),front=None,quick=False):
        """layers: [(draw(c), dict(ground=y or None, shadow=True, lit=True))] back to front"""
        k,cx,cy=cam[:3];ra=cam[3] if len(cam)>3 else 0.;M=cv2.getRotationMatrix2D((cx,cy),-math.degrees(ra),k);M[0,2]+=960-cx+shake[0];M[1,2]+=540-cy+shake[1];B=M.copy();B[:,:2]/=bgscale;o=cv2.warpAffine(s.bg,B,(W,H),flags=cv2.INTER_AREA if k/bgscale<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m3=skia.Matrix();m3.setAll(M[0,0],M[0,1],M[0,2],M[1,0],M[1,1],M[1,2],0,0,1)
        for f,q in layers:
            S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m3);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3]
            if q.get('ground') is not None and q.get('shadow',True):
                gy=q['ground'];dx,sq,cl,sa=s.sh;gs=M@np.array([cx,gy,1.]);g=gs[1];T=np.float32([[1,-dx,dx*g],[0,-sq if q.get('front') else sq,g*(1-sq)]]);
                T=np.float32([[1,dx,-dx*g],[0,-sq,g*(1+sq)]]) if s.sh[1]<0 else T
                z=cv2.warpAffine(al,T,(W,H),flags=cv2.INTER_LINEAR);z=cv2.GaussianBlur(z,(0,0),1.2+2.*k)
                z=(z.astype(np.float32)/255*sa*q.get('dark',1.))[...,None];C=np.array([int(cl.lstrip('#')[i:i+2],16) for i in(4,2,0)],np.float32);o=(o*(1-z)+C*z).astype(np.uint8)
            t=np.array([int(s.tint.lstrip('#')[i:i+2],16) for i in(4,2,0)],np.float32)/255.;rgb=a[...,:3].astype(np.float32)
            if q.get('lit',True): rgb=rgb*t
            if s.rim and q.get('rim',True):
                dx,dy,rc,ra_=s.rim;z=cv2.warpAffine(al,np.float32([[1,0,dx*k],[0,1,dy*k]]),(W,H));r=np.clip(al.astype(np.int16)-z,0,255).astype(np.float32)/255*ra_;C=np.array([int(rc.lstrip('#')[i:i+2],16) for i in(4,2,0)],np.float32);rgb=rgb*(1-r[...,None])+C*r[...,None]
            A=al[...,None].astype(np.float32)/255.;o=np.clip(o*(1-A)+rgb,0,255).astype(np.uint8)
        return o
# ------------------------------------------------------------------ somebody who looks closely
class Lint:
    """what doesn't fit gets written down, with the picture it happens in"""
    def __init__(s): s.E=[];s.last={}
    def bone(s,t,who,k,lim=1.10): k>lim and s.E.append((t,who,'bone too long %.2f'%k))
    def pin(s,t,who,a,b,lim=3.): d=hypot(a[0]-b[0],a[1]-b[1]);d>lim and s.E.append((t,who,'should touch, is %.0f away'%d))
    def foot(s,t,who,x,y,down,lim=.6):
        l=s.last.get(who)
        if l and l[0]==t-1 and l[3] and down and hypot(x-l[1],y-l[2])>lim: s.E.append((t,who,'foot slides %.1f'%hypot(x-l[1],y-l[2])))
        s.last[who]=(t,x,y,down)
    def jump(s,t,who,p,lim=120.):
        l=s.last.get('j'+who)
        if l and l[0]==t-1 and hypot(p[0]-l[1][0],p[1]-l[1][1])>lim: s.E.append((t,who,'jumps %.0f'%hypot(p[0]-l[1][0],p[1]-l[1][1])))
        s.last['j'+who]=(t,p)
    def say(s,n=40):
        from itertools import groupby;print('things that do not fit:',len(s.E))
        for e in s.E[:n]: print('  ',e)
def write(path,frames,n0,n1,fps=24):
    tmp=path[:-4]+'_.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for t in range(n0,n1): p.stdin.write(np.ascontiguousarray(frames(t)).tobytes())
    p.stdin.close();p.wait();os.replace(tmp,path)
def sheet(path,frames,L,w=800,cols=3):
    R=[]
    for d in L: a=cv2.resize(frames(d),(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(a,str(d),(8,24),0,.7,(0,0,0),3);cv2.putText(a,str(d),(8,24),0,.7,(255,255,255),1);R.append(a)
    while len(R)%cols: R.append(R[0]*0)
    cv2.imwrite(path,np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]),[1,90])
