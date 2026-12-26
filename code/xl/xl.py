"""xl.py: "Extra large". python3 xl.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/xl.mp4
Hundredth floor, and it has to get there hot. Everybody's running down the stairs. She's got her headphones on"""
from turm import *
OUT='/home/claude/test/';ABR=(-6.,3.)
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.26),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def staub(c,x,y,u,r=40.,cl='#D9CBEA',cd='#9A86BE',seed=1):
    if not 0<u<1: return
    G=Pic(c,3.);R=random.Random(seed);P=[(x+sg*r*(a+1.6*u),y-r*b*(.5+u)) for sg in(-1,1) for a,b in((.3,.25),(.9,.5),(1.5,.2))];G.group([(ell(p[0],p[1],r*(1-u)*R.uniform(.5,.85),r*(1-u)*R.uniform(.45,.75)),cl) for p in P],[(R4(x-6*r,y-r*.12,12*r,r),cd)])
def klatsch(c,x,y,d,r=90.,n=9,cl='#FFFFFF',w=10.):
    if 0<=d<7: G=Pic(c);[G.line([polar((x,y),a,r*(.5+.16*d)),polar((x,y),a,r*(.85+.28*d))],w*(1-d/7.)+1.5,cl,(.9,.3),sm=False) for a in [i*2*pi/n+.2 for i in range(n)]]
def funkel(c,x,y,d,s=40.,n=12):
    if 0<=d<n: k=sin(pi*d/n)*s;Pic(c).fill(poly([(x,y-k),(x+k*.16,y-k*.16),(x+k,y),(x+k*.16,y+k*.16),(x,y+k),(x-k*.16,y+k*.16),(x-k,y),(x-k*.16,y-k*.16)]),'#FFFFFF')
def striche(c,t,a=0.,n=14,cl='#FFF3E0',al=.5,v=170,seed=0):
    G=Pic(c);c.save();c.translate(960,540);c.rotate(math.degrees(a))
    for i in range(n): R=random.Random(i+seed);y=R.uniform(-560,560);x=(R.uniform(0,2600)-t*v*R.uniform(.8,1.3))%2800-1500;l=R.uniform(240,560);G.line([(x,y),(x+l,y)],R.uniform(4,10),cl,(.1,.8),al,sm=False)
    c.restore()
def dunkel(c,a): c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),TK,a)
def silh(c,f,cl,a=1.):
    k=skia.Paint();k.setColorFilter(skia.ColorFilters.Blend(col(cl),skia.BlendMode.kSrcIn));k.setAlphaf(a);c.saveLayer(None,k);f();c.restore()
# ------------------------------------------------------------------ how she gets about
def b2(h,Z,d=1): k,e,_=ik(h,Z,96,100,-d,1.1);return (k,lin2(k,Z,.5),Z)
HOCH=dict(ar=((78.,-338.),(100.,-430.)),pr='flach',wr=-1.45)                # the box, up on her fingertips
LK=[((58.,-130.),(82.,-40.),-.35),((38.,-114.),(10.,-18.),0.),((-8.,-106.),(-76.,-36.),.75),((-34.,-120.),(-134.,-120.),1.7),((36.,-134.),(-42.,-112.),1.1),((82.,-178.),(52.,-98.),.3)]
def renn(ph,**k):
    """ph: 1 is two steps. six drawings, and round again"""
    def bein(u): u=(u%1.)*6;i=int(u);f=u-i;a,b=LK[i],LK[(i+1)%6];K=lin2(a[0],b[0],f);Z=lin2(a[1],b[1],f);return (K,lin2(K,Z,.5),Z),lerp(a[2],b[2],f)
    b=sin(ph*4*pi-.6);s=sin(ph*2*pi);l,fl=bein(ph+.5);r_,fr=bein(ph);dy=-10-13*b;P=lambda p:(p[0],p[1]+dy);q=dict(sp=((-4.,-206.+dy),(10.,-248.+dy),(30.,-300.+dy),(42.,-334.+dy)),hd=(60.,-388.+dy+3*b),ti=.05,ya=.8,ll=tuple(P(p) for p in l),lr=tuple(P(p) for p in r_),fl=fl,fr=fr,al=((-26.-20*s,-262.+dy),(-20.-56*s,-206.+dy-26*abs(s))),pl='faust',wl=1.4-.8*s,ar=((104.,-336.+dy*.5),(128.,-424.+dy*.2)),pr='flach',wr=-1.4,haar=.8,lid=(.15,.15),mu='gerade');return {**q,**k}
def geh(ph,**k):
    o={}
    for n,p in(('lr',0.),('ll',.5)):
        u=(ph+p)%1.
        if u<.55: v=u/.55;x=lerp(66,-62,v);y=0.;a=-.35*max(0,1-v/.14)+.5*max(0,(v-.8)/.2)
        else: v=(u-.55)/.45;x=lerp(-62,66,v*v*(3-2*v));y=-34*sin(pi*v);a=.5*(1-v)-.35*v
        o[n]=(x,y-18-10*max(0,a),a)
    b=abs(sin(ph*2*pi));s=sin(ph*2*pi+.4);h=(0.,-202.-6*b);q=dict(sp=(h,(2.,-246.-6*b),(4.+2*s,-302.-6*b),(6.,-338.-6*b)),hd=(14.,-394.-5*b),ll=b2(add(h,(-13,6)),o['ll'][:2]),lr=b2(add(h,(14,6)),o['lr'][:2]),fl=o['ll'][2],fr=o['lr'][2],al=((-48.-12*s,-264.),(-34.-40*s,-204.-8*abs(s))),wl=1.6-.4*s,**HOCH,ya=.7);return {**q,**k}
def bring(c,S,t,kd=1.,hand='ar',s=.92,off=(0.,-20.),kart=True,hinten=False,vor=None,rand=MO,**k):
    """her, and what she brings. it's always level"""
    q=S.at(t);w=tuple(q[hand][-1]);p=S.welt(t,add(w,off));z=float(S.sc(t))*s
    hinten and kart and karton(c,p[0],p[1],t,z,k=kd,rand=rand);S.draw(c,t,vor=vor,rand=rand,**k);not hinten and kart and karton(c,p[0],p[1],t,z,k=kd,rand=rand);return p
def brett(c,x,y,a=0.,s=1.,t=0):
    G=Pn(c,4.6);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);[(G.group([(ell(u,-10,12,12),'#F8C43A')],[(ell(u-3,-7,8,8),'#C2802A')],lw=4.),Pic(c).line([polar((u,-10),t*.9,8),polar((u,-10),t*.9+pi,8)],2.4,TK,(1,1),sm=False)) for u in(-62,62)];G.group([(tube([(-118,-44),(-92,-28),(0,-25),(92,-28),(118,-44)],[7,8,8,8,7]),KO)],[(tube([(-118,-38),(-92,-22),(0,-19),(92,-22),(118,-38)],[4]*5),KOD)]);c.restore()
def kopf_h(c,q,s=1.,t=0,rand=MO):
    """the back of her head"""
    q={**M0,**q}
    G=Pn(c,4.6,rand,(5.,4.));c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));b=2*sin(t*.2);G.group([(blob([(-50,-42),(-86,-30),(-94,0),(-104,26),(-84,52),(-50,72+b),(0,80+b),(50,72+b),(84,52),(104,26),(94,0),(86,-30),(50,-42)]),HR)],[(blob([(-120,-60,0),(-30,-60,0),(-50,10),(-20,100,0),(-120,100,0)]),HRD)]+[(tube([(x,y),(x+10*sg,y+9),(x+2*sg,y+22)],[3.6,4.,2.]),HRL) for x,y,sg in((-60,6,1),(-30,34,1),(10,20,-1),(46,40,-1),(70,8,-1),(0,54,1))]);G.group([(blob([(-54,-24,0),(-56,-60),(-30,-94),(4,-100),(38,-94),(58,-60),(56,-24,0),(0,-10)]),CAP)],[(blob([(-90,-110,0),(-14,-110,0),(-30,-60),(-20,0,0),(-90,0,0)]),CAPD),(tube([(-20,-18),(0,-34),(22,-18)],[2.,2.4,2.]),TK)]);G.group([(tube([(-64,-8),(-64,-56),(-32,-98),(4,-108),(40,-98),(66,-56),(66,-8)],[5.5]*7),IN)],lw=3.8);[G.group([(rrect(sg*64-15,-27,30,54,13),KO)],[(rrect(sg*64-15,-27,13,54,6),KOD)],lw=4.2) for sg in(-1,1)];c.restore()
# ================================================================== 1  on her way (0-124)
def a1(t):
    v=17.;KR=1330.;x=lambda t:120.+v*t
    def y(t): u=(x(t)-KR)/330.;return GY+128.+(34*(1-u*u) if abs(u)<1 else 0.)
    nick=lambda t:7*abs(sin(pi*t/12.))
    fahr=lambda t:dict(sp=((-6.,-176.+nick(t)*.6),(0.,-218.+nick(t)*.7),(6.,-274.+nick(t)),(12.,-310.+nick(t))),hd=(20.,-364.+nick(t)*1.6),ti=.05*sin(pi*t/12.),ya=.75,no=.2*abs(sin(pi*t/12.)),ll=((-52.,-120.),(-66.,-70.),(-56.,-22.)),lr=((48.,-122.),(66.,-72.),(58.,-22.)),fl=0.,fr=0.,al=((-60.,-240.),(-34.,-190.)),pl='faust',wl=.6,ar=((76.,-300.),(98.,-390.)),pr='flach',wr=-1.45,lid=(.35,.35) if (t//12)%2 else (1.,1.),mu='schief',haar=.55,blase=0. if t<84 else lin(84,104,t)*1.1 if t<106 else 0.)
    S=Mi([(0,fahr),(48,lambda t:dict(fahr(t),al=((-60.,-230.),(-40.,-176.)),wl=1.2,pl='zeig',lid=(1.,1.),mu='smile'),5,'soft'),(66,fahr,5,'soft')],x=x,y=lambda t:y(t)-22,sc=1.12)
    def go(c):
        X=x(t)+lerp(330,120,sm(0,60,t));sh=ruckeln(t,106,s=0.);KZ(c,1.16,X+sh[0],640+sh[1]);strasse(c,X,t);abdruck(c,KR,GY+134,1.02);auto(c,2030,GY+150,1.05,'#3F78B8',platt=.82,a=0.);auto(c,520,GY+66,.98,'#E8453C',a=9.,fl=-1);R=random.Random(4)
        for i in range(9): px=1500+i*330+R.uniform(-90,90)-t*(15+R.uniform(0,6));rennt(c,px,GY+52,.96,t,i,-1)
        a=atan2(y(t+1)-y(t-1),x(t+1)-x(t-1));brett(c,x(t),y(t),a,1.12,t);bring(c,S,t);t%4<3 and abs((x(t)-KR)/330.)<1.1 and klatsch(c,x(t)-70,y(t),t%4,30.,4,w=5.)
        for i in range(8): px=1900+i*430+R.uniform(-120,120)-t*(22+R.uniform(0,8));rennt(c,px,GY+300,1.5,t,i+3,-1)
        if 106<=t<112: k=S.welt(t,(66,-326));klatsch(c,k[0],k[1],t-106,30.,8,'#F78FC0',7.)
        [Pic(c).line([(x(t)-190-i*46-t%3*12,y(t)-70-i*70),(x(t)-300-i*60-t%3*12,y(t)-70-i*70)],6.,'#FFF3E0',(1,.1),.45,sm=False) for i in range(4)]
    return board(go)
# ================================================================== 2  up there (0-112)
def handy(c,x,y,s,t=0,bild='turm',daumen=0.):
    """no words: a picture says what one wants, and where"""
    G=Pn(c,5.,'#BFE0FF',(5.,4.));c.save();c.translate(x,y);c.scale(s,s);G.group([(tube([(60,330),(40,200),(30,120)],[78,70,60]),JA)],[(tube([(20,340),(6,210)],[52,46]),JAD)]);G.group([(blob([(-128,-40),(-150,60),(-110,150),(20,190),(120,150),(150,40),(130,-60),(0,-90)]),SK)],[(blob([(-180,60,0),(-60,90),(0,240,0),(-180,240,0)]),SKD)]);G.group([(rrect(-118,-250,236,400,26),IN)]);S_=rrect(-100,-226,200,340,10)
    def in_():
        g=Pic(c);g.fill(S_,'#2A9C96');g.fill(R4(-100,-226,200,54),'#FFF3DC');g.fill(ell(-66,-199,18,18),PKR);g.fill(poly([(-76,-206),(-56,-206),(-66,-188)]),'#F8C43A')
        if bild=='turm':
            g.fill(R4(-100,60,200,60),'#1F7D82');[g.fill(R4(u,60-h,34,h),'#23868A') for u,h in((-96,70),(-58,110),(30,96),(66,60))];G.group([(R4(-26,-20,52,84),'#E6EAFB'),(R4(-19,-80,38,64),'#E6EAFB'),(R4(-11,-124,22,48),'#E6EAFB')],lw=4.);p=abs(sin(t*.22))*12;G.group([(blob([(0,-128-p,0),(-24,-158-p),(0,-184-p),(24,-158-p)]),PKR)],[(ell(0,-160-p,9,9),'#FFFFFF')],lw=4.)
        else:
            g.fill(R4(-100,10,200,120),'#2F5FB0');[g.line([(-100+i*66,20+j*30),(-80+i*66,12+j*30),(-56+i*66,20+j*30)],4.,'#6F9CE0') for i in range(3) for j in range(3)];G.group([(tube([(-30,60),(-36,0),(-10,-50),(-34,-96),(0,-112),(20,-92)],[26,24,21,17,12,6]),'#E86FA0')],[(tube([(-42,60),(-48,0),(-22,-50)],[14,13,10]),'#A8447A')],lw=4.);[G.group([(ell(-30+(i%2)*10,40-i*32,7,6),'#FFD9E8')],lw=2.4) for i in range(4)];p=abs(sin(t*.22))*12;stueck(c,52,-96-p,.62,.1*sin(t*.3))
    G.clip(S_,in_);[G.group([(tube([(-150+i*3,-6+i*46),(-128,-16+i*46),(-92,-10+i*46)],[23,24,19]),SK)],[(tube([(-154+i*3,4+i*46),(-128,-4+i*46)],[13,13]),SKD)]) for i in range(3)];dx,dy=lerp(86,20,daumen),lerp(60,20,daumen);G.group([(tube([(140,90),(120,30),(dx,dy)],[32,29,22]),SK)],[(tube([(150,100),(132,40),(dx+8,dy+8)],[18,16,10]),SKD)]);c.restore()
def a2(t):
    if 58<=t<84: return board(lambda c:(himmel(c,t,.15,1000),handy(c,960,560,2.0+.004*(t-58),t,'turm',sin(pi*lin(74,79,t)))))
    if t>=84:
        T=t-84;S=Mi([(0,dict(HOCH,py=-.9,px=.2,ya=.35,lid=(.1,.1),mu='o',J=.7)),(9,dict(HOCH,py=0.,px=.0,ya=.1,lid=(.5,.5),mu='schief',ti=.09,br_=5.),4,'pop'),(16,lambda t:dict(HOCH,py=0.,ya=.35,lid=(.45,.45),blase=1.15*EASE['soft'](lin(16,25,t))),3,'soft')],x=900.,y=1600.,sc=2.6)
        return board(lambda c:(himmel(c,t,.15,1000),wolken(c,t*.6,760),bring(c,S,T)))
    u=EASE['soft'](lin(6,52,t));bk=dict(ar=((92.,-300.),(118.,-384.)),pr='flach',wr=-1.45,ya=0.,al=((-62.,-268.),(-54.,-204.)))
    def go(c):
        himmel(c,t,.15,1500-700*u);K=Kam((3.5,1.4,-34.),(0.,lerp(26.,262.,u),0.),lerp(820.,980.,u),rolle=lerp(.0,.05,u));turm3(c,K,t);p=K.p((0,TOP+12,0));m=K.mass((0,TOP,0))
        if u>.3:                                                 # there's something. one can't quite see what
            s=m*.028;silh(c,lambda:affe_ruecken(c,p[0],p[1]+m*10,s,t),'#3A2A62');[heli(c,p[0]+cos(t*.07+i*2.1)*230,p[1]+30+sin(t*.07+i*2.1)*66+i*22,.30,t+i*5,1 if sin(t*.07+i*2.1)<0 else -1) for i in range(3)];(t//5)%5==0 and stern_(c,p[0]+60*sin(t),p[1]+40,26.)
        # her, from behind, looking up
        c.save();yy=lerp(1330,1590,u);c.translate(420,yy);c.scale(1.9,1.9);q=dict(bk,hd=(lerp(4,-6,u),-398.+10*u),ti=-.10*u,hinter=1);mika(c,q,t,vor=lambda G,q,out:kopf_h(c,q,1.,t));w=bk['ar'][1];karton(c,w[0],w[1]-20,t,.92);c.restore()
    return board(go)
def stern_(c,x,y,r,a=.3,n=8,cl='#FFFFFF',cd='#FFD93B'):
    P=[polar((x,y),a+i*pi/n,r*(1. if i%2==0 else .46)) for i in range(2*n)];Pic(c).fill(poly(P),cd);Pic(c).fill(poly([polar((x,y),a+i*pi/n,r*.6*(1. if i%2==0 else .46)) for i in range(2*n)]),cl)
# ================================================================== 3  the lift (0-138)
LX,LW=1080.,190.
def foyer(c,t,auf=0.,innen=None,zeig=0.,schacht=False):
    G=Pic(c,4.8);G.fill(R4(-600,-300,3200,1400),'#8A5C94');[G.fill(R4(-600+i*240,-300,120,1400),'#7E5088') for i in range(14)];G.group([(R4(-600,-300,3200,330),'#5E4480')],lw=0);G.group([(R4(-600,GY,3200,500),'#C08A9A')],[(R4(-600,GY,3200,14),'#E6B6BE')]+[(poly([(k*260-700,GY+14),(k*260-690,GY+14),(k*260-900,GY+500),(k*260-920,GY+500)]),'#A87088') for k in range(16)],lw=4.4)
    # behind the doors
    M=R4(LX-LW,330,2*LW,GY-330);G.fill(M,DUNK if schacht else '#FFE3A8');G.clip(M,lambda:(None if schacht else (G.fill(R4(LX-LW,330,2*LW,60),'#F2C27A'),[G.line([(LX-LW+i*76,390),(LX-LW+i*76,GY)],4.,'#E0A860',(1,1),sm=False) for i in range(6)]),innen and innen()))
    for sg in(-1,1): d=auf*LW*.94;x0=LX if sg>0 else LX-LW;x=x0+sg*d;c.save();c.clipRect(skia.Rect.MakeLTRB(LX-LW,300,LX+LW,GY));G.group([(R4(x,330,LW,GY-330),'#B9BEE6')],[(R4(x,330,40,GY-330),'#8A90C6'),(poly([(x+90,330),(x+140,330),(x+70,GY),(x+20,GY)]),'#D9DEFA')],lw=4.6);c.restore()
    G.group([(poly([(LX-LW-34,GY),(LX-LW-34,290),(LX+LW+34,290),(LX+LW+34,GY),(LX+LW,GY),(LX+LW,330),(LX-LW,330),(LX-LW,GY)]),'#E9B45E')],[(poly([(LX-LW-34,GY),(LX-LW-34,290),(LX-LW-12,290),(LX-LW-12,GY)]),'#B07A34')],lw=4.8);G.group([(blob([(LX-110,276,0),(LX-104,206),(LX,164),(LX+104,206),(LX+110,276,0)]),'#FFF3DC')],[(ell(LX,272,30,30),'#E9B45E')],lw=4.6);[G.line([polar((LX,272),pi+k*pi/8,88),polar((LX,272),pi+k*pi/8,74)],4.6,TK,(1,1),sm=False) for k in range(1,8)];a=pi+.35+zeig*(pi-.7);G.line([(LX,272),polar((LX,272),a,76)],7.,PKR,(1,.4),sm=False);G.fill(ell(LX,272,10,10),TK)
    G.group([(rrect(LX+LW+66,560,46,84,8),'#E9B45E')],[(ell(LX+LW+89,584,11,11),'#FFF3DC' if auf<=0 else '#FF8A5A'),(ell(LX+LW+89,620,11,11),'#FFF3DC')],lw=4.2)
    # the other way
    G.group([(R4(1560,360,240,GY-360),'#4A3A7A')],[(R4(1560,360,60,GY-360),'#33285A')],lw=4.8);G.group([(R4(1590,240,180,96),'#4F9A8A')],[(poly([(1616,316),(1616,300),(1640,300),(1640,284),(1664,284),(1664,268),(1690,268),(1690,254),(1740,254),(1740,316)]),'#FFF3DC')],lw=4.4)
    G.group([(poly([(300,GY),(310,GY-90),(410,GY-90),(420,GY)]),'#D9774A')],[(R4(290,GY-100,50,110),'#A84E38')]);[G.group([(blob([(360,GY-90,0),(360+u*.5-14,GY-160),(360+u,GY-240+abs(u)*.5,0),(360+u*.5+16,GY-150)]),'#4F9A6E')],[(blob([(360,GY-90,0),(360+u*.5-14,GY-150),(360+u,GY-240+abs(u)*.5,0)]),'#357A56')],lw=4.) for u in(-120,110,-64,60,0)]
def a3(t):
    AUF=30;RAUS=44;WEG=88
    def gesichter():
        w=2*sin(t*2.6)
        for r in range(3):
            for i in range(5): rennt(c_[0],LX-190+i*92+(r%2)*40,GY+130-r*104+w*(-1)**i,1.02,0,i*3+r*5,(-1)**(i+r),ph=.1*i)
    c_=[None];dr=EASE['soft'](lin(RAUS+4,RAUS+26,t))
    warte=lambda t:dict(HOCH,ya=.7,px=.8,py=-.3,lid=(.35,.35),fr=-.35*max(0,sin(t*1.05)),mu='zu')
    S=Mi([(0,warte),(23,dict(HOCH,ya=.7,px=.8,lid=(.1,.1),mu='smile'),4,'soft'),(34,dict(HOCH,ya=.6,px=.9,lid=(-.1,-.1),mu='gerade',br_=4.),3,'pop'),(RAUS+2,lambda t:dict(HOCH,ya=cos((t-RAUS)*.75),px=0.,lid=(.0,.0),mu='o',J=.7,haar=.9*sin((t-RAUS)*.75),al=((-86.,-300.),(-140.,-330.)),pl='offen',wl=-2.8,sp=((0.,-210.),(2.,-254.),(4.,-312.),(6.,-348.)),hd=(12.,-404.)),3,'snap'),(RAUS+28,dict(HOCH,ya=.8,px=.9,lid=(.3,.3),mu='schief',ti=-.05),4,'pop'),(RAUS+34,lambda t:geh((t-RAUS-34)/16.,lid=(.35,.35),mu='schief'),3,'soft'),(WEG+4,dict(HOCH,sp=((-10.,-206.),(-14.,-250.),(-22.,-306.),(-24.,-342.)),hd=(-16.,-398.),lr=((44.,-170.),(66.,-128.),(80.,-90.)),fr=-.1,ya=.8,px=.6,py=.9,lid=(-.1,-.1),mu='o',J=.8,br_=6.,al=((-74.,-290.),(-120.,-300.)),pl='offen',wl=-2.8),2,'snap'),(WEG+15,dict(HOCH,sp=((-4.,-200.),(6.,-242.),(30.,-292.),(46.,-322.)),hd=(70.,-370.),ti=.3,ya=.8,px=.4,py=1.,lid=(.1,.1),mu='gerade'),5,'soft')],x=lambda t:640. if t<RAUS+34 else lerp(640,830,lin(RAUS+34,WEG+4,t)) if t<WEG+4 else 830.,y=GY+70,sc=1.15)
    if WEG+22<=t<WEG+36:                                         # from down there
        T=t-WEG-22
        def go(c):
            K=Kam((.4,0.,.2),(.2,40.,.1),620.,.2);c.clear(col('#1C1840'))
            for i in range(4):
                a,b=EC[i],EC[(i+1)%4]
                for y in np.arange(56,-6,-4.): flaeche(c,K,[(a[0]*2,y,a[1]*2),(b[0]*2,y,b[1]*2),(b[0]*2,y+4,b[1]*2),(a[0]*2,y+4,a[1]*2)],mixc('#5A4A8C',DUNK,(.1,.4,.55,.3)[i]),2.4)
            flaeche(c,K,[(-2,60,-2),(2,60,-2),(2,60,2),(-2,60,2)],'#3A2F66',3.);flaeche(c,K,[(-.8,19.9,1.99),(.9,19.9,1.99),(.9,23.6,1.99),(-.8,23.6,1.99)],'#FFE3A8',3.);p=K.p((0,21.4,1.98));c.save();c.translate(p[0]+4,p[1]+16);c.rotate(180-10);c.scale(.62,.62);mika(c,dict(hd=(0.,-20.),py=1.,ya=0.,lid=(-.1,-.1),mu='o',sp=((0.,120.),(0.,90.),(0.,60.),(0.,30.)),al=((-60.,60.),(-60.,20.)),ar=((60.,60.),(60.,20.)),ll=((-10.,200.),(-10.,220.),(-10.,240.)),lr=((10.,200.),(10.,220.),(10.,240.))),t);c.restore()
            q=K.p((.3,10+18*(1-lin(0,6,T)),.2));strich(c,K,(.0,60,.0),(.5+.4*sin(t*.5),16.,.3),.10,'#2A2440');T>=6 and dunst(c,T-6)
        return board(go)
    def go(c):
        c_[0]=c;sh=ruckeln(t,WEG,WEG+36,s=10.);KZ(c,1.12,960+sh[0]+40*sm(WEG+36,WEG+50,t),610+sh[1]);fall=t>=WEG
        def innen():
            if t<RAUS+2: gesichter()
            elif fall: u=lin(WEG,WEG+5,t);y=u*u*1100;G=Pic(c,4.6);G.group([(R4(LX-LW,330+y,2*LW,GY-330),'#FFE3A8')],[(R4(LX-LW,330+y,2*LW,60),'#F2C27A')]);[G.line([(LX+k*20,300),(LX+k*24+30*sin(t*.9)*(u>=1),330+(y if u<1 else 210+10*k))],6.,'#4A4068',(1,.4)) for k in(-1,1)]
        foyer(c,t,EASE['soft'](lin(AUF,AUF+7,t)),innen,.95-.95*lin(0,26,t),schacht=fall)
        P=[]
        if RAUS<=t<RAUS+44:
            for i in range(15): R=random.Random(i);T=t-RAUS-i*.9;vv=R.uniform(24,36);sg=-1 if i%5!=4 else 1;P.append((GY+40+(i%4)*46,LX+R.uniform(-120,120)+sg*max(0,T)*vv,i,sg,T))
        for y,x,i,sg,T in sorted(P):
            if y<GY+80 and T>0: rennt(c,x,y,1.1,t,i,sg)
        bring(c,S,t,hinten=False)
        for y,x,i,sg,T in sorted(P):
            if y>=GY+80 and T>0: rennt(c,x,y,1.2,t,i,sg)
        t>=WEG+36 and [rennt(c,1690-max(0,(t-WEG-36)*20+20-i*150),GY+30+i*30,1.1,t,i+2,-1) for i in range(5) if (t-WEG-36)*20+20-i*150>0];klatsch(c,LX,420,t-WEG,120.,9) if t<WEG+6 else None
        RAUS<=t<RAUS+3 and striche(c,t,pi,18)
    return board(go)
def dunst(c,T):
    u=lin(0,8,T);G=Pic(c);[G.fill(ell(960+R.uniform(-900,900)*u,1080-R.uniform(0,300)*u,R.uniform(140,300)*u,R.uniform(140,260)*u),('#B99AC0','#8E74A8')[i%2],.92) for i in range(12) for R in [random.Random(i)]]
# ================================================================== 4  against the stream (0-214)
def a4(t):
    if t<84:                                                     # from above
        sk=30.6;K=Kam((.35*cos(t*.02),sk*HF/4+4.2-.012*t,.35*sin(t*.02)),(0,0,0),740.,.3+t*.010);kl=t>=34;ss=lambda t:18.+(t*.055 if t<26 else 26*.055-(t-26)*.09) if t<34 else 18.7+((t-34)**1.5)*.034
        def wer(k,vorn):
            L=[]
            if not vorn:
                for i in range(34):
                    s=6.+i*1.03+(i%3)*.3-t*(.055+.012*(i%4));r=M_+.42*((i*7)%5-2)/2.
                    if int(math.floor(s))==k: L.append((s,r,'leute',i))
            if (not vorn)==(not kl) and int(math.floor(ss(t)))==k: L.append((ss(t),M_-.3 if not kl else A_+.02,'mika',0))
            for s,r,w,i in sorted(L):
                P=pfad(s,r);y=P[1]+(1.5 if w=='leute' or not kl else 2.1);p=K.p((P[0],y,P[2]));m=K.mass((P[0],y,P[2]));q=pfad(s+(.12 if w=='mika' else -.12),r);p2=K.p((q[0],y,q[2]));von_oben(c_[0],p[0],p[1],m*.0092,atan2(p2[1]-p[1],p2[0]-p[0]),t,i,w)
        c_=[None]
        def go(c): c_[0]=c;c.clear(col('#141230'));treppe(c,K,3,sk,t,wer);kl and striche(c,t,.3,0)
        return board(go)
    if t<154:                                                    # from the side: the banister's free
        T=t-84;ST=-.52;X=300+T*19.;h=lambda x:-tan_*x;tan_=math.tan(.52);j=[(16,28),(38,50),(56,68)]
        def sp(t):
            for a,b in j:
                if a<=t<b: return sin(pi*lin(a,b,t))
            return 0.
        SPR=dict(sp=((0.,-222.),(12.,-264.),(28.,-318.),(40.,-354.)),hd=(56.,-408.),ti=.02,ya=.8,al=((-50.,-330.),(-104.,-360.)),pl='offen',wl=-2.6,ar=((104.,-352.),(128.,-440.)),pr='flach',wr=-1.4,ll=((-70.,-196.),(-126.,-176.),(-178.,-162.)),fl=.4,lr=((82.,-220.),(126.,-190.),(168.,-170.)),fr=-.2,haar=.7,hy=-1.,mu='grins',lid=(.1,.1))
        HOCKS=dict(sp=((-10.,-240.),(-14.,-284.),(2.,-334.),(16.,-366.)),hd=(34.,-418.),ti=.06,ya=.8,al=((-50.,-300.),(-70.,-250.)),pl='faust',wl=2.,ar=((92.,-370.),(116.,-456.)),pr='flach',wr=-1.4,ll=((40.,-250.),(-6.,-200.),(20.,-164.)),fl=.2,lr=((64.,-246.),(20.,-190.),(50.,-156.)),fr=.1,haar=.5,hy=-1.,mu='schief',lid=(.3,.3))
        S=Mi([(0,lambda t:renn(t/9.,mu='schief',lid=(.3,.3))),(16,SPR,3,'snap'),(28,lambda t:renn(t/9.,mu='schief',lid=(.3,.3)),3,'soft'),(38,HOCKS,3,'snap'),(50,lambda t:renn(t/9.,mu='schief',lid=(.3,.3)),3,'soft'),(56,lambda t:dreh(dict(HOCKS,ar=((92.,-370.),(116.,-456.))),2*pi*lin(56,68,t),(10.,-270.)),2,'snap'),(68,lambda t:renn(t/9.,mu='grins'),3,'soft')],x=lambda t:300+t*19.,y=lambda t:h(300+t*19.)-128-140*sp(t),sc=1.05,zwei=1 if 54<=T<70 else 2)
        def go(c):
            cx=X+90;cy=h(X)-300;KZ(c,1.10,cx,cy+10-60*sp(T));G=Pic(c,4.6);G.fill(R4(cx-1200,cy-1000,2400,2200),'#6E64B4');[G.fill(R4(k*340,cy-1000,14,2200),'#5F56A2') for k in range(int((cx-1200)//340),int((cx+1300)//340)+1)]
            for k in range(int((cx-1200)//680),int((cx+1300)//680)+1): x0=k*680+120;y0=h(x0)-760;G.group([(R4(x0,y0,150,230),'#F2A07A')],[(R4(x0,y0,150,90),'#C9709A'),(R4(x0,y0+150,150,80),'#FFC98A')],lw=4.4);G.line([(x0+75,y0),(x0+75,y0+230)],5.,TK,(1,1),sm=False);G.group([(R4(x0-12,y0+230,174,16),'#D9DEFA')],lw=4.)
            x0,x1=cx-1300,cx+1300;st=74;[G.fill(poly([(i*st,h(i*st)+0),(i*st+st+2,h(i*st)+0),(i*st+st+2,h(i*st)+700),(i*st,h(i*st)+700)]),'#C99AA8') for i in range(int(x0//st),int(x1//st)+1)];[(G.line([(i*st,h(i*st)),(i*st+st,h(i*st))],4.6,TK,(1,1),sm=False),G.line([(i*st+st,h(i*st)),(i*st+st,h(i*st+st))],4.6,TK,(1,1),sm=False)) for i in range(int(x0//st),int(x1//st)+1)];G.fill(poly([(x0,h(x0)+60),(x1,h(x1)+60),(x1,h(x1)+900),(x0,h(x0)+900)]),'#8E6A9A')
            for i in range(26): R=random.Random(i);x=1900+i*118+R.uniform(-30,30)-T*(20+R.uniform(0,7));cx-1150<x<cx+1150 and rennt(c,x,h(x)-2,.95,t,i,-1)
            # the banister, and what's on it
            [G.group([(tube([(k*150,h(k*150)+10),(k*150,h(k*150)-116)],[6,6],False),'#4A3A7A')],lw=4.) for k in range(int(x0//150),int(x1//150)+1)];G.group([(tube([(x0,h(x0)-122),(x1,h(x1)-122)],[11,11],False),'#F0A85A')],[(tube([(x0,h(x0)-116),(x1,h(x1)-116)],[6,6],False),'#C9743A')],lw=4.6)
            kx=300+22*19;G2=Pn(c,4.4);G2.group([(R4(kx-60,h(kx)-250,120,96),'#A8584A')],[(R4(kx-60,h(kx)-250,40,96),'#7A3A3A'),(R4(kx-60,h(kx)-212,120,8),'#E9B45E')]);G2.group([(tube([(kx-24,h(kx)-250),(kx-20,h(kx)-272),(kx+20,h(kx)-272),(kx+24,h(kx)-250)],[5]*4),'#7A3A3A')],lw=3.6);katz_(c,300+44*19.,h(300+44*19)-134,t)
            bring(c,S,T);[klatsch(c,300+b*19.,h(300+b*19)-122,T-b,50.,5,w=7.) for a,b in j];striche(c,t,-.52,8,al=.35)
        return board(go)
    # from below: she takes the short way
    T=t-154;Z=[(0,0,0),(1,2,2),(2,4,0),(3,6,2),(4,8,0),(5,10,2),(6,12,0)]
    def wo(T):
        u=T/10.;k=int(u);f=u-k;f=0. if f<.18 else (f-.18)/.82;a=2.+k*5.;y0=4.6+k*4.0;y1=y0+4.0;e=[(-A_,0),(A_,.5),(0,-A_),(.3,A_),(-A_,.2),(A_,-.3),(0,A_)];p,q=e[k%7],e[(k+1)%7];return (lerp(p[0],q[0],f),lerp(y0,y1,f)+2.0*sin(pi*f),lerp(p[1],q[1],f)),f,k
    def go(c):
        c.clear(col('#FFE9B8'));K=None
        def wer(k,vorn):
            if vorn: return
            for i in range(40):
                s=8.+i*2.3+(i%3)*.4-T*.07;r=M_+.5
                if int(math.floor(s))==k: P=pfad(s,A_+.12);p=K.p((P[0],P[1]+1.1,P[2]));m=K.mass((P[0],P[1]+1.,P[2]));c.save();c.translate(*p);c.scale(m*.0052,m*.0052);c.translate(0,230);rennt(c,0,0,1.,t,i,(-1)**i);c.restore()
        P,f,k=wo(T);ky=P[1]-6.4+.03*T;K=Kam((.35*cos(t*.03),ky,.35*sin(t*.03)),(0,ky+40,0),620.,-.5-T*.012);treppe(c,K,max(0,int(ky/HF*4)+1),int(ky/HF*4)+52,t,wer,oben=False);p=K.p(P);m=K.mass(P);sprung=dict(sp=((0.,-222.),(12.,-264.),(28.,-318.),(40.,-354.)),hd=(56.,-408.),ya=.8,al=((-50.,-330.),(-104.,-360.)),pl='offen',wl=-2.6,ar=((104.,-352.),(128.,-440.)),pr='flach',wr=-1.4,ll=((-70.,-196.),(-126.,-176.),(-178.,-162.)),fl=.4,lr=((82.,-220.),(126.,-190.),(168.,-170.)),fr=-.2,haar=.7,mu='grins') if .0<f<.8 else dict(HOCH,sp=((-6.,-160.),(-2.,-200.),(6.,-254.),(12.,-288.)),hd=(24.,-340.),ll=((-50.,-110.),(-66.,-64.),(-44.,-18.)),lr=((54.,-116.),(34.,-60.),(56.,-18.)),ar=((80.,-290.),(104.,-380.)));fl=1 if k%2==0 else -1
        c.save();c.translate(*p);s=m*.0050;c.scale(s*fl,s);c.translate(0,240);mika(c,sprung,t);w=sprung['ar'][1];karton(c,w[0],w[1]-20,t,.92);c.restore();f<.12 and klatsch(c,p[0],p[1]+40,int(f*40),90*s*2,6)
    return board(go)
def katz_(c,x,y,t):
    """somebody else who isn't bothered"""
    G=Pn(c,4.4);cl,cd='#E9E4F6','#A79CCE';w=8*sin(t*.2);G.group([(tube([(x+34,y-10),(x+70,y+26),(x+64,y+66+w)],[10,9,6]),cl)]);G.group([(blob([(x-44,y+6,0),(x-50,y-40),(x-10,y-66),(x+36,y-46),(x+46,y+6,0)]),cl)],[(blob([(x-60,y+20,0),(x-60,y-80,0),(x-20,y-80,0),(x-24,y+20,0)]),cd)]);h=(x-34,y-74);[G.group([(poly([(h[0]+sg*30,h[1]-10),(h[0]+sg*28,h[1]-48),(h[0]+sg*4,h[1]-26)]),cl)],lw=4.) for sg in(-1,1)];G.group([(ell(h[0],h[1],36,30),cl)],[(ell(h[0]-16,h[1]+8,26,26),cd)]);[Pic(c).line([(h[0]+sg*13-7,h[1]-2),(h[0]+sg*13,h[1]+3),(h[0]+sg*13+7,h[1]-2)],3.6,TK,(1,1)) for sg in(-1,1)];Pic(c).fill(ell(h[0],h[1]+9,4,3),'#E88AA8')
# ================================================================== 5  a mirror (0-148)
FW,FHO,FAB=400.,470.,520.
def flur(c,X,t,aussen):
    """a corridor with big windows. aussen(k): what's behind window k"""
    G=Pic(c,4.8);k0=int((X-1300)//FAB);F=lambda k:rrect(k*FAB,190,FW,FHO,26)
    for k in range(k0,k0+6): G.clip(F(k),lambda:aussen(k))
    p=skia.Path();p.addRect(skia.Rect.MakeLTRB(X-1500,-400,X+1500,GY+10));[p.addPath(F(k)) for k in range(k0,k0+6)];p.setFillType(skia.PathFillType.kEvenOdd);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col('#8A7ACB')))
    c.save();c.clipPath(p,True);[G.fill(R4(k*FAB+FW+20,-400,80,1400),'#7A6ABC') for k in range(k0-1,k0+6)];G.fill(R4(X-1500,-400,3000,470),'#6E5EB0');G.fill(R4(X-1500,64,3000,10),'#A89AE2');c.restore()
    for k in range(k0,k0+6):
        x=k*FAB;c.drawPath(F(k),skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=30));c.drawPath(F(k),skia.Paint(AntiAlias=True,Color=col('#E9B45E'),Style=skia.Paint.kStroke_Style,StrokeWidth=20));G.clip(F(k),lambda:[G.fill(poly([(x+a,190),(x+a+w,190),(x+a+w-170,660),(x+a-170,660)]),'#FFFFFF',.10) for a,w in((210,60),(300,24))])
        G.group([(blob([(x+FW+30,90,0),(x+FW+90,90,0),(x+FW+100,130),(x+FW+60,150),(x+FW+20,130)]),'#FFE9A8')],lw=4.4)
    G.group([(R4(X-1500,GY+6,3000,16),'#C9BDF2')],lw=4.);G.fill(R4(X-1500,GY+22,3000,700),'#5A4A9A');[G.fill(poly([(k*130,GY+60),(k*130+60,GY+60),(k*130+20,GY+150),(k*130-40,GY+150)]),'#E8653C',.8) for k in range(int((X-1500)//130),int((X+1500)//130))]
def fellflaeche(c,x0,y0,x1,y1,dx=0.,dy=0.,cl=FE_,cd=FED,cx=FEL):
    G=Pic(c);G.fill(R4(x0,y0,x1-x0,y1-y0),cl);a=74
    for j in range(int((y0-dy)//a)-1,int((y1-dy)//a)+2):
        for i in range(int((x0-dx)//a)-1,int((x1-dx)//a)+2):
            R=random.Random(i*37+j*101);x=i*a+dx+(j%2)*a*.5+R.uniform(-9,9);y=j*a+dy+R.uniform(-9,9);G.line([(x,y),(x+7,y+26),(x-4,y+50)],8.,(cd if R.random()<.72 else cx),(1.,.1))
def grossesauge(c,x,y,s,t,zu=0.,pu=1.,px=0.,traene=0.,spiegel=None):
    """what one takes for a mirror if one's got one's headphones on"""
    G=Pic(c,7.);c.save();c.translate(x,y);c.scale(s,s);G.fill(R4(-900,-700,1800,1500),GE);[G.fill(ell(-300+i*150,-380+abs(i-2)*40,120,60),FE_) for i in range(5)];E=blob([(-360,20,0),(-240,-150),(0,-210),(240,-150),(370,10,0),(230,150),(0,200),(-230,150)]);G.fill(move(E,0,0,0,1.10),GED);G.fill(E,'#FFFDF4')
    def in_():
        G.fill(ell(px,0,180,186),'#B8622A');G.fill(ell(px,20,160,150),'#E8A24A');[G.line([polar((px,0),a,112*pu),polar((px,0),a,168)],6.,'#C9762E',(1,.4),sm=False) for a in np.arange(0,6.28,.24)];P=ell(px,0,118*pu,124*pu);G.fill(P,'#120E2A')
        if spiegel: G.clip(P,spiegel)
        G.fill(ell(px-70,-84,34,40),'#FFFFFF',.95);G.fill(ell(px+60,74,16,18),'#FFFFFF',.7)
        if traene>0: G.fill(blob([(-420,240-120*traene,0),(-200,190-90*traene+8*sin(t*.4)),(60,204-104*traene-8*sin(t*.4)),(420,230-120*traene,0),(420,300,0),(-420,300,0)]),'#BFF0FF',.85)
        if zu>0: yy=-230+zu*330;G.fill(blob([(-500,-400,0),(500,-400,0),(500,yy-30,0),(0,yy+70*(1-zu)+40),(-500,yy-30,0)]),mixc(GE,GED,.4));G.fill(blob([(-500,400,0),(500,400,0),(500,250-zu*130,0),(0,250-zu*130),(-500,250-zu*130,0)]),mixc(GE,GED,.4));G.line([(-400,yy-10),(0,yy+70*(1-zu)+40),(400,yy-10)],14.,TK)
    G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=12.));c.restore()
def b1(t):
    X0=2.*FAB+FW/2;ST=46;WK=112;x=lambda t:X0+190-ST*9.4+min(t,ST)*9.4 if t<WK else X0+190+(t-WK)*9.4;steht=ST<=t<WK
    zu=1. if t<56 else 1-EASE['pop'](lin(56,62,t)) if t<98 else sin(pi*lin(98,106,t)) if t<106 else 0.
    def spiegelbild(c,T):
        q=dict(ya=0.,lid=(.3,.3),mu='gerade',kopfh=1.)
        if T<14: pass
        elif T<26: q.update(ti=.12*sin(T*.9),lid=(.1,.1),mu='zaehne')
        elif T<38: q.update(ti=0.,lid=(.4,.05),mu='schief',br_=5.)
        else: q.update(lid=(.45,.45),blase=1.1*EASE['soft'](lin(38,48,T)) if T<50 else 0.,mu='zu')
        c.save();c.translate(0,250);c.scale(.52,.52);w=(98.,-418.);mika(c,dict(q,**HOCH),t);karton(c,w[0],w[1]-32,t,.92,k=.55);c.restore()
    def go(c):
        X=x(t)-190*(t<ST or t>=WK) if not steht else X0;cx=lerp(X+150,X0,EASE['soft'](lin(30,50,t))) if t<WK else lerp(X0,X+150,EASE['soft'](lin(WK,WK+26,t)));z=1.18+.42*(EASE['soft'](lin(ST+8,ST+22,t))-EASE['soft'](lin(WK-6,WK+8,t)));KZ(c,z,cx,lerp(560,520,(z-1.18)/.42))
        def aussen(k):
            fx=k*FAB+FW/2
            c.save();c.translate(cx-960,0);himmel(c,t,.45,760);wolken(c,cx*.1+t,640,'#D98A9A',.7);wolken(c,cx*.2+t,730,'#E8A89A',.8,2);c.restore()
            if k<=1 and t<60: y=lerp(900,-1500,lin(2,46,t));fellflaeche(c,k*FAB-10,max(180,y),k*FAB+FW+10,min(680,y+1500),0,y)
            if k==1 and 20<=t<52: affe_hand(c,fx+10,lerp(860,420,EASE['pop'](lin(22,32,t)))-max(0,t-40)*70,1.05,'kante')
            if k==2 and t<WK+30: grossesauge(c,fx,420,.72,t,zu,1. if t<70 else lerp(1.,1.22,sm(70,84,t)),0. if t<WK+4 else 60*sm(WK+4,WK+12,t),sm(80,96,t),(lambda:spiegelbild(c,t-ST-6)) if t>=56 else None)
            if k==3 and t>WK-20: y=lerp(-900,500,lin(WK+4,WK+34,t)) if 0 else 0;fellflaeche(c,k*FAB-10,180,k*FAB+FW+10,680,0,t*7.)
            if k==4 and t>WK: affe_hand(c,fx,lerp(-200,520,EASE['pop'](lin(WK+6,WK+16,t))),1.05,'kante')
        flur(c,cx,t,aussen)
        if 88<=t<WK+20: u=(t-88);G=Pic(c);[G.fill(blob([(X0+dx,190+max(0,u*16-dy-90),0),(X0+dx+16,190+max(0,u*16-dy-20)),(X0+dx,190+max(0,u*16-dy)),(X0+dx-16,190+max(0,u*16-dy-20))]),'#BFF0FF',.75) for dx,dy in((-120,0),(-40,130),(60,60),(140,190)) if 20<u*16-dy<460]
        if steht:
            q=dict(HOCH,ya=0.,ar=((92.,-300.),(118.,-384.)),al=((-60.,-268.),(-48.,-204.)));T=t-ST
            if 14<=T-6<26: q.update(al=((-72.,-330.),(-40.,-408.)),pl='griff',wl=-1.)
            q['ti']=.10*sin(T*.9) if 20<=T<32 else 0.;c.save();c.translate(X0+190,GY+126);c.scale(1.08,1.08);mika(c,q,t,vor=lambda G,qq,out:kopf_h(c,q,1.,t));w=q['ar'][1];karton(c,w[0],w[1]-20,t,.92,k=.55);c.restore()
        else:
            S=Mi([(0,lambda t:geh(t/15.,lid=(.5,.5),mu='gerade',ti=.05*sin(t*.4),al=((-40.,-300.),(-20.,-372.)) if 18<=t<36 else geh(t/15.)['al'],pl='griff' if 18<=t<36 else 'ruhe',wl=-1. if 18<=t<36 else 1.5,px=-.2 if t<WK else .5))],x=x,y=GY+96,sc=1.05);bring(c,S,t,.55)
    return board(go)
# ================================================================== 6  a piece is missing (0-134)
def rand_(c,sg,x,y):
    """broken floor. sg: 1 it goes on to the right"""
    P=[(x,y,0),(x+sg*22,y+34),(x-sg*14,y+60,0),(x+sg*34,y+104),(x+sg*6,y+140,0),(x+sg*60,y+230,0)];return P
def b2_(t):
    LK_=700.;RE=1500.;Y=GY-40
    if 24<=t<52:
        T=t-24
        def go(c):
            c.clear(col('#2C3478'));K=Kam((0,238-T*.1,0),(.02,0,.6),820.,.12+.004*T);G=Pic(c)
            for i in range(-5,6): flaeche(c,K,[(i*46-7,0,-300),(i*46+7,0,-300),(i*46+7,0,300),(i*46-7,0,300)],'#3E4694',0);flaeche(c,K,[(-300,0,i*46-7),(300,0,i*46-7),(300,0,i*46+7),(-300,0,i*46+7)],'#3E4694',0)
            for i in range(26): R=random.Random(i);a=R.randrange(-4,5)*46;b=(R.uniform(-240,240)+T*(3 if i%2 else -3));P=(a+3,1,b) if i%3 else (b,1,a+3);p=K.p(P);G.fill(ell(p[0],p[1],4.4,4.4),'#FFE9A8' if i%2 else '#FF7A5A')
            stadt3(c,K,t,.9,5);wolken(c,T*2,260,'#C8B8EE',.30,3,3);wolken(c,T*3,860,'#C8B8EE',.26,4,3)
            G2=Pic(c,6.);G2.group([(poly([(-60,-60),(700,-60),(640,120),(700,230),(610,330),(690,470),(600,560),(676,700),(590,820),(650,960),(600,1140),(-60,1140)]),'#8A7ACB')],[(poly([(k*150-60,-60),(k*150-52,-60),(k*150-52,1140),(k*150-60,1140)]),'#6E5EB0') for k in range(6)]+[(poly([(700,-60),(640,120),(700,230),(610,330),(690,470),(600,560),(676,700),(590,820),(650,960),(600,1140),(570,1140),(620,960),(556,820),(640,700),(566,560),(652,470),(576,330),(664,230),(606,120),(664,-60)]),'#5A4A9A')]);w=.16*sin(T*1.3)*(T<16);von_oben(c,520+6*sin(T*1.3)*(T<16),560,2.5,w,t if T<14 else 14,0,'mika')
            for i in range(4): u=lin(2+i*2,26,T);s=26*(1-u)**2+1.5;u<1 and T>=2+i*2 and G2.group([(poly([polar((760+i*46+20*sin(i*3.),420+i*90+(540-420-i*90)*u*.6),k*1.26+T*.3,s*(1+.3*(k%2))) for k in range(5)]),'#8A7ACB')],lw=3.*(1-u)+.6)
        return board(go)
    TS=74;AB_=84;LA=112                                          # throws, takes off, lands
    x=lambda t:lerp(80,LK_-70,EASE['out'](lin(0,14,t))) if t<24 else lerp(LK_-70,300,sm(54,62,t)) if t<66 else lerp(300,LK_-30,lin(66,AB_,t)) if t<AB_ else lerp(LK_-30,RE+120,lin(AB_,LA,t)) if t<LA else lerp(RE+120,RE+250,EASE['out'](lin(LA,LA+12,t)))
    fl_=lambda t:sin(pi*lin(AB_,LA,t)) if AB_<=t<LA else 0.
    y=lambda t:Y-(150*fl_(t)+60*lin(AB_,LA,t) if t<LA else 60)
    BL=dict(sp=((0.,-190.),(-14.,-234.),(0.,-284.),(18.,-312.)),hd=(44.,-352.),ti=.5,ya=.8,al=((40.,-250.),(66.,-200.)),pl='faust',wl=1.,ar=((60.,-260.),(80.,-206.)),pr='faust',wr=1.2,ll=((50.,-220.),(0.,-190.),(20.,-150.)),fl=.2,lr=((66.,-210.),(16.,-176.),(40.,-138.)),fr=.2,haar=.4,lid=(.2,.2),mu='gerade')
    lee=dict(al=((-60.,-268.),(-44.,-204.)),ar=((66.,-268.),(60.,-204.)),pr='ruhe',wr=1.5)
    S=Mi([(0,lambda t:renn(t/11.)),(10,lambda t:dict(HOCH,sp=((-30.,-190.),(-34.,-232.),(-40.,-286.),(-38.,-320.)),hd=(-26.,-372.),ti=-.12,ya=.8,py=.5,lid=(-.2,-.2),pu=.7,mu='zaehne',br_=8.,ll=((-10.,-110.),(10.,-60.),(30.,-18.)),lr=((40.,-120.),(66.,-70.),(92.,-26.)),fr=-.3,al=((-90.,-290.+40*sin(t*1.6)),(-140.,-300.+90*sin(t*1.6))),pl='offen',wl=-2.6),3,'snap'),(52,dict(HOCH,ya=.8,px=.8,lid=(.35,.35),mu='gerade',br_=0.)),(62,dict(HOCH,ya=.7,px=.6,py=-.6,lid=(.3,.3),blase=.9,sp=((0.,-190.),(0.,-232.),(6.,-288.),(10.,-322.)),hd=(20.,-376.)),4,'soft'),(66,lambda t:renn((t-66)/8.,lid=(.2,.2),mu='zaehne',an=.5),3,'snap'),(TS,lambda t:renn((t-66)/8.,ar=((90.,-380.),(110.,-470.)),wr=-1.3,pr='offen',lid=(.1,.1),py=-.8,mu='o',J=.7),2,'snap'),(AB_,dict(BL,sp=((0.,-240.),(14.,-284.),(28.,-338.),(38.,-374.)),hd=(52.,-428.),ti=-.05,al=((-30.,-390.),(-60.,-450.)),wl=-1.8,ar=((84.,-390.),(110.,-450.)),wr=-1.,ll=((-60.,-210.),(-116.,-190.),(-160.,-170.)),fl=.9,lr=((60.,-250.),(60.,-196.),(86.,-150.))),2,'snap'),(AB_+6,lambda t:dreh(BL,2*pi*lin(AB_+6,LA-4,t),(20.,-250.)),3,'snap'),(LA-3,dict(BL,ti=.05,hd=(30.,-410.),sp=((0.,-210.),(4.,-254.),(10.,-310.),(16.,-344.)),lr=((60.,-150.),(80.,-90.),(96.,-30.)),ll=((30.,-140.),(20.,-80.),(16.,-24.)),al=((-70.,-330.),(-120.,-360.)),pl='offen',wl=-2.4,ar=((90.,-330.),(120.,-400.)),pr='flach',wr=-1.4),2,'snap'),(LA,dict(sp=((-30.,-110.),(-26.,-154.),(-4.,-206.),(10.,-238.)),hd=(30.,-290.),ti=.02,ya=.7,py=-.9,lid=(-.1,-.1),mu='o',J=.6,ll=((-70.,-60.),(-110.,-30.),(-150.,-16.)),fl=.9,lr=((50.,-96.),(40.,-50.),(66.,-18.)),al=((-80.,-220.),(-130.,-230.)),pl='offen',wl=-2.9,ar=((76.,-270.),(100.,-360.)),pr='flach',wr=-1.45),2,'snap'),(LA+10,dict(HOCH,ya=.4,lid=(1.,1.),mu='selig',sp=((-30.,-110.),(-26.,-154.),(-4.,-206.),(10.,-238.)),hd=(26.,-292.),ti=.1,ll=((-70.,-60.),(-110.,-30.),(-150.,-16.)),fl=.9,lr=((50.,-96.),(40.,-50.),(66.,-18.)),al=((-80.,-190.),(-60.,-130.)),pl='faust',wl=1.,ar=((76.,-270.),(100.,-360.))),4,'pop')],x=x,y=y,sc=1.05)
    def go(c):
        sh=ruckeln(t,12,LA,s=9.);cx=lerp(620,560,sm(0,20,t)) if t<64 else lerp(560,1080,sm(72,100,t)) if t<LA else lerp(1080,1480,sm(LA,LA+14,t));z=1.12 if t<72 else lerp(1.12,1.0,sm(72,88,t)) if t<LA else lerp(1.,1.5,sm(LA+2,LA+14,t));himmel(c,t,.55,900);wolken(c,cx*.15+t,720,'#D98A9A',.7);wolken(c,cx*.3+t,830,'#E8A89A',.8,2);KZ(c,z,cx+sh[0],lerp(560,640,(z-1)/.5 if t>=LA else 0)+sh[1]);G=Pic(c,5.)
        # walls left and right, and nothing in between
        for sg,x0 in((-1,LK_),(1,RE)):
            yy=Y if sg<0 else Y-60;far=x0+sg*1400;G.group([(blob([(far,-500,0),(x0-sg*70,-500,0),(x0-sg*10,-380,0),(x0-sg*90,-240),(x0+sg*20,-100,0),(x0-sg*50,60),(x0+sg*40,190,0),(x0-sg*10,360),(x0+sg*60,520,0),(x0+sg*20,yy,0),(far,yy,0)]),'#8A7ACB')],[(blob([(x0-sg*70,-500,0),(x0-sg*10,-380,0),(x0-sg*90,-240),(x0+sg*20,-100,0),(x0-sg*50,60),(x0+sg*40,190,0),(x0-sg*10,360),(x0+sg*60,520,0),(x0+sg*20,yy,0),(x0+sg*70,yy,0),(x0+sg*110,520,0),(x0+sg*40,360),(x0+sg*90,190,0),(x0,60),(x0+sg*70,-100,0),(x0-sg*40,-240),(x0+sg*40,-380,0),(x0-sg*20,-500,0)]),'#C8784E')]+[(R4(min(x0+sg*180,x0+sg*180+sg*240),200,240,300),'#6E5EB0')],lw=5.);G.group([(poly([(far,yy),(x0,yy),(x0+sg*22,yy+30),(x0-sg*14,yy+56),(x0+sg*34,yy+100),(far,yy+100)]),'#C9BDF2')],[(poly([(far,yy+18),(x0-sg*30,yy+18),(x0-sg*30,yy+110),(far,yy+110)]),'#8E6A9A')],lw=5.);[G.line([(x0+sg*20,yy+40+k*22),(x0-sg*(40+k*16),yy+52+k*26),(x0-sg*(70+k*10),yy+90+k*30)],6.,'#4A4068',(1,.6)) for k in range(3)]
        10<=t<22 and [G.group([(poly([polar((LK_+20+i*22+(t-10)*8,Y+(t-10-i)**2*4),k*1.26+t*.4,9.) for k in range(5)]),'#8A7ACB')],lw=2.6) for i in range(3) if t>=10+i]
        # the box flies by itself for a while
        kd=.32
        if t<TS+2 or t>=LA: bring(c,S,t,kd)
        else:
            u=lin(TS+2,LA,t);p0=S.welt(TS+2,(110.,-492.));p1=S.welt(LA,(100.,-380.));bx,by=lerp(p0[0],p1[0],u),lerp(p0[1],p1[1],u)-230*sin(pi*u);S.draw(c,t);k=cos(u*4*pi);c.save();c.translate(bx,by);c.scale(max(.34,abs(k)),1);karton(c,0,0,t,.97,k=kd,von=.32);c.restore();u<.9 and [G.line([(bx-120+i*240,by-10+6*i),(bx-120+i*240+30*(1 if i else -1),by-30)],5.,'#FFFFFF',(1,.2),.7) for i in(0,1)]
        AB_<=t<LA and striche(c,t,0,9,al=.35);klatsch(c,RE+120,Y-60,t-LA,110.,9);staub(c,x(t)-90,Y-58,lin(LA,LA+14,t),50.);[staub(c,x(a),Y,(t-a)/8.,26.) for a in(70,76,82) if t>=a]
        t>=LA+3 and funkel(c,*S.welt(t,(150,-420)),t-LA-3,44.)
    return board(go)
# ================================================================== 7  it's getting cold (0-52)
def b3(t):
    if t<30:
        S=Mi([(0,dict(HOCH,ar=((70.,-300.),(96.,-352.)),ya=.7,px=.8,py=-.1,lid=(.0,.0),mu='gerade',an=-.3,br_=4.)),(12,dict(HOCH,ar=((70.,-300.),(96.,-352.)),ya=.7,px=.9,py=-.2,lid=(-.15,-.15),mu='zaehne',an=-.5,br_=8.),3,'snap'),(22,dict(HOCH,ar=((70.,-300.),(96.,-352.)),ya=.8,px=.9,py=-.1,lid=(.25,.25),mu='gerade',an=.7,br_=0.),3,'snap')],x=640.,y=1880.,sc=3.4)
        return board(lambda c:(c.clear(col('#6E5EB0')),[Pic(c).fill(R4(i*260-40*(t*.02),0,120,1080),'#6454A6') for i in range(9)],S.draw(c,t),karton(c,1230,690,t,3.,k=lerp(.30,.10,t/30.),von=.36)))
    T=t-30
    def go(c):
        c.clear(col('#141230'));G=Pic(c,6.);u=EASE['snap'](lin(3,6,T));z=1+.02*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540);sh=ruckeln(T,4,s=30.);c.translate(*sh);G.fill(R4(620,120,680,860),mixc('#FFC98A','#FFF3DC',u));G.group([(poly([(590,1000),(590,90),(1330,90),(1330,1000),(1290,1000),(1290,130),(630,130),(630,1000)]),'#4A3A7A')],lw=6.)
        if u<1: G.group([(R4(630,130,660,870),'#6E5EB0')],[(R4(630,130,200,870),'#5A4A9A')]);G.fill(R4(640,980,640,20),'#FFE9B8')
        if u>0: [G.fill(poly([(960,540),polar((960,540),a+.02*T,1500),polar((960,540),a+.14+.02*T,1500)]),'#FFF3DC',.18*u) for a in np.arange(0,6.28,.42)];d=lin(3,9,T);c.save();c.translate(960+2300*d,540-700*d);c.rotate(200*d);c.scale(1+1.6*d,1+1.6*d);G.group([(R4(-330,-430,660,860),'#6E5EB0')],[(R4(-330,-430,200,860),'#5A4A9A')]);c.restore() if d<1 else c.restore()
        if u>0: q=dict(HOCH,sp=((-20.,-214.),(-34.,-256.),(-60.,-306.),(-70.,-338.)),hd=(-74.,-392.),ti=-.2,ya=.8,lr=((60.,-230.),(120.,-226.),(176.,-232.)),fr=-1.3,sr_=1.5,ll=b2((-30.,-208.),(-34.,-18.)),ar=((-20.,-380.),(-10.,-470.)),lid=(.15,.15),an=.6,mu='zaehne');silh(c,lambda:(c.save(),c.translate(930,1000),c.scale(1.6,1.6),mika(c,q,t),karton(c,-10,-492,t,.92,k=.12),c.restore()),'#2A1E4A')
        klatsch(c,960,540,T-4,500.,16,w=20.)
    return board(go)
# ================================================================== 8  the roof (0-168)
RY=GY
def dach(c,X,t,n=.62,sterne=0.,stadt=1.,z=1.):
    """drawn with the camera set. the sky and the town must be there already"""
    G=Pic(c,5.);G.group([(R4(X-3600,RY,7200,2400),'#7F75C0')],[(R4(X-3600,RY,7200,34),'#B9AEE8'),(R4(X-3600,RY+120,7200,2400),'#675CA8')]+[(R4(k*420,RY+34,6,2400),'#675CA8') for k in range(int((X-3600)//420),int((X+3600)//420))],lw=5.)
def ferne(c,hz,t,an=1.,X=0.):
    """we're so high up that the town's only a hem"""
    G=Pic(c)
    for l,(cl,h0,h1,p) in enumerate((('#4A4590',30,90,.03),('#39357C',18,64,.06))):
        for k in range(-2,40): R=random.Random(k+l*100);x=k*64-(X*p)%64-60;h=R.uniform(h0,h1);G.fill(R4(x,hz-h+l*34,56,400),cl);an>0 and [G.fill(R4(x+8+a*16,hz-h+l*34+10+b*16,7,8),LI,an*.9) for a in range(3) for b in range(int(h//16)) if R.random()<.45]
def tuerhaus(c,x,auf=1.):
    G=Pic(c,5.);G.group([(poly([(x-230,RY),(x-230,RY-520),(x+150,RY-600),(x+150,RY)]),'#9A8FD8')],[(poly([(x-230,RY),(x-230,RY-520),(x-130,RY-541),(x-130,RY)]),'#7167B4')]);G.group([(R4(x-70,RY-430,190,430),'#FFE3A8' if auf else '#4A3A7A')],lw=4.8);auf and G.fill(poly([(x-70,RY),(x+120,RY),(x+420,RY+190),(x+60,RY+190)]),'#FFE3A8',.35);G.group([(poly([(x-250,RY-516),(x+170,RY-604),(x+170,RY-630),(x-250,RY-542)]),'#C9BDF2')],lw=4.8)
def fest_hut(c,x,y,s=.32,a=0.,cl=None): hut_(c,x,y,s,a)
def ballon(c,x,y,cl,t,i=0,l=230,s=1.):
    w=10*sin(t*.09+i);G=Pn(c,4.4);G.line([(x,y),(x+w*.4,y-l*.5),(x+w,y-l)],2.6,'#F4F1EA',(1,1));G.group([(blob([(x+w,y-l,0),(x+w-46*s,y-l-60*s),(x+w,y-l-122*s),(x+w+46*s,y-l-60*s)]),cl)],[(blob([(x+w-8,y-l+4,0),(x+w-60*s,y-l-60*s),(x+w-20*s,y-l-130*s,0),(x+w-22*s,y-l-50*s)]),mixc(cl,DUNK,.32)),(ell(x+w+16*s,y-l-84*s,8*s,14*s,.3),'#FFFFFF',.8)])
def festtisch(c,x,t,leer=1):
    """twelve places. nobody's here"""
    G=Pic(c,4.8);[G.group([(tube([(x+u,RY-10),(x+u,RY-520)],[7,6],False),'#C9BDF2')],lw=4.4) for u in(-640,640)];P=spline([(x-640,RY-512),(x-320,RY-420+6*sin(t*.1)),(x,RY-470),(x+320,RY-420-6*sin(t*.1)),(x+640,RY-512)],10.);G.line(P,4.4,'#F4F1EA',(1,1));n=len(P)
    for i in range(1,15): p=P[int(i*(n-1)/15)];G.group([(poly([(p[0]-26,p[1]+2),(p[0]+26,p[1]+2),(p[0]+6*sin(t*.14+i),p[1]+58)]),('#F0643C','#F8C43A','#39C2B4','#F78FC0')[i%4])],lw=3.6)
    for i,u in enumerate((-460,-250,-20,220,430)):
        if i in(1,3): c.save();c.translate(x+u,RY-6);c.rotate((-1)**i*84);c.translate(0,0)
        else: c.save();c.translate(x+u,RY)
        G.group([(tube([(-34,0),(-30,-104),(-34,-210)],[7,7,7],False),'#D9774A'),(tube([(34,0),(30,-104)],[7,7],False),'#D9774A'),(R4(-42,-112,84,16),'#E8955E'),(R4(-42,-206,22,60),'#E8955E')],lw=4.4);c.restore()
    G.group([(blob([(x-560,RY-190,0),(x+560,RY-190,0),(x+570,RY-110),(x+552,RY-70,0),(x+420,RY-96),(x+280,RY-66,0),(x+140,RY-96),(x,RY-66,0),(x-140,RY-96),(x-280,RY-66,0),(x-420,RY-96),(x-552,RY-70,0),(x-570,RY-110)]),'#FFF3DC')],[(blob([(x-600,RY-196,0),(x-400,RY-196,0),(x-420,RY-50,0),(x-600,RY-50,0)]),'#C9BBD8'),(R4(x-560,RY-190,1120,12),'#FFFFFF')])
    for i in range(6): u=-470+i*186;G.group([(ell(x+u,RY-196,46,11),'#BFE6F2')],lw=3.8);i!=3 and hut_(c,x+u+(6 if i%2 else -4),RY-200,.34,(.1,-.15,.9,0,-.08,.2)[i]);i%2==0 and G.group([(poly([(x+u+58,RY-194),(x+u+64,RY-244),(x+u+100,RY-244),(x+u+106,RY-194)]),'#E8453C')],[(R4(x+u+50,RY-226,60,10),'#FFF3DC')],lw=3.8)
    [ballon(c,x+u,RY-190,cl,t,i) for i,(u,cl) in enumerate(((-540,'#F78FC0'),(-500,'#39C2B4'),(530,'#F8C43A'),(560,'#F0643C')))]
def szene(c,t,z,x,y,n=.62,sterne=0.,an=1.,rolle=0.,hz=None):
    h=hz if hz is not None else 540+(RY-60-y)*z*.55;himmel(c,t,n,h,sterne);ferne(c,h,t,an,x);KZ(c,z,x,y,rolle);dach(c,x,t)
TXX=0.;AX,AS=2350.,3.0
def c1(t):
    if t<60:
        S=Mi([(0,dict(HOCH,ya=.6,px=.3,lid=(.2,.2),mu='o',J=.7)),(8,dict(HOCH,ya=-.5,px=-.8,lid=(.1,.1),mu='gerade'),4,'snap'),(15,dict(HOCH,ya=.7,px=.8,lid=(.1,.1),mu='gerade'),4,'snap'),(22,lambda t:geh(t/15.,lid=(.35,.35),mu='zu'),4,'soft')],x=lambda t:120. if t<22 else 120+(t-22)*24.,y=RY+60,sc=1.05)
        def go(c): z=lerp(.355,.385,t/60.);cx=lerp(1500,1640,t/60.);szene(c,t,z,cx,-250);tuerhaus(c,0);affe_ruecken(c,AX,RY+40,AS,t,.12+.05*sin(t*.3),kopf=.4*sin(t*.12));[heli(c,AX+sg*(1050+i*160)+120*sin(t*.05+i),-1100+i*330+60*sin(t*.07+i),2.1,t+i*4,-sg,(AX-sg*100,-900)) for i,sg in enumerate((-1,1,-1))];bring(c,S,t,.10)
        return board(go)
    if t<96:                                                     # there's something in the way
        T=t-60;KL=(8,13,18);kl=max([sin(pi*lin(a,a+5,T)) for a in KL])
        S=Mi([(0,lambda t:geh(t/15.,lid=(.35,.35),mu='zu')),(4,lambda t:dict(HOCH,ya=.8,px=.6,py=-.2,lid=(.35,.35),mu='gerade',ar=((-74.,-330.),(-96.,-420.)),wr=-1.7,al=((50.,-300.),(lerp(96,136,max([sin(pi*lin(a,a+5,t)) for a in KL])),-316.)),pl='faust',wl=0.,vl=1,vr=0),3,'soft'),(24,dict(HOCH,ya=.6,px=.4,py=-1.,ti=-.12,lid=(.0,.0),mu='o',J=.7,ar=((-74.,-330.),(-96.,-420.)),wr=-1.7,al=((-40.,-270.),(-30.,-204.)),vl=0,vr=0),4,'soft'),(31,dict(HOCH,kopfh=.5,ya=.5,px=.5,py=-.6,ti=.10,lid=(.0,.0),mu='gerade',ar=((-74.,-330.),(-96.,-420.)),wr=-1.7,al=((60.,-320.),(66.,-392.)),pl='griff',wl=-1.6,vl=1,vr=0),3,'snap')],x=640.,y=RY+60,sc=1.12)
        def go(c): z=1.3+.5*EASE['soft'](lin(24,34,T));szene(c,t,z,lerp(860,730,sm(24,34,T)),lerp(560,470,sm(24,34,T)));c.save();c.clipRect(skia.Rect.MakeLTRB(860,-2000,3000,RY+30));P=[(840+22*sin(j*1.9)+(9 if 0 else 0)+6*sin(t*.1+j*.4),-900+j*60,0) if j%2 else (884+10*sin(j*2.3)+6*sin(t*.1+j*.4),-900+j*60,0) for j in range(32)];fellflaeche(c,900,-900,2600,RY+30,0,3*sin(t*.1));c.restore();G=Pic(c,5.);G.group([(poly([(980,-900)]+P+[(980,RY+30)]),FE_)],lw=0);Pic(c).drawn=1 if 0 else None;c.drawPath(poly(P,False),skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=9.,StrokeJoin=skia.Paint.kRound_Join));bring(c,S,T,.09,s=.92);[klatsch(c,836,RY-290,T-a-2,40.,5,w=6.) for a in KL]
        return board(go)
    if t<134:                                                    # up there, over her shoulder
        T=t-96;dr=EASE['soft'](lin(6,18,T));nah=EASE['in'](lin(20,34,T))
        def go(c):
            szene(c,t,.9,900,-200+0*T,hz=1240);c.resetMatrix();hy=lerp(330,470,nah);s=lerp(1.75,3.0,nah)
            [heli(c,(180 if i==0 else 1720)+40*sin(t*.06+i),200+i*90,.9,t+i*5,1-2*i,(960,400)) for i in range(2)] if nah<.6 else None
            if dr<.5: affe_ruecken(c,960,hy+2.9*610,2.9,t,kopf=dr*1.6)
            else:
                G=Pn(c,6.,MO,(7.,5.));G.group([(fell([(-60,1200),(60,820),(420,640),(960,590),(1500,640),(1860,820),(1980,1200)],30.,50.,8),FE_)],[(blob([(-200,1300,0),(-200,500,0),(560,500,0),(480,1300,0)]),FED)]);affe_kopf(c,960+lerp(60,0,sm(12,20,T)),hy,s,dict(mu='zu' if T<31 else 'bruell',J=EASE['pop'](lin(30,34,T)),ya=lerp(.9,0.,sm(12,20,T)),an=.95,lid=(lerp(.5,.18,nah),)*2,py=1.,px=0.,pu=.8,nas=.5+.5*sin(t*.6),ti=.03*sin(t*.2)),t)
            q=dict(ya=0.,ar=((-86.,-310.),(-112.,-394.)),pr='flach',wr=-1.6,al=((58.,-270.),(50.,-206.)),vr=0,hd=(-4.,-398.),ti=-.06,haar=0.,kopfh=.5);c.save();yy=lerp(1720,1980,nah);c.translate(380,yy);c.scale(2.1,2.1);mika(c,q,t,vor=lambda G,q,out:kopf_h(c,q,1.,t));karton(c,-112,-414,t,.92,k=.08);c.restore()
        return board(go)
    T=t-134;BR=5                                                 # and he says what he thinks
    S=Mi([(0,dict(HOCH,kopfh=.5,ya=.1,px=0.,py=-.9,lid=(.0,.0),mu='gerade',blase=.5,haar=0.)),(BR,lambda t:dict(HOCH,kopfh=.5,ya=.1,px=0.,py=0.,lid=(1.,1.),mu='zaehne',haar=3.0+.5*sin(t*2.2),hy=.4*sin(t*2.6),ti=.16+.03*sin(t*2.4),sp=((8.,-200.),(-2.,-244.),(-16.,-298.),(-22.,-332.)),hd=(-28.,-386.),al=((-90.,-290.+10*sin(t*2.)),(-150.,-300.+16*sin(t*2.3))),pl='offen',wl=3.0),2,'snap')],x=960.,y=1500.,sc=2.4,zwei=1)
    def go(c):
        himmel(c,t,.62,1300);T>=BR and striche(c,-t,0,30,'#FFFFFF',.55,260);sh=(14*sin(t*2.7),12*sin(t*3.1)) if T>=BR else (0,0);c.translate(*sh);bring(c,S,T,.08 if T<BR else 0.)
        if T>=BR:
            k=S.welt(T,(-24,-372));G=Pn(c,5.);G.group([(blob([(k[0]-70,k[1]+10),(k[0]-40,k[1]-40),(k[0]+20,k[1]-34),(k[0]+66,k[1]+6),(k[0]+30,k[1]+50),(k[0]-36,k[1]+46)]),'#F78FC0')],[(ell(k[0]-30,k[1]+24,40,26),'#D85F9C')])
            [G.group([(ell((R.uniform(0,1900)-T*90*R.uniform(.7,1.3))%2100-80,R.uniform(80,1000),R.uniform(8,20),R.uniform(6,14)),'#CFF0FF')],lw=3.) for i in range(9) for R in [random.Random(i)]]
    return board(go)
# ================================================================== 9  extra large (0-150)
def riesig(c,t,q,s=2.2,x=960.,y=520.,n=.62,an=1.,sterne=0.,mehr=None):
    """his face, and what one sees of him round it"""
    himmel(c,t,n,1240,sterne);mehr and mehr();G=Pn(c,6.,MO,(7.,5.));G.group([(fell([(x-1020,1300),(x-900,y+400),(x-540,y+200),(x,y+150),(x+540,y+200),(x+900,y+400),(x+1020,1300)],30.,50.,8),FE_)],[(blob([(x-1200,1400,0),(x-1200,0,0),(x-400,0,0),(x-480,1400,0)]),FED)]);affe_kopf(c,x,y,s,q,t)
def c2(t):
    if t<34:                                                     # is that all
        S=Mi([(0,dict(HOCH,kopfh=.5,ya=.1,lid=(1.,1.),mu='gerade',haar=1.2,ti=.10)),(6,dict(HOCH,kopfh=.5,ya=.1,px=0.,lid=(.45,1.),mu='gerade',haar=.4,al=((-60.,-320.),(-20.,-372.)),pl='griff',wl=-.8,kopfvor=0,vl=1),3,'pop'),(12,dict(HOCH,kopfh=.5,ya=.2,px=0.,lid=(.45,.45),mu='gerade',haar=.1,al=((-70.,-280.),(-60.,-216.)),vl=0),4,'snap'),(20,dict(HOCH,kopfh=.5,ya=.15,px=0.,py=-.8,lid=(.25,.25),mu='schief',haar=0.,ar=((92.,-350.),(116.,-452.)),br_=5.),3,'pop')],x=930.,y=1500.,sc=2.4)
        def go(c):
            himmel(c,t,.62,1300);bring(c,S,t,.10);k=S.welt(t,(12,-372))
            if t<9: G=Pn(c,5.);u=1-lin(4,9,t);G.group([(blob([(k[0]-66*u,k[1]+10),(k[0]-36*u,k[1]-36*u),(k[0]+20*u,k[1]-30*u),(k[0]+60*u,k[1]+6),(k[0]+30*u,k[1]+46*u),(k[0]-36*u,k[1]+42*u)]),'#F78FC0')])
        return board(go)
    if t<92:                                                     # for me?
        T=t-34;u=lin(0,10,T);Q=[dict(an=.9,mu='zu',lid=(.2,.2),py=1.,pu=.8,nas=.2),dict(an=.4,mu='zu',lid=(.2,.2),py=1.,pu=.8,nas=1.),dict(an=-.3,mu='o',lid=(-.15,-.15),py=.9,pu=1.35,br=14.,nas=.6),dict(an=-.4,mu='o',J=.8,lid=(-.1,-.1),py=0.,pu=1.3,br=14.)];i=0 if T<8 else 1 if T<18 else 2 if T<34 else 3
        def go(c):
            riesig(c,t,dict(Q[i],ti=.03*sin(T*.5) if i==1 else -.07 if i>1 else 0.),2.1+.004*T);G=Pic(c)
            if T<20:                                             # the last bit of steam finds its way
                P=[(960+60*sin(k*.9+T*.3)*(1-k/9.)+(-60 if k>6 else 0)*(k/9.),1120-k*(56)) for k in range(int(2+T*.9)) if k<10];len(P)>2 and G.line(P,20.,'#FFFFFF',(.9,.2),.85)
            if T>=36: a=EASE['pop'](lin(36,42,T));c.save();c.translate(lerp(2500,1180,a),lerp(1500,900,a));c.rotate(-34);G2=Pn(c,6.);G2.group([(tube([(700,120),(330,60),(0,0)],[96,84,60]),GE)],[(tube([(700,170),(330,104),(10,30)],[60,50,30]),GED),(ell(-20,-24,26,20),GEL)]);G2.group([(fell([(420,-90),(620,-150),(1200,-120),(1200,380),(620,300),(430,190)],24.,40.,6),FE_)],[(R4(400,150,900,400),FED)]);c.restore();klatsch(c,1130,860,T-42,80.,6)
        return board(go)
    T=t-92                                                       # very, very carefully
    ge=EASE['soft'](lin(0,16,T));hoch=EASE['soft'](lin(24,44,T))
    S=Mi([(0,dict(HOCH,kopfh=.5,ya=.6,px=.6,py=-.7,lid=(.2,.2),mu='schief')),(22,dict(ya=.6,px=.6,py=-1.,lid=(.05,.05),mu='smile',kopfh=.5,ar=((80.,-300.),(100.,-370.)),pr='offen',wr=-1.2,ti=-.08),4,'pop'),(38,dict(ya=.5,px=.5,py=-1.,lid=(.05,.05),mu='smile',kopfh=.5,al=((-86.,-262.),(-40.,-214.)),wl=.4,pl='faust',ar=((90.,-262.),(46.,-212.)),pr='faust',wr=2.8,ti=-.12,hd=(6.,-396.)),4,'pop')],x=560.,y=RY+60,sc=1.12)
    def go(c):
        szene(c,t,1.35,760,500);kx,ky=S.welt(20,(100.,-450.));bx,by=lerp(kx,kx+260,hoch),lerp(ky,ky-900,hoch);bring(c,S,T,.10,kart=T<20)
        if T>=20: karton(c,bx,by,t,1.03,k=.10)
        p=(lerp(kx+900,bx+96*1.03,ge),lerp(ky-600,by-14,ge)) if T<20 else (bx+99,by-14);zit=3*sin(T*2.6)*(ge>.6 and T<24);affe_hand(c,p[0]+zit,p[1]+zit*.6,1.5,'spitz')
    return board(go)
# ================================================================== 10  he's waited for that (0-116)
def c3(t):
    if t<34:
        a=EASE['pop'](lin(10,17,t))
        def go(c): himmel(c,t,.62,1200);affe_hand(c,1000,760,2.0,'teller');c.save();c.translate(870,690);c.rotate(-2+2*sin(t*.2));karton(c,0,0,t,1.25,auf=a,k=.10,von=.62);c.restore();funkel(c,960,560,t-17,90.,14);t>=4 and t<16 and affe_hand(c,lerp(1700,980,EASE['soft'](lin(4,10,t))),lerp(200,560,EASE['soft'](lin(4,10,t)))-200*a,1.7,'spitz')
        return board(go)
    if t<66:
        T=t-34;Q=dict(mu='o' if T<8 else 'traurig',an=-.55,br=12.,lid=(-.1,-.1) if T<8 else (.12,.12),pu=1.35,py=.9,traene=0. if T<16 else lin(16,30,T));return board(lambda c:riesig(c,t,dict(Q,ti=.02*sin(T*2.4)*(T>10)),2.3+.004*T))
    T=t-66                                                       # one slice. it's gone at once
    Q=dict(mu='bruell',J=.5,lid=(.4,.4),py=.2) if T<10 else dict(mu='kau',lid=(1.,1.),wange=.3,br=6*sin(T*1.05),ti=.04*sin(T*1.05)) if T<26 else dict(mu='selig',lid=(1.,1.),wange=.85,ti=.06*sin(T*.5),br=8.)
    def go(c):
        riesig(c,t,dict(Q,**({} if 'ti' in Q else dict(ti=0.))),2.2)
        if T<10: u=EASE['in'](lin(0,8,T));p=(lerp(1500,980,u),lerp(900,760,u));u<1 and stueck(c,p[0],p[1],1.5*(1-.4*u),-1.2+u);affe_hand(c,p[0]+30,p[1]+20,1.6,'spitz')
        if T>=26: G=Pic(c);[G.fill(move(blob([(0,20,0),(-28,-8),(-14,-28),(0,-14),(14,-28),(28,-8)]),520+i*180+20*sin(T*.3+i),760-u*760,0,1.6+.3*(i%2)),'#FF7A9E',1-u*.7) for i in range(6) for u in(((T+i*7)%24)/24.,)]
        T>=26 and T<33 and klatsch(c,960,500,T-26,620.,18,w=18.)
    return board(go)
# ================================================================== 11  that's why (0-216)
def kerze_(c,x,y,s=1.,t=0,an=1.):
    G=Pn(c,4.);G.group([(R4(x-7*s,y-62*s,14*s,62*s),'#FFF3DC')],[(poly([(x-9*s,y-10*s-i*20*s),(x+9*s,y-20*s-i*20*s),(x+9*s,y-28*s-i*20*s),(x-9*s,y-18*s-i*20*s)]),'#39C2B4') for i in range(3)],lw=3.6);G.line([(x,y-62*s),(x,y-72*s)],3.4,TK,(1,1))
    if an>0: w=4*sin(t*.8);G2=Pic(c);G2.fill(ell(x,y-92*s,70*s,70*s),'#FFD98A',.22);G2.fill(blob([(x+w,y-122*s*an,0),(x+13*s,y-90*s),(x,y-70*s),(x-13*s,y-90*s)]),'#FF9E3D');G2.fill(blob([(x+w*.5,y-106*s*an,0),(x+7*s,y-86*s),(x,y-72*s),(x-7*s,y-86*s)]),'#FFF1B0')
TX_=-1500.
FQ=dict(kopfh=.5,ya=.4,px=.4)
def c4(t):
    if t<56:                                                     # twelve places
        S=Mi([(0,dict(FQ,ya=-.4,px=-.8,lid=(.2,.2),mu='gerade',al=((-86.,-262.),(-40.,-214.)),wl=.4,pl='faust')),(30,dict(FQ,ya=-.7,px=-.9,py=.1,lid=(-.05,-.05),mu='o',J=.6,br_=5.,an=-.3),3,'snap'),(46,dict(FQ,ya=-.6,px=-.8,py=.2,lid=(.25,.25),mu='traurig',br_=5.,an=-.5),4,'soft')],x=TX_+930.,y=RY+60,sc=1.12)
        def go(c):
            cx=lerp(TX_+620,TX_-60,EASE['soft'](lin(4,30,t))) if t<34 else lerp(TX_-60,TX_+640,EASE['soft'](lin(34,46,t)));z=1.08 if t<34 else lerp(1.08,1.5,sm(34,46,t));szene(c,t,z,cx,560 if z<1.2 else lerp(560,600,sm(34,46,t)),.66);festtisch(c,TX_,t);S.draw(c,t)
        return board(go)
    if t<100:                                                    # she's always got one on her
        T=t-56;hut=T>=9;ker=T>=22;st=T>=14
        S=Mi([(0,dict(FQ,ya=.2,px=0.,lid=(.2,.2),mu='gerade',al=((-70.,-300.),(-40.,-420.)),pl='griff',wl=-1.2,vl=1)),(9,dict(FQ,ya=.2,px=0.,lid=(1.,1.),mu='smile',al=((-60.,-268.),(-46.,-206.)),vl=0),3,'pop'),(14,dict(FQ,ya=.4,px=.6,py=.3,lid=(.2,.2),mu='smile',ar=((86.,-280.),(130.,-316.)),pr='flach',wr=-.2),4,'pop'),(18,dict(FQ,ya=.2,px=-.5,py=-.8,lid=(.2,.2),mu='schief',ar=((86.,-280.),(130.,-316.)),pr='flach',wr=-.2,al=((-76.,-310.),(-64.,-390.)),pl='griff',wl=-1.1,vl=1),3,'snap'),(22,dict(FQ,ya=.4,px=.6,py=.3,lid=(.2,.2),mu='smile',ar=((86.,-280.),(130.,-316.)),pr='flach',wr=-.2,al=((40.,-330.),(128.,-392.)),pl='griff',wl=.3,vl=1),4,'pop'),(30,dict(FQ,ya=.3,px=.3,py=-1.,ti=-.08,lid=(.05,.05),mu='grins',ar=((86.,-320.),(128.,-392.)),pr='flach',wr=-.8,al=((-60.,-268.),(-46.,-206.)),vl=0),5,'pop')],x=880.,y=1480.,sc=2.3)
        def go(c):
            himmel(c,t,.66,1250)
            def vor(G,q,out):
                if hut or T>=6: c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));hut_(c,10,-92 if hut else -120,.42,.12);c.restore()
                w=q['ar'][1]
                if st: stueck(c,w[0]+26,w[1]-34,1.0,-1.35)
                if ker: kx,ky=(w[0]+26,w[1]-36);kerze_(c,kx,ky,.95,t,1.)
                elif T>=19: w2=q['al'][1];kerze_(c,w2[0]+6,w2[1]-10,.95,t,1.)
            S.draw(c,T,vor=vor);T>=22 and klatsch(c,*S.welt(T,(150,-440)),T-22,60.,7)
        return board(go)
    if t<146:                                                    # and now he has to
        T=t-100;saug=EASE['in'](lin(16,34,T));puff=T>=36
        q=dict(mu='o',an=-.5,br=14.,lid=(-.1,-.1),pu=1.35,py=.9) if T<14 else dict(mu='o',J=lerp(.8,1.6,saug),lid=(.2,.2),an=.0,py=.6,pu=1.,nas=1.,ti=-.06*saug,br=6.) if not puff else dict(mu='puste',lid=(1.,1.),wange=.6,ti=.05)
        def go(c):
            sh=ruckeln(T,36,s=26.);hs=[(-1,260,240),(1,1660,210),(1,1500,520)]
            def mehr():
                for i,(f,hx,hy) in enumerate(hs):
                    if not puff: heli(c,lerp(hx,960+(hx-960)*.62,saug),lerp(hy,hy*.6+230,saug),.95,t+i*5,f)
                    else: u=(T-36)/9.;c.save();c.translate(960+(hx-960)*(.62+2.*u),hy*.6+230-300*u);c.rotate(300*u*f);c.translate(-(960+(hx-960)*(.62+2.*u)),-(hy*.6+230-300*u));heli(c,960+(hx-960)*(.62+2.*u),hy*.6+230-300*u,.95,t,f);c.restore()
            c.translate(*sh);riesig(c,t,q,2.2*(1+.03*saug),mehr=mehr)
            if 16<=T<36: G=Pic(c);[G.line([polar((965,760),a,lerp(900,200,((T*1.6+i*3.7)%14)/14.)),polar((965,760),a,lerp(760,150,((T*1.6+i*3.7)%14)/14.))],7.,'#FFFFFF',(1,.2),.7,sm=False) for i,a in enumerate(np.linspace(.1,6.2,18))]
            if puff: G=Pic(c);[G.fill(poly([(965,740),polar((965,740),a+.03*sin(T*3.),1700),polar((965,740),a+.07+.03*sin(T*3.),1700)]),'#FFFFFF',.55) for a in np.linspace(.5,2.6,12)]
            # what's held up to him
            c.save();c.translate(960,lerp(1180,1000,EASE['pop'](lin(0,8,T))));aus=puff;stueck(c,0,-10,1.7,-1.35);kerze_(c,0,-16,1.6,t,0. if aus else 1.);aus and [Pic(c).line([(0,-130-j*14),(10*sin(j+T),-160-j*22),(-12*sin(j+T),-190-j*26)],5.,'#FFFFFF',(.8,.2),.6) for j in(0,1)];G=Pn(c,5.);G.group([(tube([(70,220),(50,110),(26,26)],[52,44,30]),JA)]);G.group([(z,SK) for z in handp((24,18),-1.9,'flach',2.3,1)]);c.restore()
        return board(go)
    if t<196:                                                    # he's got strong lungs
        T=t-146;R_=lerp(0,640,EASE['soft'](lin(5,40,T)))
        def go(c):
            himmel(c,t,.8,150,.9*sm(30,48,T));Pic(c).fill(R4(0,-10,1920,1110),mixc('#4A4596','#1E2360',sm(6,42,T)));c.save();a=.004*T;K=Kam((118*cos(-1.9+a),398.-.4*T,118*sin(-1.9+a)),(0,236,14),760.);G=Pic(c);dk=sm(6,42,T)
            for i in range(-9,10): flaeche(c,K,[(i*46-7,0,-440),(i*46+7,0,-440),(i*46+7,0,440),(i*46-7,0,440)],mixc('#5A5AAE','#2A2F6E',dk),0);flaeche(c,K,[(-440,0,i*46-7),(440,0,i*46-7),(440,0,i*46+7),(-440,0,i*46+7)],mixc('#5A5AAE','#2A2F6E',dk),0)
            stadt3(c,K,t,lambda d:0. if d<R_ else 1.,9);turm3(c,K,t,an=1. if T<5 else 0.);p=K.p((0,TOP+2,0));m=K.mass((0,TOP,0));affe_ruecken(c,p[0],p[1]+m*5,m*.046,t)
            if T<40:
                # the breath, a ring that runs away
                P=[K.p((R_*cos(b),6,R_*sin(b))) for b in np.linspace(0,2*pi,60) if K.tief((R_*cos(b),6,R_*sin(b)))>20];len(P)>8 and R_>4 and [G.line([P[i],P[i+1]],10.*(1-T/46.)+2,'#FFFFFF',(1,1),.55*(1-T/44.),sm=False) for i in range(len(P)-1) if hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1])<400]
            c.restore();G.fill(R4(0,0,1920,1080),'#141A4E',.30*dk)
        return board(go)
    T=t-196                                                      # oh
    q=dict(ya=.6,px=.5,py=-1.,kopfh=.5,lid=(-.1,-.1),mu='o',J=.8,br_=8.,ti=-.12,al=((-60.,-268.),(-46.,-206.)),ar=((66.,-268.),(60.,-204.)))
    return board(lambda c:(himmel(c,t,1.,1150,lin(0,12,T)),affe_kopf(c,1330,620,1.75,dict(mu='o',lid=(-.1,-.1),pu=1.3,py=-1.,px=-.3,br=12.,an=-.4,ya=-.4,ti=-.10),t,rand='#9FB8F0'),(lambda S:S.draw(c,T,vor=lambda G,qq,out:hut_(c,qq['hd'][0]+10,qq['hd'][1]-92,.42,.12),rand='#9FB8F0'))(Mi([(0,q)],x=420.,y=1560.,sc=2.0)),Pic(c).fill(R4(0,0,1920,1080),'#1A2060',.28)))
# ================================================================== 12  one can see something now (0-112)
GAST=[(-700,0),(-1010,2),(860,1),(1180,4),(-1330,5),(1500,3)]
def sitzt(c,x,y,s,i,t,ph=0.,rand='#9FB8F0'):
    """somebody who's come back. from behind, with a hat"""
    ja,ha,sk=LEUTE[i%6];G=Pn(c,4.4,rand,(4.,3.));c.save();c.translate(x,y);c.scale(s,s);G.group([(blob([(-54,0,0),(-56,-70),(-36,-128),(36,-128),(56,-70),(54,0,0)]),ja)],[(blob([(-80,10,0),(-80,-150,0),(-14,-150,0),(-24,10,0)]),mixc(ja,DUNK,.38))]);G.group([(ell(0,-164,38,42),sk)]);G.group([(blob([(-42,-150),(-46,-184),(-24,-212),(24,-212),(46,-184),(42,-150),(20,-134),(-20,-134)]),ha if i%4!=2 else sk)],[(blob([(-60,-130,0),(-60,-230,0),(-10,-230,0),(-18,-130,0)]),mixc(ha if i%4!=2 else sk,DUNK,.35))]);hut_(c,2,-202,.36,.08*(-1)**i,rand);c.restore()
def c5(t):
    z=lerp(.60,.47,EASE['soft'](lin(0,112,t)));cy=lerp(150,-40,EASE['soft'](lin(0,112,t)))
    def go(c):
        hz=lerp(960,1010,t/112.);himmel(c,t,1.,hz,1.);ferne(c,hz,t,0.,0.);[(lambda u,R:0<=u<1 and Pic(c).line([(R[0]-u*420,R[1]+u*150),(R[0]-u*420+130*(1-abs(2*u-1)),R[1]+u*150-46*(1-abs(2*u-1)))],5.,'#FFFFFF',(.2,1),1-u,sm=False))((t-f)/12.,p) for f,p in((26,(1500,160)),(70,(760,120)))];KZ(c,z,120,cy);dach(c,0,t)
        arm=EASE['soft'](lin(14,34,t))
        affe_ruecken(c,420,RY+30,1.95,t,.0,rand='#9FB8F0',kopf=-.5*EASE['soft'](lin(10,26,t)))
        # she's next to him, and she's got the smaller half
        q=dict(sp=((0.,-60.),(0.,-104.),(2.,-160.),(4.,-196.)),hd=(8.+4*sin(t*.12),-250.),ti=-.10-.05*sin(t*.12),ya=0.,al=((-52.,-120.),(-64.,-50.)),wl=1.7,pl='flach',ar=((60.,-130.),(70.,-60.)),wr=1.5,pr='flach',ll=((-30.,-40.),(-34.,-10.),(-30.,10.)),lr=((30.,-40.),(34.,-10.),(30.,10.)));c.save();c.translate(-420,RY+20);c.scale(1.05,1.05);mika(c,q,t,rand='#9FB8F0',vor=lambda G,qq,out:(kopf_h(c,q,1.,t,'#9FB8F0'),hut_(c,q['hd'][0]+6,q['hd'][1]-94,.42,.10,'#9FB8F0')));c.restore()
        G=Pn(c,6.,'#9FB8F0',(6.,5.));A=[(-60,RY-420),(lerp(-150,-250,arm),lerp(RY-360,RY-215,arm)),(lerp(-190,-520,arm),lerp(RY-150,RY-128,arm))];G.group([(tube(A,[120,96,78]),FE_)],[(tube([add(p,(-20,30)) for p in A],[80,62,50]),FED)]);[G.group([(tube([add(A[2],(-10+i*36,10)),add(A[2],(-20+i*40,70)),add(A[2],(-16+i*40,122))],[24,24,19]),GE)],lw=5.) for i in range(3)] if arm>.05 else None
        for i,(gx,j) in enumerate(GAST):
            f=40+i*11
            if t>=f: u=lin(f,f+16,t);x=lerp(gx+(-1 if gx<0 else 1)*1500,gx,EASE['out'](u));hb=-50*abs(sin(u*4*pi))*(1-u);sitzt(c,x,RY+30+hb,1.12,j,t)
    return board(go)
# ================================================================== 13  the next one, please (0-140)
def reiterin(c,t,rand='#9FB8F0'):
    c.save();c.scale(.62,.62);q=dict(HOCH,sp=((0.,-60.),(0.,-104.),(6.,-160.),(10.,-196.)),hd=(18.,-250.),ya=.7,ll=((40.,-40.),(60.,0.),(66.,30.)),lr=((56.,-44.),(80.,0.),(88.,30.)),ar=((84.,-200.),(106.,-290.)),al=((-40.,-120.),(-60.,-70.)),haar=1.,lid=(.2,.2),mu='grins');mika(c,q,t,rand=rand,vor=lambda G,qq,out:hut_(c,qq['hd'][0]+8,qq['hd'][1]-94,.42,.12,rand));karton(c,106,-310,t,.92,k=1. if rand else 0.,rand=rand);c.restore()
def c6(t):
    if t<24: return board(lambda c:(himmel(c,t,1.,1100,1.),handy(c,960,560,2.0+.004*t,t,'meer')))
    if t<58:
        T=t-24;S=Mi([(0,dict(FQ,ya=.7,px=.7,py=-.8,lid=(.2,.2),mu='schief',ar=((92.,-330.),(140.,-404.)),pr='griff',wr=-1.,br_=5.)),(14,dict(FQ,ya=.7,px=.8,py=-.9,lid=(.4,.4),mu='grins',ar=((92.,-330.),(140.,-404.)),pr='griff',wr=-1.,br_=7.,ti=-.06),3,'pop')],x=430.,y=1560.,sc=2.0)
        def go(c):
            himmel(c,t,1.,1150,1.);q=dict(mu='o',J=.6,lid=(.1,.1),px=-.7,py=.5,ya=-.6,pu=1.1) if T<12 else dict(mu='zu',lid=(.2,.2),px=-.7,py=.2,ya=-.5,br=6.) if T<18 else dict(mu='selig',J=.8,lid=(1.,1.),wange=.6,ya=-.3,ti=.05,br=8.);affe_kopf(c,1330,600,1.75,q,t,rand='#9FB8F0')
            def vor(G,qq,out): hut_(c,qq['hd'][0]+10,qq['hd'][1]-92,.42,.12);w=qq['ar'][1];Pic(c).fill(ell(w[0]+16,w[1]-30,90,90),'#59E6D2',.20);G.group([(rrect(w[0]-10,w[1]-74,52,84,8,.12),IN)],[(rrect(w[0]-4,w[1]-66,40,66,5,.12),'#59E6D2')])
            S.draw(c,T,vor=vor,rand='#9FB8F0');Pic(c).fill(R4(0,0,1920,1080),'#1A2060',.20)
        return board(go)
    if t<92:                                                     # over the roofs
        T=t-58
        def go(c):
            himmel(c,t,1.,360,1.);u=T/11.;k=int(u);f=u-k;P=np.array((-60+(k+f)*62.,74+62*sin(pi*f),20.));Pm=np.array((-60+u*62.,96.,20.));K=Kam(tuple(Pm+np.array((-46+T*1.1,62-T*.5,-128))),tuple(Pm+np.array((22,-6,20))),800.,.06*sin(T*.12))
            for i in range(-6,13): flaeche(c,K,[(i*46-7,0,-440),(i*46+7,0,-440),(i*46+7,0,440),(i*46-7,0,440)],'#4A50A6',0);flaeche(c,K,[(-440,0,i*46-7),(640,0,i*46-7),(640,0,i*46+7),(-440,0,i*46+7)],'#4A50A6',0)
            stadt3(c,K,t,lambda d:1. if (d*7.3)%9<lin(0,30,T)*9 else 0.,9);p=K.p(P);m=K.mass(P);affe_sprung(c,p[0],p[1],m*.066,t,f,'#9FB8F0',lambda:reiterin(c,t));f<.14 and k>0 and staub(c,p[0]-m*8,p[1]+m*16,.3+f*3,m*7)
            striche(c,t,.05,8,al=.3)
        return board(go)
    T=t-92                                                       # there's always somebody hungry
    def go(c):
        himmel(c,t,1.,760,1.);G=Pic(c);mx,my,mr=1080,500,400;G.fill(ell(mx,my,mr*1.16,mr*1.16),'#FFF3D0',.12);G.fill(ell(mx,my,mr,mr),'#FFF3D0');[G.fill(ell(mx+a*mr,my+b*mr,r_*mr,r_*mr*.9),'#E6D4AE') for a,b,r_ in((-.4,-.2,.16),(.34,.2,.2),(.1,-.55,.1))];G.fill(R4(-20,780,1960,400),'#2A3F8E');[G.line([(mx-R.uniform(-420,420)-60,790+i*13),(mx-R.uniform(-420,420)+60,790+i*13)],5.,'#FFF3D0',(.2,.2),.6,sm=False) for i in range(16) for R in [random.Random(i+int(t//4))]]
        # a tentacle. it waves
        a=EASE['pop'](lin(6,14,T));P=[(1640,900),(1650,lerp(900,700,a)),(1610,lerp(900,560,a)),(1660+30*sin(T*.4),lerp(900,430,a)),(1620+60*sin(T*.4),lerp(900,350,a))];a>0 and G.group([(tube(P,[52,46,36,24,10]),'#E86FA0')],[(tube([add(p,(-14,6)) for p in P],[30,26,20,12,5]),'#A8447A')]+[(ell(1668-i*3+8*sin(T*.4)*(i/5.),lerp(900,840-i*84,a),12-i,10-i),'#FFD9E8') for i in range(5)],lw=5.);G.fill(R4(1500,842,440,340),'#2A3F8E');[G.line([(1540+i*70,846),(1570+i*70,838),(1600+i*70,846)],5.,'#6F86D0') for i in range(4)]
        G.fill(poly([(-20,1100),(-20,820),(120,800),(230,846),(420,850),(520,900),(560,1100)]),'#1C2460');u=lin(2,30,T);sx=lerp(-160,1010,u);sy=lerp(760,640,u)-430*sin(pi*u*.82)
        if u<1 or 1:
            def ding(): affe_sprung(c,sx,sy,.62,t,lerp(.12,.9,u),None,lambda:reiterin(c,t,None))
            silh(c,ding,'#1A1E54')
        T>=38 and dunkel(c,lin(38,47,T))
    return board(go)
SZ=[(a1,124),(a2,112),(a3,138),(a4,214),(b1,148),(b2_,134),(b3,52),(c1,168),(c2,150),(c3,116),(c4,216),(c5,112),(c6,140)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='xl'
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}{NAME}_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+NAME+'.txt','w').write(''.join(f"file '{NAME}_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+NAME+'.txt','-c','copy',OUT+NAME+'.mp4'])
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
