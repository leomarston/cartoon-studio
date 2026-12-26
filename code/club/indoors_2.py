# ================================================================== the lobby
KX=1500.
def ket4(t):
    b=dict(at=(KX,GH))
    if t<LAND:
        u=(t-LOB)/float(LAND-LOB);X,Y=lerp(560.,1080.,u),lerp(700.,GH,u**1.15)-60*sin(pi*u);r=P_('ketut',c=(-8,24),h=(-22,26),p=(0,30),yaw=.7,hl=(-120.,-330.),hr=(110.,-330.),kl='offen',kr='offen',bl=-1,br=1,fl=(70.,-60.,-.5),fr=(100.,-90.,-.5),m=MK(16,1.,.6,0,1),wind=-.8,hat=1.,brow=1.2,at=(X,Y),**eyes(-.4,.9,.2,.7));return r
    if t<FIRST:
        u=EASE['out']((t-LAND)/11.);X=lerp(1080.,KX,u);r=P_('ketut',p=(-10,30),c=(-38,40),h=(-52,44),yaw=.6,tilt=-.1,hl=(-140.,-250.),hr=(70.,-330.),kl='offen',kr='offen',br=1,fl=(-20.,0.,0.),fr=(80.,0.,-.25),m=MK(15,.6,.2,0,1),wind=-.6*(1-u),hat=.6,brow=1.,at=(X,GH),**eyes(-.3,.8,-.3,.8));return r
    j=[abs(sin((t-FIRST-6)*pi/7.))*46 if FIRST+6<=t<COMB-3 else 0.][0];sw=1 if ((t-FIRST-6)//7)%2 else -1
    K=Ch((FIRST,P_('ketut',yaw=0.,nod=-.4,c=(0,-6),h=(0,-10),hl=(-70.,-190.),hr=(70.,-190.),kl='offen',kr='offen',m=MK(13,.5,.2,0,1),brow=1.3,**{**b,**eyes(-.7,0.,-1.,.7)}),1,'hold'),
     (FIRST+5,lambda t:P_('ketut',yaw=.3*sw,tilt=.1*sw,c=(0,-8),h=(0,-14),hl=(-96.,-430.),hr=(96.,-430.),kl='faust',kr='faust',al=-1.7,ar=-1.4,bl=-1,br=1,happy=1,m=MK(20,1.,1.,0,1),brow=1.,**{**dict(b,at=(KX,GH-j),fl=(-22-10*sw,-j*.3,.3*sw),fr=(22-10*sw,-j*.3,.3*sw)),**eyes(1.)}),5,'pop'),
     (COMB,P_('ketut',yaw=.7,nod=-.1,tilt=.06,c=(4,-2),h=(10,-2),hr=(20.+10*sin(t*.8),-440.),ar=-2.6,kr='flach',br=1,hl=(-64.,-150.),m=MK(12,0,.8),brow=.8,cheek=1.,**{**b,**eyes(.4,.6,-.2)}),7,'soft'),
     (DING-6,P_('ketut',yaw=0.,nod=-.25,c=(0,-10),h=(0,-16),hl=(-72.,-176.),hr=(72.,-176.),kl='faust',kr='faust',al=.6,ar=pi-.6,m=MK(18,0,1.),happy=1,cheek=1.,brow=1.,**{**b,**eyes(1.)}),7,'pop'),
     (OPEN+8,P_('ketut',yaw=0.,nod=-.1,c=(0,-6),h=(0,-10),hl=(-72.,-176.),hr=(72.,-176.),kl='faust',kr='faust',al=.6,ar=pi-.6,m=MK(16,0,.4),brow=(1.2,.2),**{**b,**dict(eyes(.1,0.,0.),lid=(1.,.05))}),4,'pop'),
     (TURN,P_('ketut',yaw=.8,nod=-.3,c=(-2,0),h=(-4,-4),hl=(-66.,-160.),hr=(66.,-160.),m=MK(12,.2,-.4),brow=1.,**{**b,**eyes(-.4,.9,-.6,.7)}),6,'soft'),
     (WAVE,lambda t:P_('ketut',yaw=.6,nod=-.2,tilt=-.05,c=(-4,0),h=(-8,-4),hl=(-66.,-160.),hr=(92.,-400.),ar=-1.35,br=1,kr='offen' if (t-WAVE)%6<3 else 'griff',m=MK(16,.2,.6,0,1),brow=.9,**{**b,**eyes(.05,.7,-.4,.8)}),6,'pop'))
    return act('ketut',K,t)
# ================================================================== wet
LE,LK,LB,LT_=960.,1236.,1580.,1880.
SITB=dict(pel=(0.,-60.),chest=(-6.,-196.),head=(0.,-306.),hl=(-168.,-34.),hr=(160.,-34.),al=pi/2+.2,ar=pi/2-.2)
SITE=dict(pel=(0.,-34.),chest=(0.,-130.),head=(0.,-232.),fl=(-64.,2.,-.3),fr=(64.,2.,.3),hl=(-92.,-14.),hr=(92.,-14.),al=pi/2+.3,ar=pi/2-.3)
GT1=Gait('tove',W1,LT_,W1+15,LT_+230,GH,110.,36.);GT2=Gait('tove',W2,LT_+230,W2+15,LT_,GH,110.,36.);GT4=Gait('tove',DRY+8,LT_+440,DOWN2+4,LT_,GH,120.,36.);GT3=Gait('tove',IDEA+8,LT_,SUN+2,LT_+190,GH,110.,36.)
def to5(t):
    b=dict(at=(LT_,GH));h=dict(hl=(-60.,-226.),hr=(62.,-226.));kn=abs(sin((t-WET-9)*pi/6.)) if WET+9<=t<WET+21 else 0.
    if W1<=t<W1+18 or W2<=t<W2+18 or IDEA+8<=t<SUN+5:
        g=GT1 if t<W2 else GT2 if t<IDEA else GT3;r=P_('tove',yaw=.5,m=MK(10,0,-.2 if t<IDEA else .8),**eyes(.35,.9,.0));p,bb,ph=g(t);r.update(p);sw=sin(ph*pi)*18;r.update(chest=(6.,-338.-5*bb),head=(12.,-452.-6*bb),hl=(-58.+sw,-222.),hr=(66.-sw,-222.));return r
    if t<W1:
        K=Ch((WET,P_('tove',yaw=0.,m=MK(10,0,-.3),**{**b,**h,**eyes(.45,0.,.05)}),1,'hold'),(WET+6,P_('tove',yaw=0.,nod=.4,m=MK(9,0,-.3),**{**b,**h,**eyes(.4,0.,.9)}),4,'soft'),(WET+22,P_('tove',yaw=-.4,nod=-.1,m=MK(10,0,-.3),**{**b,**h,**eyes(.4,-.7,-.1)}),6,'soft'),
         (POPP+6,P_('tove',yaw=-.4,nod=-.35,m=MK(10,0,-.4),**{**b,**h,**eyes(.25,-.7,-.7)}),7,'soft'),(OVER+6,P_('tove',yaw=0.,nod=-.45,m=MK(10,0,-.5),brow=.4,**{**b,**h,**eyes(.2,0.,-1.)}),6,'soft'),(W1-6,P_('tove',yaw=.4,m=MK(10,0,-.4),**{**b,**h,**eyes(.42,.9,.1)}),5,'soft'))
        r=act('tove',K,t);r['fl']=(-20.+13*kn,0.,0.);r['fr']=(20.-13*kn,0.,0.);return r
    if t<W2: b=dict(at=(LT_+230,GH));K=Ch((W1+18,P_('tove',yaw=.1,nod=-.1,m=MK(10,0,-.2),**{**b,**h,**eyes(.4,.0,-.1)}),1,'hold'),(W2-8,P_('tove',yaw=-.3,nod=-.4,m=MK(10,0,-.6),**{**b,**h,**eyes(.35,-.3,-1.)}),5,'soft'));return act('tove',K,t)
    if t<IDEA+8:
        K=Ch((W2+18,P_('tove',yaw=0.,m=MK(10,0,-.5),**{**b,**h,**eyes(.45,0.,.0)}),1,'hold'),(THINK-1,P_('tove',yaw=.1,nod=-.35,m=MK(10,0,-.4),brow=.3,**{**b,**h,**eyes(.2,.1,-1.)}),5,'soft'),(THINK+7,P_('tove',yaw=-.3,nod=-.25,tilt=.06,m=MK(9,0,0.,-.4),brow=(.9,.1),**{**b,**h,**eyes(.15,-.6,-.9,.9,0.,1.,.35)}),6,'soft'),(IDEA,P_('tove',yaw=.1,tilt=-.05,m=MK(13,0,1.1,.4),brow=.8,cheek=1.,**{**b,**dict(h,hr=(124.,-436.),kr='eins',ar=-1.5,br=1),**eyes(.35,.3,.05)}),6,'pop'));return act('tove',K,t)
    if t>=DRY+8:
        r=P_('tove',yaw=.4,m=MK(10,0,-.4),brow=.4,**eyes(.25,.9,.2));p,bb,ph=GT4(t);r.update(p);sw=sin(ph*pi)*18*(t<DOWN2+4);r.update(chest=(4.,-338.-5*bb),head=(9.,-452.-6*bb),hl=(-60.+sw,-224.),hr=(64.-sw,-224.));return r
    x=LT_+190+250*EASE['soft']((t-WRIG)/9.);by=6*abs(sin((t-WRIG)*.9))*(WRIG<=t<WRIG+9);b=dict(at=(x,GH+34));s=dict(pel=(-6.,-26.-by),chest=(-74.,-150.-by),head=(-124.,-256.-by),tilt=-.34,hl=(-176.,-6.),hr=(-120.,4.),al=pi/2+.4,ar=pi/2+.3,bl=-1,br=-1,kl='flach',kr='flach',fl=(150.,-2.,-1.1),fr=(172.,-14.,-1.0),kn=-1.,sit=1)
    K=Ch((SUN+5,P_('tove',yaw=.3,m=MK(12,0,.8),**{**dict(b,at=(LT_+190,GH)),**h,**eyes(.4,.3,.0)}),1,'hold'),(SUN+6,lambda t:P_('tove',yaw=.3,nod=-.5,m=MK(14,0,1.),happy=1,cheek=1.,brow=.4,**{**b,**s,**eyes(1.)}),9,'pop'),
     (WRIG-12,lambda t:P_('tove',yaw=.3,nod=-.4,m=MK(10,0,-.3),cheek=1.,**{**b,**s,**dict(eyes(.5,.2,-.9),lid=(1.,.42))}),5,'soft'),(WRIG+4,lambda t:P_('tove',yaw=.3,nod=-.5,m=MK(15,0,1.1),happy=1,cheek=1.,brow=.4,**{**b,**s,**eyes(1.)}),7,'soft'),
     (TINY+4,lambda t:P_('tove',yaw=-.5,nod=-.1,m=MK(10,0,.2),**{**b,**s,**eyes(.3,-.9,-.3)}),6,'soft'),(DRY,P_('tove',yaw=-.4,m=MK(10,0,-.4),brow=.4,**{**dict(h,at=(LT_+440,GH)),**eyes(.25,-.9,.2)}),8,'soft'))
    r=act('tove',K,t);r['kn']=-1. if SUN+9<t<DRY+4 else None;r['sit']=1 if SUN+10<t<DRY+4 else 0;return r
def es5(t):
    b=dict(at=(LE,GH));sc=lambda t:14*sin(t*1.1)
    K=Ch((WET,P_('esi',yaw=0.,tilt=.1,m=MK(14,.2,-.6),brow=.6,**{**b,**SITE,**eyes(.55,.2,.2,.9,0.,1.,.0)}),1,'hold'),
     (POPP,P_('esi',yaw=.5,nod=-.3,m=MK(13,.2,-.5),brow=.8,**{**b,**SITE,**eyes(-.1,.8,-.8,.8)}),6,'soft'),(SNAP3+3,P_('esi',yaw=.5,nod=.0,sq=.95,m=MK(14,0,-1.),brow=.1,**{**b,**SITE,**eyes(.42,.8,-.1)}),6,'soft'),
     (W1+4,P_('esi',yaw=.8,nod=-.1,m=MK(12,0,-.6),**{**b,**SITE,**eyes(.25,1.,-.2)}),6,'soft'),(SUN+10,P_('esi',yaw=.8,nod=.0,c=(0,0),m=MK(12,.25,-.3),brow=1.,**{**b,**SITE,**eyes(-.3,1.,.1,.8)}),6,'pop'),
     (GRIN,P_('esi',yaw=.5,m=MK(20,.3,1.1,0,1),brow=.8,cheek=1.,**{**b,**SITE,**eyes(.25,.8,.0)}),6,'pop'),
     (GRIN+9,lambda t:P_('esi',yaw=-.2,nod=-.2,tilt=-.12,hr=(96.,-356.),kr='offen',ar=-1.4,br=1,hl=(52.,-212.+sc(t)),kl='faust',al=.0,bl=1,lb=False,m=MK(18,.5,1.,0,1),happy=1,cheek=1.,**{**b,**eyes(1.)}),7,'pop'),
     (SHOW1+3,lambda t:P_('esi',yaw=-.1,nod=-.4,tilt=0.,hr=(96.,-356.),kr='offen',ar=-1.4,br=1,hl=(52.,-212.),kl='faust',al=.0,bl=1,m=MK(12,0,-.5),brow=.2,**{**b,**eyes(.35,.0,-1.)}),4,'snap'),
     (SHOW1+10,lambda t:P_('esi',yaw=.4,nod=-.4,tilt=.06,c=(6,-4),h=(10,-6),hr=(132.,-400.),kr='flach',ar=-1.2,br=1,hl=(-60.,-150.),kl='faust',m=MK(13,0,-.4,.4),brow=.2,**{**b,**eyes(.4,.7,-.9)}),4,'pop'),
     (SHOW2,lambda t:P_('esi',yaw=-.2,nod=-.2,tilt=-.12,hl=(-96.,-356.),kl='offen',al=pi+1.4,bl=-1,hr=(-46.,-212.+sc(t)),kr='faust',ar=pi,br=-1,m=MK(18,.5,1.,0,1),happy=1,cheek=1.,**{**b,**eyes(1.)}),6,'pop'),
     (TINY,P_('esi',yaw=.6,nod=-.3,hl=(-86.,-110.),hr=(86.,-110.),m=MK(12,.15,0.),brow=.7,**{**b,**eyes(.05,.9,-.6)}),7,'soft'),(DOWN1,P_('esi',yaw=.7,nod=.0,hl=(-86.,-110.),hr=(86.,-110.),m=MK(12,0,-.5),brow=.6,**{**b,**eyes(.15,.95,.0)}),9,'soft'))
    return act('esi',K,t)
def ke5(t):
    b=dict(at=(LK,GH));h=dict(hl=(-62.,-140.),hr=(62.,-140.));gulp=lambda t:.75+.25*sin(t*.9)
    K=Ch((WET,P_('ketut',yaw=0.,hat=-2.2,c=(0,8),h=(0,14),m=MK(13,0,-.9),**{**b,**h,**eyes(.42,0.,.05)}),1,'hold'),
     (WET+14,P_('ketut',yaw=0.,hat=-2.2,c=(0,6),h=(0,10),hl=(-62.,-150.),hr=(24.,-436.),kr='flach',ar=-2.4,br=1,m=MK(12,0,-.4),brow=.4,**{**b,**eyes(.35,.2,-.6)}),6,'soft'),(WET+20,P_('ketut',yaw=0.,hat=1.4,c=(0,0),h=(0,0),hl=(-62.,-150.),hr=(70.,-420.),kr='flach',ar=-1.8,br=1,m=MK(12,0,.4),brow=.5,**{**b,**eyes(.3,.2,-.2)}),4,'pop'),
     (POPP+4,P_('ketut',yaw=.4,nod=-.35,hat=.4,m=MK(12,.2,-.5),brow=.8,**{**b,**h,**eyes(-.1,.6,-.9,.8)}),6,'soft'),(SNAP3+5,P_('ketut',yaw=.4,sq=.96,hat=-2.2,c=(0,6),h=(0,12),m=MK(13,0,-1.),**{**b,**h,**eyes(.42,.6,-.1)}),6,'pop'),
     (W1+5,P_('ketut',yaw=.8,hat=-2.,m=MK(12,0,-.5),**{**b,**h,**eyes(.2,1.,-.1)}),6,'soft'),(SUN+12,P_('ketut',yaw=.8,hat=-1.,m=MK(12,.25,-.3),brow=1.1,**{**b,**h,**eyes(-.3,1.,.2,.8)}),6,'pop'),
     (GRIN+3,P_('ketut',yaw=-.2,m=MK(20,.3,1.1,0,1),brow=.8,cheek=1.,**{**b,**h,**eyes(.2,-.6,.0)}),6,'pop'),
     (GRIN+13,lambda t:P_('ketut',yaw=.05,nod=-.75,c=(0,-4),h=(0,-10),hl=(-104.,-250.),hr=(104.,-250.),kl='offen',kr='offen',al=pi+.4,ar=-.4,bl=-1,br=1,m=MK(17,gulp(t),.6),cheek=1.,happy=1,**{**b,**eyes(1.)}),7,'pop'),
     (SHOW2+4,lambda t:P_('ketut',yaw=.0,nod=-.5,hl=(-90.,-220.),hr=(90.,-220.),kl='offen',kr='offen',al=pi+.4,ar=-.4,m=MK(9,0,-.5),brow=.3,**{**b,**eyes(.35,0.,-1.)}),4,'snap'),
     (SHOW2+10,lambda t:P_('ketut',yaw=-.3,nod=-.2,hl=(-90.,-220.),hr=(90.,-220.),kl='offen',kr='offen',m=MK(14,.2,.6,0,1),brow=.6,at=(LK-110*EASE['soft']((t-SHOW2-10)/8.),GH-40*sin(pi*clamp((t-SHOW2-10)/8.))),**eyes(.2,-.8,.0)),4,'pop'),
     (SHOW3+2,lambda t:P_('ketut',yaw=.05,nod=-.75,c=(0,-4),h=(0,-10),hl=(-104.,-250.),hr=(104.,-250.),kl='offen',kr='offen',al=pi+.4,ar=-.4,bl=-1,br=1,m=MK(17,gulp(t),.6),cheek=1.,happy=1,at=(LK-110,GH),**eyes(1.)),6,'pop'),
     (TINY+2,P_('ketut',yaw=.6,nod=-.3,m=MK(11,.15,0.),brow=.7,**{**dict(h,at=(LK-110,GH)),**eyes(.05,.9,-.6)}),7,'soft'),(DOWN1+4,P_('ketut',yaw=.7,nod=.0,m=MK(11,0,-.5),brow=.6,**{**dict(h,at=(LK-110,GH)),**eyes(.15,.95,.0)}),9,'soft'))
    return act('ketut',K,t)
def ba5(t):
    b=dict(at=(LB,GH));lean=dict(pel=(0.,-60.),chest=(-26.,-194.),head=(-50.,-300.),tilt=-.16)
    K=Ch((WET,P_('b',**{**SITB,**b,**dict(yaw=-.1,tilt=.08,m=MB(12,.5,0.,.4),brow=.4),**eyes(.45,.1,.1,.9,0.,1.,.1)}),1,'hold'),
     (WET+24,P_('b',**{**SITB,**b,**dict(yaw=-.1,m=MB(18,0,-.8),brow=.6),**eyes(.2,-.4,.1)}),6,'soft'),(POPP+2,P_('b',**{**SITB,**b,**dict(yaw=-.2,nod=-.4,m=MB(14,.2,-.6),brow=.9),**eyes(-.1,-.3,-.9,.8)}),6,'soft'),
     (SNAP3+4,P_('b',**{**SITB,**b,**dict(yaw=.1,sq=.95,m=MB(22,0,-1.1),brow=.1),**eyes(.45,.4,.0)}),6,'pop'),(W1+3,P_('b',**{**SITB,**b,**dict(yaw=.8,m=MB(16,0,-.6),brow=.4),**eyes(.2,1.,-.2)}),6,'soft'),
     (SUN+8,P_('b',**{**SITB,**b,**dict(yaw=.8,m=MB(14,.3,-.3),brow=1.2,ear=.6),**eyes(-.3,1.,.1,.8)}),6,'pop'),(GRIN-2,P_('b',**{**SITB,**b,**dict(yaw=-.3,m=MB(34,.35,1.2,0,1),brow=.9,cheek=1.),**eyes(.2,-.6,.0)}),6,'pop'),
     (GRIN+14,lambda t:P_('b',**{**SITB,**b,**lean,**dict(yaw=.1,nod=-.7,m=MB(20,.8+.15*sin(t*.8),.4),cheek=1.,happy=1),**eyes(1.)}),7,'pop'),(SHOW3+6,lambda t:P_('b',**{**SITB,**b,**lean,**dict(yaw=.1,nod=-.6,puff=1.7,m=MB(9,0,.3),cheek=1.,brow=.6),**eyes(.3,.1,-1.)}),4,'snap'),
     (SPIT-4,lambda t:P_('b',**{**SITB,**b,**lean,**dict(yaw=.05,nod=-.5,sq=1.06,puff=2.0,m=MB(8,0,.5),cheek=1.,brow=.9,happy=1),**eyes(1.)}),4,'soft'),(SPIT,lambda t:P_('b',**{**SITB,**b,**lean,**dict(yaw=.05,nod=-.8,sq=.97,puff=.2,m=MB(9,.8,0.),cheek=1.,brow=.5,happy=1),**eyes(1.)}),3,'pop'),
     (SPIT+14,lambda t:P_('b',**{**SITB,**b,**dict(yaw=-.2,nod=-.2,m=MB(32,.3,1.2,0,1),cheek=1.,brow=.7,happy=1),**eyes(1.)}),6,'pop'),(TINY+6,P_('b',**{**SITB,**b,**dict(yaw=-.4,nod=-.3,m=MB(16,.15,0.),brow=.8),**eyes(.05,-.6,-.6)}),7,'soft'),
     (DOWN1+2,P_('b',**{**SITB,**b,**dict(yaw=-.5,m=MB(16,0,-.7),brow=.7),**eyes(.12,-.8,.0)}),8,'soft'))
    return act('b',K,t)
UYL=470.;MX=1318.;FY_=GH+62.
def ux5(t): return Ch((POPP,(1500.,120.),1,'hold'),(POPP+1,(1500.,UYL),24,'soft'),(OVER-4,(LT_,UYL),12,'soft'),(W1+7,(LT_+230,UYL),12,'soft'),(W2+7,(LT_,UYL),12,'soft'),(SUN+8,(LT_+120,UYL+150),12,'soft'),(WRIG+14,(LT_+60,UYL),12,'soft'),(SHOW1-10,(LE+20,UYL+140),14,'soft'),(SHOW1+10,(LE+150,UYL+20),7,'pop'),(SHOW2-6,(LK,UYL+70),12,'soft'),(SHOW3-4,(LB-50,UYL+130),13,'soft'),(SPIT+2,(LB-60,UYL-110),6,'out'),(SPIT+16,(MX,UYL),18,'soft'),(DOWN2+8,(MX,FY_-102.),FOLD-DOWN2-8,'soft'))(t)
def um5(t):
    x,y=ux5(t);vx=ux5(t+1)[0]-ux5(t-1)[0];b=dict(at=(x,y+(5*sin(t*.15) if t<DOWN2 else 0)),tilt=clamp(vx*.008,-.35,.35));up1=dict(sleeve=(1.,1.));op=dict(hl=(-262.,70.),kl='sanft',al=1.6,hr=(262.,70.),kr='sanft',ar=pi-1.6);hs=dict(hr=(236.,-150.),kr='pinz',ar=-1.2,br=1,hl=(-190.,120.),kl='faust',al=1.1);pl=dict(hr=(290.,24.),kr='kelle',ar=-.35,br=1,hl=(-190.,120.),kl='faust',al=1.1)
    of=lambda d:dict(hl=(-150.+d*60,140.),hr=(150.+d*60,140.),kl='flach',kr='flach',al=1.3,ar=pi-1.3)
    if t>=FOLD: 
        o=1-EASE['snap']((t-FOLD)/5.);tl=(pi/2-.02)*EASE['fall']((t-CLACK+7)/7.) if t>=CLACK-7 else 0.;tl+=-.09*math.exp(-(t-CLACK)/3.)*abs(sin((t-CLACK)*.9)) if t>=CLACK else 0.;p=add((MX,FY_),rot((0,-102.),tl));return UQ(at=(p[0],p[1]+26*sm(CLACK-7,CLACK,t)),tilt=tl,open=max(0.,o),arm=max(0.,o),awake=max(0.,1-(t-FOLD)/3.),lid=(.7,.7),sleeve=(0.,0.),m=-1.)
    K=Ch((POPP,UQ(m=.9,happy=1.,**{**b,**up1,**op,**ueyes(1.)}),1,'hold'),(POPP+24,UQ(yaw=-.6,m=.0,**{**b,**up1,**op,**ueyes(.2,-.9,.4)}),6,'soft'),(POPP+30,UQ(yaw=.6,m=.2,**{**b,**up1,**op,**ueyes(.2,.9,.4)}),5,'snap'),
     (SNAP3-6,UQ(yaw=.2,m=.6,**{**b,**up1,**hs,**ueyes(.3,.4,-.6,1.,.3)}),6,'soft'),(SNAP3,UQ(yaw=.2,m=1.2,**{**b,**up1,**dict(hs,hr=(250.,-126.),kr='offen'),**ueyes(.2,.4,-.8)}),3,'snap'),
     (OVER+6,lambda t:UQ(m=1.4,happy=1.,**{**b,**up1,**op,**ueyes(1.)}),8,'soft'),(W1+6,lambda t:UQ(yaw=.8,m=-.4,**{**b,**up1,**of(1),**ueyes(-.1,1.,.6,.8)}),5,'snap'),(W1+20,lambda t:UQ(m=1.2,happy=1.,**{**b,**up1,**op,**ueyes(1.)}),6,'soft'),(W2+6,lambda t:UQ(yaw=-.8,m=-.5,**{**b,**up1,**of(-1),**ueyes(-.1,-1.,.6,.8)}),5,'snap'),(W2+20,lambda t:UQ(m=1.,happy=1.,**{**b,**up1,**op,**ueyes(1.)}),6,'soft'),
     (IDEA+12,lambda t:UQ(yaw=.8,m=-.4,**{**b,**up1,**of(1),**ueyes(-.1,1.,.7,.8)}),6,'snap'),(SUN+20,lambda t:UQ(yaw=.3,m=.2,**{**b,**up1,**op,**ueyes(.3,.4,.9)}),6,'soft'),(WRIG+4,lambda t:UQ(yaw=.8,m=-1.,wob=.4,**{**b,**up1,**dict(op,kl='offen',kr='offen'),**ueyes(-.4,1.,.6,.6)}),5,'pop'),
     (SHOW1-10,lambda t:UQ(yaw=-.8,m=-.6,sweat=.3,**{**b,**up1,**of(-1),**ueyes(-.1,-1.,.6,.7)}),5,'snap'),(SHOW1+11,lambda t:UQ(yaw=-.5,m=-1.,sweat=.5,**{**b,**up1,**dict(op,kl='offen',kr='offen'),**ueyes(-.5,-.9,.8,.6)}),4,'pop'),(SHOW2-5,lambda t:UQ(yaw=.6,m=-.6,sweat=.6,**{**b,**up1,**of(1),**ueyes(-.1,1.,.7,.7)}),5,'snap'),(SHOW2+11,lambda t:UQ(yaw=-.6,m=-1.,sweat=.8,**{**b,**up1,**dict(op,kl='offen',kr='offen'),**ueyes(-.5,-.9,.9,.6)}),4,'pop'),
     (SHOW3-3,lambda t:UQ(yaw=.6,m=-.7,sweat=.9,**{**b,**up1,**of(1),**ueyes(-.1,1.,.7,.7)}),5,'snap'),(SPIT+1,lambda t:UQ(yaw=.1,m=-1.,wob=1.,**{**b,**up1,**dict(op,hl=(-262.,-150.),kl='offen',al=-1.8,hr=(262.,-150.),kr='offen',ar=-1.3,bl=-1,br=1),**ueyes(-.7,0.,.8,.5)}),4,'pop'),
     (TINY-6,lambda t:UQ(yaw=.4,m=-.7,**{**b,**up1,**pl,**ueyes(.0,.9,.1,.8)}),9,'soft'),(TINY+12,lambda t:UQ(yaw=.3,m=-.4,**{**b,**up1,**pl,**ueyes(.0,.6,-.9,.8)}),6,'soft'),(DRY,lambda t:UQ(yaw=.4,m=-1.,**{**b,**up1,**pl,**ueyes(.3,.9,.3,1.,-.4)}),8,'soft'),
     *[(f,(lambda P:(lambda t:dict(P,at=b['at'],tilt=0.)))(P),d,e) for f,P,d,e in uroll(dict(b,yaw=.15,m=-1.,**ueyes(.45,.2,.8,1.,-.5)),DOWN1,1)+uroll(dict(b,yaw=-.15,m=-1.,**ueyes(.5,-.2,.8,1.,-.5)),DOWN2,-1)],
     (DOWN2+8,lambda t:UQ(yaw=0.,m=-1.,**{**b,**up1,**dict(hl=(-150.,190.),hr=(150.,190.)),**ueyes(.62,0.,.9,1.,-.5)}),9,'soft'))
    r=K(t)
    if t>=DOWN1-6: r['sleeve']=slv(t,DOWN1,DOWN2,False)
    if t>=DOWN2+8: r['open']=1-.12*sm(DOWN2+8,FOLD,t)
    return r
def cloud5(t):
    """how wide, where"""
    if t<SNAP3: return None
    w=Ch((SNAP3,60.,1,'hold'),(SNAP3+1,1240.,16,'pop'),(W1+4,1010.,8,'pop'),(W1+20,1220.,8,'pop'),(W2+4,960.,8,'pop'),(W2+20,1160.,8,'pop'),(SUN+6,900.,9,'pop'),(WRIG+4,760.,8,'pop'),(SHOW1+10,590.,8,'pop'),(SHOW2+10,440.,8,'pop'),(SPIT+2,280.,8,'pop'),(TINY,150.,10,'pop'),(POPC-10,120.,5,'soft'))(t);x,y=ux5(t);u=sm(SUN+6,TINY,t);return w,lerp(1560.,x,u),lerp(178.,214.,u)
# --- the faces, and one thing that stays whole
def fa(t):
    X=dict(esi=LE,ketut=LK-110,b=LB,tove=LT_);R={}
    lk=dict(esi=(.8,.8),ketut=(.7,.9),tove=(-.9,.7))
    for w,cy,k in(('esi',GH,0),('ketut',GH-10,2),('tove',GH-16,4)):
        ex,ey=lk[w];hd=dict(hl=(-84.,-108.),hr=(86.,-108.)) if w=='esi' else dict(hl=(-62.,-140.),hr=(62.,-140.)) if w=='ketut' else dict(hl=(-60.,-226.),hr=(62.,-226.));b=dict(hd,at=(X[w],cy));s=1 if ex>0 else -1
        K=Ch((FACES,P_(w,yaw=.6*s,nod=.6,m=MK(11,0,-.6),brow=.8,**{**b,**eyes(.12,ex,ey)}),1,'hold'),(PICK+4+k,P_(w,yaw=.6*s,nod=.3,m=MK(11,0,-.3),brow=.7,**{**b,**eyes(.08,ex,ey*.4)}),7,'soft'),(GIVE+4+k,P_(w,yaw=.6*s,nod=.2,c=(6*s,4),h=(14*s,6),m=MK(9,.2,-.2),brow=1.,**{**b,**eyes(-.2,ex,ey*.4,.8)}),6,'soft'),(GIVE+13+k,P_(w,yaw=.5*s,m=MK(17,.3,1.1,0,1),brow=.8,cheek=1.,happy=1,**{**b,**eyes(1.)}),6,'pop'));R[w]=act(w,K,t)
    b=dict(at=(X['b'],GH-4));s=dict(SITB);H=(-128.,-206.)
    K=Ch((FACES,P_('b',**{**s,**b,**dict(yaw=-.5,nod=.5,m=MB(16,0,-.9),brow=.8),**eyes(.15,-.7,.9)}),1,'hold'),
     (PICK-4,P_('b',**{**s,**b,**dict(yaw=-.6,nod=.6,chest=(-40.,-186.),head=(-66.,-284.),tilt=-.12,m=MB(12,0,-.4),brow=.7,hl=(-232.,-6.),kl='griff',al=2.2),**eyes(.2,-.8,1.)}),7,'soft'),
     (PICK+4,P_('b',**{**s,**b,**dict(yaw=-.4,nod=.2,m=MB(12,0,-.5),brow=.8,hl=(-190.,-150.),kl='faust',al=.0,bl=1,hr=(120.,-90.),kr='faust',ar=2.6),**eyes(.2,-.8,.5)}),8,'soft'),
     (GIVE-8,P_('b',**{**s,**b,**dict(yaw=.4,nod=.1,m=MB(24,0,.4,.3,.0),brow=(1.1,.4),cheek=1.,hl=(-190.,-150.),kl='faust',al=.0,bl=1,hr=(176.,-196.),kr='pinz',ar=-.9,br=-1),**eyes(.2,.8,-.1)}),7,'soft'),
     (GIVE,P_('b',**{**s,**b,**dict(yaw=-.55,nod=.3,tilt=-.05,puff=1.,cheek=1.,m=MB(9,0,-.4,-.4),brow=.7,hl=(-190.,-150.),kl='faust',al=.0,bl=1,hr=(58.,-182.),kr='pinz',ar=pi-.45,br=-1),**eyes(.4,-.9,.5,1.,.1)}),7,'soft'),
     (GIVE+9,P_('b',**{**s,**b,**dict(yaw=-.5,nod=.1,puff=1.,cheek=1.,m=MB(9,0,-.4,-.4),brow=1.2,hl=(-190.,-150.),kl='faust',al=.0,bl=1,hr=(126.,-236.),kr='offen',ar=-2.1,br=-1),**eyes(-.3,-.9,.2,.8)}),4,'pop'),
     (GIVE+16,P_('b',**{**s,**b,**dict(yaw=-.2,nod=-.1,sq=1.04,m=MB(38,.5,1.3,0,1),brow=1.,cheek=1.,happy=1,pom=.5,hl=(-190.,-160.),kl='faust',al=.0,bl=1,hr=(140.,-150.),kr='sanft',ar=-.9,br=-1),**eyes(1.)}),6,'pop'))
    R['b']=act('b',K,t);return R
def umF(t,wr=None):
    if t<PICK or wr is None: return um5(max(t,CLACK+12))
    st=0. if t<GIVE+5 else 1.;u=EASE['soft']((t-PICK+1)/7.);q=um5(CLACK+12);p0=(q['at'][0]-LB,q['at'][1]-GH+4);return UQ(at=(lerp(p0[0],wr[0]+90,u),lerp(p0[1],wr[1]+2,u)),tilt=pi/2-.02+.10*sin(pi*u),open=0.,arm=0.,awake=0.,strap=st)
# ================================================================== outside
GS=1168.;SX=dict(ketut=800.,esi=958.,tove=1096.,b=1322.);EXx=dict(ketut=2196.,esi=2290.,tove=2440.,b=2640.)
GG={w:Gait(w,GO+(24 if w=='ketut' else 0),SX[w] if w!='b' else 1300.,STOPW-(4 if w=='ketut' else 0),EXx[w],GS-(12 if w=='b' else 0),dict(b=106.,esi=84.,tove=118.,ketut=118.)[w],dict(b=28.,esi=30.,tove=40.,ketut=42.)[w]) for w in SX}
GL={w:Gait(w,LEAVE+d,EXx[w],LEAVE+d+(40 if w in('tove','ketut') else 54),EXx[w]+1500.,GS-(12 if w=='b' else 0),dict(b=116.,esi=92.,tove=150.,ketut=150.)[w],(48. if w!='esi' else 34.)) for w,d in(('b',4),('tove',6),('esi',2),('ketut',8))}
def so(w,t):
    y=GS-(12 if w=='b' else 0);b=dict(at=(SX[w] if w!='b' else (SX[w] if t<GO-10 else lerp(SX[w],1300.,sm(GO-10,GO-2,t))),y));B=w=='b'
    h=dict(hl=(-150.,-200.),hr=(150.,-200.)) if B else dict(esi=dict(hl=(-84.,-108.),hr=(86.,-108.)),ketut=dict(hl=(-62.,-140.),hr=(62.,-140.)),tove=dict(hl=(-60.,-226.),hr=(74.,-262.),kr='faust',ar=pi/2))[w]
    mm=MB if B else MK;s=1.6 if B else 1.;fw=-1 if w=='b' else 1;up_=dict(hr=(112.,-420.),ar=-pi/2,kr='faust',br=1)
    if t>=LEAVE+GL[w].t0-LEAVE:
        if t>GL[w].t1: return None
        r=rung(w,GL[w],t,arms=not B,lean=20. if not B else 14.,m=mm(16*s,.6,1.,0,1),cheek=1.,brow=.7,**eyes(-.05,.9,-.1))
        if B: sw=sin((t-GL[w].t0)/GL[w].T*pi);r.update(hl=(-110.+40*sw,-260.),hr=(130.-40*sw,-260.),kl='offen',kr='offen')
        return r
    if t>=GG[w].t0 and t<STOPW+3:
        p,bb,ph=GG[w](t);sw=sin(ph*pi);r=P_(w,yaw=.55,c=(6,-6*bb),h=(10,-7*bb),m=mm(18*s,.2 if w!='ketut' else .5,1.,0,1),cheek=1.,brow=.5,**eyes(.12,.7,-.1));r.update(p)
        if B: r.update(hl=(-130.+30*sw,-210.),hr=(140.-30*sw,-210.))
        elif w=='tove': r.update(up_,hl=(-58.+16*sw,-226.));r['hr']=(112.,-420.-6*bb)
        elif w=='esi': r.update(hl=(-80.+16*sw,-112.),hr=(82.-16*sw,-112.))
        else: r=rung('ketut',GG[w],t,m=MK(16,.6,.4,0,1),brow=.7,**eyes(-.05,.9,-.1))
        return r
    if t<STOPW:
        look=lambda px,py:eyes(.15,px,py)
        K=[(STREET,P_(w,yaw=0.,nod=-.4,m=mm(11*s,0,-.6),brow=.3,**{**b,**h,**look(.1*fw,-.95)}),1,'hold'),(STREET+12+dict(b=0,esi=2,ketut=5,tove=3)[w],P_(w,yaw=(0. if w=='tove' else -.6 if B else .6),nod=.1,m=mm(11*s,0,-.4),brow=.5,**{**b,**h,**look(-.9 if B else .4 if w=='tove' else .9,.5 if w!='esi' else -.2)}),6,'snap'),
         (HOLDUP+(0 if w=='tove' else 4),P_(w,yaw=(.3 if w=='tove' else -.5 if B else .5),nod=-.35,m=mm(12*s,.15,-.2),brow=.8,**{**b,**dict(h,**(up_ if w=='tove' else {})),**look(-.7 if B else .5 if w=='tove' else .8,-.8)}),7,'soft'),
         (JOY+3,P_(w,yaw=(.1 if w=='tove' else -.4 if B else .4),nod=-.3,m=mm(18*s,.3,1.1,0,1),cheek=1.,brow=.8,happy=1,**{**b,**dict(h,**(up_ if w=='tove' else {})),**eyes(1. if w!='tove' else .3,.3,-.9)}),6,'pop')]
        return act(w,Ch(*K),t)
    b=dict(at=(EXx[w],y));K=[(STOPW,P_(w,yaw=.4,m=mm(14*s,.2,.3),**{**b,**dict(h,**(up_ if w=='tove' else {})),**look2(.5,.0)}),1,'hold'),(STOPW+4,P_(w,yaw=.2,nod=-.6,m=mm(13*s,.4,.4),brow=1.,**{**b,**dict(h,**(up_ if w=='tove' else {})),**look2(.3,-1.)}),7,'soft'),
      (STOPW+13,P_(w,yaw=.5,nod=-.1,m=mm(20*s,.6,1.2,0,1),brow=.9,cheek=1.,happy=1,c=(0,-4),h=(0,-8),**{**b,**dict(h,**(dict(hr=(90.,-380.),kr='offen',ar=-.9,br=1) if w=='tove' else {})),**eyes(1.)}),6,'pop')]
    return act(w,Ch(*K),t)
def look2(px,py): return eyes(.1,px,py)
def umS(t,wr=None):
    """wr: her right wrist in the world"""
    if t<HOLDUP: return UQ(at=(wr[0]-8,wr[1]+96),tilt=pi,open=0.,arm=0.,awake=0.,strap=1.)
    s=1.+.26*EASE['pop']((t-JOY)/9.)
    o=EASE['pop'](clamp((t-OPEN2)/6.));L=lerp(84.*.8,236*s,clamp(o))+30
    if t<LEAVE: p=(wr[0]-16,wr[1]-L)
    else: p=(EXx['tove']+112-16,lerp(GS-430-236*s-30,470.,sm(LEAVE,LEAVE+16,t))+6*sin(t*.12))
    if t<OPEN2: u=EASE['soft']((t-HOLDUP)/9.);return UQ(at=(lerp(wr[0]-8,wr[0]-16,u),lerp(wr[1]+96,wr[1]-96,u)),tilt=pi*(1-u),open=0.,arm=0.,awake=0.,strap=1. if t<OPEN2-3 else 0.)
    op=dict(hl=(-262.,70.),kl='sanft',al=1.6,hr=(262.,70.),kr='sanft',ar=pi-1.6);pl=dict(hr=(290.,24.),kr='kelle',ar=-.35,br=1,hl=(-190.,120.),kl='faust',al=1.1);b=dict(at=p,s=s,open=max(o,.02));g=b
    hs=dict(hr=(236.,-150.),kr='pinz',ar=-1.2,br=1,hl=(-190.,120.),kl='faust',al=1.1)
    V=lambda **k:(lambda t:UQ(**{**k,**b}))
    K=Ch((OPEN2,V(m=-.8,arm=0.,**ueyes(.6)),1,'hold'),(OPEN2+7,V(m=-.8,yaw=0.,**ueyes(.45,0.,.3)),5,'soft'),(PALM2,V(yaw=.4,m=-.4,**{**pl,**ueyes(.2,.9,.2)}),7,'soft'),(PALM2+8,V(yaw=.3,m=.2,**{**pl,**ueyes(-.3,.6,-.8,.75)}),4,'pop'),
      (JOY,V(m=1.7,happy=1.,**{**op,**dict(hl=(-250.,-140.),kl='offen',al=-1.9,bl=-1,hr=(250.,-140.),kr='offen',ar=-1.2,br=1),**ueyes(1.)}),6,'pop'),(GO,V(m=1.6,happy=1.,**{**op,**ueyes(1.)}),9,'soft'),
      (LEAVE+6,V(m=1.4,yaw=.4,**{**op,**ueyes(.2,.7,.4)}),6,'soft'),(LEAVE+18,V(m=.4,yaw=.8,**{**op,**ueyes(.05,1.,.2)}),7,'soft'),(ALONE,V(m=-.3,yaw=.4,**{**pl,**ueyes(.1,.9,.2)}),8,'soft'),(ALONE+10,V(m=-.6,yaw=.4,**{**pl,**ueyes(.2,.95,.35)}),5,'soft'),
      (LOOKUP,V(m=-.8,yaw=.15,**{**pl,**ueyes(.1,.1,-1.)}),7,'soft'),(CAMLK,V(m=-.2,yaw=0.,**{**dict(hl=(-212.,150.),hr=(212.,150.)),**ueyes(.4,0.,0.)}),7,'soft'),
      *[(f,(lambda P:(lambda t:dict(P,at=b['at'])))(P),d,e) for f,P,d,e in uroll(dict(b,yaw=.0,m=.5,**ueyes(.4,0.,.0,1.,.35)),RS1,1)+uroll(dict(b,yaw=.0,m=.7,**ueyes(.4,0.,.0,1.,.4)),RS2,-1)],
      (HANDUP-2,V(m=1.2,yaw=0.,**{**hs,**ueyes(.38,0.,0.,1.,.5)}),7,'pop'),(SNAP4,V(m=1.6,yaw=0.,**{**dict(hs,hr=(250.,-126.),kr='offen'),**ueyes(.3,0.,0.,1.,.5)}),3,'snap'))
    r=K(t);r['sleeve']=slv(t,RS1,RS2) if t>=RS1-6 else (0.,0.);r['at']=p;r['open']=max(o,.02);r['awake']=0. if t<OPEN2+4 else 1.;r['tilt']=.05*sin((t-GO)*pi/11.) if GO<=t<STOPW else 0.;return r
# ================================================================== the camera
SHOTS=[(0,[(0,(.86,1600.,690.),1,'hold'),(LOOKC-2,(1.35,1500.,800.),10,'soft'),(OFF1+6,(1.0,1360.,740.),12,'soft')]),
 (CARA,[(CARA,(1.14,1500.,664.),1,'hold'),(CARA+4,(1.20,1490.,660.),30,'soft'),(STR-3,(1.80,1400.,690.),12,'soft'),(RE+4,(2.05,1370.,712.),16,'soft'),(PROUD+1,(1.95,1330.,650.),14,'soft'),(HIDE,(1.6,1390.,650.),14,'soft')]),
 (CREAK,[(CREAK,(1.34,1500.,690.),1,'hold'),(CREAK+4,(1.48,1490.,700.),28,'soft'),(BANG,(1.16,1500.,664.),3,'out')]),
 (TICK-1,[(TICK-1,(2.1,1490.,640.),1,'hold'),(TICK+2,(2.2,1490.,636.),60,'soft')]),(PALM-11,[(PALM-11,(1.30,1560.,560.),1,'hold'),(PALM+2,(1.52,1610.,500.),14,'soft'),(AGAIN,(1.13,1500.,612.),14,'soft')]),
 (POUR+2,[(POUR+2,(1.13,1500.,618.),1,'hold'),(STEP+18,(1.34,1490.,620.),20,'soft'),(SNAP2+4,(1.13,1500.,625.),14,'soft')]),
 (H7,[(H7,(1.02,1290.,740.),1,'hold'),(ARR7,(1.34,1400.,800.),14,'soft'),(FEET,(1.5,1270.,960.),8,'soft'),(OFF7,(1.0,1180.,760.),10,'soft')]),
 (FULLA,[(FULLA,(1.20,1490.,600.),1,'hold'),(POKE+6,(1.32,1440.,600.),14,'soft'),(PUFF,(1.20,1490.,600.),14,'soft')]),(KNOCK-4,[(KNOCK-4,(1.34,1560.,640.),1,'hold'),(FISH+10,(1.34,1400.,620.),22,'soft')]),(PRESS-8,[(PRESS-8,(1.95,1230.,590.),1,'hold'),(CAMEOFF+12,(2.1,1250.,580.),20,'soft')]),(FALL-3,[(FALL-3,(1.14,1500.,600.),1,'hold')]),
 (LOB,[(LOB,(.90,1420.,730.),1,'hold'),(COMB,(1.22,1490.,770.),14,'soft'),(OPEN-3,(.94,1500.,720.),10,'soft')]),
 (WET-10,[(WET-10,(1.12,1490.,850.),1,'hold'),(POPP+2,(1.0,1500.,790.),12,'soft'),(SNAP3-8,(.88,1540.,718.),12,'soft'),(THINK-4,(1.9,1850.,700.),10,'soft'),(IDEA+8,(1.20,1990.,800.),16,'soft'),(WRIG,(1.16,2100.,820.),12,'soft')]),
 (GRIN,[(GRIN,(1.42,1290.,900.),1,'hold'),(GRIN+12,(1.12,1290.,780.),12,'soft')]),(SHOW3-2,[(SHOW3-2,(1.3,1500.,790.),1,'hold'),(SPIT,(1.02,1440.,700.),6,'soft')]),(TINY-2,[(TINY-2,(1.42,1370.,480.),1,'hold'),(TINY+4,(1.55,1360.,440.),30,'soft')]),(DRY-2,[(DRY-2,(.98,1500.,790.),1,'hold'),(DRY+4,(1.24,1400.,740.),40,'soft'),(DOWN2+2,(1.2,1400.,890.),14,'soft')]),
 (FACES,[(FACES,(1.12,1430.,880.),1,'hold'),(PICK+2,(1.26,1440.,900.),14,'soft'),(GIVE-6,(1.72,1490.,980.),14,'soft'),(GIVE+16,(1.2,1450.,880.),8,'soft')]),
 (STREET,[(STREET,(1.0,1080.,760.),1,'hold'),(HOLDUP,(1.12,1120.,720.),14,'soft'),(OPEN2+4,(1.42,1160.,560.),10,'soft'),(GO-4,(1.0,1170.,740.),12,'soft'),(GO+2,lambda t:(1.0,1200.+(EXx['tove']+40-1200.)*EASE['soft']((t-GO)/float(STOPW-GO)),740.),12,'soft'),(LEAVE+4,(1.0,2520.,730.),10,'soft'),(ALONE-4,(1.42,2520.,520.),18,'soft'),(CAMLK+2,(1.9,2500.,440.),40,'soft')])]
_K=[(a,Ch(*k)) for a,k in SHOTS]
def cam(t): i=max(j for j,(a,_) in enumerate(_K) if a<=t);return _K[i][1](t)
def shake(t):
    s=[0.,0.]
    for f,a in((SHUT,7),(LATE_,5),(BANG,26),(FALL,20),(FALL+6,16),(FALL+12,18),(FALL+18,14),(LAND,10),(DING,5),(SPL,14),(SPL+6,16),(WET-4,10),(SNAP+2,5),(CLACK,4),(OPEN2,5)):
        if f<=t<f+10: e=a*math.exp(-(t-f)/3.);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    if CARA<=t<H7 or FULLA<=t<FALL: s[1]+=.9*sin(t*1.9)
    return s
# ================================================================== putting it together
def layer(f,m): S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): al=a[...,3];ia=255-al;return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
def wsh(o,a,k,cy,dx,dy,lim,al_=.30): al=cv2.warpAffine(a[...,3],np.float32([[1,0,dx*k],[0,1,dy*k]]),(W,H));yl=int(clamp((lim-cy)*k+540,0,H));al[yl:]=0;Z=cv2.merge([cv2.multiply(al,al_)]*3);return cv2.subtract(o,cv2.multiply(o,Z,scale=1/255.))
def spot(c,x,y,w,h=12.,cl='#3A2440',a=.36): F(c,ell(x,y,w,h),cl,a)
_BM={}
def bm(name,s,x0,y0,w,h,f,al=False):
    k=(name,s)
    if k not in _BM:
        if len(_BM)>5: _BM.pop(next(iter(_BM)))
        S=skia.Surface(int(w*s),int(h*s));c=S.getCanvas();c.clear(0);c.scale(s,s);c.translate(-x0,-y0);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);_BM[k]=(a if al else a[...,:3]).copy()
    return _BM[k]
def put(B,s,x0,y0,k,cx,cy,sk): M=np.float32([[k/s,0,960-(cx-x0)*k+sk[0]],[0,k/s,540-(cy-y0)*k+sk[1]]]);return cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_AREA if k/s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def dialv(t):
    if t<H7: return lerp(12.,7.6,sm(66,H7,t))
    if t<FULLA: return lerp(8.6,5.4,(t-H7)/float(FULLA-H7))
    return Ch((LOB,4.4,1,'hold'),(LOB+3,0.,DING-LOB-5,'soft'))(t)
def draw(w,c,q,lw,t,held=None,hand=None): return bartek(c,q,lw,LT,t,held,hand) if w=='b' else kid(c,w,q,lw*.95,LT,t,held,hand)
def wrist(q,out,sg): w,a=out[sg];f=q['face'];return (q['at'][0]+w[0]*f,q['at'][1]+w[1])
def frame(t,quick=False):
    k,cx,cy=cam(t);sk=shake(t);cx+=0;m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);lw=4.2+1.1/k;s=1. if k<1.25 else 1.55 if k<1.7 else 2.
    add_=lambda f:over_(o,layer(f,m));hallk=None
    CARS=CARA<=t<H7 or FULLA<=t<LOB;HALLS=t<CARA or H7<=t<FULLA or LOB<=t<STREET
    if CARS or t<SHUT+2 or H7<=t<FULLA or OPEN<=t<STREET:
        o=put(bm('car',s,-300,-400,3600,2000,lambda c:(car(c),carpanel(c,off=9 if t>=CAMEOFF else None)) if t<CAMEOFF or CARS else car(c)),s,-300,-400,k,cx,cy,sk)
        if CARS and t>=CAMEOFF: o=add_(lambda c:carpanel(c,off=9))
        # people in the car
        P={};U=None;L=1300.
        if t<BANG: P=dict(tove=to1(t),b=ba1(t),esi=es1(t));U=um0(t)
        elif t<H7+0: P=dict(tove=to2(t),b=ba2(t),esi=es2(t));U=um1(t);L=lv(t)
        elif t<FULLA:
            dy=lerp(-980.,900.,(t-H7)/float(FULLA-H7))*1.0;dy=dy if abs(dy)<760 else 5000;P=dict(tove=to2(H7-1),b=ba2(H7-1),esi=es2(H7-1));U=dict(um1(H7-1));L=880.+dy
            for q in P.values(): q['at']=(q['at'][0],q['at'][1]+dy)
            U['at']=(U['at'][0],U['at'][1]+dy)
            o=(o*.55).astype(np.uint8) if dy>4000 else o
        elif t<LOB: P=dict(tove=to3(t),b=ba3(t),esi=es3(t));U=um3(t);L=lv(t)
        elif OPEN<=t<SPL+14:
            z=UNDER+22;P=dict(tove=to3(z),b=ba3(z),esi=es3(z));U=um3(z);L=60.
            for i,(w,q) in enumerate(P.items()): d=FLT(t,i*2.);q['at']=(q['at'][0]+d[0]*1.4,q['at'][1]+d[1]*1.4);kx=clamp((KX-q['at'][0])/200.,-1,1);q.update(px=kx,py=.5,yaw=kx*.6)
        if t<H7 or t>=FULLA:
            if L<1239: o=add_(lambda c:water(c,L,500.,2500.,1300.,t,False))
        lit=t<BANG or t>=FULLA
        # the light of a floor going by
        if CARA<=t<BANG or FULLA<=t<FALL:
            u=((t-CARA)%46)/16.
            if u<1: yy=lerp(1200.,-100.,u);o=add_(lambda c:F(c,poly([(700,yy),(2300,yy),(2300,yy-150),(700,yy-150)]),'#FFF4CF',.16))
        def figs(c):
            for w in(('tove','b','esi') if t<STEP+20 else ('b','tove','esi')) if P else ():
                q=P[w];x=q['at'][0]
                if q['at'][1]>GC-10 and L>1000: [spot(c,x+q['face']*f[0],q['at'][1]+3,(40 if w!='b' else 56),9) for f in(q['fl'],q['fr'])]
        o=add_(figs)
        order=('tove','um','b','esi') if t<BANG else ('b','tove','esi','um') if t<SNAP-12 else ('b','tove','um','esi')
        umfront=BANG<=t<SNAP-12
        def fg(c):
            for w in order if P else ():
                if w=='um':
                    umbrella(c,U,lw,LT if t<BANG-1 or t>BANG+3 else None,t)
                    if t<BANG: kid(c,'tove',dict(P['tove'],arms='only'),lw*.95,None,t)
                    continue
                q=P[w];held=hand=None
                if w=='b' and t<BANG:
                    if OUT_<=t<HIDE+8:
                        def hand(G,wl,al,wr,ar): p=polar(wr,ar,50);strapobj(G.c,p[0],p[1],1.45+.5*sin((t-OUT_)*.7)*math.exp(-(t-OUT_)/10.))
                    r_=draw(w,c,q,lw,t,None if t<HIDE else None,hand)
                    continue
                if w=='b' and CAMEOFF<=t<FALL+3:
                    def hand(G,wl,al,wr,ar): p=polar(wl,al,46);G.group([(tube([p,add(p,(10,18)),add(p,(-4,34)),add(p,(8,50+6*sin(t*.8)))],[2.6,2.6,2.6,2.6]),'#8894A6')],lw=2.6);G.group([(ell(*p,15,15),'#D9573F')],[(ell(p[0]+4,p[1]+6,14,12),'#A93A3A')])
                draw(w,c,q,lw,t,None,hand)
        a=layer(fg,m)
        if L>400 or t>=UNDER: o=wsh(o,a,k,cy,-16,26,962.,.26)
        o=over_(o,a)
        cw=Ch((SNAP,30.,1,'hold'),(SNAP+1,520.,10,'pop'),(DROP1,820.,12,'soft'),(SNAP2+1,1050.,9,'pop'))(t) if SNAP<=t<LOB else 0.
        if cw and (t<H7 or FULLA<=t<UNDER+14):
            o=add_(lambda c:cloud(c,1500.,216. if t<FULLA else 172.,cw if t<FULLA else 1080.,t,lw,dk=.0 if t<SNAP2 else .5))
            if SNAP<=t<SNAP+9: o=add_(lambda c:puffs(c,1500.,210.,(t-SNAP)/9.,10,190.))
            if t>=POUR:
                n=lerp(24,96,sm(POUR,POUR+20,t)) if t<SNAP2 else 170;R_=250.*U['s'];o=add_(lambda c:rain(c,t,1010.,1990.,250.,min(1070.,L),n,(U['at'][0],U['at'][1],R_*.98,150.*U['s'])))
            elif t>=DROP1-6: d=clamp((t-DROP1+6)/6.);o=add_(lambda c:drop(c,1812.,lerp(270.,470.,d*d),1.3) if d<1 else ring(c,1812.,474.,clamp((t-DROP1)/8.),24)) 
        if t<H7 or t>=FULLA:
            if L<1239: o=under(o,L,500.,2500.,1300.,t,m);o=add_(lambda c:water(c,L,500.,2500.,1300.,t,True))
        if UNDER-2<=t<LOB or OPEN<=t<SPL+14:
            o=add_(lambda c:[bubbles(c,t,x_,y_,n_,sd) for x_,y_,n_,sd in((1290.,560.,3,1),(1700.,560.,3,4),(1530.,560.,2,7),(1950.,1000.,4,9),(1060.,1060.,4,3))])
        if FISH<=t<FISH+40: ff=clamp((t-FISH)/5.);o=add_(lambda c:fish(c,FX_(t),FY(t),-1,t,1.15*ff))
        if CARA<=t<BANG:
            for f in(D1,D2):
                if f-9<=t<f: d=(t-f+9)/9.;tx,ty=TX-72+0,GC+3;o=add_(lambda c:F(c,ell(tx,ty+3+d*d*30,5,7),'#BFE3F2'))
                if f<=t<f+10: o=add_(lambda c:ring(c,TX-72,GC+36,(t-f)/10.,30))
            o=add_(lambda c:F(c,ell(TX-72,GC+36,46,8),'#8FD6E6',.8))
        if BANG<=t<BANG+7: o=add_(lambda c:burst(c,1490.,GC-330.,(t-BANG)/7.,430.,16))
        if TICK<=t<TICK+3: o=cv2.multiply(o,(.55,.8,.92)[t-TICK])
        if FALL-14<=t<FALL and (t-FALL)%6<2 and False: o=cv2.multiply(o,.8)
        if FALL<=t<LOB: o=add_(lambda c:[line_(c,[(720+i*131%1560,900-((t*90+i*217)%1100)),(720+i*131%1560,1020-((t*90+i*217)%1100))],6,'#E8FAFF',.55) for i in range(14)])
    else: o=np.zeros((H,W,3),np.uint8)
    if HALLS:
        kind='12' if t<CARA else '7' if t<FULLA else '0';o=over_(o,put(bm('hall'+kind,s,-300,-400,3600,2000,lambda c:hall(c,kind),True),s,-300,-400,k,cx,cy,sk))
        u=(1-EASE['soft']((t-SHUT+22)/22.)) if t<CARA else 0. if t<OPEN else EASE['snap']((t-OPEN)/7.)
        wt=t>=SPL
        def dd(c):
            doors(c,clamp(u),lw);dialf(c,1500,176,118,dialv(t),lw)
            if t<CARA and t>=8:
                a_=EASE['pop'](clamp((t-8)/6.))*(1-0*t);x0=2230.;F(c,rrect(x0,400,280,700,0),'#F2C46B');F(c,poly([(x0,400),(x0+150,400),(x0+90,1100),(x0,1100)]),'#F8DB92');edge(c,rrect(x0,400,280,700,2),lw);w=280*(1-.8*a_);p=poly([(x0+280,400),(x0+280-w,392-10*a_),(x0+280-w,1100+34*a_),(x0+280,1100)]);F(c,p,'#93432F');edge(c,p,lw)
            if kind=='7' and PASS+4<=t: v=sm(PASS+4,PASS+22,t);F(c,ell(1400,1146,330*v,26*v),'#8FD6E6',.85);[c.drawPath(ell(1400,1146,330*v,26*v),skia.Paint(AntiAlias=True,Color=col(INKB),Style=skia.Paint.kStroke_Style,StrokeWidth=3.4))] if v>.05 else 0
            if kind=='7' and PASS<=t<FULLA: [line_(c,[(1500+x*30,1096),(1500+x*34,1112+4*sin(t+x))],7,'#8FD6E6') for x in(-8,-5,-2,1,4,7)]
            if WET-10<=t: c.save();c.clipRect(skia.Rect.MakeLTRB(1900,700,2400,986));yy=992-34*abs(sin(t*.07));c.translate(2136,yy);c.rotate(-90);fish(c,0,0,1,t,.9);c.restore()
            if t>=WET-10:
                F(c,ell(1500,1230,1150,86),'#BFE6EE',.55);[F(c,ell(x_,y_,a_,a_*.10),'#E9FAFC',.8) for x_,y_,a_ in((900,1200,120),(1420,1262,180),(1980,1216,150),(2300,1270,110))]
        o=add_(dd)
        if H7<=t<FULLA:
            pass
        # who stands in the hall
        if t<CARA: Q=[('ketut',ket1(t))]
        elif t<FULLA: Q=[('ketut',ket2(t))]
        elif t<SPL+14: Q=[('ketut',ket4(min(t,SPL+6)))]
        elif t<FACES: Q=[('esi',es5(t)),('ketut',ke5(t)),('b',ba5(t)),('tove',to5(t))]
        else: R_=fa(t);Q=[('esi',R_['esi']),('ketut',R_['ketut']),('tove',R_['tove']),('b',R_['b'])]
        Q=[q for q in Q if q[1] is not None];U=um5(t) if WET+8<=t and POPP<=t<FACES else umF(t) if FACES<=t<PICK else None
        def sh_(c):
            for w,q in Q:
                if q['at'][1]>1130: spot(c,q['at'][0]+(10 if w!='tove' or not SUN+8<t<FACES else 40),GH+8 if q['at'][1]<GH+20 else q['at'][1]+4,(150 if w=='b' else 76)*(1 if q['at'][1]>=GH-14 else .7),15,a=.30)
            if U: spot(c,U['at'][0]+(0 if t<CLACK else 40),GH+14 if t<DOWN2+8 else FY_+10,150*U['open']+(30 if t<CLACK-4 else 170),14,a=.24)
        o=add_(sh_)
        cl=cloud5(t) if WET<=t<POPC+8 else None
        can=(U['at'][0],U['at'][1],245.*U['open'],150.) if U else None
        def hf(c):
            if t<H7+10 and t>=H7: c.save();c.clipPath(ARCH(),True)
            if LOB<=t<LOB+6: c.save();c.clipPath(ARCH(),True)
            if U and t<DOWN2+8: umbrella(c,U,lw,LT if t<FOLD-10 else None,t)
            for w,q in Q:
                held=hand=None
                if w=='b' and PICK<=t<STREET:
                    def hand(G,wl,al,wr,ar):
                        umbrella(G.c,umF(t,polar(wl,al,14)),lw,None,t);G.group([(pp_,SKN) for pp_ in handp(wl,al,'faust',1.12,1)])
                        if GIVE-8<=t<GIVE+5: p=polar(wr,ar,52);strapobj(G.c,p[0],p[1],1.5+.2*sin(t*.6))
                draw(w,c,q,lw,t,held,hand)
                if w=='b' and SPIT<=t<SPIT+13:
                    hx,hy=q['at'][0]+q['head'][0],q['at'][1]+q['head'][1]+10;uy=U['at'][1];v=clamp((t-SPIT)/3.);e=clamp((t-SPIT-8)/5.);y0=lerp(hy,hy-560*0-0,0);top=lerp(hy,uy+4,v);bot=lerp(hy,top,e);G=G_(c,lw*.8);G.group([(tube([(hx,bot),(hx+4,(bot+top)/2),(hx,top)],[11,14,20]),'#8FD6E6'),(ell(hx-26,top+6,24,14),'#8FD6E6'),(ell(hx+26,top+6,24,14),'#8FD6E6')],[(tube([(hx-4,bot),(hx-2,top)],[4,5]),'#E8FAFF')])
            if U and t>=DOWN2+8: umbrella(c,U,lw,None,t)
            if t<H7+10 and t>=H7 or LOB<=t<LOB+6: c.restore()
        a=layer(hf,m);o=wsh(o,a,k,cy,-20,20,1066.,.20) if t>=WET-10 else o;o=over_(o,a)
        if WET<=t<FACES:
            def suds(c):
                if GRIN+12<=t<TINY: [ (F(c,ell(LE+x_+3*sin(t*.3+i),GH+y_,r_,r_),'#FFFFFF'),edge(c,ell(LE+x_+3*sin(t*.3+i),GH+y_,r_,r_),2.6,'#7FB7C9')) for i,(x_,y_,r_) in enumerate(((44,-228,17),(66,-210,20),(48,-196,15),(78,-232,13),(-40,-372,12),(20,-366,10)))]
            o=add_(suds)
            if t<WET+24: o=add_(lambda c:[drop(c,x_+((i*37)%60-30),y_+((t*9+i*53)%180),.9) for x_,y_ in((LK,GH-300),(LE,GH-230),(LB,GH-250),(LT_,GH-420)) for i in range(2)])
        if cl:
            w_,x_,y_=cl;rn=0 if t<SNAP3+8 else w_/1200.*85 if w_>160 else 0
            if t<POPC: 
                if t<SNAP3+14:
                    pass
                o=add_(lambda c:cloud(c,x_,y_,w_,t,lw,dk=.25))
                if rn: o=add_(lambda c:rain(c,t,x_-w_*.44,x_+w_*.44,y_+40,1220.,rn,can))
            else: o=add_(lambda c:puffs(c,x_,y_,(t-POPC)/8.,8,84.,'#C3CBE0'))
            if t<SNAP3+9: o=add_(lambda c:puffs(c,x_,y_,(t-SNAP3)/9.,12,330.))
            if POPC-14<=t<POPC-2: d=(t-POPC+14)/12.;px_,py_=U['at'][0]+330,U['at'][1]+18;o=add_(lambda c:drop(c,lerp(x_+30,px_,d),lerp(y_+30,py_,d*d),1.2))
            if POPC-2<=t<POPC+8: o=add_(lambda c:ring(c,U['at'][0]+330,U['at'][1]+20,(t-POPC+2)/10.,26))
        if WAVE-2<=t<SPL and False: pass
        if SPL-4<=t<WET: o=splash(o,t,k,cx,cy)
    if t>=STREET: o=streetf(t,k,cx,cy,sk,m,lw)
    if t<10: r=1300*sm(0,10,t)**1.3+2;o=iris(o,(1500-cx)*k+960,(700-cy)*k+540,r)
    if t>=SNAP4+3: o=o*0
    return o
def splash(o,t,k,cx,cy):
    """the wall of water comes down. in picture coordinates"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);X=lambda x:(x-cx)*k+960;Y=lambda y:(y-cy)*k+540
    if t<SPL+7:
        u=clamp((t-SPL+4)/11.);v=u*u;x0,x1=lerp(X(OX0),-500,v),lerp(X(OX1),W+500,v);y0,y1=lerp(Y(OY0),-300,v),lerp(Y(OY1),H+400,v);P=[]
        N=18
        for i in range(N): a=2*pi*i/N-pi/2;ex=abs(cos(a))**.5*(1 if cos(a)>0 else -1);ey=abs(sin(a))**.5*(1 if sin(a)>0 else -1);b=1+.10*u*sin(i*2.4+t);P.append(((x0+x1)/2+ex*(x1-x0)/2*b,(y0+y1)/2+ey*(y1-y0)/2*b))
        G=G_(c,8.);G.group([(blob(P),'#E8FAFF')]);cx_,cy_=(x0+x1)/2,(y0+y1)/2;F(c,blob([(cx_+(x-cx_)*.86,cy_+(y-cy_)*.86) for x,y in P]),WTL);F(c,blob([(cx_+(x-cx_)*.68,cy_+(y-cy_)*.68) for x,y in P]),WTR,.9)
        R=random.Random(t);[drop(c,cx_+cos(a_)*(x1-x0)*.6,cy_+sin(a_)*(y1-y0)*.6,3.) for a_ in [R.uniform(0,6.3) for _ in range(9)]]
    else:
        u=clamp((t-SPL-7)/float(WET-SPL-8));y0=lerp(-260.,H+200.,u*u);P=[(i*120.-60,y0+56*sin(i*1.1+t*.5)+30*sin(i*2.3-t*.4)) for i in range(19)];G=G_(c,8.);G.group([(blob([p for p in P]+[(W+200,H+300,0),(-200,H+300,0)]),'#E8FAFF')]);F(c,blob([(x,y+70) for x,y in P]+[(W+200,H+300,0),(-200,H+300,0)]),WTL);F(c,blob([(x,y+190+20*sin(x*.01)) for x,y in P]+[(W+200,H+300,0),(-200,H+300,0)]),WTR)
        [line_(c,[(i*190+60,y0+260+(i%3)*60),(i*190+40,y0+420+(i%3)*60)],12,'#8FD6E6') for i in range(11)]
    if SPL<=t<WET-3:
        u=(t-SPL)/float(WET-3-SPL);c.save();c.translate(lerp(620,1420,u),lerp(620,420,u)+(0 if u<.7 else 1500*(u-.7)**1.3));c.rotate(-60+430*u);c.scale(1.7*min(1.,.3+u*4),1.7*min(1.,.3+u*4));c.translate(0,230);kid(c,'ketut',P_('ketut',yaw=.2,hl=(-120.,-250.),kl='offen',al=pi,hr=(92.,-400.),ar=-1.35,br=1,kr='offen' if t%6<3 else 'griff',fl=(-44.,-20.,.6),fr=(44.,-10.,-.6),cheek=1.,m=MK(8,0,-.4),brow=1.,wind=.5,hat=1.,**eyes(-.5,0.,0.,.6)),4.6,None,t);c.restore();[bubbles(c,t,x_,y_,4,i) for i,(x_,y_) in enumerate(((420,900),(900,1000),(1500,960)))]
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);return over_(o,a)
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
def tint(a,f): return cv2.merge([cv2.multiply(a[...,i],f[i]) if i<3 else a[...,3] for i in range(4)])
def streetf(t,k,cx,cy,sk,m,lw):
    s=1. if k<1.25 else 1.5;wp=clamp((t-SUNN)/16.) if t>=SUNN else 0.;out=[]
    P={w:so(w,t) for w in('ketut','b','tove','esi')};box_=[None]
    def figs(c):
        for w in('ketut','b','tove','esi'):
            q=P[w]
            if q is None: continue
            held=None
            if w=='tove' and t<LEAVE:
                def held(G,wl,al,wr,ar):
                    if t<HOLDUP: umbrella(G.c,dict(umS(t,wr)),lw,None,t)
                if t>=HOLDUP:
                    H_=(q['at'][0]+q['hr'][0]*q['face'],q['at'][1]+q['hr'][1]-10);U=umS(t,H_);box_[0]=U;umbrella(c,U,lw,LT if t>OPEN2+10 else None,t)
            draw(w,c,q,lw,t,held)
    def alone(c): U=umS(t);box_[0]=U;umbrella(c,U,lw,LT,t)
    A=[layer(figs,m)]
    if t>=LEAVE: A.append(layer(alone,m))
    U=box_[0]
    def shd(c):
        for w,q in P.items():
            if q is not None: spot(c,q['at'][0]+10,GS+6,(150 if w=='b' else 72),14,'#1E2036',.40)
        if t>=LEAVE: spot(c,U['at'][0],GS+8,170,17,'#1E2036',.30)
    B=layer(shd,m)
    for kd in(['rain'] if wp<=0 else ['sun'] if wp>=1 else ['rain','sun']):
        o=put(bm('st_'+kd,s,0,-300,3900,1800,lambda c:street(c,kd)),s,0,-300,k,cx,cy,sk)
        if t<STREET+500 and k>0 and t<GO+30:
            def dr(c): x,y,w,h=900.,400.,330.,640.;F(c,rrect(x+3,y+3,w-6,h-6,0),'#F2C46B');F(c,poly([(x,y),(x+w*.6,y),(x+w*.35,y+h),(x,y+h)]),'#F8DB92');[(F(c,p,'#7A4632'),edge(c,p,lw)) for p in(poly([(x,y),(x-70,y+20),(x-70,y+h+26),(x,y+h)]),poly([(x+w,y),(x+w+70,y+20),(x+w+70,y+h+26),(x+w,y+h)]))]
            o=over_(o,layer(dr,m))
        o=over_(o,B)
        for a in A: o=over_(o,tint(a,(1.,.90,.84)) if kd=='rain' else a)
        if kd=='rain':
            can=(U['at'][0],U['at'][1],245.*U['open']*U['s'],150.*U['s']) if U is not None and t>=OPEN2 else (1065.,452.,322.,18.);x0,x1=cx-960/k-60,cx+960/k+60;o=over_(o,layer(lambda c:(rain(c,t,x0,x1,-200.,1190.,120,can),rain(c,t+7,x0,x1,-200.,1330.,60,None,a=.9,ln=80.)),m))
            if t<OPEN2+4: o=over_(o,layer(lambda c:[drop(c,790+i*96,446+((t*13+i*71)%190),1.) for i in range(7)],m))
        out.append(o)
    if len(out)==1: o=out[0]
    else:
        M=np.zeros((H,W),np.uint8);x=int(lerp(W+300,-300,wp));cv2.fillPoly(M,[np.int32([(x+160,0),(W+10,0),(W+10,H),(x-160,H)])],255,cv2.LINE_AA);M=cv2.GaussianBlur(M,(0,0),14);M3=cv2.merge([M]*3);o=cv2.add(cv2.multiply(out[1],M3,scale=1/255.),cv2.multiply(out[0],255-M3,scale=1/255.))
    if JOY<=t<GO+6:
        def sp(c): [star(c,U['at'][0]+x_,U['at'][1]+y_,26*sin(pi*clamp(((t-JOY+i*4)%16)/16.)),t*.1,'#FFF6D0') for i,(x_,y_) in enumerate(((-300,-190),(310,-170),(-210,-270),(200,-280)))]
        o=over_(o,layer(sp,m))
    return o
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'in_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])));LT.say()
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/indoors.jpg',frame,range(a,b_,n_),480,5);LT.say()
    else: sheet('/tmp/indoors.jpg',frame,[int(x) for x in sys.argv[1:]],760,3);LT.say()
