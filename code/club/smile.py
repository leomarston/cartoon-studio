"""smile.py: Bad Luck Club, "Don't Smile". A peacock's feather can't bear that anybody smiles at anything but itself. And there is cake.
python3 smile.py 10 40 .. -> /tmp/smile.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/club']
from room13 import *
T_='/home/claude/test/';LT=Lint()
# --- when
DOOR=12;HOOK=30;SHB=42;DROP=50;PLOP=62;SHC=78;SQ1=86;WALK=92;ARR=138;SHD=146;PUT=160;LETGO=172
SHE=186;TICK=194;ROL1,ROL2,ROL3=206,214,222;LKL,LKR=234,244;SHF=252;SMILE=260;SEEK=274;SEEB=282;RNG1=288;FURT=298;BITE=304;STOPC=318;LOOKB=326;BLEH=334;DUST=338
SHG=352;GLB=362;SHH=374;BIN=374;WOB1=417;ARRB=425;SETD=454;SHI=463;WHOLE=469;BEAM=480;RNG2=488;CRK1=496;ESEE=501;CRK2=510;COV=518;UNC=532;COV2=544;UNC2=554;COV3=562;ALLK=572
SHJ=584;WATCH=590;WATCH2=602;SHK_=618;GRIM=622;KLATE=640;PLT=650;FRK=674;BT=12;EAT=686
SHL=722;MELT=730;EDGE=742;EYEB=752;PULL=756;SHM=772;PANU=780;PAND_=798;SHN=808;WH1=832;WH2=858;WIPE=868;WH3=886;KTRY=906;WH4=914;HOLDK=922
SHO=940;UND=952;DANCE=958;FRZ=988;DIP=990;UPP=1014;DAN2=1018;SQK=1042;SHP=1056;SQK2=1084
PAN=1096;SQK3=1146;EYEX=1156;BURST=1168;RAY=1178;CRK=1192;BRDF=1202;DROPB=1212;HUSH=1220;SAD=1240;TOE=1264;SHAKB=1284;BEADF=1290;TOK1=1296;TOK2=1303;STOPB=1318
LKB=1324;RNGN=1336;SHRUG=1344;IDEA=1352;ADO=1374;ADB=1386;ADT=1394;ADK=1408;JEAL=1420;MEE=1430;ANG_=1440;STARE=1450;W1_,W2_,W3_=1458,1470,1482;TEAR=1488;MIRR=1498;SEEI=1508;PRIM=1520;LOVE=1534;BACK_=1546;POP=1558;DAZE=1566;SEEB_=1576;COVR=1586;SINK=1600;SHUT=1612
CLR=1620;TRY1=1630;TRY2=1642;ALLS=1654;KLT=1670;DIG=1676;LASTB=1722;BLNK=1732;ASK=1742;FOUR=1762;SIGH=1776;KSG=1790;LAST=1800;IRIS=1812;DARK=1826;SQK4=1834;END=1846
XX=dict(ketut=1120.,b=1400.,esi=1684.,tove=1870.);SH=dict(b=-22.,ketut=-80.,esi=-86.,tove=26.)
REST={'b':dict(pel=(0.,-118.),chest=(0.,-350.),head=(0.,-500.),fl=(-62.,0.,0.),fr=(62.,0.,0.))}
for w in SPEC: REST[w]=rest(w)
FT=dict(b=((-62.,0.,0.),(62.,0.,0.)),ketut=((-22.,-76.,.1),(22.,-76.,-.1)),esi=((-28.,-98.,.12),(28.,-98.,-.12)),tove=((-24.,0.,0.),(24.,0.,0.)))
HS=dict(b=(104.,-238.),ketut=(66.,-234.),esi=(64.,-236.),tove=(66.,-234.))
def P_(w,p=(0,0),c=(0,0),h=(0,0),**k):
    r=dict(B0,apron=False) if w=='b' else dict(K0,**REST[w])
    if w=='b': r.update(REST['b'],hl=(-150.,-200.),hr=(150.,-200.))
    for n,d in(('pel',p),('chest',c),('head',h)): r[n]=(REST[w][n][0]+d[0],REST[w][n][1]+d[1])
    r.update(k);return r
def S_(w,c=(0,0),h=(0,0),p=(0,0),**k):
    """sitting at the table"""
    s=SH[w];a,b=HS[w];r=P_(w,(p[0],p[1]+s),(c[0],c[1]+s),(h[0],h[1]+s),at=(XX[w],GT),hl=(-a,b),hr=(a,b) if w!='b' else (196.,-214.),kl='flach',kr='flach',al=.5,ar=pi-.5,fl=FT[w][0],fr=FT[w][1]);w=='ketut' and r.update(hem=46.);r.update(k);return r
def ME_(w=15.,o=0.,c=0.,x=0.,tee=0.,wob=0.): d=ME(w,o,c,x,tee);d['wob']=float(wob);return d
def MB(w=26.,o=0.,c=0.,x=0.,tee=0.,wob=0.): return ME_(w,o,c,x,tee,wob)
def eyes(l=.12,px=0.,py=0.,pr=1.,a=0.,e=1.,r=None): return dict(lid=(l,l if r is None else r),px=float(px),py=float(py),pr=float(pr),ang=float(a),eye=float(e))
JOYE=dict(lid=(1.,1.),happy=1.,cheek=1.)
grim=lambda w,**k:{**dict(m=MB(20,0,-.6) if w=='b' else ME_(12,0,-.6),brow=-.5,cheek=.4,yaw=0.,nod=.08,**eyes(.40,0.,.1,1.,.35)),**k}
glad=lambda w,**k:{**dict(m=MB(38,.6,1.1,0,1) if w=='b' else ME_(22,.7,1.1,0,1),brow=1.,yaw=0.,nod=-.15,**JOYE),**k}
CUT=lambda t,v:(t-1,v,1,'hold')
BLK=dict(b=(470,630,712,790,1500),ketut=(8,120,642,700,840,1520),esi=(60,170,366,636,696,822,1490),tove=(22,110,632,708,850,1510),fe=())
def act(w,K,t):
    q=dict(K(t));a=K(t+2);h=K(t-1)
    for k in('lid','px','py','pr'): q[k]=a[k]
    for k in('tilt','yaw','nod'): q[k]=h[k]
    if w=='esi' and q['nod']<0 and q['hat']>=0: q['hat']=max(q['hat'],-q['nod']*24)
    q['happy']=a.get('happy',0.);y=1.7*sin(t*2*pi/46.+{'b':0,'esi':1,'tove':2,'ketut':3}[w]);q['chest']=(q['chest'][0],q['chest'][1]+y*.6);q['head']=(q['head'][0],q['head'][1]+y)
    if w=='b': q['pom']=q.get('pom',0.)+clamp((K(t-3)['head'][0]-K(t)['head'][0])/40.,-1.4,1.4)
    for f in BLK[w]:
        if f<=t<f+4 and max(q['lid'])<.9: q['lid']=(1.,1.) if t in(f+1,f+2) else (max(.6,q['lid'][0]),max(.6,q['lid'][1]))
    return q
def wr(w,q,sg):
    """where a hand is, in the room"""
    px,py=q['pel'];cx,cy=q['chest'];ax=atan2(cy-py,cx-px)+pi/2;h,a,bd=(q['hl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['ar'],q['br'])
    if w=='b': S=add((cx,cy),rot((sg*132,-34),ax));L=(BA1,BA2)
    else: S=add((cx,cy),rot((sg*SPEC[w]['sw']*.80,-22),ax));L=SPEC[w]['a']
    e,z,g=ik(S,h,*L,bd);f=q['face'];a=a if a is not None else atan2(z[1]-e[1],z[0]-e[0]);return (q['at'][0]+z[0]*f,q['at'][1]+z[1]),(a if f>0 else pi-a)
def draw(w,c,q,lw,t,held=None,hand=None): return bartek(c,q,lw,LT,t,held,hand) if w=='b' else kid(c,w,q,lw*.95,LT,t,held,hand)
class Gait:
    """walks from x0 to x1, every foot stays where it comes down"""
    def __init__(s,w,t0,x0,t1,x1,y,stride=130.,lift=44.):
        s.w,s.t0,s.t1,s.x0,s.x1,s.y=w,t0,t1,x0,x1,y;hw=62. if w=='b' else SPEC[w]['hw']*.72;d=1 if x1>x0 else -1;n=max(2,int(round(abs(x1-x0)/stride)));T=(t1-t0)/float(n);s.T,s.d,s.n=T,d,n;F=[(t0-60,0,x0-hw,y),(t0-60,1,x0+hw,y)];s.down=[]
        for i in range(1,n+1): f=(i%2) if d>0 else 1-(i%2);x=x0+(x1-x0)*i/float(n)+(hw if f else -hw)*(1 if i>=n else .35)+(d*stride*.35 if i<n else 0);F.append((t0+T*i,f,x,y));s.down.append((t0+T*i,f))
        f=1-F[-1][1];F.append((t1+T*.9,f,x1+(hw if f else -hw),y));s.down.append((t1+T*.9,f));s.S=Steps(F,air=max(3.,T*1.35),lift=lift)
    def x(s,t):
        u=clamp((t-s.t0)/float(s.t1-s.t0));e=min(.18,1.2/s.n);v=u*u/(2*e*(1-e)) if u<e else (u-e/2)/(1-e) if u<1-e else 1-(1-u)**2/(2*e*(1-e));return lerp(s.x0,s.x1,v)
    def __call__(s,t):
        X=s.x(t);a,b=s.S.foot(0,t),s.S.foot(1,t);LT.foot(t,s.w+' L',a[0],a[1],a[3]);LT.foot(t,s.w+' R',b[0],b[1],b[3]);f=s.d;mv=1. if s.t0<=t<=s.t1 else 0.;bob=abs(sin((t-s.t0)*pi/s.T))*mv
        L=((a[0]-X)*f,a[1]-s.y,a[2]*f);R=((b[0]-X)*f,b[1]-s.y,b[2]*f)
        if f<0: L,R=R,L
        return dict(at=(X,s.y),face=f,fl=L,fr=R),bob,(t-s.t0)/s.T
# ================================================================== Tove, who found it
TX0_,TX1_,TY_=2620.,2252.,1164.;TG=Gait('tove',WALK,TX0_,ARR,TX1_,TY_,122.,34.)
def tove(t):
    if t<SHF-2:
        d=dict(at=(TX0_,TY_),face=-1);up=dict(hr=(116.,-396.),ar=-1.2,kr='griff',br=1)
        K=Ch((0,P_('tove',**{**d,**up,**dict(yaw=.35,nod=-.1,m=ME_(18,.3,1.1,0,1),cheek=1.,brow=.7),**eyes(.12,.6,-.4)}),1,'hold'),
         (HOOK,P_('tove',h=(6,4),**{**d,**up,**dict(yaw=.35,nod=-.1,m=ME_(18,0,1.),cheek=1.,brow=.7),**JOYE}),8,'soft'),
         (PLOP,P_('tove',**{**d,**up,**dict(yaw=.35,nod=.1,m=ME_(12,0,.2),brow=(1.,.3)),**eyes(.12,.4,.3)}),4,'pop'),
         (SHC,P_('tove',**{**d,**up,**dict(yaw=.4,nod=-.1,m=ME_(18,0,1.),cheek=1.,brow=.6),**eyes(.2,.7,-.1)}),1,'hold'),
         (SQ1,P_('tove',c=(6,6),h=(12,10),**{**d,**up,**dict(yaw=.3,nod=.5,m=ME_(10,0,-.5),brow=(.9,.2)),**eyes(.2,.3,.9)}),5,'pop'))
        if t<WALK: q=act('tove',K,t);q['fr']=(24.,-16.*clamp((t-SQ1-3)/2.)*clamp((WALK-t)/2.),.0) if t>SQ1 else q['fr'];return q
        if t<ARR+3:
            G,b,ph=TG(t);r=P_('tove',p=(4,-7*b),c=(8,-9*b),h=(14,-10*b),yaw=.4,m=ME_(13,0,.1),brow=(.8,.3),**up,**eyes(.2,.6,.6));r.update(G);r.update(hl=(-46+26*sin(ph*pi),-250.),kl='ruhe',wind=-.35);r['yaw']=.4+.2*sin(ph*pi);return r
        d=dict(at=(TX1_,TY_),face=-1)
        K=Ch((0,P_('tove',**{**d,**up,**dict(yaw=.4,m=ME_(13,0,.1),brow=(.8,.3)),**eyes(.2,.6,.4)}),1,'hold'),
         (SHD+2,P_('tove',c=(4,-6),h=(6,-10),**{**d,**up,**dict(yaw=.45,nod=.1,m=ME_(16,0,.9),cheek=1.,brow=.6,hr=(126.,-410.)),**eyes(.2,.7,.4)}),6,'soft'),
         (PUT-6,P_('tove',c=(26,8),h=(44,12),**{**d,**dict(yaw=.5,nod=.3,m=ME_(14,0,.7),cheek=1.,brow=.4,hr=(194.,-330.),ar=-.6,kr='griff',br=1),**eyes(.3,.8,.6)}),9,'soft'),
         (LETGO,P_('tove',c=(-4,-4),h=(-8,-8),**{**d,**dict(yaw=.4,nod=-.1,m=ME_(20,.4,1.1,0,1),cheek=1.,brow=.8,hl=(-10.,-300.),hr=(56.,-300.),kl='faust',kr='faust',br=1,bl=1),**eyes(.12,.8,-.2)}),8,'pop'))
        return act('tove',K,t)
    s=lambda *a,**k:S_('tove',*a,**k)
    K=Ch((0,s(yaw=-.3,m=ME_(13,0,.5),**eyes(.15,-.8,.0)),1,'hold'),
     # the cake arrives
     CUT(SHH,s(yaw=-.5,m=ME_(13,.3,.6),brow=.8,**eyes(.05,-.9,-.5))),
     (WOB1+2,s(c=(14,0),h=(30,2),tilt=.10,yaw=-.4,m=ME_(12,.6,-.4),brow=1.2,**eyes(-.1,-.9,-.6,.7)),5,'soft'),(WOB1+12,s(c=(-14,0),h=(-30,2),tilt=-.10,yaw=-.4,m=ME_(12,.6,-.4),brow=1.2,**eyes(-.1,-.9,-.6,.7)),6,'soft'),(WOB1+24,s(yaw=-.4,m=ME_(16,0,.8),brow=.8,**eyes(.1,-.9,-.4)),6,'soft'),
     (SETD,s(h=(0,-6),yaw=-.4,m=ME_(18,.6,1.1,0,1),brow=1.,cheek=1.,**eyes(.05,-.9,.1)),5,'pop'),
     (CRK1+4,s(yaw=-.5,m=ME_(12,.3,-.4),brow=1.,**eyes(-.05,-.9,.3,.8)),6,'pop'),(ESEE+8,s(yaw=.5,nod=-.3,m=ME_(11,0,-.5),brow=(1.,.4),**eyes(.05,.8,-.9,.8)),6,'snap'),(COV,s(yaw=-.5,m=ME_(12,.2,-.4),brow=1.,**eyes(-.05,-.9,.2,.8)),6,'soft'),(ALLK,s(c=(-4,4),h=(-8,8),yaw=.4,nod=-.3,m=ME_(9,0,-.5),brow=.8,**eyes(-.05,.8,-.9,.65)),7,'soft'),
     CUT(SHK_,s(m=ME_(11,.3,-.4),brow=1.1,**eyes(-.1,.5,-.9,.6))),(GRIM+2,s(**grim('tove')),3,'snap'),
     *eatk('tove',s),
     # the game: whoever isn't looked at
     CUT(SHN,s(**grim('tove'))),(SHN+6,s(h=(4,-6),tilt=.06,**glad('tove')),6,'pop'),(WH1-4,s(**grim('tove')),2,'snap'),(WH2+4,s(h=(-6,-8),tilt=-.08,**glad('tove',yaw=-.3)),6,'pop'),(WH3-4,s(**grim('tove')),2,'snap'),(WH4+4,s(h=(4,-8),tilt=.08,**glad('tove')),6,'pop'),(SHO-8,s(**grim('tove')),2,'snap'))
    return act('tove',K,t)
# ================================================================== four who eat cake as if it were cabbage
FORKS={}
def eatk(w,s):
    """fork down, up, in, chew: all at the same time"""
    H=dict(b=((-116.,-272.),(-60.,-420.)),ketut=((0.,-272.),(-26.,-392.)),esi=((36.,-272.),(30.,-338.)),tove=((38.,-272.),(26.,-372.)))[w];rs=dict(b=(-118.,-250.),ketut=(-66.,-244.),esi=(62.,-246.),tove=(66.,-244.))[w];o=[];d=dict(b=0,ketut=0,esi=0,tove=0)[w]
    sg=-1 if w in('b','ketut') else 1;hx,kx,ax=('hl','kl','al') if sg<0 else ('hr','kr','ar');bx_=dict(bl=1) if sg<0 else dict(br=-1)
    up=.0;o.append((FRK,s(**{**grim(w),**{hx:rs,kx:'faust',ax:-pi/2},**bx_}),5,'pop'))
    for i in range(1):
        a=EAT+i*36
        o+=[(a-6,s(h=(0,3),**{**grim(w,nod=.25,**dict(py=.8)),**{hx:H[0],kx:'faust',ax:(pi/2+.5 if sg<0 else pi/2+.6)},**bx_}),4,'snap'),
            (a+4,s(**{**grim(w,m=(MB(26,.8,-.2) if w=='b' else ME_(14,.9,-.2))),**{hx:H[1],kx:'faust',ax:(-.5 if sg<0 else pi+.5)},**bx_}),6,'soft'),
            (a+11,s(h=(0,-2),**{**grim(w,m=(MB(20,0,-.5) if w=='b' else ME_(12,0,-.5)),fat=.35),**{hx:rs,kx:'faust',ax:-pi/2},**bx_}),4,'snap'),
            (a+13,lambda t:s(h=(0,2.4*sin(t*1.05)),**{**grim(w,m=(MB(20+3*sin(t*1.05),0,-.5,.25*cos(t*1.05)) if w=='b' else ME_(11+2.4*sin(t*1.05),0,-.5,.3*cos(t*1.05))),fat=.35),**{hx:rs,kx:'faust',ax:-pi/2},**bx_}),4,'soft')]
    return o
HB=dict(hl=(-36.,-318.),hr=(48.,-318.),kl='griff',kr='griff',al=-.2,ar=pi+.2,bl=1,br=-1)
def ketut(t):
    s=lambda *a,**k:S_('ketut',*a,**k)
    K=Ch((0,lambda t:s(**{**dict(yaw=.05,nod=.35,m=ME_(13,0,.7,.2),cheek=.8),**eyes(.34,.1,.8),**HB,**dict(hr=(44.+16*sin(t*.55),-346.),kr='pinz',ar=pi+.1)}),1,'hold'),
     (DOOR+5,s(h=(4,-6),**{**dict(yaw=.75,m=ME_(12,.4,0),brow=1.1),**eyes(-.05,.9,-.1,.8),**HB}),6,'pop'),
     (SQ1+4,s(h=(10,4),**{**dict(yaw=.75,nod=.3,m=ME_(12,0,-.3),brow=(1.,.3)),**eyes(.1,.9,.7,.8),**HB}),7,'soft'),
     (PUT+5,s(h=(8,-8),**{**dict(yaw=.7,nod=-.2,m=ME_(10,.7,.2),brow=1.2),**eyes(-.1,.9,-.6,.9),**HB}),6,'pop'),
     CUT(SHF,s(**{**dict(yaw=.05,nod=.3,m=ME_(15,0,.7),cheek=.8),**eyes(.25,.1,.8),**HB})),
     (SMILE,lambda t:s(h=(3*sin(t*.5),-8),**{**dict(tilt=.05*sin(t*.5),yaw=.05,nod=.15,m=ME_(23,.75,1.1,0,1),brow=1.1,cheek=1.),**eyes(.10,.1,.7,1.2),**HB}),7,'pop'),
     (FURT-4,s(h=(-6,-10),**{**dict(nod=-.35,tilt=-.05,m=ME_(20,1.,.4,0,1),brow=1.2),**JOYE,**HB}),6,'soft'),
     (BITE,s(h=(6,8),**{**dict(nod=.3,sq=.94,m=ME_(16,.2,.3),brow=.6),**JOYE,**HB,**dict(hl=(-34.,-372.),hr=(50.,-372.))}),4,'snap'),
     (BITE+5,lambda t:s(h=(0,2.5*sin(t*1.1)),**{**dict(nod=-.05,fat=.55,m=ME_(12+2*sin(t*1.1),0,.7,.3*cos(t*1.1)),brow=.8),**JOYE,**HB}),5,'soft'),
     (STOPC,s(h=(0,-4),**{**dict(fat=.55,m=ME_(11,0,-.2),brow=1.),**eyes(-.1,0.,0.,.55),**HB}),3,'pop'),
     (LOOKB,s(h=(2,6),**{**dict(nod=.3,fat=.55,m=ME_(11,0,-.7),brow=1.),**eyes(-.05,.1,.85,.5),**HB}),6,'soft'),
     (BLEH,s(h=(-8,-6),**{**dict(yaw=-.2,nod=.0,tilt=-.08,m=ME_(17,1.,-.8),brow=(.9,.3)),**eyes(.45,-.3,.3,.8,-.5),**HB,**dict(hl=(-44.,-300.),hr=(56.,-300.))}),4,'pop'),
     CUT(SHH,s(h=(0,-2),yaw=-.4,nod=-.2,m=ME_(12,0,-.4),brow=1.,**eyes(.05,-.9,-.8))),
     (BIN+22,s(h=(0,-8),yaw=.0,nod=-.5,m=ME_(13,.5,.4),brow=1.2,**eyes(-.05,.0,-1.)),9,'soft'),
     (WOB1+3,s(c=(12,0),h=(28,2),tilt=.12,yaw=.3,nod=-.4,m=ME_(12,.6,-.5),brow=1.2,**eyes(-.1,.4,-1.,.7)),5,'soft'),(WOB1+13,s(c=(-12,0),h=(-28,2),tilt=-.12,yaw=.3,nod=-.4,m=ME_(12,.6,-.5),brow=1.2,**eyes(-.1,.4,-1.,.7)),6,'soft'),(WOB1+25,s(yaw=.5,nod=-.3,m=ME_(16,0,.8),brow=.8,**eyes(.1,.8,-.7)),6,'soft'),
     (SETD+3,s(h=(6,-6),yaw=.6,m=ME_(19,.7,1.1,0,1),brow=1.,cheek=1.,**eyes(.05,.9,.2)),6,'pop'),
     (ALLK+14,s(yaw=.6,nod=-.2,m=ME_(9,0,-.5),brow=.8,**eyes(-.05,.9,-.7,.65)),7,'soft'),
     # he's always a second late
     CUT(SHK_,s(h=(4,-4),yaw=.4,m=ME_(20,.6,1.1,0,1),brow=1.,cheek=1.,**eyes(.05,.7,.3))),(KLATE,s(**grim('ketut')),3,'snap'),
     *eatk('ketut',s),
     CUT(SHN,s(**grim('ketut'))),(WH1+10,s(h=(-4,-8),tilt=-.08,**glad('ketut')),6,'pop'),(WIPE+7,s(**grim('ketut',brow=.8,**eyes(.0,.3,.0,.7))),1,'hold'),(WIPE+16,s(**grim('ketut')),4,'soft'),
     (KTRY,s(h=(-3,-6),tilt=-.05,**glad('ketut')),6,'pop'),(HOLDK+22,s(**grim('ketut')),1,'hold'))
    return act('ketut',K,t)
def esi(t):
    s=lambda *a,**k:S_('esi',*a,**k);ch=dict(hl=(-52.,-322.),hr=(52.,-322.),kl='faust',kr='faust',al=-1.1,ar=pi+1.1,bl=-1,br=1)
    st=lambda dx,dy,**k:s(p=(-20+dx*.4,dy),c=(-50+dx,dy-6),h=(-84+dx,dy-6),at=(1610.,GT),**k) if False else S_('esi',(-34+dx,dy-6),(-58+dx,dy-8),(-20+dx*.4,dy),**{**dict(at=(1596.,GT),fl=(-30.,-196.,.1),fr=(8.,-196.,-.1)),**k})
    cv=dict(hl=(-164.,-436.),kl='flach',al=pi+.1,bl=-1)
    K=Ch((0,s(h=(0,20),**{**dict(yaw=-.2,m=ME_(11,0,-.4)),**eyes(.42,-.6,.2),**ch}),1,'hold'),
     (DOOR+3,s(h=(3,6),**{**dict(yaw=.75,m=ME_(11,.3,0),brow=1.),**eyes(-.05,.9,-.1,.8),**ch}),5,'pop'),
     (SQ1+2,s(h=(8,14),**{**dict(yaw=.75,nod=.3,m=ME_(11,0,-.3),brow=(1.,.2)),**eyes(.1,.9,.6,.8),**ch}),6,'soft'),
     (PUT+3,s(h=(8,2),**{**dict(yaw=.6,nod=-.4,m=ME_(10,.8,.2),brow=1.2),**eyes(-.1,.8,-.8)}),6,'pop'),
     (FURT+5,s(h=(-4,0),**{**dict(yaw=-.65,nod=.05,m=ME_(11,.6,-.3),brow=1.2),**eyes(-.1,-.9,.2,.7)}),6,'pop'),
     CUT(SHG,s(**{**dict(yaw=-.6,nod=.05,m=ME_(11,0,-.6),brow=(1.,.3)),**eyes(.05,-.9,.2,.8)})),
     (SHG+7,s(**{**dict(yaw=-.6,nod=.05,m=ME_(11,0,-.6),brow=(1.1,.2)),**eyes(.05,-.9,.2,.8)}),3,'soft'),
     (GLB,s(h=(4,0),**{**dict(yaw=.55,nod=-.4,m=ME_(10,0,-.7),brow=(-.3,.4)),**eyes(.36,.8,-.9,.8,.3)}),6,'snap'),
     CUT(SHH,s(yaw=-.5,nod=-.2,m=ME_(12,.3,.4),brow=1.,**eyes(.0,-.9,-.7))),
     (WOB1+1,s(c=(12,0),h=(26,2),tilt=.12,yaw=-.3,nod=-.3,m=ME_(12,.7,-.5),brow=1.2,**eyes(-.1,-.8,-.9,.7)),5,'soft'),(WOB1+11,s(c=(-12,0),h=(-26,2),tilt=-.12,yaw=-.3,nod=-.3,m=ME_(12,.7,-.5),brow=1.2,**eyes(-.1,-.8,-.9,.7)),6,'soft'),(WOB1+23,s(yaw=-.4,nod=-.2,m=ME_(16,0,.8),brow=.8,**eyes(.1,-.8,-.6)),6,'soft'),
     (SETD+1,s(h=(0,-6),yaw=-.5,m=ME_(18,.6,1.1,0,1),brow=1.,cheek=1.,**eyes(.05,-.9,.1)),6,'pop'),
     (CRK1+3,s(h=(0,-6),yaw=-.6,nod=.1,m=ME_(12,.6,-.4),brow=1.3,**eyes(-.15,-.9,.2,.6)),4,'pop'),
     (ESEE+4,s(yaw=.5,nod=-.4,m=ME_(11,0,-.5),brow=(.2,.8),**eyes(.12,.7,-.9,.8)),5,'snap'),
     (CRK2,s(yaw=-.6,nod=-.1,m=ME_(12,.5,-.5),brow=1.2,**eyes(-.1,-.9,-.5,.65)),4,'snap'),
     (COV-5,s(c=(6,22),h=(10,34),yaw=-.5,nod=-.1,sq=.9,m=ME_(12,0,-.6),brow=-.2,**eyes(.2,-.9,-.5,.8,.4)),4,'soft'),
     (COV,st(0,-104,**{**dict(yaw=-.7,m=ME_(13,0,-.7),brow=-.3,ang=.4),**{k:v for k,v in eyes(.2,-.9,-.1,.8).items() if k!='ang'},**cv}),4,'big'),
     (COV+7,st(0,-104,**{**dict(yaw=-.7,nod=.4,m=ME_(10,0,-.4),brow=.8),**eyes(.05,-.7,1.,.8),**cv}),4,'snap'),
     (UNC,st(26,-100,**{**dict(yaw=-.7,nod=.2,m=ME_(10,.2,-.2),brow=(.9,.4)),**eyes(.05,-.8,.8,.8),**cv,**dict(hl=(-96.,-420.),kl='offen')}),5,'soft'),
     (COV2,st(0,-104,**{**dict(yaw=-.7,nod=.3,m=ME_(13,0,-.7),brow=1.),**eyes(-.1,-.8,.8,.7),**cv}),3,'big'),
     (UNC2,st(26,-100,**{**dict(yaw=-.7,nod=.2,m=ME_(10,.2,-.2),brow=(.9,.4)),**eyes(.05,-.8,.8,.8),**cv,**dict(hl=(-96.,-420.),kl='offen')}),4,'soft'),
     (COV3,st(-4,-104,**{**dict(yaw=-.7,nod=.3,m=ME_(13,0,-.7),brow=1.),**eyes(-.1,-.8,.8,.7),**cv}),3,'big'),
     (ALLK+3,st(-4,-104,**{**dict(yaw=.6,nod=-.3,m=ME_(9,0,-.5),brow=.9),**eyes(-.05,.8,-.8,.65),**cv}),7,'soft'),
     CUT(SHK_,s(m=ME_(11,.3,-.4),brow=1.1,**eyes(-.1,.6,-.9,.6))),(GRIM+4,s(**grim('esi')),3,'snap'),
     *eatk('esi',s),
     # what a saucepan is for
     CUT(SHM,lambda t:s(h=(0,2*sin(t*1.05)),**grim('esi',fat=.3,m=ME_(11+2*sin(t),0,-.5)))),
     (SHM+5,s(h=(0,-4),**{**dict(fat=.3,brow=1.2,nod=-.1,m=ME_(12,0,.1,0,0,.7)),**eyes(-.1,.0,-.2,1.6)}),5,'pop'),
     (PANU,s(h=(0,6),**{**dict(brow=1.2,nod=.1,hat=-74.,m=ME_(12,0,1.)),**eyes(-.1,.0,-.2,1.6),**dict(hl=(-66.,-404.),hr=(66.,-404.),kl='griff',kr='griff',al=-.9,ar=pi+.9,bl=1,br=-1)}),4,'snap'),
     (PAND_,s(**{**grim('esi'),**dict(hat=0.,hl=(-66.,-440.),hr=(66.,-440.),kl='griff',kr='griff',al=-.9,ar=pi+.9,bl=1,br=-1)}),4,'snap'),
     CUT(SHN,s(**grim('esi'))),(SHN+4,s(h=(-4,-6),tilt=-.06,**glad('esi')),6,'pop'),(WH1-5,s(**grim('esi')),2,'snap'),(WH2+6,s(h=(6,-8),tilt=.08,**glad('esi',yaw=.3)),6,'pop'),(WH3-5,s(**grim('esi')),2,'snap'),(WH4+6,s(h=(-4,-8),tilt=-.08,**glad('esi')),6,'pop'),(SHO-9,s(**grim('esi')),2,'snap'))
    q=act('esi',K,t)
    if PANU+4<=t<PAND_: q['head']=(q['head'][0]+3.5*sin(t*1.9),q['head'][1]);q['tilt']=.06*sin(t*1.0)
    return q
BG_=Gait('b',BIN,560.,ARRB,1400.,GT,128.,58.)
def bart(t):
    if t<BIN: return None
    if t<SETD-9:
        G,b,ph=BG_(t);wb=Ch((0,0.,1,'hold'),(WOB1,1.,4,'big'),(WOB1+10,-1.,6,'big'),(WOB1+20,.4,6,'soft'),(WOB1+27,0.,6,'soft'))(t);mv=1 if t<ARRB else 0;pn=abs(wb)>.25
        r=P_('b',p=(4,-9*b),c=(10+16*wb,-12*b),h=(16+30*wb,-13*b),yaw=.5,nod=-.2 if not pn else -.4,sweat=.4 if pn else 0,m=MB(24,.8,-.6,0,1) if pn else MB(16,0,.4),brow=1.1 if pn else .4,**(eyes(-.2,.2,-.9,.6) if pn else eyes(.22,.8,-.1)));r.update(G)
        r.update(hl=(-104.+30*wb,-592.+12*wb),hr=(104.+30*wb,-592.-12*wb),kl='flach',kr='flach',al=-1.2,ar=-1.9,bl=-1,br=1);r['_ck']=(30*wb,wb*.12);return r
    s=lambda *a,**k:S_('b',*a,**k);cr=dict(hl=(-92.,-580.),hr=(120.,-580.),kl='flach',kr='flach',al=-1.2,ar=-1.9,bl=-1,br=1);pd=dict(hl=(-150.,-232.),hr=(210.,-232.),kl='flach',kr='flach',al=.2,ar=pi-.2)
    K=Ch((0,P_('b',at=(XX['b'],GT),yaw=.0,nod=-.2,m=MB(16,0,.4),brow=.4,**eyes(.2,.1,-.9),**cr),1,'hold'),
     (SETD-9,P_('b',at=(XX['b'],GT),p=(0,-6),c=(0,-12),h=(0,-16),yaw=.0,nod=-.3,m=MB(14,0,-.2),brow=.5,**eyes(.2,.1,-1.),**{**cr,**dict(hl=(-92.,-606.),hr=(120.,-606.))}),4,'soft'),
     (SETD-1,s(c=(0,14),h=(0,20),**{**dict(nod=.3,m=MB(18,0,-.5),brow=-.4,puff=.6),**eyes(.3,.1,.8),**pd}),5,'fall'),
     (SETD+6,s(h=(0,-8),**{**dict(nod=.2,m=MB(12,.3,-.2),brow=1.1),**eyes(-.05,.1,.9,.8),**pd}),6,'pop'),
     (WHOLE,s(c=(-14,0),h=(-34,4),**{**dict(yaw=-.3,nod=.35,tilt=-.05,m=MB(12,0,-.2),brow=(1.2,.4)),**eyes(.05,.3,.9,.8),**pd}),6,'soft'),
     (WHOLE+7,s(c=(14,0),h=(40,4),**{**dict(yaw=.3,nod=.35,tilt=.05,m=MB(12,0,.2),brow=(.4,1.2)),**eyes(.05,-.2,.9,.8),**pd}),6,'soft'),
     (BEAM,s(p=(0,-4),c=(0,-10),h=(0,-18),**{**dict(nod=-.05,m=MB(40,.7,1.2,0,1),brow=1.2,puff=1.,ear=.6),**dict(lid=(.0,.0),px=.0,py=.6,pr=1.2,eye=1.,ang=0.,cheek=1.),**dict(hl=(-26.,-404.),hr=(34.,-404.),kl='faust',kr='faust',al=-.9,ar=pi+.9,bl=1,br=-1)}),6,'big'),
     (CRK2-5,s(p=(0,-4),c=(0,-12),h=(0,-22),**{**dict(nod=-.25,m=MB(44,.9,1.3,0,1),brow=1.3,puff=1.,ear=.8),**JOYE,**dict(hl=(-26.,-420.),hr=(34.,-420.),kl='faust',kr='faust',al=-.9,ar=pi+.9,bl=1,br=-1)}),6,'pop'),
     (COV+1,s(c=(-10,0),h=(-26,4),**{**dict(yaw=.05,nod=.0,tilt=-.05,m=MB(20,0,-.2),brow=1.2),**eyes(-.15,.6,.1,.6),**pd}),3,'snap'),
     (COV+8,s(c=(-8,0),h=(-20,4),**{**dict(yaw=.05,nod=.2,tilt=-.03,m=MB(20,0,-.2),brow=1.),**eyes(.0,.2,.9,.7),**pd}),5,'soft'),
     (UNC+2,s(c=(-4,0),h=(-10,0),**{**dict(yaw=.05,nod=.15,m=MB(38,.6,1.2,0,1),brow=1.),**dict(lid=(.05,.05),px=.2,py=.7,pr=1.1,eye=1.,ang=0.,cheek=1.),**pd}),4,'pop'),
     (COV2+1,s(c=(-10,0),h=(-24,4),**{**dict(yaw=.05,nod=.1,tilt=-.05,m=MB(20,0,-.2),brow=1.2),**eyes(-.15,.3,.8,.6),**pd}),3,'snap'),
     (UNC2+2,s(c=(-4,0),h=(-10,0),**{**dict(yaw=.05,nod=.15,m=MB(36,.5,1.2,0,1),brow=1.),**dict(lid=(.05,.05),px=.2,py=.7,pr=1.1,eye=1.,ang=0.,cheek=1.),**pd}),3,'pop'),
     (COV3+1,s(c=(-10,0),h=(-26,4),**{**dict(yaw=.05,nod=.1,tilt=-.05,m=MB(20,0,-.2),brow=1.2),**eyes(-.15,.3,.8,.6),**pd}),3,'snap'),
     (ALLK+6,s(c=(-10,2),h=(-24,8),**{**dict(yaw=.35,nod=-.1,tilt=-.05,m=MB(18,0,-.2),brow=1.2),**eyes(-.15,.8,-.7,.55),**pd}),7,'soft'),
     CUT(SHK_,s(m=MB(16,.3,-.4),brow=1.1,**eyes(-.1,.6,-.9,.6))),(GRIM,s(**grim('b')),3,'snap'),
     *eatk('b',s),
     # it's the best cake in the world
     CUT(SHL,lambda t:s(h=(0,2.6*sin(t*1.05)),**grim('b',fat=.4,m=MB(19+3*sin(t*1.05),0,-.5,.25*cos(t*1.05))))),
     (MELT,s(h=(0,-3),**{**dict(fat=.4,nod=-.05,m=MB(16,0,-.1),brow=1.2),**eyes(-.12,.0,-.1,1.7)}),6,'soft'),
     (MELT+10,s(h=(0,-6),**{**dict(fat=.4,nod=-.1,m=MB(26,0,.7,0,0,.8),brow=1.3,cheek=1.),**eyes(-.12,.0,-.2,2.0)}),8,'soft'),
     (EDGE+2,s(h=(0,-8),**{**dict(fat=.45,nod=-.15,m=MB(36,0,1.4,0,0,.5),brow=1.4,cheek=1.),**eyes(-.12,.0,-.2,2.1)}),7,'soft'),
     (EYEB,s(h=(0,-6),**{**dict(fat=.45,m=MB(34,0,1.4,0,0,.3),brow=1.3,cheek=1.),**eyes(-.12,.8,-.7,.8)}),3,'snap'),
     (PULL,s(h=(0,2),**{**dict(fat=.45,m=MB(34,0,1.4,0,0,.3),brow=1.2,cheek=1.),**eyes(.1,.5,-.5,.7),**dict(hr=(62.,-588.),kr='flach',ar=pi+.12,br=1)}),4,'snap'),
     (PULL+4,s(h=(0,4),**{**grim('b',fat=.4,m=MB(30,0,-1.3)),**dict(hr=(64.,-520.),kr='flach',ar=pi+.05,br=1)}),4,'soft'),
     (PULL+8,s(h=(0,6),**grim('b',fat=.4,m=MB(28,0,-1.3))),5,'soft'),
     (PULL+13,s(**grim('b',fat=.3,m=MB(20,0,-.8))),5,'soft'),
     CUT(SHN,s(**grim('b'))),(WH1+5,s(h=(4,-8),tilt=.05,**glad('b')),6,'pop'),(WH2-5,s(**grim('b')),2,'snap'),
     (WIPE,s(**{**grim('b',**eyes(.2,-.9,.0,.8)),**dict(hl=(-250.,-540.),kl='offen',al=pi+.3,bl=1)}),4,'snap'),(WIPE+7,s(**{**grim('b',**eyes(.2,-.9,.2,.8)),**dict(hl=(-250.,-400.),kl='flach',al=pi+.3,bl=1)}),6,'soft'),(WIPE+15,s(**grim('b')),4,'snap'),
     (WH3+4,s(h=(-4,-8),tilt=-.05,**glad('b')),6,'pop'),(WH4-5,s(**grim('b')),2,'snap'),(HOLDK,s(**{**grim('b',**eyes(.3,.0,.1,.9)),**dict(hl=(-256.,-434.),kl='offen',al=pi+.1,bl=1)}),4,'snap'),(SHO-1,s(**grim('b')),1,'hold'))
    q=act('b',K,t)
    if SETD-9<=t<SETD+3: x,y,_,_=ckpos(t);q.update(hl=(x-1400-150,y-GT+4),hr=(x-1400+150,y-GT+4),kl='flach',kr='flach',al=.1,ar=pi-.1,bl=-1 if y<900 else 1,br=1 if y<900 else -1)
    return q
# ================================================================== the feather
def FE(head=(JX,560.),look=(0.,0.),ang=0.,**k):
    r=dict(FE0,head=head,ang=ang);r.update(hl=(-84.,196.),hr=(92.,200.)) if ang>-.75 else r.update(hl=(-34.,212.),hr=(52.,206.),arm=(76.,72.));r.update(k);r['look']=look;return r
HIPS=dict(hl=(-34.,206.),hr=(34.,206.),kl='faust',kr='faust',al=.3,ar=pi-.3)
def feat(t):
    if t<LETGO: return None
    if t<SHF: 
        K=Ch((0,FE(sleep=1.,hl=None,hr=None),1,'hold'),(TICK,FE(lid=.86,low=.12,pr=.6,cuff=0.,hl=None,hr=None),1,'hold'),(TICK+6,FE((JX,556.),(-.3,.1),lid=.62,low=.05,pr=.7,cuff=0.),5,'soft'),
         (ROL1,FE((JX,552.),(0,.4),lid=.44,cuff=.35,hl=(-62.,-6.),hr=(62.,-6.),kl='pinz',kr='pinz',al=-.7,ar=pi+.7,bl=-1,br=1,arm=(140.,130.)),4,'snap'),(ROL2,FE((JX,548.),(0,.2),lid=.24,cuff=.7,hl=(-60.,-34.),hr=(60.,-34.),kl='pinz',kr='pinz',al=-.7,ar=pi+.7,bl=-1,br=1,arm=(140.,130.)),4,'snap'),(ROL3,FE((JX,540.),(0,-.1),lid=.0,cuff=1.,hl=(-56.,-62.),hr=(56.,-62.),kl='pinz',kr='pinz',al=-.7,ar=pi+.7,bl=-1,br=1,arm=(140.,130.),wide=1.08),4,'snap'),
         (LKL-3,FE((JX,552.),(0.,.0),**HIPS),6,'pop'),(LKL,FE((JX-20,552.),(-.9,.1),ang=-.10,**HIPS),4,'snap'),(LKR,FE((JX+20,552.),(.9,.0),ang=.10,**HIPS),4,'snap'))
        return K(t)
    L_=-1.18   # it leans in from the right, over their heads
    K=Ch((0,FE((1560.,520.),(-.8,.5),L_*.9,lid=.2),1,'hold'),
     (SMILE+4,FE((1452.,560.),(-.9,.5),L_,lid=.0,pr=.9,),9,'soft'),
     (SEEK,FE((1368.,610.),(-1.,.25),L_,lid=.1,pr=.8),7,'soft'),
     (SEEB,FE((1348.,640.),(-.8,.85),L_,lid=.22,pr=.55,wide=1.06,brow=.4),6,'snap'),
     (RNG1,FE((1340.,636.),(-.8,.85),L_,lid=.0,low=.0,pr=.48,eye=1.08,wide=1.14),3,'big'),
     (FURT+4,FE((1356.,622.),(-.8,.7),L_,lid=.3,low=.18,pr=.8,wide=1.),6,'soft'),
     (DUST-4,FE((1390.,560.),(-.8,.6),L_*.9,lid=.42,low=.2,pr=.9),8,'soft'),
     CUT(SHG,FE((1990.,596.),(-.8,.6),-.2,lid=.4,low=.15,**HIPS)),
     CUT(SHH,FE((1950.,560.),(-.9,-.1),-.15,lid=.3,**HIPS)),
     (BIN+18,FE((1970.,540.),(-1.,-.2),-.18,lid=.12,pr=.85,**HIPS),9,'soft'),
     (WOB1+4,FE((1976.,530.),(-.95,-.25),-.05,lid=.0,pr=.7,wide=1.05,**HIPS),5,'pop'),(WOB1+26,FE((1960.,540.),(-.9,.0),-.2,lid=.2,**HIPS),8,'soft'),
     (SETD+8,FE((1930.,550.),(-.9,.35),-.3,lid=.3,brow=.3,**HIPS),8,'soft'),
     CUT(SHI,FE((1950.,520.),(-.9,.5),-.4,lid=.34,low=.05,**HIPS)),
     (BEAM+4,FE((1900.,540.),(-1.,.1),-.7,lid=.08,pr=.8),7,'soft'),
     (RNG2,FE((1872.,560.),(-.95,.75),-.8,lid=.0,pr=.48,eye=1.08,wide=1.14),4,'big'),
     (COV+3,FE((1900.,540.),(-1.,.1),-.7,lid=.1,pr=.7,brow=.2),6,'pop'),(UNC+3,FE((1872.,560.),(-.95,.75),-.8,lid=.0,pr=.48,eye=1.08,wide=1.14),4,'big'),(COV2+3,FE((1900.,540.),(-1.,.1),-.7,lid=.1,pr=.7),4,'pop'),(UNC2+3,FE((1872.,560.),(-.95,.75),-.8,lid=.0,pr=.48,eye=1.08,wide=1.14),3,'big'),(COV3+4,FE((1880.,530.),(-1.,.3),-.6,lid=.34,pr=.9),6,'soft'),
     (ALLK+2,FE((1880.,510.),(-1.,.5),-.5,lid=.45,low=.1,pr=.9,**HIPS),7,'soft'),
     # I'm watching you
     CUT(SHJ,FE((JX-40,540.),(-.6,.3),-.08,lid=.42,low=.12,**HIPS)),
     (WATCH,FE((JX-50,536.),(-.2,.3),-.06,lid=.30,low=.10,hl=(-104.,66.),kl=((0.,0.,1.),.22,(1.2,.5)),al=-.62,bl=-1,hr=(34.,206.),kr='faust',ar=pi-.3),6,'snap'),
     (WATCH2,FE((JX-86,548.),(-1.,.35),-.24,lid=.26,low=.08,pr=.8,hl=(-190.,96.),kl=((0.,0.,1.),.22,(1.2,.5)),al=pi-.1,bl=1,hr=(34.,206.),kr='faust',ar=pi-.3),5,'big'),
     CUT(SHK_,FE((1960.,480.),(-1.,.6),-.5,lid=.36,**HIPS)),
     (GRIM+10,lambda t:FE((lerp(1960,1200,sm(GRIM+8,PLT,t)),450.+26*sin(t*.12)),(-.4,.9),lerp(-.5,L_,sm(GRIM+8,PLT,t)),lid=.30,pr=.8),8,'soft'),
     (EAT-8,lambda t:FE((1480.+330*sin((t-EAT)*.13),440.+14*sin(t*.3)),(.8*cos((t-EAT)*.13),.9),-.85,lid=.24,pr=.75),12,'soft'),
     CUT(SHL,FE((1980.,420.),(.4,.8),-.9,lid=.2)),(EYEB-1,FE((1652.,560.),(-1.,.5),L_,lid=.1,pr=.6),8,'soft'),(PULL+9,FE((1640.,560.),(-1.,.5),L_,lid=.36,low=.1,pr=.6),6,'soft'),
     CUT(SHM,FE((2100.,420.),(.6,.6),-.6,lid=.2)),(PANU+7,FE((1828.,700.),(-1.,.4),-.7,lid=.1,pr=.6),8,'soft'),(PANU+13,FE((1812.,720.),(-1.,.4),-.75,lid=.34,low=.14,pr=.6,brow=.4),5,'soft'),
     CUT(SHN,FE((1330.,470.),(-.8,.9),L_,lid=.2,pr=.8)),
     (WH1,FE((1690.,470.),(.6,.9),-1.05,lid=.0,pr=.5,wide=1.1),5,'big'),(WH1+10,FE((1706.,476.),(.4,.9),-1.02,lid=.25,pr=.8),8,'soft'),
     (WH2,FE((1310.,470.),(-.6,.9),L_,lid=.0,pr=.5,wide=1.1),5,'big'),(WIPE+3,FE((1330.,500.),(-1.,.9),L_,lid=.12,pr=.6),5,'soft'),(WIPE+18,FE((1320.,470.),(-.7,.9),L_,lid=.3,pr=.8),6,'soft'),
     (WH3,FE((1694.,470.),(.6,.9),-1.05,lid=.0,pr=.5,wide=1.1),5,'big'),(WH3+10,FE((1706.,476.),(.4,.9),-1.02,lid=.25,pr=.8),8,'soft'),
     (WH4,FE((1310.,474.),(-.7,.9),L_,lid=.0,pr=.45,wide=1.12),4,'big'),(HOLDK+5,FE((1290.,500.),(-1.,.9),L_,lid=.3,pr=.6,low=.1),6,'soft'),
     CUT(SHO,lambda t:FE((1500.+200*sin((t-SHO)*.14),470.),(.7*cos((t-SHO)*.14),.9),-.9,lid=.28)))
    return K(t)
ckcrack=Ch((0,0.,1,'hold'),(CRK1,.26,3,'snap'),(CRK2-3,.46,4,'snap'),(UNC+7,.60,3,'snap'),(UNC2+6,.72,3,'snap'))
CKP=(1430.,1006.)
def ckpos(t):
    """x, y, tilt, squash"""
    if t<SETD-9:
        q=bart(t)
        d,a=q['_ck'];X=q['at'][0]+d;Y=q['at'][1]+q['chest'][1]+350-592-12;return X,Y,a,1.
    x,y=Ch((0,(1414.,GT-590),1,'hold'),(SETD-9,(1414.,GT-616),4,'soft'),(SETD-1,CKP,5,'fall'))(t);return x,y,0.,Ch((0,1.,1,'hold'),(SETD,.84,2,'snap'),(SETD+3,1.05,3,'soft'),(SETD+7,1.,4,'soft'))(t)
PLX=dict(ketut=(1076.,1002.),b=(1240.,1002.),esi=(1668.,1002.),tove=(1856.,1002.))
def shake(t):
    s=[0.,0.]
    for f,a in((SETD,9),(CRK1,4),(CRK2,4),(TICK,3),*SHK2):
        if f<=t<f+10: e=a*math.exp(-(t-f)/3.);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
SHK2=((BURST,12),(CRK,16),(BRDF,9),(DROPB,14),(TOK1,3),(POP,12))
cam=Ch((0,(1.0,1840.,800.),1,'hold'),(4,(1.06,1870.,790.),36,'soft'),CUT(SHB,(2.05,2640.,560.)),(DROP,(2.05,2610.,1040.),13,'soft'),CUT(SHC,(1.08,1800.,800.)),(WALK,(1.12,1720.,790.),46,'soft'),CUT(SHD,(1.5,1920.,740.)),(SHD+2,(1.62,1950.,720.),36,'soft'),
 CUT(SHE,(2.3,JX,590.)),(SHE+2,(2.5,JX,570.),60,'soft'),CUT(SHF,(1.72,1250.,740.)),(SHF+4,(1.95,1200.,770.),60,'soft'),(BITE+8,(2.15,1160.,780.),16,'soft'),CUT(SHG,(1.95,1700.,760.)),
 CUT(SHH,(1.10,1360.,790.)),(BIN+4,(1.14,1480.,780.),64,'soft'),CUT(SHI,(1.42,1520.,760.)),(BEAM,(1.62,1500.,770.),30,'soft'),CUT(SHJ,(2.05,JX-90,600.)),(WATCH2-2,(2.2,JX-110,600.),8,'soft'),
 CUT(SHK_,(1.18,1510.,800.)),(PLT,(1.26,1490.,800.),40,'soft'),CUT(SHL,(2.3,1420.,700.)),(MELT,(2.55,1420.,696.),26,'soft'),(EYEB-2,(2.2,1470.,690.),7,'soft'),CUT(SHM,(2.2,1714.,800.)),CUT(SHN,(1.30,1460.,740.)),(WH1,(1.34,1470.,740.),100,'soft'),
 CUT(SHO,(1.25,1480.,760.)),(UND-6,(1.75,1500.,1130.),12,'soft'))
def figs_front(c,t,P,lw):
    """what is on the table, and arms"""
    cr=ckcrack(t)
    if t<SHH-4 or t>=SHH: 
        if SHH<=t: bread(c,1000.,986.,1.45*0+.05,1.,1.,.82,t)
    if t>=PLT-4 and t<SHO:
        for i,w in enumerate(('ketut','b','esi','tove')):
            f=PLT+i*4;x,y=PLX[w];u=EASE['out'](clamp((t-f+5)/5.))
            if t>=f-5: X=lerp(CKP[0],x,u);b=clamp((t-EAT+4)/2.)*.25+(.25 if t>=SHL else 0)+(.15 if t>=SHN else 0);pl(c,X,y,56);slice_(c,X,y-2,b,.92)
def frame1(t,quick=False):
    k,cx,cy=cam(t);sk=shake(t);m=mtx(k,cx,cy,sk);lw=4.2+1.1/k;add_=lambda f:over_(o,layer(f,m))
    o=put('room',k,cx,cy,sk)
    P=dict(ketut=ketut(t),esi=esi(t),tove=tove(t),b=bart(t));P={w:q for w,q in P.items() if q is not None};U=feat(t);inroom=t<SHF-2
    ou=Ch((0,0.,1,'hold'),(DOOR,1.,7,'pop'),(ARR,0.,16,'soft'))(t)
    HX,HY=(P['tove']['at'][0]-P['tove']['head'][0]-4,P['tove']['at'][1]+P['tove']['head'][1]-196) if inroom else (0,0)
    sw=0.
    if t>=HOOK-4 and t<SHB: sw=.10*sm(HOOK-4,HOOK+6,t)
    elif t>=SHB: sw=.16*sin((t-SHB)*.36)*math.exp(-(t-SHB)/50.)
    walk=BIN<=t<SETD-9
    def back(c):
        if cx+960/k>2380: door_(c,ou,lw);charm(c,2636.,378.,sw,t<DROP,lw*.86)
        if cy-540/k<260: lamp(c,.0)
        if inroom and t>=DOOR-1:
            q=P['tove']
            if t<DOOR+2: c.save();c.clipRect(skia.Rect.MakeLTRB(DRX,0,DRX+DRW,2000))
            [spot(c,q['at'][0]-f[0],q['at'][1]+3,34,8) for f in(q['fl'],q['fr'])]
            fh=None
            if t<PUT+2:
                (x,y),a=wr('tove',q,1);fw=.10*sin(t*.35) if t<ARR else 0.;feather(c,dict(root=(x+2,y-10),head=(x-12+40*fw,y-300.),ang=-.08+fw*.4,sleep=1.,s=.82,hl=None,hr=None),lw,None,t)
            draw('tove',c,q,lw,t)
            if t<DOOR+2: c.restore()
        # who carries a cake behind their backs
        F(c,ell(1540,1222,640,50),'#3A1B36',.20);tlegs(c,True);stools(c)
        if 'b' in P and walk:
            q=P['b'];[spot(c,q['at'][0]+f[0],GT+4,52,10) for f in(q['fl'],q['fr'])]
            x,y,a,s_=ckpos(t);bartek(c,q,lw,LT,t)
            cake(c,x,y,.8,a,0,lw=lw/.8);[G_(c,lw).group([(ell(x_,y+2,17,9,a_),SKN)],lw=lw*.7) for x_,a_ in((x-104,.2),(x+104,-.2))]
        for w in('b','ketut','tove','esi'):
            if w not in P or (w=='b' and walk) or (w=='tove' and inroom): continue
            draw(w,c,dict(P[w],arms='no'),lw,t)
    o=add_(back)
    o=add_(lambda c:(table(c,lw),tlegs(c,False)))
    def front(c):
        figs_front(c,t,P,lw)
        early=BEAM-3<=t<COV
        if early: draw('b',c,dict(P['b'],arms='only'),lw,t)
        if t>=SETD-9 and 'b' in P: x,y,a,s_=ckpos(t);cake(c,x,y,.8,a,ckcrack(t),wedge=1. if t>=PLT else 0.,lw=lw/.8,sq=s_)
        jar_=lambda:jar(c,JX,JY,lw)
        if t>=PUT+2 and U is None:   # going in
            (x,y),a=wr('tove',P['tove'],1);u=sm(PUT+2,PUT+9,t);feather(c,dict(root=(lerp(x,JX,u),lerp(y-10,JY-128,u)),head=(lerp(x-12,JX,u),lerp(y-300,560.,u)),ang=lerp(-.08,0.,u),sleep=1.,s=lerp(.82,1.,u),hl=None,hr=None),lw,None,t);jar_()
            t<PUT+9 and kid(c,'tove',dict(P['tove'],arms='only',hl=(0.,-200.)),lw*.95,None,t) if False else None
        for w in('b','ketut','tove','esi'):
            if w not in P or (w=='b' and (walk or early)) or (w=='tove' and inroom): continue
            q=P[w];sg=-1 if w in('b','ketut') else 1
            if FRK-3<=t<SHL or (t>=SHL and t<SHO and not(w=='b' and (PULL-3<=t<PULL+15 or WIPE-3<=t<WIPE+18 or t>=HOLDK-3)) and not(w=='esi' and PANU-3<=t<PAND_+6)):
                if (q['kl'] if sg<0 else q['kr'])=='faust': (x,y),a=wr(w,q,sg);p=polar((x,y),a,18);fork(c,p[0],p[1],a+(.0),.95,1. if EAT-3<=t<EAT+8 else 0.)
            draw(w,c,dict(q,arms='only'),lw,t)
            if w=='ketut' and t<SHG:
                (xl,yl),_=wr(w,q,-1);(xr,yr),_=wr(w,q,1);kn=t<DOOR+3
                bx_,by_=((xl+46),yl-4) if kn else ((xl+xr)/2,(yl+yr)/2-4)
                if kn:
                    c.save();c.translate(xr,yr-4);c.rotate(math.degrees(pi+.5));G=G_(c,3.4);G.group([(tube([(0,0),(34,0)],[5,5]),'#8C5236')]);G.group([(blob([(34,-7,0),(82,-7),(90,4),(34,6,0)]),'#C9D3DE')],[(ell(76,2,14,7),JAM)]);c.restore()
                fu=Ch((0,0.,1,'hold'),(FURT,.7,5,'pop'),(FURT+8,1.,12,'soft'))(t);bread(c,bx_,by_,.04*sin(t*.3),fu,clamp((t-BITE)/2.),.92,t,lw)
                G=G_(c,lw*.7)
                kn or [G.group([(tube([(x_-sg_*6,y_-12),(x_+sg_*9,y_-8)],[7,6.4]),SPEC['ketut']['sk'])]) for x_,y_,sg_ in((xl+4,yl,1),(xr-4,yr,-1))]
        if BLEH<=t<SHG: x=XX['ketut']+P['ketut']['head'][0]-6;y=GT+P['ketut']['head'][1]+58;G=G_(c,3.4);v=clamp((t-BLEH)/3.);G.group([(tube([(x,y-14),(x+1,y+8*v),(x-1,y+20*v)],[9,10,9]),'#E4707A')]);[G.group([(ell(x+u_,y+w_*v,8,7),'#8FB56A')],lw=2.6) for u_,w_ in((-5,12),(6,8),(0,22))]
        if U is not None:
            q=dict(U);lk=q.pop('look',(0,0));e_=-q['ang']*(1-q['er']);q['px'],q['py']=(z_*.82 for z_ in rot(lk,e_));lk_=q
            feather(c,q,lw,LT,t);jar_()
        elif t<PUT+2: jar_()
        ey=lambda:(U['head'][0],U['head'][1])
        if RNG1<=t<RNG1+12: rings(c,add(ey(),(-50,30)),(1140.,884.),(t-RNG1)/12.,5,9,44)
        for f in(RNG2,RNG2+14,UNC+4,UNC2+4):
            if f<=t<f+10 and (f!=RNG2+14 or t<COV): rings(c,add(ey(),(-60,40)),(1470.,860.),(t-f)/10.,5,9,50)
        if SHB<=t<SHC:   # the bead on its way
            if DROP<=t<PLOP: u=(t-DROP)/float(PLOP-DROP);bead(c,lerp(2628.,2596.,u),lerp(528.,1106.,u*u),20.,lw=lw*.8,roll=t*.5)
            if PLOP-1<=t<PLOP+6: u=(t-PLOP+1)/7.;[ln(c,[polar((2596,1100),a_,20+30*u),polar((2596,1100),a_,34+44*u)],5*(1-u)+1,'#FFF6DC') for a_ in(-2.4,-1.9,-1.2,-.7)]
        for f_ in SQS:
            if f_<=t<f_+7: sq_(c,*SQP(f_),(t-f_)/7.)
        if MELT+4<=t<EYEB and t<SHM: [star(c,1400+x_,640+y_,24*sin(pi*clamp(((t-MELT-4+i*4)%14)/14.)),.2,'#FFF6D0') for i,(x_,y_) in enumerate(((-190,-60),(200,-90),(-160,90),(230,60)))]
        if PANU+3<=t<PAND_: [star(c,1684+x_,800+y_,22*sin(pi*clamp(((t-PANU+i*3)%12)/12.)),.2,'#FFF6D0') for i,(x_,y_) in enumerate(((-120,-40),(124,-60),(-96,60),(110,50)))]
    o=add_(front)
    if TICK<=t<TICK+3: o=cv2.multiply(o,(.55,.8,.92)[t-TICK])
    if t<10: r=1300*sm(0,10,t)**1.3+2;o=iris(o,960,540,r)
    return o
SQS=[SQ1]+[int(round(f)) for f,ft in TG.down if ft==0][:2]
def SQP(f): a=TG.S.foot(0,f+1);return a[0],TY_-24
def sq_(c,x,y,u):
    for i,a in enumerate((-2.7,-2.2,-.95,-.45)): line_(c,[polar((x,y),a,44+26*u),polar((x,y),a,66+40*u)],7*(1-u)+1.5,'#FFF6DC')
def spot(c,x,y,w,h=12.,cl='#3A2440',a=.36): F(c,ell(x,y,w,h),cl,a)
def layer(f,m):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): al=a[...,3];ia=255-al;return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
def mtx(k,cx,cy,sk=(0,0)): m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);return m
_BM={}
def bm(name,s,x0,y0,w,h,f):
    if (name,s) not in _BM:
        S=skia.Surface(int(w*s),int(h*s));c=S.getCanvas();c.clear(0);c.scale(s,s);c.translate(-x0,-y0);f(c);_BM[(name,s)]=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
    return _BM[(name,s)]
ROOMS=dict(room=room,bare=lambda c:room(c,False))
def put(name,k,cx,cy,sk=(0,0)):
    s=1.25 if k<1.45 else 2.2;x0,y0,w,h=(200,-100,2900,1700) if s<2 else (600,-60,2500,1560);B=bm(name,s,x0,y0,w,h,ROOMS[name]);M=np.float32([[k/s,0,960-(cx-x0)*k+sk[0]],[0,k/s,540-(cy-y0)*k+sk[1]]]);return cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_AREA if k/s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
def frame(t,quick=False):
    if t<SHO+0: return frame1(t,quick)
    import smileb;return smileb.frame2(t,quick)
if __name__=='__main__':
    import smile as _s;frame=_s.frame;LT=_s.LT
    if sys.argv[1]=='render': write(T_+f'sm_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])));LT.say()
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/smile.jpg',frame,range(a,b_,n_),480,5);LT.say()
    else: sheet('/tmp/smile.jpg',frame,[int(x) for x in sys.argv[1:]],860,3);LT.say()
