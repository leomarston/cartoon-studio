"""New drawings for the moments that count, each made for one shot. By B.
dead(t): c3 from the floor, two who aren't there, and between them and the wall the slippers go by.
python3 closeups.py dead 0,7,16,22,25,34"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from ink import *
from fluff2 import FU,FUD,LI,PK,PKD,CA,CAL,WH,MO as MOU,TO,hand,arm,foot as paw
from set2 import WARM,vignette
from fx2 import dash,puff,twinkle,streak
import human as HU
SHD,RIM='#8C7CB4','#C6B8E0'                                    # his side away from the light, and the edge towards it
def lobed(L,h=.16,k=1.):
    """an outline out of his own soft lobes: L = the corners between them, going round clockwise. (x,y,h) for a lobe of its own height, h<0 a wisp"""
    n=len(L);O=[]
    for i in range(n):
        a,b=np.array(L[i][:2],float),np.array(L[(i+1)%n][:2],float);d=b-a;l=math.hypot(*d);nn=np.array([d[1],-d[0]])/(l+1e-6);q=L[i][2] if len(L[i])>2 else h;f=lambda u,v:tuple(a+d*u+nn*l*v*k)
        if q>=0: O+=[(*a,0),f(.20,q*.66),f(.50,q),f(.82,q*.68)]
        else: O+=[(*a,0),f(.25,-q*.35),f(.62,-q*.45),(*f(1.02,-q),0),f(.93,-q*.25)]
    return O
def lit(c,X,d=(-26,-20),rim=(5,7),k=1.):
    """two flat tones on a closed shape: what is turned away from the light, and a thin bright edge. Light from the upper left"""
    B=topath(np.asarray(X)[:,:2]);q=skia.Op(B,shift(B,*d),skia.kDifference_PathOp);q and c.drawPath(q,fillp(SHD,.62*k));q=skia.Op(B,shift(B,*rim),skia.kDifference_PathOp);q and c.drawPath(q,fillp(RIM,.8*k))
def fur(P,c,L,h=.16,col=FU,w=None,**k): X=P.pts(lobed(L,h));c.drawPath(topath(X),fillp(col));lit(c,X,**k);P.stroke(X,w,True);return X
def tick(P,x,y,s=1.,a=0.): ca,sa=cos(a)*s,sin(a)*s;P.line([(x+u*ca-v*sa,y+u*sa+v*ca) for u,v in((-14,-9),(0,0),(3,15))],P.w*.8,(.45,.55))
def muzzle(P,c,x,y,s,sq=1.,tongue=0.,teeth=True,grin=0.):
    """nose and two cushions from the front, s = size, sq = how squashed"""
    T=lambda L:[(x+q[0]*s,y+q[1]*s*sq,*q[2:]) for q in L]
    if tongue: P.shape(T([(-14,30),(18,30),(26,58),(30,78+30*tongue),(8,92+34*tongue),(-16,80+30*tongue),(-20,54)]),TO);P.line(T([(4,40),(8,64),(8,76+24*tongue)]),P.w*.7,(.1,.5),'#A23A50')
    if teeth: [P.shape(T(L),WH,P.w*.8) for L in([(-17,24),(-20,50),(-8,55),(0,52,0),(0,24)],[(1,24),(1,52,0),(10,55),(19,50),(18,24)])]
    for sg in(-1,1): X=P.shape(T([(0,-6),(sg*26,-22),(sg*62,-18),(sg*78,4),(sg*68,28),(sg*34,38),(sg*6,24)]),LI)
    P.fill(T([(-16,-10),(16,-10),(14,18),(-14,18)]),LI);P.line(T([(0,-4),(0,24)]),P.w*.8,(.1,.1));[P.fill(T([(sg*a+3*cos(t),b+3*sin(t)) for t in np.linspace(0,2*pi,7,endpoint=False)]),FUD) for sg in(-1,1) for a,b in((34,-2),(48,8),(32,14))]
    P.shape(T([(-26,-30),(-10,-37),(12,-37),(27,-29),(14,-10),(0,-3),(-15,-11)]),PKD);P.line(T([(-12,-30),(2,-32)]),P.w*.8,(.4,.4),'#8E7AA8')
def lid(P,x,y,rx,o=0.,look=(0,0),ry=None,a=0.):
    """an eye from close. o 0 shut (a soft line) .. 1 open"""
    ry=ry or rx*1.25;R=lambda u,v:(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
    if o<=.02: P.line([R(-rx,-2),R(-rx*.45,rx*.24),R(rx*.3,rx*.26),R(rx,-4)],P.w*1.35,(.2,.2));P.line([R(-rx*.4,rx*.52),R(rx*.1,rx*.60),R(rx*.5,rx*.46)],P.w*.7,(.5,.5));return
    h=ry*o;X=P.shape([R(rx*cos(t)*(1.),h*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)],WH);P.clip(X,lambda:P.fill([R(look[0]*rx*.55+rx*.30*cos(t),look[1]*h*.4+rx*.40*sin(t)) for t in np.linspace(0,2*pi,14,endpoint=False)],INK))
def cookie(c,x,y,r,rot=0.,w=6.,flat=1.):
    """the cookie with nine chips, as it stands beside his bed"""
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(1,flat);P=Pen(c,w);O=[(r*(1+.035*sin(t*5+1)+.02*sin(t*9))*cos(t),r*(1+.03*cos(t*4)+.02*sin(t*7))*sin(t)) for t in np.linspace(0,2*pi,26,endpoint=False)];X=P.pts(O);B=topath(X);c.drawPath(B,fillp('#C08B4F'));q=skia.Op(B,shift(B,-.13*r,-.13*r),skia.kDifference_PathOp);c.drawPath(q,fillp('#94643A'));q=skia.Op(B,shift(B,.03*r,.04*r),skia.kDifference_PathOp);c.drawPath(q,fillp('#DDB079',.8));P.stroke(X,None,True)
    for i,(u,v) in enumerate(((-.42,-.50),(.10,-.62),(.55,-.34),(-.66,-.02),(-.12,-.10),(.40,.12),(-.44,.46),(.06,.42),(.56,.56))): a=i*1.3;P.shape([(u*r+r*.115*cos(t+a)*(1+.15*sin(2*t)),v*r+r*.10*sin(t+a)) for t in np.linspace(0,2*pi,8,endpoint=False)],'#5A3A2C',w*.7)
    [P.line([(u*r,v*r),((u+.05)*r,(v+.03)*r),((u+.07)*r,(v+.10)*r)],w*.55,(.3,.5),'#94643A') for u,v in((-.2,-.4),(.3,-.15),(-.35,.18),(.25,.7),(.72,.1))];c.restore()
# ------------------------------------------------------------------ c3, from the floor
def lowroom(c,vx=980.,hz=560.,seed=2):
    """the room when the camera lies on the boards"""
    c.drawRect(skia.Rect(-60,-60,1980,1140),fillp(WARM.wall))
    for i in range(9): c.drawRect(skia.Rect(-80+i*460,-60,150+i*460,470),fillp(WARM.wall2,.6))
    for i in range(10):
        for j in range(2): x,y=35+i*230,(60 if i%2 else 210)+j*300;c.drawPath(topath(cr([(x,y-40),(x+20,y-12),(x+10,y+18),(x-10,y+18),(x-20,y-12)],True)),fillp(WARM.motif,.7));c.drawRect(skia.Rect(x-3,y+16,x+3,y+66),fillp(WARM.motif,.7))
    c.drawPath(topath(np.array([(620,-60),(1010,-60),(850,360),(460,360)],float)),fillp(WARM.lit,.9));c.drawPath(topath(np.array([(1080,-60),(1440,-60),(1280,360),(920,360)],float)),fillp(WARM.lit,.9))
    c.drawRect(skia.Rect(-60,430,1980,hz+76),fillp(WARM.base));c.drawRect(skia.Rect(-60,430,1980,448),fillp('#5C6776'));P=Pen(c,5.,None,seed);P.stroke(np.array([(-60,430),(1980,430)]),5.,False,col=WARM.line);c.drawRect(skia.Rect(-60,hz+66,1980,hz+80),fillp(WARM.deep,.6))
    F=hz+76;c.drawRect(skia.Rect(-60,F,1980,1140),fillp(WARM.fl));bx=lambda i,y:vx+(i*330-vx+60)*(y-hz+24)/(1140-hz+24)
    for i in range(-14,22): c.drawPath(topath(np.array([(bx(i,F),F),(bx(i+1,F),F),(bx(i+1,1140),1140),(bx(i,1140),1140)])),fillp((WARM.fl,WARM.fl3,WARM.fl2)[int(3*hs(i,4))%3]))
    c.drawPath(topath(np.array([(360,F),(900,F),(700,1140),(-420,1140)],float)),fillp(WARM.flit,.85));c.drawPath(topath(np.array([(960,F),(1180,F),(1130,1140),(820,1140)],float)),fillp(WARM.flit,.85))
    for i in range(-14,22): P.stroke(np.array([(bx(i,F),F),(bx(i,1140),1140)]),6.,False,(.75,.0),col=WARM.gap,a=.9)
    P.stroke(np.array([(-60,F),(1980,F)]),5.,False,col=WARM.line)
def flatface(c,x,y,o=0.,look=(1.,0.),hop=0.,t=0):
    """he, dead. Cheek on the boards, everything that was round has run out to the sides. o = one eye, a crack"""
    y-=hop;q=1+hop*.006;c.save();c.translate(x,y);c.scale(2-q,q);c.translate(-x,-y);P=Pen(c,7.,None,1)
    c.drawPath(topath(cr([(x+470*cos(a)+14,y+hop+6+22*sin(a)) for a in np.linspace(0,2*pi,20,endpoint=False)],True)),fillp('#2A1512',.46))
    # ears: flung away, flat on the floor, tips towards us
    P.shape([(x-250,y-112),(x-360,y-132),(x-480,y-96),(x-560,y-34),(x-600,y+8,0),(x-500,y+10),(x-390,y-6),(x-270,y-40)],FU);P.fill([(x-300,y-88),(x-400,y-98),(x-490,y-64),(x-556,y-14),(x-470,y-14),(x-360,y-34)],PK);P.line([(x-310,y-70),(x-420,y-66),(x-520,y-28)],4.,(.2,.6))
    # what is left of him
    B=fur(P,c,[(x-330,y-10),(x-346,y-70,-.5),(x-300,y-122),(x-226,y-168),(x-130,y-196,-.30),(x-20,y-206),(x+96,y-196),(x+200,y-166,-.34),(x+286,y-120),(x+344,y-58),(x+352,y-8,.05),(x+180,y+4,.05),(x-20,y+6,.05),(x-190,y+4,.05)],.15,d=(-30,-16),rim=(5,8))
    P.clip(B,lambda:P.fill([(x-90,y+20),(x-70,y-40),(x+20,y-66),(x+150,y-70),(x+260,y-52),(x+330,y-14),(x+340,y+30)],LI))
    [tick(P,x+a,y+b,1.4,r) for a,b,r in((-240,-90,.2),(-196,-44,-.3),(-150,-140,.3),(300,-70,.6),(-280,-34,0.))]
    # the button, the clip
    bx,by=x-128,y-88;P.shape([(bx+38*cos(a),by+31*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)],'#C9A24A');P.stroke(cr([(bx+27*cos(a),by+21*sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)],True),4.,True,col='#8E6528');[P.fill([(bx+g*11+6*cos(a),by+g*4+5*sin(a)) for a in np.linspace(0,2*pi,8,endpoint=False)],INK) for g in(-1,1)]
    # the face, squashed: brows of nobody, two lines, a tongue
    lid(P,x+4,y-128,46,0.);lid(P,x+158,y-124,40,o,look,ry=44,a=.05);muzzle(P,c,x+96,y-64,1.22,.80,.55 if o<.3 else .25,True)
    # an arm that has let go of everything
    P.tube([(x+250,y-40),(x+330,y-20),(x+400,y-2)],(44,38,34),FU,ends=(False,False));P.shape([(x+392,y-22),(x+420,y-34),(x+452,y-30,0),(x+486,y-34),(x+490,y-20),(x+456,y-14,0),(x+500,y-10),(x+500,y+4),(x+458,y+2,0),(x+482,y+12),(x+470,y+20),(x+420,y+16),(x+394,y+12)],FU)
    # his cap has rolled a little way
    c.save();c.translate(x-250,y+34);c.rotate(-16);z=[]
    for i in range(10):
        a=pi-pi*i/9;z.append((64*cos(a),8+20*sin(a),0))
        if i<9: a=pi-pi*(i+.5)/9;z.append((69*cos(a),16+22*sin(a)))
    P.shape([(-50,-26),(-63,-3)]+z+[(63,-3),(50,-26),(26,-38),(-26,-38)],CA);P.shape([(46*cos(a),-25+13*sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)],CAL,5.);c.restore();c.restore()
def dead(t):
    """38 frames. The slippers come down at 7 and at 24. In between one lamp, one eye, and they see each other"""
    from vrumm2 import vac,VB;import heads
    sh=lambda T,a:a*math.exp(-(t-T)*.35)*cos((t-T)*1.9) if t>=T else 0.
    fr=Frame('#000000');c=fr.c;k=sh(7,13)+sh(24,11);z=1.0+.0006*t;c.save();c.translate(960,540+k);c.scale(z,z);c.translate(-960,-540);lowroom(c)
    hop=lambda T:max(0.,sin(pi*(t-T)/6.))*(1 if T<=t<T+6 else 0);h=26*hop(7)+20*hop(24)
    # the slippers, behind them, so big that only the lower half has room
    S=2.05;G=742.;hp=lambda X:(X+180,-1500)
    def foot_(X,l,a,dk): Y=G-l;tx=(312 if a>0 else -296)*S;X_=X+(tx-tx*cos(a) if abs(a)>1e-4 else 0);HU.foot(c,X_,Y-(tx*sin(a) if abs(a)>1e-4 else 0),S,a,hp(X),7.4,dk,0.,30*(l/200.));
    def sha(X,l): r=1-.5*min(1,l/220.);c.drawPath(topath(cr([(X+640*r*cos(a),G+8+22*r*sin(a)) for a in np.linspace(0,2*pi,24,endpoint=False)],True)),fillp('#2A1512',.40*r+.1))
    # far foot: stands on the left, lifts at 12, over them, comes down on the right at 24
    if t<12: F=(-520.,0.,.34*max(0,(t-4)/8.)**1.6)
    else: u=min(1.,(t-12)/12.);F=(-520+2330*ez('io',u),190*sin(pi*u)**.9,(.34*(1-u*2.4) if u<.42 else -.20*sin(pi*(u-.42)/.58)))
    # near foot: comes in from the left, down in the middle at 7, goes at 27
    if t<7: u=(t+6)/13.;N=(-900+1500*ez('io',u),200*sin(pi*u)**.9,-.20*sin(pi*min(1,u)))
    elif t<27: N=(600.,0.,.34*max(0,(t-19)/8.)**1.6)
    else: u=(t-27)/13.;N=(600+2300*ez('io',u*.9),200*sin(pi*u)**.9,.34*(1-u*2))
    sha(F[0],F[1]);foot_(*F,.30);sha(N[0],N[1]);foot_(*N,0.)
    if 7<=t<13: [dash(c,600+sg*(640+16*(t-7)),G-4-6*i,600+sg*(720+34*(t-7)),G-18-22*i,9,a=.8) for sg in(-1,1) for i in range(2)]
    # the crocodile, chin on the floor, nose to nose with him. From here it is a hill
    lo=KF(t,[(10,1.),(13,.74,'out'),(23,.74),(25,1.,'in'),(99,1.)]);lk=KF(t,[(12,(-.2,-.6)),(16,(.3,-.75),'io'),(18,(.3,-.75)),(20,(.85,.55),'io'),(99,(.85,.55))])
    c.drawPath(topath(cr([(1500+640*cos(a),1012+30*sin(a)) for a in np.linspace(0,2*pi,24,endpoint=False)],True)),fillp('#2A1512',.46))
    vac(c,1830,1016-h*.6,2.55,9.,-1,seed=1,**{**VB,'hd':'34','hx':78.,'hy':-60.,'hr':.0,'jaw':.0,'lamp':1. if lo<.99 else 0.,'lid':(lo,1.) if lo<.99 else (0,0),'lida':(0,0),'look':lk,'pup':.85,'bag':.32,'pole':0.,'tail':None,'plug':False,'snarl':0.,'lips':('sag',1.)})
    # he. And the cookie, that has come down on top of him
    o=KF(t,[(14,0.),(17,.42,'out'),(22,.62,'io'),(23,.62),(25,0.,'in'),(99,0.)]);lkb=KF(t,[(14,(-.4,-.7)),(18,(-.2,-.8)),(20,(.95,.1),'io'),(99,(.95,.1))])
    flatface(c,560,1000,o,lkb,h,t);cookie(c,330,700-h*1.7+6*sin(pi*min(1.,max(0.,t-7)/10.)),150,-.42+.05*sin(pi*min(1,max(0,(t-7)/8.))),7.)
    c.restore();vignette(c,WARM,.55);return fr.arr()
# ------------------------------------------------------------------ c13, over its snout
def eyes2(P,c,x,y,s,look,o=(1.,1.),brow=0.,gap=0.):
    """his two eyes from the front, leaning on each other. s = size"""
    for sg,k in((1,.90),(-1,1.)):
        ex,ey=x+sg*(31+gap)*s,y+(3 if sg>0 else 0)*s;q=o[0 if sg<0 else 1]
        if q<.12: P.line([(ex-27*s,ey+4*s),(ex-10*s,ey-7*s),(ex+10*s,ey-7*s),(ex+27*s,ey+4*s)],P.w*1.3,(.25,.25));continue
        X=P.shape([(ex+30*k*s*cos(t),ey+40*k*q*s*sin(t)*(1+.05*cos(t))) for t in np.linspace(0,2*pi,18,endpoint=False)],WH)
        P.clip(X,lambda:P.fill([(ex+look[0]*16*s+10.5*s*cos(t),ey+look[1]*22*s*q+14*s*sin(t)) for t in np.linspace(0,2*pi,14,endpoint=False)],INK))
    if brow: [P.shape([(x+sg*12*s,y-(56+16*brow)*s),(x+sg*34*s,y-(58+6*brow)*s),(x+sg*60*s,y-(44-6*brow)*s,0),(x+sg*34*s,y-(50+6*brow)*s),(x+sg*13*s,y-(48+16*brow)*s)],INK,1.) for sg in(-1,1)]
def grip(P,x,y,s,sg):
    """a hand round the rim of something: thumb in front, three fingers gone behind. sg -1 left, 1 right"""
    T=lambda L:[(x+sg*q[0]*s,y+q[1]*s,*q[2:]) for q in L];P.shape(T([(24,-30),(6,-34),(-20,-30),(-46,-22),(-52,-10),(-40,-4,0),(-54,2),(-50,14),(-36,16,0),(-46,24),(-36,34),(-10,32),(14,30),(30,20)]),FU);P.line(T([(-40,-4),(-18,-6),(-4,-2)]),P.w*.75,(.1,.5));P.line(T([(-36,16),(-16,13),(-2,15)]),P.w*.75,(.1,.5))
def offer(t):
    """40 frames, over its snout and down. A deep bow, the cookie held out as far as arms go. 14 to 26 it sniffs, 29 it looks at him"""
    from vrumm2 import EN,ENL,END,GU,GUL,GUD,CR
    from looks import snap
    sn=max([0.]+[(.6,1.,.5,.15)[t-a] for a in(15,19,23) if 0<=t-a<4]);pull=snap(t,[(0,0.),(13,1.),(27,0.)],.10);hope=snap(t,[(0,0.),(30,1.)],.16);fr=Frame('#000000');c=fr.c;z=1.04;                       # held out; sniffed at, three times; and hope
    c.save();c.translate(960,540);c.scale(z,z);c.rotate(-3.2);c.translate(-960,-540)
    # the floor from above, boards run away from us; the rug, the light
    c.drawRect(skia.Rect(-120,-120,2040,1200),fillp(WARM.fl));vx,vy=960.,-1900.;bx=lambda i,y:vx+(i*255-1100)*(y-vy)/(1080.-vy)
    for i in range(-1,11): c.drawPath(topath(np.array([(bx(i,-120),-120),(bx(i+1,-120),-120),(bx(i+1,1200),1200),(bx(i,1200),1200)])),fillp((WARM.fl,WARM.fl3,WARM.fl2)[int(3*hs(i,7))%3]))
    c.drawPath(topath(np.array([(-120,-120),(420,-120),(120,1200),(-120,1200)],float)),fillp(WARM.flit,.85));c.drawPath(topath(np.array([(520,-120),(700,-120),(470,1200),(240,1200)],float)),fillp(WARM.flit,.85));P=Pen(c,6.,None,3)
    for i in range(-1,12): P.stroke(np.array([(bx(i,-120),-120),(bx(i,1200),1200)]),6.,False,col=WARM.gap,a=.9)
    for i in range(-1,11):
        y=60+hs(i,3)*620;P.stroke(np.array([(bx(i,y),y),(bx(i+1,y),y)]),4.5,False,col=WARM.gap,a=.9);[c.drawCircle(bx(i+a,y+b),y+b,6,fillp(WARM.gap)) for a in(.12,.88) for b in(-22,22)]
    RG=['#7A3F42','#94704A','#5F6552','#A08258'];[c.drawPath(topath(cr([(2010+(620-110*i)*cos(a),180+(470-84*i)*sin(a)) for a in np.linspace(0,2*pi,40,endpoint=False)],True)),fillp(q)) for i,q in enumerate(RG)];[P.stroke(np.array([(2010+(620-110*i)*cos(a),180+(470-84*i)*sin(a)) for a in np.linspace(pi*.4,pi*1.6,30)]),5.,False,col=WARM.line,a=.8) for i in range(4)]
    # its shadow lies over him already
    c.drawPath(topath(cr([(470,1200),(520,760),(640,430-24*pull),(830,300-30*pull),(1080,300-30*pull),(1290,430-24*pull),(1410,760),(1470,1200)],True)),fillp('#2A1512',.40))
    # ---- he. Rump, tail and feet behind, then the back, then the head on the floor between the arms
    X,Y=960.,0.;jy=-26*pull+27*sn-34*hope;P=Pen(c,7.,None,1);sh_=1.
    c.drawPath(topath(cr([(X+250*cos(a)+20,250+170*sin(a)+20) for a in np.linspace(0,2*pi,24,endpoint=False)],True)),fillp('#2A1512',.42))
    for sg in(-1,1): P.shape([(X+sg*120,120),(X+sg*150,66),(X+sg*196,56),(X+sg*230,92),(X+sg*232,150),(X+sg*196,192),(X+sg*140,186)],LI);[P.line([(X+sg*a,66+b),(X+sg*(a+4),92+b)],5.,(.2,.5)) for a,b in((178,0),(202,12))]
    B=fur(P,c,[(X-180,330),(X-206,240,.19),(X-190,140,-.30),(X-116,70,.18),(X,46,.17),(X+116,70,.19),(X+186,140,-.32),(X+206,240,.18),(X+180,330,.16),(X+60,392,.05),(X-60,392,.05)],.12,d=(-34,-26),rim=(7,9));[tick(P,X+a,b,1.5,r) for a,b,r in((-110,170,.2),(90,150,-.2),(130,250,.4),(-140,270,0.),(10,120,.1))]
    P.shape([(X-34,96),(X-46,60),(X-30,30),(X-10,8,0),(X+10,30),(X+40,34),(X+50,66),(X+34,98),(X,108)],LI)
    # ears: laid back and down, as low as he can get
    for sg in(-1,1):
        w_=-22*pull-120*hope;P.shape([(X+sg*70,360),(X+sg*150,300+w_*.3),(X+sg*262,286+w_*.7),(X+sg*372,318+w_),(X+sg*452,392+w_,0),(X+sg*350,398+w_*.7),(X+sg*220,400+w_*.4),(X+sg*110,420)],FU);P.fill([(X+sg*130,352+w_*.2),(X+sg*250,318+w_*.6),(X+sg*352,342+w_*.9),(X+sg*430,384+w_),(X+sg*330,380+w_*.7),(X+sg*200,382+w_*.3)],PK)
    # arms, past the head, straight out to us
    cx,cy=X,704+jy;R=176
    for sg in(-1,1): P.tube([(X+sg*150,372),(X+sg*214,470),(cx+sg*(R+22),cy-34)],(62,60,58),FU,ends=(False,False))
    H=fur(P,c,[(X-150,520),(X-190,452,-.30),(X-176,382,.20),(X-140,330,.18),(X-70,298,.15),(X,288,.12),(X+70,298,.15),(X+140,330,.18),(X+176,382,.20),(X+190,452,-.30),(X+150,520,.20),(X+60,574,.12),(X-60,574,.12)],.12,d=(-24,-18),rim=(6,8))
    P.fill([(X-112,300),(X-60,268),(X,258),(X+60,268),(X+112,300),(X+104,336),(X+40,330),(X-40,330),(X-104,336)],FU);[tick(P,X+a,b,1.3,q) for a,b,q in((-104,306,.5),(-66,280,.2),(66,282,-.2),(108,308,-.6))]          # no line between head and back: it's one piece of lint
    up_=snap(t,[(0,(.0,.30)),(13,(.0,.62)),(28,(.0,-.24))],.1);eyes2(P,c,X,436,1.42,up_,(1.,1.) if t not in(8,9,31,32) else (.05,.05),1.);muzzle(P,c,X,528,1.10,.84,0.,True)
    c.save();c.translate(X-4,330);c.scale(1.5,1.5);c.translate(-X,-330);CP=Pen(c,4.6);n=13;CP.shape([(X+q*cos(a),318+q*.66*sin(a),0) if i%2 else (X+(q+7)*cos(a),318+(q+7)*.66*sin(a)) for i in range(2*n) for a,q in((i*pi/n,44),)],CA);CP.shape([(X+31*cos(a),311+18*sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)],CAL,3.6);c.restore()
    # the button isn't there. A hole, two threads
    P.fill([(X-150+24*cos(a),470+19*sin(a)) for a in np.linspace(0,2*pi,12,endpoint=False)],FUD);[P.line([(X-150+q,470),(X-158+q*2,494),(X-150+q*3,520)],5.,(0,.4),'#C9A24A') for q in(-7,7)]
    cookie(c,cx,cy,R,.3+.05*sn,8.,.93)
    P=Pen(c,7.);[grip(P,cx+sg*(R+6),cy-20,1.35,sg) for sg in(-1,1)]
    # it smells good. That much one can say
    tipy=880-44*pull-10*sn
    if 14<=t<27:
        for i in range(9): u=((t*.14+i/9.)%1);a=(i-4)*.17;x0,y0=cx+a*R*1.1,cy+R*.8;x1,y1=960+(i-4)*9,tipy+6;dash(c,x0+(x1-x0)*u,y0+(y1-y0)*u,x0+(x1-x0)*min(1,u+.35),y0+(y1-y0)*min(1,u+.35),8,a=.8*sin(pi*u))
        for i in range(6): u=((t*.11+i/6.+.05)%1);P.shape([(cx+(hs(i,2)-.5)*240*(1-u)+6*cos(a),cy+R*.6+(tipy-cy-R*.6)*u+6*sin(a)) for a in np.linspace(0,2*pi,6,endpoint=False)],'#C08B4F',3.)
    # ---- and in front of us the back of its head: a dark hill, two lamps
    c.save();c.translate(0,-44*pull-10*sn);P=Pen(c,9.,None,2);EK,EKD='#3F7A73','#2A5752'
    P.shape([(560,1240,0),(600,1080),(700,960),(820,890),(960,872),(1100,890),(1220,960),(1320,1080),(1360,1240,0)],'#2B2732')
    for i in range(9): a=-2.55+i*.245;x,y=960+330*cos(a)*.98,1080+214*sin(a);P.shape([(x-20,y+16,0),(x-12+20*cos(a),y-10+12*sin(a)),(x+36*cos(a),y+30*sin(a),0),(x+14+20*cos(a),y-6+12*sin(a)),(x+22,y+16,0)],CR,5.)
    Q=P.shape([(600,1240,0),(640,1090),(740,980),(850,922),(960,906),(1070,922),(1180,980),(1280,1090),(1320,1240,0)],EK);B=topath(Q);q=skia.Op(B,shift(B,0,16),skia.kDifference_PathOp);c.drawPath(q,fillp('#6FB0A6',.75));P.line([(960,930),(956,1000),(960,1100)],6.,(.3,.3),EKD);[P.line([(960+sg*70,980),(960+sg*120,1010),(960+sg*150,1060)],7.,(.4,.5)) for sg in(-1,1)]
    tl=snap(t,[(0,0.),(28,1.)],.14)
    for sg,r in((-1,168),(1,150)):
        x,y=960+sg*(330-16*tl),1010-26*tl-(10 if sg<0 else 0);P.shape([(x-48,y+60,0),(x+48,y+60,0),(x+70-sg*30,1240,0),(x-70-sg*30,1240,0)],GUD);P.shape([(x+r*cos(a),y+r*.98*sin(a)) for a in np.linspace(0,2*pi,24,endpoint=False)],GU);P.shape([(x+r*.70*cos(a)+8,y+r*.66*sin(a)+10) for a in np.linspace(0,2*pi,22,endpoint=False)],GUD,6.);E=topath(np.array([(x+r*cos(a),y+r*.98*sin(a)) for a in np.linspace(0,2*pi,40,endpoint=False)]));q=skia.Op(E,shift(E,3,14),skia.kDifference_PathOp);c.drawPath(q,fillp('#F3D14F',.9));[P.line([(x+(q_-1)*34,y+30),(x+(q_-1)*34+3,y+64)],6.,(.2,.2),INK) for q_ in range(3)]
    c.restore();c.restore();vignette(c,WARM,.6);return fr.arr()
# ------------------------------------------------------------------ m6, from the floor behind the heel
def heel_(c,x,g,s,a=0.,h=0.,dark=0.,w=8.,flip=1):
    """a slipper from behind. x = middle, g = the floor under its toe, s = 1: 420 wide. a 0..1 the heel comes up and shows the sole, h = how far all of it is off the floor"""
    c.save();c.translate(x,g-h);c.scale(s*flip,s);P=Pen(c,w/s,None,4);D=lambda q:mix(q,'#241A24',dark) if dark else q;H=190*a;FE,FEC,FED,WO,SK,SKF,PY,PYS=HU.FE,HU.FEC,HU.FED,HU.WO,HU.SK,HU.SKF,HU.PY,HU.PYS
    if a>.03:                                                    # the underside, worn smooth in the middle
        P.shape([(-150,6),(-196,-H*.5),(-214,-H,0),(214,-H,0),(196,-H*.5),(150,6),(0,18)],D('#3B2E2D'));P.clip(P.pts([(-150,6),(-196,-H*.5),(-214,-H,0),(214,-H,0),(196,-H*.5),(150,6),(0,18)]),lambda:([P.line([(-220,-H*u),(0,-H*u+14),(220,-H*u)],6.,(0,0),D('#54433F')) for u in(.12,.28,.44,.60,.76,.92)],P.fill([(-70,-H*.3),(-60,-H*.8),(60,-H*.8),(70,-H*.3),(0,-H*.18)],D('#4C3B37'))))
    k=1-.16*a;P.shape([(-216,-H+2),(-222,-H-24),(-204,-H-48*k,0),(204,-H-48*k,0),(222,-H-24),(216,-H+2),(0,-H+10)],D('#4A3A38'))
    # the cup of the heel: check, a seam down the middle, a place that is worn thin
    U=[(-206,-H-40,0),(-226,-H-110*k),(-214,-H-196*k),(-170,-H-262*k),(-90,-H-292*k),(0,-H-300*k),(90,-H-292*k),(170,-H-262*k),(214,-H-196*k),(226,-H-110*k),(206,-H-40,0)];X=P.pts(U);p=topath(X)
    P.shape([(-150,-H-250*k),(-120,-H-330*k),(0,-H-352*k),(120,-H-330*k),(150,-H-250*k)],D(FED))
    P.tube([(0,-H-250*k),(4,-H-400*k),(10,-H-560*k)],(176,142,168),D(SK),None,(False,False));[P.line([(sg*24,-H-330*k),(sg*15,-H-420*k),(sg*26,-H-520*k)],P.w*.7,(.4,.4),D(SKF)) for sg in(-1,1)];[P.line([(sg*84,-H-372*k),(sg*72,-H-392*k),(sg*58,-H-384*k)],P.w*.7,(.3,.4),D(SKF)) for sg in(-1,1)]
    c.drawPath(p,fillp(D(FE)));c.save();c.clipPath(p,doAntiAlias=True)
    for q in(-190,-104,-18,68,154): P.fill([(q-8,-H-20),(q-14,-H-150),(q+2,-H-320),(q+36,-H-320),(q+30,-H-150),(q+38,-H-20)],D(FEC),.86)
    for y in(-96,-196): P.fill([(-260,-H+y*k),(0,-H+(y+26)*k),(260,-H+y*k),(260,-H+(y+34)*k),(0,-H+(y+60)*k),(-260,-H+(y+34)*k)],D('#4E2A2C'),.62)
    q=skia.Op(p,shift(p,-34,-16),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#241420',.36));q=skia.Op(p,shift(p,8,10),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#B98A6A',.30));P.fill([(40,-H-84*k),(96,-H-112*k),(140,-H-84*k),(126,-H-52*k),(66,-H-50*k)],D('#9A7158'),.8);c.restore();P.stroke(X,None,True)
    P.line([(0,-H-296*k),(6,-H-170*k),(0,-H-44)],P.w*.8,(0,0));[P.line([(-13,-H-(66+i*38)*k),(15,-H-(74+i*38)*k)],P.w*.7,(0,0),D('#CFA04C')) for i in range(6)]
    # his ankle, the two strings at the back of it, and the leg goes up out of the picture
    O=[]
    for i in range(8): u=-150+i*300/7.;y=-H-(302+16*(1-(u/150.)**2))*k+0*u;O+=[(u-21,y+8,0),(u-14,y+36+7*hs(i,4)),(u+12,y+38+7*hs(i,5))]
    O+=[(172,-H-306*k,0)]
    for i in range(8): u=150-i*300/7.;y=-H-(306+16*(1-(u/150.)**2))*k;O+=[(u+19,y-8,0),(u+10,y-28-7*hs(i,6)),(u-10,y-28-7*hs(i,7))]
    P.shape(O,D(WO));y0=-H-470*k;L=[(-206,y0+16),(-228,y0-160),(-206,y0-420),(-222,y0-900,0),(236,y0-900,0),(222,y0-420),(236,y0-170),(206,y0+12),(100,y0+34),(0,y0+42),(-100,y0+36)];X=P.pts(L);p=topath(X);c.drawPath(p,fillp(D(PY)));c.save();c.clipPath(p,doAntiAlias=True)
    for i in range(7): u=-198+i*62;P.fill([(u,y0+60),(u-10,y0-160),(u+4,y0-420),(u-6,y0-920),(u+20,y0-920),(u+30,y0-420),(u+16,y0-160),(u+26,y0+60)],D(PYS))
    q=skia.Op(p,shift(p,-46,-10),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#2F2B3E',.32));c.restore();P.stroke(X,None,True);P.line([(-208,y0-20),(-90,y0+2),(0,y0+8),(100,y0),(212,y0-22)],P.w*.6,(0,0));[P.line(q,P.w*.8,(.15,.6)) for q in([(-226,y0-170),(-150,y0-140),(-80,y0-150)],[(226,y0-210),(160,y0-180),(110,y0-190)])];c.restore()
def important(c,x,y,s,up=0.,sq=0.,w=7.,tilt=0.):
    """he from behind, hands folded on his back, like somebody who owns the place. sq = how much the landing squashes him"""
    c.save();c.translate(x,y-up);c.rotate(math.degrees(tilt));c.scale(s*(1+.16*sq),s*(1-.20*sq));P=Pen(c,w/s,None,2);l=min(1.,up/60.)
    for sg in(-1,1): P.shape([(sg*20,-16-6*l),(sg*26,-30),(sg*48,-34),(sg*74,-26+12*l),(sg*82,-8+18*l),(sg*66,4+16*l),(sg*36,3+8*l)],LI);l>.3 and P.fill([(sg*40,-4+8*l),(sg*50,-14+8*l),(sg*64,-8+12*l),(sg*60,2+12*l),(sg*48,4+9*l)],PK,.55)
    for sg,b in((-1,.10),(1,-.05)):                              # ears from the back: no pink, one is thinking of something else
        e=16*sq*sg;P.shape([(sg*14,-196),(sg*(30+30*b)+e*.3,-262),(sg*(44+40*b)+e*.7,-312),(sg*(66+60*b)+e,-352+20*sq,0),(sg*(74+40*b)+e*.7,-296),(sg*(68+20*b)+e*.3,-240),(sg*54,-190)],FU);P.line([(sg*36,-216),(sg*(50+30*b),-268),(sg*(60+44*b),-316)],P.w*.7,(.3,.6))
    fur(P,c,[(-66,-22,.05),(-98,-66),(-104,-116,-.30),(-88,-164),(-52,-198,.13),(0,-210,.10),(52,-198,.13),(90,-164),(106,-112,.13),(100,-60,-.28),(64,-20,.05),(0,-8,.05)],.15,d=(-15,-11),rim=(4,5));[tick(P,a,b,.8,r) for a,b,r in((-60,-150,.2),(40,-170,-.2),(66,-52,.4),(-72,-60,0.))]
    P.shape([(-20,-34),(-28,-50),(-14,-60),(-4,-78,0),(8,-62),(24,-58),(28,-40),(16,-24),(-4,-22)],LI)
    for sg in(-1,1): P.tube([(sg*88,-132),(sg*116,-104),(sg*82,-88),(sg*22,-92)],(24,22,19),FU,ends=(False,False))
    P.shape([(-34,-104),(-14,-116),(10,-112),(18,-96),(8,-80),(-20,-78),(-36,-88)],FU);P.shape([(-6,-108),(14,-114),(34,-104),(36,-88),(18,-78),(-2,-82),(-10,-94)],FU);[P.line([(a,-106),(a+3,-96)],P.w*.7,(.1,.4)) for a in(8,18,27)]
    z=[];CP=P                                                    # the cap, seen from behind
    for i in range(10):
        a=pi-pi*i/9;z.append((41*cos(a),-204+10*sin(a),0))
        if i<9: a=pi-pi*(i+.5)/9;z.append((44*cos(a),-198+12*sin(a)))
    P.shape([(-31,-226),(-40,-212)]+z+[(40,-212),(31,-226),(16,-233),(-16,-233)],CA);P.shape([(29*cos(a),-226+7*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],CAL,P.w*.6);c.restore()
def heels(t):
    """t runs with m6, 27 to 57. The far slipper lands at 41, he with it"""
    fr=Frame('#000000');c=fr.c;sk=11*math.exp(-(t-40.8)*.40)*cos((t-40.8)*1.9) if t>=40.8 else 6*math.exp(-(t-23.8)*.4)*cos((t-23.8)*1.9);c.save();c.translate(960,540+sk);c.rotate(1.5);c.scale(1.05,1.05);c.translate(-960,-540);lowroom(c,960,540.,3)
    HZ_=540.;go=t/34.
    # the walk as we follow it: who stands comes towards us, who swings goes ahead
    def foot_(p):
        """phase 0..1, 0 = it lands. depth, heel up, height"""
        if p<.60: u=p/.60;return 1.34-.46*u,.95*max(0.,(u-.62)/.38)**1.4,0.
        u=(p-.60)/.40;return .88+.46*ez('io',u),.95*(1-ez('io',min(1.,u*1.5))),120*sin(pi*u)**.9
    G=lambda Z:HZ_+470./Z;SC=lambda Z:1.42/Z
    A=[(*foot_((t-23.8)/34.%1.),640.,1),(*foot_((t-40.8)/34.%1.),1236.,-1)]
    for Z,a,h,x,f in sorted(A,reverse=True):
        s=SC(Z);X=960+(x-960)*1.10/Z;g=G(Z);r=1-.45*min(1.,h/120.);c.drawPath(topath(cr([(X+290*s*r*cos(q)-20,g+6+34*s*r*sin(q)) for q in np.linspace(0,2*pi,24,endpoint=False)],True)),fillp('#2A1512',.22+.24*r));heel_(c,X,g,s,a,h*s,0.,8.5,f)
    # he. When it lands, he lands
    L=40.8;u=(t-(L-10))/10. if t<L else (t-(57.8-10))/10.;up=230*4*u*(1-u)*.42 if 0<u<1 else 0.;v=min(t-23.8 if t<L else t-L,99);sq=math.exp(-v*.45)*(up<=0)+(.35*ez('io',(u+.5)/.5) if -.5<u<=0 else 0.);x,y=1690.,1000.
    c.drawPath(topath(cr([(x-12+(128-.25*up)*cos(q),y+6+(18-.04*up)*sin(q)) for q in np.linspace(0,2*pi,22,endpoint=False)],True)),fillp('#2A1512',.46));important(c,x,y,1.30,up,sq,7.2,.03*sin(t*.4))
    c.restore();vignette(c,WARM,.55);return fr.arr()
if __name__=='__main__':
    n=sys.argv[1];T=[int(q) for q in sys.argv[2].split(',')];sheet([np.ascontiguousarray(globals()[n](t)) for t in T],f'/home/claude/render/{n}.jpg',2,960)
