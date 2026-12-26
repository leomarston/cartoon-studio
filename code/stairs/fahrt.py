"""fahrt.py: "Taken for a ride". The light on the stairs, number two. python3 fahrt.py 480 1:0 1:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/fahrt.mp4
He wants to steal, so he takes what stands about. But in the dark van they're alive, so everything has moved whenever he looks. So he thinks he's going mad.
But then the battery goes, so he sees them, so he runs. But they only want to go on driving: nobody has ever taken them anywhere. So he drives them to the sea.
But then the sun comes up"""
from dieb import *
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
S_=lambda cam,p:(960+(p[0]-cam[1])*cam[0],540+(p[1]-cam[2])*cam[0])
EASE.setdefault('in',lambda u:u*u*u)
NX=lambda t,*T:max([math.exp(-(t-a)*.35)*cos((t-a)*1.1) for a in T if t>=a]+[0.])             # a jolt
def blk(t,p=53,o=0): return 1. if (t+o)%p<3 else 0.
def hut(c,x,y,s=1.,a=0.,L=1.,rand=None):
    G=Pik(c,4.6,L,rand);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(blob([(-40,-6,0),(-38,-50),(-16,-62),(0,-52),(16,-62),(38,-50),(40,-6,0)]),'#3A3444'),(blob([(-76,-2,0),(-40,-14),(40,-14),(76,-2,0),(30,8),(-30,8)]),'#3A3444')],[(poly([(-60,-24),(60,-24),(60,-12),(-60,-12)]),'#8A2A3E'),(poly([(-90,20),(-90,-80),(-14,-80),(-20,20)]),'#241F2E')]);c.restore()
def tasse(c,x,y,a=0.,s=1.,L=1.):
    G=Pik(c,4.4,L);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.line([(20,-26),(40,-24),(36,-6),(18,-8)],13.,G.ink,(1,1));G.line([(20,-26),(40,-24),(36,-6),(18,-8)],6.,'#F6EBD8',(1,1));G.group([(poly([(-24,-38),(24,-38),(18,0),(-18,0)]),'#F6EBD8')],[(poly([(-40,-50),(-8,-50),(-6,10),(-40,10)]),'#C9B8C8'),(poly([(-40,-24),(40,-24),(40,-16),(-40,-16)]),'#D9402E')]);c.restore()
def strasse(c,t,k=1.,oben=1.,cx=560,rauf=0.):
    c.clear(col('#151B45'));G=Pik(c,4.6);G.ink=TI;wolken(G,t);G.fill(ell(1560,190,84,84),'#E8EEFF',1.,True);G.fill(ell(1596,172,76,76),'#151B45',1.,True);hausfront(c,t,k,oben,cx,1010);G.fill(R4(-900,1006,3800,500),'#241C48',1.,True);G.fill(R4(-900,1006,3800,10),'#4A4080',1.,True);[G.fill(poly([(a,1036+b),(a+150,1036+b),(a+130,1042+b),(a-20,1042+b)]),'#3A3068',1.,True) for a in range(-900,2800,330) for b in(0,)]
# ================================================================== 1  he's very quiet (0-104)
def e1(t):
    sch=lambda t:sum(EASE['soft'](lin(a,a+13,t)) for a in(2,16,30))/3.;vx=lambda t:lerp(-260,900,sch(t))
    def druck_(t):
        w=(t-2)%14/14.;u=EASE['soft'](min(1.,w/.9));f=lambda p:(lerp(70,-80,p),0.,0.);n=int((t-2)//14)
        a,b=(lerp(60,-90,u),0.,.25*sm(.7,1.,u)),(lerp(-90,60,u),-50*sin(pi*u),.4*sin(pi*u));return dict(pel=(-34.,-214.),chest=(66.,-318.+8*sin(pi*u)),head=(128.,-376.+8*sin(pi*u)),yaw=.8,px=.6,lid=(.45,.45),ang=.3,mouth='zaehne',hl=(176.,-322.),hr=(182.,-296.),kl='flach',kr='flach',al=-1.3,ar=-1.3,bl=1,br=1,fl=a if n%2 else b,fr=b if n%2 else a,an=0.)
    A=Er([(0,druck_),(46,dict(pel=(-6.,-200.),chest=(6.,-340.),head=(34.,-420.),yaw=.5,hl=(-60.,-230.),hr=(80.,-230.),an=0.,mouth='zu')),(56,dict(yaw=-.9,px=-.9,lid=(.1,.1),brow=6.,an=0.,hl=(-60.,-230.),hr=(74.,-230.),chest=(8.,-398.),head=(26.,-500.)),4,'snap'),(68,dict(yaw=.9,px=.9,lid=(.1,.1),brow=6.,an=0.,hl=(-60.,-230.),hr=(74.,-230.),chest=(8.,-398.),head=(36.,-500.)),4,'snap'),(80,dict(yaw=.7,px=.2,py=-.9,an=0.,hr=(96.,-548.),kr='zeig',ar=-2.2,br=1,hl=(-60.,-230.),chest=(8.,-398.),head=(30.,-498.),lid=(.4,.4),mouth='schief'),5,'soft'),(88,dict(yaw=.8,px=.5,lid=(.4,.4),mouth='grins',an=1.,hl=(-60.,-230.),hr=(100.,-420.),kr='zeig',ar=-1.2,br=1,chest=(8.,-398.),head=(34.,-496.),ang=-.2),3,'snap')],x=lambda t:vx(t)-430 if t<47 else 470+0*(t-46),y=1020,sc=.60)
    def go(c):
        KZ(c,*((1.10,900,600) if t<46 else (2.15+.06*sm(46,86,t),600,790) if t<86 else (1.22,960,650)));strasse(c,t,1.,1.,1330)
        an=1. if t>=88 else 0.
        if an: P=A.lampe(t);Pic(c).fill(poly([(P[0],P[1]-5),(1330+66,870),(1330+70,1006),(1330-66,1010),(P[0],P[1]+5)]),'#FFF3C0',.20)
        v=vx(t);karren(c,v,1016,.72,.38,t,rad=v/43.,rot_=-.02*NX(t,46),dy=3*NX(t,46),rand='#7FA8E8')
        A.draw(c,t,.45,'#7FA8E8',(5.,4.))
        if an: Pic(c).fill(poly([(1264,874),(1396,874),(1400,1010),(1260,1010)]),'#FFF3C0',.30)
        88<=t<93 and knall(c,*A.lampe(t),18,46,9,6.,'#FFF8DC')
    return board(go,'#151B45')
# ================================================================== 2  the door (0-56)
def e2(t):
    o=U('soft',4,18,t);gx=U('soft',26,40,t);an=1.
    def go(c):
        c.clear(col(TI));G=Pik(c,5.,0.);G.ink=TI;w=440*o;cx=1080;G.fill(poly([(0,0),(1920,0),(1400,150),(760,150)]),'#0E1238',1.,True);G.fill(poly([(0,0),(760,150),(760,800),(0,1080)]),'#0B0E2E',1.,True);G.fill(poly([(1920,0),(1400,150),(1400,800),(1920,1080)]),'#0B0E2E',1.,True);G.fill(R4(760,150,640,650),'#141A4C',1.,True);G.fill(poly([(760,800),(1400,800),(1920,1080),(0,1080)]),'#090B26',1.,True)
        if o>.02:
            p=[(cx-185,230),(cx-185+w*.84,230),(cx-185+w*.84,800),(cx-185,800)];G.fill(poly(p),'#5E8ED8',1.,True);G.clip(poly(p),lambda:(wolken(G,t,('#4A74C0','#7AA4E8','#5E8ED8'))));G.fill(poly([p[3],p[2],(p[2][0]+w*.9+60,1080),(p[3][0]-w*1.1-60,1080)]),'#5E8ED8',.55,True);dx=p[1][0];G.group([(poly([(dx,230),(dx+74*o,190),(dx+74*o,860),(dx,800)]),'#6E4056')],rand=False)
            if o>.75:
                x=1020;s=.98+.08*gx;q=dict(D0,yaw=.0,px=0.,lid=(.35,.35),ang=.2,mouth='zu',pel=(0.,-226.),chest=(0.,-376.),head=(lerp(0,18,gx),-466.),hl=(-86.,-300.),hr=(90.,-300.),kl='ruhe',kr='ruhe',al=1.9,ar=1.2,bl=1,br=-1,fl=(-34.,0.,0.),fr=(38.,-60*sin(pi*gx),0.),an=1.,tilt=.06*gx)
                c.save();c.translate(x,806);m=skia.Matrix();m.setAll(1.35,.42,0,0,-.78,0,0,0,1);c.concat(m);c.scale(s,s);k=skia.Paint();k.setColorFilter(skia.ColorFilters.Blend(col('#0A0D2A'),skia.BlendMode.kSrcIn));c.saveLayer(skia.Rect.MakeLTRB(-300,-700,300,60),k);dieb(c,q,4.4,t);c.restore();c.restore()
                c.save();c.translate(x,806+6*gx);c.scale(s,s);k=skia.Paint();k.setColorFilter(skia.ColorFilters.Matrix([.16,0,0,0,.02, 0,.16,0,0,.03, 0,0,.22,0,.10, 0,0,0,1,0]));c.saveLayer(skia.Rect.MakeLTRB(-300,-700,300,60),k);dieb(c,q,4.4,t);c.restore();p_=lampe(q);c.restore();lx,ly=x+p_[0]*s,806+6*gx+p_[1]*s
                g=1.+14*U('in',40,56,t);[G.fill(ell(lx,ly,r*g,r*g),'#FFF3C0',a,True) for r,a in((150,.10),(84,.16),(40,.4),(17,1.))]
    return board(go,TI)
# ================================================================== 3  so much stuff, and nobody looks after it (0-206)
def e3(t):
    if t<66: cam=(1.06,900+20*sm(0,60,t),610)
    elif t<150: cam=(1.62+.10*sm(66,150,t),800,640)
    else: cam=(2.9+.2*sm(150,206,t),1010,520)
    def zu(t): return {k:v for k,v in schleich(t,150.,30.)[0].items()}
    wo=lambda t:760+(schleich(t,150.,30.)[1] if t<44 else schleich(44,150.,30.)[1])
    W_=dict(pel=(-4.,-232.),chest=(-22.,-386.),head=(-56.,-478.),yaw=-.8,fl=(-44.,0.,0.),fr=(44.,0.,0.),dl=-1,dr=-1,hl=(-70.,-300.),hr=(60.,-250.),bl=-1,br=1)
    A=Er([(0,lambda t:dict(zu(t),yaw=.8,px=.7,lid=(.3,.3),mouth='pfeif')),(44,dict(zu(44),yaw=.7,px=.2,lid=(-.2,-.2),mouth='zu',brow=8.),2),(52,dict(W_,px=-.9,lid=(-.4,-.4),pr=.8,mouth='zaehne',brow=12.),3,'snap'),(72,dict(W_,px=-.7,lid=(.35,.35),mouth='zu',ang=.3),6,'soft'),(88,dict(W_,yaw=-.35,px=-.1,py=-.5,lid=(.5,.5),mouth='schief',head=(-34.,-484.)),12,'soft'),(107,dict(W_,px=-1.,lid=(-.6,-.6),mouth='zaehne',ang=.4,brow=8.,head=(-70.,-470.)),2,'snap'),(122,dict(W_,pel=(-20.,-222.),chest=(-66.,-362.),head=(-126.,-430.),px=-.9,lid=(.35,-.1),mouth='zu',ang=.3,brow=6.,hl=(-118.,-300.)),6,'soft'),(131,lambda t:dict(W_,pel=(-20.,-222.),chest=(-66.,-362.),head=(-126.,-430.),px=-.9,lid=(.3,-.1),mouth='zu',ang=.3,brow=6.,hl=(-196.-26*max(NX(t,132,140),0),-316.),kl='zeig',al=pi-.1,bl=-1),3,'snap'),
        (150,dict(pel=(0.,-232.),chest=(8.,-392.),head=(20.,-490.),yaw=.2,px=0.,lid=(.3,.3),mouth='schief',hl=(-20.,-300.),hr=(40.,-296.),kl='sanft',kr='sanft',al=-.6,ar=-2.4,bl=1,br=-1)),(164,lambda t:dict(pel=(0.,-232.),chest=(8.,-392.+3*sin(t*1.1)),head=(20.,-488.),yaw=.1,px=.0,lid=(.5,.5),ang=-.2,mouth='grins',brow=8.+7*(t>=182)*(1 if (t//5)%2 else 0),hl=(-8.+16*sin(t*1.1),-312.),hr=(40.-16*sin(t*1.1),-306.),kl='flach',kr='flach',al=-.7,ar=-2.3,bl=1,br=-1),6,'soft')],x=lambda t:wo(t),y=FY)
    xx=A.x(t);zx=kv([(0,1220),(20,1160),(44,1330),(50,1330),(53,712),(86,712),(104,980),(106,985),(109,712),(150,712)],t);zy=kv([(0,820),(20,820),(44,760),(50,760),(53,690),(86,690),(104,650),(109,700),(150,700)],t);r=250. if t<150 else 0.
    pok=0.055*sum(math.exp(-(t-a)*.16)*sin((t-a)*.7) for a in(132,140) if t>=a)
    m1=U('pop',12,20,t);auf=U('soft',22,40,t)
    def szene(L):
        c=C_[0];c.save();dk=L<.5
        def leute(c):
            if not dk: dinge(c,t,('mantel',),1.);c.save();c.translate(704,500);c.rotate(math.degrees(pok));c.translate(-704,-500);zeig(c,'mantel',HK[0]+14,892,.94,0,1.);c.restore();return
            zeig(c,'schirm',556,FY,.84,t,0.,m=1.,hoch=lerp(60,150,m1),geh=.02*sin(t*.1),px=.8,lid=blk(t,47));w=t*.13
            if t<150: zeig(c,'mantel',HK[0]+14,892+10*m1,.94+.12*m1,t,0.,m=1.,auf=.12+.5*auf*(.8+.2*sin(t*.3)),hl=(-150.,-150.-240*auf),hr=(170.,-170.-190*auf+14*sin(t*.4)),px=.8 if t<66 else .2+.6*sin(t*.09),sl=.3,lid=blk(t,61),hut=(0.,-6*auf,.05*sin(w)))
            zeig(c,'regen',HK[2]+10,FY,1.,t,0.,m=1.,mund='o',px=.7 if t<66 else -.7,py=-.3,hl=(-60.,-140.-30*abs(sin(t*.25))),hr=(64.,-140.),fl=(-22.,0.,0.),fr=(24.,0.,0.),lid=blk(t,41,9))
            zeig(c,'wagen',1100,FY+4,.78,t,0.,m=1.,maul=.12+.35*(t>=150)*(.6+.4*sin(t*.35)),px=-.7,lid=blk(t,57,20));zeig(c,'pflanze',1440 if t<150 else 1260,FY,.86 if t<150 else 1.,t,0.,m=1.,maul=.2+.3*abs(sin(t*.2)),kopf=(-70.-40*(t>=150),-360.+10*sin(t*.15)),px=-.8,lid=blk(t,49,30))
        ort(c,cam,0,L,(leute,),gel=t<150);c.restore()
    C_=[None]
    def go(c):
        C_[0]=c;P=S_(cam,A.lampe(t));Z=S_(cam,(zx,zy))
        if t<150: schein(c,szene,P,Z,r*cam[0])
        else: szene(0.)
        c.save();kam(c,cam);A.draw(c,t,.5,WARM if t<150 else KALT,(6.,-3.) if t>=52 and t<150 else (-6.,-3.));c.restore()
        if t>=150: L_=S_(cam,A.lampe(t));G=Pic(c);[G.fill(ell(*L_,k,k),'#FFF3C0',.10) for k in(300,170,90)]
    return board(go,NA)
# ================================================================== 4  one after the other, and then all at once (0-172)
def zug(t):
    """the hook, and what hangs on it. for a moment"""
    n,k=divmod(t,13);g=U('in',5,12,k);x0,y0=((704,700),(920,700),(1440,800))[n];cam=(1.9,x0+60,y0-30)
    def go(c):
        ohne=('mantel',) if n==0 else ('mantel','regen') if n==1 else ('mantel','regen','pflanze')
        def szene(L): c.save();ort(c,cam,0,L,(lambda c:dinge(c,t,ohne,L),),gel=False);c.restore()
        schein(c,szene,(1500,-200),(960,560),470);c.save();kam(c,cam);dx=1500*g*g;w=.16*g
        zeig(c,('mantel','regen','pflanze')[n],(HK[0]+14,HK[2]+10,1440)[n]+dx,(892,FY,FY)[n]-60*g,(.94,1.,.86)[n],0,1.,rot_=20*g,**(dict(dy=-116.) if n==1 else {}))
        G=Pik(c,4.6,.7);hx=lerp(x0+560,(x0+44,x0+30,x0+20)[n],U('snap',0,4,k))+dx;hy=(560,640,800)[n]-40*g;P=[(hx+900,hy+120),(hx+400,hy+60),(hx,hy)];S_1=[(poly([(hx+60+i*90,hy-100),(hx+104+i*90,hy-100),(hx+124+i*90,hy+260),(hx+80+i*90,hy+260)]),ST1) for i in range(10)];[G.group([(z,'#7E86A8')]) for z in handp((hx+8,hy),pi+.1,'griff',1.7,-1)];G.group([(tube([P[0],P[1],(hx+30,hy+4)],[34,30,24],cap=(1,0)),PU)],S_1)
        if n<2 and k>=6: G2=Pik(c,4.2,1.)
        if k>=6: staub(c,x0,(520,520,FY)[n],lin(6,13,k),26.,n+2,'#F6E3C4','#CDA98C')
        c.restore()
    return board(go,NA)
def e4(t):
    if t<39: return zug(t)
    T=t-39;V=5.2;px=430+V*T-V*22*U('soft',64,70,T)*0;st=T if T<62 else 62 if T<96 else T-34;X=410+V*st;ph=st*.19;f1=lambda o:(lambda p:((60*cos(p)),-max(0,38*sin(p)),0.))(ph+o)
    dreh=U('snap',63,67,T)*(1-U('soft',90,96,T))
    TR_=dict(pel=(-20.,-196.),chest=(70.,-282.),head=(150.,-312.),hl=(-40.,-236.),hr=(-10.,-226.),kl='griff',kr='griff',al=2.6,ar=2.6,bl=-1,br=-1)
    A=Er([(0,lambda t:dict(TR_,fl=f1(0),fr=f1(pi),yaw=.8,px=.6,lid=(.5,.5),mouth='grins',ang=-.1)),(62,dict(TR_,yaw=.2,px=-.7,lid=(-.1,-.1),mouth='zu',brow=8.)),(63,dict(TR_,yaw=-.95,px=-.8,head=(120.,-352.),lid=(-.3,-.3),pr=.8,mouth='o',brow=12.,tilt=-.1),3,'snap'),(78,dict(TR_,yaw=-.95,px=-.8,head=(120.,-350.),lid=(.4,.4),mouth='schief',ang=.2),5,'soft'),(90,dict(TR_,yaw=.8,px=.6,lid=(.5,.5),mouth='schief',brow=2.),5,'soft'),(96,lambda t:dict(TR_,fl=f1(0),fr=f1(pi),yaw=.8,px=.6,lid=(.5,.5),mouth='grins',ang=-.1))],x=lambda t:X if t==T else 410+V*(t if t<62 else 62 if t<96 else t-34),y=1020,sc=.72)
    cam=(1.16,X-200+40*sm(0,130,T),700) if not 28<=T<56 else (2.35,X-40,872);hop=lambda o:abs(sin(ph+o))
    def szene(L):
        c=C_[0];c.save();dk=L<.5;kam(c,cam)
        if dk: strasse(c,T,1.,1.,150);G=Pic(c);[(G.fill(poly([(a,1006),(a,h_),(a+30,h_-26),(a+280,h_-26),(a+310,h_),(a+310,1006)]),k_,1.),[G.fill(R4(a+40+i*64,h_+50+j*96,34,52),'#141236',1.) for i in range(4) for j in range(int((960-h_-50)//96))]) for a,h_,k_ in((520,560,'#2C2358'),(850,470,'#33285F'),(1180,600,'#2A2152'),(1510,520,'#31265C'),(1840,580,'#2C2358'))];G.fill(R4(-900,1002,4000,8),'#4A4080',1.)
        else: G=Pic(c);G.fill(R4(-900,-400,4000,1410),'#6A58A0');[G.fill(poly([(a,b),(a+110,b),(a+110,b+52),(a,b+52)]),'#5A4890') for b in range(-400,1000,64) for a in range(-900+(33 if (b//64)%2 else 0),2600,122)];G.fill(R4(-900,1006,4000,400),'#8A80B8');G.fill(R4(-900,1006,4000,10),'#C9BEE8')
        w=1.
        if dk:
            zeig(c,'wagen',X-900,1020-6*hop(1),.70,T,0.,m=1.,maul=.15+.4*abs(sin(T*.17)),rad=st*.12,px=.5,lid=blk(T,51));zeig(c,'schirm',X-690,1012,.66,T,0.,m=1.,hoch=170.,geh=st*.045,px=.6,lid=blk(T,43,5))
            zeig(c,'pflanze',X-500,1018-16*hop(.8),.80,T,0.,m=1.,maul=.2+.3*hop(.3),kopf=(50.,-350.+16*hop(1.4)),px=.7,py=.2,fl=(-26.+30*cos(ph*1.3),-max(0,24*sin(ph*1.3)),0.),fr=(28.-30*cos(ph*1.3),-max(0,-24*sin(ph*1.3)),0.))
            zeig(c,'mantel',X-290,1018-12*hop(0),.86,T,0.,m=1.,auf=.15,sl=.0,lid=.2+.8*blk(T,59),hl=(-120.,-150.-30*sin(ph)),hr=(140.,-380.),px=.5,lean=.10,hut=(0.,-10*hop(.5),0.))
            zeig(c,'sessel',X-60,1018-4*hop(0),.60,T,0.,m=1.,steh=.75,gang=ph,px=.5,py=.3,lid=.15+.85*blk(T,67,3),maul=.18,hl=(-190.,-200.),hr=(190.,-470.),kr='zeig',ar=-.2,rot_=7.);zeig(c,'regen',X-86,1018-376-10*hop(0),.74,T,0.,m=1.,mund='o',px=.5,hl=(-64.,-160.-40*hop(.4)),hr=(66.,-160.-40*hop(1.2)),fl=(-30.,-4.,-.5),fr=(36.,-4.,-.5))
        else:
            zeig(c,'pflanze',X-500,1018,.80,0,1.);zeig(c,'mantel',X-290,1018,.86,0,1.);zeig(c,'sessel',X-60,1018-64,.60,0,1.,rot_=11.);zeig(c,'regen',X-86,1018-376,.74,0,1.);zeig(c,'wagen',X-900,1020,.70,0,1.);zeig(c,'schirm',X-690,1012,.66,0,1.)
        c.restore()
    C_=[None]
    def go(c):
        C_[0]=c;P=S_(cam,A.lampe(T));vor=S_(cam,(X+470,820));hint=S_(cam,(X-230,760));u=dreh;Z=(lerp(vor[0],hint[0],u),lerp(vor[1],hint[1],u)+60*sin(pi*u));schein(c,szene,P,Z,lerp(215,350,u))
        c.save();kam(c,cam);A.draw(c,T,.5,WARM,(-6.,-3.));c.restore()
    return board(go,'#151B45')
# ================================================================== 5  every time he opens it (0-262)
TUE=[(0,1.),(16,1.),(22,0.),(74,0.),(79,1.),(112,1.),(120,0.),(140,0.),(145,1.),(176,1.),(182,0.),(194,0.),(197,1.),(226,1.),(252,0.)]
def e5(t):
    auf=kv(TUE,t);n=0 if t<50 else 1 if t<130 else 2 if t<188 else 3
    wk=sum(math.exp(-(t-a)*.25)*sin((t-a)*1.5) for a in(22,120,182,252) if t>=a)+(1.0*sin(t*1.1) if 44<=t<64 else 0)+(1.6*sin(t*1.0) if 124<=t<138 else 0)+(2.2*sin(t*1.25) if 184<=t<194 else 0)
    ST_=dict(fl=(-40.,0.,0.),fr=(44.,0.,0.),pel=(0.,-236.),chest=(14.,-396.),head=(44.,-492.))
    auf_=dict(ST_,hr=(250.,-420.),kr='griff',ar=0.,br=1,hl=(-40.,-250.));H_=dict(hl=(-60.,-240.),hr=(70.,-236.))
    A=Er([(0,lambda t:dict(ST_,yaw=.8,px=.5,lid=(.5,.5),mouth='smile',hl=(20.+14*sin(t*1.2),-330.),hr=(66.-14*sin(t*1.2),-324.),kl='flach',kr='flach',al=-.4,ar=-2.6,bl=1,br=-1)),(14,dict(auf_,yaw=.8,px=.5,lid=(.5,.5),mouth='smile'),4,'snap'),(27,dict(ST_,**H_,head=(20.,-496.),yaw=-.1,px=0.,lid=(.55,.55),mouth='smile',brow=5.),6,'soft'),(47,dict(ST_,**H_,head=(14.,-494.),yaw=-.1,px=.0,lid=(-.4,-.4),pr=.8,mouth='zu',brow=12.),2,'snap'),(58,dict(ST_,**H_,head=(14.,-494.),yaw=.1,px=.95,lid=(-.1,-.1),mouth='zaehne',brow=8.),3,'snap'),(68,dict(auf_,yaw=.8,px=.6,lid=(.2,.2),mouth='zu',ang=.3),5,'soft'),(80,dict(auf_,yaw=.85,px=.5,lid=(-.5,-.5),pr=.7,mouth='o',brow=14.,head=(30.,-500.)),2,'snap'),(92,dict(ST_,yaw=.3,px=.7,lid=(.35,-.1),mouth='schief',ang=.2,brow=6.,hr=(96.,-540.),kr='zeig',ar=-2.4,br=1,hl=(-60.,-240.),head=(34.,-488.),tilt=.10),5,'soft'),(106,dict(auf_,yaw=.8,px=.6,lid=(.2,.2),mouth='zu',ang=.3),5,'soft'),(120,dict(auf_,head=(80.,-478.),chest=(40.,-390.),yaw=.95,px=.7,lid=(.1,.1),mouth='zu',brow=4.,ang=.2),4,'soft'),(141,dict(auf_,yaw=.85,px=.5,lid=(-.6,-.6),pr=.6,mouth='o',brow=14.,head=(24.,-504.)),2,'snap'),(158,dict(auf_,yaw=.6,px=.2,py=.9,nod=.8,lid=(.2,.2),mouth='zaehne',brow=8.,ang=-.4),4,'soft'),(170,dict(auf_,yaw=.8,px=.6,lid=(-.2,-.2),mouth='zaehne',brow=10.,ang=-.5),4,'soft'),(184,dict(auf_,yaw=.8,px=.6,lid=(.1,.1),mouth='zaehne',ang=.6,brow=-2.,chest=(20.,-384.),head=(60.,-470.)),3,'snap'),(196,dict(auf_,yaw=.8,px=.5,lid=(-1.,-1.),eye=1.12,pr=.42,mouth='o',brow=18.,ang=-.5,blass=.8,head=(16.,-508.),chest=(4.,-402.)),2,'snap'),(218,dict(auf_,yaw=.8,px=.5,lid=(-.9,-.9),eye=1.1,pr=.42,mouth='zaehne',brow=14.,ang=-.6,blass=1.,head=(20.,-500.)),5,'soft'),(250,dict(ST_,**H_,yaw=.3,px=0.,lid=(-.8,-.8),eye=1.1,pr=.42,mouth='zaehne',brow=14.,ang=-.6,blass=1.,head=(6.,-500.)),5,'soft')],x=lambda t:270.-(0 if t<253 else 9*(t-253)),y=1215,sc=1.42)
    def innen(c):
        Z=lambda k,x,y,s,f=1,rot_=0.,**q:zeig(c,k,x,y,s,0,1.,f,rot_,**q)
        if n==0: Z('mantel',560,846,.98);Z('schirm',690,800,.95);Z('sessel',900,852,1.02);Z('regen',1120,852,1.05,dy=0.);Z('wagen',1255,812,.80);Z('pflanze',1400,856,.98)
        elif n==1: Z('schirm',610,850,.98,1,-14.);Z('sessel',930,852,1.20);Z('mantel',930,812,1.02,ohnehut=1);Z('regen',930,300,.0+.86);Z('pflanze',1260,852,1.08);hut(c,1262,404,1.1,.12);Z('wagen',1420,830,.70,-1)
        elif n==2:
            Z('sessel',700,848,1.0);Z('mantel',1240,850,1.06,-1);Z('pflanze',1410,852,.98);Z('regen',960,800,1.05);G=Pik(c,4.6);G.group([(poly([(800,700),(1130,700),(1160,870),(770,870)]),'#C9963A')],[(poly([(740,690),(850,690),(830,880),(740,880)]),'#8A5A2A')]);G.group([(poly([(780,690),(1150,690),(1190,776),(1100,752),(1010,784),(920,752),(830,784),(742,770)]),'#F6EBD8')],[(poly([(740,680),(840,680),(820,800),(740,800)]),'#C9B8C8')]);Z('wagen',1085,880,.0+.62)
            for i,(x,y1) in enumerate(((860,716),(1000,722),(1090,712))):
                u=min(1.,max(0.,(t-144)/6.))**2;b=26*abs(sin(max(0,t-150)*.7))*math.exp(-max(0,t-150)*.25)
                if i<2: tasse(c,x,lerp(560,y1,u)-b,.5*(1-u)*(1 if i else -1),1.)
        else:
            sw=.05*math.exp(-max(0,t-197)*.03)*sin((t-197)*.42);c.save();c.translate(1000,860);c.rotate(math.degrees(sw));c.translate(-1000,-860);Z('sessel',1000,862,.72);Z('wagen',1000,862-345,.62);c.save();c.translate(0,-16*sin((t-197)*.42)*0);Z('pflanze',1012,862-345-208,.46);c.restore();c.restore();Z('mantel',620,300,.94,1,180.,ohnehut=1);hut(c,620,852,.94,0.);Z('schirm',620,262,.44,1,4+3*sin((t-197)*.4));w=.35*sin((t-197)*.24)*math.exp(-max(0,t-197)*.02);c.save();c.translate(1330,130);c.rotate(math.degrees(w));Z('regen',0,300,.95,dy=0.);c.restore()
    E=[]
    if auf<.05:
        o_=lambda a,b,e:U('pop',a,a+3,t)*(1-U('in',b,b+2,t)) if t<e else 0.
        z1=[(1,-52,0,.5,34,66,.4),(1,30,0,-.5,34,66,.4),(-1,-60,10,0,39,66,-.3),(-1,40,-20,.3,43,66,.2),(-1,96,-20,-.3,43,66,.2)]
        E=[(w,ex,ey,sl,px if t<56 else -.8,.3,1-U('pop',a,a+3,t)*(1-U('in',b-7,b-5,t))) for w,ex,ey,sl,a,b,px in z1 if a<=t<b]+[(w,ex+20*sin(t*.9),ey+16*sin(t*1.3),sl,.2,0.,0.) for w,ex,ey,sl,a,b,px in z1 if 124<=t<139 or 184<=t<194]
    nah=80<=t<98 or 198<=t<214
    def go(c):
        z=1.;c.clear(col('#12163C'));G=Pic(c)
        if nah: KZ(c,2.0+.1*lin(80,98,t)+.1*lin(198,214,t),440,560)
        else: KZ(c,1.+.03*sm(100,200,t),960+6*wk,548)
        G.fill(R4(-300,-200,2600,1500),'#1A1F50');[G.fill(poly([(a,b),(a+150,b),(a+150,b+66),(a,b+66)]),'#20265C') for b in range(-200,900,84) for a in range(-300+(80 if (b//84)%2 else 0),2300,168)];G.fill(R4(-300,900,2600,400),'#0E1132');L=.86 if A.at(t)['yaw']>.25 else .30;heckwand(c,t,auf,L,innen,wk,E)
        if n==2 and 146<=t<=182:                                 # one cup doesn't stay
            u=t-146;x=1090-13*u;y=min(1040,700+1.1*u*u) if u<17 else 1040-22*abs(sin((u-17)*.5))*math.exp(-(u-17)*.12);tasse(c,x,y,-u*.3 if u<34 else -10.2,1.3)
        if A.at(t)['yaw']<=.25 and t<250: P=A.lampe(t);[G.fill(ell(*P,r,r),'#FFF3C0',.10) for r in(300,170,90)]
        A.draw(c,t,.80 if L>.5 else .62,WARM if L>.5 else None,(-6.,-3.));t<248 and A.at(t)['yaw']>.25 and (lambda P:G.fill(poly([(P[0]+10,P[1]-14),(1500,80),(1500,900),(P[0]+10,P[1]+14)]),'#FFF3C0',.09))(A.lampe(t))
    return board(go,'#12163C')
# ================================================================== 6  in front it's quiet. behind him it isn't (0-196)
def kabine(c,t,innen,A,P=None,Z=None,r=0.,k=1.,ls=0.,vorn=None,L_=.0,tl=.55,baender=True):
    """we look in through the windscreen. innen(L): who's behind him and beside him. A: he"""
    ho=ruck(t)*2.4
    def szene(L):
        G=Pik(c,5.,1. if L>.5 else 0.,None,tief=.84);G.fill(R4(-200,-200,2400,1500),'#7A5E52');G.fill(poly([(-200,-200),(2200,-200),(1500,170),(420,170)]),'#5E4840');G.fill(poly([(420,170),(1500,170),(1500,760),(420,760)]),'#B89A7E');G.fill(poly([(420,170),(560,170),(520,760),(420,760)]),'#9A7C66');[G.line([(x,170),(x+(x-960)*.0,760)],5.,'#8A6A5A',(1,1),sm=False) for x in(690,960,1230)]
        innen(c,L,0)
        for x in(640,1290): G.group([(blob([(x-190,1100,0),(x-206,760),(x-160,640),(x+160,640),(x+206,760),(x+190,1100,0)]),'#4E6A8E')],[(blob([(x-300,1100,0),(x-300,600,0),(x-90,600),(x-120,1100,0)]),'#2E4468')])
        innen(c,L,1)
    c.save();c.translate(0,ho)
    if Z is None: szene(L_)
    else: schein(c,szene,P or A.lampe(t),Z,r,k)
    if baender: G=Pic(c);x=((t*70)%2600)-500;G.fill(poly([(x,-100),(x+130,-100),(x-160,1200),(x-420,1200)]),'#F2A33A',.10)
    A.draw(c,t,tl,WARM if k>.05 and Z is not None else KALT,(-6.,-3.))
    G=Pik(c,6.,.45,KALT,(0.,6.),tief=.62);w=.10*sin(t*.21)+ls                              # the wheel
    p=skia.Path();p.addOval(skia.Rect.MakeLTRB(1080,820,1480,1090));kk=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=40.,Color=col(G.ink));c.drawPath(p,kk);kk.setStrokeWidth(28.);kk.setColor(col('#2E2A44'));c.drawPath(p,kk);G.line([(1100+0*w,950),(1460,950+60*w)],26.,G.ink,(1,1),sm=False);G.line([(1100,950),(1460,950+60*w)],15.,'#3A3654',(1,1),sm=False)
    vorn and vorn(c)
    G.group([(poly([(-200,985),(500,960),(1420,960),(2200,985),(2200,1300),(-200,1300)]),'#6E5248')],[(poly([(-200,1024),(2200,1024),(2200,1300),(-200,1300)]),'#4A3438')])
    # the frame round the glass, and the mirror
    q=skia.Path();q.addRect(skia.Rect.MakeLTRB(-300,-300,2300,1500));H_=blob([(150,1010,0),(250,150),(330,96),(1590,96),(1670,150),(1770,1010,0)]);R_=skia.Op(q,H_,skia.PathOp.kDifference_PathOp);G=Pik(c,7.,.42,KALT,(0.,-6.),tief=.62);c.drawPath(R_,G.pt(G.f(VK)));G.clip(R_,lambda:(G.fill(R4(-300,1010,2600,400),VR),G.fill(R4(-300,994,2600,18),'#F6EBD8'),G.fill(R4(-300,-300,2600,340),VKD)));kk=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9.,Color=col(G.ink));c.drawPath(H_,kk);G.fill(poly([(360,96),(620,96),(380,1010),(170,1010)]),'#FFFFFF',.05)
    for x,a in((420,-.5),(1180,-.5)): G.line([(x+420,1008),(x+30,960)],14.,G.ink,(1,.7),sm=False)
    c.restore()
def spiegel(c,t,L=0.,wer=None):
    G=Pik(c,5.,.42,KALT,(0.,5.));G.line([(960,60),(960,130)],16.,G.ink,(1,1),sm=False);p=blob([(800,130),(960,112),(1120,130),(1124,214),(960,232),(796,214)]);G.group([(p,'#2E2A44')],rand=False);p2=blob([(812,140),(960,124),(1108,140),(1110,206),(960,220),(810,206)]);G.fill(p2,'#121642',1.,True);wer and G.clip(p2,lambda:wer(G))
def e6(t):
    lenk=dict(pel=(0.,-200.),chest=(0.,-372.),fl=(-30.,0.,0.),fr=(30.,0.,0.),bl=1,br=-1,kl='griff',kr='griff');w=lambda t:.10*sin(t*.21);HL=lambda t:dict(hl=(-112.,-302.-14*w(t)*4),hr=(112.,-302.+14*w(t)*4),al=-pi/2+.3,ar=-pi/2-.3)
    k=kv([(0,1.),(140,1.),(142,.45),(145,.9),(150,.9),(153,.35),(157,.7),(168,.7),(172,.4),(176,.55),(181,.0)],t)
    A=Er([(0,lambda t:dict(lenk,**HL(t),head=(0.,-474.),yaw=.0,px=0.,lid=(.35,.35),mouth='pfeif',ang=-.1)),(32,lambda t:dict(lenk,**HL(t),head=(0.,-474.),yaw=.0,px=.1,py=-.1,lid=(.1,.1),mouth='zu',brow=4.)),(52,lambda t:dict(lenk,**HL(t),head=(4.,-472.),yaw=-.12,px=-.8,py=-.95,nod=-.7,lid=(-.3,-.3),mouth='zu',brow=10.),4,'snap'),(64,lambda t:dict(lenk,**HL(t),head=(-14.,-478.),yaw=-.95,px=-.9,lid=(-.4,-.4),pr=.7,mouth='zaehne',brow=12.),3,'snap'),(80,lambda t:dict(lenk,**HL(t),head=(-8.,-474.),yaw=-.85,px=-.8,lid=(.4,.4),mouth='schief',ang=.2),6,'soft'),(88,lambda t:dict(lenk,**HL(t),head=(0.,-474.),yaw=.0,px=0.,lid=(.4,.4),mouth='pfeif'),5,'soft'),(108,lambda t:dict(lenk,**HL(t),head=(0.,-474.),yaw=.0,px=-.95,lid=(-.2,-.2),mouth='zu',brow=8.),2,'snap'),(118,lambda t:dict(lenk,**HL(t),head=(-10.,-478.),yaw=-.9,px=-.9,lid=(-.8,-.8),pr=.55,mouth='o',brow=14.,ang=-.3),3,'snap'),(136,lambda t:dict(lenk,**HL(t),head=(0.,-476.),yaw=.0,px=0.,lid=(-.8,-.8),pr=.55,mouth='zaehne',brow=14.,ang=-.5,blass=.6),4,'soft'),(143,lambda t:dict(lenk,**HL(t),head=(0.,-476.),yaw=.0,px=0.,py=-.95,lid=(-.4,-.4),pr=.8,mouth='zu',brow=12.,blass=.6),2,'snap'),
        (158,lambda t:{**dict(lenk,**HL(t),head=(-6.,-470.),yaw=.1,px=0.,py=-.9,lid=(.0,.0),mouth='zaehne',ang=.3,blass=.6,tilt=.12),**dict(hr=(66.+10*(t%6<3),-560.),kr='zeig',ar=-2.5,br=1)},4,'snap'),(171,lambda t:dict({**lenk,**HL(t),'hr':(210.,-430.)},head=(-2.,-474.),yaw=.05,px=0.,py=-.9,lid=(-.3,-.3),mouth='zu',brow=8.,blass=.7),2,'snap'),(177,lambda t:dict(lenk,**HL(t),head=(0.,-478.),yaw=.0,px=0.,py=-.9,lid=(-.6,-.6),pr=.6,mouth='traurig',ang=-.6,brow=10.,blass=.8),3,'snap'),(184,lambda t:dict(lenk,**HL(t),head=(0.,-466.),yaw=.0,px=0.,py=0.,lid=(-1.,-1.),eye=1.12,pr=.4,mouth='traurig',ang=-.6,brow=16.,blass=1.,an=0.),2,'snap')],x=1290.,y=1330.,sc=1.5)
    pf=U('soft',92,108,t);yw=A.at(t)['yaw'];n1=lin(-.1,-.9,yw)
    def innen(c,L,neben):
        dk=L<.5;T0=t;Z=lambda k,x,y,s,f=1,rot_=0.,**q:zeig(c,k,x,y,s,t,L,f,rot_,**q)
        if not neben:
            c.save();c.clipRect(skia.Rect.MakeLTRB(420,170,1500,760));e=lambda a:U('pop',a,a+3,t) if t<176 else U('pop',182+(a%5),185+(a%5),t);b=lambda o:blk(t,47,o)
            if not dk: Z('sessel',700,960,1.0);Z('mantel',930,980,1.12);Z('wagen',1130,900,.8);Z('regen',1010,800,.7)
            elif t<64 or t>=176:                                 # only the eyes, one after the other
                G=Pik(c,4.6,0.)
                for x,y,a,sl,s_,o in((650,430,18,-.2,1.5,0),(730,430,18,-.2,1.5,0),(900,300,26,.6,1.1,9),(955,300,26,-.6,1.1,9),(1105,520,33,-.6,1.,20),(1160,520,33,.6,1.,20),(1016,610,39,0.,.8,31),(1050,610,39,0.,.8,31),(1240,400,44,0.,1.7,13)):
                    u=e(a)*(1-b(o));u>.05 and aug(G,x,y,24*s_,20*s_,sl,.35 if t<176 else .5,.1,1-min(1,u))
            else: Z('sessel',700,960,1.0,m=1.,px=.4,maul=.15);Z('mantel',930,980,1.12,m=1.,auf=.15,px=.4);Z('wagen',1130,900,.8,m=1.,maul=.1,px=.4);Z('regen',1010,800,.7,m=1.,px=.4)
            c.restore();return
        if t>=92:
            y=lerp(1500,1130,pf)
            if dk: Z('pflanze',640,y,1.55,m=1.,maul=.16+.14*sin(t*.4),kopf=(60.,-360.+8*sin(t*.3)),px=.4 if t<176 else .9,py=.1,lid=blk(t,37),fl=(-26.,0.,0.))
            else: Z('pflanze',640,y,1.55)
            G=Pik(c,5.,1. if not dk else 0.);t>=112 and G.group([(poly([(470,770),(500,752),(840,1080),(790,1100)]),'#3A3A52')],[(poly([(470,790),(500,790),(840,1110),(790,1110)]),'#24243A')])      # the belt. safety first
    def go(c):
        Z=(lerp(960,620,n1),lerp(620,560,n1)) if t<100 else (lerp(960,650,n1),lerp(620,640,n1));r=lerp(0,400,min(1,n1*1.4))
        z=1.+.05*sm(0,60,t);KZ(c,*((z,960,540) if t<136 else (1.75+.08*sm(136,196,t),1240,560)));kabine(c,t,innen,A,None,Z if n1>.04 else None,max(1.,r),k)
        if n1<.3: P=A.lampe(t);G=Pic(c);[G.fill(ell(*P,r_,r_),'#FFF3C0',.12*k) for r_ in(420,240,120)]
        spiegel(c,t,0.,lambda G:[aug(G,x,172,22,17,sl,-.3,0,1-U('pop',46,49,t)) for x,sl in((905,.5),(955,-.5),(1020,-.2),(1066,.2))] if 46<=t<64 else None)
    return board(go,'#0C1238')
# ================================================================== 7  all of them (0-72)
def e7(t):
    schrei=t<26 or 48<=t;n=0 if t<26 else 1;ka=abs(sin(t*2.1)) if schrei else 0.;zi=(5*sin(t*4.4),4*cos(t*5.1)) if schrei else (0.,0.)
    A=Er([(0,dict(pel=(0.,-200.),chest=(0.,-372.),head=(0.,-486.),yaw=.0,px=0.,lid=(-1.,-1.),eye=1.2,pr=.35,mouth='schrei',J=1.5,brow=20.,ang=-.5,blass=1.,hl=(-130.,-470.),hr=(130.,-470.),kl='flach',kr='flach',al=-1.9,ar=-1.2,bl=-1,br=1,an=0.)),(26,dict(pel=(0.,-200.),chest=(0.,-368.),head=(0.,-470.),yaw=-.6,px=-.9,lid=(-.4,-.4),pr=.6,mouth='zu',brow=12.,blass=1.,hl=(-120.,-440.),hr=(120.,-440.),kl='flach',kr='flach',al=-1.9,ar=-1.2,bl=-1,br=1,an=0.),3,'snap'),(37,dict(pel=(0.,-200.),chest=(0.,-368.),head=(0.,-470.),yaw=.6,px=.9,lid=(-.4,-.4),pr=.6,mouth='zu',brow=12.,blass=1.,hl=(-120.,-440.),hr=(120.,-440.),kl='flach',kr='flach',al=-1.9,ar=-1.2,bl=-1,br=1,an=0.),4,'snap'),(48,dict(pel=(0.,-200.),chest=(0.,-376.),head=(0.,-496.),yaw=.0,px=0.,lid=(-1.,-1.),eye=1.25,pr=.3,mouth='schrei',J=1.7,brow=22.,ang=-.6,blass=1.,hl=(-140.,-500.),hr=(140.,-500.),kl='flach',kr='flach',al=-1.9,ar=-1.2,bl=-1,br=1,an=0.),2,'snap')],x=960.,y=1500.,sc=1.75)
    def go(c):
        G=Pic(c);a,b=(('#D9502E','#F2A33A') if schrei else ('#26205A','#2E2A6E'));G.fill(R4(0,0,1920,1080),a);[G.fill(poly([(960,560),polar((960,560),i*pi/8+(.03*t if schrei else 0),1500),polar((960,560),(i+.5)*pi/8+(.03*t if schrei else 0),1500)]),b) for i in range(16)]
        KZ(c,1.04+(.03*lin(0,26,t) if t<26 else .0 if t<48 else .06+.06*lin(48,72,t)),960-zi[0],560-zi[1]);q=dict(m=1.);nx=-.7 if t<37 else .7;o=1. if schrei else .08;px=lambda d:(0. if schrei else d);tt=t if schrei else 26;Z=lambda k,x,y,s,f=1,rot_=0.,**w:(c.save(),c.translate(x,y),rot_ and c.rotate(rot_),c.scale(s*f,s),WE[k](c,w,5.,tt,.62 if schrei else .25,'#FFE0A0' if schrei else KALT,(6.,5.)),c.restore())
        Z('schirm',960,520,1.5,m=1.,hoch=180.,geh=.02*t if schrei else 0.,lid=0. if schrei else .3,px=px(nx))
        Z('sessel',1420,1240,1.75,m=1.,maul=.2+.9*o*(.8+.2*ka),lid=-.2 if schrei else .1,px=px(-nx),py=0.,hl=(-190.,-430.-30*ka) if schrei else None,hr=(196.,-440.+30*ka) if schrei else None,kl='flach',kr='flach');Z('mantel',500,1330,2.05,m=1.,auf=.1+1.*o*(.85+.15*ka),hl=(-150.,-420.-20*ka) if schrei else (-140.,-150.),hr=(160.,-300.) if schrei else (130.,-150.),px=px(.8 if t<37 else -.5),sl=-.5 if schrei else .1,hut=(0.,-46*o-10*ka,.1*ka))
        A.draw(c,t,.95 if schrei else .5,'#FFE0A0' if schrei else KALT,(-6.,-3.))
        Z('pflanze',1730,1260,1.75,-1,m=1.,maul=.1+1.1*o*(.8+.2*ka),kopf=(60.,-380.-16*ka),px=px(.8),lid=-.1);Z('wagen',230,1290,1.55,m=1.,maul=.06+.95*o*(.85+.15*ka),px=px(.8),zunge=o*.8);Z('regen',1290,1180,1.55,m=1.,mund='o',px=px(-.8 if t<37 else .2),hl=(-70.,-240.-20*ka) if schrei else None,hr=(70.,-240.+20*ka) if schrei else None,dy=-8*ka)
    return board(go,'#26205A')
# ================================================================== the country, at night and by day
def renn(t,per=9.,hoch=26.,**k):
    """he runs: nothing on him stays where it was"""
    p=t/per*2*pi;f=lambda a:(-10+104*cos(a),-max(0.,74*sin(a)),-.7*max(0,sin(a))+.25*cos(a));y=abs(sin(p))*hoch;return {**dict(pel=(-6.,-226.-y),chest=(48.,-366.-y),head=(104.,-452.-y*1.2),fl=f(p),fr=f(p+pi),hl=(-90.+60*sin(p),-420.-40*cos(p)-y),hr=(176.+34*sin(p),-404.+40*cos(p)-y),kl='flach',kr='flach',al=-2.3,ar=-.7,bl=-1,br=1,yaw=.9,px=.7,lid=(-.8,-.8),pr=.55,mouth='schrei',J=1.2+.3*sin(t),brow=16.,ang=-.5,blass=.8,an=0.),**k}
def land(c,X,t,tag=0.,strand=0.):
    """hills, a road. X: how far we have come. tag 0 night 1 morning"""
    M=lambda a,b:mixc(a,b,tag);G=Pic(c);G.fill(R4(-900,-900,3800,3000),M('#141A48','#F6C98A'))
    [G.fill(R4(-900,y,3800,1200),M(a,b)) for y,a,b in((250,'#1A2258','#F8D79A'),(450,'#222C6A','#FBE4B0'))]
    if tag<.6: R=random.Random(4);[G.fill(ell(R.uniform(-300,2300),R.uniform(-300,600),z,z),'#C9D6FF',(.5+.5*sin(t*.1+i))*(1-tag)) for i in range(70) for z in(R.choice((2,2.6,3.6)),)];G.fill(ell(1430,300,110,110),'#E8EEFF',1-tag);G.fill(ell(1474,276,99,99),mixc('#1A2258','#141A48',0.),1-tag)
    else: G.fill(ell(1420,330,130,130),'#FFF6D0');[G.fill(ell(1420,330,k,k),'#FFF6D0',.18) for k in(190,270)]
    def huegel(v,y,h,cl,sd,baum=0):
        o=X*v;P=[(x,y-h*(.5+.5*sin((x+o)*.0021+sd))-h*.35*sin((x+o)*.0053+sd*2)) for x in range(-400,2400,40)];G.fill(poly(P+[(2400,1400),(-400,1400)]),cl)
        if baum:
            k0=int((o-400)//baum)
            for k in range(k0,k0+int(2900/baum)+2):
                R=random.Random(k*7+sd*100);x=k*baum+R.uniform(-60,60)-o;yy=y-h*(.5+.5*sin((x+o)*.0021+sd))-h*.35*sin((x+o)*.0053+sd*2);s_=R.uniform(.8,1.5)*(1.6 if v>.4 else 1.);G.fill(poly([(x-6*s_,yy+20),(x+6*s_,yy+20),(x+4*s_,yy-60*s_),(x-4*s_,yy-60*s_)]),mixc(cl,'#0A0C24',.4));[G.fill(poly([(x-w*s_,yy-a*s_),(x+w*s_,yy-a*s_),(x+8*s_,yy-b*s_)]),mixc(cl,M('#0A0C24','#3E6A4A'),q_)) for w,a,b,q_ in((46,34,110,.30),(36,76,150,.24),(24,118,190,.18))]
    huegel(.06,640,150,M('#28327A','#D9B07A'),1.1);huegel(.16,740,150,M('#202A66','#B8A060'),2.3,170);huegel(.42,840,120,M('#1A2152','#8FA050'),.4,390)
    G.fill(R4(-900,880,3800,900),M('#141A40','#7E9A4A'));G.fill(R4(-900,930,3800,150),M('#2A2E5E','#C9B8A0'));G.fill(R4(-900,930,3800,8),M('#4A5290','#F1E4C6'));G.fill(R4(-900,1072,3800,10),M('#1A1E46','#9A8672'))
    k0=int((X-400)//260);[G.fill(poly([(k*260-X,1000),(k*260-X+120,1000),(k*260-X+108,1010),(k*260-X-12,1010)]),M('#5A62A0','#F6EBD8')) for k in range(k0,k0+12)]
def vorne(c,X,tag=0.):
    """what rushes past between him and us"""
    G=Pic(c);o=X*1.7;k0=int((o-400)//430)
    for k in range(k0,k0+8):
        R=random.Random(k*3+1);x=k*430+R.uniform(-90,90)-o;[G.fill(poly([(x+i*26-14,1140),(x+i*26+14,1140),(x+i*26+R.uniform(-30,30)-20,1080-R.uniform(20,90))]),mixc('#0A0E2A','#4E6A32',tag)) for i in range(-3,4)]
    k1=int((X-400)//520);[G.fill(poly([(k*520-X-9,932),(k*520-X+9,932),(k*520-X+7,820),(k*520-X-7,820)]),mixc('#0E1234','#8A6A4A',tag)) for k in range(k1,k1+7)];G.line([(-400,846),(2300,846)],5.,mixc('#0E1234','#8A6A4A',tag),(1,1),sm=False)
def dunkel5(c,k,x,y,s,t,f=1,rot_=0.,L=0.,rand=KALT,**q): c.save();c.translate(x,y);rot_ and c.rotate(rot_);c.scale(s*f,s);WE[k](c,{**dict(m=1.),**q},4.8,t,L,rand,(6.*f,4.));c.restore()
# ================================================================== 8  out (0-76)
def e8(t):
    v=lambda t:62*(1-U('soft',20,38,t));X=sum(v(i) for i in range(t));sch=9*sin(t*.55)*(1-U('soft',20,34,t));br=NX(t,37);x=820+90*sin(t*.3)*(1-U('soft',16,34,t));T=t-44
    def go(c):
        KZ(c,1.18,lerp(960,1010,sm(36,60,t)),690+(6*sin(t*1.7) if t<36 else 0));land(c,X,t);gu=lambda c,a,o:None
        def drin(c):
            if t<54: return
            k=lambda a:U('pop',a,a+6,t);G=Pik(c,4.6,0.)
            for n_,y_,a,s_ in(('sessel',-60,54,.62),('mantel',-88,57,.72),('wagen',-90,60,.66),('regen',-122,62,.86)): u=k(a);u>.02 and dunkel5(c,n_,lerp(-300,(-160,-60,-150,20)[('sessel','mantel','wagen','regen').index(n_)],u),y_,s_,t,px=.9,py=.1,**(dict(auf=.1,lean=.15) if n_=='mantel' else dict(maul=.12) if n_ in('sessel','wagen') else dict(mund='o')))
        fl=T if T>=0 else None
        karren(c,x,1016,.98,.40,t,rad=X/58.,dy=-abs(6*sin(t*.9))*(t<34)+6*br,rot_=math.radians(sch*.6+(3.2*U('soft',22,30,t)*(1-U('pop',34,42,t)))),offen=U('snap',50,55,t),drin=drin,licht=1.)
        t>=22 and t<48 and [staub(c,x-200+k*410-30,1010,lin(22+k*2+j*5,40+k*2+j*5,t),44.,3+k+j,'#4A5290','#2E3670') for k in(0,1) for j in(0,1,2)]
        if T>=0:                                                 # like a cork
            if T<14: u=T/14.;px,py=lerp(990,1420,u),lerp(850,1020,u)-120*sin(pi*u*.8);a=lerp(-.6,1.1,u);c.save();c.translate(px,py-150);c.rotate(math.degrees(a));c.translate(0,170);dieb(c,{**renn(T,7.),'pel':(0.,-226.),'chest':(20.,-376.),'head':(50.,-474.)},4.6,t,.5,KALT);c.restore() if 0 else c.restore();T<5 and knall(c,985,760,40,130,9,9.,'#C9D6FF')
            else: A=Er([(0,lambda t:renn(t,7.))],x=1420+(T-14)*34.,y=1030,sc=.86);A.draw(c,T,.5,KALT,(6.,-3.));[staub(c,1400+j*110,1030,lin(14+j*4,28+j*4,T),36.,j,'#4A5290','#2E3670') for j in range(4)]
        vorne(c,X)
    return board(go,'#141A48')
# ================================================================== 9  further than this he doesn't get (0-176)
SCHL=(('mantel',2.50),('sessel',-.80),('schirm',-2.30),('pflanze',.34),('wagen',1.30),('regen',1.86))
def schluessel(c,x,y,a,s,L=.9):
    """the key. a fish hangs on it"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pik(c,4.6,L);G.group([(poly([(-9,-12),(9,-12),(9,96),(28,96),(28,112),(9,112),(9,124),(24,124),(24,140),(-9,140)]),'#F2C23A'),(blob([(-34,-30),(0,-62),(34,-30),(20,-4),(-20,-4)]),'#F2C23A')],[(poly([(-60,-80),(-4,-80),(-3,160),(-60,160)]),'#B8822E'),(ell(0,-34,11,10),G.ink)]);G.line([(0,-40),(40,-66),(70,-40)],4.5,'#C9CFE0',(1,1));G.group([(blob([(62,-36,0),(84,-48),(118,-30),(140,-2),(160,-22,0),(158,24,0),(138,10),(112,24),(78,8)]),'#3E9AD9')],[(poly([(50,-4),(170,4),(170,60),(50,60)]),'#2566A8'),(ell(84,-22,5,5),TI)]);c.restore()
def e9(t):
    if t<56:                                                     # over the fields
        X=34.*min(t,40)+sum(34*(1-(i-40)/10.) for i in range(40,min(t,50)));fall=t>=40;u=lin(40,49,t)
        def go(c):
            KZ(c,1.12,960,650);land(c,X+3000,t);G=Pic(c);j=t*.75;hop=lambda o:abs(sin(j+o))
            for k,x,s,q in(('schirm',20,.86,dict(hoch=200.,geh=t*.07,px=.8)),('wagen',210,.96,dict(maul=.15+.6*hop(.2),rad=t*.4,px=.6,zunge=.6,dy=-20*hop(1.))),('sessel',640,.86,dict(steh=.6,gang=-j,maul=.2+.3*hop(.5),px=.7,hl=(150.,-420.-30*hop(0)),hr=(230.,-330.+30*hop(.4)),dy=-16*hop(.3))),('pflanze',420,1.05,dict(maul=.3+.4*hop(0),kopf=(90.,-330.),px=.8,fl=(-26.+50*cos(j),-40*max(0,sin(j)),0.),fr=(28.-50*cos(j),-40*max(0,-sin(j)),0.),dy=-20*hop(0))),('mantel',890,1.10,dict(auf=.3+.3*hop(.8),hl=(130.,-300.),hr=(230.,-360.-40*hop(0)),px=.8,lean=.35,sl=.2)),('regen',1040,.96,dict(mund='o',px=.8,hl=(-60.,-220.),hr=(70.,-230.),fl=(-22.+36*cos(j*1.3),-30*max(0,sin(j*1.3)),0.),fr=(24.-36*cos(j*1.3),-30*max(0,-sin(j*1.3)),0.),dy=-26*hop(1.)))): dunkel5(c,k,x+120*lin(40,56,t),1030-(18*hop(x) if k in('mantel','regen') else 0),s,t,rot_=6.,**q)
            if not fall: G=Pik(c,4.6,.3);A=Er([(0,lambda t:renn(t,8.))],x=1420,y=1034,sc=.92);A.draw(c,t,.55,KALT,(6.,-3.))
            else:                                                # a stone
                xs=1470-(X-34*40)*.9;c.save();a=lerp(.2,1.52,EASE['fall'](u));c.translate(1430+130*u,1030-90*sin(pi*u)-10*abs(sin(max(0,t-49)*.8))*math.exp(-max(0,t-49)*.4));c.rotate(math.degrees(a));dieb(c,{**renn(40,8.),'fl':(-60.,-20.,-.6),'fr':(20.,-6.,-.3),'pel':(0.,-226.),'chest':(10.,-376.),'head':(20.,-470.),'hl':(-80.,-560.),'hr':(120.,-560.),'mouth':'schrei' if t<49 else 'zaehne','lid':(-.8,-.8) if t<49 else (1.,1.)},4.6,t,.55,KALT,(6.,3.));c.restore();G=Pik(c,4.6,.35,KALT);G.group([(blob([(xs-60,1040,0),(xs-50,1002),(xs-6,986),(xs+44,1008),(xs+58,1040,0)]),'#6A74A8')],[(poly([(xs-90,1050),(xs-90,960),(xs-20,960),(xs-10,1050)]),'#3E4680')]);t>=49 and staub(c,1700,1030,lin(49,56,t),60.,5,'#4A5290','#2E3670')
            vorne(c,X+3000)
        return board(go,'#141A48')
    T=t-56                                                       # from where he lies
    def go(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#1A2258');G.fill(ell(960,540,760,760),'#222C6A');G.fill(ell(960,540,470,470),'#2E3A80');R=random.Random(9);[G.fill(ell(R.uniform(500,1420),R.uniform(160,920),z,z),'#DCE6FF',.5+.5*sin(T*.12+i)) for i in range(46) for z in(R.choice((2.4,3.2,4.6)),)]
        KZ(c,1.+.05*sm(0,120,T),960,540,.05*sin(T*.03));hd=lin(48,58,T)
        for i,(k,a) in enumerate(SCHL):
            an_=U('pop',i*3-2,9+i*3,T);nah=40*sm(20,60,T);w=.06*sin(T*.09+i*2);R_=lerp(1700,(1010,1120,880,960,900,800)[i]-nah,an_);th=atan2(-cos(a),sin(a))+w;x,y=960+R_*cos(a)*1.12,540+R_*sin(a)*.86;s=(1.55,1.35,1.5,1.45,1.35,1.55)[i];q=dict(px=.2*sin(T*.07+i),py=-.7,lid=blk(T,47,i*13));q.update(dict(mantel=dict(auf=.25+.1*sin(T*.2),hl=(-150.,-330.),hr=(150.,-200.)),sessel=dict(maul=.25,hl=(-190.,-400.),hr=(190.,-420.),kl='ruhe',kr='ruhe'),pflanze=dict(maul=.2+.15*sin(T*.3),kopf=(20.,-390.)),wagen=dict(maul=.35,zunge=.5),schirm=dict(hoch=200.,geh=.0),regen=dict(mund='o',hl=(-60.,-220.),hr=(60.,-220.)))[k]);dunkel5(c,k,x,y,s,T,rot_=math.degrees(th),**q)
        if T>=46:                                                # a claw. and then
            u=U('soft',46,58,T);auf=U('pop',74,81,T);x,y=lerp(300,900,u),lerp(1000,640,u)+4*sin(T*.3);g=atan2(-360,600);G=Pik(c,6.,0.,KALT,(7.,6.));G.group([(tube([(60,1300),(lerp(200,520,u),lerp(1200,980,u)),(x,y)],[92,80,70],cap=(1,0)),'#4E7A5A')],[(tube([(40,1340),(lerp(180,500,u),lerp(1250,1040,u)),(x-20,y+44)],[60,50,40]),'#2A4A40')])
            if auf<.5: krallen(G,(x+30,y-20),g,'#1E2A2A',3.1,3,.20,40.)
            else: krallen(G,(x+30,y-20),g,'#1E2A2A',3.1,4,.5,50.);schluessel(c,x+110,y-110,.5+.05*sin(T*.25),1.45,.9);T<88 and knall(c,x+120,y-80,150,250,11,9.,'#FFF3C0')
    return board(go,'#1A2258')
# ================================================================== 10  oh (0-104)
def e10(t):
    ch=U('snap',48,53,t);SI=dict(pel=(0.,-46.),chest=(-30.,-190.),head=(-34.,-290.),fl=(-150.,0.,0.),fr=(-190.,-8.,-.5),dl=-1,dr=-1,hl=(70.,-20.),hr=(96.,-16.),kl='flach',kr='flach',al=.3,ar=.3,bl=1,br=1,an=0.,yaw=-.8)
    A=Er([(0,dict(SI,lid=(1.,1.),mouth='zaehne',ang=-.4,brow=2.,head=(-10.,-282.),blass=.8)),(14,dict(SI,lid=(1.,-.1),mouth='zaehne',ang=-.2,brow=6.,px=-.7,head=(-14.,-286.),blass=.7),3,'snap'),(28,dict(SI,lid=(-.5,-.5),mouth='zu',brow=12.,px=-.8,py=.1,blass=.4),4,'snap'),(44,dict(SI,lid=(-.4,-.4),mouth='o',brow=12.,px=-.9,py=-.5,head=(-28.,-296.),blass=.2),4,'soft'),(60,dict(SI,lid=(.1,.1),mouth='schief',brow=8.,px=-.8,py=-.2,head=(-36.,-286.)),6,'soft'),(74,dict(SI,lid=(.35,.35),mouth='smile',brow=4.,px=-.8,head=(-38.,-284.),hl=(-160.,-226.),kl='griff',al=pi,bl=1),7,'soft'),(88,dict(SI,lid=(.45,.45),mouth='grins',brow=6.,px=-.8,head=(-36.,-290.),hl=(-110.,-280.),kl='griff',al=-1.8,bl=1),6,'pop')],x=1370,y=1016,sc=1.12)
    def go(c):
        if 28<=t<44: KZ(c,2.5+.1*lin(28,44,t),1310,700)
        else: KZ(c,1.12+.03*sm(44,104,t),1000,690)
        land(c,4200,t);karren(c,60,1000,.92,.36,t,offen=1.,licht=0.)
        hof=abs(sin(t*.42));al=dict(px=.7,py=.1,lid=-.25 if t%49>3 else 1.);kp=ch*13.
        dunkel5(c,'schirm',215,1000,.90,t,hoch=190.,geh=.0,rot_=kp,**al);dunkel5(c,'sessel',420,1006,.98,t,maul=.16+.06*sin(t*.3),steh=.15,hl=(40.,-250.),hr=(80.,-250.),rot_=kp*.7,**al);dunkel5(c,'pflanze',660,1010,1.05,t,maul=.22+.1*sin(t*.4),kopf=(lerp(10.,60.,ch),-330.),rot_=kp*.3,**al)
        neh=t>=76;dunkel5(c,'mantel',860,1012,1.14,t,auf=.14,sl=-.55,lean=.22+.05*ch,hl=(-120.,-190.),hr=(236.,-206.) if not neh else (lerp(236,170,sm(78,88,t)),lerp(-206,-150,sm(78,88,t))),ar=-.1,hut=(8*ch,4*ch,.22*ch),**al)
        dunkel5(c,'wagen',520,1034,.80,t,maul=.12+.1*hof,zunge=.5,rad=0.,rot_=kp*.4,**al);dunkel5(c,'regen',1075,1034-40*hof*(t>=20),.98,t,mund='o',hl=(-54.,-190.-30*hof),hr=(56.,-190.-30*hof),tilt=.25*ch,**al)
        if not neh: schluessel(c,860+262*1.14,1012-214*1.14,.1+.12*sin(t*.3),.62,.85)
        A.draw(c,t,.60,KALT,(6.,-3.))
        if neh: w=A.at(t)['hl'];schluessel(c,1370+w[0]*1.12-8,1016+w[1]*1.12-6,.3+.3*NX(t,90),.62,.9)
        88<=t<93 and knall(c,1370-110*1.12,1016-300*1.12,70,140,9,7.,'#FFF3C0')
    return board(go,'#141A48')
# ================================================================== 11  that's what they wanted (0-236)
def fuhre(c,x,y,s,t,X,L=.40,wind=1.,arm=0.,tag=False,fahrer=True):
    """the van with everybody in it, on it and behind it"""
    b=lambda p,o=0:abs(sin((t+o)*pi/p));q=dict(lid=0.);hup=NX(t,58)*(t<120);luft=max(0.,sin(pi*lin(56,74,t))) if t<120 else 0.;KA=KALT if L<.55 else None;y0=y
    # the pram on its rope, the umbrella stand like a dog
    xs=x-860*s;c.save();G=Pic(c);G.line([(x-340*s,y-90*s),(x-430*s,y-70*s-60*luft),(x-560*s,y-150*s-90*luft)],6.,'#C9A27A' if L<.6 else '#8A5A3A',(1,1));c.restore();dunkel5(c,'wagen',x-690*s,y-150*luft-10*b(5),.80*s,t,L=0.,rand=KA,maul=.25+.4*b(9),zunge=1.,rad=X/38.,px=.7,rot_=-10*luft)
    dunkel5(c,'schirm',x+640*s,y+20,.92*s,t,L=0.,rand=KA,hoch=190.,geh=t*.085,px=.5*sin(t*.08))
    def dach(c):
        fl=8*sin(t*.9);dunkel5(c,'mantel',-60,-440-40*luft,.84,t,L=0.,rand=KA,auf=.45+.15*b(7),lean=-.30-.05*sin(t*.7),hl=(-190.,-330.+fl),hr=(190.,-300.-fl) if arm<=0 else (lerp(190,260,arm),lerp(-300,-60,arm)),px=.8,sl=-.4,hut=(-18.-6*b(4),-20.-14*b(5)-60*luft,-.25));fahrer and dunkel5(c,'regen',-232,-440-90*luft-6*b(4),.86,t,L=0.,rand=KA,mund='o',px=.8,hl=(-60.,-250.-20*b(5)),hr=(64.,-250.-20*b(5,2)),fl=(-22.,-10*luft,0.),fr=(24.,-20*luft,0.))
    def drin(c):
        dunkel5(c,'sessel',-90,-96,.62,t,L=0.,rand=KA,maul=.35+.2*b(8),px=.6,py=.1,hl=(-150.,-250.),hr=(40.,-160.-10*b(6)));dunkel5(c,'pflanze',-196,-112,.80,t,L=0.,rand=KA,maul=.55+.2*b(5),kopf=(-70.-10*sin(t*.8),-330.+8*sin(t*.6)),px=-.6,rot_=-8.)
    er=lambda c:(c.save(),c.translate(118,-126),c.scale(.46,.46),dieb(c,dict(pel=(0.,-200.),chest=(0.,-352.),head=(26.,-430.),yaw=.7,px=.5,lid=(.4,.4),mouth='grins',brow=6+4*b(8),ang=-.2,hl=(110.,-330.),hr=(120.,-320.),an=0.),4.6,t,.6,KA),c.restore())
    karren(c,x,y-60*luft,s,L,t,rad=X/(60*s),dy=-5*b(4.5)+6*hup,rot_=-.05*luft+.012*sin(t*.5),offen=1.,drin=drin,dach=dach,fahrer=er if fahrer else (lambda c:dunkel5(c,'regen',150,-150,.92,t,L=0.,rand=KA,mund='o',px=.6,py=-.3,hl=(20.,-150.),hr=(66.,-140.-30*b(5)))),licht=1. if L<.6 else 0.,rand=KA)
def e11(t):
    if 92<=t<150: return singen(t-92)
    X=t*40.;sc=t>=150;T=t-150
    def go(c):
        l=max(0.,sin(pi*lin(56,74,t))) if t<120 else 0.;KZ(c,(.98 if not sc else 1.10+.05*sm(150,190,t)),lerp(900,960,sm(0,80,t)) if not sc else 1010,620-40*l if not sc else 660);land(c,X,t)
        a=0.
        if sc: a=U('soft',18,28,T)*(1-U('soft',50,60,T))
        fuhre(c,960 if not sc else 900,1000,.90,t,X,arm=a)
        if t<92 and 50<=t<62: Pic(c).fill(poly([(960+(56-t)*40*3-260,1012),(960+(56-t)*40*3,940),(960+(56-t)*40*3+260,1012)]),'#1A1E46')
        vorne(c,X) if not sc else None
        if sc:                                                   # we know her
            xr=lerp(-500,1010,U('soft',0,20,T))-1900*U('in',66,86,T);hin=U('soft',22,30,T);ab=T>=40
            gibt=dict(hr=(lerp(118,96,hin),lerp(-262,-470,hin)),kr='flach' if hin>.4 else 'faust',ar=-1.5 if hin>.4 else None,br=1) if T<44 else dict(hr=(110.,-500.+20*sin(T*.9)) if T>=54 else (118.,-262.),kr='offen' if T>=54 else 'faust',ar=-1.3 if T>=54 else None,br=1)
            roller(c,xr,1064,1.05,X/40.,.55,1.,True,t,yaw=.5,px=.5 if T<24 else .3,py=-.9 if 14<=T<60 else 0.,nod=-.5 if 14<=T<60 else 0.,lid=(-.3,-.3) if T<36 else (.3,.3),mouth='o' if T<24 else 'smile' if T<56 else 'schrei',brow=10. if T<36 else 4.,**gibt)
            hw=(900+(-60+lerp(190,260,a)*.84)*.90,1000+(-440-lerp(300,60,a)*.84)*.90);hh=(xr-10*1.05+96*1.05,1064-490*1.05);G=Pik(c,4.6,.55,WARM)
            if 8<=T<30: karton(G,hh[0]+6,hh[1]-10,0.,1.1)
            elif 30<=T<62: karton(G,hw[0]+20,hw[1]+30-18*NX(T,30),-.1,1.1)
            if 32<=T<48:                                         # four, as always
                for i in range(4): u=lin(32+i*3,41+i*3,T);0<u<1 and G.group([(ell(lerp(hw[0]-40,xr-175,u),lerp(hw[1]+40,1064-316,u)-150*sin(pi*u),15*abs(cos(u*9))+4,15),'#F2C23A')],lw=3.4)
    return board(go,'#141A48')
def singen(t):
    """and everybody nods"""
    p=11.;ta=(t%(2*p))/p;si=(-1 if ta<1 else 1);sw=lambda o=0.:sin((t+o)*pi/p);ni=lambda o=0:abs(sin((t+o)*pi/p));lenk=dict(pel=(0.,-200.),chest=(0.,-372.),fl=(-30.,0.,0.),fr=(30.,0.,0.),bl=1,br=-1,kl='griff',kr='griff',al=-pi/2+.3,ar=-pi/2-.3)
    A=Er([(0,lambda t:dict(lenk,hl=(-112.,-302.),hr=(112.,-302.-24*(1-ni(3))),chest=(10*sw(),-372.),head=(16*sw(),-470.-16*ni()),tilt=.16*sw(),yaw=.25*sw(3),px=.2*sw(),lid=(.45,.45) if t<34 else (1.,1.),mouth='grins' if t<34 else 'schrei',J=.6+.5*ni(4),brow=8.*ni(),ang=-.2,an=0.))],x=1290.,y=1330.,sc=1.5)
    def innen(c,L,neben):
        Z=lambda k,x,y,s,o,f=1,**q:(c.save(),c.translate(x+22*sw(o)*f,y-20*ni(o)),c.rotate(7*sw(o)*f),c.scale(s*f,s),WE[k](c,{**dict(m=1.,px=.1,lid=.2),**q},4.8,t,0.,KALT,(6.*f,4.)),c.restore())
        if neben: Z('pflanze',620,1150,1.6,0,maul=.3+.5*ni(4),kopf=(10.,-400.),fl=(-26.,0.,0.));Z('regen',905,980,1.35,5,mund='o',hl=(-66.,-230.),hr=(66.,-230.));return
        c.save();c.clipRect(skia.Rect.MakeLTRB(300,120,1600,860));Z('sessel',560,1010,1.25,2,maul=.3+.3*ni(6));Z('mantel',990,1060,1.45,4,auf=.2+.5*ni(3),hut=(0.,-16*ni(2),.12*sw()));Z('wagen',1330,780,1.0,7,maul=.2+.5*ni(1));c.restore()
    def go(c): z=1.06+.03*ni();KZ(c,z,960,560,.012*sw());kabine(c,t,innen,A,tl=.62);spiegel(c,t)
    return board(go,'#0C1238')
# ================================================================== 12  as far as the road goes (0-256)
def meer(c,t,u=0.,y0=560,sonne=0.,glitz=1.):
    """the sea. u: 0 night .. 1 morning. sonne: how far the sun is up, 0..1"""
    M=lambda a,b,k=1.:mixc(a,b,clamp(u*k));G=Pic(c);[G.fill(R4(-600,y,3200,1600),M(a,b)) for y,a,b in((-700,'#121844','#7FB8D8'),(170,'#182052','#F2C9A0'),(330,'#202A66','#F8B878'),(460,'#2A3680','#FBE0A0'))]
    if u<.8: R=random.Random(12);[G.fill(ell(R.uniform(-300,2300),R.uniform(-300,520),z,z),'#DCE6FF',(.55+.45*sin(t*.12+i))*(1-u/.8)) for i in range(90) for z in(R.choice((2,2.8,4)),)]
    if u<.9: G.fill(ell(480,200,84,84),'#E8EEFF',(1-u/.9));G.fill(ell(516,182,76,76),M('#121844','#7FB8D8'),(1-u/.9))
    if sonne>0: c.save();c.clipRect(skia.Rect.MakeLTRB(-600,-900,2600,y0));sy=y0+150-sonne*250;[G.fill(ell(960,sy,k,k),'#FFF0B0',a) for k,a in((520,.12),(330,.18),(200,.3))];G.fill(ell(960,sy,130,130),'#FFF8DC');c.restore()
    G.fill(R4(-600,y0,3200,900),M('#1A2564','#3E8FB8'));G.fill(R4(-600,y0,3200,7),M('#4A5AA8','#FFF0C0'))
    R=random.Random(5)
    for i in range(46):
        y=y0+14+(i/46.)**1.7*330;w=R.uniform(30,90)*(1+(y-y0)/140.);x=(R.uniform(-300,2300)+t*(.5+(y-y0)/200.))%2700-300;G.fill(poly([(x-w,y),(x,y-3-(y-y0)*.012),(x+w,y),(x,y+3+(y-y0)*.012)]),M('#3E50A0','#8FD0E0'),.8)
    if glitz>0: [G.fill(poly([(X-w,y),(X,y-4),(X+w,y),(X,y+4)]),M('#C9D6FF','#FFF3C0'),.85*glitz) for j in range(17) for y in(y0+16+j*19,) for w in((26+j*7)*(.6+.4*sin(t*.23+j*2.1)),) for X in((480+(480 if u>.5 else 0))+14*sin(t*.11+j*1.7),)]
    for j,(yy,cl) in enumerate(((850,'#8FB0E8'),(884,'#C9DCFF'))):                     # where it comes ashore
        P=[(x,yy+16*sin(x*.006+t*.05+j*2)+10*sin(t*.045+j)) for x in range(-600,2640,60)];G.fill(poly(P+[(2600,1500),(-600,1500)]),M(cl,'#FFFFFF') if j==0 else M('#3A3F78','#D9B07A'),1.)
    P=[(x,908+18*sin(x*.006+t*.05+4)+10*sin(t*.045+2)) for x in range(-600,2640,60)];G.fill(poly(P+[(2600,1500),(-600,1500)]),M('#4A4C82','#F2D08A'))
REI=(('schirm',215,1006,.90),('sessel',455,1010,.98),('pflanze',700,1016,1.02),('mantel',1235,1012,1.16),('wagen',1500,1020,.92),('regen',1075,1024,1.0))
def reihe(c,t,L,u,Yk=None):
    """they stand and look at the sea, that's us"""
    dk=L<.5;st=lambda t:dict(lid=(-.3 if t%67>3 else 1.))
    for i,(k,x,y,s) in enumerate(REI):
        if k=='regen': continue
        w=6*sin(t*.09+i*1.3)
        if dk: q=dict(schirm=dict(hoch=190.),sessel=dict(steh=.35,maul=.08+.10*u,hl=(-60.,-230.),hr=(64.,-230.),kl='ruhe',kr='ruhe'),pflanze=dict(maul=.14+.10*u,kopf=(8.+w,-350.)),mantel=dict(auf=.10+.08*u,sl=-.5,hut=(-6.,-10.+w*.4,-.06),hl=(-120.,-150.),hr=(130.,-150.)),wagen=dict(maul=.10+.06*u,zunge=.0))[k];dunkel5(c,k,x,y,s,t,L=0.,rand=mixc(KALT,'#FFD08A',u),px=lerp(.0,.0,u),py=-.2,rot_=w*.12,**{**q,'lid':(-.35 if (t+i*17)%67>3 else 1.)})
        else: zeig(c,k,x,y,s,0,1.)
def e12(t):
    if t<56:                                                     # from behind, small
        def go(c):
            KZ(c,1.04+.05*sm(0,56,t),960,560);meer(c,t,0.);G=Pic(c);G.fill(poly([(-300,1200),(-300,820),(200,790),(700,836),(1300,822),(1800,770),(2300,800),(2300,1200)]),'#2A2C5E');k=skia.Paint();k.setColorFilter(skia.ColorFilters.Blend(col('#0C1030'),skia.BlendMode.kSrcIn));c.saveLayer(skia.Rect.MakeLTRB(-200,100,2200,1100),k)
            karren(c,1640,846,.60,.3,t,offen=1.,rand=None)
            for n,x,y,s,w in(('schirm',400,850,.42,dict(hoch=190.)),('sessel',600,856,.46,dict(steh=.35,hl=(-60.,-230.),hr=(64.,-230.))),('pflanze',780,856,.48,dict(kopf=(0.,-350.+3*sin(t*.2)))),('mantel',1130,854,.55,dict(hl=(-120.,-150.),hr=(130.,-150.),hut=(0.,-6.,0.))),('wagen',1310,858,.43,dict()),('regen',1010,856,.47,dict(hl=(-66.,-150.),hr=(70.,-150.)))): zeig(c,n,x+(1-U('soft',0,26,t))*(1200-x)*.25,y,s,t,0.,m=1.,**w)
            c.save();c.translate(935+(1-U('soft',0,26,t))*60,856);c.scale(.40,.40);dieb(c,dict(yaw=0.,head=(4.,-496.),chest=(0.,-398.),hl=(-60.,-216.),hr=(104.,-236.),an=0.),4.6,t);c.restore();c.restore();G.fill(poly([(-300,1200),(-300,850),(400,858),(900,850),(1500,866),(2300,850),(2300,1200)]),'#1A1C48')
        return board(go,'#121844')
    T=t-56;u=sm(40,104,T);Y=lerp(20,1090,U('soft',96,172,T))
    HA_=dict(pel=(0.,-236.),chest=(0.,-398.),head=(2.,-494.),fl=(-34.,0.,0.),fr=(38.,0.,0.),hl=(-64.,-206.),kr='griff',br=1,ar=1.4,an=0.)
    A=Er([(0,dict(HA_,hr=(70.,-206.),yaw=.0,px=0.,py=-.1,lid=(-.1,-.1),mouth='zu',brow=4.)),(14,dict(HA_,hr=(70.,-206.),yaw=-.6,px=-.8,lid=(.2,.2),mouth='zu',brow=2.),7,'soft'),(28,dict(HA_,hr=(104.,-222.),yaw=.55,px=.6,py=.8,nod=.7,lid=(.2,.2),mouth='schief',brow=6.),7,'soft'),(44,dict(HA_,hr=(104.,-222.),yaw=.1,px=0.,py=-.1,lid=(.3,.3),mouth='smile',brow=4.),7,'soft'),(64,dict(HA_,hr=(104.,-222.),yaw=.0,px=0.,py=-.2,lid=(-.2,-.2),mouth='o',J=.7,brow=8.),7,'soft'),(100,dict(HA_,hr=(104.,-222.),yaw=.5,px=.9,py=-.2,lid=(-.2,-.2),mouth='zu',brow=8.,ang=-.3),6,'soft'),(118,dict(HA_,hr=(104.,-222.),yaw=-.6,px=-.8,py=.0,lid=(-.3,-.3),mouth='zu',brow=10.,ang=-.5),5,'soft'),(136,dict(HA_,hr=(104.,-222.),yaw=.6,px=.7,py=.9,nod=.8,lid=(.1,.1),mouth='traurig',brow=8.,ang=-.6),6,'soft'),(184,dict(HA_,hr=(104.,-236.),yaw=.6,px=.7,py=.8,nod=.6,lid=(.35,.35),mouth='traurig',brow=6.,ang=-.6),9,'soft')],x=905,y=1022,sc=.98)
    nah=142<=T<186;zk=U('soft',28,36,T)
    def kind(c,L):
        dk=L<.5
        if dk: hoch=U('soft',146,158,T)*(1-U('soft',166,172,T));dunkel5(c,'regen',1075,1024,1.,T,mund='o' if T<100 else 'zu' if T<130 else 'o',rand=mixc(KALT,'#FFD08A',u),px=lerp(0,-.75,U('soft',134,140,T)),py=lerp(-.2,-.8,U('soft',134,140,T)),lid=0. if T%59>3 else .9,hl=(lerp(-56,-66,zk),lerp(-110,-204,zk)),hr=(66.+10*sin(T*.9)*hoch,-140.-110*hoch),tilt=-.16*U('soft',134,140,T))
        else: zeig(c,'regen',1075,1024,1.,0,1.,dy=0.,hl=(-66.,-204.),hr=(46.,-84.))
    def szene(c,L):
        c.save();dk=L<.5;G=Pic(c);M=lambda a,b:mixc(a,b,u if dk else 1.)
        if nah: KZ(c,1.78+.08*sm(142,186,T),1010,738)
        else: KZ(c,1.0+.03*sm(0,140,T),960,560)
        S=lambda a,b:a if dk else b;G.fill(R4(-400,-400,3000,2000),S(mixc('#141A48','#4A4C8A',u),'#F6C98A'));G.fill(R4(-400,380,3000,1600),S(mixc('#1E2660','#7A6A9A',u),'#FBE0B0'));T<90 and dk and (lambda R:[G.fill(ell(R.uniform(-300,2300),R.uniform(-300,480),z,z),'#DCE6FF',(.55+.45*sin(t*.12+i))*(1-u)) for i in range(60) for z in(R.choice((2,2.8,4)),)])(random.Random(3))
        G.fill(poly([(-300,1300),(-300,640),(100,560),(620,650),(1100,600),(1560,520),(2300,620),(2300,1300)]),S(mixc('#262C66','#5E5488',u),'#E8B870'));[G.line([(x,y),(x+a,y-h)],5.,S(mixc('#161A48','#3A3468',u),'#8FA050'),(1,.1)) for x,y in((90,566),(1540,528),(1180,602),(420,618)) for a,h in((-30,60),(-8,84),(14,76),(34,54))]
        karren(c,1640,800,.78,.34 if dk else 1.,T,offen=1.,rand=KALT if dk else None);G.fill(poly([(-300,1300),(-300,800),(500,850),(1200,812),(2300,860),(2300,1300)]),S(mixc('#343A78','#7A6C98',u),'#F2D08A'));G.fill(poly([(-300,1300),(-300,960),(700,1000),(1500,960),(2300,1000),(2300,1300)]),S(mixc('#2C326C','#6A5E8E',u),'#E4BC72'))
        reihe(c,T,L,u);not dk and [schatt(c,x,y+4,70*s,.3,'#A87A4A') for _,x,y,s in REI];A.draw(c,T,.50+.2*u if dk else 1.,mixc(KALT,'#FFD08A',u) if dk else None,(-6.,-3.));kind(c,L);c.restore()
    def go(c):
        szene(c,0.)
        if T>=96:                                                # and it comes down from above
            Ys=Y if not nah else 540+(Y-lerp(560,560,0)-0)*1.+0;yy=lambda x:Ys+18*sin(x*.004+1.)
            if nah: Ys=lerp(150,1180,U('soft',142,178,T))
            p=poly([(-10,-10),(1930,-10)]+[(x,yy(x)) for x in range(1930,-20,-60)]);c.save();c.clipPath(p,True);szene(c,1.);Pic(c).fill(R4(0,0,1920,1080),'#FFE0A0',.10);c.restore();G=Pic(c);G.line([(x,yy(x)) for x in range(-20,1980,50)],9.,'#FFF6D0',(1,1));[G.fill(poly([(x,yy(x)) for x in range(-20,1980,50)]+[(1980,1080+w),(1980,yy(1980)+w)]+[(x,yy(x)+w) for x in range(1980,-40,-50)]),'#FFD08A',.10) for w in(26,60)]
    return board(go,'#141A48')
# ================================================================== 13  nobody would notice (0-176)
def e13(t):
    if t<58:                                                     # all that way, and it's only furniture
        def go(c):
            KZ(c,1.06-.04*sm(0,58,t),960,560);meer(c,t,1.,sonne=.9);S=lambda k,x,y,s,f=1,rot_=0.,**q:(schatt(c,x+10,y+4,64*s,.35,'#A87A4A'),zeig(c,k,x,y,s,0,1.,f,rot_,**q))
            S('schirm',470,950,.62,1,-8.);S('sessel',640,960,.68);S('pflanze',800,966,.68);c.save();c.translate(1130,968);c.scale(1.3,.30);zeig(c,'mantel',0,0,.75,0,1.,1,0.,ohnehut=1);c.restore();hut(c,1200,934,.76,.25);S('wagen',1330,966,.60)
            c.save();c.translate(960,968);c.scale(.62,.62);dieb(c,dict(yaw=.5,px=.5,py=.9,nod=.8,head=(16.,-474.),chest=(0.,-388.),pel=(0.,-232.),lid=(.3,.3),mouth='traurig',ang=-.5,brow=6.,hl=(-58.,-206.),hr=(74.,-216.),kr='griff',ar=1.4,an=0.),4.6,t);c.restore();c.save();c.translate(960+78*.62,968-196*.62);c.rotate(-10+3*sin(t*.12));zeig(c,'regen',26,150,.70,0,1.,dy=0.,hl=(-36.,-216.),hr=(40.,-84.));c.restore()
            G=Pic(c);[G.line([(x+dx*40-34*z,y+10*sin(t*.35+i)*z),(x+dx*40-14*z,y-10*z),(x+dx*40,y),(x+dx*40+14*z,y-10*z),(x+dx*40+34*z,y+10*sin(t*.35+i)*z)],5.*z,'#FFFFFF',(.3,.3)) for i,(x,y,z,dx) in enumerate(((400+t*1.4,250,1.2,0),(520+t*1.3,300,.9,0),(1500-t*.8,220,1.,0)))]
        return board(go,'#7FB8D8')
    T=t-58;S0=dict(pel=(0.,-236.),chest=(0.,-394.),head=(6.,-486.),fl=(-34.,0.,0.),fr=(38.,0.,0.),an=0.);HR=dict(hl=(20.,-300.),hr=(84.,-300.),kl='flach',kr='flach',al=.0,ar=-2.9,bl=1,br=-1)
    A=Er([(0,dict(S0,**HR,yaw=.3,px=.2,py=.95,nod=.9,lid=(.3,.3),mouth='traurig',ang=-.5,brow=6.)),(26,dict(S0,**HR,yaw=.9,px=.95,py=-.1,lid=(.1,.1),mouth='zu',brow=6.),6,'soft'),(40,dict(S0,**HR,yaw=.9,px=.95,py=-.1,lid=(.45,.45),mouth='schief',ang=.1,brow=2.),7,'soft'),(58,dict(S0,**HR,yaw=.25,px=.2,py=.95,nod=.9,lid=(.3,.3),mouth='zu',ang=-.4,brow=4.),7,'soft'),(82,dict(S0,**HR,yaw=.1,px=0.,py=-.2,lid=(.35,.35),mouth='smile',ang=-.4,brow=6.,chest=(0.,-402.),head=(4.,-496.)),9,'soft'),(100,dict(S0,yaw=.4,px=.3,py=.8,nod=.7,lid=(.35,.35),mouth='smile',ang=-.3,brow=6.,hl=(-30.,-290.),hr=(74.,-290.),kl='sanft',kr='sanft',al=.3,ar=-2.8,bl=1,br=-1),8,'soft')],x=760,y=1130,sc=1.36)
    def go(c):
        KZ(c,*((1.04,960,560) if T<26 else (1.75+.06*sm(26,44,T),1440,650) if T<44 else (2.05+.10*sm(44,82,T),800,560) if T<82 else (1.10,900,580)));G=Pic(c);G.fill(R4(-300,-300,2600,2000),'#F6C98A');G.fill(R4(-300,330,2600,1600),'#FBE0B0');G.fill(poly([(-300,1300),(-300,600),(300,540),(900,640),(1500,560),(2300,600),(2300,1300)]),'#E8B870');karren(c,1420,850,.92,1.,T,offen=1.,rand=None);G.fill(poly([(-300,1300),(-300,860),(600,900),(1500,850),(2300,890),(2300,1300)]),'#F2D08A')
        falt=U('soft',92,104,T)
        def in_h(G,o):
            c.save();c.translate(50,-300);c.rotate(math.degrees(.10));zeig(c,'regen',0,196*(1-falt)+30*falt,.92,0,1.,dy=0.) if falt<.6 else (Pik(c,4.6).group([(blob([(-70,-28),(0,-40),(70,-26),(76,26),(0,34),(-74,24)]),'#F2C230')],[(poly([(-90,0),(90,-4),(90,50),(-90,50)]),'#B97A1E'),(ell(30,-10,6,6),'#3A3444'),(ell(0,-10,6,6),'#3A3444')]));c.restore()
        A.draw(c,T,1.,None,(-6.,-3.),over=in_h)
    return board(go,'#F6C98A')
# ================================================================== 14  back on the hook (0-150)
def e14(t):
    if t<54:                                                     # by day, very slowly, everybody has a belt on
        def go(c):
            X=t*17.;KZ(c,1.06,960,640);land(c,-X+9000,t,1.)
            def dach(c): zeig(c,'sessel',-130,-440,.62,0,1.);zeig(c,'schirm',60,-440,.56,0,1.);G=Pik(c,4.6);G.line([(-262,-446),(-236,-560),(-130,-578),(-24,-560),(2,-446)],15.,G.ink,(1,1),sm=False);G.line([(-262,-446),(-236,-560),(-130,-578),(-24,-560),(2,-446)],8.,'#D9402E',(1,1),sm=False)
            def drin(c): zeig(c,'pflanze',-180,-112,.60,0,1.);zeig(c,'wagen',-50,-112,.56,0,1.)
            er=lambda c:(zeig(c,'mantel',188,-90,.62,0,1.),c.save(),c.translate(126,-126),c.scale(.46,.46),dieb(c,dict(pel=(0.,-200.),chest=(0.,-352.),head=(26.,-430.),yaw=.7,px=.5,lid=(.4,.4),mouth='smile',hl=(110.,-330.),hr=(120.,-320.),an=0.),4.6,t,1.),c.restore())
            karren(c,960+0*t,1000,1.0,1.,t,rad=-X/60.,dy=-3*abs(sin(t*.5)),offen=1.,drin=drin,dach=dach,fahrer=er,rand=None,f=-1);vorne(c,-X+9000,1.)
        return board(go,'#F6C98A')
    T=t-54;S0=dict(pel=(0.,-236.),chest=(4.,-398.),head=(10.,-492.),fl=(-34.,0.,0.),fr=(38.,0.,0.),an=0.,dl=1,dr=1)
    # he hangs up the small one last
    A=Er([(0,dict(S0,yaw=.7,px=.6,py=-.3,lid=(.2,.2),mouth='zu',hl=(120.,-520.),hr=(150.,-520.),kl='griff',kr='griff',al=-.6,ar=-1.2,bl=1,br=1)),(16,dict(S0,yaw=.7,px=.6,py=.4,lid=(.35,.35),mouth='smile',hl=(-50.,-220.),hr=(150.,-380.),kr='sanft',ar=.6,br=1,brow=4.),6,'soft'),(34,lambda t:dict(S0,yaw=.7,px=.6,py=.4,lid=(.35,.35),mouth='smile',hl=(-50.,-220.),hr=(150.,-300.+30*sin(t*.5)),kr='sanft',ar=1.2,br=1,brow=4.),6,'soft'),(52,dict(S0,yaw=-.7,px=-.6,py=-.2,lid=(.3,.3),mouth='zu',hl=(-120.,-470.),kl='sanft',al=-2.4,bl=-1,hr=(60.,-216.)),7,'soft'),(66,dict(S0,yaw=-.7,px=-.6,py=.1,lid=(.4,.4),mouth='smile',hl=(-60.,-216.),hr=(60.,-216.),brow=4.),6,'soft'),(80,lambda t:{**schleich(t,-150.,30.)[0],'yaw':.6,'px':.2,'lid':(.3,.3),'mouth':'zu','an':0.,'pel':(0.,-232.),'chest':(10.,-394.),'head':(30.,-488.)})],x=lambda t:796.-(max(0,t-80)*9.),y=FY,sc=.80,face=1)
    def go(c):
        cam=(1.66-.30*sm(60,96,T),800-60*sm(60,96,T),620);c.save()
        def leute(c):
            dinge(c,T,('regen','mantel') if T<4 else ('mantel',),1.);w=.10*math.exp(-max(0,T-4)*.10)*sin(max(0,T-4)*.7);a=.05*NX(T,57)*1.
            c.save();c.translate(704,500);c.rotate(math.degrees(a));c.translate(-704,-500);zeig(c,'mantel',HK[0]+14,892,.94,0,1.);c.restore()
            if T<4: zeig(c,'regen',HK[2]+10+lerp(-20,0,T/4),FY+lerp(10,0,T/4),1.,0,1.,dy=-116.)
        ort(c,cam,0,1.,(leute,),gel=False);A.draw(c,T,1.,None);c.restore()
    return board(go,NA)
# ================================================================== 15  the next night (0-190)
def stube(c,t,an=0.,sch=-1.):
    """where he lives. there isn't much"""
    G=Pik(c,4.6,an,KALT if an<.5 else None,(6.,4.),tief=.80);G.fill(R4(-300,-300,2600,2000),'#7A8AA0');[G.fill(R4(a,-300,8,1200),'#6A7A92') for a in range(-300,2300,120)];G.fill(R4(-300,860,2600,500),'#8A6A5A');G.fill(R4(-300,850,2600,14),'#5E4A4A')
    # the window, the moon, a stripe of light on the floor
    G.group([(R4(1240,180,340,420),'#D9C8A8')]);G.fill(R4(1266,206,288,368),'#1E2A6E',1.,True);G.fill(ell(1480,290,40,40),'#E8EEFF',1.,True);G.fill(ell(1498,282,36,36),'#1E2A6E',1.,True);G.line([(1410,206),(1410,574)],10.,'#D9C8A8',(1,1),sm=False);G.line([(1266,390),(1554,390)],10.,'#D9C8A8',(1,1),sm=False);an<.5 and G.fill(poly([(1266,862),(1554,862),(1240,1200),(860,1200)]),'#3E7FC8',.35,True)
    if 0<=sch<=1:                                                # headlights go over the wall
        x=lerp(-300,1500,sch);G.fill(poly([(x,-100),(x+330,-100),(x+190,860),(x-60,860)]),'#FFF0B8',.42,True)
    G.group([(R4(150,560,24,330),'#5E3632'),(R4(860,640,24,250),'#5E3632'),(R4(150,740,734,60),'#8A5638')]);G.group([(blob([(170,690),(300,664),(860,676),(874,742),(170,744)]),'#E8DCC8')],[(poly([(100,714),(900,714),(900,770),(100,770)]),'#A89A98')])
    G.group([(poly([(1000,650),(1090,650),(1080,664),(1010,664)]),'#8A5638'),(poly([(1016,664),(1028,664),(1022,880),(1008,880)]),'#8A5638'),(poly([(1064,664),(1076,664),(1084,880),(1070,880)]),'#8A5638')]);G.group([(R4(1020,614,50,38),'#3A3A52')]);G.group([(ell(1045,633,14,14),'#5A6080')],rand=False);G.line([(1020,642),(992,652),(1002,664)],8.,'#3A3A52',(1,1))
def e15(t):
    if 66<=t<126:                                                # who's hooting there
        T=t-66;b=lambda p,o=0:abs(sin((T+o)*pi/p))
        def go(c):
            KZ(c,1.10+.05*sm(0,60,T),960,600);G=Pic(c);G.fill(R4(-300,-300,2600,2000),'#1E2660');[(G.fill(R4(a,b_,150,210),'#2A3478'),G.fill(R4(a+14,b_+14,122,182),'#161C4C')) for a in range(-180,2100,260) for b_ in(20,330)];G.fill(R4(-300,840,2600,900),'#2A2E5E');G.fill(R4(-300,840,2600,16),'#4A5290');G.fill(ell(960,1040,760,90),'#141840',.7);G.fill(ell(1500,90,300,60),'#FFF0B8',.0);fuhre(c,960,1030,1.06,30+T,0.,arm=0.,fahrer=False);hup=NX(T,8,30)
            for a in(8,30):
                if 0<=T-a<10: [G.line([polar((1380,790),g,80+(T-a)*9),polar((1380,790),g,130+(T-a)*9)],9.,'#FFF0B8',(.6,.2)) for g in(-.6,-.2,.2)]
        return board(go,'#1E2660')
    OL=dict(an=0.,lampe=0)
    def go(c):
        if t<66:
            z=1.12;KZ(c,z,lerp(800,980,sm(40,60,t)),560);stube(c,t,0.,lin(20,40,t) if 20<=t<40 else -1.)
            if t<44:
                auf=U('snap',36,42,t);wach=t>=26;c.save();c.translate(300,690);c.scale(1.05,1.05);ko=(-60,lerp(-10,-150,auf));q={**D0,**OL,'yaw':.1 if t<30 else .8,'px':0. if t<14 else -.5 if t<26 else .9,'py':-.8 if t<30 else -.2,'lid':(.3,.3) if t<24 else (-.5,-.5),'mouth':'zu' if t<36 else 'o','head':(lerp(-20,40,auf),lerp(-40,-250,auf)),'tilt':lerp(-1.25,0.,auf),'muetze':0.,'brow':2. if t<26 else 10.}
                G=Pik(c,4.6,.5,KALT,(-6.,-4.),tief=.62);G.group([(blob([(-110,-30),(-20,-52),(60,-30),(70,4),(-110,8)]),'#F6EBD8')])
                if auf>.05: G.group([(tube([(70,10),(44,lerp(0,-150,auf))],[44,36]),PU)],[(R4(-60,-170+i*56,240,28),ST1) for i in range(4)])
                kopf_d(G,q,4.6);c.restore();G=Pik(c,4.6,0.,KALT,(0.,6.));G.group([(blob([(330,676),(500,640+8*sin(t*.1)),(760,644),(870,690),(880,820),(320,830)]),'#5E7AA8')],[(poly([(300,770),(900,750),(900,860),(300,860)]),'#3A4E80')])
            else: A=Er([(0,lambda t:{**renn(t,10.,16.,blass=0.,mouth='o',lid=(-.3,-.3),pr=.8,ang=0.),**OL}),(58,dict(pel=(0.,-232.),chest=(40.,-380.),head=(80.,-470.),yaw=.9,px=.9,py=.5,lid=(-.4,-.4),mouth='o',brow=10.,hl=(130.,-300.),hr=(170.,-300.),kl='flach',kr='flach',al=-1.2,ar=-1.2,bl=1,br=1,**OL),3,'snap')],x=lambda t:lerp(620,1190,U('soft',43,58,t)),y=960,sc=.98);A.draw(c,t,.5,KALT,(6.,-3.))
            return
        T=t-126;KZ(c,1.55-.0*T,1150,580);stube(c,t,0.)
        S0=dict(pel=(0.,-232.),chest=(4.,-394.),head=(10.,-490.),fl=(-34.,0.,0.),fr=(38.,0.,0.),**OL)
        A=Er([(0,dict(S0,yaw=.8,px=.8,py=.4,lid=(-.2,-.2),mouth='o',brow=10.,hl=(130.,-300.),hr=(150.,-300.),kl='flach',kr='flach',al=-1.2,ar=-1.2,bl=1,br=1)),(6,dict(S0,yaw=.3,px=.2,lid=(.4,.4),mouth='grins',brow=8.,ang=-.2,hl=(-60.,-216.),hr=(60.,-216.)),5,'pop'),(17,dict(S0,yaw=-.8,px=-.8,py=.6,lid=(.2,.2),mouth='smile',brow=4.,hl=(-120.,-350.),kl='griff',al=pi-.1,bl=-1,hr=(60.,-216.)),4,'snap'),(27,dict(S0,yaw=-.75,px=-.8,py=.7,lid=(.3,.3),mouth='zu',brow=8.,hl=(-112.,-372.),kl='offen',al=pi-.1,bl=-1,hr=(60.,-216.)),3,'snap'),(35,dict(S0,yaw=-.3,px=-.2,py=.1,lid=(.4,.4),mouth='grins',brow=6.,hl=(-60.,-216.),hr=(60.,-216.)),6,'soft'),(42,lambda t:{**renn(t,9.,20.,blass=0.,mouth='grins',lid=(.1,.1),pr=1.,ang=-.2,brow=8.),**OL},3)],x=lambda t:1190.+max(0,t-42)*42.,y=960,sc=.98)
        A.draw(c,T,.55,KALT,(6.,-3.));T>=56 and Pic(c).fill(R4(-900,-900,5000,4000),TI,lin(56,62,T))
    return board(go,'#1E2660')
SZ=[(e1,104),(e2,56),(e3,206),(e4,172),(e5,262),(e6,196),(e7,72),(e8,76),(e9,176),(e10,104),(e11,236),(e12,256),(e13,176),(e14,150),(e15,190)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}fahrt_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'fahrt.txt','w').write(''.join(f"file 'fahrt_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'fahrt.txt','-c','copy',OUT+'fahrt.mp4'])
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
