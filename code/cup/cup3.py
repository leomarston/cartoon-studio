"""cup3.py: Undercup 3, "Dark House". Those who live there can't stand the light, and the candle has to come back as long as it was. python3 cup3.py 10 40 .. -> /tmp/cup3.jpg; seq a b step; render a b; end"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/cup']
from cup3_set import *
from cup_cast import _W
from cup2 import eyes,run_,N_
T_='/home/claude/test/'
# --- outside: the notch
A=0;SCR=24;TAPA=46;TAPB=54;LOOKK=62;NODK=76;GIVE=92;OPENS=104;B=120;SHUT=160;BOOM=170
C=176;LEAN=188;PUF=198
D=202;GEY=212;DEY=218;LR=224;EY1=240;EY2=247;EY3=253;CEIL=260;KOLD=280
E=292;KO=300;B1,B2,B3=308,316,324;BONK=332;YEL=341;GO1=350;F_=358;K1=364;K2=376;K3=385
G=394;EMB=402;SHO_=410;IDE=418;H=426;SL1=432;LIT1=446;T1B=474;SEE1=480;PEEK=494;BLW1=504
I=506;TH1=510;TH2=517;SL2=524;LIT2=536;T2B=562;L1,L2,L3=568,578,588;IDE2=598
K=610;SHOT=704;THRU=713;L=720;K4=726
M1=736;FL1=744;K5=764;M2=772;FL2=780;K6=800;M3=808;FL3=816;K7=842;TIPO=846
N=860;KNK=878;KNK2=884;LOOKS=894;GASP=908
O=912;PUTD=922;SITS=936;SQU=942;FEEL=952;UP=962;SEEN=972;PEEL=980;OFF=994;IDE3=1002
P=1008;ROL0,ROL1=1016,1072
Q=1080;TAKE=1102;SETD=1114;MEAS=1122;THINL=1130;LKID=1142;LCAN=1156;NODP=1164;GO=1174
R=1200;BOWS=1210;TCH=1268;CRO=1262
S=1282;EYES=1290;ROLB=1300;ARCH=1322;STB=1336;JOY=1338;POINT=1346;IR=1368;DARK=1384;END=1396
def CUT(t,v): return (t-1,v,1,'hold')
def CH_(t): return 230. if t<LIT1 else 186. if t<LIT2 else 146. if t<K else lerp(146.,92.,clamp((t-K)/float(SHOT-K))) if t<FL1 else 70. if t<FL2 else 52. if t<FL3 else 36. if t<N else 24.
HO=lambda x,y=FY:dict(at=(x,y))
def act(w,q,t):
    q=dict(q);y=1.5*sin(t*2*pi/40.+len(w));q['chest']=(q['chest'][0],q['chest'][1]+y*.6);q['head']=(q['head'][0],q['head'][1]+y);return q
def blink(q,t,F_):
    for f in F_:
        if f<=t<f+4: q=dict(q,lid=(1.,1.) if t in(f+1,f+2) else (max(.6,q['lid'][0]),max(.6,q['lid'][1])))
    return q
def mixw(a,b,u): return tuple(lerp(x,y,u) for x,y in zip(a,b))
# ------------------------------------------------------------------ everybody, wherever they are. [(kind, pose)] from back to front
GKW=Gait('tona',K-6,1420.,SHOT-10,2950.,lambda x:FY,104.,34.)
ROW=((1760.,'lan',-60),(2010.,'fan',-52),(2230.,'gro',-66),(2470.,'win',-50),(2660.,'fan',-56),(2860.,'lan',-60))
def tcand(**k): return dict(hr=(70.,-206.),kr='faust',ar=-.2,br=1,cn=1,**k)
def people(t):
    P_t=lambda **k:P_('tona',**k);P_g=lambda **k:P_('goyo',**k);L_=[]
    if C<=t<E:   # one light, and then none
        x=1800.;cold=t>=KOLD
        lr=0. if t<LR else -.9 if t<LR+6 else .9 if t<LR+13 else .3
        KT=Ch((C,P_t(**HO(x),yaw=.1,m=ME(14,.1,.7,0,1),brow=.5,cheek=1.,**tcand(),**eyes(.05,.3,-.4)),1,'hold'),(LEAN,P_t(**HO(x),yaw=.5,nod=-.3,m=ME(12,.2,-.4),brow=1.1,**tcand(),**eyes(-.2,.9,-.7,.8)),5,'pop'),(PUF,P_t(**HO(x),yaw=.5,nod=-.3,m=ME(12,.4,-.7),brow=1.3,**tcand(),**eyes(-.4,.9,-.7,.6)),2,'snap'),(D+4,P_t(**HO(x),yaw=.1,m=ME(9,0,-.3),brow=.9,**tcand(),**eyes(.0,.0,.0,.9)),5,'soft'),(LR,P_t(**HO(x),yaw=-.4,m=ME(9,0,-.3),brow=.9,**tcand(),**eyes(.05,-.9,.0,.9)),4,'soft'),(LR+7,P_t(**HO(x),yaw=.4,m=ME(9,0,-.3),brow=.9,**tcand(),**eyes(.05,.9,.0,.9)),4,'soft'),(EY1+5,P_t(**HO(x),yaw=.2,m=ME(9,0,-.3),brow=.9,**tcand(),**eyes(.0,.9,-.6,.7)),4,'soft'),(CEIL,P_t(**HO(x),yaw=.0,nod=-.6,m=ME(9,0,-.3),brow=.9,**tcand(),**eyes(-.2,.0,-1.,.6)),5,'soft'),(KOLD,P_t(h=(0,-10),**HO(x),yaw=.0,m=ME(9,0,-.3),brow=1.3,**tcand(),**eyes(-.5,.0,.0,.35,0.,1.25)),3,'pop'))
        KG=Ch((C,P_g(**HO(x-210),yaw=.4,m=ME(11,0,-.1),chew=1.,brow=.2,**eyes(.35,.7,-.1)),1,'hold'),(PUF,P_g(**HO(x-210),yaw=.4,m=ME(11,0,-.1),**eyes(1.)),2,'snap'),(GEY,P_g(**HO(x-210),yaw=.2,m=ME(11,0,-.1),**eyes(.42,.4,.0)),4,'soft'),(LR+3,P_g(**HO(x-210),yaw=.4,m=ME(11,0,-.1),**eyes(.42,.95,.0)),4,'soft'),(LR+10,P_g(**HO(x-210),yaw=-.4,m=ME(11,0,-.1),**eyes(.42,-.95,.0)),4,'soft'),(EY2+4,P_g(**HO(x-210),yaw=-.5,m=ME(11,0,-.1),**eyes(.2,-.95,-.6,.8)),4,'soft'),(KOLD,P_g(**HO(x-210),yaw=.0,m=ME(11,0,-.1),**eyes(-.4,.0,.0,.4,0.,1.25)),3,'pop'))
        DQ=Ch((C,dict(at=(x+200,FY+8),face=-1,px=.6,py=-.3,lid=0.,pr=1.),1,'hold'),(PUF,dict(at=(x+200,FY+8),face=-1,px=.6,py=-.3,lid=1.,pr=1.),2,'snap'),(DEY,dict(at=(x+200,FY+8),face=-1,px=.6,py=-.3,lid=0.,pr=1.),3,'pop'),(LR+4,dict(at=(x+200,FY+8),face=-1,px=-1.,py=0.,lid=0.,pr=1.),3,'soft'),(EY3+3,dict(at=(x+200,FY+8),face=-1,px=-1.,py=.3,lid=0.,pr=.8),3,'soft'),(KOLD,dict(at=(x+200,FY+8),face=-1,px=0.,py=0.,lid=0.,pr=.5),3,'pop'))
        for n,f,q in(('gro',EY1,dict(at=(x-460.,FY-30),face=1,px=.9,py=-.1)),('lan',EY2,dict(at=(x+470.,FY-30),face=-1,px=.9,py=.2)),('win',EY3,dict(at=(x+340.,FY+34),face=-1,px=.9,py=-.7))):
            v=0. if t<f else EASE['pop'](clamp((t-f+1)/5.));t>=f and L_.append((n,dict(q,eye=v if not f+9<=t<f+12 else .05)))
        L_+=[('goyo',blink(act('goyo',KG(t),t),t,(GEY+22,))),('tona',blink(act('tona',KT(t),t),t,(D+6,EY1-4))),('dog',DQ(t))];return L_
    if E<=t<F_:   # eleven against three, by ear
        u=(t-KO)
        for n,x0,x1,a,b_ in(('gro',1960.,760.,KO+4,GO1),('lan',2100.,1000.,KO+2,GO1-3),('win',1860.,560.,KO+1,GO1-6)):
            v=clamp((t-a)/float(b_-a));x=lerp(x0,x1,v);L_.append((n,dict(at=(x,FY-20-26*abs(sin((t+len(n)*3)*.55))*(0<v<1)),face=-1,px=.6,wl=OPEN[0],wr=OPEN[1])))
        gx=lerp(1640.,1096.,clamp((t-KO-2)/float(BONK-KO-2)));hit=t>=BONK
        L_.append(('goyo',P_g(at=(gx,lerp(FY,925.,clamp((t-KO-2)/float(BONK-KO-2)))),face=-1,yaw=.6,m=ME(16,.5,-.6),**(eyes(.0,.8,.1,.8) if not hit else eyes(-.3,.0,.0,.4,0.,1.25 if t<BONK+4 else 1.) if t<BONK+8 else eyes(.5,sin(t*.8),cos(t*.8),.8)))))
        tx=lerp(1720.,1240.,clamp((t-KO-4)/40.));L_.append(('tona',P_t(at=(tx,FY-12*abs(sin(t*.6))),face=-1,yaw=.6,m=ME(16,.5,-.6),**eyes(-.1,.9,.2,.8))))
        dx=lerp(1900.,1480.,clamp((t-KO-2)/30.));y_=t>=YEL;L_.append(('dog',dict(at=(dx,FY+8-(90*4*clamp((t-YEL)/12.)*(1-clamp((t-YEL)/12.)) if y_ else 0)),face=-1,px=.8 if not y_ else 0.,pr=1. if not y_ else .5,rot=0. if not y_ else 360*clamp((t-YEL)/12.))));return L_
    if G<=t<H:
        x=1500.;KT=Ch((G,P_t(**HO(x),yaw=.2,m=ME(12,0,-.8),**tcand(),**eyes(.3,-.5,.1,.9,.9)),1,'hold'),(EMB,P_t(**HO(x),yaw=.4,m=ME(12,0,-.8),**tcand(),**eyes(.15,.9,-.7,.9,.7)),5,'soft'),(SHO_,P_t(**HO(x),yaw=.1,nod=.4,m=ME(12,0,-.8),**tcand(),**eyes(.15,.1,1.,.9,.3)),5,'soft'),(IDE,P_t(**HO(x),yaw=.1,m=ME(12,0,.8),**tcand(),**eyes(-.4,.1,-.1,.9,0.,1.2)),4,'pop'))
        return [('tona',KT(t))]
    if H<=t<I:
        x=1560.;SLD=dict(p=(-14,72),c=(-52,96),h=(-84,112),fl=(96.,-4.,-.5),fr=(30.,-2.,0.),kn=-1.,hr=(14.,-52.),kr='faust',ar=1.5,br=1,hl=(-116.,-40.),kl='offen',bl=1)
        # who is where, when it gets light
        L_+=[('goyo',P_g(at=(1106.,925.),face=-1,s=.94,c=(18,0),h=(26,2),yaw=.5,tilt=.1,m=ME(17,0,1.1),cheek=1.,brow=.7,hl=(92.,-176.),hr=(94.,-112.),kl='flach',kr='flach',al=0.,ar=0.,fr=(62.,-36.,-.5),lb=True,**(eyes(1.) if t<T1B+99 else eyes(.3)))),('gro',dict(at=(x+172,FY),face=-1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=-.9,ear=.5,peek=0. if t<PEEK else .5,blow=1 if BLW1-4<=t else 0,lean=0. if t<BLW1-6 else 10.,tilt=0. if t<BLW1-6 else .1))]
        L_.append(('dog',dict(at=(1300.,FY+12),face=1,px=.1,py=-1.,pr=.8,tail=.2,jaw=.0)));L_.append(('win',dict(at=(1352.,FY-136),face=1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=-.6)));L_.append(('lan',dict(at=(2030.,FY-30),face=-1,rot=-16.,wl=HIDE[0],wr=HIDE[1],eye=0.,o=.6,fl=(-64.,-46.,.9))))
        if t<LIT1:
            u=clamp((t-H)/float(LIT1-H));X=lerp(980.,x,1-(1-u)**1.4)
            if t<SL1: return [('tona',run_('tona',t,980,X,H,H+1,4.,yaw=.7,m=ME(14,.3,-.6),**eyes(-.1,.9,.2,.8,.5)) if 0 else dict(P_t(at=(X,FY-10*abs(sin(t*.8))),yaw=.7,m=ME(14,.3,-.6),**eyes(-.1,.9,.2,.8,.5))))]
            return [('tona',P_t(at=(X,FY),yaw=.6,m=ME(18,.4,1.,0,1),cn=1,ca=1.75,**SLD,**eyes(-.1,.9,.5,.8,.3)))]
        KT=Ch((LIT1,P_t(at=(x,FY),yaw=.6,m=ME(18,.4,1.,0,1),cn=1,ca=1.75,**SLD,**eyes(-.1,.9,.5,.8,.3)),1,'hold'),(LIT1+2,P_t(at=(x,FY),c=(-6,0),h=(-10,0),yaw=.0,m=ME(18,.5,1.,0,1),cheek=1.,brow=1.,hr=(-52.,-196.),kr='faust',ar=-1.5,br=1,cn=1,ca=0.,hl=(-60.,-110.),kl='offen',**eyes(-.1,-.7,-.4)),6,'pop'),(T1B,P_t(at=(x,FY),c=(-6,0),h=(-8,0),yaw=-.3,m=ME(16,.3,1.,0,1),cheek=1.,brow=.7,hr=(-52.,-196.),kr='faust',ar=-1.5,br=1,cn=1,ca=0.,hl=(-60.,-110.),kl='offen',**eyes(.05,-.8,.0)),1,'hold'),(SEE1,P_t(at=(x,FY),c=(-4,0),h=(-4,-2),yaw=-.1,m=ME(13,.1,.4,0,1),cheek=.4,brow=1.,hr=(-52.,-196.),kr='faust',ar=-1.5,br=1,cn=1,ca=0.,hl=(-60.,-110.),kl='offen',**eyes(-.1,.95,.0,.7)),6,'soft'),(SEE1+8,P_t(at=(x,FY),c=(-10,0),h=(-18,-2),yaw=.5,m=ME(12,.2,-.9),cheek=0.,brow=1.4,hr=(-56.,-196.),kr='faust',ar=-1.5,br=1,cn=1,ca=0.,hl=(-60.,-110.),kl='offen',**eyes(-.4,.9,-.1,.42,0.,1.12)),4,'pop'))
        L_.insert(3 if t>LIT1+3 else 5,('tona',KT(t)));return L_
    if I<=t<T2B or T2B<=t<K:
        x=1700.;big=t>=T2B
        if t<LIT2:
            u=clamp((t-I)/float(LIT2-I));X=lerp(2300.,x,1-(1-u)**1.4)
            q=P_t(at=(X,FY-(10*abs(sin(t*.8)) if t<SL2 else 0)),face=-1,yaw=.6,m=ME(16,.3,.8),**eyes(-.1,.9,.3,.8,.4)) if t<SL2 else P_t(at=(X,FY),face=-1,yaw=.6,m=ME(18,.4,1.,0,1),cn=1,ca=1.75,p=(-14,72),c=(-52,96),h=(-84,112),fl=(96.,-4.,-.5),fr=(30.,-2.,0.),kn=-1.,hr=(14.,-52.),kr='faust',ar=1.5,br=1,hl=(-116.,-40.),kl='offen',bl=1,**eyes(-.1,.9,.5,.8,.3))
            return [('goyo',P_g(at=(lerp(1100.,1330.,u),FY-130*u),yaw=.4,**eyes(-.2,.7,.0,.6))),('gro',dict(at=(lerp(1700.,1330.,u),FY),face=1,px=.4,py=-.9)),('lan',dict(at=(lerp(1500.,2080.,u),FY-300*u),face=1,px=.8,rot=180*u)),('win',dict(at=(lerp(1300.,2230.,u),FY-160*u),px=.9)),('dog',dict(at=(lerp(1500.,1190.,u),FY+10),face=1,px=.9)),('tona',q)]
        L_+=[('goyo',P_g(at=(1330.,FY-132),yaw=.3,h=(0,-6),m=ME(20,.7,1.2,0,1),cheek=1.,brow=1.,hl=(-62.,-186.),hr=(62.,-186.),kl='faust',kr='faust',bl=-1,br=1,hat=1.,**eyes(1.))),('gro',dict(at=(1330.,FY),face=1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=-1.,ear=.0,o=.0)),('dog',dict(at=(1176.,FY+12),face=1,jaw=.45,px=.8,py=-.6,tilt=-.1,tail=.5,head=(2.,10.))),('lan',dict(at=(2030.,FY-470),face=-1,rot=-138.,wl=HIDE[0],wr=HIDE[1],eye=0.,o=.7,fl=(-30.,-20.,.3),fr=(66.,0.,-.5))),('win',dict(at=(2196.,FY-250),face=1,rot=48.,sq=.72,wl=HIDE[0],wr=HIDE[1],eye=0.,o=1.,cv=-1.,fl=(-34.,-10.,.6),fr=(40.,-14.,-.6)))]
        cd=dict(hr=(66.,-200.),kr='faust',ar=-.2,br=1,cn=1,ca=0.)
        SLD=dict(p=(-14,72),c=(-52,96),h=(-84,112),fl=(96.,-4.,-.5),fr=(30.,-2.,0.),kn=-1.,hr=(14.,-52.),kr='faust',ar=1.5,br=1,hl=(-116.,-40.),kl='offen',bl=1)
        KT=Ch((LIT2,P_t(at=(x,FY),face=-1,yaw=.6,m=ME(18,.4,1.,0,1),cn=1,ca=1.75,**SLD,**eyes(-.1,.9,.5,.8,.3)),1,'hold'),CUT(LIT2+4,P_t(at=(x,FY),yaw=-.1,sq=.9,p=(0,10),c=(0,12),h=(0,14),m=ME(14,.3,-.4),brow=1.,**cd,**eyes(.0,-.6,-.2,.8))),(LIT2+5,P_t(at=(x,FY),yaw=-.5,m=ME(12,.3,-.4),brow=1.3,**cd,**eyes(-.2,-.9,-.4,.7)),5,'pop'),(LIT2+14,P_t(at=(x,FY),yaw=.5,nod=-.4,m=ME(12,.5,-.5),brow=1.3,**cd,**eyes(-.2,.9,-.8,.7)),5,'soft'),(T2B,P_t(at=(x,FY),yaw=.4,m=ME(11,0,-.2),brow=.8,**cd,**eyes(.0,.8,-.2)),1,'hold'),(L1,P_t(at=(x,FY),yaw=.5,nod=.4,m=ME(11,0,.0),brow=.8,**cd,**eyes(.1,.9,.9)),5,'soft'),(L2,P_t(at=(x,FY),yaw=-.6,m=ME(11,0,.1),brow=(.9,.2),**cd,**eyes(.2,-.9,-.1)),5,'soft'),(L3,P_t(at=(x,FY),yaw=.5,nod=-.4,m=ME(11,0,.3),brow=.9,**cd,**eyes(-.1,.9,-.8)),5,'soft'),(IDE2,P_t(h=(0,-6),at=(x,FY),yaw=.1,m=ME(22,.25,1.3,0,1),brow=(-.1,.9),cheek=1.,**cd,**eyes(.3,.1,.05,1.,.35)),4,'pop'))
        L_+=[('tona',blink(KT(t),t,(L2-4,))),('ball',(1836.,FY-34,.3))];return L_
    if K<=t<L:   # the sea parts
        g,b,ph=GKW(t);X=g['at'][0]
        if t<SHOT-10:
            sw=sin(ph*pi);q=P_t(c=(8,-6*b),h=(10,-7*b),yaw=.6,m=ME(20,.2,1.2,0,1),brow=.6,cheek=1.,hr=(70.,-214.-4*b),kr='faust',ar=-.2,br=1,cn=1,ca=0.,hl=(-44+40*sw,-112.),kl='faust',bl=1,wind=-.5,**(eyes(.3,.8,-.1) if (t//30)%2 else eyes(1.)));q['happy']=0.;q.update(g)
        else:
            x=2950.;cd=dict(hr=(54.,-226.),kr='faust',ar=-.2,br=1,cn=1,ca=0.)
            q=Ch((SHOT-10,P_t(at=(x,FY),yaw=.6,m=ME(18,.2,1.1,0,1),brow=.4,hl=(-60.,-120.),**cd,**eyes(.1,.9,-.5)),1,'hold'),(SHOT-7,P_t(p=(-6,2),c=(-20,4),h=(-30,4),at=(x,FY),yaw=.6,m=ME(18,.2,1.1,0,1),brow=.4,hl=(-90.,-170.),kl='offen',bl=-1,fl=(-70.,-60.,1.2),fr=(6.,0.,0.),**cd,**eyes(.1,.9,-.5)),5,'soft'),(SHOT-1,P_t(p=(6,-6),c=(-6,-8),h=(-10,-8),at=(x,FY),yaw=.6,m=ME(20,.6,1.1,0,1),brow=.9,hl=(-90.,-150.),kl='offen',bl=-1,fl=(72.,-84.,-1.1),fr=(4.,0.,0.),toes=1.,**cd,**eyes(.0,.9,-.7)),3,'snap'),(THRU+1,P_t(h=(0,-6),at=(x,FY),yaw=.4,nod=-.3,m=ME(22,.9,1.2,0,1),brow=1.1,cheek=1.,hl=(-66.,-240.),kl='faust',bl=-1,**cd,**eyes(-.1,.7,-.6)),5,'pop'))(t)
        lx=q['at'][0]+80
        for i,(x,n,dy) in enumerate(ROW):
            h=clamp((560-abs(x-lx))/110.);h=EASE['pop'](h) if x>lx else h;j=-26*sin(pi*clamp(h))*(x>lx)*(0<h<1);L_.append((n,dict(at=(x,FY+dy+j),face=-1 if x>lx else 1,s=1. if n!='fan' else 1.55,wl=mixw(FLAP[0] if x>lx else REST[0],HIDE[0],h),wr=mixw(FLAP[1] if x>lx else REST[1],HIDE[1],h),eye=1. if h<.5 else 0.,px=.8,py=0.,cv=.5 if h<.5 else -.8,o=.0,ear=h*.6)))
        L_.append(('dog',dict(at=(X-190 if t<SHOT-10 else 2760.,FY+16),run=t*.62 if t<SHOT-10 else None,head=(0.,-10.),happy=1,tail=.6*sin(t*.8))))
        L_.append(('ringb',GLR))
        if t<SHOT: dr=abs(sin((t-K)*pi/14.));bx=(X+96+46*dr) if t<SHOT-10 else 3052.;L_+=[('tona',q),('ball',(bx,FY-34,bx/34.)),('ringf',GLR)]
        else:
            u=clamp((t-SHOT)/float(THRU-SHOT));p=(lerp(3052.,GLR,u),lerp(FY-34,RY,u)-90*4*u*(1-u)) if t<THRU else (GLR+22*(t-THRU),RY+4*(t-THRU)**2)
            L_+=[('tona',q)]+([('ball',(*p,t*.5)),('ringf',GLR)] if t<THRU+1 else [('ringf',GLR),('ball',(*p,t*.5))])
        return L_
    if M1<=t<F_+9999 and t<N:
        far=[('gro',dict(at=(3430.,FY-40),face=-1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=-1.)),('win',dict(at=(3300.,FY-20),face=-1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=-1.)),('lan',dict(at=(2700.,FY-50),face=1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=-1.))]
        if t<M2:
            if t<FL1: return [('gro',dict(at=(3430.,FY-40),face=-1,px=.7)),('win',dict(at=(3300.,FY-20),face=-1,px=.7)),('lan',dict(at=(2700.,FY-50),px=.7)),('goyo',P_g(at=(lerp(2600.,2960.,(t-M1)/8.),FY-8*(t%3)),yaw=.6,**eyes(1. if 0 else -.2,.9,-.4,.7))),('tona',P_t(at=(2700.,FY),yaw=.6,**eyes(.0,.9,.0)))]
            return far+[('ringb',GLR),('tona',P_t(at=(2820.,FY),yaw=.5,nod=-.4,m=ME(18,.8,.9,0,1),brow=1.2,cheek=1.,hl=(-60.,-200.),kl='offen',bl=-1,hr=(-20.,-214.),kr='faust',ar=-1.2,br=1,cn=1,ca=0.,**eyes(-.2,.9,-.7,.7))),('goyo',dict(P_g(at=(3010.,FY-190.),yaw=.2,nod=-.3,sq=.8,m=ME(16,.4,-1.,0,1),hl=(-80.,-190.),hr=(84.,-190.),kl='offen',kr='offen',bl=-1,br=1,fl=(-30.,10.,.3),fr=(40.,-10.,-.3),**eyes(1.)),spin=74.)),('ball',(3158.,RY+4,.6)),('ringf',GLR)]
        if t<M3:
            if t<FL2: return [('gro',dict(at=(3430.,FY-40),face=-1,px=.7,py=-.6)),('win',dict(at=(3300.,FY-20),face=-1,px=.7,py=-.6)),('lan',dict(at=(2700.,FY-50),px=.7)),('dog',dict(at=(lerp(2700.,3040.,(t-M2)/8.),FY-10-14*(t-M2)),px=.8,py=-.3))]
            return far+[('ringb',GLR),('goyo',P_g(at=(2760.,FY),yaw=.6,m=ME(16,.8,.6,0,1),brow=1.2,hl=(-70.,-220.),hr=(70.,-220.),kl='offen',kr='offen',bl=-1,br=1,**eyes(-.2,.9,-.6,.7))),('tona',P_t(at=(2940.,FY),yaw=.5,nod=-.4,m=ME(20,.9,1.1,0,1),brow=1.2,cheek=1.,hl=(-60.,-230.),kl='offen',bl=-1,hr=(56.,-214.),kr='faust',ar=-.2,br=1,cn=1,ca=0.,**eyes(-.2,.7,-.8,.7))),('dog',dict(at=(3170.,RY+74),rot=-14.,run=.4,ear=1.,tail=1.,jaw=.7,happy=1,ld=1)),('ringf',GLR)]
        if t<FL3: return [('gro',dict(at=(3430.,FY-40),face=-1,px=.7,py=-.9)),('win',dict(at=(3300.,FY-20),face=-1,px=.7,py=-.9)),('lan',dict(at=(2700.,FY-50),px=.7,py=-.9)),('goyo',P_g(at=(3030.,FY),yaw=.3,**eyes(.42,.6,.0))),('tona',P_t(at=(3030.,FY-94+30*(1-(t-M3)/8.)),yaw=.6,**eyes(.0,.9,.0))),('dog',dict(at=(3000.,FY-420+40*(1-(t-M3)/8.)),px=.8,py=.6))]
        return far+[('ringb',GLR),('tona',P_t(at=(3034.,FY-98),c=(8,0),h=(26,-2),yaw=.6,sq=.9,m=ME(18,.3,1.,0,1),brow=.8,cheek=1.,fl=(-30.,20.,.4),fr=(30.,20.,-.4),hl=(-80.,-150.),hr=(66.,-130.),kl='offen',kr='offen',**eyes(1.))),('goyo',P_g(at=(3030.,FY),yaw=.3,c=(0,8),h=(0,20),sq=.9,m=ME(11,0,-.7),brow=.2,hl=(-46.,-196.),hr=(46.,-196.),kl='griff',kr='griff',al=-1.4,ar=-1.7,bl=-1,br=1,chew=0.,**eyes(.5,.3,.5))),('dog',dict(at=(3040.,FY-404),sit=1.,jaw=.25,px=.4,py=-.4,tail=.6,cn=1)),('ball',(3166.,RY,t*.2)),('ringf',GLR)]
    if N<=t<O:
        x=1500.;cd=dict(hr=(62.,-176.),kr='platt',ar=.0,br=1,cn=1,ca=0.);u=t-N;j=abs(sin(u*.42)) if t<KNK else 0
        kn=t>=KNK;lk=t>=LOOKS
        KT=Ch((N,P_t(at=(x,FY),yaw=.0,m=ME(24,.9,1.3,0,1),cheek=1.,brow=1.,happy=1,hl=(-60.,-250.),kl='faust',bl=-1,**cd,**eyes(1.)),1,'hold'),(KNK,P_t(at=(x,FY),yaw=-.7,m=ME(14,.3,.0),cheek=.6,brow=1.2,hl=(-54.,-150.),kl='offen',**cd,**eyes(-.2,-.95,-.1,.7)),4,'pop'),(LOOKS-2,P_t(at=(x,FY),yaw=.5,nod=.1,m=ME(11,.1,-.3),cheek=.4,brow=1.,hl=(-46.,-116.),**cd,**eyes(.0,.9,.1,.8)),6,'soft'),(LOOKS+7,P_t(at=(x,FY),h=(-6,-4),yaw=.5,m=ME(16,.5,-1.2,0,1),cheek=0.,brow=1.5,hl=(-24.,-196.),kl='offen',al=-.9,bl=1,**cd,**eyes(-.4,.9,.1,.42)),4,'pop'),(GASP-6,P_t(at=(x,FY),c=(-6,-6),h=(-14,-12),yaw=.5,sq=1.08,m=ME(14,.9,-.4),cheek=.8,brow=1.5,hl=(-24.,-196.),kl='offen',al=-.9,bl=1,**cd,**eyes(-.4,.9,.1,.42)),4,'soft'),(GASP-1,P_t(at=(x,FY),c=(6,0),h=(14,2),yaw=.6,m=ME(9,.5,.0),cheek=.2,brow=1.3,hl=(-24.,-190.),kl='offen',al=-.9,bl=1,**cd,**eyes(-.3,.9,.1,.6)),2,'snap'))
        q=KT(t);q['at']=(x,FY-26*j);gx=1690.
        KG=Ch((N,P_g(at=(gx,FY),face=-1,yaw=.0,m=ME(22,.9,1.2,0,1),cheek=1.,brow=1.,happy=1,hl=(-90.,-226.),hr=(90.,-226.),kl='faust',kr='faust',bl=-1,br=1,hat=1.,**eyes(1.)),1,'hold'),(KNK+1,P_g(at=(gx,FY),face=-1,yaw=.6,m=ME(12,.2,.0),brow=1.,**eyes(.0,.95,-.1,.8)),4,'pop'),(LOOKS+3,P_g(at=(gx,FY),face=-1,yaw=.6,nod=.1,m=ME(11,0,-.6),brow=.8,**eyes(.1,.9,.2,.8)),6,'soft'))
        g=KG(t);g['at']=(gx,FY-22*(abs(sin(u*.42+1)) if t<KNK else 0));d=dict(at=(1300.,FY+10),face=1,sit=1.,happy=1 if t<KNK else 0,jaw=.8 if t<KNK else .0,tongue=.8 if t<KNK else 0.,px=-1. if KNK<=t<LOOKS else .8,py=-.6,tail=.8*sin(t*.9) if t<KNK else 0.,head=(0.,-12*j))
        far=[('gro',dict(at=(1960.,FY-40),face=-1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=.2)),('lan',dict(at=(1110.,FY-50),face=1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=.2)),('win',dict(at=(1820.,FY-10),face=-1,wl=HIDE[0],wr=HIDE[1],eye=0.,cv=.2))]
        return far+[('dog',d),('goyo',g),('tona',q)]
    if O<=t<P:  # he only wanted to sit down
        x=1420.;gx=1584.;far=[('gro',dict(at=(1960.,FY-40),face=-1,px=.8,py=.2 if t<SEEN else .5,cv=-.2)),('lan',dict(at=(1150.,FY-50),face=1,px=.8,py=.3,cv=-.2)),('win',dict(at=(1800.,FY+4),face=-1,px=.8,py=-.2 if t<SQU else .1,cv=-.3,eye=1. if not SQU<=t<SQU+99 else 1.2))]
        KT=Ch((O,P_t(at=(x,FY),c=(10,14),h=(20,22),yaw=.5,nod=.3,m=ME(11,.1,-.7),brow=1.1,hr=(70.,-126.),kr='platt',ar=.1,br=1,**eyes(.0,.8,.7,.8)),1,'hold'),(PUTD-4,P_t(at=(x,FY),p=(10,50),c=(40,62),h=(66,70),yaw=.6,nod=.4,m=ME(11,0,-.8),brow=1.,hr=(118.,-40.),kr='platt',ar=.5,br=1,fl=(-40.,0.,0.),fr=(50.,0.,0.),**eyes(.2,.8,.9)),7,'soft'),(PUTD+6,P_t(at=(x,FY),yaw=-.6,m=ME(12,.2,-.8),brow=1.3,hl=(-60.,-292.),hr=(64.,-288.),kl='offen',kr='offen',al=-1.2,ar=-1.9,bl=-1,br=1,**eyes(-.2,-.9,.0,.7)),7,'soft'),(SQU+3,P_t(at=(x,FY),h=(0,-8),yaw=.4,m=ME(14,.5,-.8,0,1),brow=1.5,hl=(-66.,-282.),hr=(70.,-282.),kl='offen',kr='offen',al=-1.2,ar=-1.9,bl=-1,br=1,**eyes(-.4,.95,.5,.42)),4,'pop'),(SEEN,P_t(at=(x,FY),c=(16,8),h=(30,14),yaw=.6,nod=.1,m=ME(12,.3,-.4),brow=1.3,hl=(-40.,-120.),hr=(40.,-130.),kr='offen',**eyes(-.2,.95,.4,.6)),7,'soft'),
          (PEEL,P_t(at=(x+4,FY),c=(24,10),h=(34,14),yaw=.6,nod=.2,m=ME(12,0,-.3),brow=.9,hl=(60.,-112.),hr=(94.,-108.),kl='griff',kr='griff',al=-.2,ar=.1,bl=-1,br=-1,**eyes(.1,.9,.5)),6,'soft'),(PEEL+3,P_t(at=(x-44,FY),p=(-16,8),c=(-40,16),h=(-58,20),yaw=.6,m=ME(16,.4,-1.,0,1),brow=-.1,ang=.5,hl=(20.,-126.),hr=(44.,-124.),kl='faust',kr='faust',bl=-1,br=-1,fl=(-50.,0.,0.),fr=(44.,0.,0.),**{k:v for k,v in eyes(.4,.9,.4).items() if k!='ang'}),12,'soft'),(OFF+2,P_t(at=(x-54,FY),c=(-8,0),h=(-14,0),yaw=.1,m=ME(14,.4,-.2),brow=1.2,hl=(-60.,-150.),hr=(64.,-150.),kl='griff',kr='griff',al=-.4,ar=-2.7,bl=1,br=-1,**eyes(-.2,.1,.6,.8)),4,'pop'),(IDE3,P_t(at=(x-54,FY),h=(0,-8),yaw=.1,m=ME(22,.4,1.3,0,1),cheek=1.,brow=1.1,hl=(-64.,-156.),hr=(68.,-156.),kl='griff',kr='griff',al=-.4,ar=-2.7,bl=1,br=-1,**eyes(-.2,.0,.2)),4,'pop'))
        SIT=dict(p=(0,54),c=(0,56),h=(0,58),fl=(-46.,-2.,-.3),fr=(64.,-2.,-.4),kn=-1.)
        KG=Ch((O,P_g(at=(gx+106,FY),yaw=-.5,m=ME(11,0,-.5),brow=.6,**eyes(.2,-.9,.2)),1,'hold'),(PUTD+2,P_g(at=(gx+106,FY),yaw=.3,m=ME(11,0,-.3),brow=.3,**eyes(.5,.4,.2)),6,'soft'),(PUTD+8,P_g(at=(gx+50,FY-8),yaw=.3,m=ME(11,0,-.3),brow=.3,**eyes(.5,.4,.2)),8,'soft'),(SITS,P_g(at=(gx,FY),h=(0,4),yaw=.3,m=ME(9,.4,-.2),brow=.2,**eyes(.7,.2,.3)),6,'soft'),(SQU,P_g(at=(gx,FY),**SIT,yaw=.2,m=ME(12,0,-.2),hl=(-50.,-50.),hr=(56.,-50.),**eyes(1.)),6,'fall'),(SQU+4,P_g(at=(gx,FY),**SIT,yaw=.0,m=ME(8,.1,-.2),brow=1.3,hl=(-50.,-50.),hr=(56.,-50.),**eyes(-.4,.0,.0,.45,0.,1.15)),3,'pop'),(FEEL,P_g(at=(gx,FY),**{**SIT,**dict(c=(-4,58),h=(-10,60))},yaw=-.6,m=ME(9,.1,-.3),brow=1.,hl=(-44.,-20.),kl='offen',hr=(56.,-50.),**eyes(-.1,-.9,.8,.7)),6,'soft'),(UP,P_g(at=(gx,FY),c=(20,8),h=(34,12),p=(4,0),yaw=-.7,m=ME(10,.2,-.5),brow=1.1,hl=(-20.,-50.),hr=(60.,-90.),kr='offen',**eyes(-.1,-.95,.5,.7)),7,'pop'),(PEEL+4,P_g(at=(gx,FY),c=(24,10),h=(40,14),p=(4,0),yaw=-.6,m=ME(14,.3,-.8,0,1),brow=1.2,hl=(30.,-70.),hr=(70.,-90.),kr='faust',kl='faust',**eyes(.0,-.95,.4,.7)),5,'soft'),(OFF+1,P_g(at=(gx+30,FY-10),c=(34,4),h=(56,8),yaw=.2,m=ME(18,.7,-1.,0,1),brow=1.4,hl=(-50.,-120.),hr=(90.,-150.),kr='offen',kl='offen',**eyes(1.)),3,'pop'),(OFF+9,P_g(at=(gx+30,FY),yaw=-.5,m=ME(11,0,-.3),brow=.7,hl=(-30.,-70.),kl='flach',**eyes(.1,-.9,.0)),7,'soft'))
        d=dict(at=(1150.,FY+12),face=1,px=.8,py=-.2 if t<SQU else .1,ear=.0 if t<SQU else .5)
        return far+[('dog',d),('tona',blink(KT(t),t,(PUTD+14,))),('goyo',KG(t))]
    if P<=t<Q:
        x=1500.;u=clamp((t-ROL0)/float(ROL1-ROL0));LL=lerp(60.,205.,EASE['soft'](u));r=sin(t*.9)*16 if ROL0<=t<ROL1 else 0.
        far=[('gro',dict(at=(1930.,FY-60),face=-1,px=.7,py=.3,cv=.4,rot=2*sin(t*.3))),('lan',dict(at=(1060.,FY-60),face=1,px=.7,py=.3,cv=.4))]
        T=P_t(at=(x,FY),yaw=.05+.25*sin(t*.2),nod=.3,h=(0,3*abs(sin(t*.9))),m=ME(8,0,.3,.9) if u<1 else ME(20,.3,1.2,0,1),brow=(.0,.0) if u<1 else (.9,.9),cheek=1.,hl=(-22.,-150.+r),hr=(24.,-150.-r),kl='flach',kr='flach',al=.1,ar=pi-.1,bl=1,br=-1,**eyes(.35 if u<1 else .0,sin(t*.12)*.7,.6 if u<1 else .1))
        return far+[('goyo',P_g(at=(x+190,FY-26),face=-1,yaw=.5,nod=.2,m=ME(11,0,.0),chew=1.,brow=.4,hl=(-34.,-60.),kl='flach',**eyes(.25,.8,.5))),('strand',(x,LL,u,r)),('dog',dict(at=(x-LL-96.,FY+12),face=1,jaw=.12,px=.7,py=.1,tail=.6*sin(t*.8),head=(-6.,-22.),lid=.3)),('tona',T),('win',dict(at=(x+LL+40.,FY+16),face=-1,wl=(-30.,-206.,-.6,.2,40.),wr=(-52.,-196.,-2.4,-.2,40.),eye=0.,hap=1.,cv=.7,rot=4*sin(t*.5)))]
    return L_
# ------------------------------------------------------------------ noises: (when, where, colour, how far, how long)
WH='#FFF0CE';TQ='#7CF0E0';RO='#FF9CC4'
NOI=[(PUF+1,1870.,FY-440,WH,260,8),(KO,1800.,FY-30,ORAL,1500,26),(B1,1620.,FY,ORAL,620,14),(B2,1420.,FY,ORAL,620,14),(B3,1220.,FY,ORAL,620,14),(BONK,1050.,760.,WH,1100,24),(YEL,1480.,FY-90,RO,700,16),(GO1,GLL,RY,TQ,1300,26),(TH1,1620.,FY,ORAL,900,16),(TH2,1980.,FY,ORAL,900,16),(TH2+5,1300.,FY-150,WH,700,14),
 (M1+1,2900.,FY,ORAL,900,12),(M1+5,3040.,FY,WH,700,10),(M2+1,2800.,FY,ORAL,900,12),(M2+5,3000.,FY,WH,700,10),(M3+1,3030.,FY,ORAL,900,12),(M3+5,3030.,FY-150,WH,700,10)]
NOI+=[(SL1+i*3,lerp(1180.,1650.,i/4.),FY,'#FFC96A',420,8) for i in range(5)]+[(SL2+i*3,lerp(1960.,1610.,i/4.),FY,'#FFC96A',420,8) for i in range(5)]
SX_=1400.;PEB=((K1,1),(K2,1),(K3,1),(K4,-1),(K5,-1),(K6,-1),(K7,-1))
NOI+=[(f,SX_+s*168.,FY-190,'#D2467F' if s>0 else ORAL,900,18) for f,s in PEB]
def tip(t):
    v=0.
    for f,s in PEB:
        if t>=f: u=t-f;v+=s*(.30 if s>0 else .235 if f!=K7 else .5)*(1-math.exp(-u/3.)*cos(u*.9))
    return clamp(v,-1.1,1.1)
# ------------------------------------------------------------------ the camera
def cam(t):
    if t<B: return Ch((0,(2.3,-30.,FY-262.),1,'hold'),(LOOKK-6,(1.02,250.,FY-250.),14,'soft'))(t)
    if t<C: return Ch((B,(.50,180.,300.),1,'hold'),(B+6,(.56,180.,360.),44,'soft'))(t)
    if t<E: return Ch((C,(1.35,1800.,FY-230.),1,'hold'),(EY1-4,(1.2,1800.,FY-250.),20,'soft'),(CEIL-4,(.80,1800.,340.),18,'soft'))(t)
    if t<F_: return Ch((E,(.95,1780.,720.),1,'hold'),(KO+4,(.92,1080.,730.),GO1-KO-6,'soft'),(GO1-4,(.98,760.,730.),8,'soft'))(t)
    if t<G or L<=t<M1 or K5-4<=t<M2 or K6-4<=t<M3 or K7-6<=t<N: return (1.55,SX_,FY-190.)
    if t<H: return Ch((G,(2.5,1510.,FY-280.),1,'hold'),(IDE,(2.8,1505.,FY-275.),4,'pop'))(t)
    if t<I:
        if t<LIT1: return Ch((H,(1.0,1160.,FY-220.),1,'hold'),(H+1,(1.0,1500.,FY-250.),LIT1-H-1,'soft'))(t)
        if t<T1B: return Ch((LIT1,(1.10,1560.,FY-270.),1,'hold'),(LIT1+2,(1.06,1560.,FY-275.),22,'soft'))(t)
        return Ch((T1B,(1.75,1630.,FY-235.),1,'hold'),(SEE1+8,(2.0,1640.,FY-240.),4,'pop'))(t)
    if t<K:
        if t<LIT2: return Ch((I,(.95,1950.,FY-260.),1,'hold'),(I+2,(.9,1740.,FY-280.),LIT2-I-3,'soft'))(t)
        if t<T2B: return Ch((LIT2,(1.08,1700.,FY-285.),1,'hold'),(LIT2+2,(1.04,1700.,FY-290.),22,'soft'))(t)
        return Ch((T2B,(1.6,1770.,FY-215.),1,'hold'),(IDE2,(1.9,1740.,FY-235.),4,'pop'))(t)
    if t<L:
        x=GKW(t)['at'][0] if 0 else GKW(min(t,SHOT-10))[0]['at'][0];a=(1.06,x+230.,FY-300.);b=(1.12,3080.,FY-300.);u=EASE['soft'](clamp((t-SHOT+34)/26.));return tuple(lerp(p,q,u) for p,q in zip(a,b))
    if t<N: return (1.18,3080.,FY-290.) if t<M3 else (1.12,3080.,FY-335.)
    if t<O: return Ch((N,(1.25,1540.,FY-240.),1,'hold'),(LOOKS-4,(1.7,1550.,FY-225.),12,'soft'))(t)
    if t<P: return Ch((O,(1.45,1540.,FY-205.),1,'hold'),(SQU,(1.75,1600.,FY-165.),5,'pop'),(UP,(1.6,1540.,FY-185.),12,'soft'),(OFF+3,(1.8,1410.,FY-215.),10,'soft'))(t)
    if t<Q: return Ch((P,(1.8,1510.,FY-190.),1,'hold'),(ROL0,(1.3,1510.,FY-215.),52,'soft'))(t)
    if t<R: return Ch((Q,(.98,120.,FY-250.),1,'hold'),(MEAS-4,(1.9,-60.,FY-265.),10,'soft'),(LKID-3,(1.6,70.,FY-250.),9,'soft'),(GO-3,(1.05,220.,FY-250.),14,'soft'))(t)
    if t<S: return Ch((R,(1.45,-40.,FY-230.),1,'hold'),(BOWS+10,(1.65,-30.,FY-175.),44,'soft'))(t)
    return Ch((S,(2.1,70.,FY-110.),1,'hold'),(ARCH+6,(1.9,60.,FY-120.),16,'soft'))(t)
def shake(t):
    s=[0.,0.]
    for f,a in((BOOM,46),(BONK,22),(GO1,12),(K3,8),(KNK,10),(KNK2,10),(SQU,18),(OFF,16),(TIPO,12),(FL1,10),(FL2,10),(FL3,10)):
        if f<=t<f+13: e=a*math.exp(-(t-f)/3.6);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    return s
def mode(t):
    if t<C or t>=Q: return 'out'
    if C<=t<PUF or LIT1<=t<BLW1 or LIT2<=t<L or FL1<=t<K5-4 or FL2<=t<K6-4 or FL3<=t<K7-6 or N<=t<GASP: return 'lit'
    if O<=t<Q: return 'dim'
    return 'dark'
# ------------------------------------------------------------------ putting it together
def sh(c,x,y,w): spot(c,x,y+6,w,w*.17,'#0C0418',.5)
def cndl(q,h):
    """where the candle stands, in the frame of whoever holds it"""
    a=q.get('ca',0.);p=q['hr'];return add(p,rot((0.,min(34.,h*.22)) if q['kr']!='platt' else (30.,-9.),a)),a
def fig(c,w,q,lw,t):
    if w=='ringb': return ringg(c,q,'back')
    if w=='ringf': return ringg(c,q,'front')
    if w=='ball': return ball(c,q[0],q[1],34,q[2],lw=lw,glow=.3)
    if w=='strand': return strand(c,q,lw)
    if w=='dog':
        sh(c,q['at'][0],min(FY+12,q['at'][1]) if q['at'][1]>FY-60 else FY+12,60);rt=q.get('rot',0.);c.save()
        if rt: c.translate(q['at'][0],q['at'][1]-60);c.rotate(rt);c.translate(-q['at'][0],-q['at'][1]+60)
        ld=(lambda G,x,y:ball(G.c,x+16,y+2,34,.4,lw=lw)) if q.get('ld') else (lambda G,x,y:candle(G.c,x+12,y+8,CH_(t),0.,0,t)) if q.get('cn') else None;dog(c,q,lw,t,ld);c.restore();return
    if w in BT:
        q['at'][1]>FY-90 and sh(c,q['at'][0],q['at'][1],52*BT[w]['s']);return bat(c,w,q,lw,t)
    q['at'][1]>FY-60 and sh(c,q['at'][0],max(q['at'][1],FY if q['at'][1]>FY-34 else 0),50 if w=='tona' else 62);sp=q.get('spin');h=CH_(t)
    def held(G,wl,al,wr,ar):
        if q.get('cn'): (x,y),a=cndl(q,h);candle(G.c,x,y,h,a,0,t,ember=1 if mode(t)=='dark' else 0)
    c.save()
    if sp: c.translate(q['at'][0],q['at'][1]-130);c.rotate(sp);c.translate(-q['at'][0],-q['at'][1]+130)
    if w=='goyo' and SQU<=t<OFF: # what is left of it, and where
        pass
    kid(c,w,q,lw,None,t,held=held if q.get('cn') and q['kr']!='platt' else None,hand=held if q.get('cn') and q['kr']=='platt' else None);c.restore()
def strand(c,q,lw):
    x,L_,u,r=q;y=FY-150.;w=lerp(15.,5.5,u);P0=[(x-L_-6,FY-112),(x-L_*.55,y+6+r*.2),(x-30,y+2-r*.3),(x+30,y+2+r*.3),(x+L_*.55,y+4-r*.2),(x+L_+6,FY-116)]
    G=Pic(c,lw,(0,0),SKI);G.group([(tube(P0,[w*.8,w,w*1.25 if u<1 else w,w*1.25 if u<1 else w,w,w*.8]),'#FFF0CE')],[(tube([add(p,(0,w*.45)) for p in P0],[w*.3]*6),'#E8C68A')])
def wax(c,t,lw):
    """a candle somebody has sat on"""
    G=Pic(c,lw,(0,0),SKI)
    if PUTD<=t<SQU: candle(c,1562.,FY+4,24.,0.,0,t);return
    gx=1584.
    if UP+1<=t<PEEL+3:
        u=clamp((t-UP)/6.);G.group([(blob([(gx-56,FY-128),(gx-38,FY-126),(gx-32,FY-96),(gx-36,FY-52),(gx-50,FY-44),(gx-62,FY-60),(gx-64,FY-100)]),'#FFF0CE')],[(blob([(gx-46,FY-120),(gx-36,FY-96),(gx-42,FY-56),(gx-50,FY-60),(gx-48,FY-96)]),'#E8C68A')]);line_(c,[(gx-54,FY-126),(gx-60,FY-138)],3.4,'#3A2230');return
    if PEEL+3<=t<OFF:
        u=clamp((t-PEEL-3)/float(OFF-PEEL-3));q=[p for w,p in people(t) if w=='tona'][0];hx,hy=q['at'][0]+q['hr'][0]+8,FY+q['hr'][1];a=(gx-40,FY-88);G.group([(tube([(hx,hy),lerpp((hx,hy),a,.5),a],[14-3*u,13-4*u,24-10*u]),'#FFF0CE')],[(tube([(hx,hy+7),add(lerpp((hx,hy),a,.5),(0,6)),add(a,(0,8))],[4,4,6]),'#E8C68A')]);return
    if OFF<=t<P:
        q=[p for w,p in people(t) if w=='tona'][0];a,b=add(q['at'],q['hl']),add(q['at'],q['hr']);m=(a[0]+b[0])/2;w_=10*math.exp(-(t-OFF)/5.)*cos((t-OFF)*.9);G.group([(tube([add(a,(-14,4)),(a[0]*.75+b[0]*.25,a[1]+16+w_),(m,a[1]+24+w_*1.6),(a[0]*.25+b[0]*.75,a[1]+16+w_),add(b,(14,4))],[9,12,13,12,9]),'#FFF0CE')],[(tube([(a[0],a[1]+10),(m,a[1]+31+w_*1.6),(b[0],b[1]+10)],[3,4,3]),'#E8C68A')])
def flpos(t,L_):
    """where it burns"""
    h=CH_(t)
    for w,q in L_:
        if w=='dog' and q.get('cn'): return q['at'][0]+118,q['at'][1]-132-h
        if w in SP and q.get('cn'): (x,y),a=cndl(q,h);p=add((x,y),rot((2.,-h-12),a));return q['at'][0]+q['face']*p[0],q['at'][1]+p[1]
    return None
def scr(p,k,cx,cy,s): return (p[0]-cx)*k+960+s[0],(p[1]-cy)*k+540+s[1]
def sparks(c,t,x,d):
    R=random.Random(t)
    for i in range(26): a=-R.uniform(.05,1.3);r0,r1=R.uniform(0,60),R.uniform(60,230);cl=('#FFF6D8','#FFC23A','#FF8A1F')[i%3];line_(c,[(x-d*cos(a)*r0,FY+sin(a)*r0),(x-d*cos(a)*r1,FY+sin(a)*r1*.8)],R.uniform(3,7),cl)
    star(c,x,FY-4,46+10*(t%2),t*.6,'#FFF6D8')
def inside(t,k,cx,cy,s,m):
    W_(0.);md=mode(t);lw=4.2+1.2/k;L_=people(t);B_=bm('hall',.75,-1000,-900,5800,2500,hall);w=put(B_,.75,-1000,-900,k,cx,cy,s);W_(0.);sc=(F_<=t<G or L<=t<M1 or K5-4<=t<M2 or K6-4<=t<M3 or K7-6<=t<N);top=540-(cy+60)*k<0 or 1
    f=flpos(t,L_) if md=='lit' else None;see=(-250-cy)*k+540>-60*1.
    def ch(c):
        if see: hangers(c,t,1 if md=='lit' else 0,max(-200.,cx-1100/k),min(3800.,cx+1100/k)) if not(K<=t<L) else hang2(c,t,f[0],cx,k)
        if sc:
            nl=sum(1 for g,s_ in PEB if s_<0 and t>=g);nr=sum(1 for g,s_ in PEB if s_>0 and t>=g);scale_(c,SX_,FY,nl,nr,tip(t),lw)
            for g,s_ in PEB:
                if g-6<=t<g: u=(t-g+6)/6.;Gp(c,3.6).group([(ell(SX_+s_*168,lerp(FY-520,FY-190,u*u),18,14),'#D2467F' if s_>0 else ORA)],keep=1.)
            return
        ringg(c,GLL,'back',-1) if E<=t<F_ and t<GO1 else None
        for w_,q in L_:
            if w_=='tona' and O<=t<P: fig(c,w_,q,lw,t);wax(c,t,lw);continue
            fig(c,w_,q,lw,t)
        if E<=t<F_: # by the sound of it
            if t<GO1: xs=((KO,1800.,0),(B1,1620.,120),(B2,1420.,120),(B3,1220.,120),(GO1,GLL,300));ringg(c,GLL,'front',-1) if 0 else None
            if KO<=t<GO1:
                for (a,x0,_),(b,x1,h) in zip(xs,xs[1:]):
                    if a<=t<b: u=(t-a)/float(b-a);y1=FY-34 if b!=GO1 else RY;ball(c,lerp(x0,x1,u),lerp(FY-34,y1,u)-h*4*u*(1-u),34,-t*.4,lw=lw)
                ringg(c,GLL,'front',-1)
            else: t<KO and ball(c,1800.,FY-34,34,0.,lw=lw);t>=GO1 and (ringg(c,GLL,'back',-1),ringg(c,GLL,'front',-1),ball(c,GLL-20*(t-GO1),RY+4*(t-GO1)**2 if t<GO1+9 else FY-34,34,-t*.4,lw=lw));t<KO and (ringg(c,GLL,'back',-1),ringg(c,GLL,'front',-1))
    a=layer(ch,m)
    if md=='lit':
        lean=clamp((t-LEAN)/6.)*(1.+.3*sin(t*2.)) if C<=t<PUF else 0.;lx,ly=scr((f[0],f[1]-24),k,cx,cy,s);g=1.+.035*sin(t*1.7)+.02*sin(t*2.9)-(.25*lean if C<=t<PUF else 0);rw=(760. if t<N else 520.) if not t<D else 640.;on=[x for x in(LIT1,LIT2,FL1,FL2,FL3) if 0<=t-x<3];on and (g:=g*1.12)
        o=shine(w,a,lx,ly,rw*k*(1+.02*sin(t*1.3)),g,1.40,(WL-cy)*k+540+s[1]);z=1. if t<N else .8;return over_(o,layer(lambda c:(flame(c,f[0],f[1],t,z*(1.-.3*lean),lean*1.6)),m))
    if md=='dim':
        o=over_(w,a);o=cv2.multiply(o,np.ones(o.shape,np.float32)*np.float32([.80,.45,.50]),dtype=cv2.CV_8U)
        q=layer(lambda c:([wax(c,t,lw)] if t<P else [strand(c,p,lw) for w_,p in L_ if w_=='strand']),m);full=over_(w,a);mk=((q[...,3]>200)&(np.abs(full.astype(np.int16)-q[...,:3]).max(-1)<14)&(q[...,2]>150));o[mk]=cv2.multiply(full,np.ones(4),scale=.90)[mk]
        if t<O+4: o=cv2.multiply(o,np.ones(4),scale=.25*(t-O+1))
        return over_(o,layer(lambda c:only_eyes(c,L_,t,see,cx,k),m))
    # nothing to see, so listen
    RR=[(t0,*scr((x,y),k,cx,cy,s),cl,rr*k,n) for t0,x,y,cl,rr,n in NOI if t0<=t<t0+n and (((x,y)[0]==SX_+168. or x==SX_-168.)==bool(sc))]
    o=echo(over_(w,a),RR,t);id_=skia.Matrix();o=over_(o,layer(lambda c:rings_(c,RR,t),id_))
    def ov(c):
        if not sc: only_eyes(c,L_,t,see,cx,k)
        if sc:
            a_=tip(t)*.26
            for sg,cl in((-1,ORA),(1,'#D2467F')):
                px,py=SX_+sg*170*cos(a_),FY-300+sg*170*sin(a_);[F(c,ell(px-34+(j%3)*34+(17 if j>2 else 0),py+110-(j//3)*22,17,13,.2),cl) for j in range(sum(1 for g,s_ in PEB if s_==sg and t>=g))]
            for g,s_ in PEB:
                if g-6<=t<g: u=(t-g+6)/6.;F(c,ell(SX_+s_*168,lerp(FY-520,FY-190,u*u),18,14),'#D2467F' if s_>0 else ORA)
        if E<=t<GO1+9 and KO<=t: pass
        if SL1<=t<LIT1 or SL2<=t<LIT2:
            q=[p for w_,p in L_ if w_=='tona'][0];sparks(c,t,q['at'][0]+q['face']*104,q['face'])
        for w_,q in L_:
            if w_=='tona' and q.get('cn') and t<IDE+99: (x,y),a_=cndl(q,CH_(t));p=add((x,y),rot((2.,-CH_(t)-12),a_));X,Y=q['at'][0]+q['face']*p[0],q['at'][1]+p[1];F(c,ell(X,Y,4,4),'#FF5A2A');F(c,ell(X,Y,13+2*sin(t*.5),13+2*sin(t*.5)),'#FF5A2A',.28)
        if BLW1<=t<BLW1+7 or PUF<=t<PUF+8: # smoke
            f0=BLW1 if t>=BLW1 else PUF;X,Y=(1512.,FY-196-186) if f0==BLW1 else (1872.,FY-206-200);[c.drawPath(ell(X+8*sin(i+t*.5),Y-16-i*22-(t-f0)*6,8+i*4,7+i*3),skia.Paint(AntiAlias=True,Color=col('#8A7BB8',.5*(1-(t-f0)/8.)),Style=skia.Paint.kStroke_Style,StrokeWidth=4)) for i in range(4)]
    return over_(o,layer(ov,m))
def hang2(c,t,lx,cx,k):
    """only those the light gets to put their hands up"""
    R=random.Random(12);n=int(4000./118.)
    for i in range(n):
        x=-200.+(i+.5)*118+R.uniform(-14,14);ph=R.random()*6;s=R.uniform(.86,1.12);R.randrange(2)
        if abs(x-cx)>1100/k: continue
        h=clamp((640-abs(x-lx))/110.);bat(c,'fan',dict(at=(x,-366.),up=1,s=s,wl=mixw(REST[0],HIDE[0],h),wr=mixw(REST[1],HIDE[1],h),eye=1. if h<.5 else 0.,px=.7,cv=.5 if h<.5 else -.5,rot=3*sin(t*.09+ph)),4.6,t)
def only_eyes(c,L_,t,see,cx,k):
    if see:
        if C<=t<E: hangers(c,t,0,only=True,vis=lambda i,x:EASE['pop'](clamp((t-CEIL-((i*7)%17))/4.)) if t>=CEIL else 0)
        else: hangers(c,t,0,max(-200.,cx-1100/k),min(3800.,cx+1100/k),only=True)
    for w,q in L_:
        if w in SP: keyes(c,w,q)
        elif w=='dog': deyes(c,q)
        elif w in BT: bat(c,w,q,5.,t,True)
# ------------------------------------------------------------------ in front of the door
CX_=-54.
def porter(t):
    b=dict(at=(-196.,FY));R0=dict(hl=(-70.,-150.));up=dict(kr='zeig',ar=0.,br=-1)
    n=lambda x,y:dict(head=(x,-306*1.24+y))
    if t<C: return Ch((0,dict(b,**R0,**n(14,10),yaw=.6,px=.6,py=.8,hr=(128.,-250.),**up),1,'hold'),(SCR,dict(b,**R0,**n(20,14),yaw=.6,px=.6,py=.8,hr=(146.,-234.),**up),3,'snap'),(SCR+3,dict(b,**R0,**n(24,16),yaw=.6,px=.6,py=.8,hr=(212.,-232.),**up),9,'lin'),(SCR+16,dict(b,**R0,**n(10,6),yaw=.6,px=.6,py=.6,hr=(150.,-268.),**up),6,'soft'),(TAPA-2,dict(b,**R0,**n(16,10),yaw=.6,px=.6,py=.6,hr=(176.,-238.),**up),2,'snap'),(TAPA+2,dict(b,**R0,**n(12,8),yaw=.6,px=.6,py=.6,hr=(168.,-272.),**up),3,'soft'),(TAPB-2,dict(b,**R0,**n(16,10),yaw=.6,px=.6,py=.6,hr=(176.,-238.),**up),2,'snap'),(LOOKK,dict(b,**R0,**n(14,6),yaw=.8,px=1.,py=.3,tilt=.08,jaw=.0,hr=(176.,-238.),**up),6,'soft'),(GIVE-8,dict(b,**R0,**n(16,8),yaw=.8,px=1.,py=.5,hr=(160.,-110.),kr='griff',ar=0.,br=-1),7,'soft'),(GIVE,dict(b,**R0,**n(24,10),yaw=.8,px=1.,py=.5,hr=(210.,-130.),kr='griff',ar=0.,br=-1),6,'soft'),(GIVE+8,dict(b,**R0,**n(10,4),yaw=.8,px=1.,py=.2,hr=(90.,-150.),kr='ruhe',ar=1.2,br=-1),7,'soft'),(BOOM-14,dict(b,**R0,**n(16,6),yaw=.8,px=1.,py=.2,hr=(200.,-240.),kr='flach',ar=0.,br=-1),6,'soft'),(BOOM-6,dict(b,**R0,**n(4,4),yaw=.6,px=.8,py=.2,hr=(100.,-230.),kr='flach',ar=0.,br=-1),6,'soft'))(t)
    if t<S:
        nd=10*abs(sin((t-NODP)*.7)) if NODP<=t<NODP+9 else 0
        q=Ch((Q,dict(b,**R0,**n(6,4),yaw=.7,px=.8,py=.2,hr=(90.,-150.),kr='ruhe',ar=1.2,br=-1),1,'hold'),(TAKE-6,dict(b,**R0,**n(22,10),yaw=.8,px=1.,py=.3,hr=(214.,-160.),kr='griff',ar=0.,br=-1),6,'soft'),(TAKE+3,dict(b,**R0,**n(18,10),yaw=.7,px=.8,py=.5,hr=(172.,-120.),kr='griff',ar=0.,br=-1),8,'soft'),(MEAS,dict(b,**R0,**n(24,16),yaw=.6,px=.6,py=.7,hr=(176.,-238.),kr='zeig',ar=0.,br=-1),6,'soft'),(THINL,dict(b,**R0,**n(44,34),yaw=.6,px=.7,py=.9,tilt=.14,jaw=.25,hr=(176.,-238.),kr='zeig',ar=0.,br=-1),7,'soft'),(LKID,dict(b,**R0,**n(20,8),yaw=.9,px=1.,py=.1,tilt=.0,jaw=.0,lid=.3,hr=(120.,-200.),kr='ruhe',ar=.6,br=-1),6,'soft'),(LCAN,dict(b,**R0,**n(24,16),yaw=.6,px=.6,py=.7,tilt=.05,lid=.1,hr=(120.,-200.),kr='ruhe',ar=.6,br=-1),6,'soft'),(NODP,dict(b,**R0,**n(16,8),yaw=.7,px=.9,py=.2,lid=.0,happy=0,hr=(96.,-150.),kr='ruhe',ar=1.2,br=-1),4,'soft'),
          (R,dict(b,**R0,**n(16,8),yaw=.6,px=.6,py=.4,hr=(90.,-150.),kr='ruhe',ar=1.2,br=-1),1,'hold'))(t);q['head']=(q['head'][0],q['head'][1]+nd)
        if t>=BOWS: u=clamp((t-BOWS)/float(TCH-BOWS));v=EASE['soft'](u);q.update(yaw=.6,px=.7,py=.5+.5*v,tilt=.62*v,pel=(-6*v,-132*1.24+58*v),chest=(26*v,-212*1.24+84*v),head=(16+70*v,-306*1.24+8+118*v),hl=(-60.,-150+70*v),hr=(96+10*v,-150+66*v),jaw=.0 if t<TCH else .7*EASE['pop'](clamp((t-TCH)/4.)),lid=0.)
        return q
    q=dict(b,at=(-236.,FY),pel=(-6.,-106.),chest=(26.,-180.),head=(92.,-250.),yaw=.7,px=.7,py=.9,tilt=.5,jaw=.6,hl=(-60.,-80.),hr=(110.,-90.),kr='ruhe',ar=1.2,br=-1)
    if t>=STB-2: u=EASE['pop'](clamp((t-STB+2)/5.));q.update(tilt=lerp(.5,.2,u),jaw=lerp(.6,.9,u),py=lerp(.9,.6,u))
    if t>=POINT: u=EASE['pop'](clamp((t-POINT)/6.));q.update(tilt=.1,jaw=lerp(.9,.35,u),hr=(lerp(110.,150.,u),lerp(-90.,-250.,u)),kr='zeig',ar=-1.3,br=1,happy=1)
    return q
def crowd3(t):
    """the three, outside"""
    P_t=lambda **k:P_('tona',**k);P_g=lambda **k:P_('goyo',**k)
    if t<B:
        x=520.;y=FY+26;c1=dict(hr=(70.,-150.),kr='faust',ar=-.2,br=1)
        KT=Ch((0,P_t(at=(x,y),face=-1,yaw=.6,m=ME(12,0,.2),brow=.7,**{**N_,**eyes(.05,.9,-.1)}),1,'hold'),(NODK-4,P_t(at=(x,y),face=-1,yaw=.6,m=ME(16,0,1.),brow=.5,cheek=1.,**{**N_,**eyes(.1,.9,-.3)}),6,'soft'),(GIVE-2,P_t(at=(x-150,y),face=-1,c=(14,2),h=(20,2),yaw=.6,m=ME(16,0,1.),brow=.6,cheek=1.,hr=(96.,-160.),kr='faust',ar=-.1,br=1,hl=(-36.,-112.),**eyes(.05,.9,.2)),11,'soft'),(GIVE+9,P_t(at=(x-130,y),face=-1,yaw=.4,m=ME(17,0,1.1),brow=.9,cheek=1.,hr=(66.,-190.),kr='faust',ar=-.2,br=1,hl=(-36.,-112.),**eyes(.0,.8,-.5)),7,'soft'))
        T=KT(t);nd=.8*abs(sin((t-NODK)*.7)) if NODK<=t<NODK+9 else 0;T['nod']=nd;T['head']=(T['head'][0],T['head'][1]+10*nd)
        G_=Ch((0,P_g(at=(x+170,y+6),face=-1,yaw=.6,m=ME(11,0,.0),chew=1.,**eyes(.4,.8,.0)),1,'hold'))(t);D_=dict(at=(x+350,y+14),face=-1,sit=1.,px=.8,py=-.3,tail=.4*sin(t*.5))
        return act('tona',T,t),act('goyo',G_,t),D_
    if t<C:
        r=[]
        for w,x0,x1,a in(('tona',430.,232.,B+2),('goyo',610.,226.,B+8)): r.append(run_(w,t,x0,x1,a,a+26 if w=='tona' else a+30,6.5,y=FY-6,yaw=.4,lean=8.,m=ME(14,0,.6),**eyes(.05,.8,-.1)));r[-1]['at']=(r[-1]['at'][0],FY-6-12*clamp((t-a-10)/16.))
        r[0].update(hr=(66.,-190.),kr='faust',ar=-.2,br=1);u=clamp((t-B-12)/24.);return r[0],r[1],dict(at=(lerp(780.,240.,u),lerp(FY+24,FY-14,u)),face=-1,run=t*.7 if u<1 else None)
    ANG=dict(m=ME(17,0,1.),cheek=1.,brow=1.)
    if t<GO:
        KT=Ch((Q,P_t(at=(206.,FY-8),face=-1,yaw=.4,**ANG,hr=(84.,-150.),kr='faust',ar=-.2,br=1,hl=(-36.,-112.),**eyes(.0,.8,-.2)),1,'hold'),(TAKE+3,P_t(at=(206.,FY-8),face=-1,yaw=.4,**ANG,hr=(24.,-140.),kr='griff',ar=pi-.5,hl=(-24.,-140.),kl='griff',al=.5,bl=1,br=-1,**eyes(.0,.8,-.2)),6,'soft'),(LKID,P_t(at=(206.,FY-8),face=-1,h=(0,-6),yaw=.2,tilt=.1,m=ME(21,.0,1.4),cheek=1.,brow=1.2,hr=(20.,-146.),kr='griff',ar=pi-.5,hl=(-20.,-146.),kl='griff',al=.5,bl=1,br=-1,**eyes(-.2,.5,-.5,1.2,-.3,1.12)),5,'pop'))
        KG=Ch((Q,P_g(at=(306.,FY-12),face=-1,yaw=.4,m=ME(12,0,.3),brow=.5,**eyes(.2,.8,-.1)),1,'hold'),(LKID+2,P_g(at=(306.,FY-12),face=-1,yaw=.2,tilt=-.1,m=ME(20,0,1.4),cheek=1.,brow=1.2,**eyes(-.1,.5,-.5,1.2,-.3,1.12)),5,'pop'))
        return act('tona',KT(t),t),act('goyo',KG(t),t),dict(at=(150.,FY+10),face=-1,sit=1.,px=.7,py=-.5,pr=1. if t<LKID else 1.25,tail=.6*sin(t*.7))
    if t<R:
        r=[]
        for w,x0,a in(('tona',206.,GO+2),('goyo',306.,GO)): q=run_(w,t,x0,x0+1100,a,a+24,3.,y=FY+20,yaw=.5,lean=2.,m=ME(13,0,.2),brow=.8,**eyes(.0,-.6 if w=='tona' else .5,-.1));q.update(hl=(-SP[w]['sw']-10,SP[w]['ch']+68),hr=(SP[w]['sw']+10,SP[w]['ch']+68),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1);r.append(q)
        u=clamp((t-GO-3)/22.);return r[0],r[1],dict(at=(150.+1100*u,FY+26),face=1,run=t*1.1)
    return None
def straww(t):
    if t<SETD:
        T=crowd3(t)[0]
        if t<TAKE: return T['at'][0]-T['hr'][0],T['at'][1]+T['hr'][1]+30,0.
        p=porter(t);a=add(p['at'],p['hr']);u=EASE['soft'](clamp((t-TAKE-2)/float(SETD-TAKE-3)));return lerp(a[0]+14,CX_,u),lerp(a[1]+34,FY+4,u),0.
    if t<BOWS: return CX_,FY+4,.03*sin(t*.4)
    u=clamp((t-BOWS)/float(TCH-BOWS));v=u**1.9;b=max(0.,t-TCH);return CX_,FY+4,pi*v-(.10*math.exp(-b/4.)*abs(sin(b*.9)) if t>=TCH else 0)
def outer(t,k,cx,cy,s,m):
    W_(0.);big=k>1.2;sc_=1.5 if big else .75;B_=bm('out3',sc_,-1000 if big else -2300,300 if big else -1300,2000 if big else 5000,1100 if big else 2900,outside);o=put(B_,sc_,-1000 if big else -2300,300 if big else -1300,k,cx,cy,s);W_(0.);lw=4.2+1.2/k
    op=0. if t<OPENS else EASE['soft'](clamp((t-OPENS)/12.)) if t<SHUT else 1-EASE['fall'](clamp((t-SHUT)/float(BOOM-SHUT))) if t<Q else EASE['soft'](clamp((t-Q+4)/11.));nt=0. if t<SCR+3 else clamp((t-SCR-3)/9.);lit_=t<BOOM
    def f(c):
        doorway(c,op,nt,False);inn=t>=B and t<C or Q<=t<GO;K3_=crowd3(t)
        def kids_():
            if not K3_: return
            T,G_,D_=K3_;held=None
            if GIVE<=t<C: held=lambda G,wl,al,wr,ar:candle(G.c,wr[0]+2,wr[1]+34,CH0*(1 if t<C else 1),0.,1,t)
            for w,q in sorted((('dog',D_),('goyo',G_),('tona',T)),key=lambda v:v[1]['at'][1]):
                sh(c,q['at'][0],q['at'][1],56);dog(c,q,lw,t) if w=='dog' else kid(c,w,q,lw,None,t,held=held if w=='tona' else None)
        if inn and t<C: # they are going in
            p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-3000,-2000,3000,3000));c.save();h_=EASE['soft'](clamp((t-B-26)/14.));kids_();F(c,rrect(60,FY-520,300,520,0),'#07020F',h_);c.restore()
        if t>=S:
            wq=dict(at=(226.,FY-6),face=-1,px=.6,py=.4)
            if t<JOY: t>=EYES and bat(c,'win',dict(wq,eye=EASE['pop'](clamp((t-EYES)/5.)) if not EYES+18<=t<EYES+21 else .05),5.,t,True)
        doorway_front(c,op,nt)
        if not(inn and t<C): kids_()
        q=porter(t);sh(c,q['at'][0],q['at'][1],60);skel(c,'port',q,3.8,None,t)
        if t<GIVE:
            u=EASE['soft'](clamp((t-GIVE+7)/7.));qx=q['at'][0]+q['hr'][0];qy=q['at'][1]+q['hr'][1];candle(c,lerp(CX_,qx+14,u),lerp(FY+4,qy+60,u),CH0,0.,1,t)
            t>=GIVE-8 and bhand(c,add(q['at'],q['hr']),0.,'griff',1.05,3.4,-1)
        if SCR+3<=t<SCR+13: R=random.Random(t);[F(c,ell(24+R.uniform(-30,30),FY-CH0+(t-SCR)*8*R.random()+6,4,4),STNL) for i in range(6)]
        if BOOM<=t<BOOM+8: [puffs(c,210+sg*170,FY-10,(t-BOOM)/8.,9,120.,'#8A7BD0',.35) for sg in(-1,1)]
        if Q<=t<S: x,y,ph=straww(t);straw(c,x,y,CH0,ph);TAKE<=t<SETD and bhand(c,add(q['at'],q['hr']),0.,'griff',1.05,3.4,-1)
        if t>=S:
            bx,by,bs=ballp(t);front=t>=ARCH;tr=1.2*sin(t*2.6)*math.exp(-abs(t-ARCH)/4.)
            if not front and t>=ROLB: sh(c,bx,by,30*bs);ball(c,bx,by-34*bs,34*bs,(t-ROLB)*.28 if t<STB else (STB-ROLB)*.28,lw=lw,glow=.8)
            straw(c,CX_+tr,FY+4,CH0,pi)
            if front: sh(c,bx,by,30*bs);ball(c,bx,by-34*bs,34*bs,(min(t,STB)-ROLB)*.28,lw=lw,glow=.8)
            if t>=JOY:
                u=t-JOY;y=FY+6-abs(sin(u*.34))*58;sh(c,226,FY+8,34);bat(c,'win',dict(at=(226.,y),face=-1,s=1.25,wl=OPEN[0] if (u//9)%2==0 else (-96.,-214.,pi+.9,-.6,96.),wr=HIDE[1],eye=0.,o=1.,cv=1.2,ear=.0),lw,t)
    a=layer(f,m);return over_(o,a)
def doorway_front(c,op,nt):
    """the slab in its groove, and the frame"""
    c.save();p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-3000,-3000,3000,3000));p.setFillType(skia.PathFillType.kEvenOdd);p.addRect(skia.Rect.MakeLTRB(66,FY-514,354,FY+4));c.clipPath(p,True);doorway(c,op,nt,False);c.restore()
    if op<1:
        c.save();c.clipRect(skia.Rect.MakeLTRB(60,FY-520,360,FY));x=60+300*op;F(c,rrect(x,FY-520,300,520,0),TER);[F(c,rrect(x+20+i*90,FY-500+j*126,80,116,8),TERL if (i+j)%2 else TERD) for i in range(3) for j in range(4)];[line_(c,[(x+150+sg*60-34,FY-300),(x+150+sg*60,FY-286),(x+150+sg*60+34,FY-300)],9) for sg in(-1,1)];line_(c,[(x+2,FY-520),(x+2,FY)],8);c.restore();edge(c,rrect(60,FY-520,300,520,0),7)
def ballp(t):
    u=clamp((t-ROLB)/float(ARCH-ROLB));v=clamp((t-ARCH)/float(STB-ARCH));v=1-(1-v)**2
    return (lerp(240.,CX_+73.,u),lerp(FY-26,FY+6,u),lerp(.80,.94,u)) if t<ARCH else (lerp(CX_+73.,CX_+10.,v),lerp(FY+6,FY+54,v),lerp(.94,1.08,v))
def frame(t):
    k,cx,cy=cam(t);s=shake(t);m=skia.Matrix();m.setAll(k,0,960-cx*k+s[0],0,k,540-cy*k+s[1],0,0,1)
    o=outer(t,k,cx,cy,s,m) if mode(t)=='out' else inside(t,k,cx,cy,s,m);W_(1.)
    if t<12: o=iris(o,(CX_-cx)*k+960,(FY-CH0-30-cy)*k+540,1300*sm(0,12,t)**1.3+2)
    if Q<=t<Q+4: o=cv2.multiply(o,np.ones(4),scale=(t-Q+1)/5.)
    if t>=IR: r=max(lerp(1300,190,sm(IR,IR+8,t)) if t<DARK-6 else 190*(1-sm(DARK-6,DARK,t)),0.);o=iris(o,(30-cx)*k+960,(FY-30-cy)*k+540,r)
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'cu3_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])))
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/cup3.jpg',frame,range(a,b_,n_),480,5)
    else: sheet('/tmp/cup3.jpg',frame,[int(x) for x in sys.argv[1:]],760,3)
