"""capture.py: "Give it back". Morning, a balcony. Somebody very big has his cap. python3 capture.py 480 0 24 -> /tmp/cp.jpg; 'all' -> /home/claude/test/capture.mp4"""
from act import *
from chase import Cam,kv,sm,lin,crumbs,dust,FLUG,BAUCH
from pigeon import *
from slip import puff
import subprocess,sys
T_='/home/claude/test/';WW=3400;SF=.44;FL=850.
def ready():
    global BG,NR,PF,UN
    BG=cv2.imread(T_+'balcony.png');NR=cv2.imread(T_+'balcony_near.png',-1);PF=cv2.imread(T_+'balcony_pot.png',-1);UN=cv2.imread(T_+'under_full.png')
    for x,n in ALL: x.run(0,n)
# ================================================================== a sunny picture
def clamp(cam): k,x,y=cam;return k,min(WW-960/k,max(960/k,x)),min(1080-540/k,max(540/k,y))
def bgv(cam,sk=(0,0),im=None,b=0): k,x,y=cam;o=cv2.warpAffine(BG if im is None else im,np.float32([[k,0,960-x*k+sk[0]],[0,k,540-y*k+sk[1]]]),(W,H),flags=cv2.INTER_CUBIC if k>1.05 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return cv2.blur(o,(b|1,1)) if b>4 else o
def lay(f,cam,sk=(0,0)):
    k,cx,cy=cam;ZOOM[0]=k;S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.translate(960-cx*k+sk[0],540-cy*k+sk[1]);c.scale(k,k);f(c);ZOOM[0]=1.;return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
def scr(cam,x,y,sk=(0,0)): k,cx,cy=cam;return 960+(x-cx)*k+sk[0],540+(y-cy)*k+sk[1]
def shadow(o,a,b,k=.60):
    """the sun is low, behind the rail, on the right"""
    bx,by=b;dx,dy=-.46,.52;s=cv2.warpAffine(a[...,3],np.float32([[1,-dx,dx*by],[0,-dy,by+dy*by]]),(W,H)).astype(np.float32)/255.;s=s[...,None]*k;return np.clip(o*(1-s)+o*np.array([.62,.50,.60],np.float32)*s,0,255).astype(np.uint8)
def put(o,a,rim=(-9,7),k=1.24,dim=1.):
    al=a[...,3];ys=np.where(al.any(1))[0]
    if not len(ys): return o
    xs=np.where(al.any(0))[0];s=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];A=al[s].astype(np.float32)/255.;l=np.clip(A-cv2.warpAffine(al,np.float32([[1,0,rim[0]],[0,1,rim[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)[s].astype(np.float32)/255.,0,1)[...,None] if rim else 0.;C_=a[...,:3][s].astype(np.float32)*dim;C_=np.minimum(255,C_*(1+(k-1)*l)+l*np.array([6,20,30],np.float32));o=o if o.flags.writeable else o.copy();o[s]=np.clip(C_*A[...,None]+o[s]*(1-A[...,None]),0,255).astype(np.uint8);return o
def paste(o,im,cam,x0=0,y0=0,par=1.,sk=(0,0),blur=0):
    k,cx,cy=cam;a=cv2.warpAffine(im,np.float32([[k,0,960+(x0-cx)*k*par+sk[0]],[0,k,540+(y0-cy)*k+sk[1]]]),(W,H));a=cv2.blur(a,(blur|1,blur|1)) if blur else a;A=a[...,3:].astype(np.float32)/255.;return np.clip(a[...,:3]*(A if not blur else 1)+o*(1-A),0,255).astype(np.uint8) if blur else np.clip(a[...,:3]*A+o*(1-A),0,255).astype(np.uint8)
def flip(c,x,f): c.save();c.translate(2*x,0);c.scale(-1,1);f(c);c.restore()
# ================================================================== he walks like somebody to whom all this belongs
SR=loop([(0.,96,-62,-32),(.09,84,-48,-6),(.28,6,-48,0),(.48,-78,-52,12),(.60,-112,-92,52),(.76,-14,-128,26),(.91,92,-104,-36)])
def strut(ph,h=None,**k):
    y=9*cos(4*pi*(ph-.05));lg=lambda hx,p:(lambda f:((hx,-146),knee((hx,-146+y),f[:2],64.),(f[0],f[1]),f[2]))(SR(p));b=[(p[0]+4*sin(2*pi*ph)*(-p[1]/400),p[1])+tuple(p[2:]) for p in B_['proud']];nd=sin(4*pi*(ph-.12));s=sin(2*pi*ph)
    return {**dict(b=b,neck=(-20+7*nd,-478),rot=-9+5*nd,h={**dict(lid=(.62,.60),mouth='smug',brow=(-12,-10),px=14,py=0,ear='arch'),**(h or {})},la=((-34,-440),(-160,-350),(-128,-236+4*s),'fist',30.),ra=((-10,-430),(-116,-330),(-150,-226+4*s),'fist',20.),rf=lg(-22,ph),lf=lg(28,ph+.5),shift=(0.,y)),**k}
class Bird:
    """she doesn't move, she jerks: a new place for the head in four pictures, then nothing"""
    def __init__(s,K,x=None,y=None,seed=4): s.T=Track([(k[0],{**{a:(float(b) if isinstance(b,int) and not isinstance(b,bool) and a!='seed' else b) for a,b in D0.items()},**(k[1] if not callable(k[1]) else {})})+tuple(k[2:]) if not callable(k[1]) else (k[0],(lambda f:lambda t:{**D0,**f(t)})(k[1]))+tuple(k[2:]) for k in K]);s.x=x or (lambda t:0.);s.y=y or (lambda t:0.);s.S={}
    def run(s,a,b):
        for t in range(a,b): q=dict(s.T.at(t));q['at']=(s.x(t),s.y(t));bl=(t+17)%61;q['lid']=1. if bl in(0,1) else q['lid'];q['bob']+=1.6*sin(2*pi*t/50.);s.S[t]=q
        return s
    def draw(s,c,t,sc=1.,fl=False,**k): q={**s.S[t],**k};c.save();c.translate(*map(float,q['at']));c.scale(-sc if fl else sc,sc);pigeon(c,q);c.restore()
def birdwalk(ph,**k):
    """the body goes on evenly, the head stays where it is and then has to catch up"""
    p=ph%1.;h=p*2%1.;hx=(92*(h/.62)-46) if h<.62 else 46-92*sm(.62,1.,h);f=lambda q:(lambda u:(-88+176*u/.55,0.,0.) if u<.55 else (88-176*sm(.55,1.,u),-70*sin(pi*(u-.55)/.45),-34*sin(pi*(u-.55)/.45)))(q%1.)
    a,b=f(p),f(p+.5);return {**dict(hx=-170.+hx,hy=-706.+10*sin(2*pi*h),l1=(a[0]-10,a[1],a[2]),l2=(b[0]+30,b[1],b[2]),bob=7*sin(2*pi*h),lean=8*sin(2*pi*h)),**k}
bo=lambda **k:{**dict(la=((-6,-440),(-60,-330),(-96,-240),'splay',100.),ra=((10,-436),(-10,-330),(40,-250),'splay',70.)),**k}
# ================================================================== 1  a beautiful morning (0-156)
SONNE=bo(b='proud',neck=(-24,-480),rot=-16,h=dict(lid=(.98,.98),mouth='smug',brow=(-12,-10)),la=((-34,-440),(-160,-350),(-128,-236),'fist',30.),ra=((-10,-430),(-116,-330),(-150,-226),'fist',20.))
STRECK=dict(b='reach',neck=(-10,-506),rot=-26,h=dict(lid=(.98,.98),mouth='yell',jaw=12.,brow=(-16,-14),ear='low'),la=((-30,-460),(-150,-560),(-110,-700),'fist',-90.),ra=((20,-460),(140,-570),(120,-712),'fist',-90.),rf=((-34,-140),(-40,-96),(-40,-60),14.),lf=((34,-140),(40,-96),(44,-60),14.))
HUEPF=dict(b='reach',neck=(10,-492),rot=-10,shift=(0,-70),h=dict(lid=(-1.2,-1.2),px=26,py=16,pr=5.,pop=1.1,mouth='ajar',brow=(-26,-22),ear='up'),la=((-20,-440),(-130,-430),(-200,-370),'splay',160.),ra=((30,-440),(150,-420),(230,-480),'splay',-40.),lf=((34,-140),(70,-150),(66,-120),26.),rf=((-34,-140),(-50,-150),(-66,-118),40.))
STEIF=bo(b='reach',neck=(4,-496),rot=8,h=dict(lid=(-1.1,-1.1),px=28,py=20,pr=5.2,mouth='wob',brow=(-22,-20),ear='up'),la=((-20,-440),(-70,-340),(-80,-250),'splay',95.),ra=((20,-440),(44,-340),(50,-250),'splay',85.))
HOCHG=bo(b='reach',neck=(-10,-496),rot=-26,h=dict(lid=(-1.2,-1.2),px=24,py=-20,pr=5.,mouth='ajar',brow=(-24,-22),ear='low'),la=((-20,-440),(-70,-340),(-80,-250),'splay',95.),ra=((20,-440),(44,-340),(50,-250),'splay',85.))
fx1=lambda t:250+6.4*min(t,74)
F1=Fluff([(0,lambda t:strut(t/22.)),(72,SONNE,8,'soft'),(80,STRECK,13,'pop'),(96,SONNE,8,'soft'),(105,HUEPF,5,'snap'),(112,STEIF,8,'pop'),(127,HOCHG,20,'soft')],x=fx1,y=lambda t:FL)
def by1(t): return FL-(900*(1-lin(97,104,t))**1.5 if t<104 else 0)
P1=Bird([(0,dict(wing=1.,l1=(-90.,-10.,20.),l2=(50.,-10.,20.),hx=-190.,hy=-690.)),(102,dict(wing=.4),5,'soft'),(107,dict(),8,'soft'),(141,dict(hx=-190,hy=-720,tilt=-16),4,'snap'),(149,dict(hx=-200,hy=-690,tilt=18),4,'snap')],x=lambda t:1310.,y=by1)
C1=Cam([(0,(1.95,330,672)),(1,(1.95,790,672),76,'soft'),(100,(1.80,840,690),8,'soft'),(122,(1.,960,540),28,'soft')])
def track(C,t): return clamp(C.T.at(t))
def leaves_by(o,cam,t,x0): return paste(o,NR,cam,x0,40,1.7,blur=17)
def s1(t):
    cam=track(C1,t);cam=(cam[0],cam[1]+(0),cam[2]) if t>74 else clamp((1.95,fx1(t)+190,672));sk=(0,(22,-14,8,-4)[t-104]) if 104<=t<108 else (0,0);o=bgv(cam,sk)
    if 95<=t<104:                                                # something comes between him and the sun
        u=lin(95,104,t);S=lay(lambda c:c.drawPath(path(spl([(x*1.+1300-560*u,y*.42+640+100*u) for x,y in[(-700,120),(-420,-60),(-160,-40),(-60,-220),(60,-220),(140,-40),(420,-70),(720,110),(300,160),(120,150),(80,300),(-60,300),(-110,160),(-300,170)]],True)),skia.Paint(AntiAlias=True,Color=0xFF000000)),cam);s=S[...,3:].astype(np.float32)/255*.6;o=np.clip(o*(1-s)+o*np.array([.62,.50,.60])*s,0,255).astype(np.uint8)
    a=lay(lambda c:F1.draw(c,t-t%2 if 74<t<80 else t,SF),cam,sk);x,y=scr(cam,fx1(t),FL+6,sk);A=[(a,(x,y))]
    if t>=97: A.insert(0,(lay(lambda c:P1.draw(c,t,1.),cam,sk),scr(cam,1310,FL+14,sk)))
    if t>=102:
        for q,b in A: o=shadow(o,q,b)
    else: o=shadow(o,a,(x,y))
    for q,b in A: o=put(o,q)
    if 104<=t<120: o=put(o,lay(lambda c:[dust(c,1310+v*36,FL+10,t-104,50,v*2.4,i,13.) for i,v in enumerate((-7,-4,4,7))],cam,sk))
    return leaves_by(o,cam,t,-160+0*t) if t<60 else o
# ================================================================== 2  she likes it (0-66)
XF,XP=790.,1330.
ZITT=dict(HOCHG,neck=(-14,-486),rot=-6,h=dict(lid=(-1.,-1.),px=28,py=4,pr=5.2,mouth='grit',brow=(-20,-20),ear='low'))
DUCKK=dict(b='crouch',neck=(4,-400),rot=6,h=dict(lid=(.98,.98),mouth='grit',brow=(0,0),ear='low'),la=((0,-370),(-60,-300),(-90,-230),'fist',90.),ra=((0,-370),(60,-300),(90,-230),'fist',90.))
LEER=dict(ZITT,h=dict(lid=(-.3,-.3),px=10,py=-26,pr=6.,mouth='flat',brow=(-14,-14),ear='arch',cap=False))
def TAST(t): u=abs(sin((t-44)*.55));p=dict(LEER,neck=(-8,-478),rot=2);p['la']=((-14,-440),(-170,-580),(-30,-806+44*u),'splay',-20.);p['h']=dict(lid=(-.6,-.6),px=8,py=-28,mouth='wob',brow=(-18,-18),ear='low',cap=False);return p
OHNE=dict(HOCHG,rot=-2,neck=(-8,-494),h=dict(lid=(-1.2,-1.2),px=0,py=0,pr=4.6,pop=1.14,mouth='yell',jaw=22.,brow=(-28,-26),ear='up',cap=False),la=((-14,-440),(-170,-580),(-30,-786),'splay',-20.))
F2=Fluff([(0,dict(ZITT)),(27,DUCKK,3,'snap'),(36,dict(LEER),8,'soft'),(43,TAST,5,'soft'),(57,OHNE,5,'pop')],x=lambda t:XF,y=lambda t:FL)
P2=Bird([(0,dict(hx=-170,hy=-640)),(3,dict(hx=-318,hy=-420,tilt=-8),5,'snap'),(12,dict(hx=-312,hy=-428,tilt=22),4,'snap'),(19,dict(hx=-318,hy=-414,tilt=-26),4,'snap'),(24,dict(hx=-262,hy=-470,tilt=-30),4,'soft'),(28,dict(hx=-372,hy=-376,tilt=-14,cap=True),2,'lin'),(31,dict(hx=-190,hy=-640,tilt=6,cap=True),5,'snap'),(46,dict(hx=-196,hy=-610,tilt=-22,cap=True),4,'snap')],x=lambda t:XP,y=lambda t:FL)
C2=Cam([(0,(2.35,905,520)),(1,(2.5,900,520),26,'soft'),(32,(2.1,900,470),8,'soft')])
def two(t,F,P,C,sk=(0,0),mid=None,extra=None,fd=None,near_=None):
    cam=track(C,t);o=bgv(cam,sk);d=t if fd is None else fd;fa=lay(lambda c:F.draw(c,d,SF),cam,sk);pa=lay(lambda c:P.draw(c,t,1.),cam,sk);fx,fy=F.pose(d)['at'];px,py=P.S[t]['at'];o=shadow(o,pa,scr(cam,px,min(py,FL)+14,sk));o=shadow(o,fa,scr(cam,fx,FL+6,sk),.60 if fy>FL-20 else .45);o=put(o,pa)
    if mid: o=put(o,lay(mid,cam,sk))
    o=put(o,fa)
    if extra: o=put(o,lay(extra,cam,sk),None)
    return o
def s2(t):
    F2.S[t]['h']['cap']=t<29;sk=((0,0),(5,-7),(-4,3))[max(0,min(2,t-28))] if 28<=t<31 else (0,0);return two(t,F2,P2,C2,sk,extra=(lambda c:[Pen(c,4.,t).line([(XF+34+cos(a)*30,FL-372+sin(a)*20),(XF+34+cos(a)*(52+8*(t-28)),FL-372+sin(a)*(44+8*(t-28)))],5.,(.9,.1),'#FBF6E6') for a in(-2.6,-2.1,-1.6,-1.1,-.6)]) if 29<=t<33 else None)
# ================================================================== 3  he explains it to her (0-150)
NC=dict(cap=False)
GIB=dict(b='stand',neck=(18,-468),rot=0,h=dict(lid=(-.05,-.1),px=28,py=-14,mouth='flat',brow=(12,14),ear='low',**NC),la=((-16,-440),(-150,-360),(-86,-236),'fist',40.),ra=((24,-440),(170,-400),(300,-440),'tray',-12.))
ZCAP=dict(GIB,neck=(24,-474),rot=-12,ra=((24,-440),(180,-500),(300,-620),'point',-50.),h=dict(lid=(-.3,-.35),px=28,py=-22,mouth='ajar',brow=(8,10),ear='arch',**NC))
def ZKO(t): u=abs(sin((t-40)*.42));return dict(GIB,neck=(4,-474),rot=4,la=((-16,-440),(-190,-560),(-70,-786+40*u),'splay',-20.),ra=((24,-440),(150,-380),(260,-400),'tray',-12.),h=dict(lid=(-.3,-.3),px=28,py=-14,mouth='ajar',brow=(-10,-10),ear='low',**NC))
MOU=('yell','ajar','yell','grit','yell','wob','ajar','yell','grit')
def RANT(t):
    a=t*.62;s=int((t-84)//7);up=sin(a)
    return dict(b='crouch' if (t//7)%2 else 'reach',neck=((30,-380) if (t//7)%2 else (14,-494)),rot=-10+12*sin(a*1.1),h=dict(lid=(-.3,-.4),px=28,py=-16,mouth=MOU[int(t//3)%9],jaw=18.+12*sin(a*2),brow=(13,15),ear='up' if (t//7)%2 else 'low',**NC),la=((-20,-430),(-170,-420-110*up),(-230,-440-250*up),'splay',180.+70*up),ra=((20,-430),(180,-420+110*up),(270,-440+250*up),'splay',-70*up),rf=((-44,-136),(-60,-100),(-70,-48-46*max(0,sin(a*1.4))),0.),lf=((44,-136),(70,-100),(72,-48-46*max(0,-sin(a*1.4))),0.))
STUT=dict(b='stand',neck=(30,-462),rot=18,h=dict(lid=(-.9,-.9),px=28,py=26,mouth='ajar',brow=(-18,-16),ear='up',**NC),la=((-10,-440),(-80,-330),(-100,-230),'splay',95.),ra=((14,-430),(80,-340),(170,-350),'grab',-10.))
HECHT=dict(FLUG,h=dict(FLUG['h'],**NC));LIEG=dict(BAUCH,h=dict(BAUCH['h'],lid=(-.6,-.6),px=28,py=4,mouth='grit',**NC));LIEG['neck']=(BAUCH['neck'][0],-70)
F3=Fluff([(0,dict(OHNE,h=dict(OHNE['h']))),(4,GIB,8,'pop'),(20,ZCAP,7,'snap'),(38,ZKO,6,'snap'),(54,GIB,6,'snap'),(78,dict(GIB,b='crouch',neck=(10,-376),rot=20,h=dict(lid=(.98,.98),mouth='grit',brow=(14,14),ear='low',**NC),la=((0,-340),(-90,-270),(-60,-180),'fist',90.),ra=((0,-340),(90,-270),(110,-180),'fist',90.)),7,'soft'),(86,RANT,4,'lin'),(120,STUT,6,'snap'),(129,HECHT,4,'lin'),(135,LIEG,4,'fall')],x=lambda t:XF+(0 if t<129 else 70*lin(129,136,t)),y=lambda t:FL-(60*sin(pi*lin(129,136,t))))
nd=lambda t:dict(hx=-290.-36*max(0,sin((t-58)*.62)),hy=-500.+100*max(0,sin((t-58)*.62)),tilt=-8.-20*max(0,sin((t-58)*.62)),cap=True)
P3=Bird([(0,dict(hx=-196,hy=-610,tilt=-22,cap=True)),(9,dict(hx=-290,hy=-500,tilt=16,cap=True),4,'snap'),(26,dict(hx=-262,hy=-524,tilt=-24,cap=True),4,'snap'),(43,dict(hx=-296,hy=-496,tilt=24,cap=True),4,'snap'),(57,nd,3,'snap'),(82,dict(hx=-262,hy=-530,tilt=0,cap=True),4,'snap'),(90,dict(hx=-216,hy=-580,tilt=-8,cap=True),4,'snap'),(101,dict(hx=-220,hy=-576,tilt=24,cap=True),4,'snap'),(110,dict(hx=-190,hy=-620,tilt=10,beak=.9,puff=1.),3,'snap'),(118,dict(hx=-240,hy=-540,tilt=-34),4,'snap'),(125,dict(hx=-240,hy=-530,tilt=-38,l1=(-250.,-130.,-20.)),5,'soft'),(131,dict(hx=-250,hy=-500,tilt=-44,l1=(-262.,0.,0.),lean=-30.),2,'lin')],x=lambda t:XP,y=lambda t:FL)
CX_=1066.
def cap3(t):
    if t<111: return None
    if t<119: u=lin(111,119,t);return 1000+60*u,FL-580+580*u*u-16,1.6*u
    if t<126: u=lin(119,126,t);return 1060+6*u,FL-16-60*4*u*(1-u),1.6+1.54*u
    return CX_,FL-16+(8 if t>=132 else 0),3.14
C3=Cam([(0,(1.62,950,520)),(1,(1.74,950,560),40,'soft'),(84,(1.95,900,590),24,'soft'),(108,(1.42,960,480),6,'soft'),(124,(1.7,1010,620),12,'soft')])
def s3(t):
    P3.S[t]['cap']=t<111;b=cap3(t);sk=(0,(16,-10,5)[t-133]) if 133<=t<136 else (0,0)
    def mid(c):
        if b and t<133: pcap(Pen(c,4.1,3),b[0],b[1],b[2],SF*1.15)
    def ex(c):
        if 88<=t<118:
            I=Pen(c,3.6,t//2)
            for i in range(3): a=-.9+.35*i;r=150+16*((t//2+i)%3);I.line([(XF+40+cos(a)*r,FL-250+sin(a)*r),(XF+40+cos(a)*(r+44),FL-250+sin(a)*(r+44))],5.,(.8,.1),'#17131A')
        if 133<=t<146: [dust(c,CX_+v*24,FL+6,t-133,34,v*2.,i,11.) for i,v in enumerate((-5,5))]
    o=two(t,F3,P3,C3,sk,mid,ex);return o
# ================================================================== 4  he doesn't let go (0-112)
def ZIEH(t):
    u=sin(t*.9);l=-34-6*u;o=(0,-60);bd=turnP(B_['reach'],o,l);nk=turnP([(6,-486)],o,l)[0];s1,s2=turnP([(-6,-440),(30,-440)],o,l);hx,hy=(CX_-(XF+70)-20)/SF,-40.;a=t*1.3
    return dict(b=bd,neck=nk,rot=-30+6*u,h=dict(lid=(.98,.98) if (t//9)%3 else (.1,.1),px=28,py=10,mouth='grit',brow=(12,12),ear='low',**NC),la=(s1,((s1[0]+hx)/2,(s1[1]+hy)/2+30),(hx-30,hy),'grab',20.),ra=(s2,((s2[0]+hx)/2+10,(s2[1]+hy)/2+44),(hx-10,hy+10),'grab',20.),rf=((60,-130),(110,-100),(130+44*cos(a),-52+min(0,22*sin(a))),-14.),lf=((90,-130),(150,-100),(170+44*cos(a+pi),-52+min(0,22*sin(a+pi))),-14.))
def hangpose(t):
    w=.10*sin(t*.5);l=[];bd=[(p[0]*.9,p[1])+tuple(p[2:]) for p in B_['reach']];k=sin(t*.7);return dict(b=bd,neck=(4,-500),rot=-6+6*k,h=dict(lid=(-1.2,-1.2) if t<66 else (.98,.98),px=10 if t<54 else -10,py=24 if t<54 else 4,pr=5.,mouth='wob' if t<64 else 'yell',jaw=16.,brow=(-22,-20),ear='low' if t<64 else 'up',**NC),la=((-24,-450),(-70,-600),(-26,-780),'grab',-90.),ra=((30,-450),(80,-600),(34,-784),'grab',-90.),rf=((-34,-140),(-44+20*k,-80),(-52+40*k,-20),40.+20*k),lf=((34,-140),(44-20*k,-80),(50-40*k,-16),40.-20*k))
FLIEG=dict(b='air',neck=(-176,-338),rot=-78,h=dict(lid=(-1.2,-1.2),pop=1.18,pr=5.,px=-24,py=-6,mouth='yell',jaw=30.,brow=(-26,-24),ear='low',**NC),la=((-120,-300),(-90,-210),(-150,-150),'splay',120.),ra=((-110,-370),(-60,-500),(-90,-590),'splay',-100.),rf=((140,-330),(240,-372),(330,-420),-70.),lf=((140,-300),(230,-280),(316,-290),-50.))
F4=Fluff([(0,ZIEH),(41,hangpose,1,'lin'),(86,FLIEG,2,'lin')],x=lambda t:0.,y=lambda t:0.,alive=0.)
def shake4(t): return 118*sin((t-62)*2*pi/8.)*sm(60,66,t) if 60<t<86 else 0.
P4=Bird([(0,dict(hx=-250,hy=-500,tilt=-44,l1=(-262.,0.,0.),lean=-30.)),(12,dict(hx=-250,hy=-530,tilt=-6,l1=(-262.,0.,0.),lean=-30.),4,'snap'),(24,dict(hx=-190,hy=-560,tilt=-46,l1=(-262.,0.,0.),lean=-30.),4,'snap'),(31,dict(hx=-150,hy=-150,tilt=-52,l1=(-262.,0.,0.),lean=-70.,tail=-.8),5,'snap'),(37,dict(hx=-150,hy=-140,tilt=-52,l1=(-240.,-30.,0.),lean=-70.,tail=-.8,cap=False),2,'lin'),(39,dict(hx=-196,hy=-770,tilt=4,cap=False),6,'pop'),(60,lambda t:dict(hx=-196.+shake4(t),hy=-770.+abs(shake4(t))*.3,tilt=.16*shake4(t),lean=.12*shake4(t)),3,'lin'),(88,dict(hx=-160,hy=-720,tilt=-14),5,'snap'),(98,dict(hx=-160,hy=-710,tilt=16),4,'snap')],x=lambda t:XP,y=lambda t:FL)
def beak4(t):
    q=P4.S[t];k=math.radians(q['tilt']);x,y=-158*cos(k)-40*sin(k),-158*sin(k)+40*cos(k);return XP+q['hx']+x,FL+q['hy']+q['bob']*.3+y,k
def fly4(t): u=lin(86,104,t);bx,by,_=BK86;return bx+(420-bx)*u,by+120+(500-by-120)*u-230*4*u*(1-u),-620*u
C4=Cam([(0,(1.7,1010,620)),(1,(1.78,990,640),28,'soft'),(36,(1.32,1010,405),8,'soft'),(84,(1.2,900,440),4,'soft'),(88,(1.4,560,470),15,'soft')])
def s4(t):
    global BK86
    BK86=beak4(86);cam=track(C4,t);sk=(3*sin(t*2.1),0) if 62<t<86 else (0,(14,-8,4)[t-104]) if 104<=t<107 else (0,0);o=bgv(cam,sk);pa=lay(lambda c:P4.draw(c,t,1.),cam,sk);o=shadow(o,pa,scr(cam,XP,FL+14,sk));bx,by,k=beak4(t)
    if t<42:
        fa=lay(lambda c:F4.draw(c,t,SF,at=(XF+70,FL)),cam,sk);o=shadow(o,fa,scr(cam,XF+70,FL+6,sk));cp=lay(lambda c:pcap(Pen(c,4.1,3),CX_,FL-8,3.14+.05*sin(t*.9),SF*1.15),cam,sk);o=put(o,cp);o=put(o,pa);return put(o,fa)
    if t<86:
        w=.10*sin((t-40)*.36)*(1-sm(58,62,t))*2.2-(.62*sin((t-64)*2*pi/8.)*sm(60,66,t) if t>60 else 0)+.5*math.exp(-(t-38)*.22)
        def f(c): c.save();c.translate(bx-6,by+16);c.rotate(math.degrees(w));pcap(Pen(c,4.1,3),0,0,-.1,SF*1.15);c.translate(0,18+780*SF);F4.draw(c,t,SF,at=(0.,0.));c.restore()
        fa=lay(f,cam,sk);o=shadow(o,fa,scr(cam,bx,FL+6,sk),.4);o=put(o,pa);return put(o,fa)
    o=put(o,pa);cp=lay(lambda c:pcap(Pen(c,4.1,3),bx-6,by+16,k-.1,SF*1.15),cam,sk);o=put(o,cp)
    if t<104:
        x,y,r=fly4(t);fa=lay(lambda c:(c.translate(x,y),c.rotate(r),c.translate(0,340*SF),F4.draw(c,t,SF,at=(0.,0.))),cam,sk);o=shadow(o,fa,scr(cam,x,FL+6,sk),.35);o=put(o,fa)
    else:
        R=random.Random(3)
        def lv(c):
            I=Pen(c,3.2,2)
            for i in range(16): a=R.uniform(-2.9,-.2);v=R.uniform(10,26);u=t-104;x=420+cos(a)*v*u;y=500+sin(a)*v*u+1.1*u*u;s=R.uniform(12,24);q=place([(-s,0,0),(0,-s*.5),(s,0,0),(0,s*.5)],x,y,a+u*.3);I.fill(q,R.choice(('#6F9A5E','#86A862','#C94F4A')));I.line(q,3.,closed=True)
        o=put(o,lay(lv,cam,sk),None)
    return paste(o,PF,cam,0,0,1.,sk) if t>=98 else o
# ================================================================== 5  he sits in the geraniums; she goes home (0-112)
def TOPF(t): return dict(b='reach',neck=(4,-500),rot=-4,h=dict(lid=(.98,.98) if t<16 else (-.1,-.14),px=26,py=0,mouth='flat' if t<22 else 'grit',brow=(0,0) if t<20 else (14,15),ear='low',**NC))
F5=Fluff([(0,dict(TOPF(0),neck=(4,-300))),(8,TOPF,9,'pop'),(20,TOPF,3,'lin')],x=lambda t:420.,y=lambda t:FL-14,alive=1.)
px5=lambda t:1330+11.6*max(0,t-44)
P5=Bird([(0,lambda t:birdwalk((t-44)/30.,cap=True))],x=px5,y=lambda t:FL-20)
def s5(t):
    if t<44:
        cam=clamp((1.75+.1*sm(0,40,t),500,470));o=bgv(cam);dy=0
        def f(c):
            F5.draw(c,t,SF,at=(420,706+260*(1-sm(6,13,t))*(t<13)))
            I=Pen(c,3.2,2);u=sm(6,13,t);x,y=432,706-SF*752+260*(1-u);q=place([(-34,4,0),(-10,-16),(30,-6,0),(8,14)],x,y,.2);I.fill(q,'#86A862');I.line(q,3.,closed=True)
        a=lay(f,cam);a[int(540+(562-cam[2])*cam[0]):,:,3]=0;o=put(o,a);return paste(o,PF,cam)
    x=px5(t);cam=clamp((1.02,x+330,540));o=bgv(cam);a=lay(lambda c:P5.draw(c,t,.92,True),cam);o=shadow(o,a,scr(cam,x,FL-6));o=put(o,a);return paste(o,NR,cam,1650-0*t,60,1.8,blur=17)
# ================================================================== 6  that's why (0-124)
KX_,KY_=2528.,776.
def nest(c,front=False):
    I=Pen(c,4.,6);R=random.Random(9 if front else 3);n=26 if front else 20;I.fill([(KX_-104,KY_+4),(KX_-60,KY_-30 if not front else KY_-8),(KX_+10,KY_-40 if not front else KY_-14),(KX_+76,KY_-20),(KX_+70,KY_+26),(KX_-20,KY_+40),(KX_-92,KY_+30)],'#C9A255' if front else '#8E6A3A')
    for i in range(n): x=KX_+R.uniform(-104,70);y=KY_+R.uniform(-18,30);a=R.uniform(-.7,.7);s=R.uniform(34,74);I.line([(x-s*cos(a),y-s*sin(a)*.6),(x,y-R.uniform(0,10)),(x+s*cos(a),y+s*sin(a)*.6)],R.uniform(5,8),(.7,.4),R.choice(('#E3C47A','#B98A48','#D9B25E')))
    if front: q=place([(-14,-46,0),(6,-46,0),(10,30,0),(-10,30,0)],KX_-74,KY_-6,-.5);I.fill(q,'#6E8FA8');I.line(q,3.4,closed=True);I.line(place([(-2,-46),(0,6)],KX_-74,KY_-6,-.5),3.);I.line([(KX_+30,KY_+22),(KX_+58,KY_+4),(KX_+90,KY_+18)],7.,(.8,.8),'#D9D5CE')
P6=Bird([(0,dict(hx=-196,hy=-560,cap=True)),(8,dict(hx=-430,hy=-330,tilt=-16,cap=True,lean=-40.),10,'soft'),(24,dict(hx=-456,hy=-300,tilt=-18,cap=True,lean=-46.),5,'soft'),(31,dict(hx=-392,hy=-380,tilt=-4,lean=-30.),4,'snap'),(44,dict(hx=-400,hy=-380,tilt=20,lean=-30.),4,'snap'),(60,dict(hx=-400,hy=-370,tilt=-10,lean=-30.),4,'snap')],x=lambda t:2010.,y=lambda t:FL+20)
def ch6(t):
    s=5*sin(t*1.5)*(t<28);cap_=t>=33
    return dict(cap=1. if cap_ else 0.,capr=kv([(33,0),(37,1.05),(41,.9),(52,.9),(57,.0),(60,.1)],t),h=kv([(0,1.),(31,1.),(33,.86),(37,1.04),(41,1.)],t),tilt=s+8*sin(t*.12)*(t>62)+kv([(46,0),(49,-14),(52,12),(55,0)],t),lid=1. if t<57 else 0.,ex=kv([(58,0),(64,-8),(76,-8),(80,6)],t),beak=(.7*abs(sin(t*.9)) if t<20 else 1. if 62<=t<70 or 84<=t<90 else 0.))
C6=Cam([(0,(1.9,2400,640)),(1,(2.2,2440,660),30,'soft'),(40,(2.6,2500,690),24,'soft')])
WEICH=lambda t:dict(b='stand',neck=(20,-468),rot=kv([(76,2),(90,4),(108,12)],t),h=dict(lid=(-.1,-.14) if t<84 else (-1.,-1.) if t<96 else (-.35,-.35),px=28,py=4,pr=5.4 if 84<=t<96 else 7.4,mouth='grit' if t<84 else 'ajar' if t<97 else 'smug',brow=(14,15) if t<84 else (-20,-18) if t<96 else (-14,-12),ear='up' if 84<=t<97 else 'low',**NC),la=((-10,-440),(-60,-330),(-30,-300),'fist',40.),ra=((10,-436),(70,-340),(110,-420),'grab',-60.))
F6=Fluff([(0,WEICH(76)),(84,WEICH,5,'snap'),(97,WEICH,9,'soft')],x=lambda t:1800.,y=lambda t:FL-60)
def s6(t):
    if t<76:
        cam=track(C6,t);o=bgv(cam);mo=np.zeros((H,W),np.float32)
        def b(c): nest(c);ch=ch6(t);c.save();c.translate(KX_-4,KY_+2);c.scale(.74,.74);chick(c,ch);c.restore();nest(c,True)
        a=lay(b,cam);S=lay(lambda c:c.drawPath(path(spl([(2542+82*cos(q),638+150*sin(q)) for q in np.linspace(0,2*pi,30,endpoint=False)],True)),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)),cam)[...,3];S2=lay(lambda c:c.drawRect(skia.Rect.MakeLTRB(2380,560,2640,860),skia.Paint(Color=0xFFFFFFFF)),cam)[...,3];o=put(o,a,(-12,4),1.2,dim=.90);pa=lay(lambda c:P6.draw(c,t,.92,True),cam);o=shadow(o,pa,scr(cam,2010,FL+30));return put(o,pa)
    cam=clamp((2.5+.15*sm(76,124,t),1830,470));o=bgv(cam);a=lay(lambda c:F6.draw(c,t if t<112 else t-t%2,SF*1.25),cam);o=put(o,a);return paste(o,NR,cam,1500,330,1.25,blur=9)
# ================================================================== 7  all right then (0-112)
def geh7(t): p=strut(t/20.,h=dict(lid=(-.2,-.2),mouth='flat',brow=(-8,-8),ear='low',**NC));p.update(b='stand',neck=(4,-470),rot=2,la=((-6,-440),(-60,-340),(-80+30*sin(t*.31),-240),'fist',80.),ra=((10,-436),(20,-340),(40-30*sin(t*.31),-250),'fist',80.));return p
RICHT=dict(b='stand',neck=(34,-456),rot=14,h=dict(lid=(-.3,-.3),px=28,py=12,mouth='flat',brow=(-12,-10),ear='arch',**NC),la=((-10,-440),(-70,-330),(-90,-230),'splay',95.),ra=((24,-436),(150,-420),(262,-420),'point',-10.))
AU=dict(RICHT,neck=(60,-452),rot=10,h=dict(lid=(-1.2,-1.2),px=30,py=14,pr=4.8,mouth='wob',brow=(-26,-24),ear='up',**NC),ra=((24,-436),(150,-460),(200,-540),'splay',-60.))
LACH=dict(RICHT,neck=(10,-470),rot=2,h=dict(lid=(.40,.36),px=26,py=8,mouth='smug',brow=(-14,-12),ear='arch',**NC),la=((-16,-440),(-150,-360),(-86,-236),'fist',40.),ra=((24,-440),(150,-350),(80,-236),'fist',140.))
WAS=dict(LACH,b='crouch',neck=(10,-400),rot=2,h=dict(lid=(.98,.98),mouth='flat',brow=(-10,-10),ear='low',**NC))
OBEN=dict(LACH,neck=(-6,-484),rot=-8,h=dict(lid=(-.8,-.8),px=4,py=-30,mouth='ajar',brow=(-20,-18),ear='low',feather=True,**NC),la=((-14,-440),(-170,-580),(-50,-800),'point',-30.))
STOLZ=dict(b='proud',neck=(-22,-482),rot=-12,h=dict(lid=(.5,.46),px=20,py=0,mouth='smug',brow=(-14,-12),ear='arch',feather=True,**NC),la=((-34,-440),(-190,-350),(-100,-236),'fist',40.),ra=((-4,-436),(140,-350),(76,-236),'fist',140.))
fx7=lambda t:kv([(0,2120),(2,2130),(20,2300)],t)
F7=Fluff([(0,geh7),(19,RICHT,8,'soft'),(44,AU,3,'snap'),(56,LACH,9,'pop'),(74,WAS,2,'lin'),(80,OBEN,8,'pop'),(96,STOLZ,9,'pop')],x=fx7,y=lambda t:FL-10)
P7=Bird([(0,dict(hx=-210,hy=-640,tilt=-10)),(14,dict(hx=-190,hy=-660,tilt=16),4,'snap'),(30,dict(hx=-240,hy=-600,tilt=-16),4,'snap'),(58,dict(hx=-60,hy=-560,tilt=40,lean=20.),5,'snap'),(66,dict(hx=-120,hy=-700,tilt=0),4,'snap'),(71,dict(hx=-334,hy=-474,tilt=-44,lean=-20.),4,'snap'),(77,dict(hx=-190,hy=-640,tilt=-14),5,'snap'),(90,dict(hx=-196,hy=-620,tilt=20),4,'snap')],x=lambda t:1990.,y=lambda t:FL+14)
def ch7(t): nip=sm(41,44,t)*(1-sm(52,55,t));return dict(cap=1.,capr=kv([(0,.9),(28,.9),(34,.05)],t),tilt=-10*sm(38,41,t)*(1-sm(41,44,t))-0*nip+kv([(56,0),(60,10),(66,-8),(72,0)],t),lid=0.,ex=-10.+8*sm(70,76,t),beak=.8*(38<=t<43)+.25*nip+(1. if 100<=t<108 else 0),h=1.+.05*nip)
def s7(t):
    cam=clamp((1.50+.08*sm(0,60,t),2310,566));o=bgv(cam);nip=sm(41,44,t)*(1-sm(52,55,t))
    def b(c): nest(c);c.save();c.translate(KX_-4-58*nip,KY_+2-8*nip);c.scale(.74,.74);chick(c,ch7(t));c.restore();nest(c,True)
    F7.S[t]['h']['feather']=t>=75;pa=lay(lambda c:P7.draw(c,t,.92,True),cam);fa=lay(lambda c:F7.draw(c,t,SF),cam);o=shadow(o,pa,scr(cam,1990,FL+26));o=shadow(o,fa,scr(cam,fx7(t),FL-4));o=put(o,lay(b,cam),(-12,4),1.2,dim=.92);o=put(o,pa)
    if 62<=t<75:
        q=P7.S[t];k=math.radians(q['tilt']);x=1990-(q['hx']-150*cos(k)-20*sin(k))*.92;y=FL+14+(q['hy']-150*sin(k)+26*cos(k))*.92;o=put(o,lay(lambda c:(c.translate(x,y),c.rotate(math.degrees(-k)+150),c.scale(.44,.44),c.translate(-704,-270),feath(Pen(c,4.1,3),lambda P:P)),cam))
    o=put(o,fa)
    if 74<=t<80: o=put(o,lay(lambda c:[Pen(c,4.,t).line([(fx7(t)+cos(a)*44,FL-360+sin(a)*30),(fx7(t)+cos(a)*(70+8*(t-74)),FL-360+sin(a)*(56+8*(t-74)))],5.,(.9,.1),'#FBF6E6') for a in(-2.7,-2.1,-1.5,-.9,-.3)],cam),None)
    return o
# ================================================================== 8  home (0-84)
F8_=Fluff([(0,lambda t:strut(t/22.,h=dict(feather=True,lid=(.62,.6),mouth='smug',brow=(-12,-10),**NC)))],x=lambda t:0.,y=lambda t:0.)
P8=Bird([(0,lambda t:birdwalk(t/22.,hx=-90.+16*sin(4*pi*t/22.),hy=-770.+8*sin(4*pi*t/22.),tilt=8.+8*sin(4*pi*t/22.),lean=34.,lid=.45,puff=1.,tail=-.5))],x=lambda t:0.,y=lambda t:FL)
def s8(t):
    x=1500-6.4*t;cam=clamp((1.12,x+250,560));o=bgv(cam);xs=(x,x+470,x+960);h=abs(sin(2*pi*t/22.))
    f=lay(lambda c:flip(c,x,lambda c:F8_.draw(c,t,SF,at=(x,FL))),cam);P8.S[t]['at']=(xs[1],FL+6);p=lay(lambda c:P8.draw(c,t,.92),cam)
    def ck(c): c.save();c.translate(xs[2],FL+4-34*h);c.scale(.78,.78*(1-.10*(1-h)));I=Pen(c,4.4,5);[I.line([(sg*26,-10),(sg*(30+8*h),24+10*h),(sg*30-22,30+12*h)],8.,(.9,.5),'#C99A52') for sg in(-1,1)];chick(c,dict(cap=1.,lid=0.,ex=-10.,tilt=10*sin(2*pi*t/22.),capr=.1));c.restore()
    k=lay(ck,cam)
    for a,bx in((p,xs[1]),(k,xs[2]),(f,x)): o=shadow(o,a,scr(cam,bx,FL+10))
    for a in(p,k,f): o=put(o,a)
    return paste(o,NR,cam,760,70,1.8,blur=17)
# ================================================================== 9  under the sofa (0-130)
from remote import CouchF,Ms,bench,swingl,ML
Q9=lambda **k:{**dict(lid=(.20,.20),mouth='smirk',cap=False,feather=True,brow=(-10,-10)),**k}
AR9=dict(ruh=(((-68,-286),(-134,-170),(-46,-64),'fist',20.),((68,-286),(134,-170),(50,-70),'fist',160.)),greif=(((-68,-290),(-200,-240),(-330,-110),'grab',120.),((68,-286),(134,-170),(50,-70),'fist',160.)),auf=(((-68,-290),(-190,-420),(-60,-650),'grab',-20.),((68,-286),(134,-170),(50,-70),'fist',160.)))
F9=CouchF([(0,dict(sk='sitz',arms=AR9['ruh'],q=Q9())),(16,dict(sk='sitz',face=-.4,lean=-16.,rot=-4,arms=AR9['greif'],q=Q9(px=-26,py=16,mouth='flat')),11,'soft'),(40,dict(sk='hoch',neck=(0,-360),lean=0.,rot=3,arms=AR9['auf'],q=Q9(px=0,py=-24,lid=(-.2,-.2),mouth='flat')),11,'soft'),(56,dict(sk='sitz',arms=AR9['ruh'],nod=6,q=Q9(lid=(.98,.98),mouth='smile')),8,'pop'),(74,dict(sk='lass',neck=(0,-278),q=Q9(lid=(.34,.34),mouth='smirk',px=0)),9,'soft'),(112,dict(sk='lass',neck=(0,-278),q=Q9(lid=(.10,.10),mouth='flat',px=30)),5,'snap')])
M9=Mote([(0,Ms(btn=(-38.,-6.,0.),l=1.,r=1.)),(18,Ms(btn=(-42.,10.,-6.),l=1.1,r=1.1,ear=.2),6,'snap'),(44,Ms(btn=(-38.,-24.,4.),l=1.2,r=1.2,ear=.4),6,'snap'),(66,Ms(btn=(-42.,14.,-8.),l=1.3,r=1.3,ear=.6,bend=-14.),6,'snap'),(82,Ms(btn=(-38.,-14.,2.),l=1.,r=1.,ear=.1),6,'snap'),(94,Ms(btn=(0.,-4.,0.),l=.42,r=.42,ear=-.3),6,'snap')],x=lambda t:0.,y=lambda t:0.)
def heap(c,n=34,x=250,y=824):
    """he has a few of those"""
    I=Pen(c,4.1,3);R=random.Random(2);row=0;i=0;w=8
    while w>0:
        for k in range(w): px=x+(k-(w-1)/2.)*78+R.uniform(-10,10);py=y-row*46-26+R.uniform(-5,5);pcap(I,px,py,R.uniform(-.5,.5)+(3.14 if R.random()<.18 else 0),.86);i+=1
        row+=1;w-=1+(row>4)
def s9(t):
    u=sm(17,36,t);k=2.25-1.23*u+.07*sm(40,130,t);cam=(k,kv([(17,838),(36,930)],t),kv([(0,405),(17,405),(36,560)],t));k_,cx,cy=cam;o=cv2.warpAffine(UN,np.float32([[k_,0,960-cx*k_],[0,k_,540-cy*k_]]),(W,H),borderMode=cv2.BORDER_REPLICATE);d=t-t%2 if not 14<t<66 else t;q=F9.S[d]['q'];q['cap']=t>=52
    hp=lay(heap,cam);bn=lay(lambda c:bench(c),cam);p=F9.S[d]
    def f(c):
        F9.draw(c,d,700,816,.92)
        if 28<=t<52: x,y=p['la'][2];pcap(Pen(c,4.1,3),700+(x+(-10 if t<44 else 26))*.92,816+(y+(24 if t<40 else -26))*.92,-.3+.3*sm(40,52,t),.92)
    fa=lay(f,cam);ma=lay(lambda c:M9.draw(c,d,1.22,at=(1300,806)),cam);al=np.maximum(np.maximum(hp[...,3],fa[...,3]),ma[...,3]);s=cv2.warpAffine(al,np.float32([[1,0,46],[0,1,10]]),(W,H)).astype(np.float32)/255.;s[int(540+(806-cy)*k_):]=0;s*=.0
    for a in(bn,hp,fa,ma): o=put(o,a,(9,7),1.10)
    a=1-sm(122,136,t);return cv2.convertScaleAbs(o,alpha=a) if a<1 else o
ALL=[(F1,156),(P1,156),(F2,68),(P2,68),(F3,150),(P3,150),(F4,112),(P4,114),(F5,46),(P5,114),(P6,78),(F6,126),(F7,114),(P7,114),(F8_,86),(P8,86),(F9,140),(M9,140)]
SH=[(s1,154),(s2,66),(s3,142),(s4,112),(s5,112),(s6,122),(s7,112),(s8,84),(s9,138)]
N=sum(n for _,n in SH)
def frame(i):
    for f,n in SH:
        if i<n: return f(i)
        i-=n
def part(a):
    o,k,n=a;ready();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(k,n): p.stdin.write(np.ascontiguousarray(frame(i)).tobytes())
    p.stdin.close();p.wait();return o
if __name__=='__main__':
    if sys.argv[1]=='all':
        from multiprocessing import Pool
        cuts=[round(N*i/6) for i in range(7)];J=[(f'/tmp/cp{i}.mp4',a,b) for i,(a,b) in enumerate(zip(cuts,cuts[1:]))]
        with Pool(2) as P: L=P.map(part,J,chunksize=1)
        open('/tmp/cp.txt','w').write(''.join(f"file '{l}'\n" for l in L));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/cp.txt','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',T_+'capture.mp4'],check=True);sys.exit()
    ready();L=[int(x) for x in sys.argv[2:]];w=int(sys.argv[1]);R_=[];cs=1920//w
    for d in L: a=cv2.resize(np.ascontiguousarray(frame(d)),(w,w*9//16),interpolation=3);cv2.putText(a,str(d),(8,22),0,.6,(40,40,255),2,16);R_.append(a)
    while len(R_)%cs: R_.append(R_[0]*0)
    cv2.imwrite('/tmp/cp.jpg',np.vstack([np.hstack(R_[i:i+cs]) for i in range(0,len(R_),cs)]),[1,90])
