"""sky2.py: Skycut, "Slow Fan". Wherever it looks, paper is alive. It looks to and fro. python3 sky2.py 10 40 .. -> /tmp/sky2.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/sky']
import sky1
from sky1 import P_,act,layer,over_,mtx,put,shadow,star,puff,string,SPEC,sh_
from shop import *
T_='/home/claude/test/';LT=Lint();FL=900.;nz=lambda e:{k:v for k,v in e.items() if k!='ang'}
SPEC['shop']=(lambda P:shop,-500,-250,3300,1700,1.6,0)
# --- when
SN1=16;BOI=26;SN2=44;UPC=56;ONH=74;SADB=94
ENT=112;PUTT=142;SEEJ1=156;REACH=168;TAPC=180;HOT=198;SEEF=212;CHAIN=226;SPIN=232
CUT_R=248;GB=256;SEEO=268;SEEJ=288;HOPD=298;WLK=306;DIE1=322
CUT_L=338;LB=346;LSEE=358;LGO=368;DIE2=386
GLO=400;GLD=418
RA1=436;RA2=452;RA3=468;RA4=482;NOSE_=496;STR=508;GOL=544;GDEAD=550
DRAG=560;FO1=574;FO1E=598;TOSS=602;LIDU=616;GOR=636;LDEAD=640
ZB=648;ZLOOK=662;ZST=680;ZPUL=692;FO2=706;FO2E=728;THR=736;FLY=742;INH=758;INJ=762;GOL2=788;GD2=792
PW=800;PGO=822;GRB=838;OUT=846;PLOP=854;GOR3=862;FR=870;UNF=878;THF=896;SPL=908;STOPS=914
TRN=930;LOOKB=944;SWT=958;PICK=974;SHK=984;TIDY=1004;TIDY2=1024;LIDD=1042;BACKB=1056
GRL=1070;LAS1=1086;LAS2=1108;ALT=(1124,1138,1150,1160,1168,1175,1181,1186);BRK=1190
TOR=1198;KITE=1226;TUG1=1250;TUG2=1260;SWEETS=1278;COUGH=1304;SIL=1312;LANDT=1326;LCURL=1346
UNC=1362;SEEE=1382;INNO=1398;MIRR=1424;SEEH=1436;TOUCH=1452;JOY=1466;PROF1=1482;PROF2=1496;WHIP=1514
LASTF=1534;PUFF2=1552;BURP=1570;FLOP=1590;IRIS=1602;END=1626
sky1.BLN.update(oru=(148,206,404,1074,1402,1530),duda=(6,60,421,1078,1410,1490),barb=(64,100,950,966,1386,1440,1500))
# --- the fan
ph=Ch((0,0.,1,'hold'),(SPIN+4,1.,18,'soft'),(DIE1-10,-1.,22,'soft'),(RA1-12,1.,10,'soft'),(RA1+12,-1.,9,'soft'),(RA2+12,1.,9,'soft'),(RA3+11,-1.,8,'soft'),(RA4+10,0.,8,'soft'),(GOL-6,-1.,14,'soft'),(GOR-6,1.,12,'soft'),(GOL2-6,-1.,12,'soft'),(PLOP-4,1.,14,'soft'),(TIDY2+12,-1.,16,'soft'),(BACKB+4,0.,14,'soft'),(LAS1+6,1.,5,'big'),(LAS2+6,-1.,5,'big'),*[(f,1. if i%2==0 else -1.,3,'out') for i,f in enumerate(ALT)])
def fanp(t):
    if BRK<=t<COUGH: return sin((t-BRK)*(.6+.02*min(30,t-BRK)))
    if t>=COUGH: return .35+.1*sin((t-COUGH)*.9)*math.exp(-(t-COUGH)/6.)
    return ph(t)+(.05*sin(t*2.6) if LAS1+12<t<LAS2 or LAS2+12<t<ALT[0] else 0.)
def fon(t): return 0. if t<SPIN else clamp((t-SPIN)/12.) if t<COUGH else max(0.,1-(t-COUGH)/8.)+(.8*math.exp(-((t-PUFF2-8)/9.)**2) if t>PUFF2-14 else 0.)
def blow(t,x):
    """how much of it arrives at x"""
    p=fanp(t);a=(x-JX)/480.;return fon(t)*clamp(1.25-abs(p-clamp(a,-1,1))*1.5)
# --- people
def barb(t):
    b=dict(at=(BX,FL),face=-1);wk=dict(bl=1,br=1,kr='pinz',kl='griff')
    sn=abs(sin(t*.9));snp=lambda x=136.,y=-392.:dict(hr=(x,y+5*sn),hl=(100.,-338.),ar=-.05,al=-.1,**wk)
    lo=dict(yaw=.45,nod=.35)
    K=Ch((0,P_('barb',c=(6,2),h=(12,4),**{**b,**lo,**snp(),**dict(m=ME(10,0,.2),mp=.3),**eyes(.35,.7,.6)}),1,'hold'),
     (SN1-6,P_('barb',c=(10,0),h=(20,2),**{**b,**lo,**snp(140.,-396.),**dict(m=ME(10,0,.2),mp=.6,brow=.5),**eyes(.1,.8,.4)}),6,'soft'),
     (BOI,P_('barb',c=(-8,-4),h=(-20,-6),**{**b,**dict(yaw=.4,nod=.0,m=ME(10,.4,0),mp=1.4,brow=1.2,hr=(100.,-300.),hl=(40.,-300.)),**wk,**eyes(-.2,.7,.2,.8)}),4,'pop'),
     (BOI+10,P_('barb',c=(4,2),h=(8,4),**{**b,**lo,**snp(),**dict(m=ME(10,0,-.3),mp=-.2,brow=-.1),**eyes(.45,.7,.6)}),6,'soft'),
     (UPC,P_('barb',c=(-2,0),h=(-4,-4),**{**b,**dict(yaw=.3,nod=.0,tilt=-.05,m=ME(10,0,-.2),mp=.3,brow=.7,hr=(76.,-404.),kr='pinz',ar=-1.2,br=1,hl=(30.,-260.),kl='griff',bl=1),**eyes(.1,.7,-.1)}),8,'soft'),
     (ONH,P_('barb',c=(-4,-2),h=(-10,-4),**{**b,**dict(yaw=.15,nod=-.1,tilt=-.10,m=ME(10,0,.7),mp=1.3,brow=1.,hr=(24.,-512.),kr='pinz',ar=-1.9,br=1,hl=(30.,-260.),kl='griff',bl=1),**eyes(.15,.3,-.8)}),8,'soft'),
     (SADB,P_('barb',c=(2,8),h=(8,16),**{**b,**dict(yaw=.35,nod=.4,m=ME(10,0,-.9),mp=-1.,brow=.6,ang=-.4,hr=(70.,-250.),kr='pinz',ar=1.,br=1,hl=(40.,-250.),kl='griff',bl=1),**nz(eyes(.4,.4,.8))}),8,'soft'),
     (ENT-4,P_('barb',c=(6,2),h=(12,4),**{**b,**lo,**snp(),**dict(m=ME(10,0,-.2),mp=.1),**eyes(.35,.7,.6)}),3,'soft'),
     (TAPC-5,P_('barb',p=(-30,2),c=(-96,16),h=(-60,16),**{**b,**lo,**snp(),**dict(m=ME(10,0,-.2),mp=.1,hl=(-262.,-318.),kl='pinz',al=3.0,bl=-1),**eyes(.35,.7,.6)}),5,'big'),
     (TAPC+7,P_('barb',c=(6,2),h=(12,4),**{**b,**lo,**snp(),**dict(m=ME(10,0,-.2),mp=.1),**eyes(.35,.7,.6)}),7,'soft'),
     # something cold
     (SPL,P_('barb',c=(12,6),h=(26,14),**{**b,**dict(yaw=.4,nod=.5,sq=.88,m=ME(10,.3,-.4),mp=1.6,brow=1.,hr=(96.,-256.),hl=(60.,-240.)),**{**wk,'ar':1.0,'al':1.2},**eyes(-.2,.6,.3,.7)}),3,'snap'),
     (STOPS+4,P_('barb',**{**b,**dict(yaw=.3,nod=.0,m=ME(10,0,-.3),mp=0.,brow=(1.,.2),hr=(76.,-238.),hl=(36.,-232.)),**{**wk,'ar':1.3,'al':1.4},**eyes(.2,.0,-.9)}),7,'soft'))
    if t<TRN: q=act('barb',K,t);q['foam']=clamp((t-SPL+1)/2.) if t>=SPL-1 else 0.;return q
    b=dict(at=(BX+40,FL),face=1);dn=dict(hl=(-40.,-220.),hr=(48.,-216.),kl='griff')
    ln=dict(p=(8,4),c=(70,26),h=(134,52))
    K=Ch((0,P_('barb',**{**b,**dn,**dict(yaw=.1,m=ME(10,0,-.2),brow=.6),**eyes(.1,.8,.1)}),1,'hold'),
     (TRN+2,P_('barb',c=(10,0),h=(22,0),**{**b,**dn,**dict(yaw=.5,nod=.1,m=ME(10,.2,-.2),mp=.6,brow=(1.2,.4)),**eyes(-.05,.8,.4,.8)}),6,'pop'),
     (LOOKB,P_('barb',**{**{**b,'at':(BX+190,FL)},**dn,**ln,**dict(yaw=.55,nod=.3,m=ME(10,0,-.2),mp=.2,brow=(.3,1.2)),**eyes(.2,.8,.4,.7)}),9,'soft'),
     (SWT,P_('barb',**{**{**b,'at':(BX+190,FL)},**dn,**ln,**dict(yaw=.55,nod=.3,tilt=.08,m=ME(10,0,-.2),mp=.2,brow=(-.3,.3)),**eyes(.45,.3,.5,.8)}),8,'soft'),
     (PICK,P_('barb',**{**{**b,'at':(BX+190,FL)},**ln,**dict(yaw=.5,nod=.3,m=ME(10,0,-.1),mp=.2,brow=.4,hl=(20.,-240.),hr=(236.,-430.),kr='pinz',ar=.4,br=1),**eyes(.3,.8,.5)}),7,'soft'),
     (SHK,lambda t:P_('barb',c=(24,4),h=(44,6),**{**b,'at':(BX+150,FL),**dict(yaw=.5,nod=.0,m=ME(10,0,-.1),mp=.5,brow=.8,hl=(20.,-250.),hr=(168.+14*sin(t*1.5),-452.+5*cos(t*1.5)),kr='pinz',ar=-.8,br=1),**eyes(.15,.8,.0)}),6,'soft'),
     (TIDY,P_('barb',p=(20,0),c=(60,6),h=(96,6),**{**dict(at=(BX+400,FL),face=1),**dict(yaw=.5,nod=.1,m=ME(10,0,.2),mp=.6,brow=.6,hl=(40.,-250.),hr=(190.,-406.),kr='flach',ar=.3,br=1),**eyes(.3,.8,.2)}),1,'hold'),
     (TIDY2,P_('barb',c=(24,-14),h=(36,-20),**{**dict(at=(BX-376,FL),face=-1),**dict(yaw=.5,nod=-.3,m=ME(10,0,.2),mp=.6,brow=.6,hl=(20.,-240.),hr=(128.,-566.),kr='flach',ar=-1.2,br=1),**eyes(.2,.8,-.5)}),1,'hold'),
     (LIDD,P_('barb',c=(20,4),h=(34,6),**{**dict(at=(BX+80,FL),face=1),**dict(yaw=.5,nod=.3,m=ME(10,0,.4),mp=.9,brow=.5,hl=(40.,-250.),hr=(180.,-404.+20*0),kr='kelle',ar=.5,br=1),**eyes(.3,.8,.4)}),1,'hold'),
     (BACKB,P_('barb',c=(6,2),h=(12,4),**{**dict(at=(BX,FL),face=-1),**lo,**snp(),**dict(m=ME(10,0,-.1),mp=.2),**eyes(.35,.7,.6)}),1,'hold'))
    if t<TOR+4: q=act('barb',K,t);q['foam']=1.;return q
    if t<UNC:
        wv=math.sin(t*.8);q=P_('barb',c=(6*wv,0),h=(10*wv,0),**{**dict(at=(BX,FL),face=-1,yaw=.3,m=ME(10,.4,0),mp=.8*wv,wind=.5*wv,hr=(110.,-350.+20*wv),hl=(70.,-380.-14*wv),kr='pinz',bl=1,br=1,fl=(-30.,0.,0.),fr=(30.,-10*max(0,wv),.2)),**eyes(1.)}) if t<COUGH else P_('barb',**{**dict(at=(BX,FL),face=-1,yaw=.3,mp=.1,hr=(96.,-330.),hl=(60.,-350.),kr='pinz',bl=1,br=1),**eyes(1.)});q['wig']=0.;q['foam']=1.;return q
    K=Ch((0,P_('barb',**{**dict(at=(BX,FL),face=-1),**dict(yaw=.3,mp=.1,hr=(96.,-330.),hl=(60.,-350.),kr='pinz',bl=1,br=1),**eyes(1.)}),1,'hold'),
     (UNC,P_('barb',**{**dict(at=(BX,FL),face=1),**dict(yaw=.2,m=ME(10,.2,-.3),mp=.3,brow=1.1,hl=(-60.,-260.),hr=(84.,-330.),kr='faust',ar=-1.2,br=1),**eyes(-.1,.2,.0,.8)}),2,'hold'),
     (SEEE,P_('barb',c=(20,4),h=(40,8),**{**dict(at=(BX+30,FL),face=1),**dict(yaw=.55,nod=.3,m=ME(10,.4,-.4),mp=.8,brow=1.2,hl=(-44.,-230.),hr=(60.,-226.)),**eyes(-.15,.9,.5,.7)}),6,'pop'),
     (INNO+12,P_('barb',c=(4,0),h=(8,0),**{**dict(at=(BX+30,FL),face=1),**dict(yaw=-.2,nod=.0,m=ME(10,0,-.6),mp=-.4,brow=(-.6,.6),ang=.3,hl=(-70.,-280.),hr=(70.,-280.),kl='faust',kr='faust',bl=-1,br=1),**nz(eyes(.42,-.7,.0))}),7,'soft'),
     (MIRR,P_('barb',c=(4,0),h=(8,0),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=.3,nod=.0,m=ME(10,0,-.5),mp=-.3,brow=.1,hl=(-40.,-230.),hr=(50.,-226.)),**eyes(.35,.6,.1)}),1,'hold'),
     (SEEH,P_('barb',c=(10,0),h=(22,2),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=.35,nod=-.1,m=ME(10,.5,0),mp=1.4,brow=1.4,hl=(-40.,-230.),hr=(50.,-226.),kl='offen',kr='offen'),**eyes(-.25,.7,-.1,.55)}),4,'pop'),
     (TOUCH,lambda t:P_('barb',c=(4,0),h=(8,-2),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=.3,nod=-.2,m=ME(10,0,.4),mp=1.,brow=(1.2,1.2),ang=-.4,hl=(-58.,-492.+4*sin(t*.8)),hr=(70.,-498.-4*sin(t*.8)),kl='griff',kr='griff',al=-1.1,ar=-2.0,bl=-1,br=1),**nz(eyes(.0,.5,-.5,1.1))}),7,'soft'),
     (JOY,P_('barb',p=(0,-4),c=(0,-10),h=(0,-16),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=.1,nod=-.2,m=ME(16,.8,1.),mp=1.8,brow=1.2,cheek=1.,hl=(-96.,-400.),hr=(96.,-400.),kl='offen',kr='offen',bl=-1,br=1),**eyes(1.),**dict(happy=1.)}),5,'big'),
     (PROF1,P_('barb',c=(-14,0),h=(-30,-4),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=-.8,nod=-.2,tilt=-.08,m=ME(10,0,.6),mp=1.5,brow=(.9,.2),hl=(-56.,-250.),hr=(20.,-470.),kr='flach',ar=-2.2,br=1),**eyes(.45,.9,.0)}),6,'big'),
     (PROF2,P_('barb',c=(14,0),h=(30,-4),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=.8,nod=-.2,tilt=.08,m=ME(10,0,.6),mp=1.5,brow=(.2,.9),hl=(-30.,-470.),kl='flach',al=-1.,bl=-1,hr=(56.,-250.)),**eyes(.45,-.9,.0)}),6,'big'),
     (WHIP-5,P_('barb',c=(20,4),h=(36,6),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=.5,nod=.2,m=ME(12,.5,1.),mp=1.6,brow=1.,cheek=1.,hl=(-60.,-280.),hr=(60.,-280.),kr='faust',kl='faust',bl=-1,br=1),**eyes(.1,.7,.6)}),5,'soft'),
     (WHIP,P_('barb',p=(0,-4),c=(-20,-8),h=(-36,-12),**{**dict(at=(BX-10,FL),face=-1),**dict(yaw=.2,nod=-.2,m=ME(16,.8,1.),mp=1.8,brow=1.2,cheek=1.,hl=(-104.,-424.+10*0),hr=(104.,-424.),kr='offen',kl='offen',bl=-1,br=1),**eyes(1.),**dict(happy=1.)}),5,'big'))
    q=act('barb',K,t);q['wig']=Ch((0,.5,1,'hold'),(UNC-1,1.12,4,'out'),(UNC+4,.95,6,'pop'))(t);q['foam']=0.;return q
def duda(t):
    b=dict(at=(CHR,FL),cape=1.,arms='no');S=lambda c=(0,0),h=(0,0),**k:{**P_('duda'),**b,**dict(pel=(0.,-150.),chest=(c[0],-222.+c[1]),head=(h[0],-312.+h[1])),**k}
    ch=dict(m=ME(12,0,.5),cheek=1.)
    K=Ch((0,S(**{**dict(yaw=.1,m=ME(12,0,-.9),brow=-.4,ang=.35),**nz(eyes(.42,.5,-.2))}),1,'hold'),
     (SN1,S(h=(0,5),**{**dict(yaw=.0,m=ME(14,0,-.9),brow=.2),**eyes(1.)}),3,'snap'),(BOI-2,S(h=(0,-3),**{**dict(yaw=.0,nod=-.1,m=ME(22,.4,1.1,0,1),brow=.6),**eyes(.2,.0,-.7)}),4,'pop'),(SN2,S(**{**dict(yaw=.1,m=ME(16,0,.8,.3),brow=-.2,ang=.2),**nz(eyes(.42,.7,-.2))}),6,'soft'),
     (ENT,S(**{**dict(yaw=.1,m=ME(12,0,-.8),brow=-.3,ang=.35),**nz(eyes(.42,.3,.0))}),1,'hold'),(CUT_L-10,S(**{**dict(yaw=.0,nod=-.1,m=ME(14,.2,.8),brow=.7),**eyes(1.),**dict(happy=1.)}),8,'soft'),
     (LSEE,S(**{**dict(yaw=-.1,nod=-.4,m=ME(14,.3,.3),brow=1.1),**eyes(-.1,-.3,-.9)}),6,'pop'),(LGO+8,S(**{**dict(yaw=.4,nod=-.1,m=ME(20,.5,1.1,0,1),cheek=1.,brow=.9),**eyes(.0,.9,-.1)}),6,'pop'),
     (GLD-8,S(**{**dict(yaw=.35,m=ME(20,.3,1.,0,1),cheek=1.,brow=-.5,ang=.4),**nz(eyes(.34,.9,.0))}),1,'hold'),(GLD+8,S(h=(3,3),**{**dict(yaw=.35,m=ME(18,0,1.,.6),cheek=1.,brow=-.8,ang=.55),**nz(eyes(.5,.9,.0))}),5,'soft'),
     (RA1,S(**{**dict(yaw=.35,m=ME(18,.3,1.,0,1),brow=.4),**eyes(.05,.9,.0)}),1,'hold'),
     (PW+6,S(h=(0,3),**{**dict(yaw=.1,nod=-.3,m=ME(10,.4,-.2),brow=1.2),**eyes(-.1,.3,-1.)}),5,'pop'),(PGO,S(h=(0,6),**{**dict(yaw=.2,nod=.2,m=ME(14,0,-.7),brow=.0),**eyes(1.)}),3,'snap'),(PGO+8,S(**{**dict(yaw=.5,m=ME(20,.8,1.,0,1),brow=1.,cheek=1.),**eyes(.0,.9,-.3)}),6,'pop'),
     (TRN,S(**{**dict(yaw=.4,m=ME(12,.1,-.6),brow=1.1),**eyes(-.1,.8,.0,.8)}),6,'pop'),(TIDY2,S(**{**dict(yaw=-.1,m=ME(14,0,-.9),brow=.4),**eyes(.3,-.5,-.6)}),1,'hold'),
     (GRL+4,S(**{**dict(yaw=.35,m=ME(14,0,-.8),brow=-.7,ang=.5),**nz(eyes(.42,.9,.0))}),1,'hold'),(LAS2-6,S(h=(-4,0),**{**dict(yaw=.35,m=ME(20,.2,1.,0,1),cheek=1.,brow=-.3,ang=.4),**nz(eyes(.25,.9,.2))}),6,'pop'),
     (ALT[0],lambda t:S(c=(-6*fanp(t),0),h=(-14*fanp(t),0),**{**dict(yaw=.35,m=ME(20,.35,-.2,0,1),brow=-.5,ang=.5),**nz(eyes(.3,.9,.1))}),4,'soft'),
     (LANDT,S(c=(0,8),h=(0,18),**{**dict(yaw=.0,sq=.9,m=ME(9,0,.2),brow=.9,cheek=1.),**eyes(1.)}),1,'hold'),(LANDT+3,S(**{**dict(yaw=.1,m=ME(8,0,.3),brow=1.,cheek=1.),**eyes(-.1,.6,.0,.8)}),7,'soft'),
     (INNO,S(**{**dict(yaw=.0,nod=-.2,m=ME(9,0,.6),brow=1.1,cheek=1.),**eyes(.0,-.5,-.9)}),6,'soft'),(MIRR+6,S(**{**dict(yaw=.3,nod=-.2,m=ME(9,0,.3),brow=1.2,cheek=1.),**eyes(-.1,.8,-.6)}),6,'soft'),(JOY,S(**{**dict(yaw=.2,nod=-.2,m=ME(26,.6,1.2,0,1),brow=1.,cheek=1.),**eyes(-.05,.6,-.6)}),6,'pop'))
    q=act('duda',K,t);bl=blow(t,CHR);q['wind']=.55*bl*(1+.3*sin(t*.9))+(1.4*math.exp(-(t-BOI)/3.)*sin((t-BOI)*1.3) if BOI<=t<BOI+14 else 0.);q['fat']=1. if LANDT<=t<JOY else 0.;return q
class Gait:
    def __init__(s,w,t0,x0,t1,x1,yf,stride=60.,lift=22.):
        s.w,s.t0,s.t1,s.x0,s.x1,s.y=w,t0,t1,x0,x1,yf;hw=SP[w]['hw']*.95;d=1 if x1>x0 else -1;n=max(2,int(round(abs(x1-x0)/stride)));T=(t1-t0)/float(n);s.T,s.d,s.n=T,d,n;F_=[(t0-60,0,x0-hw,yf),(t0-60,1,x0+hw,yf)]
        for i in range(1,n+1): f=(i%2) if d>0 else 1-(i%2);x=x0+(x1-x0)*i/float(n)+(hw if f else -hw)*(1 if i>=n else .35)+(d*stride*.35 if i<n else 0);F_.append((t0+T*i,f,x,yf))
        f=1-F_[-1][1];F_.append((t1+T*.9,f,x1+(hw if f else -hw),yf));s.S=Steps(F_,air=max(3.,T*1.35),lift=lift)
    def x(s,t): u=clamp((t-s.t0)/float(s.t1-s.t0));e=min(.18,1.2/s.n);v=u*u/(2*e*(1-e)) if u<e else (u-e/2)/(1-e) if u<1-e else 1-(1-u)**2/(2*e*(1-e));return lerp(s.x0,s.x1,v)
    def __call__(s,t):
        X=s.x(t);a,b=s.S.foot(0,t),s.S.foot(1,t);LT.foot(t,s.w+' L',a[0],a[1],a[3]);LT.foot(t,s.w+' R',b[0],b[1],b[3]);f=s.d;L=((a[0]-X)*f,a[1]-s.y,a[2]*f);R=((b[0]-X)*f,b[1]-s.y,b[2]*f)
        if f<0: L,R=R,L
        return dict(at=(X,s.y),face=f,fl=L,fr=R),abs(sin((t-s.t0)*pi/s.T))*(1. if s.t0<=t<=s.t1 else 0.)
G1=Gait('oru',ENT-8,2330.,PUTT-6,1836.,FL,50.,20.)
STX=1960.
def oru(t):
    st=dict(at=(STX,FL),pel=(0.,-104.),fl=(-30.,-4.,0.),fr=(34.,-4.,0.),kn=None);S=lambda c=(0,0),h=(0,0),**k:{**P_('oru'),**st,**dict(chest=(c[0],-170.+c[1]),head=(h[0],-258.+h[1])),**k}
    rl=dict(hl=(-36.,-104.),hr=(40.,-104.))
    if t<PUTT+1:
        g,bo=G1(t);u=sm(PUTT-7,PUTT-1,t);q=P_('oru',p=(0,-4*bo),c=(-6+12*u,-4*bo+2),h=(-14+22*u,-4*bo+4),**{**dict(yaw=.35,nod=-.2+.3*u,m=ME(12,0,-.6,0) if t<PUTT-8 else ME(12,.3,-.2,0,1),brow=.6,hl=(20.+30*u,-124.-u*142),hr=(50.+34*u,-124.-u*142),kl='kelle',kr='kelle',al=.2,ar=.2,bl=1,br=1),**eyes(.2,.7,-.5)});q.update(g);return q
    if t<HOT:                                               # just one
        b=dict(at=(1450.,FL-74.+60*(1-EASE['pop'](clamp((t-SEEJ1+5)/8.)))),face=-1)
        K=Ch((0,P_('oru',**{**dict(at=(1836.,FL),face=-1),**dict(yaw=.35,m=ME(12,.4,.0),brow=.5,hl=(-40.,-88.),hr=(48.,-214.),kr='flach',ar=-2.2,br=1),**eyes(1.)}),1,'hold'),
         (SEEJ1-8,P_('oru',c=(4,-6),h=(8,-8),**{**b,**dict(yaw=.4,nod=-.4,m=ME(14,.5,.8),brow=1.3,cheek=1.,hl=(-20.,-150.),hr=(30.,-160.),kl='griff',kr='griff',al=-1.,ar=-1.6,bl=-1,br=1,fl=(-12.,-8.,.3),fr=(14.,-8.,.3)),**eyes(-.2,.6,-.7,1.35)}),1,'hold'),
         (REACH,P_('oru',c=(10,-10),h=(14,-10),**{**b,**dict(yaw=.45,nod=-.45,m=ME(18,.3,1.1,0,1),brow=1.,cheek=1.,hl=(-20.,-150.),hr=(76.,-222.),kl='griff',kr='pinz',al=-1.,ar=-1.1,bl=-1,br=1,fl=(-12.,-8.,.3),fr=(14.,-8.,.3)),**eyes(-.05,.7,-.8,1.25)}),8,'soft'),
         (TAPC,P_('oru',c=(-6,2),h=(-14,4),**{**b,**dict(yaw=.3,nod=-.1,m=ME(14,.3,-.6,0,1),brow=.9,ang=-.3,hl=(44.,-146.),hr=(60.,-160.),kl='griff',kr='offen',al=-.4,ar=-1.3,bl=1,br=-1),**nz(eyes(.1,.6,-.5))}),4,'pop'))
        q=act('oru',K,t);return q
    if t<CHAIN-7:
        K=Ch((0,S(c=(-4,10),h=(-6,16),**{**rl,**dict(yaw=-.2,nod=.2,tilt=-.12,m=ME(12,.4,-.5),brow=.5,ang=-.4,cheek=1.),**nz(eyes(.5,-.3,.4))}),1,'hold'),(HOT+5,lambda t:S(c=(-2,6),h=(-2,10),**{**rl,**dict(yaw=-.1,nod=-.1,tilt=-.06,m=ME(13,.6,-.3),brow=.6,ang=-.4,cheek=1.,hr=(46.+16*sin(t*1.2),-250.),kr='flach',ar=-1.9,br=1),**nz(eyes(.6,.0,-.4))}),6,'soft'),(SEEF,S(c=(-6,-4),h=(-12,-6),**{**rl,**dict(yaw=-.55,nod=.1,m=ME(12,.4,.6),brow=1.1),**eyes(-.1,-.9,.4)}),5,'pop'))
        return act('oru',K,t)
    if t<CUT_R:
        b=dict(at=(1420.,1010.),face=-1,s=1.14)
        K=Ch((0,P_('oru',**{**b,**dict(yaw=.4,m=ME(12,.2,.6),brow=.6,hr=(60.,-190.),kr='pinz',ar=-.6,br=1),**eyes(.05,.8,.2)}),1,'hold'),(CHAIN,P_('oru',p=(0,6),c=(6,10),h=(8,14),**{**b,**dict(yaw=.4,nod=.2,m=ME(12,0,.7),brow=.2,hr=(62.,-132.),kr='pinz',ar=.6,br=1),**eyes(.2,.8,.5)}),4,'snap'),(SPIN+4,P_('oru',c=(-6,-4),h=(-12,-8),**{**b,**dict(yaw=.2,nod=-.35,tilt=-.10,m=ME(16,.35,1.2),cheek=1.,brow=.9,hl=(-46.,-150.),hr=(46.,-150.),kl='offen',kr='offen'),**eyes(1.),**dict(happy=1.)}),6,'soft'))
        q=act('oru',K,t);q['wind']=-.9*fon(t)*(1+.2*sin(t));return q
    lf=dict(yaw=-.45)
    K=Ch((0,S(**{**rl,**dict(yaw=-.2,nod=-.2,m=ME(14,.2,1.),cheek=1.,brow=.6),**eyes(1.),**dict(happy=1.)}),1,'hold'),(SEEO,S(h=(-4,-4),**{**rl,**dict(yaw=-.6,nod=-.2,m=ME(18,.6,1.,0,1),cheek=1.,brow=1.1),**eyes(-.15,-.9,-.3)}),6,'pop'),(SEEO+8,lambda t:S(h=(-4,-4),**{**rl,**dict(yaw=-.6,nod=-.2,m=ME(20,.6,1.2,0,1),cheek=1.,brow=1.,hr=(52.+12*sin(t*1.1),-246.),kr='offen',ar=-1.4,br=1),**eyes(-.1,-.9,-.3)}),5,'soft'),
     (GLO-8,S(**{**rl,**lf,**dict(m=ME(16,.3,.2,0,1),brow=.6),**eyes(.0,-.9,.0)}),1,'hold'),(GLO+8,S(h=(-3,3),**{**rl,**lf,**dict(m=ME(14,0,.5,.6),brow=-.8,ang=.55),**nz(eyes(.46,-.9,.0))}),5,'soft'),(RA1,S(h=(-6,2),**{**lf,**dict(m=ME(16,.4,.9,0,1),brow=.4,hl=(-30.,-160.),hr=(20.,-160.),kl='faust',kr='faust',al=-1.6,ar=-1.6,bl=1,br=-1),**eyes(.0,-.9,-.1)}),1,'hold'),
     (TRN,S(**{**rl,**lf,**dict(m=ME(16,.2,-.6,0,1),brow=1.1),**eyes(-.1,-.9,.0,.8)}),5,'pop'),(TIDY,S(**{**rl,**dict(yaw=-.2,nod=-.2,m=ME(10,0,.7),brow=1.),**eyes(.0,.3,-.8)}),4,'pop'),(GRL-8,S(**{**rl,**lf,**dict(m=ME(12,0,-.8),brow=-.8,ang=.5),**nz(eyes(.44,-.9,.0))}),1,'hold'),
     (LAS1-4,lambda t:S(c=(6,-4),h=(8,-6),**{**lf,**dict(m=ME(18,.3,1.,0,1),brow=-.2,ang=.3,hr=(60.+20*sin(t*1.4),-280.+16*cos(t*1.4)),kr='faust',ar=-1.2,br=1,hl=(-30.,-140.),kl='faust'),**nz(eyes(.12,-.9,.1))}),4,'soft'),(LAS1+3,S(c=(-8,0),h=(-12,0),**{**lf,**dict(m=ME(18,.5,1.,0,1),brow=.4,hr=(-62.,-190.),kr='offen',ar=2.8,br=-1,hl=(-30.,-140.),kl='faust'),**eyes(.0,-.9,.1)}),3,'snap'),
     (LAS1+7,S(c=(10,4),h=(16,4),**{**lf,**dict(m=ME(18,.2,1.,0,1),cheek=1.,brow=-.3,ang=.4,hl=(-24.,-150.),hr=(30.,-150.),kl='faust',kr='faust',al=2.8,ar=2.8,bl=1,br=1),**nz(eyes(.24,-.9,.2))}),4,'snap'),
     (ALT[0],lambda t:S(c=(4+10*fanp(t),2),h=(4+18*fanp(t),2),**{**lf,**dict(m=ME(18,.35,-.3,0,1),brow=-.5,ang=.5,hl=(-34.+12*fanp(t),-150.),hr=(20.+12*fanp(t),-150.),kl='faust',kr='faust',al=2.9,ar=2.9,bl=1,br=1),**nz(eyes(.3,-.9,.1))}),4,'soft'),
     (LANDT+3,S(c=(0,12),h=(0,22),**{**rl,**dict(yaw=.0,sq=.9,m=ME(9,0,.2),brow=.9,cheek=1.),**eyes(1.)}),1,'hold'),(LANDT+6,S(**{**rl,**dict(yaw=-.3,m=ME(8,0,.3),brow=1.,cheek=1.),**eyes(-.1,-.6,.0,.8)}),7,'soft'),(INNO,S(**{**rl,**dict(yaw=.0,nod=-.2,m=ME(9,0,.6),brow=1.1,cheek=1.),**eyes(.0,.6,-.9)}),6,'soft'),(MIRR+6,S(**{**rl,**lf,**dict(m=ME(9,0,.3),brow=1.2,cheek=1.),**eyes(-.1,-.9,-.3)}),6,'soft'),(JOY,S(**{**lf,**dict(m=ME(24,.6,1.2,0,1),brow=1.,cheek=1.,hl=(-40.,-180.),hr=(40.,-180.),kl='offen',kr='offen',bl=-1,br=1),**eyes(-.05,-.8,-.3)}),6,'pop'))
    q=act('oru',K,t);q['wind']=.7*blow(t,TX+100)*(1+.25*sin(t*.8));q['fat']=1. if LANDT+3<=t<JOY else 0.;return q
def frame(t):
    import sky2b;return sky2b.frame(t)
if __name__=='__main__':
    import sky2 as S_;A=sys.argv[1:];frame=S_.frame
    if A[0]=='render': a,b=int(A[1]),int(A[2]);write(T_+'sf_%d.mp4'%a,frame,a,b);S_.LT.say()
    elif A[0]=='end': print(END,END/24.)
    elif A[0]=='seq': L=list(range(int(A[1]),int(A[2]),int(A[3])));sheet('/tmp/sky2.jpg',frame,L,int(A[4]) if len(A)>4 else 400,int(A[5]) if len(A)>5 else 6);S_.LT.say()
    else: sheet('/tmp/sky2.jpg',frame,[int(x) for x in A],800,3);S_.LT.say()
