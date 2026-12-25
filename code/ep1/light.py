"""Episode 1, "The Button", 5:40 to 6:20: a very small roar, a light in the door, a ring, two pats. Thirteen shots. The human (human.py) is by B."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from escape import *;from night import _LT as _LT_
import heads as HD;from vrumm2 import HEADS
G=962.;KX,RX=1770.,1600.                                     # the line in the snow; the knight; the ring
def headback(P,p,x,y,a): c=P.c;c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);r=HD.head34(P,p,x,y,-a);c.restore();return r
HEADS['back']=headback                                      # it looks behind itself
def mir(f,X,*a,**k):
    """the same drawing, looking the other way"""
    c=a[0];c.save();c.translate(X,0);c.scale(-1,1);c.translate(-X,0);r=f(*a,**k);c.restore();return r
EAR=(EA,EB,EL)
def hero(c,x,y,s,w,flip=1,ear_=EAR,**k):
    """put together wrong, and proud of it"""
    f=lambda:wrong(c,x,y,s,w,ear_,**k)
    if flip>0: f()
    else: c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);f();c.restore()
def snowcap(c,x,y,s,a=0.,w=3.2,col=None): c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);Pen(c,w/s).shape([(-36,4),(-25,-16),(-4,-26),(21,-16),(36,4),(0,10)],col or SNL);c.restore()
def under_(c,X,a=.46,col='#0B0A1C'): c.drawPath(topath(np.array(X,float)),fillp(col,a))
def hoodshade(x,y,s,gap=1.):
    """what falls over them: not a hood with two lamps on it, but him, from the side, with his mouth open"""
    g=lambda q:40+(q-40)*gap;U=[(-2600,-90),(-1500,-190),(-1060,-150),(-820,-250),(-620,-400),(-400,-440),(-170,-396),(40,-300),(180,-190),(236,-104),(228,-58,0),(176,18,0),(148,-46,0),(92,40,0),(52,-34,0),(-14,66,0),(-58,-10,0),(-130,84,0),(-176,16,0),(-250,92,0),(-300,60,0)]
    L=[(-300,96,0),(-246,g(150),0),(-206,g(86),0),(-150,g(188),0),(-104,g(112),0),(-46,g(214),0),(4,g(132),0),(64,g(228),0),(116,g(150),0),(172,g(226),0),(214,g(214)),(222,g(268)),(170,g(330)),(120,1400,0),(-2600,1400,0)]
    P_=topath(cr([(x+q[0]*s,y+q[1]*s,*q[2:]) for q in U+L],True,6));P_=skia.Path(P_)
    for q,r_,R in((-452,560,118),(-196,486,70)): P_=skia.Op(P_,topath(cr(ellp(x+q*s,y-r_*s,R*s,R*1.04*s,24),True)),skia.kUnion_PathOp);P_=skia.Op(P_,topath(np.array([(x+(q-R*.30)*s,y-(r_-R*.7)*s),(x+(q+R*.30)*s,y-(r_-R*.7)*s),(x+(q+R*.42)*s,y-330*s),(x+(q-R*.42)*s,y-330*s)])),skia.kUnion_PathOp)
    for q,r_,R in((-452,560,118),(-196,486,70)):                # the lamps are glass, light falls through: two rings with a pupil. Nobody takes those for ears (B)
        P_=skia.Op(P_,topath(cr(ellp(x+q*s,y-r_*s,R*.76*s,R*.80*s,24),True)),skia.kDifference_PathOp);P_=skia.Op(P_,topath(cr(ellp(x+(q+R*.34)*s,y-(r_-R*.24)*s,R*.24*s,R*.36*s,16),True)),skia.kUnion_PathOp)
    return skia.Simplify(P_)
def things(c,ring_=True): RINGTHERE[0]=ring_;things10(c,400,1.);RINGTHERE[0]=True
# lamplight: the snow turns yellow, but violet stays violet and green stays green
WM=np.array([[1.221, -0.042, -0.036, 33.729], [0.064, 1.024, 0.014, 10.934], [-0.282, -0.268, 1.316, -3.182]],np.float32)
def lit_(f,polys,holes=(),k=1.,again=()):
    """light from the door: the finished night picture, warm, inside a cut edge"""
    m=np.zeros(f.shape[:2],np.uint8);[cv2.fillPoly(m,[np.round(np.array(p,float)*16).astype(np.int32)],255,cv2.LINE_AA,4) for p in polys];[cv2.fillPoly(m,[np.round(np.array(p,float)*16).astype(np.int32)],0,cv2.LINE_AA,4) for p in holes];[cv2.fillPoly(m,[np.round(np.array(p,float)*16).astype(np.int32)],255,cv2.LINE_AA,4) for p in again]
    g=cv2.transform(f,WM);g=cv2.addWeighted(g,k,f,1-k,0) if k<1 else g;m3=cv2.merge([m]*3);return cv2.add(cv2.multiply(g,m3,scale=1/255.),cv2.multiply(f,255-m3,scale=1/255.))
scr=lambda cam,L:[((q[0]-cam[0])*cam[2]+960,(q[1]-cam[1])*cam[2]+540) for q in L]
# ------------------------------------------------------------------ 1: something falls over them
def l1(t):
    if 4<=t<28: from looks_b import l1_teeth;return l1_teeth(t-4)       # from between the teeth. They don't know yet
    if t>=54: from acts3 import l1_rescue;return l1_rescue(t-54)     # one eye, both eyes, and then his arm doesn't wait for him
    cam=cuts(t,[(0,(1330,788,1.56),(1330,786,1.60)),(64,(1300,850,2.5),(1296,846,2.62))]);w=LW*min(1.12,1.95/cam[2])*1.05;fr,c=nbegin(cam,1.);X=1420.;s=1.12;mx=X-196
    with nlayer(c):
        things(c);sx_=KF(t,[(0,560.),(10,560.),(40,1330.,'io'),(63,1370.),(64,1420.),(200,1440.)])
        b=dict(hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8,earF=(.16,.35,.96));ea=(EA+.05*sin(t*.8),EB,EL)
        if t<34: b.update(mouth='laugh',m=.75,eye=(.05,.05),sy=1+.03*sin(t*.8),lean=.02*sin(t*.4))
        else: b.update(mouth='flat' if t<72 else 'grit',eye=(1.,1.) if t<46 else (1.15,1.15),earF=KF(t,[(34,(.16,.35,.96)),(40,(.02,.05,1.10),'back'),(60,(.02,.05,1.08)),(72,(-.5,.3,1.0),'io')]),look=KF(t,[(34,(.2,.1)),(46,(.2,.1)),(52,(-.95,-.1),'io'),(64,(-.95,-.1)),(70,(-.7,-.9),'io')]),pup=KF(t,[(46,1.),(70,.6)]),sy=1+.05*math.exp(-abs(t-37)*.3))
        shadow(c,X+20,G+2,120*s,14,'#4A4460',.5);hero(c,X,G,s,w,1,ea if t<34 else (EA-.10,EB,EL),**b)
        q=dict(tuft=(.8,.8,1.05),eye=(.08,.08),hN=(-34,-14-10*abs(sin(t*.7))),hF=(36,-14-10*abs(cos(t*.7))),fN=(-13,-8*abs(sin(t*.8))),fF=(17,-8*abs(cos(t*.8))));r=1.62
        if t>=54: q.update(eye=(1.15,.08) if t<62 else (1.15,1.15),look=(.2,-.6),hN=(-34,-14),hF=(36,-14),fN=(-13,0),fF=(17,-1))                    # one eye first
        if t>=72: r=KF(t,[(72,1.62),(80,-.12,'io'),(84,0.)]);q.update(look=(-.7,-.8),tuft=KF(t,[(72,(.8,.8,1.05)),(82,(-.1,.1,1.25),'back')]),hN=(-32,-22),hF=(34,-22),eye=(1.2,1.2))
        shadow(c,mx+6,G+8,50,8,'#4A4460',.5);c.save();c.translate(mx,G+8-30);c.rotate(math.degrees(r));mote(c,0,30,1.2,w,1,seed=2,**q);c.restore()
    S=hoodshade(sx_,870 if t<64 else 880,.62 if t<64 else .56);c.drawPath(S,fillp('#0B0A1C',.50))
    return nend(fr,cam,t,1.,50)
# ------------------------------------------------------------------ 2: over them. The bag is empty
def loom(c,X,Y,k): m=skia.Matrix();m.setAll(1,0,0,0,1,0,0,k,1);a=skia.Matrix();a.setTranslate(X,Y);b=skia.Matrix();b.setTranslate(-X,-Y);c.concat(a);c.concat(m);c.concat(b)
def big(c,x,y,s,t,**k): return vrm(c,x,y,s,t,sh=False,w=6.4/s*s,**{**dict(hd='34',lamp=1.,lid=(.16,.16),lida=(.22,.22),snarl=.6,bag=-.05,look=(.8,.55),pup=.75,pole=.15),**k})
def l2(t):
    if t>=38: from looks import l2_above;return l2_above(t-38)
    cam=(1290,560,.94);fr=Frame('#000000');fr.world(cam);c=fr.c;NH.back(c,cam);snowfloor(c,cam,1.);g=max(math.exp(-((t-26)/5.)**2),math.exp(-((t-50)/6.)**2));u=ez('io',t/60.)
    with nlayer(c):
        things(c);under_(c,[(-400,820),(1500,800),(1930,990),(1500,1100),(-400,1100)],.40)
        c.save();loom(c,900,900,-.00030);j=.18+.10*u+.42*ez('io',(t-52)/14.)
        big(c,640,1000,2.02,t,hx=170+22*u,hy=-318+10*u+6*sin(t*.16),hr=.30+.05*u,jaw=j,bag=-.08-.16*g,bagsway=.04*sin(t*.9)*g,lean=.10,tail=[(-300,-420),(-460,-160),(-700,-30),(-1100,-16)]);c.restore()
        X=1610;s=1.;w=4.6;q=dict(eye=(1.2,1.2),look=(-.8,-.9),tuft=(-.1,.2,1.2),hN=(-30,-20),hF=(32,-22));tr=2.2*sin(t*1.45)
        shadow(c,X-10,G+2,110*s,12,'#4A4460',.5);
        e=dict(DR_['cower']);o=bl(t,30);e['ey']=[(*v[:5],v[5]*o,*v[6:]) for v in e['ey']];e['aF']=[(38,-84),(92,-92+3*sin(t*1.46)),(98,-142-10*u)];e['sy']=1-.05*u;special(c,X+tr*.4,G,e,s*1.06,w,-1,extra=dict(legN=lambda P:sear(P,[(30,-30),(78,-42+2*sin(t*1.45)),(128,-32+3*sin(t*1.45)),(176,-6)],.95)));shadow(c,X+92,G+6,44,7,'#4A4460',.5);mote(c,X+100,G+7,s*1.12,w,-1,seed=2,**q)
    under_(c,[(-400,820),(1500,800),(1930,990),(1500,1100),(-400,1100)],.0)
    return nend(fr,cam,t,1.,60)
# ------------------------------------------------------------------ 3: he spreads his arms. That doesn't help
def l3(t):
    if 26<=t<46: from looks import l3_sword;return l3_sword(t-26)
    cam=cuts(t,[(0,(1590,790,1.78),(1590,792,1.86))]);w=LW*1.02;fr,c=nbegin(cam,1.);s=1.12;X=KF(t,[(0,1500.),(8,1540.,'io'),(9,1540.),(17,1596.,'io'),(18,1604.),(21,1598.),(200,1598.)]);bump=t>=18;tr=1.6*sin(t*1.47)
    with nlayer(c):
        things(c)
        # the knight wobbles; his snow falls on somebody else's head
        cy=KF(t,[(18,0.),(20,-16.,'out'),(26,20.,'in'),(200,20.)]);tk=KF(t,[(46,0.),(52,.5,'io'),(58,1.,'io'),(68,1.9,'io'),(200,1.9)]);mx=X+118-(X+118-1618)*ez('io',(t-26)/6.) if t<46 and t>=26 else 1618-262*ez('io',(t-46)/22.) if t>=46 else X+118;peek=KF(t,[(26,0.),(32,1.,'back'),(46,1.)])
        q=dict(eye=(1.15,1.15) if t>=30 else (.9,.9),look=(-.8,-.9) if t<40 or t>=58 else (-.2,-.95),tuft=(.05+.25*sin(t*.9)*(46<=t<68),.3,1.15),lean=-.10*peek if t<46 else -.05,hN=(-30,-24),hF=(30,-24));fl=-1
        CP=None
        if t>=46:                                                # over him, since there is no way round: grip, up, on his head, jump, flat
            from looks import snap
            CP=snap(t,[(46,(1640.,970.)),(48,(1668.,846.)),(53,(1452.,806.)),(58,(1392.,690.)),(60,(1352.,970.))],.10);ph='wait' if t<48 else 'grip' if t<53 else 'top' if t<58 else 'air' if t<60 else 'flat' if t<64 else 'stand'
            q.update({'wait':dict(sy=.84,sx=1.1),'grip':dict(hN=(-40,-70),hF=(20,-76),lean=-.25,sy=1.12,sx=.92,fN=(-22,8),fF=(26,14)),'top':dict(sy=.90,sx=1.06,hN=(-44,-50),hF=(44,-50),look=(-.7,.5)),'air':dict(sy=1.22,sx=.86,hN=(-50,-86),hF=(50,-86),fN=(-22,16),fF=(26,20),tuft=(.9,-.3,1.2)),'flat':dict(sy=.56,sx=1.34,hN=(-58,-4),hF=(58,-4),tuft=(-.5,.2,1.1)),'stand':dict(sy=1.06 if t<67 else 1.,sx=.97 if t<67 else 1.)}[ph]);fl=-1
        back=t<48
        def small_(): x_,y_=CP or (mx-16*peek*(t<46),G+8);shadow(c,x_+4,G+8,50,8,'#4A4460',.5 if y_>G else .25);mote(c,x_,y_,1.2,w,fl,seed=2,**q)
        back and small_()
        b=dict(mouth='grit',eye=(1.15,1.15),look=(.7,-.9),pup=.55,earF=(-.3,.3,1.),lean=-.08,brow=(.3,.3),browa=(-.4,.35),hN=(-150,-86,'open',.15),hF=(158,-88,'open',-.15),eN=.3,eF=-.3)
        if t<18: a=t*.75;b.update(fN=(-34+12*sin(a),-8*max(0,cos(a)),0.),fF=(50-12*sin(a),-8*max(0,-cos(a)),0.),hN=(-104,-60,'open',.3),hF=(126,-60,'open',-.3))
        if 18<=t<21: b.update(sx=.92,sy=1.05,eye=(1.25,1.25),lean=.05)
        if 21<=t<24: b.update(sx=.95,sy=1.03,eye=(1.2,1.2),look=(.15,-1.),lean=0.)      # it hangs there. He sees it coming
        if t>=24: b.update(sx=1.12,sy=.82,eye=(.05,.05),lean=0.)
        if t>=60: b.update(look=KF(t,[(60,(.7,-.9)),(65,(.8,.75),'io'),(200,(.8,.7))]),mouth='o' if t<72 else 'grit',m=.7)
        if t>=68: g_=KF(t,[(68,0.),(73,1.,'out'),(76,.9)]);b.update(lean=-.08+.26*g_,hF=(158+34*g_,-88+66*g_,'open' if t<73 else 'fist',-.15+.5*g_),eF=-.2,brow=(.5,.5))
        LU=26
        if t<LU: shadow(c,X-20,G+2,120*s,14,'#4A4460',.5);hero(c,X+tr*.5,G,s,w,-1,(EA-.10,EB,EL),**b)
        else:                                                    # not one step further. His own ear for a sword
            z=t-LU;st=math.exp(-z*.34)*cos(z*.9);a=dict(DR_['lunge']);DIP=(.10,.16,.12,.08,.06)[min(4,t-53)] if 53<=t<58 else -.06 if t in(58,59) else 0.;a['sy']=1-.13*st-DIP;a['sx']=1+.10*st+.6*DIP;XL=KF(t,[(LU,1560.),(LU+4,1506.,'out'),(200,1506.)]);dn=KF(t,[(60,0.),(66,1.,'io'),(300,1.)])
            a['ey']=[(q[0],q[1],q[2],q[3],q[4],q[5]*bl(t,44),KF(t,[(58,.90),(64,.15,'io'),(300,.15)]),KF(t,[(58,-.55),(64,.95,'io'),(300,.95)]),0,0,0) for q in a['ey']];a['mouth']='grit' if t<62 else 'o';a['m']=.8
            a['aF']=[(88,-122),(130,-116+14*dn),(166-8*dn,-150+46*dn)];tq=.045*sin(t*1.46)*(1-.5*dn);ga=-.62+.62*dn+tq;gx,gy_=a['aF'][-1]
            def sword(P): u=lambda r,o=0.:(gx+16*cos(ga)+r*cos(ga)-o*sin(ga),gy_+16*sin(ga)+r*sin(ga)+o*cos(ga));sear(P,[u(-22),u(8,-2),u(48,-6),u(92,-4),u(136,10+10*sin(t*1.46)*(1-dn))],.86)
            a['hF']=('grip',ga-atan2(-34+32*dn,36-8*dn),1,1.);shadow(c,XL+8,G+2,190*s,15,'#4A4460',.5);special(c,XL+tr*.5,G,a,s,w,-1,extra=dict(armF=sword))
        if t>=18: snowcap(c,*((KX+34-KF(t,[(18,0.),(21,1.)])*(KX+34-1560+6),KF(t,[(18,G-205.),(21,G-338.,'out'),(23,G-344.),(25,G-206*s,'in')])) if t<26 else (XL+4+tr*.5,G-186*s*a['sy'])),1.02,-.02 if t>=26 else (t-18)*.2)
        if not back: small_()
    under_(c,[(900,300),(1850,300),(1790,760),(1690,1200),(900,1200)],.30)
    return nend(fr,cam,t,1.,40)
# ------------------------------------------------------------------ 4: a very small sound
ROAR=(36,54)
def l4(t):
    cam=(1306,887,4.05) if t<36 else (1306,880,(4.8,4.65,4.55)[min(2,t-36)]);w=LW*.56;fr,c=nbegin(cam,1.);x=KF(t,[(0,1352.),(10,1310.,'io'),(200,1306.)]);ro=ROAR[0]<=t<ROAR[1]
    q=dict(eye=(bl(t,20),)*2,look=KF(t,[(0,(-.6,-.1)),(12,(-.6,-.1)),(17,(-.35,-.98),'io')]),tuft=(.1,.5,1.05),hN=(-30,-22),hF=(32,-22))
    if t<10: a=t*1.05;q.update(fN=(-13+12*sin(a),-8*max(0,cos(a))),fF=(17-12*sin(a),-8*max(0,-cos(a))),up=2*abs(sin(a)))
    if 22<=t<36: u=ez('io',(t-22)/13.);q.update(sy=1+.24*u,sx=1-.06*u,puff=1.5*u,eye=(.5,.5),slant=(.5*u,-.5*u),tuft=(.1-.5*u,.5-.9*u,1.05),hN=(-30-18*u,-22-18*u),hF=(32+18*u,-22-18*u),lean=.10*u)
    if ro: j=sin(t*1.48);q.update(sy=1.06+.03*j,sx=1.10,eye=(1.42,1.42),slant=(.7,-.7),look=(-.2,-.6),tuft=(-.05+.1*j,0.,1.5),hN=(-52,-70+3*j),hF=(56,-72-3*j),lean=-.16,puff=.6,rot=.02*j,fN=(-24,0),fF=(28,-1))
    if t>=54: q.update(hN=(-26,-22),hF=(28,-22),tuft=(.15,.4,1.1),look=(-.35,-.95),lean=.05)                                              # so. What do you say now
    with nlayer(c):
        things(c);z=.29;c.drawPath(hoodshade(1322,930,z,1.15),fillp('#0B0A1C',.42));shadow(c,x+6,G+8,50,8,'#2A2640',.5);mote(c,x,G+8,1.2,w,-1,seed=2,**q)
        if ro:
            for i,a in enumerate((-2.75,-2.35,-1.95)): d=62+6*((t//2)%2);dash(c,x+cos(a)*d,G-44+sin(a)*d,x+cos(a)*(d+20),G-44+sin(a)*(d+20),3.4,'#F6F2FA')
    return nend(fr,cam,t,1.,26)
# ------------------------------------------------------------------ 5: who, me?
def l5(t):
    if t<26: from looks import l5_under;return l5_under(t)
    if t<70: from looks import l5_who;return l5_who(t-26)          # who is there?
    cam=cuts(t,[(0,(700,500,1.06),(706,500,1.09))]);fr=Frame('#000000');fr.world(cam);c=fr.c;NH.back(c,cam);snowfloor(c,cam,1.)
    bk=26<=t<70;k=dict(hd='34',hx=200,hy=-262,hr=.24,jaw=.10,snarl=0.,lid=(.10,.10),lida=(0,0),look=(.55,.95),pup=.9,bag=-.05,lean=.06)
    if 12<=t<16: k.update(lid=(1.,.10))
    if 17<=t<21: k.update(lid=(.10,1.))                          # one lamp after the other
    if 21<=t<26: u=(t-21)/5.;k.update(hx=200-50*u,hy=-262-30*u,hr=.24-.2*u,look=(-.6,.1),sy=1.)
    if bk: u=KF(t,[(26,0.),(32,1.,'out'),(62,1.),(70,0.,'in')]);k.update(hd='back',hx=130-50*u,hy=-292-6*u,hr=-.02,nd=-.2,look=KF(t,[(26,(.9,.2)),(38,(.9,.2)),(43,(.4,.95),'io'),(50,(.4,.95)),(55,(.95,-.2),'io')]),lid=(.0,.0),lida=(-.1,-.1),pup=.8,nk=1.2)
    if t>=70: u=KF(t,[(70,0.),(76,1.,'out')]);k.update(hx=150+50*u,hy=-292+30*u,hr=.04+.22*u,look=KF(t,[(70,(-.4,.1)),(76,(.55,.95),'io')]),lid=(.04,.30) if t>=80 else (.05,.05),lida=(-.12,.10),jaw=.06)
    with nlayer(c):
        things(c,False)
        if t>=70:                                                # he is still there: lint, one eye, and then an arm after it
            X3=1548.;shadow(c,X3,G+2,140,13,'#4A4460',.5)
            r_=(.3,1.12,.94,1.)[min(3,t-78)] if t>=78 else .0;hero(c,X3,G,1.12,LW,1,EAR,mouth='grit',m=.8,look=(-.9,.1),eye=(1.15,1.15),pup=.6,sy=.84,sx=1.06,lean=-.20*r_,earF=(-.45,.5,1.),hN=(-98-94*r_,-36-24*r_,'open',.1),hF=(122,-24,'flat',-.1),eN=.4,eF=-.8);snowcap(c,X3+2,G-206*1.12*.84,1.12,-.06)
        shadow(c,470,962,330,24,'#4A4460',.5);big(c,420,960,1.62,t,**k);q=dict(eye=(bl(t,18,84),)*2,look=(-.5,-.95),tuft=(.12,.45,1.1),hN=(-28,-22),hF=(30,-22));z=KF(t,[(42,0.),(48,1.,'io'),(64,1.),(70,0.,'io')])
        q.update(lean=.34*z,look=(-.5-.4*z,-.95+.75*z),sy=1+.08*z,tuft=(.12+.5*z,.45,1.1));shadow(c,1306,970,50,8,'#4A4460',.5);mote(c,1300,970,1.2,LW,-1,seed=2,**q)       # it also wants to know who's there
    return nend(fr,cam,t,1.,60)
# ------------------------------------------------------------------ 6: once more, with feeling; and a click
def l6(t):
    if 28<=t<50: from looks import l6_wind;return l6_wind(t-28)
    cam=KF(t,[(0,(1130,640,1.03)),(200,(1140,642,1.08))]);fr,c=nbegin(cam,1.);w=5.0;CL=50;on=t>=CL;mx=1330;ro=6<=t<20;j=sin(t*1.44);u=ez('io',(t-22)/14.);wind=22<=t<CL
    with nlayer(c):
        things(c);ja=.10+1.0*u if not on else 1.05;k=dict(hd='34',hx=205+20*u,hy=-196-40*u,hr=.12-.10*u,jaw=ja,snarl=u,lid=(.10,.10) if t<22 else (.26,.26),lida=(0,0) if t<22 else (.4,.4),look=(.7,.8),pup=.8,bag=-.05+.9*u,lean=.06+.05*u,sx=1+.04*u)
        if on: k.update(lid=(0,0),lida=(0,0),pup=.32,look=(.75,-.1),snarl=0.,jaw=.9)
        shadow(c,650,962,300,20,'#4A4460',.5);big(c,600,960,1.62,t,**k)
        X=1590;s=1.12;b=dict(mouth='grit',eye=(1.15,1.15),look=(.8,.4),pup=.6,earF=(-.3,.3,1.),lean=.10,brow=(.4,.4),browa=(-.4,.35),hN=(-104,-60,'open',.3),hF=(168,-60,'open',.1),eN=.6,eF=-.4)
        if wind: b.update(earF=(.5+.1*sin(t*1.45),.6,1.05),lean=-.10,eye=(.05,.05) if t>32 else (1.1,1.1),mouth='grit',look=(.8,-.3))
        if on: b.update(mouth='flat',look=(-.95,-.2),eye=(1.25,1.25),pup=.45,lean=0.,earF=(-.05,.05,1.12))
        shadow(c,X-20,G+2,120*s,14,'#4A4460',.5);hero(c,X,G,s,w,-1,(EA+(.1*sin(t*1.46) if wind else -.1),EB,EL),**b);snowcap(c,X-6,G-212*s,1.12,-.08+(.12*sin(t*1.47) if wind else 0))
        q=dict(eye=(1.1,1.1),look=(-.6,-.8),tuft=(.1,.4,1.1),hN=(-28,-22),hF=(30,-22));up=0.
        if 0<=t<6: z=t/6.;q.update(sy=1+.2*z,puff=1.2*z,eye=(.5,.5),slant=(.5,-.5),hN=(-48,-40),hF=(50,-40),lean=.1)
        if ro: up=16*abs(sin((t-6)*.45));q.update(sy=1.08+.04*j,sx=1.08,eye=(1.42,1.42),slant=(.7,-.7),look=(-.2,-.6),tuft=(-.05+.1*j,0.,1.5),hN=(-52,-70+3*j),hF=(56,-72-3*j),lean=-.16)
        if wind: q.update(tuft=(.9+.15*sin(t*1.48),.5,1.25),lean=.16*u,look=(-.4,-.95),eye=(1.3,1.3))
        if on: q.update(eye=(1.3,1.3),look=(.95,-.1),tuft=(0.,0.,1.3),lean=0.)
        shadow(c,mx+6,G+8,50,8,'#4A4460',.5);mote(c,mx,G+8,1.2,w,-1,up=up,seed=2,**q)
        if ro: [dash(c,mx+cos(a)*78,G-44+sin(a)*78,mx+cos(a)*106,G-44+sin(a)*106,5,'#F6F2FA') for a in(-2.75,-2.35,-1.95)]
        if wind:                                                 # it breathes out before it bites
            for i in range(9): z=(t*.085+hs(i,1))%1;y=700+240*hs(i,2);dash(c,1130+700*z,y,1130+700*z+130,y-6,5,'#E6E9F6',.6*min(1,u*2))
    f=nend(fr,cam,t,1.,50)
    return door(f,cam,1.) if on else f
def INFRONT():
    """the glove stands in the light, in front of the wall his shadow falls on"""
    return cr(R_([(-96,60),(-84,-60),(-104,-190),(-176,-280),(-214,-352),(-190,-384),(-150,-350),(-104,-286),(-92,-420),(-98,-520),(-72,-546),(-48,-520),(-44,-410),(-28,-420),(-26,-560),(0,-590),(26,-560),(28,-420),(42,-410),(58,-530),(84,-552),(106,-524),(96,-400),(106,-380),(140,-470),(166,-480),(180,-452),(150,-330),(112,-200),(90,-70),(100,60)],.05,2170,932,.85),True)
def door(f,cam,k=1.,o=1.,man=None):
    """the light falls in from the right, off the picture; o = how far the door stands open"""
    P=door_poly(o);return lit_(f,[scr(cam,P)],[scr(cam,h) for h in man] if man else (),k,[scr(cam,INFRONT())] if man else ())
# ------------------------------------------------------------------ 7: half a second
LX,MXL=1470.,1256.                                           # where the lint lies
PARK=dict(hd='34',hx=78.,hy=-66.,hr=.0,jaw=.0,lamp=0,lid=(0,0),lida=(0,0),bag=.32,pole=0.,lean=0.,snarl=0.,bagsway=0.)
LE=[]
from fluff2 import foot as FOOT
from special import special,D as DR_,mix as dmix,sear,grip,R2
def lump(c,x,y,s,w,u=1.,peek=0.,look=(0,0),leg=0.,seed=1,t=0):
    """nothing here but dust. Only that it holds its breath, and that one eye can't help itself"""
    if u<.62: return lump0(c,x,y,s,w,u,peek,look,leg,seed,t)
    a=dict(DR_['flat']);v=u-1;a['sy']=1-.55*v;a['sx']=1+.30*v;e=LE or (EA+.62,.10)
    a['ey']=[(-14,-38-16*peek,27,30+4*peek,0,1.06*peek,*look,0,0,0),(38,-40,20,26,0,0,0,0,0,0,0)]
    if leg>0:                                                    # one of us itches. The other one can't help it
        r_=sin(t*.80);h=leg;a['lF']=((112,-26),(150-10*h,-20-44*h),(190-104*h+7*r_*h,2-88*h-5*r_*h,-.10-2.55*h+.16*r_*h,1,.85))
    ex=dict(legF=lambda P:ear(P,112,-10,e[0],e[1],.86),spot=lambda P:leg>.3 and None)
    if leg>0: a['order']=('earN','armF','body','spot','clip','face','armN','legF')
    c.save();special(c,x,y,a,s,w,1,extra=dict(earN=lambda P:ear(P,112,-10,e[0],e[1],.86)));c.restore()
def lump0(c,x,y,s,w,u=1.,peek=0.,look=(0,0),leg=0.,seed=1,t=0):
    """on the way there"""
    c.save();c.translate(x,y);c.scale(s,s);W=w/s;P=Pen(c,W,None,seed)
    ear(P,70,-14-60*(1-u),*(LE or (EA+.52*u,EB*(1-u)+.10*u)),.96);ear(P,-60*u+30*(1-u),-16-170*(1-u),.16-1.72*u,.35-.5*u,.92);c.restore()
    c.save();c.translate(x,y);c.scale(1+.34*u,1-.50*u);ball(c,0,0,s,1.,.5*u,w);c.restore()
    c.save();c.translate(x,y);c.scale(s,s);clip_(Pen(c,W,None,1),-96,-30-30*(1-u),-.7-.6*u,1.);c.restore()
    if leg>0:                                                    # one of us itches. The other one can't help it
        r_=sin(t*.80);e_=1-leg;c.save();c.translate(x,y);c.scale(s,s);P=Pen(c,W,None,seed);kx,ky=-104-4*r_,-126+90*e_-6*r_;P.tube([(-84,-24),(-116,-70+40*e_),(kx,ky)],(26,24,22),FU,ends=(False,True));FOOT(P,kx+16,ky+8,.22+.24*r_,1,1.05);c.restore()
    if peek>0: ex,ey=x+18*s,y-70*s;c.save();c.translate(ex,ey);c.scale(s,s*peek);P=Pen(c,W);X=P.shape([(28*cos(a),36*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],WH);P.clip(X,lambda:P.fill([(look[0]*19+9.5*cos(a),look[1]*20+14*sin(a)/max(.3,peek)*min(1,peek+.1)) for a in np.linspace(0,2*pi,12,endpoint=False)],INK));c.restore()
def mheap(c,x,y,w,u=1.,**k): shadow(c,x+4,y,60,8,'#4A4460',.5);mote(c,x,y,1.2,w,1,seed=2,**{**dict(heap=u,eye=(1.,1.),look=(0,0),tuft=(1.5,.3,.9),tilt=.5*u),**k})
def man(dx,t=0,b=0.,st=0.):
    """his shadow comes in first, on the wall: a nightcap, a dressing gown, two slippers"""
    MS_=2.15;T=lambda L,o=0.:[(1940+(q[0]+o-1940)*MS_+dx*1.25+90,740+(q[1]-740)*MS_+b*1.6) for q in L];q=26*st
    body_=cr([(1868,236),(1934,226),(1994,250),(2030,330),(2046,470),(2060,622),(1960,640),(1838,630),(1826,480),(1822,330)],True);cap=cr([(1866,146),(1880,92),(1926,62),(1990,66),(2046,100),(2084,160),(2100,214),(2076,222),(2050,172),(2006,140),(1990,150)],True)
    return [T(cr([(1862,140),(1996,140),(2004,196),(1980,240),(1900,246),(1868,206),(1846,190)],True)),T(cap),T(cr(ellp(2090,236,24,24),True)),T(body_),T(cr([(2016,280),(2076,360),(2092,470),(2066,486),(2030,420),(2000,340)],True)),T([(1852,610),(1906,610),(1900,716),(1846,716)],-q),T([(1962,610),(2020,610),(2022,716),(1968,716)],q),T(cr([(1800,722),(1840,696),(1902,694),(1910,734),(1800,736)],True),-q),T(cr([(1924,722),(1964,696),(2026,694),(2034,734),(1924,736)],True),q)]
def l7(t):
    if t>=30: from looks import l7_door;return l7_door(t-30)
    cam=KF(t,[(0,(1230,600,.80)),(60,(1240,600,.83))]);k_=shk(t,10*math.exp(-abs(t-9)*.5));cam=(cam[0]+k_[0],cam[1]+k_[1],cam[2]);fr,c=nbegin(cam,1.);w=4.8
    with nlayer(c):
        things(c);u=ez('in',t/9.);x=600-40*u;k=dict(PARK)
        if t<10: k.update(hx=225+(78-225)*u,hy=-236+(66+104)*u+(0),hr=.02,jaw=.9*max(0,1-t/3.),lamp=1.,lid=(1.,1.) if t>=6 else (0.,0.),pup=.3,look=(.8,-.1),bag=.85-.5*u,pole=.15*(1-u))
        else: z=math.exp(-(t-10)*.45)*cos((t-10)*1.5);k.update(pole=.22*z,bagsway=.25*z,hr=-.03*z,sy=1-.06*z)
        shadow(c,x+50,962,300,20,'#4A4460',.5);big(c,x,960,1.62,t,**k)
        # he
        if t<4: X=1590-20*t;hero(c,X,G,1.12,w,-1,(EA+.3,EB,EL),mouth='o',eye=(1.3,1.3),pup=.35,look=(-.9,-.1),earF=(-.05,.0,1.15),hN=(-110,-150,'open',0.),hF=(130,-150,'open',0.),eN=-.5,eF=.5,up=26*sin(t/4.*pi))
        if t<9:                                                  # and there goes the helmet
            q=max(0.,t-1)/4.;hx_=1584+70*q;hy_=G-212*1.12-26*sin(min(3,t)/4.*pi)*1.12-(150*4*q*(1-q) if q<1 else 0)+(212*1.12)*min(1.,q)**2;hy_=min(G+4,hy_)
            if t<6: snowcap(c,hx_,hy_,1.12,1.5*q)
            else: [puff(c,hx_+26*(i-1),G-4,20+6*i,(t-6)/4.,i,3.4,col='#F0ECF6',sh=SNC) for i in range(3)]
        if 4<=t<9: q=(t-4)/5.;ball(c,1510+(LX-1510)*q,G,1.12,1-.1*sin(q*pi),-q*5.,w)
        elif t>=9: z=math.exp(-(t-9)*.5)*cos((t-9)*1.4);shadow(c,LX,G+2,150,12,'#4A4460',.5);lump(c,LX,G,1.12,w,1+.25*z)
        if t<5: mote(c,1330-8*t,G+8,1.2,w,-1,up=20*sin(t/5.*pi),seed=2,eye=(1.35,1.35),look=(.9,0.),tuft=(0,0,1.35),hN=(-50,-60),hF=(52,-60))
        else: mheap(c,MXL,G+8,w,min(1.,(t-5)/4.))
        if 4<=t<20: puff(c,LX-10,G-30,110,(t-4)/16.,4,4.5,col='#E4DEEA',sh=SNC);puff(c,MXL,G-10,60,(t-5)/14.,6,4.,col='#E4DEEA',sh=SNC) if t>5 else None
        if t>=8:                                                 # one coin hasn't noticed yet
            q=KF(t,[(8,0.),(34,1.,'io')]);a=9*math.exp(-(t-34)*.12)*sin((t-34)*1.3) if t>34 else 0;coin(c,1890+230*q,G+6-20,20,q*14.,.95 if t<34 else max(.42,.95-(t-34)*.05))
    f=nend(fr,cam,t,1.,70);dx=KF(t,[(18,760.),(28,500.,'io'),(32,500.),(42,230.,'io'),(46,230.),(56,-20.,'io'),(80,-20.)]);v=((t-18)%14)/10.;st=sin(min(1,v)*pi) if 18<=t<56 else 0
    return door(f,cam,1.,1.,man(dx,t,-14*st,st))
# ------------------------------------------------------------------ 8: slippers
import human as HU
def over(f,cam,fn,mul='#FCF1E2',add='#030100'):
    """something warm on top of a finished picture"""
    fr=Frame('#000000');fr.c.drawImage(skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),0,0);fr.world(cam);fr.c.saveLayer(None,skia.Paint(ColorFilter=_LT_(mul,add)));fn(fr.c);fr.c.restore();fr.end();return fr
def l8(t):
    if t>=64: from looks import l8_top;return l8_top(t-64)       # an itch, from above
    cam=cuts(t,[(0,(1700,668,.99),(1710,668,1.0)),(38,(1500,846,2.16),(1506,846,2.26)),(64,(1790,712,1.16),(1784,714,1.20))]);fr,c=nbegin(cam,1.);w=4.8;S=1.12;X1=2170.;T0,T1,T2=2,22,36;SC=(50,98)
    jy=(9,-6,3,-1)[t-T1] if T1<=t<T1+4 else (6,-4,2)[t-T2] if T2<=t<T2+3 else 0
    if jy and t<38: fr=Frame('#000000');cam=(cam[0],cam[1]+jy/cam[2],cam[2]);fr,c=nbegin(cam,1.)
    ES_KN=(.20,-.14,.09,-.05,.02)[(t-T1)//2] if T1<=t<T1+10 else (.12,-.08,.04)[(t-T2)//2] if T2<=t<T2+6 else 0.;KNI[:]=[1770.,ES_KN]
    pk=KF(t,[(41,0.),(44,1.,'out'),(49,1.),(51,0.)]) if t<60 else KF(t,[(101,0.),(103,1.,'out'),(107,1.),(109,0.)]);lg=0. if t<64 else KF(t,[(64,0.),(67,1.),(103,1.),(105,0.)])
    with nlayer(c):
        things(c);parked(c,t);sh_=1.6*math.exp(-max(0,t-34)*.4)*sin(t*1.44) if t>=34 else 0
        shadow(c,LX,G+2,150,12,'#4A4460',.5);lump(c,LX,G,1.12,w,1+.02*sin(t*1.45)*(lg>0),pk,(.85,-.55) if t<60 else (.2,-.9),lg,t=t if t<101 else 101);mheap(c,MXL,G+8,w)
    f=door(nend(fr,cam,t,1.,50,near=False),cam)
    if t<T1: st=.0+1.0+.70*(t-T0)/(T1-T0);x=X1+HU.HALT*S+HU.STRIDE*S*(1.70-st);k=dict(step=st)
    elif t<T2: h=(t-T1)/(T2-T1);x=X1+HU.HALT*S*(1-h);k=dict(halt=max(1e-3,h))
    else: x=X1;k=dict(scratch=(t-SC[0])/(SC[1]-SC[0]) if SC[0]<t<SC[1] else 0.)
    def him(c): c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);HU.slippers(c,x,1010,S,w=5.2,sh='#3A2018',**k);c.restore()
    f=over(f,cam,him,'#F8E8D2').arr()
    for T_,k_ in((T1,1.),(T2,.7)):                                # it weighs something
        if T_<=t<T_+13 and t<38:
            fr=over(f,cam,lambda c:[puff(c,X1+sg*(300+16*(t-T_)+40*i)*S,956-8*i-3*(t-T_),(44+12*i)*k_,(t-T_)/13.,i+3*(sg>0),4.6,col='#FFF4DC',sh='#E6C79C') for sg in(-1,1) for i in range(3)],'#FFFFFF');f=fr.arr()
    # the snow in front of his feet
    fr=Frame('#000000');fr.world(cam);snownear(fr.c,cam,1.);fr.end();g=fr.arr();m=(g.max(2)>12).astype(np.uint8)*255;g=lit_(g,[scr(cam,door_poly())]);m3=cv2.merge([m]*3);return cv2.add(cv2.bitwise_and(g,m3),cv2.bitwise_and(f,255-m3))
def door_poly(o=1.): return [(3600,-870.+700*(1-o)),(3600,1400),(200,1400),(-60+900*(1-o),1010),(420+700*(1-o),560+240*(1-o))]
# ------------------------------------------------------------------ 9: he lifts an ear
def l9(t):
    if 4<=t<32: from looks_b import l9_top;return l9_top(t-4)            # what the man sees: lint
    if 53<=t<77: from looks import l9_peek;return l9_peek(t-53)
    cam=KF(t,[(0,(1600,836,1.80)),(40,(1600,836,1.92),'io'),(92,(1606,826,1.92),'io')]);fr,c=nbegin(cam,1.);w=LW*.98;up=KF(t,[(14,0.),(25,1.,'io'),(79,1.),(92,.0,'io')]);tb=.03*sin(t*1.46) if t>=30 else 0.
    pk=KF(t,[(25,0.),(27,1.,'out'),(32,1.),(34,0.),(49,0.),(52,.8,'out'),(77,.8),(79,0.)]);lk=KF(t,[(25,(.75,-.45)),(49,(.55,.15)),(53,(.55,.15)),(65,(.35,-.75),'io')])
    a_=EA+.52-.98*up+tb;b_=.10-.25*up;taken=t>=42
    with nlayer(c):
        RINGTHERE[0]=not taken;things10(c,400,1.);RINGTHERE[0]=True;shadow(c,LX,G+2,150,12,'#4A4460',.5);LE[:]=[a_,b_];lump(c,LX,G,1.12,w,1.,pk,lk,t=t);LE[:]=[];mheap(c,MXL,G+8,w)
    f=door(nend(fr,cam,t,1.,30,near=False),cam)
    # the tip of the ear, where he holds it
    S=[];x,y,an=70.,-14.,a_-pi/2;st=152*.96/8
    for i in range(7): x+=cos(an)*st;y+=sin(an)*st;an+=b_*(.25+1.7*i/8)/8*1.35
    tip=(LX+x*1.12,G+y*1.12)
    if t<25: H=KF(t,[(0,(tip[0]+60,520.)),(9,(tip[0],tip[1]-34),'out'),(12,tip,'io'),(200,tip)]) if t<13 else tip;pn=KF(t,[(0,.05),(8,.12),(13,1.,'io')]);tl=.05
    else: H=KF(t,[(25,tip),(28,tip),(31,(tip[0]+16,tip[1]-70),'io'),(38,(RX+4,G-40.),'io'),(41,(RX+2,G-24.),'io'),(49,(RX+2,G-24.)),(65,(RX+26,G-240.),'io'),(77,(RX+26,G-246.)),(91,(RX+60,G-690.),'in')]);pn=KF(t,[(25,1.),(28,1.),(30,.30,'out'),(37,.24),(41,1.,'io')]);tl=KF(t,[(25,.05),(31,.0),(38,-.10,'io')])
    def him(c):
        P=Pen(c,w)
        HU.handdown(c,H[0],H[1],1.06,pn,1.,w=w,tilt=tl,obj=(lambda:(c.save(),c.translate(H[0]+KF(t,[(49,0.),(56,13.,'io')]),H[1]+KF(t,[(49,20.),(56,10.,'io')])),c.rotate(KF(t,[(42,0.),(51,0.),(58,-24.,'io'),(65,-15.,'io'),(120,-15.)])),ring(c,0,0,1.02,0.,4.2,False),ring(c,0,0,1.02,0.,4.2,True),c.restore())) if taken else None)
    fr=over(f,cam,him);c=fr.c;fr.world(cam)
    if 47<=t<73: flakes(c,[(47,RX-20,G-40,.2,9),(51,RX+34,G-80,-.2,8),(56,RX+6,G-150,.2,8)],t,'#F6E2D2',26)
    fr.end();f=fr.arr();fr=Frame('#000000');fr.world(cam);snownear(fr.c,cam,1.);fr.end();g=fr.arr();m=(g.max(2)>12).astype(np.uint8)*255;g=lit_(g,[scr(cam,door_poly())]);m3=cv2.merge([m]*3);return cv2.add(cv2.bitwise_and(g,m3),cv2.bitwise_and(f,255-m3))
# ------------------------------------------------------------------ 10: thirty years
def l10(t): return l10_(float(np.interp(t,(0,22,28,36,62),(8,38,46,58,106))))
def l10_(t):
    cam=(1650,333,1.29);fr=Frame('#000000');fr.world(cam);c=fr.c;NH.back(c,cam);snowfloor(c,cam,1.);lintfall(c,cam,t,26,sp=.6);nair(c,cam,t);fr.end();nvig(c,.5);f=lit_(fr.arr(),[[(2000,-60),(2000,1140),(-60,1140),(-60,960),(900,-60)]])
    u=KF(t,[(0,0.),(8,.04),(34,.36,'io'),(44,.4199,'out'),(48,.4199),(49,.421),(57,.545,'io'),(62,.55),(84,1.,'lin'),(200,1.)]);z=1.96
    fr=over(f,(960,540,1.),lambda c:HU.ringon(c,950,566,z,u),'#FDF3E6');c=fr.c;lintfall(c,(960,540,1.),t+300,10,seed=4,sp=.5,col='#FFF0DC');return fr.arr()
# ------------------------------------------------------------------ 11: twice
ROT_=[-24.]
PT=[(0,0.),(6,0.),(15,1.,'in'),(17,1.),(23,.52,'out'),(29,1.,'in'),(60,1.),(74,.0,'io'),(90,-.6)]
def l11(t):
    if t>=15: from looks import l11_front;return l11_front(t-15)
    cam=KF(t,[(0,(850,700,1.36)),(84,(850,696,1.42))]);fr,c=nbegin(cam,1.);u=KF(t,PT);hit=sum(math.exp(-(t-T)*.42)*cos((t-T)*.9) for T in(15,29) if t>=T);pr=.012 if u>.95 else 0.
    with nlayer(c): things(c,False);parked(c,t,hy=-66+(7*hit+4*(u>.95)),hr=.03*hit+pr,pole=.05*hit,bagsway=.08*hit);[puff(c,1010+q_,650+6*k_,46,(t-T)/13.,3+k_,4.,col='#E4DEEA',sh=SNC) for T in(15,29) for k_,q_ in enumerate((-70,96)) if 0<=t-T<13]
    f=door(nend(fr,cam,t,1.,34),cam);px,py=1004,664+10*hit*1.0+(4 if u>.95 else 0)
    def him(c): c.save();c.translate(px,py);c.rotate(ROT_[0]);c.translate(-px,-py);v=max(0.,u);HU.pat(c,px+(0 if u>=0 else -u*900),py+(0 if u>=0 else u*900),1.02,v,w=4.6);c.restore()
    return over(f,cam,him).arr()
# ------------------------------------------------------------------ 12: and dark again
def dusttop(c,k):
    """what the pat has left up there, seen from the side: a rim of dust, and gaps where the fingers were"""
    c.save();c.translate(560,960);c.scale(1.62,1.62);c.translate(k['hx'],k['hy']);c.rotate(math.degrees(k.get('hr',0.)));P=Pen(c,3.)
    P.shape([(8,-134),(60,-151),(118,-156),(182,-143),(238,-108),(266,-80),(246,-66),(220,-84),(196,-76),(168,-100),(140,-92),(112,-112),(84,-104),(52,-118),(24,-112)],'#F3EFF9')
    for x,y,a,l in((92,-150,1.75,40),(124,-153,1.62,50),(156,-148,1.45,50),(186,-138,1.25,42)): P.tube([(x,y+4),(x+cos(a)*l*.5,y+sin(a)*l*.5),(x+cos(a)*l,y+sin(a)*l)],(12,13,11),EN,ends=(True,True),line=False) if 0 else c.drawPath(ribbon([(x,y+5),(x+cos(a)*l*.5,y+sin(a)*l*.5),(x+cos(a)*l,y+sin(a)*l)],[11,13,9],3),fillp('#5F9E95'))
    c.restore()
def parked(c,t,dust=False,**k): shadow(c,610,962,300,20,'#4A4460',.5);r=big(c,560,960,1.62,t,**{**PARK,**k});dust and dusttop(c,{**PARK,**k});return r
def l12(t):
    cam=(1230,600,.83);fr,c=nbegin(cam,1.);w=4.8
    with nlayer(c): things(c,False);parked(c,t,True);shadow(c,LX,G+2,150,12,'#4A4460',.5);lump(c,LX,G,1.12,w);mheap(c,MXL,G+8,w)
    f=nend(fr,cam,t,1.,60)
    if t<18: o=KF(t,[(0,1.),(4,1.),(16,.0,'io'),(18,0.)]);dx=-20+70*t;f=doorc(f,cam,o,man(dx,t,-14*abs(sin(t*.25)),sin(t*.25)))
    return f
def doorc(f,cam,o,man_=None):
    """the door closes: the wedge gets thinner and thinner"""
    if o<=.01: return f
    y0,y1=900+(-420-900)*o,900+500*o;P=[(2600,y0),(2600,y1),(200+1000*(1-o),900+500*o),(-60+1300*(1-o),900+110*o),(420+900*(1-o),900-340*o)];return lit_(f,[scr(cam,P)],[scr(cam,h) for h in man_] if man_ else (),1.,[scr(cam,INFRONT())] if man_ and o>.8 else ())
# ------------------------------------------------------------------ 13: it has never been patted
def l13(t):
    from looks import l13_front;return l13_front(t)
    cam=KF(t,[(0,(846,735,1.58)),(80,(846,722,1.66))]);fr,c=nbegin(cam,1.);on=t>=16
    k={}
    if on: a=KF(t,[(16,1.),(20,1.),(27,.42,'out'),(30,.42),(31,1.),(33,1.),(37,.14,'out'),(200,.14)]);b=KF(t,[(16,1.),(24,1.),(31,.42,'out'),(32,1.),(34,1.),(38,.14,'out'),(200,.14)]);k=dict(lamp=1.,lid=(a,b),lida=(-.10,.10),pup=1.25,look=KF(t,[(20,(0.,.2)),(36,(0.,.2)),(42,(-.10,-.98),'io'),(58,(-.10,-.98)),(200,(-.10,-.98))]),hr=KF(t,[(36,0.),(44,-.05,'io'),(200,-.05)]),hy=KF(t,[(36,-66.),(44,-78.,'io'),(200,-78.)]))
    with nlayer(c): things(c,False);parked(c,t,**k)
    return nend(fr,cam,t,1.,34)
def l14(t):
    cam=KF(t,[(0,(1390,850,2.25)),(60,(1390,846,2.35))]);w=LW*.86;fr,c=nbegin(cam,1.);X=LX;s=1.12
    with nlayer(c):
        things(c,False);shadow(c,X-10,G+2,120*s,14,'#4A4460',.5)
        if t<8: lump(c,X,G,s,w,1.,1. if t>=2 else 0.,(-.8,-.2))
        else: z=KF(t,[(8,.6),(12,1.14,'out'),(17,.97),(20,1.)]);hero(c,X,G,s,w,1,(EA+.3*math.exp(-(t-8)*.2)*cos((t-8)*.9),EB,EL),sy=z,sx=2-z if z>.8 else 1.3,mouth='o' if t<30 else 'smile',m=.4,eye=(bl(t,24),)*2,look=(-.9,-.25) if t<34 else KF(t,[(34,(-.9,-.25)),(38,(-.8,.75),'io'),(200,(-.8,.75))]),earF=(.05,.2,1.05),hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8,lean=.03)
        mx=MXL
        if t<12: mheap(c,mx,G+8,w,max(0.,1-max(0,t-5)/7.),eye=(1.,1.),tilt=.5*max(0.,1-max(0,t-5)/7.))
        else:                                                    # it shows how it goes: twice
            p=max(math.exp(-((t-26)/2.2)**2),math.exp(-((t-35)/2.2)**2));q=dict(eye=(bl(t,16),)*2 if t<22 else (.08,.08) if t<44 else (1.,1.),look=(-.8,-.5),tuft=(.1+.75*p,.4+.5*p,1.05),hN=(-28,-22),hF=(30,-22) if t<20 else (26-6*p,-84+12*p),sy=1-.07*p,sx=1+.05*p);shadow(c,mx+4,G+8,50,8,'#4A4460',.5);mote(c,mx,G+8,1.2,w,-1,seed=2,**q)
    return nend(fr,cam,t,1.,40)
def l15(t):
    cam=KF(t,[(0,(600,700,1.14)),(70,(590,698,1.10))]);fr,c=nbegin(cam,1.);wg=KF(t,[(26,0.),(32,1.),(200,1.)]);wa=sin((t-26)*.62)*wg
    lk=KF(t,[(0,(.85,.15)),(9,(.85,.15)),(12,(.85,-.1)),(16,(-.55,-.95),'io'),(30,(-.55,-.95)),(35,(-.95,.0),'io'),(42,(-.95,.0)),(47,(.0,.95),'io'),(56,(0.,.95)),(61,(.75,.2),'io'),(200,(.75,.2))]);lid=(.12,.12) if t<9 else (0.,0.) if t<14 else (.24,.24)
    if t in(33,34,45,46): lid=(1.,1.)
    k=dict(lamp=1.,lid=lid,lida=(-.12,.12),pup=1.25 if t<9 or t>14 else .6,low=0. if t<20 else .16,look=lk,hr=KF(t,[(0,-.05),(12,-.05),(18,.02,'io'),(200,.03)]),hy=KF(t,[(0,-78.),(12,-84.),(20,-62.,'io'),(200,-60.)]),pole=.05*wa,bagsway=.10*wa,bag=.32+.12*ez('io',(t-20)/10.))
    with nlayer(c): things(c,False);shadow(c,610,962,300,20,'#4A4460',.5);vrm(c,560,960,1.62,t,sh=False,w=4.4,**{**PARK,**k,'plug':True,'tail':[(-150,-330),(-262,-190),(-250,-40),(-300,-14),(-372+20*wa,-60),(-392+64*wa,-150)]})
    return nend(fr,cam,t,1.,50)
def l8b(t): from stroke import shake;return shake(t)
def l14s(t): return l14(t)
def l15s(t):
    if 26<=t<52: from looks import l15_nose;return l15_nose(t-26)
    if 98<=t<142: from looks import l15_ring;return l15_ring(max(0,t-104))
    from stroke import stroke;return stroke(t)
def l16(t): from stroke import wag;return wag(t)
SHOTS=[('l1',96),('l2',70),('l3',84),('l4',62),('l5',88),('l6',62),('l7',58),('l8',110),('l9',92),('l10',62),('l11',84),('l12',34),('l13',58),('l14s',22),('l15s',142),('l16',40)]
