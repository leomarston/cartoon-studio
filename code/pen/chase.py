"""chase.py: one biscuit, three who want it. python3 chase.py 0 24 50 -> /tmp/ch.jpg; 'all' -> /home/claude/test/chase.mp4
six shots that hand over to each other: it falls / they look / they jump / past the sock and the boot / at us / in there"""
from act import *
from slip import puff,shard
from turn import FO,FM,EA,EAI,EU,EUI,ER,ERI,CF,capf
import subprocess,sys
T_='/home/claude/test/'
class Pic: pass
P_=Pic()
def load(): P_.u=cv2.imread(T_+'under_full.png');P_.uf=faded(cv2.imread(T_+'under_bg.png'));P_.al=cv2.imread(T_+'along.png');P_.nr=cv2.imread(T_+'near.png',-1)
def sm(a,b,t): u=min(1.,max(0.,(t-a)/(b-a)));return u*u*(3-2*u)
def lin(a,b,t): return min(1.,max(0.,(t-a)/(b-a)))
def kv(K,t):
    """(frame, value): straight between, round at every corner"""
    for (a,x),(b,y) in zip(K,K[1:]):
        if a<=t<b: return x+(y-x)*sm(a,b,t)
    return K[0][1] if t<K[0][0] else K[-1][1]
class Cam:
    def __init__(s,K): s.T=Track([(k[0],tuple(map(float,k[1])))+tuple(k[2:]) for k in K])
    def at(s,t): k,x,y=s.T.at(t);hw,hh=960/k,540/k;return k,min(1920-hw,max(hw,x)),min(1080-hh,max(hh,y))
def look(bg,cam,f,shake=(0,0)):
    k,cx,cy=cam;ZOOM[0]=k;b=bg if (k==1 and shake==(0,0)) else cv2.warpAffine(bg,np.float32([[k,0,960-cx*k+shake[0]],[0,k,540-cy*k+shake[1]]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def g(c): c.translate(960-cx*k+shake[0],540-cy*k+shake[1]);c.scale(k,k);f(c)
    return over(b,g)
def whip(a,n):
    n=int(abs(n));return a if n<8 else cv2.blur(a,(n|1,1))
def sh(c,x,y,w,a=.42): c.drawOval(skia.Rect.MakeXYWH(x-w,y-w*.13,2*w,w*.26),skia.Paint(AntiAlias=True,Color=col('#7E5B4E',a)))
def bis3(c,x,y,r=0.,sx=1.,sy=1.,th=0.,s=1.):
    """the biscuit as a thing: sx, sy how much of its face one sees, th its edge (down)"""
    I=Pen(c,4.,2);w,h=196*s,142*s;R=lambda a,b:(x+(a*cos(r)-b*sin(r))*sx,y+(a*sin(r)+b*cos(r))*sy);E=[]
    for i in range(9): E+=[(*R(-w/2+w*i/9,-h/2),0),R(-w/2+w*(i+.5)/9,-h/2-9*s)]
    for i in range(7): E+=[(*R(w/2,-h/2+h*i/7),0),R(w/2+9*s,-h/2+h*(i+.5)/7)]
    for i in range(9): E+=[(*R(w/2-w*i/9,h/2),0),R(w/2-w*(i+.5)/9,h/2+9*s)]
    for i in range(7): E+=[(*R(-w/2,h/2-h*i/7),0),R(-w/2-9*s,h/2-h*(i+.5)/7)]
    if abs(th)>1:
        d=(0,th) if sy<.95 else (th,0);D=[(p[0]+d[0],p[1]+d[1])+tuple(p[2:]) for p in E];I.fill(D,'#9A6A38');I.line(D,4.,closed=True)
    I.fill(E,'#DDAE6C');I.clip(E,lambda:I.fill([(*R(-130*s,30*s),0),R(0,40*s),(*R(130*s,26*s),0),(*R(130*s,120*s),0),(*R(-130*s,120*s),0)],'#C48F50'));I.line(E,4.,closed=True)
    [c.drawOval(skia.Rect.MakeXYWH(R(a*s,b*s)[0]-4*s*max(.25,abs(sx)),R(a*s,b*s)[1]-3.4*s*max(.4,sy),8.*s*max(.25,abs(sx)),6.8*s*max(.4,sy)),skia.Paint(AntiAlias=True,Color=col('#8E5F2F'))) for a in(-66,-33,0,33,66) for b in(-40,0,40)]
def crumbs(c,x,y,t,n=7,v=17.,seed=1):
    if t<0: return
    R=random.Random(seed);I=Pen(c,3.,3)
    for i in range(n):
        a=R.uniform(-2.7,-.45);q=v*R.uniform(.5,1.2);g=1.5;yy=y+q*sin(a)*t+g*t*t/2;xx=x+q*cos(a)*t;T=(-2*q*sin(a))/g
        if t>T: xx=x+q*cos(a)*T+4*(1-math.exp(-(t-T)/3));yy=y+3
        crb(I,xx,yy,R.uniform(4,8))
def at(c,x,y,s,f): c.save();c.translate(float(x),float(y));c.scale(s,s);f(c);c.restore()
def dust(c,x,y,t,r=40.,vx=-6.,k=1,life=11.):
    """a puff is born, grows, thins out into two and is gone"""
    if t<0 or t>=life: return
    u=t/life;I=Pen(c,3.6,k);R_=r*(.45+.75*u**.5)*(1-u**3*.55);puff(I,x+vx*t,y-t*1.6-R_*.4,R_,k)
    if u>.35: puff(I,x+vx*t*1.5-r*.7,y-t*2.6-R_*.2,R_*.45,k+1)
# ================================================================== the poses that weren't on the sheet
bo=lambda **k:{**dict(la=((-6,-440),(-60,-330),(-96,-240),'splay',100.),ra=((10,-436),(-10,-330),(40,-250),'splay',70.)),**k}
OED=bo(h=dict(lid=(.25,.16),px=8,py=6,mouth='flat'))
HOP=dict(b='reach',neck=(6,-492),rot=-12,shift=(0,-64),h=dict(lid=(-1.2,-1.2),px=22,py=20,pr=5.,pop=1.1,mouth='ajar',brow=(-26,-22),ear='up'),la=((-20,-440),(-130,-430),(-200,-370),'splay',160.),ra=((30,-440),(150,-420),(230,-480),'splay',-40.),lf=((34,-140),(70,-150),(66,-120),26.),rf=((-34,-140),(-50,-150),(-66,-118),40.))
LAND=dict(b='crouch',neck=(24,-368),rot=14,h=dict(lid=(-1.2,-1.2),px=20,py=24,pr=5.,mouth='grit',brow=(-20,-18),ear='low'),la=((0,-340),(-80,-300),(-130,-210),'splay',120.),ra=((0,-330),(90,-280),(140,-210),'splay',60.),rf=((-60,-120),(-40,-90),(-64,-48),0.),lf=((60,-110),(104,-86),(66,-48),0.))
SCHAUT=dict(b='stand',neck=(4,-470),rot=17,h=dict(lid=(-.75,-.75),px=20,py=30,mouth='ajar',brow=(-16,-14),ear='up'),la=((-20,-436),(-90,-330),(-104,-230),'splay',95.),ra=((14,-430),(60,-330),(150,-330),'grab',-20.))
SCHIELT=dict(SCHAUT,rot=9,neck=(20,-466),h=dict(lid=(.05,.0),px=26,py=10,mouth='flat',brow=(10,12),ear='low'))
STARR=dict(SCHAUT,rot=3,neck=(58,-446),h=dict(lid=(.30,.26),px=26,py=10,mouth='flat',brow=(15,16),ear='low'))
LAUER=dict(b='crouch',neck=(44,-362),rot=6,h=dict(lid=(.22,.18),px=26,py=16,mouth='grit',brow=(14,16),ear='low'),la=((-10,-340),(-110,-300),(-60,-210),'grab',70.),ra=((10,-330),(120,-290),(196,-240),'grab',50.),rf=((-60,-120),(-70,-90),(-104,-48),0.),lf=((60,-110),(120,-90),(110,-48),0.))
HOLT=dict(b='crouch',neck=(-50,-348),rot=-14,shift=(-34,18),h=dict(lid=(-.3,-.3),px=26,py=16,mouth='grit',brow=(14,16),ear='low'),la=((-70,-320),(-190,-300),(-230,-190),'grab',110.),ra=((-50,-310),(-120,-210),(-60,-120),'grab',60.),rf=((-60,-120),(-90,-90),(-104,-48),0.),lf=((60,-110),(110,-90),(110,-48),0.))
def belly(a=78,dx=0.,dy=70.,**k):
    bd=turnP(B_['reach'],(0,-150),a,dx,dy);n=turnP([(6,-470)],(0,-150),a,dx,dy)[0];return dict(b=bd,neck=(n[0],n[1]),**k)
FLUG=belly(62,40,-150,rot=16,sq=(1.06,.96),h=dict(lid=(-1.2,-1.2),px=26,py=20,pr=5.5,mouth='yell',jaw=30.,brow=(-10,-10),ear='low'),la=((290,-330),(420,-360),(560,-330),'grab',10.),ra=((270,-350),(420,-300),(580,-250),'grab',14.),lf=((20,-290),(-90,-330),(-220,-330),96.),rf=((0,-270),(-110,-240),(-240,-210),80.))
BAUCH=belly(80,30,66,rot=4,sq=(1.12,.88),h=dict(lid=(.98,.98),mouth='grit',brow=(-6,-6),ear='low'),la=((290,-60),(420,-30),(560,-26),'splay',4.),ra=((270,-60),(410,-14),(540,-14),'splay',0.),lf=((0,-90),(-120,-110),(-250,-130),100.),rf=((-10,-70),(-130,-60),(-260,-64),96.));BAUCH['neck']=(BAUCH['neck'][0]+6,-34)
WO=belly(74,30,58,rot=-8,h=dict(lid=(-1.2,-1.2),px=26,py=0,pr=5.4,pop=1.1,mouth='ajar',brow=(-24,-20),ear='up'),la=((280,-80),(360,-20),(470,-26),'splay',0.),ra=((260,-90),(310,-20),(420,-12),'splay',0.),lf=((0,-90),(-120,-110),(-250,-100),100.),rf=((-10,-70),(-130,-60),(-260,-60),96.));WO['neck']=(WO['neck'][0]+10,-96)
# ---------------------------------------------------------------- the small one
A_=dict(l=.9,r=.9)
MS=dict(MP['schreck'],up=70.,btn=(-44.,14.,-6.),l=1.3,r=1.3)
MSit=dict(h=.80,wb=1.2,wm=1.16,wt=1.02,btn=(-46.,22.,-4.),l=1.2,r=1.2,sp=1.3,ear=.3,la=((-76,-60),(-120,-30),(-150,-60),180.),ra=((74,-90),(118,-70),(140,-110),-60.))
MLo=dict(h=1.02,btn=(-48.,20.,-6.),l=1.2,r=1.2,sp=1.4,ear=.5,bend=-14,la=((-74,-70),(-112,-60),(-130,-100),-110.),ra=((74,-120),(120,-90),(110,-50),110.))
MUp=dict(MLo,btn=(-46.,-20.,4.),l=.95,r=.95,bend=-10)
MW=dict(MP['wut'],btn=(-48.,-12.,-2.),l=.46,r=.46,sp=2.1,sl=1.5)
MD=dict(MP['schleicht'],btn=(-52.,-2.,-4.),l=.5,r=.5,sl=1.5,sp=1.7,bend=-26,h=.82,la=((-80,-70),(-140,-60),(-150,-10),110.),ra=((74,-90),(130,-70),(124,-16),80.))
MBack=dict(MD,bend=22,h=.74,wb=1.26)
MDash=dict(h=.66,wb=1.5,wm=1.5,wt=1.2,bend=-60,sp=1.6,btn=(-60.,10.,-8.),l=1.2,r=1.2,la=((-90,-70),(-190,-80),(-280,-60),180.),ra=((40,-90),(-90,-120),(-240,-110),180.),legs=(((-30,-14),(40,10),(110,20)),((30,-14),(90,24),(160,40))),ft=(50.,60.),up=10.)
MHat=dict(h=1.16,wb=.86,wm=.92,wt=.94,bend=10,sp=1.7,btn=(-10.,-10.,0.),l=1.3,r=1.3,la=((-60,-130),(-118,-210),(-70,-296),-60.),ra=((66,-140),(136,-210),(112,-300),-90.),bis=(20.,-352.,0.,'whole'))
# ================================================================== 1  it falls, they look (0-150)
FX,FY,BX,MX,MY=530.,956.,1100.,1450.,880.
def bisfall(t):
    if t<3: return None
    if t<13: u=(t-3)/10;return dict(x=1010+26*u,y=120+740*u*u,r=-.5+.75*u)
    if t<28: u=(t-13)/15;return dict(x=1036+64*u,y=860-215*4*u*(1-u),r=.25+(pi-.25)*u)
    if t<58: u=(t-28)/30;a=5.2*pi*(1-(1-u)**1.7);s_=sm(20,30,t-28);return dict(x=BX,y=862+s_*30-abs(sin(u*pi*3))*7*(1-u),sx=cos(a) if s_<=0 else cos(a)*(1-s_)+s_*(1 if cos(a)>0 else -1),sy=1-.42*s_,th=11*sin(a)*(1-s_)+12*s_*(s_>.4),r=.05*sin(t*1.3)*(1-s_))
    u=min(1.,(t-58)/16);w=math.exp(-3.2*u)*cos(u*17);return dict(x=BX,y=892+16*sm(0,.5,u),sx=1.,sy=.34+.24*(1-sm(0,.45,u))+.07*w*(1-u),th=13.,r=.10*w*(1-u))
F1=Fluff([(0,OED),(14,HOP,7,'snap'),(22,LAND,5,'fall'),(29,SCHAUT,15,'pop'),(82,SCHIELT,11,'snap'),(95,STARR,34,'soft')],x=lambda t:FX,y=lambda t:FY)
M1=Mote([(0,A_),(13,MS,7,'snap'),(21,MSit,5,'fall'),(28,MLo,12,'pop'),(112,MUp,8,'snap'),(123,MW,14,'pop'),(136,dict(MW,sp=2.6,h=1.0,l=.36,r=.36),14,'soft')],x=lambda t:MX,y=lambda t:MY)
C1=Cam([(0,(1.62,1010,800)),(10,(1.8,1060,800),60,'soft'),(68,(1.72,640,300),17,'soft'),(88,(1.95,690,310),30,'soft'),(110,(2.3,1430,770),6,'soft'),(118,(2.75,1412,770),34,'soft')])
def s1(t):
    d=t-t%2 if t>74 else t;cam=C1.at(t);c0=C1.at(t-1);v=(cam[1]-c0[1])*cam[0];B=bisfall(t);sk=(0,(9,-6,3)[t-13]) if 13<=t<16 else (0,0)
    def f(c):
        sh(c,FX+10,FY+2,150 if not 14<t<23 else 110);sh(c,MX+6,MY+80,96 if not 13<t<21 else 60)
        if B:
            if t<74: sh(c,B['x'],938,60+40*min(1.,B['y']/900.))
            else: sh(c,B['x'],926,118)
            t>28 and crumbs(c,1036,926,t-13,9);bis3(c,**B)
        F1.draw(c,d);M1.draw(c,d);t<=28 and crumbs(c,1036,926,t-13,9);dust(c,1000,930,t-13,34,-5,1);dust(c,1075,930,t-13,30,6,2)
    o=look(P_.u,cam,f,sk);return whip(o,v*.55)
# ================================================================== 2  they jump (150-250)
t2=lambda *K:[(a+0,)+tuple(b) for a,*b in K]
def fx2(t): return FX+kv([(0,0),(54,0),(62,34),(66,34),(86,24),(88,24)],t)+(0 if t<86 else 3.6*(t-86)**2)
def runin(t): u=sm(78,87,t);p=frun(t/(5.2 if t<88 else 9.),lean=52-26*u,reach=1.05,amp=.86+.14*u,h=dict(px=26.,py=0.,mouth='grit',brow=(14.,14.),lid=(-.2,-.25)));p['shift']=(0,p['shift'][1]+(1-u)*40);return p
F2=Fluff([(0,LAUER),(44,HOLT,9,'soft'),(53,FLUG,5,'lin'),(60,BAUCH,3,'fall'),(67,WO,8,'pop'),(76,runin,8,'soft')],x=fx2,y=lambda t:FY-(0 if not 53<t<62 else 26*sin(pi*(t-53)/9)),wind=lambda t:0. if t<86 else -.6)
def mx2(t): return kv([(0,MX),(44,MX),(52,MX+26)],t) if t<53 else MX+26-(MX+26-1130)*lin(53,57,t) if t<59 else 1130+12*(t-59) if t<62 else 1166+(t-62)*175
def mrun2(t): return mrun(t/4.,bend=40.)
M2=Mote([(0,MD),(43,MBack,9,'soft'),(52,MDash,3,'lin'),(57,MHat,3,'lin'),(61,mrun2,3,'lin')],x=mx2,y=lambda t:MY)
C2=Cam([(0,(1.06,985,560)),(1,(1.24,1000,640),44,'soft'),(52,(1.1,985,600),7,'soft'),(70,(1.22,860,680),12,'soft'),(80,(1.07,1010,575),12,'soft')])
def tw(t): return 6*sin(t*2.4)*(1 if (t//9)%2 else .15)
def s2(t):
    d=t-t%2 if t<44 else t;cam=C2.at(t);sk=(0,(14,-9,5,-2)[t-62]) if 62<=t<66 else (0,0);p=dict(F2.pose(d));m=dict(M2.pose(d));got=t>=57
    if t<44:                                                     # the fingers can't wait
        a=p['ra'];p['ra']=(a[0],a[1],(a[2][0]+tw(d)*.4,a[2][1]),a[3],a[4]+tw(d)*2.2);a=m['la'];m['la']=(a[0],a[1],a[2],a[3]+tw(d+5)*2.6)
    def f(c):
        sh(c,fx2(t)+(10 if t<53 else 150),FY+2,150 if t<53 else 260 if t<84 else 170)
        if t<69: sh(c,mx2(t),MY+80,96)
        if not got: B=bisfall(100);sh(c,B['x'],926,118);bis3(c,**B)
        c.save();c.translate(*map(float,p['at']));full(c,p);c.restore()
        if t<76: c.save();c.translate(*m['at']);small(c,m);c.restore()
        if got: crumbs(c,1120,918,t-57,6,12.,4)
        for k,(x,q,v) in enumerate(((FX+250,62,-9),(FX+470,64,5),(FX+620,62,11),(FX+100,63,-12))): dust(c,x,952,t-q,62,v,k,14.)
        for k,q in enumerate((62,64,67)): dust(c,1200+(q-62)*170,950,t-q,40,-3,k+3)
        if 78<=t<96:
            for k,q in enumerate(range(78,92,3)): dust(c,FX+(-40 if t<92 else 30)-26*k,950,t-q,46+5*k,-11,k,9.)
        if 53<=t<60:
            I=Pen(c,5.,t);[I.line([(mx2(t)+130+26*i,MY-40-46*i),(mx2(t)+330+60*i,MY-40-46*i)],5.,(.1,.6),'#4E423F',a=.75) for i in range(3)]
    return look(P_.u,cam,f,sk)
# ================================================================== 3  past the sock and the boot (0-100)
V3=64.;S3=1.;GY=1004.
def cam3(t): return 180+V3*t-14*sin(t*.09)
def fsx(t): return kv([(0,-120),(22,420),(45,690),(58,560),(74,380),(100,520)],t)
def fr3(**k): return lambda t:frun(t/11.,**k)
BACK3=lambda t:{**frun(t/11.,lean=16.),'ra':((40,-470),(-70,-540),(-150,-640),'grab',-120.),'h':dict(lid=(-1.2,-1.2),px=26.,py=0.,pr=5.6,mouth='yell',jaw=22.,brow=(8.,8.),ear='up')}
REACH3=lambda t:{**frun(t/11.,lean=36.),'ra':((190,-420),(350,-400),(520,-330),'grab',20.),'h':dict(lid=(-1.2,-1.2),px=26.,py=8.,pr=5.6,mouth='yell',jaw=30.,brow=(8.,8.),ear='up')}
def TRIP(t): p=frun(t/9.,lean=50.,amp=1.15);a=t*1.15;p['ra']=((230,-370),(330+20*cos(a),-430+60*sin(a)),(400+90*cos(a),-430+150*sin(a)),'splay',60*sin(a));p['la']=((200,-360),(90+20*cos(a+2),-430+50*sin(a+2)),(30+90*cos(a+2),-450+130*sin(a+2)),'splay',180+60*sin(a+2));p['h']=dict(lid=(-1.2,-1.2),px=10.,py=20.,pr=5.2,pop=1.1,mouth='wob',brow=(-24.,-20.),ear='up');return p
F3=Fluff([(0,fr3()),(34,BACK3,7,'soft'),(43,REACH3,4,'lin'),(50,TRIP,6,'soft'),(74,fr3(h=dict(mouth='yell',jaw=14.,lid=(-.1,-.15),px=26.,brow=(16.,16.),ear='up')),9,'pop')],x=lambda t:fsx(t),y=lambda t:0.,wind=-.62)
def msx(t): return kv([(0,1000),(20,1330),(41,1240),(52,1440),(72,1560),(100,1480)],t)
MR0=lambda t:mrun(t/6.)
def MLB(t): return mrun(t/6.,btn=(-40.,-6.,-6.),rim=11.,bend=34.)
def MPA(t): return mrun(t/4.,btn=(-44.,-10.,-8.),rim=11.,bend=10.,sp=2.4,l=1.5,r=1.5,ear=1.,h=1.14)
def MJU(t): p=mrun(t/5.,bend=54.,h=1.22,wb=.8,sp=2.2,l=1.5,r=1.5);p['legs']=(((-26,-14),(-84,30),(-150,18)),((26,-14),(84,34),(146,2)));p['ft']=(50.,-40.);return p
def MF(t): return mrun(t/4.,bend=44.,l=1.2,r=1.2,sp=1.6)
M3=Mote([(0,MR0),(18,MLB,6,'snap'),(28,MPA,6,'snap'),(41,MJU,3,'lin'),(55,MF,5,'snap')],x=lambda t:msx(t),y=lambda t:(-190*sin(pi*lin(42,56,t)) if 42<t<56 else 0.),wind=-.5)
def s3(t):
    x=cam3(t);m,n=int(x),int(x)+1920;b=P_.al[:,m:n];b=cv2.blur(b,(19,1));by=7*sin(t*4*pi/11.)
    def f(c):
        c.save();c.translate(0,by)
        sh(c,fsx(t),GY,150);sh(c,msx(t),GY-6,78*(1-.45*sin(pi*lin(42,56,t))))
        for k,q in enumerate(range(-8,100,11)): dust(c,fsx(q)-110*S3-(t-q)*8,GY,t-q,44,-V3+14,k,8.)
        for k,q in enumerate(range(-3,100,6)): dust(c,msx(q)-40-(t-q)*8,GY-8,t-q,24,-V3+14,k,6.)
        F3.draw(c,t,S3,at=(fsx(t),GY))
        q=dict(M3.pose(t));c.save();c.translate(msx(t),GY-80*1.04+q['at'][1]*1.04);c.scale(1.04,1.04);small(c,q);c.restore()
        c.restore()
    ZOOM[0]=1.;o=over(np.roll(b,0,0),f)
    for a in(int(2150-t*V3*2.15),int(1800-(t-85)*V3*2.15)):      # what goes by in front. Never while he reaches
        if a<1920 and a>-2600: o=paste(o,P_.nr,a,0)
    return o
def paste(o,n,x,y):
    x0,x1=max(0,x),min(1920,x+n.shape[1])
    if x1<=x0: return o
    s=n[:,x0-x:x1-x];a=s[...,3:].astype(np.float32)/255;s=cv2.blur(s,(61,1));a=s[...,3:].astype(np.float32)/255;o=o.copy();r=o[:,x0:x1].astype(np.float32);rgb_=s[...,:3].astype(np.float32);o[:,x0:x1]=np.clip(rgb_*a+r*(1-a),0,255).astype(np.uint8);return o
# ================================================================== 4  at us (0-46)
def ffront(c,ph,jaw=0.,grab=0.):
    """the big one, coming at us: head first, hands before that, the rest is far behind. Between his feet (0,0)"""
    I=Pen(c,4.1,7);y=26*cos(4*pi*(ph-.2));g=sin(2*pi*ph)
    for sg in(-1,1):
        q=(ph+(.5 if sg>0 else 0))%1.;up=max(0,sin(2*pi*q));hx,hy=sg*58,-150+y;fx,fy=sg*(74+22*up),-34-150*up;cl=G if sg<0 else GS;limb(I,[(hx,hy),(sg*(92+30*up),(hy+fy)/2-20),(fx,fy)],(54,46,40),cl)
        k=1.+.55*up;F=[(fx-34*k,fy+10),(fx-30*k,fy-20*k),(fx,fy-34*k),(fx+30*k,fy-20*k),(fx+36*k,fy+10),(fx+20*k,fy+30*k),(fx-20*k,fy+30*k)];I.fill(F,cl);up>.3 and I.clip(F,lambda:I.fill([(fx+22*k*cos(t),fy+4+20*k*sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)],GL));I.line(F,closed=True)
    b=[(-66,-420+y),(-112,-330+y),(-126,-220+y),(-90,-136+y),(0,-112+y),(90,-136+y),(126,-220+y),(112,-330+y),(66,-420+y)];I.fill(b,G);I.clip(b,lambda:(I.fill([(-60,-440),(-84,-300+y),(-60,-170+y),(0,-140+y),(60,-170+y),(84,-300+y),(60,-440)],GL),I.fill([(76,-460,0),(96,-300),(70,-130),(60,-80,0),(180,-80,0),(180,-460,0)],GS)));I.line(b)
    from turn import front
    c.save();c.translate(10*g,-396+y*1.35);c.scale(1.12,1.12);front(c,dict(lid=(-.35,-.35),ba=(.9,.9),px=0.,py=18.,brow=(14,14),mouth='yell',jaw=jaw,ear='up',rot=5*g,cap=True),0,0);c.restore()
    for sg in(-1,1):
        u=.5+.5*sin(2*pi*ph+(0 if sg<0 else pi));k=1.5+.6*u+grab;hx,hy=sg*(236-50*u),-300-60*u+y;limb(I,[(sg*84,-372+y),(sg*200,-330+y),(hx,hy+30)],(50,62,78),G if sg<0 else GS)
        P=[(-30,34),(-44,4),(-74,-26,0),(-62,-42),(-38,-30),(-46,-76,0),(-28,-82),(-14,-44),(-4,-92,0),(16,-92),(16,-44),(36,-78,0),(52,-68),(40,-28),(48,6),(30,36)];P=[(hx+p[0]*k*(-sg),hy+p[1]*k)+tuple(p[2:]) for p in P];I.fill(P,G if sg<0 else GS);I.clip(P,lambda:I.fill([(hx+30*k*cos(t),hy+4*k+26*k*sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)],GL));I.line(P,closed=True)
def mfront(ph):
    a,b=max(0,sin(2*pi*ph)),max(0,-sin(2*pi*ph));L=lambda sg,u:((sg*26,-14),(sg*(44+16*u),16-22*u),(sg*(30+8*u),62-52*u));y=8*cos(4*pi*(ph-.2));w=5*sin(2*pi*ph)
    return dict(h=1.02-.06*cos(4*pi*(ph-.2)),bend=8*sin(2*pi*ph),sp=1.9,up=14.-y,btn=(0.,-4.,w),rim=5.,l=1.4,r=1.4,ear=.6,legs=(L(-1,a),L(1,b)),ft=(0.,0.),la=((-66,-130),(-128,-190),(-92,-262),-60.),ra=((66,-130),(128,-190),(96,-262),-120.),bis=(0.,-316.+y*.8,.05*sin(2*pi*ph),'whole'),seed=5,sw=.2*sin(4*pi*ph))
def s4(t):
    zm=1.75*(1-t/31.);zf=2.25*(1-t/45.);S_=lambda z,k:k/max(.02,z);sm_,sf=S_(zm,.95),S_(zf,.95);mx=lambda s:1240-280*min(1.,s)
    def f(c):
        def F():
            if zf<.03: return
            x=mx(sf)+70*max(0,1-sf);y=430+560*sf if sf<1 else 990+452*(sf-1);sh(c,x,y,170*sf);c.save();c.translate(x,y);c.scale(sf,sf);ZOOM[0]=max(1.,min(6.,sf));ffront(c,t/9.,jaw=24+70*lin(16,44,t));c.restore()
        def M():
            if zm<.16: return
            x,y=mx(sm_)-90*sm_+40,430+560*sm_;sh(c,x,y,90*sm_);c.save();c.translate(x,y-80*sm_);c.scale(sm_,sm_);ZOOM[0]=max(1.,sm_);small(c,mfront(t/4.));c.restore()
        F()
        for k,q in enumerate(range(0,44,5)): s_=S_(2.25*(1-q/45.),.95);dust(c,mx(s_)+(60 if k%2 else -60)*s_,430+560*s_,t-q,50*s_,(3 if k%2 else -3)*s_,k,9.)
        M()
    R=random.Random(t);q=max(0,t-20)*.5;o=look(P_.uf,(1.12+.10*lin(0,45,t),1062,560),f,(R.uniform(-1,1)*q,R.uniform(-1,1)*q*.8))
    if t>=42: o=cv2.convertScaleAbs(o,alpha=max(0.,1-(t-41)/4.))
    return o
# ================================================================== 5  in there (0-170)
CS=1.72;SX5=2060;S5=.80
def crocq(t):
    j=1.12+.02*sin(t*.35) if t<29 else kv([(29,1.12),(32,0.)],t) if t<84 else kv([(84,0.),(88,.95),(98,.9),(112,0.)],t)
    ck=0. if t<34 else [1.,1.3,.9,1.05][min(3,t-34)] if t<42 else (.75+.45*sin(t*.62)) if t<72 else kv([(72,.6),(82,1.9),(86,.2),(90,0.)],t)
    lid=-.55 if t<31 else 1.2 if t<38 else kv([(38,1.2),(46,.25),(70,.3),(74,-1.),(84,-1.1),(88,1.3),(112,1.3),(122,.2),(150,.35),(156,1.25)],t);px=kv([(0,-26),(30,-26),(46,-14),(60,8),(72,-10),(122,-20)],t);hy=-6*abs(sin(t*.31)) if 42<=t<72 else kv([(72,0),(82,-16),(86,8),(92,0)],t)
    return dict(j=j,chk=max(0,ck),lid=lid,px=px,py=2.,drop=(t/30.) if t<26 else 0.,hy=hy,dx=kv([(28,0),(32,-30),(36,-10),(82,24),(86,-44),(96,0)],t))
def croc(c,t,part): c.save();c.translate(SX5,946);c.scale(CS,CS);c.translate(-2020,-946);z=ZOOM[0];ZOOM[0]=z*CS;cc(c,{**crocq(t),'part':part});ZOOM[0]=z;c.restore()
fx5=lambda t:-420+66*t+max(0,t-24)**2*7 if t<40 else kv([(86,1080),(98,560),(110,540)],t)
def fy5(t): return -210*4*lin(86,99,t)*(1-lin(86,99,t))-120*(1-lin(86,99,t)) if 86<=t<99 else 0.
def TUM(t): p=dict(POS['luft'],rot=-78+0.);return p
F5a=Fluff([(0,lambda t:frun(t/11.,h=dict(px=26.,py=6.,mouth='yell',jaw=14.,lid=(-.1,-.15),brow=(16.,16.),ear='up')))],wind=-.62)
NASE=dict(POS['liegt'],h=dict(lid=(-.85,-.85),px=30,py=-4,pr=5.6,mouth='ajar',ear='low',brow=(-18,-16)))
NASE2=dict(POS['liegt'],ra=((-130,-110),(-90,-210),(-110,-300),'grab',-120.),h=dict(lid=(.12,.08),px=30,py=6,mouth='grit',ear='low',brow=(14,16)))
GREIF=dict(NASE2,ra=((-130,-110),(-40,-180),(10,-250),'grab',-60.),rot=-70)
F5b=Fluff([(80,POS['luft']),(98,POS['platsch'],3,'fall'),(103,POS['liegt'],9,'pop'),(116,dict(POS['liegt'],h=dict(lid=(.98,.98),mouth='flat',ear='low')),3,'soft'),(124,dict(POS['liegt'],h=dict(lid=(.12,.08),px=26,py=-10,mouth='flat',ear='low',brow=(4,6))),4,'soft'),(150,NASE,7,'snap'),(172,NASE2,16,'soft'),(192,GREIF,5,'soft')],x=lambda t:0.,y=lambda t:0.)
M5a=Mote([(0,lambda t:mrun(t/4.,l=1.2,r=1.2))],wind=-.5)
MF1=dict(h=1.1,wb=.8,wm=.86,wt=.86,sp=2.2,l=1.4,r=1.4,btn=(-20.,-10.,0.),la=((-70,-90),(-130,-130),(-160,-190),-110.),ra=((74,-130),(128,-150),(160,-200),-60.),legs=(((-38,-14),(-70,10),(-100,-10)),((40,-14),(80,10),(110,-16))),ft=(-40.,30.),ear=1.)
MF2=dict(h=.70,wb=1.3,wm=1.24,wt=1.1,btn=(-20.,16.,0.),l=.0,r=.0,ear=-.6,la=((-76,-60),(-120,-30),(-130,4),120.),ra=((74,-70),(120,-40),(130,0),60.),legs=(((-38,-14),(-70,4),(-78,24)),((40,-14),(76,4),(86,24))))
MF3=dict(MF2,h=.94,wb=1.1,wm=1.06,wt=.98,btn=(-34.,-2.,0.),l=.9,r=.9,ear=-.8)
MF4=dict(MF3,btn=(30.,-14.,0.),rim=-11.,l=.7,r=.7,ear=-1.,sl=0.)
MF5=dict(MF3,btn=(-46.,2.,-6.),l=1.2,r=1.2,ear=-1.,bend=-16.,h=.98)
MF6=dict(MF5,l=.44,r=.44,sl=1.5,sp=2.1,bend=-26.,la=((-76,-80),(-128,-60),(-172,-50),180.))
MF7=dict(MF6,bend=16.,h=.80,la=((-76,-70),(-110,-30),(-120,-20),150.))
M5b=Mote([(80,MF1),(107,MF2,2,'lin'),(110,MF3,9,'pop'),(126,dict(MF2,ear=-1.),2,'lin'),(129,MF4,8,'pop'),(152,MF5,7,'snap'),(170,MF6,14,'pop'),(192,MF7,5,'soft')])
mx5=lambda t:60+66*t+max(0,t-22)**2*7 if t<40 else kv([(90,1080),(107,590)],t)
def my5(t): u=lin(90,107,t);b=kv([(107,0),(109,18),(113,-7),(118,0),(126,0),(128,14),(132,-4),(136,0)],t);return 640+0*u-520*4*u*(1-u)+(784-640)*u+b if t>=90 else 0
def s5(t):
    d=t if (t<40 or 70<=t<126 or t>190) else t-t%2;x0=4640;sk=(0,0)
    if 34<=t<39: sk=((-14,10,-6,4,-2)[t-34],(12,-9,6,-3,1)[t-34])
    if 99<=t<103: sk=(0,(11,-7,4,-2)[t-99])
    cam=C5.at(t);b=P_.al[:,x0:x0+1920]
    def f(c):
        c.drawRect(skia.Rect.MakeXYWH(1130,0,1,1),skia.Paint(Color=0));sh(c,1650,966,560,.5);croc(c,d,'low')
        if t<34:
            sh(c,fx5(t),962,140);sh(c,mx5(t),956,70);F5a.draw(c,t,S5,at=(fx5(t),962.));q=M5a.pose(t);c.save();c.translate(mx5(t),962-72);c.scale(.88,.88);small(c,q);c.restore()
        if 86<=t<90: F5b.draw(c,t,S5,at=(fx5(t),962+fy5(t)))
        croc(c,d,'up')
        if t>=90:
            sh(c,fx5(t),964,210*(.6+.4*lin(94,100,t)));p=dict(F5b.pose(d));p['h']=dict(p['h'],cap=False);c.save();c.translate(fx5(t),962+fy5(t));c.scale(S5,S5)
            if t<99: c.rotate(-300*(1-lin(86,99,t))*.0+18*(1-lin(86,99,t)))
            full(c,p);c.restore()
        if t>=92:
            q=M5b.pose(d);c.save();u=lin(92,107,t);c.translate(mx5(t),my5(t));c.rotate(-360*sm(0,1,u) if t<107 else 0);c.scale(.88,.88);small(c,q);c.restore()
        if t>=98: capfall(c,t)
        if t>=137:                                               # one is left
            u=lin(137,149,t);x,y=640-335*u,660-70*4*u*(1-u)-22*u+(0 if t<149 else kv([(149,0),(152,-14),(155,0)],t));crb(Pen(c,3.4,3),x,y,12)
        if 34<=t<46: crumbs(c,1160,930,t-34,6,14.,8)
        if 86<=t<112: crumbs(c,1150,880,t-86,12,24.,12)
        for k,(x,q,v) in enumerate(((360,99,-10),(800,99,8),(520,99,-4),(980,34,-12),(1040,36,-6))): dust(c,x,958,t-q,54,v,k,13.)
        if 86<=t<98:                                             # wind out of a mouth
            I=Pen(c,5.,t);[I.line([(1180-60*(t-86)-90*i,700+i*46),(980-90*(t-86)-90*i,690+i*54)],5.,(.2,.5),'#8E8A78',a=.8) for i in range(5)]
    if t>=195: return np.zeros((1080,1920,3),np.uint8)
    return look(b,cam,f,sk)
C5=Cam([(0,(1.,960,540)),(40,(1.10,1130,520),26,'soft'),(80,(1.,960,540),7,'soft'),(116,(1.36,700,640),24,'soft'),(142,(2.0,480,700),16,'soft'),(166,(2.35,462,690),30,'soft')])
def capfall(c,t):
    """last comes the cap. It has time"""
    u=lin(98,126,t);land=t>=126;x=940-352*u+(46*sin(u*9)*(1-u));y=-80+(646+80)*u**1.25;r=.8*sin(u*10)*(1-u)-.10*u
    if land: y+=kv([(126,0),(128,22),(132,-6),(136,0)],t);q=M5b.pose(t-t%2 if t>=126 else t);x+=q['bend']*.8;r+=q['bend']*.004;y-=(q['h']-.94)*176
    TP=lambda P:[(x+((p[0]-700)*cos(r)-(p[1]-262)*sin(r))*.8,y+((p[0]-700)*sin(r)+(p[1]-262)*cos(r))*.8)+tuple(p[2:]) for p in P]
    cp=TP([(626,274,0),(634,218),(652,206),(736,190),(752,198),(774,246,0),(758,250),(752,262,0),(734,254),(726,268,0),(708,260),(700,274,0),(682,266),(674,280,0),(656,272),(646,284,0)]);cap(Pen(c,4.1,3),cp,TP)
# ================================================================== all of it
SHOTS=[(s1,150),(s2,104),(s3,96),(s4,46),(s5,214)]
def ready():
    load();F1.run(0,150);M1.run(0,150);F2.run(0,105);M2.run(0,105);F3.run(0,100);M3.run(0,100);F5a.run(0,42);M5a.run(0,42);F5b.run(80,216);M5b.run(80,216)
def frame(i):
    for f,n in SHOTS:
        if i<n: return f(i)
        i-=n
N=sum(n for _,n in SHOTS)
def part(a):
    o,k,n=a;ready();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(k,n): p.stdin.write(np.ascontiguousarray(frame(i)).tobytes())
    p.stdin.close();p.wait();return o
if __name__=='__main__':
    if sys.argv[1]=='all':
        from multiprocessing import Pool
        cuts=[0,130,250,390,N];J=[(f'/tmp/ch{i}.mp4',a,b) for i,(a,b) in enumerate(zip(cuts,cuts[1:]))]
        with Pool(2) as P: L=P.map(part,J,chunksize=1)
        open('/tmp/ch.txt','w').write(''.join(f"file '{l}'\n" for l in L));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/ch.txt','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',T_+'chase.mp4'],check=True)
    else:
        ready();L=[int(x) for x in sys.argv[2:]];w=int(sys.argv[1]);R_=[];cs=1920//w
        for d in L: a=cv2.resize(frame(d),(w,w*9//16),interpolation=3);cv2.putText(a,str(d),(8,22),0,.6,(0,0,255),2,16);R_.append(a)
        while len(R_)%cs: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/ch.jpg',np.vstack([np.hstack(R_[i:i+cs]) for i in range(0,len(R_),cs)]),[1,88])
