"""fahrschein.py: "The last bus", first one: somebody without a ticket. python3 fahrschein.py 480 1:0 1:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/bus1.mp4"""
from show import *
SK_=1.12;SA=.80;GA=960.;HALT=-400.
# ------------------------------------------------------------------ poses, facing right
HAND=dict(pel=(-10.,-234.),chest=(8.,-388.),head=(22.,-470.),tilt=.05,yaw=.8,hr=(206.,-300.),br=1,kr='flach',ar=-.10,hl=(-90.,-250.),lid=(.34,.34),ang=.5,brow=(4.,4.),px=.5,py=.3)
STOLZ=dict(chest=(-12.,-394.),head=(-6.,-480.),tilt=-.14,lid=(.5,.5),ang=0.,brow=(6.,6.),mouth='zu',stache=.6)
AUSH=dict(pel=(-16.,-222.),chest=(-26.,-376.),head=(-10.,-458.),tilt=-.10,yaw=.8,hr=(120.,-560.),br=-1,kr='griff',ar=-1.2,punch=2,po=.9,hl=(-40.,-240.),lid=(-.2,-.2),ang=.4,brow=(10.,10.),px=.5,py=.3,mouth='smile')
KNIPS=dict(pel=(6.,-226.),chest=(30.,-374.),head=(48.,-452.),tilt=.10,yaw=.8,hr=(196.,-318.),br=1,kr='griff',ar=.15,punch=2,po=0.,hl=(-120.,-330.),kl='offen',bl=-1,lid=(.3,.3),ang=.3,px=.5,py=.4,mouth='smile',fr=(60.,0.,0.),fl=(-52.,0.,-.0))
TRILL=dict(STOLZ,hr=(140.,-420.),br=1,kr='zeig',ar=-1.3,punch=2,po=.3)
BUECK=dict(pel=(-40.,-206.),chest=(46.,-330.),head=(104.,-392.),tilt=.18,yaw=.85,hr=(222.,-262.),br=1,kr='flach',ar=-.08,hl=(-92.,-226.),lid=(.36,.36),ang=.7,brow=(0.,0.),px=.4,py=.5,fl=(-66.,0.,0.),fr=(40.,0.,0.),mouth='runter')
STUTZ=dict(BUECK,pel=(-20.,-228.),chest=(2.,-384.),head=(8.,-470.),tilt=-.05,lid=(-1.,-1.),ang=-.2,brow=(12.,12.),pr=.8,mouth='o',hr=(150.,-360.),kr='offen',ar=-.7)
SCHRECK=dict(pel=(-26.,-226.),chest=(-54.,-376.),head=(-66.,-462.),tilt=-.16,yaw=.7,hl=(-206.,-450.),kl='offen',bl=-1,hr=(130.,-520.),kr='offen',br=-1,lid=(-1.,-1.),pr=.6,eye=1.18,brow=(20.,20.),ang=-.5,mouth='schrei',jaw=1.2,cap=(-4.,-34.,-.12),px=.5,py=0.,fl=(-70.,0.,0.),fr=(30.,-14.,-.5))
WUT=dict(pel=(-10.,-214.),chest=(26.,-360.),head=(56.,-436.),tilt=.14,yaw=.8,hl=(-110.,-300.),kl='faust',bl=-1,hr=(150.,-290.),kr='faust',br=1,lid=(.30,.30),ang=1.05,brow=(-4.,-4.),mouth='zaehne',stache=1.5,px=.4,py=.2,fl=(-60.,0.,0.),fr=(50.,0.,0.))
def renn(t,v=20.,per=12.,**k): p=gang(t,v,per,lift=86.,hoch=20.,D0=170.);p.update(dict(chest=(40.+0*t,p['chest'][1]+14),head=(78.,p['head'][1]+30),tilt=.16,hl=(150.+20*sin(t*.9),-400.),kl='offen',bl=1,hr=(214.+20*cos(t*.9),-350.),kr='offen',br=1,lid=(.1,.1),ang=1.,mouth='zaehne',brow=(0.,0.),stache=1.2,px=.5));p.update(k);return p
OMX=1130.;OY=742.;NX=1640.
def oma_(c,t,x=OMX,s=1.28,**q): c.save();c.translate(x,OY+ruck(t+3)*.4);c.scale(s,s);oma(c,{**dict(mouth='schnarch',nod=.10*sin(t*.09)),**q},t=t);c.restore()
def nob(c,x,y,s=1.,f=1,t=0,**q): c.save();c.translate(x,y);c.scale(s,s);nobody(c,{**dict(face=f,hem=t*.03),**q},t=t);c.restore()
boun=lambda t,t0,a=.35,w=.75,d=.16:a*math.exp(-(t-t0)*d)*cos((t-t0)*w) if t>=t0 else 0.
def lichtkegel(c,x,a=.30): Pic(c).fill(poly([(x,620),(x+1500,760),(x+1500,985),(x,660)]),'#FFF3C2',a)
def aussen(c,t,cam,bx=None,tuer=0.,tag=False,hinten=(),raus=(),vorne=(),rock=0.,rad=0.,hop=0.):
    kam(c,cam);c.drawImage(pic_('tag' if tag else 'nacht'),0,0,SMP)
    if bx is not None:
        Pic(c).fill(poly([(bx+60,872),(bx+1960,872),(bx+1900,902),(bx+10,902)]),'#17142A',.45);c.save();c.translate(bx+1000,64+720);c.rotate(math.degrees(rock));c.translate(-1000,-720+hop);bus(c,tuer,True,rad,hinten)
        for f in raus: f(c)
        c.restore()
    c.drawImage(pic_('stopp_t' if tag else 'stopp_n'),0,0,SMP)
    for f in vorne: f(c)
def tuerlicht(c,x,u,tag=False): u>0 and Pic(c).fill(poly([(x,896),(x+190*u,896),(x+190*u-130,1080),(x-150,1080)]),'#FFE9A0',.42 if not tag else .2)
# ================================================================== 1  outside, somebody waits (0-104)
def b1(t): u=lin(22,54,t);return -2700+(HALT+2700)*(1-(1-u)**2.6)+0*t if t<84 else HALT+2.6*(t-84)**2.0
def n1(t):
    if t<66: return 1350.,GA
    if t<74: u=lin(66,74,t);return 1350-58*u,GA-60*sin(pi*u)
    u=lin(75,85,t);return 1292-50*u,GA-(GA-764)*u-90*sin(pi*u)
def s1(t):
    cam=(1.02+.16*sm(0,60,t),1230,560+30*sm(0,60,t));bx=b1(t);v=b1(t+1)-bx;rk=-.016*boun(t,52,1.,.55,.12)*(t<84)+.010*sm(84,92,t);tu=sm(56,63,t)*(1-sm(86,91,t));x,y=n1(t);sq=1-.24*boun(t,59,1,.8,.3)*0+(-.34*sin(pi*lin(62,67,t)))+.16*sin(pi*lin(67,73,t))-.25*boun(t,74,1.,.9,.4)*(t<76)+.2*sin(pi*lin(76,84,t));q=dict(px=kv([(0,.4),(8,.4),(11,-.8),(48,-.6),(56,.3),(99,.3)],t),py=kv([(0,.2),(54,.1),(60,-.7),(70,-.4)],t),ears=kv([(0,0),(12,.1),(16,1.),(30,.7),(52,-.3),(60,.6)],t),lean=kv([(0,0),(28,0),(40,.34),(52,.5),(57,-.22),(62,0)],t),lid=(1.,1.) if t in(5,6,44,45) else (0.,0.),sq=sq,mouth='o' if 56<t<66 else None,yaw=.3)
    f=lambda c:nob(c,x,y,.86,1,t,**q)
    def go(c):
        if t<24: Pic(c).fill(poly([(-200+1400*lin(6,24,t),640),(-200+1400*lin(6,24,t)-900,560),(-200+1400*lin(6,24,t)-900,1000),(-200+1400*lin(6,24,t),930)]),'#FFF3C2',.20)
        aussen(c,t,cam,bx,tu,hinten=[lambda c:nob(c,1642+20*lin(80,88,t),700,.80,1,t,**q)] if t>=82 else [],vorne=[lambda c:tuerlicht(c,bx+1530,tu),lambda c:(boden(c,x,GA+4,64,.4) if y>GA-150 else None,f(c)) if t<82 else None],rock=rk,rad=bx/110.)
        if 16<=t<56: lichtkegel(c,bx+1900,.26)
        for i in range(3): staub(c,1330-60*i,890,(t-52-2*i)/14.,24,i,'#B9A9D8','#8C7AB8')
    return board(go)
# ================================================================== 2  he takes it very seriously (0-112)
x2=lambda t:2060-9.2*min(t,48) if t<48 else 2060-9.2*48-20*sm(48,56,t)
K2=Act(C0,[(0,lambda t:gang(t,-9.2,24.)),(47,HAND,9,'pop'),(68,AUSH,8,'pop'),(80,KNIPS,3,'snap'),(88,TRILL,8,'pop'),(101,dict(STUTZ,hr=(104.,-250.),br=-1,kr='faust',ar=None,yaw=-.8,head=(-14.,-474.),px=-.6),5,'snap')],x=x2,y=FLO,sc=SK_,face=-1)
def s2(t):
    cam=fit((1.22+.10*sm(50,66,t)+.18*sm(76,81,t)-.16*sm(90,104,t),x2(t)-150+40*sm(40,56,t)+130*sm(98,110,t),600-14*sm(76,81,t)));ar=kv([(0,0),(56,0),(62,1.12),(66,1.),(84,1.),(92,.15)],t);sh=(0,(14,-9,5)[t-82]) if 82<=t<85 else (0,0)
    def go(c):
        L=[lambda c:oma_(c,t,arm=ar,punched=t>=82,nod=.10*sin(t*.09)+.5*boun(t,82,.5)),lambda c:boden(c,x2(t),FLO+2,96),lambda c:K2.draw(c,t,po=(.9 if t<80 else .9*(1-lin(80,82,t)) if t<84 else .5))]
        if 82<=t<87: w=(OMX+1.28*(118+24)+4,OY-1.28*140);L.append(lambda c:knall(c,*w,26+7*(t-82),64+9*(t-82),9,9.))
        if t>=82: L.append(lambda c:loecher(c,OMX+190,OY-170,t-82,3,5))
        c.translate(*sh);drin(c,t,cam,L)
        if 90<=t<102:                                            # he lets it spin round his finger
            pass
    return board(go)
# ================================================================== 3  and you? (0-100)
K3=Act(C0,[(0,lambda t:gang(t,-14.,18.,hr=(76.,-238.))),(16,BUECK,11,'soft'),(58,dict(STUTZ,hr=(200.,-300.),kr='offen',ar=-.3),5,'snap'),(68,dict(HAND,chest=(-20.,-392.),head=(-10.,-478.),hr=(140.,-500.),br=1,kr='zeig',ar=-1.4,lid=(.4,.4),ang=.6,mouth='runter',punch=0),7,'pop'),(82,dict(BUECK,hr=(214.,-300.),kr='griff',punch=2,ar=-.1,po=.8),6,'snap')],x=lambda t:2004.+340*(1-EASE['out'](lin(4,22,t))),y=FLO,sc=SK_,face=-1)
def s3(t):
    cam=(1.55-.12*sm(10,30,t)+.10*sm(40,56,t),1756+50*sm(10,30,t),650-40*sm(10,30,t));sha=sm(10,20,t)
    hr=kv([(0,0),(40,0),(46,1.),(58,1.),(62,0)],t);hp=K3.world((250,-270),t);hx,hy=(NX+1.06*70,OY-90);L_=(lerp(62,(hp[0]-(NX+20))/1.06,hr),lerp(-50,(hp[1]-OY)/1.06-6,hr)) if hr>0 else None
    shk=8*sin(t*2.2)*(47<t<57);q=dict(px=kv([(0,-.7),(9,-.7),(14,.6),(38,.7),(62,.7),(66,.8),(84,.8),(87,-.8),(92,.8),(96,0)],t),py=kv([(0,-.2),(14,-.7),(28,-.1),(38,-.7),(60,-.7),(70,-.8),(90,-.4),(97,0)],t),yaw=kv([(0,-.3),(12,.3),(86,.3),(90,-.2),(94,.3),(98,0)],t),sq=1+.05*sin(t*.5)*(t<12)-.10*boun(t,16,1.,.7,.2)-.12*boun(t,60,1.,.8,.25)-.08*boun(t,84,1.,.8,.25),lean=.08*sin(t*.25)*(t<12)+.10*hr,ears=kv([(0,.2),(16,-.5),(28,0),(40,.4),(60,-.4),(74,.5),(82,-.6),(100,-.4)],t),lid=((1.,1.) if t in(34,35,78,79) else (0.,0.)),mouth='smile' if t<12 or 44<t<59 else 'grins' if t>90 else 'o' if 62<t<82 else None,low=.25 if 44<t<59 else 0.,hr=(L_[0],L_[1]+shk) if L_ else None)
    def go(c):
        L=[lambda c:oma_(c,t,punched=True),lambda c:nob(c,NX+20,OY+2,1.06,1,t,**q)]
        L+=[lambda c:boden(c,K3.x(t)-40,FLO+2,110),lambda c:K3.draw(c,t,po=.8*abs(cos((t-88)*.8)) if t>=88 else .8,hr=((K3.pre(t)['hr'][0],K3.pre(t)['hr'][1]+shk)))]
        if hr>.5: L.append(lambda c:Pic(c,6.).group([(ell(NX+20+1.06*L_[0],OY+2+1.06*(L_[1]+shk),14,13),NB)]))
        for k in(89,93): 
            if k<=t<k+3: w=K3.world((250,-300),t);L.append(lambda c,k=k:knall(c,w[0]-0,w[1],20+6*(t-k),42+8*(t-k),7,7.))
        drin(c,t+112,cam,L)
    return board(go)
# ================================================================== 4  an umbrella, a suitcase, a hat (0-214)
def x4(t): return kv([(0,2004),(52,2004),(66,2440),(104,2440),(118,2440),(130,1640),(136,1500),(214,1500)],t) if 0 else (2004. if t<54 else 2004+24*(t-54) if t<72 else 2436. if t<128 else 2436-52.9*(t-128) if t<146 else 1484.)
f4=lambda t:-1 if t<54 or t>=126 or 72<=t<126 else 1
SEHN=dict(BUECK,hr=(196.,-330.),kr='griff',ar=-.2,punch=0,lid=(.2,.2),ang=.3)
KLOPF=lambda t:dict(BUECK,pel=(-60.,-190.),chest=(20.,-300.),head=(74.,-356.),tilt=.28,hr=(188.+16*max(0,sin((t-80)*.9))*(80<=t<91),-236.),br=-1,kr='faust',ar=.6,lid=(.4,.4),ang=.4,px=.5,py=.5,mouth='zu')
OEFF=dict(KLOPF(0),pel=(-50.,-200.),chest=(20.,-330.),hr=(206.,-262.),br=1,kr='griff',ar=.1,lid=(-.2,-.2),head=(56.,-418.),py=.7,mouth='zu')
ZUKL=dict(KLOPF(0),pel=(-30.,-200.),chest=(50.,-322.),head=(60.,-406.),hr=(190.,-262.),kr='flach',ar=.35,hl=(150.,-262.),kl='flach',bl=1,lid=(-1.,-1.),pr=.6,ang=-.4,brow=(18.,18.),mouth='schrei')
HUTAB=lambda t:dict(HAND,chest=(12.,-376.),head=(36.,-458.),tilt=.10,hr=(236.,-400.-100*sm(178,186,t)+84*sm(200,208,t)),br=1,kr='griff',ar=-.2,lid=(.3,.3) if t<186 else (-1.,-1.),pr=1. if t<186 else .6,ang=.5 if t<186 else -.4,brow=(2.,2.) if t<186 else (14.,14.),mouth='zu' if t<186 else 'smile' if t>198 else 'o',px=.5,py=.1 if t<186 else .5)
K4=Act(C0,[(0,dict(BUECK,hr=(214.,-300.),kr='griff',punch=2,ar=-.1,po=.3)),(13,dict(STUTZ,hr=(150.,-330.)),5,'snap'),(22,SEHN,7,'soft'),(30,dict(HAND,hr=(166.,-360.),kr='griff',ar=-.3,lid=(.2,.2),chest=(-6.,-388.),head=(4.,-470.),ang=.4),8,'soft'),(41,SCHRECK,4,'snap'),(54,lambda t:renn(t,24.,14.),4,'lin'),(72,dict(BUECK,pel=(-60.,-190.),chest=(20.,-300.),head=(74.,-356.)),7,'pop'),(80,KLOPF,4,'soft'),(99,OEFF,8,'soft'),(113,ZUKL,3,'snap'),(119,dict(SCHRECK,mouth='zaehne'),4,'snap'),(128,lambda t:renn(t,40.,11.),3,'lin'),(146,dict(HAND,lid=(.4,.4),ang=.8,mouth='zu'),7,'pop'),(160,dict(BUECK,pel=(-30.,-226.),chest=(30.,-366.),head=(80.,-440.),tilt=.12,hr=(110.,-240.),kr='faust',br=-1),8,'soft'),(172,HUTAB,7,'soft')],x=x4,y=FLO,sc=SK_,face=f4)
def flitz(c,x,y,s,f,t,sq=.24): nob(c,x,y,s,f,t,sq=sq+.05*sin(t*1.7),lean=.3,px=.8,lid=(.25,.25))
def s4(t):
    k=t;cam=(1.33,1806,596) if t<50 else (1.22,1880+(x4(t)-2004)*.72+80*sm(50,60,t),600) if t<74 else (1.40+.25*sm(94,106,t)-.25*sm(112,117,t),2250,612) if t<122 else None
    if t>=122: x=x4(t);cam=(1.24+.36*sm(150,170,t),max(1330,x-170)-10*sm(150,170,t),600-44*sm(150,170,t))
    sh=(0,0)
    if t in(41,42,43,113,114,115): sh=(0,((12,-8,4)[(t-41)%3 if t<50 else (t-113)%3]))
    def go(c):
        L=[];hutm=t>=138
        om=dict(punched=True) if t<184 else dict(punched=True,lid=(kv([(184,1.),(188,.2)],t),)*2,mouth='zu',px=1.,nod=0.)
        def oma2(c):
            oma_(c,t,**om)
            if hutm:                                             # a second hat on the first
                q_=boun(t,142,.5,.8,.2);up=1.28*0+(120*sm(178,186,t)-108*sm(200,208,t));c.save();c.translate(OMX+1.28*(8+.4),OY+ruck(t+3)*.4-1.28*(128+38)-up);c.rotate(4*sin(t*.09)*(up<5));c.scale(1.28,1.28*(1-q_*.5));G=Pic(c,6.);hut(G,6.,NB,NBD);a=sm(166,169,t)*(1. if t<206 else 1-sm(206,209,t));b=sm(174,177,t)*(1. if t<206 else 1-sm(206,209,t))
                for sg,o in((-1,a),(1,b)):
                    if o>.05: E=ell(2+sg*15,-116,9.5,11*o);G.fill(E,'#F9F2A8');G.clip(E,lambda:G.fill(ell(2+sg*15+(5 if t<190 else -3 if t<198 else 0),-115,4.6,6),INK));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=3.8))
                c.restore()
        L.append(oma2);x=x4(t)
        # a) the umbrella
        if t<9: L.append(lambda c:nob(c,NX+20,OY+2,1.06,1,t,px=0.,py=0.,yaw=0.,mouth='grins',sq=1.-.76*lin(3,8,t)))
        w=K4.world(K4.pre(t)['hr'],t)
        if 9<=t<28: s_=EASE['pop'](lin(9,15,t));L.append(lambda c:(c.save(),c.translate(NX-20,OY-14),c.scale(1.05,1.05*s_),c.rotate(-13),schirm(c,(0,0),0.,0.),c.restore()))
        nach=[]
        if 28<=t<46: u=EASE['pop'](lin(38,43,t));a=-.25+.1*sin(t*.4)*(t<38);nach.append(lambda c:schirm(c,(w[0]-4,w[1]-10),u,a,6.,sm(40,42,t),1.))
        if 46<=t<52: u=lin(46,52,t);nach.append(lambda c:schirm(c,(lerp(w[0],1960,u),lerp(w[1],FLO,u*u)),1-u,-.25-1.2*u))
        # b) the suitcase
        if 52<=t<66: xx=1960+30*(t-52);xx=min(xx,2150+20);yy=FLO if t<60 else lerp(FLO,OY,lin(60,65,t))-70*sin(pi*lin(60,65,t));L.append(lambda c,xx=xx,yy=yy:flitz(c,xx,yy,1.06,1,t,.24 if t<60 else .55))
        if 66<=t<119:
            s_=.35+.65*EASE['pop'](lin(65,71,t));hop_=0.
            for k0 in(92,96): hop_+=26*sin(pi*lin(k0,k0+4,t))
            op=.0+.95*sm(101,109,t)*(1-sm(113,114.5,t));L.append(lambda c:koffer(c,(2172,OY-4-hop_),op,.05*sin(t*2.4)*(92<=t<100),6.,sm(106,108,t)*(t<114),kv([(106,0),(109,1.)],t),max(.2,s_*(1-.3*boun(t,114,1.,.9,.3)))))
        if 119<=t<140: u=lin(119,138,t);nach.append(lambda c:flitz(c,2172-(2172-OMX-10)*u,(OY-10)-(330*sin(pi*min(1,u*1.0)))*(1)-(1.28*170)*u,1.,-1,t,.5) if t<138 else None)
        L+=[lambda c:boden(c,x,FLO+2,104),lambda c:K4.draw(c,t)]+nach
        if 14<=t<20: L.append(lambda c:knall(c,x4(t)-60,300,150+8*(t-14),186+12*(t-14),5,9.,a0=-.4+pi))
        if 41<=t<46: L.insert(1,lambda c:knall(c,w[0]-10,w[1]-260,190+8*(t-41),250+14*(t-41),11,10.))
        for k0 in(82,89): 
            if k0<=t<k0+4: L.append(lambda c,k0=k0:knall(c,2280,OY-90,16+6*(t-k0),40+8*(t-k0),5,8.,a0=pi*.5))
        if 114<=t<118: L.append(lambda c:knall(c,2172,OY-110,120+9*(t-114),180+14*(t-114),10,10.))
        for k0,xx in((55,2030),(61,2170),(129,2400),(135,2100),(141,1800),(147,1520)): L.append(lambda c,k0=k0,xx=xx:staub(c,xx,FLO,(t-k0)/12.,24,k0))
        c.translate(*sh);drin(c,t+212,fit(cam),L)
    return board(go)
# ================================================================== 5  the bus takes a corner (0-84)
def s5(t):
    if t<26:
        a=kv([(0,0),(8,-.05),(12,.12),(20,-1.15),(26,-1.2)],t);kr=sm(12,24,t)
        def go(c): c.translate(960,540);c.rotate(9*sm(12,22,t));c.scale(1.10,1.10);c.translate(-960,-492);scheibe(c,t,1.,0.,1.1*kr);cockpit(c);vorn(c,dict(a=a,lean=2.4*kr,ducken=.3*kr));spiegel(c,dict(lid=(.45,.45) if t<4 else (.05,.05),px=kv([(0,0),(4,.0),(7,.8),(12,.8),(15,1.)],t),py=-.1,ang=.0 if t<5 else .5,low=.1))
        return board(go,'#24555F')
    k=t-26;rl=-.20*sm(0,7,k)+.24*sm(34,40,k)-.04*sm(40,46,k);cam=(1.10,min(2560,1500+1100*sm(0,26,k)),560,rl)
    def go(c):
        L=[lambda c:oma_(c,t,punched=True,lean=0.,x=OMX,lid=(1.,1.),mouth='schnarch')];sl=sm(2,22,k);xb=1500+1060*lin(2,24,k)**1.25;b=20 if 1 else 0
        if k<13: L.append(lambda c:(c.save(),c.translate(xb,FLO-120),c.rotate(500*lin(2,14,k)),c.translate(0,250),schaffner(c,{**SCHRECK,'hl':(-190.,-520.+30*sin(k*2)),'hr':(170.,-560.),'fl':(-90.,-40.,.4),'fr':(80.,-60.,-.6)}),c.restore()));L.append(lambda c:nob(c,xb+170-60*lin(8,13,k),FLO-150-60*sin(k*.8),1.06,-1,t,eye=1.2,pr=.6,ears=1.,mouth='o',hl=(-110,-160),hr=(110,-160)))
        elif k<50:                                               # one ball of the two
            r=1.+.10*sin(k*2.1);R=random.Random(k//2);f=1-sm(44,50,k)
            def ball(c):
                G=Pic(c,7.);c.save();c.translate(xb,FLO-190*1.);P=[(ell(0,0,120*f+8,100*f+8),'#F6E3C4')]+[(ell(cos(i*.9+k*.5)*150*r*f,sin(i*.9+k*.5)*118*r*f,(92+22*sin(i*2.1+k))*f+8,(86+20*cos(i*1.7+k))*f+8),'#F6E3C4') for i in range(7)]
                for i in range(4):
                    a=k*.75+i*1.6+R.uniform(-.2,.2);p=polar((0,0),a,230*f);q=polar((0,0),a,120*f)
                    if i%2: G.group([(z,GL if i==1 else NB) for z in handp(p,a,'offen',1.25)]+[(tube([q,p],[22,19]),'#B8324A' if i==1 else NB)])
                    else: G.group([(shoe(p[0],p[1],a+pi/2,1),'#1E1B33'),(tube([q,p],[22,17]),'#33375F')])
                G.group(P,[(ell(60,96,250,70),'#CDA98C')]);[G.line([polar((40*sin(i+k),20*cos(i*2+k)),k*.6+i*2.1+u*.5,30+16*u) for u in range(5)],8.,'#CDA98C') for i in range(3)]
                a=k*.6;p=polar((0,-40),a-1.4,215*f);c.save();c.translate(*p);c.rotate(math.degrees(a));c.scale(.9,.9);G.group([(blob([(-49,0,0),(-50,-26),(-62,-54),(0,-76),(64,-54),(50,-26),(49,0,0)]),'#B8324A')],[(tube([(-60,-8),(60,-8)],[11,11],False),'#1E1B33')]);c.restore();c.restore()
            if k<44:
                L.append(lambda c:boden(c,xb,FLO+4,230));L.append(ball)
                for i in range(3):
                    if (k+i*5)%13<6: a=R.uniform(-2.8,-.3);L.append(lambda c,a=a:knall(c,xb+cos(a)*250,FLO-190+sin(a)*230,10,44,5,9.,'#F2C14E'))
            else:
                for i in range(7): L.append(lambda c,i=i:staub(c,xb-190+i*62,FLO-60-70*(i%3),(k-43)/15.,70,i))
        if k>=44: L.insert(1,lambda c:(boden(c,X6a,FLO+2,96),boden(c,X6b,FLO+2,96),K6.draw(c,0,**{}),F6.draw(c,0)))
        drin(c,t+426,cam,L,sway=lambda x:-rl*2.2+.05*sin(t*.4+x))
    return board(go)
# ================================================================== 6  two of him (0-262)
X6a,X6b=2330.,2790.
DREH=dict(yaw=-.7,head=(-12.,-476.),px=-.5,lid=(.4,.4))
M1_=dict(hr=(150.,-520.),br=1,kr='offen',ar=-1.4,lid=(.1,.1),ang=.2,yaw=.8,brow=(8.,8.))
M2_=dict(hr=(60.,-640.),br=-1,kr='griff',ar=-1.9,cap=(6.,-46.,.22),yaw=.8,lid=(.2,.2),brow=(6.,6.))
M3_=dict(pel=(0.,-196.),chest=(0.,-350.),head=(6.,-436.),fl=(-92.,0.,.0),fr=(96.,0.,0.),hl=(-190.,-480.),kl='offen',bl=-1,hr=(196.,-470.),br=-1,kr='offen',ar=-1.3,al=-1.8,lid=(.1,.1),yaw=.6,brow=(8.,8.),mouth='o')
M4_=dict(fr=(120.,-120.,-.7),pel=(-16.,-228.),chest=(-40.,-376.),head=(-46.,-462.),hl=(-190.,-330.),bl=-1,hr=(120.,-430.),br=1,kr='offen',lid=(.0,.0),yaw=.8,mouth='o',brow=(12.,12.))
NASE=dict(pel=(-10.,-226.),chest=(44.,-358.),head=(119.,-432.),tilt=.10,yaw=1.,hl=(-140.,-260.),bl=-1,hr=(-20.,-230.),br=-1,lid=(.42,.42),ang=1.,brow=(-2.,-2.),px=.8,py=0.,mouth='runter',fl=(-86.,0.,0.),fr=(70.,0.,0.),stache=.8)
LACH=dict(STOLZ,hr=(104.,-250.),lid=(.62,.62),mouth='smile',tilt=-.18,head=(-20.,-480.),yaw=.7)
SUCH=lambda s:dict(pel=(-6.,-232.),chest=(4.,-386.),head=(14.,-462.),tilt=.12,yaw=.3,px=.2*s,py=.8,hr=((72.,-222.) if s>0 else (104.,-250.)),br=-1,kr='griff',ar=1.9,hl=((-96.,-250.) if s>0 else (-66.,-222.)),kl='griff',al=1.2 if s<0 else None,bl=1,lid=(.1,.1),ang=0.,mouth='zu' if s>0 else 'runter')
LEER=dict(SUCH(1),hr=(150.,-250.),ar=.6,kr='griff',lid=(-.6,-.6),pr=.8,ang=-.3,brow=(10.,10.),mouth='o',yaw=.6,px=.5)
KAPPE=dict(pel=(0.,-228.),chest=(0.,-384.),head=(4.,-466.),tilt=.12,yaw=.5,hr=(150.,-370.),br=1,kr='griff',ar=-.2,hl=(-60.,-300.),lid=(-.4,-.4),px=.7,py=.7,ang=-.3,brow=(14.,14.),mouth='runter',cap=(900.,0.,0.))
TASCHE=lambda t:dict(pel=(-10.,-230.),chest=(10.,-380.),head=(20.,-456.),tilt=.18,yaw=.5,hr=(150.,-330.+10*sin(t*1.5)),br=1,kr='griff',ar=0.,hl=(84.,-336.+10*sin(t*1.5)),kl='griff',bl=1,lid=(-1.,-1.),pr=.6,px=.4,py=.8,ang=-.5,brow=(16.,16.),mouth='wob' if 0 else 'runter',bag=False)
ARM_=dict(pel=(0.,-226.),chest=(0.,-376.),head=(0.,-446.),tilt=0.,yaw=.5,hr=(150.,-300.),br=1,kr='offen',ar=-.2,hl=(-150.,-300.),bl=-1,kl='offen',al=pi+.2,lid=(-.8,-.8),pr=.7,ang=-.9,brow=(12.,12.),mouth='runter',px=.4,py=0.,stache=-1.6)
W6=[(0,dict(DREH)),(12,dict(SCHRECK,pel=(-20.,-232.)),4,'snap'),(28,dict(yaw=.8,lid=(.25,.25),ang=.4,hr=(104.,-250.)),8,'soft'),(38,M1_,6,'pop'),(52,M2_,6,'pop'),(64,dict(yaw=.8,lid=(.35,.35),ang=.5),6,'soft'),(74,M3_,5,'snap'),(84,M4_,5,'snap'),(94,DREH,7,'soft'),(107,dict(M3_,lid=(-1.,-1.)),3,'snap'),(118,NASE,9,'soft')]
K6=Act(C0,W6+[(152,dict(HAND,hr=(104.,-250.),br=-1,kr='faust',ar=None,chest=(-20.,-390.),head=(-18.,-476.),lid=(-.4,-.4),mouth='o',brow=(12.,12.)),6,'pop'),(164,LACH,9,'pop'),(178,SUCH(1),7,'soft'),(188,LEER,5,'snap'),(196,SUCH(-1),6,'soft'),(206,KAPPE,7,'pop'),(222,TASCHE,7,'pop'),(242,dict(ARM_,bag=False),8,'soft')],x=lambda t:X6a+20*sm(118,127,t)-70*sm(150,160,t),y=FLO,sc=SK_,face=1)
F6=Act({**C0,'set':'lila','spook':1.},[(k[0]+(1 if i else 0),{**(k[1] if not callable(k[1]) else k[1](0)),**(dict(mouth='smile') if i in(1,5,6) else {})})+tuple(k[2:]) for i,k in enumerate(W6)]+[(148,dict(HAND,lid=(.4,.4),ang=.7,brow=(2.,2.),mouth='zu'),7,'pop'),(196,dict(HAND,lid=(.5,.5),ang=.6,mouth='zu',chest=(-10.,-392.),head=(0.,-480.),tilt=-.10),9,'soft'),(246,lambda t:dict(STOLZ,hr=(170.,-540.),br=1,kr='zeig',ar=-2.2,lid=(.45,.45),mouth='smile',ang=.4),8,'pop')],x=lambda t:X6b-20*sm(118,127,t)+20*sm(150,158,t),y=FLO,sc=SK_,face=-1,seed=9)
def nackt(c,q,t):
    """his head without the cap: one hair"""
    pass
def s6(t):
    k=1.14+.10*sm(26,40,t)+.55*sm(118,132,t)-.45*sm(148,156,t)+.14*sm(166,214,t)-.16*sm(243,249,t);cam=fit((k,2560-40*sm(166,214,t),600-90*sm(118,132,t)+60*sm(148,156,t)))
    sh=(0,(10,-7,3)[t-13]) if 13<=t<16 else (0,0)
    def go(c):
        L=[lambda c:(boden(c,K6.x(t),FLO+2,100),boden(c,F6.x(t),FLO+2,100))]
        if 206<=t<222:                                           # a cap can be looked into
            q=K6.pre(t);w=K6.world(q['hr'],t);u=sm(207,212,t)
            def hatlos(c):
                c.save();c.translate(K6.x(t)+q['head'][0]*SK_,FLO+q['head'][1]*SK_);c.rotate(math.degrees(q['tilt']));c.scale(1.3,1.3);G=Pic(c,5.);G.group([(blob([(-46,-40,0),(-44,-60),(-24,-76),(6,-80),(34,-72),(45,-56),(46,-40,0)]),SETS['rot']['s'])],[(blob([(-60,-30,0),(-60,-90,0),(-20,-80),(-24,-30,0)]),SETS['rot']['sd'])],root=[(0,-34,50)]);[G.line([(4+i*5,-78),(8+i*9,-96),(4+i*16,-106)],4.5,'#1E1B33',(1,.3)) for i in(-1,0,1)];c.restore()
                c.save();c.translate(w[0]+26,w[1]+4);c.rotate(-150+20*sin(t*.9)*(t>214));c.scale(1.28,1.28);c.translate(0,60);G=Pic(c,5.6);S=SETS['rot'];G.group([(blob([(-49,-54,0),(-50,-80),(-62,-108),(-50,-124),(0,-131),(52,-124),(64,-108),(50,-80),(49,-54,0)]),S['j'])],[(tube([(-60,-64),(60,-64)],[11,11],False),S['k']),(ell(0,-92,13,14),S['g'])]);G.group([(ell(0,-52,50,11),'#4A1730')]);G.group([(blob([(-54,-52),(-20,-56),(24,-56),(56,-50),(40,-38),(0,-34),(-40,-38)]),S['k'])]);c.restore()
            L.append(lambda c:K6.draw(c,t,cap=(5000.,0.,0.)));L.append(hatlos)
        else: L.append(lambda c:K6.draw(c,t,punch=0))
        L.append(lambda c:F6.draw(c,t))
        if 187<=t<204:                                           # an empty pocket is a sad thing
            w=K6.world((70,-196),t);G_=lambda c:(lambda G:(G.group([(move(blob([(-13,0,0),(13,0,0),(16,30),(6,44),(-10,40),(-17,26)]),w[0],w[1],-.3+.2*boun(t,188,1.,.9,.2)),'#F6F1E6')],lw=5.)))(Pic(c));L.append(G_)
        if t>=222:                                               # everything he ever punched
            w=K6.world((116,-306),t)
            def tasche(c):
                G=Pic(c,6.);a=pi+.12*sin(t*1.5)*(t<240) if t<243 else pi;y=w[1]+(0 if t<243 else min(FLO-40-w[1],1.6*(t-243)**2));c.save();c.translate(w[0],y);c.rotate(math.degrees(a));c.scale(1.12,1.12);G.group([(rrect(-36,-34,72,66,10),'#8A5638')],[(R4(-40,10,80,40),'#5E3632'),(R4(-40,-40,80,40),'#A86C44'),(rrect(-7,-8,14,16,3),'#F4C04A')]);c.restore()
            L.append(tasche)
            R=random.Random(4)
            def regen(c):
                G=Pic(c)
                for i in range(90):
                    t0=224+i*.17;u=t-t0
                    if u<0: continue
                    x=w[0]+R.uniform(-40,40)+R.uniform(-2.4,2.4)*u;y=w[1]+30+2*u+.62*u*u;y=min(y,FLO+R.uniform(-8,18)-abs(R.gauss(0,1))*0);G.fill(ell(x,y,5.5,5.5*abs(cos(u*.6+i)) if y<FLO-14 else 2.2),('#FBE6A8','#F4C04A','#E8705A')[i%3])
            L.append(regen)
        if 130<=t<134: L.append(lambda c:knall(c,2560,FLO-1.12*417,14+5*(t-130),40+8*(t-130),8,8.))
        if t>=246:
            for i in(0,1): u=((t-246+i*7)%14)/14.;w2=K6.world((-46-10*i,-520-30*u),t);L.append(lambda c,w2=w2,u=u:Pic(c,4.).group([(blob([(w2[0],w2[1]-14,0),(w2[0]+8,w2[1]+2),(w2[0],w2[1]+9),(w2[0]-8,w2[1]+2)]),'#A9E0F2')]) if u<.8 else None)
        c.translate(*sh);drin(c,t+470,cam,L)
    return board(go)
# ================================================================== 7  that's enough (0-54)
def s7(t):
    hb=sm(20,28,t);br=sm(30,33,t);v=1-br
    def go(c):
        z=1.0+.9*(1-sm(14,20,t)) if t<20 else 1.
        c.translate(960,540-0*t+(16*boun(t,31,1.,.9,.14)));c.rotate(3.*boun(t,31,1.,.7,.12));c.scale(z+.10*br,z+.10*br);c.translate(-960,-(540-370*(1-sm(14,20,t))));scheibe(c,60+t-.5*br*max(0,t-30),v,0.);cockpit(c);vorn(c,dict(hebel=hb,ducken=.8*boun(t,31,1.,.6,.12)*(t>30)));spiegel(c,dict(lid=(kv([(0,.45),(5,.45),(8,.1),(16,.1),(20,.55)],t),)*2,px=kv([(0,0),(8,.0),(11,.9),(18,.9),(22,0)],t),ang=kv([(0,0),(8,.0),(14,.7),(20,1.)],t),low=.1,py=0.))
    return board(go,'#24555F')
# ================================================================== 8  out (0-112)
b8=lambda t:HALT-1500*(1-lin(-8,12,t))**2.4 if t<66 else HALT+2.3*(t-66)**2.1
def k8(t):
    if t<24: return 0.,0.
    u=lin(24,34,t);return 1434+0*u-150*u,1.
K8=Act(C0,[(0,dict(SCHRECK,hl=(-60.,-560.),hr=(150.,-600.),fl=(-90.,-50.,.5),fr=(60.,-70.,-.5))),(34,dict(pel=(-20.,-190.),chest=(40.,-320.),head=(90.,-396.),tilt=.3,hl=(-150.,-420.),bl=-1,kl='offen',hr=(200.,-330.),br=1,kr='offen',lid=(-1.,-1.),pr=.6,mouth='schrei',fr=(80.,0.,0.),fl=(-90.,0.,.4)),3,'snap'),(43,dict(STOLZ,yaw=-.8,px=-.6,lid=(-.2,-.2),mouth='o',ang=-.2),8,'pop'),(56,dict(yaw=-.8,px=-.7,hl=(-150.,-500.),bl=-1,kl='offen',al=-1.8,lid=(-.4,-.4),mouth='schrei',jaw=.7,brow=(12.,12.),ang=-.5),6,'snap'),(76,dict(pel=(0.,-226.),chest=(0.,-374.),head=(8.,-440.),tilt=.12,yaw=.6,hl=(-60.,-210.),hr=(76.,-208.),bl=1,br=-1,kl='ruhe',kr='ruhe',lid=(.3,.3),ang=-.9,px=.5,py=.3,mouth='runter',stache=-1.6),12,'soft')],x=lambda t:1220-250*sm(24,38,t)*1.,y=lambda t:GA-(196*(1-lin(24,34,t)**1.6)+40*sin(pi*lin(24,34,t))) if t>=24 else GA-196,sc=SA,face=lambda t:-1 if t<43 else 1)
def s8(t):
    bx=b8(t);tu=sm(13,19,t)*(1-sm(50,55,t));cam=(1.18-.12*sm(66,100,t),1130,590-40*sm(66,100,t));rk=-.018*boun(t,10,1.,.55,.12)*(t<66)+.010*sm(66,74,t)
    def stoss(c):                                                # an arm that helps him
        u=EASE['snap'](lin(20,25,t))*(1-lin(30,36,t));G=Pic(c,6.);a=(1716,440);b=(1700-120*u,430);u>.05 and G.group([(z,'#A98BEA') for z in handp(b,pi,'flach',1.,-1)]+[(tube([a,b],[19,16]),'#6A45B8')])
    ls=[]
    if t<25: ls.append(lambda c:(c.save(),c.translate(1634,700),c.scale(.80,.80),schaffner(c,{**C0,'yaw':-.6,'face':1,'lid':(-.4,-.4),'mouth':'o','px':0.,'brow':(10.,10.)}),c.restore()))
    if 36<=t<56: ls.append(lambda c:(c.save(),c.translate(1628,700),c.scale(-.80,.80),schaffner(c,{**C0,'set':'lila','spook':1.,'yaw':.8,'lid':(.45,.45),'mouth':'smile','hr':(120.,-470.),'br':1,'kr':'offen','ar':-1.5+.35*sin(t*.8)}),c.restore()))
    def go(c):
        aussen(c,t,cam,bx,tu,hinten=ls,raus=[stoss],vorne=[lambda c:tuerlicht(c,bx+1530,tu),lambda c:(boden(c,K8.x(t),GA+4,76,.4),K8.draw(c,t)) if t>=24 else None],rock=rk,rad=bx/110.)
        for i in range(4): staub(c,930+i*40,GA,(t-34-i)/13.,22,i,'#B9A9D8','#8C7AB8')
        for i in range(4): staub(c,bx+60-50*i,880,(t-68-3*i)/18.,30,i+5,'#8C7AB8','#6C5A9A')
    return board(go)
# ================================================================== 9  a very good conductor (0-84)
def F9p(t):
    b=t/12.;s=sin(pi*b);u=abs(s);i=int(b)%2;return dict(pel=(16*s,-226.-10*u),chest=(26*s,-382.-12*u),head=(34*s,-468.-14*u),tilt=.14*s,yaw=.6,hr=(190.,-330.+(30 if i else -20)*u),br=1,kr='griff',ar=-.1,punch=2,hl=(-150.,-430.+70*s),bl=-1,kl='offen',al=-1.7,lid=(1.,1.) if (t//24)%2 else (.3,.3),ang=-.1,brow=(10.,10.),mouth='smile',fr=(40.+30*max(0,s),-34*max(0,s),-.5*max(0,s)),fl=(-40.-20*max(0,-s),-30*max(0,-s),.3*max(0,-s)),stache=.8*s)
F9=Act({**C0,'set':'lila','spook':1.},[(0,F9p)],x=1560.,y=FLO,sc=SK_,face=-1)
def s9(t):
    cam=(1.27+.05*sm(0,84,t),1330,578)
    def go(c):
        kl=[k for k in range(6,84,12) if k<=t];n=len(kl);L=[lambda c:oma_(c,t,arm=1.,lid=(0.,0.) if t%50>3 else (1.,1.),mouth='smile',nod=.18*sin(pi*t/12.),px=.8,punched=True),lambda c:boden(c,1560,FLO+2,100),lambda c:F9.draw(c,t,po=.9*min(1.,((t-6)%12)/6.) if (t-6)%12<7 else .9)]
        def loch(c):                                             # it is mostly holes by now
            h=(118,-120);x,y=OMX+1.28*(h[0]+20),OY-1.28*146;G=Pic(c)
            for i in range(min(n,6)): G.fill(ell(x+(-9,8,-4,12,-12,3)[i]*1.1,y+(-20,-8,6,12,20,-30)[i]*.9,5.5,5.5),'#3A2C4A')
        L.append(loch)
        for k in kl: L.append(lambda c,k=k:loecher(c,OMX+190,OY-180,t-k,k,9,('#FBE6A8','#F4C04A','#8FF0D0')));(t-k<4) and L.append(lambda c,k=k:knall(c,OMX+178,OY-188,30+7*(t-k),64+9*(t-k),8,8.))
        drin(c,t+780,cam,L)
    return board(go)
# ================================================================== 10  in the morning (0-196)
b10=lambda t:-2700+(2700+HALT)*(1-(1-lin(18,54,t))**2.5) if t<158 else HALT+2.0*(t-158)**2.0
SCHL=dict(pel=(-46.,-120.),chest=(-46.,-270.),head=(-10.,-328.),tilt=.34,yaw=.6,fl=(64.,0.,0.),fr=(100.,0.,0.),dl=1,dr=1,kn=1,hl=(10.,-150.),kl='ruhe',al=.8,bl=1,hr=(46.,-150.),kr='ruhe',ar=.9,br=1,lid=(1.,1.),ang=0.,mouth='zu',stache=-1.3,brow=(4.,4.))
WACH=dict(SCHL,chest=(-50.,-280.),head=(-40.,-360.),tilt=-.08,lid=(-1.,-1.),pr=.7,mouth='o',brow=(14.,14.),stache=.4)
AUF=dict(yaw=.8,lid=(.2,.2),ang=-.4,px=.5,mouth='runter',hl=(-70.,-220.),hr=(80.,-220.),kl='ruhe',kr='ruhe',stache=-.8)
x10=lambda t:640+(1010-640)*sm(72,92,t)
GEH=lambda t:gang(t,20.,14.,D0=120.,lid=(.2,.2),ang=-.4,mouth='runter',stache=-.6)
BLATT=dict(HAND,hr=(180.,-420.),kr='griff',ar=-.5,lid=(-.2,-.2),ang=-.5,mouth='zu',brow=(12.,12.),px=.6,py=-.3,stache=0.)
K10=Act(C0,[(0,SCHL),(50,WACH,4,'snap'),(66,AUF,9,'pop'),(72,GEH,4,'lin'),(95,dict(AUF,px=.6,py=-.4),6,'soft'),(102,dict(SUCH(1),px=.4),6,'soft'),(110,dict(ARM_,hr=(120.,-280.),hl=(-120.,-280.)),7,'soft'),(119,dict(AUF,hr=(30.,-640.),br=-1,kr='griff',ar=-1.6,px=.2,py=-1.,lid=(-.5,-.5),mouth='o'),6,'pop'),(127,BLATT,7,'pop'),(142,dict(BLATT,mouth='smile',lid=(.0,.0),stache=1.2,hr=(150.,-440.)),6,'pop')],x=lambda t:x10(t)+0*t,y=lambda t:(GA-0) if t<148 else GA-0,sc=SA,face=1)
F10q=lambda t:{**C0,**HAND,'set':'lila','spook':1.,**(dict(lid=(.4,.4),ang=.5,mouth='zu') if t<131 else dict(hr=(196.,-330.),kr='griff',punch=2,po=.9*(1-lin(131,134,t)) if t<138 else .6,ar=.1,lid=(.2,.2),mouth='smile'))}
def blatt(c,x,y,a,s=1.,loch=False):
    G=Pic(c,5.);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(blob([(0,-34,0),(16,-22),(30,-20,0),(22,-4),(26,12,0),(8,14),(0,26,0),(-8,14),(-26,12,0),(-22,-4),(-30,-20,0),(-16,-22)]),'#F2A63C'),(tube([(0,20),(3,42)],[3,2.4]),'#B9702F')],[(blob([(0,-34,0),(0,26,0),(-40,20,0),(-40,-30,0)]),'#D9822F')]+([(ell(8,-4,6,6),'#6E3A2A')] if loch else []),lw=4.5);G.line([(0,-22),(0,18)],2.6,'#B9702F');c.restore()
def s10(t):
    bx=b10(t);tu=sm(58,65,t)*(1-sm(150,155,t));cam=(1.22-.02*sm(0,40,t),fit((1.2,900+300*sm(70,100,t)-0*t+60*sm(158,190,t),600),WS)[1],600-10*sm(60,90,t));rk=-.016*boun(t,54,1.,.55,.12)*(t<158)+.010*sm(158,166,t);ein=t>=144
    q=K10.pre(t);H_=K10.world((q['head'][0],q['head'][1]),t);w=K10.world(q['hr'],t)
    ls=[]
    if t>=62: ls.append(lambda c:(c.save(),c.translate(1660,704),c.scale(-.80,.80),schaffner(c,F10q(t)),c.restore()) if t<146 else None)
    if t>=144:
        u=lin(144,151,t);ls.append(lambda c:(c.save(),c.translate(1560+70*u,704+60*(1-u)-40*sin(pi*u)),c.scale(.80,.80),schaffner(c,{**C0,**AUF,'mouth':'smile','stache':1.,'fr':(50.,-60.*sin(pi*u),0.)}),c.restore()))
    def go(c):
        def boxen(c):
            if not ein: boden(c,K10.x(t)+(0 if t>64 else -20),GA+4,80,.3);K10.draw(c,t)
            if t<124: blatt(c,H_[0]+(-6+0*t)*1.,H_[1]-118-16+(6*sin(t*.2))*0+min(0,q['cap'][1])*.8,.5+q['tilt'],.92) if t>=0 else None
            elif t<144: blatt(c,w[0]+26,w[1]-24,.3+.1*sin(t*.3),1.15,t>=134)
            if t<48:                                             # somebody has moved in
                G=Pic(c,3.);x,y=H_[0]+30,H_[1]-60;[G.line([(x,y+i*9),(x+44,y-18+i*22),(x+86,y-30+i*26)],2.4,'#F6F1E6',(1,1),a=.85) for i in range(4)];[G.line([(x+20+j*26,y-8-j*8),(x+20+j*26,y+30+j*18)],2.,'#F6F1E6',(1,1),a=.7) for j in range(3)]
                if t>=4: z=((t-4)%30)/30.;G.group([(ell(H_[0]+70+30*z,H_[1]+10-90*z,6+12*z,6+12*z),'#CFE8F2')],lw=3.5) if z<.8 else None
        aussen(c,t,cam,bx,tu,True,hinten=ls,vorne=[lambda c:tuerlicht(c,bx+1530,tu,True),boxen],rock=rk,rad=bx/110.)
        if 134<=t<139: knall(c,w[0]+30,w[1]-20,30+7*(t-134),64+10*(t-134),9,8.)
        for i in range(4): staub(c,bx+60-50*i,880,(t-160-3*i)/18.,30,i+5,'#F6DCC4','#D9A58E')
    return board(go,'#F9B98A')
# ================================================================== 11  a passenger (0-96)
SIT=dict(pel=(0.,-24.),chest=(-6.,-172.),head=(8.,-256.),yaw=.7,fl=(118.,166.,0.),fr=(150.,166.,0.),dl=1,dr=1,kn=-1,hl=(52.,-60.),kl='ruhe',bl=1,al=.6,hr=(120.,-190.),br=1,kr='griff',ar=-.5,lid=(.1,.1),px=.6,py=-.1,ang=-.4,mouth='smile',brow=(12.,12.),stache=1.2)
K11=Act({**C0,'bag':False},[(0,SIT),(30,dict(SIT,hr=(104.,-110.),px=-.6,yaw=-.2,head=(2.,-256.),lid=(.3,.3)),8,'soft'),(58,dict(SIT,lid=(.96,.96),hr=(100.,-100.),tilt=-.10,head=(-4.,-254.),px=.2,yaw=.5),12,'soft')],x=NX-6,y=OY,sc=SK_)
F11=Act({**C0,'set':'lila','spook':1.},[(0,lambda t:gang(t,9.,24.,punch=2,lid=(.4,.4),mouth='smile'))],x=lambda t:1980+9*t,y=FLO,sc=SK_,face=1)
def s11(t):
    cam=(1.42-.22*sm(20,80,t),1560+10*sm(20,80,t),590)
    q=K11.pre(t);w=K11.world(q['hr'],t);u=sm(24,40,t)
    def go(c):
        L=[lambda c:oma_(c,t,punched=True,arm=0.),lambda c:K11.draw(c,t),lambda c:blatt(c,w[0]+24,w[1]-26,.2+.08*sin(t*.2),1.2,True),lambda c:boden(c,F11.x(t),FLO+2,96),lambda c:F11.draw(c,t)]
        drin(c,t+1100,fit(cam),L,tag=True)
    o=board(go)
    if t>=78:                                                    # the picture closes round him
        r=1250*(1-sm(78,92,t));k,cx,cy=fit(cam);X,Y=960+(NX+60-cx)*k,540+(500-cy)*k
        o=board(lambda c:(c.drawImage(skia.Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGR2BGRA),skia.kBGRA_8888_ColorType),0,0),c.save(),c.clipPath(ell(X,Y,max(.1,r),max(.1,r)),skia.ClipOp.kDifference,True),Pic(c).fill(R4(0,0,W,H),'#17142A'),c.restore()))
    return o
SEQ=[(s1,104),(s2,112),(s3,100),(s4,214),(s5,84),(s6,262),(s7,54),(s8,112),(s9,84),(s10,196),(s11,106)]
ST=np.cumsum([0]+[n for _,n in SEQ]);N=int(ST[-1])
def frame(f): i=int(np.searchsorted(ST,f,side='right'))-1;return SEQ[i][0](f-int(ST[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}bus1_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'b1.txt','w').write(''.join(f"file 'bus1_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'b1.txt','-c','copy',OUT+'bus1.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(ST[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
