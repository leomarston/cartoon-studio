"""third.py: Bad Luck Club, "The Third One". Things break in threes. python3 third.py 10 40 .. -> /tmp/third.jpg; lint; render a b"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/club']
from kitchen import *
T_='/home/claude/test/';LT=Lint();BX=700.;JX,JY=1240.,CT+34
def Q(*b,**k):
    r=dict(B0)
    for a in b: a and r.update(a)
    r.update(k);return r
def JQ(*b,**k):
    r=dict(J0,at=(JX,JY),yaw=-.4)
    for a in b: a and r.update(a)
    r.update(k);return r
M=lambda w=26.,o=0.,c=0.,x=0.,tee=0.:dict(w=float(w),o=float(o),c=float(c),x=float(x),tee=float(tee))
def eyes(l=.15,px=0.,py=0.,pr=1.,a=0.,e=1.,r=None): return dict(lid=(l,l if r is None else r),px=px,py=py,pr=pr,ang=a,eye=e)
# --- when
SHINE,PUT,EXH,P2,UP2,CRK,APART,LL,LR,HIDE,WHIS=72,100,150,164,186,214,232,246,260,284,306
GLA,PLING,CRASH=330,376,387
TICK=426;EYE,SL1,SL2,KN,DREI,F1,F2,H3,TURN=508,526,546,568,590,614,640,664,684
CAB=704;HOR=758;CUPS=796;IDEA=842;SHOW=872;NOD=912;DROP=944;B1,B2,B3,B4=951,967,978,985;TSK=996
FLO=1026;SLAM=1046;HEAD=1080;PAN=1102;BANG=1124;LOOKP=1146;WIN=1176;THROW=1198;TING=1214;BACK=1246;CATCH=1258
CLK=1290;HITS=(1296,1308,1320);LATE=1332;SIGH=1356;WIPE=1374;PAT=1402
CARRY=1424;PLACE=1456;REL=1474;OK_=1492;EXH2=1502;SCR=1518;PLINK=1536
TIP=1542;OFF=1549;LAND1,LAND2,LAND3=1561,1573,1580;TIK=1598;LEAN=1616;HOLD=1630;UPR=1662;WED=1676;LET=1692;SMI=1704;PUH=1716;DOORS=1728
RUNC=1742;C1,C2,C3,C4,C5,C6,C7=1752,1760,1768,1776,1784,1792,1800;BAL=1806;JROLL=1838;DOOR=1862;WAVE=1894;OOPS=1906;FACEG=1912;CALM=1950
PILE=1966;FOLD=2010;SLD=2022;BOW=2036;TOCK=2048;SIT=2058;GLK=2078;FIND=2098;GIVE=2112;POUR=2126;PATG=2150;DRINK=2160;LEANB=2178;FALL=2196;BAM=2204;CLEAR=2222;END=2290
# --- holding something between two hands
def h2(P,r,dy=0.,k='pinz',w=52.): return dict(hl=(P[0]-r-w,P[1]+dy),hr=(P[0]+r+w,P[1]+dy),al=0.,ar=pi,kl=k,kr=k)
IDLE=Q(hl=(-150.,-200.),hr=(150.,-200.))
HOLDB=dict(puff=1.,m=M(11,0,-.6),cheek=1.)               # he isn't breathing
PP=Ch((0,(0.,-318.,66.,1.,0.),1,'hold'),(62,(16.,-452.,66.,1.,-.1),12,'pop'),(PUT-4,(150.,-400.,60.,.75,0.),16,'soft'),(PUT+14,(312.,-300.,50.,.42,0.),18,'soft'))
PQ=Ch((0,(-120.,-300.),1,'hold'),(UP2,(0.,-322.),14,'pop'),(HIDE,(0.,-196.),12,'soft'),(HIDE+12,(0.,-120.),8,'soft'))
def bA(t):
    """two plates"""
    P=PP(t);p=(P[0],P[1]);rub=(20*cos(t*.62)+8,22*sin(t*.62));q=PQ(t);gp=26*EASE['pop']((t-APART)/8.)*(1-sm(HIDE-12,HIDE-6,t))+(22*sm(HIDE-4,HIDE,t));w=gp
    K=Ch((0,Q(HOLDB,yaw=.1,nod=.55,tilt=-.05,chest=(0.,-346.),head=(4.,-488.),hl=(p[0]-66-50,p[1]),al=0.,kl='pinz',hr=(p[0]+92+rub[0],p[1]+10+rub[1]),ar=pi,kr='flach',**eyes(.38,0.,.8)),1,'hold'),
     (58,Q(HOLDB,yaw=.15,nod=-.45,tilt=.05,chest=(4.,-352.),head=(8.,-508.),brow=.6,bl=-1,br=1,**{**h2(p,66),**eyes(.05,.1,-.75)}),10,'pop'),
     (PUT-8,Q(HOLDB,yaw=.7,nod=.2,tilt=.08,chest=(26.,-346.),head=(48.,-492.),br=1,**{**h2(p,P[2]*P[3],-20),**eyes(.32,.6,.4)}),12,'soft'),
     (PUT+10,Q(HOLDB,yaw=.9,nod=.4,tilt=.12,chest=(62.,-336.),head=(104.,-470.),**{**h2((312.,-330.),24),**eyes(.36,.8,.7)}),16,'soft'),
     (PUT+32,Q(HOLDB,yaw=.85,nod=.3,tilt=.08,chest=(44.,-342.),head=(80.,-482.),hl=(170.,-400.),hr=(356.,-420.),al=.1,ar=-.9,kl='offen',kr='offen',br=1,**eyes(-.2,.8,.6,.8)),10,'soft'),
     (EXH,Q(yaw=.35,nod=.0,tilt=-.04,chest=(4.,-342.),head=(6.,-490.),hl=(-96.,-250.),hr=(96.,-250.),kl='sanft',kr='sanft',happy=1,m=M(30,0,1.1),cheek=1.,**eyes(1.)),8,'pop'),
     (P2,Q(yaw=-.7,nod=.4,tilt=-.08,chest=(-34.,-338.),head=(-54.,-478.),hl=(-196.,-268.),hr=(-40.,-270.),kl='griff',kr='sanft',al=.9,m=M(24,0,.5),**eyes(.2,-.7,.7)),10,'soft'),
     (UP2,Q(HOLDB,yaw=.05,nod=.35,chest=(0.,-348.),head=(2.,-494.),**{**h2(q,66),**eyes(.3,0.,.8)}),12,'pop'),
     (CRK+3,Q(yaw=.05,nod=.35,chest=(0.,-350.),head=(0.,-500.),m=M(10,0,-.4),**{**h2(q,66),**eyes(-.5,0.,.85,.8)}),4,'pop'),
     (APART,Q(yaw=0.,nod=.3,chest=(0.,-356.),head=(0.,-514.),ear=1.,brow=1.1,m=M(20,.25,-.9),**{**h2(q,66+w/2),**eyes(-1.,0.,.8,.5,0.,1.12)}),6,'pop'),
     (LL,Q(yaw=-.8,nod=0.,chest=(0.,-346.),head=(-10.,-492.),ear=.3,brow=.6,m=M(16,0,-.8,-.5),**{**h2(q,66+w/2),**eyes(.2,-1.,0.,.8)}),6,'snap'),
     (LR,Q(yaw=.8,nod=0.,chest=(0.,-346.),head=(10.,-492.),ear=.3,brow=.6,m=M(16,0,-.8,.5),**{**h2(q,66+w/2),**eyes(.2,1.,0.,.8)}),6,'snap'),
     (HIDE-14,Q(yaw=0.,nod=.35,chest=(0.,-344.),head=(0.,-488.),m=M(14,0,-.5),**{**h2(q,66+w/2),**eyes(.2,0.,.8)}),7,'soft'),
     (HIDE,Q(yaw=.6,nod=-.1,chest=(0.,-342.),head=(8.,-488.),m=M(14,0,-.4,.4),ear=.2,**{**h2(q,30+w/2,0,'griff',44.),**eyes(.25,1.,-.1)}),9,'soft'),
     (WHIS,Q(yaw=.3,nod=-.4,tilt=.06,chest=(0.,-348.),head=(4.,-500.),hl=(-128.,-196.),hr=(128.,-196.),kl='ruhe',kr='ruhe',al=.9,ar=pi-.9,m=M(9,.42,0.,.3),brow=.7,**eyes(.3,.55,-.9)),8,'pop'))
    r=act(K,t);w_=4*sin((t-WHIS)*.5);r['head']=(r['head'][0]+(w_ if t>WHIS+6 else 0),r['head'][1]);return r
GP=Ch((GLA,(120.,-330.),1,'hold'),(GLA+4,(140.,-398.),26,'soft'))
def bB(t):
    """a glass"""
    g=GP(t);st=dict(hr=(g[0]+76,g[1]-30),ar=pi+.05,kr='pinz',br=1)
    K=Ch((GLA,Q(HOLDB,yaw=.25,nod=.1,tilt=-.05,chest=(0.,-348.),head=(-4.,-492.),hl=(-70.,-270.),kl='sanft',al=-.3,**{**st,**eyes(.35,.4,.2,1.,.1)}),1,'hold'),
     (PLING+2,Q(yaw=.25,nod=.1,chest=(0.,-350.),head=(-4.,-498.),hl=(-70.,-270.),kl='sanft',al=-.3,m=M(10,0,-.5),brow=.4,**{**st,**eyes(-.3,.4,.2,.7)}),4,'pop'),
     (PLING+7,Q(yaw=.1,nod=.6,chest=(0.,-348.),head=(-2.,-494.),hl=(-90.,-290.),kl='offen',al=-.5,m=M(20,.3,-.8),brow=1.,ear=.6,**{**st,**eyes(-1.,.05,1.,.55)}),4,'pop'),
     (CRASH,Q(yaw=-.25,nod=-.1,sq=.9,chest=(-6.,-366.),head=(-16.,-496.),hl=(-120.,-330.),kl='offen',al=-1.1,m=M(26,.32,-1.2,0,1),ear=-.8,**{**st,**eyes(1.)}),3,'pop'),
     (CRASH+16,Q(yaw=-.1,nod=.3,sq=.96,chest=(0.,-356.),head=(-10.,-498.),hl=(-116.,-310.),kl='sanft',al=-1.,m=M(18,0,-1.),ear=-.3,**{**st,**{**eyes(1.,.1,.9,.7),'lid':(1.,.1)}}),6,'soft'),
     (CRASH+28,Q(yaw=.2,nod=.05,chest=(0.,-346.),head=(-2.,-492.),hl=(-110.,-240.),kl='ruhe',m=M(16,0,-.9),brow=.7,**{**st,**eyes(.12,.6,-.1,.8)}),8,'soft'))
    return act(K,t)
STEMW=(BX+GP(PLING)[0],GY+GP(PLING)[1])
SCARE=Q(yaw=.6,nod=.1,chest=(-20.,-352.),head=(-36.,-502.),hl=(-70.,-330.),hr=(70.,-336.),kl='sanft',kr='sanft',al=-.7,ar=-2.4,bl=1,br=-1,brow=1.,ear=.5,m=M(18,0,-1.1),**eyes(-.8,.9,.5,.55,0.,1.08))
def bC(t):
    """somebody climbs out of it"""
    g=GP(PLING);st=dict(hr=(g[0]+76,g[1]-30),ar=pi+.05,kr='pinz',br=1);po=5*sin(t*2.2)*(TICK+40<=t<TICK+64)
    K=Ch((TICK,Q(yaw=.2,nod=-.3,chest=(0.,-346.),head=(-2.,-494.),hl=(-110.,-240.),m=M(14,0,-.7),brow=.8,**{**st,**eyes(-.2,.3,-1.,.8)}),1,'hold'),
     (TICK+14,Q(yaw=.35,nod=.2,chest=(-6.,-350.),head=(-10.,-500.),hl=(-90.,-300.),kl='offen',al=-.7,m=M(16,.2,-.8),brow=1.,**{**st,**eyes(-1.,.7,.6,.6)}),5,'pop'),
     (TICK+27,Q(yaw=.5,nod=.1,chest=(-14.,-354.),head=(-24.,-506.),hl=(-100.,-330.),hr=(150.,-350.),kl='offen',kr='offen',al=-.9,ar=-.9,br=1,m=M(20,.4,-.9),brow=1.1,ear=.7,**eyes(-1.,.8,.3,.55,0.,1.1)),4,'pop'),
     (TICK+44,Q(yaw=0.,nod=.65,chest=(0.+po,-344.),head=(-6.,-490.),hl=(-112.,-300.),hr=(112.,-300.),kl='offen',kr='offen',al=-.4,ar=pi+.4,m=M(18,.3,-1.),brow=1.,**eyes(-.7,0.,1.,.6)),5,'pop'),
     (TICK+66,Q(SCARE),7,'pop'),
     (F1-4,Q(SCARE,nod=.35,yaw=.1,head=(-10.,-496.),chest=(-6.,-348.),m=M(14,0,-.6),hl=(-66.,-300.),hr=(66.,-300.),al=-.5,ar=-2.6,brow=.6,**eyes(-.1,0.,.9,.8)),8,'soft'),
     (F1+14,Q(SCARE,nod=.0,yaw=.6,brow=.3,m=M(18,0,-.5),**eyes(.1,.9,.3,.8)),7,'soft'),
     (F2+4,Q(SCARE,nod=.35,yaw=.7,hl=(-80.,-250.),hr=(80.,-250.),al=None,ar=None,brow=.5,m=M(12,0,-.8),**eyes(.2,.9,.4,.8)),8,'soft'),
     (H3+6,Q(SCARE,nod=-.1,yaw=.7,head=(-20.,-500.),chest=(-10.,-350.),brow=1.2,m=M(12,.15,-.6),hl=(-84.,-240.),hr=(84.,-240.),al=None,ar=None,**eyes(-.5,.9,.3,.7)),6,'pop'),
     (TURN+8,Q(SCARE,nod=-.1,yaw=1.,head=(-4.,-502.),chest=(0.,-350.),brow=1.3,m=M(14,.3,-.8),hl=(-84.,-240.),hr=(84.,-240.),al=None,ar=None,**eyes(-.8,1.,.0,.6)),6,'pop'))
    return act(K,t)
def bE(t):
    """no. not that. an idea"""
    sh=2.*(1 if t%2 else -1)*(HOR<=t<HOR+22)
    K=Ch((HOR,Q(yaw=.9,nod=-.1,chest=(0.,-350.),head=(0.,-500.),m=M(14,.2,-.8),brow=1.2,**eyes(-.8,1.,0.,.6)),1,'hold'),
     (HOR+3,Q(yaw=0.,nod=-.05,sq=1.05,chest=(0.,-356.),head=(sh,-512.),hl=(-132.,-440.),hr=(132.,-440.),al=-1.05,ar=pi+1.05,kl='flach',kr='flach',bl=-1,br=1,m=M(24,1.35,-1.,0,.6),brow=1.6,ear=1.2,pom=.5,**eyes(-1.,0.,0.,.42,0.,1.2)),5,'pop'),
     (HOR+26,Q(yaw=-.5,nod=0.,chest=(0.,-350.),head=(-6.,-500.),hl=(-90.,-390.),hr=(90.,-390.),al=-1.,ar=pi+1.,bl=-1,br=1,kl='sanft',kr='sanft',m=M(18,.2,-1.),brow=1.,ear=.5,**eyes(-.6,-1.,.1,.65)),5,'snap'),
     (HOR+33,Q(yaw=.75,nod=-.35,tilt=.05,chest=(4.,-352.),head=(6.,-506.),hl=(-90.,-380.),hr=(90.,-380.),al=-1.,ar=pi+1.,kl='sanft',kr='sanft',m=M(14,.1,-.4),brow=1.,ear=.7,**eyes(-.4,.9,-.8,.75)),5,'pop'),
     (IDEA+4,Q(yaw=.5,nod=0.,tilt=-.06,chest=(0.,-350.),head=(0.,-500.),hl=(-90.,-300.),hr=(96.,-330.),al=-.6,ar=-pi/2-.2,kl='sanft',kr='ruhe',m=M(24,0,.9,.3),brow=(1.4,.1),ear=.2,**{**eyes(.2,.6,-.1,1.,.15),'lid':(.0,.38)}),9,'soft'),
     (IDEA+14,Q(yaw=.35,nod=-.1,tilt=.05,chest=(0.,-356.),head=(2.,-512.),hl=(-90.,-290.),hr=(150.,-440.),al=-.6,ar=-pi/2,br=1,kl='sanft',kr='eins',m=M(32,.5,1.2,0,1),brow=1.3,ear=1.,cheek=1.,**eyes(-.4,.2,-.2,1.)),7,'pop'))
    return act(K,t)
CPH=Ch((SHOW,(326.,-420.),1,'hold'),(NOD+12,(236.,-520.),12,'pop'))
def bF(t):
    """how about this one?"""
    p=CPH(t);palm=dict(hr=(p[0]-26,p[1]+34),ar=-.35,kr='kelle',br=1)
    K=Ch((SHOW,Q(yaw=.7,nod=.05,tilt=.04,chest=(20.,-346.),head=(26.,-492.),hl=(96.,-318.),al=-.15,kl='zeig',m=M(30,.35,1.1,0,1),brow=1.2,cheek=1.,**{**palm,**eyes(-.1,.9,.2)}),1,'hold'),
     (SHOW+20,Q(yaw=.75,nod=-.05,tilt=-.05,chest=(16.,-348.),head=(20.,-498.),hl=(80.,-290.),al=-.1,kl='zeig',m=M(26,0,.9),brow=1.4,cheek=1.,**{**palm,**eyes(-.2,.9,.1)}),8,'soft'),
     (NOD+12,Q(yaw=.3,nod=-.3,tilt=0.,chest=(6.,-356.),head=(0.,-506.),hl=(-70.,-300.),al=-.5,kl='sanft',m=M(16,0,-.3),brow=.8,puff=1.,**{**palm,**eyes(.1,.6,-.6)}),10,'pop'),
     (DROP-8,Q(yaw=-.75,nod=.1,tilt=-.12,sq=.96,chest=(-10.,-350.),head=(-34.,-492.),hl=(-132.,-420.),al=-.9,kl='flach',m=M(22,.3,-1.,-.3,1),puff=1.,ear=-.5,**{**palm,**eyes(1.)}),7,'soft'),
     (DROP,Q(yaw=-.75,nod=.15,tilt=-.12,sq=.95,chest=(-10.,-350.),head=(-34.,-490.),hl=(-132.,-420.),al=-.9,kl='flach',m=M(24,.35,-1.,-.3,1),ear=-.6,hr=(236.,-470.),ar=-.6,kr='offen',br=1,**eyes(1.)),3,'pop'),
     (B1+5,Q(yaw=-.4,nod=.1,tilt=-.08,chest=(-4.,-348.),head=(-24.,-494.),hl=(-120.,-400.),al=-.9,kl='sanft',m=M(16,0,-.9),hr=(200.,-400.),ar=-.7,kr='offen',br=1,**{**eyes(1.,.9,.6,.7),'lid':(1.,.05)}),5,'pop'),
     (B2-2,Q(yaw=.6,nod=.45,chest=(10.,-344.),head=(18.,-488.),hl=(-90.,-260.),kl='ruhe',m=M(14,0,-.6),hr=(120.,-280.),kr='ruhe',brow=.6,**eyes(-.3,.8,.8,.7)),7,'soft'),
     (B4+2,Q(yaw=.6,nod=.4,chest=(14.,-338.),head=(24.,-476.),hl=(-90.,-250.),kl='ruhe',m=M(20,0,-1.1),hr=(110.,-260.),kr='ruhe',brow=0.,**eyes(.42,.7,.8,1.)),7,'soft'),
     (TSK+6,Q(yaw=.75,nod=.1,chest=(4.,-346.),head=(8.,-492.),hl=(-90.,-250.),kl='ruhe',m=M(16,0,-1.),hr=(110.,-260.),kr='ruhe',brow=.4,**eyes(.25,1.,.1,1.)),7,'soft'))
    r=act(K,t)
    if B1<=t<B1+2: r['head']=(r['head'][0],r['head'][1]+8)
    return r
FX=1640.
def bG(t):
    """harder"""
    K=Ch((FLO,Q(yaw=.1,nod=-.2,pel=(0.,-124.),chest=(0.,-362.),head=(0.,-512.),hl=(-92.,-606.),hr=(92.,-606.),al=-pi/2+.75,ar=-pi/2-.75,kl='griff',kr='griff',bl=-1,br=1,m=M(24,.3,-.6,0,1),**eyes(.3,0.,.3,1.,.6)),1,'hold'),
     (FLO+4,Q(yaw=.1,nod=-.4,pel=(-6.,-132.),chest=(-22.,-372.),head=(-34.,-518.),tilt=-.08,hl=(-116.,-606.),hr=(66.,-612.),al=-pi/2+.75,ar=-pi/2-.75,kl='griff',kr='griff',bl=-1,br=1,m=M(26,.4,-.6,0,1),fl=(-70.,0.,0.),fr=(62.,-8.,-.2),**eyes(.35,0.,.2,1.,.8)),12,'soft'),
     (SLAM-3,Q(yaw=.1,nod=.6,pel=(0.,-92.),chest=(22.,-268.),head=(44.,-392.),tilt=.06,hl=(-30.,-176.),hr=(112.,-176.),al=1.2,ar=pi-1.2,kl='offen',kr='offen',bl=1,br=-1,m=M(28,.5,-.8,0,1),fl=(-74.,0.,0.),fr=(74.,0.,0.),**eyes(.4,.1,1.,1.,.8)),4,'lin'),
     (SLAM+9,Q(yaw=.0,nod=.7,pel=(0.,-96.),chest=(16.,-292.),head=(30.,-420.),hl=(-60.,-190.),hr=(120.,-190.),kl='offen',kr='offen',m=M(14,0,-.4),brow=.4,fl=(-74.,0.,0.),fr=(74.,0.,0.),**eyes(-.1,0.,1.,.9)),6,'soft'),
     (SLAM+16,Q(yaw=-.6,nod=.4,pel=(0.,-100.),chest=(8.,-306.),head=(4.,-438.),hl=(-90.,-210.),hr=(110.,-210.),kl='sanft',kr='sanft',m=M(14,0,-.5),brow=.6,fl=(-74.,0.,0.),fr=(74.,0.,0.),**eyes(-.1,-1.,.7,.9)),5,'snap'),
     (SLAM+23,Q(yaw=.2,nod=-.7,pel=(0.,-112.),chest=(0.,-338.),head=(-6.,-484.),tilt=-.06,hl=(-110.,-230.),hr=(110.,-230.),kl='sanft',kr='sanft',m=M(14,.2,-.6),brow=1.3,fl=(-74.,0.,0.),fr=(74.,0.,0.),**eyes(-.8,.1,-1.,.7)),5,'pop'),
     (HEAD,Q(yaw=.05,nod=.3,sq=.80,pel=(0.,-104.),chest=(0.,-318.),head=(0.,-440.),hl=(-130.,-250.),hr=(130.,-250.),kl='offen',kr='offen',m=M(24,.3,-1.2,0,1),fl=(-70.,0.,0.),fr=(70.,0.,0.),**eyes(1.)),2,'lin'),
     (HEAD+3,Q(yaw=.0,nod=.0,pel=(0.,-116.),chest=(0.,-342.),head=(0.,-490.),hl=(-140.,-200.),hr=(140.,-200.),m=M(20,0,-1.),fl=(-66.,0.,0.),fr=(66.,0.,0.),**eyes(.45,0.,-.05)),8,'pop'))
    return act(K,t)
def bH(t):
    """with iron"""
    v=(t-BANG);z=9*math.exp(-v/9.)*(1 if t%2 else -1) if 0<=v<24 else 0.
    K=Ch((PAN,Q(yaw=.6,nod=.2,chest=(0.,-350.),head=(0.,-496.),hr=(130.,-420.),ar=-1.2,br=1,kr='faust',hl=(-96.,-250.),m=M(22,.3,-.6,0,1),**eyes(.3,.8,.7,1.,.7)),1,'hold'),
     (PAN+3,Q(yaw=.55,nod=-.1,tilt=-.06,pel=(-6.,-124.),chest=(-30.,-366.),head=(-48.,-512.),hr=(60.,-590.),ar=-2.0,br=1,kr='faust',hl=(-20.,-300.),kl='offen',m=M(26,.45,-.6,0,1),**eyes(.3,.8,.7,1.,.9)),12,'soft'),
     (BANG-4,Q(yaw=.6,nod=.5,tilt=.08,chest=(26.,-332.),head=(48.,-464.),hr=(128.,-336.),ar=.02,br=-1,kr='faust',hl=(-90.,-300.),kl='offen',m=M(26,.4,-1.,0,1),**eyes(.5,.8,.9,1.,.9)),4,'lin'),
     (BANG+1,Q(yaw=.4,nod=.1,chest=(10.+z,-346.),head=(14.-z*1.3,-494.),hr=(128.-z,-336.),ar=.02,br=-1,kr='faust',hl=(-120.+z*2,-300.),kl='offen',m=M(26,.30,-1.2,0,1),ear=z*.10,pom=-z*.05,**eyes(-1.,z*.1,0.,.4,0.,1.12)),2,'pop'),
     (LOOKP-4,Q(yaw=.5,nod=-.1,chest=(0.,-350.),head=(-6.,-500.),hr=(232.,-330.),ar=-.55,br=1,kr='faust',hl=(-96.,-250.),kl='ruhe',m=M(16,0,-.8),brow=1.,**eyes(-.2,.9,-.1,.9)),9,'pop'),
     (LOOKP+14,Q(yaw=.35,nod=.0,tilt=-.05,chest=(0.,-346.),head=(-8.,-492.),hr=(232.,-330.),ar=-.55,br=1,kr='faust',hl=(-96.,-250.),kl='ruhe',m=M(20,0,-1.1),brow=.2,**eyes(.45,.8,-.1,1.)),7,'soft'))
    return act(K,t)
IX=960.
def bI(t):
    """out"""
    K=Ch((WIN,Q(yaw=-.7,nod=0.,chest=(4.,-350.),head=(-4.,-498.),hr=(180.,-430.),ar=-1.,br=1,kr='griff',hl=(-130.,-330.),kl='zeig',al=pi+.2,m=M(22,.2,-.4,0,1),**eyes(.3,-.9,-.1,1.,.6)),1,'hold'),
     (WIN+4,Q(yaw=-.6,nod=-.15,tilt=.1,pel=(14.,-116.),chest=(46.,-344.),head=(62.,-490.),hr=(256.,-300.),ar=1.,br=-1,kr='griff',hl=(-120.,-440.),kl='offen',al=pi+.5,bl=-1,m=M(26,.3,-.6,0,1),**eyes(.35,-.9,-.2,1.,.9)),13,'soft'),
     (THROW-4,Q(yaw=-.8,nod=.1,tilt=-.12,pel=(-10.,-112.),chest=(-44.,-340.),head=(-76.,-478.),hr=(-40.,-560.),ar=-2.6,br=1,kr='offen',hl=(-90.,-250.),kl='faust',bl=1,m=M(28,.6,-.8,0,1),pom=1.,**eyes(.3,-1.,-.3,1.,.9)),4,'lin'),
     (THROW,Q(yaw=-.8,nod=.3,tilt=-.10,pel=(-8.,-114.),chest=(-50.,-332.),head=(-84.,-468.),hr=(-150.,-330.),ar=pi-.4,br=-1,kr='offen',hl=(-90.,-240.),kl='faust',bl=1,m=M(24,.4,-.6,0,1),**eyes(.2,-1.,-.3,1.,.6)),6,'soft'),
     (TING-2,Q(yaw=-.75,nod=-.2,tilt=0.,chest=(-20.,-350.),head=(-34.,-498.),hr=(4.,-520.),ar=pi+.05,br=1,kr='flach',hl=(-120.,-240.),kl='ruhe',m=M(16,0,.2),brow=.8,**eyes(.12,-.9,-.35,.9)),8,'pop'),
     (TING+14,Q(yaw=-.4,nod=-.1,tilt=.05,chest=(0.,-350.),head=(-4.,-500.),hr=(110.,-250.),kr='ruhe',hl=(-110.,-250.),kl='ruhe',happy=1,m=M(34,.4,1.2,0,1),cheek=1.,brow=1.,**eyes(1.)),7,'pop'),
     (CATCH-3,Q(yaw=-.5,nod=-.1,tilt=.08,chest=(14.,-346.),head=(24.,-490.),hr=(110.,-260.),kr='offen',hl=(-196.,-430.),al=pi+1.2,bl=-1,kl='griff',m=M(18,.2,-.8),brow=1.2,ear=.7,pom=-.8,**eyes(-1.,-.6,-.2,.55)),3,'pop'),
     (CATCH+10,Q(yaw=-.6,nod=.0,chest=(0.,-344.),head=(-4.,-490.),hr=(110.,-250.),kr='ruhe',hl=(-170.,-400.),al=pi+1.3,bl=-1,kl='griff',m=M(18,0,-1.1),brow=.2,**eyes(.42,-.9,.0,1.)),8,'soft'))
    return act(K,t)
def bK(t):
    """midnight"""
    br_=math.sin(t*.13)*2;slump=dict(pel=(0.,-60.),chest=(-10.,-196.+br_),head=(6.,-300.+br_*.5),lb=False);AR=dict(hl=(-176.+1.5*sin(t*.1),-32.),al=pi/2+.1,hr=(150.+1.5*sin(t*.1+1),-30.),ar=pi/2-.1,kl='ruhe',kr='ruhe',bl=1,br=-1)
    wp=(10*cos(t*.7),12*sin(t*.7))
    K=Ch((LATE,Q(slump,AR,yaw=.5,nod=.1,tilt=.10,m=M(18,0,-1.1),brow=-.2,ear=-.5,**eyes(.55,.8,.1)),1,'hold'),
     (SIGH,Q(slump,AR,yaw=.6,nod=.1,tilt=.08,puff=1.,m=M(9,.35,0.,.6),brow=.2,ear=-.3,**eyes(.6,.8,.1)),6,'soft'),
     (SIGH+12,Q(slump,AR,yaw=.6,nod=.15,tilt=.08,m=M(18,0,-.6),brow=.4,ear=-.2,**eyes(.35,.9,.2)),6,'soft'),
     (WIPE,Q(slump,AR,yaw=.65,nod=.1,tilt=.02,head=(22.,-306.),hr=(196.+wp[0],-262.+wp[1]),ar=-.1,kr='flach',br=1,m=M(16,0,0.),brow=.4,**eyes(.35,.9,.2)),8,'soft'),
     (WIPE+20,Q(slump,AR,yaw=.65,nod=.05,tilt=-.05,head=(14.,-308.),m=M(24,0,.9),brow=.5,cheek=1.,**eyes(.3,.9,.1)),8,'soft'),
     (PAT,Q(slump,AR,yaw=.65,nod=.0,tilt=-.08,head=(16.,-308.),hr=(214.,-336.+10*abs(sin((t-PAT)*.5))),ar=.6,kr='zeig',br=1,m=M(26,0,1.1),brow=.7,cheek=1.,happy=1,**eyes(1.)),8,'soft'))
    return act(K,t)
SHX=1560.;CPX=1690.;ST=Steps([(CARRY-9,0,1310.,GY),(CARRY-2,1,1400.,GY),(CARRY+7,0,1420.,GY),(CARRY+16,1,1550.,GY),(CARRY+26,0,SHX-62,GY),(CARRY+33,1,SHX+62,GY)],air=8,lift=46.)
def bL(t):
    """gently, with both hands"""
    if t<PLACE-6:
        a,b=ST.foot(0,t),ST.foot(1,t);x=float(np.interp(t,[CARRY-6,CARRY+28],[1345.,SHX]));LT.foot(t,'Bartek L',a[0],a[1],a[3]);LT.foot(t,'Bartek R',b[0],b[1],b[3]);bob=6*abs(sin((t-CARRY)*pi/9.))
        return act(Ch((CARRY,Q(HOLDB,at=(x,GY),yaw=.7,nod=.25,pel=(0.,-126.-bob),chest=(8.,-352.-bob),head=(16.,-498.-bob),fl=(a[0]-x,a[1]-GY,a[2]*.6),fr=(b[0]-x,b[1]-GY,b[2]*.6),**{**h2((20.,-330.-bob),42,-46,'griff',50.),**eyes(.3,.4,.7)}),1,'hold')),t)
    u=Ch((PLACE,0.,1,'hold'),(PLACE+2,1.,12,'soft'))(t);px_=lerp(20.,CPX-SHX,u);cy_=lerp(-300.,SY-14-GY,u)
    B=lambda **k:Q(at=(SHX,GY),back=True,pel=(6.*u,-120.-14*u),chest=(24.*u,-352.-20*u),head=(-6.*u,-500.-18*u),tilt=.10*u,fl=(-62.,0.,.0),fr=(62.,0.,.0),bl=-1,br=1,**k)
    if t<REL: return dict(B(hl=(px_-96.,cy_+72.*u-36*(1-u)),hr=(px_+96.,cy_-32.),al=-.5,ar=pi+.25,kl='kelle',kr='griff'))
    f=clamp((t-REL)/12.);o=26*sm(REL+4,REL+18,t);k=(lerp(.62,.0,f),lerp(.62,.0,clamp(f*1.6-.5)),lerp(.62,0.,clamp(f*1.3-.2)));hk=(k,lerp(.08,.35,f),(-1.1,.3))
    if t<OK_: r=B(hl=(px_-96.-o*1.4,cy_+72.+o*.6),hr=(px_+96.+o,cy_-32.-o*.2),al=-.5,ar=pi+.25+.6*f,kl='kelle',kr=hk);v=sm(REL+10,OK_,t);r['chest']=(24.-14*v,-372.+24*v);r['head']=(-6.,-518.+22*v);r['pel']=(6.,-134.+14*v);return r
    K=Ch((OK_,Q(HOLDB,at=(SHX,GY),yaw=.6,nod=-.5,hl=(-160.,-470.),hr=(196.,-500.),al=-1.2,ar=pi+1.2,bl=-1,br=1,kl='offen',kr='offen',brow=.7,**eyes(-.2,.2,-1.,.8)),1,'hold'),
     (EXH2,Q(at=(SHX,GY),yaw=-.1,nod=0.,chest=(0.,-342.),head=(0.,-488.),hl=(-120.,-230.),hr=(120.,-230.),kl='ruhe',kr='ruhe',happy=1,m=M(16,.4,.2),cheek=1.,**eyes(1.)),8,'pop'),
     (EXH2+9,Q(at=(SHX,GY),yaw=-.2,nod=-.05,chest=(0.,-346.),head=(0.,-494.),hl=(-120.,-226.),hr=(120.,-226.),kl='ruhe',kr='ruhe',happy=1,m=M(34,0,1.2),cheek=1.,**eyes(1.)),7,'soft'))
    return act(K,t)
# the cabinet leans round its left foot
UPA=9.6      # so far is it up when the cup stands under its left foot
def lean(t):
    """how far it leans (degrees), how far the china has slid"""
    if t<TIK+2: return 0.,0.
    if t<FIND: return Ch((TIK+2,(-1.6,-4.),1,'hold'),(TIK+3,(-2.,-6.),4,'pop'),(LEAN,(-10.,-26.),12,'fall'),(HOLD,(-9.,-34.),3,'lin'),(HOLD+8,(-8.6+.35*sin(t*2.),-34.),6,'soft'),(HOLD+16,(-1.,-6.),14,'soft'),(HOLD+30,(UPA+2.2,14.),12,'soft'),(WED+1,(UPA,20.),4,'pop'))(t)
    return Ch((FIND,(UPA,0.),1,'hold'),(FIND,(0.,0.),6,'fall'),(FIND+6,(2.4,0.),5,'soft'),(FIND+11,(-1.6,0.),7,'soft'),(FIND+18,(.8,0.),7,'soft'),(FIND+25,(0.,0.),6,'soft'),(LEANB+6,(1.6,0.),5,'pop'),(LEANB+11,(0.,0.),6,'soft'))(t)
def side(h,a):
    x0,y0=CX-CW/2,GY-13;r_=math.radians(a)
    if a>0: return add((x0+CW,y0),rot((-CW,-h),r_))
    return x0+h*sin(r_),y0-h*cos(r_)
HX=1620.
def bN(t):
    """no no no no"""
    a,_=lean(t);s1,s2=side(235.,a),side(345.,a);p1=(s1[0]-HX-30,s1[1]-GY);p2=(s2[0]-HX-30,s2[1]-GY)
    if t<HOLD-6:
        cx_,cy_=cup_floor(min(t,TIK)) [:2] if t>=TIP else (CPX,500.);dx=clamp((cx_-1600.)/220.,-1,1);dy=clamp((cy_-660.)/330.,-1.,1.)
        K=Ch((TIP,Q(at=(1560.,GY),yaw=-.2,nod=-.05,hl=(-120.,-226.),hr=(120.,-226.),happy=1,m=M(34,0,1.2),cheek=1.,**eyes(1.)),1,'hold'),
         (TIP+4,Q(at=(1560.,GY),yaw=.8,nod=-.2,pel=(-8.,-118.),chest=(-22.,-352.),head=(-34.,-502.),hl=(-100.,-330.),hr=(150.,-390.),al=-.9,ar=-.7,kl='offen',kr='offen',br=1,m=M(22,.5,-.9),brow=1.3,ear=.8,pom=.6,**eyes(-1.,dx,dy,.55)),5,'pop'),
         (LAND2,Q(at=(1560.,GY),yaw=.8,nod=.4,pel=(0.,-108.),chest=(0.,-334.),head=(10.,-474.),hl=(-100.,-290.),hr=(160.,-310.),al=-.6,ar=-.4,kl='offen',kr='offen',m=M(18,.3,-.9),brow=1.,ear=.5,**eyes(-.8,.9,dy,.6)),8,'soft'),
         (TIK+4,Q(at=(1560.,GY),yaw=.9,nod=-.1,pel=(-4.,-114.),chest=(-8.,-346.),head=(-10.,-492.),hl=(-100.,-300.),hr=(150.,-330.),al=-.7,ar=-.5,kl='offen',kr='offen',m=M(12,0,-.7),brow=1.4,ear=1.,**eyes(-1.,1.,-.4,.5)),6,'soft'))
        return act(K,t)
    f=dict(fl=(-120.,0.,0.),fr=(38.,0.,0.));x=lerp(1560.,HX,EASE['out']((t-HOLD+6)/6.))
    K=Ch((HOLD-6,Q(at=(x,GY),yaw=.9,nod=.1,pel=(-6.,-104.),chest=(36.,-318.),head=(66.,-450.),tilt=.12,hl=(110.,-290.),hr=(150.,-430.),al=-.5,ar=-.6,br=1,kl='offen',kr='offen',m=M(26,.6,-1.,0,1),brow=1.,pom=1.,fl=(-120.,0.,0.),fr=(38.,0.,0.),**eyes(-.8,1.,-.2,.6)),1,'hold'),
     (HOLD,Q(f,at=(HX,GY),yaw=.5,nod=.1,sq=.93,tilt=.16,pel=(-34.,-96.),chest=(-6.,-300.),head=(26.,-436.),hl=p1,hr=p2,al=-1.2,ar=-1.3,kl='flach',kr='flach',bl=1,br=1,m=M(28,.35,-1.1,0,1),puff=1.,brow=.6,cheek=1.,sweat=.3,**eyes(1.)),4,'pop'),
     (HOLD+18,Q(f,at=(HX,GY),yaw=.5,nod=.0,sq=.96,tilt=.10,pel=(-24.,-104.),chest=(-2.,-322.),head=(24.,-462.),hl=p1,hr=p2,al=-1.2,ar=-1.3,kl='flach',kr='flach',bl=1,br=1,m=M(26,.3,-1.,0,1),puff=1.,brow=.6,cheek=1.,sweat=.7,**eyes(.3,.6,-.4,.8,.5)),12,'soft'),
     (UPR-6,Q(f,at=(HX,GY),yaw=.7,nod=.6,tilt=.06,pel=(-20.,-106.),chest=(0.,-330.),head=(20.,-468.),hl=p1,hr=p2,al=-1.2,ar=-1.3,kl='flach',kr='flach',bl=1,br=1,m=M(16,0,-.5),brow=.6,sweat=1.,**eyes(.1,.9,1.,.9)),6,'soft'),
     (UPR+1,Q(at=(HX,GY),yaw=.7,nod=.6,tilt=.02,pel=(16.,-108.),chest=(22.,-334.),head=(34.,-474.),fl=(-70.,0.,0.),fr=(134.,-18.,-.2),hl=p1,hr=p2,al=-1.2,ar=-1.3,kl='flach',kr='flach',bl=1,br=1,puff=1.,m=M(12,0,-.5,.4),brow=.5,**eyes(.1,.9,1.,.9)),6,'soft'),
     (WED-4,Q(at=(HX,GY),yaw=.7,nod=.5,tilt=.04,pel=(42.,-106.),chest=(40.,-332.),head=(56.,-470.),fl=(-70.,0.,0.),fr=(214.,-4.,0.),hl=p1,hr=p2,al=-1.2,ar=-1.3,kl='flach',kr='flach',bl=1,br=1,puff=1.,m=M(12,0,-.5,.4),brow=.5,**eyes(.1,.9,1.,.9)),5,'soft'),
     (WED+9,Q(at=(HX,GY),yaw=.7,nod=.1,pel=(-10.,-116.),chest=(0.,-346.),head=(10.,-490.),fl=(-70.,0.,0.),fr=(74.,0.,0.),hl=p1,hr=p2,al=-1.2,ar=-1.3,kl='flach',kr='flach',bl=1,br=1,puff=1.,m=M(11,0,-.6),brow=.6,**eyes(-.2,.9,.0,.8)),6,'soft'),
     (LET,Q(at=(HX,GY),yaw=.7,nod=.0,pel=(-10.,-118.),chest=(-8.,-350.),head=(-4.,-498.),fl=(-70.,0.,0.),fr=(74.,0.,0.),hl=(90.,-270.),hr=(150.,-400.),al=-.6,ar=-.8,kl='offen',kr='offen',bl=1,br=1,puff=1.,m=M(11,0,-.6),brow=.8,**eyes(-.4,.9,.0,.8)),9,'soft'),
     (SMI,Q(at=(HX,GY),yaw=.4,nod=0.,pel=(-10.,-118.),chest=(-10.,-346.),head=(-10.,-494.),fl=(-70.,0.,0.),fr=(74.,0.,0.),hl=(-130.,-230.),hr=(100.,-230.),m=M(32,0,1.1),brow=.6,cheek=1.,**eyes(.15,.8,.0)),7,'pop'),
     (PUH-6,Q(at=(HX,GY),yaw=.5,nod=-.2,sq=1.05,pel=(-14.,-120.),chest=(-22.,-358.),head=(-28.,-512.),fl=(-70.,0.,0.),fr=(74.,0.,0.),hl=(-130.,-240.),hr=(100.,-240.),puff=1.6,m=M(12,.25,0.),brow=.9,cheek=1.,**eyes(1.)),7,'soft'),
     (PUH+2,Q(at=(HX,GY),yaw=.7,nod=.2,sq=.97,pel=(-8.,-114.),chest=(4.,-336.),head=(20.,-476.),fl=(-70.,0.,0.),fr=(74.,0.,0.),hl=(-120.,-226.),hr=(110.,-226.),m=M(10,.5,0.,.5),happy=1,brow=.4,**eyes(1.)),6,'soft'),
     (DOORS+4,Q(at=(HX,GY),yaw=.9,nod=-.1,sq=1.03,pel=(-10.,-116.),chest=(-6.,-350.),head=(-4.,-502.),fl=(-70.,0.,0.),fr=(74.,0.,0.),hl=(-120.,-230.),hr=(110.,-230.),kl='offen',kr='offen',m=M(12,.2,-.6),brow=1.4,ear=1.1,**eyes(-1.,1.,-.1,.5,0.,1.1)),5,'pop'))
    return act(K,t)
# --- everything he catches
CC=2062.
IT=[ # what, from (on the shelf), when it leaves, when it is caught, by whom, how high in the pile, size
 ('p',(1940.,560.),C1-9,C1,'R',0,46.),('t',(2050.,770.),C2-9,C2,'L',0,1.),('p',(2030.,560.),C3-9,C3,'R',1,44.),('c',(2190.,770.),C4-9,C4,'L',1,1.),('p',(2110.,560.),C5-10,C5,'H',0,46.),('c',(2130.,960.),C6-8,C6,'F',0,1.),('c',(1960.,770.),C7-10,C7,'H',1,1.05),('p',(2210.,560.),C7-8,C7+2,'R',2,42.)]
def bO(t):
    w=2.6*sin(t*1.35)*(t>=BAL);x=lerp(HX,CC,EASE['out']((t-RUNC)/9.));R0,L0=dict(kr='kelle',ar=-.25,br=1),dict(kl='kelle',al=pi+.25,bl=-1)
    run=dict(fl=(-62.-40*cos(t*1.6),-24*max(0,sin(t*1.6)),0.),fr=(62.+40*cos(t*1.6),-24*max(0,-sin(t*1.6)),0.));one=dict(fl=(-30.,0.,0.),fr=(168.,-78.,-.10))
    W=eyes(-1.,.8,-.5,.6,0.,1.08);OO=M(20,.45,-.8)
    K=Ch((RUNC,Q(run,R0,L0,at=(x,GY),yaw=.9,nod=-.1,tilt=.08,chest=(16.,-346.),head=(30.,-490.),hl=(-80.,-330.),hr=(190.,-390.),m=OO,brow=1.3,pom=1.,ear=.8,**W),1,'hold'),
     (C1-3,Q(R0,L0,at=(x,GY),yaw=-.2,nod=-.4,chest=(6.,-350.),head=(4.,-500.),hl=(-150.,-330.),hr=(214.,-404.),m=OO,brow=1.3,ear=.8,**eyes(-1.,.8,-.6,.6)),4,'pop'),
     (C2-4,Q(R0,L0,at=(x,GY),yaw=-.8,nod=.1,tilt=-.08,chest=(-14.,-342.),head=(-30.,-486.),hl=(-236.,-338.),hr=(214.,-400.),m=OO,brow=1.3,ear=.8,**eyes(-1.,-1.,.1,.6)),5,'pop'),
     (C3-4,Q(R0,L0,at=(x,GY),yaw=.8,nod=-.3,tilt=.08,chest=(14.,-348.),head=(26.,-496.),hl=(-226.,-344.),hr=(232.,-392.),m=OO,brow=1.3,ear=.8,**eyes(-1.,1.,-.5,.6)),5,'pop'),
     (C4-4,Q(R0,L0,at=(x,GY),yaw=-.8,nod=.0,tilt=-.10,chest=(-16.,-340.),head=(-32.,-482.),hl=(-240.,-326.),hr=(214.,-404.),m=OO,brow=1.3,ear=.8,**eyes(-1.,-1.,.0,.6)),5,'pop'),
     (C5-4,Q(R0,L0,at=(x,GY),yaw=0.,nod=-.6,sq=1.03,chest=(0.,-350.),head=(0.,-504.),hl=(-226.,-344.),hr=(222.,-398.),m=M(14,.2,-.6),brow=1.6,ear=.8,**eyes(-1.,0.,-1.,.6)),5,'pop'),
     (C6-5,Q(R0,L0,one,at=(x,GY),yaw=.5,nod=.4,tilt=-.05,pel=(-28.,-122.),chest=(-34.,-350.),head=(-32.,-498.),hl=(-250.,-352.),hr=(196.,-404.),m=M(18,.3,-1.),brow=1.3,ear=.8,**eyes(-1.,.8,.9,.6)),6,'pop'),
     (C7-4,Q(R0,L0,one,at=(x,GY),yaw=.1,nod=-.5,pel=(-28.,-122.),chest=(-30.,-352.),head=(-28.,-502.),hl=(-244.,-356.),hr=(200.,-402.),m=M(16,.2,-1.),brow=1.6,ear=.8,**eyes(-1.,.1,-1.,.6)),5,'pop'),
     (BAL,Q(R0,L0,one,at=(x,GY),yaw=.0,nod=.0,pel=(-28.+w*.6,-122.),chest=(-28.-w,-350.),head=(-26.+w*1.2,-498.),hl=(-240.-w,-352.+w*2.),hr=(200.-w,-400.-w*2.),puff=1.,m=M(11,0,-.4),brow=.8,ear=.4,sweat=clamp((t-BAL)/50.),**eyes(-.6,0.,0.,.7)),7,'soft'),
     (BAL+26,Q(R0,L0,one,at=(x,GY),yaw=.0,nod=-.05,pel=(-28.+w*.4,-122.),chest=(-28.-w*.7,-350.),head=(-26.+w*.8,-498.),hl=(-240.-w*.7,-352.+w*1.2),hr=(200.-w*.7,-400.-w*1.2),m=M(28,0,.9),brow=.9,cheek=1.,**eyes(.05,0.,0.,.9)),9,'soft'),
     (DOOR+14,Q(R0,L0,one,at=(x,GY),yaw=.9,nod=.0,pel=(-28.+w*.4,-122.),chest=(-28.-w*.7,-350.),head=(-24.+w*.8,-498.),hl=(-240.-w*.7,-352.+w*1.2),hr=(200.-w*.7,-400.-w*1.2),m=M(28,0,.9),brow=1.1,cheek=1.,**eyes(-.1,1.,.1,.9)),6,'soft'),
     (WAVE-8,Q(R0,L0,one,at=(x,GY),yaw=.8,nod=-.1,tilt=.07,pel=(-28.,-122.),chest=(-26.,-352.),head=(-20.,-502.),hl=(-240.,-352.),hr=(200.,-400.),m=M(34,.5,1.2,0,1),happy=1,brow=1.2,cheek=1.,**eyes(1.)),6,'pop'),
     (WAVE,Q(L0,one,at=(x,GY),yaw=.8,nod=-.1,tilt=.07,pel=(-28.,-122.),chest=(-26.,-352.),head=(-20.,-502.),hl=(-240.,-352.),hr=(190.,-520.),ar=-pi/2+.42*sin((t-WAVE)*1.05),br=1,kr='offen',m=M(34,.5,1.2,0,1),happy=1,brow=1.2,cheek=1.,**eyes(1.)),4,'pop'),
     (OOPS,Q(L0,one,at=(x,GY),yaw=.8,nod=-.2,tilt=.03,pel=(-28.,-122.),chest=(-26.,-352.),head=(-20.,-504.),hl=(-240.,-352.),hr=(190.,-520.),ar=-pi/2,br=1,kr='offen',m=M(30,.3,-.9,0,1),brow=1.6,ear=1.2,**eyes(-1.,.8,-.5,.4,0.,1.12)),3,'pop'))
    return act(K,t)
def bR(t):
    """what is left of the evening. he sits in it"""
    s=dict(at=(1985.,GY+26.),pel=(0.,-58.),chest=(0.,-250.),head=(0.,-392.),fl=(-80.,0.,0.),fr=(80.,0.,0.));p=CUPE(t)
    d=12*sin((t-DRINK)*.5)*(DRINK+8<=t<DRINK+16)
    K=Ch((PILE,Q(s,yaw=-.7,nod=.1,tilt=.10,hl=(-130.,-120.),hr=(130.,-120.),m=M(18,0,-1.1),ear=-.6,brow=.3,**eyes(.3,-1.,.2)),1,'hold'),
     (TOCK+4,Q(s,yaw=-.7,nod=.1,tilt=.08,hl=(-130.,-120.),hr=(130.,-120.),m=M(16,0,-1.),ear=-.4,brow=.8,**eyes(-.2,-1.,.2,.8)),5,'pop'),
     (SIT+4,Q(s,yaw=.8,nod=.0,tilt=.12,hl=(-120.,-110.),hr=(120.,-110.),m=M(16,0,-1.2),ear=-1.,brow=.9,**eyes(.2,1.,.3,.8)),8,'soft'),
     (GLK+6,Q(s,yaw=.7,nod=.4,tilt=.10,hl=(-120.,-110.),hr=(120.,-110.),m=M(14,0,-1.),ear=-1.,brow=.8,**eyes(.3,.8,.9,.8)),8,'soft'),
     (FIND-12,Q(s,yaw=-.8,nod=.4,tilt=-.10,chest=(-20.,-244.),head=(-40.,-376.),hl=(-164.-5*max(0,sin((t-FIND+12)*1.6))*(t>=FIND-9),-70.),al=.30,kl='griff',hr=(100.,-120.),m=M(16,0,-.4),ear=0.,brow=.3,**eyes(.1,-1.,.9)),8,'soft'),
     (FIND,Q(s,yaw=-.7,nod=-.1,tilt=-.04,chest=(-6.,-252.),head=(-10.,-396.),hr=(100.,-120.),m=M(14,.2,-.3),ear=.6,brow=1.2,**{**lh(p),**eyes(-.6,-.9,-.0,.7)}),6,'pop'),
     (GIVE-6,Q(s,yaw=.2,nod=.3,chest=(0.,-250.),head=(0.,-392.),m=M(16,0,-.2),brow=.8,ear=.2,**{**lh(p),**rh(p),**eyes(.2,.2,.9)}),6,'soft'),
     (GIVE+1,Q(s,yaw=.75,nod=.1,tilt=.05,chest=(14.,-250.),head=(20.,-392.),hl=(-90.,-120.),kl='ruhe',m=M(22,0,-.4),brow=1.3,ear=-.2,**{**uh(p),**eyes(.0,.9,.2,.85)}),9,'pop'),
     (POUR+10,Q(s,yaw=.75,nod=.1,tilt=.02,chest=(12.,-252.),head=(18.,-396.),hl=(-90.,-120.),kl='ruhe',m=M(26,0,.9),brow=1.2,cheek=1.,ear=.2,**{**uh(p),**eyes(.0,.9,.2)}),8,'soft'),
     (DRINK,Q(s,yaw=.2,nod=-.3,tilt=-.04,chest=(0.,-254.),head=(0.,-398.),hl=(-90.,-120.),kl='ruhe',m=M(9,.2,0.),happy=1,cheek=1.,**{**rh(p),'br':1,**eyes(1.)}),9,'soft'),
     (DRINK+14,Q(s,yaw=.3,nod=0.,tilt=.04,chest=(-2.,-254.),head=(-2.,-398.),hl=(-90.,-120.),kl='ruhe',m=M(34,0,1.2),happy=1,cheek=1.,ear=.3,**{**rh(p),**eyes(1.)}),7,'pop'),
     (LEANB,Q(s,yaw=.2,nod=-.25,tilt=-.10,pel=(0.,-60.),chest=(-10.,-256.),head=(-26.,-398.),hl=(-110.,-110.),kl='ruhe',m=M(32,0,1.2),happy=1,cheek=1.,**{**rh(p),**eyes(1.)}),10,'soft'),
     (FALL-6,Q(s,yaw=.0,nod=-.35,tilt=-.02,chest=(-4.,-256.),head=(-8.,-402.),hl=(-110.,-110.),kl='ruhe',m=M(20,0,.2),brow=1.3,ear=1.2,**{**rh(p),**eyes(-.6,0.,-1.,.7)}),5,'pop'),
     (BAM,Q(s,yaw=.0,nod=.0,sq=.9,chest=(0.,-246.),head=(0.,-380.),hl=(-110.,-110.),kl='ruhe',m=M(20,0,-.6),brow=1.6,ear=1.2,**{**rh(p),**eyes(-1.,0.,0.,.42,0.,1.15)}),2,'pop'),
     (CLEAR+22,Q(s,yaw=.5,nod=.0,chest=(0.,-250.),head=(0.,-392.),hl=(-110.,-110.),kl='ruhe',m=M(24,0,.1),brow=.8,ear=.2,**{**rh(p),**eyes(.1,.9,.3,.9)}),8,'soft'))
    return act(K,t)
CUPE=Ch((FIND,(1894.,1130.),1,'hold'),(FIND+1,(1836.,1010.),6,'pop'),(GIVE-5,(1990.,1000.),6,'soft'),(GIVE+2,(2204.,1046.),9,'pop'),(DRINK,(2004.,892.),9,'soft'),(DRINK+13,(2066.,990.),7,'soft'))
def lh(p): return dict(hl=(p[0]-1985.-102.,p[1]-GY-26.-42.),al=.0,bl=1,kl='griff')
def rh(p): return dict(hr=(p[0]-1985.+106.,p[1]-GY-26.-42.),ar=pi,br=-1,kr='griff')
def uh(p): return dict(hr=(p[0]-1985.-50.,p[1]-GY-26.-14.),ar=-.1,br=-1,kr='kelle')
def act(K,t):
    """the parts arrive one after the other: eyes first, body, head, hands last"""
    q=dict(K(t));a=K(t+2);h=K(t-1);w=K(t-2)
    for k in('lid','px','py','pr','low'): q[k]=a[k]
    for k in('tilt','yaw','nod','pom'): q[k]=h[k]
    if t>=2: q['pom']=q['pom']+clamp((K(t-3)['head'][0]-K(t)['head'][0])/40.,-1.4,1.4)
    q['happy']=a.get('happy',0.);y=2.2*sin(t*2*pi/46.);q['chest']=(q['chest'][0],q['chest'][1]+y*.7);q['head']=(q['head'][0],q['head'][1]+y)
    for f in BLINK:
        if f<=t<f+4 and max(q['lid'])<.9: q['lid']=(1.,1.) if t in(f+1,f+2) else (max(.6,q['lid'][0]),max(.6,q['lid'][1]))
    return q
BLINK=(30,196,320,404,600,652,800,1008,1066,1158,1276,1412,1590,1700,1826,1980,2076,2144,2236,2262)
# --- the Jinx
def fly(t,a,b,p,h,spin): u=clamp((t-a)/(b-a));return (p[0]*(1-u),p[1]*(1-u)-h*4*u*(1-u)*(1 if p[1]>-900 else 1),spin*(1-u)) if u<1 else (0.,0.,0.)
def jin(t):
    if t<TICK+22: return None
    if t<EYE:
        T0=TICK;of=dict(stem=fly(t,T0+26,T0+40,(STEMW[0]-JX,STEMW[1]-JY),60,-7.),bowl=fly(t,T0+36,T0+50,(-420,10),190,9.),chest=fly(t,T0+42,T0+55,(-360,14),220,-8.),arms=fly(t,T0+48,T0+61,(-300,12),240,7.) ,low=fly(t,T0+54,T0+68,(-540,-40),220,-9.),upp=fly(t,T0+62,T0+78,(-540,-40),260,11.))
        for n,a in(('stem',26),('bowl',36),('chest',42),('arms',48),('low',54),('upp',62)):
            if t<T0+a: of[n]=None
        w=[f for f in(40,50,55,61,68,78) if T0+f<=t];d=(t-T0-w[-1]) if w else 9;sq=1-.10*math.exp(-d/1.6)*(1 if w else 0);r=.10*math.exp(-max(0,t-T0-78)/6.)*sin((t-T0)*1.5)*(t>=T0+78);return JQ(off=of,lid=1.,sleeve=0.,yaw=0.,sq=sq,lean=r,tilt=r*1.5,hl=(-58.,-60.),hr=(58.,-60.))
    HIP=dict(hl=(-54.,-84.),al=.6,kl='faust');E1=dict(hr=(72.,-176.),ar=-pi/2,br=1,kr='eins');wag=.22*sin((t-TSK)*.75);w3=.10*sin(t*.55)
    def TAP(t,r=6.): return max(0.,sin(t*2*pi/r))**3
    hop=lambda a:10*abs(sin(clamp((t-a)/6.)*pi)) if a<=t<a+6 else 0.
    if t<CAB:
        rl=lambda a:clamp((t-a)/12.);kn=26*max(0,sin((t-KN)*pi/5.)) if KN<=t<KN+15 else 0.
        K=Ch((EYE,JQ(lid=1.,yaw=0.,sleeve=(0.,0.),hl=(-58.,-60.),hr=(58.,-60.)),1,'hold'),(EYE+2,JQ(lid=.0,yaw=0.,sleeve=(0.,0.),tilt=.14,hl=(-58.,-60.),hr=(58.,-60.)),4,'pop'),(EYE+10,JQ(lid=.12,yaw=-.7,px=-1.,sleeve=(0.,0.),tilt=-.06,hl=(-58.,-60.),hr=(58.,-60.)),5,'snap'),
         (SL1-3,JQ(lid=.35,yaw=-.35,py=1.,sleeve=(rl(SL1),0.),hl=(-22.,-66.),al=.2,kl='faust',bl=1,hr=(lerp(-6.,-38.,rl(SL1)),-88.),ar=pi-.2,kr='griff'),6,'soft'),
         (SL2-3,JQ(lid=.35,yaw=.35,py=1.,sleeve=(1.,rl(SL2)),hr=(22.,-66.),ar=pi-.2,kr='faust',hl=(lerp(6.,38.,rl(SL2)),-88.),al=.2,kl='griff'),6,'soft'),
         (KN-5,JQ(lid=.15,yaw=-.7,px=-1.,sleeve=1.,lean=-.10,hl=(-66.,-28.-kn),al=1.1,kl='faust',hr=(54.,-84.),ar=pi-.6,kr='faust'),5,'pop'),
         (DREI-3,JQ(HIP,lid=.05,yaw=-.6,px=-1.,sleeve=1.,hr=(72.,-176.),ar=-pi/2,br=1,kr='drei',jaw=.25,sq=1.05),6,'pop'),
         (F1-4,JQ(lid=.1,yaw=-.5,px=-1.,sleeve=1.,hr=(72.,-176.),ar=-pi/2,br=1,kr='zwei',hl=(-74.,-150.),al=-.35,kl='zeig',bl=1,jaw=.15,tilt=.08),6,'pop'),
         (F2-4,JQ(E1,lid=.1,yaw=-.5,px=-1.,sleeve=1.,hl=(-72.,-72.),al=.25,kl='zeig',jaw=.15,tilt=-.06),6,'pop'),
         (H3,JQ(HIP,E1,lid=.0,yaw=-.6,px=-1.,sleeve=1.,ar=-pi/2+w3*2,jaw=.55,tilt=.05,sq=1.06),5,'pop'),
         (TURN,JQ(HIP,lid=.3,yaw=.9,px=1.,ang=.4,sleeve=1.,hr=(98.,-128.),ar=-.12,br=1,kr='zeig',jaw=.45,lean=.10),8,'pop'))
        q=dict(K(t));q['lift']=hop(H3)+hop(EYE+2);e=K(t+2);q['px'],q['py'],q['lid']=e['px'],e['py'],e['lid'];return q
    if t<LATE:
        K=Ch((CAB,JQ(HIP,E1,yaw=-.6,px=-1.,lid=.1),1,'hold'),(SHOW,JQ(HIP,E1,yaw=-.8,px=-1.,lid=-.1,lean=-.16,tilt=-.10,jaw=.2),1,'hold'),
         (SHOW+16,JQ(yaw=-.5,px=-1.,lid=.45,hl=(-78.,-110.),hr=(78.,-110.),al=-2.2,ar=-.9,kl='flach',kr='flach',bl=-1,br=1,tilt=.12,sq=.95),6,'pop'),
         (NOD-4,JQ(HIP,yaw=-.6,px=-1.,lid=.2,hr=(56.+14*cos(t*.55),-120.+14*sin(t*.55)),ar=-.9+.5*cos(t*.55),br=1,kr='flach',tilt=-.04),7,'soft'),
         (DROP-10,JQ(HIP,E1,yaw=-.7,px=-1.,lid=.0,lean=-.08),6,'soft'),
         (TSK,JQ(HIP,E1,yaw=-.55,px=-1.,lid=.42,ar=-pi/2+wag*1.6,tilt=-wag*.4),6,'pop'),
         (PAN,JQ(HIP,E1,yaw=-.7,px=-1.,lid=.15,lean=.05),1,'hold'),
         (BANG,JQ(yaw=-.2,lid=1.,ang=-.5,hl=(-50.,-168.),hr=(50.,-168.),al=-.3,ar=pi+.3,kl='flach',kr='flach',bl=-1,br=1,sq=.92,tilt=.05*(1 if t%2 else -1)),3,'pop'),
         (LOOKP+8,JQ(HIP,E1,yaw=-.7,px=-1.,lid=.45,jaw=.0),8,'soft'))
        q=dict(K(t));q['lid']=K(t+2)['lid']
        if t>=WIN: q['at']=(1385.,JY)
        return q
    if t<CARRY:
        K=Ch((LATE,JQ(E1,yaw=-.5,px=-1.,lid=.62,hl=(-34.,-150.),al=-1.4,kl='faust',bl=1,tilt=-.22,hr=(72.,-160.+22*sm(LATE,LATE+20,t)),ar=-pi/2+.7*sm(LATE,LATE+20,t)),1,'hold'),(LATE+22,JQ(E1,HIP,yaw=-.5,px=-1.,lid=-.1,sq=1.06),4,'pop'),(SIGH+6,JQ(E1,yaw=-.6,px=-1.,lid=.5,hl=(-34.,-150.),al=-1.4,kl='faust',bl=1,tilt=-.18),9,'soft'),(PAT,JQ(E1,HIP,yaw=-.6,px=-1.,lid=.15,tilt=.14),6,'soft'))
        q=dict(K(t));q['lift']=0.;return q
    X=1330.
    if t<PILE:
        a=(X,JY);K=Ch((CARRY,JQ(E1,HIP,at=a,yaw=.8,px=1.,lid=.45),1,'hold'),(TIP+6,JQ(E1,HIP,at=a,yaw=.8,px=1.,lid=-.1,jaw=.3,lean=.08),5,'pop'),(LEAN+4,JQ(E1,at=a,yaw=.8,px=1.,lid=-.1,jaw=.9,lean=.14,hl=(-60.,-150.),al=-2.,kl='offen',bl=-1),6,'pop'),(UPR,JQ(E1,HIP,at=a,yaw=.8,px=1.,lid=.5,jaw=0.),8,'soft'),(DOORS+2,JQ(E1,at=a,yaw=.8,px=1.,lid=-.1,jaw=.9,lean=.12,hl=(-60.,-150.),al=-2.,kl='offen',bl=-1),5,'pop'),
         (BAL+8,JQ(HIP,at=a,yaw=.7,px=1.,lid=-.1,jaw=1.,hr=(66.,-120.),ar=.2+.5*sm(BAL+8,BAL+30,t),kr='eins',br=1),8,'soft'),
         (JROLL,JQ(at=a,yaw=.2,py=1.,lid=.6,sleeve=(1.-clamp((t-JROLL-4)/14.),1.),hl=(-22.,-66.),al=.2,kl='faust',hr=(lerp(-38.,-8.,clamp((t-JROLL-4)/14.)),-88.),ar=pi-.2,kr='griff',tilt=-.10),7,'soft'))
        q=dict(K(t));e=K(t+2);q['px'],q['lid']=e['px'],e['lid'];return q
    if t<END+9:
        a=(1700.,GY+92.);s=1.45;z=(t-PILE)*2.3;fast=PILE<=t<FOLD-14
        if t>=TOCK: d=t-TOCK;f=lambda v0,x,r,y1:(x*min(1.,d/7.),min(y1,v0*d+1.9*d*d),r*min(1.,d/7.));return JQ(at=a,s=s,yaw=0.,lid=1.,sleeve=0.,off=dict(stem=f(0,30,1.5,16),bowl=f(-2,-44,-2.4,70),chest=f(-3,34,2.,100),arms=f(-2,0,.6,92),low=f(-4,-40,-1.2,124),upp=f(-6,56,2.2,160)))
        K=Ch((PILE,JQ(at=a,s=s,yaw=.1,py=1.,lid=.2,jaw=.3,hl=(-70.+30*cos(z),-40.+24*sin(z)),hr=(70.+30*cos(z+2.),-40.+24*sin(z+2.)),kl='griff',kr='griff',lean=.05*sin(z)),1,'hold'),
         (FOLD-14,JQ(at=a,s=s,yaw=-.2,py=.8,lid=.3,hl=(-54.,-84.),al=.6,kl='faust',hr=(82.,-90.),ar=.9,br=1,kr='zeig'),6,'pop'),(FOLD-4,JQ(HIP,E1,at=a,s=s,yaw=.0,lid=.1,sq=1.05),5,'pop'),(FOLD+4,JQ(HIP,E1,at=a,s=s,yaw=.0,kr='faust',lid=.0,jaw=.6,happy=1,sq=1.05),4,'pop'),
         (SLD,JQ(at=a,s=s,yaw=0.,py=1.,lid=.4,sleeve=1-clamp((t-SLD)/10.),hl=(-44.,-72.),al=.3,kl='faust',hr=(44.,-72.),ar=pi-.3,kr='faust'),5,'soft'),
         (BOW,JQ(at=a,s=s,yaw=.0,sleeve=0.,lid=1.,happy=0,tilt=.30,neck=-14.,lean=.10,hl=(-20.,-70.),al=.2,kl='flach',hr=(76.,-70.),ar=.4,kr='offen',br=-1),6,'soft'))
        q=dict(K(t));q['lift']=9*abs(sin(z*.5)) if fast else 0.;return q
    return None
# --- the cup, where nobody holds it
def bounce(t,F,h): # F: when it lands; h: how high after each landing
    for i in range(len(F)-1):
        if F[i]<=t<F[i+1]: u=(t-F[i])/float(F[i+1]-F[i]);return h[i]*4*u*(1-u)
    return 0.
def cup_floor(t):
    """from the shelf to the little block. x, y, angle, squash, the shelf's angle"""
    sa=Ch((TIP,0.,1,'hold'),(TIP,26.,5,'fall'),(OFF,74.,9,'fall'),(OFF+9,58.,5,'soft'),(OFF+14,66.,5,'soft'),(OFF+19,63.,5,'soft'))(t);px_,py_=SX0+26,SY
    if t<OFF: a=math.radians(sa);d=lerp(CPX-px_,216.,clamp((t-TIP)/7.)**2);p=rot((px_+d,py_-14),a,(px_,py_));return p[0],p[1],a,1.,sa
    p0=rot((px_+216.,py_-14),math.radians(26.),(px_,py_));Fz=[LAND1,LAND2,LAND3];XR=1826.
    if t<LAND1: u=(t-OFF)/float(LAND1-OFF);return p0[0]+(1772-p0[0])*u,p0[1]+(GY+8-p0[1])*(.35*u+.65*u*u),.45+u*(2*pi-.45),1.,sa
    if t<LAND3: h=bounce(t,Fz,[118.,36.]);i=LAND1 if t<LAND2 else LAND2;x=float(np.interp(t,[LAND1,LAND2,LAND3],[1772.,1802.,1812.]));return x,GY+8-h,float(np.interp(t,[LAND1,LAND2,LAND3],[0.,1.0,pi/2+.1])),1-.24*math.exp(-(t-i)/1.4),sa
    u=sm(LAND3,TIK,t);return lerp(1812.,XR,u),GY+8,pi/2+.1+u*.5 if t<TIK else lerp(pi/2+.6,0.,EASE['pop']((t-TIK-6)/9.)),1.,sa
def cupw(t):
    """world place of the cup when it isn't in somebody's hand: x,y,a,s,sq,look,lid, layer"""
    L=(0.,0.)
    if t<CUPS+56 and t>=0 and t<SHOW: g=sm(CUPS+22,CUPS+28,t);return CPX,SY-14,0.,.95,1+.015*sin(t*.2),(0.,0.),.42 if not CUPS+30<=t<CUPS+34 else .9,'back'
    if DROP<=t<FLO:
        y0=GY-520.;y1=CT+34
        if t<B1: u=(t-DROP)/float(B1-DROP);return BX+236,lerp(y0,y1,u*u),.25*u,.95,1.05,(0.,.6),.1,'front'
        h=bounce(t,[B1,B2,B3,B4,B4+7],[170.,70.,26.,8.]);i=max(f for f in(B1,B2,B3,B4) if f<=t);x=float(np.interp(t,[B1,B2,B3,B4],[936.,950.,960.,964.]));a=2*pi*clamp((t-B1)/float(B2-B1)) if t<B2 else .10*math.exp(-(t-B3)/8.)*sin(t*1.1)*(t>=B3);return x,y1-h,a,.95,1-.26*math.exp(-(t-i)/1.3),(0.,0.),.42,'front'
    if SLAM<=t<HEAD:
        if t<SLAM+2: return FX+40,GY+10-70*(SLAM+1-t),0.,.95,.72,(0,0),.42,'fig'
        if t<SLAM+9: return FX+38,GY-(t-SLAM-1)*190.,(t-SLAM)*.9,.95,1.12,(0,0),.42,'fig'
        if t<HEAD-5: return None
        return FX+4,GY-640-(HEAD-t)*150.,0.,.95,1.1,(0,0),.42,'fig'
    if PAN<=t<WIN: v=t-BANG;return 1002.,CT+36,0.,.95,1-.10*math.exp(-v/2.)*(v>=0),(0,0),.42,'front'
    if THROW<=t<CATCH:
        if t<TING: u=(t-THROW)/float(TING-THROW);return lerp(IX-60,404.,u),lerp(GY-590,404.,u)-130*4*u*(1-u)*.6,-u*13.,lerp(.95,.10,u**.7),1.,(0,0),.42,'out' if u>.45 else 'front'
        if t<BACK: return None
        u=(t-BACK)/float(CATCH-BACK);return lerp(404.,IX-214.,u),lerp(404.,GY-470.,u)-60*4*u*(1-u),u*4*pi,lerp(.10,.95,u**1.4),1.,(0,0),.42,'out' if u<.35 else 'front'
    if CLK<=t<LATE:
        for f,a,b in((HITS[0],-1,1),(HITS[1],1,-1),(HITS[2],-1,1)):
            if f-4<=t<f+5: u=(t-f+4)/9.;return 1230+a*560+(b-a)*560*u,470-120*sin(pi*u),b*u*7,1.,1.,(0,0),.42,'front'
        return None
    if LATE<=t<CARRY: bl=.16*math.exp(-max(0,t-SIGH-8)/8.)*sin((t-SIGH-8)*.8)*(t>=SIGH+8);return 960.,CT+40,bl,.95,1.,(-.6,0.),.42 if t<PAT+4 else .9 if t<PAT+12 else .3,'front'
    if REL<=t<TIP: return CPX,SY-14,0.,.95,1.,(0,0),.42,'back'
    if TIP<=t<FIND:
        x,y,a,sq,_=cup_floor(min(t,TIK+40));g=sm(WED-4,WED+1,t);d=t-WED-3;return lerp(x,1894.,g),y-4*g,a,.95,sq*(1-(.20*math.exp(-d/2.5)*cos(d*1.1) if d>=0 else 0)),(0,0),.42 if not 0<=d<9 else 0.,'floor'
    return None
# --- the grandmother
def bab(t):
    if t<DOOR+4: return None
    if t<PILE:
        x=lerp(2690.,2590.,sm(DOOR+6,DOOR+24,t));st=sin((t-DOOR)*.7)*(DOOR+6<=t<DOOR+24);G0=dict(M0,s=1.18,at=(x,GY),face=-1,yaw=.6,hl=(-34.,-150.),hr=(74.,-150.),step=st)
        cz=clamp((t-FACEG)/3.)*math.exp(-max(0,t-FACEG-30)/6.);z=(1 if t%2 else -1)*cz
        K=Ch((DOOR+4,dict(G0,m=dict(w=17.,o=0.,c=1.),lid=(.1,.1),px=.6,brow=.6),1,'hold'),(OOPS+1,dict(G0,m=dict(w=10.,o=.3,c=0.),lid=(-.2,-.2),px=.7,py=-.4,brow=1.2),4,'pop'),(FACEG+6,dict(G0,at=(x+6,GY),tilt=.05+z*.02,m=dict(w=15.,o=0.,c=-.6),lid=(.3+.1*z,.3-.1*z),px=.6,py=.0,brow=.6),4,'pop'),(CALM-6,dict(G0,m=dict(w=12.,o=0.,c=-.1),lid=(.2,.2),px=.7,py=.7,brow=.5),7,'soft'),(CALM+4,dict(G0,m=dict(w=12.,o=0.,c=-.1),lid=(1.,1.),px=.7,py=.7),3,'lin'),(CALM+8,dict(G0,m=dict(w=12.,o=0.,c=-.1),lid=(.05,.05),px=.7,py=.5),3,'lin'))
        return dict(K(t))
    if t<SIT: return None
    X=float(np.interp(t,[SIT,POUR-6,POUR+3,POUR+18,POUR+28],[2510.,2510.,2440.,2440.,2506.]));s=dict(M0,at=(X,GY+44),face=-1,yaw=.5,hl=(-34.,-150.),hr=(74.,-150.));cp=CUPE(t);k=1.18
    tp=((X-cp[0])/k-0.,(cp[1]-GY-44)/k)
    K=Ch((SIT,dict(s,m=dict(w=12.,o=0.,c=-.1),lid=(.2,.2),px=.7,py=.3,at=(lerp(2640.,X,sm(SIT-4,SIT+14,t)),GY+44),step=sin(t*.7)*(t<SIT+14)),1,'hold'),(GLK-2,dict(s,yaw=.3,nod=.8,py=1.,px=.6,m=dict(w=10.,o=0.,c=0.),lid=(.2,.2),brow=.4),7,'soft'),(GLK+10,dict(s,yaw=-.6,nod=.4,py=.6,px=-1.,m=dict(w=10.,o=0.,c=-.2),lid=(.1,.1),brow=.7),6,'snap'),(FIND,dict(s,yaw=.7,nod=.1,px=1.,py=0.,m=dict(w=10.,o=0.,c=-.2),lid=(.1,.1),brow=.7),6,'snap'),
     (GIVE+3,dict(s,yaw=.75,nod=0.,sq=1.,px=1.,py=.3,tilt=-.06,m=dict(w=16.,o=.8,c=1.),lid=(-.5,-.5),brow=1.4),5,'pop'),(POUR,dict(s,yaw=.7,nod=.4,px=1.,py=.8,m=dict(w=17.,o=0.,c=1.1),lid=(.3,.3),brow=.8,hr=(72.,-258.),bow=.0),8,'soft'),(POUR+20,dict(s,yaw=.7,nod=.1,px=1.,py=-.2,m=dict(w=17.,o=0.,c=1.1),lid=(.2,.2),brow=.8,hr=(74.,-150.)),8,'soft'),
     (PATG,dict(s,yaw=.75,nod=-.2,px=1.,py=-.3,m=dict(w=18.,o=0.,c=1.2),happy=1,brow=.9,bow=.06,hr=(74.,-150.)),7,'soft'),(BAM,dict(s,yaw=.6,nod=0.,happy=1,m=dict(w=16.,o=0.,c=1.),hr=(74.,-150.),brow=.8),4,'pop'),(CLEAR+30,dict(s,yaw=.7,nod=.1,px=1.,py=.2,lid=(.25,.25),m=dict(w=17.,o=0.,c=1.1),hr=(74.,-150.),brow=.8),8,'soft'))
    return dict(K(t),s=k)
def teaang(t): return -(.0+.62*sm(POUR+2,POUR+9,t)*(1-sm(POUR+18,POUR+24,t)))
# --- the camera
SHOTS=[(0,[(0,(1.36,745.,690.),1,'hold'),(4,(1.52,760.,660.),60,'soft'),(PUT-6,(1.30,860.,690.),26,'soft'),(P2-4,(1.40,740.,680.),16,'soft'),(CRK+8,(1.72,700.,650.),10,'soft'),(HIDE-6,(1.56,700.,680.),20,'soft')]),
 (GLA,[(GLA,(1.80,730.,650.),1,'hold'),(GLA+2,(2.0,740.,640.),44,'soft'),(PLING+8,(1.55,720.,690.),10,'soft')]),
 (TICK+20,[(TICK+20,(1.24,930.,700.),1,'hold'),(TICK+30,(1.32,960.,712.),50,'soft')]),(EYE-2,[(EYE-2,(2.35,1236.,800.),1,'hold'),(EYE+10,(2.6,1236.,796.),80,'soft')]),(DREI-10,[(DREI-10,(1.36,970.,700.),1,'hold'),(DREI,(1.50,985.,700.),90,'soft')]),
 (CAB,[(CAB,(1.18,2060.,770.),1,'hold'),(CAB+2,(1.42,2070.,740.),50,'soft')]),(HOR,[(HOR,(1.9,700.,600.),1,'hold'),(HOR+2,(2.25,700.,610.),6,'pop'),(HOR+26,(2.0,706.,606.),12,'soft')]),(CUPS,[(CUPS,(2.5,1672.,470.),1,'hold'),(CUPS+2,(3.3,1684.,462.),44,'soft')]),(IDEA,[(IDEA,(1.9,706.,606.),1,'hold'),(IDEA+4,(2.05,710.,600.),24,'soft')]),
 (SHOW,[(SHOW,(1.36,985.,730.),1,'hold'),(NOD+6,(1.24,960.,690.),16,'soft'),(B1+6,(1.44,980.,740.),24,'soft')]),
 (FLO,[(FLO,(1.02,1640.,770.),1,'hold')]),(PAN,[(PAN,(1.30,960.,700.),1,'hold'),(LOOKP,(1.62,930.,690.),12,'soft')]),(WIN,[(WIN,(1.22,790.,640.),1,'hold'),(THROW,(1.18,816.,612.),10,'soft'),(TING,(1.22,790.,630.),20,'soft'),(CATCH+8,(1.62,860.,670.),14,'soft')]),(CLK,[(CLK,(2.7,1230.,372.),1,'hold')]),
 (LATE,[(LATE,(1.60,960.,780.),1,'hold'),(LATE+4,(1.74,910.,790.),70,'soft')]),(CARRY,[(CARRY,(1.10,1560.,790.),1,'hold'),(PLACE,(1.22,1600.,720.),18,'soft'),(EXH2,(1.34,1600.,730.),14,'soft')]),(SCR,[(SCR,(4.4,1726.,560.),1,'hold')]),
 (TIP,[(TIP,(1.16,1650.,790.),1,'hold'),(OFF+2,(1.14,1720.,830.),12,'soft'),(LAND2,(1.42,1806.,850.),20,'soft'),(LEAN-3,(1.02,1880.,780.),12,'soft'),(HOLD+20,(1.08,1860.,790.),20,'soft'),(UPR+3,(1.5,1800.,900.),12,'soft'),(LET-4,(1.22,1780.,770.),16,'soft'),(DOORS+2,(1.10,1930.,770.),12,'soft')]),
 (RUNC,[(RUNC,(1.02,2020.,770.),1,'hold'),(BAL+4,(1.14,2060.,770.),14,'soft')]),(JROLL,[(JROLL,(2.3,1330.,810.),1,'hold')]),(DOOR,[(DOOR,(1.08,2300.,800.),1,'hold'),(WAVE-6,(1.14,2280.,800.),20,'soft')]),(FACEG,[(FACEG,(2.5,2588.,930.),1,'hold'),(CALM-10,(2.7,2588.,930.),30,'soft')]),
 (PILE,[(PILE,(1.14,1890.,900.),1,'hold'),(FOLD-10,(1.44,1800.,980.),18,'soft'),(TOCK+2,(1.30,1880.,940.),16,'soft')]),(SIT,[(SIT,(1.24,2120.,900.),1,'hold'),(FIND+6,(1.42,2150.,930.),16,'soft'),(POUR+4,(1.60,2170.,940.),18,'soft'),(DRINK+4,(1.36,2150.,910.),16,'soft'),(FALL-6,(1.06,2140.,810.),10,'soft'),(CLEAR+6,(1.40,2130.,930.),40,'soft')])]
_K=[(a,Ch(*k)) for a,k in SHOTS]
def cam(t): i=max(j for j,(a,_) in enumerate(_K) if a<=t);return _K[i][1](t)
def shake(t):
    s=[0.,0.]
    for f,a in((CRASH,5),(BANG,14),(SLAM,12),(HEAD,6),(CATCH,8),(HITS[0],16),(HITS[1],16),(HITS[2],18),(LAND1,4),(HOLD,8),(FACEG,9),(FACEG+7,7),(FACEG+15,6),(BAM,24)):
        if f<=t<f+10: e=a*math.exp(-(t-f)/3.);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
# --- putting it together
def layer(f,m): S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): al=a[...,3];ia=255-al;return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
def wallsh(o,a,k,cam_,x,lim,dy=30.):
    """the shadow on the wall: moved away from the lamp, hard edge"""
    dx=clamp((x-LAMP[0])/900.,-1,1)*46;al=cv2.warpAffine(a[...,3],np.float32([[1,0,dx*k],[0,1,dy*k]]),(W,H));yl=int(clamp((lim-cam_[2])*k+540,0,H));al[yl:]=0;Z=cv2.merge([cv2.multiply(al,.34)]*3);return cv2.subtract(o,cv2.multiply(o,Z,scale=1/255.*1.0))
def spot(c,x,y,w,h=13.,cl='#5A2E2A',a=.42): c.drawPath(ell(x,y,w,h),skia.Paint(AntiAlias=True,Color=col(cl,a)))
CRUMBS=[(random.Random(i).uniform(-60,150),random.Random(i+50).uniform(-14,20),random.Random(i+90).uniform(7,17),random.Random(i+130).uniform(0,6)) for i in range(11)]
def mound(c,x0,x1,h,seed,base,n):
    R=random.Random(seed);L=[]
    for i in range(n): u=R.random();x=lerp(x0,x1,u);top=h*(sin(pi*clamp(u))**.7);v=R.random()**.8;L.append((base-top*v,x,R.uniform(16,38),R.uniform(0,6.3),i))
    for y,x,r,a,i in sorted(L,key=lambda q:q[0]): 
        if i%17==3: tcup(c,x,y+10,R.uniform(.8,1.),R.uniform(-1,1))
        else: shard(c,x,y,r,a,i)
def items(c,out,q,lw,t,front):
    """what he has caught stays where he has it"""
    at=q['at'];wl,al=out[-1];wr,ar=out[1];R0=polar(wr,ar,40);L0=polar(wl,al,40)
    H0=(q['head'][0]+q['tilt']*150,q['head'][1]-188);Fo=(q['fr'][0]+8,q['fr'][1]-42)
    for kd,p0,t0,t1,who,n,s in IT:
        if t<t0: continue
        base=dict(R=(R0[0]+at[0],R0[1]+at[1]-30),L=(L0[0]+at[0],L0[1]+at[1]-30),H=(H0[0]+at[0],H0[1]+at[1]),F=(Fo[0]+at[0],Fo[1]+at[1]))[who];wob=sin(t*1.35+n)*3*(n+1)*(t>=BAL)
        if who=='R': y=base[1]-n*11
        elif who=='L': y=base[1]-(74 if n else 0)
        elif who=='H': y=base[1]-(10 if n else 0)
        else: y=base[1]
        x=base[0]+wob*.5;tl=wob*.01;p0=rot(p0,math.radians(UPA),(CX+CW/2,GY-13))
        if t<t1: u=(t-t0)/float(t1-t0);X,Y,A=lerp(p0[0],x,u),lerp(p0[1]-30,y,u)-90*4*u*(1-u)*(1-u*.5),(1-u)*(2.2 if n%2 else -2.4)
        else: d=t-t1;X,Y,A=x,y+9*math.exp(-d/1.5),tl
        if t>=WAVE and who=='R': d=t-WAVE;X=x-30+n*26+d*(3+n*3);Y=wr[1]+at[1]-90-n*46-(17+n*3)*d+1.05*d*d;A=d*(.16+.07*n)*(1 if n%2 else -1)
        c.save()
        if kd=='p': (plate(c,X,Y,s,A) if t<t1 or (t>=WAVE and who=='R') else (c.translate(X,Y),c.rotate(math.degrees(A)),c.scale(1.,.24),plate(c,0,0,s*1.15,0,3.)))
        elif kd=='c': tcup(c,X,Y+2,s,A)
        else: tpot(c,X,Y+2,s,A)
        c.restore()
def cab(t):
    """ang, open, full, sh, jit"""
    a,s=lean(t);op=Ch((0,0.,1,'hold'),(DOORS,.10,6,'soft'),(DOORS+7,1.,14,'soft'),(DOORS+22,.94,6,'soft'))(t);n=sum(1 for i in IT if t>=i[2]);full=1.-n/12.
    if t>=FACEG: full=0.
    sl=18*sm(DOORS+6,RUNC,t)*sin(t*.9)*.3;return a,op,full,s+sl,0.
def frame(t,quick=False):
    k,cx,cy=cam(t);sk=shake(t);late=1. if CLK+14<=t else 0.;s=1.15 if k<=1.2 else 1.75 if k<2.1 else 2.6
    if k>2.7: s=2.6
    B=bg(s,late);M_=np.float32([[k/s,0,960-cx*k+sk[0]],[0,k/s,540-cy*k+sk[1]]]);o=cv2.warpAffine(B,M_,(W,H),flags=cv2.INTER_AREA if k/s<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);lw=4.2+1.1/k;C=(k,cx,cy)
    cw=cupw(t);vis=lambda a,b:(a-cx)*k<990 and (b-cx)*k>-990
    dc=lambda c:cup(c,cw[0],cw[1],cw[2],cw[3],cw[4],3.8,cw[5],cw[6])
    # --- on the wall
    a_,op,full,sh,ji=cab(t);sang=cup_floor(max(TIP,t))[4] if t>=TIP and t<PILE else (63. if t>=PILE else 0.);Fa=clamp((t-FALL)/float(BAM-FALL))**2 if t>=FALL-0 else 0.
    def back_(c):
        if CLK<=t<LATE: u=(t-CLK)/24.;hh=lerp(8.17,11.9,clamp(u));clock(c,1230+(5*(1 if t%2 else -1) if any(f<=t<f+4 for f in HITS) else 0),360,hh,(hh%1)*60)
        elif vis(1170,1290): hh=8.17 if t<CLK else 11.95;clock(c,1230,360,hh,(hh%1)*60)
        if vis(SX0-60,SX1+20): shelf(c,math.radians(sang)) if not SCR<=t<TIP else shelf(c,0.)
        if cw and cw[7]=='back': dc(c)
        if vis(1800,2400) and t<FALL:
            if t<TIK: wedge(c)
            elif t<PILE: wedge(c,WX+78*EASE['out']((t-TIK)/6.),WY+6,0.)
            la=0.
            cabinet(c,math.radians(a_+la),op,full,sh=sh,jit=ji)
    if vis(2440,2840):
        d=EASE['pop'](clamp((t-DOOR)/9.)) if t>=DOOR else 0.;o=over_(o,layer(lambda c:door(c,d if t<PILE else 1.),m))
        if d>.05 and t<FACEG: o=over_(o,layer(lambda c:c.drawPath(poly([(2500,WL),(2770,WL),(2640,1330),(2250,1330)]),skia.Paint(AntiAlias=True,Color=col('#F8DB92',.5*min(1,d)))),m))
    a=layer(back_,m);o=wallsh(o,a,k,C,1700.,WL-24,26.) if vis(1500,2400) else o
    def fsh(c):
        if vis(1800,2400) and t<FALL: c.drawPath(blob([(CX-CW/2-10,GY-10),(CX+CW/2+60,GY-22),(CX+CW/2+110,GY+4),(CX+20,GY+14),(CX-CW/2-4,GY+8)]),skia.Paint(AntiAlias=True,Color=col('#5A2E2A',.42)))
    o=over_(o,layer(fsh,m)) if vis(1800,2400) else o;o=over_(o,a)
    if cw and cw[7]=='out':
        def ou(c): c.save();c.clipRect(skia.Rect.MakeLTRB(300,250,528,580));dc(c);c.restore()
        o=over_(o,layer(ou,m))
    if WIN<=t<CLK:
        def cas(c): p=poly([(300,395),(250,376),(250,608),(300,582)]);F(c,p,'#BFE3E8',.35);[line_(c,L_,15,INKB) or line_(c,L_,8,TIL) for L_ in([(300,395),(250,376),(250,608),(300,582)],)]
        o=over_(o,layer(cas,m))
        if TING-1<=t<TING+7: u=(t-TING+1)/8.;o=over_(o,layer(lambda c:star(c,404,404,46*sin(pi*u),u*1.2,'#FFF6D0'),m))
    if t<HOR and t>=CAB:
        for f,x,y in((CAB+12,1945,560),(CAB+22,2105,770),(CAB+31,2215,560),(CAB+40,1960,940)):
            if f<=t<f+9: u=(t-f)/9.;o=over_(o,layer(lambda c:star(c,x,y,44*sin(pi*u),u*.8),m))
    # --- the pile, the grandmother, Bartek
    if t>=BAM: o=over_(o,layer(lambda c:boxf(c,lw,False),m))
    elif t>=PILE: 
        o=over_(o,layer(lambda c:(spot(c,1990,GY+36,380,30),mound(c,1740,2300,120,5,GY+30,90)),m))
    bq=None;held=hand=None;at=None
    if t<GLA: bq=bA(t)
    elif t<TICK: bq=bB(t)
    elif t<CAB: bq=bC(t)
    elif HOR<=t<SHOW: bq=bE(t)
    elif SHOW<=t<FLO: bq=bF(t)
    elif FLO<=t<PAN: bq=dict(bG(t),at=(FX,GY))
    elif PAN<=t<WIN: bq=bH(t)
    elif WIN<=t<CLK: bq=dict(bI(t),at=(IX,GY))
    elif LATE<=t<CARRY: bq=bK(t)
    elif CARRY<=t<SCR: bq=bL(t)
    elif TIP<=t<RUNC: bq=bN(t)
    elif RUNC<=t<JROLL or DOOR<=t<FACEG: bq=bO(t)
    elif t>=PILE: bq=bR(t)
    if bq is not None and bq['at']==(0.,0.): bq['at']=(BX,GY)
    tipm=lambda wl,al,wr,ar,r=58.:((polar(wl,al,r)[0]+polar(wr,ar,r)[0])/2,(polar(wl,al,r)[1]+polar(wr,ar,r)[1])/2)
    if bq is not None:
        if t<PUT+34:
            P=PP(t)
            def held(G,wl,al,wr,ar):
                if t<58: x,y=add(polar(wl,al,50),(66,0));plate(G.c,x,y,66,-.02,4.)
                else: x,y=tipm(wl,al,wr,ar);plate(G.c,x if t<PUT+30 else 312.,y+(P[1]+20-y if t>PUT+20 else (20*sm(PUT-8,PUT,t))),P[2],P[4],4.,P[3])
            def hand(G,wl,al,wr,ar):
                if t<58: p=polar(wr,ar,40);G.group([(blob([(p[0]-34,p[1]-36),(p[0]+30,p[1]-30),(p[0]+44,p[1]+26),(p[0]+8,p[1]+44+4*sin(t*.6)),(p[0]-36,p[1]+34)]),'#F2D5D0')],[(tube([(p[0]-50,p[1]-10),(p[0]+60,p[1]-4)],[5,5]),'#D9737A'),(tube([(p[0]-50,p[1]+14),(p[0]+60,p[1]+20)],[5,5]),'#D9737A')])
            if t>=PUT+30: held=None
        elif UP2-2<=t<WHIS:
            def held(G,wl,al,wr,ar):
                x,y=tipm(wl,al,wr,ar);g=max(0.,(wr[0]-wl[0])-2*(66+52)-2);cr=clamp((t-CRK)/7.) if t>=CRK else 0.;c=G.c;c.save();c.clipRect(skia.Rect.MakeLTRB(-600,-900,600,-190) if t>=HIDE else skia.Rect.MakeLTRB(-900,-900,900,400))
                if t<APART: jplate(c,x,y,66,-pi/2,cr)
                else: jplate(c,x,y,66,-pi/2,1.,max(6.,abs(wr[0]-wl[0])-2*(66+52)) if t<HIDE else 26.,ga=5.)
                c.restore()
                if UP2<=t<CRK: [F(c,ell(x-30+i*22,y+58+(i%2)*10+(t-UP2)*(1.2+.4*i),9-i,9-i),'#FFFFFF',.8) for i in range(4)]
        elif GLA<=t<TICK+26:
            def held(G,wl,al,wr,ar):
                if t<PLING+3: x,y=polar(wr,ar,76);wglass(G.c,x+2,y+44,0.,1.45)
            def hand(G,wl,al,wr,ar):
                if t>=PLING+3: x,y=polar(wr,ar,80);wglass(G.c,x+2,y+44,0.,1.45,bowl=False)
        elif SHOW<=t<DROP:
            def hand(G,wl,al,wr,ar): x,y=polar(wr,ar,40);cup(G.c,x+4,y-13,0.,.95,look=(.2,0.))
        elif FLO<=t<SLAM:
            def held(G,wl,al,wr,ar): x,y=tipm(wl,al,wr,ar,44.);cup(G.c,x,y+(-6 if t<SLAM-4 else 40),0.,.95)
        elif HEAD<=t<PAN:
            def hand(G,wl,al,wr,ar): cup(G.c,bq['head'][0]+4,bq['head'][1]-176*bq['sq'],.0,.95,1-.22*math.exp(-(t-HEAD)/1.5))
        elif PAN<=t<WIN:
            fc=sm(LOOKP-3,LOOKP+6,t)
            def held(G,wl,al,wr,ar): x,y=polar(wr,ar,26);pan(G.c,x,y,ar,fc)
        elif WIN<=t<THROW:
            def held(G,wl,al,wr,ar): x,y=polar(wr,ar,58);cup(G.c,x-6,y+40,0.,.95)
        elif CATCH<=t<CLK:
            def held(G,wl,al,wr,ar):
                x,y=polar(wl,al,60);cup(G.c,x-4,y+44,.0,.95,1-.2*math.exp(-(t-CATCH)/1.6))
                sw=4*sin((t-CATCH)*.5)*math.exp(-(t-CATCH)/14.);G.group([(tube([(x-30,y-46),(x-52,y-36),(x-58+sw,y+4),(x-62+sw*1.5,y+34),(x-86+sw*2,y+46)],[11,12,12,13,12]),'#D9573F')],[(tube([(x-76+sw,y+6),(x-40+sw,y+10)],[4,4]),ST_),(tube([(x-76+sw,y-10),(x-40+sw,y-6)],[4,4]),ST_),(ell(x-90+sw*2,y+48,9,12),ST_)])
        elif CARRY<=t<REL:
            def held(G,wl,al,wr,ar):
                if bq.get('back'): x,y=polar(wr,ar,96);cup(G.c,x,y+56,0.,.95)
                else: x,y=tipm(wl,al,wr,ar,50.);cup(G.c,x,y+46,0.,.95)
        elif t>=FIND:
            def cp_(G,wl,al,wr,ar):
                p=CUPE(t);full_=sm(POUR+8,POUR+18,t);cup(G.c,p[0]-1985.,p[1]-GY-26.,0. if not DRINK+4<=t<DRINK+14 else -.35*sm(DRINK+4,DRINK+8,t)*(1-sm(DRINK+11,DRINK+14,t)),.95,1.,look=(.0,-.2),lid=.42 if t<CLEAR+40 or t>CLEAR+46 else .9,tea=1 if full_>.3 else 0)
            if GIVE+2<=t<DRINK+3: hand=cp_
            else: held=cp_
        res={}
        def dB(c):
            r=bartek(c,dict(bq,arms='no') if LATE<=t<CARRY else bq,lw,LT,t,held,hand);res['o']=r
            if RUNC<=t<FACEG: items(c,r,bq,lw,t,True)
        if FLO<=t<PAN or CARRY<=t<FACEG: x=bq['at'][0];o=over_(o,layer(lambda c:([spot(c,x+f[0]*1.02,GY+4,58*(1+min(0,f[1])/160.),11) for f in(bq['fl'],bq['fr'])],spot(c,x,GY+8,150,17,a=.28)),m))
        a=layer(dB,m);o=wallsh(o,a,k,C,bq['at'][0],WL-24 if bq['at'][0]>1480 else CT+4);o=over_(o,a)
    g=bab(t)
    if g:
        s_=g.get('s',1.0);gx,gy_=g['at'];ta=teaang(t)
        def dG(c):
            c.save();c.translate(gx,gy_);c.scale(s_,s_);q=dict(g,at=(0.,0.));spot(c,0,4,86,12)
            def tph(G,w,a): teapot(G.c,w[0]+34,w[1]+44,ta*-1,.86)
            babcia(c,q,lw/s_,LT,t,held=tph);c.restore()
            if POUR+6<=t<POUR+22:
                p=CUPE(t);wx=gx-(g['hr'][0]+34+70)*s_
                L=[(p[0]+10,p[1]-150),(p[0]+2,p[1]-134),(p[0]-2,p[1]-110),(p[0]-3,p[1]-82)];G=Pic(c,lw*.8);G.group([(tube(L,[5,6,5.5,5]),'#C8743A')])
        a=layer(dG,m);o=over_(wallsh(o,a,k,C,2300.,WL-24),a)
    if t>=PILE and t<BAM: o=over_(o,layer(lambda c:mound(c,1790,2290,70,9,GY+74,46),m))
    if PLING+3<=t<CRASH:
        d=t-PLING-3;x0,y0=GP(t);gx=BX+x0-10-d*5;gy_=GY+y0-10+44+1.6*d*d+d*2
        o=over_(o,layer(lambda c:wglass(c,gx,gy_,-.16*d,1.45,stem=False),m))
    # --- the cabinet comes down
    if t>=FALL:
        if t<BAM:
            u=Fa;sy=1-1.02*u
            def cf(c): c.save();c.translate(CX,GY);c.scale(1+.16*u,max(.02,sy));c.translate(-CX,-GY);cabinet(c,0,.94,0.);c.restore()
            o=over_(o,layer(cf,m))
        else: o=over_(o,layer(lambda c:boxf(c,lw,True),m))
    # --- the counter and what's on it
    if cw and cw[7] in('fig','floor'): o=over_(o,layer(lambda c:(spot(c,cw[0]+6,GY+10,44*clamp(1-(GY-cw[1])/500.,.2,1),8) if cw[1]>300 else 0,dc(c)),m))
    if vis(0,1500):
        def fr(c):
            counter(c)
            rj=(3*(1 if t%2 else -1) if BANG<=t<BANG+14 else 0.);rack(c,4 if t<PUT+30 else 5,800.+rj);tap(c)
            if CRASH<=t<TICK+44:
                for i,(x,y,r,an) in enumerate(CRUMBS):
                    u=clamp((t-CRASH)/7.);tr=2*(1 if t%2 else -1)*(t>=TICK+6)
                    if t<TICK+34+i: shard(c,740+x*u+tr,CT+36+y-60*4*u*(1-u)*(1+i%3*.5),r,an+u*3,0,2.6,GL)
        o=over_(o,layer(fr,m))
        if LATE<=t<CARRY:
            def cl_(c): bartek(c,dict(bq,arms='only'),lw,LT,t)
            o=over_(o,layer(cl_,m))
    J=jin(t)
    if J is not None and vis(J['at'][0]-160,J['at'][0]+160) and not (SCR<=t<TIP):
        js=J.pop('s',1.);o=over_(o,layer(lambda c:(spot(c,J['at'][0]+10,J['at'][1]+2,46*js,8*js,'#7A6440' if t<PILE else '#5A2E2A',.5),jinx(c,J,lw*.76/js,LT,t,js)),m))
        if PILE<=t: o=over_(o,layer(lambda c:sorted3(c,t),m))
    if cw and cw[7]=='front': o=over_(o,layer(lambda c:(cw[1]>700 and t<WIN and spot(c,cw[0]+6,CT+38,46,8,'#7A6440',.5),dc(c)),m))
    if WIPE<=t<WIPE+22 or PAT<=t<PAT+20: o=over_(o,layer(lambda c:bartek(c,dict(bq,arms='only'),lw,LT,t),m))
    # --- only for a moment
    if CUPS+18<=t<CUPS+28: u=(t-CUPS-18)/10.;o=over_(o,layer(lambda c:star(c,CPX+12,SY-42,26*sin(pi*u),u*.9),m))
    if SHINE<=t<SHINE+10: u=(t-SHINE)/10.;o=over_(o,layer(lambda c:star(c,BX+52,GY-506,40*sin(pi*u),u*.9),m))
    if SCR<=t<TIP: o=over_(o,layer(lambda c:screw(c,t),m))
    if FACEG<=t<PILE: o=over_(o,layer(lambda c:debris(c,t),m))
    if BAM<=t<CLEAR+12: o=over_(o,layer(lambda c:dust(c,t),m))
    if CLK<=t<LATE: 
        for f in HITS:
            if f<=t<f+12: o=over_(o,layer(lambda c:[F(c,poly([(1230+x*90+dx,250+d*d*1.3+dy),(1238+x*90+dx,246+d*d*1.3+dy),(1236+x*90+dx,258+d*d*1.3+dy)]),'#5BA09A') for x,dx,dy in((-2,0,0),(-1,20,30),(1,-10,12),(2,6,40),(0,40,-10))],m) if (d:=t-f)>=0 else None)
    if TICK<=t<TICK+5 or TOCK<=t<TOCK+4: o=cv2.multiply(o,.52 if t in(TICK,TICK+1,TOCK,TOCK+1) else .78)
    if t<14: r=1300*sm(0,14,t)**1.3+2;o=iris(o,(BX-cx)*k+960,(700-cy)*k+540,r)
    if t>=END-26: p=(2070,940);r=max(lerp(1300,92,sm(END-26,END-14,t)) if t<END-9 else 92*(1-sm(END-9,END-3,t)),0.);o=iris(o,(2060-cx)*k+960,(944-cy)*k+540,r)
    return o
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
def sorted3(c,t):
    """three heaps, very tidy"""
    n=clamp((t-PILE)/float(FOLD-16-PILE))
    for i,(x,h) in enumerate(((1545.,1.),(1610.,1.),(1830.,0.8))[:0]+((1530.,1.),(1595.,1.),(1662.,1.))): 
        m=int(7*clamp(n*3-i*.0)) if n<1 else 7
        for j in range(m): shard(c,x-70+(j%2)*4,GY+88-j*13,25-j*1.6,(.1 if j%2 else -.1),j+i,2.8)
def screw(c,t):
    a=(t-SCR)*.5*(t<PLINK);d=0. if t<PLINK else (t-PLINK)*9.;y=SY+34;x=SX1-34
    F(c,ell(x-1,y,5,5),'#2B1730')
    if t<PLINK: o_=(t-SCR)/float(PLINK-SCR)*5
    else: o_=5+d
    X,Y=x+o_*.5,y+(0 if t<PLINK else .28*(t-PLINK)**2.4+d*.2);F(c,ell(X,Y,9,9),'#C9D2DA');edge(c,ell(X,Y,9,9),1.6);line_(c,[polar((X,Y),a,6.5),polar((X,Y),a+pi,6.5)],2.2,INKB)
def debris(c,t):
    R=random.Random(3)
    for i in range(46):
        t0=FACEG+R.randrange(0,26);x0=R.uniform(2300,2420);vx=R.uniform(16,30);y0=R.uniform(780,1050);vy=R.uniform(-9,4);r=R.uniform(9,24);a=R.uniform(0,6);d=t-t0
        if 0<=d<22: shard(c,x0+vx*d*1.0,y0+vy*d+.7*d*d,r,a+d*.35,i,2.4)
    if t>=FACEG+20:
        d=t-FACEG-20;x=2350+d*7.2 if d<26 else 2350+26*7.2;w=0. if d<26 else 0;tilt=1. if d<20 else max(.25,1-(d-20)*.09)*(1);plate(c,x,1052+(1-tilt)*24,46,d*.16 if tilt>.9 else .1*sin(d*1.4),3.2,1.) if tilt>.9 else (c.save(),c.translate(x,1090),c.rotate(5*sin(d*1.3)*tilt),c.scale(1,tilt),plate(c,0,0,46,d*.1,3.2),c.restore())
def puff(c,x,y,r,cl='#E9D9C2',a=1.): F(c,ell(x,y,r,r*.86),cl,a)
def dust(c,t):
    d=t-BAM;R=random.Random(5);G=Pic(c,4.2,(0,0),'#9C7F68');P=[];Q_=[]
    for i in range(26):
        s=-1 if i%2 else 1;x=2075+s*R.uniform(60,330)+s*d*R.uniform(4,15);y=1200-R.uniform(0,130)-d*R.uniform(.5,4.);r=R.uniform(44,96)*min(1.,.4+d*.22)*(1-sm(10,28,d+R.uniform(-3,3)))
        if r>3: P.append((ell(x,y,r,r*.86),'#EBDCC8'));Q_.append((ell(x+r*.25,y+r*.35,r*.9,r*.7),'#CDB59E'))
    if P: G.group(P,Q_)
def boxf(c,lw,front):
    """it has fallen over them, but they went through its back"""
    k=skia.Paint(AntiAlias=True,Color=col(INKB),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2*lw,StrokeJoin=skia.Paint.kRound_Join)
    top=poly([(1716,1062),(2700,1062),(2790,1236),(1632,1236)]);fr=poly([(1632,1236),(2790,1236),(2786,1330),(1638,1330)])
    F_=[(1790,1128),(1822,1150),(1850,1136),(1890,1166),(1930,1146),(1976,1172),(2022,1150),(2070,1176),(2120,1152),(2166,1174),(2210,1150),(2256,1172),(2300,1152),(2350,1178),(2396,1156),(2440,1178),(2486,1152),(2540,1180),(2586,1156),(2618,1164),(2640,1126)]
    B_=[(2622,1102),(2580,1112),(2536,1094),(2490,1112),(2450,1092),(2400,1108),(2340,1090),(2280,1106),(2210,1088),(2150,1104),(2080,1090),(2010,1106),(1950,1088),(1900,1104),(1840,1092),(1816,1110)]
    hole=poly(F_+B_);fp=poly([(1500,1128)]+F_+[(2800,1126),(2800,1500),(1500,1500)])
    def planks(p): c.save();c.clipPath(p,True);[line_(c,[(1716+i*70.3,1062),(1632+i*82.7,1236)],3,WDD) for i in range(15)];c.restore()
    if not front: c.drawPath(top,k);c.drawPath(fr,k);F(c,top,'#A2633F');planks(top);F(c,hole,'#3E2430');edge(c,hole,3.6)
    else:
        tp=skia.Op(top,fp,skia.PathOp.kIntersect_PathOp);F(c,tp,'#A2633F');planks(tp);line_(c,F_,lw*1.1,INKB);F(c,fr,WD);F(c,poly([(2450,1236),(2790,1236),(2786,1330),(2460,1330)]),WDD);line_(c,[(1642,1254),(2780,1254)],3,WDD);line_(c,[(1632,1236),(2790,1236)],3.4,INKB)
        for i in range(9): x=1800+i*88+(i%3)*9;p=poly([(x,1236-(i%2)*30),(x+34,1226-(i%2)*30),(x+44,1238-(i%2)*30),(x+8,1246-(i%2)*30)]);F(c,p,WDL);edge(c,p,2.6)
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'th_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])));LT.say()
    elif sys.argv[1]=='end': print(END)
    else: sheet('/tmp/third.jpg',frame,[int(x) for x in sys.argv[1:]],760,3);LT.say()
