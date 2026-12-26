"""tilt1.py: TILT 1, "One Inch". Every tall building in this country is a giant that holds its breath as long as somebody looks. One old knight knows.
First seat on the ground loses. python3 tilt1.py 10 40 .. -> /tmp/tilt1.jpg; lint; render a b"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/tilt2']
from dusk import *
T_='/home/claude/test/';LT=Lint();GR=24.;MY=14.;RY=70.
def Q(b,*m,**k):
    r=dict(b)
    for a in m: a and r.update(a)
    r.update(k);return r
# --- when
SCR,BIRDS=70,112;KNOCK=170;BOW1=178;K1,K2,K3=216,228,240;GO=276;EY1,EY2=290,296;TURN=302;FACE=316;UP=350;STAND=396;BOWM,BOWP=408,424
BACK=448;CHG=492;FING=516;FLICK=566;SLIDE=590;CH2=604;UNDER=626;POKE=656;LAND=674;GRAB=684;LIFT=706
BRE=740;TRI=754;WHI=766;ROAD=782;PANIC=812;FRZ=826;ARR=870;CAPH=900;DRINK=914;SEE=938;TIPH=958;WATCH=980;LEAVE=992;GONE=1032
OPENS=1036;TICK_=1054;LAUGH=1064;SPIN=1082;DROP=1078;FALLS=1108;BELL=1136;INCH=1142;PEEK=1156;BACKP=1176;J1,J2=1216,1234;HELP=1250;J3=1286;PULL=1292;TONK=1316;HEADT=1336;RIDE2=1370
FLAT=1408;MUS=1422;DANCE=1430;FEEL=1454;DAISY=1470;GIVE=1494;PIN=1506;BOW3=1524;SLEEP=1540;CLOTH=1572;COVER=1590;NIB=1628;DAWN=1660
P2R=1674;CAPO=1714;TAKE=1731;DR2=1742;CAPB=1768;OFF2=1780;HALT=1826;SLOW=1838;PEEP=1864;END=1902
# --- the light of the evening
def lightu(t): return float(np.interp(t,[0,924,1404,1524,1584,DAWN-1],[0.,.12,.55,1.05,1.9,2.])) if t<DAWN else 3.
def suny(t): return float(np.interp(t,[0,1524,1584],[-130.,40.,260.]))
# --- the mill
HUBH=(0.,MY-336.)
def hp(i,lift=0.): a=(-pi/4,pi/4,3*pi/4,-3*pi/4)[i];return (378*cos(a),MY-336.-lift+378*sin(a))
M0=dict(sit=0.,lift=0.,tilt=0.,fl=(-86.,0.,0.),fr=(86.,0.,0.),eye=(0.,0.),px=0.,py=0.,pr=1.,lid=0.,ang=0.,roof=0.,sq=1.,spin=0.,door=0.,P0=hp(0),P1=hp(1),P2=hp(2),P3=hp(3),H0='flach',H1='flach',H2='flach',H3='flach',A0=0.,A1=0.,A2=0.,A3=0.,B0=1.,B1=1.,B2=1.,B3=1.,Z2=99.)
ST=170.;SM=dict(M0,lift=ST,fl=(-112.,0.,0.),fr=(112.,0.,0.),eye=(1.,1.),P0=(262.,-640.),P1=(236.,-300.),P2=(-236.,-300.),P3=(-262.,-640.),H0='ruhe',H1='ruhe',H2='ruhe',H3='ruhe',B0=1.,B1=-1.,B2=1.,B3=-1.)
FZ=dict(SM,lift=182.,tilt=.03,fl=(-150.,-92.,.30),fr=(40.,0.,0.),eye=(0.,0.),P0=(292.,-270.),H0='finger',A0=-.12,B0=-1.,P1=(338.,-700.),H1='faust',A1=.4,B1=1.,P2=(-150.,-330.),H2='flach',B2=1.,A2=.6,P3=(-210.,-770.),H3='griff',B3=1.,A3=.9)
def mk(t):
    sc=t-SCR;w=10*sin(sc*.9)
    if t<KNOCK: return Ch((0,M0,1,'hold'),(SCR,Q(M0,P0=(120.+w,-690.+w*.6),H0='griff',B0=1.,A0=-1.2),14,'pop'),(BIRDS+6,M0,9,'soft'))
    if t<BACK:
        z=2.*(1 if t%2 else -1)*(UP-4<=t<UP+10)
        return Ch((KNOCK,M0,1,'hold'),(EY1,Q(M0,eye=(1.,0.),px=-.5,py=.8),4,'pop'),(EY2,Q(M0,eye=(1.,1.),px=-.5,py=.8,lid=.12),4,'pop'),(FACE+6,Q(M0,eye=(1.,1.),px=-.6,py=.9,lid=.2,ang=-.2),6,'soft'),
         (UP-8,Q(M0,eye=(1.,1.),lid=.6,px=0.,py=.3,sq=.965,lift=0.,P0=(250.,-540.),P3=(-250.,-540.),P1=(300.,-70.),P2=(-300.,-70.)),7,'soft'),
         (UP,Q(SM,lift=ST+26,tilt=.0+z*.002,eye=(1.,1.),lid=.95,sq=1.03,P0=(170.,-900.),P3=(-170.,-900.),P1=(330.,-420.),P2=(-330.,-420.),H0='faust',H3='faust',H1='offen',H2='offen',roof=.5),22,'pop'),
         (UP+26,Q(SM,eye=(1.,1.),lid=.35,px=-.5,py=.8,roof=0.),12,'soft'),
         (STAND,Q(SM,lid=.05,px=-.55,py=.95,ang=-.2,tilt=-.05),8,'pop'),
         (BOWM,Q(SM,lift=ST-34,tilt=-.26,lid=.7,px=-.5,py=.9,P2=(-120.,-250.),B2=1.,H2='flach',A2=-.6,P1=(330.,-330.),H1='flach',P0=(180.,-690.),roof=-.4),14,'soft'),
         (BOWP+8,Q(SM,lid=.1,px=-.6,py=.9),12,'soft'))
    if t<BRE:
        W=per(FING)['at'] if FING<=t<FLICK+8 else None;fg=(-297.,-300.+2*sin(t*1.9));ny=(196.+8*sin(t*.3),-560.);j=t-POKE
        return Ch((BACK,Q(SM,lid=.1,px=-.7,py=.8),1,'hold'),(CHG+4,Q(SM,lid=.25,px=-.8,py=.8,tilt=-.03),8,'soft'),
         (FING-6,Q(SM,lid=.3,px=-.7,py=.9,tilt=-.07,P2=fg,H2='finger',Z2=pi,B2=1.),6,'pop'),
         (FING+12,Q(SM,lid=.42,px=.7,py=-.1,tilt=-.05,P2=fg,H2='finger',Z2=pi,B2=1.,P0=ny,H0='offen',A0=-1.2,B0=1.),9,'soft'),
         (FING+34,Q(SM,lid=.05,px=.8,py=-.3,tilt=-.05,P2=fg,H2='finger',Z2=pi,B2=1.,P0=(210.,-590.),H0='flach',A0=-1.5,B0=1.),8,'soft'),
         (FLICK-9,Q(SM,lid=.3,px=-.7,py=.9,tilt=-.05,P2=(-256.,-306.),H2='griff',Z2=pi,B2=1.),6,'soft'),
         (FLICK,Q(SM,lid=.2,px=-1.,py=.6,tilt=-.08,P2=(-300.,-288.),H2='offen',Z2=pi-.1,B2=1.),3,'pop'),
         (SLIDE,Q(SM,lid=.1,px=-1.,py=.5),9,'soft'),
         (CH2+8,Q(SM,lid=.0,px=-.7,py=1.,tilt=.05,lift=ST+10,fl=(-190.,-120.,.5),fr=(70.,0.,0.),P2=(-300.,-420.),H2='offen',P3=(-230.,-720.),H3='offen'),9,'pop'),
         (UNDER+8,Q(SM,lid=.0,px=.4,py=1.,tilt=.0,fl=(-140.,0.,0.),fr=(100.,0.,0.),P2=(-250.,-330.)),8,'soft'),
         (UNDER+16,Q(SM,lid=.2,px=-.6,py=1.,tilt=-.10,fl=(-140.,0.,0.),fr=(100.,0.,0.),P0=(150.,-650.),H0='griff',A0=-1.,P2=(-270.,-260.),H2='offen'),8,'soft'),
         (POKE,Q(SM,lid=-.1,pr=.55,px=0.,py=-.6,lift=ST+120,sq=1.05,fl=(-150.,-130.,.4),fr=(130.,-130.,-.4),P0=(260.,-900.),P3=(-260.,-900.),P1=(350.,-560.),P2=(-350.,-560.),H0='offen',H1='offen',H2='offen',H3='offen',roof=1.2),6,'out'),
         (POKE+9,Q(SM,lid=-.1,pr=.6,lift=ST-60,sq=.96,fl=(-150.,0.,0.),fr=(130.,0.,0.),P0=(300.,-560.),P3=(-300.,-560.),P1=(320.,-300.),P2=(-320.,-300.),H0='offen',H1='offen',H2='offen',H3='offen',roof=-.6),8,'fall'),
         (LAND+3,Q(SM,lid=.45,ang=.5,px=.8,py=.8,tilt=.04,lift=ST-6),8,'pop'),
         (GRAB-6,Q(SM,lid=.4,ang=.5,px=.9,py=.9,tilt=.10,lift=ST-40,P1=(352.,-66.),H1='offen',A1=.5,B1=-1.),7,'soft'),
         (GRAB+3,Q(SM,lid=.4,ang=.5,px=.9,py=.9,tilt=.10,lift=ST-40,P1=(352.,-60.),H1='faust',A1=.5,B1=-1.),2,'lin'),
         (LIFT-16,Q(SM,lid=.2,ang=.2,px=.9,py=-.1,tilt=.02,P1=(362.,-690.),H1='faust',A1=.4,B1=1.),14,'pop'))
    if t<GONE:
        return Ch((BRE,Q(SM,lid=.2,ang=.2,px=.9,py=-.1,P1=(362.,-690.),H1='faust',A1=.4,B1=1.),1,'hold'),
         (PANIC,Q(SM,lid=-.1,pr=.55,px=1.,py=.2,P1=(362.,-690.),H1='faust',A1=.4,B1=1.,P0=(280.,-760.),H0='offen',P2=(-300.,-420.),H2='offen',P3=(-280.,-760.),H3='offen',roof=.6),4,'pop'),
         (PANIC+7,Q(FZ,eye=(1.,1.),lid=-.1,pr=.55,px=-.6,py=.6,tilt=-.05),5,'snap'),(FRZ,FZ,3,'pop'))
    if t<BRE*9 and t<BACKP-4:
        ti=t-TICK_;sh=6*sin(t*2.1);z=math.exp(-max(0,t-BELL)/3.)
        SPN=(t-SPIN)*.30+.012*(t-SPIN)**2
        circ=lambda i,r=330.:(r*cos(-pi/4+i*pi/2+SPN),-440.+min(150.,max(0.,(t-FALLS)*5.))+r*sin(-pi/4+i*pi/2+SPN))
        BA=dict(SM,eye=(1.,1.),fl=(-150.,-92.,.30),fr=(40.,0.,0.));cap_=dict(P0=(292.,-270.),H0='finger',A0=-.25,B0=-1.);hd=dict(P1=(338.,-690.),H1='faust',A1=.4,B1=1.)
        FR=dict(SM,lift=46.,tilt=.045,fl=(-250.,-34.,-.5),fr=(250.,-34.,.5),P0=(236.,-640.),H0='finger',A0=-.45,B0=-1.,P1=(330.,-210.),H1='offen',B1=-1.,P2=(-330.,-250.),H2='offen',B2=1.,P3=(-250.,-600.),H3='offen',B3=1.)
        return Ch((GONE,Q(FZ),1,'hold'),(OPENS,Q(FZ,eye=(1.,0.),px=-1.,py=.3,lid=.3),4,'pop'),(OPENS+7,Q(FZ,eye=(1.,1.),px=-1.,py=.3,lid=.3),4,'pop'),(OPENS+13,Q(FZ,eye=(1.,1.),px=.2,py=.2,lid=.6,lift=170.,roof=-.3),6,'soft'),
         (TICK_+4,Q(BA,cap_,hd,lid=-.1,pr=.6,px=.9,py=.3,tilt=-.06,lift=190.,P2=(-240.,-420.),H2='offen',P3=(-260.,-690.),H3='offen'),5,'pop'),
         (LAUGH,Q(BA,cap_,hd,eye=(.55+.45*sin(t*1.7),.55-.45*sin(t*1.7)),lid=.5,px=0.,py=0.,tilt=-.04+.05*sin(t*1.4),lift=176.+sh,roof=.5*sin(t*2.),P2=(-180.+sh,-360.),H2='flach',A2=.6,P3=(-280.,-720.+sh),H3='offen'),5,'soft'),
         (SPIN-4,Q(BA,lid=-.1,pr=.5,px=.2,py=1.,tilt=.10+.05*sin(t*.5),lift=182.,P0=circ(0),P1=circ(1),P2=circ(2),P3=circ(3),H0='finger',H1='offen',H2='offen',H3='offen',fl=(-170.+20*sin(t*.8),-120.,.5),B0=1.,B1=1.,B2=1.,B3=1.),6,'soft'),
         (FALLS,Q(BA,lid=-.1,pr=.5,px=.0,py=1.,tilt=.16,lift=120.,P0=circ(0),P1=circ(1),P2=circ(2),P3=circ(3),H0='finger',H1='offen',H2='offen',H3='offen',fl=(-250.,-60.,-.3),fr=(200.,-10.,.2)),16,'soft'),
         (BELL-13,Q(FR,lid=-.1,pr=.5,px=1.,py=.6,lift=58.),12,'soft'),(BELL,Q(FR,eye=(0.,0.),lift=46.+3*z*(1 if t%2 else -1)),3,'pop'))
    FR=dict(SM,lift=46.,tilt=.045,fl=(-250.,-34.,-.5),fr=(250.,-34.,.5),eye=(0.,0.),P0=(236.,-640.),H0='finger',A0=-.45,B0=-1.,P1=(330.,-210.),H1='offen',B1=-1.,P2=(-330.,-250.),H2='offen',B2=1.,P3=(-250.,-600.),H3='offen',B3=1.)
    SITM=dict(FR,sit=1.,lift=0.,tilt=.17,fl=(-262.,-12.,-.6),fr=(262.,-12.,.6),P0=(300.,-420.),A0=.2,P1=(330.,-120.),P2=(-330.,-200.),P3=(-230.,-590.))
    if t<FLAT:
        jh=lambda a,h:h*4*clamp((t-a)/12.)*(1-clamp((t-a)/12.)) if a<=t<a+12 else 0.;bob=0.
        u=clamp((t-PULL)/float(TONK-PULL));dn=u**1.7
        return Ch((BACKP-4,FR,1,'hold'),(PULL,Q(FR,lift=46.*(1-dn),tilt=.045+.125*dn,P0=(lerp(236.,300.,dn),lerp(-640.,-430.,dn)),A0=lerp(-.45,.35,dn)),2,'lin'),(TONK,Q(SITM,sq=.97,roof=.8),2,'lin'),(TONK+5,SITM,8,'pop'),(RIDE2+10,Q(SITM,P0=(290.,-520.),A0=0.),12,'soft'))
    if t<DAWN:
        S2=dict(SITM,eye=(1.,1.),tilt=.06,P0=(280.,-420.),H0='ruhe',A0=0.,B0=1.,P1=(300.,-120.),H1='flach',P2=(-300.,-120.),H2='flach',P3=(-270.,-420.),H3='ruhe',B3=-1.);W=pinpt(t)
        return Ch((FLAT,Q(SITM,P0=(290.,-520.),A0=0.),1,'hold'),(FLAT+4,Q(S2,eye=(1.,0.),lid=.2,px=-.6,py=.8),5,'pop'),(FLAT+10,Q(S2,lid=-.05,pr=.7,px=-.3,py=1.,tilt=.02),5,'pop'),
         (FEEL-4,Q(S2,lid=.35,px=.3,py=1.,tilt=-.05,P1=(96.,0.),H1='griff',A1=.2,B1=-1.),8,'soft'),(DAISY,Q(S2,lid=.0,px=.55,py=.5,tilt=.0,P1=(226.,-400.),H1='pinz',A1=-1.0,B1=1.),12,'pop'),
         (DAISY+14,Q(S2,lid=.55,ang=-.4,px=.55,py=.5,tilt=.03,roof=-.4,P1=(226.,-390.),H1='pinz',A1=-1.0,B1=1.),9,'soft'),
         (GIVE-2,Q(S2,lid=.3,ang=-.2,px=-.8,py=.7,tilt=-.05,P1=(W[0]+70,W[1]-6),H1='pinz',A1=0.,B1=-1.),12,'soft'),(PIN+6,Q(S2,lid=.25,px=-.8,py=.8,tilt=-.02,P1=(180.,-200.),H1='offen'),9,'soft'),
         (BOW3+4,Q(S2,lid=.6,px=-.8,py=.9,tilt=-.10),10,'soft'),(SLEEP+8,Q(S2,lid=.15,px=-.8,py=.9,tilt=-.04),9,'soft'),
         (CLOTH-8,Q(S2,lid=.3,px=-.9,py=.5,tilt=-.05,P2=(-330.,-330.),B2=1.,H2='flach',P3=(-300.,-420.),H3='griff',A3=.5,B3=-1.),10,'soft'),(CLOTH+4,Q(S2,lid=.3,px=-.9,py=.6,tilt=-.08,P3=(-350.,-470.),H3='pinz',A3=.9,B3=-1.,P2=(-280.,-160.)),9,'soft'),
         (COVER-2,Q(S2,lid=.4,px=-.9,py=.9,tilt=-.12,P3=(-366.,-322.),H3='offen',A3=.6,B3=-1.,P2=(-280.,-140.)),10,'soft'),(COVER+14,Q(S2,lid=.5,px=-.8,py=.9,tilt=.0,P3=(-270.,-420.)),12,'soft'),(NIB+16,Q(S2,lid=1.,eye=(.9,.9),px=-.8,py=.9,tilt=.03),12,'soft'))
    CPT=(238.,-292.);HO=dict(M0)
    return Ch((DAWN,HO,1,'hold'),(CAPO+4,Q(HO,P0=CPT,H0='finger',A0=.0,B0=-1.),8,'soft'),(CAPB-3,Q(HO,P0=(232.,-280.),H0='finger',A0=.35,B0=-1.),6,'soft'),(CAPB+9,HO,8,'soft'),(PEEP,Q(HO,eye=(.45,0.),px=-1.,py=.3),5,'soft'),(PEEP+15,HO,3,'pop'))
_mc={}
def mill(t):
    if t in _mc: return _mc[t]
    K=mk(t);q=dict(K(t));e=K(t+2)
    for k in('px','py','lid','pr'): q[k]=e[k]
    if t>KNOCK and not(FRZ<=t<GONE) and not(BELL<=t<FLAT) and t<DAWN and q['eye'][0]>.5:
        for f in(330,410,470,540,600,1046,1416,1464,1490,1518,1558,1580,1614):
            if f<=t<f+4: q['eye']=(.12,.12) if t in(f+1,f+2) else (.55,.55)
        q['tilt']+=.006*sin(t*2*pi/52.);q['lift']+=1.5*sin(t*2*pi/52.) if q['lift']>30 else 0
    q['at']=(0.,MY);A=dict(A0,**{k:v for k,v in q.items() if k in A0 and k!='arms'});h=hubw(A);ar=[]
    for i in range(4):
        P=q['P%d'%i];e_,w,g=ik(h,P,26+U1,U2,q['B%d'%i] if abs(q['B%d'%i])>.3 else .3,1.2);a=atan2(e_[1]-h[1],e_[0]-h[0]);b=atan2(w[1]-e_[1],w[0]-e_[0])-a;b=(b+pi)%(2*pi)-pi;d_=hypot(P[0]-h[0],P[1]-h[1]);v=clamp((d_-352.)/20.);g_=atan2(P[1]-h[1],P[0]-h[0]);da=(a-g_+pi)%(2*pi)-pi;ar.append((g_+da*(1-v),b*(1-v)))
    A['arms']=ar;A['spin']=0.;A['hands']=[q['H%d'%i] for i in range(4)];A['ha']=[q['A%d'%i] for i in range(4)]
    if q['Z2']<50: A['ha'][2]=(q['Z2']-sum(ar[2])+pi)%(2*pi)-pi
    A['cloth']=0;A['cloth']=(1,1,1 if t<CLOTH+2 else 0,1);A['vr']=.0 if t<UP or t>=DAWN else .5*sin(t*.13)
    if len(_mc)>40: _mc.clear()
    _mc[t]=A;return A
def wrist(t,i): A=mill(t);s,e,w,a=armpt(A,i);return w,a+A['ha'][i]
# --- the knight
PST=Q(P0,hr=(46.,-150.),ar=-pi/2+.04)
def runq(ph,sp=1.,**k):
    a=2*pi*ph;f=lambda p:(46*cos(p),-34*max(0,sin(p)),.8*max(0,sin(p))-.2);b=8*abs(sin(a+.5));return Q(P0,dict(pel=(0.,-122.-b),chest=(26.,-196.-b),head=(50.,-250.-b*1.2),fl=f(a),fr=f(a+pi),hl=(-20.,-150.),hr=(66.,-172.-b),ar=.02,cape=.8+.2*sin(a*2),lid=.1,px=.9,ang=.5),**k)
def walkq(ph,**k): a=2*pi*ph;f=lambda p:(30*cos(p),-16*max(0,sin(p)),.4*max(0,sin(p)));b=4*abs(sin(a+.5));return Q(P0,dict(pel=(0.,-132.-b),chest=(4.,-212.-b),head=(12.,-274.-b),fl=f(a),fr=f(a+pi)),**k)
def hang(W,sw,q):
    """by the ankle"""
    r=pi+sw;o=(0.,q['pel'][1]);p=rot(q['fr'][:2],r,o);return dict(q,rot=r,at=(W[0]-p[0],W[1]-p[1]))
HNG=Q(P0,pel=(0.,-134.),chest=(2.,-212.),head=(8.,-272.),fr=(8.,-2.,0.),fl=(-44.,-26.,.5),cape=None,ml=.9,mr=.9,lid=-.1,brow=.6,px=.4,hl=(-40.,-262.),hr=(56.,-270.),bl=-1,br=1,kl='offen')
def BOWQ(x,f=1,**k): return Q(P0,dict(at=(x,GR),face=f,pel=(-22.,-130.),chest=(34.,-184.),head=(78.,-190.),tilt=.5,hl=(-60.,-150.),hr=(26.,-140.),ar=-pi/2+.30,lid=.95),**k)
XK=-262.
_pc={}
def pinpt(t): q=per(t);h=q['head'];x,y=q['at'];return (x+q['face']*(h[0]+22),y+h[1]-92)
def per(t):
    if t<0: t=0
    if t<KNOCK: return None                 # he is on the horse: see rideq
    if t<BACK:
        tp=4*abs(sin(t*.45)) if K3+12<=t<GO else 0.;kn=lambda f:38*math.exp(-abs(t-f)/2.);kk=max(kn(K1),kn(K2),kn(K3));lk=clamp((t-UP)/40.)
        if GO<=t<TURN-4: ph=(t-GO)/16.;return act(Ch((GO,walkq(ph,at=(XK-(t-GO)*3.2,GR),face=-1,ml=-.6,mr=-.6,lid=.5),1,'hold')),t)
        X2=XK-(TURN-4-GO)*3.2
        K=Ch((KNOCK,Q(PST,at=(XK,GR)),1,'hold'),(BOW1,BOWQ(XK),12,'soft'),(BOW1+20,Q(PST,at=(XK,GR),px=.8),9,'pop'),(K1-10,Q(PST,at=(XK,GR),pel=(6.,-128.),chest=(22.,-204.),head=(34.,-264.),hr=(38.+kk,-150.),ar=.10,px=.9,ang=.3,fl=(-46.,0.,0.),fr=(34.,0.,0.)),8,'soft'),
         (K3+8,Q(PST,at=(XK,GR),px=.9,py=-.7,nod=-.2,fr=(20.,-tp,-tp*.03)),8,'soft'),(K3+22,Q(PST,at=(XK,GR),px=.6,py=-.2,ml=-.4,mr=-.4,fr=(20.,-tp,-tp*.03),brow=.4),7,'soft'),
         (GO-1,Q(PST,at=(XK,GR),ml=-.6,mr=-.6,lid=.5),4,'soft'),(TURN-4,Q(PST,at=(X2,GR),face=-1,ml=-.4,mr=-.4,lid=.3,px=-.2),1,'lin'),(TURN+4,Q(PST,at=(X2,GR),face=-1,ml=-.2,mr=.8,lid=.05,px=-.9,brow=.8),7,'soft'),
         (UP-10,Q(PST,at=(X2,GR),face=1,mr=.5,ml=.0,px=.9,py=-.9,nod=-.6),1,'lin'),(UP+8,Q(PST,at=(X2,GR),face=1,pel=(6.,-130.),chest=(-22.,-204.),head=(-58.,-252.),tilt=-.6,px=.6,py=-1.,lid=-.2,pr=.75,brow=1.,ml=.1,mr=.1,hl=(-90.,-170.),bl=-1,kl='offen',helm=-.35,hx=(-6.,0.)),24,'soft'),
         (STAND+4,Q(PST,at=(X2,GR),face=1,px=.8,py=-.8,nod=-.3,lid=.1),9,'pop'),(BOWP,BOWQ(X2),11,'soft'),(BACK-6,Q(PST,at=(X2,GR),face=1,px=.8,py=-.7),8,'pop'))
        return act(K,t)
    X2=XK-(TURN-4-GO)*3.2;XF=-452.
    if t<BRE:
        if t<CHG-8: u=sm(BACK,BACK+34,t);x=lerp(X2,-1010.,u);ph=-(t-BACK)/15.;w=(t<BACK+36);return act(Ch((BACK,walkq(ph,at=(x,GR),px=.9,py=-.5,lid=.15,hr=(52.,-160.),ar=lerp(-pi/2+.05,-.02,sm(BACK+20,CHG-10,t)) if 1 else 0) if w else Q(PST,at=(x,GR),pel=(-14.,-122.),chest=(10.,-198.),head=(28.,-256.),px=.9,ang=.5,lid=.25,hr=(62.,-168.),ar=-.02,fl=(-52.,0.,0.),fr=(34.+18*sin(t*.7)*(t>BACK+40),-6*max(0,cos(t*.7))*(t>BACK+40),0.)),1,'hold')),t)
        if t<FLICK:
            x=float(np.interp(t,[CHG-8,CHG,FING,FLICK],[-1010.,-1030.,XF,XF]));ph=(t-CHG)/(9. if t<FING else 6.);r=runq(ph,at=(x,GR));
            if t>=FING: r.update(chest=(20.,-188.),head=(40.,-236.),tilt=-.16,ar=.25+.2*sin(t*.8),hr=(70.,-150.),lid=.0,ang=.7,px=.8,ml=-.2,mr=-.2)
            return act(Ch((CHG-8,r,1,'hold')),t)
        if t<SLIDE+4:
            u=clamp((t-FLICK)/float(SLIDE-12-FLICK));x=lerp(XF,-900.,u);y=-230*4*u*(1-u)
            if u<1: return Q(P0,at=(x,GR+y),rot=-2*pi*EASE['soft'](u),pel=(0.,-120.),chest=(6.,-190.),head=(20.,-244.),fl=(-30.,-50.,.4),fr=(44.,-40.,-.3),hl=(-70.,-220.),bl=-1,kl='offen',hr=(80.,-200.),ar=-.5,cape=1.2,lid=-.2,pr=.6,brow=1.,ml=.6,mr=.6)
            s=EASE['out']((t-SLIDE+12)/14.);return Q(P0,at=(-900.-70*s,GR),pel=(-16.,-104.),chest=(10.,-176.),head=(30.,-230.),fl=(-70.,0.,0.),fr=(54.,0.,0.),hl=(-80.,-170.),kl='offen',hr=(70.,-140.),ar=.12,cape=.5*(1-s),lid=.1,px=.9,ang=.4)
        if t<UNDER+22:
            x=float(np.interp(t,[SLIDE+4,CH2,UNDER,UNDER+22],[-970.,-980.,-330.,300.]));ph=(t-CH2)/8.5;r=runq(ph,at=(x,GR));t<CH2 and r.update(fl=(-60.,0.,0.),fr=(44.,0.,0.),pel=(-14.,-112.),chest=(16.,-186.));UNDER-4<=t<UNDER+18 and r.update(chest=(52.,-170.),head=(88.,-206.),pel=(-4.,-104.),mr=.8,ml=0.);return act(Ch((SLIDE+4,r,1,'hold')),t)
        if t<GRAB+2:
            pk=46*(1-abs(clamp((t-POKE)/5.,-1,1)));K=Ch((UNDER+22,Q(PST,at=(320.,GR),face=1,cape=1.2,pel=(10.,-118.),chest=(-10.,-190.),head=(-22.,-248.),fl=(-50.,0.,0.),fr=(40.,0.,0.),mr=.6),1,'hold'),(UNDER+25,Q(PST,at=(320.,GR),face=-1,pel=(-10.,-122.),chest=(4.,-198.),head=(16.,-256.),fl=(-50.,0.,0.),fr=(36.,0.,0.),hr=(40.,-170.),ar=-.22,mr=.9,ml=-.1,px=.9,lid=.3),2,'lin'),
             (POKE-4,Q(PST,at=(320.,GR),face=-1,pel=(10.,-122.),chest=(34.,-190.),head=(54.,-244.),fl=(-60.,0.,0.),fr=(52.,0.,0.),hr=(60.+pk,-172.),ar=-.16,mr=.9,ml=-.1,px=.9,lid=.3,ang=.4),5,'pop'),(POKE+8,Q(PST,at=(320.,GR),face=-1,px=.8,py=-.6,mr=1.,ml=.0,brow=.8,hr=(46.,-150.),ar=-pi/2+.2),9,'pop'),(GRAB-8,Q(PST,at=(320.,GR),face=-1,px=.8,py=-.2,mr=.0,ml=.0,brow=1.2,lid=-.2,pr=.7,hr=(46.,-150.),ar=-pi/2+.2),6,'pop'))
            return act(K,t)
    if t<DROP:
        W,a=wrist(t,1);W=polar(W,a,34);d=t-GRAB;hu=clamp((-70.-W[1])/300.);sw=.6*math.exp(-max(0,t-LIFT)/16.)*sin((t-LIFT+4)*.26)*(t>=LIFT-4) if t<FRZ else 0.
        if hu<1. and t<LIFT: return dict(hang(W,-pi+pi*EASE['soft'](hu),Q(HNG,hr=(70.,-200.),br=-1,lid=-.2,pr=.6,brow=1.,ml=.3+.6*hu,mr=.3+.6*hu)),ar=-.6+.4*hu)
        sl=clamp((t-FRZ-10)/8.)
        if t<FRZ: q=Q(HNG,hr=(60.,-262.+10*sin(t*.5)),ar=.6+.5*sin(t*.4),lid=.0,ang=.4)
        elif t<TIPH-6: q=Q(HNG,hl=(-24.,-160.),kl='flach',bl=1,hr=(30.,-160.),br=-1,ar=pi/2,fl=(-12.,-4.,0.),px=0.,py=0.,lid=.0 if t<SEE else -.1)
        elif t<LEAVE: u=EASE['pop'](clamp((t-TIPH+6)/8.))*(1-sm(TIPH+22,TIPH+30,t));q=Q(HNG,hl=(lerp(-24.,-8.,u),lerp(-160.,-322.,u)),kl='griff',bl=lerp(1,-1,u) if u in(0.,1.) else -1,al=None if u<.1 else -pi/2+.6,hr=(30.,-160.),br=-1,ar=pi/2,fl=(-12.,-4.,0.),px=-.5,py=-.6,lid=.2,hat=True,hx=(0.,-34*u),helm=-.2*u,brow=.5*u)
        elif t<OPENS+4: q=Q(HNG,hl=(-24.,-160.),kl='flach',bl=1,hr=(30.,-160.),br=-1,ar=pi/2,fl=(-12.,-4.,0.),px=-1.,py=0.,lid=.2)
        else:
            tk=12*sin(t*1.9)*(t>=TICK_);u=sm(OPENS+8,TICK_,t);sw=-.30*u+(.12*sin(t*.5) if t>=TICK_ else 0);q=Q(HNG,hl=(-30.,-250.),bl=-1,hr=(lerp(30.,44.,u)+tk*.6,lerp(-160.,-236.,u)),br=1,ar=lerp(pi/2,-.32,u)+tk*.01,fl=(-44.,-26.,.5),px=.9,py=-.2,lid=.35,ang=.3)
        return hang(W,sw,q)
    if t<BACKP-4:
        LX=520.
        if t<FALLS-6:
            W,a=wrist(DROP-1,1);h0=hang(polar(W,a,34),0.,HNG);u=clamp((t-DROP)/14.);x=lerp(h0['at'][0],LX,u);y=lerp(h0['at'][1],GR,u*u)
            if u<1: return Q(P0,HNG,at=(x,y),rot=pi*(1-EASE['soft'](u)),cape=None if u<.5 else 1.,ml=.8,mr=.8,hr=(80.,-220.),ar=-.4,fl=(-40.,-30.,.4),fr=(40.,-30.,-.2),hl=(-70.,-240.))
        dz=max(0.,1-(t-FALLS+6)/26.)*sin(t*.5)
        K=Ch((DROP+14,Q(P0,at=(LX,GR),face=-1,pel=(0.,-84.),chest=(8.,-150.),head=(16.,-198.),sq=1.,fl=(-60.,0.,0.),fr=(56.,0.,0.),hl=(-90.,-150.),kl='offen',hr=(80.,-130.),ar=-.3,lid=1.),1,'hold'),(FALLS-4,Q(PST,at=(LX,GR),face=-1,pel=(8*dz,-132.),chest=(18*dz,-212.),head=(30*dz+8,-272.),tilt=.2*dz,lid=.5,px=dz,ml=.3*dz,mr=-.3*dz,ar=-pi/2+.3*dz),10,'soft'),
         (FALLS+10,Q(PST,at=(LX,GR),face=-1,px=.9,py=-.3,lid=-.1,brow=.9,mr=.6,ml=0.,ar=-pi/2),8,'pop'),(BELL-10,Q(PST,at=(LX-40,GR),face=-1,pel=(10.,-112.),chest=(30.,-180.),head=(52.,-226.),px=.9,py=.9,lid=-.1,mr=1.,ml=.2,brow=1.,ar=-pi/2,fl=(-30.,0.,0.),fr=(56.,0.,0.)),10,'soft'),
         (INCH-1,Q(PST,at=(292.,GR+26.),face=-1,pel=(-60.,-62.),chest=(6.,-56.),head=(74.,-60.),tilt=.22,fl=(-150.,0.,0.),fr=(-128.,0.,0.),kn=1,hl=(108.,-2.),kl='flach',al=.1,bl=1,hr=(22.,-2.),kr='flach',ar=.2,br=1,px=.9,py=.2,lid=-.1,mr=0.,ml=0.,brow=.8,shield=False,cape=None),1,'lin'),(PEEK+4,Q(PST,at=(268.,GR+26.),face=-1,pel=(-60.,-62.),chest=(6.,-56.),head=(76.,-56.),tilt=.30,fl=(-150.,0.,0.),fr=(-128.,0.,0.),hl=(108.,-2.),kl='flach',al=.1,bl=1,hr=(22.,-2.),kr='flach',ar=.2,br=1,px=1.,py=.1,lid=.25,mr=1.,ml=.0,brow=.9,shield=False,cape=None),8,'soft'))
        return act(K,t)
    HXX=-150.
    if t<FLAT:
        ph=(t-HELP+6)/12.;sq_=8*max(0,sin((t-TONK)*.0));hop=lambda a,n:0.
        K=Ch((BACKP-4,Q(PST,at=(-330.,GR),face=1,px=.9,py=.2,mr=.3,ar=-pi/2),1,'hold'),(J1+4,Q(PST,at=(-330.,GR),face=1,px=.9,py=-.5,lid=-.1,brow=.6,ar=-pi/2),5,'pop'),(J2+6,Q(PST,at=(-330.,GR),face=1,px=.9,py=.3,lid=.1,brow=.9,mr=.7,ml=.1,ar=-pi/2),6,'soft'),
         (HELP,walkq(ph,at=(lerp(-330.,72.,sm(HELP,HELP+20,t)),GR+44),face=1,px=.9,mr=.8,ar=-pi/2),1,'lin'),
         (HELP+20,Q(PST,at=(96.,GR+44),face=1,pel=(-10.,-84.),chest=(30.,-126.),head=(70.,-168.),tilt=.0,fl=(-60.,0.,0.),fr=(44.,0.,0.),hl=(96.,-54.),kl='kelle',al=.2,bl=1,hr=(110.,-50.),kr='kelle',ar=.2,br=1,px=.9,py=-.7,lid=-.1,mr=1.,ml=.6,brow=1.,shield=True),8,'pop'),
         (J3,Q(PST,at=(96.,GR+44),face=1,pel=(-4.,-128.),chest=(20.,-204.),head=(36.,-262.),fl=(-60.,0.,0.),fr=(44.,0.,0.),hl=(92.,-262.),kl='kelle',al=-.4,bl=1,hr=(104.,-256.),kr='kelle',ar=-.4,br=1,px=.6,py=-1.,nod=-.5,lid=-.2,mr=1.,ml=.8,brow=1.2),7,'pop'),
         (PULL+8,Q(PST,at=(60.,GR+44),face=1,pel=(-10.,-124.),chest=(-6.,-200.),head=(-14.,-258.),fl=(-60.,0.,0.),fr=(44.,0.,0.),hl=(20.,-222.),kl='offen',al=-1.,bl=1,hr=(60.,-226.),kr='offen',ar=-1.,br=1,px=.6,py=.4,lid=-.3,pr=.6,mr=.6,ml=.6,brow=1.3),8,'soft'),
         (TONK,Q(PST,at=(20.,GR+44),face=1,pel=(0.,-134.-14*abs(sin((t-TONK)*.4))*math.exp(-(t-TONK)/8.)),chest=(0.,-216.-14*abs(sin((t-TONK)*.4))*math.exp(-(t-TONK)/8.)),head=(4.,-280.-18*abs(sin((t-TONK)*.4))*math.exp(-(t-TONK)/8.)),hl=(-40.,-190.),kl='faust',hr=(50.,-190.),kr='faust',px=0.,py=0.,lid=-.3,pr=.55,mr=.1,ml=.1,brow=1.4),4,'pop'),
         (HEADT-4,Q(PST,at=(20.,GR+44),face=1,hl=(-24.,-150.),kl='flach',hr=(30.,-150.),kr='flach',px=.9,py=0.,lid=.1,mr=.0,ml=.0,brow=.2),8,'soft'),(RIDE2+4,Q(PST,at=(20.,GR+44),face=-1,hl=(-24.,-150.),kl='flach',hr=(30.,-150.),kr='flach',px=.9,py=0.,lid=.1,mr=.0,ml=.0,brow=.2),1,'lin'))
        return act(K,t)
    if t<DAWN:
        X=-420.;dh=abs(sin((t-DANCE)*pi/7.))*(DANCE<=t<DANCE+21);sd=(1 if int((t-DANCE)/7)%2 else -1)
        BB=BOWQ(X,1,head=(74.,-190.),helm=.0);SL=BOWQ(X,1,pel=(-20.,-132.),chest=(30.,-190.),head=(70.,-204.+2.5*sin(t*.11)),tilt=.42,hl=(78.,-150.),kl='faust',bl=1,hr=(88.,-176.),ar=pi/2-.02,kr='faust',shield=True)
        K=Ch((FLAT,Q(PST,at=(X,GR),face=1,px=.9,py=.6,lid=-.1),1,'hold'),(MUS,Q(PST,at=(X,GR),face=1,px=.6,py=.0,lid=.0,ml=1.,mr=1.,brow=1.),7,'pop'),
         (DANCE,Q(PST,at=(X,GR-30*dh),face=1,px=0.,py=0.,lid=.3,ml=1.,mr=1.,tilt=.12*sd*dh,chest=(4.+6*sd*dh,-214.),fl=(-22.-14*dh*(sd<0),-16*dh*(sd<0),0.),fr=(20.+14*dh*(sd>0),-16*dh*(sd>0),0.),hl=(-50.,-190.-40*dh),bl=1,hr=(50.,-170.-30*dh),ar=-pi/2),3,'soft'),(DANCE+22,Q(PST,at=(X,GR),face=1,px=.8,py=-.2,lid=.2,ml=1.,mr=1.,ar=-pi/2),5,'soft'),
         (FEEL+4,Q(PST,at=(X,GR),face=1,px=.9,py=.2,lid=.05,ml=.8,mr=1.,ar=-pi/2),7,'soft'),(GIVE+4,Q(PST,at=(X,GR),face=1,px=.7,py=-1.,nod=-.2,lid=-.1,brow=.8,ml=.8,mr=1.,ar=-pi/2),6,'soft'),(PIN+8,Q(PST,at=(X,GR),face=1,chest=(0.,-220.),head=(4.,-284.),px=.6,py=-.4,lid=.3,ml=1.,mr=1.,ar=-pi/2),7,'pop'),
         (BOW3,Q(BB,ml=1.,mr=1.,hr=(88.,-150.),ar=-pi/2),12,'soft'),(SLEEP,Q(SL,ml=.2,mr=.2,lid=1.,ar=-pi/2+.02),12,'soft'))
        return act(K,t)
    SL=BOWQ(-420.,1,pel=(-20.,-132.),chest=(30.,-190.),head=(70.,-204.+2.5*sin(t*.11)),tilt=.42,hl=(78.,-150.),kl='faust',bl=1,hr=(88.,-176.),ar=-pi/2+.02,kr='faust',ml=.2,mr=.2,lid=1.);return SL
def act(K,t):
    q=dict(K(t));a=K(t+2);h=K(t-1)
    for k in('lid','px','py','pr'): q[k]=a[k]
    for k in('tilt','nod','brow','ml','mr'): q[k]=h[k]
    if q['face']!=K(t-1)['face']: pass
    y=1.6*sin(t*2*pi/50.);q['chest']=(q['chest'][0],q['chest'][1]+y*.6);q['head']=(q['head'][0],q['head'][1]+y)
    if q.get('cape') is not None: q['cape']=q['cape']+.10*sin(t*.16)
    for f in(200,256,308,412,436,480,1124,1170,1210,1246,1346,1364,1448,1482,1512):
        if f<=t<f+4 and q['lid']<.9: q['lid']=1. if t in(f+1,f+2) else .6
    return q
# --- the horse
def horse(t):
    if t<KNOCK: x=float(np.interp(t,[0,KNOCK],[-1960.,-1180.]));return Q(C0,at=(x,GR),ph=t/21.,chew=t/26.,tail=.4*sin(t*.2),lid=.45)
    x=-640. if t<BACKP else -880.
    r=Q(C0,at=(x,GR),face=-1 if t<BACKP else 1,chew=t/24.,tail=.5*sin(t*.13)*(sin(t*.031)>0),lid=.45,px=.2)
    if UP<=t<BACK: r.update(lid=.2 if t>UP+10 else .45,px=-.6,py=-.4,ear=1. if t>UP+6 else 0.)
    if t>=NIB-30 and t<DAWN: u=sm(NIB-26,NIB-4,t);r.update(at=(lerp(-880.,-738.,u),GR),ph=(t/16. if 0<u<1 else None),neck=.55*sm(NIB-6,NIB+4,t),lid=.4,chew=t/22. if t>NIB+6 else 0.,px=.6)
    if t>=DAWN: r.update(at=(-738.,GR),neck=.55,chew=t/22.,lid=.5,px=.6)
    return r
def rideq(t):
    h=horse(t);x,y=h['at'];b=-3*abs(sin(h['ph']*2*pi));sw=3*sin(h['ph']*2*pi);return Q(P0,at=(x-12.,y-70.+b),chest=(2.+sw,-214.),head=(8.+sw*1.6,-276.),fl=(30.,-34.,.1),fr=(34.,-30.,.1),kn=1,hr=(48.,-160.),ar=-pi/2+.03+.02*sw,px=.8,lid=.25,cape=.12+.05*sin(t*.2))
# --- the postman
def post(t):
    """his state, the bicycle's state"""
    if t<ROAD: return None,None
    crk=lambda d:d/17.;L=dict(face=-1)
    if t<PANIC: x=1960.-(t-ROAD)*14.;y=RY+max(0,(x-1300)*.11);return riding(x,y,crk(-x),-1,lid=.2,px=.6),dict(x=x,y=y,rt=-x/34.,cr=crk(-x),f=-1)
    BXs=300.
    if t<LEAVE+14 and t>=FRZ-6:
        if t<ARR-10: u=clamp((t-FRZ+6)/float(ARR-10-FRZ+6));x=lerp(1240.,BXs,1-(1-u)**1.6);return riding(x,RY,crk(-x),-1,lid=.2,px=.6),dict(x=x,y=RY,rt=-x/34.,cr=crk(-x),f=-1)
        b=dict(x=lerp(BXs,196.,sm(ARR,ARR+14,t)),y=RY,rt=0.,cr=.6,f=-1,lean=-.10*sm(ARR+8,ARR+15,t));PX=392.;W,wa=wrist(t,0);cp=(PX-W[0]-34.,W[1]-RY+6.)
        bt=dict(cap=False);sip=5*sin(t*.8)*(DRINK+12<=t<SEE)
        K=Ch((ARR-10,Q(S0,L,at=(PX-30,RY),pel=(0.,-186.),hr=(70.,-140.),hl=(60.,-140.),kl='faust',kr='faust'),1,'hold'),(ARR+14,Q(S0,L,at=(PX,RY),hl=(-20.,-190.),hr=(30.,-190.),lid=.4),8,'soft'),(CAPH-12,Q(S0,L,at=(PX,RY),hr=(40.,-350.),br=1,kr='griff',ar=.2,lid=.4),7,'soft'),(CAPH-3,Q(S0,L,at=(PX,RY),chest=(16.,-262.),head=(28.,-318.),hr=(cp[0]-10,cp[1]-6),br=1,kr='griff',ar=.1,lid=.5,px=.2,cap=False),6,'soft'),
         (CAPH+6,Q(S0,L,bt,at=(PX,RY),hr=(20.,-316.),br=1,kr='flach',ar=2.6,lid=.9,m=dict(w=8.,o=.5,c=0.)),6,'pop'),(DRINK,Q(S0,L,bt,at=(PX,RY),hr=(40.,-190.),kr='griff',ar=0.,lid=.5),7,'soft'),
         (DRINK+10,Q(S0,L,bt,at=(PX,RY),chest=(-2.,-264.),head=(-6.,-322.),tilt=-.62,hr=(44.,-318.-sip*.3),br=1,kr='griff',ar=-.5,lid=.75,px=.2,py=-.4,m=dict(w=7.,o=.4,c=0.)),8,'soft'),(SEE-4,Q(S0,L,bt,at=(PX,RY),chest=(-2.,-264.),head=(-6.,-322.),tilt=-.62,hr=(44.,-316.),br=1,kr='griff',ar=-.5,lid=-.2,pr=.6,px=.1,py=-.8,brow=.9,m=dict(w=7.,o=.4,c=0.)),4,'pop'),
         (SEE+12,Q(S0,L,bt,at=(PX,RY),chest=(2.,-264.),head=(2.,-322.),tilt=-.42,hr=(50.,-240.),br=1,kr='griff',ar=-.1,lid=-.1,pr=.65,px=.1,py=-1.,brow=1.,m=dict(w=6.,o=0.,c=-.4)),9,'soft'),(WATCH-4,Q(S0,L,bt,at=(PX,RY),head=(24.,-314.),nod=.5,hl=(44.,-236.),al=.0,kl='faust',bl=1,hr=(22.,-190.),lid=.4,px=.6,py=.9,brow=.4),8,'soft'),(LEAVE-2,Q(S0,L,bt,at=(PX-60,RY),pel=(0.,-186.),hr=(70.,-140.),hl=(60.,-140.),kl='faust',kr='faust',px=.8,py=-.4,lid=.1),8,'soft'))
        return dact(K,t),b
    if LEAVE+14<=t<GONE+4: u=(t-LEAVE-14)/float(GONE+4-LEAVE-14);x=196.-1500*u**1.5-20*u;s=6*sin(t*.5);return riding(x,RY+s,crk(-x),-1,lid=.1,px=-.8,cap=False,brow=.5),dict(x=x,y=RY+s,rt=-x/34.,cr=crk(-x),f=-1)
    PX2=262.
    if BACKP-4<=t<RIDE2+16:
        if t<J1-14: u=clamp((t-BACKP+4)/float(J1-14-BACKP+4));x=lerp(-1150.,-560.+60.,1-(1-u)**1.7);u2=clamp((t-J1+30)/16.);
        bx=dict(x=-500.,y=RY+14,rt=0.,cr=.6,f=1,lean=.08)
        if t<J1-26: u=clamp((t-BACKP+4)/float(J1-26-BACKP+4));x=lerp(-1250.,-500.,1-(1-u)**1.5);return riding(x,RY+14,crk(x),1,cap=False,lid=.2,px=.8,py=-.3),dict(x=x,y=RY+14,rt=x/34.,cr=crk(x),f=1)
        N=dict(cap=False);jm=lambda a,h:h*4*clamp((t-a)/13.)*(1-clamp((t-a)/13.)) if a<=t<a+13 else 0.;j=jm(J1,86.)+jm(J2,110.);W,wa=wrist(min(t,TONK+4),0)
        if t<J1-6: ph=(t-J1+26)/9.;a=2*pi*ph;f=lambda p:(44*cos(p),-26*max(0,sin(p)),.4*max(0,sin(p)));x=lerp(-470.,PX2,(t-J1+26)/20.);return Q(S0,N,at=(x,RY+14),face=1,pel=(0.,-184.),fl=f(a),fr=f(a+pi),px=.6,py=-.9,lid=.0,hl=(-40.*cos(a),-190.),hr=(40.*cos(a)+10,-190.)),bx
        up=clamp((t-HELP-24)/10.);ph_=clamp((t-J3)/7.)
        if t<HELP+24:
            K=Ch((J1-6,Q(S0,N,at=(PX2,RY+14),px=.0,py=-1.,nod=-.3,lid=-.1,hr=(20.,-190.)),1,'hold'),(J1-5,Q(S0,N,at=(PX2,RY+14),pel=(-8.,-150.),chest=(6.,-218.),head=(16.,-272.),hl=(-40.,-140.),hr=(-20.,-140.),px=.0,py=-1.,lid=-.1),5,'soft'),(J1,Q(S0,N,at=(PX2,RY+14-j),pel=(0.,-196.),chest=(4.,-272.),head=(4.,-330.),tilt=-.35,fl=(-20.,0.,.5),fr=(18.,-10.,.6),hl=(-30.,-200.),hr=(10.,-386.),br=1,kr='offen',ar=-pi/2,px=0.,py=-1.,lid=-.2),3,'lin'),
             (J1+12,Q(S0,N,at=(PX2,RY+14-j),pel=(-8.,-146.),chest=(6.,-214.),head=(16.,-268.),hl=(-40.,-140.),hr=(-20.,-140.),px=.0,py=-1.,lid=-.1),5,'soft'),(J2,Q(S0,N,at=(PX2,RY+14-j),pel=(0.,-196.),chest=(4.,-272.),head=(4.,-330.),tilt=-.35,fl=(-20.,-10.,.6),fr=(18.,0.,.5),hl=(-30.,-200.),hr=(10.,-386.),br=1,kr='offen',ar=-pi/2,px=0.,py=-1.,lid=-.2),3,'lin'),
             (J2+13,Q(S0,N,at=(PX2,RY+14),pel=(-4.,-176.),chest=(4.,-246.),head=(14.,-300.),hl=(-30.,-190.),kl='faust',hr=(40.,-190.),kr='faust',px=.2,py=-1.,lid=.3,m=dict(w=8.,o=0.,c=-.8)),7,'soft'),(HELP+12,Q(S0,N,at=(PX2,RY+14),face=-1,px=.8,py=.2,lid=.0,brow=.8,hl=(-20.,-190.),hr=(30.,-190.)),1,'lin'))
            return dact(K,t),bx
        if t<J3+7:      # he steps into the knight's hands, up he goes
            h=per(t);hx=h['at'][0]+h['hr'][0]+30;hy=h['at'][1]+h['hr'][1]-16;q=Q(S0,N,at=(hx-10.,hy),face=1,pel=(0.,-180.+20*(1-up)),chest=(4.,-256.),head=(4.,-314.),tilt=-.3,fl=(-8.,0.,0.) if up>=.9 else (lerp(-30.,-8.,up),lerp(min(RY+14-hy,24.),0.,up),0.),fr=(12.,0.,0.),hl=(-60.,-250.),bl=-1,kl='offen',hr=(20.,-360.),br=1,kr='offen',ar=-pi/2+.2,px=0.,py=-1.,lid=-.2,brow=1.,m=dict(w=7.,o=.6,c=0.));return q,bx
        if t<TONK+1:    # hanging on its finger. it gives way
            Wt=polar(W,wa,96);d=t-J3-7;sw=.25*sin(d*.28)*math.exp(-d/14.);q=Q(S0,N,at=(Wt[0],Wt[1]+386.),face=1,pel=(10*sw*4,-196.),chest=(4.,-272.),head=(6.,-330.),fl=(-20.+40*sin(d*.7)*math.exp(-d/9.),-10.,.7),fr=(20.-40*sin(d*.7)*math.exp(-d/9.),-4.,.7),hl=(-6.,-386.),kl='griff',al=-pi/2,bl=-1,hr=(14.,-386.),kr='griff',ar=-pi/2,br=1,px=.2,py=lerp(-1.,.8,clamp(d/16.)),lid=-.2,brow=1.,m=dict(w=7.,o=.7,c=0.));dn=q['at'][1];q['at']=(Wt[0],min(dn,RY+14));return q,bx
        XH=wrist(TONK+1,0)[0][0]+70.
        K=Ch((TONK+1,Q(S0,N,at=(XH,RY+14),face=1,pel=(0.,-176.),chest=(4.,-248.),head=(6.,-304.),hl=(-6.,-370.),kl='griff',al=-pi/2,bl=-1,hr=(14.,-370.),kr='griff',ar=-pi/2,br=1,px=.2,py=.8,lid=-.2,brow=1.),1,'hold'),(TONK+7,Q(S0,at=(XH,RY+14),face=1,hl=(-20.,-190.),hr=(26.,-344.),br=1,kr='griff',ar=2.4,px=.2,py=-.4,lid=.2),7,'pop'),(HEADT-6,Q(S0,at=(XH,RY+14),face=-1,px=.2,py=-.9,lid=.1,hl=(-20.,-190.),hr=(26.,-190.)),1,'lin'),
         (HEADT,Q(S0,at=(XH,RY+14),face=-1,head=(24.,-314.),tilt=.38,px=.2,py=-.6,lid=.25,brow=.6,hl=(-20.,-190.),hr=(26.,-190.),m=dict(w=7.,o=0.,c=-.3)),16,'soft'),(RIDE2-6,Q(S0,at=(XH,RY+14),face=-1,px=.6,py=.0,lid=.4,hl=(-40.,-220.),kl='offen',hr=(56.,-220.),kr='offen',chest=(8.,-270.)),6,'pop'))
        if t<RIDE2+4: return dact(K,t),bx
        ph=(t-RIDE2-4)/9.;a=2*pi*ph;f=lambda p:(44*cos(p),-26*max(0,sin(p)),.4*max(0,sin(p)));x=XH-(t-RIDE2-4)*22.;return Q(S0,at=(x,RY+34),face=-1,pel=(0.,-184.),fl=f(a),fr=f(a+pi),px=.6,lid=.2,hl=(-40.*cos(a),-190.),hr=(40.*cos(a)+10,-190.)),bx
    if t<DAWN: return None,(dict(x=-500.,y=RY+14,rt=0.,cr=.6,f=1,lean=.08) if 0 else None)
    # morning
    PX=426.;Cx=1.
    if t<CAPO-14: u=clamp((t-DAWN)/float(CAPO-14-DAWN));x=lerp(1500.,300.,1-(1-u)**1.4);return riding(x,RY,crk(-x),-1,lid=.3,px=.6),dict(x=x,y=RY,rt=-x/34.,cr=crk(-x),f=-1)
    b=dict(x=lerp(300.,196.,sm(CAPO-10,CAPO,t)),y=RY,rt=0.,cr=.6,f=-1,lean=-.10*sm(CAPO-6,CAPO,t))
    if t<OFF2+4:
        W,wa=wrist(t,0);bt=dict(cap=False);give=(PX-346.,-270.-RY+4.)
        K=Ch((CAPO-14,Q(S0,L,at=(PX-30,RY),pel=(0.,-186.),hr=(70.,-140.),hl=(60.,-140.),kl='faust',kr='faust'),1,'hold'),(CAPO-2,Q(S0,L,bt,at=(PX,RY),hr=(give[0]-14,give[1]),br=1,kr='griff',ar=.1,lid=.6,px=-.4,py=.4),9,'soft'),(TAKE+4,Q(S0,L,bt,at=(PX,RY),hr=(40.,-190.),kr='griff',ar=0.,lid=.5),7,'soft'),
         (DR2+2,Q(S0,L,bt,at=(PX,RY),chest=(-2.,-264.),head=(-6.,-322.),tilt=-.62,hr=(44.,-318.),br=1,kr='griff',ar=-.5,lid=.95,m=dict(w=7.,o=.4,c=0.)),8,'soft'),(CAPB-8,Q(S0,L,bt,at=(PX,RY),hr=(give[0]+4,give[1]+14),br=1,kr='flach',ar=.0,lid=.6,px=-.5,py=.5,m=dict(w=8.,o=0.,c=.4)),8,'soft'),(CAPB+3,Q(S0,L,at=(PX,RY),hr=(26.,-344.),br=1,kr='griff',ar=2.4,lid=.5,m=dict(w=8.,o=0.,c=.6)),6,'soft'),(OFF2-4,Q(S0,L,at=(PX-60,RY),nod=.4,pel=(0.,-186.),hr=(70.,-140.),hl=(60.,-140.),kl='faust',kr='faust',lid=.6,m=dict(w=8.,o=0.,c=.6)),7,'soft'))
        return dact(K,t),b
    xe=-1010.
    if t<HALT: u=(t-OFF2-4)/float(HALT-OFF2-4);x=lerp(196.,xe,sm(0,1,u)*.4+u*.6 if u<1 else 1);return riding(x,RY,crk(-x),-1,lid=.35,px=.6),dict(x=x,y=RY,rt=-x/34.,cr=crk(-x),f=-1)
    a=clamp((t-SLOW)/18.);q=riding(xe,RY,crk(-xe),-1);q.update(fr=(18.,0.,0.),lid=lerp(.3,-.2,a),px=lerp(.4,-1.,a),py=lerp(0.,-.2,a),brow=a,pr=lerp(1.,.6,a),tilt=lerp(0.,-.12,a),m=dict(w=7.,o=0.,c=-.6*a));return q,dict(x=xe,y=RY,rt=-xe/34.,cr=crk(-xe),f=-1)
def dact(K,t):
    q=dict(K(t));a=K(t+2);h=K(t-1)
    for k in('lid','px','py','pr'): q[k]=a[k]
    for k in('tilt','nod','brow'): q[k]=h[k]
    y=1.6*sin(t*2*pi/44.);q['head']=(q['head'][0],q['head'][1]+y);return q
# --- the girl
def girl(t):
    if t>=DAWN: return None
    B=Q(V0,at=(588.,-46.),face=1);bite=max(0.,sin(t*.09))>.93
    if BRE<=t<ROAD:
        K=Ch((BRE,Q(B,hr=(30.,-104.),lid=.35,px=-.4,py=-.7,cheek=1),1,'hold'),(TRI,Q(B,hr=(24.,-70.),lid=-.1,px=1.,py=0.,brow=.8),4,'pop'),(TRI+6,Q(B,hr=(24.,-70.),lid=-.1,px=-.6,py=-.9,brow=.9),4,'snap'),(WHI-3,Q(B,hr=(26.,-104.),kr='zwei_' if 0 else 'griff',ar=pi+.3,lid=.7,brow=.2,m=dict(w=5.,o=.5,c=0.)),4,'pop'),(WHI+9,Q(B,hr=(24.,-72.),lid=.1,px=1.,py=.1,brow=.3),6,'soft'))
        return K(t)
    if t<BRE: r=Q(B,px=-.6,py=-.6,lid=.15 if t>UP else .35,cheek=1 if (t//40)%3==0 else 0,hr=(24.,-70.) if (t//40)%3 else (30.,-104.))
    elif t<GONE: r=Q(B,px=.2,py=0.,lid=.5,hr=(24.,-70.))
    else: r=Q(B,px=-.6,py=-.3,lid=.2,hr=(24.,-70.))
    if t>SLEEP: r.update(lid=1. if t>COVER else .7,nod=.8 if t>COVER else .3)
    if t%97 in(1,2): r['lid']=1.
    return r
# --- the camera
SHOTS=[(0,[(0,(.60,-1500.,-300.,0.),1,'hold'),(1,(.70,-820.,-330.,0.),168,'lin')]),(KNOCK,[(KNOCK,(1.22,-190.,-210.,0.),1,'hold'),(BOW1+20,(1.30,-170.,-214.,0.),60,'soft'),(GO-6,(.98,-230.,-330.,0.),26,'soft')]),(FACE,[(FACE,(2.3,0.,-478.,0.),1,'hold'),(FACE+2,(2.5,0.,-480.,0.),30,'soft')]),
 (UP-10,[(UP-10,(.80,-150.,-300.,0.),1,'hold'),(UP,(.74,-120.,-410.,0.),36,'soft')]),(BACK,[(BACK,(.74,-420.,-390.,0.),1,'hold'),(BACK+4,(.74,-540.,-380.,0.),30,'soft'),(CHG+6,(.80,-330.,-370.,0.),22,'soft')]),(FING+4,[(FING+4,(1.62,-404.,-200.,0.),1,'hold'),(FING+6,(1.72,-404.,-200.,0.),28,'soft')]),(FLICK-20,[(FLICK-20,(.86,-180.,-400.,0.),1,'hold'),(FLICK+1,(.76,-440.,-380.,0.),10,'soft')]),
 (CH2-2,[(CH2-2,(1.02,-760.,-300.,0.),1,'hold'),(CH2+3,(1.02,120.,-300.,0.),36,'soft'),(UNDER+20,(1.30,190.,-230.,0.),10,'soft')]),(POKE+1,[(POKE+1,(.76,60.,-470.,0.),1,'hold'),(LAND,(.80,110.,-420.,0.),14,'soft')]),(LIFT-1,[(LIFT-1,(1.30,190.,-560.,0.),1,'hold'),(LIFT+1,(1.40,200.,-560.,0.),28,'soft')]),
 (BRE,[(BRE,(1.42,520.,-245.,0.),1,'hold'),(BRE+2,(1.52,530.,-240.,0.),40,'soft')]),(ROAD,[(ROAD,(.92,1560.,-170.,0.),1,'hold'),(ROAD+1,(.92,1500.,-170.,0.),29,'lin')]),(PANIC,[(PANIC,(.74,120.,-440.,0.),1,'hold'),(FRZ+6,(.92,210.,-400.,0.),44,'soft'),(CAPH,(1.0,230.,-400.,0.),50,'soft')]),
 (SEE-1,[(SEE-1,(1.22,380.,-430.,0.),1,'hold'),(SEE+4,(1.30,384.,-430.,0.),36,'soft')]),(WATCH,[(WATCH,(.86,120.,-380.,0.),1,'hold'),(LEAVE,(.76,20.,-420.,0.),30,'soft')]),
 (TICK_-16 if 0 else GONE+2,[(GONE+2,(.80,120.,-450.,0.),1,'hold'),(SPIN-2,(.72,110.,-420.,0.),18,'soft')]),(INCH,[(INCH,(2.3,70.,-50.,0.),1,'hold'),(INCH+2,(2.55,80.,-40.,0.),32,'soft')]),(BACKP-4,[(BACKP-4,(.70,-90.,-390.,0.),1,'hold'),(J1-30,(.84,60.,-390.,0.),20,'soft')]),(J1-9,[(J1-9,(1.10,190.,-372.,0.),1,'hold'),(J1-7,(1.20,196.,-374.,0.),TONK-J1,'lin')]),
 (TONK-22 if 0 else HEADT-2,[(HEADT-2,(1.02,170.,-360.,0.),1,'hold'),(HEADT,(1.02,170.,-360.,-.20),18,'soft'),(RIDE2-8,(.92,90.,-370.,0.),10,'pop'),(RIDE2+6,(.76,-120.,-370.,0.),24,'soft')]),
 (FLAT,[(FLAT,(.92,-160.,-330.,0.),1,'hold'),(MUS-8,(1.75,-395.,-235.,0.),12,'soft'),(FEEL-6,(.96,-120.,-330.,0.),14,'soft'),(DAISY+2,(1.36,110.,-410.,0.),12,'soft'),(GIVE-4,(1.12,-230.,-330.,0.),14,'soft'),(SLEEP+4,(.90,-220.,-340.,0.),40,'soft'),(NIB-14,(1.35,-450.,-240.,0.),26,'soft')]),(DAWN,[(DAWN,(.72,60.,-380.,0.),1,'hold'),(CAPO-8,(.92,190.,-330.,0.),24,'soft'),(OFF2+2,(.76,-330.,-370.,0.),30,'soft'),(SLOW,(.84,-440.,-350.,0.),50,'soft')])]
_K=[(a,Ch(*k)) for a,k in SHOTS]
def cam(t): i=max(j for j,(a,_) in enumerate(_K) if a<=t);return _K[i][1](t)
def shake(t):
    s=[0.,0.]
    for f,a in((UP+10,8),(LAND-9,24),(TONK,20),(K1,2),(K2,2),(K3,2),(FRZ,7),(BELL,6)):
        if f<=t<f+11: e=a*math.exp(-(t-f)/3.);s[0]+=e*(.3 if (t-f)%4<2 else -.3);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
# --- together
def layer(f): S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): return cv2.add(cv2.multiply(o,cv2.merge([255-a[...,3]]*3),scale=1/255.),a[...,:3])
rgb=lambda h:[int(h.lstrip('#')[i:i+2],16) for i in(4,2,0)]
def daisy(G,x,y,s=1.,a=0.,flat=0.):
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*(1+.7*flat),s*(1-.82*flat));G.group([(tube([(0,0),(3,-14),(0,-30)],[2.2,2.,2.]),'#7FA35A'),(blob([(2,-8,0),(14,-18),(18,-12,0),(8,-6)]),'#7FA35A')],sh=.3);G.group([(ell(*polar((0,-32),i*pi/4,9),5.6,5.6),'#FFFDF2') for i in range(8)],sh=.3);G.group([(ell(0,-32,6,6),'#F4B93A')],sh=0);c.restore()
def birds(c,t):
    for i in range(6):
        d=t-BIRDS-i*2;x0=-70+i*28;y0=-600-abs(i-2.5)*0-(60-abs(x0)*.8 if 1 else 0)
        if d<0: F(c,blob([(x0-9,y0+3,0),(x0-4,y0-6),(x0+5,y0-9),(x0+10,y0-3,0),(x0+4,y0+4)]),'#3B2350');continue
        x=x0+d*(7+i*1.3);y=y0-d*(7-i*.5)-20*sin(d*.15);w=16*sin(d*1.1+i)
        if d<70: F(c,blob([(x-20,y-w,0),(x-7,y-3),(x,y,0),(x+7,y-3),(x+20,y-w,0),(x+6,y+4),(x-6,y+4)]),'#3B2350')
def dustp(c,P,t,f,x0,w,n=14,sz=1.):
    d=t-f
    if not 0<=d<30: return
    R=random.Random(f)
    for i in range(n):
        s=-1 if i%2 else 1;x=x0+s*(w*R.uniform(.5,1.)+d*R.uniform(3,10)*sz);y=GR+10-d*R.uniform(.3,2.6)*sz;r=R.uniform(16,38)*sz*min(1.,.4+d*.2)*(1-sm(8,28,d+R.uniform(-3,3)))
        if r>2: F(c,ell(x,y,r,r*.82),mixc(P['gl'],P['w'],.5+.3*(i%2)))
def capw(t):
    """the cap when nobody wears it: x,y,a"""
    if CAPH-3<=t<PULL+2:
        W,a=wrist(t,0);p=polar(W,a,92);sw=.25*math.exp(-max(0,t-CAPH)/9.)*sin((t-CAPH)*.7) if t<GONE else (.5*sin(t*.6) if SPIN<=t<BELL else .1);return p[0],p[1]+16,.12+sw
    if PULL+2<=t<TONK+8: W,a=wrist(min(t,TONK+4),0);p=polar(W,a,92);return p[0],p[1]+16,.1
    if CAPO-2<=t<CAPB+3:
        if t<TAKE-2: q=post(t)[0];x,y=q['at'];return x-q['hr'][0]-30,y+q['hr'][1]+8,.0
        W,a=wrist(t,0);p=polar(W,a,92);return p[0],p[1]+16,.1
    return None
def bottle(G,w,a): d=lambda r,o=0.:add(polar(w,a,r),(-sin(a)*o,cos(a)*o));G.group([(poly([d(-6,-10),d(34,-10),d(40,-4),d(52,-4),d(52,5),d(40,5),d(34,11),d(-6,11)]),'#8FC2C9')],[(poly([d(-6,3),d(34,3),d(34,11),d(-6,11)]),'#5E98A6'),(poly([d(46,-6),d(54,-6),d(54,7),d(46,7)]),'#C9803F')],sh=.4)
def blanket(c,t):
    if t<CLOTH+2: return
    S_=per(max(t,COVER))
    if t<COVER+3:
        W,a=wrist(t,3);p=polar(W,a,60);x,y=p;sw=10*sin(t*.4);P_=[(x-20,y),(x+16,y),(x+30+sw,y+70),(x+24+sw*1.4,y+150,0),(x-34+sw*1.4,y+154,0),(x-30+sw,y+70)]
    else: x,y=S_['at'];h=2*sin(t*.11);g=(6*sin(t/22.*2*pi) if t>NIB+6 else 0.);P_=[(x+66,y-232+h),(x+20,y-226+h),(x-30,y-170),(x-(62+(24 if t>NIB+4 else 0))+g,y-116) if t>NIB+4 else (x-50,y-110),(x-62,y-70),(x-78,y-16,0),(x-20,y-10),(x+14,y-20,0),(x+38,y-90),(x+74,y-150),(x+88,y-206+h)]
    G=Cut(c,(6,7));p=blob(P_)
    c.saveLayer(None,None);G.group([(p,CL)],[(move(p,0,0,0.,1.),CL),(tube([(q_[0]*.55+P_[2][0]*.45,q_[1]*.55+P_[2][1]*.45) for q_ in P_[:7]],[7]*7),RD)] if t<COVER+3 else [(tube([(x+60,y-212+h),(x+4,y-190),(x-30,y-100),(x-52,y-14)],[8,8,8,8]),RD),(blob([(x+30,y-240,0),(x+50,y-150),(x+10,y-60),(x-4,y,0),(x+120,y,0),(x+120,y-240,0)]),CLD,.55)]);c.restore()
def frame(t):
    k,cx,cy,ro=cam(t);sk=shake(t);C=(k,cx-sk[0]/k,cy-sk[1]/k,ro);u=lightu(t);P=pal(u);dawn=t>=DAWN;S=skia.Surface(W,H);c=S.getCanvas()
    sky(c,C,P,(-560.,suny(t)) if not dawn else (640.,-60.-(t-DAWN)*.2),clamp((u-1.1)/.7) if not dawn else 0.,(420.,-470.) if 1.3<u<2.5 else None,t);hills(c,C,P,t);ground(c,C,P,t)
    fl=1. if (TONK<=t<FEEL+4) else 0.
    if 1:
        def dz(c):
            G=Cut(c,(3,4),0.)
            if t<BELL-14: daisy(G,36.,GR-2,1.05,.06*sin(t*.1),0.)
            for x,s in((-520,.8),(-190,.7),(330,.9),(480,.7),(880,.9),(-880,.8)): daisy(G,x,GR+4,s,.1*sin(t*.1+x))
        lay(c,C,1.,dz)
    o=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy();A=mill(t);pq=per(t);res={}
    ls=lambda G,a,b,w,an:lance(G,w,an,210. if t<BACK or t>=BACKP-4 else 230.,150. if abs(an+pi/2)<.6 or abs(an-pi/2)<.4 else 100.,bend=0.)
    def knight(c,q,beh=False):
        gun=ls
        if INCH-1<=t<BACKP-4 or HELP+20<=t<FLAT: gun=None
        if t>=SLEEP: gun=lambda G,a,b,w,an:lance(G,w,-pi/2+.02,150.,178.)
        res['p']=perol(c,q,LT,t,held=gun)
        if PIN<=t: 
            h=q['head'];x,y=q['at'];c.saveLayer(None,None);G=Cut(c,(3,4),0.);a=q['tilt'];b_=add((x+q['face']*h[0],y+h[1]),rot((14.,-92.),a));(t<NIB+10 and daisy(G,b_[0],b_[1]+22,1.1,a+.25));c.restore()
    def figs(c):
        lay(c,C,1.,lambda c:wall_(c,P));g=girl(t)
        if g: lay(c,C,1.,lambda c:breva(c,g,t,held=(lambda G,w,a:apple(G,w[0]+11,w[1]-3,13,1 if t<SPIN else 2)) if not (WHI-4<=t<WHI+9) and t<SLEEP else None))
        def mid(c):
            beh=UNDER-6<=t<UNDER+16
            h=horse(t);cardo(c,h,t)
            if t<KNOCK: knight(c,rideq(t))
            if beh: knight(c,pq)
            if t<BIRDS+80: birds(c,t)
            aspa(c,A,LT,t);pqs,bs=post(t)
            if bs and t<BACKP: bike(c,bs['x'],bs['y'],bs['rt'],0.,bs['f'],bs['cr'],bs.get('lean',0.))
            if pq is not None and not beh:
                if not (HELP-2<=t<FLAT) : knight(c,pq)
            blanket(c,t)
            if bs and t>=BACKP: bike(c,bs['x'],bs['y'],bs['rt'],0.,bs['f'],bs['cr'],bs.get('lean',0.))
            dr=(DRINK-2<=t<WATCH-2) or (TAKE+6<=t<CAPB-6)
            if pqs: sello(c,pqs,LT,t,held=(lambda G,w,a:bottle(G,polar(w,a,10),a+(0. if t<DRINK+10 or TAKE+6<=t<DR2+2 else 2.5 if (DRINK+10<=t<SEE+8 or DR2+2<=t<CAPB-10) else 0.))) if dr else None)
            if HELP-2<=t<FLAT: knight(c,pq)
            cp=capw(t)
            if cp: c.saveLayer(None,None);pcap(Cut(c,(3,4),0.),*cp);c.restore()
            if BELL-14<=t<DAISY-6: c.saveLayer(None,None);daisy(Cut(c,(3,4),0.),36.,GR+2,1.05,.06*sin(t*.1)*(1-fl),fl);c.restore()
            if DAISY-2<=t<PIN: W_,a_=wrist(t,1);p=polar(W_,a_,86);c.saveLayer(None,None);daisy(Cut(c,(3,4),0.),p[0]-4,p[1]+20,1.1,.2);c.restore()
        lay(c,C,1.,mid)
    a=layer(figs);al=a[...,3]
    # its shadow, long, towards us and to the right
    g_=(GR+4-C[2])*k+540;dx=1.35 if not dawn else -1.2;sq=.085;T=np.float32([[1,-dx,dx*g_],[0,-sq,g_*(1+sq)]])
    if abs(ro)<.01: z=cv2.warpAffine(al,T,(W,H));yl=int(clamp(g_-6*k,0,H));z[:yl]=0;Z=cv2.merge([cv2.multiply(z,.42 if not 1.5<u<2.5 else .25)]*3);o=cv2.add(cv2.multiply(o,255-Z,scale=1/255.),cv2.multiply(np.full_like(o,rgb(P['sh'])),Z,scale=1/255.))
    ti=np.array(rgb(P['tint']),np.float64)/255.;f=cv2.merge([cv2.multiply(a[...,i],float(ti[i])) for i in range(3)])
    w=max(2.,3.6*k**.5);r=cv2.subtract(al,cv2.warpAffine(al,np.float32([[1,0,w if not dawn else -w],[0,1,w*.5]]),(W,H)));Rr=cv2.merge([cv2.multiply(r,.75)]*3);f=cv2.add(cv2.multiply(f,255-Rr,scale=1/255.),cv2.multiply(np.full_like(o,rgb(P['rim'])),Rr,scale=1/255.));o=over_(o,np.dstack([f,al]))
    def fx(c):
        def d_(c):
            for f_,x,w_,n,s in((UP+2,0.,170.,20,1.2),(LAND-9,0.,170.,24,1.6),(TONK,0.,190.,26,1.6),(FLICK+12,-900.,20.,8,.6),(DROP+13,520.,20.,8,.6),(K1,-150.,6.,4,.3),(K2,-150.,6.,4,.3),(K3,-150.,6.,4,.3)): dustp(c,P,t,f_,x,w_,n,s)
            if SLEEP+14<=t<DAWN or DAWN<=t<P2R+50:
                for i in range(3): d=((t-SLEEP)*.5+i*22)%66;x=pq['at'][0]+120+d*.9+8*sin(d*.2);y=pq['at'][1]-250-d*2.0;s=.5+d*.010;F(c,ell(x,y,9*s,9*s),'#FFF6DC',.55*(1-d/66.))
        lay(c,C,1.,d_)
    def near(c):
        R=random.Random(21)
        for i in range(26):
            x0=-3300+i*265+R.uniform(-70,70);hh=R.uniform(.7,1.25)
            for j in range(7): u=(j-3)/3.;h_=hh*(150-46*abs(u)+R.uniform(-14,14));tx=x0+u*78*hh+5*sin(t*.06+x0*.01+u);b0=x0+u*22;F(c,blob([(b0-9,6,0),(lerp(b0,tx,.45)-7,-h_*.55),(tx,-h_,0),(lerp(b0,tx,.45)+8,-h_*.5),(b0+10,6,0)]),P['gs'])
        F(c,rrect(-4200,-30,8400,900,0),P['gs'])
    o=over_(o,layer(fx));lay_=(C[0],C[1],C[2]);S2=skia.Surface(W,H);c2=S2.getCanvas();c2.clear(0);kk=.8+.25*C[0];c2.save();c2.translate(960,1080+10*(C[0]-.7)+(120 if C[0]>1.6 else 0));c2.scale(kk,kk);c2.translate(-C[1]*1.35,0);near(c2);c2.restore()
    if abs(ro)<.01: o=over_(o,S2.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType))
    if t<16: o=iris(o,960,560,1300*sm(0,16,t)**1.3+2)
    if t>=END-20: x=(-1036.-C[1])*k+960;y=(RY-262.-C[2])*k+540;o=iris(o,x,y,max(0.,1300*(1-sm(END-20,END-3,t))**1.5))
    return o
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'ti_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])));LT.say()
    elif sys.argv[1]=='end': print(END)
    else: sheet('/tmp/tilt1.jpg',frame,[int(x) for x in sys.argv[1:]],760,3);LT.say()
