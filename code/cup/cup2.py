"""cup2.py: Undercup 2, "Applause". The goal is the gap between two hands, and they belong to somebody who loves good football. python3 cup2.py 10 40 .. -> /tmp/cup2.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/cup']
from cup2_set import *
from cup_cast import _W
from cup1 import P_,Gait,sprint,star,puffs,speed,layer,over_,bm,put,iris,DY,spot
T_='/home/claude/test/'
def eyes(l=.0,px=0.,py=0.,pr=1.,a=0.,e=1.,r=None): q=dict(lid=(l,l if r is None else r),px=px,py=py,pr=pr);a and q.update(ang=a);e!=1. and q.update(eye=e);return q
# --- above
KNO=8;FEEL=20;GRB=38;SNK=46;MLK=52;MH=62;KIN=70;JMP=84;JM2=88;JM3=94
# --- there it is
B=104;LND=110;SEEW=126;CRN=132;EYO=162;SEEB=176;HUP=188
C=208;N1=220;N2=234;N3=246;D_=258;LOV=266;E_=278;SHT=282;CL1=296;HEAD=310;MORE=316
F_=334;NOD_=348;G=358;TR1=370;TR2=379;TR3=388;LEG=398;H_=404;IN1=436;POSE=442;I_=458;HDF=468;IN2=494;J=500
# --- she can't do it badly
K=514;IDEA=530;L=544;TRP=556;LNDK=574;CL2=584;M=594;HEEL=606;CL3=616;N=626;BOOT=632;PI1,PI2,PI3=638,644,650;CL4=660
O=672;SIT_=682;TURN=700;POPB=708
# --- he can
P=722;ME_=734;NODS=748;Q=764;SPIT=776;RUBH=786;R_=800;GUM=812;SNP=820;CHIN=830;S=838;YWN=862;STOP=884;T0=890;INH=908;INK=926
U=940;SITB=950;SQ=956;IN2K=976;V=982;BUTT=992;IN3K=1016
X=1028;TIK=1040;LUP=1062;WLK=1078;Y=1104;LIP=1112;BOW=1128;Z=1150;EY1=1158;TEARF=1172
A2=1188;TSEE=1200;B2=1208;CL5=1232;C2=1240;OPN=1258;THIN=1266;FLAT=1276;CATCH=1318
D2=1324;BL1,BL2,BL3=1336,1346,1356;FULL=1362;E2=1376;NO=1386;STP=1388;TP1,TP2,TP3=1408,1416,1424;BW2=1432
F2=1446;POPO=1454;HNDB=1464;FAN=1478;END=1536
CLAPS=(CL1,CL2,CL3,CL4,CL5)
def CUT(t,v): return (t-1,v,1,'hold')
BLK=(66,146,232,350,452,522,604,690,742,794,890,968,1048,1092,1182,1300,1372,1440,1500)
def act(w,K_,t):
    q=dict(K_(t));a=K_(t+2);h=K_(t-1)
    for k in('lid','px','py','pr'): q[k]=a[k]
    for k in('tilt','yaw','nod'): q[k]=h[k]
    q['happy']=a.get('happy',0.);y=1.5*sin(t*2*pi/40.+len(w));q['chest']=(q['chest'][0],q['chest'][1]+y*.6);q['head']=(q['head'][0],q['head'][1]+y)
    for f in BLK:
        f+=len(w)%3*4
        if f<=t<f+4 and max(q['lid'])<.9: q['lid']=(1.,1.) if t in(f+1,f+2) else (max(.6,q['lid'][0]),max(.6,q['lid'][1]))
    return q
def S_(y): return lerp(S0L,1.,clamp((y-LINE)/(FY-LINE),0.,1.4))
# ------------------------------------------------------------------ him
def ga(t):
    for f in CLAPS:
        r0=16 if f!=CL5 else 34
        if f-r0<=t<f-2: return lerp(1.,1.5 if f!=CL5 else 1.75,EASE['soft'](clamp((t-f+r0)/float(r0-5))))
        if f-2<=t<f: return .6 if t==f-2 else .12
        if f<=t<f+(9 if f!=CL5 else OPN-CL5): return 0.
        o=f+(9 if f!=CL5 else OPN-CL5)
        if o<=t<o+14: return EASE['soft']((t-o)/12.)
    if E2<=t: 
        if t<NO-1: return lerp(1.,1.6,EASE['soft'](clamp((t-E2)/9.)))
        return lerp(1.6,.24,EASE['snap'](clamp((t-NO+1)/3.)))
    return 1.
SMI=dict(lid=.0,cv=.5,w=1.,o=0.,brow=.2,py=.5,blush=0.)
BORE=dict(lid=.52,cv=-.35,w=.75,o=0.,brow=-.1,py=.5,droop=.75)
THR=dict(lid=0.,love=1.,o=.9,cv=1.,w=1.05,brow=1.1,py=.3,blush=1.)
BEAM=dict(lid=0.,low=.75,cv=1.1,o=.0,w=1.1,brow=.5,py=.3,blush=1.)
def hq(**k): return dict(HB,**k)
GK=Ch((0,hq(lid=1.,cv=.1,droop=1.,w=.8,brow=-.2),1,'hold'),(EYO,hq(lid=.6,cv=.0,droop=1.,w=.8,brow=.3,py=.4),7,'soft'),(SEEB,hq(lid=0.,cv=.2,droop=1.,w=.9,brow=1.,py=.75,px=-.35,o=.25),5,'pop'),(HUP-6,hq(**{**THR,**dict(love=0.,droop=1.,px=-.35,py=.7)}),6,'pop'),(HUP,hq(**{**THR,**dict(love=0.,py=.6,droop=0.)}),5,'pop'),
 (C+8,hq(**{**SMI,**dict(o=.3,brow=.6)}),8,'soft'),CUT(D_,hq(**{**SMI,**dict(o=.3,brow=.6,px=-.6)})),(LOV-4,hq(**{**SMI,**dict(o=.5,brow=.9,px=.5)}),4,'snap'),(LOV,hq(**THR),5,'pop'),(CL1,hq(**BEAM),2,'snap'),(MORE,hq(**{**BEAM,**dict(low=.3,o=.7)}),8,'soft'),
 (G,hq(**SMI),8,'soft'),(TR1+2,hq(**{**SMI,**dict(cv=0.,brow=.5,px=.4)}),6,'soft'),(TR3+4,hq(**{**BORE,**dict(droop=0.,lid=.25)}),8,'soft'),(H_+6,hq(**BORE),16,'soft'),(IN1,hq(**{**BORE,**dict(dead=1)}),2,'snap'),(HDF+6,hq(**{**BORE,**dict(dead=1,lid=.62,droop=.9)}),10,'soft'),(IN2,hq(**{**BORE,**dict(dead=2,lid=.66,droop=.9)}),2,'snap'),
 (K+2,hq(**{**BORE,**dict(dead=2,lid=.6)}),2,'soft'),(L+4,hq(**{**SMI,**dict(dead=2,cv=0.,lid=.25)}),8,'soft'),(TRP+6,hq(**{**THR,**dict(love=0.,dead=2)}),5,'pop'),(LNDK,hq(**{**THR,**dict(dead=2)}),5,'pop'),(CL2,hq(**{**BEAM,**dict(dead=2)}),2,'snap'),CUT(M,hq(**{**SMI,**dict(dead=2,brow=.7,o=.2)})),(HEEL+2,hq(**{**THR,**dict(dead=2)}),4,'pop'),(CL3,hq(**{**BEAM,**dict(dead=2)}),2,'snap'),
 CUT(N,hq(**{**SMI,**dict(dead=2,brow=.7,o=.2)})),(PI2,hq(**{**THR,**dict(dead=2)}),4,'pop'),(CL4,hq(**{**BEAM,**dict(dead=2)}),2,'snap'),CUT(O,hq(**{**SMI,**dict(dead=2,brow=.4)})),(Q,hq(**{**SMI,**dict(dead=2,brow=.8,o=.2,px=-.3)}),8,'soft'),(CHIN,hq(**{**BORE,**dict(dead=2,droop=.2,lid=.3,cv=-.2)}),8,'soft'),
 (S+4,hq(**{**BORE,**dict(dead=2,droop=.7)}),16,'soft'),(YWN,hq(dead=2,lid=.8,yawn=1.,cv=0.,droop=.8,brow=.7),12,'soft'),(YWN+16,hq(dead=2,lid=1.,cv=-.1,w=.6,droop=1.,brow=-.2),12,'soft'),(INH,hq(dead=2,lid=1.,cv=0.,w=.42,o=.5,droop=1.,brow=.2,dy=-14.),12,'soft'),(INK-2,hq(dead=2,kids=1,lid=1.,cv=0.,w=.5,droop=1.,brow=-.2),6,'soft'),
 (IN2K,hq(dead=2,kids=2,lid=1.,cv=-.1,w=.5,droop=1.,brow=-.2),1,'hold'),(IN3K,hq(dead=2,kids=3,lid=1.,cv=-.1,w=.5,droop=1.,brow=-.2),1,'hold'),
 (EY1,hq(dead=2,kids=3,lid=.55,cv=-.1,w=.5,droop=1.,brow=.1,py=.8),7,'soft'),(EY1+12,hq(dead=2,kids=3,lid=.05,cv=-.2,w=.6,droop=.6,brow=1.1,py=.8,ang=.0),8,'pop'),(TEARF,hq(dead=2,kids=3,lid=.0,low=.4,cv=-.6,w=.7,droop=.2,brow=1.3,py=.75,ang=-.5,tear=.1,blush=.5),10,'soft'),(TEARF+12,hq(dead=2,kids=3,lid=.0,low=.6,cv=.8,w=.9,droop=0.,brow=1.1,py=.7,ang=-.5,tear=1.,blush=1.),12,'soft'),(A2+8,hq(**{**THR,**dict(dead=2,kids=3,ang=-.4,tear=0.)}),12,'soft'),
 (CL5,hq(**{**BEAM,**dict(dead=2,kids=3)}),2,'snap'),(OPN+4,hq(**{**SMI,**dict(dead=2,kids=3,py=.7,cv=.3)}),8,'soft'),(THIN,hq(dead=2,kids=3,lid=0.,cv=-.7,w=.8,brow=1.2,py=.8,pr=.7,o=.35),5,'pop'),(E2,hq(**{**THR,**dict(dead=2,kids=3)}),6,'pop'),(STP,hq(dead=2,kids=3,lid=0.,cv=.2,w=.6,o=0.,brow=1.2,py=.8,pr=.8),4,'pop'),(TP1-4,hq(dead=2,kids=3,lid=.15,cv=.8,w=.8,brow=.5,py=.75,blush=1.,low=.4),8,'soft'))
def giant(t):
    q=dict(GK(t));q['g']=ga(t)
    if SEEB<=t<G: q['dy']+=6*abs(sin(t*.45)) if MORE<=t<F_ else 0
    if t>=STP: q['g']=.24;q['tip']=[max((1-abs(t-f)/3.) for f in(TP1,TP2,TP3)),0.][0] if any(abs(t-f)<3 for f in(TP1,TP2,TP3)) else 0.;q['g']-=.10*q['tip']
    if A2<=t<CL5-2: q['g']+=.03*sin(t*2.6);q['dy']+=2*sin(t*2.1)
    if t<B+40 or YWN+20<t<EY1: q['dy']+=5*sin(t*.12)
    for f in(60,150,340,540,690,740,1050,1300,1440):
        if f<=t<f+4 and q['lid']<.5 and not q['love']: q['lid']=.95 if f+1<=t<f+3 else .5
    return q
# ------------------------------------------------------------------ the ball, below
def arc(t,a,b,p,q,h): u=clamp((t-a)/float(b-a));return lerp(p[0],q[0],u),lerp(p[1],q[1],u)-h*4*u*(1-u),u
GAP=(GX0,LINE-60);MID=(GX0-40,FY-34)
def trk(t,L_):
    """straight pieces: (picture, x, y, how high the way there)"""
    for (a,x0,y0,_),(b,x1,y1,h) in zip(L_,L_[1:]):
        if t<b: x,y,u=arc(t,a,b,(x0,y0),(x1,y1),h);return x,y
    return L_[-1][1],L_[-1][2]
def bal(t):
    """x, y, size, turn, where it belongs: 0 in front, 1 between the hands"""
    f=FY-34.
    if t<LND: return None
    if t<C: x,y=trk(t,((LND,1680,f-500,0),(LND+7,1690,f,0),(LND+17,1790,f,150),(LND+25,1850,f,60),(LND+36,1880,f,0)));return x,y,1.,x/34.,0
    if t<E_:
        x,y=trk(t,((C,1210,f,0),(N1-3,1470,f,0),(N1+3,1650,f,0),(N2-4,1720,f,0),(N2+7,1900,f,210),(N3-2,1960,f,0),(N3+6,1905,f-330,40),(D_+2,1960,f,0)));return x,y,1.,x/34.,0
    if t<F_:
        if t<SHT: return 1940.,f,1.,0.,0
        if t<CL1: u=(t-SHT)/float(CL1-SHT);u=1-(1-u)**1.5;return lerp(1940,GX0,u),lerp(f,LINE-250,u)-170*sin(pi*u),lerp(1.,S0L,u),t*.6,1 if u>.75 else 0
        if t<HEAD: u=(t-CL1)/float(HEAD-CL1);return lerp(GX0,1470.,u),lerp(LINE-250,FY-318,u)-240*sin(pi*u),lerp(S0L,1.,u),-t*.8,0
        x,y=trk(t,((HEAD,1470,FY-318,0),(HEAD+9,1330,f,90),(HEAD+16,1270,f,50),(HEAD+22,1240,f,0)));return x,y,1.,-t*.3,0
    if t<H_:
        if t<G: return None
        if t<TR1: x=lerp(2560,2300,(t-G)/float(TR1-G));return x,f,1.,-x/34.,0
        x=lerp(2300,2252,clamp((t-TR1)/12.)) if t<LEG else 2252-26*(t-LEG);return x,f,1.,-x/34.,0
    if t<I_: u=clamp((t-H_)/float(IN1+4-H_));return lerp(2190,GX0-10,u),lerp(f,LINE-20,u),lerp(1.,S0L,u),-u*14,0
    if t<J:
        if t<HDF+8: return 2240.,f,1.,0.,0
        u=clamp((t-HDF-8)/float(IN2+3-HDF-8));return lerp(2240,GX0+10,u),lerp(f,LINE-20,u),lerp(1.,S0L,u),-u*14,0
    if t<L: return 1660.,f,1.,0.,0
    if t<M:
        if t<LNDK: 
            if t<TRP: x=lerp(1560,1760,(t-L)/float(TRP-L));return x+50,f,1.,x/34.,0
            u=(t-TRP)/float(LNDK-TRP);a=-pi/2+2*pi*u+pi*.5;cx=lerp(1790,1960,u);return cx+210*cos(a),FY-190+176*sin(a)-60*sin(pi*u),1.,t*.4,0
        if t<LNDK+3: return 2000.,f,1.,0.,0
        if t<CL2: u=(t-LNDK-3)/float(CL2-LNDK-3);return lerp(2000,GX0,u),lerp(f,LINE-200,u)-90*sin(pi*u),lerp(1.,S0L,u),t*.6,1 if u>.75 else 0
        u=min(1.3,(t-CL2)/7.);return lerp(GX0,1500,u),lerp(LINE-200,FY-900,u),lerp(S0L,2.2,u),t,0
    if t<N:
        if t<HEEL: return 1846.,f,1.,0.,0
        if t<CL3: u=(t-HEEL)/float(CL3-HEEL);return lerp(1846,GX0,u),lerp(f,LINE-220,u)-420*sin(pi*u),lerp(1.,S0L,u),t*.6,1 if u>.75 else 0
        u=min(1.4,(t-CL3)/7.);return lerp(GX0,2500,u),lerp(LINE-220,FY-900,u),lerp(S0L,2.2,u),t,0
    if t<O:
        if t<BOOT: return 1790.,f,1.,0.,0
        Hh=lambda n:FY-306*SKS[n]['h']-60;x,y=trk(t,((BOOT,1790,f,0),(PI1,2260,Hh('lang'),0),(PI2,2470,Hh('kurz'),70),(PI3,2690,Hh('dame'),90)))
        if t<PI3: return x,y,1.,t,0
        if t<CL4: u=(t-PI3)/float(CL4-PI3);return lerp(2690,GX0,u),lerp(Hh('dame'),LINE-240,u)-260*sin(pi*u),lerp(1.,S0L,u),-t*.6,1 if u>.75 else 0
        u=min(1.4,(t-CL4)/7.);return lerp(GX0,1700,u),lerp(LINE-240,-500,u),lerp(S0L,1.4,u),t,0
    if t<P: return None
    if t<Q: 
        if t<ME_-6: u=clamp((t-P)/6.);return lerp(1620,1590,u),f,1.,0.,0
        return 1590.,f,1.,0.,0
    if t<S: 
        if t<CHIN: return 1990.,f,1.,0.,0
        u=clamp((t-CHIN)/10.);return 1990+46*u,f-26*sin(pi*u),1.,u*1.4,0
    if t<U:
        u=clamp((t-S)/float(STOP-S));v=1-(1-u)**1.6;p=(lerp(2036,GX0-20,v),lerp(f,LINE+14-20,v),lerp(1.,S0L,v),v*9)
        if t<INH: return (*p,0)
        w=EASE['soft'](clamp((t-INH-6)/float(INK-INH-4)));tr=(1.6*sin(t*2.7) if INH<=t<INH+8 else 0);return p[0]+tr+8*w,p[1]-44*w,S0L*(1-.06*w),9+w*2,0
    if t<V:
        if t<SQ: return 1990.,f+0,1.,0.,0
        u=clamp((t-SQ)/float(IN2K+2-SQ));y=lerp(f,LINE-24,u)-60*abs(sin(u*pi*2.5))*(1-u);return lerp(2040,GX0,u)+90*sin(pi*u),y,lerp(1.,S0L,u),u*16,0
    if t<X:
        if t<BUTT: u=(t-V)/float(BUTT-V);return lerp(1450,1985,u),f-130*sin(pi*u)-60*u,1.,t*.4,0
        u=clamp((t-BUTT)/float(IN3K+2-BUTT));y=lerp(f-60,LINE-24,u)-90*abs(sin(u*pi*3+.6))*(1-u);return lerp(1985,GX0,u),y,lerp(1.,S0L,u),-u*12,0
    return None
# ------------------------------------------------------------------ Tona
N_=dict(hl=(-36.,-112.),hr=(38.,-112.));TS_=dict(shoe=True)
def run_(w,t,x0,x1,a,b,step=5.,y=FY,**k):
    u=clamp((t-a)/float(b-a));d=1 if x1>x0 else -1;ph=(t-a)/step;q=sprint(w,ph,**k);q.update(at=(lerp(x0,x1,u),y),face=d);return q
def ton(t):
    b=lambda x,**k:dict(at=(x,FY),**k)
    if t<C:
        x=1500.
        KT=Ch((B,P_('tona',p=(0,60),c=(0,60),h=(0,60),**{**b(x),**dict(yaw=.2,sq=.8,m=ME(16,.6,-.6,0,1),fl=(-40.,0.,0.),fr=(46.,0.,0.),hl=(-60.,-60.),hr=(64.,-60.),kl='offen',kr='offen'),**eyes(1.)}),1,'hold'),(LND+9,P_('tona',**{**b(x),**N_,**dict(yaw=.5,m=ME(12,0,.6),brow=.6),**eyes(.05,.9,.3)}),8,'pop'),
         (SEEW,P_('tona',**{**b(x),**N_,**dict(yaw=.5,nod=-.3,m=ME(10,.1,-.2),brow=.6),**eyes(.0,.7,-.4)}),6,'soft'),(CRN,P_('tona',c=(-6,-2),h=(-14,0),**{**b(x),**dict(yaw=.3,nod=-1.,tilt=-.16,m=ME(12,.6,-.6),brow=1.2,hl=(-46.,-124.),hr=(50.,-128.),kl='offen',kr='offen'),**eyes(-.3,.3,-1.,.7)}),9,'soft'),
         (HUP+3,P_('tona',c=(-12,4),h=(-22,6),**{**b(x),**dict(yaw=.4,nod=-.9,tilt=-.2,m=ME(14,.8,-.9,0,1),brow=1.4,hl=(-70.,-170.),hr=(74.,-176.),kl='offen',kr='offen',bl=-1,br=1),**eyes(-.4,.4,-1.,.55)}),4,'pop'))
        return act('tona',KT,t)
    if t<E_:
        if t<N1+6: return run_('tona',t,1150,1660,C,N1+6,4.6,yaw=.7,m=ME(16,.4,1.,0,1),brow=-.1,cheek=1.,**eyes(.1,.8,.5))
        if t<N2+4: # round the lady, back to front
            u=(t-N1-6)/float(N2-N1-2);q=run_('tona',t,1660,1880,N1+6,N2+4,4.6,yaw=.7*cos(u*2*pi),m=ME(16,.4,1.,0,1),cheek=1.,wind=-1.2,**eyes(.1,.6*cos(u*2*pi),.3));q['at']=(q['at'][0],FY-30*sin(pi*u));return q
        KT=Ch((N2+4,P_('tona',**{**b(1900),**dict(yaw=.5,m=ME(16,.4,1.,0,1),cheek=1.,hl=(-70.,-150.),hr=(70.,-150.),kl='offen',kr='offen',bl=-1,br=1),**eyes(.0,.8,.6)}),1,'hold'),(N3-1,P_('tona',p=(6,-4),c=(18,4),h=(26,4),**{**b(1900),**dict(yaw=.4,nod=.3,m=ME(16,.4,1.,0,1),cheek=1.,hl=(-70.,-160.),hr=(80.,-190.),kl='offen',kr='offen',bl=-1,br=1,fl=(-10.,0.,0.),fr=(52.,-64.,-.8),toes=1.),**eyes(.0,.7,.6)}),5,'pop'),
         (N3+4,P_('tona',c=(-4,0),h=(-8,0),**{**b(1900),**dict(yaw=.2,nod=-.7,m=ME(17,.5,1.,0,1),cheek=1.,hl=(-76.,-190.),hr=(76.,-190.),kl='offen',kr='offen',bl=-1,br=1,brow=.9),**eyes(.0,.2,-.9)}),6,'soft'))
        return act('tona',KT,t)
    if t<F_:
        KT=Ch((E_,P_('tona',p=(-6,0),c=(-20,4),h=(-32,4),**{**b(1880),**dict(yaw=.6,m=ME(16,.4,1.,0,1),cheek=1.,hl=(-86.,-190.),hr=(60.,-180.),kl='offen',kr='offen',bl=-1,br=1,fl=(-8.,0.,0.),fr=(-66.,-60.,1.2),wind=.6),**eyes(.1,.8,.2)}),1,'hold'),(SHT-1,P_('tona',p=(6,-6),c=(-8,-6),h=(-14,-4),**{**b(1880),**dict(yaw=.5,m=ME(18,.7,1.,0,1),cheek=1.,hl=(-86.,-160.),hr=(-30.,-200.),kl='offen',kr='offen',bl=-1,br=1,fl=(-6.,0.,0.),fr=(74.,-86.,-1.1),wind=-.8),**eyes(.0,.6,-.4)}),3,'snap'),
         (SHT+5,P_('tona',c=(0,-6),h=(0,-8),**{**b(1880),**dict(yaw=.25,nod=-.5,m=ME(20,.8,1.1,0,1),cheek=1.,brow=1.,hl=(-70.,-236.),hr=(70.,-236.),kl='faust',kr='faust',bl=-1,br=1),**eyes(.0,.3,-.7)}),6,'pop'),(CL1,P_('tona',c=(-14,6),h=(-28,12),**{**b(1880),**dict(yaw=-.2,tilt=-.2,m=ME(16,.7,-1.,0,1),brow=1.3,hl=(-84.,-180.),hr=(60.,-196.),kl='offen',kr='offen',bl=-1,br=1,wind=1.4),**eyes(1.)}),3,'pop'),
         (CL1+7,P_('tona',**{**b(1880),**N_,**dict(yaw=.1,nod=-.3,m=ME(10,.25,-.6),brow=1.1,wind=.3),**eyes(-.3,.2,-.8,.6)}),6,'pop'),(HEAD+4,P_('tona',**{**b(1880),**N_,**dict(yaw=-.6,m=ME(12,0,-.8),brow=.8),**eyes(-.1,-.9,.3,.8)}),6,'soft'))
        return act('tona',KT,t)
    if t<L:
        if t<K: return act('tona',Ch((G,P_('tona',**{**b(1500),**N_,**dict(yaw=.6,m=ME(10,0,-.4),brow=.4),**eyes(.2,.9,.2)}),1,'hold'),(TR2,P_('tona',**{**b(1500),**N_,**dict(yaw=.6,m=ME(12,.2,-.2),brow=1.),**eyes(-.1,.9,.3,.8)}),6,'soft'),(IN1+4,P_('tona',**{**b(1500),**dict(yaw=.5,m=ME(14,.8,-.7),brow=1.3,hl=(-60.,-140.),hr=(64.,-140.),kl='offen',kr='offen'),**eyes(-.4,.7,-.3,.6)}),5,'pop'),(IN2,P_('tona',c=(6,-2),h=(12,-2),**{**b(1500),**dict(yaw=.6,m=ME(16,.9,-1.,0,1),brow=-.2,ang=.8,hl=(-40.,-120.),hr=(100.,-196.),kr='zeig',ar=-.3,br=1),**eyes(.1,.9,-.2,.7)}),5,'pop')),t)
        return act('tona',Ch((K,P_('tona',**{**b(1500),**dict(yaw=.4,m=ME(10,0,-.5,.4),brow=(-.1,.8),hl=(10.,-150.),kl='griff',al=.2,hr=(16.,-216.),kr='griff',ar=-2.,br=1),**eyes(.25,.7,-.6)}),1,'hold'),(K+9,P_('tona',**{**b(1500),**dict(yaw=.55,m=ME(10,0,-.5,-.4),brow=(.8,-.1),hl=(10.,-150.),kl='griff',al=.2,hr=(16.,-216.),kr='griff',ar=-2.,br=1),**eyes(.25,.9,.4)}),5,'soft'),
            (IDEA,P_('tona',c=(0,-6),h=(0,-10),**{**b(1500),**dict(yaw=.1,m=ME(18,.3,1.1,0,1),brow=1.1,cheek=1.,hl=(-34.,-112.),hr=(98.,-246.),kr='zeig',ar=-pi/2+.2,br=1,toes=1.,sq=1.04),**eyes(-.3,.0,.0,.8)}),4,'pop')),t)
    if t<M:
        if t<TRP:   # the worst walk of her life
            u=(t-L)/float(TRP-L);x=lerp(1510,1720,u);w=sin(t*.9);return P_('tona',at=(x,FY),yaw=.6,tilt=.16*w,m=ME(15,0,.9),brow=(1.2,.2),cheek=1.,p=(0,-6*abs(w)),c=(-14,0),h=(-22+10*w,2),hl=(-96.,-150.+30*w),hr=(90.,-150.-30*w),kl='offen',kr='offen',bl=-1,br=1,fl=(-22-28*w,-24*max(0,w),.2),fr=(22+28*w,-24*max(0,-w),-.2),**eyes(.1,.95,-.6))
        if t<LNDK:  # that was meant to be a fall
            u=(t-TRP)/float(LNDK-TRP);return dict(P_('tona',at=(lerp(1730,1950,u),FY),yaw=.4,m=ME(16,.8,-.4,0,1),brow=1.4,hl=(-66.,-236.),hr=(66.,-236.),kl='offen',kr='offen',bl=-1,br=1,fl=(-72.,-30.,.5),fr=(72.,-30.,-.5),**eyes(-.4,.0,-.3,.55)),spin=360.*u)
        KT=Ch((LNDK,P_('tona',p=(0,12),c=(4,8),h=(6,10),**{**b(1950),**dict(yaw=.0,sq=.92,m=ME(18,.5,.2,0,1),brow=1.4,hl=(-84.,-232.),hr=(84.,-232.),kl='offen',kr='offen',bl=-1,br=1,fl=(-10.,0.,0.),fr=(26.,-52.,-.9),toes=1.),**eyes(-.4,.0,.6,.6)}),1,'hold'),(LNDK+4,P_('tona',p=(4,-4),c=(2,-6),h=(0,-8),**{**b(1950),**dict(yaw=.2,m=ME(14,.3,-.6),brow=1.4,hl=(-84.,-222.),hr=(84.,-222.),kl='offen',kr='offen',bl=-1,br=1,fl=(-8.,0.,0.),fr=(64.,-40.,-.6),toes=1.),**eyes(-.4,.4,.4,.6)}),4,'pop'),
         (CL2-1,P_('tona',c=(-16,6),h=(-30,10),**{**b(1950),**dict(yaw=-.3,tilt=-.2,m=ME(16,.7,-1.,0,1),brow=1.2,hl=(-90.,-170.),hr=(50.,-190.),kl='offen',kr='offen',bl=-1,br=1,wind=1.4),**eyes(1.)}),4,'pop'))
        return act('tona',KT,t)
    if t<N:
        KT=Ch((M,P_('tona',**{**b(1890),**dict(face=1,yaw=-.7,m=ME(12,0,.8),brow=.7,cheek=1.,hl=(-30.,-226.),hr=(20.,-228.),kl='flach',kr='flach',al=-.4,ar=-2.7,bl=-1,br=1),**eyes(1.)}),1,'hold'),(HEEL-5,P_('tona',p=(-6,4),c=(-24,10),h=(-40,14),**{**b(1890),**dict(yaw=-.7,m=ME(12,0,.8),brow=.7,cheek=1.,hl=(-70.,-230.),hr=(-10.,-240.),kl='flach',kr='flach',al=.2,ar=-2.7,bl=-1,br=1,fl=(-40.,0.,0.),fr=(-10.,-30.,.4)),**eyes(1.)}),6,'soft'),
         (HEEL,P_('tona',p=(-14,-8),c=(-46,20),h=(-78,34),**{**b(1890),**dict(yaw=-.7,tilt=-.2,m=ME(16,.4,.6,0,1),brow=1.,cheek=1.,hl=(-120.,-150.),hr=(20.,-200.),kl='offen',kr='offen',bl=-1,br=1,fl=(-30.,0.,0.),fr=(58.,-150.,1.6),wind=-1.,toes=1.),**eyes(1.)}),3,'snap'),
         (HEEL+6,P_('tona',**{**b(1890),**dict(yaw=.4,nod=-.6,m=ME(12,.4,-.6),brow=1.2,hl=(-50.,-140.),hr=(54.,-150.),kl='offen',kr='offen'),**eyes(-.3,.4,-.9,.6)}),5,'pop'),(CL3-1,P_('tona',c=(-16,6),h=(-30,10),**{**b(1890),**dict(yaw=-.3,tilt=-.2,m=ME(16,.7,-1.,0,1),brow=.9,ang=.6,hl=(-90.,-170.),hr=(50.,-190.),kl='faust',kr='faust',bl=-1,br=1,wind=1.4),**eyes(1.)}),4,'pop'))
        return act('tona',KT,t)
    if t<O:
        KT=Ch((N,P_('tona',p=(-6,0),c=(-22,4),h=(-36,6),**{**b(1730),**dict(yaw=.7,m=ME(18,.7,-1.,0,1),brow=-.5,ang=1.,hl=(-90.,-200.),hr=(60.,-190.),kl='faust',kr='faust',bl=-1,br=1,fl=(-8.,0.,0.),fr=(-68.,-64.,1.2)),**eyes(.2,.9,.0,.7)}),1,'hold'),(BOOT-1,P_('tona',p=(8,-8),c=(-8,-8),h=(-14,-4),**{**b(1730),**dict(yaw=.7,m=ME(20,1.,-1.,0,1),brow=-.5,ang=1.,hl=(-90.,-150.),hr=(-34.,-196.),kl='faust',kr='faust',bl=-1,br=1,fl=(-6.,0.,0.),fr=(78.,-100.,-1.1),wind=-1.),**eyes(.2,.9,.0,.7)}),3,'snap'),
         (BOOT+5,P_('tona',**{**b(1730),**dict(yaw=.7,nod=-.3,m=ME(12,.0,-.7),brow=-.2,ang=.7,hl=(-30.,-116.),hr=(34.,-116.),kl='faust',kr='faust'),**eyes(.2,.9,-.5,.8)}),6,'soft'),(PI2+2,P_('tona',**{**b(1730),**dict(yaw=.6,nod=-.6,m=ME(14,.5,-.6),brow=1.2,hl=(-60.,-150.),hr=(70.,-170.),kl='offen',kr='offen'),**eyes(-.3,.8,-.9,.6)}),5,'pop'),(PI3+5,P_('tona',**{**b(1730),**dict(yaw=.2,nod=-.6,m=ME(18,1.,-.9,0,1),brow=1.3,hl=(-40.,-250.),hr=(46.,-250.),kl='offen',kr='offen',bl=-1,br=1),**eyes(-.4,.4,-.9,.5)}),5,'pop'),
         (CL4,P_('tona',c=(0,6),h=(0,16),**{**b(1730),**dict(yaw=.0,nod=.4,m=ME(16,.6,-1.,0,1),brow=.8,ang=-.6,hl=(-54.,-250.),hr=(54.,-250.),kl='griff',kr='griff',al=-.6,ar=-2.5,bl=-1,br=1,wind=1.3),**eyes(1.)}),4,'pop'))
        return act('tona',KT,t)
    if t<P:
        SITT=dict(p=(0,86),c=(0,88),h=(0,92),fl=(-40.,-4.,-.4),fr=(74.,-4.,-.4),kn=-1.);x=1640
        KT=Ch((O,P_('tona',**{**b(x),**dict(yaw=.0,nod=.4,m=ME(12,0,-1.),brow=.4,ang=-.7),**N_,**eyes(.5,.0,.7)}),1,'hold'),(SIT_,P_('tona',**{**b(x),**SITT,**dict(yaw=.0,nod=.5,m=ME(12,0,-1.),brow=.3,ang=-.7,hl=(-36.,-126.),hr=(36.,-126.),kl='faust',kr='faust',al=-1.2,ar=-1.9,bl=1,br=-1),**eyes(.5,.0,.7)}),7,'fall'),
         (TURN,P_('tona',**{**b(x),**SITT,**dict(yaw=-.5,nod=.2,m=ME(11,0,-.4),brow=(.2,.9),hl=(-36.,-126.),hr=(36.,-126.),kl='faust',kr='faust',al=-1.2,ar=-1.9,bl=1,br=-1),**eyes(.3,-.95,.1)}),7,'soft'),(POPB+3,P_('tona',**{**b(x),**{**SITT,**dict(p=(0,82),c=(-2,74),h=(-6,74))},**dict(yaw=-.7,nod=.0,m=ME(20,.2,1.2,0,1),brow=1.1,cheek=1.,hl=(-56.,-96.),hr=(52.,-60.),kl='offen',kr='offen'),**eyes(-.2,-.95,.0,.9)}),5,'pop'))
        return act('tona',KT,t)
    if t<S:
        if t<Q:
            x=1720;nd=.5*abs(sin((t-NODS)*.75)) if NODS<=t<Q-3 else 0.
            return act('tona',Ch((P,P_('tona',c=(-14,30),h=(-34,42),**{**b(x),**dict(yaw=-.7,nod=.4,m=ME(20,.3,1.1,0,1),cheek=1.,brow=1.,hl=(-112.,-60.),hr=(20.,-90.),kl='flach',kr='griff',al=2.8,bl=-1),**eyes(.0,-.9,.5)}),1,'hold'),(ME_-2,P_('tona',**{**b(x),**dict(yaw=-.7,m=ME(21,.3,1.2,0,1),cheek=1.,brow=1.,hl=(-24.,-170.),hr=(16.,-170.),kl='griff',kr='griff',al=-.4,ar=-2.7),**eyes(-.1,-.9,.1)}),6,'pop'),(NODS,lambda s:P_('tona',h=(0,14*abs(sin((s-NODS)*.75))),**{**b(x),**dict(yaw=-.7,nod=.7*abs(sin((s-NODS)*.75)),m=ME(22,.5,1.2,0,1),cheek=1.,brow=1.1,hl=(-24.,-170.),hr=(16.,-170.),kl='griff',kr='griff',al=-.4,ar=-2.7),**eyes(.0,-.9,.1)}),3,'soft')),t)
        return act('tona',Ch((Q,P_('tona',**{**b(1240),**dict(yaw=.6,m=ME(16,.0,.9),cheek=1.,brow=1.,hl=(-6.,-196.),hr=(22.,-194.),kl='griff',kr='griff',al=-1.,ar=-2.2,bl=1,br=-1),**eyes(.0,.9,.1)}),1,'hold'),(GUM,P_('tona',**{**b(1240),**dict(yaw=.6,m=ME(16,.7,.2,0,1),brow=1.3,hl=(-6.,-190.),hr=(26.,-190.),kl='offen',kr='offen',al=-1.,ar=-2.2),**eyes(-.3,.9,.1,.7)}),5,'pop'),(SNP,P_('tona',**{**b(1240),**dict(yaw=.6,m=ME(12,.2,-.8,0,1),brow=.9,hl=(-6.,-220.),hr=(26.,-220.),kl='griff',kr='griff',al=-1.,ar=-2.2,bl=1,br=-1),**eyes(1.)}),4,'pop'),(CHIN+3,P_('tona',**{**b(1240),**dict(yaw=.6,m=ME(16,.5,.8,0,1),brow=1.2,hl=(-6.,-190.),hr=(26.,-190.),kl='griff',kr='griff',al=-1.,ar=-2.2),**eyes(-.2,.9,.3)}),5,'pop')),t)
    if t<X:
        x=1560.;ln_=EASE['soft'](clamp((t-STOP)/14.))
        KT=Ch((S,P_('tona',**{**b(x),**dict(yaw=.5,m=ME(13,.1,.1),brow=1.,hl=(-6.,-190.),hr=(26.,-190.),kl='griff',kr='griff',al=-1.,ar=-2.2),**eyes(.0,.8,-.1)}),1,'hold'),(T0,P_('tona',p=(10,0),c=(30,6),h=(56,14),**{**b(x),**dict(yaw=.7,m=ME(9,.3,-.2),brow=1.2,hl=(16.,-120.),hr=(56.,-110.),kl='offen',kr='offen',fl=(-34.,0.,0.),fr=(34.,0.,0.)),**eyes(-.2,.95,.0,.8)}),9,'soft'),
         (INK,P_('tona',c=(0,-14),h=(0,-20),**{**dict(b(x),at=(x,FY-26)),**dict(yaw=.4,m=ME(21,.9,1.2,0,1),brow=1.1,cheek=1.,hl=(-60.,-262.),hr=(60.,-262.),kl='faust',kr='faust',bl=-1,br=1,fl=(-24.,-20.,.4),fr=(24.,-26.,.4)),**eyes(-.1,.5,-.2)}),4,'pop'),(U,P_('tona',**{**b(1440),**dict(yaw=.5,m=ME(20,.6,1.2,0,1),brow=1.,cheek=1.,hl=(-40.,-140.),hr=(50.,-150.),kl='faust',kr='faust'),**eyes(.0,.9,.1)}),1,'hold'),
         (IN2K,P_('tona',c=(0,-8),h=(0,-12),**{**b(1440),**dict(yaw=.4,m=ME(21,.9,1.2,0,1),brow=1.1,cheek=1.,hl=(-60.,-256.),hr=(60.,-256.),kl='faust',kr='faust',bl=-1,br=1),**eyes(-.1,.5,-.2)}),4,'pop'),(V,P_('tona',c=(-6,0),h=(-10,0),**{**b(1400),**dict(yaw=.6,m=ME(18,.4,1.,0,1),cheek=1.,hl=(-70.,-150.),hr=(40.,-170.),kl='offen',kr='offen',fr=(56.,-40.,-.7),fl=(-8.,0.,0.)),**eyes(.0,.9,.1)}),1,'hold'),(V+8,P_('tona',**{**b(1400),**dict(yaw=.6,m=ME(16,.3,.8,0,1),brow=1.,hl=(-6.,-190.),hr=(26.,-190.),kl='griff',kr='griff',al=-1.,ar=-2.2),**eyes(.0,.9,.1)}),5,'soft'))
        return act('tona',KT,t)
    if t<A2:
        if t<Y:
            KT=Ch((X,P_('tona',c=(6,-10),h=(10,-14),**{**b(1560),**dict(yaw=.4,m=ME(22,.8,1.2,0,1),cheek=1.,happy=1,hl=(-66.,-250.),hr=(92.,-150.),kl='faust',kr='griff',bl=-1,br=1,ar=.1),**eyes(1.)}),1,'hold'),(LUP+6,P_('tona',**{**b(1560),**dict(yaw=.5,m=ME(12,0,.0),brow=.7,hl=(-36.,-112.),hr=(60.,-130.),kr='offen'),**eyes(.0,.9,.1)}),7,'soft'),(WLK+6,P_('tona',**{**b(1560),**N_,**dict(yaw=.6,m=ME(10,0,-.4),brow=.8,ang=-.4),**eyes(.05,.9,-.1)}),7,'soft'))
            return act('tona',KT,t)
        return None
    if t<D2:
        if t<B2:
            KT=Ch((A2,P_('tona',**{**b(1480),**N_,**dict(yaw=.6,m=ME(14,0,.7),brow=.6,cheek=1.),**eyes(.1,.8,-.3)}),1,'hold'),(TSEE-6,P_('tona',**{**b(1480),**N_,**dict(yaw=.5,nod=-.5,m=ME(11,.0,.0),brow=.9),**eyes(-.1,.6,-.9,.9)}),6,'soft'),(TSEE,P_('tona',c=(0,-6),h=(0,-10),**{**b(1480),**dict(yaw=.5,nod=-.3,m=ME(22,1.2,-1.,0,1),brow=1.6,hl=(-60.,-240.),hr=(66.,-240.),kl='offen',kr='offen',bl=-1,br=1,wind=.6,sq=1.08,eye=1.15),**{k:v for k,v in eyes(-.5,.5,-.7,.42).items() if k!='eye'}}),4,'pop'))
            return act('tona',KT,t)
        if t<CL5-1: return run_('tona',t,1240,1640,B2,CL5+4,4.,yaw=.8,m=ME(20,1.2,-1.,0,1),brow=1.4,lean=34.,**eyes(-.3,.9,-.1,.5))
        KT=Ch((CL5-1,P_('tona',c=(-20,8),h=(-40,14),**{**b(1620),**dict(yaw=.2,tilt=-.25,m=ME(18,.8,-1.,0,1),brow=1.4,hl=(-96.,-190.),hr=(40.,-220.),kl='offen',kr='offen',bl=-1,br=1,wind=1.6,fl=(-30.,0.,0.),fr=(30.,-20.,.3)),**eyes(1.)}),2,'snap'),(C2,P_('tona',**{**b(1620),**dict(yaw=.5,m=ME(12,.3,-.8),brow=1.4,hl=(-14.,-196.),hr=(18.,-196.),kl='offen',kr='offen',al=-.9,ar=-2.2),**eyes(-.4,.7,-.2,.5)}),6,'pop'),(THIN+4,P_('tona',**{**b(1620),**dict(yaw=.5,m=ME(14,.8,-.9),brow=1.5,hl=(-14.,-196.),hr=(18.,-196.),kl='offen',kr='offen',al=-.9,ar=-2.2),**eyes(-.5,.7,-.3,.45)}),5,'pop'),
         (CATCH-16,lambda s:dict(run_('tona',s,1620,1900,CATCH-16,CATCH-2,4.4,yaw=.6,nod=-.5,m=ME(14,.6,-.4),brow=1.2,**eyes(-.2,.5,-.8,.7))),2,'soft'),(CATCH-2,P_('tona',p=(0,10),c=(6,10),h=(6,12),**{**b(1900),**dict(yaw=.4,nod=.1,m=ME(12,.5,-.4),brow=1.2,hl=(44.,-176.),hr=(110.,-176.),kl='platt',kr='platt',al=-.3,ar=-.3,bl=1,br=1),**eyes(-.2,.6,-.2,.7)}),3,'pop'))
        return act('tona',KT,t)
    if t<E2:
        x=1930.;bl_=max([0.]+[1-abs(t-f)/6. for f in(BL1,BL2,BL3) if abs(t-f)<6]);inn=max([0.]+[1-abs(t-f+7)/5. for f in(BL1,BL2,BL3) if abs(t-f+7)<5])
        if t<FULL: return act('tona',Ch((D2,P_('tona',**{**b(x),**dict(yaw=.6,m=ME(9,.2,-.4),brow=1.,hl=(40.,-150.),hr=(86.,-206.),kl='griff',kr='griff',bl=1,br=1),**eyes(-.1,.9,.1)}),1,'hold'),(BL1-7,lambda s:P_('tona',c=(-8*inn+4*bl_,-6*inn),h=(-14*inn+16*bl_,-8*inn+4*bl_),**{**b(x),**dict(yaw=.75,nod=.1,m=ME(8,.55 if inn>.1 else .15,-.2,.6),cheek=.6+.4*bl_,brow=.9+.4*inn,hl=(40.,-150.),hr=(82.,-222.),kl='griff',kr='griff',ar=-.3,bl=1,br=1),**eyes(.0 if bl_<.4 else 1.,.9,.1)}),4,'soft')),t)
        return act('tona',Ch((FULL,P_('tona',c=(-10,-2),h=(-18,-4),**{**b(x),**dict(yaw=.6,m=ME(21,.6,1.2,0,1),cheek=1.,brow=1.1,hl=(-50.,-150.),hr=(64.,-170.),kl='offen',kr='offen'),**eyes(-.1,.9,.0)}),4,'pop')),t)
    # nobody move
    x=1660.
    KT=Ch((E2,P_('tona',**{**b(x),**N_,**dict(yaw=.5,m=ME(18,.4,1.,0,1),cheek=1.,brow=.8),**eyes(.05,.9,-.1)}),1,'hold'),(NO-5,P_('tona',**{**b(x),**N_,**dict(yaw=.4,nod=-.4,m=ME(12,.3,-.5),brow=1.2),**eyes(-.3,.4,-.9,.7)}),3,'pop'),(NO,P_('tona',c=(8,-8),h=(12,-10),**{**dict(b(x),at=(x+40,FY-10)),**dict(yaw=.3,nod=-.4,m=ME(22,1.2,-1.,0,1),brow=1.4,hl=(-84.,-244.),hr=(92.,-244.),kl='offen',kr='offen',bl=-1,br=1,fl=(-50.,0.,0.),fr=(56.,0.,0.)),**eyes(-.4,.3,-.8,.5)}),4,'pop'),(TP1+2,P_('tona',c=(6,-4),h=(8,-6),**{**dict(b(x),at=(x+40,FY)),**dict(yaw=.3,nod=-.4,m=ME(14,.3,-.7),brow=1.3,hl=(-84.,-236.),hr=(92.,-236.),kl='offen',kr='offen',bl=-1,br=1,fl=(-50.,0.,0.),fr=(56.,0.,0.)),**eyes(-.3,.3,-.9,.6)}),8,'soft'),(BW2-2,P_('tona',**{**dict(b(x),at=(x+40,FY)),**dict(yaw=.4,m=ME(16,0,.9),cheek=1.,brow=.6,hl=(-50.,-150.),hr=(56.,-150.)),**eyes(.1,.6,-.3)}),8,'soft'))
    return act('tona',KT,t)
# ------------------------------------------------------------------ Goyo
def goy(t):
    b=lambda x,**k:dict(at=(x,FY),**k);R0=dict(hl=(-60.,-76.),hr=(60.,-76.))
    if t<C:
        x=1290.;KG=Ch((B,P_('goyo',p=(0,44),c=(0,46),h=(0,50),**{**b(x),**dict(yaw=.2,sq=.8,m=ME(20,.7,-.8,0,1),hl=(-80.,-40.),hr=(80.,-40.),kl='offen',kr='offen',fl=(-50.,0.,0.),fr=(50.,0.,0.),hat=1.),**eyes(1.)}),1,'hold'),(LND+12,P_('goyo',**{**b(x),**R0,**dict(yaw=.4,m=ME(12,0,-.2),brow=.3,chew=1.),**eyes(.2,.8,.2)}),8,'pop'),(CRN+4,P_('goyo',c=(-4,-2),h=(-8,-2),**{**b(x),**R0,**dict(yaw=.4,nod=-1.,tilt=-.14,m=ME(12,.5,-.4),brow=1.2),**eyes(-.2,.4,-1.,.7)}),9,'soft'),(HUP+4,P_('goyo',c=(-8,4),h=(-16,6),**{**b(x),**dict(yaw=.4,nod=-.9,m=ME(16,.8,-.9,0,1),brow=1.4,hl=(-80.,-150.),hr=(84.,-150.),kl='offen',kr='offen',hat=1.),**eyes(-.4,.4,-1.,.5)}),4,'pop'))
        return act('goyo',KG,t)
    if E_<=t<F_:
        x=1470.;KG=Ch((E_,P_('goyo',**{**b(x),**R0,**dict(yaw=.5,m=ME(12,0,.2),chew=1.,brow=.2),**eyes(.3,.8,-.1)}),1,'hold'),(CL1,P_('goyo',c=(-10,4),h=(-18,6),**{**b(x),**dict(yaw=.0,tilt=-.12,m=ME(16,.6,-1.,0,1),brow=1.2,hl=(-80.,-150.),hr=(70.,-160.),kl='offen',kr='offen',hat=1.),**eyes(1.)}),3,'pop'),(CL1+7,P_('goyo',**{**b(x),**R0,**dict(yaw=.5,nod=-.7,m=ME(12,.4,-.4),brow=1.1),**eyes(-.2,.6,-1.,.7)}),6,'soft'),(HEAD,P_('goyo',p=(0,20),c=(0,28),h=(0,44),**{**b(x),**dict(yaw=.1,sq=.72,m=ME(14,.2,-1.,0,1),hl=(-80.,-110.),hr=(80.,-110.),kl='offen',kr='offen'),**eyes(1.)}),2,'snap'),(HEAD+3,P_('goyo',h=(-6,-8),**{**b(x),**R0,**dict(yaw=.0,sq=1.08,m=ME(12,.1,-.4),brow=.8,hat=1.),**eyes(.1,-.3,.0,.6)}),5,'pop'),(HEAD+11,P_('goyo',**{**b(x),**R0,**dict(yaw=.3,m=ME(11,0,-.3),brow=.2,chew=1.),**eyes(.4,.4,.0)}),8,'soft'))
        return act('goyo',KG,t)
    if G<=t<L: return act('goyo',Ch((G,P_('goyo',**{**b(1280.),**R0,**dict(yaw=.5,m=ME(12,0,.0),chew=1.),**eyes(.3,.9,.2)}),1,'hold')),t)
    if L<=t<O: return None
    if O<=t<P:
        x=1440.;bu=Ch((0,0.,1,'hold'),(O+4,1.05,POPB-O-5,'soft'),(POPB,0.,1,'hold'))(t);KG=Ch((O,P_('goyo',p=(0,60),c=(0,62),h=(0,64),**{**b(x),**dict(yaw=.35,m=ME(6,.05,0),brow=.4,fl=(-46.,-2.,-.3),fr=(64.,-2.,-.4),kn=-1.,hl=(-56.,-20.),hr=(50.,-30.)),**dict(eyes(.2,.1,.8),pr=.9)}),1,'hold'),(POPB,P_('goyo',p=(0,60),c=(0,60),h=(0,58),**{**b(x),**dict(yaw=.4,sq=1.05,m=ME(12,.3,-.4),brow=1.2,fl=(-46.,-2.,-.3),fr=(64.,-2.,-.4),kn=-1.,hl=(-72.,-60.),hr=(70.,-60.),kl='offen',kr='offen',hat=1.),**eyes(-.3,.5,.0,.6)}),3,'pop'),(POPB+5,P_('goyo',p=(0,60),c=(0,62),h=(0,64),**{**b(x),**dict(yaw=.6,m=ME(10,.1,-.3),brow=(.2,1.),fl=(-46.,-2.,-.3),fr=(64.,-2.,-.4),kn=-1.,hl=(-56.,-20.),hr=(50.,-30.)),**eyes(.0,.95,-.2,.8)}),5,'soft'))
        r=act('goyo',KG,t);r['bub']=bu;return r
    if t<P: return None
    if t<Q:
        x=1450.;return act('goyo',Ch((P,P_('goyo',**{**b(x),**R0,**dict(yaw=.5,nod=.4,m=ME(11,0,-.2),brow=.6),**eyes(.1,.6,.9)}),1,'hold'),(ME_,P_('goyo',**{**b(x),**dict(yaw=.55,m=ME(13,.4,-.3),brow=1.2,hl=(-6.,-134.),kl='zeig',al=-.7,bl=1,hr=(60.,-76.)),**eyes(-.2,.9,-.2,.7)}),5,'pop'),(ME_+9,P_('goyo',**{**b(x),**dict(yaw=.55,tilt=.1,m=ME(13,.4,-.3),brow=1.3,hl=(4.,-150.),kl='zeig',al=-1.2,bl=1,hr=(60.,-76.)),**eyes(-.2,.9,-.2,.6)}),4,'pop'),(NODS+6,P_('goyo',c=(0,-6),h=(0,-10),**{**b(x),**dict(yaw=.2,m=ME(18,0,1.),cheek=1.,brow=(1.,.5),hl=(-62.,-94.),hr=(62.,-94.),kl='griff',kr='griff',al=.6,ar=pi-.6),**eyes(.3,.3,.1)}),6,'pop')),t)
    if t<S:
        if t<R_:
            x=1560.;return act('goyo',Ch((Q,P_('goyo',**{**b(x),**R0,**dict(yaw=.6,m=ME(12,0,.0),chew=1.,brow=-.2),**eyes(.3,.9,.4)}),1,'hold'),(SPIT-5,P_('goyo',c=(-10,-2),h=(-20,-2),**{**b(x),**R0,**dict(yaw=.5,m=ME(7,.0,.0),cheek=1.,brow=.2),**eyes(.3,.7,.2)}),4,'soft'),(SPIT,P_('goyo',c=(10,4),h=(22,8),**{**b(x),**R0,**dict(yaw=.6,m=ME(7,.7,.0),brow=-.2),**eyes(.5,.8,.6)}),3,'snap'),(RUBH,lambda s:P_('goyo',**{**b(x),**dict(yaw=.6,m=ME(14,0,.8),cheek=1.,brow=(-.3,.5),hl=(16.+4*sin(s*1.6),-128.),hr=(30.-4*sin(s*1.6),-124.),kl='flach',kr='flach',al=-.5,ar=-2.5,bl=1,br=-1),**eyes(.35,.9,.3,1.,.95)}),5,'soft'),(R_-5,P_('goyo',p=(-10,6),c=(-26,8),h=(-40,8),**{**b(x),**dict(yaw=.6,m=ME(16,.3,-.4,0,1),brow=-.4,ang=.7,hl=(-90.,-160.),hr=(50.,-150.),kl='faust',kr='faust',bl=-1,br=1,fl=(-50.,0.,0.),fr=(20.,-40.,-.5)),**eyes(.2,.9,.2)}),5,'pop')),t)
        if t<GUM: return run_('goyo',t,1570,1790,R_,GUM,3.6,yaw=.7,m=ME(17,.5,-.6,0,1),brow=-.4,ang=.7,**eyes(.15,.9,.3))
        if t<SNP: # stuck
            u=EASE['out']((t-GUM)/float(SNP-GUM));return P_('goyo',p=(60*u,8*u),c=(104*u,26*u),h=(142*u,44*u),at=(1800,FY),yaw=.7,tilt=.3*u,m=ME(18,.9,-.9,0,1),brow=1.4,hl=(40+90*u,-190.),hr=(60+130*u,-170.+20*u),kl='offen',kr='offen',bl=-1,br=1,fl=(-24.,0.,0.),fr=(30+90*u,-24.-20*u,-.4),kn=None,**eyes(-.4,.9,.3,.5))
        if t<CHIN: # a flight, flat
            u=(t-SNP)/float(CHIN-SNP);return dict(P_('goyo',at=(lerp(1800,1890,u),FY-26-90*sin(pi*u)),yaw=.7,m=ME(18,.9,-.9,0,1),brow=1.4,hl=(-70.,-190.),hr=(70.,-200.),kl='offen',kr='offen',bl=-1,br=1,fl=(-40.,-14.,.6),fr=(40.,-24.,.2),**eyes(-.4,.4,-.9,.5)),spin=lerp(0,90,EASE['soft'](u)),piv=-60)
        u=(t-CHIN)/6.;return dict(P_('goyo',at=(1890,FY-26),yaw=.8,m=ME(14,.3,-1.,0,1),sq=lerp(.8,1.,EASE['pop'](clamp(u))),hl=(-70.,-190.),hr=(70.,-200.),kl='offen',kr='offen',bl=-1,br=1,fl=(-40.,-14.,.6),fr=(40.,-24.,.2),**eyes(1. if t<CHIN+5 else .1,.2,-1.,.7)),spin=90,piv=-60)
    if t<X:
        if t<U: # still down there, watching it
            return dict(P_('goyo',at=(1890,FY-26),yaw=.8,nod=-.6,m=ME(10,.2,-.2),brow=1.,hl=(-70.,-190.),hr=(70.,-200.),kl='flach',kr='flach',bl=-1,br=1,fl=(-40.,-14.,.6),fr=(40.,-24.,.2),h=(-16,-4),**eyes(-.1,-.3 if t<INK else 0.,-1.,.8)),spin=90,piv=-60)
        if t<V:
            x=1990.;return act('goyo',Ch((U,P_('goyo',**{**b(x),**R0,**dict(yaw=-.4,m=ME(12,0,.4),brow=.4),**eyes(.2,-.8,.3)}),1,'hold'),(SITB,P_('goyo',p=(0,-6),c=(-4,-8),h=(-6,-8),**{**b(x),**dict(yaw=-.3,m=ME(16,.5,-.5,0,1),brow=1.3,hl=(-80.,-170.),hr=(80.,-170.),kl='offen',kr='offen',bl=-1,br=1,fl=(-10.,-30.,-.3),fr=(24.,-8.,0.)),**eyes(-.3,.0,-.3,.6)}),4,'pop'),(SQ-1,P_('goyo',p=(0,18),c=(0,22),h=(0,28),**{**b(x),**dict(yaw=.0,sq=.86,m=ME(16,.2,-1.,0,1),brow=.9,hl=(-84.,-60.),hr=(84.,-60.),kl='offen',kr='offen',bl=1,br=-1,fl=(-60.,-10.,-.4),fr=(60.,-10.,-.4)),**eyes(1.)}),3,'fall'),(SQ+3,P_('goyo',p=(0,60),c=(0,60),h=(0,62),**{**b(x),**dict(yaw=.3,m=ME(13,.3,-.6),brow=1.2,hl=(-66.,-30.),hr=(66.,-30.),kl='offen',kr='offen',fl=(-60.,-4.,-.4),fr=(66.,-4.,-.4),kn=-1.,hat=1.),**eyes(-.2,.5,-.2,.6)}),3,'pop'),(IN2K,P_('goyo',p=(0,60),c=(0,58),h=(0,58),**{**b(x),**dict(yaw=.2,m=ME(18,.4,1.,0,1),cheek=1.,brow=1.1,hl=(-74.,-90.),hr=(74.,-90.),kl='offen',kr='offen',fl=(-60.,-4.,-.4),fr=(66.,-4.,-.4),kn=-1.),**eyes(-.1,.2,-.2)}),5,'pop')),t)
        x=2010.;CW=dict(p=(6,16),c=(26,30),h=(46,60));return act('goyo',Ch((V,P_('goyo',**{**b(x),**dict(face=1,yaw=.4,m=ME(14,.3,-.8,0,1),brow=1.1,hl=(-40.,-200.),hr=(48.,-200.),kl='offen',kr='offen',bl=-1,br=1),**eyes(.0,-.9,.0,.6)}),1,'hold'),(V+4,P_('goyo',**{**b(x),**CW,**dict(yaw=.6,nod=.5,tilt=.2,m=ME(14,.2,-1.,0,1),hl=(10.,-214.),hr=(74.,-210.),kl='griff',kr='griff',al=-.6,ar=-2.2,bl=-1,br=1,fl=(-30.,0.,0.),fr=(34.,0.,0.)),**eyes(1.)}),4,'pop'),(BUTT,P_('goyo',**{**b(x),**dict(p=(20,-6),c=(44,2),h=(62,20)),**dict(yaw=.5,nod=.1,tilt=.1,m=ME(14,1.,-.2,0,1),brow=1.5,hl=(-20.,-190.),hr=(100.,-196.),kl='offen',kr='offen',bl=-1,br=1,fl=(-24.,-20.,.5),fr=(40.,-12.,.3),hat=1.),**eyes(-.4,.3,-.2,.45)}),3,'snap'),(BUTT+7,P_('goyo',c=(4,0),h=(2,2),**{**b(x),**dict(yaw=-.5,nod=.3,m=ME(12,.2,-.5),brow=.9,hl=(-62.,-80.),hr=(20.,-66.),kl='griff',kr='griff',al=.5),**eyes(-.1,-.9,.5,.8)}),6,'soft'),(IN3K,P_('goyo',c=(0,-6),h=(0,-10),**{**b(x),**dict(yaw=-.1,m=ME(20,.7,1.1,0,1),cheek=1.,brow=1.2,hl=(-76.,-170.),hr=(76.,-170.),kl='offen',kr='offen',bl=-1,br=1),**eyes(-.2,-.2,-.2,.9)}),4,'pop')),t)
    if t<Y:
        x=1690.
        if t<WLK: return act('goyo',Ch((X,P_('goyo',c=(0,-8),h=(0,-12),**{**b(x),**dict(yaw=-.2,m=ME(21,.6,1.2,0,1),cheek=1.,happy=1,hl=(-46.,-200.),hr=(70.,-200.),kl='faust',kr='faust',bl=-1,br=1),**eyes(1.)}),1,'hold'),(TIK+4,P_('goyo',**{**b(x),**dict(yaw=.5,m=ME(18,.2,1.,0,1),cheek=1.,brow=.7,hl=(-60.,-76.),hr=(64.,-100.)),**eyes(.05,.9,.0)}),6,'soft'),(LUP,P_('goyo',**{**b(x),**R0,**dict(yaw=.3,nod=-.8,m=ME(14,.0,.7),cheek=.8,brow=.8),**eyes(.0,.3,-1.)}),7,'soft'),(LUP+9,P_('goyo',c=(0,4),h=(0,8),**{**b(x),**R0,**dict(yaw=.3,nod=-.5,m=ME(11,0,-.8),brow=.7,ang=-.7),**eyes(.2,.3,-.9)}),8,'soft')),t)
        u=clamp((t-WLK)/float(Y-WLK));q=run_('goyo',t,1690,1900,WLK,Y,8.,lean=4.,yaw=.4,nod=.3,m=ME(11,0,-.9),brow=.6,**eyes(.35,.4,.6));q.update(hl=(-58.,-78.),hr=(58.,-78.),kl='ruhe',kr='ruhe',al=None,ar=None,wind=0.,at=(q['at'][0],lerp(FY,LINE+120,u)));q['ang']=-.7;return q
    if t<OPN:
        y0=LINE+70.;x=GX0;w=.3*sin(t*1.9)
        KG=Ch((Y,P_('goyo',at=(x,y0),yaw=.0,nod=-.4,m=ME(11,0,-.9),brow=.7,ang=-.8,**{**R0,**eyes(.15,.0,-.7)}),1,'hold'),(LIP,lambda s:P_('goyo',at=(x,y0),yaw=.0,nod=-.2,m=ME(11,0,-1.+.5*sin(s*1.9)),brow=.8,ang=-.9,**{**R0,**eyes(.2,.0,-.5,1.1)}),4,'soft'),(BOW-8,P_('goyo',c=(0,-6),h=(0,-8),at=(x,y0),yaw=.0,m=ME(12,0,-.3),brow=.5,hl=(-8.,-126.),kl='flach',al=.2,bl=1,hr=(86.,-120.),kr='offen',ar=.3,br=-1,**eyes(.5,.0,.2)),6,'pop'),(BOW,P_('goyo',p=(0,6),c=(0,34),h=(0,96),at=(x,y0),yaw=.0,nod=1.6,m=ME(10,0,.2),brow=.4,hl=(-6.,-92.),kl='flach',al=.2,bl=1,hr=(104.,-140.),kr='offen',ar=-.3,br=1,**eyes(1.)),10,'soft'))
        return act('goyo',KG,t)
    if t<FULL: return None
    if t<E2:
        x=2060.;return act('goyo',Ch((FULL,P_('goyo',c=(0,-10),h=(0,-16),**{**b(x),**dict(yaw=-.1,sq=1.12,m=ME(14,.5,-.2),brow=1.4,hl=(-90.,-170.),hr=(90.,-170.),kl='offen',kr='offen',bl=-1,br=1,hat=1.),**eyes(-.4,.0,.0,.5)}),1,'hold'),(FULL+6,P_('goyo',**{**b(x),**dict(yaw=-.4,m=ME(20,.3,1.2,0,1),cheek=1.,brow=.9,hl=(-8.,-110.),kl='flach',al=.2,hr=(62.,-90.)),**eyes(.0,-.6,.1)}),6,'pop')),t)
    x=GX0;y=LINE+44
    return act('goyo',Ch((E2,P_('goyo',at=(x,y),yaw=.0,nod=-.6,m=ME(19,.3,1.2,0,1),cheek=1.,brow=.9,**{**R0,**eyes(.0,.0,-.9)}),1,'hold'),(NO,P_('goyo',c=(0,6),h=(0,16),at=(x,y),yaw=.0,m=ME(14,.3,-1.,0,1),brow=1.,hl=(-58.,-190.),hr=(58.,-190.),kl='offen',kr='offen',bl=-1,br=1,**eyes(1.)),3,'pop'),(TP1-5,P_('goyo',c=(0,2),h=(0,6),at=(x,y),yaw=.0,nod=-.2,m=ME(12,.1,-.4),brow=(1.2,.2),hl=(-58.,-170.),hr=(58.,-170.),kl='offen',kr='offen',bl=-1,br=1,**eyes(-.2,.0,-.6,.7,0.,1.,1.)),5,'soft'),(TP2,P_('goyo',at=(x,y),yaw=.0,nod=-.3,m=ME(20,.2,1.2,0,1),cheek=1.,brow=1.,**{**R0,**eyes(.0,.0,-.8)}),6,'pop'),(BW2,P_('goyo',p=(0,4),c=(0,24),h=(0,66),at=(x,y),yaw=.0,nod=1.2,m=ME(14,0,.9),cheek=1.,brow=.4,hl=(-6.,-98.),kl='flach',al=.2,hr=(100.,-130.),kr='offen',ar=-.3,br=1,**eyes(1.)),7,'soft')),t)
# ------------------------------------------------------------------ the home team
SX=dict(lang=2230.,kurz=2450.,dame=2660.)
def sk(n,t):
    h=SKS[n]['h'];y=FY+(14 if n!='kurz' else 4);b=lambda x,**k:dict(S0,**{**dict(at=(x,y)),**k});r=srest(n);i=('lang','kurz','dame').index(n)
    up=dict(hl=(-86.*h**.5,-330.*h),hr=(86.*h**.5,-330.*h),kl='offen',kr='offen',bl=-1,br=1)
    if t<C: return b(SX[n],yaw=-.6,px=-.8,jaw=.3*abs(sin(t*.3+i)) if t>LND+20 else 0.)
    if t<E_:
        if n=='lang':
            u=clamp((t-N1+3)/5.);d=EASE['pop'](u);look=clamp((t-N1-2)/6.);return b(1580.,yaw=-.6+1.2*look,px=-.8+1.6*look,py=.7,jaw=.6*u,pel=(0.,(-132+26*d)*h),chest=(0.,(-212+34*d)*h),head=(0.,(-306+44*d)*h),fl=(-26-44*d,0,0.),fr=(26+44*d,0,0.),hl=(-70.,-120.*h),hr=(70.,-120.*h),kl='offen',kr='offen',tilt=.12*look)
        if n=='dame':
            v=clamp((t-N1-6)/12.);a=v*4*pi;return b(1800.,yaw=.9*sin(a),px=.6*sin(a),jaw=.5 if v>0 else 0.,hl=(-80.,-240.*h),hr=(80.,-240.*h),kl='offen',kr='offen',bl=-1,br=1,sad=.4 if v>=1 else 0.,tilt=.25*sin(t*.6)*(v>=1))
        v=clamp((t-N3)/6.);return b(2080.,yaw=-.5,px=-.6,py=.6-1.6*v,jaw=.9*v,head=(0,r['head'][1]-(34*sin(pi*clamp((t-N3-1)/12.)))),hl=(-60.,-140.*h),hr=(60.,-140.*h))
    if t<F_:
        c=t>=CL1;w=EASE['pop'](clamp((t-CL1)/4.))*(1-EASE['soft'](clamp((t-CL1-6)/8.)));return b(SX[n]+40,yaw=-.5+.4*w,px=-.6,py=-.5 if t<CL1+14 else 0.,jaw=.7*w,tilt=.22*w,happy=1 if t>=MORE else 0,head=(16*w,r['head'][1]),hl=(-60+30*w,-160.*h),hr=(60+40*w,-170.*h),kl='offen',kr='offen')
    if t<G:  # like always?
        q={};nd=8*abs(sin((t-NOD_)*.5)) if t>=NOD_ else 0.
        if n=='lang': q=dict(yaw=.7,px=.8,py=.3,tilt=.16,jaw=.5*abs(sin(t*.8)) if t<NOD_ else 0.,hr=(30.,-300.),kr='flach',ar=-1.9,br=1)
        if n=='dame': q=dict(yaw=-.7,px=-.8,py=.1,tilt=-.12)
        if n=='kurz': q=dict(yaw=.0 if (t//8)%2 else .5,px=-.7 if (t//8)%2 else .7,py=-.6)
        q['head']=(q.get('tilt',0)*60,r['head'][1]+nd);return b(SX[n]+(110 if n=='lang' else -100 if n=='dame' else 0),**q)
    if t<H_: # the finest pile
        TT=dict(kurz=TR1,lang=TR2,dame=TR3)[n];x1=dict(kurz=2330.,lang=2380.,dame=2430.)[n];x0=x1+dict(kurz=290.,lang=430.,dame=580.)[n]
        if t<TT:
            u=(t-G+6)/float(TT-G+6);x=lerp(x0,x1,u);ph=t*.62+i;return b(x,yaw=-.8,px=-.8,jaw=.2,pel=(0,r['pel'][1]-8*abs(sin(ph))),chest=(-14.,r['chest'][1]-8*abs(sin(ph))),head=(-26.,r['head'][1]-8*abs(sin(ph))),fl=(46*h*cos(ph),-30*h*max(0,sin(ph)),0.),fr=(-46*h*cos(ph),-30*h*max(0,-sin(ph)),0.),hl=(-60-30*cos(ph),-190.*h),hr=(40+30*cos(ph),-190.*h),kl='faust',kr='faust')
        u=clamp((t-TT)/6.);e=u*u;return dict(b(x1-40*u,yaw=-.7,px=-.3,py=-.5,jaw=.8 if u<1 else .3,**up),spin=-88*e,piv=0,lift=dict(kurz=16,lang=62,dame=110)[n]*u)
    if t<I_:
        if t<POSE:
            x1=dict(kurz=2290.,lang=2340.,dame=2390.)[n];return dict(b(x1,yaw=-.7,px=-.6,py=-.8,jaw=.25,**up),spin=-88,piv=0,lift=dict(kurz=16,lang=62,dame=110)[n])
        u=EASE['pop'](clamp((t-POSE-i*2)/6.));PO=dict(lang=dict(hl=(-110.,-330.),hr=(70.,-150.),kl='offen',kr='griff',bl=-1),kurz=dict(hl=(-80.,-210.),hr=(80.,-210.),kl='offen',kr='offen',bl=-1,br=1),dame=dict(hl=(-60.,-150.),hr=(110.,-300.),kl='griff',kr='offen',br=1))[n];return b(dict(lang=2280.,kurz=2450.,dame=2620.)[n],yaw=-.3,happy=1,jaw=.4,pel=(0.,r['pel'][1]+20*(1-u)),head=(0,r['head'][1]+40*(1-u)),fl=(-34*h,0,0),fr=(34*h,0,0),**PO)
    if t<J:
        if n=='lang':
            d=EASE['soft'](clamp((t-I_-2)/8.));q=b(2330.,yaw=-.8,px=-.8,py=.6,pel=(20*d,r['pel'][1]+10*d),chest=(-40*d,r['chest'][1]+50*d),head=(-90*d,r['head'][1]+120*d),hl=(-50.,-150.*h),hr=(20.,-140.*h),tilt=-.3*d)
            if t>=HDF: q['no']=('head',)
            return q
        return b(SX[n]+20,yaw=-.7,px=-.8,py=.5,jaw=.5 if t>=HDF else 0.,happy=1 if t>=IN2 else 0,**(up if t>=IN2 else {}))
    if t<L: return b(SX[n],yaw=-.4,happy=1,hl=(-40.,-140.*h),hr=(40.,-140.*h),kl='griff',kr='griff')
    if t<O:
        tk=dict(lang=PI1,kurz=PI2,dame=PI3)[n]
        if t>=N and t>=tk-3:
            u=clamp((t-tk)/7.);s=(1-u)*sin(u*9);return b(SX[n],yaw=-.4,px=-.4,py=-1.,jaw=.6*(1-u)+.2,head=(0,r['head'][1]+(30*(1-u) if t>=tk else 0)),tilt=.4*s,hl=(-60.,-150.*h),hr=(60.,-150.*h),kl='offen',kr='offen')
        return b(SX[n]+(0 if t>=N else 60),yaw=-.6,px=-.8,py=-.1,jaw=.3)
    if t<S: return b(SX[n]+100,yaw=-.6,px=-.8,py=.1,jaw=.7 if GUM<=t<CHIN+6 else .15)
    if t<X:
        lnn=EASE['soft'](clamp((t-STOP)/12.))*(t<INK);cv=t>=INK and t<U or t>=IN2K and t<V or t>=IN3K;return b(SX[n]+(190 if T0<=t<INK-2 else 100),yaw=-.7,px=-.8,py=0.,jaw=.3+.5*cv,pel=(-10*lnn,r['pel'][1]),chest=(-40*lnn,r['chest'][1]+8*lnn),head=(-74*lnn,r['head'][1]+18*lnn),hl=(-60.-30*cv,(-150-170*cv)*h),hr=(50.+30*cv,(-150-170*cv)*h),kl='offen',kr='offen',bl=-1 if cv else 1,br=1 if cv else -1,happy=1 if cv and t>=INK+4 else 0)
    if t<Y:
        ck=abs(sin((t-TIK)*.8)) if TIK<=t<LUP+4 else .6;return b(SX[n]+20,yaw=-.6,px=-.8,jaw=.4,happy=1 if t<LUP+4 else 0,hl=(-34-18*ck,-228.*h),hr=(-10+18*ck,-228.*h),kl='flach',kr='flach',al=-1.4,ar=-1.75,bl=1,br=-1)
    if t<E2: return b(SX[n]+60,yaw=-.7,px=-.8,py=-.2,jaw=.6 if t<FULL else .3,hl=(-40.,-290.*h) if t<FULL else None,hr=(40.,-290.*h) if t<FULL else None,kl='offen',kr='offen',bl=-1,br=1,happy=1 if t>=FULL else 0)
    g=clamp((t-NO+2)/4.);e=EASE['pop'](g);rl=EASE['soft'](clamp((t-BW2)/8.));return b(SX[n]-lerp(0,(60,120,190)[i],e),yaw=-.5+.2*e,px=-.4,py=-.9,jaw=.9*e*(1-.6*sm(STP+6,TP1,t)),happy=1 if rl>.5 else 0,hl=(-40-50*e,(-150-180*e*(1-.5*rl))*h),hr=(40+50*e,(-150-180*e*(1-.5*rl))*h),kl='offen',kr='offen',bl=-1 if e>.4 else 1,br=1 if e>.4 else -1,fl=(-18*h-20*e,0,0),fr=(18*h+20*e,0,0))
def hund(t):
    if t<C: 
        u=EASE['pop'](clamp((t-LND-3)/8.));return dict(at=(1110.,FY+10),sit=u,head=(0,20*(1-u)-(16 if t>CRN+6 else 0)),ear=.8 if t>=HUP else .1,py=-1. if t>CRN+4 else .2,px=.5,jaw=.5*(t>=HUP),tail=.3*sin(t*.4))
    if E_<=t<F_ or G<=t<L: return dict(at=(1130.,FY+10),sit=1.,px=.8,py=-.2,tail=.3*sin(t*.5),ear=.7*math.exp(-abs(t-CL1)/6.))
    if O<=t<P: return dict(at=(1260.,FY+6),sit=1.,px=.8,py=.0,tail=.3*sin(t*.5))
    if Q<=t<S: return dict(at=(1060.,FY+10),sit=1.,px=.9,tail=.4*sin(t*.6),ear=.6*(GUM<=t<CHIN+8))
    if S<=t<Y: return dict(at=(1300.,FY+10),sit=1. if t<INK else 0.,px=.9,tail=.8*sin(t*(1. if t>INK else .4)),jaw=.5*(t>INK),tongue=.7*(t>INK),happy=1 if t>INK else 0)
    if t>=E2: 
        e=EASE['pop'](clamp((t-NO+1)/4.));return dict(at=(1450+60*e,FY+14-26*sin(pi*clamp((t-NO+1)/8.))),sit=1-e if t<BW2 else 0.,px=.6,py=-.9,jaw=.9*e*(t<TP1),ear=1.*e,tail=-.6 if t<BW2 else .8*sin(t))
    if D2<=t<E2: return dict(at=(1730.,FY+10),sit=1.,px=.9,py=-.1,ear=.3,tail=.4*sin(t*.5))
    return None
# ------------------------------------------------------------------ somebody very flat
def sheet_(c,t,x,y,sx,a,s=.86,t_=0):
    """he's all there, there's just less of him"""
    c.save();c.translate(x,y);c.rotate(a*57.3);c.scale(s*(sx if abs(sx)>.05 else .05),s);c.translate(0,130);q=P_('goyo',at=(0.,0.),yaw=.0,m=ME(16,.0,.6),brow=.8,hl=(-104.,-150.),hr=(104.,-150.),kl='offen',kr='offen',al=pi,ar=0.,bl=1,br=-1,fl=(-36.,0.,-.0),fr=(36.,0.,0.),**eyes(.0,.0,.0,.7));kid(c,'goyo',q,5./max(.35,abs(sx)),None,t);c.restore()
def deflated(c,t):
    """she blows into his thumb. feet first"""
    d=max([0]+[k for k,f in enumerate((BL1,BL2,BL3),1) if t>=f]);u=d/3. if d else 0.;
    for f in(BL1,BL2,BL3):
        if f<=t<f+6: u=lerp((d-1)/3.,d/3.,EASE['pop']((t-f)/6.))
    sx=lerp(.34,1.,u);w=.05*sin(t*.5)*(1-u);c.save();c.translate(2064,FY-4);c.skew(w,0);c.scale(sx,1.);kid(c,'goyo',P_('goyo',at=(0,0),yaw=-.2,m=ME(12,.0,-.3 if u<.9 else .5),brow=1.,hl=(-88./max(.6,sx),-176.),kl='faust',al=pi-.4,bl=-1,hr=(60.,-70.),hat=u,**eyes(.35*(1-u),-.4,.0)),5./max(.5,sx),None,t);c.restore()
# ------------------------------------------------------------------ the camera
WID=(.60,GX0,250.)
SH=[(0,((1.55,DRX-150,DY(DRX)-150),),),]
def cam(t):
    if t<B: return Ch((0,(1.5,DRX-120.,DY(DRX)-190.),1,'hold'),(MH-4,(1.35,DRX-330.,DY(DRX)-190.),12,'soft'),(JMP-6,(1.35,DRX-160.,DY(DRX)-170.),10,'soft'))(t)
    if t<C: return Ch((B,(1.45,1460.,FY-190.),1,'hold'),(CRN,(.60,GX0-60,250.),30,'soft'),(HUP,(.62,GX0-60,270.),16,'soft'))(t)
    if t<D_: return Ch((C,(1.5,1360.,FY-215.),1,'hold'),(C+4,(1.42,1900.,FY-225.),N3-C-6,'soft'))(t)
    if t<E_: return Ch((D_,(1.0,GX0,-110.),1,'hold'),(LOV,(1.16,GX0,-100.),5,'pop'))(t)
    if t<F_: return Ch((E_,(.66,GX0-60,300.),1,'hold'),(CL1,(.60,GX0-60,250.),5,'pop'),(HEAD-3,(.72,GX0-200,430.),14,'soft'))(t)
    if t<G: return Ch((F_,(1.75,2370.,FY-215.),1,'hold'))(t)
    if t<H_: return Ch((G,(1.5,2420.,FY-215.),1,'hold'),(TR1,(1.5,2330.,FY-205.),16,'soft'),(TR3+6,(1.75,2260.,FY-150.),14,'soft'))(t)
    if t<I_: return Ch((H_,(.62,GX0,270.),1,'hold'),(H_+4,(.64,GX0+20,285.),30,'soft'))(t)
    if t<J: return Ch((I_,(1.5,2330.,FY-215.),1,'hold'),(HDF+8,(.66,GX0+60,310.),12,'soft'))(t)
    if t<K: return (1.7,1500.,FY-230.)
    if t<L: return Ch((K,(1.7,1510.,FY-230.),1,'hold'),(IDEA,(1.85,1510.,FY-250.),4,'pop'))(t)
    if t<M: return Ch((L,(1.5,1640.,FY-215.),1,'hold'),(TRP,(.92,1880.,590.),9,'soft'),(CL2-6,(.62,GX0-30,270.),7,'soft'))(t)
    if t<N: return Ch((M,(1.5,1890.,FY-215.),1,'hold'),(HEEL+1,(.64,GX0,290.),6,'soft'))(t)
    if t<O: return Ch((N,(1.15,2060.,FY-290.),1,'hold'),(PI2,(.9,2160.,600.),10,'soft'),(PI3+2,(.62,GX0+30,270.),6,'soft'))(t)
    if t<P: return Ch((O,(1.5,1520.,FY-190.),1,'hold'),(TURN-4,(1.8,1530.,FY-180.),14,'soft'))(t)
    if t<Q: return Ch((P,(1.55,1590.,FY-200.),1,'hold'),(ME_-3,(1.75,1560.,FY-210.),8,'soft'))(t)
    if t<S: return Ch((Q,(1.4,1640.,FY-220.),1,'hold'),(SPIT-4,(1.75,1620.,FY-190.),6,'soft'),(RUBH,(1.5,1640.,FY-210.),8,'soft'),(R_,(1.4,1800.,FY-220.),12,'soft'),(CHIN+2,(1.75,1960.,FY-160.),6,'soft'))(t)
    if t<T0: return Ch((S,(.66,GX0-10,310.),1,'hold'),(YWN,(.60,GX0,250.),16,'soft'))(t)
    if t<INK-2: return (1.7,GX0+10.,LINE-60.)
    if t<U: return (.62,GX0,280.)
    if t<V: return Ch((U,(1.5,1960.,FY-215.),1,'hold'),(SQ+5,(.68,GX0-20,360.),10,'soft'))(t)
    if t<X: return Ch((V,(1.3,1780.,FY-235.),1,'hold'),(BUTT,(1.5,1960.,FY-215.),8,'soft'),(BUTT+6,(.68,GX0-20,360.),10,'soft'))(t)
    if t<Y: return Ch((X,(1.2,1860.,FY-250.),1,'hold'),(LUP-2,(1.5,1720.,FY-230.),10,'soft'),(WLK,(.64,GX0,300.),14,'soft'))(t)
    if t<Z: return Ch((Y,(2.7,GX0,LINE-30.),1,'hold'),(BOW,(2.3,GX0,LINE-40.),12,'soft'))(t)
    if t<A2: return Ch((Z,(.92,GX0,-10.),1,'hold'),(TEARF,(.98,GX0,10.),26,'soft'))(t)
    if t<TSEE-6: return Ch((A2,(.60,GX0,250.),1,'hold'))(t)
    if t<B2: return Ch((TSEE-6,(1.8,1490.,FY-250.),1,'hold'),(TSEE,(2.3,1490.,FY-272.),3,'snap'))(t)
    if t<D2: return Ch((B2,(.58,GX0-40,240.),1,'hold'),(OPN+2,(1.0,GX0-20,LINE-220.),16,'soft'),(FLAT+4,(.82,GX0-40,560.),12,'soft'),(CATCH-12,(1.1,GX0-40,FY-260.),12,'soft'))(t)
    if t<E2: return Ch((D2,(1.75,1990.,FY-200.),1,'hold'))(t)
    if t<F2: return Ch((E2,(.60,GX0,250.),1,'hold'),(TP1-8,(.80,GX0,446.),14,'soft'))(t)
    return Ch((F2,(1.45,DRX-250.,DY(DRX)-190.),1,'hold'),(FAN-4,(1.75,DRX-330.,DY(DRX)-190.),12,'soft'))(t)
def shake(t):
    s=[0.,0.]
    for f,a in((LND,16),(HUP+3,18),(CL1,44),(HEAD,12),(TR1+6,10),(TR2+6,12),(TR3+6,16),(CL2,40),(CL3,44),(CL4,50),(CHIN,20),(SQ,10),(BUTT,16),(CL5,70),(CL5+4,30),(STP,18),(PI1,8),(PI2,8),(PI3,8)):
        if f<=t<f+13: e=a*math.exp(-(t-f)/3.6);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
# ------------------------------------------------------------------ putting it together
def fig(c,w,q,lw,t,**k):
    """a figure, upright or not"""
    sp=q.pop('spin',None);pv=q.pop('piv',-130);lf=q.pop('lift',0.);x,y=q['at'];f=(lambda c_,q_:kid(c_,w,q_,lw,None,t,**k)) if w in SP else (lambda c_,q_:skel(c_,w,q_,3.8,None,t))
    if sp is None: f(c,q);return
    c.save();c.translate(x,y+pv-lf);c.rotate(sp);c.translate(0,-pv);f(c,dict(q,at=(0.,0.)));c.restore()
def sh(c,x,y,w): spot(c,x,y+6,w,w*.17,'#0C0418',.5)
def below(c,t,m,k):
    lw=4.2+1.2/k;gq=giant(t);mount(c,gq,t);ground(c)
    b=bal(t);yb=b[1] if b else 0
    far=t>=Y and t<OPN or t>=E2     # he stands in the gap
    g=goy(t) if t<C or t>=E_ else None
    if far and g and (t<CL5 or t>=E2): s=.62;c.save();c.translate(g['at'][0],g['at'][1]);c.scale(s,s);sh(c,0,0,70);kid(c,'goyo',dict(g,at=(0.,0.)),5.6 if k>1.2 else 7.,None,t);c.restore()
    if b and b[4]==1: ball(c,b[0],b[1],34*b[2],b[3],lw=lw,glow=.8)
    if OPN-2<=t<THIN+4: c.save();c.translate(GX0+1.5*sin(t*1.7),LINE-20);c.rotate(1.6*sin(t*.9));F(c,rrect(-6,-250,12,262,5),'#F2C14E');edge(c,rrect(-6,-250,12,262,5),4.5);[F(c,rrect(-6,y_,12,16,0),cl) for y_,cl in((-250,'#3A2230'),(-232,'#DDA269'),(-196,'#DDA269'),(-120,'#8A4FA0'),(-90,'#8A4FA0'),(-60,'#4C5FA8'),(-30,'#DDA269'),(-8,'#3FA7A0'))];c.restore()
    hands(c,gq,t)
    for f in CLAPS:
        if f<=t<f+16: ringout(c,(t-f)/15.,GX0,LINE-330);puffs(c,GX0,LINE-10,(t-f)/16.,14,330.,'#8A7BD0',.28)
    if t in(HUP+3,HUP+4,HUP+5,HUP+6,HUP+7): [puffs(c,GX0+sg*440,LINE+6,(t-HUP-3)/6.,9,150.,'#8A7BD0',.3) for sg in(-1,1)]
    L_=[]
    T_q=ton(t);H=hund(t)
    if D_<=t<E_: return
    for n in(('lang','kurz','dame') if not Y<=t<Z else ()):
        if n=='lang' and I_<=t<J or t<J or t>=L or k<1.5 or P<=t<Q: q=sk(n,t);L_.append((q['at'][1]-(6 if n=='kurz' else 0)+(3 if G<=t<POSE and n!='kurz' else 0)+(4 if G<=t<POSE and n=='dame' else 0),n,q))
    if t<C or t>=C and T_q is not None: T_q is not None and L_.append((FY+1,'tona',T_q))
    if g and not far: L_.append((g['at'][1]+(2 if t<U else 0),'goyo',g))
    if H: L_.append((H['at'][1]-14,'dog',H))
    if b and b[4]==0: L_.append((b[1]+34*b[2]-(16 if not(CL1<=t<F_ or CL2<=t<M or CL3<=t<N or CL4<=t<O) else -900),'ball',b))
    if C<=t<E_ and N1-2<=t<N1+2: pass
    for y_,w,q in sorted(L_,key=lambda v:v[0]):
        if w=='ball':
            x,y,s,a,_=q;fl=FY if s>.98 else lerp(LINE+10,FY,(s-S0L)/(1-S0L));y<fl and s<=1.01 and sh(c,x,fl,30*s*(1 if fl-y<80 else .6));v=1.
            sp_=(0<t-SHT<5) or (0<t-BOOT<6);ball(c,x,y,34*s,a,1.35 if sp_ else 1.,.8 if sp_ else 1.,-.5,lw,.8)
        elif w=='dog': sh(c,q['at'][0],q['at'][1],66);dog(c,q,lw,t)
        else: sh(c,q['at'][0],q['at'][1]-(6 if w in SKS else 0),(50 if w=='tona' else 62 if w=='goyo' else 58)*q.get('s',1.));fig(c,w,dict(q),lw,t)
    # what goes with it
    if LND-6<=t<LND+9 and t>=LND: puffs(c,1390,FY-6,(t-LND)/9.,10,170.,'#8A6FC0')
    if HEAD<=t<HEAD+5: star(c,1470,FY-322,80*(1-(t-HEAD)/5.)+10,t)
    if SHT<=t<SHT+4: star(c,1944,FY-40,76*(1-(t-SHT)/4.)+10,t)
    for f in(TR1,TR2,TR3):
        if f+5<=t<f+13: puffs(c,2230,FY-4,(t-f-5)/8.,8,130.,'#8A6FC0')
    if LEG<=t<LEG+4: star(c,2262,FY-40,40,t)
    if I_<=t<J and t>=HDF:  # his head goes for a walk
        u=clamp((t-HDF)/8.);x,y=lerp(2240,2276,u),lerp(FY-250,FY-32,u*u);
        if t>=HDF+8: v=clamp((t-HDF-8)/float(IN2+3-HDF-8));w=max(0,v-.05);p=(lerp(2276,GX0+66,v),lerp(FY-32,LINE-14,v));s_=lerp(1.,S0L,v);skull(c,p[0],p[1],-v*13,.62*s_,.3,0,0,SKS['lang']['gl'],0,0,0,0,SKS['lang']['kind'],4.,None)
        else: skull(c,x,y,-.6*u,1.-.38*u,.8,0,.5,SKS['lang']['gl'],0,-.5,0,0,SKS['lang']['kind'],4.,SKS['lang']['hat'])
    if BOOT<=t<BOOT+4: star(c,1800,FY-60,90*(1-(t-BOOT)/4.)+10,t)
    for f,n in((PI1,'lang'),(PI2,'kurz'),(PI3,'dame')):
        if f<=t<f+5: star(c,SX[n]+10,FY-330*SKS[n]['h']-30,64*(1-(t-f)/5.)+10,t)
    if SPIT<=t<SNP+8: # a piece of gum with a past
        u=clamp((t-SPIT)/6.);gx,gy_=lerp(1600,1776,u),lerp(FY-196,FY-4,u*u)-60*sin(pi*u);G_=Gp(c,lw*.8);
        if t<GUM: G_.group([(ell(gx,gy_,11 if u<1 else 20,9 if u<1 else 6),'#FF9CC4')],keep=.8)
        elif t<SNP: q=g;fx=1800-24;v=(t-GUM)/float(SNP-GUM);[line_(c,[(1776+a,FY-3),(fx+20+a*.5+50*v,FY-10-24*v)],w_,'#FF9CC4') for a,w_ in((-14,7),(0,9),(14,7))];G_.group([(ell(1776,FY-4,26,6),'#FF9CC4')],keep=.8)
        else: G_.group([(ell(1776,FY-4,22,6),'#FF9CC4')],keep=.8)
    if CHIN<=t<CHIN+5: star(c,2000,FY-58,70*(1-(t-CHIN)/5.)+10,t);puffs(c,1880,FY-4,(t-CHIN)/8.,9,140.,'#8A6FC0')
    if SQ<=t<SQ+7: puffs(c,2010,FY-14,(t-SQ)/7.,8,100.,'#F4E3C4')
    if BUTT<=t<BUTT+5: star(c,1984,FY-96,84*(1-(t-BUTT)/5.)+10,t)
    if INH-2<=t<INK: # he breathes in
        R=random.Random(3);[line_(c,[(GX0+a*(1.1-w),LINE+60-(LINE+60-400)*w+b_),(GX0+a*(1.1-w)*.9,LINE+60-(LINE+60-400)*w-60+b_)],5,'#FFFFFF',.35) for i in range(12) for a in[R.uniform(-330,330)] for b_ in[R.uniform(-40,40)] for w in[((t*.07+i*.31)%1.)]]
    if THIN+4<=t<CATCH: # there's a leaf coming down
        u=(t-THIN-4)/float(CATCH-THIN-4);tn=EASE['soft'](clamp((t-THIN-4)/8.));a=sin(u*4.2*pi);x=GX0+190*a*(1-u)*clamp(u*4)-0*u-16*u;y=lerp(LINE-130,FY-206,u**1.15)-46*abs(cos(u*4.2*pi))*(1-u);sx=lerp(.05,1.,tn);sheet_(c,t,lerp(x,2005,u**3),y+34*u**3,sx*(.75+.25*cos(u*9)),.42*cos(u*4.2*pi)*(1-u*.4)*tn+u**3*1.5,lerp(.62,.92,u))
    if CATCH<=t<D2: sheet_(c,t,2005,FY-172+6*math.exp(-(t-CATCH)/3.),.62,1.5,.92)
    if D2<=t<FULL:
        deflated(c,t)
        for f in(BL1,BL2,BL3):
            if f<=t<f+5: [line_(c,[polar((2010,FY-190),a,20+8*(t-f)),polar((2010,FY-190),a,34+12*(t-f))],5,CREAM) for a in(-2.6,-1.9,2.6)]
    if FULL<=t<FULL+6: [line_(c,[polar((2060,FY-150),a,150+16*(t-FULL)),polar((2060,FY-150),a,186+22*(t-FULL))],7,CREAM) for a in np.arange(.2,6.4,.7)]
# ------------------------------------------------------------------ the street
MX=DRX-425.
def mir(t):
    b=dict(at=(MX,DY(MX)+16));ic=dict(hr=(30.,-94.),kr='faust',ar=-1.2,br=-1);nh=dict(hl=(-22.,-54.))
    if t<B:
        KM=Ch((0,P_('mirna',**{**b,**nh,**dict(yaw=.3,nod=.1,m=ME(7,.35,0.),hr=(12.,-128.),kr='faust',ar=-1.9,br=1),**eyes(.5,.4,.2)}),1,'hold'),(KNO+5,P_('mirna',**{**b,**ic,**nh,**dict(yaw=.7,m=ME(8,0,-.1),brow=.4),**eyes(.36,.9,.3)}),6,'soft'),(GRB+2,P_('mirna',**{**b,**ic,**nh,**dict(yaw=.8,m=ME(8,.2,-.3),brow=.9),**eyes(.0,.95,.4,.8)}),5,'pop'),(MLK,P_('mirna',**{**b,**ic,**nh,**dict(yaw=.5,m=ME(9,0,-.6),brow=(.7,.1)),**eyes(.42,.4,.4)}),6,'soft'),(MH,P_('mirna',**{**b,**ic,**dict(yaw=-.7,m=ME(8,0,-.5),brow=(.1,.7),hl=(-52.,-102.),kl='platt',al=pi,bl=1),**eyes(.36,-.95,.0)}),6,'pop'),(JM3-6,P_('mirna',**{**b,**ic,**nh,**dict(yaw=.7,m=ME(8,0,-.1),brow=.3),**eyes(.36,.9,.4)}),6,'soft'))
        return act('mirna',KM,t)
    KM=Ch((F2,P_('mirna',**{**b,**ic,**dict(yaw=.7,m=ME(8,0,-.4),brow=(.7,.1),hl=(46.,-86.),kl='platt',al=.0,bl=1),**eyes(.36,.9,.0)}),1,'hold'),(POPO+7,P_('mirna',c=(0,2),h=(0,4),**{**b,**ic,**dict(yaw=.6,nod=.2,m=ME(11,0,.8),cheek=1.,brow=.6,hl=(44.,-80.),kl='platt',al=.0,bl=1),**eyes(.2,.7,.4)}),4,'pop'),(HNDB+6,P_('mirna',**{**b,**ic,**dict(yaw=-.7,m=ME(8,.1,-.2),brow=(.2,.9),hl=(14.,-78.),kl='griff',al=.4,bl=1),**eyes(.1,-.95,.0)}),6,'soft'),(FAN,lambda s:P_('mirna',c=(-2,0),h=(-4,-2+2*sin(s*.7)),**{**b,**ic,**dict(yaw=-.4,nod=-.2,m=ME(11,0,1.),cheek=1.,brow=.5,happy=1,hl=(-40.,-96.+10*sin(s*.7)),kl='griff',al=pi,bl=1),**eyes(1.)}),7,'soft'))
    return act('mirna',KM,t)
def reach(c,t):
    """somebody down there would like to play"""
    u=EASE['pop'](clamp((t-KNO)/7.))*(1-EASE['fall'](clamp((t-SNK)/7.)))
    if u<=0: return
    x,y=DRX-10.,DY(DRX)+6.;gr=t>=GRB;sw=EASE['soft'](clamp((t-FEEL)/6.));c.save();c.clipRect(skia.Rect.MakeLTRB(DRX-900,-500,DRX+500,y+8));sink=(1-u)*330
    bx=DRX-250.;tx=lerp(x,bx+34,sw)+(26*cos((t-FEEL)*.9) if FEEL+4<=t<GRB-5 else 0);ty=lerp(y-200,y-70,sw)-(26*abs(sin((t-FEEL)*.9)) if FEEL+4<=t<GRB-5 else 0)
    if gr: v=EASE['soft'](clamp((t-GRB)/7.));tx=lerp(bx+34,x-10,v);ty=lerp(y-70,y-210,v)
    el=(lerp(x+20,x-20,sw),lerp(y-60,y-230,sw*(1-(EASE['soft'](clamp((t-GRB)/7.)) if gr else 0))));bone(c,(x+26,y+230+sink),(el[0],el[1]+sink),13,lw=4.4);bone(c,(el[0],el[1]+sink),(tx+10,ty+sink),12,lw=4.4);a=atan2(ty-el[1],tx-el[0])
    gr and ball(c,tx-20,ty+sink-10+26,34,.4,lw=5.5);c.translate(tx,ty+sink);bhand(c,(0.,0.),a if not gr else 2.6,'griff' if gr else 'platt' if sw>.5 else 'offen',2.1,4.6,1);c.restore()
def above(c,t,k):
    lw=4.0+1.3/k
    if t<B:
        t<GRB and (spot(c,DRX-250,DY(DRX-250)+22,30),ball(c,DRX-250,DY(DRX-250)-14,34,.4,lw=lw))
        drain(c,front=True);reach(c,t);spot(c,MX,DY(MX)+20,34);kid(c,'mirna',mir(t),lw,None,t,hand=lambda G,wl,al,wr,ar:ice(G.c,wr[0]+4,wr[1]-10,.1,.8,.8))
        for w,t0,x0,tj,off in(('tona',KIN,-1050.,JMP,0),('goyo',KIN+2,-1250.,JM2+2,60),('dog',KIN+6,-1300.,JM3,20)):
            if t<t0: continue
            xe=DRX-205.
            if t<tj:
                u=(t-t0)/float(tj-t0);x=lerp(DRX+x0,xe,u);y=DY(x)+(34 if w!='dog' else 60);q=run_(w,t,DRX+x0,xe,t0,tj,4.4,yaw=.7,m=ME(15,.4,-.5,0,1),brow=.5,**eyes(.1,.9,.5)) if w!='dog' else None
                if q: q['at']=(x,y);kid(c,w,q,lw,None,t)
                else: dog(c,dict(at=(x,y),run=t*1.,jaw=.6,tongue=.8,ear=.5,tail=.6*sin(t)),lw,t)
            elif t<tj+13:
                u=(t-tj)/12.;x=lerp(xe,DRX+4,min(1,u*1.3));y=DY(DRX)+34-190*4*.62*u*(1-u)*1.5+520*max(0,u-.55)**1.5;c.save();p=skia.Path();p.addRect(skia.Rect.MakeLTRB(DRX-900,-900,DRX+400,DY(DRX)+4));e=ell(0,2,142,44);mm=skia.Matrix();mm.setRotate(math.degrees(math.atan(SL)));mm.postTranslate(DRX,gy(DRX)+250);e.transform(mm);p=skia.Op(p,e,skia.PathOp.kUnion_PathOp);c.clipPath(p,True)
                if w=='dog': dog(c,dict(at=(x,y+20),run=2.,jaw=.8,tongue=1.,ear=1.,happy=1),lw,t)
                else: kid(c,w,P_(w,at=(x,y),yaw=.4,m=ME(16,.7,.8 if w=='tona' else -.8,0,1),brow=1.1,cheek=1.,hl=(-74.,rest(w)['head'][1]-40),hr=(74.,rest(w)['head'][1]-40),kl='offen',kr='offen',bl=-1,br=1,fl=(-24.,-40.,.4),fr=(28.,-56.,.5),wind=1.2*u,**eyes(-.1,.2,.8)),lw,None,t)
                c.restore()
    else:
        drain(c,front=True);u=clamp((t-POPO)/9.)
        if t>=POPO and t<POPO+9: x=lerp(DRX-10,MX+70,u);y=lerp(DY(DRX)+30,DY(MX)-86,u)-230*4*u*(1-u)*.8;ball(c,x,y,34,t*.3,lw=lw)
        # he came up too. most of him
        gx=MX-190.;KG=Ch((F2,P_('goyo',at=(gx,DY(gx)+16),yaw=.6,m=ME(16,0,1.),cheek=1.,brow=.8,hl=(-60.,-76.),hr=(74.,-104.),kr='flach',ar=-.1,br=-1,**eyes(.05,.8,-.1)),1,'hold'),(HNDB,P_('goyo',at=(gx,DY(gx)+16),yaw=.6,nod=.2,m=ME(11,.1,-.2),brow=(1.,.4),hl=(-60.,-76.),hr=(74.,-150.),kr='flach',ar=-1.,br=1,**eyes(-.1,.6,-.3)),6,'soft'),(FAN-2,P_('goyo',at=(gx,DY(gx)+16),yaw=.6,m=ME(14,0,.2),brow=.4,hl=(-60.,-76.),hr=(94.,-128.),kr='flach',ar=-.3,br=1,**eyes(.35,.9,.0)),7,'soft'));g=act('goyo',KG,t)
        tx=gx-190.;tn=act('tona',Ch((F2,P_('tona',at=(tx,DY(tx)+10),yaw=.6,m=ME(16,0,1.),cheek=1.,brow=.6,**{**N_,**eyes(.05,.9,.1)}),1,'hold'),(FAN+4,P_('tona',at=(tx,DY(tx)+10),yaw=.6,m=ME(18,.4,1.1,0,1),cheek=1.,happy=1,hl=(-20.,-150.),kl='griff',al=-.3,hr=(38.,-112.),**eyes(1.)),6,'pop')),t)
        dx=DRX+230.;spot(c,dx,DY(dx)+34,60);dog(c,dict(at=(dx,DY(dx)+30),face=-1,sit=1.,tail=.7*sin(t*.9),px=.8,jaw=.4,tongue=.6),lw,t)
        spot(c,tx,DY(tx)+14,50);kid(c,'tona',tn,lw,None,t);spot(c,gx,DY(gx)+20,60);kid(c,'goyo',dict(g,arms='no'),lw,None,t)
        spot(c,MX,DY(MX)+20,34);r=mir(t);kid(c,'mirna',r,lw,None,t,held=(lambda G,wl,al,wr,ar:ball(G.c,wl[0]+(18 if t<HNDB+6 else -6),wl[1]-(26 if t<HNDB+6 else -6),34,.3,lw=lw)) if POPO+9<=t<FAN-3 else None,hand=lambda G,wl,al,wr,ar:ice(G.c,wr[0]+4,wr[1]-10,.1,.7,.8))
        if t>=FAN-3: ball(c,MX+74,DY(MX)-10,34,.6,lw=lw);spot(c,MX+74,DY(MX)+26,28)
        # the arm, and at the end of it something one could fan oneself with
        s=SP['goyo'];fn=sm(FAN-3,FAN+5,t);P0=(gx+s['sw']*.8,DY(gx)+16-160);hx,hy=(gx+g['hr'][0],DY(gx)+16+g['hr'][1]) if fn<=0 else (lerp(gx+g['hr'][0],MX-62,fn),lerp(DY(gx)+16+g['hr'][1],DY(MX)-86+8*sin(t*.7),fn));G_=Gp(c,lw);e,w_,_=ik(P0,(hx,hy),42.,39.,1 if hy>P0[1] else -1,1.6);G_.group([(tube([P0,e,w_],[12,11,8]),s['sk'])],root=[(P0[0],P0[1],17)]);G_.group([(tube([P0,lerpp(P0,e,.62)],[16.5,18.5],False),'#F2C14E')],root=[(P0[0]-6,P0[1],18)])
        a=lerp(-.6,-1.62+.42*sin(t*.7+.6),fn);u=clamp((t-HNDB+2)/11.);th=max(.09,abs(cos(u*2*pi))) if u<1 else .72+.28*cos(t*1.4)*fn if fn else 1.;c.save();c.translate(*w_);c.rotate(a*57.3);c.scale(1,th);GF=Gp(c,lw);GF.group([(p,s['sk']) for p in handp((0,0),0.,'offen',1.75,1)],[(rrect(-10,4,120,60,0),s['skd'],.5)]);c.restore()
def frame(t):
    k,cx,cy=cam(t);s=shake(t);m=skia.Matrix();m.setAll(k,0,960-cx*k+s[0],0,k,540-cy*k+s[1],0,0,1)
    if t<B or t>=F2:
        W_(1.);B_=bm('street2',1.5 if k>1.2 else 1.,DRX-1500,DY(DRX)-900,2600,1500,lambda c:street(c,False));o=put(B_,1.5 if k>1.2 else 1.,DRX-1500,DY(DRX)-900,k,cx,cy,s);o=over_(o,layer(lambda c:above(c,t,k),m))
    else:
        W_(0.);B_=bm('sky2',.75,-1300,-1650,6600,3100,sky2);o=put(B_,.75,-1300,-1650,k,cx,cy,s);o=over_(o,layer(lambda c:below(c,t,m,k),m));W_(1.)
    if t<12: o=iris(o,(MX+0-cx)*k+960,(DY(MX)-90-cy)*k+540,1300*sm(0,12,t)**1.3+2)
    if B<=t<B+4: o=cv2.multiply(o,np.ones(4),scale=(t-B)/4.)
    if t>=END-24: r=max(lerp(1300,130,sm(END-24,END-13,t)) if t<END-8 else 130*(1-sm(END-8,END-3,t)),0.);o=iris(o,(MX-60-cx)*k+960,(DY(MX)-110-cy)*k+540,r)
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'cu2_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/cup2.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/cup2.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
