"""remote.py: "What's on". Two on a remote control, one television (that's us), and somebody who wants to sleep.
python3 remote.py 480 0 24 60 -> /tmp/rm.jpg; 'all' -> /home/claude/test/remote.mp4"""
from couch import *
from chase import Cam,kv,sm,lin,crumbs,dust
from slip import puff
from turn import back
from night import poly,GRN
import subprocess,sys
T_='/home/claude/test/'
CH=dict(sea=np.array([1.16,.94,.58],np.float32),west=np.array([.52,.88,1.14],np.float32),off=np.array([.16,.12,.10],np.float32))
AMB=np.array([.30,.215,.185],np.float32);WARM=np.array([.60,.92,1.10],np.float32)
def lay(f,cam=(1.,960,540),sk=(0,0)):
    k,cx,cy=cam;ZOOM[0]=k;S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.translate(960-cx*k+sk[0],540-cy*k+sk[1]);c.scale(k,k);f(c);ZOOM[0]=1.;return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
def warp(a,cam,sk=(0,0)): k,cx,cy=cam;return a if k==1. and sk==(0,0) else cv2.warpAffine(a,np.float32([[k,0,960-cx*k+sk[0]],[0,k,540-cy*k+sk[1]]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def put(o,a,k,amb,edge=(16,-20),m=None,full=0.):
    """lit from the front: everything but an edge on the side the light doesn't get to"""
    al=a[...,3];ys=np.where(al.any(1))[0]
    if not len(ys): return o
    xs=np.where(al.any(0))[0];s=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];A=al[s].astype(np.float32)/255.
    if m is None: l=cv2.warpAffine(al,np.float32([[1,0,edge[0]],[0,1,edge[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)[s].astype(np.float32)/255.*A
    else: l=(m[s] if isinstance(m,np.ndarray) else np.full_like(A,m))
    l=l[...,None];C_=a[...,:3][s].astype(np.float32)*((amb*(1-l)+k*l)*(1-full)+full);o[s]=np.clip(C_*A[...,None]+o[s]*(1-A[...,None]),0,255).astype(np.uint8);return o
# ================================================================== the bench, from the front
KX,KY=962,838
def bench(c,dn=0.,key=True,hole=False):
    I=Pen(c,4.4,11);top=[(150,866,0),(214,806,0),(1712,806,0),(1776,866,0)];fr=[(150,866,0),(1776,866,0),(1762,986,0),(166,986,0)];I.fill([(120,986,0),(1800,986,0),(1850,1024),(960,1040),(70,1024)],'#5E463A',a=.6);I.fill(top,'#5D5C66');I.fill(fr,'#3E3D47');I.fill([(150,866,0),(1776,866,0),(1776,880,0),(151,880,0)],'#74737E');I.line(top,closed=True);I.line(fr,closed=True)
    for x,col_ in((286,'#B4523F'),(398,'#A9A69B'),(1500,'#A9A69B'),(1612,'#A9A69B')): kc(I,x,836,40,15,col_)
    if hole: h_=[(KX-74,826),(KX-40,818),(KX-6,824),(KX+30,816),(KX+70,828),(KX+60,852),(KX+10,858),(KX-50,854)];I.fill(h_,'#1E1B22');I.line(h_,closed=True)
    elif key: kc(I,KX,KY-2,62,18,'#C9C5B6',dn)
def kc(I,x,y,a,b,c_,dn=0.):
    h=11*(1-dn);E=lambda dy:[(x+a*cos(t),y-dy+b*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)];I.fill(E(0),'#2A2932');I.fill([(x-a,y-h,0),(x+a,y-h,0),(x+a,y,0),(x-a,y,0)],'#2A2932');I.fill(E(h),c_);I.line(E(h),3.4,closed=True)
    if a>50: I.fill([(x-20,y-h+3,0),(x,y-h-8,0),(x+20,y-h+3,0)],'#5D5C66')
def crofront(c,x,y,s=1.,op=0.,lid=1.2,px=0.,py=0.,chk=0.,on=0.,br=0.,key=False):
    """the big one from the front, chin on the bench. op: how far open. on: his lamp"""
    I=Pen(c,4.4,9);T=lambda P,u=0.:[(x+a[0]*s*(1+.012*br),y+(a[1]*(1+.02*br)-u)*s)+tuple(a[2:]) for a in P];U=op*230;T__,TS,TL='#64897E','#4B6B66','#E3D9BE'
    b=T([(-176,-60),(-206,-300),(-150,-440),(0,-490),(150,-440),(206,-300),(176,-60)]);I.fill(b,'#4A4752');I.clip(b,lambda:[I.line(T([(-230,-420+k*62),(0,-392+k*62),(230,-420+k*62)]),3.4,(1,1)) for k in range(7)]+[I.fill(T([(80,-540,0),(120,-300),(96,-60,0),(260,-60,0),(260,-540,0)]),'#35323C',a=.8)]);I.line(b,closed=True)
    if op>.03: m=T([(-240,6,0),(-254,-30-U*.5),(-226,-20-U,0),(226,-20-U,0),(254,-30-U*.5),(240,6,0)]);I.fill(m,'#4A2029');I.line(m);tg=T([(-150,20,0),(-120,-26-8*op),(0,-40-14*op),(120,-26-8*op),(150,20,0)]);I.fill(tg,'#C26A72');I.line(tg)
    lo=T([(-250,-14,0),(-268,14),(-210,44+8*chk),(0,54+12*chk),(210,44+8*chk),(268,14),(250,-14,0)]);I.fill(lo,'#37353F');I.clip(lo,lambda:I.fill(T([(-300,16),(-180,36),(0,42),(180,36),(300,16),(300,30),(180,50),(0,58),(-180,50),(-300,30)]),'#55525F'));I.line(lo,closed=True)
    if op>.03:
        for a,w,g in((-190,24,24),(-96,28,30),(40,24,24),(132,26,30)): t=T([(a,-8,0),(a+w*.5,-8-g,0),(a+w,-8,0)]);I.fill(t,'#EFE6CF');I.line(t,3.4,(.8,.8))
    u=T([(-256-18*chk,4,0),(-276-26*chk,-50),(-238,-112,0),(-150,-144),(0,-156),(150,-144),(238,-112,0),(276+26*chk,-50),(256+18*chk,4,0)],U);I.fill(u,T__);I.clip(u,lambda:(I.fill(T([(-340,-28,0),(0,-20),(340,-28,0),(340,20,0),(-340,20,0)],U),TS),I.fill(T([(130,-180,0),(156,-90),(146,20,0),(360,20,0),(360,-180,0)],U),TS),I.fill(T([(-340,-68,0),(-150,-78),(0,-82),(150,-78),(340,-68,0),(340,-50,0),(150,-60),(0,-64),(-150,-60),(-340,-50,0)],U),TL)));I.line(u,closed=True);I.line(T([(-300,-68),(-150,-78),(0,-82),(150,-78),(300,-68)],U),2.8);I.line(T([(-300,-50),(-150,-60),(0,-64),(150,-60),(300,-50)],U),2.8);I.line(T([(-40,-120),(-26,-126)],U),8.,(.6,.6));I.line(T([(28,-126),(42,-120)],U),8.,(.6,.6))
    for a,w,g in((-226,26,26),(-180,20,18),(-118,28,28),(-56,18,16),(8,24,24),(70,20,18),(128,28,28),(192,22,22)): t=T([(a,2,0),(a+w*.55,2+g,0),(a+w,2,0)],U);I.fill(t,'#EFE6CF');I.line(t,3.4,(.8,.8))
    for i,(lx,ly,r) in enumerate(((-70,-226,74),(100,-204,54))):
        st=T([(lx-22,ly+r-14,0),(lx+20,ly+r-14,0),(lx+24,-138,0),(lx-26,-138,0)],U);I.fill(st,'#8E8A92');I.line(st[1:3]);I.line([st[3],st[0]]);O=lambda q:T([(lx+r*q*cos(t),ly+r*q*.98*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)],U);o=O(1.);I.fill(o,'#B9B4AF');I.line(o,closed=True);oi=O(.78);I.fill(oi,'#F6DE8C' if i==0 and on>0 else '#C9B878' if i==0 else '#9AA39A')
        if i==0:
            c.save();c.clipPath(path(spl(oi,True)),doAntiAlias=True);p=T([(lx+px,ly+py)],U)[0];c.drawCircle(p[0],p[1],8*s,skia.Paint(AntiAlias=True,Color=col(INK)));yy=ly+min(1.1,lid)*r*.76;I.fill(T([(lx-r,ly-r-9,0),(lx+r,ly-r-9,0),(lx+r,yy+4,0),(lx-r,yy-4,0)],U),TS);I.line(T([(lx-r,yy-4),(lx+r,yy+4)],U),5.,(1,1),wob=0);c.restore()
        else: I.line(T([(lx-26,ly-30),(lx-4,ly-6),(lx-12,ly+8),(lx+14,ly+32)],U),3.,(.5,.2));I.line(T([(lx-4,ly-6),(lx+26,ly-16)],U),2.8,(.6,.2));tp=T([(lx-54,ly+14,0),(lx+16,ly+30,0),(lx+10,ly+52,0),(lx-58,ly+34,0)],U);I.fill(tp,'#D9CFA8');I.line(tp,2.8,closed=True)
        I.line(oi,4.,closed=True)
    if key: kc(I,x+20*s,y-4*s,50*s,14*s,'#C9C5B6')
# ================================================================== the television: what it shows is only a colour
PRESS=[(0,'sea'),(140,'west'),(232,'sea'),(262,'west'),(276,'sea'),(290,'west'),(303,'sea'),(313,'west'),(323,'sea'),(333,'west'),(345,'sea'),(357,'west'),(369,'sea')]
def tv(t):
    a=CH['sea'];b=a;f0=0
    for f,n in PRESS:
        if t>=f: b=a;a=CH[n];f0=f
    u=min(1.,(t-f0+1)/2.);return (b*(1-u)+a*u)*(1+.05*sin(t*.9)*sin(t*.37)+.02*sin(t*2.1))
def dnkey(t):
    for f,_ in PRESS[1:]:
        if f-1<=t<f+4: return [.5,1.,1.,.7,.3][int(t-f+1)]
    return 0.
def room(cam,k,figs,sk=(0,0),amb=None,wall=1.):
    """the place behind them, their shadows on the wall, all of it in the television's colour"""
    amb=AMB*.9 if amb is None else amb;b=warp(BGR,cam,sk).astype(np.float32);m=warp(GLOW,cam,sk)[...,None];o=b*(amb*(1-m)+k*m*.62*wall)
    z,cx,cy=cam;px,py=960+(960-cx)*z,540+(900-cy)*z;al=np.zeros((H,W),np.uint8)
    for a in figs: al=np.maximum(al,a[...,3])
    s=cv2.warpAffine(al,np.float32([[1.16,0,px*(1-1.16)+34*z],[0,1.12,py*(1-1.12)-6*z]]),(W,H)).astype(np.float32)/255.;o*=(1-(.55*s*(1-warp(FLOORM,cam,sk)))[...,None]);return np.clip(o+GRN[...,None]*2.4,0,255).astype(np.uint8)
def ready():
    global BGR,GLOW,FLOORM,WALL
    BGR=cv2.imread(T_+'under_full.png');Y,X=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt(((X-960)/1050)**2+((Y-640)/640)**2);GLOW=np.clip(.30+.36*(d<.98)+.34*(d<.68),0,1).astype(np.float32);GLOW=cv2.GaussianBlur(GLOW,(0,0),3.);FLOORM=(Y>628).astype(np.float32)*.6
    a=cv2.imread(T_+'along.png')[:520,4830:5400];WALL=cv2.resize(a,(1920,1752),interpolation=cv2.INTER_CUBIC)[120:1200]
    for x in(FW,FC,F8): x.run(0,720)
    MW.run(0,720);M8.run(0,720)
# ------------------------------------------------------------------ him
def hum(t0,**k):
    def f(t):
        u=sin(2*pi*(t-t0)/26.);return dict(sk='lass',neck=(3*u,-278+2.*abs(u)),rot=4.*u,nod=5*max(0,sin(4*pi*(t-t0)/26.)),arms='schoss',**k) if 0 else dict(sk='lass',neck=(3*u,-278),rot=4.*u,nod=6*max(0.,sin(4*pi*(t-t0)/26.)),arms=k.get('arms','schoss'),q=dict(lid=(.34,.34),mouth='hum%d'%(int((t-t0)/6.5)%2),brow=(-5,-5),py=4,px=0))
    return f
class CouchF(Couch):
    """keys may be functions of time, too"""
    def __init__(s,K,seed=7,alive=1.):
        s.K=[];r=None
        for k in K:
            if callable(k[1]): p=(lambda f,q:lambda t:fnorm(f(t),q))(k[1],r);r=r or fnorm(k[1](k[0]))
            else: p=fnorm(k[1],r);r=p
            s.K.append((k[0],p)+tuple(k[2:]))
        s.T=Track(s.K);s.seed=seed;s.al=alive;s.S={}
Qn=lambda **k:{**dict(lid=(.12,.12),mouth='flat'),**k}
def hammer(t):
    u=sin((t-300)*2*pi/20.);y=-60 if u<0 else -210+60*u;return dict(sk='hoch',neck=(16,-356),lean=26.,rot=6+3*u,face=.30,arms=(((-68,-290),(-190,-230),(-150,-120),'fist',40.),((68,-290),(214,-300+30*u),(330,y),'point',84.)),q=dict(mouth='grit',lid=(-.1,-.1),ba=(1.,1.),brow=(8,8),px=20,py=16))
FW=CouchF([(0,hum(0)),(152,dict(sk='lass',neck=(0,-280),q=Qn(lid=(.02,.02),mouth='flat')),4,'snap'),(163,dict(sk='lass',neck=(0,-280),q=Qn(lid=(.10,.10),mouth='flat',px=34,py=2)),6,'snap'),(176,dict(sk='sitz',neck=(0,-318),face=1.,rot=2,q=Qn(lid=(.18,.12),mouth='flat',px=26,py=8,brow=(4,4))),11,'soft'),(204,dict(sk='sitz',neck=(0,-316),face=0.,q=Qn(lid=(.24,.24),mouth='frown',py=0,brow=(0,0))),9,'soft'),(214,dict(sk='lass',neck=(0,-268),nod=8,q=Qn(lid=(.98,.98),mouth='ooh',brow=(-10,-10),ear='low')),7,'soft'),
 (222,dict(sk='sitz',neck=(12,-316),lean=16.,rot=3,arms=(((-68,-290),(-134,-170),(-46,-64),'fist',20.),((68,-290),(216,-300),(330,-190),'point',60.)),q=Qn(lid=(.30,.30),mouth='flat',px=0)),8,'soft'),(230,dict(sk='sitz',neck=(16,-312),lean=22.,rot=4,arms=(((-68,-290),(-134,-170),(-46,-64),'fist',20.),((68,-290),(222,-230),(334,-62),'point',86.)),q=Qn(lid=(.30,.30),mouth='flat')),3,'lin'),(238,hum(238,),10,'soft'),(292,hammer,6,'snap'),
 (374,dict(sk='hoch',neck=(14,-356),lean=22.,face=.34,arms=(((-68,-290),(-190,-230),(-150,-120),'fist',40.),((68,-290),(222,-230),(334,-62),'point',86.)),q=Qn(lid=(-1.2,-1.2),mouth='wob',px=10,py=2,pr=5.2,brow=(-18,-18),ear='low')),6,'pop'),(384,dict(sk='hoch',neck=(6,-360),lean=6.,face=1.,rot=-4,arms=(((-68,-290),(-190,-230),(-150,-120),'splay',140.),((68,-290),(222,-230),(334,-62),'point',86.)),q=Qn(lid=(-1.2,-1.2),mouth='ah',px=26,py=-14,pr=5.,brow=(-22,-22),ear='low')),6,'soft'),(388,dict(sk='hoch',neck=(-22,-352),lean=-26.,face=1.,rot=-10,arms=(((-68,-290),(-170,-230),(-190,-360),'splay',-110.),((68,-290),(150,-230),(120,-380),'splay',-70.)),q=Qn(lid=(-1.2,-1.2),mouth='yell',jaw=20.,px=26,py=-4,pr=5.,brow=(-24,-24),ear='up')),4,'snap')])
# his face, near
FC=CouchF([(0,dict(sk='sitz',arms='ver',q=Qn(mouth='smirk',lid=(.30,.30),brow=(-10,-10)))),(290,dict(sk='sitz',arms='ver',q=Qn(mouth='smirk',lid=(.02,.02),brow=(-4,-4))),2,'lin'),(293,dict(sk='sitz',arms='ver',nod=4,q=Qn(mouth='frown',lid=(.10,.10),ba=(1.,1.),brow=(10,10),px=18)),6,'snap')])
# ------------------------------------------------------------------ the small one
ML=(((-38,-14),(-34,26),(-40,66)),((40,-14),(38,26),(34,66)))
Ms=lambda **k:{**dict(legs=ML,btn=(0.,-4.,0.),rim=5.,l=.9,r=.9,la=((-70,-60),(-96,-24),(-70,2),60.),ra=((74,-70),(110,-30),(80,2),120.)),**k}
def swingl(t): a=16*sin(t*.22);b=16*sin(t*.22+2.4);return (((-38,-14),(-34+a*.4,26),(-40+a,64-abs(a)*.4)),((40,-14),(38+b*.4,26),(34+b,64-abs(b)*.4)))
def bored(t): return Ms(legs=swingl(t),l=.55,r=.55,ear=-.5,h=.94,wb=1.08)
def ride(t):
    u=sin(2*pi*(t-150)/11.);return Ms(h=1.04+.09*u,wb=.96,up=16*max(0,u),btn=(-2.,-8.,5*u),l=1.2,r=1.2,ear=.2,bend=10*sin(2*pi*(t-150)/22.),sp=1.3,la=((-66,-90),(-120,-70),(-60,-104-16*u),-30.),ra=((74,-110),(140,-190),(96+26*cos(t*.57),-262+12*sin(t*.57)),-90.),legs=(((-38,-14),(-70,20),(-60,60+8*u)),((40,-14),(74,20),(64,60+8*u))))
def hamm(t):
    u=sin((t-310)*2*pi/20.);y=-8 if u<0 else -130-50*u;return Ms(h=1.04,bend=-40.,sp=2.2,sl=1.5,l=.6,r=.6,ear=.6,btn=(-28.,0.,-6.),la=((-74,-90),(-150,-150),(-216,y),110.),ra=((74,-120),(120,-90),(92,-40),120.))
MW=Mote([(0,bored),(20,lambda t:{**bored(t),'btn':(-38.,-2.,-3.)},7,'snap'),(38,lambda t:{**bored(t),'btn':(-34.,24.,-8.),'l':.9,'r':.9},7,'snap'),(56,lambda t:{**bored(t),'btn':(-38.,-14.,2.),'l':1.,'r':1.},6,'snap'),(68,Ms(btn=(-30.,20.,-8.),bend=-30.,ear=-.3,l=1.05,r=1.05,la=((-74,-70),(-130,-40),(-150,4),120.)),12,'soft'),
 (86,Ms(btn=(-36.,-12.,0.),bend=-44.,ear=.3,l=1.2,r=1.2,la=((-74,-70),(-150,-60),(-196,-8),110.)),8,'soft'),(100,Ms(btn=(-28.,22.,-8.),bend=-52.,ear=-.2,la=((-74,-70),(-160,-90),(-222,-50),100.)),12,'soft'),(148,ride,6,'pop'),(233,Ms(h=1.10,btn=(0,-12,0.),l=1.4,r=1.4,ear=1.,sp=1.8,up=18.,la=((-66,-90),(-120,-70),(-60,-104),-30.),ra=((74,-110),(140,-190),(110,-262),-90.)),3,'snap'),(240,Ms(h=.80,wb=1.24,ear=-1.,btn=(-10,14,-6.),l=.5,r=.5,sl=-1.2,la=((-70,-50),(-100,-14),(-80,10),80.),ra=((74,-60),(110,-14),(90,10),100.)),9,'pop'),
 (292,hamm,5,'snap'),(375,Ms(h=1.12,bend=-20.,sp=1.8,l=1.3,r=1.3,ear=.9,btn=(-24.,-4.,-4.),la=((-74,-90),(-160,-110),(-216,-14),110.)),6,'pop'),(382,Ms(h=1.16,wb=.84,bend=0.,sp=1.5,l=1.45,r=1.45,ear=1.,btn=(-38.,-34.,8.),la=((-74,-90),(-160,-110),(-216,-14),110.)),6,'soft'),(388,Ms(h=1.2,wb=.8,bend=30.,sp=2.3,l=1.5,r=1.5,ear=1.,btn=(-34.,-20.,8.),la=((-74,-100),(-130,-150),(-90,-230),-70.),ra=((74,-120),(130,-160),(96,-240),-100.)),4,'snap')],x=lambda t:0.,y=lambda t:0.)
MCU=lambda t:dict(Ms(h=1.,sp=1.5+.9*sm(252,260,t),sl=1.5*sm(252,258,t),l=.9-.42*sm(252,258,t),r=.9-.42*sm(252,258,t),ear=.6*sm(252,258,t),btn=(-6.,-2.+6*sm(258,262,t),-4.),bend=-10*sm(254,262,t),la=((-74,-90),(-150,-80-40*sm(254,258,t)),(-214,-120+110*sm(258,261,t)),110.)),seed=5)
FXY=(640,816);MXY=(1276,806);CXY=(960,800)
CW=Cam([(0,(1.,960,540)),(1,(1.10,980,580),110,'soft'),(150,(1.04,960,560)),(151,(1.04,960,560),1,'lin'),(172,(1.20,820,520),20,'soft'),(214,(1.06,940,570),12,'soft'),(300,(1.10,960,590),1,'lin'),(338,(1.46,960,600),24,'soft'),(384,(1.30,960,560),14,'soft')])
def cro(t):
    br=sin(2*pi*t/60.)
    if t<318: tw=.18*(290<=t<318)*abs(sin(t*.7));return dict(lid=1.2-tw,br=br)
    if t<372: l=kv([(318,1.1),(326,.5),(342,.42),(352,.40),(362,.30),(372,-.1)],t);return dict(lid=l,px=kv([(326,0),(332,-28),(344,-28),(350,28),(360,28),(366,0)],t),py=6.,on=1.,br=.4*br)
    if t<396: return dict(lid=-.3,on=1.,chk=1.2*(t>=394),op=kv([(374,0),(387,1.),(391,1.04),(394,0.)],t),px=0,py=16)
    return dict(lid=kv([(396,-.3),(402,.45)],t),on=1.,px=kv([(396,0),(404,-20)],t),chk=1.1+.3*sin(t*1.1),br=0)
def s1(t):
    d=t-t%2 if not(150<=t<232 or 300<=t<398) else t;cam=CW.at(t);k=tv(t);sk=(2*sin(t*2.2),1.5*cos(t*2.9)) if 304<=t<372 else (0,0);q=cro(d);op=q.get('op',0.)
    u_=sm(387,392,t);sk=(0,(18,-10,5,-2)[t-394]) if 394<=t<398 else (0,0) if t>=398 else sk;fc=lay(lambda c:crofront(c,CXY[0],CXY[1]+58*u_,.92+.14*u_,**q),cam,sk);fb=lay(lambda c:bench(c,dnkey(t),key=t<393),cam,sk);ff=lay(lambda c:FW.draw(c,d,*FXY,.92),cam,sk);fm=lay(lambda c:MW.draw(c,d,1.22,at=MXY),cam,sk);dim=1-.55*op;amb=AMB*1.5
    o=room(cam,k*dim,[fc,ff,fm],sk);o=put(o,fc if t<388 else fb,k*dim*.92,amb);o=put(o,fb if t<388 else fc,k*dim,amb,edge=(10,-8))
    if op>.02: sh=lay(lambda c:c.drawRect(skia.Rect.MakeLTRB(-400,-400,2400,1500),skia.Paint(Color=0)),cam)
    o=put(o,ff,k*dim,amb);return put(o,fm,k*dim,amb)
# ------------------------------------------------------------------ the button, near
def btn_(c,dn):
    I=Pen(c,5.,4);I.fill([(-50,300,0),(1970,220,0),(1970,1130,0),(-50,1130,0)],'#5D5C66');I.line([(-50,300),(960,252),(1970,220)],5.);I.fill([(-50,960,0),(1970,900,0),(1970,1130,0),(-50,1130,0)],'#3E3D47');I.line([(-50,960),(960,924),(1970,900)],5.);I.fill([(-50,960,0),(1970,900,0),(1970,914,0),(-50,975,0)],'#74737E')
    for x,y,w in((180,560,150),(1770,520,150)): kc(Pen(c,5.,3),x,y,w,54,'#A9A69B')
    x,y,a,b=960,620,300,104;h=66*(1-dn*.8);E=lambda dy,q=1.:[(x+a*q*cos(t),y-dy+b*q*sin(t)) for t in np.linspace(0,2*pi,24,endpoint=False)];g=E(-10,1.10);I.fill(g,'#35343D');I.line(g,4.,closed=True);I.fill(E(0),'#8E8A7C');I.fill([(x-a,y-h,0),(x+a,y-h,0),(x+a,y,0),(x-a,y,0)],'#8E8A7C');I.line([(x-a,y-h),(x-a,y)],5.,(1,1));I.line([(x+a,y-h),(x+a,y)],5.,(1,1));I.line(E(0)[:13],5.,(1,1));I.fill(E(h),'#D3CFC0');I.clip(E(h),lambda:I.fill([(x-a,y-h+30),(x,y-h+70),(x+a,y-h+10),(x+a,y-h+140,0),(x-a,y-h+140,0)],'#B5B1A2'));I.line(E(h),5.,closed=True);I.fill([(x-86,y-h+22,0),(x,y-h-46,0),(x+86,y-h+22,0)],'#5D5C66');I.line([(x-86,y-h+22,0),(x,y-h-46,0),(x+86,y-h+22,0)],5.,closed=True);return h
def sbtn(t,who):
    """who: list of (hand, picture it presses, from where)"""
    k=tv(t);cam=(1.+.05*sin(t*.02),960,540);dn=0.;hs=[]
    for w,f0,f1,side in who:
        if w=='m': 
            u=sm(f0,f0+9,t);x=1500-430*u+10*sin(t*.7)*(t<f1-6)*u;y=430-60*sin(pi*u)-(26*sin(pi*lin(f1-7,f1-1,t)))+(96 if t>=f1 else 96*lin(f1-2,f1,t)) if t<f1+30 else 430;p=1. if f1-1<=t<f1+5 else 0.
        else: u=sm(f0,f0+7,t);x=420+440*u;y=250+190*u-90*sin(pi*lin(f1-6,f1-1,t))+(70 if t>=f1 else 70*lin(f1-2,f1,t));p=1. if f1-1<=t<f1+5 else 0.
        dn=max(dn,p if t<f1+4 else .4*(t<f1+6));hs.append((w,x,y))
    def f(c):
        btn_(c,dn)
        for w,x,y in hs:
            I=Pen(c,6.,5);y+=24*dn
            if w=='m':
                D_,DS_='#85746A','#6A5B55';limb(I,[(x+900,y-260),(x+420,y-170),(x+70,y-46)],(120,104,92),D_,(DS_,1));P=place([(-40,-36),(6,-62),(30,-116),(66,-114),(74,-60),(124,-36),(134,10),(86,48),(6,50),(-42,30)],x+20,y,2.5,1.5,-1);I.fill(P,D_);I.line(P,6.,closed=True)
            else:
                limb(I,[(x-900,y-520),(x-420,y-330),(x-46,y-116)],(220,176,112),G,(GS,1));P=place(HN['point'],x-40,y-110,1.0,3.6);I.fill(P,G);I.clip(P,lambda:I.fill(place([(-20,6),(40,8),(100,2),(100,60,0),(-20,60,0)],x-40,y-110,1.0,3.6),GS));I.line(P,6.);[I.line(place([(26+q*8,8),(34+q*7,22)],x-40,y-110,1.0,3.6),5.,(.3,.6)) for q in(0,1)]
    a=lay(f,cam);o=np.zeros((H,W,3),np.uint8);b=cv2.GaussianBlur(warp(BGR,(2.4,900,420)),(0,0),9).astype(np.float32)*(AMB+k*.34);o[:]=np.clip(b,0,255);return put(o,a,k,AMB*1.6,edge=(26,-18))
# ------------------------------------------------------------------ two faces, near
def sface(t,w):
    k=tv(t);cam=(1.,960,540)
    if w=='m': f=lambda c:(c.save(),c.translate(980+3*sin(t*2.3)*(t>=258),960),c.scale(3.1,3.1),small(c,MCU(t)),c.restore())
    else: f=lambda c:FC.draw(c,t,900,1330,1.92)
    ZOOM[0]=3. if w=='m' else 2.3;S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);f(c);ZOOM[0]=1.;a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
    x0=int(300+6*t) % 400;b=cv2.GaussianBlur(warp(BGR,(1.9,(1330 if w=='m' else 640)+(t%60)*.9,420)),(0,0),5).astype(np.float32)*(AMB*.9+k*.36);o=np.clip(b,0,255).astype(np.uint8);return put(o,a,k,AMB*1.6,edge=(40,-26))
# ------------------------------------------------------------------ dark (0-72)
def sdark(t):
    o=np.clip(np.array([20,13,11],np.float32)+GRN[...,None]*2.,0,255).astype(np.uint8).copy()
    bl=lambda *f:any(a<=t<a+3 for a in f)
    def g(c):
        lx=kv([(0,0),(20,0),(25,22),(40,22),(45,0)],t);p_=skia.Paint(AntiAlias=True,Color=col('#E9E5D6'));k_=skia.Paint(AntiAlias=True,Color=col('#0B090C'))
        if t>=4 and not bl(14,17,34,56):
            for x,r in((602,42),(682,40)): c.drawOval(skia.Rect.MakeXYWH(x-r,330-r,2*r,2*r*1.04),p_);c.drawCircle(x+lx,334,6.4,k_)
        if t>=8 and not bl(22,48): [c.drawOval(skia.Rect.MakeXYWH(x+kv([(28,0),(33,-16)],t),640,17,42),skia.Paint(AntiAlias=True,Color=col('#8A6A2E'))) for x in(1252,1292)]
    o=put(o,lay(g),1.,1.,m=1.)
    if t>=52:                                                    # his lamp
        u=kv([(52,.0),(53,.8),(55,.25),(58,1.)],t);f=lay(lambda c:crofront(c,*CXY,.92,lid=.1,on=1.,chk=.6*abs(sin(t*.5))));m=poly([[(886+66*cos(q),600+64*sin(q)) for q in np.linspace(0,2*pi,18,endpoint=False)]]);o=put(o,f,WARM*u,AMB*(.5+.6*u),m=m)
        fb=lay(lambda c:bench(c,hole=True));ff=lay(lambda c:F8.draw(c,0,*FXY,.92,));fm=lay(lambda c:small_at(c,Ms(h=1.06,l=1.3,r=1.3,ear=.6,btn=(-36.,-22.,6.)),MXY,1.22))
        for a,e in((fb,(0,12)),(ff,(-24,6)),(fm,(24,6))): s_=cv2.warpAffine(a[...,3],np.float32([[1,0,e[0]],[0,1,e[1]]]),(W,H));rim=np.clip(a[...,3].astype(np.float32)-s_,0,255)/255.;o=put(o,a,WARM*u*1.1,AMB*(.5+.7*u),m=rim)
    return o
def small_at(c,p,at,s): c.save();c.translate(*at);c.scale(s,s);small(c,{'seed':5,**p});c.restore()
# ------------------------------------------------------------------ on the wall (0-190)
def wavearm(t):
    """his arm is the sea"""
    g=sm(14,34,t);P=[(150,1130),(330,900),(540,790),(780,752),(1030,770),(1280,740)];return [(x+(0 if i<2 else (1-g)*-(i-1)*190),y+(1-g)*(300 if i>1 else 0)+(0 if i<1 else (20,54,66,66,58)[i-1]*g*sin(t*.24-i*1.75))) for i,(x,y) in enumerate(P)]
def swall(t):
    c0=(960+4*sin(t*.11),500+3*sin(t*.17));r=470;m=poly([[(c0[0]+r*1.32*cos(q),c0[1]+r*sin(q)) for q in np.linspace(0,2*pi,34,endpoint=False)]]);cam=(1.04+.05*sm(0,180,t),960,540);b=warp(WALL,cam).astype(np.float32);P=wavearm(t)
    def shd(c):
        I=Pen(c,3.,3);k_='#000000';Q,_=even(spl(P),6.);a,b_=tube(P,(210,190,150,130,116,96));I.fill(np.vstack([a,b_[::-1]]),k_,raw=True);x,y=P[-1];g=math.degrees(math.atan2(P[-1][1]-P[-2][1],P[-1][0]-P[-2][0]));h_=place(HN['splay'],x-10,y,math.radians(g+16*sin(t*.24-8.4)),2.7);I.fill(h_,k_)
        if t>=52:                                                # and his other hand is a horse. She knows at once what it's for
            u=lin(52,176,t);w=sm(52,64,t);X=kv([(52,1900),(66,1290),(84,1240),(178,690)],t);i=min(len(Q)-1,max(0,int(np.argmin(abs(Q[:,0]-X)))));ph=t*2*pi/13.;Y=Q[i][1]-70-22*abs(sin(ph*.5))-(1-w)*120+(X<520)*0;c.save();c.translate(X,Y);c.rotate(-7*sin(ph)+4)
            bd=[(-110,-150),(-60,-196),(30,-200),(104,-170),(122,-116),(80,-84),(-20,-80),(-96,-96)];I.fill(bd,k_)
            for x0,q in((-70,0.),(-24,pi*.9),(52,pi*.35),(90,pi*1.3)): a_=.75*sin(ph+q);l1=54;kx,ky=x0+l1*sin(a_)*-1,-96+l1*cos(a_);a2=a_-.6*max(0,cos(ph+q));I.fill(np.vstack([tube([(x0,-100),(kx,ky),(kx-50*sin(a2),ky+50*cos(a2))],(34,28,22))[0],tube([(x0,-100),(kx,ky),(kx-50*sin(a2),ky+50*cos(a2))],(34,28,22))[1][::-1]]),k_,raw=True)
            I.fill([(-70,-150),(-120,-230),(-170,-262),(-190,-244),(-216,-216),(-262,-196),(-268,-172),(-236,-160),(-190,-170),(-164,-150),(-120,-100)],k_);I.fill([(-150,-250,0),(-140,-296,0),(-122,-240,0)],k_)
            I.fill([(110,-160),(160,-176+10*sin(ph)),(204,-140+18*sin(ph)),(214,-90+18*sin(ph)),(190,-120+14*sin(ph)),(140,-130)],k_);c.restore()
            if t>=70:
                j=lin(70,82,t);mx_,my_=(1640+(X-1640)*j,Y-190-(1-j)*-300-330*4*j*(1-j)*.5) if j<1 else (X,Y-196-10*abs(sin(ph*.5+.4)));q_=Ms(h=1.05+.06*sin(ph),btn=(0,0,0.),bend=-14.,sp=1.3,ear=.2,la=((-66,-90),(-120,-70),(-120,-60),200.),ra=((74,-110),(140,-190),(110+26*cos(t*.57),-262),-90.),legs=(((-38,-14),(-60,20),(-50,56)),((40,-14),(62,20),(52,56))));small_at(c,q_,(mx_,my_),1.05)
    s=lay(shd,cam)[...,3].astype(np.float32)/255.;L=(m*(1-.90*s))[...,None];o=np.clip(b*(AMB*.42*(1-L)+WARM*1.02*L)+GRN[...,None]*2.2,0,255).astype(np.uint8).copy()
    nod=6*sin(t*2*pi/26.)*(t>90)
    def bk(c):
        c.save();c.translate(420,1000);c.scale(1.18,1.18);back(c,dict(ear='arch',rot=-4+nod*.6));c.restore()
    def bm(c):
        hop=70<=t<176
        if not hop: small_at(c,Ms(h=.98,l=0.,r=0.,btn=(400,-900,0.),ear=.1,la=((-70,-60),(-110,-30),(-90,10),60.)),(1500,1040),1.9)
    def lamp(c): crofront_back(c,960,1130,t)
    for f,e in((lamp,(0,14)),(bk,(0,16)),(bm,(0,16))):
        a=lay(f);s_=cv2.warpAffine(a[...,3],np.float32([[1,0,e[0]],[0,1,e[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE);rim=np.clip(a[...,3].astype(np.float32)-s_,0,255)/255.;o=put(o,a,WARM*.95,AMB*.42,m=rim)
    return o
def crofront_back(c,x,y,t):
    I=Pen(c,5.,3);P=lambda L:[(x+a[0],y+a[1])+tuple(a[2:]) for a in L];b=P([(-300,40,0),(-306,-60),(-250,-120),(0,-150),(250,-120),(306,-60),(300,40,0)]);I.fill(b,'#64897E');I.line(b);z=P([(-150,-110,0),(-160,-240),(-120,-290),(20,-290),(60,-240),(50,-110,0)]);I.fill(z,'#77737D');I.line(z);I.line(P([(-156,-200),(-50,-190),(58,-200)]),4.)
# ------------------------------------------------------------------ all three (0-110)
def nodd(t): u=sin(2*pi*t/26.);return dict(sk='lass',neck=(3*u,-278),rot=4.*u+(6*sm(60,80,t)),nod=6*max(0.,sin(4*pi*t/26.))*(1-sm(60,76,t)),arms='schoss',q=dict(lid=(.36+.62*sm(58,72,t),)*2,mouth='hum%d'%(int(t/6.5)%2) if t<62 else 'smile',brow=(-8,-8),ear='arch'))
F8=CouchF([(0,dict(sk='sitz',face=.9,q=Qn(lid=(-1.1,-1.1),mouth='ooh',px=24,py=-14,brow=(-18,-18),ear='low')))]);G8=None
M8=Mote([(0,lambda t:Ms(legs=swingl(t),l=0.,r=0.,h=.98+.03*sin(2*pi*t/26.),bend=-20*sm(0,40,t)-26*sm(50,70,t),ear=-.4*sm(40,60,t),btn=(-22.,8.,-10.)))],x=lambda t:0.,y=lambda t:0.)
def sall(t):
    global G8
    if G8 is None: G8=CouchF([(0,nodd)]).run(0,130)
    d=t-t%2;cam=(1.10-.08*sm(0,90,t),960,570);u=1-sm(84,92,t);chew=.5+.5*sin(t*.55);w=WARM*(.9*u)
    q=dict(lid=kv([(0,.45),(60,.45),(84,1.15)],t),on=1.,px=0,chk=.7*chew*(t<56),br=sin(t*.1));fc=lay(lambda c:crofront(c,*CXY,.92,**q),cam);fb=lay(lambda c:bench(c,hole=True),cam);mx_=MXY[0]-210*1.;ff=lay(lambda c:G8.draw(c,d,*FXY,.92),cam);fm=lay(lambda c:M8.draw(c,d,1.22,at=(1236,806)),cam)
    o=room(cam,w*.75,[fc],amb=AMB*(.55+.35*u),wall=1.)
    o=put(o,fc,w,AMB*(.8+.5*u),m=.55);am=AMB*(.8+.7*u)+WARM*.17*u
    for a,e in((fb,(0,8)),(ff,(-62,12)),(fm,(56,12))): s_=cv2.warpAffine(a[...,3],np.float32([[1,0,e[0]],[0,1,e[1]]]),(W,H));rim=np.clip(a[...,3].astype(np.float32)-s_,0,255)/255.;o=put(o,a,w*1.2,am*1.5,m=rim)
    k=1-sm(98,114,t);return cv2.convertScaleAbs(o,alpha=k) if k<1 else o
# ================================================================== the film
#            what, from which picture of the long shot / its own clock
def frame(i):
    if i<118: return s1(i)
    if i<150: return sbtn(i,[('m',119,140,1)])
    if i<250: return s1(i)
    if i<267: return sface(i,'m')
    if i<283: return sbtn(i,[('f',264,276,0)])
    if i<300: return sface(i,'f')
    if i<HL: return s1(i)
    if i<HL+72: return sdark(i-HL)
    if i<HL+256: return swall(i-HL-72)
    return sall(i-HL-256)
HL=408;N=HL+374
def part(a):
    o,k,n=a;ready();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(k,n): p.stdin.write(np.ascontiguousarray(frame(i)).tobytes())
    p.stdin.close();p.wait();return o
if __name__=='__main__':
    if sys.argv[1]=='all':
        from multiprocessing import Pool
        cuts=[0,190,390,580,N];J=[(f'/tmp/rm{i}.mp4',a,b) for i,(a,b) in enumerate(zip(cuts,cuts[1:]))]
        with Pool(2) as P: L=P.map(part,J,chunksize=1)
        open('/tmp/rm.txt','w').write(''.join(f"file '{l}'\n" for l in L));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/rm.txt','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',T_+'remote.mp4'],check=True);sys.exit()
    ready();L=[int(x) for x in sys.argv[2:]];w=int(sys.argv[1]);R_=[];cs=1920//w
    for d in L: a=cv2.resize(np.ascontiguousarray(frame(d)),(w,w*9//16),interpolation=3);cv2.putText(a,str(d),(8,22),0,.6,(90,90,255),2,16);R_.append(a)
    while len(R_)%cs: R_.append(R_[0]*0)
    cv2.imwrite('/tmp/rm.jpg',np.vstack([np.hstack(R_[i:i+cs]) for i in range(0,len(R_),cs)]),[1,90])
