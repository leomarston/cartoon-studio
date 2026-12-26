"""lang.py: "Long shadows". python3 lang.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/lang.mp4
His shadow is alive. When it eats another shadow he can do what that one can. But there are only shadows as long as there's light, and it's evening.
Somebody comes who eats lamps. So he takes the cat's shadow, but that's too small. So he takes the crane's, but then the sun is gone. So he's got nothing any more. But the only light that's left is in the other one's belly"""
from stadt import *
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.24),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def halt(t,*H):
    """the picture stands still for a moment when something hits. H: (when, how long)"""
    for a,d in H:
        if t>=a+d: t-=d
        elif t>=a: return a
    return t
def treffer(c,x,y,d,r=200.,cl='#FFF3C8',cl2='#FF8A3A',n=11,seed=1):
    """where something hits. d: pictures since"""
    if d<0 or d>9: return
    G=Pic(c);R=random.Random(seed);u=d/9.
    if d<4:
        for k,q in((1.,cl2),(.68,cl)): G.fill(poly([polar((x,y),i*pi/n+R.uniform(-.1,.1),r*k*(1. if i%2==0 else .46)*(.7+.12*d)*R.uniform(.8,1.15)) for i in range(2*n)]),q)
    [G.line([polar((x,y),a,r*(.7+1.1*u)),polar((x,y),a,r*(1.0+1.8*u))],13*(1-u)+1,cl,(.9,.2),sm=False) for a in [i*2*pi/9+.2*R.random() for i in range(9)]]
def brocken(c,x,y,d,n=10,seed=2,cl='#8A5650',v=26.):
    if d<0 or d>26: return
    G=Ab(c,3.,.0);R=random.Random(seed)
    for i in range(n): a=R.uniform(-2.9,-.25);w=R.uniform(.5,1.3)*v;s=R.uniform(9,24);X,Y=x+cos(a)*w*d,y+sin(a)*w*d+1.5*d*d;Y<YG+130 and G.group([(move(poly([(-s,-s*.5),(0,-s),(s,-s*.3),(s*.6,s*.7),(-s*.7,s*.6)]),X,Y,d*.3*(1 if i%2 else -1)),cl)],lw=2.6)
def staub(c,x,y,u,r=60.,cl='#E8B49A',cd='#B87A78',seed=1):
    if not 0<u<1: return
    G=Ab(c,3.4,0.);R=random.Random(seed);P=[(x+sg*r*(a+1.6*u)*1.0,y-r*b*(.5+u)) for sg in(-1,1) for a,b in((.3,.25),(.9,.5),(1.5,.2))];G.group([(ell(p[0],p[1],r*(1-u)*R.uniform(.5,.85),r*(1-u)*R.uniform(.45,.75)),cl) for p in P],[(R4(x-6*r,y-r*.12,12*r,r),cd)],lw=3.)
def eile(c,t,cl='#FFD8A8',n=12,a=.7,y0=120,y1=1000,v=130):
    G=Pic(c)
    for i in range(n): R=random.Random(i);y=R.uniform(y0,y1);x=(R.uniform(0,2700)-t*v*R.uniform(.8,1.3))%2900-500;G.line([(x,y),(x+R.uniform(200,460),y)],R.uniform(4,10),cl,(.1,.8),a,sm=False)
def strahlen(c,x,y,cl,n=18,t=0,r=1700,a=1.): G=Pic(c);[G.fill(poly([(x,y),polar((x,y),i*2*pi/n+t*.02,r),polar((x,y),(i+.5)*2*pi/n+t*.02,r)]),cl,a) for i in range(n)]
def sprint(t,per=9.,**k):
    """he runs like somebody who means it. one step is longer than the other"""
    p=2*pi*t/per;p=p+.24*sin(p);f=lambda a:(8+112*cos(a),-max(0.,86*sin(a)),-1.*max(0,sin(a))+.4*max(0,cos(a)));y=22*abs(sin(p))*(1. if sin(p)>0 else .7);s=sin(p);return {**dict(pel=(-4.,-196.-y),chest=(48.,-292.-y),head=(92.,-356.-y*1.1),tilt=.10,fl=f(p),fr=f(p+pi),hl=(20.+108*s,-286.-34*abs(s)-y),hr=(40.-108*s,-286.-34*abs(s)-y),bl=1,br=1,yaw=.8,px=.6,ang=.5,mouth='zaehne'),**k}
KATZ=lambda t,f=1.:dict(davor=form_katze,hinter=lambda G,q,o:schwanz_katze(G,q,o,t),fo=f,glut=1. if f>.5 else 0.)
def hockt(c,x,y,s,q,t=0,n=0.,fx=1,**k): c.save();c.translate(x,y);c.scale(s*fx,s);kroete(c,q,t,n,**k);c.restore()
# ================================================================== 1  he's got nothing to do (0-88)
def a1(t):
    LA=dict(pel=(0.,-120.),chest=(-10.,-228.),head=(-22.,-306.),fl=(-96.,0.,0.),fr=(-60.,0.,0.),dl=-1,dr=-1,yaw=-.8,px=-.7,near='l');wo=t<36;auf=max(0,sin((t-42)*.8)) if 42<=t<50 else 1.*(1-U('snap',52,55,t)) if t>=50 else 0.
    A=Kerl([(0,lambda t:dict(LA,hl=(-150.,-262.+6*sin(t*.5)),hr=(-120.,-240.),kl='zeig',kr='faust',al=-1.6,bl=-1,br=1,mouth='zu',lid=(.35,.35))),(36,dict(LA,hl=(-160.,-262.),hr=(-120.,-240.),kl='flach',kr='faust',al=pi+.1,bl=-1,br=1,mouth='schief',lid=(.2,.2),brow=4.),4,'snap'),(58,lambda t:dict(LA,hl=(-120.,-214.),hr=(-60.,-170.),bl=-1,br=1,mouth='offen',J=.7+.3*abs(sin(t*.7)),lid=(1.,1.),head=(-14.,-316.+5*sin(t*1.4)),chest=(-4.,-232.+4*sin(t*1.4)),tilt=.10),4,'pop')],x=1500.,y=YG+24,sc=1.12)
    sc_=0. if t<53 else 74*EASE['snap'](lin(53,57,t));weg=U('soft',64,76,t)
    def go(c):
        KZ(c,1.0+.06*sm(0,88,t),960+40*sm(0,40,t),540);wand(c,0.,1.,t);G=Pic(c)
        # what he is on the wall: that one has had enough of rabbits
        x,y=1010+sc_+30*weg,YG+6;hd=(-22,-316);c.save();c.translate(x,y);c.scale(1.62,1.62);silh(c,lambda c:kerl(c,{**Q0,'pel':(0.,-150.),'chest':(-6.+14*sc_/74.,-262.),'head':(-20.+30*sc_/74.+16*weg,-344.),'yaw':-.8+1.6*weg,'fl':(-40.,0.,0.),'fr':(30.,0.,0.),'hl':(40.,-230.) if weg>.5 else (-60.,-150.),'hr':(-40.,-236.) if weg>.5 else (60.,-150.),'schal':(-20.,40.)},4.2,t),'#4A1E4E',1.)
        if t<34: augen(c,-30,-346,1.0,.05,.55 if t%30>3 else 1.,px=0)
        elif t<53: augen(c,-32,-346,1.05,.1,.25)
        elif t<64: augen(c,6,-346,1.45,-.3,-.3)
        else: augen(c,20,-344,1.05,.75,.3)
        c.restore()
        hx,hy=560+50*(1 if not wo else 0)+(110*sin(pi*lin(50,55,t)) if t>=50 else 0),560+(-34*abs(sin(t*.55)) if 8<=t<34 else 0);c.save();c.translate(hx,hy);c.scale(2.0,2.0);[G.fill(p,'#4A1E4E',1.) for p in(hand_schatten('hase',0,sin(t*.5)*.6) if wo else hand_schatten('wolf',auf))];c.restore()
        G=Ab(c,4.2);G.group([(R4(1390,YG-108,250,130),'#8A5A3E')],[(R4(1390,YG-108,90,130),'#5A3436'),(R4(1390,YG-60,250,8),'#5A3436')]);A.draw(c,t)
    return board(go)
# ================================================================== 2  what was that (0-34)
def a2(t):
    BA=dict(hl=(-30.,-262.),hr=(40.,-250.),kl='flach',kr='flach',al=.3,ar=pi-.3);HO=dict(hl=(-96.,-250.),hr=(104.,-250.),kl='offen',kr='offen',al=2.4,ar=.7);sh=ruckeln(t,12,24,s=14.);A=Kerl([(0,lambda t:dict(BA,yaw=.2,px=-.3,lid=(1.,1.),mouth='offen',J=.8+.3*abs(sin(t*.7)),head=(12.,-404.+5*sin(t*1.4)),chest=(4.,-324.+4*sin(t*1.4)),tilt=-.08)),(12,dict(HO,yaw=.1,px=0.,lid=(-.4,-.4),pr=.8,mouth='o',brow=10.,ang=-.2),2,'snap'),(22,dict(HO,hl=(-70.,-190.),hr=(84.,-200.),kl='faust',kr='faust',al=None,ar=None,yaw=.85,px=.9,lid=(-.1,-.1),mouth='zu',brow=2.,ang=.4,head=(22.,-400.)),3,'snap')],x=900.,y=1480,sc=2.5)
    def go(c):
        KZ(c,1.02,960+sh[0],540+sh[1]);wand(c,0.,1.,t);A.draw(c,t);R=random.Random(3);G=Pic(c)
        for i in range(26): a=12+(i%2)*12;v=t-a-R.uniform(0,3);x=R.uniform(0,1900);v>0 and G.fill(ell(x,-40+v*v*2.2,*(2*[R.uniform(4,10)])),'#FFD8A8',.9)
    return board(go)
# ================================================================== 3  it's getting dark, the lamps go on. for now (0-34)
LP=[(420,0),(940,1),(1460,2),(1980,3)]
def b1(t):
    z=EASE['out'](lin(23,26,t));zi=EASE['in'](lin(28,34,t))
    def go(c):
        sh=ruckeln(t,26,s=20.);KZ(c,1.10+.05*sm(0,20,t),1010+sh[0]-260*zi,600+sh[1]);L=[(x,1. if t>=3+i*5 else .0) for x,i in LP if not(i==1 and t>=26)];strasse(c,0.,0.,t,lampen=L)
        if t>=23:
            tip=(lerp(-500,940,z)-1700*zi,lerp(300,YG-400,z)-160*zi);G=Ab(c,6.,0.);
            if t>=26: laterne(c,tip[0]-10,tip[1]+392,-.5*lin(26,32,t),1.,1.,0.)
            m=((tip[0]-900)/2,tip[1]-90*sin(t));G.group([(tube([(-900,520),m,tip],[70,48,40]),'#F25A78'),(ell(tip[0],tip[1],62,54),'#F25A78')],[(tube([(-900,560),(m[0],m[1]+24),(tip[0],tip[1]+24)],[30,22,18]),'#B02A56')]);treffer(c,940,YG-400,t-26,180.);brocken(c,940,YG-20,t-26,8,3,'#9A5E78')
    return board(go)
# ================================================================== 4  whose tongue it is (0-58)
def b2(t):
    z=EASE['in'](lin(0,7,t));zu=U('snap',7,10,t);sl=t-20;gulp=sin(pi*lin(18,27,t));g=.35+.65*U('soft',24,34,t);kau=abs(sin(t*.8)) if 11<=t<18 else 0.
    def go(c):
        sh=ruckeln(t,8,s=16.);KZ(c,1.0+.10*sm(26,58,t),lerp(1260,900,EASE['out'](lin(0,8,t)))+sh[0],600+sh[1]-20*sm(26,58,t));strasse(c,-1500.,0.,t,lampen=[(-1500+1700,1.)]);tip=(lerp(1150,430,z),lerp(-560,-240,z)) if t<8 else None
        q=dict(maul=(1.-.96*zu) if t<11 else .10*kau,sack=.25+.35*gulp+.35*U('pop',26,34,t),glut=g,zunge=tip,lid=(.1,.1) if t<12 else (.55,.55) if t<34 else (.15,.15),px=.7 if t<34 else .95 if t>=40 else .3,py=0. if t<34 else -.4,ang=.5 if t<12 else .0 if t<34 else .6,sq=1.-.07*gulp+.04*sin(t*.8)*(11<=t<18)+.02*sin(t*.2),lampen=1 if t>=9 else 0)
        hockt(c,560,YG+70,1.02,q,t)
        if t<8: laterne(c,560+tip[0]*1.02-20,YG+70+tip[1]*1.02+390-160*z,-.6-1.2*z,1.,1.)
    return board(go)
# ================================================================== 5  it's heavy, too (0-44)
def b3(t0):
    t=halt(t0,(22,3));u=lin(8,22,t);du=lin(0,8,t)
    def go(c):
        sh=ruckeln(t,22,s=44.);KZ(c,1.04,960+sh[0],560+sh[1],.012*sh[0]/10);strasse(c,2500.,0.,t,lampen=[(2500+x,1. if not(t>=25 and x==1500) else -1) for x in(300,900,1500)])
        if t<8: hockt(c,250,YG-10,.46,dict(sq=1-.22*sin(du*pi/2),glut=.6,sack=.3,ang=.6,lid=(.2,.2)),t)
        elif t<22: x,y,s=lerp(250,1150,u),lerp(YG-10,YG+110,u)-620*sin(pi*u),lerp(.46,1.30,u);Pic(c).fill(ell(lerp(250,1150,u),lerp(YG,YG+100,u),lerp(150,520,u),lerp(12,44,u)),'#2A1448',.6);hockt(c,x,y,s,dict(hf=(-380.+130*u,150-150*u*u),vf=(330.-60*u,20.),rot=lerp(-.42,.12,u),maul=.35,sack=.5,glut=.8,ang=.7,lid=(.1,.1),sq=1.08),t)
        else:
            d=t-22;hockt(c,1150,YG+110,1.30,dict(sq=1-.30*math.exp(-d*.32)*cos(d*.7),glut=.8,sack=.35+.3*math.exp(-d*.2),lid=(.15,.15),px=.6 if t<30 else -.4,maul=.0 if t<28 else .8*sin(pi*lin(28,34,t)),zunge=(1500/1.3-1150/1.3+0,-560) if 29<=t<31 else None),t);staub(c,1150,YG+120,lin(22,40,t),170.);brocken(c,1150,YG+90,d,14,4,'#7A4E72',30.);[Pic(c).line([(1150,YG+110),(1150+q*1.4,YG+110+w),(1150+q*2.1,YG+100+w*1.6)],9.,'#1A1034',(1,.1),sm=False) for q,w in((-330,20),(-200,60),(260,50),(400,8))]
    return board(go)
# ================================================================== 6  and he (0-52)
def b4(t):
    if t<24:
        A=Kerl([(0,lambda t:sprint(t,9.)),(9,dict(pel=(-26.,-190.),chest=(-44.,-292.),head=(-30.,-368.),fl=(56.,0.,-.3),fr=(92.,0.,-.4),hl=(-120.,-330.),hr=(90.,-330.),yaw=.8,px=.6,mouth='zaehne',ang=.2,brow=6.),2,'snap'),(14,dict(yaw=.75,px=.6,py=-.6,nod=-.4,mouth='o',lid=(-.4,-.4),pr=.7,brow=12.,ang=-.2,hl=(-90.,-230.),hr=(90.,-240.),kl='offen',kr='offen'),4,'soft')],x=lambda t:lerp(200,760,EASE['out'](lin(0,11,t))),y=YG+60,sc=1.25)
        return board(lambda c:(KZ(c,1.16,900,640),strasse(c,3600.,0.,t,lampen=[(3600+1500,1.)]),boden(c,A.x(t),YG+60,lambda c:(c.scale(1.25,1.25),kerl(c,{a:b for a,b in A.pre(t).items() if a[0]!='_'})),2.0,.32),A.draw(c,t),staub(c,860,YG+66,lin(9,18,t),50.)))
    T=t-24                                                       # he asks it. it's in
    def go(c):
        KZ(c,1.0,960,540);G=Pic(c);G.fill(R4(0,0,1920,1080),'#9A5E78');[G.fill(poly([(a,-10),(a+12,-10),(a-300,1100),(a-314,1100)]),'#7E4868') for a in range(200,2500,420)];q={**Q0,'pel':(0.,-214.),'hl':(-80.,-220.),'hr':(80.,-220.),'yaw':0.};ni=10*sin(lin(8,20,T)*2*pi)
        bl=(.2 if T<5 else -.25);c.save();c.translate(1500,130);m=skia.Matrix();m.setAll(-2.3,.95,0,0,-1.75,0,0,0,1);c.concat(m);silh(c,lambda c:kerl(c,{**q,'head':(8.,-404.+ni)}),'#2A1448',.96);c.restore()
        ex,ey=1500+.95*(-404)-8*2.3,130+1.75*404-ni*1.7;c.save();c.translate(ex,ey+6);c.rotate(-12);augen(c,0,0,2.9,.5,bl if T%26 not in(23,24) else 1.,froh=0);c.restore()
        G=Ab(c,7.);[G.group([(q_,cl) for q_,cl in((boot(x,y,.0,-1,2.5)[0],BO),)],[(boot(x,y,.0,-1,2.5)[1],'#F1E4C6'),(R4(x+10,y-190,120,200),BOD)]) or G.group([(tube([(x+10,-60),(x+10,y-130)],[52,46]),HB)],[(R4(x+16,-80,60,400),HBD)]) for x,y in((1610,190),(1470,240))]
    return board(go)
# ================================================================== 7  who's that (0-46)
def b5(t):
    if t<24:
        def go(c): KZ(c,1.5,980,760);strasse(c,3600.,0.,t,lampen=[]);boden(c,1000,YG+40,lambda c:(c.scale(1.7,1.7),katze(c,dict(pfote=.5+.5*sin(t*.5)),t)),2.6,.36);c.save();c.translate(1000,YG+40);c.scale(1.7,1.7);katze(c,dict(pfote=.5+.5*sin(t*.5),lid=.95,tilt=-.12+.08*sin(t*.5)),t);c.restore()
        return board(go)
    A=Kerl([(0,dict(yaw=-.5,px=-.8,py=.5,lid=(.0,.0),mouth='zu',ang=.1,brow=4.)),(8,dict(yaw=-.4,px=-.8,py=.4,lid=(.35,.35),mouth='grins',ang=.45,brow=0.,tilt=-.06),4,'pop')],x=1000.,y=1500,sc=2.5)
    return board(lambda c:(KZ(c,1.04,960,540),strasse(c,3300.,0.,t),Pic(c).fill(R4(-100,-100,2100,1300),'#D2557E',.25),A.draw(c,t-24)))
# ================================================================== 8  eaten (0-44)
def b6(t):
    """on the ground. his comes, opens its mouth, and the cat has none any more"""
    u=EASE['soft'](lin(0,12,t));m=U('snap',10,15,t)*(1-U('snap',19,22,t));sch=EASE['in'](lin(15,21,t));dick=sin(pi*lin(20,32,t))
    def go(c):
        KZ(c,1.0,960,560);G=Pic(c);G.fill(R4(-50,-50,2100,1300),'#9A5E78');[G.fill(poly([(a,-60),(a+12,-60),(a-300,1200),(a-314,1200)]),'#7E4868') for a in range(100,2700,420)]
        # the cat's, long
        c.save();c.translate(1640-0*sch,250);m2=skia.Matrix();k=1-sch;m2.setAll(1.5*k,1.55*k,0,0,-1.6*k if 0 else 1.5*k,0,0,0,1);c.translate(-640*sch,210*sch);k>.03 and (c.concat(m2),c.scale(1,-1),silh(c,lambda c:katze(c,dict(pfote=.3)),'#2A1448',.96));c.restore()
        # his head, as big as a car
        x,y=lerp(-420,560,u)+24*dick,620;r_=1+.16*dick;G=Pic(c);c.save();c.translate(x,y);c.rotate(-14);c.scale(r_*1.0,r_*(1-.10*dick));H_=[(-900,180),(-420,150),(-230,190),(-150,120),(-250,40),(-160,-30),(-260,-120),(-110,-150),(-60,-290),(30,-190),(150,-280),(160,-160),(300,-150),(250,-60)]
        G.fill(poly(H_+[(330,-40-120*m),(150,30),(300,60+150*m),(180,170+110*m),(-60,230),(-420,330),(-900,340)]),'#2A1448');m>.1 and [G.fill(p,TW) for p,_ in zaehne(320,-34-118*m,160,26,4,34*m,TW,sg=-1)+zaehne(292,58+146*m,150,36,4,34*m,TW,sg=1)];augen(c,120,-90,3.4,.45 if t<22 else 0.,.05 if t<22 else 0.,froh=1 if t>=24 else 0);c.restore()
        if 20<=t<28: Pic(c);[Pic(c).line([polar((x+330,y-60),a,60+(t-20)*20),polar((x+330,y-60),a,120+(t-20)*26)],10.*(1-(t-20)/8.)+1,'#F4F0FF',(.9,.2),sm=False) for a in(-1.1,-.5,.1,.6)]
        c.save();c.translate(1640,330);c.scale(1.7,1.7);katze(c,dict(pfote=0. if t>=16 else .4,lid=.9 if t<16 else -.1,px=-.8,py=.9,tilt=0. if t<24 else -.25),t);c.restore()
    return board(go,'#9A5E78')
# ================================================================== 9  and now he can do that too (0-40)
def verw(t,fertig,ende,farbe=('#33206E','#4A2E9A'),n0=0.):
    """it climbs up on him. fertig(c,t): the figure when it's done"""
    def go(c):
        u=lin(0,22,t);G=Pic(c);G.fill(R4(0,0,1920,1080),farbe[0]);strahlen(c,960,620,farbe[1],16,t*3);z=lerp(1.35,1.0,EASE['out'](lin(22,28,t)));sh=ruckeln(t,24,s=20.);KZ(c,z,960+sh[0],560+sh[1])
        if t<24:
            q={**Q0,'pel':(0.,-206.),'chest':(0.,-314.),'head':(0.,-394.+0),'yaw':.0,'px':0.,'nod':-.3*u,'hl':(-96.-20*u,-250.-60*u),'hr':(96.+20*u,-250.-60*u),'kl':'offen','kr':'offen','al':-2.2,'ar':-.9,'fl':(-56.,0.,0.),'fr':(58.,0.,0.),'glut':1. if t>=14 else 0.,'schal':(-20.+30*sin(t),-90.*u),'haar':1.2*u,'mouth':'zaehne','lid':(-.2,-.2),'brow':4.,'ang':.4}
            c.save();c.translate(960,1040);c.scale(1.9,1.9);kerl(c,q,4.2,t,.2,'#B8A0FF');h=lerp(20,-470,EASE['soft'](u));M=skia.Path();c.save();c.clipPath(poly([(-400,60)]+[(-400+i*50,h+26*sin(i*1.9+t*.9)+(30 if i%2 else -26)) for i in range(17)]+[(400,60)]),True);silh(c,lambda c:kerl(c,q,4.2,t),TU,1.);c.restore()
            for i in range(9): a=i*.7+t*.35;r_=110+40*sin(i*2.);y=-((t*18+i*61)%480);yy=y;Pic(c).fill(poly([(r_*cos(a)-12,yy),(r_*cos(a)+4,yy-46),(r_*cos(a)+14,yy)]),TR if i%2 else TU)
            c.restore()
        else: fertig(c,t-24)
        24<=t<30 and treffer(c,960,560,t-24,520.,'#F4F0FF',TR)
    return board(go,farbe[0])
def b7(t):
    def f(c,d): c.save();c.translate(960,1040);c.scale(2.,2.);kerl(c,{**Q0,**KATZ(t,EASE['pop'](lin(0,6,d))),'pel':(-10.,-150.),'chest':(20.,-240.),'head':(44.,-306.),'fl':(-110.,0.,0.),'fr':(90.,0.,0.),'hl':(-110.,-300.),'hr':(160.,-176.),'kl':'offen','kr':'offen','al':-2.1,'ar':-.2,'br':1,'yaw':.4,'ang':.6,'mouth':'grins','schal':(-150.,-30.+10*sin(t))},4.2,t,.15,'#B8A0FF');c.restore()
    return verw(t,f,40)
# ================================================================== 10  small and big (0-40)
KA=dict(pel=(-6.,-140.),chest=(30.,-222.),head=(66.,-282.),fl=(-100.,0.,0.),fr=(74.,0.,0.),hl=(-70.,-160.),hr=(120.,-120.),kl='offen',kr='offen',al=1.2,ar=.9,bl=1,br=1,yaw=.8,px=.6,py=-.4,ang=.6,mouth='grins')      # like a cat before it jumps
def c1(t):
    A=Kerl([(0,lambda t:dict(KA,pel=(0.,-230.),chest=(20.,-330.),head=(50.,-400.),fl=(-70.,-90.,.7),fr=(90.,-130.,-.5),hl=(-120.,-440.),hr=(150.,-400.),al=-2.,ar=-.7,bl=-1,br=-1)),(6,dict(KA,sq=.80),2,'snap'),(10,dict(KA),5,'pop'),(20,lambda t:dict(KA,hr=(150.,-250.),ar=-1.5,br=1,kr=((.1,.1,.1),.10,(-.9,.1)) if (t//4)%2 else ((.7,.7,.7),.08,(-.9,.4))),4,'snap')],x=430.,y=lambda t:YG+70-560*(1-EASE['in'](lin(0,6,t))),sc=.78)
    m=U('soft',30,38,t)
    def go(c):
        sh=ruckeln(t,6,s=10.);KZ(c,1.05+.05*sm(8,40,t),940+sh[0],600+sh[1]);strasse(c,3000.,.15,t,lampen=[(3000+150,1.)],su=.25);hockt(c,1360,YG+90,1.05,dict(glut=.9,sack=.4,ang=.5,lid=(.35-.3*m,.35-.3*m),px=.8,py=.5 if t<30 else .2,sq=1-.05*m+.015*sin(t*.2),maul=.5*m),t,.15,-1,rand=GOLD);boden(c,430,YG+70,lambda c:(c.scale(.78,.78),kerl(c,{**{a:b for a,b in A.pre(t).items() if a[0]!='_'},**KATZ(t)})),1.9,.30) if t>=6 else None;A.draw(c,t,.15,**KATZ(t));staub(c,430,YG+76,lin(6,16,t),40.)
    return board(go)
# ================================================================== 11  one (0-26)
def salto(t,a,b,**k): u=lin(a,b,t);z=sin(pi*u);return {**dict(pel=(0.,-190.),chest=(26.+20*z,-268.),head=(30.+60*z,-330.+50*z),fl=(-40.+60*z,-90.-70*z,.7),fr=(60.+30*z,-110.-60*z,-.4),hl=(-60.+100*z,-300.+110*z),hr=(100.-10*z,-300.+110*z),kl='offen',kr='offen',yaw=.7,ang=.6,mouth='zaehne',rot=2*pi*u),**k}
def c2(t0):
    t=halt(t0,(7,2));A=Kerl([(0,dict(KA)),(2,dict(KA,pel=(-10.,-110.),chest=(20.,-180.),head=(56.,-236.),sq=.86),2,'snap'),(5,lambda t:salto(t,5,20),1),(20,dict(KA),2,'snap')],x=lambda t:760.+(0 if t<5 else 560*lin(5,20,t)),y=lambda t:YG+70-(0 if t<5 else 520*sin(pi*lin(5,20,t))),sc=1.15)
    def go(c):
        sh=ruckeln(t,7,s=34.);KZ(c,1.12,940+sh[0]+120*sm(4,20,t),620+sh[1]);strasse(c,3300.,.18,t,su=.3)
        z=EASE['in'](lin(3,7,t)) if t<8 else 1-U('soft',11,17,t);o=(2300,420);p=(lerp(o[0],730,z),lerp(o[1],YG+30,z))
        if z>.02: G=Ab(c,6.,.15);m=((o[0]+p[0])/2,(o[1]+p[1])/2+40*sin(t*1.3));G.group([(tube([o,m,p],[96,74,62]),'#F25A78'),(ell(p[0],p[1],92,74),'#F25A78')],[(tube([add(o,(0,50)),add(m,(0,38)),add(p,(0,34))],[44,34,28]),'#B02A56')])
        treffer(c,720,YG+40,t-7,250.);brocken(c,720,YG+40,t-7,12,5,'#7A4E72',28.);A.draw(c,t,.15,**KATZ(t))
    return board(go)
# ================================================================== 12  two, three, four (0-58)
def c3(t):
    X=3500+30.*t;Sp=((0,14,0.,-250.),(14,28,-250.,-430.),(28,40,-430.,-260.),(40,58,-260.,-520.));hi=(12,26,38,50)
    def ort_(t):
        for a,b,y0,y1 in Sp:
            if a<=t<b: u=(t-a)/(b-a);return YG+20+lerp(y0,y1,u)-190*sin(pi*u),u,a
        return YG+20-520,1.,40
    def pose(t):
        y,u,a=ort_(t)
        if u<.16: return dict(KA,pel=(0.,-120.),chest=(24.,-190.),head=(60.,-248.),sq=.86,yaw=.8)
        if a==14: return salto(t,16,26)
        return dict(KA,pel=(0.,-190.),chest=(60.,-256.),head=(116.,-300.),fl=(-120.+60*u,-90.-30*sin(pi*u),1.0),fr=(120.-20*u,-130.+60*u,-.6),hl=(10.,-330.-30*u),hr=(190.,-250.-60*sin(pi*u)),al=-1.,ar=-.2,bl=-1,br=1,sq=1.08,yaw=.8,mouth='zaehne')
    A=Kerl([(0,pose)],x=lambda t:930.+60*sin(t*.11),y=lambda t:ort_(t)[0],sc=.95)
    def go(c):
        sh=ruckeln(t,*hi,s=22.);KZ(c,1.12+.10*sin(t*.09),980+sh[0],620+sh[1]-60*sm(10,30,t));strasse(c,X,.2,t,su=.38,lampen=[(X-(X%700)+k*700+300,1.) for k in range(-1,4)]);eile(c,t,n=9,a=.5)
        for i,h in enumerate(hi):                                # always a little too late
            z=EASE['in'](lin(h-4,h,t)) if t<=h else 1-U('soft',h+3,h+9,t);yy=ort_(max(0,h-8))[0]-40;xx=720-(t-h)*30*(t>h)
            if z>.02 and h-4<=t<h+9: G=Ab(c,6.,.2);o=(-300,YG-500+120*(i%2));p=(lerp(o[0],xx,z),lerp(o[1],yy,z));m=((o[0]+p[0])/2,(o[1]+p[1])/2-50);G.group([(tube([o,m,p],[86,66,54]),'#F25A78'),(ell(p[0],p[1],80,66),'#F25A78')],[(tube([add(o,(0,46)),add(m,(0,34)),add(p,(0,30))],[38,30,24]),'#B02A56')])
            treffer(c,xx,yy,t-h,180.,seed=i+2);brocken(c,xx,yy,t-h,8,i+6,'#A85450',22.)
        A.draw(c,t,.2,**KATZ(t))
    return board(go)
# ================================================================== 13  along it (0-36)
def c4(t):
    A=Kerl([(0,dict(KA,pel=(0.,-170.),chest=(20.,-250.),head=(50.,-314.),fl=(-50.,-70.,.4),fr=(60.,-60.,-.2))),(4,dict(KA,sq=.84),2,'snap'),(7,lambda t:sprint(t,6.4,kl='offen',kr='offen',mouth='grins',ang=.6),3)],x=lambda t:620.+(0 if t<7 else 5*(t-7)),y=lambda t:640-260*(1-EASE['in'](lin(0,4,t)))+10*sin(t*1.3)*(t>=4)+26*math.exp(-max(0,t-4)*.3)*(t>=4),sc=1.05)
    def go(c):
        KZ(c,1.10+.10*sm(8,36,t),960+60*sm(8,36,t),560);strasse(c,5200+t*24.,.22,t,su=.45);eile(c,t,n=10,a=.5);w=lambda x:640+26*math.exp(-max(0,t-4)*.2)*(t>=4)*math.exp(-((x-640)/260.)**2)+10*sin(x*.008-t*.9)
        G=Ab(c,6.,.2);P=[(x,w(x)) for x in range(-300,2000,90)];xk=lerp(2350,1560,sm(6,36,t));hockt(c,xk+360,YG+150,1.25,dict(maul=1.,glut=.9,sack=.4,lid=(-.05,-.05),px=.9,py=.0,ang=.1,pr=lerp(1.,.55,sm(10,30,t))),t,.2,-1);G.group([(tube([p for p in P if p[0]<xk+140],[58]*len([p for p in P if p[0]<xk+140])),'#F25A78')],[(tube([add(p,(0,30)) for p in P if p[0]<xk+130],[26]*len([p for p in P if p[0]<xk+130])),'#B02A56'),(tube([add(p,(0,-34)) for p in P if p[0]<xk+130],[7]*len([p for p in P if p[0]<xk+130])),'#FFA0B4')]);A.draw(c,t,.2,**KATZ(t));t>=7 and [Pic(c).fill(ell(A.x(t)-60-i*46-((t*9)%46),612-14*((t+i)%5),11-2*i,11-2*i),'#FFC0CC') for i in range(4)]
    return board(go)
# ================================================================== 14  right on the nose (0-58)
def schramme(c,x,y,u,s=1.,a=0.,cl='#FFFFFF'):
    if 0<u<1: G=Pic(c);[G.fill(move(blob([(-150*s,-90*s+k*46*s,0),(0,-20*s+k*46*s),(170*s,80*s+k*46*s,0),(0,-2*s+k*46*s)]),x,y,a,1.),cl,1-u*u) for k in(-1,0,1)]
def c5(t):
    hi=(6,12,18)
    def pose(t):
        k=min(2,max(0,int((t-3)//6)));u=((t-3)%6)/6. if 3<=t<21 else 1.;v=EASE['in'](min(1.,u*1.8));L_=k%2==1
        a,b=(lerp(-40,190,v),lerp(-420,-150,v)),(-70.,-190.);return dict(KA,pel=(0.,-150.),chest=(40.+20*v,-226.),head=(76.+16*v,-282.),hr=a if not L_ else (30.,-170.),hl=b if not L_ else a,ar=None,al=None,br=-1,bl=-1,near='r' if not L_ else 'l',mouth='schrei',yaw=.8)
    A=Kerl([(0,pose),(24,dict(KA,mouth='grins',hl=(-60.,-130.),hr=(110.,-110.),yaw=.8,lid=(.1,.1)),4,'soft'),(34,dict(KA,mouth='zu',hl=(-60.,-130.),hr=(110.,-110.),yaw=.8,lid=(-.3,-.3),brow=8.,ang=.0),4,'snap'),(42,dict(KA,mouth='o',hl=(-60.,-130.),hr=(110.,-110.),yaw=.8,lid=(-.6,-.6),pr=.6,brow=14.,ang=-.4,head=(56.,-296.)),3,'snap')],x=570.,y=760.,sc=1.0)
    ein=U('soft',40,54,t)
    def go(c):
        sh=ruckeln(t,*hi,s=14.);z=1.+.08*sm(24,40,t);KZ(c,z,840+sh[0],580+sh[1]);strasse(c,5900.,.22,t,su=.5)
        q=dict(glut=.9,sack=.35+.65*ein,maul=0.,ang=.2 if t<22 else -.1 if t<30 else .7,lid=(-.05,-.05) if t<22 else (.45,.45) if t<40 else (.15,.15),px=.95 if t<22 else 1.0,py=.45 if t<22 else .3,pr=.55 if t<22 else 1.,sq=1+.04*ein)
        hockt(c,1360,1500,2.1,q,t,.2,-1);G=Pic(c)
        if t>=20: [G.line([(440+k*22,770+k*4),(428+k*22,810+k*4)],6.,'#C9E8B0',(.3,.3)) for k in range(3)]                    # that's all
        A.draw(c,t,.2,**KATZ(t));[schramme(c,440,640,(t-h+2)/6.,1.2,(.2,-1.2,.5)[i]) for i,h in enumerate(hi)]
        if t>=44: [G.line([(200+i*40+((t*31+i*97)%240),300+i*70),(320+i*40+((t*31+i*97)%240),330+i*66)],7.,'#FFF0D8',(.2,.9),.7,sm=False) for i in range(7)]
    return board(go)
# ================================================================== 15  out (0-60)
def wirbel(t,**k): return {**dict(pel=(0.,-190.),chest=(16.,-296.),head=(20.,-376.),fl=(-90.+30*sin(t),-60.,.5),fr=(100.+20*cos(t),-90.,-.7),hl=(-150.,-340.+30*sin(t*1.3)),hr=(150.,-350.+30*cos(t*1.2)),kl='offen',kr='offen',yaw=.3,lid=(-.6,-.6),pr=.6,mouth='schrei',brow=14.,ang=-.4),**k}
def c6(t0):
    t=halt(t0,(38,4))
    if t<12:
        def go(c):
            KZ(c,1.05,960,560);strasse(c,5900.,.24,t,su=.5);u=lin(2,12,t);q=dict(glut=1.,sack=1.-.8*U('snap',1,6,t),maul=.75*U('snap',1,4,t),ang=.7,lid=(.05,.05),px=.9,sq=1+.05*sin(t));hockt(c,1480,YG+120,1.35,q,t,.2,-1);G=Pic(c)
            [G.fill(poly([(1060,560),(-200,120+i*200),(-200,210+i*200)]),'#FFF3D8',.35) for i in range(4) if t>=2];A=Kerl([(0,lambda t:wirbel(t,rot=-t*.5))],x=lambda t:lerp(960,-240,u),y=lerp(640,360,u),sc=1.0);A.draw(c,t,.2,**KATZ(t));eile(c,-t,n=8,a=.6)
        return board(go)
    if t<26:                                                     # over the roofs, through somebody's washing
        T=t-12
        def go(c):
            KZ(c,1.1,960,520);X=4200-T*64.;himmel(c,.25,.5,1500,t);fern(c,X,.25);G=Ab(c,4.2,.2);c.save();c.translate(-X,420);[haus(G,*h_,.2,1.) for h_ in HS if X-700<h_[0]+h_[1] and h_[0]<X+2700];c.restore()
            lx=1500-T*0+0;P=[(x,300+50*sin(pi*(x+200)/2400.)) for x in range(-200,2300,100)];G.line(P,5.,'#2A1A3E',(1,1));mit=T>=7
            for i,(x,cl) in enumerate(((260,'#E8D8C8'),(520,'#C93A4A'),(820,'#E8D8C8'),(1120,'#2F8F8A'),(1420,'#F2C23A'),(1700,'#E8D8C8'))):
                if mit and i==2: continue
                G.group([(poly([(x-60,330),(x+60,334),(x+66+10*sin(T+i),480),(x+20,470),(x-56+10*sin(T+i),486)]),cl)],[(poly([(x-90,300),(x-20,300),(x-14,500),(x-90,500)]),mixc(cl,'#1A1230',.35))])
            A=Kerl([(0,lambda t:wirbel(t,rot=-t*.55))],x=lerp(1700,300,T/14.),y=540-60*sin(pi*T/14.),sc=1.05);A.draw(c,t,.2,**KATZ(t));mit and (lambda x:G.group([(blob([(x-90,360),(x+70,350),(x+110,470),(x+40,520),(x-80,500)]),'#E8D8C8')],[(poly([(x-120,340),(x-30,340),(x-30,540),(x-120,540)]),'#A898A0')]))(lerp(1700,300,T/14.)+10);eile(c,-t,n=10,a=.6)
        return board(go)
    T=t-26;u=lin(0,12,T)
    def go(c):
        sh=ruckeln(T,12,s=40.);KZ(c,1.18,700+sh[0],640+sh[1]);yard(c,.2,t,.55);d=T-12
        if T<12: A=Kerl([(0,lambda t:wirbel(t,rot=-t*.5))],x=lerp(1500,410,u),y=lerp(120,YG-80,u*u),sc=.95);A.draw(c,T,.2,**KATZ(t));eile(c,-t,n=6,a=.5)
        else:
            c.save();c.translate(400,YG-60);c.rotate(-150);c.scale(.95,.95);kerl(c,{**Q0,**wirbel(3),'fl':(-60.,-20.,.4),'fr':(70.,-60.,-.6),'lid':(1.,1.),'mouth':'zaehne'},4.2,t,.2,vorn=None);c.restore();G=Ab(c,4.2,.2,GOLD);G.group([(blob([(190,YG+40,0),(250,YG-30),(330,YG-70),(420,YG-50),(500,YG-76),(570,YG-20),(640,YG+40,0)]),'#C98A5E')],[(blob([(160,YG+50,0),(230,YG-30),(330,YG-90),(350,YG-20),(320,YG+50,0)]),'#8A5648')]);treffer(c,410,YG-90,d,320.,seed=4);brocken(c,410,YG-60,d,16,8,'#C98A5E',30.);staub(c,410,YG+10,lin(0,18,d),150.)
    return board(go)
# ================================================================== 16  but look at that (0-62)
def d1(t):
    if t<22:
        A=Kerl([(0,dict(pel=(0.,-60.),chest=(-10.,-168.),head=(-8.,-250.),fl=(110.,0.,-.2),fr=(150.,0.,-.3),hl=(-90.,-30.),hr=(60.,-60.),yaw=.3,lid=(1.,1.),mouth='traurig',tilt=.14)),(8,dict(pel=(0.,-60.),chest=(-10.,-168.),head=(-4.,-254.),fl=(110.,0.,-.2),fr=(150.,0.,-.3),hl=(-90.,-30.),hr=(20.,-330.),kr='griff',ar=-2.2,br=1,yaw=.3,px=.4,py=.5,lid=(.4,.3),mouth='schief'),5,'soft'),(16,dict(pel=(0.,-60.),chest=(-10.,-170.),head=(-4.,-258.),fl=(110.,0.,-.2),fr=(150.,0.,-.3),hl=(-90.,-30.),hr=(70.,-60.),yaw=.7,px=.8,py=.6,lid=(-.1,-.1),mouth='zu',brow=6.),3,'snap')],x=720.,y=YG+60,sc=1.15);f=1-lin(2,14,t)
        def go(c):
            KZ(c,1.45,760,790);yard(c,.22,t,.62);boden(c,720,YG+60,lambda c:(c.scale(1.15,1.15),kerl(c,{a:b for a,b in A.pre(t).items() if a[0]!='_'})),1.5,.44,aug=(-4,-258,dict(s=1.9,sl=-.1,lid=.55 if t<16 else 0.)));A.draw(c,t,.22,**(KATZ(t,f) if f>.05 else {}))
            if f<1: [Pic(c).fill(ell(720+70*sin(i*2.1)+10*sin(t*.4+i),YG-300-((t*5+i*23)%120),(12-((t*5+i*23)%120)*.09),(12-((t*5+i*23)%120)*.09)),TU,.8) for i in range(9)]
        return board(go)
    if t<48:                                                     # up the crane, and down again, along the ground
        T=t-22;v=sm(0,12,T);w=sm(12,25,T)
        def go(c): KZ(c,1.25,lerp(lerp(1400,1300,v),420,w),lerp(lerp(760,130,v),900,w));yard(c,.22,t,.62)
        return board(go)
    A=Kerl([(0,dict(yaw=.5,px=.6,py=.7,lid=(-.2,-.2),mouth='zu',brow=8.,ang=.1,hl=(-66.,-190.),hr=(70.,-190.),kl='ruhe',kr='ruhe',br=1)),(5,dict(hl=(-20.,-300.),hr=(34.,-296.),kl='faust',kr='flach',al=.2,ar=pi-.1,bl=1,br=-1,yaw=.35,px=.5,py=.6,lid=(.35,.35),mouth='grins',ang=.5,tilt=.06),3,'pop')],x=960.,y=1500,sc=2.5)
    return board(lambda c:(KZ(c,1.04,960,540),yard(c,.22,t,.62),A.draw(c,t-48,.1)))
# ================================================================== 17  like a noodle (0-40)
def d2(t):
    u=EASE['soft'](lin(4,28,t));dk=.35*sin(pi*lin(4,34,t))+.10*sin(t*1.6)*(4<=t<30)
    def go(c):
        KZ(c,1.05,960,620);yard(c,.24,t,.66,schatten=max(0.,1-u*1.02) if t<28 else 0.);G=Pic(c);x,y=330,YG+100;c.save();c.translate(x,y);c.scale(1.25*(1+dk*.8),.72*(1+dk))
        G.fill(poly([(-900,120),(-260,60),(-150,-10),(-190,-70),(-90,-80),(-60,-170),(20,-110),(90,-170),(110,-90),(190,-60),(200,-10),(150,40),(120,90),(-60,110),(-300,150),(-900,220)]),'#2A1448');augen(c,30,-30,2.6,.1 if t<30 else 0.,.2 if t<30 else 0.,froh=1 if t>=32 else 0);4<=t<30 and G.fill(ell(196,16,20,26),'#A8705E')
        c.restore()
        if 4<=t<29: R=random.Random(t//2);G.line([(x+250,y+14),(x+330+R.uniform(-10,10),y-6+20*sin(t*2.1)),(x+420,y-10-14*sin(t*2.1)),(lerp(x+520,1300,1-u),y-34)],16.,'#2A1448',(1,1))
        if 29<=t<34: [G.line([polar((x+270,y),a,40+(t-29)*16),polar((x+270,y),a,90+(t-29)*22)],9.,TW,(.9,.2),sm=False) for a in(-.9,-.3,.3)]
        A=Kerl([(0,dict(pel=(0.,-206.),yaw=-.7,px=-.8,py=.8,nod=.6,lid=(.1,.1),mouth='schief',hl=(-70.,-240.),hr=(66.,-216.),brow=4.))],x=760.,y=YG-10,sc=.82);A.draw(c,t,.22)
    return board(go)
# ================================================================== 18  clack, clack, clack (0-52)
def kranarm(a,l,h=110.,haken=(0.,0.),s=1.):
    def f(G,q,o): w=o['hr'][0];o['haken']=ausleger(G.c,w,a,l,h,s,haken);tinte_g(G.c,[ell(w[0],w[1],50*s,50*s)],lw=4.);block(G.c,o['hl'][0],pi,1.)
    return f
def d3(t):
    def f(c,d):
        k=min(3,int(d//4));l=lerp((120,300,480,640)[max(0,k-1)],(120,300,480,640)[k],EASE['snap'](min(1,(d%4)/3.))) if d<16 else 640;c.save();c.translate(700,1050);c.scale(1.55,1.55);kerl(c,{**Q0,'glut':1.,'pel':(-10.,-180.),'chest':(-20.,-288.),'head':(-10.,-364.),'fl':(-110.,0.,0.),'fr':(90.,0.,0.),'hl':(-140.,-250.),'hr':(120.,-340.),'ar':-.6,'br':1,'bl':1,'kl':'faust','yaw':.6,'ang':.6,'mouth':'zaehne' if d<16 else 'grins','schal':(-150.,0.+10*sin(t))},4.2,t,.15,'#B8A0FF',vorn=kranarm(-.62,l,90.,(12*sin(d*.5),0.),1.));c.restore();[ruckeln(d,q) for q in(4,8,12)]
    return verw(t,f,52)
# ================================================================== 19  got you (0-44)
def d4(t0):
    t=halt(t0,(20,5));u=lin(0,20,t);ka=lerp(-.05,-1.05,EASE['snap'](lin(12,19,t)))
    A=Kerl([(0,dict(glut=1.,pel=(0.,-190.),chest=(10.,-298.),head=(24.,-376.),fl=(-80.,0.,0.),fr=(84.,0.,0.),hl=(-110.,-240.),hr=(110.,-250.),ar=0.,br=1,yaw=.6,px=.6,py=-.8,nod=-.5,ang=.4,mouth='zu')),(13,dict(glut=1.,pel=(-14.,-176.),chest=(-22.,-282.),head=(-14.,-360.),fl=(-96.,0.,0.),fr=(90.,0.,0.),hl=(-130.,-220.),hr=(60.,-420.),ar=-1.1,br=1,yaw=.5,px=.5,py=-.9,nod=-.6,ang=.6,mouth='schrei'),4,'snap')],x=640.,y=YG+70,sc=.72)
    def go(c):
        sh=ruckeln(t,20,s=30.);KZ(c,.92,980+sh[0],520+sh[1]);yard(c,.26,t,.72,schatten=0.);tx,ty=(lerp(2300,1180,u),lerp(-250,460,u*u)) if t<20 else (1180,460+10*sin((t-20)*1.5)*math.exp(-(t-20)*.2))
        Pic(c).fill(ell(lerp(1500,1080,u),YG+80,lerp(80,420,u),lerp(8,38,u)),'#2A1448',.6);boden(c,640,YG+70,lambda c:(c.scale(.72,.72),kerl(c,{a:b for a,b in A.pre(t).items() if a[0]!='_'})),1.8,.28)
        hockt(c,tx,ty+230,.95,dict(hf=(-330.,60.),vf=(360.,-40.),rot=-.35,maul=.6 if t<20 else .25,glut=1.,sack=.5,ang=.7 if t<20 else -.4,lid=(.0,.0) if t<20 else (-.1,-.1),pr=1. if t<20 else .5,px=.8,py=.5),t,.24,-1)
        hk=(tx+300,ty+330);w=A.welt(t,A.at(t)['hr']);l=lerp(120,560,EASE['snap'](lin(12,19,t)))/.72*1.
        def arm(G,q,o):
            w_=o['hr'][0]
            if t<19: ausleger(c,w_,ka,l,120.,1.2)
            else: p=((hk[0]-640)/.72,(hk[1]-YG-70)/.72);an=(p[0]-20,p[1]-330);d=hypot(an[0]-w_[0],an[1]-w_[1]);ausleger(c,w_,atan2(an[1]-w_[1],an[0]-w_[0]),d,330.-90,1.2,(20.,0.))
            tinte_g(c,[ell(w_[0],w_[1],50,50)],lw=4.);block(c,o['hl'][0],pi*.95)
        A.draw(c,t,.22,vorn=arm);treffer(c,hk[0],hk[1],t-20,260.,'#F4F0FF',TR)
    return board(go)
# ================================================================== 20  round and round (0-66)
def d5(t):
    R_=620.+250.*U('pop',50,58,t);W1=-1.2-4*pi;w=-1.0+(W1+1.0)*EASE['in'](min(1.,t/56.))**.62 if t<56 else W1+.05*NXd(t-56);oben=t>=54
    A=Kerl([(0,lambda t:dict(glut=1.,pel=(-14.*cos(w),-176.),chest=(-26.*cos(w),-282.),head=(-24.*cos(w),-362.),fl=(-92.,0.,0.),fr=(92.,0.,0.),hl=(-110.*cos(w),-300.-90*sin(w)),hr=(110.*cos(w),-310.+110*sin(w)),ar=w,yaw=.7*cos(w),px=.8*cos(w),py=.7*sin(w),ang=.6,mouth='zaehne' if t<56 else 'grins'))],x=960.,y=YG+60,sc=.70)
    def go(c):
        z=lerp(.80,.62,sm(0,20,t))+.16*sm(54,62,t);KZ(c,z,960+110*sm(52,60,t),lerp(560,380,sm(0,20,t)),.05*sin(w)*(t<56));yard(c,.28,t,.80,schatten=0.);b=A.pre(t);h=A.welt(t,b['hr']);e=(h[0]+cos(w)*R_,h[1]+sin(w)*R_);v=min(1.,t/30.) if t<56 else 0.
        if 14<t<57:                                              # where it has just been
            G=Pic(c)
            for k in range(1,6): a=w+k*.17*v;G.fill(ell(h[0]+cos(a)*(R_+190),h[1]+sin(a)*(R_+190),250-26*k,210-22*k),'#5E9A80',.30-.05*k)
        tp=(h[0]+cos(w)*(R_+210),h[1]+sin(w)*(R_+210)) if not oben else (e[0]+30,e[1]+520)
        def arm(G,q,o): w_=o['hr'][0];ausleger(c,w_,w,R_/.70,150. if oben else 10.,1.25,(0.,0.) if oben else (cos(w)*40,sin(w)*40));tinte_g(c,[ell(w_[0],w_[1],50,50)],lw=4.);block(c,o['hl'][0],w+pi)
        oben and A.draw(c,t,.24,vorn=arm)
        c.save();c.translate(*tp);c.rotate(math.degrees(w-pi/2+pi) if not oben else 6*sin(t*.3));c.scale(-.86,.86);kroete(c,dict(hf=(-330.,60.),vf=(330.,40.),maul=.5 if not oben else .1,glut=1.,sack=.4,ang=-.5,lid=(-.1,-.1) if t<58 else (.3,.3),pr=.5,dy=270. if not oben else 0.,zunge=(520,40+60*sin(t)) if 20<t<54 else None),t,.26);c.restore();oben and tinte_g(c,[tube([(e[0]+4,e[1]+30),(e[0]+44,e[1]+80),(e[0]+10,e[1]+124),(e[0]-34,e[1]+92)],[13,14,13,6])])
        oben or A.draw(c,t,.24,vorn=arm);[Pic(c).line([polar((h[0],h[1]),w+.3+i*.12,R_*(.5+.12*i)),polar((h[0],h[1]),w+.75+i*.1,R_*(.5+.12*i))],9.,'#FFE0B8',(.8,.1),.6) for i in range(5) if 18<t<56]
    return board(go)
def NXd(d): return math.exp(-d*.2)*cos(d*.8)
# ================================================================== 21  and just then (0-22)
def d6(t):
    def go(c):
        KZ(c,1.5,1500,700);himmel(c,.08+.10*sm(8,22,t),1.,1500,t);Pic(c).fill(R4(-900,-900,4000,3400),'#3A1E6E',.62*sm(9,21,t));G=Pic(c);u=sm(0,14,t);n=.10+.35*sm(8,22,t);[G.fill(ell(1500,lerp(800,922,u),k,k),'#FFF0B0',.14*(1-u)) for k in(420,300)];G.fill(ell(1500,lerp(800,922,u),190,190),'#FF7A3A') if u<1 else None;G.fill(R4(-900,740,3800,900),mixc('#8A3E6A','#141A44',n));[G.fill(R4(x,740-h,w,400),mixc('#8A3E6A','#141A44',n)) for x,w,h in((900,180,60),(1120,200,30),(1360,110,16),(1560,240,50),(1840,200,80))];[G.fill(poly([(x,740-h),(x+w/2,740-h-50),(x+w,740-h)]),mixc('#8A3E6A','#141A44',n)) for x,w,h in((1120,200,30),(1840,200,80))]
        if t>=13: k=(t-13);k<6 and G.line([(1500-60-k*30,742),(1500+60+k*30,742)],7.*(1-k/6.)+1,'#FFF3C0',(.1,.1),sm=False)
    return board(go)
# ================================================================== 22  oh no (0-64)
def d7(t0):
    t=halt(t0,(40,4));n=lerp(.6,.92,sm(0,40,t));fl_=1. if t<8 else .35 if t<11 else .9 if t<15 else .3 if t<18 else .7 if t<21 else 0.
    A=Kerl([(0,dict(glut=1. if t<15 else 0.,pel=(0.,-190.),chest=(0.,-296.),head=(4.,-376.),fl=(-88.,0.,0.),fr=(88.,0.,0.),hl=(-60.,-200.),hr=(20.,-470.),ar=-pi/2,br=1,yaw=.3,px=.2,py=-.9,nod=-.6,ang=.2,mouth='grins')),(9,dict(pel=(0.,-190.),chest=(0.,-296.),head=(4.,-376.),fl=(-88.,0.,0.),fr=(88.,0.,0.),hl=(-60.,-200.),hr=(20.,-470.),ar=-pi/2,br=1,yaw=.3,px=.2,py=-.9,nod=-.6,ang=-.1,mouth='zu',lid=(-.3,-.3),brow=8.),3,'snap'),(21,dict(pel=(0.,-196.),chest=(0.,-302.),head=(4.,-382.),fl=(-88.,0.,0.),fr=(88.,0.,0.),hl=(-60.,-200.),hr=(30.,-450.),kr='offen',ar=-1.3,br=1,yaw=.1,px=.1,py=-.9,nod=-.5,ang=-.4,mouth='o',lid=(-.6,-.6),pr=.6,brow=14.),3,'snap'),(33,dict(pel=(-30.,-170.),chest=(-50.,-270.),head=(-50.,-346.),fl=(-120.,0.,0.),fr=(70.,0.,0.),hl=(-150.,-330.),hr=(70.,-330.),kl='offen',kr='offen',yaw=-.6,px=-.6,mouth='schrei',ang=-.4,lid=(-.6,-.6),pr=.6,brow=14.),3,'snap'),(40,lambda t:wirbel(t,rot=-(t-40)*.4),2)],x=lambda t:760.-(0 if t<40 else 52*(t-40)),y=lambda t:YG+60-(0 if t<40 else 60*(t-40)-3.4*(t-40)**2),sc=.86)
    def go(c):
        sh=ruckeln(t,40,s=52.);KZ(c,lerp(.80,.96,sm(24,38,t)),900+sh[0],lerp(385,560,sm(26,38,t))+sh[1]);yard(c,n,t,1.,schatten=0.);d=t-40;h=(760+26*.86,YG+60-470*.86)
        ty=60 if t<30 else lerp(60,YG+120,EASE['in'](lin(30,40,t))**.8);q=dict(hf=(-300.,70.),vf=(320.,60.),glut=1.,sack=.5,ang=-.2,lid=(.2,.2),px=.2,py=.9 if 21<=t<27 else .0,pr=1. if t<27 else .5,sq=1.) if t<40 else dict(sq=1-.34*math.exp(-d*.3)*cos(d*.7),glut=1.,sack=.5+.3*math.exp(-d*.2),ang=.6,lid=(.3,.3));
        if t<40:
            def arm(G,q,o): w_=o['hr'][0];k=skia.Paint();k.setAlphaf(fl_);c.saveLayer(skia.Rect.MakeLTRB(-400,-1800,1400,200),k);ausleger(c,w_,-1.196,855./.86,60.,1.25);tinte_g(c,[ell(w_[0],w_[1],50,50)],lw=4.);c.restore()
            A.draw(c,t,n*.8,rand=None if n>.8 else GOLD,vorn=arm if fl_>0 else None)
        hockt(c,1040,ty+(330 if t<40 else 0)*(1-lin(30,40,t)),1.12,q,t,n*.7,-1,rand=None if n>.8 else GOLD)
        if fl_>0: k=skia.Paint();k.setAlphaf(fl_);c.saveLayer(skia.Rect.MakeLTRB(900,-400,1300,200),k);tinte_g(c,[tube([(1092,-190),(1094,-150),(1130,-110),(1096,-70),(1056,-100)],[9,13,14,13,6])]);c.restore()
        t>=40 and A.draw(c,t,n*.8,rand=None if n>.8 else GOLD)
        if 15<=t<40: [Pic(c).fill(ell(h[0]+60*i*.6+14*sin(t*.3+i),h[1]-90*i*.9-(t-15)*5,(20-(t-15)*.8)*(1-.04*i),(20-(t-15)*.8)*(1-.04*i)),TU,.8) for i in range(7) if t<39]
        treffer(c,1040,YG+100,d,420.,seed=5);brocken(c,1040,YG+90,d,18,9,'#8A5650',34.);staub(c,1040,YG+110,lin(0,18,d),200.,'#8A7AA8','#4E4A78')
    return board(go)
# ================================================================== 23  nobody there any more (0-72)
def e1(t):
    li=[1. if t<20+i*7 else 0. for i in range(5)];ho=1. if t<46 else 0.
    A=Kerl([(0,dict(pel=(0.,-70.),chest=(30.,-160.),head=(70.,-226.),fl=(-60.,0.,.6),fr=(60.,0.,0.),hl=(60.,-30.),hr=(110.,-20.),kl='flach',kr='flach',yaw=.4,lid=(1.,1.),mouth='zaehne')),(10,dict(pel=(0.,-206.),chest=(4.,-314.),head=(10.,-394.),yaw=-.5,px=-.6,py=.8,nod=.6,lid=(.1,.1),mouth='zu',hl=(-50.,-190.),hr=(66.,-300.),kr='flach',ar=-2.4,br=1),9,'soft'),(28,dict(hl=(-66.,-168.),hr=(60.,-164.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=1,yaw=-.5,px=-.6,py=.8,nod=.6,lid=(-.3,-.3),mouth='o',brow=10.,ang=-.3),4,'snap'),(54,dict(hl=(-66.,-154.),hr=(60.,-150.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=1,chest=(-4.,-310.),yaw=-.4,px=-.5,py=.8,nod=.8,lid=(.25,.25),mouth='traurig',ang=-.5,brow=4.,head=(-14.,-382.),tilt=-.06),7,'soft')],x=820.,y=YG+80,sc=1.0)
    def go(c):
        z=1.12+.42*sm(46,66,t);KZ(c,z,lerp(900,800,sm(46,66,t)),lerp(600,760,sm(46,66,t)));strasse(c,-900.,.92,t,su=1.,hell=ho,lampen=[(-900+250+i*430,li[i]) for i in range(5)])
        for i in range(5):                                       # one after the other
            d=t-(20+i*7);x=250+i*430;-3<=d<4 and (lambda p,G:G.group([(tube([(x+500,-300),((x+500+p[0])/2+40,(p[1]-300)/2),p],[56,40,34]),'#F25A78'),(ell(p[0],p[1],52,46),'#F25A78')],[(tube([(x+530,-300),((x+530+p[0])/2+40,(p[1]-300)/2),(p[0]+16,p[1])],[24,18,14]),'#B02A56')]))((lerp(x+400,x,1-abs(d)/4.),lerp(-300,YG-400,1-abs(d)/4.)),Ab(c,6.,.6))
        a_=.75*(1-sm(26,50,t));a_>.02 and boden(c,820,YG+80,lambda c:kerl(c,{a:b for a,b in A.pre(t).items() if a[0]!='_'}),1.7,.42,'#070A26',a_)
        if t<58: c.save();c.translate(820-1.7*394*.0-560,YG+80-160);augen(c,0,0,2.0,-.25 if t>20 else .3,lerp(.1,.98,sm(34,56,t)),a=1-sm(44,58,t));c.restore()
        A.draw(c,t,.55,'#6A8AE8',(5.,2.))
    return board(go)
# ================================================================== 24  the last light (0-60)
def e2(t):
    if t<28:
        g=U('soft',10,24,t)
        def go(c): KZ(c,1.0+.14*sm(0,28,t),960,560);strasse(c,1200.,1.,t,su=1.,hell=0.);[Pic(c).fill(ell(960,760,k*g,k*.6*g),'#FF7E5E',.11) for k in(1400,1000,720)];c.save();c.translate(960,YG+130);c.scale(1.30,1.30);kroete_vorn(c,dict(glut=.12+.88*g,sack=.15+.85*g,lid=(1-.8*U('snap',2,6,t),)*2,ang=.6,px=0.,py=.2,sq=1+.02*sin(t*.4)),t,1.-.45*g);c.restore()
        return board(go)
    T=t-28;h=EASE['snap'](lin(0,5,T))
    A=Kerl([(0,dict(yaw=.0,px=0.,lid=(-.2,-.2),mouth='o',brow=8.)),(3,dict(yaw=-.2,px=0.,lid=(1.,.7),mouth='zaehne',hl=(-70.,-240.),hr=(30.,-440.),kr='flach',ar=-2.6,br=1,pel=(-10.,-200.),chest=(-24.,-306.),head=(-30.,-382.),fl=(-60.,0.,0.),fr=(50.,0.,0.),tilt=-.1),3,'snap')],x=960.,y=YG+90,sc=.90)
    def go(c):
        KZ(c,1.0,960,560);wand(c,1.,h,t);G=Pic(c);G.fill(ell(960,620,1150,820),'#FFD98A',.20*h);b=A.pre(T);x=980;gr=1+.05*sm(0,32,T)
        if h>.1: c.save();c.translate(x,YG+30);c.scale(2.0*gr,1.88*gr);silh(c,lambda c:kerl(c,{a:v for a,v in b.items() if a[0]!='_'}),'#241040',.96*h);au=U('pop',12,17,T);au>0 and augen(c,-18,-388,1.25,.45,1-min(1.,au));c.restore()
        A.draw(c,T,.35*(1-h)+.05,'#FFE0A0',(0.,6.),hell=1.)
    return board(go)
# ================================================================== 25  behind you (0-62)
def e3(t):
    if t<16:
        def go(c): KZ(c,1.8,960,YG-560);strasse(c,1200.,1.,t,su=1.,hell=0.);[Pic(c).fill(ell(960,760,k,k*.6),'#FF7E5E',.11) for k in(1400,1000,720)];u=U('snap',4,8,t);c.save();c.translate(960,YG+130);c.scale(1.30,1.30);kroete_vorn(c,dict(glut=1.,sack=1.,lid=(.25-.3*u,)*2,ang=.6-1.*u,px=0.,py=.4-1.3*u,pr=1.-.45*u),t,.5);c.restore()
        return board(go)
    if t<38:
        T=t-16;A=Kerl([(0,dict(yaw=.0,px=0.,py=-.2,lid=(-.1,-.1),mouth='zu',brow=6.)),(5,dict(yaw=.0,px=.7,py=-.7,lid=(-.2,-.2),mouth='zu',brow=8.),2,'snap'),(9,dict(yaw=.9,px=.9,py=-.95,nod=-.8,tilt=-.12,lid=(-.4,-.4),mouth='o',brow=12.,ang=-.2),3,'snap')],x=560.,y=1400,sc=2.0)
        def go(c): KZ(c,1.02,960,540);wand(c,1.,1.,t);Pic(c).fill(ell(960,620,1200,820),'#FFD98A',.20);c.save();c.translate(1290,1470);c.scale(2.95,2.95);silh(c,lambda c:kerl(c,{**Q0,'yaw':0.}),'#241040',.97);augen(c,10,-408,1.3,.35 if T<14 else -.1,.0 if T%30>2 else 1.);c.restore();A.draw(c,T,.05,'#FFE0A0',(0.,6.),hell=1.)
        return board(go)
    T=t-38;A=Kerl([(0,dict(yaw=.0,px=0.,py=.9,nod=.6,lid=(-.1,-.1),mouth='zu',brow=6.,hl=(-50.,-300.),hr=(56.,-300.),kl='offen',kr='offen',al=-1.7,ar=-1.4,bl=1,br=-1)),(6,dict(yaw=.0,px=0.,py=.9,nod=.6,lid=(.2,.2),mouth='schief',brow=4.,ang=.2,hl=(-46.,-300.),hr=(50.,-300.),kl='faust',kr='zeig',al=-1.7,ar=-1.5,bl=1,br=-1),4,'soft'),(14,dict(yaw=.0,px=0.,py=.0,lid=(.35,.35),mouth='grins',ang=.55,hl=(-46.,-300.),hr=(50.,-300.),kl='faust',kr='zeig',al=-1.7,ar=-1.5,bl=1,br=-1),3,'pop')],x=960.,y=1390,sc=2.15)
    return board(lambda c:(KZ(c,1.0+.04*T/24.,960,540),wand(c,1.,1.,t),Pic(c).fill(ell(960,620,1200,820),'#FFD98A',.20),A.draw(c,T,.05,'#FFE0A0',(0.,6.),hell=1.)))
# ================================================================== 26  a rabbit (0-78)
def e4(t):
    if t<16:
        def go(c): KZ(c,1.0+.05*sm(0,16,t),960,540);wand(c,1.,1.,t);Pic(c).fill(ell(960,540,1200,820),'#FFD98A',.25);c.save();c.translate(900,760+500*(1-EASE['pop'](lin(0,7,t))));hand_haut(c,'hase',0.,2.4,.0,'#FFE0A0',.8*sin(t*.9)*(t>=8));c.restore()
        return board(go)
    if t<54:
        T=t-16;u=EASE['pop'](lin(0,8,T));raus=sm(14,24,T);A=Kerl([(0,dict(pel=(0.,-196.),chest=(-6.,-300.),head=(-8.,-380.),fl=(-70.,0.,0.),fr=(60.,0.,0.),hl=(30.,-330.),hr=(96.,-430.),kl='griff',kr=((.0,.0,1.),.4,(-.5,.9)),al=-.3,ar=-1.5,br=1,bl=1,yaw=.6,px=.8,ang=.5,mouth='grins'))],x=430.,y=YG+90,sc=.72)
        def go(c):
            sh=ruckeln(T,26,33,s=26.);KZ(c,.96,980+sh[0],540+sh[1]);wand(c,1.,1.,t);Pic(c).fill(ell(960,620,1300,860),'#FFD98A',.20);c.save();c.translate(1120,YG+70+30*raus);k=1.02*u
            if raus<=.02: c.scale(max(.05,k),max(.05,k));G=Pic(c);silh(c,lambda c:hase(c,dict(ohr=(.1*sin(T*.5),.1*sin(T*.5+1)),lid=0.,sl=.2),t),'#241040',.97,(-1400,-1400,1400,300));T>=8 and augen(c,70,-650,2.3,.4,.0)
            else: tr=max(0.,sin((T-22)*pi/7.)) if 22<=T<36 else 0.;c.scale(1.02+.06*raus,1.02+.06*raus);hase(c,dict(ohr=(.12*sin(T*.4),.12*sin(T*.4+1)),sl=.45,dy=-16*tr,sq=1-.03*tr),t)
            c.restore();A.draw(c,T,.05,'#FFE0A0',(6.,-2.),hell=1.);staub(c,1180,YG+110,lin(26,34,T),110.,'#E8C49A','#A87A6A');staub(c,1180,YG+110,lin(33,41,T),110.,'#E8C49A','#A87A6A',3)
        return board(go)
    T=t-54
    def go(c): sh=ruckeln(T,0,7,s=12.);KZ(c,1.0,960+sh[0],560+sh[1]);strasse(c,1200.,1.,t,su=1.,hell=0.);[Pic(c).fill(ell(960,760,k,k*.6),'#FF7E5E',.11) for k in(1400,1000,720)];g=sin(pi*lin(12,20,T));c.save();c.translate(960,YG+130);c.scale(1.30,1.30);kroete_vorn(c,dict(glut=1.,sack=1.-.35*g,lid=(-.05,)*2,ang=-.5,px=0.,py=-.7,pr=.55,sq=1-.05*g),t,.5);c.restore()
    return board(go)
# ================================================================== 27  it kicks (0-74)
GL=dict(glut=1.,sack=.8)
def nachtk(c,X,t,x=1450,y=700): strasse(c,X,1.,t,su=1.,hell=0.);[Pic(c).fill(ell(x,y,k,k*.62),'#FF7E5E',.10) for k in(1700,1250,860)]
HA_=lambda t:dict(pel=(0.,-196.),chest=(-6.,-300.),head=(-8.,-380.),fl=(-70.,0.,0.),fr=(60.,0.,0.),hl=(30.,-330.),hr=(100.,-430.),kl='griff',kr=((.0,.0,1.),.4,(-.5,.9)),al=-.3,ar=-1.5,br=1,bl=1,yaw=.7,px=.8,ang=.6,mouth='zaehne')
def f1(t0):
    t=halt(t0,(47,5));u=lin(8,24,t);auf=lin(32,40,t)
    x=lerp(420,860,EASE['soft'](u)) if t<32 else lerp(860,700,EASE['soft'](lin(28,36,t)));dy=-400*sin(pi*u) if u<1 else 0.;k=EASE['snap'](lin(43,47,t)) if t<56 else 1-U('soft',56,64,t)
    A=Kerl([(0,lambda t:dict(HA_(t),chest=(-6.+30*sin(pi*lin(8,24,t)),-300.),hr=(100.,-430.-60*sin(pi*lin(8,24,t))))),(40,dict(HA_(0),hr=(20.,-360.),hl=(-40.,-300.),pel=(-20.,-176.),chest=(-40.,-276.),head=(-40.,-352.)),4,'soft'),(45,dict(HA_(0),hr=(190.,-330.),ar=0.,hl=(120.,-280.),pel=(20.,-190.),chest=(50.,-286.),head=(76.,-356.),mouth='schrei',fl=(-100.,0.,.3),fr=(90.,0.,0.)),2,'snap')],x=180.,y=YG+110,sc=.62)
    def go(c):
        sh=ruckeln(t,12,26,47,s=36.);z=.86-.17*sm(4,12,t)+.27*sm(20,40,t)-.06*sm(48,56,t);KZ(c,z,lerp(900,980,sm(20,40,t))+sh[0],lerp(480,540,sm(20,40,t))-90*(sm(4,12,t)-sm(20,34,t))+sh[1]);nachtk(c,2300.,t);d=t-47
        zz=(EASE['in'](lin(8,12,t)) if t<=12 else 1-U('soft',14,22,t));tip=(lerp(500,1420,zz),lerp(-220,-60,zz)) if zz>.02 else None
        hx,hy,hr_=(1480+0,YG+110,0.) if d<0 else (1480+d*46,YG+110-d*74+d*d*.6,d*.16);d<16 and hockt(c,hx,hy,.92,{**GL,'maul':.6 if tip else 0. if d<0 else .9,'zunge':tip if d<0 else (-300,60),'lid':(.05,.05),'ang':.5 if t<30 else -.5,'pr':1. if t<30 else .5,'px':.8,'rot':-hr_ if d>=0 else 0.,'hf':(-250.,0.) if d<0 else (-420.,90.),'vf':(230.,0.) if d<0 else (420.,60.),'sq':1.},t,.45,-1,rand=None)
        treffer(c,1480-1420*.92,YG+110-60*.92,t-12,200.,seed=3);tritt=k
        c.save();c.translate(x,YG+100+dy);r_=0. if t<30 else -.26*sin(pi*.5*lin(36,44,t))*(1-lin(56,66,t));hase(c,dict(ohr=(-.9*(u>0 and u<1)+.12*sin(t*.4),-.8*(u>0 and u<1)+.12*sin(t*.4+1)) if t<30 else (-.5*k,-.4*k),tritt=tritt,rot=r_,sl=.6,arm=sin(t*.6)*.3,sq=1.+(.10*sin(pi*u) if u<1 else 0)-.14*sin(pi*lin(24,30,t))-.12*sin(pi*lin(36,44,t))),t);c.restore()
        staub(c,860,YG+120,lin(24,34,t),130.,'#6A6AA8','#34387A');treffer(c,x+470,YG-250,d,420.,'#F4F0FF',TR,seed=6);A.draw(c,t,.35,'#FFE0A0',(6.,-2.),hell=.5)
    return board(go)
# ================================================================== 28  a wolf (0-24)
def f2(t):
    def go(c):
        KZ(c,1.0+.05*sm(0,24,t),960,540);wand(c,1.,1.,t);Pic(c).fill(ell(960,540,1200,820),'#FFD98A',.25);ha=t<7;c.save()
        if ha: c.translate(900,760);hand_haut(c,'hase',0.,2.4,.0,'#FFE0A0',.5*sin(t))
        else: c.translate(840,700);k=1+.10*math.exp(-(t-7)*.4)*cos((t-7)*1.2);c.scale(k,k);hand_haut(c,'wolf',abs(sin((t-11)*.55)) if t>=11 else .1,2.4,.0,'#FFE0A0')
        c.restore();7<=t<13 and [Pic(c).line([polar((960,560),a,430+(t-7)*30),polar((960,560),a,560+(t-7)*44)],14.*(1-(t-7)/6.)+1,'#F4F0FF',(.9,.2),sm=False) for a in np.arange(0,2*pi,pi/6)]
    return board(go)
# ================================================================== 29  what goes up (0-80)
def f3(t0):
    t=halt(t0,(24,5));au=EASE['pop'](lin(2,16,t));sch=sm(30,31.5,t)*(1-sm(42,46,t));sw=sin((t-30)*.95)*sch;sl=sin((t-30)*.95-1.0)*sch;hoch=lin(48,58,t) if 48<=t<58 else 0.;m=U('soft',8,18,t)*(1-EASE['in'](lin(21,24,t)))+(.24 if 24<=t<48 or t>=58 else 0.)
    if t>=48: m=max(m,EASE['snap'](lin(48,51,t))*(1-EASE['in'](lin(56,58,t))));m+=.20*abs(sin((t-62)*.55))*(62<=t<74)
    duck=sin(pi*.5*lin(44,48,t))*(1-EASE['snap'](lin(48,51,t)));gross=.35*U('pop',60,72,t)
    A=Kerl([(0,lambda t:dict(HA_(t),kr='flach',ar=-.2,hr=(130.,-400.),mouth='zaehne')),(24,dict(HA_(0),kr='faust',ar=-.3,hr=(120.,-380.),mouth='schrei')),(30,lambda t:dict(HA_(t),kr='faust',ar=-.3+.9*sin((t-30)*.95),hr=(100.+50*sin((t-30)*.95),-360.+40*sin((t-30)*.95)),chest=(-6.+30*sin((t-30)*.95),-300.),pel=(-12*sin((t-30)*.95),-190.),mouth='zaehne'),3),(45,dict(HA_(0),kr='faust',ar=.5,hr=(80.,-190.),pel=(0.,-150.),chest=(16.,-250.),head=(20.,-326.),mouth='zaehne'),3,'soft'),(49,dict(HA_(0),kr='offen',ar=-1.3,hr=(90.,-490.),pel=(0.,-214.),chest=(-6.,-322.),head=(-6.,-402.),mouth='schrei',py=-.8,nod=-.4),2,'snap'),(57,dict(HA_(0),kr='faust',ar=-.1,hr=(130.,-360.),mouth='schrei'),2,'snap'),(64,dict(HA_(0),kr='faust',ar=-.1,hr=(130.,-370.),mouth='grins'))],x=210.,y=YG+110,sc=.62)
    def go(c):
        sh=ruckeln(t,24,58,s=34.);KZ(c,.84-.06*sm(46,52,t),960+sh[0],470-50*sm(46,52,t)+sh[1]);nachtk(c,2300.,t,1180,300)
        wx,wy=760,YG+110+760*(1-au);r_=-.20*(1-lin(18,24,t))*(t<24)+.15*sw+.14*duck-.16*sin(pi*hoch);kv_=dict(maul=m,rot=r_,sl=.7,hals=30.*sin(t*.2)+60.*(t>=20)-60*duck,lid=0.,fuss=(40*sw,-30*abs(sw)))
        k0=rot((469.,-612.),r_);kx,ky=wx+k0[0],wy+k0[1]
        if t<24: u=lin(0,24,t);tx,ty,ro=lerp(1500,kx+20,u),lerp(-900,ky+210,u*u),lerp(-2.2,0.,u)
        elif hoch: tx,ty,ro=lerp(1249,1249,hoch),YG+110-402-1250*sin(pi*hoch),-2*pi*hoch
        else: tx,ty,ro=kx+20+70*sl,ky+210-60*sl,-.30*sl
        W=lambda:(c.save(),c.translate(wx,wy),c.scale(1.02,1.02),wolf(c,kv_,t),c.restore())
        W();c.save();c.translate(tx,ty-(170 if hoch else 0)*0);c.rotate(math.degrees(ro));c.scale(-.72,.72);kroete(c,{**GL,'dy':0. if not hoch else 170.,'sack':.8+.2*sm(30,46,t)+gross,'maul':.9 if t<24 or hoch else .05,'hf':(-330.,60.-40*sl),'vf':(330.,60.+60*sl),'ang':-.6,'lid':(-.1,-.1),'pr':.45,'px':.5+.5*sw,'py':.3},t,.40,rand=None);c.restore()
        if t>=20 and not hoch: c.save();c.translate(wx,wy);c.scale(1.02,1.02);M=skia.Path();M.addPoly([skia.Point(*rot(p,r_)) for p in((-900,-1400),(900,-1400),(900,-600),(-900,-600))],True);c.clipPath(M,True);wolf(c,kv_,t);c.restore()
        treffer(c,kx,ky,t-24,330.,'#F4F0FF',TR,seed=8);treffer(c,kx,ky,t-58,300.,'#F4F0FF',TR,seed=11);A.draw(c,t,.35,'#FFE0A0',(6.,-2.),hell=.5)
    return board(go)
# ================================================================== 30  must come out (0-66)
def f4(t):
    g=1-sm(30,44,t);n=1.;RND=random.Random(12);LL=[(4+i*2.6,RND.uniform(-2.5,-.7),RND.uniform(34,58),RND.uniform(-.5,.5)) for i in range(11)]
    def go(c):
        sh=ruckeln(t,3,9,15,21,27,s=12.) if t<34 else (0,0);KZ(c,.80,960+sh[0],440+sh[1]);nachtk(c,2300.,t) if g>.02 else strasse(c,2300.,1.,t,su=1.,hell=0.);g<1 and Pic(c).fill(R4(-900,-900,4000,3400),'#070A26',.72*(1-g))
        al=1-sm(36,50,t);x=720;c.save();c.translate(x,YG+110)
        if al>.02: k=skia.Paint();k.setAlphaf(al);c.saveLayer(skia.Rect.MakeLTRB(-700,-1300,800,200),k);wolf(c,dict(maul=.05,sl=.2,froh=1 if 20<t<44 else 0),t);c.restore()
        44<=t<58 and augen(c,128,-742,2.2,.1,sm(50,57,t));c.restore();pu=max(0,sin(t*1.2)) if t<32 else 0.;q=dict(glut=max(.0,g),sack=lerp(.9,.05,sm(4,34,t)),maul=.95*(1-sm(34,42,t)),lid=(-.1,-.1) if t<36 else (.5,.5),ang=-.4,pr=.5,px=.6,py=-.5,rot=.42*(1-sm(34,42,t)),sq=1-.10*pu);hockt(c,1500,YG+110,.95*lerp(1.,.62,sm(6,40,t)),q,t,lerp(.45,.9,1-g),-1,rand=None)
        for a,w,v,dr in LL:                                      # everything it has had
            d=t-a
            if d<0: continue
            X,Y=1240+cos(w)*v*d,YG-430+sin(w)*v*d+.62*d*d;Y<1500 and laterne(c,X,Y+180*.7,d*.3*dr*2,.72,1.*max(.0,g),.5,None)
        A=Kerl([(0,dict(HA_(0),mouth='schrei')),(12,dict(HA_(0),hr=(60.,-430.),kr='offen',hl=(-60.,-400.),kl='offen',ar=-1.2,al=-1.9,mouth='o',px=.6,py=-.9,nod=-.5,lid=(-.4,-.4),brow=10.,ang=-.2),4,'snap')],x=300.,y=YG+110,sc=.62);A.draw(c,t,lerp(.35,.9,1-g),'#FFE0A0' if g>.3 else None,(6.,-2.))
    return board(go)
# ================================================================== 31  one here, one there (0-82)
def g1(t):
    D_=lambda x:dachy(900,x)+10;LS=((170,D_(170),.30,14),(560,YG+30,-.42,20),(905,D_(905)-30,2.85,26),(1230,YG+60,.12,31),(1500,D_(1500),-.35,36),(1760,YG-30,.55,42),(330,YG+120,1.40,47),(1060,YG+10,-.06,56))
    def go(c):
        z=1.18-.22*sm(20,64,t);KZ(c,z,lerp(760,960,sm(10,60,t)),lerp(640,480,sm(10,60,t)));an_=sum(1 for l in LS if t>=l[3])/8.;strasse(c,900.,1.-.10*an_,t,su=1.,hell=1. if t>=60 else 0.)
        for i,(x,y,a,b) in enumerate(LS):
            ld=t-(i*2.2)
            if ld<0: continue
            yy=lerp(y-900,y,min(1.,ld/6.));w=.12*math.exp(-max(0,ld-6)*.25)*sin(max(0,ld-6)*1.4);laterne(c,x,yy,a+w,1.05,1. if t>=b and not(t in(b+2,)) else 0.,.85-.4*(t>=b),None);treffer(c,x,y,ld-6,90.,'#C9D6FF','#5A6AC8',seed=i)
    return board(go,'#141A48')
# ================================================================== 32  that's all it is (0-76)
def g2(t):
    hik=(16,40);h=max([sin(pi*lin(a,a+6,t)) for a in hik]);hop=lin(54,62,t)
    A=Kerl([(0,dict(pel=(-20.,-90.),chest=(10.,-186.),head=(44.,-258.),fl=(-90.,0.,.5),fr=(60.,0.,0.),hl=(-40.,-60.),hr=(80.,-120.),kr='ruhe',yaw=.7,px=.8,py=.9,nod=.6,lid=(-.1,-.1),mouth='zu',brow=6.)),(20,dict(pel=(-20.,-90.),chest=(10.,-186.),head=(44.,-262.),fl=(-90.,0.,.5),fr=(60.,0.,0.),hl=(-40.,-60.),hr=(80.,-120.),kr='ruhe',yaw=.7,px=.8,py=.9,nod=.5,lid=(-.2,-.2),mouth='o',brow=10.),3,'snap'),(28,dict(pel=(-20.,-90.),chest=(10.,-186.),head=(44.,-258.),fl=(-90.,0.,.5),fr=(60.,0.,0.),hl=(-40.,-60.),hr=(80.,-120.),kr='ruhe',yaw=.7,px=.8,py=.9,nod=.6,lid=(.3,.3),mouth='smile',brow=4.),6,'soft'),(44,dict(pel=(-20.,-90.),chest=(14.,-180.),head=(50.,-250.),fl=(-90.,0.,.5),fr=(60.,0.,0.),hl=(-40.,-60.),hr=(150.,-24.),kr='flach',ar=.05,br=-1,yaw=.7,px=.8,py=.9,nod=.6,lid=(.3,.3),mouth='smile',brow=6.),6,'soft')],x=700.,y=YG+80,sc=1.25)
    def go(c):
        KZ(c,1.36+.12*sm(0,76,t),900,760);strasse(c,900.,.9,t,su=1.);laterne(c,1240,YG+20,.16,1.2,1.,.45,None);Pic(c).fill(ell(1130,YG+90,560,70),'#FFD98A',.22);w=A.welt(t,(150+34,-24));fx,fy=(1130,YG+84) if hop<=0 else (lerp(1130,w[0]+16,hop),lerp(YG+84,w[1]-6,hop)-90*sin(pi*hop))
        boden(c,1130,YG+88,lambda c:(c.scale(-.17,.17),kroete(c,dict())),2.2,.4,'#0A0E30',.6) if hop<=0 else None
        for a in(620,): c.save();c.translate(430,YG+60);c.scale(1.2,1.2);katze(c,dict(lid=.1 if t%40>3 else 1.,px=.8,py=.4,tilt=.10),t,.45,None);c.restore()
        A.draw(c,t,.35,'#FFD98A',(-6.,-3.),hell=.4);c.save();c.translate(fx,fy);c.scale(-.17,.17);kroete(c,dict(glut=.9*h,sack=.15+.9*h,sq=1+.14*h,dy=-60*h,lid=(.35,.35) if h<.1 else (-.1,-.1),px=.5,py=-.4,ang=.0),t,.25,None,lw=16.);c.restore()
        for a in hik: 0<=t-a-2<9 and [Pic(c).line([polar((1130,YG+20),b,50+(t-a-2)*7),polar((1130,YG+20),b,70+(t-a-2)*10)],6.*(1-(t-a-2)/9.)+1,'#FFE08A',(.8,.2),sm=False) for b in(-2.4,-1.9,-1.3,-.8)]
    return board(go)
# ================================================================== 33  home (0-132)
def g3(t):
    lauf_=lambda t,per=24.:(lambda p,f:dict(pel=(0.,-212.-7*abs(sin(p))),chest=(8.,-320.-7*abs(sin(p))),head=(18.,-400.-8*abs(sin(p))),fl=f(p),fr=f(p+pi),hl=(-20.+52*sin(p),-216.-10*abs(sin(p))),hr=(24.-52*sin(p),-216.-10*abs(sin(p))),bl=1,br=1,yaw=.6,px=.5,lid=(.3,.3),mouth='pfeif' if 0 else 'smile'))(2*pi*t/per,lambda a:(52*cos(a),-max(0.,30*sin(a)),-.5*max(0,sin(a))+.3*max(0,cos(a))))
    if t<58:
        X=5200+t*9.;LA=[(5200+260,.2),(5200+980,-.35),(5200+1700,.1),(5200+2400,.4)]
        A=Kerl([(0,lauf_)],x=880.,y=YG+100,sc=1.0)
        def go(c):
            KZ(c,1.12,960,640);strasse(c,X,.9,t,su=1.);[laterne(c,x-X,YG+10,a,1.1,1.,.45,None) for x,a in LA];q={a:b for a,b in A.pre(t).items() if a[0]!='_'}
            for x,a in LA:                                       # every lamp turns it round
                d=(880-(x-X));w=max(0.,1-abs(d)/760.)
                if w>.04: s_=max(-3.2,min(3.2,-d/150.));boden(c,880,YG+100,lambda c:(kerl(c,q),[Pic(c).fill(p,TU) for p in(tube([(-4,-470),(-44,-600),(-50,-720)],[14,21,9]),tube([(40,-476),(88,-604),(112,-720)],[14,21,9]))],c.save(),c.translate(-46,-344),c.scale(.5,.5),kroete(c,dict()),c.restore()),s_*-1. if 0 else -s_,-.30 if 0 else .34,'#0A0E30',.75*min(1.,w*1.6),aug=(24,-408,dict(s=2.2,sl=.2,lid=.2)))
            A.draw(c,t,.35,'#FFD98A',(-6.,-3.),hell=.4,vorn=lambda G,q,o:(c.save(),c.translate(q['chest'][0]-46,q['chest'][1]-22),c.scale(.15,.15),kroete(c,dict(lid=(.35,.35),px=.5,sq=1+.05*sin(t*.5)),t,.25,None,lw=16.),c.restore()))
        return board(go)
    T=t-58;zu=T>=44;z=EASE['in'](lin(38,42,T)) if T<44 else 0.;A=Kerl([(0,lambda t:lauf_(t+10)),(18,dict(yaw=.7,px=.8,py=-.2,lid=(.2,.2),mouth='smile')),(34,dict(yaw=-.4,px=-.8,py=.2,lid=(-.1,-.1),mouth='zu',brow=8.),4,'snap')],x=lambda t:lerp(320,620,min(1.,t/18.)),y=YG+70,sc=.80)
    def go(c):                                                   # a wall, a lamp, and everybody as big as they feel
        KZ(c,1.0,960,540);n=1.;wand(c,1.,1. if not zu else 0.,t)
        if not zu:
            Pic(c).fill(ell(640,560,1300,860),'#FFD98A',.22);q={a:b for a,b in A.pre(T).items() if a[0]!='_'};x=lerp(760,1240,min(1.,T/18.));c.save();c.translate(x,YG+20);c.scale(1.75,1.75);silh(c,lambda c:(kerl(c,q),[Pic(c).fill(p,TU) for p in(tube([(-4,-470),(-44+6*sin(T*.3),-600),(-50+12*sin(T*.3),-720)],[14,21,9]),tube([(40,-476),(88+6*sin(T*.3),-604),(112+12*sin(T*.3),-720)],[14,21,9]))]),'#241040',.96);augen(c,24,-408,1.4,.1,.15 if T<34 else -.1,froh=1 if 20<=T<32 else 0);c.restore()
            c.save();c.translate(x+430,YG+20);c.scale(1.1,1.1);silh(c,lambda c:kroete(c,dict(maul=.6 if T>=36 else 0.,lid=(1.,1.)),T),'#241040',.96,(-900,-900,900,200));T>=22 and augen(c,190,-520,3.2,.5,1-U('pop',22,28,T));c.restore()
        laterne(c,170,YG+10,.10,1.25,0. if zu else 1.,.9 if zu else .4,None);p=A.welt(T,(-46,-352))
        gl_=U('pop',46,54,T)*(1+.12*sin(T*.5)) if zu else 0.
        if zu: Pic(c).fill(R4(0,0,1920,1080),'#05071E',.42);[Pic(c).fill(ell(p[0]-10,p[1]+10,k*gl_,k*.94*gl_),f_,a_) for k,f_,a_ in((330,'#FF7E5E',.10),(220,'#FF7E5E',.16),(130,'#FF9A4A',.26)) if gl_>.05]
        A.draw(c,T,.92-.55*min(1.,gl_) if zu else .25,('#FFB45E' if gl_>.3 else None) if zu else '#FFE0A0',(6.,-2.),hell=.35*min(1.,gl_) if zu else .6,vorn=lambda G,q,o:(c.save(),c.translate(q['chest'][0]-46,q['chest'][1]-22),c.scale(-.16,.16),kroete(c,dict(lid=(.35,.35) if T<34 else (-.05,-.05) if not zu else (.6,.6),px=.8,maul=.9 if 36<=T<44 else 0.,glut=1. if zu else 0.,sack=.9*U('pop',44,50,T) if zu else .15),t,.25 if not zu else .3,None,lw=16.),c.restore()))
        if z>0: o=(p[0]-40,p[1]-30);e=(lerp(o[0],180,z),lerp(o[1],YG-490,z));G=Ab(c,4.,.2);G.group([(tube([o,((o[0]+e[0])/2,(o[1]+e[1])/2-20),e],[9,8,9]),'#F25A78'),(ell(e[0],e[1],15,13),'#F25A78')])
        if zu: T<62 and augen(c,1300,340,3.0,-.1 if T<54 else .3,.55 if T<56 else 1.-.0*T);T>=66 and Pic(c).fill(R4(-10,-10,1940,1100),'#05071E',sm(66,73,T))
    return board(go,'#141A48')
SZ=[(a1,88),(a2,34),(b1,34),(b2,58),(b3,47),(b4,52),(b5,46),(b6,44),(b7,42),(c1,40),(c2,28),(c3,58),(c4,36),(c5,58),(c6,64),(d1,62),(d2,40),(d3,52),(d4,49),(d5,66),(d6,22),(d7,68),(e1,72),(e2,60),(e3,62),(e4,78),(f1,79),(f2,24),(f3,85),(f4,66),(g1,82),(g2,76),(g3,132)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}lang_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'lang.txt','w').write(''.join(f"file 'lang_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'lang.txt','-c','copy',OUT+'lang.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(AB[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
