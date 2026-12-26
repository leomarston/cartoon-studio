    c.save();c.clipPath(poly([(0,0),(1920,0),(1920,470),(0,610)]),True);F(c,rrect(0,0,1920,700,0),'#D9581A');[F(c,poly([(-200+i*150-(t*26)%150,0),(-130+i*150-(t*26)%150,0),(-430+i*150-(t*26)%150,700),(-500+i*150-(t*26)%150,700)]),'#FF8A1F') for i in range(20)]
    c.translate(lerp(-900,700,u)+sl,430);c.scale(4.6,4.6);kid(c,'tona',P_('tona',at=(0.,268.),shoe=False,yaw=.35,m=ME(13,0,-.3,.2),brow=-.2,**eyes(.16,.45,.0,1.05-.012*d,.75)),4.4,None,t);c.restore()
    c.save();c.clipPath(poly([(0,626),(1920,486),(1920,1080),(0,1080)]),True);F(c,rrect(0,400,1920,700,0),'#3A1C6E');[F(c,poly([(-200+i*150+(t*26)%150,400),(-130+i*150+(t*26)%150,400),(170+i*150+(t*26)%150,1100),(100+i*150+(t*26)%150,1100)]),'#5A2A8C') for i in range(-3,18)]
    skull(c,lerp(2800,1230,u)-sl,840,.03*sin(t*1.8),6.2,0.,-.3+.3*sin(t*.4),0.,'#C79CFF',.0,-.3,0.,.3 if t<KEYES+16 else -.2,1,14.,SKS['tor']['hat'],0. if t<KEYES+16 else .8);t>=KEYES+12 and drop_(c,1500-sl,700+(t-KEYES-12)*7,3.4);c.restore();line_(c,[(-20,619),(1940,477)],16,CREAM)
def drop_(c,x,y,s=1.,cl='#BFE6F2'): p=blob([(x,y-13*s,0),(x+7*s,y+2*s),(x,y+9*s),(x-7*s,y+2*s)]);F(c,p,cl);edge(c,p,1.2*s,SKI)
def tsw(t):
    """everything she has"""
    b=dict(at=(960.,1010.),shoe=False,s=1.55);K=Ch((SWING-2,P_('tona',c=(6,0),h=(10,0),**{**b,**dict(yaw=.7,m=ME(12,0,-.3),brow=0.,hl=(-50.,-140.),hr=(50.,-140.),kl='faust',kr='faust'),**eyes(.2,.9,.4,1.,.6)}),1,'hold'),
     (SWING,P_('tona',p=(-10,-14),c=(-44,-6),h=(-70,-4),**{**b,**dict(yaw=.7,tilt=-.3,wind=-1.1,m=ME(17,.6,-.6,0,1),brow=0.,hl=(-96.,-236.),hr=(70.,-226.),kl='offen',kr='offen',bl=-1,br=1,fr=(-104.,-104.,1.5),fl=(14.,-6.,-.1),toes=1.),**eyes(.2,.9,.3,1.,.75)}),12,'big'))
    return act('tona',K,t)
def footshot(c,t):
    """five toes"""
    d=t-FOOT;W_(0.);F(c,rrect(0,0,1920,1080,0),'#1F0E42');[line_(c,[(960+700*cos(a),760+700*sin(a)),(960+1500*cos(a),760+1500*sin(a))],10+8*(i%3),'#5A2A8C') for i in range(26) for a in [i*2*pi/26+.02*sin(t*2+i)]];F(c,poly([(0,880),(1920,850),(1920,1080),(0,1080)]),PI1);line_(c,[(0,880),(1920,850)],8,CHK)
    v=EASE['fall']((t-HIT+5)/5.);X,Y=lerp(330,860,v),lerp(420,720,v);A=lerp(.35,-.25,v);sp=EASE['pop']((t-FOOT-3)/5.);c.save();c.translate(X,Y);c.rotate(math.degrees(A));sk,skd=SP['tona']['sk'],SP['tona']['skd'];G=Gp(c,11.)
    G.group([(tube([(-900,-1300),(-420,-520),(-190,-120),(-120,10)],[128,110,92,84]),sk),(blob([(-210,-40),(-220,90),(-150,140,0),(150,150,0),(250,120),(240,60),(120,10),(-40,-70)]),sk)]+[(ell(250+i*10*sp+(18 if i==0 else 0),[120,84,56,32,12][i]-[-6,4,16,30,46][i]*sp,[46,34,31,28,25][i],[34,24,22,20,18][i],-.12*i*sp),sk) for i in range(5)],[(blob([(-230,100),(100,120),(260,150),(200,200,0),(-230,200,0)]),skd)]);[G.fill(ell(268+i*10*sp+(20 if i==0 else 0),[112,78,51,28,8][i]-[-6,4,16,30,46][i]*sp,[15,11,10,9,8][i],[11,8,7,7,6][i]),'#F0C9A8') for i in range(5)];c.restore()
    sq=clamp((t-HIT)/3.);bx=1290+0*sq;ball(c,bx,700,150,.4,1-.35*sin(pi*min(1,sq))*(t>=HIT),1+.2*(t>=HIT),0.,11.,.8);t>=HIT and star(c,1130,700,420*(.5+.5*sq),.2,'#FFF0CE')
def comet(c,t):
    d=t-COMET;W_(0.);F(c,rrect(0,0,1920,1080,0),'#241046');speed(c,-100,2020,0,1080,t,34,'#8A4FD6',.55,320.,600.);speed(c,-100,2020,0,1080,t+3,16,'#FFB84D',.5,420.,700.)
    y=540+8*sin(t*2.2);x=lerp(560,1160,EASE['soft'](d/18.));f=[(x+150,y),(x+30,y-120),(x-200,y-150+18*sin(t*2)),(x-760,y-70+26*sin(t*1.7),0),(x-420,y-20),(x-900,y+20*sin(t*1.3),0),(x-420,y+40),(x-700,y+100+20*sin(t*2.1),0),(x-200,y+150+14*sin(t*1.5)),(x+30,y+120)]
    G=Gp(c,10.);G.group([(blob(f),'#F0503C')],[(blob([(x+150,y),(x+30,y-84),(x-240,y-92),(x-560,y+10*sin(t*2),0),(x-240,y+92),(x+30,y+84)]),'#FF8A1F'),(blob([(x+140,y),(x+20,y-56),(x-180,y-50),(x-360,y,0),(x-180,y+50),(x+20,y+56)]),'#FFD76A')],keep=1.);ball(c,x+20,y,104,t*.9,1.42,.72,0.,10.)
def jaw_(t):
    """the last thing he has left"""
    d=t-JAW;x0,y0=1300.,FG-300.
    if t<NET: u=EASE['out'](d/5.);return x0+30*u,y0-150*u,-.1,1.,0.
    u=EASE['out']((t-NET)/7.);return lerp(1330.,1350.,u),lerp(y0-150,FG-300.,u),.5*u,.25,u
# ================================================================== the stands, near
RC=random.Random(12);SEATS=[]
for r_ in range(4):
    n=(12,10,8,7)[r_];sp_=(172,205,252,300)[r_]
    for i in range(n): SEATS.append((r_,960+(i-(n-1)/2.)*sp_+RC.uniform(-14,14),(210,400,630,920)[r_]+RC.uniform(-12,12),(.94,1.16,1.46,1.80)[r_],RC.choice((0,0,1,2)),RC.choice((None,None,None,cap('#E0418C','#A82F68'),cap('#2BC4B6','#1C8F88'),flowers,feather('#8A4FD6'),cap('#F7A325','#C27A1C'))),RC.choice((ORAL,'#7CF0E0','#FF9CC4','#C79CFF','#FFF0CE')),RC.random()))
def stands(c,t,mode,by=None,bx=960.):
    """mode: ball (they all look at it), sad, hats (up they go), glad"""
    F(c,rrect(0,0,1920,1080,0),'#1A0B33');[F(c,rrect(0,y,1920,14,0),'#3A1C6E') for y in(330,540,790)]
    for i in range(7): X=130+i*280;F(c,ell(X,34+14*(i%2),40,44),ORA,.22);F(c,ell(X,34+14*(i%2),20,25),ORAL);F(c,ell(X,36+14*(i%2),11,16),'#FFF0CE')
    for r_,x,y,s,k,ht,gl,q in SEATS:
        a=0.;jw=0.;px=py=0.;lid=0.;sad=0.;hp=0;y_=y
        if mode=='ball': 
            tt=t-.5-q*1.6;yb=by(tt);px=clamp((bx-x)/420.,-1,1);py=clamp((yb-520)/330.,-1,1);y_=y+16*py*s;a=.10*px*py;jw=.35 if q>.6 else .12;lid=0.
        elif mode=='sad': u=EASE['soft']((t-DROOP-q*8)/8.);y_=y+34*u*s;a=.16*(1 if q>.5 else -1)*u;py=u;sad=u;lid=.35*u
        elif mode=='hats':
            d=t-HATS-q*5;u=clamp(d/20.);y_=y-(620+260*q)*4*u*(1-u)*(1. if d>0 else 0);a=(6.3 if q>.5 else -6.3)*EASE['soft'](u);jw=.9;hp=1 if q>.4 else 0;py=-.5
        elif mode=='glad': y_=y-26*abs(sin(t*.42+q*3))*s;a=.12*sin(t*.42+q*6);jw=.8;hp=1
        # shoulders stay in their seats
        G=Pic(c,3.6*s**.5,(0,0),SKI);G.group([(blob([(x-52*s,y+128*s,0),(x-50*s,y+76*s),(x-22*s,y+60*s),(x+22*s,y+60*s),(x+50*s,y+76*s),(x+52*s,y+128*s,0)]),mixc('#6A2FA8' if q>.5 else '#2F5F8C','#1A0B33',.42-.1*r_))]);G.group([(tube([(x,y+66*s),(x,y+44*s)],[7*s,7*s],False),BO)]) if mode!='hats' or y_>y-20 else F(c,ell(x,y+58*s,9*s,5*s),SKI)
        skull(c,x,y_,a,s,jw,px,py,gl,lid,px*.5,0.,0.,k,3.6,ht,sad,hp)
BY1=lambda t:940.-640.*abs(sin(max(0,t-B1)*pi/18.)) if t>=B1 else 940-640*min(1,(B1-t)/9.)*(1-0*t)
BY2=lambda t:880.-600.*abs(sin(max(0,t-BO1)*pi/18.)) if t>=BO1 else 880-600*min(1,(BO1-t)/9.)
def pinkball(c,x,y,r=40.,a=0.,sx=1.,sy=1.,lw=5.): c.save();c.translate(x,y);c.scale(sx,sy);G=Gp(c,lw);G.group([(ell(0,0,r,r),'#FF9CC4')],[(ell(r*.34,r*.38,r,r),'#F0709F'),(ell(-r*.40,-r*.46,r*.24,r*.15,-.6),'#FFE3EF'),(tube([(r*.1*cos(a),-r*.9),(r*.3*cos(a),0),(r*.1*cos(a),r*.9)],[r*.04]*3),'#E0578F')],keep=1.);c.restore()
# ================================================================== afterwards
CX0=1500.
def party(c,t,lw):
    d=t-PILE
    for i,(x,y,a) in enumerate(((1560,30,.2),(1650,18,2.6),(1740,36,1.),(1500,44,-.4),(1610,60,.5),(1700,62,2.9),(1790,54,.1),(1560,78,1.9),(1650,90,.3),(1740,84,2.2),(1600,110,.9),(1690,112,2.5),(1650,136,1.3))): bone(c,(x-cos(a)*46,PG+10-y-sin(a)*18),(x+cos(a)*46,PG+10-y+sin(a)*18),13,lw=4)
    dog(c,dict(at=(1650.,PG-128+4*abs(sin(t*.9))),sit=1.,jaw=.9,tongue=1.,happy=1,ear=.6,tail=.9*sin(t*1.3),load=0),lw,t)
    for w,x,k in(('tona',1330.,0.),('goyo',1120.,1.3)):
        j=abs(sin((t+k*5)*pi/8.))*70;kid(c,w,P_(w,at=(x,PG-j),shoe=False,yaw=.2*sin(t*.4+k),c=(0,-6),h=(0,-12),m=ME(22,1.,1.1,0,1),happy=1,cheek=1.,brow=1.,wind=.6*cos(t*pi/4.),hl=(-70.,SP[w]['ch']-74),hr=(70.,SP[w]['ch']-74),kl='faust',kr='faust',al=-1.8,ar=-1.3,bl=-1,br=1,fl=(-20.,-j*.35,.4),fr=(20.,-j*.35,.4),**eyes(1.)),lw,None,t)
def dam2(t):
    b=dict(at=(1640.,PG));K=Ch((SADC,dict(S0,**b,yaw=-.3,py=.8,px=-.1,hl=(-24.,-190.),hr=(30.,-190.),kl='kelle',kr='kelle',al=-.4,ar=pi+.4,sad=.4,lid=.2),1,'hold'),(SADC+9,dict(S0,**b,yaw=-.5,py=.2,px=-.7,hl=(-24.,-190.),hr=(30.,-190.),kl='kelle',kr='kelle',al=-.4,ar=pi+.4,sad=.6,lid=.2),6,'soft'),
     (GIVEB-6,dict(S0,**b,yaw=-.6,py=.3,px=-.9,chest=(-10.,-220.),head=(-22.,-316.),hl=(-120.,-186.),hr=(-70.,-160.),kl='kelle',kr='kelle',al=-.1,ar=-.2,br=1,sad=.6,lid=.2),8,'pop'),(GIVEB+8,dict(S0,**b,yaw=-.4,py=1.,px=-.3,head=(-6.,-300.),tilt=-.1,hl=(-46.,-140.),hr=(46.,-140.),sad=1.,lid=.4),9,'soft'))
    return K(t)
def tsad(t):
    b=dict(at=(1420.,PG),shoe=False);arm_=dict(hl=(-8.,-140.),hr=(30.,-138.),kl='kelle',kr='kelle',al=.2,ar=pi-.2)
    K=Ch((SADC,P_('tona',**{**b,**dict(yaw=.7,m=ME(16,.3,1.,0,1),cheek=1.,brow=.8,hl=(-40.,-126.),hr=(44.,-126.)),**eyes(.0,.9,-.2)}),1,'hold'),(GIVEB-4,P_('tona',**{**b,**dict(yaw=.7,m=ME(12,0,.6),brow=.7,hl=(40.,-150.),hr=(78.,-150.),kl='kelle',kr='kelle',al=.0,ar=.1,br=1),**eyes(.05,.9,.3)}),6,'pop'),
     (GIVEB+4,P_('tona',**{**b,**arm_,**dict(yaw=.4,nod=.2,m=ME(17,0,1.),cheek=1.,brow=.7),**eyes(.1,.3,.7)}),6,'soft'),(DROOP-3,P_('tona',**{**b,**arm_,**dict(yaw=.8,m=ME(12,0,-.3),brow=.6),**eyes(.0,.9,-.2,.9)}),6,'soft'))
    return act('tona',K,t)
def tgum(t):
    b=dict(at=(1240.,PG),shoe=False,hl=(-46.,-136.),kl='kelle',al=1.2,hr=(38.,-112.));K=Ch((TLOOK-4,P_('tona',**{**b,**dict(yaw=-.7,m=ME(9,0,-.6),brow=.4),**eyes(.3,-.8,.3)}),1,'hold'),(TLOOK+3,P_('tona',**{**b,**dict(yaw=.7,m=ME(9,0,-.8),brow=.8),**eyes(.1,.9,.0)}),7,'soft'),(TLOOK+12,P_('tona',**{**b,**dict(yaw=-.2,nod=.5,m=ME(9,0,-.9),brow=.7),**eyes(.25,-.4,1.)}),6,'soft'),
     (CHEW+8,P_('tona',**{**b,**dict(yaw=.6,m=ME(9,.1,-.3),brow=.9),**eyes(.0,.8,-.1,.9)}),6,'soft'),(BIG+8,P_('tona',c=(-6,0),h=(-10,-2),**{**b,**dict(yaw=.6,m=ME(13,.6,-.3),brow=1.3),**eyes(-.3,.8,-.1,.7)}),6,'pop'),(LOOSE-6,P_('tona',c=(-2,-4),h=(-2,-6),**{**b,**dict(yaw=.6,m=ME(20,.7,1.1,0,1),cheek=1.,brow=1.1),**eyes(-.1,.8,-.2,1.)}),6,'pop'))
    return act('tona',K,t)
def ggum(t):
    b=dict(at=(1450.,PG));bu=Ch((CHEW,0.,1,'hold'),(CHEW+14,.7,10,'pop'),(CHEW+22,.6,4,'soft'),(BIG,1.1,9,'pop'),(BIG+12,1.0,4,'soft'),(BIG+17,1.62,10,'pop'))(t) if t<LOOSE else 0.
    K=Ch((TLOOK-4,P_('goyo',**{**b,**dict(yaw=-.6,m=ME(9,0,-.5),brow=.6,chew=1.),**eyes(.2,-.8,.1)}),1,'hold'),(CHEW,P_('goyo',**{**b,**dict(yaw=-.1,nod=-.1,m=ME(8,0,.2,.3),brow=(1.1,.2),chew=1.),**eyes(.2,.3,-.6)}),6,'pop'),(CHEW+13,P_('goyo',**{**b,**dict(yaw=.0,m=ME(7,.05,0.),brow=.5),**dict(eyes(.1,.0,.9),pr=.9)}),6,'soft'),
     (BIG+2,P_('goyo',c=(0,-4),h=(-6,-8),**{**b,**dict(yaw=.0,sq=1.04,m=ME(7,.05,0.),brow=1.,cheek=1.,hl=(-60.,-150.),hr=(60.,-150.),kl='offen',kr='offen',al=pi+.4,ar=-.4,bl=-1,br=1),**dict(eyes(-.1,.0,.9),pr=.8)}),7,'soft'),
     (LOOSE,P_('goyo',**{**b,**dict(yaw=.0,nod=.4,m=ME(18,.4,1.,0,1),brow=1.,cheek=1.,hl=(-66.,-140.),hr=(66.,-140.),kl='offen',kr='offen',al=pi+.4,ar=-.4,bl=-1,br=1),**eyes(-.1,.0,.9)}),4,'pop'))
    r=act('goyo',K,t);r['bub']=bu;return r
# ================================================================== up again
def tower(c,t,lw):
    """they build themselves into a ladder. (0,0) of the picture is 1920 x 1080"""
    d=t-UP;v=EASE['soft']((t-UP)/float(TOP-UP-2));W_(sm(TOP-26,TOP-8,t));sh=lerp(0.,2500.,v);F(c,rrect(-20,-20,1960,1120,0),mixc('#120726','#6CC9D8',sm(TOP-22,TOP,t)))
    for i in range(16): X=(i*263)%1920;w=70+(i*37)%90;h=300+(i*71)%260;Y=-1900+sh*.75+(i%3)*500;F(c,rrect(X,Y-h,w,h,0),'#241046',1-_W[0]);F(c,poly([(X,Y),(X+w,Y),(X+w/2,Y+50)]),'#241046',1-_W[0]);[F(c,rrect(X+14,Y-40-j*60,14,20,1),ORA,.6*(1-_W[0])) for j in range(3)]
    R_=lerp(110.,980.,v**2.2);hy=lerp(150.,430.,v);F(c,ell(960,hy,R_*1.25,R_*1.25),'#FFF6D8',.10);F(c,ell(960,hy,R_*1.1,R_*1.1),'#FFF6D8',.14);F(c,ell(960,hy,R_,R_),SKY)
    sw=10*sin(t*.35)
    for j in range(6):
        y=1010-j*250.+sh*0+lerp(260.,-0.,EASE['pop'](d/12.))+(1-v)*0;n=('lang','dame','kurz')[j%3]
    H0=lerp(1080.,520.,EASE['pop'](d/14.));y=H0
    kd=lambda:None
    base=H0+300;Y=base
    for j in range(5):
        n=('dame','lang','kurz','lang','dame')[j];s=.9;hh=SKS[n]['h']*330*s;x=960+sw*(1-j*.2)
        c.save();c.translate(x,Y+hh*.0);skel(c,n,dict(S0,s=s,at=(0.,0.),yaw=.1*sin(t*.3+j),py=-1. if j==0 else -.4,jaw=.4,happy=1 if j%2 else 0,hl=(-40.,-SKS[n]['h']*350),hr=(40.,-SKS[n]['h']*350),kl='griff',kr='griff',al=-1.4,ar=-1.7,bl=-1,br=1),3.6,None,t);c.restore();Y+=hh*.98
    top=base-SKS['dame']['h']*330*.9+8
    x=960+sw*1.2;kid(c,'goyo',P_('goyo',at=(x-84,top),yaw=.1,m=ME(20,.6,1.1,0,1),cheek=1.,brow=.9,hl=(-70.,-170.),hr=(50.,-120.),kl='offen',al=pi+.5,bl=-1,**eyes(.0,.2,-.9)),lw,None,t);dog(c,dict(at=(x+150,top+4),sit=1.,s=.95,jaw=.7,tongue=.9,tail=.8*sin(t*1.1),ear=.5,py=-.8),lw,t)
    kid(c,'tona',P_('tona',at=(x+24,top),shoe=False,yaw=.1,m=ME(20,.7,1.1,0,1),cheek=1.,brow=.9,hl=(-44.,-138.),kl='kelle',al=1.2,hr=(72.,-250.),kr='offen',ar=-1.2,br=1,**eyes(.0,.1,-.9)),lw,None,t,held=lambda G,wl,al,wr,ar:ball(G.c,wl[0]-4,wl[1]+22,34,.3));W_(1.)
# ================================================================== nobody has been waiting for long
TBX=DRX-262.;GBX=DRX-590.
def mb(t):
    b=dict(at=(DRX-425.,DY(DRX-425.)+16));ic=dict(hr=(30.,-94.),kr='faust',ar=-1.2,br=-1)
    K=Ch((BACK,P_('mirna',c=(2,0),h=(3,0),**{**b,**ic,**dict(yaw=.7,m=ME(8,0,-.5),brow=(.7,.1),hl=(46.,-86.),kl='platt',al=.0,bl=1),**eyes(.36,.9,-.1)}),1,'hold'),(INHAND+3,P_('mirna',c=(2,2),h=(3,4),**{**b,**ic,**dict(yaw=.6,nod=.3,m=ME(8,.05,-.2),brow=.8,hl=(48.,-80.),kl='platt',al=.0,bl=1),**eyes(.0,.8,.5)}),4,'pop'),
     (SNIFM,P_('mirna',c=(6,2),h=(14,6),**{**b,**ic,**dict(yaw=.8,nod=.2,tilt=.1,m=ME(8,0,-.4,.3),brow=(.1,.8),hl=(42.,-92.),kl='platt',al=.0,bl=1),**eyes(.45,.9,.4,1.,.2)}),6,'soft'),
     (SHOEB-6,P_('mirna',**{**b,**ic,**dict(yaw=.7,m=ME(12,0,.9),brow=.4,cheek=1.,hl=(14.,-78.),kl='griff',al=.4,bl=1),**eyes(.2,.9,-.2)}),6,'pop'),
     (LOOKA,P_('mirna',**{**b,**ic,**dict(yaw=.8,m=ME(8,.1,-.2),brow=.8,hl=(14.,-78.),kl='griff',al=.4,bl=1),**eyes(.0,1.,.1,.9)}),6,'soft'),(HOUT+5,P_('mirna',**{**b,**ic,**dict(yaw=.8,m=ME(8,.3,-.4),brow=1.2,hl=(14.,-78.),kl='griff',al=.4,bl=1),**eyes(-.2,1.,.3,.7)}),5,'pop'),(LOOKB,P_('mirna',**{**b,**ic,**dict(yaw=.7,m=ME(8,0,-.6),brow=(.8,.1),hl=(14.,-78.),kl='griff',al=.4,bl=1),**eyes(.36,.9,.2)}),6,'soft'))
    return act('mirna',K,t)
def tz(t):
    b=dict(at=(TBX,DY(TBX)));N=dict(hl=(-36.,-112.),hr=(38.,-112.))
    K=Ch((BACK,P_('tona',c=(-10,2),h=(-20,4),face=1,**{**b,**dict(yaw=-.6,m=ME(16,.4,1.,0,1),brow=1.,cheek=1.,hl=(-40.,-150.),kl='kelle',al=1.6,hr=(38.,-112.)),**eyes(.0,-.9,.3)}),1,'hold'),(INHAND-3,P_('tona',c=(-18,4),h=(-34,6),**{**b,**dict(yaw=-.7,m=ME(14,.3,1.,0,1),brow=1.,cheek=1.,hl=(-104.,-116.),kl='offen',al=pi-.3,bl=-1,hr=(38.,-112.)),**eyes(.0,-.9,.5)}),6,'pop'),
     (SNIFM-4,P_('tona',**{**b,**dict(yaw=-.6,m=ME(16,.15,.7,0,1),brow=1.1,hl=(-14.,-170.),hr=(12.,-170.),kl='griff',kr='griff',al=-1.2,ar=-1.9),**eyes(-.1,-.9,.4,.8)}),6,'soft'),
     (SHOEB+2,P_('tona',c=(-10,2),h=(-18,4),**{**b,**dict(yaw=-.7,m=ME(18,.4,1.1,0,1),brow=1.,cheek=1.,hl=(-90.,-120.),kl='griff',al=pi,bl=-1,hr=(38.,-112.)),**eyes(.0,-.9,.6)}),6,'pop'),
     (ON-5,P_('tona',p=(-2,8),c=(8,22),h=(14,30),**{**b,**dict(yaw=.1,nod=.4,tilt=.1,m=ME(9,0,.3,.3),hl=(-26.,-70.),kl='griff',al=1.7,hr=(2.,-64.),kr='griff',ar=2.1,fl=(-14.,-40.,-.3),fr=(12.,0.,0.)),**eyes(.2,.0,1.)}),7,'soft'),
     (SMILE,P_('tona',**{**b,**N,**dict(yaw=.0,m=ME(20,0,1.1),brow=.7,cheek=1.,happy=1),**eyes(1.)}),6,'pop'),(LOOKA-2,P_('tona',**{**b,**N,**dict(yaw=.7,m=ME(12,.2,-.2),brow=.9),**eyes(-.1,.9,.2,.9)}),6,'soft'),
     (HOUT+3,P_('tona',c=(-8,-2),h=(-12,-4),**{**b,**dict(yaw=.8,m=ME(12,.5,-.8),brow=1.3,hl=(-46.,-140.),hr=(48.,-150.),kl='offen',kr='offen'),**eyes(-.4,.9,.5,.6)}),5,'pop'),(LOOKB,P_('tona',**{**b,**dict(yaw=.75,m=ME(13,0,-.9),brow=(.9,.1),hl=(-44.,-122.),hr=(44.,-122.),kl='griff',kr='griff',al=.6,ar=pi-.6),**eyes(.38,.9,.35)}),6,'soft'))
    r=act('tona',K,t);r['shoe']=t>=ON;return r
def gz(t):
    b=dict(at=(GBX,DY(GBX)));K=Ch((BACK,P_('goyo',**{**b,**dict(yaw=.7,m=ME(14,0,.8),brow=.6,cheek=1.),**eyes(.05,.9,.1)}),1,'hold'),(ON,P_('goyo',**{**b,**dict(yaw=-.2,nod=-.2,m=ME(10,.5,-.2),brow=.8,hr=(20.,-206.),kr='zeig',ar=-2.,br=1),**eyes(.0,.0,.9,.8)}),6,'soft'),
     (DOGIN+4,P_('goyo',**{**b,**dict(yaw=.5,m=ME(12,0,.2),brow=.6),**eyes(.0,.9,.4)}),6,'soft'),(HOUT+4,P_('goyo',c=(-4,-3),h=(-8,-6),**{**b,**dict(yaw=.7,m=ME(16,.7,-.9,0,1),brow=1.2,hl=(-60.,-150.),hr=(60.,-150.),kl='offen',kr='offen'),**eyes(-.4,.9,.6,.55)}),5,'pop'),(LOOKB+2,P_('goyo',**{**b,**dict(yaw=.55,m=ME(12,0,-.8),brow=(.2,.9)),**eyes(.36,.7,.6)}),6,'soft'))
    return act('goyo',K,t)
DZ=DRX+330.
def dz(t):
    """with somebody's arm"""
    if t<DOGIN: return None
    g=DY(DRX)+44.;u=(t-DOGIN)/float(SITD-DOGIN);b=dict(load=1,ear=.2)
    if u<1: v=clamp(u*1.5);x=lerp(DRX+20.,DZ,v);return dict(b,at=(x,g+20*(1-v)+(90*(1-v*3) if v<.33 else 0)-150*sin(pi*v)),face=1 if v<.98 else -1,run=1.1+v*2,tail=.7*sin(t),head=(0,-8),happy=1)
    sc_=SCR<=t<LOOKA+2;b.update(at=(DZ,g),face=-1,sit=EASE['soft']((t-SITD)/6.),head=(-2 if not sc_ else -6,-4 if not sc_ else 4+2*sin(t*1.5)),tail=.6*sin(t*.9))
    if sc_: b.update(happy=1,tilt=-.28,ear=.1+.3*abs(sin(t*1.5)))
    elif t<AWAY: b.update(px=.5 if t<HOUT+4 else 1.,py=.1 if t<HOUT+4 else .5,pr=.9 if t<HOUT+4 else .7,ear=.2 if t<HOUT+4 else .8)
    else: v=EASE['soft']((t-AWAY)/6.);b.update(px=-1.*v+1.*(1-v),py=-.8*v+.5*(1-v),lid=.42*v,tilt=-.22*v,head=(-10*v,-12*v),tail=-.5)
    return b
def armload(c,x,y,t):
    """the arm in his mouth. it's a kind arm"""
    sc_=sm(SCR-6,SCR,t)*(1-sm(LOOKA+2,LOOKA+8,t)) if t<LOOKB else 0.;a=(x+4,y+4);bone(c,(x-46,y-6),(x+34,y+10),11,lw=3.6);el=(x+36,y+10);A=lerp(-.35,-2.25,sc_);w=polar(el,A,78);bone(c,el,w,10,lw=3.6);bhand(c,w,A-.25*sc_+(.5*sin(t*1.5) if sc_>.5 else .15*sin(t*.4)),'offen' if sc_<.5 else 'griff',1.1,3.2,1)
def bonehand(c,t):
    """out of the drain, flat, waiting. where have we seen this before"""
    if t<HOUT: return
    u=EASE['pop']((t-HOUT)/9.);x,y=DRX+10.,DY(DRX)+4.;c.save();c.clipRect(skia.Rect.MakeLTRB(DRX-400,-500,DRX+500,y+8));W=(x-20,y+150-262*u);a=-.02-.9*(1-u);bone(c,(x+26,y+230-60*u),(W[0]+4,W[1]+8),14,lw=4.4);tp=(t-TAPS)%14 if t>=TAPS and t<LOOKB+4 else 99;kd='platt' if tp>4 else 'kelle';c.translate(*W);c.scale(-1,1);bhand(c,(0.,0.),a,kd,2.3,4.6,1);c.restore()
# ================================================================== the camera
def fol(t): x=bply(t)[0];return x
SHOTS=[(0,[(0,(1.42,1450.,640.),1,'hold'),(8,(1.55,1500.,650.),40,'soft'),(PTN-3,(1.95,1640.,700.),10,'soft'),(SEE-2,(1.95,1560.,740.),9,'soft'),(OFFS,(1.7,1590.,690.),12,'soft'),(ROLL-2,(1.5,1580.,690.),12,'soft')]),
 (PLAY,[(PLAY,(1.22,2790.,960.),1,'hold'),(PASS,(1.30,2740.,975.),14,'soft'),(KICK,(1.22,2800.,970.),6,'soft'),(KICK+1,lambda t:(1.05,min(DRX,2616+92.*(t-KICK))-0.,gy(min(DRX,2616+92.*(t-KICK)))+60.),5,'soft')]),
 (ROLLD,[(ROLLD,lambda t:(1.05,min(DRX-120.,fol(t)+120.),gy(min(DRX-120.,fol(t)+120.))+110.),1,'hold'),(STOP-10,(1.2,DRX-190.,gy(DRX)+130.),16,'soft'),(DOGS+2,(1.75,DRX-90.,DY(DRX)-70.),10,'soft'),(DROP+3,(1.5,DRX-150.,DY(DRX)-100.),6,'soft'),(HANDM-4,(2.0,DRX-370.,DY(DRX-370.)-135.),9,'soft'),(GULP+4,(2.15,DRX-360.,DY(DRX-360.)-140.),14,'soft')]),
 (POV,[(POV,(1.,960.,540.),1,'hold')]),(LAND-12,[(LAND-12,(1.35,1190.,860.),1,'hold'),(STAD,(.50,2060.,600.),12,'soft'),(TURNH,(.54,2000.,620.),34,'soft')]),(BNC,[(BNC,(1.,960.,540.),1,'hold')]),
 (ASK,[(ASK,(1.5,1570.,880.),1,'hold'),(SIGH-3,(2.5,1530.,870.),8,'soft'),(LETGO+2,(1.9,1540.,940.),7,'soft'),(PNT-2,(1.5,1560.,870.),8,'soft'),(DEAL+2,(1.42,1580.,850.),10,'soft')]),
 (KPR,[(KPR,(1.02,1300.,620.),1,'hold'),(KPR+1,(1.45,1300.,560.),24,'soft')]),(RUN1,[(RUN1,lambda t:(1.12,GR1.x(t)+190.,820.),1,'hold'),(HOOK-10,(1.32,XL+120.,830.),14,'soft')]),
 (GOY,[(GOY,(1.62,4110.,880.),1,'hold'),(GOY+2,(1.75,4090.,880.),18,'soft')]),(FLY2,[(FLY2,(1.0,1300.,640.),1,'hold'),(CATCH2,(1.16,1080.,600.),9,'soft')]),(SHOT3,[(SHOT3,(1.62,4110.,880.),1,'hold'),(SHOT3+2,(1.75,4090.,880.),16,'soft')]),(KICK3+2,[(KICK3+2,(1.0,1300.,650.),1,'hold'),(BACKT+4,(1.2,1300.,620.),14,'soft')]),
 (SLUMP,[(SLUMP,(1.35,4400.,900.),1,'hold'),(NOSE-6,(2.3,DGX+110.,PG-50.),12,'soft'),(SNAP_+3,(1.45,DGX+90.,920.),8,'soft')]),(MISS,[(MISS,(1.05,1300.,640.),1,'hold')]),(GETIT-1,[(GETIT-1,(2.0,4215.,PG-110.),1,'hold'),(PLAN-2,(1.62,4570.,PG-130.),9,'soft')]),
 (RUN,[(RUN,(1.,960.,540.),1,'hold')]),(KP2,[(KP2,(1.04,1300.,640.),1,'hold'),(KA2+4,(1.3,1300.,700.),10,'soft')]),(KEYES,[(KEYES,(1.,960.,540.),1,'hold')]),(JAW,[(JAW,(1.18,1310.,600.),1,'hold'),(GOAL,(1.02,1300.,620.),6,'soft')]),(HATS,[(HATS,(1.,960.,540.),1,'hold')]),
 (PILE,[(PILE,(1.22,1420.,840.),1,'hold'),(SADC-6,(1.5,1520.,870.),12,'soft'),(GIVEB+10,(1.62,1530.,870.),16,'soft')]),(DROOP,[(DROOP,(1.,960.,540.),1,'hold')]),(OLDB,[(OLDB,(2.9,1490.,990.),1,'hold'),(OLDB+2,(3.2,1486.,994.),20,'soft')]),
 (TLOOK,[(TLOOK,(1.55,1340.,890.),1,'hold'),(CHEW-4,(1.85,1390.,870.),10,'soft'),(BIG,(1.75,1400.,870.),12,'soft'),(LOOSE,(1.6,1400.,900.),6,'soft')]),(BO1+3,[(BO1+3,(1.,960.,540.),1,'hold')]),(TEAR,[(TEAR,(2.5,2010.,900.),1,'hold'),(TEAR+2,(2.7,2010.,896.),20,'soft')]),(UP,[(UP,(1.,960.,540.),1,'hold')]),
 (BACK,[(BACK,(1.9,DRX-350.,DY(DRX-350.)-130.),1,'hold'),(SNIFM,(2.05,DRX-370.,DY(DRX-370.)-120.),12,'soft'),(ON-8,(1.7,DRX-330.,DY(DRX-330.)-125.),10,'soft'),(DOGIN-2,(1.42,DRX-60.,DY(DRX-60.)-110.),12,'soft'),(SITD+2,(1.8,DRX+190.,DY(DRX+190.)-70.),12,'soft'),(LOOKA,(1.45,DRX-50.,DY(DRX-50.)-90.),12,'soft'),(HOUT+8,(1.6,DRX-30.,DY(DRX-30.)-95.),12,'soft'),(AWAY-3,(1.75,DRX+130.,DY(DRX+130.)-70.),14,'soft')])]
_K=[(a,Ch(*k)) for a,k in SHOTS]
def cam(t): i=max(j for j,(a,_) in enumerate(_K) if a<=t);return _K[i][1](t)
def shake(t):
    s=[0.,0.]
    for f,a in((KICK,16),(LAND,24),(LAND+4,10),(TOK,5),(KICK2,12),(CATCH2,12),(KICK3,14),(BOUNCE,14),(TRIP+7,16),(R1,8),(R2,8),(R3,20),(KA2+4,14),(HIT,30),(COMET,14),(NET,26),(DROP,4),(CRK+2,14),(HOUT+4,4)):
        if f<=t<f+10: e=a*math.exp(-(t-f)/3.);s[0]+=e*(.4 if (t-f)%4<2 else -.4);s[1]+=e*(1 if (t-f)%2==0 else -1)
    if ROAR<=t<CRK: s[0]+=5*sin(t*2.9);s[1]+=5*cos(t*3.7)
    if RUN<=t<KP2: s[1]+=2.5*abs(sin((t-RUN)*.30*pi))
    return s
# ================================================================== putting it together
def layer(f,m): S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.setMatrix(m);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over_(o,a): al=a[...,3];ia=255-al;return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
def whole(f):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(skia.Color(0,0,0));f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
_BM={}
def bm(name,s,x0,y0,w,h,f):
    k=(name,s,x0)
    if k not in _BM:
        if len(_BM)>4: _BM.pop(next(iter(_BM)))
        S=skia.Surface(int(w*s),int(h*s));c=S.getCanvas();c.clear(0);c.scale(s,s);c.translate(-x0,-y0);w0=_W[0];f(c);W_(w0);_BM[k]=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
    return _BM[k]
def put(B,s,x0,y0,k,cx,cy,sk): M=np.float32([[k/s,0,960-(cx-x0)*k+sk[0]],[0,k/s,540-(cy-y0)*k+sk[1]]]);return cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_AREA if k/s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def spot(c,x,y,w,h=11.,cl='#6E4A3A',a=.34): F(c,ell(x,y,w,h),cl,a)
def pos(q): return q['at'][0],q['at'][1]
def inhole():
    y=gy(DRX)+250;p=skia.Path();p.addRect(skia.Rect.MakeLTRB(DRX-400,-900,DRX+400,y));e=ell(0,2,142,44);m=skia.Matrix();m.setRotate(math.degrees(math.atan(SL)));m.postTranslate(DRX,y);e.transform(m);return skia.Op(p,e,skia.PathOp.kUnion_PathOp)
def frame(t,quick=False):
    k,cx,cy=cam(t);sk=shake(t);m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);lw=4.0+1.3/k;s=1. if k<1.3 else 1.6 if k<2.2 else 2.
    ms=skia.Matrix();ms.setTranslate(sk[0],sk[1])
    if t<POV or t>=BACK:
        W_(1.);x0=650.;wd=4700.;o=put(bm('street',s,x0,-100.,wd,1900.,street),s,x0,-100.,k,cx,cy,sk)
        def f(c):
            sh=lambda x,y,w: spot(c,x+8,y+4,w,w*.17)
            if t>=BACK: drain(c,front=True)
            if t<PLAY:
                for x,w in((TX_,48),(GX_,64)): sh(x,WU(x),w)
                sh(DX_,WU(DX_)+8,66);CRATE(c);shoe_in=TAKE+2<=t
                dog(c,da(t),lw,t);kid(c,'goyo',ga(t),lw,LT,t)
                def th(G,wl,al,wr,ar):
                    if OFFS+8<=t<TAKE: p=polar(wr,ar,18);shoe(G.c,p[0]-10,p[1]+22,-.2 if t<GIV-3 else .1,1.,lw)
                kid(c,'tona',ta(t),lw,LT,t,hand=th)
                def mh(G,wl,al,wr,ar):
                    if shoe_in: p=polar(wl,al,8);shoe(G.c,p[0]-14,p[1]+6,-.35,.9,lw)
                    p=polar(wr,ar,16);pt=PTN-3<=t<OFFS+4;ice(G.c,p[0],p[1]+(8 if not pt else 0),(.25 if not PTN-20<=t<PTN-3 else -.3) if not pt else -1.95,1.,.92,lw)
                kid(c,'mirna',ma(t),lw,LT,t,held=mh)
                x,y,a=bply(t);sh(x,y+34,34) if t>=ROLL else 0;ball(c,x,y,34,a,1.,1.,0.,lw)
                if POPB<=t<POPB+7: u=(t-POPB)/7.;[line_(c,[polar((GX_+6,WU(GX_)-196),i*pi/5,34+30*u),polar((GX_+6,WU(GX_)-196),i*pi/5,48+46*u)],5*(1-u)+1,'#F0709F') for i in range(10)]
            elif t<ROLLD:
                a,b=tb(t),gb(t);x,y,r=bply(t);sh(a['at'][0],a['at'][1],50);sh(b['at'][0],b['at'][1],66);t<KICK+4 and spot(c,x,ST(x)+4,30-min(16,(ST(x)-34-y)*.05),6)
                dq=dict(at=(2380.,ST(2380.)+20),sit=0.,tail=.7*sin(t*.9),jaw=.6,tongue=.7,px=.7,ear=.3+.2*sin(t*.4),run=None);sh(2380,ST(2380)+20,70);dog(c,dq,lw,t);kid(c,'goyo',b,lw,LT,t);kid(c,'tona',a,lw,LT,t)
                if t<KICK: ball(c,x,y,34,r,1.,1.,0.,lw)
                else: ball(c,x,y,34,r,1.5,.74,.10,lw);[line_(c,[(x-70-j*20,y-20+j*20),(x-300-j*60,y-34+j*20)],6-j,'#FFF6E0',.7) for j in range(3)]
                if KICK<=t<KICK+6: star(c,SX2+60,ST(SX2)-40,70*(1-(t-KICK)/6.)+10,t,'#FFFFFF')
            elif t<POV:
                x,y,r=bply(t)
                if t<STOP: spot(c,x,gy(x)+264,30,6)
                if t<DROP: ball(c,x,y,34,r,1.,1.,0.,lw)
                elif t<DROP+14: c.save();c.clipPath(inhole(),True);ball(c,x,y,34,r,1.,1.,0.,lw);c.restore()
                q=md(t)
                if q: sh(*pos(q),32);kid(c,'mirna',q,lw,None,t,held=lambda G,wl,al,wr,ar:(shoe(G.c,-26,-66,-.4,.8,lw),ice(G.c,*add(polar(wr,ar,14),(0,8)),.25,.97,.9,lw)))
                g_=gd(t);sh(*pos(g_),62);kid(c,'goyo',g_,lw,LT,t);q=td(t);sh(*pos(q),48);kid(c,'tona',q,lw,LT,t);q=dd(t)
                if q: sh(*pos(q),70);dog(c,q,lw,t)
                if LICK+2<=t<LICK+10: [F(c,ell(DRX-30+math.cos(i*1.3)*30,y-20+math.sin(i*2.1)*20-(t-LICK)*2,4,5),'#BFE6F2') for i in range(4)]
                if DROP+3<=t<DROP+10: u=(t-DROP-3)/7.;[line_(c,[(DRX+a*60,gy(DRX)+230-30*u),(DRX+a*80,gy(DRX)+196-60*u)],5*(1-u)+1,'#FFFFFF') for a in(-1,-.3,.4,1.1)]
            else:
                q=mb(t);sh(*pos(q),32);u_=.88
                def mh(G,wl,al,wr,ar):
                    if t<SHOEB+3: shoe(G.c,-26,-66,-.4,.8,lw)
                    p=polar(wr,ar,14);ice(G.c,p[0],p[1]+8,.25,u_,.9,lw,((t-BACK)%40)/40. if t<ON else 0.)
                    if t>=INHAND:
                        if t<SHOEB-6: h=26*abs(sin((t-INHAND)*.55))*math.exp(-(t-INHAND)/5.);p=polar(wl,al,16);ball(G.c,p[0],p[1]-32-h,32,(t-SNIFM)*.14 if t>SNIFM else 0.,1.,1.,0.,lw)
                        else: ball(G.c,wl[0]+2,wl[1]+2,32,.8,1.,1.,0.,lw)
                g_=gz(t);sh(*pos(g_),62)
                kid(c,'goyo',g_,lw,LT,t);kid(c,'mirna',q,lw,LT,t,held=mh);q=tz(t);sh(*pos(q),48)
                def th(G,wl,al,wr,ar):
                    if t<INHAND: p=polar(wl,al,12);ball(G.c,p[0]-(14 if t>=INHAND-3 else 0),p[1]+(-26 if t>=INHAND-3 else 20),34,.3,1.,1.,0.,lw)
                    if SHOEB+3<=t<ON: p=polar(wl,al,16) if t<ON-4 else polar(wl,al,14);shoe(G.c,p[0]-10,p[1]+20,.2,1.,lw)
                kid(c,'tona',q,lw,LT,t,hand=th);bonehand(c,t);q=dz(t)
                if q: sh(*pos(q),70);dog(c,q,lw,t,lambda G,x,y:armload(G.c,x,y,t))
                if SCR<=t<LOOKA: [line_(c,[(DZ-60+i*14,DY(DRX)-160-6*i%3),(DZ-66+i*16,DY(DRX)-178-4*(t%3))],4,DARK) for i in range(3)]
        o=over_(o,layer(f,m))
    elif t<FALL:
        W_(1.);o=whole(lambda c:(c.setMatrix(ms),F(c,rrect(-40,-40,2000,1160,0),'#120726'),[F(c,poly([(960+450*cos(a),540+450*sin(a)),(960+450*cos(a+.05),540+450*sin(a+.05)),(960+1500*cos(a+.10),540+1500*sin(a+.10)),(960+1500*cos(a-.05),540+1500*sin(a-.05))]),'#241046') for a in [i*pi/10+.1 for i in range(20)]],heads(c,t),[line_(c,[(560+i*61%800,1100-((t*70+i*233)%900)),(560+i*61%800,1230-((t*70+i*233)%900))],7,'#FFF0CE',.5) for i in range(16)] if ROAR<=t<CRK else 0))
    elif t<LAND-12:
        v=sm(INV0,INV1,t)
        def f(c):
            c.setMatrix(ms);F(c,rrect(-40,-40,2000,1160,0),mixc('#5C4A6E','#120726',v));r=lerp(520,60,clamp((t-FALL)/34.)**.6);F(c,ell(960,-40,r*1.5,r*1.2),SKY,.25);F(c,ell(960,-60,r,r*.8),SKY)
            [line_(c,[((i*197)%1920,1200-((t*120+i*331)%1500)),((i*197)%1920,1200-((t*120+i*331)%1500)+220+(i%5)*70)],4+i%4*2,mixc('#8A7A9E','#5A2A8C',v),.8) for i in range(26)];tumble(c,t)
        o=whole(f);W_(1.)
    elif BNC<=t<ASK: W_(0.);o=whole(lambda c:(stands(c,t,'ball',BY1),spot(c,960,1052,150*(1-.5*clamp((900-BY1(t))/600.)),20,'#0C0418',.6),ball(c,960,BY1(t),118,t*.12,1+.16*(BY1(t)>900),1-.16*(BY1(t)>900),0.,9.,.6)))
    elif HATS<=t<PILE: W_(0.);o=whole(lambda c:stands(c,t,'hats'))
    elif DROOP<=t<OLDB: W_(0.);o=whole(lambda c:stands(c,t,'sad'));o=cv2.multiply(o,1-.28*EASE['soft']((t-DROOP)/14.))
    elif BO1+3<=t<TEAR: W_(0.);o=whole(lambda c:(stands(c,t,'ball' if t<BO2 else 'ball',BY2),pinkball(c,960,BY2(t),130,t*.1,1+.2*(BY2(t)>840),1-.2*(BY2(t)>840),9.)))
    elif RUN<=t<KP2: W_(0.);o=whole(lambda c:(c.setMatrix(ms),planet(c,t),runs(c,t)))
    elif KEYES<=t<SWING: o=whole(lambda c:eyesplit(c,t))
    elif FOOT<=t<COMET: o=whole(lambda c:(c.setMatrix(ms),footshot(c,t)))
    elif COMET<=t<JAW: o=whole(lambda c:(c.setMatrix(ms),comet(c,t)))
    elif UP<=t<BACK: o=whole(lambda c:tower(c,t,5.));W_(1.)
    elif SWING<=t<FOOT:
        W_(0.);o=put(bm('pitch',1.,2600.,-300.,3000.,1800.,lambda c:pitch(c,2500,5700)),1.,2600.,-300.,1.75,4080.,750.,sk);o=over_(cv2.multiply(o,.62),layer(lambda c:(spot(c,960,1016,110,16,'#0C0418',.6),ball(c,1110,962,52,0.,1.,1.,0.,7.,.7),kid(c,'tona',tsw(t),4.2,None,t)),ms))
    elif KPR<=t<RUN1 or FLY2<=t<SHOT3 or KICK3+2<=t<SLUMP or MISS<=t<GETIT-1 or KP2<=t<KEYES or JAW<=t<HATS:
        W_(0.);lk=-1 if CATCH2<=t<SHOT3 or t>=NET else 0;o=put(bm('fgoal%d'%lk,s if s<2 else 1.6,-300.,-300.,3200.,1800.,lambda c:fgoal(c,lk)),s if s<2 else 1.6,-300.,-300.,k,cx,cy,sk)
        def f(c):
            ps=0.;px,py=1360.,FG-290.
            if t>=NET: d=t-NET;ps=1.5*(1-math.exp(-d/2.))*(.55+.45*math.exp(-d/8.))
            fnet(c,ps,px,py);b=bgoal(t);q=None
            if FENCE<=t<BACKT+9: spot(c,1300,FG+28,560,18,'#0C0418',.5);fence(c,t)
            elif t<JAW or t<JAW+0: q=tor(t)
            if q is not None:
                spot(c,q['at'][0],q['at'][1]+6,150,16,'#0C0418',.55);r_=skel(c,'tor',q,4.6,LT,t)
                if LONG<=t<SHOT3:
                    u=EASE['snap']((t-LONG)/5.);w,a=r_[1];w=(q['at'][0]+w[0],q['at'][1]+w[1]);tx,ty=FX0+140,FYT+110;e=(lerp(w[0]-60,tx,u),lerp(w[1]-20,ty,u));md_=lerpp(w,e,.5);bone(c,w,md_,15,lw=4.6);bone(c,md_,e,14,lw=4.6);bhand(c,e,atan2(e[1]-w[1],e[0]-w[0]),'offen' if t<CATCH2 else 'griff',2.2,4.6,1)
                if MISS<=t<TRIP: pass
            if TRIP<=t<GETIT:
                d=t-TRIP;f_=clamp(d/7.);a=-1.45*f_**2
                if f_<1: c.save();c.translate(1270,FG+24);c.rotate(math.degrees(a));skel(c,'tor',KQ(at=(30.,0.),no=('lr',),yaw=-.4,px=-.7,jaw=.9,hl=(-150.,-420.),hr=(150.,-420.),kl='offen',kr='offen',bl=-1,br=1),4.6,None,t);c.restore()
                else:
                    e=1-math.exp(-(d-7)/3.);R=random.Random(2)
                    for i in range(13): x=lerp(1000,760+i*74,e)+R.uniform(-20,20);y=FG+30+R.uniform(-26,40)-90*abs(sin((d-7)*.5+i))*math.exp(-(d-7)/4.);a_=R.uniform(-.5,.5)+(1-e)*4;bone(c,(x-cos(a_)*70,y-sin(a_)*70),(x+cos(a_)*70,y+sin(a_)*70),14,lw=4.4)
                    skull(c,lerp(900,1010,e),FG-30-120*abs(sin((d-7)*.45))*math.exp(-(d-7)/4.),-.5+.3*e,1.42,.0,.3,-.4,'#C79CFF',.45,0.,0.,0.,1,4.6,SKS['tor']['hat'],.7);bone(c,(1420,FG+10),(1640,FG+40),15,lw=4.6)
            if KP2<=t<KEYES:
                for t0,d_,n in((KA1,1,2),(KA2,-1,4)):
                    v=(t-t0+9)/18.
                    if 0<=v<=1: x=lerp(500,2100,v) if d_>0 else lerp(2100,500,v);ld=(2 if v>.5 else 0) if d_>0 else (4 if v>.5 else 2);dog(c,dict(at=(x,FG+36-150*sin(pi*v)),face=d_,s=1.7,run=1.1,jaw=.9 if (v<.5) else .3,happy=1,ear=.9,tail=.9*sin(t),load=ld),5.6,t,(lambda G,x_,y_:bundle(G.c,x_,y_,ld,t)) if ld else None)
            if JAW<=t:
                x,y,a,jw,u=jaw_(t);G=Pic(c,4.6,(0,0),SKI);c.save();c.translate(1300,FG+24);skel(c,'tor',KQ(at=(0.,0.),no=('al','ar','ll','lr','head'),pel=(0.,-24.),chest=(0.,-146.)),4.6,None,t);c.restore()
                if t<NET: v=EASE['fall']((t-JAW)/6.);bx,by,br=lerp(1000.,x+8,v),lerp(1200.,y+62,v),lerp(170.,52.,v);t<NET-0 and speed(c,900,1700,300,1000,t,8,'#FFB84D',.35,60.,120.);ball(c,bx,by,br,t*.8,1.25,.82,-.9,6.,.8);skull(c,x,y,a,1.62,1.5,0.,.8,'#C79CFF',-.3,0.,0.,0.,1,4.8,SKS['tor']['hat'])
                else: skull(c,x,y,a,1.62,.55,.4*sin(t),.2,'#C79CFF',.2,0.,0.,0.,1,4.8,SKS['tor']['hat'],.5);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(1.62,1.62);c.clipPath(blob([(-30,20,0),(30,20,0),(26,54),(0,62),(-26,54)]),True);ball(c,0,40,30,.4,1.,1.,0.,3.);c.restore()
            if b: ball(c,b[0],b[1],b[2],t*.5,1.,1.,0.,5.+b[2]*.02,.5)
            if LONG<=t<SHOT3 and t>=CATCH2: b_=bgoal(t);bhand(c,(b_[0]+44,b_[1]+36),-2.4,'griff',2.0,4.4,-1);t<CATCH2+6 and star(c,b_[0],b_[1],90*(1-(t-CATCH2)/6.)+10,t,'#FFFFFF')
            if BOUNCE<=t<BOUNCE+6: star(c,1560,FG-150,110*(1-(t-BOUNCE)/6.)+10,t,'#FFFFFF')
            fposts(c)
        o=over_(o,layer(f,m))
    else:
        W_(0.);x0=-500.;wd=6300.
        if k<.75: x0,wd=-600.,5400.
        lk=1 if TURNH<=t<BNC else 0;sb=1. if k<1.3 or k<.75 else 1.6;sb=.75 if k<.75 else sb
        o=put(bm('pitch%d'%lk,sb,x0,-700. if k<.75 else -100.,wd,2300. if k<.75 else 1500.,lambda c:pitch(c,x0-100,x0+wd+100,lk,goal=False)),sb,x0,-700. if k<.75 else -100.,k,cx,cy,sk)
        def f(c):
            sh=lambda x,y,w:spot(c,x,y+5,w,w*.16,'#0C0418',.5)
            if t<BNC:
                if t>=LAND-2: sh(KX0,PG+8,150)
                heap(c,t)
                if LAND<=t<LAND+9: puffs(c,KX0,PG-10,(t-LAND)/9.,10,150.,'#8A6FC0')
                if t>=STAD-4:
                    for n in('dame','lang','kurz'): sh(SKX[n],PG,60);skel(c,n,dame(t) if n=='dame' else dict(S0,at=(SKX[n],PG),yaw=-.6,px=-.8,jaw=0.,hl=(-50.*SKS[n]['h'],-160.*SKS[n]['h']),kl='griff',al=1.),3.8,None,t)
                    x,y=bask(t);ball(c,x-70,y,34,t*.1,1.,1.,0.,lw,.8)
            elif t<KPR:
                for n in('lang','kurz'): jw=.9*abs(sin(t*.9)) if TOK+2<=t<PNT+4 else 0.;sh(SKX[n],PG,60);skel(c,n,dict(S0,at=(SKX[n],PG),yaw=-.5,px=-.8,py=.2,jaw=jw,hl=(-50.*SKS[n]['h'],-160.*SKS[n]['h']),kl='griff',al=1.,head=(0,srest(n)['head'][1]-8*jw)),3.8,None,t)
                q=dame(t);sh(q['at'][0],PG,70);r_=skel(c,'dame',q,3.8,LT,t);w,a=r_[1];p=polar(w,a,18);ball(c,q['at'][0]+p[0]+4,PG+p[1]-30,34,.2,1.,1.,0.,lw,.6);bhand(c,(q['at'][0]+w[0],PG+w[1]),a,'kelle',1.,3.,-1)
                q=tk(t);sh(*pos(q),48);kid(c,'tona',q,lw,LT,t);g_=ogl(t)
                for w_,x_ in(('goyo',1230.),): sh(x_,PG-20,60);kid(c,w_,act('goyo',Ch((ASK,P_('goyo',at=(x_,PG-20),yaw=.6,m=ME(10,.1,-.3),brow=.8,chew=0.,**eyes(-.1,.9,-.1,.8)),1,'hold'),(DEAL+6,P_('goyo',at=(x_,PG-20),yaw=.6,m=ME(16,.4,-.6),brow=1.1,**eyes(-.2,.9,-.1,.7)),6,'soft')),t),lw,None,t)
                if g_: x,y,a,ex=g_;t>=TOK and sh(x,PG,32);oldball(c,x,y,a,.86,**ex)
                if TOK<=t<TOK+5: [line_(c,[(1552+sg*44,PG-6),(1552+sg*(66+6*(t-TOK)),PG-14)],5,CREAM) for sg in(-1,1)]
            elif t<GOY:
                q=tm1(t);sh(*pos(q),50);L,leg_=la(t);sh(L['at'][0],PG,60);skel(c,'lang',L,3.8,LT,t);x,y,r=bm1(t)
                for i,n in enumerate(('kurz','dame')): x_=XL+560+i*190;sh(x_,PG-30,56);skel(c,n,dict(S0,at=(x_,PG-30-26*abs(sin(t*.5+i))*(t>=STOLE)),yaw=-.6,px=-.8,jaw=.8*(t>=STOLE),hl=(-90.,-300.*SKS[n]['h']) if t>=STOLE else None,hr=(90.,-300.*SKS[n]['h']) if t>=STOLE else None,bl=-1 if t>=STOLE else 1,br=1 if t>=STOLE else -1,kl='offen',kr='offen'),3.8,None,t)
                kid(c,'tona',q,lw,None,t)
                if leg_:
                    X,Y=L['at'];a_,b_=add(leg_[0],(X,Y)),add(leg_[1],(X,Y));m_=lerpp(a_,b_,.52);bone(c,a_,m_,9.5,lw=3.8);bone(c,m_,b_,8.6,lw=3.8);d=atan2(b_[1]-a_[1],b_[0]-a_[0]);G=Pic(c,3.8,(0,0),SKI);G.group([(tube([lerpp(m_,b_,.45),b_],[13,14],False),'#2BC4B6')]);G.group([(move(blob([(-13,-14,0),(-15,-5),(-12,0,0),(26,0,0),(32,-7),(22,-14),(8,-17,0)]),*polar(b_,d,12),d+(pi/2 if t>=STOLE else -pi/2-.2),1.1),'#2E1A55')])
                ball(c,x,y,34,r,1.,1.,0.,lw,.6)
                if t<HOOK: speed(c,cx-1000,cx+1000,420,1100,t,7,'#FFFFFF',.14,120.,300.)
            elif t<FLY2 or SHOT3<=t<KICK3+2:
                q=gk(t) if t<FLY2 else tk3(t);w_='goyo' if t<FLY2 else 'tona';sh(*pos(q),62);kid(c,w_,q,lw,LT,t);kf=KICK2 if t<FLY2 else KICK3;x=GX2+62;v=max(0,t-kf);sh(x,PG,30) if v<1 else 0;ball(c,x+v*130,PG-34-v*46,34,t*.5*(v>0),1.+.5*min(1,v),1-.26*min(1,v),-.3,lw,.6)
                if kf<=t<kf+5: star(c,x-6,PG-36,74*(1-(t-kf)/5.)+10,t,'#FFFFFF')
            elif t<RUN:
                q=gs(t);sh(*pos(q),80);kid(c,'goyo',q,lw,LT,t);q=ts(t);sh(q['at'][0],PG,76);kid(c,'tona',q,lw,LT,t)
                if DIG+4<=t: v=sm(DIG+4,DIG+20,t);F(c,ell(HOLE-10,PG+36,64*v,16*v),'#0C0418');G=Gp(c,lw);t>=DIG+18 and G.group([(blob([(HOLE-80,PG+44,0),(HOLE-50,PG+14),(HOLE-10,PG+2),(HOLE+34,PG+16),(HOLE+62,PG+44,0)]),'#5A2A8C')])
                b_=shin(t)
                if b_: x,y,a=b_;bone(c,(x-54*cos(a),y-54*sin(a)),(x+54*cos(a),y+54*sin(a)),12.5,lw=4)
                q=dg(t);sh(q['at'][0],q['at'][1],74);dog(c,q,lw,t,(lambda G,x,y:bone(G.c,(x-36,y+2),(x+54,y+10),12.5,lw=4)) if SNAP_<=t<DIG+16 else None)
                if DIG<=t<DIG+18: R=random.Random(3);[F(c,ell(HOLE-60-d_*R.uniform(9,16),PG-10-d_*R.uniform(10,20)+1.3*d_*d_,7,6),'#8A6FC0') for i in range(26) for d_ in [t-DIG-R.randrange(0,14)] if 0<=d_<16]
                if t<NOSE: u=((t-SLUMP)%30)/30.;[line_(c,[(DGX+130+i*26+10*sin(t*.1+i)-9*s_,PG-60-i*34-20*u-9*s_),(DGX+130+i*26+10*sin(t*.1+i)+9*s_,PG-60-i*34-20*u-9*s_),(DGX+130+i*26+10*sin(t*.1+i)-9*s_,PG-60-i*34-20*u+9*s_),(DGX+130+i*26+10*sin(t*.1+i)+9*s_,PG-60-i*34-20*u+9*s_)],4.5*s_,CREAM) for i,s_ in enumerate((.8,1.1,1.4))]
                if LOVE<=t<SNAP_-4: [F(c,blob([(DGX+70+i*34,PG-130-(t-LOVE)*3-i*16+7,0),(DGX+59+i*34,PG-143-(t-LOVE)*3-i*16),(DGX+65+i*34,PG-150-(t-LOVE)*3-i*16),(DGX+70+i*34,PG-145-(t-LOVE)*3-i*16,0),(DGX+75+i*34,PG-150-(t-LOVE)*3-i*16),(DGX+81+i*34,PG-143-(t-LOVE)*3-i*16)]),'#E8483F') for i in range(3)]
            elif PILE<=t<SADC-4: [sh(x,PG,60) for x in(1330,1120)];sh(1650,PG+8,190);party(c,t,lw)
            elif t<DROOP:
                q=dam2(t);sh(q['at'][0],PG,70);r_=skel(c,'dame',q,3.8,LT,t);qt=tsad(t);sh(*pos(qt),48)
                if t<GIVEB: wl,wr=r_[-1][0],r_[1][0];p=((wl[0]+wr[0])/2,(wl[1]+wr[1])/2);ball(c,q['at'][0]+p[0],PG+p[1]-20,34,.2,1.,1.,0.,lw,.6);[bhand(c,(q['at'][0]+w_[0][0],PG+w_[0][1]),w_[1],'kelle',1.,3.,-sg) for sg,w_ in r_.items()]
                kid(c,'tona',qt,lw,LT,t,held=(lambda G,wl,al,wr,ar:ball(G.c,(wl[0]+wr[0])/2,min(wl[1],wr[1])-14,34,.3,1.,1.,0.,lw,.4)) if t>=GIVEB else None)
            elif OLDB<=t<TLOOK:
                d=t-OLDB;sh(1490,PG+4,34);x_=1650-EASE['out'](d/9.)*50;h=SKS['kurz'];oldball(c,1490+1.6*sin(t*2.4)*(d>8),PG-30-(14*(1-min(1,d/3.))),0.,.92,0. if d<9 else 1.,.9,-.2,.0 if d<9 else 0.,0,1.);d>4 and drop_(c,1526,PG-70+(d-4)*2.6,1.1)
                c.save();c.translate(lerp(1650,1582,EASE['out']((d-3)/7.)),PG+6);G=Pic(c,3.6,(0,0),SKI);bone(c,(14,-240),(6,-60),11,lw=3.6);G.group([(tube([(8,-96),(2,-20)],[15,17],False),'#E0418C')],[(tube([(8,-80),(6,-66)],[18,18],False,(0,0)),'#FFF0CE'),(tube([(4,-50),(3,-36)],[18,18],False,(0,0)),'#FFF0CE')]);c.scale(-1,1);G.group([(blob([(-24,-26,0),(-28,-9),(-22,0,0),(50,0,0),(62,-13),(42,-26),(16,-32,0)]),'#2E1A55')],[(blob([(-40,-6,0),(80,-6,0),(80,10,0),(-40,10,0)]),'#E0418C')]);c.restore()
            elif t<BO1+3:
                q=ggum(t);sh(*pos(q),62);qt=tgum(t);sh(*pos(qt),48);kid(c,'tona',qt,lw,LT,t,held=lambda G,wl,al,wr,ar:ball(G.c,wl[0]-2,wl[1]+20,34,.3,1.,1.,0.,lw,.4));kid(c,'goyo',q,lw,LT,t)
                if t>=LOOSE: u=(t-LOOSE)/float(BO1-LOOSE);y0=PG-240;y=lerp(y0+64,PG-100,min(1,u)**2) if u<1 else PG-100-60*sin(min(1,(t-BO1)/6.)*pi/2);sq=.16*(t>=BO1 and t<BO1+2);sh(1452,PG,60);pinkball(c,1452+4*u,y,104 if u<.1 else 100,t*.1,1+sq,1-sq,lw)
            elif TEAR<=t<UP:
                G=Pic(c,4,(0,0),SKI);x,y=2010.,PG-60.;[bone(c,(x+sg*70,y+110),(x+sg*50,y+20),9,lw=3.6) for sg in(-1,1)];G.group([(blob([(x-92,y+6),(x-80,y-16),(x,y-10),(x+80,y-16),(x+92,y+6),(x+82,y+30),(x,y+34),(x-82,y+30)]),'#E0418C')],[(blob([(x-100,y+14,0),(x,y+20),(x+100,y+14,0),(x+90,y+50,0),(x-90,y+50,0)]),'#A82F68')]);[G.group([(ell(x+sg*88,y+8,8,8),'#F7A325')],lw=3) for sg in(-1,1)]
                d=t-TEAR;yb=BY2(t+3);oldball(c,x,y-46+3*sin(t*.5),.05*sin(t*.4),1.,.1,.0,clamp((yb-560)/300.,-1,1),.35,0 if d<9 else 1,0.);[G.group([(ell(x-44+i*22+cos(kk)*8,y-10+4*abs(i-2)+sin(kk)*8,6.5,6.5),('#F7A325','#2BC4B6')[i%2]) for kk in [j*pi/3 for j in range(6)]]+[(ell(x-44+i*22,y-10+4*abs(i-2),5,5),'#FFF0CE')],lw=2.4) for i in range(5)];d>3 and drop_(c,x+34,y-52+(d-3)*2.2,1.)
        o=over_(o,layer(f,m));W_(1.)
    if t<12: r=1300*sm(0,12,t)**1.3+2;o=iris(o,(1716-cx)*k+960,(WU(1716)-110-cy)*k+540,r)
    if t>=END-22: r=max(lerp(1300,110,sm(END-22,END-12,t)) if t<END-8 else 110*(1-sm(END-8,END-3,t)),0.);o=iris(o,(DRX+30-cx)*k+960,(DY(DRX)-90-cy)*k+540,r)
    if t in(HIT+1,HIT+2): o=255-o if t==HIT+1 else o
    return o
def iris(o,x,y,r): Mk=np.zeros((H,W),np.uint8);cv2.circle(Mk,(int(x*8),int(y*8)),int(max(0,r)*8),255,-1,cv2.LINE_AA,3);return cv2.multiply(o,cv2.merge([Mk]*3),scale=1/255.)
if __name__=='__main__':
    if sys.argv[1]=='render': write(T_+f'cu_{sys.argv[2]}.mp4',frame,int(sys.argv[2]),min(END,int(sys.argv[3])));LT.say()
    elif sys.argv[1]=='end': print(END)
    elif sys.argv[1]=='seq': a,b_,n_=map(int,sys.argv[2:5]);sheet('/tmp/cup1.jpg',frame,range(a,b_,n_),480,5);LT.say()
    else: sheet('/tmp/cup1.jpg',frame,[int(x) for x in sys.argv[1:]],760,3);LT.say()
