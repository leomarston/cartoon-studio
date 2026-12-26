"""lecken.py: "Just one lick". python3 lecken.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/lecken.mp4
She has an ice cream, but it's noon, so it melts in the sun. So she stays in the shade. But the shade moves, so she moves with it. But it's him who moves it: the sun wants some.
So she runs from shade to shade, so he comes nearer, so everything melts. But she sees that he only wants to taste it. So she holds it up to him. But the nearer he is, the less there's left.
But there's the moon. It's asleep. So she rings the bell, so it thinks it's late, so it runs to work, right in front of him. So it's cool. So he gets his lick. But ice cream that cold goes to one's head"""
from ort import *
YG=1000
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
NX=lambda t,*T:max([math.exp(-(t-a)*.35)*cos((t-a)*1.1) for a in T if t>=a]+[0.])
def keil(x,h,L,w=0.,yg=YG): return poly([(x+w,yg-h),(x-w,yg-h),(x-w-L,yg),(x-w-L-30,yg+44),(x+w-10,yg+44),(x+w,yg)])
def an(c,x,y,s,f,q,t,S=1.,fx=1,**k): c.save();c.translate(x,y);c.scale(s*fx,s);f(c,q,t,S,**k);c.restore()
HALT=dict(hr=(72.,-168.),ar=-.75,kr='griff',br=-1,ea=.10)        # how one carries it
def wolke(G,x,y,s=1.,t=0,cl='#FFFFFF',cd='#FFE3C0'): x=x+t*.5;G.group([(ell(x,y,120*s,34*s),cl),(ell(x-50*s,y-26*s,54*s,42*s),cl),(ell(x+24*s,y-42*s,66*s,54*s),cl),(ell(x+84*s,y-14*s,44*s,32*s),cl)],[(R4(x-300*s,y+4*s,600*s,60*s),cd)])
def tropfen(c,x,y,t,n=3,cl='#7FE3C0',v=6.,yb=YG):
    """what fell down stays there"""
    for i in range(n):
        u=t-i*v
        if u<0: continue
        yy=y+.9*u*u;Pic(c).fill(ell(x,min(yy,yb),5,8) if yy<yb else ell(x+i*7-6,yb+3,11+i*2,4),cl)
# ================================================================== 1  noon (0-36)
def a1(t):
    def go(c): KZ(c,1.0+.05*sm(0,36,t),1040,540);stadt(c,t);G=Pic(c);[G.fill(ell(1980,-60,r,r),'#FFF6C8',.16) for r in(900,680,470)];G.fill(ell(1980,-60,270,270),'#FFE27A')
    return board(go)
# ================================================================== 2  nobody's out who doesn't have to be (0-26)
def a2(t):
    def go(c):
        KZ(c,1.75,820,850);gasse(c,1.,300.,t=t);c.save();c.translate(0,0);an(c,820,1002+0*t,1.05,hund,dict(platt=1.,lid=1.,zunge=1.,ph=0.),t);c.restore();b=sin(t*.35);G=Fl(c);G.fill(ell(720,1006,170,14),'#D9B88A',.6)
        an(c,820,1002-3*b,1.05,hund,dict(platt=1.,lid=1.,zunge=1.),t);x=760+60*sin(t*.5);y=880+26*sin(t*.9);G.fill(ell(x,y,4,3),TIN);G.fill(ell(x-3,y-4,5,2.4,.5+.6*(t%2)),'#FFFFFF',.8)
    return board(go)
# ================================================================== 3  strawberry, mint, vanilla (0-58)
def bude(c,S=1.,t=0,ein=0.):
    """the stall: a window in the wall, an awning, somebody's arm"""
    gasse(c,S,-420.,t=t);G=Fl(c,S);G.fill(R4(640,300,900,700),'#FFF6E0');G.group([(R4(760,520,520,250),'#4A3A8E')],[(R4(760,520,520,40),'#2B1C50'),(R4(800,620,60,150),'#6A58B8'),(R4(1180,600,60,170),'#6A58B8')]);G.group([(R4(730,770,580,30),'#FFFFFF')],[(R4(730,788,580,12),'#C9B0E0')]);G.group([(R4(760,800,520,170),'#17BFB4')],[(R4(760+i*104,800,52,170),'#FFFFFF') for i in range(5)])
    for x,cl in((830,'#FF7FA8'),(940,'#7FE3C0'),(1050,'#FFF0C2')): G.group([(R4(x-34,726,68,44),'#C9D0EE'),(ell(x,726,34,13),cl)],[(R4(x-34,726,18,44),'#8F9AD0')])
    return G
def a3(t):
    k=0.+EASE['pop'](lin(10,14,t))+EASE['pop'](lin(20,24,t))+EASE['pop'](lin(30,34,t));gib=U('soft',38,46,t);nim=46;hop=abs(sin(t*.42)) if t<38 else 0.
    A=Sie([(0,lambda t:dict(pel=(0.,-112.-16*hop),chest=(0.,-178.-20*hop),head=(6.,-268.-22*hop),yaw=.35,px=.2,py=-.7,nod=-.5,mouth='offen',J=.8,brow=6.,fl=(-16.,-14*hop,.5),fr=(18.,-14*hop,.5),hl=(-30.,-200.-20*hop),hr=(60.,-206.-20*hop),kl='faust',kr='faust')),(38,dict(pel=(4.,-116.),chest=(10.,-184.),head=(20.,-276.),yaw=.5,px=.5,py=-.8,nod=-.4,mouth='o',brow=8.,fl=(-16.,-8.,.4),fr=(18.,-8.,.4),hl=(-40.,-190.),hr=(110.,-262.),kr='griff',ar=-1.2),5,'soft'),(47,dict(HALT,hr=(108.,-206.),yaw=.45,px=.5,py=-.3,mouth='grins',brow=6.,froh=0,lid=(.1,.1),eis=3.,hl=(-50.,-190.),kl='faust',pel=(0.,-100.),chest=(0.,-160.),head=(0.,-246.),sq=.94),3,'snap'),(52,dict(HALT,hr=(108.,-206.),yaw=.45,px=.5,py=-.3,mouth='grins',brow=6.,froh=1,lid=(1.,1.),eis=3.,hl=(-50.,-190.),kl='faust'),4,'pop')],x=840.,y=YG,sc=1.15)
    def go(c):
        z=1.35+.08*sm(0,58,t);KZ(c,z,970,740)
        def sz(S):
            G=bude(c,S,t)
            if t<nim:
                w=(lerp(1100,985,gib),lerp(690,730,gib));G.group([(tube([(1190,560),(1160,680),w],[34,28,22]),'#FFFFFF')],[(tube([(1170,570),(1130,690),add(w,(-6,14))],[14,14,12]),'#C9D0EE')]);eis(G,w[0]-8,w[1]+26,.0,1.32,k,t);G.group([(z_,'#8A4A3E') for z_ in handp(w,pi+.1,'griff',1.15,-1)])
                for f,i in((10,0),(20,1),(30,2)):
                    u=lin(f-6,f,t)
                    if 0<u<1: G.group([(ell(w[0]-8,lerp(480,w[1]-60-i*44,u*u),38,38),SO[i][0])],[(poly([(w[0]-60,300),(w[0]-22,300),(w[0]-22,900),(w[0]-60,900)]),SO[i][1])])
            A.draw(c,t,S);markise(G,1020,400,700,'#F22E4E',wurf=0)
        M=poly([(680,505),(1360,505),(1250,1060),(500,1060)]);zwei(c,sz,M)
    return board(go)
# ================================================================== 4  now (0-34)
def a4(t):
    A=Sie([(0,dict(HALT,hr=(118.,-214.),yaw=.45,px=.6,py=-.2,mouth='grins',lid=(.3,.3),eis=3.,brow=6.,hl=(-44.,-150.),kl='faust')),(8,dict(HALT,hr=(114.,-214.),yaw=.7,px=.8,py=-.2,mouth='offen',J=.7,lid=(.55,.55),eis=3.,zunge=1.,head=(14.,-256.),tilt=.10,brow=4.,hl=(-44.,-150.),kl='faust'),8,'soft'),(21,dict(HALT,hr=(114.,-214.),yaw=.7,px=.7,py=.9,mouth='o',lid=(-.1,-.1),eis=2.9,brow=10.,head=(8.,-260.),hl=(-44.,-150.),kl='faust',rinnt=.6),2,'snap')],x=830.,y=YG+90,sc=1.5)
    def go(c):
        KZ(c,1.45+.12*sm(0,34,t),920,700);bude(c,0.,t);A.draw(c,t,.55);u=t-15
        if u>=0: p=A.welt(t,(104,-184));Pic(c).fill(ell(p[0],min(p[1]-60+u*u*2.2,p[1]+14),8,12) if u<7 else ell(p[0]+4,p[1]+12,18,8),'#FFF0C2')
    return board(go)
# ================================================================== 5  so that's how it is (0-60)
def a5(t):
    x=kv([(0,760),(6,760),(13,1080),(22,1080),(27,790),(36,790),(41,1060),(49,1060),(53,740),(60,740)],t);sonne_=x>900;kk=2.95-.28*lin(12,24,t)-.22*lin(40,51,t);R_=1.*(sm(12,16,t)*(1-sm(24,28,t))+sm(40,43,t)*(1-sm(51,54,t)))
    def go(c):
        G=Fl(c);M=poly([(-100,-100),(1010,-100),(830,1200),(-100,1200)])
        def sz(S):
            G=Fl(c,S);G.fill(R4(-10,-10,1940,1100),'#FFC9A0');[G.fill(R4(a,b,190,8),'#F2B088') for a in range(0,2000,210) for b in range(60,1100,120)];G.fill(R4(-10,860,1940,300),'#FFE6B4');G.fill(R4(-10,860,1940,14),'#FFF6DC')
            y=640+10*sin(t*.2);eis(G,x,y+118,.0,4.1,kk,t,R_);w=(x-10,y+66);G.group([(tube([(x-900,1040),(x-430,860),(w[0]-60,w[1]+14)],[74,62,48]),SK)],[(tube([(x-900,1090),(x-430,910),(w[0]-70,w[1]+50)],[40,34,24]),SKD)]);G.group([(z,SK) for z in handp((w[0]-54,w[1]+10),-.12,'griff',3.7,-1)])
        zwei(c,sz,M)
        for a,b in((13,24),(41,51)):
            for i in range(3): u=t-a-2-i*4;0<=u<14 and Pic(c).fill(ell(x-8+i*20-10,700+u*u*3.2,11,17),'#FFF0C2')
    return board(go,CR)
# ================================================================== 6  she knows. and then the shade goes (0-92)
def a6(t):
    if t<24:
        A=Sie([(0,dict(HALT,hr=(112.,-206.),yaw=.7,px=.8,py=.1,mouth='o',lid=(-.1,-.1),brow=8.,eis=2.5,hl=(-44.,-140.))),(7,dict(HALT,hr=(112.,-206.),yaw=0.,px=0.,lid=(.35,.35),mouth='schief',brow=4.,eis=2.5,hl=(-44.,-140.)),4,'snap'),(14,dict(HALT,hr=(104.,-214.),yaw=.7,px=.8,lid=(1.,1.),mouth='offen',zunge=.9,eis=2.5,hl=(-44.,-140.),head=(10.,-258.),brow=6.),5,'soft')],x=840.,y=YG+90,sc=1.5)
        def go(c): KZ(c,1.5,900,690);bude(c,0.,t);A.draw(c,t,.55)
        return board(go)
    if t<52:                                                     # her feet, and the edge
        T=t-24;e=lerp(1500,430,sm(0,28,T));sch=lambda a:EASE['snap'](lin(a,a+4,T));x=1060-sch(9)*190-sch(15)*190-sch(21)*190;h=lambda a:sin(pi*lin(a,a+4,T))
        def go(c):
            M=poly([(-100,-100),(e+240,-100),(e-160,1200),(-100,1200)])
            def sz(S):
                G=Fl(c,S);G.fill(R4(-10,-10,1940,600),'#17BFB4');[G.fill(R4(a,-10,150,600),'#FFFFFF') for a in range(-60,2000,300)];G.fill(R4(-10,560,1940,600),'#FFE6B4');G.fill(R4(-10,560,1940,20),'#FFF6DC');[G.fill(poly([(k*330,600),(k*330+14,600),(k*330-150,1200),(k*330-180,1200)]),'#F2CF98') for k in range(0,8)]
                hh=h(9)+h(15)+h(21)
                for o,cl,cs in((-1,SKD,'#D98A1E'),(1,SK,'#FFC72E')): xx=x+o*70;yy=830-60*hh*(1 if o<0 else .5);G.group([(tube([(xx-10+hh*30,-60),(xx-6,360),(xx,yy-40)],[60,50,36]),cl)],[(tube([(xx-40,-60),(xx-36,360),(xx-26,yy-40)],[24,20,14]),SKD)]);G.group([(blob([(xx-64,yy-14),(xx-56,yy-60),(xx+30,yy-62),(xx+130,yy-34),(xx+152,yy-10),(xx+130,yy+4),(xx-50,yy+4)]),cl),(poly([(xx-72,yy-10),(xx+160,yy-10),(xx+160,yy+20),(xx-72,yy+20)]),cs)],[(tube([(xx+30,yy-62),(xx+78,yy-14)],[12,12]),cs)])
            zwei(c,sz,M)
        return board(go,CR)
    T=t-52;e=lerp(1220,560,sm(0,30,T));sc=lambda a:EASE['snap'](lin(a,a+3,T))
    A=Sie([(0,dict(HALT,hr=(40.,-206.),yaw=.5,px=.6,py=.9,mouth='zu',brow=8.,eis=2.5,lid=(-.1,-.1),hl=(-40.,-130.))),(20,dict(HALT,hr=(6.,-200.),ar=-1.4,br=1,yaw=.2,px=.9,py=.6,mouth='zaehne',brow=10.,eis=2.5,lid=(-.2,-.2),hl=(-20.,-120.),sq=1.12,fl=(-8.,0.,.9),fr=(8.,0.,.9)),4,'snap'),(32,dict(HALT,hr=(6.,-200.),ar=-1.4,br=1,yaw=0.,px=.1,py=-.95,nod=-.7,mouth='zu',brow=10.,eis=2.5,lid=(-.1,-.1),hl=(-20.,-120.),sq=1.12,fl=(-8.,0.,.9),fr=(8.,0.,.9)),4,'soft')],x=lambda t:980-110*sc(5)-110*sc(11)-110*sc(17)-60*sc(22) if t==T else 980-sum((110,110,110,60)[i]*EASE['snap'](lin(a,a+3,t)) for i,a in enumerate((5,11,17,22))),y=lambda t:YG-18*sum(sin(pi*lin(a,a+3,t)) for a in(5,11,17,22)),sc=1.1)
    def go(c):
        KZ(c,1.32,760,760);M=poly([(-300,-300),(e+130,-300),(e-60,1200),(-300,1200)])
        def sz(S): bude(c,S,t);A.draw(c,T,S);markise(Fl(c,S),1020,400,700,'#F22E4E',wurf=0)
        zwei(c,sz,M)
    return board(go)
# ================================================================== 7  who's doing that (0-58)
def dach(c,S=1.,t=0): 
    """the edge of the roof, from below"""
    G=Fl(c,S);G.fill(R4(-300,640,2600,1600),'#FFF6E0');G.fill(R4(-300,700,2600,40),'#C9B0E0');G.group([(R4(-300,600,2600,86),'#E8734A')],[(R4(-300,648,2600,40),'#C04A34')]+[(ell(-300+k*96,690,46,34),'#F2905E') for k in range(30)]);[fenster(G,x,850,150,220,'#2F9E94') for x in(420,960,1500)]
def a7(t):
    hoch=kv([(0,0.),(10,0.),(18,.42),(30,.42),(37,1.),(58,1.02)],t);wink=t>=42;f=int(t//4)%3
    def go(c):
        y=lerp(1260,540,sm(0,9,t));KZ(c,1.,960,y-60*sm(30,40,t));G=Pic(c);himmel(Fl(c),.0,-300,2300,-900,2200);hy=lerp(900,330,hoch)
        lid=(.5,.5) if t<22 else (-.2,-.2) if t<30 else (.15,.15);sonne(c,1010,hy,330,t,px=-.75+(.5 if 20<=t<26 else 0),py=.75,lid=lid,mouth='offen' if t>=34 else 'zu',J=.8,ang=0.,brow=10 if t>=22 else 0,hl=None,hr=None)
        if t>=34: u=U('soft',34,42,t);w=8*sin(t*.4);G=Fl(c);o=(985,hy+140);G.group([(blob([(o[0]-40,o[1]),(o[0]+40,o[1]),(o[0]+42+w*.4,o[1]+120*u),(o[0]+w,o[1]+170*u),(o[0]-42+w*.6,o[1]+120*u)]),'#FF6E82')],[(tube([(o[0],o[1]),(o[0]+w*.7,o[1]+120*u)],[5,5]),'#D9385E')])
        dach(c,1.,t);G=Fl(c);g=U('snap',12,16,t)
        for sg,x in((-1,590),(1,1430)):
            hh=(x,612+90*(1-g)) if g>0 else (x,900)
            if g>0:
                wi=wink and sg>0;wy=hh[1]-(150 if wi else 0);k=5.2
                if wi: G.group([(tube([(x+130,700),(x+110,wy+80),(x,wy+10)],[34,34,34]),'#FF9A1A')])
                [G.fill(z,cl) for z,cl in [(z,'#FFC61E') for z in handp((x,wy),-pi/2 if wi else pi/2,(((.0,.0,.0),.30,(-1.1,.0)) if not wi else tuple([((.1,.1,.8),.2,(-.9,.2)),((.1,.8,.1),.2,(-.9,.2)),((.8,.1,.1),.2,(-.9,.2))])[f]),k,sg)]]
    return board(go)
# ================================================================== 8  she has seen it (0-40)
def a8(t):
    br=U('snap',4,9,t)
    def sp(c,x,y,r): sonne(c,x+2,y-2+0*t,r*.52,t,px=-.2,py=.4,mouth='offen')
    A=Sie([(0,dict(HALT,hr=(112.,-196.),yaw=.1,px=.1,py=-.9,nod=-.5,lid=(-.3,-.3),brow=12.,mouth='o',eis=2.5,hl=(-50.,-160.))),(3,dict(HALT,hr=(112.,-196.),yaw=.05,px=0.,py=-.9,nod=-.4,lid=(-.3,-.3),brow=12.,mouth='o',eis=2.5,hl=(-46.,-306.),kl='zeig',al=.5,bl=-1,vor='hl'),3,'snap'),(12,dict(HALT,hr=(112.,-196.),yaw=.05,brow=16.,mouth='o',J=1.4,eis=2.5,hl=(-60.,-170.),brille=1.),4,'soft'),(20,dict(HALT,hr=(20.,-150.),ar=-1.,br=1,yaw=-.2,brow=14.,mouth='zaehne',eis=2.5,hl=(64.,-176.),kl='flach',al=.2,brille=1.,chest=(-6.,-164.),head=(-10.,-250.)),4,'snap'),(28,dict(HALT,hr=(40.,-170.),yaw=-.8,brow=12.,mouth='zaehne',eis=2.5,hl=(30.,-190.),brille=1.,pel=(-14.,-86.),chest=(-26.,-146.),head=(-34.,-230.),sq=.9,fl=(-44.,0.,0.),fr=(30.,0.,.3)),5,'big'),(34,lambda t:lauf(t,8.,16.,60.,8.,brille=1.,mouth='schrei',brow=12.,**{**HALT,'eis':2.5}),2)],x=lambda t:830.+(0 if t<34 else 46*(t-34)),y=YG+90,sc=1.5,face=1)
    def go(c):
        KZ(c,1.5-.25*sm(26,34,t),lerp(850,960,sm(26,34,t)),lerp(690,740,sm(26,34,t)));bude(c,.0 if t<34 else 1.,t);q=dict(spieg=sp) if t>=7 else {};A.draw(c,t,.55 if t<34 else 1.,brille=br if t<12 else 1.,**q)
        if t>=34: [staubweg(c,800-i*40,YG+90,lin(34+i,42+i,t),50.) for i in range(3)]
    return board(go)
def staubweg(c,x,y,u,r=40.,cl='#FFFFFF'):
    if 0<u<1: G=Pic(c);[G.fill(ell(x+a*r*u,y-10-b*r*u,r*k*(1-u),r*k*(1-u)),cl,.9) for a,b,k in((-1.6,.3,.6),(-.6,.9,.8),(.6,.5,.6),(-1.,1.3,.4))]
# ================================================================== 9  a big one (0-96)
def marsch(ph,**k):
    f=lambda o:(34*cos(ph+o),-max(0,30*sin(ph+o)),-.5*max(0,sin(ph+o))+.3*max(0,cos(ph+o)));y=7*abs(sin(ph));return {**dict(pel=(0.,-106.-y),chest=(2.,-170.-y),head=(6.,-258.-y*1.2),tilt=.07*sin(ph),fl=f(0),fr=f(pi),hl=(-30.+34*sin(ph),-116.-8*abs(sin(ph))),bl=1),**k}
IM_=dict(HALT,brille=0.,eis=2.4)
def b1(t):
    ph=.36*min(t,52);bk=U('soft',53,63,t);X=1400+4.6*min(t,52);x0=1180;hh=lerp(470,170,bk);L=lerp(640,430,bk)
    A=Sie([(0,lambda t:lauf(t,8.,16.,60.,6.,**{**IM_,'mouth':'zaehne','brow':8.,'hr':(80.,-176.)})),(12,dict(IM_,pel=(-16.,-90.),chest=(-30.,-150.),head=(-28.,-236.),fl=(26.,0.,-.3),fr=(52.,0.,-.4),yaw=.6,mouth='zaehne',brow=8.,hr=(50.,-190.)),2,'snap'),(17,lambda t:marsch(.36*t,**{**IM_,'yaw':.6,'px':.6,'lid':(.3,.3),'mouth':'schief','hr':(72.,-168.-6*abs(sin(.36*t)))}),3),(36,lambda t:marsch(.36*t,**{**IM_,'yaw':.7,'px':.8,'lid':(1.,1.),'mouth':'offen','zunge':.9,'hr':(74.,-222.-6*abs(sin(.36*t)))}),4),(53,dict(IM_,yaw=.7,px=.8,py=-.6,lid=(-.2,-.2),mouth='o',brow=10.,hr=(66.,-200.)),2,'snap'),(58,dict(IM_,pel=(-6.,-60.),chest=(4.,-116.),head=(16.,-196.),yaw=.7,px=.8,py=-.6,lid=(-.2,-.2),mouth='zaehne',brow=10.,hr=(66.,-130.),fl=(-40.,0.,0.),fr=(34.,0.,0.)),3,'soft'),(64,dict(IM_,pel=(-60.,-22.),chest=(10.,-30.),head=(70.,-62.),tilt=-.1,yaw=.8,px=.8,py=-.7,nod=-.5,lid=(-.1,-.1),mouth='zu',brow=10.,hr=(130.,-34.),ar=.2,ea=.1,es=.95,fl=(-150.,-4.,1.2),fr=(-130.,-10.,1.3),hl=(60.,-8.),kl='flach'),4,'snap'),(80,dict(IM_,pel=(-60.,-22.),chest=(10.,-30.),head=(70.,-62.),yaw=-.2,px=0.,py=0.,lid=(.5,.5),mouth='zu',brow=2.,hr=(130.,-34.),ar=.2,ea=.1,es=.95,fl=(-150.,-4.,1.2),fr=(-130.,-10.,1.3),hl=(60.,-8.),kl='flach'),4,'soft')],x=lambda t:lerp(80,900,EASE['out'](lin(0,14,t)))-40*U('soft',58,64,t),y=YG+10,sc=1.0)
    def sz(c,S): gasse(c,S,X,t=t);A.draw(c,t,S)
    def go(c): KZ(c,1.18+.42*sm(56,66,t),lerp(960,900,sm(56,66,t)),lerp(640,760,sm(56,66,t)));zwei(c,lambda S:sz(c,S),keil(x0+30,hh,L,60.));an(c,x0,YG,1.10,dicker,dict(ph=ph,bueck=bk,zeit=1),t,1.);12<=t<18 and staubweg(c,880,YG+10,lin(12,18,t),40.)
    return board(go)
# ================================================================== 10  the wrong way. and back (0-104)
def b2(t):
    T=t-58;X=2600-3.6*min(t,50);sx=1120-.6*t;ph=-.34*t
    if t<58:
        A=Sie([(0,lambda t:marsch(-.34*t,**{**IM_,'yaw':.3,'px':.4,'lid':(.45,.45),'mouth':'smile','eis':2.3})),(18,lambda t:marsch(-.34*t,**{**IM_,'yaw':.6,'px':.8,'lid':(1.,1.),'mouth':'offen','zunge':.9,'hr':(74.,-222.),'eis':2.3}),5),(30,lambda t:marsch(-.34*t,**{**IM_,'yaw':.0,'px':0.,'lid':(-.1,-.1),'mouth':'zu','brow':8.,'eis':2.3}),3,'snap'),(36,lambda t:marsch(-.34*t,**{**IM_,'yaw':-.8,'px':-.9,'lid':(-.1,-.1),'mouth':'o','brow':10.,'eis':2.3}),3,'snap'),(43,lambda t:marsch(-.34*t,**{**IM_,'yaw':.7,'px':.9,'lid':(-.1,-.1),'mouth':'zaehne','brow':10.,'eis':2.3}),3,'snap'),(51,dict(IM_,yaw=-.7,px=-.9,mouth='grins',brow=6.,eis=2.3,pel=(-6.,-80.),chest=(-10.,-138.),head=(-12.,-220.),sq=.88,fl=(-34.,0.,0.),fr=(30.,0.,0.)),4,'big')],x=700.,y=lambda t:YG+14,sc=1.0)
        rx=lerp(-300,520,EASE['in'](lin(34,58,t))**.6)
        def sz(c,S): gasse(c,S,X,t=t);A.draw(c,t,S);t>=36 and an(c,rx,YG+30,1.05,radler,dict(ph=t*.5),t,S)
        return board(lambda c:(KZ(c,1.10,900,640),zwei(c,lambda S:sz(c,S),keil(sx,690,760,150.)),an(c,sx,YG,1.05,schrank,dict(ph=ph),t,1.)))
    X=2420+34*T;rx=1180+6*T;n=EASE['in'](lin(26,46,T));L=430
    A=Sie([(0,lambda t:lauf(t,5.2,13.,66.,16.,**{**IM_,'mouth':'zaehne','brow':10.,'eis':2.2,'hr':(96.,-186.),'yaw':.9,'px':.8})),(26,lambda t:lauf(t,4.6,13.,70.,34.,**{**IM_,'mouth':'zaehne','brow':12.,'ang':.4,'eis':2.1,'hr':(110.+190*EASE['in'](lin(26,46,t)),-196.),'ar':-.1,'yaw':.9,'px':.9,'pr':.8}),4)],x=lambda t:930-190*EASE['in'](lin(26,46,t)),y=YG+14,sc=1.0)
    def sz(c,S): gasse(c,S,X,t=t);A.draw(c,T,S)
    def go(c): KZ(c,1.24,1010,680);zwei(c,lambda S:sz(c,S),keil(rx-20,410,L,70.,YG+20));an(c,rx,YG+30,1.05,radler,dict(ph=t*.62),t,1.);[Pic(c).fill(R4((i*397-T*96)%2600-300,300+i*83,190,5),'#FFFFFF',.55) for i in range(8)];[staubweg(c,840-n*190-i*40-((T*3)%40),YG+18,((T+i*3)%9)/9.,34.) for i in range(3)]
    return board(go)
# ================================================================== 11  a very small one (0-88)
def b3(t):
    s=lambda t:(980+330*sin(t*.105+.4)+60*sin(t*.31),470+190*sin(t*.16)+40*sin(t*.37));p=s(t);p_=s(t-1);X,Y=t*21.,t*7.;v=(p[0]-p_[0]+21,p[1]-p_[1]+7);va=atan2(v[1],v[0]);q0=s(t-4);a_=atan2(p[1]-q0[1]+22,p[0]-q0[0]+70);hop=sin(pi*lin(42,54,t));lag=s(t-3);g=(lag[0]-150*cos(a_),lag[1]-150*sin(a_)-10);ph=t*.95;hand=(p[0],p[1]);f=.5+.5*sin(t*.8) if (t//18)%2==0 else .9
    def go(c):
        KZ(c,1.34,980,505,.03*sin(t*.07));platz(c,1.,X,Y);G=Pic(c)
        for ox,oy,k in((900,560,0),(1500,1100,1),(2300,700,0)):      # what stands about, from above
            x,y=ox-X,oy-Y
            if k==0: G.fill(poly([(x,y),(x-230,y+190),(x-60,y+260),(x+90,y+70)]),'#C9A6D8',.55);[G.fill(poly([(x,y),polar((x,y),i*pi/4,128),polar((x,y),(i+1)*pi/4,128)]),('#17BFB4','#FFFFFF')[i%2]) for i in range(8)];G.fill(ell(x,y,9,9),'#FFC72E')
            else: G.fill(poly([(x-140,y+30),(x+140,y+30),(x-20,y+190),(x-300,y+190)]),'#C9A6D8',.55);G.fill(R4(x-150,y-34,300,74),'#C98A4A');[G.fill(R4(x-150,y-34+i*20,300,5),'#8A5A34') for i in range(1,4)]
        # a dog in her way
        dx,dy=1850-X,900-Y;an(c,dx,dy,1.,lambda c,q,t,S:(Fl(c).group([(tube([(-90,0),(0,6),(90,0)],[26,30,24]),'#D98A44'),(ell(118,0,34,24),'#D98A44'),(blob([(106,-20),(126,-38),(140,-20)]),'#8A4A34'),(blob([(106,20),(126,38),(140,20)]),'#8A4A34'),(ell(156,0,9,8),TIN)]),Fl(c).line([(-110,0),(-160,16*sin(t*.6))],10.,'#D98A44',(1,.6))),{},t)
        # her own shadow is long. so she can't use that one
        c.save();c.translate(g[0]-10,g[1]+30+90*hop);m=skia.Matrix();m.setAll(1.,.55,0,0,-1.0,0,0,0,1);c.concat(m);c.scale(1.05,1.05);kk=skia.Paint();kk.setColorFilter(skia.ColorFilters.Blend(col('#B48FD0'),skia.BlendMode.kSrcIn));kk.setAlphaf(.62);c.saveLayer(skia.Rect.MakeLTRB(-320,-430,320,60),kk);pip(c,{**lauf(t,6.6,14.,60.),'eis':2.,'hr':(130.,-190.)},t);c.restore();c.restore()
        SV=vogelschatten(p[0],p[1],va,1.05,f);G.fill(SV,'#8E6FCC',.80);z=1.02+.26*hop
        pip_oben(c,g[0],g[1]-70*hop,a_,dict(ph=ph,hand=(hand[0],hand[1]-0*hop)),t,1.,z);eis_oben(c,p[0],p[1],2.-.3*lin(0,88,t),1.,1.1);c.save();c.clipPath(SV,True);eis_oben(c,p[0],p[1],2.,0.,1.1);pip_oben(c,g[0],g[1]-70*hop,a_,dict(ph=ph,hand=hand),t,0.,z);c.restore()
    return board(go,CR)
# ================================================================== 12  the smallest. and he comes nearer (0-112)
def pfosten(c,S,x,w,b=0.,t=0,vogel=1):
    """a lamp post. b: how soft it has got"""
    G=Fl(c,S);n=14;P=[(x+260*b*(i/n)**2.6+18*b*sin(i*.7+t*.05)*(i/n),YG-40-560*(i/n)*(1-.16*b*(i/n))+230*b*max(0,(i/n-.62))**1.2*2.) for i in range(n+1)];G.group([(tube(P,[w*(1.15-.25*i/n) for i in range(n+1)]),'#2F6E8E')],[(tube([(p[0]-w*.6,p[1]) for p in P],[w*.5]*(n+1)),'#1E4668')]);G.group([(blob([(x-40,YG-20,0),(x-24,YG-70),(x+24,YG-70),(x+40,YG-20,0)]),'#2F6E8E')]);e,d=P[-1],P[-2];a=atan2(e[1]-d[1],e[0]-d[0])+pi/2
    c.save();c.translate(*e);c.rotate(math.degrees(a));G.group([(blob([(-34,4,0),(-46,-70,0),(46,-70,0),(34,4,0)]),'#FFF6C8')],[(poly([(-60,10),(-10,10),(-16,-80),(-60,-80)]),'#F2D88A')]);G.group([(poly([(-58,-66),(58,-66),(0,-116)]),'#2F6E8E')],[(poly([(-80,-60),(-10,-60),(0,-120),(-80,-120)]),'#1E4668')]);c.restore();return P
def moewe_sitzt(c,x,y,t,S=1.,s=1.,zunge=0,f=1):
    G=Fl(c,S);c.save();c.translate(x,y);c.scale(s*f,s);[G.line([(a,-22),(a,0)],5.,'#FF9A1A',(1,1),sm=False) for a in(-6,10)];G.group([(blob([(-64,-30,0),(-20,-58),(10,-96),(36,-92),(40,-64),(30,-30),(0,-16),(-30,-20)]),'#FFFFFF')],[(blob([(-80,-30),(-30,-56),(8,-48),(0,-26),(-40,-20)]),'#A8B4D8')]);G.fill(poly([(36,-82),(70,-70),(38,-66)]),'#FF9A1A');G.fill(ell(26,-80,4.4,4.4),TIN);zunge and G.fill(tube([(50,-68),(62,-56),(66,-44)],[5,5,4]),'#FF7A8E');c.restore()
def b4(t):
    h=sm(38,84,t);b=EASE['in'](lin(60,96,t))**.8;x0=960;k=2.+0.-.0*t if t<70 else lerp(2.,1.55,lin(70,112,t))
    A=Sie([(0,lambda t:lauf(t,7.,14.,60.,6.,**{**IM_,'mouth':'zaehne','brow':8.,'eis':2.,'hr':(100.,-190.)})),(12,dict(IM_,eis=2.,pel=(0.,-120.),chest=(0.,-190.),head=(0.,-284.),fl=(-7.,0.,.0),fr=(8.,0.,.0),dl=-1,yaw=0.,px=0.,py=0.,lid=(-.2,-.2),mouth='zu',brow=10.,hl=(-22.,-104.),kl='flach',al=pi/2,hr=(4.,-132.),ar=-1.45,br=1,ea=0.,es=.80,sq=1.10),3,'snap'),(26,dict(IM_,eis=2.,pel=(0.,-120.),chest=(0.,-190.),head=(0.,-284.),fl=(-7.,0.,0.),fr=(8.,0.,0.),dl=-1,yaw=0.,px=-.95,py=0.,lid=(.1,.1),mouth='zu',brow=6.,hl=(-22.,-104.),kl='flach',al=pi/2,hr=(4.,-132.),ar=-1.45,br=1,ea=0.,es=.80,sq=1.10),3,'snap'),(36,dict(IM_,eis=2.,pel=(0.,-120.),chest=(0.,-190.),head=(0.,-284.),fl=(-7.,0.,0.),fr=(8.,0.,0.),dl=-1,yaw=0.,px=.95,py=0.,lid=(.1,.1),mouth='zu',brow=6.,hl=(-22.,-104.),kl='flach',al=pi/2,hr=(4.,-132.),ar=-1.45,br=1,ea=0.,es=.80,sq=1.10),3,'snap'),(56,dict(IM_,eis=2.,pel=(0.,-120.),chest=(0.,-190.),head=(0.,-284.),fl=(-7.,0.,0.),fr=(8.,0.,0.),dl=-1,yaw=.1,px=.1,py=-.95,nod=-.7,lid=(-.3,-.3),mouth='o',brow=14.,hl=(-22.,-104.),kl='flach',al=pi/2,hr=(4.,-132.),ar=-1.45,br=1,ea=0.,es=.80,sq=1.08),5,'soft'),(84,lambda t:dict(IM_,eis=lerp(2.,1.55,lin(70,112,t)),pel=(0.,-108.),chest=(0.,-172.),head=(-4.,-256.),yaw=.2,px=.2,py=-.95,nod=-.8,lid=(-.4,-.4),pr=.7,mouth='zaehne',brow=16.,hl=(-60.,-180.),hr=(60.,-160.),ea=.1,rinnt=1.),4,'snap')],x=lambda t:lerp(300,960,EASE['out'](lin(0,12,t))),y=YG+20,sc=1.0)
    def hinten(c):
        if t>=30: y=lerp(760,250,sm(34,92,t));sonne(c,1180+30*sin(t*.03),y,lerp(230,400,sm(34,100,t)),t,px=-.6,py=.8,mouth='offen' if t>=66 else 'smile',J=.8,lid=(.3,.3),brow=8.)
    def go(c):
        KZ(c,1.12+.06*sm(40,112,t),960,600)
        def sz(S): gasse(c,S,4100.,h=h,t=t,hinten=hinten,tint='#FFB45A',tk=.35*h);P=pfosten(c,S,x0,13,b,t);t<62 and moewe_sitzt(c,P[-1][0],P[-1][1]-112,t,S,.9);A.draw(c,t,S,'#FFB45A',.25*h)
        w=24;to=lerp(YG-640,YG+4,min(1.,b*1.25));sch=150*b;M=poly([(x0-w*.7+sch*1.6,to),(x0+w*.7+sch*1.6,to),(x0+w*1.8+sch*.2,1300),(x0-w*1.8+sch*.2,1300)]);zwei(c,sz,M) if t>=8 else sz(1.)
        if 62<=t<80: u=t-62;an(c,960-u*46,300-u*20,1.,moewe,dict(fl=u*1.1),t,fx=-1)
    return board(go)
# ================================================================== 13  he can't help it (0-42)
def c1(t):
    u=EASE['soft'](lin(0,20,t));z=2.*sin(t*1.3)*(1 if 16<t<24 else 0);weg=EASE['snap'](lin(26,31,t));k=lerp(1.55,.98,sm(8,25,t));na=u*(1-weg)
    def go(c):
        G=Fl(c);G.fill(R4(-10,-10,1940,1100),mixc('#FFD98A','#FFB23A',na));[G.fill(ell(1500-300*na,120+120*na,r_,r_),'#FFF3B0',.22) for r_ in(760,560,380)];x,y=720+6*sin(t*2.7)*na,660
        eis(G,x,y+140,0.,4.6,k,t,.5+.9*na);w=(x-10,y+80);G.group([(tube([(x-900,1080),(x-430,900),(w[0]-60,w[1]+14)],[82,70,54]),SK)],[(tube([(x-900,1130),(x-430,950),(w[0]-70,w[1]+56)],[44,38,28]),SKD)]);G.group([(q,SK) for q in handp((w[0]-60,w[1]+10),-.12,'griff',4.1,-1)])
        fx,fy=lerp(1980,1010,u)+z+980*weg,lerp(-60,330,u)-360*weg;A_,AS='#FFC61E','#FF9A1A';G.group([(tube([(fx+1100,fy-900),(fx+520,fy-420)],[150,130]),A_)],[(tube([(fx+1000,fy-760),(fx+470,fy-330)],[70,60]),AS)])
        G.group([(ell(fx+420,fy-330,180,160,.7),A_),(tube([(fx+330,fy-270),(fx+150,fy-120),(fx,fy)],[80,70,58]),A_)],[(tube([(fx+300,fy-190),(fx+120,fy-50),(fx-30,fy+66)],[44,40,34]),AS),(ell(fx+420,fy-190,170,80,.7),AS),(ell(fx+34,fy-44,22,13,.8),'#FFF3B0')])
        for a_,b_,m_ in((440,-190,1.),(530,-270,.9)): G.group([(tube([(fx+a_,fy+b_-60),(fx+a_-60,fy+b_+70),(fx+a_+20,fy+b_+96)],[66*m_,58*m_,50*m_]),'#FFB81C')],[(ell(fx+a_-20,fy+b_+90,70,34),AS)])
        for i in range(5): v=t-4-i*4;0<=v<16 and G.fill(ell(x-40+i*24,740+v*v*3.,13,20),SO[1][0] if i%2==0 else SO[0][0])
    return board(go)
# ================================================================== 14  what has he done (0-40)
def c2(t):
    tr=sm(16,26,t)
    def go(c):
        G=Fl(c);himmel(G,1.,-300,2300,-900,2200);ha=U('snap',0,6,t);sonne(c,960,560,400,t,px=-.35*(1-sm(20,30,t)),py=lerp(.5,.9,sm(18,28,t)),lid=(-.2,-.2) if t<14 else (.3,.3),pr=.75 if t<14 else 1.,mouth='o' if t<16 else 'traurig',brow=16 if t<14 else 10,ang=-.6*tr,traene=tr,hl=None if t>=22 else (lerp(300,780,ha),lerp(1200,820,ha)),hr=None if t>=22 else (lerp(1620,1140,ha),lerp(1200,820,ha)),al=-1.2,ar=-1.95)
        if t>=20:                                                # and even that doesn't last
            for i in range(6): v=((t-20)*3+i*17)%60/60.;x=960+(-1 if i%2 else 1)*(150+30*sin(i))+10*sin(t*.4+i);Pic(c).fill(ell(x,700-260*v,26+34*v,20+26*v),'#FFFFFF',.55*(1-v))
        KZ(c,1.,960,540)
    return board(go)
# ================================================================== 15  oh. he only wants to taste it (0-56)
def c3(t):
    A=Sie([(0,dict(HALT,hr=(104.,-150.),eis=.95,yaw=.35,px=.5,py=-.9,nod=-.4,lid=(-.2,-.2),brow=12.,mouth='zu',hl=(-50.,-120.),rinnt=.5)),(12,dict(HALT,hr=(104.,-150.),eis=.95,yaw=.6,px=.8,py=.8,nod=.4,lid=(.2,.2),brow=6.,mouth='zu',hl=(-50.,-120.),rinnt=.5),5,'soft'),(26,dict(HALT,hr=(104.,-150.),eis=.95,yaw=.35,px=.5,py=-.9,nod=-.3,lid=(.1,.1),brow=12.,ang=-.4,mouth='zu',hl=(-50.,-120.),rinnt=.5),5,'soft'),(40,dict(HALT,hr=(104.,-150.),eis=.95,yaw=.35,px=.5,py=-.8,nod=-.2,lid=(.35,.35),brow=8.,ang=-.4,mouth='schief',tilt=.12,hl=(-50.,-120.),rinnt=.5),7,'soft')],x=860.,y=YG+120,sc=1.7)
    def go(c): KZ(c,1.5+.14*sm(0,56,t),920,690);gasse(c,1.,4100.,h=1.,t=t,tint='#FFB45A',tk=.35);Pic(c).fill(R4(0,0,2000,1200),'#FFE08A',.22);A.draw(c,t,1.,'#FFB45A',.18)
    return board(go)
# ================================================================== 16  so she holds it up. but (0-84)
def c4(t):
    n=sm(16,42,t);w=U('soft',58,72,t);k=lerp(.95,.30,sm(24,44,t));dro=t>=46
    A=Sie([(0,dict(HALT,eis=1.,hr=(70.,-170.),yaw=.6,px=.7,py=-.9,nod=-.5,mouth='schief',brow=6.)),(6,dict(HALT,eis=1.,hr=(40.,-150.),yaw=.6,px=.7,py=-.9,nod=-.5,mouth='zu',brow=6.,pel=(0.,-88.),chest=(0.,-146.),head=(0.,-228.),sq=.92),5,'soft'),(12,dict(HALT,eis=1.,hr=(66.,-330.),ar=-1.3,yaw=.5,px=.6,py=-.9,nod=-.8,lid=(.9,.9),mouth='smile',brow=8.,pel=(0.,-124.),chest=(4.,-192.),head=(-4.,-282.),fl=(-14.,-10.,.5),fr=(16.,-10.,.5),hl=(-50.,-150.),sq=1.08),5,'pop'),(46,dict(HALT,eis=1.,hr=(66.,-330.),ar=-1.3,yaw=.5,px=.6,py=-.95,nod=-.8,lid=(-.1,-.1),mouth='zu',brow=10.,pel=(0.,-124.),chest=(4.,-192.),head=(-4.,-282.),fl=(-14.,-10.,.5),fr=(16.,-10.,.5),hl=(-50.,-150.),sq=1.08),3,'snap'),(56,dict(HALT,eis=1.,hr=(78.,-150.),ar=-.6,yaw=.6,px=.7,py=.9,nod=.5,lid=(.3,.3),mouth='traurig',ang=-.4,brow=4.,pel=(0.,-100.),chest=(-2.,-158.),head=(4.,-238.),hl=(-40.,-104.)),7,'soft')],x=640.,y=YG+10,sc=1.1)
    def hinten(c):
        x,y=lerp(1360,1200,n)+120*w,lerp(300,330,n)+30*w;tip=A.welt(t,(66,-330-90));z=None
        if 14<=t<60: a=sm(14,36,t)*(1-sm(50,58,t));o=(x-26*1.7,y+130);z=(lerp(o[0]-20,tip[0]+92,a),lerp(o[1]+60,tip[1]+16,a))
        sonne(c,x,y,340,t,px=-.8,py=.55 if t<60 else .9,lid=(.45,.45) if t<44 else (-.1,-.1) if t<58 else (.4,.4),mouth='leck' if z else 'traurig',zunge=z,ang=0. if t<46 else -.6,brow=6 if t<44 else 12)
    def go(c):
        KZ(c,1.12+.05*sm(0,84,t),900,600);gasse(c,1.,4100.,h=1.,t=t,tint='#FFB45A',tk=.35,hinten=hinten if t<14 or t>=60 else None);14<=t<60 and hinten(c);q=dict(eis=k,rinnt=1. if 20<=t<56 else .4);A.draw(c,t,1.,'#FFB45A',.18,**q);b=lerp(230,560,1.)
        for i in range(6): v=t-24-i*4;p=A.welt(24+i*4,(66,-300));0<=v<14 and Pic(c).fill(ell(p[0]+i*6-14,p[1]+v*v*1.5,8,12),SO[0][0])
    return board(go)
# ================================================================== 17  who works nights (0-88)
def d1(t):
    if t<30:
        def go(c):
            KZ(c,1.25,900,430);G=Fl(c);himmel(G,1.);wolke(G,320,250,1.,t);wolke(G,1500,520,1.3,t);G.fill(R4(-900,700,3800,800),'#2598A6');G.fill(R4(-900,700,3800,8),'#FFF3C0');u=abs(sin(t*.16));mond(c,900,360+6*sin(t*.12),150,t,tag=.85,blase=.35+.75*u,sky='#FFD27A',cap=.1*sin(t*.12));an(c,1500-t*9,240,.8,moewe,dict(fl=t*.5),t,fx=-1)
        return board(go)
    if t<50:
        def go(c): KZ(c,3.3+.2*sm(30,50,t),TU[0]+20,TU[1]-70);stadt(c,t,h=1.,tint='#FFB45A',tk=.25)
        return board(go)
    if t<62:
        def go(c): G=Fl(c);G.fill(R4(-10,-10,1940,1100),'#FFD98A');eis(G,960,900,.04*sin(t*.5),5.,.3,t,.5);w=(960,860);G.group([(tube([(300,1300),(700,1100),(w[0]-40,w[1]+20)],[80,68,54]),SK)]);G.group([(q,SK) for q in handp((w[0]-60,w[1]+10),-.2,'griff',4.1,-1)])
        return board(go)
    T=t-62;A=Sie([(0,dict(HALT,hr=(104.,-150.),eis=.3,yaw=.5,px=.6,py=.6,lid=(.1,.1),mouth='zu',brow=4.,hl=(-50.,-120.))),(3,dict(HALT,hr=(104.,-150.),eis=.3,yaw=0.,px=0.,lid=(-.5,-.5),mouth='o',brow=14.,hl=(-50.,-120.)),2,'snap'),(11,dict(HALT,hr=(104.,-160.),eis=.3,yaw=.1,px=.1,lid=(.25,.25),mouth='grins',ang=.25,brow=6.,hl=(-50.,-120.)),4,'pop'),(20,lambda t:lauf(t,7.,18.,62.,14.,**{**HALT,'eis':.3,'mouth':'zaehne','ang':.3,'hr':(90.,-170.)}),2)],x=lambda t:860.+(0 if t<20 else 60*(t-20)),y=YG+120,sc=1.7)
    def go(c): KZ(c,1.55,920,690);gasse(c,1.,4100.,h=1.,t=t,tint='#FFB45A',tk=.35);A.draw(c,T,1.,'#FFB45A',.18)
    return board(go)
# ================================================================== 18  up (0-100)
def d2(t):
    per=20.;u=min(4.95,t/per);n=int(u);v=u-n;v=v+.05*sin(v*2*pi);H=360.;xl,xr=620.,1300.;f=1 if n%2==0 else -1;x=lerp(xl+60,xr-60,v if f>0 else 1-v);y=1000-(n+v)*H;cy=lerp(1000,1000-5*H,t/100.)-150
    fx=lambda i:(xr if i%2==0 else xl);fy=lambda i:1000-(i+1)*H-150                       # a window at every turn
    A=Sie([(0,lambda t:lauf(t,6.2,14.,54.,16.,**{**HALT,'eis':.3,'mouth':'zaehne','brow':8.,'hr':(84.,-186.),'yaw':.8,'px':.8}))],x=x,y=y,sc=.80,face=f)
    def go(c):
        KZ(c,1.12,960,cy);G=Pic(c);himmel(Fl(c),1.,-900,2900,-2600,1400);b=[i for i in range(-1,6) if abs(fy(i)-cy)<700]
        st=[(i,0.) for i in b]
        # he wants to know where she is
        ni=min(4,int(u+.35));ex=(1560 if ni%2==0 else 360);ey=fy(ni)+30;eu=1.;sonne(c,ex,ey,240,t,px=(-.9 if ni%2==0 else .9),py=max(-.8,min(.9,(y-150-ey)/200.)),lid=(-.1,-.1),mouth='o',J=.7,brow=8.)
        M=skia.Path()
        for i in range(-1,6): sg=-1 if i%2==0 else 1;a,b_=fx(i),fy(i);M.addPath(poly([(a,b_-60),(a,b_+70),(a+sg*760,b_+400),(a+sg*760,b_+200)]))
        def innen(S):
            G=Fl(c,S,'#FFB45A',.2 if S>.5 else 0.);R=skia.Rect.MakeLTRB(xl,-2400,xr,1040);p=skia.Path();p.addRect(R);G.fill(p,'#F2D9B0');[G.fill(R4(a+(40 if j%2 else 0),-2400+j*56,70,5),'#E0C096') for j in range(62) for a in range(620,1300,120)]
            for i in range(0,6):
                y0=1000-i*H;up=i%2==0;m=11
                for k in range(m): a=lerp(xl+30,xr-30,(k+.5)/m);kk=(k if up else m-1-k);yy=y0-(kk+1)*H/m;w=(xr-xl-60)/m;G.fill(R4(a-w/2,yy+H/m-4,w+1,34),'#C98A5A');G.fill(R4(a-w/2,yy+H/m-4,w+1,7),'#FFE3B0')
            A.draw(c,t,S)
        innen(0.12);c.save();c.clipPath(M,True);c.clipRect(skia.Rect.MakeLTRB(xl,-2400,xr,1040));innen(1.);c.restore();G=Fl(c,1.,'#FFB45A',.2)
        for sg,a in((-1,xl),(1,xr)):                             # the walls, cut through
            for i in range(-1,6):
                if (i%2==0)==(sg>0): G.fill(R4(a-(0 if sg>0 else 110),fy(i)+80-(0),110,fy(i-2)-60-(fy(i)+80)) if 1 else 0,'#FFF6E0');G.fill(R4(a-(0 if sg>0 else 110),fy(i)+76,110,16),'#FFFFFF')
            G.fill(R4(a if sg>0 else a-110,-2400,110,fy(5 if sg<0 else 4)-60+2400),'#FFF6E0');G.fill(R4(a+(92 if sg>0 else -110),-2400,18,3500),'#D9B0A0',.6)
    return board(go)
# ================================================================== 19  ding (0-66)
def balkon(c,S=1.,t=0,h=1.,nacht=0.,schnee=0.,hinten=None,tint='#FFB45A',tk=.2,vorn=True):
    """up there. a floor, a rail, the roofs a long way down"""
    G=Fl(c,S,tint,tk);himmel(G,h,-900,2900);nacht>0 and c.drawRect(skia.Rect.MakeLTRB(-900,-900,2900,1400),G.pt('#1A2A78',nacht))
    if nacht>.3: R=random.Random(6);[Pic(c).fill(ell(R.uniform(-200,2100),R.uniform(-300,560),z,z),'#FFFFFF',nacht*(.5+.5*sin(t*.15+i))) for i in range(60) for z in(R.choice((2.4,3.2,4.4)),)]
    hinten and hinten(c);G.fill(R4(-900,690,3800,800),mixc('#1F9AD0','#2598A6',h));G.fill(R4(-900,690,3800,7),'#BFEFFA');R=random.Random(8)
    for i in range(16): x=-420+i*170+R.uniform(-30,30);y=860+R.uniform(-60,40);a,b=WC[R.randrange(6)];w=R.uniform(130,190);G.fill(R4(x-w/2,y,w,400),a);G.fill(R4(x-w/2,y,w*.28,400),mixc(b,LAV,.3));G.group([(poly([(x-w/2-10,y),(x+w/2+10,y),(x+w/2-24,y-52),(x-w/2+30,y-52)]),mixc('#F07A4A','#FFFFFF',schnee))],[(poly([(x-w/2-20,y+4),(x-w/2+w*.26,y+4),(x-w/2+w*.4,y-60),(x-w/2-20,y-60)]),mixc('#B84A44','#C9D6F6',schnee))])
    if vorn: G.fill(R4(-900,960,3800,400),mixc('#FFF6E0','#FFFFFF',schnee));G.fill(R4(-900,960,3800,14),'#FFFFFF');G.fill(R4(-900,984,3800,8),'#D9C0E8');[G.group([(blob([(x-14,960),(x-24,900),(x-10,850),(x-16,810),(x+16,810),(x+10,850),(x+24,900),(x+14,960)]),'#FFFFFF')],[(R4(x-40,790,30,200),'#C9B0E0')]) for x in range(-860,2800,120)];G.group([(R4(-900,786,3800,30),'#FFFFFF')],[(R4(-900,804,3800,12),'#C9B0E0')]);schnee>0 and G.fill(blob([(-900,800,0)]+[(-900+k*90,786-(14 if k%2 else 24)*schnee) for k in range(43)]+[(2900,800,0)]),'#FFFFFF')
    return G
def d3(t):
    SW=lambda t:.0 if t<24 else .62*sin((t-24)*.21)*math.exp(-max(0,t-60)*.02);zug=lambda t:kv([(0,0),(12,0),(20,150),(27,170),(38,-190),(46,60),(56,-70),(66,-20)],t);DO=(27,42,57)
    A=Sie([(0,lambda t:lauf(t,6.,16.,60.,12.,**{**HALT,'eis':.28,'mouth':'zaehne','brow':8.,'ang':.3})),(9,dict(HALT,eis=.28,pel=(-10.,-74.),chest=(-6.,-130.),head=(0.,-214.),sq=.86,yaw=.5,px=.5,py=-.9,nod=-.6,mouth='zu',brow=8.,fl=(-34.,0.,0.),fr=(26.,0.,0.),hr=(-20.,-150.),hl=(-60.,-90.)),2,'snap'),(14,dict(HALT,eis=.28,hr=(-66.,-160.),ar=-1.9,br=1,hl=(6.,-330.),kl='griff',al=-pi/2,yaw=.3,px=.3,py=-.9,nod=-.5,mouth='offen',brow=12.,fl=(-30.,-10.,.6),fr=(34.,-26.,.8),sq=1.1),3,'snap'),(27,lambda t:dict(HALT,eis=.28,hr=(-72.,-150.+20*sin(t*.5)),ar=-1.9,br=1,hl=(6.,-330.),kl='griff',al=-pi/2,yaw=.3,px=.2,py=-.6,lid=(-.4,-.4),mouth='schrei',brow=14.,fl=(-30.+30*sin(t*.42),-14.,.6),fr=(34.+30*sin(t*.42+.6),-20.,.8),sq=1.06),3)],x=lambda t:lerp(300,900,min(1,t/10.)) if t<10 else 900+20*sin(t*.2)*(t>24),y=lambda t:YG-20 if t<11 else YG-40-60*sin(pi*lin(11,16,t))+(zug(t)*-1. if t>=14 else 0)*-1-60*(t>=14)*EASE['soft'](lin(14,18,t)),sc=1.0)
    def go(c):
        sh=8*max([math.exp(-(t-d)*.3)*cos((t-d)*2.) for d in DO if t>=d]+[0]);KZ(c,1.04,960+sh,560);G=balkon(c,1.,t);G=Fl(c,1.,'#FFB45A',.15)
        for d in DO:
            v=t-d
            if 0<=v<20: k=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=26*(1-v/20.)+1,Color=col('#FFFFFF',.75*(1-v/20.)));c.drawCircle(1180,330,140+v*44,k)
        G.fill(R4(-300,-300,2600,330),'#7A5AB0');G.fill(R4(-300,10,2600,40),'#5A3E8E');glocke_(G,1180,30,2.3,SW(t));hx=906;hy=A.welt(t,(6,-338))[1] if t>=14 else 560;G.line([(1180-190*cos(SW(t)),60-190*sin(SW(t))) if 0 else (900,40),(902,hy-60),(906,hy+150+20*sin(t*.3))],11.,'#D9A05A',(1,1));G.fill(ell(906,hy+156+20*sin(t*.3),17,20),'#F22E4E')
        A.draw(c,t,1.,'#FFB45A',.1);[G.group([(R4(x,-100,70,1080),'#FFF6E0')],[(R4(x,-100,24,1080),'#C9B0E0')]) for x in(120,1730)]
        if t<14: staubweg(c,840,YG-20,lin(9,14,t),40.)
    return board(go)
# ================================================================== 20  what, already? (0-76)
def d4(t):
    WA=dict(tag=.55 if t<8 else .15,sky='#FFD27A');x=760 if t<44 else 760-70*sin(pi*.5*lin(44,51,t)) if t<51 else 690+(t-51)**1.7*11.;wa=sin(t*1.1)
    def go(c):
        KZ(c,1.18+.10*sm(8,40,t),lerp(760,960,sm(44,60,t)),430);G=Fl(c);himmel(G,1.);wolke(G,330,240,1.1,t);wolke(G,1340,560,1.4,t);wolke(G,1900,300,1.2,t);G.fill(R4(-900,760,3800,800),'#2598A6');G.fill(R4(-900,760,3800,8),'#FFF3C0')
        for d in(3,19):                                          # one can see it come
            for k_ in range(3):
                v=t-d-k_*3
                if 0<=v<14: kk=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=22*(1-v/14.)+1,StrokeCap=skia.Paint.kRound_Cap,Color=col('#FFFFFF',.8*(1-v/14.)));z_=360+v*58;c.drawArc(skia.Rect.MakeLTRB(120-z_,980-z_,120+z_,980+z_),-62,36,False,kk)
        if t<8: q=dict(blase=.9,cap=0.)
        elif t<20: q=dict(lid=(.55,.2),mouth='zu',px=-.3,cap=.3+.2*sin(t))
        elif t<30: q=dict(lid=(-.4,-.4),pr=.8,mouth='o',px=.8,brow=10.,cap=1.1-.05*(t-20))
        elif t<44: q=dict(lid=(-.5,-.5),pr=.7,mouth='offen' if t>=36 else 'zu',px=-.7 if t<36 else .2,py=.9 if t<36 else 0.,brow=16.,cap=.4)
        else: q=dict(lid=(-.3,-.3),pr=.8,mouth='offen',J=.8,px=.8,brow=12.,ang=.3,cap=-.7 if t>=51 else .8,tilt=-.12 if t<51 else .16)
        y=430+(-26*abs(sin(t*.9)) if t>=51 else 0);hl=(560,470) if 30<=t<44 else (x-190-50*wa,y+40+70*wa) if t>=44 else None;hr=(x+190-50*wa,y+40-70*wa) if t>=44 else (930,250+10*sin(t)) if 36<=t<44 else None
        mond(c,x,y,170,t,**{**WA,**q},hl=hl,hr=hr)
        if 30<=t<44: G.group([(ell(596,452,24,24),'#FFC72E')],[(ell(596,452,17,17),'#FFFFFF')]);G.line([(596,452),(596,440)],4.,TIN);G.line([(596,452),(606,456)],4.,TIN)      # a wrist watch
        if 8<=t<14: G.line and [G.fill(ell(*polar((880,440),i*1.05,60+(t-8)*16),9-(t-8)*1.3,9-(t-8)*1.3),'#FFFFFF',.8) for i in range(6)]
        if t>=52: [G.fill(R4(x-420-i*110-(t%5)*20,330+i*56,170,8),'#FFFFFF',.7) for i in range(4)]
    return board(go)
# ================================================================== 21  and it gets dark (0-72)
def d5(t):
    u=EASE['soft'](lin(0,26,t));mx=kv([(0,-260),(24,760),(31,700),(40,706),(72,706)],t);n=sm(14,32,t);sx,sy=700,250
    def hinten(c):
        G=Pic(c);[G.fill(ell(sx,sy,r_,r_),'#FFF6D8',.10+.10*n) for r_ in(420,330,260)];sonne(c,sx,sy,178,t,px=-.9 if t<16 else 0.,py=0.,lid=(-.1,-.1),mouth='o',J=.7,brow=8.,strahl=1.);w=sin(t*1.1);y=sy-14*abs(sin(t*.9))*(t<26);
        if t<30: mond(c,mx,y,168,t,lid=(-.2,-.2) if t<24 else (.4,.4),mouth='offen' if t<24 else 'smile',px=.6 if t<24 else 0.,brow=8.,cap=-.6 if t<24 else .7,hl=(mx-190-40*w,y+40+50*w),hr=(mx+190-40*w,y+40-50*w))
        else: mond(c,mx,sy+2,170,t,lid=(.45,.45) if t%40>4 else (1.,1.),mouth='smile' if t<50 else 'zu',cap=.05*sin(t*.2))
        if n>.5: c.drawCircle(sx,sy,178,skia.Paint(AntiAlias=True,Color=col('#141E5A',.52*n)))
    def go(c):
        KZ(c,1.05,960,540);stadt(c,t,h=1.-n,tint=mixc('#FFB45A','#5A6AE0',n),tk=lerp(.25,.62,n),nacht=.86*n,hinten=hinten)
    return board(go)
# ================================================================== 22  just one lick (0-104)
FIN=(1230,480)
def e1(t):
    hb=U('soft',14,30,t);lk=kv([(0,0),(36,0),(62,.78),(68,.80),(74,1.),(80,1.),(90,0)],t);weg=t>=77;ko=.28 if not weg else 0.
    A=Sie([(0,dict(HALT,eis=.28,hr=(70.,-170.),yaw=.6,px=.7,py=-.8,nod=-.3,mouth='zu',brow=6.)),(8,dict(HALT,eis=.28,hr=(52.,-330.),ar=-1.3,yaw=.6,px=.7,py=-.95,nod=-.7,lid=(0.,0.),mouth='smile',brow=8.,pel=(0.,-122.),chest=(6.,-190.),head=(0.,-280.),fl=(-14.,-10.,.5),fr=(16.,-10.,.5),hl=(-50.,-150.),sq=1.07),6,'soft'),(52,dict(HALT,eis=.28,hr=(62.,-336.),ar=-1.3,yaw=.6,px=.7,py=-.95,nod=-.7,lid=(.9,.9),mouth='zaehne',brow=8.,pel=(0.,-122.),chest=(6.,-190.),head=(-6.,-280.),fl=(-14.,-10.,.5),fr=(16.,-10.,.5),hl=(-50.,-150.),sq=1.07),4,'soft'),(84,dict(HALT,eis=.28,hr=(84.,-190.),yaw=.6,px=.7,py=-.9,nod=-.4,lid=(-.2,-.2),mouth='o',brow=12.),5,'soft')],x=560.,y=YG-10,sc=1.12)
    def hinten(c):
        mx,my=FIN;sy=my-262*hb;G=Pic(c);[G.fill(ell(mx,my-100*hb,r_,r_),'#FFF6D8',.13) for r_ in(500,400,320)];G.fill(ell(mx,my,236,236),'#FFF6D8',1-hb);wo=.4 if lk>=.7 else -.15;sonne(c,mx,sy,226,t,px=-.75,py=.75,lid=(wo,wo),mouth='zu',brow=12.,strahl=1.)
        if lk>0:                                                 # it comes round from behind, very carefully
            tip=A.welt(t,(56,-336));Z=[(mx-30,sy+70),(mx-230,sy+150),(mx-330,my-40),(mx-400,my+90),(tip[0]+150,tip[1]+50),(tip[0]+52,tip[1]-50),(tip[0]-24,tip[1]-104)];Q=spline(Z,8.);m=max(3,int(lk*len(Q)));Q=Q[:m];F_=Fl(c);R_=[lerp(40,24,i/len(Q)) for i in range(len(Q))];n_=max(2,int(m*.86));F_.group([(tube(Q,R_,False),'#FF6E82')],[(tube(Q[:n_],[5]*n_,False),'#D9385E')]);weg and t<90 and F_.group([(ell(Q[-1][0],Q[-1][1]-12,26,18),SO[0][0])],[(ell(Q[-1][0]-14,Q[-1][1]-4,22,14),SO[0][1])])
        mond(c,mx,my+30*hb,214,t,lid=(.5,.5) if t<34 else (.1,.1),px=-.2 if t<34 else -.8,py=0. if t<34 else .1,mouth='zu' if t<44 else 'o' if t<62 else 'zu',J=.6,cap=.2,brow=0. if t<34 else 8.);c.drawCircle(mx,my+30*hb,215,skia.Paint(AntiAlias=True,Color=col('#141E5A',.36)))
        if hb>0: F_=Fl(c);[F_.group([(z,'#FFD23A') for z in handp((mx+sg*(226+50*(1-hb)),my-10+200*(1-hb)),pi if sg>0 else 0.,'ruhe',2.7,-sg)]) for sg in(-1,1)]
    def go(c):
        KZ(c,1.02+.28*sm(40,70,t),lerp(960,850,sm(40,70,t)),lerp(560,530,sm(40,70,t)));balkon(c,1.,t,h=0.,nacht=.86,hinten=hinten,tint='#5A6AE0',tk=.55);A.draw(c,t,1.,'#5A6AE0',.34,eis=ko)
    return board(go)
# ================================================================== 23  that goes to one's head (0-92)
def e2(t):
    kalt=sm(36,43,t);gl=t<34;zit=t>=48
    def go(c):
        KZ(c,1.+.10*sm(0,30,t)-.10*sm(36,44,t),960,540);G=Fl(c);himmel(G,0.,-900,2900,-900,2200);c.drawRect(skia.Rect.MakeLTRB(-900,-900,2900,2000),G.pt('#1A2A78',.80*(1-sm(6,34,t))));h=skia.Paint();mx=lerp(1180,1900,sm(0,40,t));mond(c,mx,420+20*sin(t*.2),190,t,lid=(.1,.1),px=-.7,mouth='zu' if t<44 else 'o',brow=6. if t<44 else 12.,cap=.2)
        if t<34: q=dict(froh=1,mouth='smile' if t<8 or t>20 else 'zu',px=0.,tilt=.10*sin(t*.2),brow=6+4*sin(t*.4))
        elif t<44: q=dict(lid=(-.7,-.7),pr=.45,mouth='zu',px=0.,brow=22)
        else: q=dict(lid=(-.5,-.5) if t<60 else (1.,1.),pr=.4,mouth='zaehne',ang=-.6,brow=20,hl=(540,300),hr=(1130,300),al=-.5,ar=pi+.5)
        sonne(c,840,540,330,t,blau=kalt,**q)
        if t<34: [G.fill(poly([polar((840+260*sin(i*2.1+.5),560-t*9-i*40+(i*97)%300),a*pi/2+t*.05,(26 if a%1==0 else 9)) for a in(0,.5,1,1.5,2,2.5,3,3.5)]),'#FFFFFF',.9) for i in range(5)]
        if t>=56:                                                # and off it goes
            for i in range(90): R=random.Random(i);v=(t-56-R.uniform(0,18));a=R.uniform(0,2*pi);v>0 and G.fill(ell(840+cos(a)*(330+v*R.uniform(16,40)),540+sin(a)*(330+v*R.uniform(16,40))+v*v*.10,*(2*[R.uniform(5,13)])),'#FFFFFF')
        if 84<=t: c.drawRect(skia.Rect.MakeLTRB(-900,-900,2900,2000),G.pt('#FFFFFF',sm(84,92,t)))
    return board(go)
# ================================================================== 24  in July (0-54)
def schneien(c,t,n=150,s=1.,seed=3,w=1.):
    R=random.Random(seed);G=Pic(c)
    for i in range(n): z=R.uniform(3,10)*s;v=R.uniform(3.5,7.)*(z/6.)**.5;x=(R.uniform(-200,2200)+26*sin(t*.06+i)*w)%2400-200;y=(R.uniform(0,1300)+t*v)%1300-110;G.fill(ell(x,y,z,z),'#FFFFFF')
def e3(t):
    s=sm(0,44,t)
    def hinten(c): sonne(c,560,230,130,t,blau=1.,mouth='zaehne',lid=(1.,1.),ang=-.4,brow=12);mond(c,860,250,96,t,lid=(-.2,-.2),mouth='o',px=-.7,brow=10.,cap=.2)
    def go(c): KZ(c,1.04+.06*sm(0,54,t),1100,560);stadt(c,t,h=0.,schnee=s,hinten=hinten,tint='#C9DCFF',tk=.3*s);schneien(c,t+60);t<8 and c.drawRect(skia.Rect.MakeLTRB(-900,-900,2900,2000),Pic(c).pt('#FFFFFF',1-t/8.))
    return board(go)
# ================================================================== 25  everybody comes out (0-104)
def e4(t):
    X=1400.
    def go(c):
        KZ(c,1.06,960+60*sm(0,104,t),620);gasse(c,1.,X,h=0.,t=t,schnee=1.,tint='#D9E4FF',tk=.5);schneien(c,t,60,.7,5);h=lambda o,p=9.:abs(sin((t+o)*pi/p))
        an(c,330,1012,1.05,dicker,dict(ph=0.,zunge=1.,kopf=-.35-.05*sin(t*.3),zeit=0,lid=.8),t);G=Fl(c);G.group([(blob([(270,506),(330,488+4*sin(t*.3)),(400,506),(430,524),(330,530),(236,524)]),'#FFFFFF')]) if 0 else None
        an(c,680,1006,1.0,dame,dict(ph=0.,zunge=1.,kopf=-.25,schirm=1.),t);G.fill(blob([(540,360),(600,268),(716,204),(860,254),(908,336),(800,300),(716,280),(620,318)]),'#FFFFFF')
        jump=h(0,11.);an(c,1010+30*sin(t*.14),1010-150*jump,1.05,hund,dict(ph=t*.6,platt=0.,froh=1,zunge=1.),t,rot=0) if 0 else (c.save(),c.translate(1060+40*sin(t*.12),1010-170*jump),c.rotate(-16*cos((t%11)*pi/11.)),c.scale(1.05,1.05),hund(c,dict(ph=t*.6,froh=1,zunge=1.),t),c.restore())
        if t>=30:                                                # that's what a wardrobe is for
            u=t-30;x=-700+u*46;y=1050+6*sin(u*.9);c.save();c.translate(x,y);c.rotate(-3+2*sin(u*.7));c.save();c.rotate(90);c.translate(130,0);c.scale(.62,.62);c.translate(0,380);schrank(c,dict(ph=0.),0) if 0 else None;c.restore();G=Fl(c);G.group([(blob([(-330,-90),(300,-90),(350,-60),(372,-20),(300,0),(-330,0)]),'#C9783A')],[(R4(-400,-34,800,60),'#8A4A34'),(R4(-300,-78,270,34),'#D98A44'),(R4(0,-78,270,34),'#D98A44')])
            c.save();c.translate(120,-20);c.scale(.95,.95);G=Fl(c);G.group([(tube([(-40,-70),(60,-110),(150,-74)],[24,20,14]),'#3E6FC0')]);G.group([(blob([(-84,-70),(-80,-190),(-40,-226),(14,-200),(16,-70)]),'#FF9A1A')],[(R4(-120,-240,50,200),'#D9701A')]);G.group([(tube([(-20,-190),(40,-260),(70,-330+20*sin(u))],[16,13,11]),'#FF9A1A')]);G.group([(ell(-26,-262,42,42),'#8A4A3E')],[(R4(-90,-320,50,120),'#5E2E2E')]);G.fill(ell(-4,-268,6,8),TIN);G.group([(blob([(-14,-250,0),(14,-252,0),(8,-228),(-10,-228)]),'#FFFFFF')]);G.group([(blob([(-70,-272),(-56,-316),(0,-316),(18,-276)]),'#2F6E8E')]);c.restore();c.restore();[staubweg(c,x-340-i*60,1050,((u+i*3)%9)/9.,60.) for i in range(3)]
        if t<44: u=t;x=1500+u*22;c.save();c.translate(x,1030);c.rotate(-10*sin(u*.5));c.scale(-1. if (u//9)%2 else 1.,1.);radler(c,dict(ph=0.),t);c.restore();[staubweg(c,x-100-i*40,1036,((u+i*3)%8)/8.,46.) for i in range(3)]
        schneien(c,t+30,70,1.3,9)
    return board(go)
# ================================================================== 26  and she (0-196)
def e5(t):
    s=sm(16,58,t);T=t
    NAH=dict(HALT,hr=(104.,-200.),yaw=.5)
    A=Sie([(0,dict(HALT,hr=(96.,-160.),yaw=.5,px=.7,py=.7,nod=.3,lid=(.3,.3),mouth='traurig',brow=4.,ang=-.3)),(30,dict(HALT,hr=(104.,-170.),yaw=.5,px=.7,py=.4,nod=.1,lid=(-.2,-.2),mouth='o',brow=10.),4,'snap'),(50,dict(HALT,hr=(108.,-196.),yaw=.45,px=.6,py=-.1,lid=(.1,.1),mouth='offen',brow=10.),4,'pop'),(64,dict(HALT,hr=(112.,-206.),yaw=.7,px=.8,lid=(1.,1.),mouth='offen',zunge=.7,brow=6.,head=(10.,-258.)),6,'soft'),(74,dict(HALT,hr=(112.,-206.),yaw=.4,px=-.3,py=-.9,lid=(.0,.0),mouth='zu',brow=10.),3,'snap'),
        (112,dict(HALT,hr=(104.,-196.),yaw=0.,px=0.,py=0.,lid=(.5,.5),mouth='zu',brow=2.),5,'soft'),(126,dict(HALT,hr=(112.,-206.),yaw=.7,px=.8,lid=(1.,1.),mouth='offen',zunge=1.,brow=6.,head=(16.,-256.),tilt=.12),5,'soft'),(142,dict(HALT,hr=(104.,-170.),yaw=0.,px=0.,lid=(-.7,-.7),pr=.4,mouth='zaehne',brow=18.,ang=-.5,hl=(-60.,-300.),kl='flach',al=-.3,bl=-1),2,'snap'),(160,dict(HALT,hr=(70.,-330.),ar=-1.3,yaw=.2,px=.2,py=-.9,nod=-.5,froh=1,lid=(1.,1.),mouth='offen',brow=8.,pel=(0.,-118.),chest=(2.,-186.),head=(0.,-276.),hl=(-60.,-150.),sq=1.05),5,'pop')],x=920.,y=YG-10,sc=1.12)
    ziel=lambda:A.welt(t,(74,-430 if t>=160 else -300))
    def hinten(c):
        if t<76 and t<200 and False: return
        an_=U('soft',74,84,t) if t>=74 else 0.;p=ziel();sx,sy=lerp(-300,430,an_),lerp(0,330,an_);mx,my=lerp(2300,1470,an_),lerp(0,330,an_)
        if an_>0:
            z=sm(160,172,t);w=lambda o:12*sin(t*.35+o);zs=(lerp(sx+70,p[0]-30,z),lerp(sy+260,p[1]-20,z)+w(0));sonne(c,sx,sy,270,t,blau=.18*(1-sm(150,170,t)),px=.8,py=.4,lid=(.2,.2),mouth='leck',zunge=zs,brow=8.);mond(c,mx,my,190,t,lid=(.1,.1),px=-.8,py=.3,mouth='leck',schal=1,cap=.1*sin(t*.2))
            if z>0: G=Fl(c);o=(mx-14,my+86);e=(lerp(o[0],p[0]+40,z),lerp(o[1]+40,p[1]-10,z)+w(2));m_=((o[0]+e[0])/2,(o[1]+e[1])/2+90);G.group([(tube([o,m_,e],[19,17,14]),'#FF8A9E')],[(tube([o,m_,lin2(m_,e,.8)],[3,3,3]),'#D9486A')])
    def go(c):
        z=1.62-.62*sm(74,84,t)+.10*sm(112,150,t);KZ(c,*((z,lerp(980,960,sm(74,84,t)),lerp(730,560,sm(74,84,t))) if not 118<=t<158 else (2.0+.06*sm(118,158,t),975,730)));balkon(c,1.,t,h=0.,schnee=1.,hinten=hinten,tint='#D9E4FF',tk=.5);schneien(c,t,70,.8,5,.6)
        if t>=78: u=U('pop',78,84,t);moewe_sitzt(c,1330,790,t,1.,1.25*max(.01,u),1,-1);an(c,560,790+60*(1-u),.01+.8*u,(lambda c,q,t,S:hund(c,q,t,S)),dict(platt=0.,froh=1,zunge=1.,ph=0.),t) if u>.05 else 0
        q=dict(eis=0.,schnee=s if t<142 else .8);b=sm(142,146,t)*(1-sm(156,162,t));A.draw(c,t,1.,'#D9E4FF' if b<=0 else '+#9CCBFF',.2 if b<=0 else .40*b,**q);schneien(c,t+40,40,1.3,8,.6)
        if t>=176:                                               # and shut
            p=ziel();r_=lerp(1500,0,EASE['soft'](lin(176,192,t)));M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-2000,-2000,4000,4000));M=skia.Op(M,ell(p[0],p[1]+50,max(.1,r_),max(.1,r_)),skia.PathOp.kDifference_PathOp);Pic(c).fill(M,'#F22E4E')
    return board(go)
SZ=[(a1,36),(a2,26),(a3,58),(a4,34),(a5,60),(a6,92),(a7,58),(a8,40),(b1,96),(b2,104),(b3,88),(b4,112),(c1,42),(c2,40),(c3,56),(c4,84),(d1,88),(d2,100),(d3,66),(d4,76),(d5,72),(e1,104),(e2,92),(e3,54),(e4,104),(e5,196)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}lecken_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'lecken.txt','w').write(''.join(f"file 'lecken_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'lecken.txt','-c','copy',OUT+'lecken.mp4'])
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
