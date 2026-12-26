"""shh1.py: "Shh!" 1, the last dumpling. python3 shh_set.py; python3 shh1.py 10 40 .. -> /tmp/shh.jpg; lint; render a b"""
from shh_cast import *
from shh_set import *
from shh_set import GY
BG=None;T_='/home/claude/test/';LT=Lint();ST=940.                    # the line in the street they walk on
def Q(*b,**k):
    r=dict(N0)
    for a in b: a and r.update({x:v for x,v in a.items()})
    r.update(k);return r
# ------------------------------------------------------------------ what he can do
STEH=Q();SHUT=dict(lid=(1.,1.),ang=0.)
def eyes(l=.18,a=.35,px=.35,py=0.,pr=1.,eye=1.,r=None): return dict(lid=(l,l if r is None else r),ang=a,px=px,py=py,pr=pr,eye=eye)
WOW=eyes(-1.,0.,.2,0.,.62,1.08)
LAND=Q(pel=(-4.,-30.),chest=(10.,-58.),head=(20.,-116.),fl=(-34.,0.,0.),fr=(30.,0.,0.),hl=(-58.,-96.),kl='offen',hr=(34.,-6.),kr='faust',yaw=.7,nod=.35,sq=.94,tuft=-.3)
PEEK=Q(pel=(-2.,-44.),chest=(2.,-80.),head=(4.,-146.),fl=(-26.,0.,0.),fr=(24.,0.,0.),hl=(-44.,-46.),hr=(42.,-42.))
TURNB=Q(yaw=-.95,px=-.6,pel=(-2.,-54.),chest=(4.,-92.),head=(6.,-157.),hl=(-40.,-52.),hr=(40.,-52.))
JUMP=Q(WOW,pel=(0.,-64.),chest=(0.,-104.),head=(0.,-176.),sq=1.06,hl=(-62.,-136.),hr=(62.,-136.),kl='offen',kr='offen',fl=(-24.,-10.,.5),fr=(24.,-10.,-.5),tuft=.6,yaw=.2)
SHH=Q(pel=(2.,-52.),chest=(14.,-88.),head=(26.,-150.),yaw=.72,nod=.0,tilt=.06,hr=(58.,-92.),angr=-pi/2+.12,kr='zeig',hl=(-30.,-50.),fl=(-26.,0.,0.),fr=(26.,0.,0.),**eyes(.30,.75,.5,-.25))
SHH.update(ar=0.)
DUP=Q(pel=(-2.,-54.),chest=(4.,-92.),head=(8.,-157.),yaw=.7,nod=-.12,hr=(78.,-104.),kr='zeig',hl=(-44.,-48.),**eyes(.22,.55,.5,-.35))
BLEIB=Q(pel=(0.,-46.),chest=(4.,-82.),head=(8.,-146.),yaw=.55,nod=.05,hr=(62.,-74.),kr='flach',hl=(-50.,-72.),kl='flach',fl=(-28.,0.,0.),fr=(28.,0.,0.),**eyes(.2,.5,.5,-.3))
DA=Q(pel=(4.,-44.),chest=(16.,-76.),head=(30.,-136.),yaw=.75,nod=.4,hr=(66.,-34.),kr='zeig',hl=(-30.,-50.),fl=(-28.,0.,0.),fr=(30.,0.,0.),**eyes(.3,.7,.45,.5))
def rage(t):
    k=(t-778)/7.;i=int(k);u=k-i;s=1 if i%2 else -1;up=26*sin(pi*min(1,u*1.25))*(u<.8);z=2.4*(1 if t%2 else -1);return Q(pel=(3*s+z,-50.-4*sin(pi*u)),chest=(5*s-z,-88.-4*sin(pi*u)),head=(8*s+z*1.4,-152.-5*sin(pi*u)),tilt=.10*s,yaw=.1+.05*s,nod=.1,hl=(-50.+z,-92.-10*s),hr=(50.-z,-92.+10*s),kl='faust',kr='faust',fl=(-22.,-(up if s<0 else 0.),0.),fr=(22.,-(up if s>0 else 0.),0.),tuft=.5+.4*sin(t*2.2),**eyes(.42,1.0,0.,.1,.8))
def run_(ph,sp=1.,face_=None):
    """on his toes, very fast"""
    a=2*pi*ph;f=lambda p:(26*cos(p),-22*max(0,sin(p)),.7*max(0,sin(p))-.25*max(0,-cos(p))*(sin(p)>0));b=abs(sin(a+.6));return Q(pel=(-2.,-50.-7*b),chest=(14.,-86.-7*b),head=(30.,-146.-8*b),yaw=.85,nod=.12,tilt=.05,fl=f(a),fr=f(a+pi),hl=(-54.,-90.+4*sin(a)),hr=(-34.,-84.-4*sin(a)),kl='flach',kr='flach',br=1,**eyes(.3,.6,.6))
def tip(steps,t,**k):
    """on tiptoe: a knee up to the chin, a pause, a toe that asks the ground"""
    a,b=steps.foot(0,t),steps.foot(1,t);x=(a[0]+b[0])/2;up=max(-(a[1]-ST),-(b[1]-ST));lean=8 if up>4 else 0;L=lambda f:(f[0]-x,f[1]-(k.get('gy') or ST),f[2]);y=-53.-min(12.,up*.24);return x,Q(pel=(0.,y),chest=(6.+lean*.4,y-38),head=(12.+lean,y-103),yaw=.8,nod=.08,tilt=.03,fl=L(a),fr=L(b),hl=(-34.,y-44-up*.1),hr=(52.,y-46-up*.25),kl='sanft',kr='sanft',**eyes(.12,.25,.75))
# ------------------------------------------------------------------ when
RF=Steps([(18+4*i,i%2,70+58*i,262) for i in range(9)],air=4,lift=26)
TS=[206+17*i for i in range(7)];D0=770.;DS=Steps([(0,0,D0-16,ST),(0,1,D0+18,ST)]+[(TS[i],i%2,D0-16+52*(i+1)+(0 if i%2==0 else 0),ST) for i in range(6)],air=12,lift=66)
FX=[(0,60.),(262,560.),(296,690.)]                                # where the frog sits, from which picture on
def frogx(t):
    for (a,xa),(b,xb) in zip(FX,FX[1:]):
        if b-12<=t<b: return lerp(xa,xb,sm(0,1,(t-b+12)/12.))
    return [x for a,x in FX if a<=t][-1]
def hop(t):
    """height, legs, squash of her"""
    for b,_ in FX[1:]:
        if b-20<=t<b-12: u=(t-b+20)/8.;return 0.,0.,1-.20*sm(0,1,u)
        if b-12<=t<b: u=(t-b+12)/12.;return 250*4*u*(1-u),sin(pi*u)**.6,1.+.12*sin(pi*u)
        if b<=t<b+12: u=(t-b);return 0.,0.,1-.28*math.exp(-u/3.)*cos(u*1.0)
    return 0.,0.,1.
def boom(t):
    """what a landing frog does to everything else: how high it flies"""
    for b,_ in FX[1:]:
        if b<=t<b+11: u=(t-b)/11.;return 34*4*u*(1-u)*(1 if b==262 else 1.25)
        if b+11<=t<b+16: u=(t-b-11)/5.;return 7*4*u*(1-u)
    return 0.
def quake(t):
    for b,a in((262,11),(296,14),(HIC,16),(58,3)):
        if b<=t<b+9: e=a*math.exp(-(t-b)/3.);return e*(.4 if (t-b)%4<2 else -.4),e*(1 if (t-b)%2==0 else -1)
    return 0.,0.
NOTE=Ch((340,Q(TURNB,at=(1035.,ST)),1,'hold'),(340,Q(JUMP,yaw=-.8,px=-.7),4,'snap'),(350,Q(SHH),8,'pop'),(394,Q(PEEK,**WOW,yaw=.8,nod=-.2),6,'snap'),(436,Q(PEEK,face=1),6,'soft'))
# ------------------------------------------------------------------ him, over the whole film. returns (q, visible, on)
CX_=1640.                                                          # where the coin stands
def him(t):
    if t<18: return None
    if t<46:
        x=float(np.interp(t,[18,46],[70,560]));p=run_((t-18)/7.);return Q(p,at=(x,264.-7*abs(sin(2*pi*(t-18)/7.))))
    if t<58: u=(t-46)/12.;x=lerp(560,760,u);y=lerp(264,ST,u)-150*4*u*(1-u);return Q(at=(x,y),pel=(0.,-48.),chest=(4.,-84.),head=(12.,-146.),yaw=.7,tilt=.5*sin(pi*u),fl=(-20.,-22.,.6),fr=(20.,-26.,-.3),hl=(-60.,-122.),hr=(58.,-118.),kl='offen',kr='offen',tuft=.7,**eyes(.25,.6,.5,.3))
    if t<206:
        P=Ch((58,dict(LAND,sq=.80,head=(20.,-96.),chest=(8.,-48.),pel=(-4.,-26.)),1,'hold'),(60,LAND,9,'pop'),(100,Q(LAND,head=(20.,-120.),nod=.05,**eyes(.30,.5,.6,-.1)),8,'soft'),(112,Q(LAND,head=(18.,-122.),nod=0.,yaw=-.7,**eyes(.30,.5,-.6,-.1)),6,'pop'),(124,Q(LAND,head=(22.,-122.),nod=0.,yaw=.8,**eyes(.30,.5,.7,-.1)),6,'pop'),(136,Q(LAND,head=(26.,-124.),nod=-.05,yaw=.8,lid=(.44,.44),low=.22,ang=.6,px=.6,py=-.1),7,'pop'))
        return Q(act(P,t),at=(760.,ST))
    if t<340:
        x,p=tip(DS,t);j=boom(t);p=dict(p,at=(x,ST-j))
        if j>0: p.update(fl=(p['fl'][0],p['fl'][1]-0,.35),fr=(p['fr'][0],p['fr'][1],-.35),**WOW,sq=1.05,hl=(-56.,-112.),hr=(58.,-112.),kl='offen',kr='offen',tuft=.5)
        for b,_ in FX[1:]:
            if b+11<=t<b+22 : p.update(**WOW,pel=(p['pel'][0],p['pel'][1]+8*math.exp(-(t-b-11)/3.)))
        if t>=308: u=EASE['soft'](lin(308,330,t));k=dict(TURNB);p=mixv(Q(p),Q(k,fl=p['fl'],fr=p['fr'],at=p['at'],lid=(-.6,-.6),pr=.7,ang=0.),u)
        return p
    if t<520:
        X=1035.
        A=Ch((340,Q(TURNB,face=1,lid=(-.6,-.6),pr=.7,ang=0.),1,'hold'),(341,Q(JUMP,yaw=-.6,px=-.6),4,'snap'),(349,Q(WOW,PEEK,yaw=-.8,px=-.6),4,'fall') if 0 else (349,Q(PEEK,yaw=-.85,**WOW),4,'fall'))
        if t<356: return Q(act(A,t),at=(X,ST))
        B=Ch((356,Q(PEEK,yaw=.7),1,'hold'),(357,SHH,8,'pop'),(396,Q(PEEK,yaw=.85,nod=-.15,**WOW),5,'snap'),(404,Q(PEEK,pel=(-6.,-34.),chest=(-2.,-68.),head=(4.,-130.),hl=(-60.,-60.),hr=(-40.,-52.),yaw=.85,nod=-.2,sq=.95,**WOW),5,'soft'))
        if t<410: return Q(act(B,t),at=(X,ST),face=-1)
        # he throws himself on the noise
        tx=frogx(t)+150
        if t<416: u=(t-410)/6.;return Q(JUMP,at=(lerp(X,tx+68,u),lerp(ST,ST-70,u)-46*4*u*(1-u)),face=-1,yaw=.8,pel=(0.,-58.),chest=(16.,-92.),head=(34.,-150.),hl=(56.,-140.),hr=(66.,-112.),lfront=False,**{'tilt':.12})
        if t<438: s=THR(t);return Q(at=(tx+26+42*s,ST-66),face=-1,yaw=.75,pel=(0.,-52.),chest=(12.,-88.),head=(18.,-150.-3*sin(t*1.9)*(t<432)),tilt=.05,hl=(70.,-118.),hr=(74.,-84.),kl='offen',kr='offen',fl=(-14.,-6.,.5),fr=(18.,-2.,.6),lid=(1.,1.) if t<430 else (.1,.1),ang=.8 if t<430 else 0.,px=.3,py=0.,pr=.8,eye=1.,tuft=.3*sin(t))
        if t<446: u=(t-438)/8.;return Q(WOW,at=(lerp(tx+26,X-10,u),lerp(ST-66,ST,u)-26*4*u*(1-u)),face=1 if u>.5 else -1,yaw=.5,pel=(0.,-54.))
        C=Ch((446,Q(PEEK,yaw=.9,**WOW),1,'hold'),(478,Q(PEEK,yaw=.7,**eyes(.4,-.4,.3,.2)),10,'soft'))
        if t<486: return Q(act(C,t),at=(X-10,ST),face=1)
        D=Ch((486,Q(PEEK,yaw=.7),1,'hold'),(487,DUP,6,'pop'),(497,BLEIB,6,'pop'),(504,Q(BLEIB,hr=(62.,-58.),hl=(-50.,-56.),pel=(0.,-42.),head=(8.,-141.)),4,'pop'),(510,DA,6,'pop'))
        return Q(act(D,t),at=(X-10,ST),face=-1)
    if t<572:
        if t<547: u=(t-520)/27.;x=lerp(1035,1206,u) if 0 else lerp(1010,1090,u);ph=(t-520)/5.2;return Q(run_(ph),at=(lerp(880,1100,u),ST-10*u))
        if t<556: u=(t-547)/9.;return Q(at=(lerp(1100,1204,u),lerp(ST-10,754,u)-60*4*u*(1-u)),**AIRP(u))
        if t<560: return Q(LAND,at=(1204.,754.),sq=.86)
        u=(t-560)/12.;return Q(at=(lerp(1204,1440,u),lerp(754,CT,u)-96*4*u*(1-u)),**AIRP(u))
    if t<600: P=Ch((572,dict(LAND,sq=.84),1,'hold'),(574,LAND,6,'pop'),(588,Q(PEEK,**eyes(.35,.6,.8,0.)),7,'pop'));return Q(act(P,t),at=(1440.,CT))
    if t<642:
        x=1440+44*sm(600,612,t);M=Ch((600,Q(PEEK,**eyes(.35,.6,.8,0.)),1,'hold'),(606,Q(PEEK,hr=(60.,-60.),kr='griff',nod=.2,py=.4),5,'pop'),(618,Q(PEEK,hr=(66.,-34.),kr='sanft',pel=(4.,-40.),chest=(12.,-74.),head=(20.,-134.),nod=.35,**eyes(.2,.2,.6,.6)),5,'pop'),(625,Q(PEEK,WOW,yaw=.8,nod=.2,hr=(48.,-96.),kr="offen",hl=(-48.,-92.),kl="offen",px=.6,py=.6),5,'snap'),(634,Q(PEEK,pel=(6.,-42.),chest=(16.,-76.),head=(24.,-136.),nod=.4,hr=(62.,-14.),kr='flach',**eyes(.1,.1,.6,.7)),3,'snap'))
        return Q(run_((t-600)/6.),at=(x,CT)) if t<608 else Q(act(M,t),at=(1484.,CT))
    if t<770:
        if t<653: return Q(run_((t-642)/5.),at=(lerp(1484,1612,sm(642,652,t)),CT))
        R_=Ch((652,Q(PEEK,yaw=.85,**eyes(.25,.4,.8,.3)),1,'hold'),(653,Q(PEEK,pel=(2.,-44.),chest=(10.,-80.),head=(16.,-142.),nod=.15,hr=(30.,-70.),kr=KZ,**eyes(.3,.4,.8,.4)),8,'soft'),(664,lambda q:Q(PEEK,pel=(6.,-44.),chest=(16.,-79.),head=(22.,-141.),nod=.2,hr=(lerp(38,72,sm(664,690,q)),lerp(-64,-46,sm(664,690,q))),kr=((.2+.18*sin(q*.8),.2+.18*sin(q*.8+1.2),.2+.18*sin(q*.8+2.4)),.25,(-.95,.2)),sweat=lin(660,692,q),**eyes(.36,.5,.85,.5)),10,'soft'),(690,Q(PEEK,pel=(2.,-46.),chest=(8.,-82.),head=(12.,-146.),nod=0.,hr=(70.,-46.),kr=((.3,.3,.3),.3,(-.95,.2)),sweat=0.,**dict(WOW,px=.7,py=.4)),3,'snap'),(698,Q(PEEK,pel=(6.,-44.),chest=(16.,-79.),head=(22.,-141.),nod=.2,hr=(76.,-40.),kr='faust',**eyes(.4,.5,.85,.5)),3,'snap'),(708,Q(PEEK,hr=(46.,-104.),kr='faust',nod=.05,yaw=.6,**eyes(.12,0.,.55,.0)),7,'pop'),(714,Q(PEEK,hr=(48.,-104.),kr='offen',nod=.05,yaw=.6,**eyes(-.3,-.2,.5,.0,.8)),4,'pop'),(724,Q(PEEK,hr=(44.,-50.),kr='ruhe',yaw=.85,nod=.3,**eyes(-.4,-.2,.8,.6,.8)),7,'pop'),(738,Q(PEEK,yaw=-.9,hr=(40.,-50.),**eyes(-.1,0.,-.7,.2,.8)),9,'soft'),(752,Q(PEEK,yaw=-.9,hr=(40.,-50.),hl=(-50.,-60.),kl='faust',**eyes(.45,.9,-.7,.2,.8)),8,'pop'))
        return Q(act(R_,t),at=(1612.,CT))
    if t<822: return Q(mixv(Q(PEEK,yaw=-.9),rage(t),sm(770,778,t)),at=(1612.,CT))
    return him2(t)
KZ='sanft'
def AIRP(u): return dict(pel=(0.,-50.),chest=(6.,-86.),head=(16.,-148.),yaw=.8,tilt=.10-.2*u,fl=(-26.,-20.*(1-u),.7),fr=(24.,-26.*(1-u),-.2),hl=(-56.,-112.),hr=(56.,-108.),kl='offen',kr='offen',tuft=.5-u,**eyes(.2,.5,.7,.1))
def THR(t): return float(np.interp(t,[392,404,412,416,436],[0,.95,1.,1.,0.]))
def act(ch,t):
    """not everything at once: eyes, then trunk, then head, hands last"""
    B=ch(t);E=ch(t+2);Hd=ch(t-1);A=ch(t-2);r=dict(B)
    for k in('lid','ang','px','py','pr','low','eye'): r[k]=E[k]
    for k in('yaw','nod','tilt','tuft'): r[k]=Hd[k]
    for k in('hl','hr','kl','kr'): r[k]=A[k]
    b=sin(2*pi*t/40.);r['chest']=(r['chest'][0],r['chest'][1]-1.2*b);r['head']=(Hd['head'][0],Hd['head'][1]-2.*b);return r
# ------------------------------------------------------------------ the tower comes down, and he is everywhere
TX=2060.
def basket_pos(i,t):
    """storey i (4 is the lid): x, y, angle, on whom"""
    x0,y0=TX+3*(i%2),CT-46*i;b=boom(t) if t<340 else 0.;lean=0.
    if t<822:
        if 778<=t: k=(t-778)%7;lean=.020*i*sin((t-778)*.9)*lin(778,822,t);b+=4*max(0,1-k/3.)*(i>0)
        return x0+lean*160,y0-b*(1+.25*i),lean*1.2,None
    u=(t-822)/14.
    if t<836: a=sm(0,1,u)**1.4;return x0-(i*46)*sin(a*.75)-i*10*a,y0+(i*46)*(1-cos(a*.75))-6*i*a,-a*.55-.03*i*a,None
    H_=HOLD(t);land=(846,852,858,864,876)[i];tg=H_[i]
    s=(TX-(i*46)*sin(.75)-i*10,y0+(i*46)*(1-cos(.75))-6*i,-.55-.03*i)
    if t<land:
        v=(t-836)/float(land-836);h=(60,110,170,230,330)[i];return lerp(s[0],tg[0],sm(0,1,v)),lerp(s[1],tg[1],v)-h*4*v*(1-v),s[2]+(tg[2]-s[2]+(0 if i<2 else (-2*pi if i<4 else -4*pi)))*v,None
    return tg[0],tg[1],tg[2],i
def BAL(t):
    """one leg, two hands, a head, a foot"""
    w=sin((t-864)*.55)*math.exp(-max(0,t-884)/26.)+.25*sin((t-864)*.23);dip=10*sum(math.exp(-(t-l)/3.)*(t>=l) for l in(846,852,858,864,876));return Q(at=(1800.,CT),yaw=.1+.1*w,nod=-.06,pel=(4*w,-50.+dip*.5),chest=(8*w,-88.+dip*.7),head=(6*w,-153.+dip),tilt=.05*w,hl=(-74.+6*w,-96.+dip*.6-8*w),hr=(74.+6*w,-96.+dip*.6+8*w),kl='flach',kr='flach',fl=(-2.,0.,0.),fr=(62.+4*w,-44.+dip*.3-6*w,-.25),**(eyes(-1.,0.,0.,-.4,.6,1.05) if t<898 else eyes(-.6,-.1,.8,.1,.8) if t<924 else eyes(.34,-.5,.1,.3)))
def HOLD(t):
    q=BAL(t);x,y=q['at'];d=lambda p:(x+p[0],y+p[1]);a=d(q['hl']);b=d(q['hr']);h=d(q['head']);f=d(q['fr'][:2]);w=q['tilt'];return [(a[0]-34,a[1]-12,-.04+w),(b[0]+34,b[1]-12,.05+w),(h[0]-30*w,h[1]-66,w*1.6),(f[0]+16,f[1]-24,-.14+w),(h[0]-60*w,h[1]-112,w*2.2)]
def him2(t):
    if t<960:
        if t<830: return Q(WOW,at=(1612.,CT),yaw=.8,px=.7,**{k:JUMP[k] for k in('pel','chest','head','sq','hl','hr','kl','kr','fl','fr','tuft')}) if t<826 else Q(PEEK,WOW,at=(1612.,CT),yaw=.85)
        if t<838: u=(t-830)/8.;return Q(run_((t-830)/3.5),at=(lerp(1612,1800,sm(0,1,u)),CT),**{'smear':1})
        u=sm(838,846,t);p=mixv(Q(PEEK,WOW,yaw=.4,hl=(-40.,-120.),hr=(40.,-120.),kl='offen',kr='offen',at=(1800.,CT)),BAL(t),EASE['pop'](lin(838,858,t)));return Q(p,at=(1800.,CT))
    if t<OUT: return None
    if t<OUT+13: u=(t-OUT)/13.;return Q(at=(lerp(FE+30,FE+272,u),lerp(ST-60,SG,u)-120*4*u*(1-u)),**AIRP(u))
    if t<END-SLP: 
        P=Ch((OUT+13,dict(LAND,sq=.84),1,'hold'),(OUT+15,Q(PEEK,yaw=-.6,**eyes(.35,.0,-.5,.3)),8,'pop'),(OUT+30,Q(PEEK,yaw=-.85,nod=.2,**eyes(-.2,-.2,-.7,.7,.8)),8,'pop'),(OUT+42,Q(SITZ,yaw=-.7,nod=.2,hl=(-58.,-44.),kl='offen',**eyes(-.1,-.3,-.6,.6)),10,'soft'),(OUT+56,Q(SITZ,yaw=-.2,hr=(34.,-66.),kr='griff',hl=(-20.,-66.),kl='griff',nod=.2,**eyes(.1,-.4,0.,.7)),8,'pop'),(OUT+74,Q(SITZ,yaw=-.75,nod=-.1,hr=(34.,-66.),kr='griff',hl=(-20.,-66.),kl='griff',**eyes(.1,-.2,-.6,-.3)),8,'pop'),(OUT+92,Q(SITZ,yaw=-.4,nod=.1,hr=(34.,-62.),kr='griff',hl=(-20.,-62.),kl='griff',lid=(1.,1.),ang=-.4),8,'soft'),(OUT+104,Q(SITZ,yaw=-.75,nod=-.15,hl=(-52.,-122.),kl='offen',hr=(44.,-50.),**eyes(.3,-.2,-.6,-.5)),6,'snap'),(OUT+122,Q(SITZ,yaw=-.3,nod=.2,hr=(34.,-66.),kr='griff',hl=(-20.,-66.),kl='griff',**eyes(.1,-.3,0.,.6)),8,'pop'))
        q=Q(act(P,t),at=(FE+272,SG))
        if t>=OUT+136: b=abs(sin((t-OUT-136)*.55));q=Q(SITZ,at=(FE+272,SG),back=True,head=(2.,-122.-5*b),nod=0.,hl=(-22.,-78.-6*b),hr=(22.,-78.-6*b),kl='griff',kr='griff')
        return q
    b=herb(t);return Q(SITZ,at=(FE+196,SG-2),yaw=-.35,tilt=-.30-.02*b,nod=.25,head=(-12.,-116.-5*b),chest=(-3.,-62.-2*b),lid=(1.,1.),ang=-.3,hl=(-30.,-26.),kl='ruhe',hr=(34.,-22.),kr='ruhe')
SITZ=Q(pel=(0.,-20.),chest=(2.,-58.),head=(4.,-122.),fl=(-8.,-1.,-.2),fr=(34.,-1.,-.25),hl=(-40.,-24.),hr=(40.,-24.))
FE,SG=1640.,985.                                                  # where she sits in the end, and the ground there
HIC,EYE,WIDE,COIN,GIVE,NAP,GAPE,OUT=972,990,1012,1056,1096,1150,1176,1226;SLP=78;END=OUT+168+SLP
def herb(t): return sin(2*pi*t/72.)
# ------------------------------------------------------------------ the frog
def her(t):
    if t<240: return None
    if t<520:
        h,le,sq=hop(t);bl=0.
        L,R_=.45,.45
        if 372<=t<380: L=max(L,sin(pi*(t-372)/8.)**.5)
        if 382<=t<390: R_=max(R_,sin(pi*(t-382)/8.)**.5)
        if 505<=t<517: L=R_=max(L,sin(pi*(t-505)/12.)**.5)
        th=THR(t);w=1+.012*sin(2*pi*t/52.);lk=(.55,.3) if t<336 else (.75,.55)
        return dict(at=(frogx(t),ST+6),yaw=.55,sq=sq*w*(1-.04*th),lift=h,legs=le,lid=(L if th<.1 else lerp(.45,.12,th),R_ if th<.1 else lerp(.45,.12,th)),throat=th,px=lk[0],py=lk[1],corner=.15+.4*(484<t))
    if t<770:
        ch=t>=690;c_=0.;j=0.
        if 706<=t<744: c_=.5+.5*sin((t-706)*.9)
        g=sm(744,750,t)*(1-sm(752,758,t));bl=sin(pi*lin(744,756,t))**.5 if 744<=t<756 else 0.
        return dict(at=(560.,ST+6),yaw=.6,sq=1+.012*sin(2*pi*t/52.)+.018*c_-.03*g,lid=(.45,.45),blink=bl,throat=.32*(ch and t<750)*(1-.35*c_)+.5*g,cheek=.6*sm(750,762,t),corner=.15+1.1*sm(752,762,t),px=.7,py=.1)
    if t<EYE:
        a=sm(958,970,t);j=(t>=HIC)*(1-sm(HIC+8,HIC+13,t));return dict(at=(690.,ST+6),yaw=.55,throat=.75*a*(t<HIC),sq=1-.08*a*(t<HIC)+.10*j,jaw=.92*j,lid=(.45,.45) if t<962 else (.0,.0) if t<HIC+13 else (.2,.2),px=.6,py=0.,cheek=.0)
    q=dict(at=(FE,SG),yaw=.45,px=.75,py=-.35,lid=(.40,.40),cheek=.8,corner=.25,sq=1+.012*herb(t),throat=.22+.14*sin(t*.8)*(1-sm(1040,1052,t)))
    if t<COIN: q['blink']=sin(pi*lin(1034,1044,t))**.5 if 1034<=t<1044 else 0.;return q
    if t<NAP:
        p=0.
        for a in(1126,1136): p+=sin(pi*lin(a,a+8,t)) if a<=t<a+8 else 0.
        q.update(sq=1-.10*p,lid=(.45+.5*p,)*2,px=.4,py=.2,yaw=.25,corner=.25+.5*p);return q
    if t<OUT:
        j=EASE['pop'](lin(GAPE+6,GAPE+16,t));q.update(jaw=.95*j,throat=.15*(1-j),cheek=0.,yaw=lerp(.45,.1,j),px=lerp(.75,.1,sm(GAPE+2,GAPE+10,t)),py=lerp(-.35,.1,j),lid=(lerp(.4,.5,j),)*2,sq=1+.05*j);return q
    j=.95*(1-sm(OUT+3,OUT+9,t));u=t-OUT;q.update(jaw=j if j>.05 else 0.,cheek=0.,throat=0.,yaw=.5,px=.6,py=.3,lid=(.42,.42),corner=.15)
    if 74<=u<110: q.update(px=.75,py=.35,lid=(.15,.15),corner=.4)
    if 110<=u<118: q.update(lid=(.0,.0),py=-.2)
    if 118<=u<150: c_=.5+.5*sin((u-118)*.9);q.update(sq=1+.02*c_,cheek=.5,corner=.9,throat=.30*(1-.3*c_)*sm(118,124,u)*(1-sm(142,148,u)),lid=(.5,.5))
    if u>=150: q.update(corner=.7,lid=(.6,.6))
    if t>=END-SLP: q.update(lid=(1.,1.),yaw=.3,corner=.6,throat=.24+.10*herb(t),sq=1+.022*herb(t))
    return q
def coin(c,x,y,w=1.,lw=4.):
    G=Pic(c,lw);G.group([(ell(x,y,max(3.5,17*abs(w)),17),'#FFC93C')],[(ell(x+max(1,5*abs(w)),y+2,max(2,14*abs(w)),15),'#E89A24'),(rrect(x-4*abs(w),y-5,8*abs(w)+.1,10,1),'#B8701A')])
def cookq(t):
    p=(t%72)/72.;b=.5-.5*cos(2*pi*p);bu=sm(.1,.9,p)*(1-sm(.92,1.,p));q=dict(at=(2430.,928.),breath=b,bubble=.15+.85*bu,hat=0.,jolt=boom(t)*.55 if t<340 else 0.)
    if EYE<=t<WIDE: u=t-EYE;q.update(lid=0. if u>2 else 1.,px=0.,py=0.,bubble=0.,mouth=.55 if u>2 else 0.,hat=34*sin(pi*lin(2,12,u)),jolt=26*4*lin(2,11,u)*(1-lin(2,11,u)),nod=-.3,tilt=0.,breath=1.)
    elif WIDE<=t<GIVE: s_=sm(COIN+14,COIN+24,t);q.update(lid=.12 if t<COIN else .25,px=-1.,py=.25 if t<1038 else .75,bubble=0.,tilt=-.10,nod=.05,mouth=.18*(t<1036),smile=s_)
    elif GIVE<=t<NAP: q.update(lid=.3,px=-.8,py=.8,bubble=0.,tilt=-.16,nod=.2,smile=1.,arm='away')
    elif NAP<=t<GAPE: s_=sm(NAP,NAP+14,t);q.update(lid=lerp(.35,1.,s_),px=-.4,py=.6,bubble=.8*sm(NAP+15,NAP+26,t),tilt=lerp(-.06,.10,s_),smile=1.)
    if 440<=t<466: q.update(bubble=(1. if t<448 else 0.),mouth=.5*sin(pi*lin(448,462,t)),nod=-.35*sin(pi*lin(446,464,t)),breath=.9)
    return q
def AR(w,k):
    """from the hand back to his own shoulder: one arm, not three"""
    S_=(2292.,578.);m=((w[0]+S_[0])/2,(w[1]+S_[1])/2+46);e=(lerp(w[0],m[0],.75),lerp(w[1],m[1],.75)+6)
    return [(tube([w,m,S_],[27,36,48]),CSK),(tube([e,m,(lerp(m[0],S_[0],.6),lerp(m[1],S_[1],.6)-4),S_],[45,47,50,52]),CT_)] if k==0 else [(tube([(e[0]+16,e[1]+44),(m[0]+10,m[1]+46),(S_[0]-6,S_[1]+50)],[30,34,36]),CTD)]
def bighand(c,t,lw):
    """the cook's arm, from the right edge"""
    G=Pic(c,lw)
    if COIN<=t<COIN+40:
        K=Ch((COIN,(2100.,560.,0.),1,'hold'),(COIN+3,(1580.,624.,0.),11,'soft'),(COIN+18,(1580.,624.,1.),3,'soft'),(COIN+22,(1690.,500.,1.),9,'soft'),(COIN+31,(2200.,480.,1.),8,'fall'));x,y,g=K(t);k=((.35+.4*g,.4+.4*g,.5+.4*g),.10,(-.8,.3+.4*g));w=(x+36,y-10)
        if t>=COIN+18: coin(c,x-34,y+22,.9,lw*.8)
        G.group([(p,CSK) for p in handp(w,pi-.35,k,1.75,-1)]+AR(w,0))
    if GIVE<=t<NAP:
        K=Ch((GIVE,(2300.,560.,0.),1,'hold'),(GIVE+1,(1920.,SG-70,0.),13,'soft'),(GIVE+17,(2010.,SG-190,1.),6,'soft'),(GIVE+23,(1712.,SG-296,1.),7,'soft'),(GIVE+42,(2350.,500.,1.),11,'soft'));x,y,g=K(t);p=0.
        for a in(1126,1136): p+=sin(pi*lin(a,a+8,t)) if a<=t<a+8 else 0.
        y+=34*p;w=(x+40,y-14)
        if t<GIVE+17: full_basket(c,x-34,y+70,lw)
        G.group([(q_,CSK) for q_ in handp(w,pi-(.45 if g<.5 else .10),('griff' if g<.5 else 'flach'),1.75,-1)]+AR(w,0),AR(w,1),root=[(2292,578,56)])
BX=1886.
def full_basket(c,x,y,lw,n=3,lid=False):
    for i in range(n): dumpling(c,x-40+40*i,y-34,.62,0.,lw*.9)
    basket(c,x,y,0.,False,lw)
def bubble(c,x,y,b,lw):
    if b<.03: return
    r=8+30*b;G=Pic(c,lw*.7);G.group([(ell(x+r*.7,y-r*.5,r,r*.96),'#BFE6F5')],[(ell(x+r*.95,y-r*.2,r*.95,r*.9),'#8FCBE6',.75),(ell(x+r*.36,y-r*.9,r*.2,r*.14,-.6),'#FFFFFF')])
def inside(c,X):
    """who's sitting in there"""
    t=NOW[0];c.save();x,y=X(4,-18);c.translate(x,y);c.scale(.80,.80);q=Q(SITZ,yaw=0.,nod=0.,tilt=0.,hl=(24.,-52.),hr=(-22.,-46.),bl=-1,br=1,lfront=True,kl='faust',kr='faust',spoon=False,**(eyes(.42,0.,0.,0.) if t<GAPE+30 else eyes(.42,0.,.75,0.) if t<GAPE+34 else eyes(.2,-.1,.7,.8)));sl=1. if GAPE+18<=t<GAPE+21 else 0.
    if sl: q['lid']=(1.,1.)
    ninja(c,q,5.);G=Pic(c,3.5)
    for i,(a,b) in enumerate(((-62,-150),(58,-128),(-20,-196),(40,-190))): u=((t*.045+i*.27)%1.);G.group([(blob([(a,b+u*70-10,0),(a+6,b+u*70+2),(a,b+u*70+8),(a-6,b+u*70+2)]),'#BFE6F5')])
    c.restore()
NOW=[0]
def tongue(t):
    """from the left side of the world to the dumpling and back"""
    if OUT+108<=t<OUT+118:
        a=OUT+108;e=(FE+212,SG-300.);m=(FE+20,SG-196.);u=EASE['out']((t-a)/4.) if t<a+4 else 1-sm(a+4,a+10,t);return [m,(lerp(m[0],e[0],.3*u),lerp(m[1],e[1],.4*u)-10),(lerp(m[0],e[0],.7*u),lerp(m[1],e[1],.8*u)-14),(lerp(m[0],e[0],u),lerp(m[1],e[1],u))]
    if not 687<=t<697: return None
    u=EASE['out'](lin(687,690.5,t)) if t<692 else 1-sm(692,697,t);x=lerp(700,1690,u);return [(700,700),(lerp(700,x,.35),640+20*sin(t*2)),(lerp(700,x,.7),610),(x,612)]
# ------------------------------------------------------------------ the camera
def cam(t):
    if t<96: return (.79+.025*t/96.,1400.,478.+8*t/96.)
    if t<150: return (2.5+.10*sm(96,150,t),778.,846.)
    if t<206:
        u=sm(172,181,t);return (lerp(2.5,1.75,u),lerp(1730,2430,u),lerp(588,560,u))
    if t<340:
        x=lerp(DS.foot(0,206)[0]+90,DS.foot(1,306)[0]-20,sm(206,306,t));u=sm(312,334,t);return (lerp(1.55,1.18,u),lerp(x+60,870,u),lerp(812,745,u))
    if t<440: return (1.36+.05*sm(340,392,t)+.12*sm(410,420,t),850+20*sm(410,420,t),765.)
    if t<466: return (1.9,2430,560)
    if t<520: return (1.45,880.,775.)
    if t<572: u=sm(520,570,t);return (1.30,lerp(1010,1440,u),lerp(780,640,u))
    if t<600: return (1.7,1490,600)
    if t<642: return (2.3,1545,588)
    if t<706: return (2.55+.25*sm(642,690,t),1672.,590.)
    if t<722: return (2.6,1640,560)
    if t<770: return (1.5+.12*sm(722,770,t),590.,775.) if 730<=t<752 else (2.2,1640,575)
    if t<822: return (2.1-.3*sm(800,822,t),1660+60*sm(800,822,t),570.)
    if t<960: return (1.36+.05*sm(866,930,t),1900-10*sm(830,850,t),520+10*sm(866,930,t))
    if t<EYE: return (1.75+.15*sm(960,HIC,t),700.,770.)
    if t<WIDE: return (2.0+.12*sm(EYE+2,EYE+8,t),2430.,500.)
    if t<COIN: return (1.0+.06*sm(WIDE,COIN,t),1920.,610.)
    if t<GIVE: return (2.2,1640.,590.)
    if t<NAP: return (1.45,1740.,800.)
    if t<GAPE: return (1.9,2430.,520.)
    if t<OUT: return (1.6+.5*sm(GAPE+8,GAPE+30,t),1650.,820.)
    if t<END-SLP: return (1.75+.25*sm(OUT+40,OUT+130,t),1790.+30*sm(OUT+126,OUT+140,t),850.)
    u=sm(END-SLP,END-10,t);return (1.6-.62*u,lerp(1740,1830,u),lerp(810,548,u))
# ------------------------------------------------------------------ a picture
ROPES={}
def tails(c,t,h,lw):
    """red, two of them, out of the corner of her mouth"""
    x,y=h['at'];sq=h['sq'];w=1/sq**.62;G=Pic(c,lw);X=x+(.45*40*.9+128)*w;Y=y-206*sq
    for k,cl in((1,RDD),(0,RD)): a=.12*sin(t*.16+k);G.group([(tube([(X-14,Y+2),(X+8,Y+16),(X+16+k*16+20*a,Y+44),(X+12+k*22+44*a,Y+76-k*10)],[7,9,11,12]),cl)])
def scarf_run(n):
    r1,r2=Rope(7,11.5,1.1,.86),Rope(6,11.,1.2,.84);last=None
    for t in range(n):
        q=him(t)
        if not q: continue
        f=q['face'];x,y=q['at'];n_=(x+f*(q['chest'][0]-14),y+q['chest'][1]-12)
        if last and hypot(n_[0]-last[0],n_[1]-last[1])>170: r1.P=r2.P=None
        last=n_;fl=y+4;d=(-f*.75,.35);ROPES[t]=(r1.step(n_,t,d,fl),r2.step(n_,t,(-f*.5,.7),fl))
def draw_him(c,t,lw):
    q=him(t)
    if not q: return
    G=Pic(c,lw)
    if t in ROPES:
        for P,cl in((ROPES[t][1],RDD),(ROPES[t][0],RD)): G.group([(tube(P,[8,9.5,11,12]),cl)])
    ninja(c,q,lw,LT,t);LT.foot(t,'left',q['at'][0]+q['face']*q['fl'][0],q['at'][1]+q['fl'][1],q['fl'][1]>-.5 and 206<=t<306 and boom(t)==0);LT.foot(t,'right',q['at'][0]+q['face']*q['fr'][0],q['at'][1]+q['fr'][1],q['fr'][1]>-.5 and 206<=t<306 and boom(t)==0)
SC_=None
def inhand(c,t,lw):
    """the dumpling he holds, and the one he throws"""
    q=him(t);x,y=q['at'];u=t-OUT
    if 60<=u<104 or 126<=u<136: dumpling(c,x+7,y+q['hr'][1]+12,.62,0.,lw)
    elif 106<=u<112: v=(u-106)/6.;dumpling(c,lerp(x-52,FE+212,v),lerp(y-126,SG-300,v),.62,-1.2*v,lw)
def dustp(c,t,t0,x,y,s=1.,seed=1):
    u=(t-t0)/14.
    if not 0<=u<1: return
    G=Pic(c,3.5*s,(0,0),'#5B4389');R=random.Random(seed)
    for sg in(-1,1):
        for i in range(3): a=R.uniform(.05,.5);d=(26+90*EASE['out'](u))*s*(1+.35*i);r=(15-4*i)*s*(1-u)**.7*(.6+1.2*min(1,u*3));r>1 and G.group([(ell(x+sg*d,y-6-d*a*.45,r*1.25,r),'#E9D3E6')],[(ell(x+sg*d+r*.3,y-6-d*a*.45+r*.5,r*1.1,r*.8),'#C9AED6')])
def frame(t):
    global SC_;NOW[0]=t
    if SC_ is None: SC_=Scene(cv2.imread(T_+'shh_bg.png'),'#F4E8F6',(.30,-.26,'#3A2468',.42))
    k,cx,cy=cam(t);lw=min(6.5,4.6+1.5/k) if k>1 else 5.6
    def back(c):
        c.translate(0,0);lj=boom(t)*.0;lantern(c,1500,300-boom(t)*.5,.05*sin(t*.07)+.10*math.exp(-abs(t-262)/14.)*sin(t*.9)*(t>=262) if t<340 else .05*sin(t*.07));n=0
        if t<836: [basket(c,*basket_pos(i,t)[:3],i==4,lw) for i in range(5)]
        elif t>=960: [basket(c,TX+3*(i%2),CT-46*(i-(1 if t>=GIVE else 0)),0.,i==4,lw) for i in range(1 if t>=GIVE else 0,5)]
        q=him(t)
        if q and 572<=t<960: Pic(c,lw).clip(rrect(1346,CT,888,13,6),lambda:Pic(c,lw).fill(ell(q['at'][0]+6,CT+7,58,9),'#6B2E4A',.55))
        plate(c,1700,CT-boom(t)*.8,lw)
        if t<690: steam(c,1700,CT-76,t);dumpling(c,1700,CT-10-boom(t)*1.1,1.,.10*sin(t*1.3)*(boom(t)>0),lw)
        if 618<=t: 
            if t<634: coin(c,1548+3*sin(t*.8),CT-17,cos((t-618)*1.25),lw*.7)
            elif t<642: G=Pic(c,lw*.7);G.group([(ell(1548,CT-3,17,5),'#FFC93C')])
            elif t<COIN+18: G=Pic(c,lw*.7);G.group([(ell(1548,CT-3,17,5),'#FFC93C')],[(ell(1550,CT-1,16,4),'#E89A24')])
    L=[(back,dict(shadow=False))]
    L+=[(lambda c:cook(c,cookq(t),lw,LT,t),dict(ground=928.))]
    h=her(t)
    def frog_(c):
        if h: frog(c,h,lw*1.05,LT,t,inside if GAPE<=t<OUT else None)
        if EYE<=t<GAPE+6: tails(c,t,h,lw)
        if t>=END-SLP: bubble(c,h['at'][0]+26,h['at'][1]-232*h['sq'],.5-.5*cos(2*pi*(t-END+SLP)/72.),lw)
        if t<340: [dustp(c,t,b,x,ST+4,1.6,b) for b,x in FX[1:]]
    def ton(c):
        T=tongue(t)
        if T:
            G=Pic(c,lw);G.group([(tube(T,[15,13,12,14,24]),'#E9687C')],[(tube([(p[0],p[1]+9) for p in T],[6,5,5,6,8]),'#C24A62')]);(t>=690 if t<800 else t>=OUT+112) and dumpling(c,T[-1][0],T[-1][1]+(26 if t<800 else 14),.95 if t<800 else .62,-.3,lw)
    if h: L+=[(frog_,dict(ground=ST+6-h.get('lift',0.)*0))]
    if t>=GIVE+17: L+=[(lambda c:steam(c,BX,SG-50,t,.8),dict(shadow=False))]
    q=him(t);gy=None
    if q: gy=ST if (58<=t<547) else SG if t>=OUT else CT if t>=572 else ST if t<58 else 754.
    def him_(c): draw_him(c,t,lw);OUT+60<=t<OUT+136 and inhand(c,t,lw);t<150 and dustp(c,t,58,760,ST,1.,4)
    if q and 410<=t<446: L+=[(him_,dict(ground=ST,shadow=False))]
    elif q: L+=[(him_,dict(ground=gy,shadow=(56<=t<547 or t>=OUT),dark=.8))]
    if 836<=t<960: L+=[(lambda c:[basket(c,*basket_pos(i,t)[:3],i==4,lw) for i in(3,0,1,2,4)],dict(shadow=False))]
    if t>=GIVE+17: L+=[(lambda c:full_basket(c,BX,SG+22,lw,3 if t<OUT+56 else 2 if t<OUT+122 else 1),dict(ground=SG+22,dark=.7))]
    if COIN<=t<NAP: L+=[(lambda c:bighand(c,t,lw),dict(shadow=False))]
    if 687<=t<697 or OUT+108<=t<OUT+118: L+=[(ton,dict(shadow=False))]
    o=SC_.frame((k,cx,cy),L,BS,quake(t))
    if t>=END-16: r=max(0.,1250*(1-sm(END-16,END-2,t))**1.5);M=np.zeros((H,W),np.uint8);X,Y=(FE+170-cx)*k+960,(SG-130-cy)*k+540;cv2.circle(M,(int(X*8),int(Y*8)),int(r*8),255,-1,cv2.LINE_AA,3);o=cv2.multiply(o,cv2.merge([M]*3),scale=1/255.)
    return o
# the big picture starts at (X0,Y0): the scene must know
_f=Scene.frame
def _fr(s,cam,layers,bgscale=1.,shake=(0,0),front=None,quick=False):
    k,cx,cy=cam[:3];M=np.float32([[k/bgscale,0,960-cx*k+X0*k+shake[0]],[0,k/bgscale,540-cy*k+Y0*k+shake[1]]]);b=s.bg;w=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA if k/bgscale<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);z=Scene(w,s.tint,s.sh,s.rim);z.pre=True
    return _f2(z,cam,layers,shake)
def _f2(s,cam,layers,shake):
    k,cx,cy=cam[:3];o=s.bg;m3=skia.Matrix();m3.setAll(k,0,960-cx*k+shake[0],0,k,540-cy*k+shake[1],0,0,1);tint=np.array([int(s.tint.lstrip('#')[i:i+2],16) for i in(4,2,0)],np.float32)/255.
    for f,q in layers:
        S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m3);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);al=a[...,3]
        if q.get('ground') is not None and q.get('shadow',True):
            g=(q['ground']-cy)*k+540+shake[1];dx,sq,cl,sa=s.sh;T=np.float32([[1,dx,-dx*g],[0,sq,g*(1-sq)]]);z=cv2.warpAffine(al,T,(W,H));r=int(9*k)|1;z=cv2.blur(z,(2*r+1,r));z=cv2.threshold(z,96,255,cv2.THRESH_BINARY)[1];z=cv2.GaussianBlur(z,(0,0),1.3)
            z=cv2.multiply(z,sa*q.get('dark',1.));C=[int(cl.lstrip('#')[i:i+2],16) for i in(4,2,0)];Z=cv2.merge([z]*3);o=cv2.add(cv2.multiply(o,255-Z,scale=1/255.),cv2.multiply(np.full_like(o,C),Z,scale=1/255.))
        rgb=a[...,:3]
        if q.get('lit',True): rgb=cv2.multiply(rgb,(float(tint[0]),float(tint[1]),float(tint[2]),0.))
        A=cv2.merge([al]*3);o=cv2.add(cv2.multiply(o,255-A,scale=1/255.),rgb)
    return o
Scene.frame=_fr
if __name__=='__main__':
    scarf_run(END)
    if sys.argv[1]=='render': write(T_+f'shh_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),int(sys.argv[3]));LT.say()
    elif sys.argv[1]=='lint':
        S=skia.Surface(64,64)
        for t in range(int(sys.argv[2]),int(sys.argv[3])):
            h=her(t);h and frog(S.getCanvas(),h,5.,LT,t);draw_him(S.getCanvas(),t,5.)
        LT.say()
    else: sheet('/tmp/shh.jpg',frame,[int(x) for x in sys.argv[1:]])
