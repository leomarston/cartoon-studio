"""rostig.py: "Knight shift 2: Rust". python3 rostig.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/rostig.mp4
It's raining, and there's one bottle of oil. What comes in through the window eats iron. He's made of iron"""
import saal as S_
S_.BI=[1590.,2440.]
from rost import *
from nacht import BY,KZ,ruckeln,staub,puste,klatsch,stern,funkel,striche,WACHE,marsch,bein2,zug,sog,fuesse,hand_
OUT='/home/claude/test/';FX_=620.                                # where the family hangs
def bahn(T,*K):
    v=K[0][1]
    for a,b in zip(K,K[1:]):
        if T>=a[0]: u=EASE[b[2] if len(b)>2 else 'soft'](lin(a[0],b[0],T));v=tuple(lerp(p,q,u) for p,q in zip(a[1],b[1])) if isinstance(b[1],tuple) else lerp(a[1],b[1],u)
    return v
def flach(c,t,cl,cd,x=960,y=540,n=16,dr=.01): c.clear(col(cl));G=Pic(c);[G.fill(poly([(x,y),polar((x,y),k*2*pi/n+t*dr,1900),polar((x,y),k*2*pi/n+pi/n+t*dr,1900)]),cd) for k in range(n)]
def nacht(c,a,cl='#0C0A2A'):
    if a>.01: c.save();c.resetMatrix();Pic(c).fill(R4(-300,-300,2600,1800),cl,a);c.restore()
def fensterform(x): return blob([(x-88,580,0),(x-88,232,0),(x-76,156),(x,96),(x+76,156),(x+88,232,0),(x+88,580,0)])
def halle(c,t,weg=0.,auf=0.,px=0.,ab=0.,regen_=1,std=1.,**k):
    """the hall, with rain. weg: how much of the family one can see. auf: the window's open"""
    saal(c,0,t,ab,std,podest_=k.pop('podest_',1),blick=k.pop('blick',None),tisch_=1,**k)
    if regen_:
        for x in(930.,1880.,-60.):
            G=Pic(c);c.save();c.clipPath(fensterform(x),True);G.fill(R4(x-100,60,200,540),'#101A4A',.45);regen(c,t,26,x-120,60,x+120,600,.75);c.restore();[G.line(P,5.,TK,(1,1),sm=False) for P in([(x,98),(x,580)],[(x-88,250),(x+88,250)],[(x-88,415),(x+88,415)])] if not(auf and x==930.) else None
    if auf: offen(c,t,auf)
    familie(c,FX_,330.,1.,weg,t,px)
def offen(c,t,u,x=930.):
    G=Pic(c,4.8);c.save();c.clipPath(fensterform(x),True);G.fill(R4(x-100,60,200,540),'#16205C');G.fill(ell(x+20,250,60,60),'#C9D6FF',.9);G.fill(poly([(x-100,600),(x-100,520),(x-40,480),(x+20,520),(x+100,470),(x+100,600)]),'#0D1238');regen(c,t,30,x-120,60,x+120,600,.9,-.4);c.restore()
    for sg in(-1,1): w=88*(1-.72*u);x0=x+sg*88;P=[(x0,232),(x0-sg*w,232-46*u),(x0-sg*w,580+40*u),(x0,580)];G.group([(poly(P),'#8C7BC4')],lw=4.8);Q=lambda a,b:lin2(lin2(P[0],P[1],a),lin2(P[3],P[2],a),b);[G.group([(poly([Q(.14,v0),Q(.86,v0),Q(.86,v1),Q(.14,v1)]),'#4A62B8')],lw=3.4) for v0,v1 in((.05,.48),(.54,.95))]
    for sg in(-1,1): f=lambda k:30*sin(t*.55+k)+(40+20*sin(t*.3))*1.;G.group([(blob([(x+sg*96,50,0),(x+sg*190,50,0),(x+sg*182+f(0)*.5,260),(x+sg*200+f(1)+60,480),(x+sg*210+f(2)*1.6+120,620,0),(x+sg*130+f(2)*1.4+90,640,0),(x+sg*130+f(1)*.9+40,430),(x+sg*110+f(0)*.3,240)]),TEP)],[(blob([(x+sg*150,50,0),(x+sg*200,50,0),(x+sg*210+f(1)+80,480),(x+sg*230+f(2)*1.6+130,650,0),(x+sg*175+f(2)*1.5+110,650,0),(x+sg*160+f(1)+50,440)]),TEPD)],lw=4.6)
def tropfen(c,x,y,s=1.,lang=1.,cl='#BFE6FF'): G=Pic(c,3.6*s**.5);c.save();c.translate(x,y);c.scale(s,s);G.group([(blob([(0,-34*lang,0),(9,-12),(15,4),(0,18),(-15,4),(-9,-12)]),cl)],[(blob([(-20,8,0),(0,4),(20,10,0),(20,30,0),(-20,30,0)]),'#6FB0E8')]);G.fill(ell(-5,2,3,5),'#FFFFFF');c.restore()
# ------------------------------------------------------------------ straight down
def boden_oben(c,x0=-1600,x1=1600):
    G=Pic(c,5.);G.fill(R4(-3000,-2200,6000,4400),'#4B3F7E')
    for i in range(-12,13):
        for j in range(-9,10): (i+j)%2 and G.fill(R4(i*190,j*190,190,190),'#5E5096')
    G.fill(R4(-3000,240,6000,560),TEP);[G.fill(R4(-3000,y,6000,12),GO,.85) for y in(270,758)];G.fill(R4(-3000,-1100,6000,500),W1D);G.fill(R4(-3000,-610,6000,40),HO);G.fill(R4(-3000,-572,6000,14),DU,.5)
def ritter_oben(c,x,y,t,a=0.,s=1.,blick=0.,feder=1,arme=0.,rost_=0.):
    """from above there's mostly shoulders"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,5.)
    f=lambda cl:mixc(cl,RO,rost_)
    for sg in(-1,1): w=(sg*(150+10*arme),70-150*arme);G.group([(tube([(sg*104,10),(sg*(150+20*arme),40-70*arme),w],[26,22,18]),f(ST))],[(tube([(sg*104-8,20),(sg*(150+20*arme)-6,50-70*arme),(w[0]-6,w[1]+6)],[15,13,10]),f(STD))]);G.group([(ell(w[0],w[1],26,28),f(ST))],[(ell(w[0]-8,w[1]+9,22,22),f(STD))])
    G.group([(ell(0,0,100,66),f(ST))],[(ell(-20,22,100,60),f(STD))]);[G.group([(ell(sg*92,-2,50,52),f(ST))],[(ell(sg*92-14,14,48,46),f(STD)),(tube([(sg*50,-30),(sg*46,0),(sg*52,30)],[4,4,4]),GO)]) for sg in(-1,1)]
    G.group([(ell(0,8,56,58),f(ST))],[(ell(-16,24,56,52),f(STD)),(tube([(0,-60),(0,70)],[7,7],False),GO)]);feder and G.group([(tube([(0,6),(-30+8*sin(t*.2),-60),(-20,-120),(30,-160)],[14,30,32,14]),FEU)],[(tube([(10,10),(-14,-54),(-4,-112),(40,-150)],[8,16,18,8]),FEUD)]);c.restore()
def podest_oben(c,x,y): G=Pic(c,5.);G.group([(R4(x-180,y-150,360,300),'#A79BD0')],[(R4(x-180,y+110,360,60),'#7A6DAE')]);G.group([(R4(x-160,y-130,320,250),'#C9BEEA')],lw=4.)
STARR=dict(ar=((106.,-258.),(124.,-204.)),wr=-1.5,schwert=None)
OHNE={k:v for k,v in WACHE.items() if k not in('schwert',)}
# ================================================================== 1  one drop (0-184)
def a1(t):
    if t<16:                                                     # up there
        def go(c):
            c.save();z=2.2;c.translate(960,1900);c.scale(z,z);c.translate(-PX-60,-560);halle(c,t);c.restore();nacht(c,.55);G=Pic(c,7.);G.group([(R4(-40,-60,2000,330),'#4E3040')],[(R4(-40,170,2000,120),'#2E1C30')]);[G.line([(R_*300-100,30+(R_%3)*50),(R_*300+120,34+(R_%3)*50)],5.,'#2E1C30') for R_ in range(8)];G.group([(ell(960,262,150,34),'#38283E')],lw=.01);u=lin(0,12,t);h=30+80*u;v=max(0,t-12)
            G.group([(blob([(880,268,0),(930,276),(944-10*u,276+h*.5),(960,276+h*1.1),(976+10*u,276+h*.5),(990,276),(1040,268,0)]),'#BFE6FF')],[(blob([(880,290,0),(960,276+h*.5),(1040,290,0),(1040,500,0),(880,500,0)]),'#6FB0E8')]) if v<=0 else (G.group([(blob([(910,268,0),(960,290+20/(v+1)),(1010,268,0)]),'#BFE6FF')]),tropfen(c,960,390+v*v*34,3.6,1.+v*.12))
        return board(go)
    if t<34:                                                     # and down there
        T=t-16;u=EASE['in'](lin(0,17,T));z=lerp(.34,1.9,u)
        def go(c):
            c.translate(960,540);c.rotate(-14+22*u);c.scale(z,z);c.translate(0,-6);boden_oben(c);podest_oben(c,0,30);ritter_oben(c,0,0,t);nacht(c,.30*(1-u));c.resetMatrix();striche_=Pic(c);[striche_.line([polar((960,540),k*pi/6+.2,lerp(500,900,((T*2.+k*5)%12)/12.)),polar((960,540),k*pi/6+.2,lerp(560,1100,((T*2.+k*5)%12)/12.))],5.,'#DDEBFF',(.3,1),.35,sm=False) for k in range(12)];G=Pic(c,5.);r=lerp(66,30,u);G.group([(ell(960,540,r,r),'#BFE6FF')],[(ell(950,552,r,r),'#6FB0E8')]);G.fill(ell(950-r*.2,532-r*.2,r*.2,r*.24),'#FFFFFF')
        return board(go)
    if t<100:                                                    # that arm
        T=t-34;p1,p2,p3=30,38,46;zi=.028*sin(T*2.9);ro=bahn(T,(0,0.),(17,0.),(19,.16,'pop'),(30,.52),(56,.60))
        S=Rr([(0,dict(OHNE,lid=(1.,1.))),(4,dict(OHNE,lid=(.0,1.),py=-.8,br_=3.,mu=-.2),2,'snap'),(9,dict(OHNE,lid=(0.,0.),py=-.9,mu=-.4),3,'pop'),(18,dict(OHNE,lid=(-.1,-.1),py=.9,px=.8,pu=.8,mu=-.8,ti=.08),2,'snap'),(26,dict(OHNE,lid=(.1,.1),py=.7,px=.8,mu=-.3,an=.8,sp=((0.,-180.),(0.,-216.),(2.,-284.),(2.,-338.)),hd=(4.,-378.),ti=.1),3,'pop'),(p1-2,dict(OHNE,al=((-20.,-250.),(66.,-226.)),pl='griff',wl=.3,vl=1,lid=(.3,.3),mu=-1.,ae='',ti=.1,sp=((-6.,-184.),(-6.,-220.),(-14.,-288.),(-16.,-342.)),hd=(-16.,-380.)),3,'snap'),(p2,dict(OHNE,al=((-20.,-250.),(60.,-226.)),pl='griff',wl=.3,vl=1,ae='zu',mu=-1.,ti=-.22,sp=((-10.,-184.),(-16.,-220.),(-34.,-286.),(-42.,-338.)),hd=(-52.,-374.)),2,'snap'),(p3,dict(OHNE,ar=((112.,-330.),(100.,-430.)),wr=-1.5,pr='offen',al=((-84.,-300.),(-120.,-350.)),pl='offen',wl=-2.2,vl=0,lid=(-.2,-.2),pu=1.,mu=-.9,ti=.12),2,'pop'),(54,dict(OHNE,ar=((112.,-330.),(100.,-430.)),wr=-1.5,pr='offen',al=((-84.,-250.),(-66.,-180.)),lid=(.45,.45),px=0.,ya=0.,mu=-.7,an=-.1),3,'snap'),(60,dict(OHNE,ar=((120.,-370.),(60.,-404.)),wr=pi,pr='flach',lid=(.45,.45),px=0.,ya=0.,mu=-.7,an=-.1,al=((-84.,-250.),(-66.,-180.))),2,'hau')],x=PX,y=GY-PH,sc=1.12)
        def go(c):
            sh=ruckeln(T,p3,62,s=9.);KZ(c,bahn(T,(0,2.5),(14,2.5),(20,1.85)),PX+bahn(T,(0,20.),(14,30.),(20,50.))+sh[0],GY-PH-bahn(T,(0,430.),(14,420.),(20,300.))+sh[1]);halle(c,t);zt=(zi if T in range(p1,p1+6) or T in range(p2,p2+6) else 0.);S.draw(c,T,ro_ar=ro,vi=EASE['snap'](lin(61,63,T)),**(dict(ti=float(S.at(T)['ti'])+zt) if zt else {}))
            hx,hy=PX+18*1.12,GY-PH-464*1.12;klatsch(c,hx,hy,T,70.,8,'#DFF2FF',7.);7<=T<17 and tropfen(c,PX+136,GY-PH-lerp(780,250,EASE['in'](lin(7,17,T))),.8,1.4);klatsch(c,PX+136,GY-PH-240,T-17,52.,7,'#DFF2FF',6.);[klatsch(c,PX+110,GY-PH-240,T-p,60.,6,ROL,6.) for p in(p1,p2)];klatsch(c,PX+110,GY-PH-300,T-p3,110.,9,ROL,8.);klatsch(c,PX+26,GY-PH-420,T-62,90.,9)
        return board(go)
    if t<150:                                                    # there's something for that
        T=t-100;ro=bahn(T,(0,.60),(19,.6),(34,0.));vi=1. if T<10 else max(0.,1-(T-10)/3.);pu_=20<=T<34
        S=Rr([(0,dict(OHNE,ar=((120.,-370.),(60.,-404.)),wr=pi,pr='flach',lid=(.45,.45),px=0.,ya=0.,mu=-.7,al=((-84.,-250.),(-66.,-180.)))),(8,dict(OHNE,ar=((116.,-330.),(150.,-400.)),wr=-1.1,pr='offen',lid=(.2,.2),px=.8,py=.8,ya=.7,mu=-.2,al=((-84.,-250.),(-66.,-180.))),4,'pop'),(20,dict(OHNE,ar=((116.,-300.),(172.,-330.)),wr=-.4,pr='offen',lid=(.5,.5),px=.8,py=.4,ya=.7,mu=.5,al=((-84.,-250.),(-66.,-180.))),4,'pop'),(35,dict(OHNE,ar=((110.,-320.),(150.,-390.)),wr=-1.2,pr='offen',ae='stern',ya=.5,mu=1.,al=((-84.,-250.),(-66.,-180.)),br_=5.),3,'pop'),(41,dict(OHNE,ar=((120.,-250.),(172.,-240.)),wr=.0,pr='griff',ae='froh',px=.8,ya=.7,mu=1.,sp=((0.,-186.),(4.,-224.),(16.,-290.),(26.,-342.)),hd=(40.,-380.),ti=.1),3,'pop')],x=PX,y=GY-PH,sc=1.12)
        sx=bahn(T,(0,1300.),(12,PX+330.,'soft'));pol=(PX+172+26*cos(T*1.5),GY-PH-330*1.12+30*sin(T*1.5));H=bahn(T,(0,(1330.,700.)),(12,(PX+360,480.)),(17,(PX+190,GY-PH-420*1.12)),(20,(PX+190,GY-PH-420*1.12)))
        def go(c):
            KZ(c,bahn(T,(0,1.35),(14,1.6)),bahn(T,(0,PX+200.),(14,PX+130.)),bahn(T,(0,590.),(14,560.)));halle(c,t);S.draw(c,T,ro_ar=ro,vi=vi)
            if T<18: arm_sauger(c,sx,BY,(H[0],H[1],-.7,'griff'),T,1.25,halt=lambda c,w:flasche(c,w[0]+(20 if T<14 else -30),w[1]-(38 if T<14 else 4),1.,.3 if T<14 else -1.9,.72,T,1 if T<14 else 0),px=-.8,py=-.6,sq=1.)
            elif T<36: arm_sauger(c,sx,BY,(pol[0]+44,pol[1]-10,2.7,'flach'),T,1.25,halt=lambda c,w:lappen(c,w[0]-34,w[1]+6,1.25,T*1.5),px=-.8,py=-.9,froh=T>30)
            else: arm_sauger(c,sx,BY,(PX+226,GY-PH-268+(18*sin(T*1.4) if T>42 else 0),pi,'griff') if T>=39 else (PX+320,420.,-1.4,'offen'),T,1.25,px=-.8,py=-.9,froh=1)
            16<=T<20 and tropfen(c,PX+178,GY-PH-lerp(400,350,lin(16,20,T))*1.12,.5,1.2,OEL);funkel(c,PX+186,GY-PH-330*1.12,T-34,150.,11);T>=34 and T<41 and klatsch(c,PX+178,GY-PH-330*1.12,T-34,110.,10,w=9.)
        return board(go)
    if t<166:                                                    # and that's what there is of it
        T=t-150;v=.62
        def go(c): flach(c,t,'#2C4C8E','#3A60AC',960,560);G=Pic(c,8.);z=1+.012*T;c.translate(960,560);c.scale(z,z);c.translate(-960,-560);a=.32*sin(T*.9)*math.exp(-T*.10);flasche(c,960,600,5.6,a,v,T*1.6);w=(960+cos(a+pi/2)*330,600+sin(a+pi/2)*250);putzhand(Pic(c,7.),(960+20,860),-1.5,'griff',5.4,-1);funkel(c,1090,430,T-6,120.,10)
        return board(go)
    T=t-166                                                      # and that's the family
    S=Rr([(0,dict(WACHE,schwert=None,lid=(.2,.2),mu=.7,ya=.9,px=.8,py=-.2)),(8,dict(WACHE,schwert=None,lid=(1.,1.),mu=.9,ya=.9,ar=((116.,-330.),(70.,-396.)),wr=-2.7,pr='flach',sp=((0.,-188.),(-2.,-228.),(-4.,-298.),(-4.,-354.)),hd=(-2.,-396.)),3,'hau')],x=PX,y=GY-PH,sc=1.12)
    def go(c): u=EASE['soft'](lin(12,34,T));KZ(c,lerp(1.45,2.5,u),lerp(PX+160,FX_+10,u),lerp(470,340,u));halle(c,t);S.draw(c,T);funkel(c,FX_+22,300,T-24,40.,10)
    return board(go)
# ================================================================== 2  it's come for the iron (0-132)
def eisenleuchter(c,x,y,t,u=0.,weg=0.):
    """black iron. u: how far up it's gone already. weg: how much has come down"""
    if weg<1:
        f=lambda:(lambda G:(G.group([(tube([(x,y),(x,y-250)],[9,7],False),KE)],[(tube([(x-5,y),(x-4,y-250)],[4,3],False),KED)],lw=4.),G.group([(blob([(x-54,y,0),(x-24,y-22),(x+24,y-22),(x+54,y,0)]),KE)],lw=4.),G.group([(tube([(x-92,y-262),(x-60,y-228),(x,y-236),(x+60,y-228),(x+92,y-262)],[7]*5),KE)],lw=4.),[(G.group([(R4(x+v-20,y-268,40,11),KE)],lw=3.6),G.group([(R4(x+v-12,y-330,24,62),'#FBF3DC')],[(R4(x+v-12,y-330,8,62),'#D6C6A8')],lw=3.6)) for v in(-92,0,92)]))(Pic(c,4.6))
        c.save();weg and c.clipRect(skia.Rect.MakeLTRB(x-200,y-400,x+200,y-0) if weg<=0 else skia.Rect.MakeLTRB(x-200,y-340*(1-weg),x+200,y+20));f();c.restore()
        if u>0: c.save();c.clipRect(skia.Rect.MakeLTRB(x-200,max(y-340*u,y-268 if u>.79 else y-900),x+200,y-0+20));weg and c.clipRect(skia.Rect.MakeLTRB(x-200,y-340*(1-weg),x+200,y+20));k=skia.Paint();k.setColorFilter(rostfilter());c.saveLayer(None,k);f();c.restore();c.restore()
    if 0<weg<1.4: G=Pic(c);[G.fill(ell(x+R.uniform(-90,90)*(.4+.6*w_),y-340*(1-weg)*(1-w_)-4,R.uniform(3,9),R.uniform(3,8)),(RO,ROD,ROL)[i%3]) for i in range(40) for R in(random.Random(i),) for w_ in(min(1.,max(0.,((weg*30+i*3)%16)/16.)),)]
def a2(t):
    if t<26:                                                     # the window
        T=t;H=6;u=EASE['pop'](lin(H,H+4,T)) if T>=H else 0.
        def go(c): sh=ruckeln(T,H,s=20.);KZ(c,1.35+.004*T,930+sh[0],400+sh[1]);halle(c,t+200,auf=max(0.,u) if T>=H else 0.);T<H and Pic(c).fill(fensterform(930),'#DDEBFF',.25*lin(2,5,T));klatsch(c,930,340,T-H,330.,12,w=12.);[(lambda R:Pic(c).fill(ell(930+R.uniform(-60,60)+(T-H)*R.uniform(-26,30),300+R.uniform(-150,150)+(T-H)*R.uniform(6,20),10,5,R.uniform(0,3)+T*.3),('#5F9A6E','#8FBF6A')[i%2]))(random.Random(i)) for i in range(16) if T>=H]
        return board(go)
    if t<52:                                                     # somebody's standing in it
        T=t-26;S=Di([(0,dict(al=((-96.,-150.),(-104.,-70.)),ar=((150.,-160.),(176.,-70.)),sq=.9)),(12,dict(al=((-60.,-260.),(-130.,-330.)),ar=((170.,-270.),(250.,-340.)),wl=-2.,wr=-1.1,J=1.,an=1.,sq=1.08),4,'pop'),(20,dict(al=((-96.,-120.),(-104.,-40.)),ar=((150.,-120.),(176.,-40.)),sq=.74,J=.1),3,'snap')],x=930.,y=596.,sc=.62,zwei=1)
        def go(c):
            z=bahn(T,(0,2.1),(26,2.4));KZ(c,z,930,430);halle(c,t+200,auf=1.);nacht(c,.50);c.save();c.clipRect(skia.Rect.MakeLTRB(842,60,1018,606),True) if 0 else None;y=596.+(0 if T>=4 else (4-T)*70)
            k=skia.Paint();k.setColorFilter(skia.ColorFilters.Blend(col('#0B0920'),skia.BlendMode.kSrcIn));c.saveLayer(None,k);S.draw(c,T,wisch=0.);c.restore();c.restore();q=S.at(T);w=S.welt(T,tuple(q['hd']));G=Pic(c)
            if T>=6: [G.fill(ell(w[0]+(14+sg*27)*.62,w[1]-30*.62,8.5,9.5 if T not in(9,10) else 1.),'#FFB03A') for sg in(-1,1)];q['J']>.4 and G.fill(blob([(w[0]-26,w[1]+18,0),(w[0]+38,w[1]+18,0),(w[0]+30,w[1]+18+46*float(q['J'])),(w[0]-18,w[1]+18+46*float(q['J']))]),'#C8402E')
        return board(go)
    if t<96:                                                     # from down here it's a lot of it
        T=t-52;l=5;s1,s2=14,24;gr=26
        def go(c):
            sh=ruckeln(T,l,s1,s2,s=16.);himmelblau=Pic(c);himmelblau.fill(R4(-40,-40,2000,860),W1D);[himmelblau.fill(poly([(960+(k-6)*300,-40),(960+(k-6)*300+150,-40),(960+(k-6)*150+75,800),(960+(k-6)*150,800)]),W1,.6) for k in range(13)];c.translate(*sh);G=Pic(c,5.);G.fill(R4(-40,790,2000,400),TEP);G.fill(poly([(-40,790),(1960,790),(1960,806),(-40,806)]),HO);G.fill(poly([(-40,1010),(1960,1010),(1960,1034),(-40,1034)]),GO,.85);G.fill(poly([(300,60),(620,60),(700,790),(120,790)]),'#BFD6FF',.10)
            # what's under its feet stays that way
            for a,x in((l,700),(s1,980),(s2,1240)):
                if T>=a: u=EASE['pop'](lin(a,a+6,T));G.fill(zacken(x,930,170*u,34*u,16,.1,a,.3),RO);G.fill(zacken(x+10,936,120*u,20*u,12,.1,a+1,.3),ROD)
            lx=1650;roest=EASE['soft'](lin(gr+1,gr+9,T));weg=lin(gr+10,gr+16,T)
            c.save();c.translate(lx,960);c.scale(2.1,2.1);c.translate(-lx,-960);eisenleuchter(c,lx,960,T,roest,weg);c.restore()
            x=bahn(T,(0,620.),(l+3,620.),(s1,900.,'soft'),(s1+4,900.),(s2,1130.,'soft'));y=930.-(max(0,l-T))*170-(60*sin(pi*lin(s1-6,s1,T)) if T<s1 else 50*sin(pi*lin(s2-6,s2,T)))
            S=Di([(0,dict(sq=1.1)),(l,dict(sq=.72),2,'snap'),(l+3,dict(),4,'pop'),(s1-6,dict(ar=((190.,-200.),(230.,-110.)),wr=1.,sq=1.05),4),(s1,dict(sq=.9),2,'snap'),(s2-6,dict(ar=((190.,-200.),(230.,-110.)),wr=1.),4),(s2,dict(sq=.94),2,'snap'),(gr,dict(ar=((190.,-200.),(216.,-70.)),wr=.5,J=.6,px=.9,py=.6),2,'snap'),(gr+12,dict(hd=(150.,-200.),ti=.3,J=1.,ar=((190.,-180.),(210.,-60.))),4,'pop'),(gr+16,dict(hd=(110.,-270.),ti=-.1,J=.0,lid=(.7,.7)),2,'snap')],x=x,y=y,sc=2.1,zwei=1);S.draw(c,T,None);klatsch(c,lx,900,T-gr,150.,9,ROL)
        return board(go)
    T=t-96                                                       # and who's on duty
    vi=EASE['snap'](lin(27,29,T))
    S=Rr([(0,dict(OHNE,lid=(.0,.0),px=.9,ya=.8,mu=-.4,br_=5.)),(6,dict(OHNE,lid=(.2,.2),px=.9,ya=.8,mu=-.3,an=1.,sp=((0.,-180.),(0.,-216.),(6.,-282.),(10.,-336.)),hd=(18.,-374.)),3,'pop'),(10,dict(OHNE,lid=(.1,.1),an=.9,ya=.8,mu=.3,sp=((10.,-196.),(14.,-234.),(24.,-302.),(30.,-356.)),hd=(40.,-398.),ll=bein2((-8.,-190.),(-60.,-70.)),lr=bein2((30.,-190.),(90.,-90.)),al=((-90.,-300.),(-130.,-350.)),wl=-2.4,ar=((116.,-300.),(150.,-350.)),wr=-1.),3,'hau'),(16,dict(OHNE,sq=.8,an=.9,ya=.8,lid=(.2,.2)),2,'snap'),(18,dict(R0,ya=.8,an=1.,lid=(.2,.2),mu=.2,ar=((10.,-260.),(-34.,-210.)),pr='griff',wr=2.4,al=((-90.,-250.),(-80.,-170.))),4,'pop'),(23,dict(R0,ya=.85,an=1.,lid=(.2,.2),mu=.4,sp=((-6.,-176.),(4.,-214.),(18.,-282.),(28.,-334.)),hd=(44.,-372.),ar=((120.,-300.),(170.,-350.)),wr=-.9,schwert=-1.0,al=((-80.,-280.),(-120.,-330.)),pl='offen',wl=-2.4,ll=((-60.,-110.),(-90.,-60.),(-94.,-14.)),lr=((70.,-116.),(66.,-60.),(86.,-14.)),rock=-.3),3,'hau')],x=lambda T:bahn(T,(0,PX),(9,PX),(16,PX+190.,'soft')),y=lambda T:bahn(T,(0,GY-PH),(9,GY-PH),(16,BY,'in'))-50*sin(pi*lin(9,16,T)),sc=1.12)
    def go(c): sh=ruckeln(T,16,28,s=12.);KZ(c,1.42,PX+190+sh[0],590+sh[1]);halle(c,t+200,auf=1.);zug(c,S,T) if 23<=T<27 else None;zx=PX-190;arm_sauger(c,zx+(6*sin(T*2.9) if T>20 else 0),BY+34,(zx-10,GY-240,-1.3,'griff'),T,1.1,px=.9 if T%14<9 else -.2,py=-.7,halt=lambda c,w:flasche(c,w[0]+12,w[1]-34,1.,.2,.68,T));S.draw(c,T,vi=vi);staub(c,PX+190,BY,(T-16)/12.,56.);T>=28 and klatsch(c,S.welt(T,(70.,-372.))[0],GY-PH-280,T-28,100.,9)
    return board(go)

# ================================================================== 3  every blow costs him something (0-258)
HOCHS=dict(R0,ya=.85,an=1.,lid=(.2,.2),vi=1.,sp=((-6.,-182.),(-6.,-222.),(-2.,-292.),(0.,-346.)),hd=(8.,-388.),ar=((60.,-380.),(-10.,-450.)),wr=-2.5,schwert=-2.6,al=((-60.,-360.),(-30.,-440.)),pl='griff',wl=-1.,rock=-.4)
HIEB=dict(R0,ya=.9,an=1.,vi=1.,sp=((-20.,-160.),(0.,-196.),(34.,-258.),(54.,-308.)),hd=(76.,-342.),ti=.16,ar=((110.,-240.),(170.,-200.)),wr=.3,schwert=.25,al=((90.,-220.),(150.,-196.)),pl='griff',wl=.3,vl=1,ll=((-70.,-104.),(-110.,-60.),(-124.,-14.)),lr=((70.,-116.),(72.,-60.),(90.,-14.)),rock=.4)
ZIEH=dict(R0,ya=.9,vi=0.,ae='zu',mu=-1.,sp=((-60.,-150.),(-66.,-188.),(-64.,-258.),(-56.,-312.)),hd=(-56.,-350.),ti=-.2,ar=((20.,-250.),(84.,-256.)),wr=-.05,schwert=0.,al=((10.,-226.),(66.,-238.)),pl='griff',wl=-.1,vl=1,ll=((-30.,-100.),(-40.,-56.),(-62.,-14.)),lr=((40.,-150.),(80.,-120.),(130.,-110.)),fr=-1.1,rock=-.2)
DU_=dict(R0,ya=.8,sp=((-20.,-120.),(-6.,-150.),(24.,-206.),(40.,-246.)),hd=(56.,-282.),ti=.16,ll=((-64.,-84.),(-60.,-44.),(-70.,-14.)),lr=((60.,-90.),(66.,-46.),(60.,-14.)),al=((-40.,-150.),(0.,-110.)),ar=((90.,-170.),(100.,-120.)),wl=.8,wr=1.,lid=(.2,.2),an=.8,mu=-.4)
FAUST_=dict(R0,ya=.9,an=1.,lid=(.2,.2),mu=-.6,sp=((-16.,-172.),(2.,-208.),(32.,-272.),(48.,-324.)),hd=(68.,-360.),ti=.1,ar=((120.,-266.),(186.,-250.)),wr=0.,al=((-50.,-240.),(-90.,-240.)),wl=3.,ll=((-64.,-104.),(-100.,-60.),(-112.,-14.)),lr=((60.,-112.),(60.,-60.),(74.,-14.)))
D_HOCH=dict(al=((-60.,-290.),(-110.,-390.)),wl=-1.9,ar=((222.,-244.),(268.,-370.)),wr=-1.3,J=1.,an=1.,hd=(120.,-290.),ti=-.12)
D_RUNTER=dict(ar=((200.,-170.),(250.,-40.)),wr=1.2,sp=((0.,-96.),(24.,-150.),(66.,-200.),(104.,-226.)),hd=(150.,-216.),J=.4,an=1.)
D_WISCH0=dict(ar=((30.,-310.),(-70.,-370.)),wr=-2.8,J=.3,an=1.);D_WISCH=dict(ar=((190.,-210.),(290.,-190.)),wr=.1,sp=((0.,-100.),(20.,-156.),(58.,-212.),(94.,-242.)),hd=(136.,-240.),J=.9,an=1.)
D_AU=dict(sp=((-10.,-104.),(-6.,-164.),(-10.,-234.),(6.,-276.)),hd=(24.,-296.),ti=-.3,lid=(.95,.95),J=.7,an=-.4,ar=((130.,-230.),(190.,-270.)),wr=-.6,al=((-110.,-200.),(-170.,-240.)),wl=2.6)
D_KIND=dict(lid=(-.3,-.3),an=-.5,pu=1.35,J=.06,px=.2,py=.8,hd=(110.,-256.),ti=.12)
def kampf(c,t,z,X,Y,flat=None,sh=(0,0),a=0.):
    if flat: flach(c,t,*flat);KZ(c,z,X+sh[0],Y+sh[1],a)
    else: KZ(c,z,X+sh[0],Y+sh[1],a);halle(c,t+332,auf=1.)
def b1(t):
    if t<22:                                                     # there's a lot of it
        S=Rr([(0,dict(R0,ya=.9,an=1.,vi=1.,ar=((110.,-280.),(150.,-330.)),wr=-1.,schwert=-1.1,al=((-80.,-280.),(-120.,-330.)),pl='offen',wl=-2.4)),(4,dict(R0,ya=.9,an=1.,vi=1.,ar=((110.,-250.),(150.,-240.)),wr=0.,schwert=.5),3,'hau'),(9,dict(R0,ya=.9,an=1.,vi=1.,ar=((80.,-300.),(20.,-330.)),wr=-2.6,schwert=-3.4),3,'hau'),(15,HOCHS,4,'hau')],x=650.,y=BY,sc=1.12);V=Di([(0,dict()),(6,D_HOCH,5,'pop')],x=1560.,y=1330.,sc=2.55,face=-1,zwei=1)
        def go(c): KZ(c,1.2+.003*t,760,600);halle(c,t+332,auf=1.);2<=t<13 and zug(c,S,t);S.draw(c,t);c.resetMatrix();sh=ruckeln(t,7,s=8.);c.translate(*sh);V.draw(c,t,None,wisch=0.)
        return board(go)
    if t<48:                                                     # there
        T=t-22;hit=14
        S=Rr([(0,lambda T:marsch(T/13.,schwert=-2.2,vi=1.,an=1.,ar=((40.,-300.),(-20.,-350.)),wr=-2.4)),(7,HOCHS,4,'pop'),(hit-1,HIEB,2,'snap'),(hit+6,dict(ZIEH,ae='',vi=.0,lid=(-.1,-.1),mu=-.4),4,'pop')],x=lambda T:bahn(T,(0,420.),(9,760.),(hit,900.,'snap'),(26,900.)),y=lambda T:BY-(150*sin(pi*lin(6,hit+1,T))),sc=1.12,zwei=1);V=Di([(0,dict(an=1.,J=.4)),(6,D_HOCH,4,'pop'),(hit,D_AU,2,'snap'),(hit+7,dict(D_KIND,px=-.6,an=.2,lid=(.1,.1)),4,'pop')],x=1410.,y=BY,sc=1.25,face=-1,zwei=1)
        def go(c):
            f=hit<=T<hit+3;sh=ruckeln(T,hit,s=16.);kampf(c,t,2.0 if f else bahn(T,(0,1.1),(12,1.3),(26,1.45)),1120 if f else bahn(T,(0,820.),(12,1060.),(26,1080.)),640 if f else 610,('#8A3A1E','#C9602C') if f else None,sh,-.1 if f else 0.);T<hit and V.draw(c,T,None);hit-2<=T<hit+1 and zug(c,S,T);S.draw(c,T,**({'schwert':None} if T>=hit+6 else {}));T>=hit+6 and schwert_rost(c,S.welt(T,add(tuple(S.at(T)['ar'][1]),(14,0))),-.06,1.12,lin(hit+7,hit+14,T)*.3);T>=hit and V.draw(c,T,None)
            p=(1240,GY-190);hit<=T<hit+2 and stern(c,*p,150+40*(T-hit),T);klatsch(c,*p,T-hit-1,170.,11,w=12.)
        return board(go)
    if t<78:                                                     # and now it's coming to him
        T=t-48;los=23;u=lerp(.3,.9,lin(0,los,T));S=Rr([(0,dict(ZIEH,ae='',lid=(-.1,-.1),mu=-.6,py=.4)),(5,dict(ZIEH),3,'pop'),(9,dict(ZIEH,ae='',lid=(-.3,-.3),pu=1.2,py=.5,mu=-1.)),(13,dict(ZIEH,ae='drehen',ti=-.3)),(17,dict(ZIEH,ae='',lid=(-.4,-.4),pu=1.3,py=.6,mu=-1.,ti=.1)),(los,dict(R0,ya=.6,sp=((-60.,-110.),(-80.,-146.),(-116.,-206.),(-134.,-252.)),hd=(-150.,-288.),ti=-.5,mu=-1.,lid=(-.2,-.2),ll=((0.,-110.),(50.,-90.),(96.,-60.)),fl=-.7,lr=((20.,-80.),(70.,-50.),(120.,-40.)),fr=-.5,al=((-160.,-200.),(-190.,-140.)),wl=2.,pl='offen',ar=((-50.,-240.),(10.,-280.)),wr=-1.,pr='offen'),2,'snap')],x=lambda T:bahn(T,(0,900.),(los,900.),(los+6,720.,'snap')),y=lambda T:BY-(80*sin(pi*lin(los,los+6,T))),sc=1.12,zwei=1);V=Di([(0,dict(D_KIND,px=-.6,an=.2,lid=(.1,.1))),(los,dict(D_AU,lid=(.3,.3),J=.3),2,'snap')],x=1410.,y=BY,sc=lambda T:1.25+.12*EASE['pop'](lin(los,los+5,T)),face=-1,zwei=1)
        def go(c):
            zi=(3*sin(T*2.9),0) if T<los else (0,0);sh=ruckeln(T,los,s=10.);kampf(c,t,bahn(T,(0,1.7),(los,2.05),(los+3,1.35,'snap'),(30,1.35)),bahn(T,(0,1110.),(los,1090.),(los+4,1000.)),bahn(T,(0,560.),(los,590.),(los+4,620.)),None,sh);T>=los and V.draw(c,T,None,st=1.);c.save();c.translate(*zi);S.draw(c,T,**({'schwert':None}));c.restore();T<los and (schwert_rost(c,(1010+zi[0],BY-256*1.12),-.06,1.12,u),V.draw(c,T,None,st=0.));T<los and [Pic(c).fill(ell(lerp(1310,1010,u)+R.uniform(-20,20),BY-300+((T*3+i*17)%60),4,4),ROL,.9) for i in range(6) for R in(random.Random(i),)];klatsch(c,1010,BY-280,T-los,110.,10)
        return board(go)
    if t<102:                                                    # it can shout
        T=t-78;b=lin(3,7,T)*(1-lin(17,19,T));w=lambda k:9*sin(T*2.4+k)*b;sw=((-60-30*b,-70+w(0)),(-130-50*b,-66+30*b+w(1)),(-210-60*b,-40+40*b+w(2)),(-280-70*b,-10+44*b+w(3)));S=Rr([(0,dict(R0,ya=.9,lid=(.1,.1),mu=-.3)),(4,dict(R0,ya=.9,ae='zu',mu=-1.),3,'snap'),(19,dict(R0,ya=.9,lid=(.45,.45),an=.0,mu=-.6),2,'snap')],x=560.,y=560+388*2.5,sc=2.5,zwei=1)
        def go(c):
            KZ(c,2.6,1000,440);halle(c,t+332,auf=1.);c.resetMatrix();nacht(c,.18);sh=(5*sin(T*3)*b,4*cos(T*2.6)*b);c.translate(*sh);J=1.15*b+.15*(1-b);kopf_=lambda:(c.save(),c.translate(1500-70*b,500),c.scale(-3.3,3.3),kopf_d(Pic(c,2.6),dict(D0,hd=(0.,0.),J=J,an=1.,ti=-.12*b,lid=(.12,.12) if b<.5 else (.5,.5)),t),c.restore());G=Pic(c,7.);G.group([(zacken(1960,700,430,420,20,.2,11,.2),RO)],[(zacken(1900,860,430,420,20,.2,11,.2),ROD)]);kopf_()
            S.draw(c,T,wisch=0.,sw=sw,hd=(12.-14*b,-392.),ti=-.1*b)
            if b>.2: [G.fill(ell(1330-((T*70+i*131)%1300),560+R.uniform(-1,1)*(60+.32*((T*70+i*131)%1300)),R.uniform(5,14),R.uniform(4,10)),(RO,ROL,ROD)[i%3]) for i in range(26) for R in(random.Random(i),)];[G.line([(1300-k*30,470+k*46),(700-k*50,430+k*70)],8.,'#FFFFFF',(.3,1),.5*b) for k in range(4)]
        return board(go)
    if t<164:                                                    # one, two, three
        T=t-102;h1,p1,h2,k1=7,18,28,39
        S=Rr([(0,dict(DU_)),(h1-2,dict(R0,ya=.8,lid=(0.,0.),sp=((-30.,-180.),(-40.,-218.),(-60.,-286.),(-70.,-338.)),hd=(-76.,-376.),ti=-.2,al=((-120.,-300.),(-160.,-340.)),wl=-2.4,ar=((20.,-300.),(60.,-340.)),wr=-1.,ll=((-60.,-120.),(-100.,-80.),(-130.,-40.)),lr=((20.,-130.),(50.,-90.),(60.,-40.)),mu=-.7),3,'snap'),(h1+5,DU_,3,'snap'),(p1-3,dict(FAUST_,ar=((-20.,-280.),(-70.,-250.)),wr=pi,mu=-.2),3,'hau'),(p1,FAUST_,2,'snap'),(p1+4,dict(R0,ya=.8,ar=((70.,-290.),(76.,-360.)),wr=-1.5,pr='offen',px=.7,py=-.5,lid=(-.3,-.3),pu=1.,mu=-.9,ti=-.08),3,'pop'),(h2-2,dict(FAUST_,ar=((20.,-280.),(-30.,-230.)),wr=2.,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,sp=((-20.,-160.),(-16.,-198.),(-4.,-266.),(6.,-316.)),hd=(16.,-352.)),3,'snap'),(h2+4,dict(R0,ya=.8,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,ar=((70.,-290.),(40.,-360.)),wr=-1.8,pr='offen',lid=(.45,.45),px=.6,py=-.6,mu=-.8,ti=.08),3,'pop'),(k1-3,dict(R0,ya=.9,an=1.,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,ar=((70.,-290.),(40.,-360.)),wr=-1.8,pr='offen',mu=-.4,sp=((-10.,-176.),(-14.,-214.),(-20.,-284.),(-20.,-336.)),hd=(-16.,-374.),lr=((-10.,-110.),(-60.,-90.),(-100.,-70.)),fr=.8),3,'hau'),(k1,dict(R0,ya=.9,an=1.,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,ar=((70.,-290.),(40.,-360.)),wr=-1.8,pr='offen',mu=-1.,sp=((-24.,-176.),(-34.,-214.),(-56.,-280.),(-64.,-330.)),hd=(-64.,-368.),lr=((70.,-190.),(130.,-190.),(180.,-196.)),fr=-1.4),2,'snap'),(k1+6,dict(R0,ya=.7,px=0.,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,ar=((70.,-290.),(40.,-360.)),wr=-1.8,pr='offen',mu=-.5,lid=(.45,.45),sp=((-14.,-180.),(-18.,-218.),(-24.,-288.),(-24.,-340.)),hd=(-20.,-380.),lr=((70.,-190.),(130.,-190.),(180.,-196.)),fr=-1.4),3,'pop')],x=lambda T:bahn(T,(0,930.),(h1-2,930.),(h1+4,820.,'snap'),(p1-3,820.),(p1,960.,'snap'),(p1+6,900.),(k1-3,900.),(k1,930.,'snap'),(k1+8,860.),(62,820.)),y=lambda T:BY-(70*sin(pi*lin(h1-2,h1+4,T)) if T<h1+5 else abs(sin((T-k1-7)*.5))*34 if T>=k1+7 else 0),sc=1.12,zwei=1)
        V=Di([(0,D_HOCH),(h1,D_RUNTER,2,'snap'),(p1-4,dict(J=.2,an=1.),4,'pop'),(p1,dict(D_KIND,px=-.3,lid=(.2,.2)),2,'snap'),(h2-6,D_WISCH0,4,'pop'),(h2,D_WISCH,2,'snap'),(k1-6,dict(J=.6,an=1.),4,'pop'),(k1,dict(sp=((-14.,-104.),(-4.,-164.),(10.,-230.),(36.,-268.)),hd=(70.,-280.),J=.3,an=1.),2,'snap'),(k1+7,dict(D_KIND,ti=.25,px=-.5),4,'pop'),(k1+16,D_HOCH,6,'pop')],x=lambda T:bahn(T,(0,1300.),(h1,1260.,'snap'),(p1-4,1280.),(p1+2,1310.),(h2-6,1310.),(h2,1240.,'snap'),(k1-6,1270.),(k1+2,1290.),(62,1250.)),y=BY,sc=1.37,face=-1,zwei=1,st=1.)
        ra=bahn(T,(p1,0.),(p1+9,.80));rl=bahn(T,(h2,0.),(h2+8,1.));rf=bahn(T,(k1,0.),(k1+8,1.))
        def go(c):
            hit=next((h for h in(p1,h2,k1) if h<=T<h+3),None);sh=ruckeln(T,h1,p1,h2,k1,s=12.)
            z,X,Y=(1.42,1060,600) if hit is None else (2.1,1080,(590,560,640)[(p1,h2,k1).index(hit)]);X=X if hit is not None else bahn(T,(0,1080.),(12,1060.),(44,1000.),(62,980.));kampf(c,t,z if hit is not None else z+.002*T,X,Y,None if hit is None else (('#B0502A','#E07A3A'),('#2C4C8E','#3A60AC'),('#8A3A1E','#C9602C'))[(p1,h2,k1).index(hit)],sh)
            V.draw(c,T,None);S.draw(c,T,ro_ar=ra,ro_al=rl,ro_lr=rf)
            for h,p in((p1,(1160,BY-280)),(h2,(1070,BY-400)),(k1,(1140,BY-215))): h<=T<h+2 and stern(c,*p,110+30*(T-h),T,8,'#FFFFFF',ROL);klatsch(c,*p,T-h-1,130.,10,ROL)
            klatsch(c,960,BY,T-h1,150.,9);staub(c,960,BY,(T-h1)/12.,60.,seed=2)
            if T>=k1+7: [staub(c,S.x(a),BY,(T-a)/7.,24.,seed=a) for a in(k1+13,k1+19) if T>=a]
        return board(go)
    if t<192:                                                    # somebody's lying in the way
        T=t-164;tr=9;S=Rr([(0,dict(R0,ya=.7,px=.5,py=-.7,lid=(-.2,-.2),pu=1.1,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,ar=((70.,-290.),(40.,-360.)),wr=-1.8,pr='offen',mu=-1.,lr=((70.,-190.),(130.,-190.),(180.,-196.)),fr=-1.4,ro_ar=.8,ro_al=1.,ro_lr=1.)),(12,dict(R0,ya=.9,px=1.,py=.2,lid=(-.1,-.1),pu=1.,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,ar=((70.,-290.),(40.,-360.)),wr=-1.8,pr='offen',mu=.3,lr=((70.,-190.),(130.,-190.),(180.,-196.)),fr=-1.4,ro_ar=.8,ro_al=1.,ro_lr=1.),3,'pop')],x=820.,y=BY,sc=1.12);V=Di([(0,D_HOCH),(tr-4,dict(D_HOCH,lr=((60.,-100.),(110.,-50.))),4),(tr,dict(D_AU,lid=(-.2,-.2),J=.9,al=((-90.,-250.),(-150.,-330.)),wl=-2.2,ar=((150.,-250.),(220.,-320.)),wr=-1.),2,'snap')],x=lambda T:bahn(T,(0,1250.),(tr,1230.),(28,2900.,'in')),y=lambda T:BY-(46 if T>=tr else 0),sc=1.37,face=-1,zwei=1,st=1.)
        def go(c):
            sh=ruckeln(T,tr,s=9.);X=bahn(T,(0,1020.),(tr+3,1060.),(28,1720.,'in'));KZ(c,1.36,X+sh[0],620+sh[1]);halle(c,t+332,auf=1.);S.draw(c,T);x=V.x(T);sx=bahn(T,(0,300.),(tr-1,1200.,'snap')) if T<tr else x-30;arm=(sx-120,BY-150-20*sin(T),-2.4,'griff');arm_sauger(c,sx,BY+20,arm,T,1.25,px=.8 if T<tr else 0.,py=-.6,lid=.9 if T>=tr else 0.,sq=1. if T<tr else 1.2,halt=lambda c,w:flasche(c,w[0]-16,w[1]-34,1.,-.4+.2*sin(T*1.9),.5,T*2),a=.09*sin(T*2.) if T>=tr else 0);dreh=.13*sin(T*1.1) if T>=tr else 0;c.save();c.translate(x,BY-60);c.rotate(math.degrees(dreh));c.translate(-x,-BY+60);V.draw(c,T,None);c.restore()
            klatsch(c,1210,BY-20,T-tr,130.,9);T>tr and [Pic(c).line([(x-260-k*60,BY-20-k*70),(x-560-k*70,BY-20-k*70)],9.,'#FFFFFF',(.2,1),.6,sm=False) for k in range(4)]
        return board(go)
    if t<232:                                                    # a drop, and it isn't orange there any more
        T=t-192;tr=12;an_=EASE['pop'](lin(tr,tr+5,T));wi=30
        S=Di([(0,dict(sp=((-10.,-90.),(-24.,-150.),(-20.,-214.),(0.,-250.)),hd=(26.,-262.),ti=-.3,lid=(.98,.98),J=.3,an=-.2,ar=((130.,-120.),(190.,-40.)),al=((-110.,-150.),(-170.,-50.)))),(tr+1,dict(D_KIND,lid=(-.2,-.2),pu=.7,J=.5,py=0.),2,'snap'),(tr+7,dict(D_KIND,ti=.3,hd=(100.,-240.),py=1.,px=-.6,J=.05),4,'pop'),(tr+13,dict(D_KIND,ti=.3,hd=(100.,-240.),py=1.,px=-.6,J=.05,ar=((150.,-120.),(110.,-170.)),wr=-2.4),4,'soft'),(wi-3,dict(D_WISCH0,lid=(-.2,-.2)),3,'snap'),(wi,dict(D_WISCH,J=1.,lid=(-.1,-.1)),2,'snap')],x=1560.,y=BY,sc=1.4,face=-1,zwei=1,st=1.)
        def go(c):
            f=tr<=T<tr+3;sh=ruckeln(T,1,tr,wi,s=11.)
            if f: flach(c,t,'#3D5C9A','#6F92D0',1500,520);KZ(c,2.3,1440,GY-190)
            else: KZ(c,bahn(T,(0,1.4),(tr,1.55),(tr+8,1.9),(wi-3,1.9),(wi,1.35,'snap'),(40,1.35)),bahn(T,(0,1460.),(tr+8,1460.),(wi,1360.),(40,1360.))+sh[0],bahn(T,(0,610.),(tr+8,680.),(wi,560.),(40,560.))+sh[1]);halle(c,t+332,auf=1.,schlag=1.6*math.exp(-T*.14))
            S.draw(c,T,None,blank=an_);bl=S.welt(T,dschulter(S.at(T)))
            fl=(bl[0]-60,bl[1]-150);hx=bahn(T,(0,(1100.,500.)),(8,(fl[0]-60,fl[1]+20)),(tr+4,(fl[0]-60,fl[1]+20)),(tr+10,(1190.,560.)),(wi,(1290.,600.)),(wi+2,(1180.,640.),'snap'));w0=-.4 if T<8 else 2.0 if T<tr+4 else -.6
            arm_sauger(c,1130,BY+30,(hx[0],hx[1],w0 if T<wi else 2.6,'griff' if T<wi else 'offen'),T,1.3,px=.9,py=-.5,froh=tr+2<T<wi-3,halt=(lambda c,w:flasche(c,w[0]+(34 if 8<=T<tr+4 else 14),w[1]-(6 if 8<=T<tr+4 else 38),1.,1.95 if 8<=T<tr+4 else .2,.5 if T<tr else .30,T,0 if 6<=T<tr+5 else 1)) if T<wi else None)
            8<=T<tr and tropfen(c,fl[0]+44,lerp(fl[1]+20,bl[1]-10,EASE['in'](lin(8,tr,T))),.62,1.3,OEL);klatsch(c,*bl,T-tr,130.,12);funkel(c,bl[0]+14,bl[1]-20,T-tr-3,110.,12)
            if T>=wi: u=T-wi;flasche(c,1310+u*14-u*u*2.,560-u*62+u*u*2.,1.3,u*.7,.30,T);klatsch(c,1300,580,u,140.,10)
        return board(go)
    T=t-232                                                      # everybody look
    W=[('r',9),('d',7),('s',7)];a=0
    for n,d in W:
        if T<a+d: break
        a+=d
    u=T-a;px=lerp(-1.,1.,lin(0,d,u))
    def go(c):
        flach(c,t,*{'r':('#24356E','#30468C'),'d':('#8A3A1E','#B0502A'),'s':('#2E7A74','#3C958C')}[n]);
        if n=='r': S=Rr([(0,dict(R0,lid=(-.3,-.3),pu=1.1,mu=-1.,an=-.5,ro_ar=1.,ro_al=1.))],x=960-12*3.4,y=700+392*3.4,sc=3.4);S.draw(c,u,px=px,py=-.9,ya=px*.7,ti=px*.12)
        elif n=='d': S=Di([(0,dict(D_KIND))],x=960-116*2.9,y=700+262*2.9,sc=2.9);S.draw(c,u,None,px=px,py=-.9,ti=px*.14,ya=px*.7,J=.35)
        else: sauger(c,960,900,u,5.,0.,px=px*1.2,py=-1.,ya=px)
        flasche(c,lerp(330,1590,(u+.5)/d),250-120*sin(pi*(u+.5)/d),1.9,u*.55+a*.3,.30,T*1.4)
    return board(go)

# ================================================================== 4  after it (0-158)
STEIF=dict(R0,al=((60.,-330.),(130.,-360.)),wl=-1.,pl='faust',vl=1,ar=((70.,-290.),(40.,-360.)),wr=-1.8,pr='offen',ro_ar=1.,ro_al=1.,ro_lr=1.,lr=((70.,-190.),(130.,-190.),(180.,-196.)),fr=-1.4)
def huepf(T,p=9.):
    """on the one that still bends"""
    u=(T%p)/p;d=max(0.,sin(pi*u));k=1.-.22*(u<.12)+.05*d;return 90*d,k,dict(STEIF,lid=(-.1,-.1),mu=-.5 if d>.4 else .3,an=.5,ya=.9,px=.9,py=.5,ti=.10*sin(2*pi*u),ll=((-24.,-104.),(-34.-10*d,-60.-10*d),(-44.-20*d,-14.-10*d)))
def galopp(T,p=9.):
    u=(T%p)/p;a=sin(2*pi*u);d=max(0.,sin(2*pi*u-.6));return 46*d,dict(sp=((0.,-104.-10*a),(18.,-160.),(60.,-214.+14*a),(96.,-244.+18*a)),hd=(146.,-240.+20*a),J=.3+.4*d,an=.4,px=.9,py=.5,ti=.06*a,al=((-40.+60*a,-150.),(-30.+110*a,-40.-40*d)),ar=((180.+40*a,-150.),(190.+110*a,-34.-50*max(0,-a))),wl=1.3-.4*a,wr=1.2-.4*a,ll=((-50.-30*a,-60.),(-60.-60*a,-14.-26*max(0,a))),lr=((30.-30*a,-60.),(30.-60*a,-14.-30*max(0,-a))))
def tief(c,t,X,s=1.):
    """the hall from where the bottle is"""
    G=Pic(c,5.);G.fill(R4(-60,-60,2060,760),W1D);k0=int(X*.35//150)-1;[G.fill(R4(k*150-X*.35,-60,75,660),W1,.65) for k in range(k0,k0+16)];k0=int(X*.35//760)-1
    for k in range(k0,k0+5): x=k*760-X*.35+300;G.fill(poly([(x-90,-60),(x+90,-60),(x-30,640),(x-330,640)]),'#BFD6FF',.10);G.group([(R4(x+180,-60,250,330),GO)],[(R4(x+180,230,250,40),GOD)]);G.group([(R4(x+206,-60,198,304),'#3F6A6E')],lw=4.)
    G.group([(R4(-60,520,2060,190),HO)],[(R4(-60,520,2060,16),'#A06A80')]);k0=int(X*.35//210)-1;[G.fill(R4(k*210-X*.35,560,170,130),HOD) for k in range(k0,k0+12)];G.fill(R4(-60,700,2060,500),TEP);G.fill(R4(-60,700,2060,10),'#E07A84');[G.fill(R4(-60,y,2060,w),GO,.85) for y,w in((742,9),(1030,18))];k0=int(X//340)-1;[G.fill(poly([(k*340-X,770),(k*340-X+150,770),(k*340-X*1.0+110,1010),(k*340-X-70,1010)]),TEPD,.35) for k in range(k0,k0+9)]
def rollt(c,x,y,s,w,t,v=.26): Pic(c).fill(ell(x,y+38*s,74*s,10*s),DU,.35);flasche(c,x,y,s,w,v,t)
def b2(t):
    if t<40:                                                     # it rolls
        T=t;X=T*52.;b=abs(sin(T*.62))*math.exp(-T*.10)*120
        def go(c):
            sh=(0,4*sin(T*1.4));c.translate(*sh);tief(c,t,X);h,k,q=huepf(T);g,q2=galopp(T+3);S=Rr([(0,q)],zwei=1);V=Di([(0,q2)],zwei=1,st=1.,blank=1.)
            for f,x,y,s_ in((V,bahn(T,(0,-420.),(16,250.),(40,430.)),880-g,1.55),(S,bahn(T,(0,60.),(12,720.),(40,840.)),900-h*1.1,1.28)):
                c.save();c.translate(x,y);c.scale(s_,s_);Pic(c).fill(ell(20,4+(g if f is V else h)/s_,120,14),DU,.28);(ding(c,{**D0,**q2,'st':1.,'blank':1.},T,None) if f is V else (c.scale(1/k**.5,k),rr(c,{**RB,**q},T)));c.restore()
            sx=bahn(T,(0,500.),(10,1100.),(40,1180.))+20*sin(T*.4);arm_sauger(c,sx,1010,(sx+210+30*sin(T*.7),860+20*sin(T*.9),.5,'offen'),T,1.5,px=1.,py=.3,a=.05*sin(T*1.3));rollt(c,bahn(T,(0,900.),(8,1560.),(40,1620.)),940-b,2.1,T*.55,T);striche(c,t,0,8,al=.35,v=210)
        return board(go)
    if t<74:                                                     # somebody's got no opinion
        T=t-40;an_=10;pf=17
        def go(c):
            z=1+.0012*T;G=Pic(c,5.);c.translate(960,700);c.scale(z,z);c.translate(-960,-700);tief(c,0,900);G.group([(blob([(520,-60,0),(1720,-60,0),(1740,150),(1640,196,0),(1500,150),(1350,204,0),(1180,152),(1010,200,0),(860,150),(700,198,0),(500,140)]),'#E4DCF2')],[(R4(480,-80,150,300),'#A79CCE')]);[G.group([(tube([(x,150),(x+(x-1120)*.03,860)],[26,20],False),HOD)],lw=5.) for x in(620,1620)];nacht(c,.10)
            p=EASE['pop'](lin(pf-6,pf-2,T))-EASE['snap'](lin(pf-1,pf+1,T))*1.0;lid=.62 if T<an_-4 else .3 if T<pf+8 else .66;c.save();c.translate(1330,884);mieze(c,0,0,2.3,t,lid=lid,fl=-1,px=.6 if T<pf+3 else -.2,py=.7,mu='zu' if T<pf else 'schief' if T<pf+10 else 'zu');c.restore();H=(1180-60*p,870-110*max(0,p)-(30 if T<pf else 0)*0);pf-7<=T<pf+6 and (G.group([(tube([(1240,820),(1200-30*p,800-90*max(0,p)),H],[34,32,30]),MF[0])],[(tube([(1236,836),(1196-30*p,816-90*max(0,p)),add(H,(-4,14))],[18,16,14]),MF[1])]),G.group([(ell(*H,42,34),MF[3])],[(ell(H[0]-8,H[1]+12,36,24),MF[4])]))
            x=bahn(T,(0,-260.),(an_,1040.,'snap'),(pf,1040.),(pf+9,-420.,'in'));w=(x-1040)/86.;rollt(c,x,908,1.9,w+(0. if T<an_ or T>pf else .16*sin(T*1.8)*math.exp(-(T-an_)*.3)),T);klatsch(c,1090,860,T-pf,120.,9)
            # they've seen it
            if T>pf+8: u=EASE['pop'](lin(pf+8,pf+12,T));[f() for f in(lambda:(c.save(),c.translate(-150+260*u,960),c.scale(1.5,1.5),ding(c,{**D0,**D_KIND,'px':.9,'st':1.,'blank':1.,'an':-.2},T,None),c.restore()),lambda:(c.save(),c.translate(20+330*u,980),c.scale(1.25,1.25),rr(c,{**RB,**STEIF,'lid':(-.2,-.2),'pu':1.,'px':.9,'py':.4,'mu':-1.},T),c.restore()))]
        return board(go)
    if t<112:                                                    # from up there one sees what it is
        T=t-74
        P=lambda T:(-880+T*47 if T<18 else -34-(T-18)*66,520+190*sin(T*.62));wo=lambda T:P(max(-6.,T))
        def go(c):
            z=.92+.002*T;c.translate(960,540);c.rotate(-7+.35*T);c.scale(z,z);c.translate(-lerp(wo(T-5)[0],wo(22)[0],EASE['soft'](lin(24,32,T))),-lerp(wo(T-4)[1],540,.72));boden_oben(c);podest_oben(c,-1000,30);nacht(c,.10);crash=30
            G=Pic(c);[G.line([wo(T-k*1.2),wo(T-k*1.2-1.2)],5.,'#FFFFFF',(1,1),.5*(1-k/9.),sm=False) for k in range(9) if T-k*1.2>0]
            for i,(d,f) in enumerate(((4.5,'s'),(8.,'r'),(13.,'d'))):
                p,q=wo(T-d),wo(T-d+1);a=atan2(q[1]-p[1],q[0]-p[0])+pi/2
                if T<crash: (sauger_oben(c,*p,t,a,1.05,1.) if f=='s' else ritter_oben(c,*p,t,a+.16*sin(T*1.1),1.0+.12*abs(sin(T*.7)),arme=.8,rost_=.62) if f=='r' else ding_oben(c,*p,t,a,1.12))
            p=wo(T);c.save();c.translate(*p);c.restore();flasche(c,p[0],p[1],1.35,T*.9,.22,T)
            if T>=crash: u=T-crash;m=wo(crash-8);R=random.Random(3);G=Pic(c,5.);[G.group([(ell(m[0]+cos(k*.8+T*.5)*(120+u*14),m[1]+sin(k*.8+T*.5)*(90+u*12),90+8*sin(T*2+k),80),'#CFC6EE')],[(ell(m[0]+cos(k*.8+T*.5)*(120+u*14)-20,m[1]+sin(k*.8+T*.5)*(90+u*12)+30,80,60),'#9488C4')]) for k in range(8)];[stern(c,m[0]+170*cos(T*1.3+k*2.1),m[1]+130*sin(T*1.1+k*2.1),44,T+k) for k in range(3)];ritter_oben(c,m[0]+60*cos(T*.9),m[1]+50*sin(T*.9),t,T*.5,.8,arme=.8,rost_=.62) if u%4<2 else ding_oben(c,m[0]-60*cos(T*.9),m[1]-50*sin(T*.9),t,-T*.5,.8)
        return board(go)
    T=t-112;ru=lin(16,34,T);los=10                               # a hand's breadth
    S=Rr([(0,dict(STEIF,ti=.5,lr=((60.,-90.),(66.,-46.),(60.,-14.)),fr=0.,sp=((-20.,-120.),(0.,-150.),(40.,-200.),(64.,-236.)),hd=(86.,-268.),mu=-.4,lid=(-.1,-.1),px=.9,py=.6)),(6,dict(GREIF:=dict(R0,sp=((-60.,-92.),(-30.,-122.),(34.,-164.),(64.,-190.)),hd=(96.,-216.),ti=.12,ya=.95,px=.9,py=.5,lid=(-.1,-.1),pu=1.,mu=-.2,an=.5,ar=((130.,-150.),(196.,-104.)),wr=.25,pr='offen',al=((-40.,-150.),(-10.,-70.)),pl='flach',wl=1.2,vl=0,ll=((-90.,-60.),(-150.,-30.),(-210.,-16.)),fl=1.2,lr=((30.,-96.),(44.,-50.),(30.,-14.)),fr=0.,rock=.2),ro_ar=.75,ro_al=1.,ro_lr=1.),5,'hau'),(18,dict(GREIF,ro_ar=1.,ro_al=1.,ro_lr=1.,mu=-.8,an=-.3,py=.5)),(26,dict(GREIF,ro_ar=1.,ro_al=1.,ro_lr=1.,mu=-1.,lid=(-.3,-.3),an=-.6,px=.2,py=1.))],x=lambda T:bahn(T,(0,900.),(6,1000.),(11,1120.,'snap')),y=BY+14,sc=1.3,zwei=1)
    def go(c): sh=ruckeln(T,7,s=10.);KZ(c,bahn(T,(0,1.35),(12,1.5),(46,1.95)),bahn(T,(0,1180.),(12,1230.),(46,1300.))+sh[0],bahn(T,(0,660.),(12,690.),(46,760.))+sh[1]);halle(c,t+590,auf=1.);zi=2.*sin(T*2.8) if 14<T<34 else 0.;S.draw(c,T if T<34 else 34,ro_ll=EASE['soft'](lin(12,22,T)),ro_t=ru,ro_k=lin(30,40,T),hd=add(tuple(S.at(min(T,34))['hd']),(zi,0)));x=bahn(T,(0,1040.),(12,1500.,'snap'));rollt(c,x,BY-20,1.,(x-1500)/45.+(.1*sin(T*1.2)*math.exp(-(T-12)*.2) if T>12 else 0),T);staub(c,1100,BY+10,(T-8)/12.,50.);T<34 and T>16 and [Pic(c).fill(ell(1120+R.uniform(-160,200),BY-R.uniform(60,300)+((T*4+i*13)%60),3.4,3.4),ROL,.9) for i in range(8) for R in(random.Random(i),)]
    return board(go)
# ================================================================== 5  and then nothing happens (0-196)
KNIE=dict(R0,sp=((-60.,-92.),(-30.,-122.),(34.,-164.),(64.,-190.)),hd=(96.,-216.),ti=.12,ya=.95,pu=1.,ar=((130.,-150.),(196.,-104.)),wr=.25,pr='offen',al=((-40.,-150.),(-10.,-70.)),pl='flach',wl=1.2,ll=((-90.,-60.),(-150.,-30.),(-210.,-16.)),fl=1.2,lr=((30.,-96.),(44.,-50.),(30.,-14.)),fr=0.,rock=.2,ro_ar=1.,ro_al=1.,ro_lr=1.,ro_ll=1.,ro_t=1.,ro_k=1.,mu=-1.,an=-.6,lid=(-.2,-.2))
SITZ=dict(sp=((-10.,-70.),(0.,-126.),(26.,-190.),(56.,-226.)),hd=(92.,-232.),ti=.10,lid=(.1,.1),an=-.7,pu=1.35,J=.05,px=.4,py=.7,al=((-80.,-110.),(-60.,-30.)),ar=((150.,-130.),(180.,-60.)),ll=((-30.,-50.),(30.,-20.)),lr=((40.,-50.),(100.,-18.)),fl=-.3,fr=-.3)
def c1(t):
    X0,XD=1120.,1610.
    def szene(c,t,q,V,T,zug_=1): halle(c,t+670,auf=1.);S=Rr([(0,{**KNIE,**q})],x=X0,y=BY+14,sc=1.3,zwei=1);S.draw(c,0);V and V.draw(c,T,None)
    if t<56:                                                     # it could, now
        T=t;px=-.9 if T<5 else .9 if T<56 else 0.
        V=Di([(0,dict(D0)),(14,dict(ar=((190.,-200.),(230.,-110.)),wr=1.)),(20,dict(sq=.95)),(28,dict(D_HOCH,J=.3),6,'pop'),(35,dict(D_HOCH,J=.6,ti=-.2,al=((-70.,-310.),(-130.,-420.))),4,'pop'),(40,dict(D_HOCH,J=.15,lid=(.0,.0),ti=-.02,ar=((214.,-230.),(256.,-340.)))),(44,dict(D_HOCH,J=.05,lid=(-.1,-.1),an=-.4,ti=.1),5),(50,dict(SITZ),6,'soft')],x=lambda T:bahn(T,(0,2260.),(12,1980.),(16,1980.),(26,1700.),(56,1700.)),y=BY,sc=1.37,face=-1,st=1.,blank=1.,zwei=1)
        def go(c):
            sh=ruckeln(T,12,26,s=8.);KZ(c,bahn(T,(0,1.9),(10,1.6),(26,1.38),(56,1.44)),bahn(T,(0,1250.),(10,1330.),(26,1400.))+sh[0],bahn(T,(0,740.),(10,690.),(26,640.))+sh[1]);q=dict(px=px,py=.4) if T<18 else dict(px=.9,py=-.9,lid=(-.35,-.35),pu=1.1) if T<33 else dict(ae='zu');szene(c,t,q,V,T);T<20 and rollt(c,1500,BY-20,1.,0.,0) if T<14 else None
        return board(go)
    if t<96:                                                     # what does it want
        T=t-56;V=Di([(0,dict(SITZ)),(8,dict(SITZ,ar=((190.,-170.),(300.,-106.)),wr=.1),8,'soft'),(22,dict(SITZ,ar=((190.,-170.),(300.,-106.)),wr=.1,px=.8,py=.4,lid=(.0,.0)),4)],x=1762.,y=BY,sc=1.37,face=-1,st=1.,blank=1.,zwei=1)
        def go(c): q=dict(ae='zu') if T<20 else dict(lid=(1.,-.1),px=.9,py=.3) if T<26 else dict(lid=(-.2,-.2),px=.9,py=.6,mu=-.3);KZ(c,bahn(T,(0,1.6),(8,1.6),(24,2.4)),bahn(T,(0,1440.),(8,1440.),(24,1390.)),bahn(T,(0,680.),(8,680.),(24,740.)));szene(c,t,q,V,T);klatsch(c,1372,BY-122,T-16,60.,8,'#FFFFFF',6.)
        return board(go)
    if t<134:                                                    # there was somebody else in it
        T=t-96;w=EASE['soft'](lin(8,26,T))
        def go(c): z=lerp(2.3,3.6,EASE['soft'](lin(6,34,T)));KZ(c,z,lerp(FX_,FX_+76,lin(4,34,T)),lerp(330,430,lin(4,34,T)));halle(c,t+670,weg=w,auf=1.);nacht(c,.30*(1-w));G=Pic(c);G.fill(poly([(FX_+40,-200),(FX_+200,-200),(FX_+260,700),(FX_-60,700)]),'#DDE8FF',.16*w);[G.fill(ell(FX_+R.uniform(-20,150)+(T-8)*R.uniform(-1,3),300+R.uniform(0,240)+max(0,T-8)*R.uniform(1,7),R.uniform(2,5),R.uniform(2,4)),'#CFC6EE',.8*(1-lin(24,38,T))) for i in range(40 if T>=8 else 0) for R in(random.Random(i),)]
        return board(go)
    if t<148:                                                    # that bent thing on its head
        T=t-134
        def go(c):
            flach(c,t,'#3A2A5E','#46356E',960,540);V=Di([(0,dict(SITZ,hd=(0.,0.),ti=0.,ya=.55,px=.3,py=.2,an=-.8,lid=(-.05,-.05)))],x=960.,y=620.,sc=3.4);c.save();c.translate(960,640);c.scale(3.6,3.6);c.translate(-116,262);ding(c,{**D0,**SITZ,'hd':(116.,-262.),'ti':0.,'px':.2,'py':.1,'an':-.8,'lid':(-.05,-.05),'ar':((150.,-60.),(170.,0.)),'st':0.,'blank':1.},T,None);c.restore()
        return board(go)
    if t<164:
        T=t-148;S=Rr([(0,dict(KNIE,ti=0.,an=-.7,lid=(-.3,-.3),px=.5,py=.1,mu=-.4)),(7,dict(KNIE,ti=0.,an=-.8,lid=(-.05,-.05),px=.6,py=.2,mu=-.9,nass=1.),5,'soft')],x=960-96*4.,y=600+216*4.,sc=4.,zwei=1)
        def go(c): flach(c,t,'#24356E','#2C4080',960,540);S.draw(c,T)
        return board(go)
    T=t-164                                                      # one. there's one left
    def go(c): flach(c,t,'#2E7A74','#379088',960,540);z=1+.006*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540);u=EASE['pop'](lin(0,5,T));px=-1. if 8<=T<15 else 1. if 15<=T<22 else 0.;sauger(c,960,1010,T,3.6,0.,px=px,py=-1. if T<8 else -.4,ya=px*.6);flasche(c,960,lerp(1200,430,u),3.9,1.25+.12*sin(T*.8)*math.exp(-T*.06),.07,T);putzhand(Pic(c,7.),(960+20,lerp(1360,560,u)),-1.5,'griff',3.6,-1);T>=22 and None
    return board(go)

# ================================================================== 6  one for the small one (0-232)
def rieseln(c,x,y,T,n=30,b=150,h=260,seed=0,v=1.):
    """it comes off in flakes"""
    G=Pic(c,3.4)
    for i in range(n):
        R=random.Random(i+seed*97);a=R.uniform(-2.9,-.2);k=R.uniform(6,20)*v;u=T-R.uniform(0,3)
        if u<0: continue
        px,py=x+R.uniform(-b,b)*.7+cos(a)*k*u,min(BY+R.uniform(0,40),y+R.uniform(-h,h)*.5+sin(a)*k*u+1.5*u*u);w=u*R.uniform(-.4,.4);q=R.uniform(9,30);G.group([(poly([polar((px,py),w+j*1.5+R.uniform(-.2,.2),q*R.uniform(.6,1.1)) for j in range(4)]),(RO,ROL,ROD,mixc(ROL,RO,.4))[i%4])])
KNIE0={**KNIE,'ae':''}
DRUCK=((52.,-168.,40.,46.),(84.,-150.,30.,26.),(20.,-150.,30.,24.),(66.,-206.,30.,28.))
def c2(t):
    X0,XD=1120.,1762.
    if t<30:                                                     # him first
        T=t;S=Rr([(0,dict(KNIE0,px=.6,py=-.9,lid=(-.2,-.2),mu=-.5)),(9,dict(KNIE0,px=.95,py=-.1,lid=(-.1,-.1),mu=-.5,an=-.4),2,'snap'),(14,dict(KNIE0,px=.6,py=-.9,lid=(.0,.0),mu=-.3,an=.4),2,'snap'),(17,dict(KNIE0,px=.95,py=-.1,lid=(-.1,-.1),mu=.2,an=-.4),2,'snap')],x=X0,y=BY+14,sc=1.3,zwei=1);V=Di([(0,dict(SITZ,ar=((190.,-170.),(300.,-106.)),wr=.1,px=.8,py=-.5)),(20,dict(SITZ,ar=((190.,-170.),(300.,-106.)),wr=.1,px=.8,py=-1.,ti=-.06),4)],x=XD,y=BY,sc=1.37,face=-1,st=1.,blank=1.,zwei=1)
        def go(c):
            KZ(c,1.42,1440,620);halle(c,t+860,weg=1.,auf=1.);S.draw(c,T);V.draw(c,T,None);h=bahn(T,(0,(1330.,480.)),(6,(1262.,470.)),(18,(1262.,470.)),(27,(1570.,440.),'soft'));px=-.8 if T<10 else .8 if T<14 else -.8 if T<19 else .9;arm_sauger(c,1440,BY+120,(h[0],h[1],(2.4 if T<20 else .5),'griff'),T,1.45,px=px,py=-.9,halt=lambda c,w:flasche(c,w[0]+(-26 if T<20 else 26),w[1]-10,1.,-1.3 if T<20 else 1.3,.07,T,1 if T<24 else 0))
        return board(go)
    if t<56:                                                     # there it is
        T=t-30
        def go(c):
            flach(c,t,'#2A2050','#332862',960,250);G=Pic(c,7.);z=1.+.004*T;c.translate(960,540);c.scale(z,z);c.translate(-960,-540)
            if T<17: h=EASE['soft'](lin(0,12,T));c.save();c.translate(960,112);c.rotate(180);flasche(c,0,60,5.2,0.,.02,T,0);c.restore();v=max(0,T-13);G.group([(blob([(918,346,0),(936,356+20*h),(950-12*h,370+60*h),(960,384+92*h+v*v*26),(970+12*h,370+60*h),(984,356+20*h),(1002,346,0)]),OEL)],[(blob([(900,380+70*h,0),(960,392+60*h),(1020,380+70*h,0),(1020,700,0),(900,700,0)]),OELD)]) if v==0 else tropfen(c,960,430+v*v*34,3.6,1.1+.1*v,OEL)
            else:
                u=T-17;c.save();c.translate(960,1000-u*4);c.scale(4.,4.);c.translate(-116,262);ding(c,{**D0,**SITZ,'hd':(116.,-262.),'ti':-.1,'px':0.,'py':-1.,'an':-.8,'lid':(-.3,-.3),'ar':((150.,-60.),(170.,0.)),'st':0.,'blank':1.},T,None);c.restore();tropfen(c,960-30,lerp(-60,560,EASE['in'](lin(0,8,u))),3.,1.5,OEL)
        return board(go)
    if t<104:                                                    # it wasn't a lot, but
        T=t-56;K=((0,1.37),(8,1.14),(15,.92),(22,0.));i=max(j for j,k in enumerate(K) if T>=k[0]);sc=K[i][1];bu=22
        V=Di([(0,dict(SITZ,lid=(-.4,-.4),pu=.5,J=.5,al=((-110.,-200.),(-150.,-260.)),wl=-2.2,ar=((190.,-200.),(240.,-260.)),wr=-1.))],x=XD-60,y=BY,sc=max(.3,sc),face=-1,blank=1.+i*.55,zwei=1)
        S=Kl_([(0,dict(lid=(1.,1.),mu=0.,al=((-30.,-150.),(8.,-130.)),ar=((40.,-150.),(12.,-126.)),pl='faust',pr='faust',sq=.8)),(bu+2,dict(lid=(1.,1.),mu=0.,al=((-60.,-140.),(-20.,-110.)),ar=((66.,-140.),(26.,-108.)),pl='faust',pr='faust')),(bu+9,dict(lid=(-.05,1.),mu=0.,al=((-60.,-140.),(-20.,-110.)),ar=((66.,-140.),(26.,-108.)),pl='faust',pr='faust'),2,'snap'),(bu+13,dict(lid=(-.1,-.1),py=.9,mu=.2,al=((-60.,-150.),(-10.,-160.)),ar=((66.,-150.),(26.,-162.)),wl=-1.2,wr=-1.8),3,'pop'),(bu+19,dict(ae='stern',mu=1.,al=((-80.,-170.),(-110.,-230.)),wl=-2.,ar=((86.,-170.),(116.,-230.)),wr=-1.2,ti=-.06),3,'pop')],x=XD-60,y=lambda T:BY-(50*sin(pi*lin(bu+19,bu+25,T))),sc=.86,face=-1,zwei=1)
        def go(c):
            pop=[k[0] for k in K];sh=ruckeln(T,*pop,s=14.);h=any(p<=T<p+3 for p in pop);z=bahn(T,(0,1.75),(22,1.95),(48,2.05))
            if h: flach(c,t,*(('#D9962A','#FFD24A') if T>=22 else ('#4A2C5E','#5E3A74')),960,560);KZ(c,z,XD-90+sh[0],BY-200+sh[1])
            else: KZ(c,z,XD-90+sh[0],BY-200+sh[1]);halle(c,t+860,weg=1.,auf=1.)
            if T<bu: V.draw(c,T,None)
            else: S.draw(c,T)
            for j,p in enumerate(pop): T>=p and T<p+22 and rieseln(c,XD-60,BY-190*K[max(0,j-1)][1],T-p,(14,22,26,40)[j],130,240,j,1.1);klatsch(c,XD-80,BY-200,T-p,(210,230,240,330)[j],12,'#FFF4C8',w=12.)
            T>=bu and funkel(c,XD-30,BY-250,T-bu-3,90.,12);T>=bu and funkel(c,XD-130,BY-120,T-bu-6,60.,12)
        return board(go)
    if t<136:                                                    # knock knock
        T=t-104;tk=(15,19);kl_=T in(15,16,19,20);S=Rr([(0,dict(KNIE0,px=.95,py=.0,lid=(-.2,-.2),mu=.3,nass=.6)),(24,dict(KNIE0,px=.95,py=.2,lid=(-.05,-.05),mu=-.2,nass=1.),4)],x=X0,y=BY+14,sc=1.3,zwei=1);lf=lambda T:dict(ae='froh',mu=1.,ll=((-24.+24*sin(T*1.1),-66.),(-30.+40*sin(T*1.1),-40.-14*max(0,cos(T*1.1))),(-30.+60*sin(T*1.1),-14.-26*max(0,cos(T*1.1)))),lr=((30.-24*sin(T*1.1),-66.),(32.-40*sin(T*1.1),-40.-14*max(0,-cos(T*1.1))),(34.-60*sin(T*1.1),-14.-26*max(0,-cos(T*1.1)))),al=((-80.,-170.),(-110.,-220.)),wl=-2.,ar=((86.,-170.),(120.,-220.)),wr=-1.)
        K=Kl_([(0,lf),(10,dict(mu=.6,px=.5),3,'pop'),(13,dict(mu=.4,ar=((90.,-190.),(120.,-230.)),pr='zeig',wr=-.4)),(tk[0],dict(mu=.4,ar=((96.,-210.),(150.,-236.)),pr='zeig',wr=0.),1),(tk[0]+2,dict(mu=.4,ar=((90.,-190.),(116.,-230.)),pr='zeig',wr=-.4),2),(tk[1],dict(mu=.2,ar=((96.,-210.),(150.,-236.)),pr='zeig',wr=0.),1),(tk[1]+2,dict(mu=-.2,ar=((90.,-160.),(90.,-110.))),3),(25,dict(mu=-1.,an=-.8,nass=.8,lid=(-.1,-.1),py=.1,al=((-60.,-140.),(-30.,-100.)),ar=((66.,-140.),(30.,-98.)),pl='faust',pr='faust'),4,'pop')],x=lambda T:bahn(T,(0,1720.),(10,1418.)),y=lambda T:BY-(abs(sin(T*.8))*24 if T<10 else 0),sc=.86,face=-1,zwei=1)
        def go(c): KZ(c,bahn(T,(0,1.5),(12,1.9),(32,2.1)),bahn(T,(0,1420.),(12,1330.)),bahn(T,(0,640.),(12,690.)));halle(c,t+860,weg=1.,auf=1.);S.draw(c,T);K.draw(c,T);[klatsch(c,1284,BY-250,T-a,50.,7,'#FFFFFF',6.) for a in tk]
        return board(go)
    if t<168:                                                    # it rubs off
        T=t-136;um=dict(ae='froh',mu=.3,sp=((-6.,-108.),(6.,-128.),(30.,-156.),(42.,-176.)),hd=(58.,-226.),ti=.22,al=((40.,-150.),(110.,-140.)),pl='flach',wl=.1,vl=0,ar=((60.,-130.),(120.,-108.)),pr='flach',wr=.1);los=17
        K=Kl_([(0,dict(mu=-1.,an=-.8,nass=.8,lid=(-.1,-.1),al=((-60.,-140.),(-30.,-100.)),ar=((66.,-140.),(30.,-98.)),pl='faust',pr='faust')),(3,um,4,'pop'),(los,dict(lid=(-.1,-.1),px=.5,py=.2,mu=0.,pu=1.2),3,'pop'),(los+6,dict(ae='stern',mu=1.,br_=6.,al=((-80.,-170.),(-110.,-230.)),wl=-2.,ar=((86.,-170.),(116.,-230.)),wr=-1.2),3,'pop')],x=lambda T:bahn(T,(0,1418.),(6,1300.),(los,1300.),(los+4,1430.)),y=BY+8,sc=.86,face=-1,zwei=1)
        S=Rr([(0,dict(KNIE0,px=.95,py=.4,lid=(.1,.1),nass=1.,mu=-.2)),(6,dict(KNIE0,ae='froh',nass=0.,mu=.6)),(los+2,dict(KNIE0,px=.4,py=1.,lid=(-.3,-.3),mu=-.2,pu=1.1),2,'snap')],x=X0,y=BY+14,sc=1.3,zwei=1)
        def go(c): z=bahn(T,(0,2.1),(los,2.3),(32,2.25));KZ(c,z,1270,700);halle(c,t+860,weg=1.,auf=1.);S.draw(c,T,**(dict(frei=DRUCK) if T>=los else {}));K.draw(c,T);T>=los and [funkel(c,X0+x*1.3,BY+14+y*1.3,T-los-1-i*2,60.,11) for i,(x,y) in enumerate(((60,-180),(24,-150),(92,-150)))]
        return board(go)
    if t<196:                                                    # so there's only one thing to do
        T=t-168;n=T//7;u=T%7;P=(((96.,-216.,74.,78.),),((-20.,-150.,60.,70.),(-60.,-90.,60.,56.),(-6.,-300.,70.,50.),(34.,-330.,60.,50.)),((-150.,-30.,80.,50.),(-90.,-50.,60.,60.),(40.,-60.,60.,70.)),((130.,-150.,60.,50.),(190.,-110.,50.,50.),(20.,-120.,80.,80.),(60.,-150.,70.,70.),(-20.,-60.,60.,60.),(-210.,-20.,40.,40.)))
        fr=DRUCK+sum(P[:n],())+(P[n] if u>=3 else ());F=(('#24356E','#30468C'),('#2E7A74','#3C958C'),('#8E2E5E','#B0427A'),('#D9962A','#FFD24A'))[n]
        def go(c):
            flach(c,t,*F,960,560);z,X,Y=((3.6,1262,700),(1.75,1080,690),(2.0,1010,820),(1.9,1210,760))[n];KZ(c,z,X,Y);ae='froh' if n!=0 or u>=3 else 'zu';S=Rr([(0,dict(KNIE0,ae=ae,mu=(.6 if u>=3 else -.6)))],x=X0,y=BY+14,sc=1.3);S.draw(c,0,frei=fr)
            if n==0: K=Kl_([(0,dict(ae='froh',mu=-.3,sp=((0.,-112.),(4.,-134.),(16.,-166.),(26.,-190.)),hd=(40.,-250.),ti=.1))],x=1410-46*(1 if 2<=u<5 else 0),y=BY-6,sc=.86,face=-1);K.draw(c,0);p=(1300,BY-250)
            elif n==1: v=u/6.;K=Kl_([(0,dict(ae='stern',mu=1.,al=((-80.,-170.),(-110.,-230.)),wl=-2.,ar=((86.,-170.),(116.,-230.)),wr=-1.2,ll=((30.,-60.),(60.,-50.),(90.,-40.)),lr=((40.,-60.),(70.,-46.),(100.,-34.)),fl=-.5,fr=-.5))],x=lerp(1120,960,v),y=lerp(BY-330,BY-60,v),sc=.8,face=-1);K.draw(c,0);p=(lerp(1150,1000,v),lerp(BY-300,BY-80,v))
            elif n==2: v=sin(u*1.9);K=Kl_([(0,dict(ae='froh',mu=.8,sp=((-6.,-98.),(6.,-116.),(30.,-140.),(42.,-158.)),hd=(58.,-204.),ti=.25,al=((50.,-110.),(100.+20*v,-60.)),pl='flach',wl=.4,ar=((70.,-100.),(120.-20*v,-50.)),pr='flach',wr=.4))],x=800+16*v,y=BY+30,sc=.86);K.draw(c,0);p=(930,BY-40)
            else: v=sin(u*1.7);K=Kl_([(0,dict(ae='froh',mu=1.,al=((-30.,-180.),(40.+30*v,-190.)),pl='flach',wl=0.,vl=1,ar=((90.,-150.),(130.+30*v,-150.)),pr='flach',wr=0.,ti=.1*v))],x=1450+20*v,y=BY,sc=.86,face=-1);K.draw(c,0);p=(1300,BY-150)
            klatsch(c,*p,u-3,90.,10,'#FFFFFF',8.);funkel(c,p[0]-20,p[1]-10,u-2,70.,7)
        return board(go)
    T=t-196                                                      # up
    A=dict(R0,ae='froh',mu=1.);AUFW=dict(R0,ae='froh',mu=1.,ya=.4,ti=-.12,sp=((0.,-190.),(-2.,-230.),(-4.,-300.),(0.,-356.)),hd=(4.,-398.),al=((-74.,-356.),(-52.,-446.)),wl=-1.3,pl='offen',vl=1,ar=((84.,-356.),(66.,-446.)),wr=-1.8,pr='offen')
    S=Rr([(0,dict(KNIE,ro_ar=0.,ro_al=0.,ro_lr=0.,ro_ll=0.,ro_t=0.,ro_k=0.,ae='drehen',mu=0.)),(3,dict(R0,sq=1.12,ae='',lid=(-.2,-.2),mu=.2,al=((-90.,-300.),(-140.,-340.)),wl=-2.6,pl='offen',ar=((100.,-300.),(150.,-340.)),wr=-.5,pr='offen'),3,'hau'),(9,dict(DU_,ae='froh',mu=1.,al=((20.,-170.),(80.,-130.)),pl='offen',wl=.2,vl=1,ar=((100.,-190.),(150.,-150.)),pr='offen',wr=.3),3,'pop'),(13,AUFW,4,'hau')],x=1200.,y=lambda T:BY-(30*abs(sin((T-18)*.45)) if T>=18 else 0),sc=1.12,zwei=1)
    K=Kl_([(0,dict(ae='stern',mu=1.)),(4,dict(ae='',lid=(-.1,-.1),mu=.6,py=-.4)),(9,dict(ae='stern',mu=1.,al=((-80.,-170.),(-110.,-230.)),wl=-2.,ar=((86.,-170.),(116.,-230.)),wr=-1.2)),(13,dict(ae='froh',mu=1.,al=((-90.,-190.),(-150.,-230.)),wl=-2.6,ar=((96.,-190.),(156.,-230.)),wr=-.5,ll=((-30.,-66.),(-50.,-40.),(-66.,-20.)),lr=((36.,-66.),(56.,-40.),(70.,-20.)),fl=.4,fr=-.4,ti=.10*sin(T*.4)),4,'hau')],x=lambda T:bahn(T,(0,1400.),(9,1350.),(13,1350.),(17,1210.,'snap')),y=lambda T:bahn(T,(0,BY),(13,BY),(17,BY-480.,'snap'))-(30*abs(sin((T-18)*.45)) if T>=18 else 0),sc=.86,face=-1,zwei=1)
    def go(c):
        sh=ruckeln(T,3,s=14.);KZ(c,bahn(T,(0,1.6),(13,1.5),(18,1.12)),bahn(T,(0,1240.),(18,1240.))+sh[0],bahn(T,(0,640.),(13,620.),(18,520.))+sh[1]);halle(c,t+860,weg=1.,auf=1.);S.draw(c,T);T<20 and rieseln(c,1200,BY-200,T-2,40,120,300,7);K.draw(c,T);T>=16 and (arm_sauger(c,1560,BY+30,(1600+40*sin(T*.9),560.,-1.5,'offen'),T,1.2,froh=1,px=-.6,py=-.8),mieze(c,1560,BY-32,.9,T,lid=.62,fl=-1));klatsch(c,1200,BY-300,T-3,260.,12);[funkel(c,1200+x,BY-y,T-18-i*3,70.,12) for i,(x,y) in enumerate(((-150,560),(170,640),(20,300)))]
    return board(go)
# ================================================================== 7  that's that, nearly (0-178)
def paar(c,T,t,q1=None,q2=None,nur_er=False):
    """as in the picture"""
    S=Rr([(0,{**OHNE,**dict(ar=((66.,-262.),(92.,-196.)),wr=1.2,pr='offen',al=((-84.,-258.),(-66.,-180.))),**(q1 or {})})],x=PX-44,y=GY-PH,sc=1.12,zwei=1);K=Kl_([(0,dict(al=((-70.,-160.),(-84.,-214.)),wl=-1.8,pl='offen',**(q2 or {})))],x=PX+88,y=GY-PH,sc=.74,zwei=1);S.draw(c,0);nur_er or K.draw(c,0)
def d1(t):
    if t<78:                                                     # in the morning
        x=lambda t:bahn(t,(0,1500.),(18,960.,'linear') if 'linear' in EASE else (18,960.),(56,960.),(78,420.-700));st=18<=t<56;w=EASE['soft'](lin(24,40,t))
        def go(c):
            KZ(c,1.32,bahn(t,(0,560.),(78,500.)),470);halle(c,t,weg=1.+w,ab=1.,regen_=0,std=7.,blank=1.);zu=dict(lid=(1.,1.),mu=0.);nies=46<=t<56
            paar(c,t,t,dict(zu,**({'lid':(1.,.0),'px':.9} if 57<=t<64 else {})),dict(zu,**({'lid':(-.1,-.1),'pu':.9,'mu':-.6} if 48<=t<52 else {'ae':'zu','mu':1.,'ti':.2} if 52<=t<55 else {})))
            fuesse(c,x(t),BY+34,(t/13.)%1.,st)
            if 18<=t<46: a=2.6+.5*sin(t*1.1);u=EASE['soft'](lin(18,24,t))*(1-EASE['soft'](lin(41,46,t)));p=(lerp(1000,FX_+130+60*sin(t*.8),u),lerp(300,250+230*lin(24,40,t),u));hand_(c,[(x(t)+20,GY-560),(x(t)-60,GY-520),p],'griff',a,1);24<=t<41 and [puste(c,FX_+40+50*k,300+70*k,((t-k*5)%14)/14.,-.6+k*.4,16.,3) for k in range(3)]
            elif 46<=t<58: u=EASE['soft'](lin(46,48,t))*(1-EASE['soft'](lin(54,58,t)));p=(lerp(900,PX+176,u),lerp(400,GY-PH-190+8*sin(t*2),u));hand_(c,[(x(t)+20,GY-560),(x(t)-100,GY-460),p],'griff',2.7+.2*sin(t*2.),1);52<=t<56 and puste(c,PX+170,GY-PH-180,(t-51)/6.,-.2,26.,4)
        return board(go)
    if t<112:                                                    # wait. who's that behind
        T=t-78
        if T<16:
            def go(c): KZ(c,lerp(2.0,3.3,EASE['soft'](lin(0,14,T))),FX_+36,lerp(330,262,EASE['soft'](lin(0,14,T))));halle(c,t,weg=2.,ab=1.,regen_=0,std=7.1,blank=1.);funkel(c,FX_+96,250,T-6,50.,10)
            return board(go)
        u=T-16
        def go(c): KZ(c,2.4,PX+20,GY-PH-300);halle(c,t,weg=2.,ab=lerp(1.,.55,lin(10,18,u)),regen_=1 if u>9 else 0,std=7.1,blank=1.);a=(dict(px=.9,py=-.2,lid=(-.1,-.1),mu=-.2),dict(px=.9,py=-.2,lid=(-.1,-.1),mu=.2));b=(dict(px=.6,py=.8,ya=.5,ti=.12,lid=(-.2,-.2),mu=-.5),dict(px=-.4,py=-1.,ti=-.16,lid=(-.2,-.2),mu=-.3));paar(c,u,t,*(a if u<8 else b))
        return board(go)
    if t<142:                                                    # it's raining again
        T=t-112;H=5;h=EASE['snap'](lin(14,17,T))
        def go(c):
            sh=ruckeln(T,H,17,s=20.);KZ(c,1.5,960+sh[0],440+sh[1]);u=EASE['pop'](lin(H,H+4,T)) if T>=H else 0.;halle(c,t,weg=2.,ab=.4,auf=max(0.,u),std=7.2,blank=1.);klatsch(c,930,340,T-H,330.,12,w=12.)
            if T>=11: G=Pic(c,5.5);x,y=lerp(930,950,h),lerp(330,590,h);G.group([(tube([(860,180),(930,lerp(120,260,h)),(x,y-70)],[52,44,34]),RO)],[(tube([(830,190),(904,lerp(130,270,h)),(x-22,y-64)],[34,30,20]),ROD)]);G.group([(blob([(x-52,y-74,0),(x+46,y-74,0),(x+76,y+10,0),(x-78,y+10,0)]),ROD)],[(R4(x-90,y-16,180,40),RON)]);G.group([(zacken(x-2,y-78,60,24,14,.2,4,.3),ROL)]);G.group([(R4(x-90,y+6,180,16),mixc(ROL,RO,.3))],lw=4.);T>=17 and staub(c,x,y+20,(T-17)/10.,60.)
            T>=17 and [Pic(c).fill(ell(x+R.uniform(-120,120),y+(T-17)*R.uniform(6,18),5,5),(RO,ROL)[i%2]) for i in range(14) for R in(random.Random(i),)]
        return board(go)
    T=t-142                                                      # and that's empty
    def go(c):
        sh=ruckeln(T,1,s=8.);KZ(c,1.62,PX+250,560);halle(c,t,weg=2.,ab=.35,auf=1.,std=7.2,blank=1.);v=EASE['soft'](lin(2,12,T));paar(c,T,t,dict(px=.9,py=(-.2 if T<14 else .7 if T<24 else -.3),lid=(-.25,-.25),pu=1.1,mu=-1. if T<24 else .2,an=-.5,br_=6.),dict(ae='stern' if T>=6 else '',lid=(-.1,-.1),mu=1.),nur_er=T>=20)
        a=bahn(T,(0,.2),(14,.2),(18,pi,'pop'));arm_sauger(c,PX+300,BY+60,(PX+330,GY-250,-1.4,'griff'),T,1.25,px=.8 if T<14 else 0.,py=-.9,lid=0. if T<24 else .9,halt=lambda c,w:(c.save(),c.translate(w[0],w[1]-20),c.rotate(math.degrees(a)),flasche(c,0,-20,1.,0.,.0,T,0 if T>12 else 1),c.restore()))
        tk=EASE['soft'](lin(15,23,T));hx,hy=lerp(1120,790,v),470+10*sin(T*.4)+130*tk;c.save();c.translate(hx,hy);c.rotate(-6+4*sin(T*.3)*(T<20)+5*tk);pferd(Pic(c,5.2),0,0,1.9,T,-1,1.,mu=.0 if T<26 else 1.);T>=31 and Pic(c,5.).group([(zacken(-226,-52,74,62,14,.3,5,.14),'#B8794E')],[(ell(-240,-16,90,40),'#7E4A34')]);c.restore()
        if T>=20: u=lin(20,25,T);K=Kl_([(0,dict(ae='froh',mu=1.,al=((-74.,-170.),(-104.,-220.)),wl=-1.8,pl='offen',ar=((86.,-190.),(120.,-230.)),wr=-1.,sq=1.08)),(25,dict(ae='froh',mu=.4,vl=1,al=((30.,-190.),(96.,-230.)),pl='flach',wl=-.2,ar=((80.,-150.),(120.,-130.)),pr='flach',wr=.3,ti=.12,ll=((-30.,-66.),(-46.,-40.),(-50.,-16.)),lr=((16.,-66.),(4.,-40.),(-10.,-16.)),fl=.5,fr=.6),2,'snap'),(34,dict(ae='stern',mu=1.,vl=1,al=((30.,-190.),(96.,-230.)),pl='flach',wl=-.2,ar=((80.,-150.),(120.,-130.)),pr='flach',wr=.3,ti=.0,ll=((-30.,-66.),(-46.,-40.),(-50.,-16.)),lr=((16.,-66.),(4.,-40.),(-10.,-16.)),fl=.5,fr=.6),3,'pop')],x=lerp(PX+88,478,u),y=lerp(GY-PH,GY-PH-30,u)-90*sin(pi*u)+(8*sin(T*.7) if T>25 else 0),sc=.74,zwei=1);K.draw(c,T);klatsch(c,530,560,T-31,130.,11,w=11.);funkel(c,560,520,T-32,90.,12);funkel(c,600,590,T-35,60.,10);G=Pic(c);[G.fill(ell(620+R.uniform(0,300),420+((T*7+i*31)%340),4,4),ROL) for i in range(12) for R in(random.Random(i),)]
        if T>=45: c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),TK,lin(45,50,T))
    return board(go)
SZ=[(a1,200),(a2,132),(b1,255),(b2,158),(c1,190),(c2,228),(d1,196)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='rostig'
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
