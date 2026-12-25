"""The human in "The Button". We never see more of him than slippers and hands. By B, asked for by A.
  slippers(c,x,y,s,step,scratch)   two felt slippers from the side, y = floor, facing right (mirror the canvas for left)
  handdown(c,x,y,s,pinch,stripe)   his left hand from above, thumb and first finger meet at (x,y)
  ringon(c,x,y,s,u)                the ring goes over the pale stripe at (x,y), then the other hand is laid over it
  pat(c,x,y,s,u)                   the hand comes down flat on (x,y)
  rub(c,x,y,s,u,obj)               the palm: the thumb lets go of what it holds and strokes twice over the stripe, where a ring has been
One hand for everything: a pose is a dict of angles, and KF or mixv moves from one pose into the next.
Fluff is 210 high, a slipper about 620 long, a hand about 400.
python3 human.py -> human.png"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from ink import *
SK,SKD,SKL,SKF='#D3A283','#B07D62','#E6BFA2','#8E5F4B'            # skin, its one shadow, nail and pale stripe, folds
PY,PYS,PYD='#C9C2B4','#6C7791','#8E8A8C'                          # pyjamas: cloth, stripe, shadow
FE,FEC,FED,WO='#7A4D39','#8A3436','#54332A','#A9A29A'             # slipper: felt, check, dark, rim of wool
def R_(L,a,x=0,y=0,s=1.): ca,sa=cos(a),sin(a);return [(x+(q[0]*ca-q[1]*sa)*s,y+(q[0]*sa+q[1]*ca)*s,*q[2:]) for q in L]
# ------------------------------------------------------------------ the hand
# drawn as a left hand, back of the hand towards us, fingers up, thumb on the right, the wrist at 0,0
BASE=dict(i=(56,-204),m=(13,-216),r=(-31,-207),p=(-71,-184),t=(34,-36))
LEN=dict(i=(82,52,42),m=(90,58,44),r=(83,54,43),p=(62,40,36),t=(104,84,62))
WID=dict(i=(50,49,50,43,37),m=(52,50,52,44,38),r=(49,47,50,42,36),p=(43,41,43,36,31),t=(80,62,58,52,42))
FLAT=dict(i=(.10,.02,.0,1.),m=(.0,.0,.0,1.),r=(-.10,.0,.0,1.),p=(-.26,.03,.02,1.),t=(.78,-.28,-.12,1.),arm=0.)
REST=dict(i=(.06,.10,.06,.94),m=(.0,.05,.04,.94),r=(-.07,.03,.03,.93),p=(-.20,.06,.05,.92),t=(.62,-.26,-.10,.96),arm=0.)
GIVE=dict(i=(.34,.22,.14,.72),m=(.18,.16,.10,.84),r=(-.05,.0,.0,1.),p=(-.36,.05,.04,.88),t=(.92,-.24,-.10,.92),arm=0.)   # the ring finger alone is held out
def chain_(k,q):
    """the four joints of one finger"""
    x,y=BASE[k];a=0.;L=[(x,y)]
    for b,l in zip(q[:3],LEN[k]): a+=b;x+=sin(a)*l*q[3];y-=cos(a)*l*q[3];L.append((x,y))
    return L
def reach(k,to,f,ratio,span):
    """angles that bring the tip of finger k to a point"""
    best=None
    for r in range(4):
        G=[np.linspace(*z,41) for z in span];A,B=np.meshgrid(*G,indexing='ij');x=BASE[k][0]+0*A;y=BASE[k][1]+0*A;a=A*0
        for b,l in zip((A,B,B*ratio),LEN[k]): a=a+b;x=x+np.sin(a)*l*f;y=y-np.cos(a)*l*f
        i=np.unravel_index(np.argmin(np.hypot(x-to[0],y-to[1])),x.shape);best=(float(A[i]),float(B[i]));span=[(v-(z[1]-z[0])/12,v+(z[1]-z[0])/12) for v,z in zip(best,span)]
    return (best[0],best[1],best[1]*ratio,f)
TG=(106,-288)                                                    # the middle of the ring when he holds it from both sides
def tongs(o=0.):
    """finger above, thumb below, the ring between them. o = lets go"""
    return dict(i=reach('i',(TG[0]-41-10*o,TG[1]-14-26*o),.66,.8,((-.9,.9),(-.2,1.2))),t=reach('t',(TG[0]+41+14*o,TG[1]+25+10*o),1.,.6,((.0,1.6),(-1.2,.3))),m=(.10+.05*o,.62-.2*o,.50,.66),r=(.03,.70-.2*o,.55,.62),p=(-.06,.74-.2*o,.60,.60),arm=0.)
PQ=(142,-268)                                                    # where thumb and first finger meet
def pinched(p):
    """0 = open, 1 = the tips touch"""
    o=1-p;return dict(i=reach('i',(PQ[0]+1-6*o,PQ[1]-13-66*o),.96,.75,((-.9,.9),(0.,1.7))),t=reach('t',(PQ[0]-2+34*o,PQ[1]+15+30*o),1.,.6,((.0,1.5),(-1.1,.3))),m=(.22-.06*o,.34-.14*o,.30-.1*o,.80+.05*o),r=(.06-.05*o,.26-.08*o,.24,.86+.04*o),p=(-.04-.06*o,.34,.30,.70+.05*o),arm=0.)
_PC={}
def pinch_(p): k=round(max(0.,min(1.,p))*40);k in _PC or _PC.__setitem__(k,pinched(k/40.));return _PC[k]
class Hand:
    """places the hand: s = size, a = turn, mir -1 = right hand, warp = one more bend for every point"""
    def __init__(h,c,x,y,s,a,pose,mir=1,w=4.8,at=(0,0),warp=None):
        h.c=c;h.s=s;h.p=pose;h.w=w;h.P=Pen(c,w,None,3);h.warp=warp;f=lambda L:R_([(q[0]*mir,q[1],*q[2:]) for q in L],a,0,0,s);d=f([at])[0];h.W=(x-d[0],y-d[1])
        h.T=lambda L:[(lambda z:(z[0],z[1],*q[2:]))(warp(q[0]+h.W[0],q[1]+h.W[1]) if warp else (q[0]+h.W[0],q[1]+h.W[1])) for q in f(L)]
        h.J={k:chain_(k,pose[k]) for k in 'imrpt'}
    def flat(h,X,col,sh=None,d=9.,ext=None):
        p=topath(X);h.c.drawPath(p,fillp(col));ext=topath(X if ext is None else ext)
        if sh: h.c.save();h.c.clipPath(p,doAntiAlias=True);q=skia.Op(p,shift(ext,-d*h.s,-1.1*d*h.s),skia.kDifference_PathOp);q and h.c.drawPath(q,fillp(sh));h.c.restore()
        return p
    def out(h,k):
        """outline of a finger in the hand's own units: one side, round the tip, back down the other"""
        J=h.J[k];W=WID[k];X=cr(J,False,9);n=len(X);g=np.gradient(X,axis=0);l=np.hypot(*g.T)+1e-9;g=g/l[:,None];N=np.c_[-g[:,1],g[:,0]];t=np.linspace(0,1,n)
        w=np.interp(t,[0,.20,.36,.70,1.],W)*.5;w=w+np.where((t>.27)&(t<.42),1.6,0)*(k!='t');A=X+N*w[:,None];B=X-N*w[:,None];a0=atan2(-N[-1][1],-N[-1][0]);r=w[-1]
        cap=[(X[-1][0]-cos(a0-q)*r*1.0+g[-1][0]*r*.18*sin(q),X[-1][1]-sin(a0-q)*r+g[-1][1]*r*.18*sin(q)) for q in np.linspace(0,pi,10)];side=g[-1][0]*(cap[4][0]-X[-1][0])+g[-1][1]*(cap[4][1]-X[-1][1])
        if side<0: cap=[(X[-1][0]-cos(a0+q)*r+g[-1][0]*r*.18*sin(q),X[-1][1]-sin(a0+q)*r+g[-1][1]*r*.18*sin(q)) for q in np.linspace(0,pi,10)]
        return A,cap,B[::-1],X,N,w
    def finger(h,k,stripe=0.,ring=0.,lo=.0):
        A,cap,B,X,N,w=h.out(k);n=len(X);O=np.array([z[:2] for z in h.T([tuple(q) for q in list(A)+cap+list(B)])]);p=h.flat(O,SK,SKD,7.)
        c=h.c;P=h.P;D=lambda i,u,e=0.:(X[i][0]+N[i][0]*w[i]*u+(X[min(n-1,i+1)][0]-X[max(0,i-1)][0])*e,X[i][1]+N[i][1]*w[i]*u+(X[min(n-1,i+1)][1]-X[max(0,i-1)][1])*e)
        c.save();c.clipPath(p,doAntiAlias=True)
        if stripe>0 and k=='r':                                   # thirty years of ring
            i,j=int(n*.175),int(n*.290);c.drawPath(topath(cr(h.T([D(i,1.2),D(i,0,-.5),D(i,-1.2),D(j,-1.2),D(j,0,-.5),D(j,1.2)]),True)),fillp(SKL,stripe))
        c.restore()
        m=int(n*lo);a=np.array(h.T([tuple(q) for q in A[m:]]));L=np.vstack([a,h.T(cap),h.T([tuple(q) for q in B[:n-m]])]);P.stroke(L,h.w*h.lw,False,(.05,.05))
        ks=((.345,.52),(.375,.40),(.665,.40)) if k!='t' else ((.40,.44),(.70,.42))
        if h.palm:                                               # the inside: a pad, two creases, no nail
            for q in((.36,.66) if k!='t' else (.40,.70)): i=int(n*q);P.line(h.T([D(i,.78),D(i,0,.35),D(i,-.78)]),h.w*.55,(.2,.25),SKF)
            i=int(n*.86);c.drawPath(topath(cr(h.T([(X[i][0]+w[i]*.62*cos(a),X[i][1]+w[i]*.80*sin(a)) for a in np.linspace(0,2*pi,10,endpoint=False)]),True)),fillp(SKL,.75));ring>0 and k=='r' and h.gold(D,int(n*.180),int(n*.285));return
        for q,r in ks: i=int(n*q);P.line(h.T([D(i,r),D(i,0,-.55),D(i,-r)]),h.w*.55,(.3,.35),SKF)
        # the nail
        i,j=int(n*.835),n-1;q=.60;tip=(X[-1][0]+(X[-1][0]-X[-3][0])*.55,X[-1][1]+(X[-1][1]-X[-3][1])*.55);Y=[D(i,q*.86,.2),D(i,0,-.35),D(i,-q*.86,.2),D(j,-q),tip,D(j,q)];X_=cr(h.T(Y),True);c.drawPath(topath(X_),fillp(SKL));P.stroke(X_,h.w*.42,True,col=SKF)
        if ring>0 and k=='r': h.gold(D,int(n*.180),int(n*.285))
    lw=1.;palm=False
    def gold(h,D,i,j):
        P=h.P;X=cr(h.T([D(i,1.22),D(i,0,-.55),D(i,-1.22),D(j,-1.22),D(j,0,-.55),D(j,1.22)]),True);h.c.drawPath(topath(X),fillp('#D9AC4E'));P.stroke(X,h.w*.8,True);m=(i+j)//2;P.line(h.T([D(m,.9),D(m,.5,-.4)]),h.w*.7,(.2,.3),'#F4DFA0');a=D(m,0,-.4);d=(D(j,0)[0]-D(i,0)[0],D(j,0)[1]-D(i,0)[1]);l=hypot(*d)+1e-9;d=(d[0]/l,d[1]/l);n=(-d[1],d[0]);q=lambda u,v:(a[0]+n[0]*u+d[0]*v,a[1]+n[1]*u+d[1]*v)
        P.shape(h.T([(*q(-13,4),0),(*q(-7,15),0),(*q(7,15),0),(*q(13,4),0),(*q(0,-17),0)]),'#8FC3CC',h.w*.7);P.line(h.T([q(-13,4),q(13,4)]),h.w*.45,(0,0))
    def tipat(h,k,u=1.): X=cr(h.J[k],False,9);return h.T([tuple(X[min(len(X)-1,int(len(X)*u))])])[0]
    def back(h):
        """the back of the hand down to the wrist"""
        E=[];E2=[]
        for k in 'prmi': J=h.J[k];a=atan2(J[1][0]-J[0][0],-(J[1][1]-J[0][1]));w=WID[k][0]*.47;q=12;b=(J[0][0]+sin(a)*q,J[0][1]-cos(a)*q);E+=[(b[0]-cos(a)*w,b[1]-sin(a)*w),(b[0]+cos(a)*w,b[1]+sin(a)*w)];E2+=[(u+sin(a)*60,v-cos(a)*60) for u,v in E[-2:]]
        a=h.p.get('arm',0.);R=lambda L:R_(L,a);lft=[*R([(-56,74),(-54,30)]),(-60,-8),(-80,-70),(-95,-130)];rgt=[(82,-168),(78,-120),(68,-60),(56,-8),*R([(52,30),(54,74)])]
        X=cr(h.T(lft+E+rgt),True);h.flat(X,SK,SKD,10.,cr(h.T(lft+E2+[(150,-150),(130,-20)]+rgt[-3:]),True));P=h.P
        L=cr(h.T(lft+[E[0]]),False);P.stroke(L,h.w*h.lw,False,(.0,.12));P.stroke(cr(h.T([E[-1]]+rgt[:2]),False),h.w*h.lw,False,(.12,.3));P.stroke(cr(h.T(rgt[-3:]),False),h.w*h.lw,False,(.0,.0))
        if h.palm:
            for L_ in([(-84,-150),(-40,-168),(10,-176),(46,-196)],[(66,-150),(14,-150),(-30,-116),(-48,-84)],[(58,-146),(18,-112),(4,-60),(8,-18)],[(-50,-6),(-10,2),(40,-4)]): P.line(h.T(L_),h.w*.62,(.25,.35),SKF)
            for k in 'imrp': J=h.J[k];c_=h.c;c_.drawPath(topath(cr(h.T([(J[0][0]*.97+15*cos(a),J[0][1]+14+9*sin(a)) for a in np.linspace(0,2*pi,9,endpoint=False)]),True)),fillp(SKL,.45))
            return
        for k in 'imrp': J=h.J[k];b=J[0];P.line(h.T([(b[0]-15,b[1]-2),(b[0]-2,b[1]-13),(b[0]+14,b[1]-3)]),h.w*.6,(.35,.35),SKF);P.line(h.T([(b[0]*.98,b[1]+20),(b[0]*.72,b[1]*.62),(b[0]*.55,b[1]*.40)]),h.w*.5,(.25,.6),SKD)
        for x,y,r in((-46,-118,8),(-28,-96,5),(6,-132,6),(28,-74,7),(-8,-58,4.5)): h.c.drawPath(topath(cr(h.T([(x+r*cos(q)*1.15,y+r*sin(q)) for q in np.linspace(0,2*pi,8,endpoint=False)]),True)),fillp(SKD,.62))
    def thumb(h):
        A,cap,B,X,N,w=h.out('t');n=len(X);k=int(n*.26);W=[(56,-4)];o1=A[n//2][0]>B[n//2][0];a,b=[tuple(q) for q in A],[tuple(q) for q in B]
        if o1: a=[tuple(q) for q in cr(W+[a[k],a[k+3]],False,8)[:16]]+a[k+3:];O=a+cap+b
        else: b=b[:n-k-3]+[tuple(q) for q in cr([b[n-k-4],b[n-k-1]]+W,False,8)[1:]];O=a+cap+b
        h.flat(np.array([z[:2] for z in h.T(O)]),SK,SKD,7.)
        D=lambda i,u,e=0.:(X[i][0]+N[i][0]*w[i]*u+(X[min(n-1,i+1)][0]-X[max(0,i-1)][0])*e,X[i][1]+N[i][1]*w[i]*u+(X[min(n-1,i+1)][1]-X[max(0,i-1)][1])*e)
        m=int(n*.40);h.P.stroke(np.array([z[:2] for z in h.T((a if o1 else a[m:])+cap+(b[:n-m] if o1 else b))]),h.w*h.lw,False,(.0,.14) if o1 else (.14,.0))
        if h.palm:
            i=int(n*.64);h.P.line(h.T([D(i,.75),D(i,0,.3),D(i,-.75)]),h.w*.55,(.2,.25),SKF);i=int(n*.86);h.c.drawPath(topath(cr(h.T([(X[i][0]+w[i]*.62*cos(q),X[i][1]+w[i]*.78*sin(q)) for q in np.linspace(0,2*pi,10,endpoint=False)]),True)),fillp(SKL,.75));return
        for q,r in((.66,.42),(.69,.34)): i=int(n*q);h.P.line(h.T([D(i,r),D(i,0,-.55),D(i,-r)]),h.w*.55,(.3,.35),SKF)
        i,j=int(n*.85),n-1;q=.62;tip=(X[-1][0]+(X[-1][0]-X[-3][0])*.5,X[-1][1]+(X[-1][1]-X[-3][1])*.5);X_=cr(h.T([D(i,q*.86,.2),D(i,0,-.35),D(i,-q*.86,.2),D(j,-q),tip,D(j,q)]),True);h.c.drawPath(topath(X_),fillp(SKL));h.P.stroke(X_,h.w*.42,True,col=SKF)
    def sleeve(h,l=1500.,flare=1.):
        a=h.p.get('arm',0.);T=lambda L:h.T(R_(L,a));P=h.P;w0,w1=86.,130.*flare;f=lambda u,v:((w0+(w1-w0)*max(0.,min(1.,v/900.))**.7)*u,40+v)
        X=cr(T([(*f(-1,0),0),f(-.4,14),f(.4,14),(*f(1,0),0),f(1.05,60),f(.98,260),f(1.03,600),(*f(1,l),0),(*f(-1,l),0),f(-1.03,560),f(-.97,240),f(-1.06,60)]),True);p=h.flat(X,PY);h.c.save();h.c.clipPath(p,doAntiAlias=True)
        for q in(-.80,-.46,-.12,.22,.56,.90): P.fill(T([(*f(q-.075,-6),0),f(q-.06,200),f(q-.08,520),(*f(q-.075,l+9),0),(*f(q+.055,l+9),0),f(q+.07,520),f(q+.05,200),(*f(q+.055,-6),0)]),PYS)
        q=skia.Op(p,shift(p,-15*h.s,-16*h.s),skia.kDifference_PathOp);q and h.c.drawPath(q,fillp('#2F2B3E',.30));P.fill(T([(*f(-1.2,-9),0),f(-.4,8),f(.4,8),(*f(1.2,-9),0),(*f(1.2,34),0),f(.4,52),f(-.4,52),(*f(-1.2,34),0)]),'#7C3F42');h.c.restore()
        P.stroke(X,h.w*h.lw,True);P.line(T([f(-1.02,38),f(-.4,55),f(.4,55),f(1.02,38)]),h.w*.7,(0,0))
        for q in([f(-.96,130),f(-.5,170),f(-.2,164)],[f(.98,210),f(.6,262),f(.36,262)],[f(-.95,330),f(-.62,380),f(-.40,384)]): P.line(T(q),h.w*.75,(.2,.6))
    def draw(h,order='prmi',stripe=0.,ring=0.,obj=None,sleeve=True):
        for k in order: h.finger(k,stripe,ring)
        obj and obj();h.back();h.thumb();sleeve and h.sleeve();return h
DOWN=2.62                                                        # turn that brings the meeting point of the tips right under the wrist
def handdown(c,x,y,s=1.,pinch=1.,stripe=1.,w=4.8,obj=None,ring=0.,tilt=0.):
    """his left hand from above. obj() draws what he holds, between finger and thumb. tilt turns it around the tips"""
    q={**pinch_(pinch),'arm':.40-tilt*.6};return Hand(c,x,y,s,DOWN+tilt,q,1,w,PQ).draw(stripe=stripe,ring=ring,obj=obj)
def looseband(c,x,y,s,w,front):
    """the ring seen from the edge, on its way along the finger"""
    P=Pen(c,w);R=np.linspace(-pi/2,pi/2,14) if front else np.linspace(pi/2,3*pi/2,14);X=np.array([(x-9*s*cos(t)*1.,y+30*s*sin(t)) for t in R]);P.stroke(X,11*s+w*1.3,False);P.stroke(X,11*s,False,col='#D9AC4E' if front else '#A67E38')
    if front: P.stroke(X[3:8]+np.array([-2*s,0]),2.6*s,False,(.2,.3),col='#F4DFA0');P.shape([(x-5*s,y-13*s,0),(x+6*s,y-7*s,0),(x+6*s,y+7*s,0),(x-5*s,y+13*s,0),(x-26*s,y,0)],'#8FC3CC',w*.7);P.line([(x-5*s,y-13*s),(x-5*s,y+13*s)],w*.45,(0,0))
RP=(-37,-250)                                                    # the stripe on the ring finger, in the hand's own units
def ringon(c,x,y,s=2.,u=0.,w=5.6):
    """u .0-.42 the ring comes and slides over the finger, .42-.55 he lets go, .55-1 the other hand is laid over it"""
    a=pi/2+.10-.03*sin(min(1,u/.42)*pi);k=ez('io',u/.42);on=u>=.42;gone=ez('io',(u-.55)/.45);L=Hand(c,x,y,s,a,mixv(GIVE,{**REST,'r':(-.05,.0,.0,1.),'i':(.10,.10,.06,.94)},gone),1,w,RP)
    q=1-k;d=(cos(a-pi/2-.10),sin(a-pi/2-.10));far=250.*q;bx,by=x+d[0]*far*s,y+d[1]*far*s-26*q*q*s
    if on: L.draw('imrp'[::-1],stripe=0.,ring=1.)
    else:
        L.sleeve();[L.finger(f) for f in 'p'];looseband(c,bx,by,s,w,False);L.finger('r',stripe=1.);looseband(c,bx,by,s,w,True);[L.finger(f) for f in 'mi'];L.back();L.thumb();L.sleeve()
    # the right hand: brings it, opens, and goes. What stays is one hand, lying flat, with a ring on it
    o=ez('io',(u-.42)/.10);z=max(0.,(u-.55)/.45);z=z*z*(2.2-1.2*z)
    if z<.98: p=tongs(o);p['arm']=.12;px,py=(bx,by) if not on else (x+(80*o+560*z)*s,y+(-10*o-250*z)*s);Hand(c,px,py,s*1.02,-pi/2-.16+.30*z,p,-1,w,TG).draw()
    return L
def pat(c,x,y,s=1.,u=1.,w=4.8,ring=1.):
    """his left hand from the upper right, lying down on a hood whose top is at (x,y). Two pats: u 0 1 .55 1 .55 1"""
    lift=1-u;px,py=x+70*lift*s,y-250*lift*s;q=mixv({**FLAT,'t':(.34,-.16,-.05,.80),'arm':.24},{**REST,'t':(.30,-.16,-.05,.78),'arm':.36},u);R=(620-330*u)*s
    def warp(X,Y):
        X-=px;v=(Y-py)*.80;f=-X-20*s
        if f<=0: return X+px,v+py+.10*max(0.,X-60*s)
        q=min(1.35,f/R);return -20*s-R*sin(q)-(f-R*q)*cos(q)+v*sin(q)+px,R*(1-cos(q))+(f-R*q)*sin(q)+v*cos(q)+py
    h=Hand(c,px+36*s,py-12*s,s,-pi/2-.10-.20*lift,q,1,w,(-10,-150),warp);h.thumb();[h.finger(j,0.,ring) for j in 'imrp'];h.back();h.sleeve()
    return h
HANG=dict(i=(.16,.10,.10,.93),m=(.03,.08,.08,.93),r=(-.10,.05,.05,.94),p=(-.26,.02,.04,.92),arm=-.12)
HOLD=dict(i=reach('i',(PQ[0]-8,PQ[1]-20),.96,.75,((-.9,.9),(0.,1.7))),m=(.12,.22,.18,.86),r=(-.02,.20,.18,.88),p=(-.18,.18,.16,.86),t=reach('t',(PQ[0]-6,PQ[1]+16),1.,.6,((.0,1.5),(-1.1,-.02))),arm=-.12)
def rub(c,x,y,s=1.,u=0.,w=4.8,obj=None):
    """his left hand hangs down, we see the palm. (x,y) = where thumb and first finger hold something.
    u 0-.16 holds it, .16-.30 the thumb lets go (what obj() draws has to fall from RUBGO on), .30-.80 strokes twice over the stripe, .80-1 stays there"""
    g=ez('io',(u-RUBGO)/.16);q=0. if u<.32 else 1. if u>.80 else (u-.32)/.48;st=sin(q*4*pi)*(1-q**3);roll=.10*st*g
    tgt=(-38+36*st,-232+4*st);p=mixv(HOLD,{**HANG,'t':reach('t',tgt,1.02,.7,TSP)},g)
    if 0<g<1: p['t']=reach('t',((PQ[0]-6)*(1-g)+tgt[0]*g+26*sin(pi*g),(PQ[1]+16)*(1-g)+tgt[1]*g+34*sin(pi*g)),1.02,.7,TSP)
    a=p['r'];p['r']=(a[0]+.05*st*g,a[1]+.10*g*abs(st),a[2]+.10*g*abs(st),a[3])
    at=PQ;h=Hand(c,x,y,s,-(pi-.50)+.46*g*0+roll*.3,p,-1,w,at);h.palm=True
    for k in 'prm': h.finger(k,1.)
    obj and u<RUBGO and obj();h.finger('i',1.);h.back();h.sleeve();h.thumb();return h
RUBGO=.16;TSP=((-.3,1.7),(-1.5,-.02))                       # the thumb only ever bends one way
# ------------------------------------------------------------------ the slippers
HALT=404.
STRIDE=1000.                                                     # so far he comes in one full step 0..1, times s: then no foot slips
def slipper(c,x,y,s,a=0.,w=4.8,dark=0.,squash=0.):
    """one slipper from the side, toe to the right, the sole on y at x"""
    P=Pen(c,w,None,5);T=lambda L:R_(L,a,x,y,s);D=lambda h:mix(h,'#241A24',dark) if dark else h
    P.shape(T([(-292,-2,0),(-306,-26),(-290,-44,0),(300,-44,0),(324,-30),(312,-4),(120,0),(-60,-3)]),D('#4A3A38'))
    U=[(-296,-36,0),(-306,-96),(-292,-168),(-268,-196,0),(-190,-172),(-110,-164),(-30,-184),(24,-216,0),(104,-206),(196,-178),(272,-134),(318,-84),(318,-36,0)]
    X=P.pts(T(U));p=topath(X);c.drawPath(p,fillp(D(FE)));c.save();c.clipPath(p,doAntiAlias=True)
    for i in range(7): q=-270+i*92;P.fill(T([(q,-240),(q+16,-120),(q+30,0),(q+66,0),(q+54,-120),(q+36,-240)]),D(FEC),.86)
    for i,yy in enumerate((-150,-84)): P.fill(T([(-330,yy+4),(-100,yy+22),(120,yy-14),(340,yy+54+i*8),(340,yy+80+i*8),(120,yy+12),(-100,yy+48),(-330,yy+32)]),D('#4E2A2C'),.62)
    q=skia.Op(p,shift(p,-20*s,-26*s),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#241420',.36));c.restore();P.stroke(X,w,True)
    # a patch at the toe, sewn on with yellow thread
    P.shape(T([(206,-128,0),(268,-104,0),(262,-52,0),(196,-66,0)]),D('#6E6A72'),w*.8)
    for u,v,e in((214,-126,.3),(238,-116,.3),(262,-92,1.8),(262,-66,1.8),(236,-58,.2),(210,-64,.2),(202,-84,1.7),(206,-108,1.7)): P.stroke(np.array([z[:2] for z in T([(u-9*sin(e),v-9*cos(e)),(u+9*sin(e),v+9*cos(e))])]),w*.62,False,(.0,.0),D('#CFA04C'))
    return T,P,D
def wool(P,T,D,w):
    R=random.Random(4);E=[(-274,-190),(-236,-178),(-196,-168),(-154,-162),(-112,-160),(-70,-168),(-30,-182),(6,-202),(30,-216)];O=[];n=len(E)
    for i,(u,v) in enumerate(E): e=R.uniform(0,7);O+=[(u-19,v-9,0),(u-11,v-20-e),(u+8,v-20-e)]
    O+=[(44,-222)]
    for i,(u,v) in enumerate(E[::-1]): e=R.uniform(0,8);O+=[(u+19,v+7,0),(u+10,v+21+e),(u-9,v+20+e)]
    P.shape(T(O),D(WO),w*.85);[P.line(T([(u-9,v-5),(u+1,v+5),(u+11,v-3)]),w*.5,(.3,.4),D('#6E6870')) for u,v in E[1::2]]
def leg(c,A,K,Q,s,w,dark=0.,hem=0.):
    """striped trouser leg: A = ankle, K = knee, Q = hip, all in the picture's own units"""
    P=Pen(c,w,None,9);D=lambda h:mix(h,'#241A24',dark) if dark else h;X=cr([A,K,Q],False,16);t=np.linspace(0,1,len(X));g=np.gradient(X,axis=0);g/=np.hypot(*g.T)[:,None]+1e-9;N=np.c_[-g[:,1],g[:,0]]
    W=np.interp(t,[0,.06,.3,.6,1.],[134,128,122,142,166])*s*(1+.05*np.sin(t*17+hem));E=lambda u:X+N*(W*u)[:,None];O=np.vstack([E(1.),E(-1.)[::-1]]);h0=np.array([X[0]+N[0]*W[0]*u-g[0]*(18*s*(1-u*u)) for u in np.linspace(-1,1,9)]);O=np.vstack([h0[1:-1],O]);p=topath(O);c.drawPath(p,fillp(D(PY)));c.save();c.clipPath(p,doAntiAlias=True)
    for u in(-.80,-.46,-.12,.22,.56,.90): c.drawPath(topath(np.vstack([E(u-.075)-g*30*s*(t<.02)[:,None],(E(u+.055)-g*30*s*(t<.02)[:,None])[::-1]])),fillp(D(PYS)))
    q=skia.Op(p,shift(p,-26*s,-14*s),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#2F2B3E',.30));c.restore();P.stroke(O,w,True)
    m=lambda i,u:X[i]+N[i]*W[i]*u;P.line([m(1,-.98),m(1,0)-g[1]*16*s,m(1,.98)],w*.6,(0,0),D(PYD))
    for i,u,v,k in((4,-.98,-.35,2),(6,.98,.4,2),(10,-.98,-.45,2),(13,.97,.5,2)): P.line([m(i,u),m(i+k,(u+v)/2),m(i+k,v)],w*.75,(.15,.6))
def foot(c,x,y,s,a,hip,w,dark=0.,seed=0.,kn=0.):
    """slipper, ankle and leg. (x,y) = middle of the sole"""
    P=Pen(c,w,None,2);D=lambda h:mix(h,'#241A24',dark) if dark else h;an=R_([(-150,-300)],a*.72,x,y,s)[0];in_=R_([(-140,-150)],a,x,y,s)[0]
    # behind the ankle: the inside of the slipper
    P.shape(R_([(-268,-196),(-150,-206),(24,-216),(0,-150),(-120,-120),(-260,-150)],a,x,y,s),D(FED),w*.8);P.tube([in_,((in_[0]+an[0])/2+3*s,(in_[1]+an[1])/2),(an[0],an[1]-30*s)],np.array([120,92,96])*s,D(SK),w*.9,(False,False));bx,by=(in_[0]*.45+an[0]*.55,in_[1]*.45+an[1]*.55);P.line([(bx-14*s,by-10*s),(bx+8*s,by-16*s),(bx+20*s,by+6*s)],w*.6,(.3,.4),D(SKF))
    T,P2,D2=slipper(c,x,y,s,a,w,dark);wool(P2,T,D2,w);kx,ky=(an[0]+hip[0])/2+(90+kn)*s,(an[1]+hip[1])/2;leg(c,an,(kx,ky),hip,s,w,dark,seed)
def slippers(c,x,y,s=1.,step=0.,scratch=0.,halt=0.,w=4.8,sh='#1C1012'):
    """step: 0..1 is a left and a right, x has to move by STRIDE*s*step in the same time, then nothing slips. It can run on past 1.
    halt: he stops. Let step run to .70 (or 1.70 ...), then halt 0..1 while x moves on by HALT*s; after that step=0, halt=0 is the same picture
    scratch: 0..1 is the whole business: the near foot goes up, rubs the other ankle three times, comes down again (about 50 frames)"""
    def f(p):
        """one foot: offset, height, tilt"""
        p%=1.
        if p<.60: u=p/.60;return 300-600*u,0.,.0+.34*max(0.,(u-.72)/.28)**1.5,u
        u=(p-.60)/.40;return -300+600*ez('io',u),96*max(0.,sin(pi*u))**.9,(.34+.24*sin(pi*min(1.,u*1.7)))*(1-ez('io',u/.62)) if u<.62 else -.20*sin(pi*(u-.62)/.38),0.
    moving=(step%1.)>1e-6;hp=(x+10*s,y-1500*s);sc=scratch if 0<scratch<1 else 0.
    if halt>0:
        b=404*halt;u=max(0.,(halt-.18)/.82);N=(300-b,0.,0.,0.);F=(-200+(700)*ez('io',u)-b,70*max(0.,sin(pi*u))**.9,(.34*max(0.,(.8333+.92*halt-.72)/.28)**1.5 if u<=0 else (.34+.14*sin(pi*min(1.,u*1.7)))*(1-ez('io',u/.62)) if u<.62 else 0.),0.)
    elif moving: N,F=f(step+.30),f(step+.80)
    else: N,F=(-104,0.,0.,0.),(96,0.,0.,0.)
    up=ez('io',sc/.2) if sc<.2 else 1-ez('io',(sc-.8)/.2) if sc>.8 else 1.
    if sc: rub=sin((sc-.2)/.6*6*pi) if .2<sc<.8 else 0.;F=(96+6*rub*up,0.,.0,0.);N=(-104-150*up-6*rub,(362+34*rub)*up,1.18*up+.05*rub,0.)
    for q,b in((F,.72),(N,1.)):
        k=max(0.,1-q[1]/260.);c.drawPath(topath(cr([(x+q[0]*s+310*s*cos(t)*(.75+.25*k),y+4*s+15*s*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)],True)),fillp(sh,.42*b*(.35+.65*k)))
    def one(q,dk,off,sd):
        a=q[2];X=x+q[0]*s;Y=y-q[1]*s-off*s
        if not sc and abs(a)>1e-4: tx=(312 if a>0 else -296)*s;X+=tx-tx*cos(a);Y-=tx*sin(a)                 # heel or toe comes up, the other end stays on the floor
        if sc and a>0: Y=min(Y,y-(318*sin(a)+6*up)*s)
        foot(c,X,Y,s,a,(hp[0]+(60 if dk else -40)*s,hp[1]),w,dk,sd,40*(q[1]/96.) if not sc else (330*up if not dk else 0))
    one(F,.30,14.,2.);one(N,0.,0.,0.)
# ------------------------------------------------------------------ sheet
def board(bg='#4A4760',fl='#5B5468',floor=None):
    fr=Frame(bg);c=fr.c
    if floor: c.drawRect(skia.Rect(0,floor,1920,1080),fillp(fl))
    return fr,c
def crumb(c,x,y,s=1.):
    """the cookie: nine chips, always the same nine. (x,y+40*s) is its middle, 62*s its radius"""
    X0,Y0,r=x,y+40*s,62*s;w=4.4;P=Pen(c,w);X=P.pts([(X0+r*(1+.035*sin(t*5+1)+.02*sin(t*9))*cos(t),Y0+r*(1+.03*cos(t*4)+.02*sin(t*7))*sin(t)) for t in np.linspace(0,2*pi,24,endpoint=False)]);B=topath(X);c.drawPath(B,fillp('#C08B4F'));q=skia.Op(B,shift(B,-.13*r,-.13*r),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#94643A'));q=skia.Op(B,shift(B,.03*r,.04*r),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#DDB079',.8));P.stroke(X,None,True)
    for i,(u,v) in enumerate(((-.42,-.50),(.10,-.62),(.55,-.34),(-.66,-.02),(-.12,-.10),(.40,.12),(-.44,.46),(.06,.42),(.56,.56))): a=i*1.3;P.shape([(X0+u*r+r*.115*cos(t+a)*(1+.15*sin(2*t)),Y0+v*r+r*.10*sin(t+a)) for t in np.linspace(0,2*pi,7,endpoint=False)],'#5A3A2C',min(3.4,max(1.6,r*.035)))
def test(z=0):
    """everything in twenty pictures"""
    f=[]
    for a in(.0,.36,.46,.62): f.append(lambda c,a=a:slippers(c,960,850,1.,a))
    for a,b in((.08,0),(.25,0),(.35,0),(0,.5)): f.append(lambda c,a=a,b=b:slippers(c,960,850,1.,0.,a,b))
    for p in(0.,.4,1.): f.append(lambda c,p=p:handdown(c,960,800,1.5,p,1.,obj=(lambda:crumb(c,960,800,1.1)) if p>.3 else None))
    f.append(lambda c:handdown(c,960,800,1.5,1.,0.,ring=1.))
    for u in(0.,.25,.41,.52,.68,1.): f.append(lambda c,u=u:ringon(c,960,560,1.9,u))
    hood=lambda c:Pen(c,4.8).shape([(400,1100),(430,760),(700,620),(960,600),(1240,640),(1480,800),(1500,1100)],'#4F8A8B')
    for u in(0.3,1.): f.append(lambda c,u=u:(hood(c),pat(c,960,612,1.8,u)))
    out=[]
    for i,g in enumerate(f): fr,c=board(floor=760 if i<8 else None);g(c);out.append(fr.arr())
    return out
if __name__=='__main__': sheet(test(),sys.argv[1] if len(sys.argv)>1 else 'human.png',4,640)
