"""MOTE, the little one: a pinch of lint that grew around the brass button. The button is the face, its two holes are the eyes. No mouth. One tuft for an ear.
Ground at y=0, about 74 high. mote(c,x,y,s,w,flip,seed, sx,sy,bend,lean,up,rot, tuft=(angle,bend,length), eye=(open,open), slant=(l,r), look=(x,y), tilt=button turned, fN,fF feet, hN,hF or None, shine, gone=0..1 falls apart)"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from fluff2 import *
BR_,BRL,BRD='#C99B45','#EBC977','#8E6528'
MB=dict(sx=1.,sy=1.,bend=0.,lean=0.,up=0.,rot=0.,tuft=(.25,.7,1.),eye=(1.,1.),slant=(0.,0.),look=(0.,0.),tilt=0.,bx=5.,by=-39.,fN=(-13,0),fF=(17,-1),hN=None,hF=None,sway=0.,puff=0.,button=True,heap=0.)
def mbody(sway,seed,puff=0.):
    V=[-104,-70,-24,2,50,74,122,146,196,218];B=[.10,.21,.08,.17,.07,.12,.09,.22,.10,.24];O=[]
    q=lambda a,r:(33*(1+.10*puff)*r*cos(math.radians(a)),-36+34*(1+.10*puff)*r*sin(math.radians(a)))
    for i,a in enumerate(V):
        b=V[(i+1)%len(V)]+(360 if i==len(V)-1 else 0);h=B[i]*(1+.22*sin(seed*2.1+i*1.7));d=b-a;O+=[(*q(a,.98),0),q(a+d*.22,1+h*.7),q(a+d*.52+sway*5,1+h),q(a+d*.82,1+h*.6)]
        if i in(1,4,6,8): O[-1:]=[(*q(b+(4 if i>4 else -9)+sway*6,(1.30,1.24,1.34,1.42)[(1,4,6,8).index(i)]),0),(*q(b-3,1.0),0)]
    return O
def button(P,x,y,r,a=0.,eye=None,slant=(0,0),look=(0,0),w=None,flat=1.):
    """a turned brass button; eye=None: plain button with two holes"""
    w=w or P.w;ca,sa=cos(a),sin(a);T=lambda L:[(x+(q[0]*ca-q[1]*flat*sa)*r,y+(q[0]*sa+q[1]*flat*ca)*r,*q[2:]) for q in L];E=lambda X,Y,rx,ry,n=14:[(X+rx*cos(t),Y+ry*sin(t)) for t in np.linspace(0,2*pi,n,endpoint=False)]
    O=P.shape(T(E(0,0,1,1)),BR_,w);P.clip(O,lambda:(P.fill(T(E(.16,.20,1.02,1.02)),BRD),P.fill(T(E(-.07,-.09,.96,.96)),BR_)));P.stroke(P.pts(T(E(0,.01,.72,.72)),True),w*.62,True,col=BRD)
    for i,X in enumerate((-.26,.27)):
        o=1. if eye is None else eye[i];s_=0 if eye is None else slant[i];lx,ly=look
        if o<.16: P.stroke(P.pts(T([(X-.17+lx*.10,.02+s_*-.16+ly*.1),(X+lx*.10,-.05+ly*.1),(X+.17+lx*.10,.02+s_*.16+ly*.1)]),False),w*1.0,False,(.1,.1));continue
        H=P.fill(T(E(X+lx*.10,.0+ly*.12,.145 if eye else .12,(.25 if eye else .12)*min(1.35,o))),INK)
        if eye and s_: P.fill(T([(X-.30,-.60,0),(X+.30,-.60,0),(X+.30,-.10+s_*.30-.12*(1-abs(s_)),0),(X-.30,-.10-s_*.30-.12*(1-abs(s_)),0)]),BR_)
    return O
KK=5.
T4=lambda X:np.asarray(X)*KK
def puddle(c,x,y,s,w,flip,p):
    """what is left of it: flat, soft, two small feet, an ear that has given up. The button lies on top, or nothing does"""
    from special import lint;c.save();c.translate(x,y);c.scale(s*flip,s);c.scale(1.,min(1.5,1+1.3*(1-min(1.,p['heap']))));P=Pen(c,w/s*.92,None,3);b=.6*sin(p.get('sway',0.))
    P.shape([(20,-14),(38,-24-b),(60,-20),(76,-8),(84,1,0),(64,-2),(42,-5),(24,-4)],FU);P.fill([(32,-14),(44,-18),(60,-14),(72,-5),(56,-6),(40,-8)],PK)
    for X,m in((-26,-1),(20,1)): P.shape([(X-9,1),(X-11,-6),(X-2,-11),(X+9,-9),(X+13,-3),(X+8,2)],LI,P.w*.85)
    B=P.shape(lint([(-52,-1),(-50,-11),(-34,-19),(-10,-24),(16,-23),(36,-17),(48,-8),(46,0),(16,-3),(-22,-3)],12,5,((3,5),(7,6)),.24),FU);formshade(c,B,flip,.9,9,7,True,2.6);P.stroke(B,None,True);[P.line(L,P.w*.75,(.45,.55)) for L in([(-38,-12),(-32,-10),(-30,-5)],[(30,-14),(36,-11),(37,-6)])]
    if p['button']: button(P,-2,-17,17.5,p['tilt'],p['eye'],p['slant'],p['look'],w=P.w,flat=.62)
    else: P.fill([(-2+12*cos(v),-14+5*sin(v)) for v in np.linspace(0,2*pi,12,endpoint=False)],FUD);[P.line([(-2+a_,-14+b_),(-2+a_*.3,-14+b_*.3)],P.w*.6,(.1,.5)) for a_,b_ in((-9,-3),(9,-2),(5,4),(-6,4))]
    c.restore();return lambda X,Y:(X,Y*.35)
def mote(c,x,y,s=1.,w=4.,flip=1,seed=0,**k):
    if k.get('heap',0.)>.80: return puddle(c,x,y-k.get('up',0.)*s,s,w,flip,{**MB,**k})
    p={**MB,**k};c.save();c.translate(x,y-p['up']*s);c.rotate(math.degrees(p['rot']));c.scale(s*flip/KK,s/KK);B0=bender(p['bend'],74.,0.,p['sx'],p['sy'],-.06,p['lean']);hp=p['heap'];W0=B0 if hp<=0 else (lambda X:(lambda Y:np.c_[Y[:,0]*(1+hp*(.55-1.25*np.clip(-Y[:,1]/34.,0,1.05))),Y[:,1]*(1+.30*hp*np.sin(Y[:,0]*.085+1.))])(B0(X)));W=lambda X:W0(X)*KK;P=Pen(c,w/s*KK,W,seed);at=lambda X,Y:tuple(W0(np.array([[X,Y]],float))[0])
    def ft(f): P.warp=T4;P.shape([(f[0]-10,f[1]-9),(f[0]-2,f[1]-13),(f[0]+10,f[1]-9),(f[0]+15,f[1]-3),(f[0]+7,f[1]+1),(f[0]-8,f[1]+1)],LI,P.w*.9);P.warp=W
    ft(p['fF']);ft(p['fN'])
    a,b,l=p['tuft'];n=5;X,Y=0,-66;an=a-pi/2;S=[]                                                   # the tuft: like his ears, but it has only just learned it
    for i in range(n+1): S.append((X,Y,an));X+=cos(an)*9.*l;Y+=sin(an)*9.*l;an+=b*(.3+1.5*i/n)/n*1.6
    wd=[5,8.5,10,8.5,6,2];P.shape([(q[0]+sin(q[2])*v,q[1]-cos(q[2])*v) for q,v in zip(S,wd)]+[(S[-1][0]+cos(an)*7,S[-1][1]+sin(an)*7,0)]+[(q[0]-sin(q[2])*v,q[1]+cos(q[2])*v) for q,v in list(zip(S,wd))[::-1]],FU);P.fill([(q[0]+sin(q[2])*(v*.5-1),q[1]-cos(q[2])*(v*.5-1)) for q,v in zip(S[1:],wd[1:])]+[(q[0]-sin(q[2])*(v*.5+1),q[1]+cos(q[2])*(v*.5+1)) for q,v in list(zip(S[1:],wd[1:]))[::-1]],PK)
    B=P.shape(mbody(p['sway'],seed,p['puff']),FU);formshade(c,B,flip,.9,11*KK,10*KK,True,2.6*KK);P.stroke(B,None,True)
    [P.line(L,P.w*.75,(.45,.55)) for L in([(-25,-52),(-20,-47),(-19,-40)],[(-24,-26),(-17,-24),(-13,-18)],[(20,-14),(14,-12),(11,-7)])]
    if p['button']: q=at(p['bx'],p['by']);P.warp=T4;button(P,q[0],q[1],20.5,p['tilt'],p['eye'],p['slant'],p['look']);P.warp=W
    for h,S_ in((p['hN'],(-24,-32)),(p['hF'],(28,-32))):
        if h: q=at(*S_);P.warp=T4;P.tube([q,((q[0]+h[0])/2,(q[1]+h[1])/2+3),h[:2]],(9.5*KK,8.5*KK,8*KK),FU,P.w*.85,ends=(False,False));dx,dy=h[0]-q[0],h[1]-q[1];l_=hypot(dx,dy)+1e-6;ux,uy=dx/l_,dy/l_;m=1 if S_[0]>0 else -1;P.shape([(h[0]+(a_*ux-b_*uy*m)*1.0,h[1]+(a_*uy+b_*ux*m)*1.0,*z_) for a_,b_,*z_ in((-3,-4.6),(2,-6),(7,-11),(11,-8),(9,-3,0),(13,0),(11,6),(4,7),(-3,4.6))],FU,P.w*.85);P.warp=W
    c.restore();return at
if __name__=='__main__':
    PO=[dict(),dict(eye=(1.2,1.2),look=(-.6,-.5),tuft=(-.05,.1,1.25),sy=1.08,sx=.95),dict(eye=(.1,.1),tuft=(.5,1.5,1.),sy=.92,sx=1.05,hN=(-30,-8),hF=(32,-8)),
        dict(eye=(1.,1.),slant=(.9,-.9),tuft=(-.5,-.6,1.2),puff=1.6,lean=.12,hN=(-44,-50),hF=(48,-52)),dict(lean=.42,bend=.35,rot=.28,eye=(1.1,1.1),look=(.5,.4),tuft=(1.0,.6,1.1),fN=(-22,-6),fF=(8,2),hN=(-40,-20),hF=(44,-12)),dict(button=False,sy=.80,sx=1.14,tuft=(.9,1.6,.9))]
    F=[]
    for i,q in enumerate(PO): fr=Frame('#6E5560');fr.c.drawPath(circle(980,900,330,40),fillp('#4A3643'));mote(fr.c,960,900,8.,6.5,seed=i,**q);F.append(fr.arr())
    sheet(F,'mote.png',3,640)
