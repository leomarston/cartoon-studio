"""schneckenfilm.py: "The last bus", third one: she has time. python3 schneckenfilm.py 480 1:0 1:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/bus3.mp4"""
from show import *
from cast3 import *
import fahrschein as F1
from fahrschein import SK_,SA,GA,OMX,OY,HALT,nob,boun,aussen,tuerlicht,HAND,STOLZ,BUECK,SCHRECK,STUTZ,ARM_,KLOPF,SIT
from schluckauf import sitzoma,grosser,hup,quetsch,BX,BS,linien
SNX=2700.;SS=.86                                               # where she comes in, how big she is
CS=1130.;SEAT=1640.                                             # the seat nobody has
def sn(c,x,y,t,s=SS,f=-1,rot_=0.,**q): c.save();c.translate(x,y);c.rotate(rot_);c.scale(s*f,s);schnecke(c,q,5.4,t);c.restore()
def halt(c,t,cam,L,tz=0.,schnee=0.,rot_=0.,mond=None):
    """the bus stands. tz: 0 night .. 1 day. The moon goes by, that's how one sees that time does"""
    kam(c,cam);cx=cam[1];q=skia.Paint(AntiAlias=True);M=lambda a,b:a+(b-a)*tz
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,180,WL,600));c.clear(col(mixc('#2A2160','#A9DCEB',tz)))
    if mond is not None: G=Pic(c);mx=3300-3000*mond;my=300-60*sin(pi*mond);G.fill(ell(mx,my,34,34),mixc('#F6EBC4','#FFF1B8',tz));tz<.5 and G.fill(ell(mx+14,my-7,32,32),'#2A2160')
    for n,dy,pr in(('fern',40,.55),('nah',20,.25)):
        o=(-cx*pr+9000)%SW;q=skia.Paint(AntiAlias=True);q.setColorFilter(skia.ColorFilters.Matrix([M(1,.62),0,0,0,M(0,.36), 0,M(1,.70),0,0,M(0,.36), 0,0,M(1,.52),0,M(0,.40), 0,0,0,1,0]));[c.drawImage(pic_(n),float(-o+d),float(dy),SMP,q) for d in(0,SW)]
    if schnee>0:
        R=random.Random(3);G=Pic(c)
        for i in range(150): x=R.uniform(0,WL)+20*sin(t*.06+i);y=180+(R.uniform(0,420)+t*(3+2*R.random()))%420;G.fill(ell(x,y,R.uniform(3,7),R.uniform(3,7)),'#FFFFFF',schnee)
    c.restore();q=skia.Paint(AntiAlias=True);q.setColorFilter(skia.ColorFilters.Matrix([M(1,1.05),0,0,0,M(0,.03), 0,M(1,1.04),0,0,M(0,.03), 0,0,1,0,M(0,.02), 0,0,0,1,0]));c.drawImage(pic_('innen'),0.,0.,SMP,q);c.drawImage(pic_('sitze'),0.,0.,SMP,q)
    if schnee>0: [Pic(c,3.4).group([(blob([(x+16,552,0),(x+60,538),(x+220,534),(x+380,538),(x+424,552,0)]),'#FFFFFF')]) for x in range(130,3000,510)] if schnee>.6 else None
    [griff(c,x,.03*sin(t*.05+x)) for x in range(200,2900,140) if abs(x-cx)<1100/cam[0]];[f(c) for f in L]
def kr(t,per=34.): return .5-.5*cos(2*pi*t/per)                 # how she stretches and follows
# ================================================================== 1  nobody there? (0-112)
SUCHT=lambda s:dict(STOLZ,chest=(10.,-388.),head=(30.,-466.),tilt=.05*s,yaw=.75*s,hl=(-110.,-250.),hr=(96.,-500.),br=1,kr='flach',ar=.2 if s>0 else -2.9,lid=(.1,.1),ang=0.,brow=(8.,8.),px=.7*s,py=0.,mouth='zu')
def s1(t):
    bx=HALT-1700*(1-lin(-12,16,t))**2.4;tu=sm(20,27,t);cam=(1.10+1.65*sm(74,86,t),1185+40*sm(74,86,t),560+262*sm(74,86,t));rk=-.018*boun(t,15,1.,.55,.12)
    ye=kv([(40,1.),(46,-1.),(56,-1.),(62,1.),(68,.4),(72,.3)],t);p=mixv({**C0,**SUCHT(1.)},{**C0,**SUCHT(-1.)},(1-ye)/2)
    if t>=66: u=sm(66,74,t);p=mixv(p,{**C0,**BUECK,'hr':(120.,-240.),'kr':'ruhe','lid':(-.2,-.2),'py':1.,'px':.2,'ang':-.2,'mouth':'o','yaw':.3,'brow':(12.,12.)},u)
    ls=[lambda c:(c.save(),c.translate(1628+0*t,702),c.scale(.80,.80),schaffner(c,p),c.restore()) if t>=22 else None]
    def go(c):
        q=dict(px=.2,py=-.6*sm(60,70,t),lid=(.45,.45) if t not in(92,93,94,95,96) else (1.,1.),st=.25*sm(66,74,t),e=.3*kr(t),mouth='smile')
        aussen(c,t,cam,bx,tu,hinten=ls,vorne=[lambda c:tuerlicht(c,bx+1530,tu),lambda c:sn(c,1290,GA-14,t,.52,-1,**q)],rock=rk,rad=bx/110.)
    return board(go)
# ================================================================== 2  down here (0-118). as high as a snail
def schuh(c,x,y,f=1,tap=0.,s=5.):
    """his shoe, from where she is"""
    c.save();c.translate(x,y);c.scale(s*f,s);G=Pic(c,1.7);G.group([(tube([(-6,-28),(-4,-90),(4,-240)],[15,17,22]),'#33375F')],[(tube([(-18,-20),(-16,-90),(-10,-240)],[9,9,9]),'#22244A')]);c.save();c.rotate(-14*tap);G.group([(shoe(0,0,0.),'#1E1B33')],[(R4(-60,-9,140,12),'#0E0C1C'),(ell(36,-20,14,4),'#5A5688')]);c.restore();c.restore()
def s2(t):
    x=1500-1.5*t-16*kr(t);tp=max(0.,sin((t-50)*.55))*(50<t<108)
    def go(c):
        z=1.+.05*sm(0,118,t);c.translate(960,540);c.scale(z,z);c.translate(-960,-540);G=Pic(c,6.,ink=IT)
        # far away: seats and legs, from below
        G.fill(R4(0,0,1920,700),'#3B8A8C');G.fill(R4(0,0,1920,120),'#F2C14E');G.fill(R4(0,120,1920,70),'#2A6670');[G.fill(poly([(k*300-60,190),(k*300+70,190),(k*300-10,700),(k*300-140,700)]),'#47999A',.55) for k in range(8)];G.fill(R4(0,676,1920,40),'#4B2C35')
        G.fill(R4(0,712,1920,400),'#7A4A3E');[G.fill(poly([(-60,712+a),(1980,712+a),(1980,712+b-7),(-60,712+b-7)]),('#96604A','#8B5745')[i%2]) for i,(a,b) in enumerate(((6,48),(48,112),(112,204),(204,380)))]
        for X in(150,860): G.group([(R4(X,150,46,560),'#8894B0'),(R4(X+240,150,46,560),'#8894B0'),(rrect(X-120,-40,560,200,40),'#C8463F'),(rrect(X-34,690,114,40,14),'#5E6A8E'),(rrect(X+206,690,114,40,14),'#5E6A8E')],[(R4(X-130,96,600,80),'#8C2A3E')])
        schuh(c,330,905,1,tp,4.6);schleim(c,x+230,2000,952)
        sn(c,x,955,t,2.55,-1,e=kr(t),px=.5,py=-.5*sm(20,30,t)*(1-sm(64,74,t)),st=.35*sm(20,30,t)*(1-sm(64,74,t)),lid=(1.,1.) if t%47 in(40,41,42,43) else (.45,.45),mouth='smile')
        # his hand, inviting. it begins to tire
        u=EASE['pop'](lin(14,24,t))*(1-EASE['soft'](lin(92,104,t)));y=-420+640*u+26*sm(50,90,t);a=pi*.5+1.0+.12*sin(t*.12)
        if u>.02: G=Pic(c,8.);w=(560,y);G.group([(z,GL) for z in handp(w,.55,'flach',4.2,1)]+[(tube([(240,y-420),(400,y-160),(530,y-14)],[84,78,70]),GL)],[(tube([(180,y-380),(340,y-110),(500,y+44)],[40,36,30]),GLD)]);G.group([(tube([(150,y-640),(236,y-440),(330,y-270)],[104,100,96]),'#B8324A')],[(tube([(80,y-620),(160,y-420),(250,y-240)],[52,50,46]),'#7D1E3D'),(tube([(300,y-330),(330,y-276)],[120,120],False,(0,0)),'#F4C04A')])
        kn=(0,)
    return board(go,'#3B8A8C')
# ================================================================== 3  one waits (0-120)
AUG=dict(yaw=0.,px=0.)
def s3(t):
    if t<52:                                                     # his eyes. they are very friendly. still
        tw=(1 if t in(30,31,36,37,41,42,45,46) else 0)
        def go(c):
            G=Pic(c);G.fill(R4(0,0,1920,1080),'#2F6F78');[G.fill(poly([(k*330-60,0),(k*330+100,0),(k*330-60,1080),(k*330-220,1080)]),'#347A83') for k in range(8)];z=1.+.10*sm(0,52,t);c.save();c.translate(960,650);c.scale(5.6*z,5.6*z);c.translate(0,18);kopf(Pic(c,5.),{**C0,'head':(0.,0.),'yaw':0.,'lid':(.0-.1*sm(20,50,t),.0+.30*tw),'low':.08+.16*sm(10,48,t)+.1*tw,'pr':1-.4*sm(20,50,t),'px':-.0,'py':.42,'ang':-.35,'brow':(6.,6.+7*tw),'mouth':'smile','stache':1.2,'cap':(0.,0.,0.)},SETS['rot'],5.);c.restore()
        return board(go,'#2F6F78')
    k=t-52;cam=(1.62,1420+90*sm(0,68,k),556);bz=(k%34)/34.
    def go(c):
        blick_=kv([(0,0),(12,0),(18,1.)],k)
        L=[lambda c:grosser(c,t,0.,0.,1.,(0.,0.),yaw=-.1+.5*blick_,px=.8*blick_,py=.4*blick_,lid=(.2+.35*sm(30,60,k),)*2,mouth='zu' if not 38<=k<56 else 'o',nod=.2*sm(38,44,k)*(1-sm(54,60,k))*-1),lambda c:sitzoma(c,t,0.,1.+.02*sin(t*.1),lid=(.1,.1) if k<20 else (.4+.3*sm(20,60,k),)*2,px=.8*blick_,mouth='zu' if not 26<=k<44 else 'o',h=(52,-124) if 26<=k<44 else (62,-66),kind='flach' if 26<=k<44 else 'ruhe',ha=-2.3 if 26<=k<44 else None,bend=1,ticket=False),
           lambda c:nob(c,1385,FLO+8,1.02,1,t,px=.8*blick_,lid=(.35+.65*sm(40,60,k),)*2,sq=1.-.16*sm(40,64,k),lean=.12*sm(40,64,k),mouth='o' if 32<=k<50 else None,low=0.)]
        halt(c,t,cam,L,mond=.42+.0004*t)
    return board(go)
# ================================================================== 4  one could help a little (0-126)
SCHIEB=lambda t:(lambda p:dict(pel=(-70.,-176.+7*cos(t*1.5)),chest=(56.,-262.),head=(130.,-298.),tilt=.5,yaw=.8,hl=(196.,-152.),kl='flach',al=.4,bl=1,hr=(204.,-120.),kr='flach',ar=.3,br=1,fl=(-150.+66*cos(p),min(0.,-46*sin(p)),.5*max(0,-sin(p))),fr=(-150.+66*cos(p+pi),min(0.,-46*sin(p+pi)),.5*max(0,-sin(p+pi))),dl=1,dr=1,lid=(1.,1.) if (t//16)%3 else (.1,.1),ang=.9,mouth='zaehne',brow=(0.,0.),stache=1.8,coat=.6*sin(t*1.5),bag=True))(t*.95)
HECHEL=lambda t:dict(pel=(-30.,-196.),chest=(30.,-316.+10*sin(t*.9)),head=(86.,-366.+14*sin(t*.9)),tilt=.3,yaw=.8,hl=(-20.,-190.),kl='griff',al=1.4,bl=1,hr=(40.,-186.),kr='griff',ar=1.4,br=1,lid=(.45,.45),ang=-.4,mouth='schrei',jaw=.7+.3*sin(t*.9),brow=(10.,10.),stache=-1.2,fl=(-70.,0.,0.),fr=(40.,0.,0.),py=.6)
K4=Act(C0,[(0,dict(BUECK,pel=(-60.,-210.),hr=(170.,-180.),kr='flach',ar=.4,lid=(.2,.2),ang=.2,mouth='smile')),(14,lambda t:SCHIEB(t),8,'soft'),(92,lambda t:HECHEL(t),8,'pop')],x=lambda t:2866.-10*sm(14,22,t),y=FLO,sc=SK_,face=-1)
def s4(t):
    push=22<=t<92;x=2560.-(3*sm(24,90,t));sq=1.+.05*sin(t*1.5)*push
    cam=(1.75+.12*sm(20,90,t),2650,690)
    def go(c):
        L=[lambda c:schleim(c,x+80,3000,FLO+2),lambda c:boden(c,2900,FLO+2,130,.25),lambda c:sn(c,x,FLO+2,t,1.12,-1,e=.25*kr(t),hsq=1.+.03*sin(t*1.5)*push,sl=sq,px=kv([(0,.4),(58,.4),(62,-.9),(80,-.9),(86,.4)],t),st=.8*sm(56,64,t)*(1-sm(80,88,t)),lid=(.45,.45) if not 70<=t<74 else (1.,1.),mouth='smile'),lambda c:K4.draw(c,t)]
        if push:
            for i in range(3): L.append(lambda c,i=i:staub(c,3010+40*i,FLO,((t+i*5)%13)/13.,24,t//13+i))
        if push and t%12<5: L.append(lambda c:linien(c,2700,FLO-150,70+8*(t%12),104+12*(t%12),7,7.))
        if t>=92:
            for i in(0,1): u=((t-92+i*8)%16)/16.;w=K4.world((40-14*i,-400-26*u),t);L.append(lambda c,w=w,u=u:Pic(c,4.).group([(blob([(w[0],w[1]-13,0),(w[0]+8,w[1]+2),(w[0],w[1]+8),(w[0]-8,w[1]+2)]),'#A9E0F2')]) if u<.8 else None)
        halt(c,t,cam,L,mond=.5+.0004*t)
    return board(go)
# ================================================================== 5  or carry her (0-122)
def s5(t):
    zg=kv([(0,0),(14,0),(20,-6),(34,120),(44,150),(56,300),(66,312),(70,350),(76,350)],t) if t<76 else 0.;zit=(4*sin(t*2.6) if 56<=t<76 else 0.);sch=t>=76
    x=2520.;hy=FLO-1.12*(110+zg);ho=kv([(0,0),(20,0),(56,1.),(76,1.)],t)
    cam=(1.42-.18*sm(24,60,t)+.45*sm(78,88,t),2560,600-20*sm(24,60,t)+130*sm(78,88,t));sh=(0,(24,-15,8,-4)[t-79]) if 79<=t<83 else (0,0)
    HEBE=dict(pel=(-10.,lerp(-160,-250,ho)),chest=(14.,lerp(-280,-408,ho)),head=(10.,lerp(-340,-486,ho)),tilt=-.10*ho,yaw=.6,fl=(-60.,0.,.45*ho),fr=(50.,0.,.45*ho),lid=(1.,1.) if 24<=t<40 else (.0,.0),ang=.8,mouth='zaehne',brow=(4.,4.),px=.3,py=-.6*ho,stache=1.6,dl=1,dr=1)
    hx=(x+20-2590)/-SK_                                          # his hands lie on her house, both sides
    def go(c):
        c.translate(*sh);L=[lambda c:schleim(c,x+80,3000,FLO+2)]
        if not sch:
            py=(hy+40+zit-FLO)/SK_
            L+=[lambda c:schaff(c,2660,{**HEBE,'hl':(2660-(x+96)-0*14.,0) and ((2660-(x-96))/SK_,py),'kl':'flach','al':pi-.2,'bl':1,'hr':((2660-(x+112))/SK_,py+16),'kr':'flach','ar':.0,'br':1,'rf':True,'lf':False}),lambda c:sn(c,x+zit*.4,FLO+2,t,1.12,-1,zug=max(0.,zg),hsq=1.-.06*(16<=t<22),lid=(.45,.45) if t<40 else (.30,.30),px=.3,py=-.7*ho,mouth='zu' if t>28 else 'smile',e=.2)]
        else:
            u=t-76;sq=1-.5*math.exp(-u*.22)*cos(u*.8) if u>1 else 1.25;L+=[lambda c:sn(c,x,FLO+2,t,1.12,-1,hsq=max(.4,sq),lid=(.45,.45) if not 100<=t<105 else (1.,1.),px=-.6 if t>92 else .3,py=-.9*sm(92,98,t),mouth='smile',e=.2,sw=.9*boun(t,77,1.,.9,.14),st=.5*sm(92,98,t))]
            # he sits on her chimney, flat as a flounder
            v=EASE['fall'](lin(76,79,t)) if t<79 else 1.;b=1-.30*math.exp(-(t-79)*.2)*cos((t-79)*.9) if t>=79 else 1.1
            def drauf(c): c.save();c.translate(2536,lerp(FLO-560,FLO-196*max(.5,sq),v));c.scale(-SK_/b**.5,SK_*b);schaffner(c,{**C0,**SIT,'pel':(0.,-10.),'chest':(-4.,-150.),'head':(4.,-232.),'fl':(110.,70.,.9),'fr':(140.,60.,.9),'hl':(-70.,-20.),'kl':'offen','al':1.8,'bl':-1,'hr':(80.,-20.),'kr':'offen','ar':1.3,'br':-1,'lid':(-1.,-1.) if t<100 else (.4,.4),'pr':.55 if t<100 else 1.,'mouth':'runter','cap':(0.,-hup(t,79,60,1),0.),'bag':False,'yaw':.4,'px':.3,'py':.6*sm(100,106,t),'tilt':0.,'brow':(14.,14.) if t<100 else (0.,0.),'ang':-.4 if t<100 else .3});c.restore()
            L.append(drauf)
            if 79<=t<85: L.append(lambda c:linien(c,2530,FLO-170,170+14*(t-79),250+24*(t-79),13,10.))
            for i in range(5): L.append(lambda c,i=i:staub(c,2330+i*110,FLO,(t-79-(i%2))/15.,34,i))
        halt(c,t,cam,L,mond=.6+.0004*t)
    return board(go)
def schaff(c,x,q,f=-1): c.save();c.translate(x,FLO);c.scale(SK_*f,SK_);schaffner(c,q);c.restore()
# ================================================================== 6  wheels (0-150)
def rolle(c,x,y,t,s=1.,rot_=0.,v=0.):
    """nobody can also be a board with wheels"""
    G=Pic(c,6.);c.save();c.translate(x,y);c.rotate(rot_);c.scale(s,s);[(G.group([(ell(a,-16,18,18),'#8FF0D0')],[(ell(a-5,-10,17,17),'#4AA896')]),G.fill(ell(a+7*cos(v+a),-16+7*sin(v+a),3.4,3.4),INK)) for a in(-96,96)];G.group([(blob([(-160,-52),(-140,-34),(0,-30),(140,-34),(160,-52),(166,-66),(140,-58),(0,-56),(-140,-58),(-166,-66)]),NB)],[(blob([(-190,-30,0),(-190,-44),(0,-38),(190,-44),(190,-20,0)]),NBD)])
    for sg in(-1,1): x_=-124+sg*13;E=ell(x_,-50,10,11);G.fill(E,'#F9F2A8');G.clip(E,lambda:G.fill(ell(x_-3,-50,4.5,5.5),INK));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=3.6))
    c.restore()
IDEE6=dict(STOLZ,yaw=.7,chest=(-4.,-396.),head=(4.,-484.),hr=(130.,-560.),br=1,kr='zeig',ar=-1.5,lid=(-.3,-.3),ang=-.2,brow=(14.,14.),mouth='smile',stache=1.4,px=.2,py=-.2)
KICK=dict(pel=(-20.,-228.),chest=(-44.,-376.),head=(-40.,-462.),tilt=-.14,yaw=.8,fr=(150.,-90.,-.4),hl=(-170.,-420.),kl='offen',bl=-1,hr=(150.,-400.),kr='offen',br=1,ar=-.3,lid=(.2,.2),ang=.5,mouth='zaehne',brow=(6.,6.))
KIEF=dict(ARM_,hr=(100.,-230.),hl=(-100.,-230.),lid=(-1.,-1.),pr=.5,mouth='schrei',jaw=2.3,ang=-.4,brow=(18.,18.),px=0.,py=0.,stache=-1.)
def s6(t):
    if t<46:                                                     # everything ready
        cam=(1.40,2600,610);dr=EASE['pop'](lin(16,23,t));kk=sm(36,40,t)
        P=mixv({**C0,**IDEE6},{**C0,**dict(KICK,fr=(-60.,-40.,.5),pel=(-34.,-226.),chest=(-10.,-374.))},sm(26,33,t)) if t<37 else mixv({**C0,**dict(KICK,fr=(-60.,-40.,.5),pel=(-34.,-226.),chest=(-10.,-374.))},{**C0,**KICK},EASE['snap'](lin(37,41,t)))
        w=lin(40,46,t);X=2510-1500*w*w
        def go(c):
            L=[lambda c:boden(c,2790,FLO+2,96),lambda c:schaff(c,2790,P)]
            if t<16: L.append(lambda c:nob(c,2250,FLO+6,1.02,1,t,px=.7,mouth='grins',lid=(.3,.3),sq=1-.5*sm(10,16,t)));L.append(lambda c:sn(c,2510,FLO+2,t,1.12,-1,e=.3*kr(t)))
            else: L.append(lambda c:rolle(c,X,FLO+4,t,1.1*dr if dr>.1 else .1,0.,-X/20.));L.append(lambda c:sn(c,X,FLO+2-62*dr,t,1.12,-1,e=.2,st=.9*sm(40,44,t),sw=-1.2*sm(40,44,t),lid=(.45,.45),px=.2))
            if 40<=t<45: L.append(lambda c:linien(c,2640,FLO-120,50+10*(t-40),100+24*(t-40),9,10.))
            if t>=40: [L.append(lambda c,i=i:Pic(c).line([(X+190+i*30,FLO-40-i*52),(X+430+i*50,FLO-40-i*52)],9.,'#FFF8DC',(.1,1.))) for i in range(4)]
            halt(c,t,cam,L,mond=.7)
        return board(go)
    if t<78:                                                     # she comes towards us, quite calm
        k=t-46;u=lin(0,24,k)**2.1;z=3.2-2.95*u
        def go(c):
            c.translate(960,540);c.rotate(3*sin(k*.5));c.scale(1+.0*k,1);c.translate(-960,-540);gasse(c,k*0.,0.);cx,cy=960,452
            for i in range(26): a=i*.2417*pi+.3;r=(260+((i*97+k*70)%900));Pic(c).line([(cx+cos(a)*r,cy+sin(a)*r*.62),(cx+cos(a)*(r+120+r*.35),cy+sin(a)*(r+120+r*.35)*.62)],5+r*.012,'#FFF8DC',(.1,.9),a=.75)
            s=1.45/z;y=cy+345/z;c.save();c.translate(cx+14*sin(k*.9)/z,y);c.scale(s,s);G=Pic(c,5.);ff=k*.9
            # from the front: board, sole, house behind, head, two calm eyes
            [G.group([(ell(sg*70,-14,17,20),'#8FF0D0')]) for sg in(-1,1)];G.group([(rrect(-100,-52,200,28,13),NB)],[(R4(-110,-36,220,20),NBD)]);[(G.fill(ell(sg*40,-40,13,12),'#F9F2A8'),G.fill(ell(sg*40,-39,4,5),INK)) for sg in(-1,1)];G.line([(-10,-34),(0,-30),(10,-34)],4.)
            G.group([(ell(0,-150,104,98),HS)],[(ell(-54,-120,90,100),HSD)]);G.group([(ell(0,-60,74,16),SN),(tube([(0,-66),(0,-128)],[34,30]),SN),(ell(0,-136,38,32),SN)],[(ell(-20,-60,60,20),SND)])
            for sg in(-1,1):
                b=(sg*15,-156);tp=(sg*34+4*sin(ff),-214-3*cos(ff*1.3));G.group([(tube([b,tp],[8,7]),SN)]);E=ell(tp[0],tp[1],21,22);G.fill(E,'#FFFDF4');G.clip(E,lambda:(G.fill(ell(tp[0],tp[1]+5,7,8),INK),G.fill(R4(tp[0]-30,tp[1]-40,60,38),mixc(SN,SND,.35)),G.line([(tp[0]-24,tp[1]-2),(tp[0]+24,tp[1]-2)],4.,taper=(1,1))));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=4.4))
            G.line([(-13,-128),(0,-121),(13,-128)],4.6);c.restore()
        return board(go,'#2F6F78')
    # round once: up the wall, along the ceiling, and down again
    k=t-78;cam=(1.0,2300 if k<200 else 0,540);cam=fit((1.02,1500+1060*sm(6,44,k),540))
    def bahn(u):
        """0..1: floor to the left end, up, along the ceiling, down behind him"""
        P=[(1250,FLO+2,0),(660,FLO+2,0),(560,FLO-140,90),(560,330,90),(680,168,180),(2560,168,180),(2960,330,270),(2960,FLO-140,270),(2820,FLO+2,360),(2620,FLO+2,360)];d=[0];[d.append(d[-1]+hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(P,P[1:])];s=u*d[-1];i=max(j for j in range(len(P)-1) if d[j]<=s+1e-6);v=(s-d[i])/(d[i+1]-d[i]);a,b=P[i],P[i+1];return lerp(a[0],b[0],v),lerp(a[1],b[1],v),lerp(a[2],b[2],v)
    u=min(1.,(k/50.)**.9);x,y,r=bahn(u);da=u>=1
    def go(c):
        L=[lambda c:grosser(c,t,0.,0.,1.,(0.,0.),yaw=kv([(0,-.6),(20,-.2),(40,.6)],k),px=kv([(0,-.8),(20,0),(40,.9)],k),py=-.9 if 10<k<44 else .2,mouth='o',lid=(0.,0.),brow=8.),lambda c:sitzoma(c,t,0.,1.,lid=(0.,0.),px=kv([(0,-.9),(20,.2),(40,.9)],k),mouth='o',cap=(0,-hup(k,16,40),.2*(16<k<26)),nod=-.35*(12<k<42),ticket=False)]
        yk=kv([(0,.8),(30,-.0),(44,-.8),(54,-.8)],k);P={**C0,**KIEF,'yaw':0.6,'px':-.8 if k<30 else 0. if k<44 else -.6,'py':-.9 if k<44 else .8} if k<62 else {**C0,**KIEF}
        def au(c):
            c.save();c.translate(x,y);c.rotate(r);rolle(c,0,4,t,1.0,0.,-t*1.3);c.translate(0,-58);c.scale(-1.,1.);schnecke(c,dict(e=.2,st=.9 if not da else .9*boun(k,50,1.,.7,.12),sw=(-1.2 if not da else 1.2*boun(k,50,1.,.8,.12)),lid=(.45,.45),px=.2,mouth='smile'),5.4,t);c.restore()
        L+=[lambda c:boden(c,2440,FLO+2,96),lambda c:schaff(c,2440,P),au]
        if not da:
            for i in range(1,9): a=bahn(max(0,u-.013*i));b_=bahn(max(0,u-.013*i-.02));n=(sin(math.radians(a[2]))*-1*0,0);L.append(lambda c,a=a,b_=b_,i=i:Pic(c).line([(a[0]+(70+20*(i%3))*sin(math.radians(a[2])),a[1]-(70+20*(i%3))*cos(math.radians(a[2]))),(b_[0]+(70+20*(i%3))*sin(math.radians(b_[2])),b_[1]-(70+20*(i%3))*cos(math.radians(b_[2])))],8.,'#FFF8DC',(.2,.2),a=.8-.08*i))
        halt(c,t,cam,L,mond=.72)
    return board(go)
# ================================================================== 7  time (0-196): twelve small eternities
ZB=[(0.,0.,0),(1.,0.,0),(0.,0.,0),(1.,0.,0),(0.,1.,0),(1.,1.,0),(0.,0.,0),(1.,0.,1)]                      # day?, snow?, spring?
def s7(t):
    n=24.;i=min(7,int(t/n));f=t-i*n;u=min(1.,t/192.);a=sm(0,7,f) if i else 1.;tz=lerp(ZB[max(0,i-1)][0],ZB[i][0],a);sch=lerp(ZB[max(0,i-1)][1],ZB[i][1],a)
    x=2560-(2560-1850)*u-10*kr(t,24.);b=sm(20,185,t);cam=fit((1.12,1800,556));j=int(t//n)                # everybody jumps a little when a piece of time is missing
    ruc=boun(f,0,1.,.9,.3)*(f<10)*(i>0)
    def go(c):
        pl=[dict(STOLZ,hl=(-96.,-250.),lid=(.3,.3),mouth='zu'),dict(HAND,hr=(60.,-430.),kr='zeig',ar=-2.,lid=(.6,.6),mouth='runter'),dict(ARM_,hr=(100.,-240.),hl=(-100.,-240.),lid=(.7,.7)),dict(pel=(-6.,-220.),chest=(10.,-362.),head=(34.,-430.),tilt=.22,lid=(1.,1.),mouth='runter',hr=(80.,-214.),hl=(-60.,-214.),kr='ruhe',kl='ruhe'),dict(pel=(0.,-226.),chest=(0.,-374.),head=(6.,-452.),hl=(70.,-330.),kl='griff',bl=1,al=.2,hr=(-40.,-330.),kr='griff',br=1,ar=2.9,lid=(.5,.5),mouth='zaehne',ang=-.4),dict(ARM_,pel=(0.,-190.),chest=(0.,-330.),head=(4.,-404.),lid=(.9,.9),hr=(110.,-200.),hl=(-110.,-200.)),dict(pel=(-10.,-216.),chest=(6.,-356.),head=(30.,-420.),tilt=.26,lid=(1.,1.),hr=(70.,-206.),hl=(-60.,-206.)),dict(pel=(0.,-222.),chest=(4.,-368.),head=(20.,-446.),tilt=.10,lid=(.2,.2),hr=(90.,-220.),hl=(-90.,-220.),mouth='zu',brow=(10.,10.))][i]
        fr=(6*sin(t*2.4) if i==4 else 0);P={**C0,**pl,'bart':b*.96,'grau':sm(90,180,t),'px':.5,'py':.6,'bsw':8*sin(t*.12),'yaw':.7,'stache':-1.4}
        ln=140+1500*u;pts=[(OMX+110,OY-40)];d=0;pp=[(1262,OY+60),(1300,FLO-10),(1420,FLO+30),(1560,FLO+10),(1500,FLO+54),(1330,FLO+60),(1180,FLO+34),(1010,FLO+50),(900,FLO+16),(1040,FLO+4),(1220,FLO+84),(1420,FLO+92),(1640,FLO+70),(1760,FLO+44)]
        for p_ in pp:
            l=hypot(p_[0]-pts[-1][0],p_[1]-pts[-1][1])
            if d+l>ln: v=(ln-d)/l;pts.append((lerp(pts[-1][0],p_[0],v),lerp(pts[-1][1],p_[1],v)));break
            pts.append(p_);d+=l
        L=[]
        # the free seat, everybody looks at it
        gx=2215.;L+=[lambda c:grosser(c,t,0.,0.,1.,(0.,0.) if i<3 else None,x=gx,s=1.02,yaw=-.4,px=-.7,py=.4,lid=((.3,.55,.8,1.,.6,1.,1.,.2)[i],)*2,mouth='zu' if i!=2 else 'o',sq=1+.02*sin(t*.12),hut=(0,-ruc*10,0.)),
            lambda c:(haar(c,gx,OY+4,1.02,u) if u>.2 else None),lambda c:spinn(c,u,t),
            lambda c:nob(c,gx-6,OY-1.02*436+(3*sin(t*.12)),.80,-1,t,sq=1. if i<2 else .55,lid=(.5,.5) if i<2 else (1.,1.),px=.6,py=.5,mouth=None),
            lambda c:sitzoma(c,t,0.,1.,lid=(.35,.35) if i!=5 else (1.,1.),px=.3,mouth='zu' if i<7 else 'smile',h=(70+6*sin(t*1.1),-74+5*cos(t*1.1)),kind='griff',bend=1,ticket=False),
            lambda c:schal(c,pts,20),lambda c:[Pic(c,4.).group([(tube([(OMX+92+sg*8*sin(t*1.1),OY-84),(OMX+146+sg*6,OY-120-30*sg*sin(t*1.1))],[3.6,3.6],False),'#E9E2D6')]) for sg in(-1,1)],
            lambda c:boden(c,1965,FLO-8,96),lambda c:(c.save(),c.translate(0,-10),schaff(c,1965+fr,P),c.restore()),
            lambda c:schleim(c,x+80,3000,FLO+14),lambda c:sn(c,x,FLO+14,t,1.08,-1,e=kr(t,12.),lid=(.45,.45) if f>4 else (1.,1.),px=.3,mouth='smile')]
        halt(c,t,cam,L,tz=tz,schnee=sch,mond=(f/n)*.9+.05)
        if ZB[i][2]:                                             # spring: somebody has built a nest in the straps
            pass
    return board(go)
def haar(c,x,y,s,u):
    """fur that nobody has combed for a year"""
    G=Pic(c,6.);c.save();c.translate(x,y);c.scale(s,s);l=60*u;G.group([(zottel([(-66,-340),(0,-352),(76,-338),(84,-290+l*.4),(40,-276+l),(10,-262+l*1.1),(-20,-276+l),(-58,-290+l*.5)],4,9+10*u,5),BE)],[(blob([(-90,-350,0),(-30,-350),(-34,-280),(-60,-230,0),(-100,-230,0)]),BED)]);c.restore()
def spinn(c,u,t):
    if u<.35: return
    G=Pic(c);v=min(1.,(u-.35)/.3);o=(1400,214);[G.line([o,(o[0]+cos(a)*190*v,o[1]+sin(a)*190*v)],2.6,'#F6F1E6',(1,1),a=.8) for a in(.05,.4,.8,1.2,1.52)];[G.line([(o[0]+cos(a)*r*v,o[1]+sin(a)*r*v) for a in(.05,.22,.4,.6,.8,1.,1.2,1.36,1.52)],2.4,'#F6F1E6',(1,1),a=.7) for r in(60,110,160)]
    if v>=1: y=o[1]+120+36*sin(t*.09);G.line([(1470,250),(1470,y)],2.4,'#F6F1E6',(1,1));Pic(c,3.8).group([(ell(1470,y+12,13,14),'#5B3AA8')]+[(tube([(1470,y+12),(1470+sg*18,y+4+k*8),(1470+sg*24,y+16+k*8)],[2.4,2.4,2.]),'#5B3AA8') for sg in(-1,1) for k in(0,1)]);[G.fill(ell(1470+sg*5,y+10,3.6,4),'#FFFFFF') for sg in(-1,1)]
# ================================================================== 8  she sits (0-120)
ALT=dict(bart=.96,grau=1.,stache=-1.2,bag=True)
def s8(t):
    u=lin(6,44,t);x=lerp(1900,SEAT+96,min(1.,u*2)) if u<.5 else lerp(SEAT+96,SEAT+10,(u-.5)*2);y=FLO+2 if u<.42 else lerp(FLO+2,OY,EASE['soft']((u-.42)/.5) if u<.92 else 1.);r=0 if u<.42 or u>.94 else 80*sin(pi*(u-.42)/.52);sitzt=t>=46
    J=lambda k,h:h*max(0.,sin((t-54-k)*.42))*(54+k<t<92)
    cam=(1.52+.12*sm(92,104,t),1560+110*sm(92,104,t),596)

    K=Act_cache('s8',lambda:Act({**C0,**ALT},[(0,dict(HAND,hl=(-60.,-420.),kl='faust',bl=-1,hr=(70.,-420.),kr='faust',br=1,ar=-2.2,al=-1.,lid=(-.6,-.6),mouth='zaehne',ang=-.5,brow=(14.,14.),px=.5,py=.6)),(48,lambda t:dict(ARM_,hr=(150.,-600.+20*sin(t*.8)),hl=(-150.,-590.+20*sin(t*.8+1)),bl=-1,br=1,kr='offen',kl='offen',ar=-1.4,al=-1.7,lid=(.98,.98),mouth='schrei',jaw=.8,ang=-.3),6,'pop'),(92,dict(pel=(-30.,-120.),chest=(-10.,-260.),head=(20.,-322.),tilt=.2,fl=(-110.,0.,.8),fr=(20.,0.,0.),hl=(-60.,-90.),hr=(90.,-90.),kl='ruhe',kr='ruhe',lid=(.98,.98),mouth='smile',yaw=.7),12,'soft')],x=2000.,y=lambda t:FLO-(46*max(0.,sin((t-54)*.42)) if 54<t<92 else 0),sc=SK_,face=-1))
    def go(c):
        L=[lambda c:sitzoma(c,t,J(2,40),1.,lid=(.98,.98) if t>48 else (.0,.0),px=.9,mouth='smile' if t>48 else 'zu',cap=(0,-J(4,40),0.),ticket=False),lambda c:schal(c,[(OMX+100,OY-20),(1262,OY+60),(1300,FLO-10),(1420,FLO+30),(1500,FLO+54),(1330,FLO+60),(1100,FLO+34)],20),
           lambda c:schleim(c,min(x,1900)+60,2600,FLO+2),lambda c:sn(c,x,y,t,1.08,-1,rot_=r,e=kr(t,14.) if not sitzt else .15,lid=(.45,.45) if not 60<=t<66 else (1.,1.),px=.2 if t<96 else -.7,mouth='smile',st=0. if t<96 else .5*sm(96,104,t)),lambda c:grosser(c,t,J(1,30),0.,1.,None,x=2290,s=1.02,yaw=-.4,px=-.7,py=.2,lid=(.1,.1),mouth='smile' if t>48 else 'zu',hut=(0,-J(3,40),0.)),lambda c:boden(c,2000,FLO+2,96),lambda c:K.draw(c,t,bsw=20*sin(t*.42)*(54<t<92))]
        for i in range(26):
            if t>50: R=random.Random(i);yy=120+((t-50)*(8+4*R.random())+R.uniform(0,300))%900;L.append(lambda c,i=i,yy=yy,R=R:Pic(c).fill(ell(1000+i*52+20*sin(t*.2+i),yy,7,7*abs(cos(t*.4+i))),('#FBE6A8','#F4C04A','#E8705A','#8FF0D0')[i%4]) if yy<FLO+20 else None)
        halt(c,t,cam,L,tz=1.,mond=.4+.001*t)
    return board(go)
_K={}
def Act_cache(k,f):
    if k not in _K: _K[k]=f()
    return _K[k]
# ================================================================== 9  a very small door (0-140)
def s9(t):
    tu=sm(14,24,t)*(1-sm(124,130,t));cam=(2.25-.75*sm(44,58,t),1690+40*sm(44,58,t),640-50*sm(44,58,t));dx,dy=SEAT+34,OY-60          # where the door is
    wk=.5+.5*sin((t-26)*.6)
    def rein(c,f,a,b,x0,y0):
        """somebody goes in: a step, long and thin, plop"""
        u=lin(a,b,t)
        if u>=1: return
        v=max(0.,(u-.35)/.65);x,y=lerp(x0,dx,v**1.6),lerp(y0,dy+20,v**1.3)-90*sin(pi*min(1.,v*1.1))*(v>0);s=1-.93*v**1.2;st=1+1.1*sin(pi*min(1,v*1.2))*(v>0);c.save();c.translate(x,y);c.rotate(-46*sin(pi*v));c.scale(s/st**.5,s*st);f(c);c.restore()
    def go(c):
        L=[lambda c:sn(c,SEAT+10,OY,t,1.08,-1,e=.1,tuer=tu,licht=1. if tu>.02 or t>60 else 0.,lid=(.35,.35),px=-.7 if t<60 else -.4,py=.2,st=.75,sw=.5*sin((t-26)*.5)*(26<t<48),mouth='smile',hsq=1.+sum(.16*boun(t,k,1.,.9,.25) for k in(72,86,104,118)))]
        if tu>.02: L.append(lambda c:Pic(c).fill(poly([(dx-22,dy-40),(dx+22,dy-40),(dx+430*tu,FLO+60),(dx-60,FLO+90)]),'#FFF3C2',.34*tu))
        om=lambda c:(c.scale(1.28,1.28),oma(c,dict(lid=(.1,.1),px=.8,mouth='smile',ticket=False),t=t))
        L.append(lambda c:rein(c,lambda c:nobody(c,dict(px=.8,mouth='smile',lid=(.1,.1)),t=t),50,72,1420,FLO+6));L.append(lambda c:rein(c,om,64,86,OMX,OY))
        L.append(lambda c:rein(c,lambda c:(c.scale(1.02,1.02),berg(c,dict(yaw=.5,px=.8,mouth='smile')),torte(c,0,-46),pranken(c,{})),78,104,2140,OY+4))
        P={**C0,**ALT,**dict(BUECK,hr=(120.,-240.),kr='offen',ar=.2,lid=(-.5,-.5),pr=.8,ang=-.4,brow=(14.,14.),mouth='o',px=.6,py=.7)} if t<96 else {**C0,**ALT,**dict(HAND,hr=(180.,-300.),lid=(.1,.1),mouth='smile',ang=-.3)}
        L.append(lambda c:rein(c,lambda c:(c.scale(-SK_,SK_),schaffner(c,P)),98,118,1990,FLO))
        for k in(72,86,104,118):
            if k<=t<k+5: L.append(lambda c,k=k:linien(c,dx,dy-10,40+10*(t-k),76+18*(t-k),9,7.))
        halt(c,t,cam,L,tz=1.,mond=.5)
    return board(go)
# ================================================================== 10  at home with her (0-132)
def s10(t):
    z=1.30-.18*sm(0,60,t);hh=EASE['pop'](lin(74,84,t))*(1-sm(122,130,t))
    if 'st' not in IM: IM['st']=skia.Image.fromarray(surf(1920,1080,lambda c:(IMG.__setitem__('innen',pic_('innen')),stube(c,0))),skia.kBGRA_8888_ColorType)
    def go(c):
        c.translate(960,540);c.scale(z,z);c.translate(-960,-520);c.drawImage(IM['st'],0.,0.,SMP);w=sin(t*.11)
        # the one whose house it is looks in through the window
        if hh>.01:
            def gast(c):
                for sg in(-1,1):
                    G=Pic(c,8.);x,y=1480+sg*62,350+190*(1-hh)+4*sin(t*.2+sg);G.group([(tube([(x-sg*10,600),(x,y+30)],[26,24]),SN)]);E=ell(x,y,52,54);G.fill(E,'#FFFDF4');wk=.45 if not(100<=t<108 and sg>0) else 1.
                    def in_(): G.fill(ell(x-16,y+10,17,20),INK);yy=y-54+108*wk;G.fill(R4(x-80,y-120,160,yy-y+120),mixc(SN,SND,.35));G.line([(x-60,yy),(x+60,yy)],9.,taper=(1,1))
                    G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=8))
            c.save();c.clipPath(ell(1480,350,146,146),True);gast(c);c.restore();k=skia.Paint(AntiAlias=True,Color=col('#8A5638'),Style=skia.Paint.kStroke_Style,StrokeWidth=18);c.drawPath(ell(1480,350,152,152),k)
        # the big one, on the floor, the cake has a table now
        c.save();c.translate(1330,880);c.scale(.98,.98);q=dict(yaw=-.4,lid=(.5,.5) if t%60>4 else (1.,1.),mouth='smile',px=-.4,sq=1+.012*sin(t*.12),hl=(-90.,-150.-14*max(0,sin(t*.09))),hr=(100.,-60.));berg(c,q);pranken(c,{**q,'hl':(-76.,-120.-10*max(0,sin(t*.09))),'hr':(84.,-112.)});c.restore()
        sessel(c,560,850,1.16);c.save();c.translate(560,800);c.scale(1.36,1.36);oma(c,dict(lid=(.3,.3) if t%53>4 else (1.,1.),px=.7,mouth='smile',ticket=False,h=(66,-90-10*max(0,sin(t*.1+1))),bend=1,nod=.06*w,kind='griff',arm=0.));c.restore();lehnen(c,560,850,1.16)
        sessel(c,930,900,1.10,'#6A9A5E','#477046');P={**C0,**ALT,'bag':False,**SIT,'fl':(96.,120.,.0),'fr':(136.,120.,.0),'pel':(0.,-40.),'chest':(-4.,-186.),'head':(6.,-268.),'hl':(-70.,-100.),'kl':'ruhe','hr':(96.,-170.-20*max(0,sin(t*.08+2))),'kr':'griff','ar':-.2,'br':1,'lid':(.55,.55) if t%47>4 else (1.,1.),'mouth':'smile','px':.4,'py':.1,'ang':-.4,'yaw':.5,'stache':1.4,'bart':.55,'tilt':.04*w,'rf':True,'cap':(0.,0.,.1)}
        c.save();c.translate(930,872);c.scale(1.02,1.02);o=schaffner(c,P);c.restore();lehnen(c,930,900,1.10,'#6A9A5E','#477046');hp=(930+1.02*o['hr'][0][0],872+1.02*o['hr'][0][1]);tasse(c,hp[0]+18,hp[1]+6,1.25);finger(c,hp[0]-2,hp[1]-10,.0,GL,3,1.0)
        G=Pic(c,5.5,ink='#5A2A2E');G.group([(rrect(700,964,26,90,6),'#8A5638'),(rrect(1100,964,26,90,6),'#8A5638'),(ell(912,962,250,30),'#A86C44')]);e=torte(c,912,956,.92);[tasse(c,x,968,1.1) for x in(760,1070)]
        c.save();c.translate(1090,948);c.restore();c.save();c.translate(252,476);c.scale(.62,.62);nobody(c,dict(px=.7,py=.4,mouth='smile',low=.25,lid=(.2,.2),sq=.9+.04*sin(t*.2),hl=None),t=t);c.restore()
        for i in range(3): u=((t+i*17)%50)/50.;Pic(c).line([(hp[0]+18+8*sin(u*6),hp[1]-40-60*u),(hp[0]+18+8*sin(u*6+1.4),hp[1]-66-60*u)],6.,'#FFFFFF',(.2,.2),a=.7*(1-u))
        schal(c,[(620,740),(560,880),(700,1000),(980,1050),(1250,1010),(1420,1040)],24)
    return board(go,'#7E3A34')
# ================================================================== 11  where is everybody (0-130)
def s11(t):
    if t<56:
        def go(c):
            z=1.9-.9*sm(26,40,t);c.translate(960,540);c.scale(z,z);c.translate(-960,-(540-370*(1-sm(26,40,t))));scheibe_tag(c);cockpit(c);vorn(c,dict(a=0.));spiegel(c,dict(lid=(.45,.45) if t<14 else (.0,.0),px=kv([(0,0),(8,0),(12,-.9),(18,-.9),(22,.9),(30,.9),(36,0)],t),ang=-.1 if t<14 else -.5,pr=1. if t<14 else .7,low=.12))
        return board(go,'#24555F')
    k=t-56;g=EASE['pop'](lin(20,30,k));nimm=EASE['soft'](lin(38,52,k));cam=(2.5,1652,636)
    def go(c):
        L=[lambda c:sn(c,SEAT+10,OY,t,1.08,-1,e=.1+.05*sin(t*.2),licht=1.,gast=1.,rauch=1.,lid=(.45,.45) if not 60<=k<66 else (1.,1.),px=.6,py=-.7,st=.4,mouth='smile',hsq=1+.02*sin(t*.8))]
        kx,ky=SEAT+10-1.08*(-22+48),OY-1.08*(34+58)                 # her window
        def stueck(c,x,y,s=1.): G=Pic(c,3.);c.save();c.translate(x,y);c.scale(s,s);G.group([(poly([(-16,0),(16,0),(16,-22),(-16,-14)]),'#F6A8BE')],[(R4(-20,-9,40,4),'#FFF8EC')]);G.group([(ell(0,-21,17,5),'#FFF8EC')]);G.group([(ell(4,-28,5,5),'#D8263C')],lw=2.6);c.restore()
        if g>.02 and nimm<.6: a=(kx-2,ky);b=(kx-6-14*g,ky-86*g);L.append(lambda c:Pic(c,3.4).group([(tube([a,((a[0]+b[0])/2,(a[1]+b[1])/2+12),b],[7,6.5,6]),BE),(ell(b[0]-4,b[1]-2,9,8),BE)]));L.append(lambda c:stueck(c,b[0]-10,b[1]-8,.9) if nimm<.35 else None)
        if nimm>0:                                               # two fingers as big as she is
            bx,by=kx-32,ky-108;y=lerp(-40,by,min(1.,nimm*2)) if nimm<.5 else lerp(by,by-420,((nimm-.5)*2)**2)
            def hand(c): G=Pic(c,5.);G.group([(tube([(bx-40,y-170),(bx-40,y-70),(bx-10,y+2)],[34,24,15]),'#F0BC93'),(tube([(bx+66,y-180),(bx+58,y-76),(bx+16,y+4)],[32,23,14]),'#F0BC93'),(ell(bx+20,y-196,88,66),'#F0BC93')],[(tube([(bx-64,y-200),(bx-58,y-70),(bx-22,y)],[20,12,7]),'#C98A72')]);G.group([(R4(bx-80,y-460,200,220),'#2E7F86')],[(R4(bx-80,y-460,66,220),'#1C5B6A'),(R4(bx-90,y-262,220,11),'#F4C04A')])
            if nimm>=.35: L.append(lambda c:stueck(c,bx+2,y+20,.9))
            L.append(hand)
        halt(c,t,cam,L,tz=1.,mond=None)
    return board(go)
def scheibe_tag(c):
    c.save();p=skia.Paint();c.saveLayer(None,None);scheibe(c,40.,0.);c.restore();c.restore();Pic(c).fill(R4(0,0,1920,790),'#BFE4EE',.62)
# ================================================================== 12  off we go (0-104)
def s12(t):
    bx=HALT+1.35*max(0,t-14)**1.62;tu=1-sm(0,8,t);r=1300*(1-sm(84,98,t));cam=(1.06,max(908,bx+980)+60*0,556);rk=.012*sm(14,22,t)*(1-sm(40,60,t))
    def go(c):
        def fg(c):
            for i in range(9): u=((t+i*7)%63)/63.;x=bx+760-90*u*5*(t>14)-30*u;y=170-150*u;Pic(c,4.6).group([(ell(x+16*sin(u*6+i),y,12+26*u,11+24*u),'#FFF8EC')]) if u<.9 else None
        aussen(c,t,cam,bx,tu,True,vorne=[fg],rock=rk,rad=bx/110.,raus=[lambda c:(c.save(),c.translate(700,372),c.clipRect(skia.Rect.MakeLTRB(-90,-212,102,-4)),c.translate(16,-4),c.scale(-.74,.74),schnecke(c,dict(licht=1.,gast=1.,lid=(.45,.45) if t%40>5 else (1.,1.),px=.3,e=.2),5.,t),c.restore())])
        for i in range(4): staub(c,bx+60-50*i,880,(t-18-3*i)/18.,30,i+5,'#F6DCC4','#D9A58E')
        if t>=84: k,cx,cy=cam;X,Y=bx+700,64+300;c.save();c.clipPath(ell(X,Y,max(.1,r),max(.1,r)),skia.ClipOp.kDifference,True);Pic(c).fill(R4(-2000,-1000,8000,4000),'#17142A');c.restore()
    return board(go,'#F9B98A')
SEQ=[(s1,112),(s2,118),(s3,120),(s4,126),(s5,122),(s6,150),(s7,196),(s8,120),(s9,140),(s10,132),(s11,130),(s12,112)]
ST=np.cumsum([0]+[n for _,n in SEQ]);N=int(ST[-1])
def frame(f): i=int(np.searchsorted(ST,f,side='right'))-1;return SEQ[i][0](f-int(ST[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}bus3_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'b3.txt','w').write(''.join(f"file 'bus3_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'b3.txt','-c','copy',OUT+'bus3.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(ST[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
