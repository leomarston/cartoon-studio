"""neu.py: "Good as new". python3 neu.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/neu.mp4
A car wash. What goes through comes out as good as new. The boss has a date tonight, so his car needs a wash. But he's still sitting in it. But one of them is always too early and the other always too late.
So there's a baby at the wheel. So back again. But not that far"""
from wasch import *
from neun import KZ,NAH,ruckeln,halt,staub,klatsch,eile,glitzer,wackel
def an(c,x,y,s,f,q,t,fx=1): c.save();c.translate(x,y);c.scale(s*fx,s);f(c,q,t=t);c.restore()
SU=dict(ur=1,fa=FA1);DU=dict(ur=1,fa=FD1)
def ring(t,cx,cy,rx,ry,w=.37,n=9,ph=0.):
    """how it flies"""
    P=[(cx+rx*sin((t-i)*w+ph)+rx*.4*sin((t-i)*w*2.3),cy+ry*cos((t-i)*w*1.4+ph)) for i in range(n)];return P[0],P[1:]
def herz(G,x,y,s=1.,cl='#E0506E',a=1.): p=blob([(0,14,0),(-18,-4),(-10,-18),(0,-9,0),(10,-18),(18,-4)]);G.fill(move(p,x,y,0,s),cl,a)
WT=('#5FC0B4','#3F8F8A')
def boss_im(q,t,x=-20.,y=-24.): return lambda c:(c.save(),c.translate(x,y),chef(c,q,t=t),c.restore())
# ================================================================== 1  what it does (0-104)
def a1(t):
    rein=EASE['soft'](lin(10,36,t));raus=EASE['soft'](lin(62,94,t));wk=sm(34,38,t)*(1-sm(60,66,t));X=lerp(0,330,EASE['soft'](lin(24,66,t)))
    B_=Chef([(0,dict(hr=(150.,-150.),ar=.4,kr='griff',px=.9,py=.1,lid=(.3,.3))),(5,dict(hr=(52.,-236.),ar=-1.2,kr='griff',px=.9,py=-.2,lid=(.2,.2),br=1.),4,'pop'),(20,dict(hr=(130.,-190.),ar=-.2,kr='zeig',px=.9,lid=(.3,.3)),5,'soft'),(64,dict(hl=(-60.,-90.),hr=(-40.,-86.),px=.9,lid=(.5,.5),pel=(-6.,-96.)),6,'soft')],x=1240.,y=GY+110,sc=1.15,face=1)
    # one leans on the other. that's how they stand
    S_=Sag([(0,dict(pel=(-20.,-124.),chest=(24.,-258.),head=(60.,-340.),nei=.5,hr=(150.,-232.),ar=1.2,kr='ruhe',br=-1.,hl=(-60.,-110.),px=.9,py=.1,lid=(.55,.55),fl=(-50.,0.,0.),fr=(6.,0.,-.2))),(66,dict(pel=(-20.,-124.),chest=(14.,-264.),head=(44.,-348.),nei=.4,hr=(158.,-228.),ar=1.2,kr='ruhe',br=-1.,hl=(-60.,-110.),px=.9,py=.3,lid=(.1,.1),brow=6.,fl=(-50.,0.,0.),fr=(6.,0.,-.2),mund='o'),4,'snap')],x=760.,y=GY+130,sc=1.05,face=1)
    D_=Dime([(0,dict(px=.9,py=.0,lid=(.2,.2),hl=(-10.,-70.),hr=(30.,-74.),al=-.2,ar=-2.8,bl=-1.,br=1.)),(40,dict(px=.9,py=-.1,lid=(0.,0.),hl=(-10.,-70.),hr=(30.,-74.),al=-.2,ar=-2.8,bl=-1.,br=1.,head=(58.,-154.)),4,'snap'),(70,dict(px=.9,py=.1,lid=(-.1,-.1),pr=1.2,mund='offen',hl=(-10.,-70.),hr=(30.,-74.),al=-.2,ar=-2.8,bl=-1.,br=1.,brow=8.),3,'pop')],x=924.,y=GY+134,sc=1.05,face=1)
    def drauf(c):
        if t<64: auto(c,lerp(310,960,rein),GY+4+(2*sin(t*1.7)),1.,0.,t,ph=rein*12)
        else: auto(c,lerp(960,1560,raus),GY+4,1.,1.,t,ph=raus*12,fa=WT)
    def go(c):
        sh=ruckeln(t,38,s=5.);NAH(c,t,[(76,104,1.42,1330-X,690)],.90+.06*sm(24,66,t),1010+sh[0],560+sh[1]);platz(c,X,t,.02,laufen=max(0,t-6)*.35,a=lerp(0.,1.,EASE['pop'](lin(46,60,t))),heb=lerp(-.0,1.,EASE['pop'](lin(3,8,t))),schaum=wk,wackel=wk,wind=wk*.5+math.exp(-max(0,t-64)*.1)*(t>=64),drauf=drauf);c.translate(-X,0);S_.draw(c,t);D_.draw(c,t);B_.draw(c,t);glitzer(c,1500,GY-170,t-82,50.);glitzer(c,1700,GY-120,t-88,40.)
    return board(go)
# ================================================================== 2  tonight (0-92)
def a2(t):
    X=1000;p,sp=ring(t,1700-1000+20,GY-330,60,34)
    B_=Chef([(0,dict(px=.3,py=.2,lid=(.45,.45),hr=(56.,-90.),hl=(60.,-90.))),(8,dict(px=.2,py=.9,kn=.16,lid=(.3,.3),hr=(84.,-150.),ar=-.6,kr='griff',hl=(60.,-90.)),5,'soft'),(24,dict(px=.3,py=.9,kn=.10,lid=(.55,.55),unten=.35,hr=(92.,-160.),ar=-.6,kr='griff',hl=(40.,-140.),al=2.6,kl='flach',mund='zu',brow=3.),5,'soft'),(44,dict(px=.9,py=-.3,kn=-.12,lid=(.2,.2),hr=(140.,-200.),ar=-.3,kr='zeig',hl=(60.,-90.)),4,'pop'),(60,lambda t:dict(px=.8,py=.0,lid=(.4,.4),hr=(70.+14*sin(t*1.1),-196.),ar=2.6,kr='griff',br=-1.,hl=(60.,-90.),bart=2*sin(t*1.1)),4,'soft'),(76,lambda t:dict(px=.8,py=.0,lid=(.4,.4),hr=(-40.,-86.),hl=(-60.,-90.),pel=(0.,-92.-3*abs(sin(t*.35))),fl=(22*cos(t*.35),-max(0,12*sin(t*.35)),0.),fr=(-22*cos(t*.35),-max(0,-12*sin(t*.35)),0.)),4,'soft')],x=lambda t:1060.-X+660*0+0.-420*sm(76,96,t)+0,y=GY+104,sc=1.3,face=lambda t:1 if t<76 else -1)
    S_=Sag([(0,dict(px=-.6,py=.2,lid=(.5,.5),nei=.45,hl=(-60.,-120.),hr=(40.,-126.))),(26,dict(chest=(-24.,-262.),head=(-16.,-346.),px=-.8,py=.4,lid=(.4,.4),nei=.55,hl=(-60.,-120.),hr=(40.,-126.)),5,'soft'),(52,dict(px=.9,py=-.2,lid=(.3,.3),nei=.1,rus=.1,hl=(-60.,-120.),hr=(40.,-126.)),7,'soft'),(66,dict(px=.9,py=-.4,lid=(.2,.2),nei=-.1,rus=.0,hl=(-60.,-120.),hr=(40.,-126.)),4,'soft'),(80,dict(px=.7,py=.1,lid=(.6,.6),nei=.35,hl=(-60.,-120.),hr=(40.,-126.),mund='traurig'),5,'soft')],x=560.,y=GY+112,sc=1.12)
    D_=Dime([(0,dict(px=-.9,py=.2,lid=(.2,.2),hl=(-20.,-60.),hr=(50.,-64.))),(14,dict(px=-.9,py=.4,lid=(.1,.1),nei=-.06,head=(44.,-160.),mund='grins',hl=(-20.,-60.),hr=(50.,-64.)),4,'soft'),(30,dict(px=-.4,py=-.4,lid=(.2,.2),mund='zaehne',w=.4,hl=(10.,-150.),hr=(44.,-150.),al=.1,ar=pi-.1,kl='flach',kr='flach',bl=1.,br=-1.),4,'pop'),(46,dict(px=.2,py=.0,lid=(.1,.1),mund='zu',hl=(-20.,-60.),hr=(50.,-64.)),4,'snap')],x=930.,y=GY+118,sc=1.15,face=-1) if 0 else None
    def go(c):
        NAH(c,t,[(0,44,2.0,200+60,650)],1.36,560,660);platz(c,X-0,t,.06,a=1.,heb=1.,laufen=0.);S_.draw(c,t)
        def vor(G,q,w):
            if w=='vorn' and 8<=t<44: bild(G,q['hr'][0]+34,q['hr'][1]-28,.72,.08)
            if w=='vorn' and 60<=t<76: G.group([(rrect(q['hr'][0]-6,q['hr'][1]-14,44,10,3),'#3E3A46')],lw=2.2);[G.line([(q['hr'][0]+k*6,q['hr'][1]-6),(q['hr'][0]+k*6,q['hr'][1]+2)],2.2,sm=False) for k in range(6)]
        an(c,860,GY+120,1.15,dime,dict(Dq(t)),t,-1);B_.draw(c,t,vor=vor);G=Pi(c)
        for i in range(3): u=((t-22+i*8)%24)/24.;26<=t<46 and herz(G,330+i*16+10*sin(t*.3+i),620-u*120,.7+.5*u,a=1-u*.6)
        fliege(c,*p,t,1.2,sp)
        if 66<=t<76: z=EASE['snap'](lin(66,69,t))*(1-EASE['soft'](lin(70,75,t)));k=S_.at(t)['head'];o=(560+(k[0]+146)*1.12,GY+112+(k[1]-6)*1.12);e=(o[0]+190*z,o[1]-70*z);G.group([(tube([o,((o[0]+e[0])/2,(o[1]+e[1])/2-14),e],[7,7,9]),'#E87A86')],lw=2.6)
    return board(go)
_D2=Dime([(0,dict(px=.9,py=.2,lid=(.2,.2),hl=(-20.,-60.),hr=(50.,-64.))),(14,dict(px=.9,py=.4,lid=(.1,.1),nei=.10,head=(66.,-158.),mund='grins',hl=(-20.,-60.),hr=(50.,-64.)),4,'soft'),(28,dict(px=.0,py=-.4,lid=(.2,.2),mund='zaehne',w=.4,hl=(20.,-150.),hr=(66.,-150.),al=.1,ar=pi-.1,kl='flach',kr='flach'),4,'pop'),(46,dict(px=-.6,py=-.2,lid=(.1,.1),mund='zu',hl=(-20.,-60.),hr=(50.,-64.)),4,'snap'),(66,dict(px=.7,py=.1,lid=(.1,.1),mund='grins',hl=(-20.,-60.),hr=(50.,-64.)),4,'soft')])
def Dq(t): return {a:b for a,b in _D2.pre(t).items() if a[0]!='_'}
# ================================================================== 3  does that work with everything (0-112)
def griebsch(G,x,y,a=0.,s=1.): G.group([(move(blob([(-16,-26,0),(16,-26,0),(6,-4),(16,22,0),(-16,22,0),(-6,-4)]),x,y,a,s),'#EFE0B0')],lw=2.6);G.line([rot((x,y-26*s),a,(x,y)),rot((x+6*s,y-42*s),a,(x,y))],3.4);[G.fill(ell(*rot((x+u*s,y+2*s),a,(x,y)),2.4,4),'#6B4238') for u in(-3,4)]
def apfel(G,x,y,s=1.,a=0.,biss=0): G.group([(move(blob([(0,-22),(20,-28),(32,-6),(20,26),(0,24),(-20,26),(-32,-6),(-20,-28)]),x,y,a,s),'#D8523E')],[(move(blob([(-40,-40),(-10,-40),(-16,0),(-6,40),(-40,40)]),x,y,a,s),'#A83E3A')]+([(ell(x+30*s,y-4*s,16*s,18*s),'#F6EDD6')] if biss else []));G.line([rot((x,y-22*s),a,(x,y)),rot((x+6*s,y-42*s),a,(x,y))],3.6);G.group([(move(blob([(6,-38,0),(24,-50),(40,-40,0),(22,-32)]),x,y,a,s),'#6FA06A')],lw=2.2)
def stiefel(G,x,y,s=1.,a=0.,neu=0):
    cl,cd=('#C98A4A','#96603A') if neu else ('#8E8270','#665C50');G.group([(move(blob([(-28,-90,0),(22,-90,0),(22,-36),(66,-22),(72,0,0),(-28,0,0)]),x,y,a,s),cl)],[(move(R4(-40,-10,130,14),x,y,a,s),'#3E3A46' if neu else '#5A5248'),(move(R4(-40,-96,24,100),x,y,a,s),cd),(move(R4(-40,-94,80,12),x,y,a,s),cd)]);not neu and G.group([(ell(*rot((x+52*s,y-14*s),a,(x,y)),13*s,9*s),'#3A2A2E')],lw=1.);neu and [G.line([rot((x+2*s,y+v*s),a,(x,y)),rot((x+22*s,y+(v+4)*s),a,(x,y))],3.,'#F6EDD6',sm=False) for v in(-70,-54,-38)]
def knochen(G,x,y,s=1.,a=0.): G.group([(move(rrect(-44,-9,88,18,8),x,y,a,s),'#F1E6CC')]+[(ell(*rot((x+u*s,y+v*s),a,(x,y)),14*s,13*s),'#F1E6CC') for u in(-46,46) for v in(-10,10)],[(move(R4(-70,4,140,20),x,y,a,s),'#CDBE9E')])
def b1(t):
    i,T,L=(0,t,46) if t<46 else (1,t-46,32) if t<78 else (2,t-78,38);wu=6;rs=(22,15,13)[i];f=[griebsch,stiefel,knochen][i];wk=sm(wu+5,wu+8,T)*(1-sm(rs-2,rs+1,T))
    D_=Dime([[(0,dict(px=.9,py=.0,hr=(-40.,-200.),ar=-2.2,kr='griff',br=1.,mund='grins',w=.4,nei=-.15,head=(30.,-156.),fl=(-40.,0.,0.),fr=(30.,-20.,-.4))),(4,dict(px=.9,py=.1,hr=(140.,-150.),ar=.2,kr='offen',br=-1.,mund='grins',w=.3,nei=.2,head=(76.,-144.),fl=(-50.,-10.,.6),fr=(30.,0.,0.)),2,'snap')],[(0,dict(px=.9,py=.0,hr=(140.,-150.),ar=.2,kr='offen',br=-1.,mund='zaehne',nei=.2,head=(76.,-144.),fl=(-50.,-10.,.6),fr=(30.,0.,0.)))],[(0,dict(px=.9,py=.0,hr=(140.,-150.),ar=.2,kr='offen',br=-1.,mund='zaehne',nei=.2,head=(76.,-144.),fl=(-50.,-10.,.6),fr=(30.,0.,0.)))]][i],x=250.,y=GY+110,sc=1.12)
    P2=[dict(px=-.9,py=.4,lid=(-.1,-.1),mund='offen',brow=8.,hl=(-30.,-140.),hr=(100.,-120.),al=-1.8,ar=-.4,kl='offen',kr='offen'),dict(px=-.9,py=.2,lid=(-.1,-.1),mund='zaehne',brow=6.,hl=(10.,-90.),hr=(60.,-90.),kl='faust',kr='faust'),dict(px=-.9,py=.1,lid=(-.1,-.1),pr=.6,mund='o',brow=14.,hl=(-30.,-60.),hr=(60.,-60.))][i]
    E_=Dime([(0,dict(P2,mund='zu',brow=0.,px=-.9,lid=(.1,.1)))]+[(rs+3,P2,3,'pop')]+([(rs+13,dict(px=.2,py=.3,lid=(1.,1.),mund='zaehne',hr=(76.,-128.),ar=-.6,kr='griff',hl=(-20.,-60.)),3,'snap'),(rs+18,lambda t:dict(px=.3,py=.0,lid=(.3,.3),mund='zaehne' if (t//3)%2 else 'zu',hr=(76.,-120.),ar=-.6,kr='griff',hl=(-20.,-60.)),2)] if i==0 else [(rs+9,dict(px=-.2,py=.9,kn=.2,lid=(.2,.2),mund='grins',hr=(20.,-74.),hl=(-20.,-80.),fr=(50.,-34.,-.5)),3,'pop')] if i==1 else [(rs+16,dict(px=.9,py=.1,lid=(-.1,-.1),pr=.6,mund='o',brow=14.,hl=(-30.,-60.),hr=(60.,-60.)),4,'soft')]),x=1700.,y=GY+118,sc=1.15)
    S_=Sag([(0,dict(px=-.8,py=.2,lid=(.55,.55),nei=.5,pel=(-14.,-126.),chest=(-30.,-262.),head=(-18.,-346.),hr=(20.,-190.),hl=(-10.,-196.),al=.2,ar=pi-.2,kl='flach',kr='flach',bl=1.,br=-1.)),(rs+6,dict(px=-.8,py=.4,lid=((.35,.35),(.3,.3),(.0,.0))[i],nei=.55,brow=(0.,0.,8.)[i],pel=(-14.,-126.),chest=(-30.,-262.),head=(-18.,-346.),hr=(20.,-190.),hl=(-10.,-196.),al=.2,ar=pi-.2,kl='flach',kr='flach',bl=1.,br=-1.,mund='zu' if i<2 else 'o'),7,'soft')],x=1960.,y=GY+112,sc=1.08)
    links=T<rs-2
    def go(c):
        G=Pi(c)
        if links:
            X=-160;KZ(c,1.16+.02*T/10,900,640);u=lin(3,wu,T) if i==0 else 1.;bx=lerp(410,560,u) if i==0 and T<wu else 560+min(T-(wu if i==0 else 0),30)*22;by=(GY-40-170*sin(pi*u)*(1-0)) if i==0 and 3<=T<wu else GY-22-(0 if i else 0)
            def drauf(c): (T>=3 or i>0) and bx<800 and f(Pi(c,3.2),bx,by+(16 if i==1 else 0),1.25,(T*.5 if i==0 and T<wu else 0.))
            platz(c,X,t,.10+.02*i,laufen=t*.35,a=lerp(0.,1.,EASE['pop'](lin(rs-8,rs-2,T))),heb=1.,schaum=wk,wackel=wk*.8,wind=wk*.4,drauf=drauf);c.translate(-X,0);D_.draw(c,T);T<4 and i==0 and griebsch(Pi(c,3.2),*D_.welt(T,add(D_.at(T)['hr'],(10,-18))),1.1,T*.3)
        else:
            X=980;KZ(c,1.36,860,660);d=T-rs+2;bx=1250+min(d,16)*19-max(0,d-16)*0
            if i==2: bx=1270+d*9.
            def drauf(c):
                g=Pi(c,3.2);hoch=i==0 and d>=13
                if i==0 and not hoch: apfel(g,bx,GY-34,1.2,bx*.03)
                if i==1 and d<12: stiefel(g,bx,GY-6,1.25,0,1)
                if i==2: saurierchen(c,bx,GY+2,.78,t,1,1,.8)
            platz(c,X,t,.10+.02*i,laufen=t*.35,a=1.,heb=1.,wind=.8*math.exp(-d*.12),drauf=drauf);c.translate(-X,0);S_.draw(c,T)
            def vor(G,q,w):
                if w=='vorn' and i==0 and T>=rs+13: apfel(G,q['hr'][0]+16,q['hr'][1]-14,.95,.1,1 if T>=rs+18 else 0)
                if w=='vorn' and i==1 and T>=rs+10: stiefel(G,q['fr'][0]-4,q['fr'][1]+4,.92,q['fr'][2],1)
            E_.draw(c,T,vor=vor);glitzer(c,bx+20,GY-60,d-3,40.) if i<2 else None
            if i==2: p,sp=ring(t,2130,GY-330,46,30);fliege(c,*p,t,1.2,sp)
    return board(go)
# ================================================================== 4  him (0-72)
def FL(G,q,w): w=='mitte' and G.group([(poly([(q['pel'][0]+36,q['pel'][1]-62),(q['pel'][0]+14,q['pel'][1]-76),(q['pel'][0]+16,q['pel'][1]-50)]),'#D8523E'),(poly([(q['pel'][0]+36,q['pel'][1]-62),(q['pel'][0]+58,q['pel'][1]-74),(q['pel'][0]+56,q['pel'][1]-48)]),'#D8523E'),(ell(q['pel'][0]+36,q['pel'][1]-62,6,6),'#A83E3A')],lw=2.4)          # his bow tie
def b2(t):
    X=-560;fx=lerp(-420,330,EASE['out'](lin(0,26,t)))+0;ruck_=3*sin(t*1.9)*(t<44)
    schl=EASE['soft'](lin(50,58,t))
    q=dict(px=.9,py=.0,lid=(.35,.35),hl=(96.,-120.),hr=(100.,-126.),kl='griff',kr='griff') if t<28 else dict(px=.6,py=.1,lid=(.3,.3),hl=(96.,-120.),hr=(70.,-220.),ar=-1.3,kr='zeig',kn=-.08) if t<42 else dict(px=.6,py=.4,lid=(lerp(.4,1.,sm(44,54,t)),)*2,hl=(96.,-120.),hr=(100.,-126.),kl='griff',kr='griff',kn=.42*schl+.02*sin(t*.12),head=(58.+14*schl,-196.+26*schl))
    def go(c):
        NAH(c,t,[(46,72,2.5,330+560-10,700)],1.22,760+0*t,640)
        def drauf(c):
            auto(c,fx,GY+4+ruck_*.5,1.05,0.,t,ph=fx*.02,fahrer=boss_im(dict(q),t) if 0 else (lambda c:(c.save(),c.translate(-20,-24),chef(c,q,t=t,vor=FL),c.restore())),rauch=t<46);t>=0 and strauss(Pi(c,3.),fx-160,GY-136,-.3,.9)
        platz(c,X,t,.30,laufen=0.,a=0.,heb=0.,drauf=drauf);c.translate(-X,0);G=Pi(c)
        for i in range(3): u=((t-56+i*8)%26)/26.;t>=56 and G.group([(ell(400+u*40+8*sin(t*.3+i),GY-190-u*90,5+9*u,5+9*u),'#FFFFFF')],lw=2.2)
    return board(go)
# ================================================================== 5  one's too late, and one's too early (0-78)
def b3(t):
    X=980-(1480-HX);zu=EASE['in'](lin(52,55,t))
    S_=Sag([(0,dict(px=-.95,py=.1,lid=(.55,.55),nei=.35,chest=(-6.,-262.),head=(18.,-346.),hr=(50.,-120.))),(14,dict(px=-.95,py=.1,lid=(.25,.25),nei=.3,chest=(-6.,-262.),head=(18.,-346.),hr=(50.,-120.),brow=4.),9,'soft'),(26,dict(px=-.95,py=.1,lid=(.1,.1),nei=.2,chest=(-10.,-264.),head=(10.,-350.),hr=(76.,-200.),ar=-1.,kr='ruhe',br=-1.,brow=8.,mund='zu'),14,'soft'),(44,dict(px=-.95,py=.1,lid=(.0,.0),nei=.1,chest=(-10.,-264.),head=(10.,-350.),hr=(84.,-300.),ar=-1.4,kr='zeig',br=-1.,brow=10.,mund='o'),22,'soft'),(68,dict(px=-.95,py=.1,lid=(.0,.0),nei=.1,chest=(-10.,-264.),head=(10.,-350.),hr=(84.,-360.),ar=-1.5,kr='zeig',br=-1.,brow=12.,mund='offen'),4,'pop')],x=1800.-(1480-HX),y=GY+110,sc=1.12)
    D_=Dime([(0,dict(px=.9,py=-.2,lid=(.1,.1),mund='grins',hl=(10.,-90.),hr=(60.,-90.),kl='faust',kr='faust',al=.4,ar=2.6)),(24,lambda t:dict(px=.9,py=-.3,lid=(.1,.1),mund='zaehne',w=.4,hl=(36.+16*sin(t*1.9),-100.),hr=(52.-16*sin(t*1.9),-96.),kl='flach',kr='flach',al=.4,ar=2.6),3,'snap'),(40,dict(pel=(6.,-80.),nei=-.1,head=(60.,-176.),px=.9,py=-.7,lid=(-.05,-.05),mund='zaehne',w=.4,hl=(112.,-236.),hr=(126.,-230.),al=-.4,ar=-.4,kl='griff',kr='griff',fl=(-20.,-20.,.6),fr=(26.,-20.,.6)),3,'snap'),(52,dict(pel=(-90.,-60.),nei=-.5,head=(-40.,-140.),px=.9,py=.0,lid=(1.,1.),mund='schrei',w=.4,hl=(-10.,-150.),hr=(4.,-146.),al=-.4,ar=-.4,kl='griff',kr='griff',fl=(-20.,-50.,-.6),fr=(26.,-60.,-.8)),3,'snap'),(66,dict(px=.9,py=.0,lid=(.1,.1),mund='grins',hl=(-40.,-90.),hr=(50.,-90.),kl='faust',kr='faust',al=2.6,ar=.4,bl=-1.,br=1.),5,'pop')],x=1610.-(1480-HX),y=GY+116,sc=1.18,face=-1)
    def go(c):
        sh=ruckeln(t,55,s=12.);NAH(c,t,[(8,24,2.6,1695-X,560),(24,38,2.6,1425-X,810),(56,66,2.6,1715-X,560)],1.38,740+sh[0],650+sh[1]);platz(c,X,t,.33,laufen=max(0,t-54)*.4,a=0.,heb=lerp(-.0,1.,zu),wackel=.6*(t>62));c.translate(-X,0);S_.draw(c,t);D_.draw(c,t);p,sp=ring(t,1960-(1480-HX),GY-330,50,30);fliege(c,*p,t,1.2,sp)
    return board(go)
# ================================================================== 6  good as new (0-96)
def c1(t):
    if t<34:
        rein=EASE['in'](lin(0,14,t));wk=sm(12,16,t)
        def drauf(c): t<16 and (auto(c,lerp(330,1000,rein),GY+4,1.05,0.,t,ph=rein*12,rauch=False,fahrer=lambda c:(c.save(),c.translate(-20,-24),chef(c,dict(lid=(1.,1.),kn=.42,head=(72.,-170.),hl=(96.,-120.),hr=(100.,-126.),kl='griff',kr='griff'),t=t,vor=FL),c.restore())),strauss(Pi(c,3.),lerp(330,1000,rein)-160,GY-136,-.3,.9))
        return board(lambda c:(KZ(c,1.06+.10*sm(12,34,t),960,590-50*sm(14,34,t)),platz(c,60,t,.35,laufen=t*.6,a=lerp(0.,1.,EASE['pop'](lin(20,30,t)))+.03*sin(t*2.4)*(t>28),heb=1.,schaum=1.1*wk,wackel=1.4*wk,wind=wk*.7,drauf=drauf)))
    T=t-34;raus=EASE['soft'](lin(0,20,T));pop=EASE['pop'](lin(26,31,T));X=1000
    S_=Sag([(0,dict(px=-.9,py=.2,lid=(.3,.3),nei=.35,hr=(84.,-340.),ar=-1.5,kr='zeig',br=-1.)),(32,dict(px=-.95,py=.5,lid=(-.1,-.1),pr=.6,nei=.7,rus=.6,rl=1.05,hr=(60.,-110.),hl=(-70.,-116.),brow=14.,mund='o',chest=(-20.,-262.),head=(-10.,-346.)),4,'snap')],x=2050.,y=GY+108,sc=1.10)
    D_=Dime([(0,dict(px=-.9,py=.2,lid=(.1,.1),mund='zaehne',w=.3,hl=(-40.,-90.),hr=(50.,-90.),kl='faust',kr='faust',al=2.6,ar=.4,bl=-1.,br=1.)),(18,dict(px=-.9,py=.1,lid=(.1,.1),mund='zu',hl=(-40.,-60.),hr=(50.,-60.)),3,'snap'),(31,dict(px=-.95,py=.1,lid=(-.2,-.2),pr=.45,mund='schrei',J=1.2,brow=16.,hl=(-60.,-190.),hr=(80.,-190.),kl='offen',kr='offen',al=-2.,ar=-1.,nei=-.2,head=(40.,-166.)),2,'snap')],x=1850.,y=GY+116,sc=1.15)
    cx=lerp(1000,1490,raus)
    def wer_(c):
        g=Pi(c,3.2);b=-24+110*(1-pop)
        if pop<=0: return
        c.save();c.clipRect(skia.Rect.MakeLTRB(-200,-500,200,-108));c.translate(-10,b-40);baby(c,dict(px=(.0 if T<44 else -.8 if T<50 else .9),py=.1,lid=(1.,1.) if T%22 in(12,13) else (0.,0.),hr=(70.,-110.),hl=(60.,-100.),kl='flach',kr='flach'),t,1.25);c.restore();sc=1 if T>40 else 0
        g.group([(ell(56,-146+b+24,17,15),'#F7B7C8')],lw=2.6);g.group([(ell(72,-146+b+24,7,10),'#D8527A')],lw=2.4)
    def drauf(c): auto(c,cx,GY+4,1.05,1.,t,ph=raus*10,fahrer=wer_);strauss(Pi(c,3.),cx-160,GY-136,-.3,.9);pop<=0 and T>8 and (lambda g:(g.group([(move(blob([(-28,-26,0),(-24,-52),(6,-62),(30,-50),(36,-34,0)]),cx+30,GY-86,.1),'#8C3F4A')]),g.group([(ell(cx+26,GY-150,9,8),'#F2B93B')],lw=2.8)))(Pi(c,3.2))
    def go(c): NAH(c,t,[(60,82,2.9,cx-X+20,680)],1.20,760,640);platz(c,X,t,.38,laufen=T*.35 if T<22 else 22*.35,a=1.,heb=1.,wind=math.exp(-T*.1),drauf=drauf);c.translate(-X,0);S_.draw(c,T);D_.draw(c,T);T<24 and glitzer(c,cx+100,GY-150,T-10,50.)
    return board(go)
# ================================================================== 7  and she's early (0-60)
def c3(t):
    X=1560;wx_=EASE['soft'](lin(0,22,t));L_=Chef([(0,lambda t:dict(dame=1,px=.6,lid=(.35,.35),pel=(0.,-92.-3*abs(sin(t*.4))),fl=(24*cos(t*.4),-max(0,12*sin(t*.4)),0.),fr=(-24*cos(t*.4),-max(0,-12*sin(t*.4)),0.),hl=(40.,-90.),hr=(70.,-130.),ar=-.4,kr='griff')),(24,dict(dame=1,pel=(0.,-120.),head=(56.,-196.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.4,.4),px=.3,hl=(60.,-96.),hr=(66.,-100.),al=1.2,ar=1.2),6,'soft'),(36,dict(dame=1,pel=(0.,-120.),head=(62.,-190.),kn=.14,fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.35,.35),px=.4,py=.9,hl=(60.,-96.),hr=(74.,-160.),ar=-1.,br=-1.),5,'soft'),(50,dict(dame=1,pel=(0.,-120.),head=(54.,-198.),kn=-.06,fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.6,.6),px=.8,py=.0,hl=(60.,-96.),hr=(66.,-100.),al=1.2,ar=1.2,mund='zu'),5,'soft')],x=lambda t:lerp(2620,2080,EASE['soft'](lin(0,22,t))),y=GY+14,sc=1.18,face=lambda t:-1 if t<23 else 1)
    def go(c):
        KZ(c,1.62,2100-X,650);platz(c,X,t,.45,a=1.,heb=1.);c.translate(-X,0)
        def vor(G,q,w):
            if w=='vorn': h=q['hl'] if t>=24 else q['hr'];x,y=(h[0]-6,h[1]+30) if t<24 else (-60,-96);G.group([(blob([(x-30,y,0),(x+30,y,0),(x+36,y+40),(x-36,y+40)]),'#D8527A')],[(R4(x-40,y+20,34,40),'#A83E62')]);G.line([(x-20,y),(x,y-30),(x+20,y)],4.)
            if w=='vorn' and 34<=t<50: h=q['hr'];G.group([(ell(h[0]-2,h[1]+14,11,11),'#F2B93B')],lw=2.4);G.line([(h[0]-2,h[1]+14),(h[0]-2,h[1]+7)],2.)
        L_.draw(c,t,vor=vor)
        if 0<t: p,sp=ring(t,2230,GY-330,60,34);fliege(c,*p,t,1.,sp)
    return board(go)
# ================================================================== 8  what does one do with it (0-66)
def c2(t):
    X=1000;we=(12<=t<44);q=lambda t:dict(px=.6,py=-.2)
    # it holds on to the longest thing there is
    zieh=6*sin(t*.9);S_=Sag([(0,lambda t:dict(chest=(34.,-236.),head=(84.,-306.),nei=.95,rus=.4,px=.8,py=.8,lid=(.2,.2),hl=(120.,-150.),hr=(140.,-150.),al=.1,ar=.1,kl='flach',kr='flach',br=-1.)),(8,lambda t:dict(chest=(-6.+4*sin(t*.9),-254.),head=(30.+6*sin(t*.9),-334.),nei=1.0+.05*sin(t*.9),rus=.5,rl=1.15+.06*sin(t*.9),px=.6,py=.9,lid=(-.05,-.05),pr=.7,brow=10.,mund='traurig',hl=(-70.,-200.),hr=(70.,-150.),kl='offen',kr='offen',al=-2.,ar=-.6),3,'snap')],x=1340.,y=GY+110,sc=1.15)
    G_=[(12,dict(mund='schrei',lid=(1.,1.),hl=(-20.,-190.),hr=(96.,-190.),kl='offen',kr='offen',al=-2.,ar=-1.,ohr=-.4)),(20,dict(kn=.6,mund='zaehne',lid=(-.2,-.1),px=-.9,hl=(60.,-186.),hr=(110.,-170.),kl='zeig',kr='zeig',al=.2,ar=2.8)),(28,dict(kn=-.5,mund='o',lid=(-.2,-.2),pr=.4,brow=16.,hl=(-10.,-170.),hr=(80.,-176.),kl='flach',kr='flach',al=-1.4,ar=-1.4)),(38,dict(mund='schmoll',lid=(.4,.4),px=.6,hl=(-20.,-60.),hr=(50.,-60.)))]
    D_=Dime([(0,dict(px=.9,py=-.1,lid=(0.,0.),mund='o',brow=8.,hl=(-20.,-60.),hr=(50.,-60.)))]+[(a,p,3,'snap') for a,p in G_]+[(48,dict(px=.9,py=-.5,lid=(-.1,-.1),mund='zaehne',brow=10.,hl=(20.,-100.),hr=(60.,-100.),kl='faust',kr='faust'),3,'snap'),(56,dict(px=-.8,py=-.2,lid=(-.05,-.05),mund='offen',brow=8.,hr=(-90.,-160.),ar=pi+.2,kr='zeig',br=1.,hl=(-20.,-60.)),3,'pop')],x=1860.,y=GY+116,sc=1.15,face=-1)
    def go(c):
        NAH(c,t,[(20,38,2.4,1800-X,760)],1.44,1600-X,650);platz(c,X,t,.47,a=1.,heb=1.);c.translate(-X,0);S_.draw(c,t);b=S_.at(t);N_=b['nei'];tip=(1340+(b['head'][0]+150*b['rl']*.92*cos(N_+.25))*1.15,GY+110+(b['head'][1]+150*b['rl']*.92*sin(N_+.25))*1.15);G=Pi(c,3.2)
        bx,by=1590+(4*sin(t*.9) if t>=8 else 0),GY+104;wein=1. if we or t<12 else 0.
        c.save();c.translate(bx,by);c.scale(-1,1);baby(c,dict(px=.8,py=-.3,lid=(1.,1.) if we else (0.,0.),mund='offen' if we else 'zu',J=1.3+.3*sin(t*1.4),brow=6. if we else 0.,hr=(76.,-150.),hl=(70.,-146.),ar=-.3,al=-.3,kl='griff',kr='griff',sq=1.+.04*sin(t*1.4)*we,hy=10.),t,1.25);c.restore()
        if we: [G.line([(bx-70+u*30,by-150),(bx-100+u*60-((t*3)%20)*(1 if u<1 else -1),by-210),(bx-150+u*140-((t*4)%26)*(1 if u<1 else -1),by-150)],7.,'#A9DCE8',(.6,.2)) for u in(0,2)]
        D_.draw(c,t)
    return board(go)
# ================================================================== 9  so, back (0-78)
def b4(t):
    X=800;ab=t>=26;reisst=EASE['snap'](lin(24,27,t));zug=EASE['in'](lin(40,56,t));fx=1500-0*t-(max(0,t-26)*7+zug*420)
    D_=Dime([(0,dict(px=.9,py=-.2,lid=(.0,.0),mund='zaehne',w=.5,hl=(20.,-160.),hr=(100.,-226.),ar=-.6,kr='griff',al=-.8)),(10,dict(pel=(-6.,-66.),nei=-.1,head=(40.,-160.),px=.9,py=-.3,lid=(.0,.0),mund='zaehne',w=.6,hl=(66.,-226.),hr=(74.,-220.),ar=-.6,al=-.6,kl='griff',kr='griff'),4,'soft'),(24,dict(pel=(60.,-58.),nei=.6,head=(130.,-110.),px=.9,py=.1,lid=(1.,1.),mund='schrei',hl=(100.,-150.),hr=(110.,-146.),ar=.4,al=.4,kl='griff',kr='griff',fl=(-60.,-10.,.6),fr=(50.,0.,0.)),2,'snap'),(31,dict(px=.7,py=.1,lid=(-.2,-.2),pr=.45,mund='o',brow=16.,hl=(-20.,-60.),hr=(118.,-110.),ar=-1.3,kr='griff'),4,'pop'),(46,dict(px=.9,py=-.4,lid=(-.2,-.2),pr=.5,mund='schrei',brow=16.,hl=(-60.,-190.),hr=(118.,-110.),ar=-1.3,kr='griff',al=-2.,kl='offen'),3,'snap'),(58,dict(kugel=1.),1)],x=lambda t:1180.+0-(0 if t<58 else 0)+20*sm(58,66,t),y=lambda t:GY+116-(260*sin(pi*lin(58,72,t)) if t>=58 else 0),sc=1.15)
    bx=lambda t:1590.-max(0,t-26)*7-zug*430
    def go(c):
        sh=ruckeln(t,26,s=14.);NAH(c,t,[(30,42,2.7,1240-X,780)],1.22,760+sh[0],640+sh[1])
        def drauf(c): auto(c,bx(t),GY+4,1.05,1.,t,ph=-max(0,t-26)*.2,fahrer=lambda c:(c.save(),c.clipRect(skia.Rect.MakeLTRB(-300,-500,260,-108)),c.translate(-10,-64),baby(c,dict(px=.9 if t<44 else .6,py=.1,lid=(0.,0.),hr=(104.,-150.),hl=(96.,-150.),kl='griff',kr='griff',ar=.0,al=.0,mund='zu' if t<34 else 'offen',J=.8),t,1.25),c.restore()));strauss(Pi(c,3.),bx(t)-160,GY-136,-.3,.9)
        platz(c,X,t,.52,laufen=-max(0,t-26)*(.2+.02*t),a=lerp(1.,.1,sm(50,76,t)),heb=lerp(1.,-1.,EASE['in'](lin(24,26,t))),hebab=ab,wackel=.8*(t>60),wind=.6*sm(52,60,t),drauf=drauf);c.translate(-X,0)
        # it hasn't let go
        n0=(bx(t)+96,GY-250);sx=lerp(1990.,1500.,sm(30,58,t))-(0 if t<58 else (t-58)*34);sf=1.12;brems=sm(32,40,t)
        S_=dict(pel=(26.*brems,-112.),chest=(70.,-222.),head=(118.,-292.),nei=.25-.1*brems,rus=.05,rl=1.+.0*t,px=.95,py=.1,lid=(-.05,-.05) if t>=30 else (.3,.3),pr=.6 if t>=30 else 1.,brow=10.*(t>=30),mund='traurig',hl=(-20.,-300.+20*sin(t)),hr=(-60.,-250.+20*sin(t+1)),kl='offen',kr='offen',al=-2.,ar=-2.4,fl=(70.,0.,-.4*brems),fr=(110.,0.,-.4*brems),schw=(-160.,-90.)) if t>=0 else {}
        if t<70:
            hd=(sx-118*sf,GY+110-292*sf);dx=hd[0]-n0[0];S_['rl']=max(1.,dx/(150*sf*.98)) if t>=26 else max(1.,dx/(150*sf*.98));an(c,sx,GY+110,sf,sag,S_,t,-1);t>=32 and staub(c,sx-130,GY+116,((t*1.)%12)/12.,34.)
        def vor(G,q,w):
            if w=='vorn' and t>=26 and t<58: h=q['hr'];G.group([(tube([(h[0]+2,h[1]+30),(h[0]+4,h[1]-70)],[8,8],sm=False),'#C9C4D0')]);G.group([(ell(h[0]+4,h[1]-84,21,21),'#D8523E')],[(ell(h[0]-4,h[1]-75,20,18),'#A83E3A')])
        D_.draw(c,t,vor=vor,**({'rot':-t*.7} if t>=58 else {}))
        if t>=56 and t<78: h=(1240+(t-56)*3,GY-60-(t-56)*16+(t-56)**2*1.6);h[1]<GY+110 and (lambda G:(G.group([(tube([h,polar(h,t*.5,90)],[8,8],sm=False),'#C9C4D0')]),G.group([(ell(*polar(h,t*.5,100),21,21),'#D8523E')])))(Pi(c,3.2))
        klatsch(c,HX,GY-150,t-26,90.)
    return board(go)
# ================================================================== 10  not that far (0-116)
def d1(t):
    X=-260;wk=1-sm(40,46,t);a=lerp(.1,-1.,EASE['soft'](lin(0,24,t)))-.06*abs(sin(t*2.1))*(24<=t<44);st=EASE['soft'](lin(46,60,t))
    sag_=EASE['soft'](lin(66,82,t));dim_=EASE['soft'](lin(76,92,t))
    KR=lambda t:dict(SU,pel=(-10.,-100.-4*abs(sin(t*.5))),chest=(64.,-164.),head=(120.,-196.),nei=.35,px=.9,py=.0,lid=(.5,.5),hl=(110.,-20.),hr=(130.,-24.),fl=(40*cos(t*.5),-max(0,16*sin(t*.5)),0.),fr=(-40*cos(t*.5),-max(0,-16*sin(t*.5)),0.))
    S_=Sag([(0,KR),(80,dict(SU,px=.2,py=.9,lid=(.2,.2),nei=.7,mund='zu',hl=(20.,-250.),hr=(90.,-250.),kl='offen',kr='offen',al=-1.,ar=-.8,brow=6.),5,'soft'),(98,dict(SU,px=.9,py=.3,lid=(.1,.1),nei=.5,mund='zu',hl=(-60.,-128.),hr=(60.,-124.),brow=6.),4,'snap'),(110,dict(SU,px=.9,py=.3,lid=(.3,.3),nei=.35,mund='grins',unten=.15),4,'soft')],x=lambda t:lerp(900,-0.,EASE['soft'](lin(62,81,t))),y=lambda t:lerp(GY+14,GY+110,sm(76,84,t)),sc=1.62,face=lambda t:-1 if t<82 else 1)
    D_=Dime([(0,dict(DU,px=.9,lid=(.2,.2))),(90,dict(DU,px=-.7,py=.0,lid=(-.05,-.05),mund='o',brow=8.,kn=-.1),3,'snap'),(99,dict(DU,px=-.9,py=-.4,lid=(-.05,-.05),mund='o',brow=8.,kn=.0),3,'snap'),(108,dict(DU,px=.9,py=-.3,lid=(.05,.05),mund='zaehne',w=.3,hl=(10.,-120.),hr=(70.,-120.),kl='faust',kr='faust',al=-.8,ar=-1.),4,'pop')],x=lambda t:lerp(860,420,EASE['soft'](lin(74,93,t))),y=lambda t:lerp(GY+12,GY+124,sm(89,96,t)),sc=1.62,face=-1)
    def go(c):
        if t<46:                                                 # it goes on and on
            NAH(c,t,[(14,34,2.6,970-60,GY-480)],1.10+.14*sm(0,40,t),910+4*sin(t*2.),560-20*sm(0,40,t));platz(c,60,t,.55,laufen=-t*(.7+.03*t),a=a,heb=-1.,hebab=1,schaum=1.1*sm(0,6,t)*(1-sm(38,46,t)),wackel=2.2*wk,wind=.9*wk);G=Pi(c)
            if t>=20: [G.line([polar((910,GY-430),b,240+((t*13+i*40)%90)),polar((910,GY-430),b,280+((t*13+i*40)%90)*1.3)],7.,'#FFF6DC',(.8,.2),sm=False) for i,b in enumerate(np.linspace(-2.9,-.25,9))]
            return
        KZ(c,1.02,900,570)
        def drauf(c): auto(c,lerp(900,300,st),GY+4,1.05,0.,t,ph=-st*12,stein=1,fahrer=lambda c:strauss(Pi(c,3.),-150,-150,-.2,.85,1))
        platz(c,X,t,.58,laufen=-46*2.-min(t-46,14)*.4,a=-1.,heb=-1.,hebab=1,wind=.5*math.exp(-max(0,t-46)*.1)+.8*(66<=t<74)+.8*(76<=t<84),drauf=drauf);c.translate(-X,0)
        # first only hands, then the rest
        def tor(): M=skia.Path();M.addRect(skia.Rect.MakeLTRB(600,-3000,3000,3000));c.save();c.clipPath(M,True);tunnel(c,t,-46*2.-min(t-46,14)*.4,-1.,0,0,0,.5*math.exp(-max(0,t-46)*.1)+.8*(66<=t<76)+.8*(77<=t<88),vorn=True);c.restore()
        t>=62 and S_.draw(c,t);t<80 and tor();t>=74 and D_.draw(c,t);74<=t<90 and tor()
        if t<66: [(lambda k:(Pi(c,3.4).group([(poly([(646,k-10),(600-6*sin(t),k),(646,k+10)]),'#F1E6CC')])))(GY-280+i*34) for i in range(3)] if t>=58 else None
    return board(go)
# ================================================================== 11  one could get used to it (0-66)
def d2(t0):
    t=halt(t0,(40,3));X=-260;sw=EASE['snap'](lin(20,24,t))
    S_=Sag([(0,dict(SU,px=.2,py=.9,lid=(.3,.3),nei=.75,hl=(40.,-260.),hr=(110.,-256.),kl='offen',kr='offen',al=-1.2,ar=-1.,mund='grins')),(12,dict(SU,px=.9,py=.3,lid=(.3,.3),nei=.35,mund='grins',unten=.2,hl=(-60.,-128.),hr=(56.,-124.)),4,'soft'),(32,dict(SU,px=.9,py=.0,lid=(.2,.2),nei=.1,mund='grins',hr=(-70.,-300.),ar=-2.4,kr='offen',br=1.,chest=(-24.,-262.),head=(-10.,-350.)),5,'soft'),(39,dict(SU,px=.9,py=.0,lid=(1.,1.),nei=.15,mund='grins',hr=(166.,-250.),ar=-.2,kr='flach',br=1.,chest=(14.,-262.),head=(46.,-344.)),2,'snap')],x=-60.,y=GY+110,sc=1.62)
    D_=Dime([(0,dict(DU,px=.8,py=.2,lid=(.1,.1),mund='grins',w=.3)),(14,dict(DU,px=-.9,py=.2,lid=(.1,.1),mund='zaehne',w=.4,nei=-.1,head=(30.,-156.)),4,'soft'),(20,dict(DU,px=-.9,py=.2,lid=(0.,0.),mund='zaehne',w=.4,nei=.3,head=(80.,-130.),fl=(-40.,-20.,.5),ohr=-1.8),2,'snap'),(28,dict(DU,px=.4,py=.0,lid=(-.1,-.1),mund='o',brow=6.),4,'soft'),(32,dict(DU,px=.9,py=-.5,lid=(.1,.1),mund='zaehne',hr=(-40.,-190.),ar=-2.2,kr='offen',br=1.),4,'soft'),(39,dict(DU,px=.9,py=-.5,lid=(1.,1.),mund='schrei',hr=(126.,-242.),ar=-.6,kr='flach',br=-1.,nei=-.15),2,'snap')],x=500.,y=GY+124,sc=1.62,face=-1)
    def go(c):
        sh=ruckeln(t,22,40,s=30.);KZ(c,1.18-.10*sm(36,44,t),480+sh[0],600+sh[1]);platz(c,X,t,.60,laufen=-100.,a=-1.,heb=-1.,hebab=1);c.translate(-X,0);G=Pi(c)
        S_.draw(c,t);D_.draw(c,t);klatsch(c,215,GY-292,t-40,190.,13,w=16.)
        if t>=40: d=t-40;u=d/14.;u<1 and [G.c.drawPath(ell(215,GY-292,150+d*90,(150+d*90)*.7),skia.Paint(AntiAlias=True,Color=col('#FFFBEA',.7*(1-u)),Style=skia.Paint.kStroke_Style,StrokeWidth=26*(1-u)+3))]
        20<=t<30 and klatsch(c,700,GY-60,t-22,110.);t>=22 and [G.line([(652,GY-60),(676,GY-84),(668,GY-110)],4.,sm=False),G.line([(652,GY-60),(680,GY-48),(700,GY-20)],4.,sm=False)]
        t>=58 and [fl_ for fl_ in ()]
    return board(go)
# ================================================================== 12  and he (0-84)
def riese_(c,x,y,s,q,t,fx=1): c.save();c.translate(x,y);c.scale(s*fx,s);chef(c,{**dict(ur=1.,hs=.62,hy=8.),**q},2.2,t=t);c.restore()
def d3(t):
    X=60;ho=EASE['pop'](lin(26,38,t));br=EASE['snap'](lin(44,48,t))*(1-sm(72,80,t));p=(4,12,20)
    def go(c):
        sh=ruckeln(t,*p,28,46,s=20.+10*(t>=28));KZ(c,1.12-.36*EASE['out'](lin(26,36,t)),900+sh[0]+(6*sin(t*2.7)*br),580-190*EASE['out'](lin(26,36,t))+sh[1]);lo=1. if t>=27 else 0.;G=Pi(c)
        beule=[0,16,34,60][sum(t>=a for a in p)]
        platz(c,X,t,.62,laufen=-100.,a=-1.,heb=-1.,hebab=1,loch=lo,wackel=.5 if t<27 else 0.);c.translate(-X,0)
        if t<27 and beule: G=Pi(c,3.6);G.group([(blob([(700,GY-388,0),(780,GY-410-beule*.8),(970,GY-420-beule*1.7),(1160,GY-410-beule*.8),(1240,GY-388,0)]),'#D8523E')],[(R4(600,GY-410,800,40),'#A83E3A')])
        if t>=26:
            y=lerp(GY+700,GY+10,ho);c.save();M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-3000,-3000,4000,GY-392));c.clipPath(M,True)
            riese_(c,880,y,4.3,dict(px=.2 if t<44 else 0.,py=.2,lid=(.5,.5) if t<42 else (.1,.1),w=.0 if t<44 else .8,brow=0. if t<44 else 3.,mund='zu' if t<44 else 'bruell' if br>.3 else 'zu',J=br,kn=-.25*br,head=(70.+14*br,-196.-14*br),hl=(96.,-150.-20*br),hr=(104.,-140.-20*br),al=-.5,ar=-.4,kl='offen',kr='offen',bart=-4*br),t);c.restore();tunnel(c,t,-100.,-1.,vorn=True,loch=1.) if 0 else None
            for i in range(26): R=random.Random(i);d=t-27;xx=970+R.uniform(-240,240)+R.uniform(-26,26)*d;yy=GY-430-R.uniform(20,60)*d+1.7*d*d;0<=d<44 and yy<GY+200 and Pi(c,3.).group([(move(poly([(-18,-8),(16,-12),(20,8),(-14,12)]),xx,yy,d*.3+i,R.uniform(.7,1.6)),('#D8523E','#F3E3BE','#7A7488')[i%3])])
        if br>.2: G=Pi(c);o=(880+140*4.3*.9,GY-392-240);[G.line([polar(o,b,330+((t*30+i*60)%200)),polar(o,b,440+((t*30+i*60)%200)*1.6)],15.,'#FFF6DC',(.6,.2),.9,sm=False) for i,b in enumerate(np.linspace(-.75,.55,7))]
    return board(go)
# ================================================================== 13  she hasn't noticed anything (0-88)
def d4(t):
    wind_=sm(4,8,t)*(1-sm(26,32,t));X=1560
    if t<36:
        L_=Chef([(0,dict(dame=1,pel=(0.,-120.),head=(58.,-196.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.4,.4),px=.6,py=.6,hl=(76.,-150.),al=-.6,kl='griff',hr=(74.,-180.),ar=-1.,kr='zeig',br=-1.)),(6,lambda t:dict(dame=1,pel=(0.,-120.),head=(70.+3*sin(t*2.),-190.),kn=.10,fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.4,.4),px=.6,py=.6,hl=(76.,-150.),al=-.6,kl='griff',hr=(40.,-256.),ar=-1.8,kr='flach',br=-1.),3,'snap'),(28,dict(dame=1,pel=(0.,-120.),head=(58.,-198.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.5,.5),px=.6,py=.6,hl=(76.,-150.),al=-.6,kl='griff',hr=(74.,-180.),ar=-1.,kr='zeig',br=-1.),4,'soft')],x=2080.,y=GY+14,sc=1.18)
        def go(c):
            KZ(c,1.62,2100-X+3*sin(t*2.7)*wind_,650);platz(c,X,t,.64,a=-1.,heb=-1.,hebab=1);c.translate(-X,0);L_.draw(c,t,vor=lambda G,q,w:w=='vorn' and (G.group([(ell(q['hl'][0]+14,q['hl'][1]-22,17,20),'#CFE0D0')],lw=3.),G.group([(blob([(-90,-96,0),(-30,-96,0),(-24,-56),(-96,-56)]),'#D8527A')])));G=Pi(c)
            wind_>.1 and [G.line([(1500+((t*90+i*260)%1500),GY-520+i*64),(1500+((t*90+i*260)%1500)+260,GY-520+i*64+10*sin(i))],8.,'#FFF6DC',(.2,.9),.85*wind_,sm=False) for i in range(8)]
        return board(go)
    T=t-36;X=700;hz=EASE['pop'](lin(10,16,T))
    def go(c):
        geh=max(0,T-34);sx=1080+geh*7.;p=T*.36;NAH(c,t,[(44,62,1.2,980+4.0*105-X,420)],.78,1010,520);platz(c,X,t,.66,laufen=-100.,a=-1.,heb=-1.,hebab=1,loch=1.);c.translate(-X,0)
        an(c,2080,GY+14,1.18,chef,dict(dame=1,pel=(0.,-120.),head=(58.,-196.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.5,.5),px=.6,py=.6,hl=(76.,-150.),al=-.6,kl='griff',hr=(74.,-180.),ar=-1.,kr='zeig',br=-1.),t)
        q=dict(px=.9,py=.25 if T>=6 else 0.,lid=(.3,.3) if T<8 else (.0,.0) if T<24 else (.4,.4),unten=0. if T<14 else .3,pr=1. if T<10 else 1.3,brow=0. if T<8 else 5.,hl=(96.,-150.),hr=(104.,-140.),al=-.3,ar=-.3,kl='ruhe',kr='ruhe') if T<24 else dict(px=.9,py=.2,lid=(.4,.4),unten=.3,pr=1.3,brow=4.,hl=(100.,-170.),al=-1.2,kl='griff',hr=(70.,-130.),ar=.3)
        if geh: q.update(pel=(0.,-92.-5*abs(sin(p))),fl=(-10+34*cos(p),-max(0,24*sin(p)),0.),fr=(10-34*cos(p),-max(0,-24*sin(p)),0.))
        riese_(c,sx,GY+130,3.9,{**q},t);G=Pi(c)
        T>=24 and strauss(Pi(c,4.),sx+104*3.9,GY+130-196*3.9,.1,1.5,1)
        if T>=10: [herz(G,sx+3.9*(100+22*i),GY+130-3.9*(236+((T*2.2+i*22)%60)),2.2*min(1.,hz),a=.95) for i in range(3)]
        if geh: staub(c,sx+40,GY+130,((T-34)%9)/9.,70.,'#E8DCCB','#BFAEA0')
    def go2(c): sh=ruckeln(T,34,43,s=16.);c.translate(*sh);go(c)
    return board(go2)
# ================================================================== 14  somebody has to hold him (0-76)
def schwanzspitze(sx,sy,s,t): return (sx+s*(-270+30*sin(t*.2)),sy+s*(-52+14*sin(t*.2+1)))
def e1a(t):
    sx=1330+t*6.2;p=t*.36;S=3.9;sy=GY+130;X=300
    e=schwanzspitze(sx,sy,S,t);zug=1.;run=lerp(-300,1980,EASE['soft'](lin(14,54,t)))
    def go(c):
        sh=ruckeln(t,9,26,44,61,s=14.);cx=lerp(860,1420,sm(16,60,t));KZ(c,.80,cx-X+sh[0],500+sh[1]);platz(c,X,t,.68,laufen=-100.,a=-1.,heb=-1.,hebab=1,loch=1.);c.translate(-X,0)
        an(c,2300+0,GY+14,1.18,chef,dict(dame=1,pel=(0.,-120.),head=(58.,-196.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.5,.5),px=.6,py=.6,hl=(76.,-150.),al=-.6,kl='griff',hr=(74.,-180.),ar=-1.,kr='zeig',br=-1.),t) if 0 else an(c,2080,GY+14,1.18,chef,dict(dame=1,pel=(0.,-120.),head=(58.,-196.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.5,.5),px=.6,py=.6,hl=(76.,-150.),al=-.6,kl='griff',hr=(74.,-180.),ar=-1.,kr='zeig',br=-1.),t)
        q=dict(px=.9,py=.2,lid=(.4,.4),unten=.3,pr=1.3,brow=4.,hl=(100.,-170.),al=-1.2,kl='griff',hr=(70.,-130.),ar=.3,pel=(0.,-92.-5*abs(sin(p))),fl=(-10+34*cos(p),-max(0,24*sin(p)),0.),fr=(10-34*cos(p),-max(0,-24*sin(p)),0.));riese_(c,sx,sy,S,q,t);strauss(Pi(c,4.),sx+104*S,sy-196*S,.1,1.5,1)
        # he holds on. it doesn't make any difference
        hx,hy=e[0]-8,e[1]+6;gx,gy=hx-150,GY+116;f=1.62;L=lambda x,y:((x-gx)/f,(y-gy)/f);h=L(hx,hy);z=5*sin(t*.72)
        an(c,gx,gy,f,sag,dict(SU,pel=(-44.,-104.),chest=(-60.+z,-226.),head=(-34.+z,-306.),nei=.2,rus=.2,px=.9,py=.0,lid=(.0,.0) if t%30<24 else (1.,1.),brow=8.,mund='traurig',hl=(h[0]-14,h[1]),hr=(h[0]+10,h[1]+2),al=0.,ar=0.,kl='griff',kr='griff',fl=(34.,0.,-.42),fr=(70.,0.,-.42)),t);G=Pi(c)
        [G.line([(gx+70,gy+4+k*12),(gx-200-t*3,gy+8+k*12)],7.,'#8E7F86',(1,.2),sm=False) for k in(0,1)];staub(c,gx+130,gy+2,(t%10)/10.,50.,'#E8DCCB','#BFAEA0')
        if t>=12:                                                # and the other one goes round
            if t<60: an(c,run,GY+176,1.62,dime,dict(DU,**tripp(t,7.,46.),px=.9,py=-.5,lid=(-.05,-.05),mund='zaehne'),t);staub(c,run-100,GY+176,(t%8)/8.,40.,'#E8DCCB','#BFAEA0')
            else: c.save();c.translate(run,GY+176-60*sin(pi*lin(60,66,t)));c.scale(1.5,1.5);dime(c,dict(DU,kugel=1.,rot=t*.4 if t<68 else 27.2));c.restore()
    return board(go)
# ================================================================== 15  ow (0-34)
def e1b(t0):
    t=halt(t0,(12,5));ab=EASE['in'](lin(3,12,t));hoch=EASE['pop'](lin(13,20,t))
    def go(c):
        sh=ruckeln(t,12,s=30.);KZ(c,1.0,960+sh[0],540+sh[1]);himmel(c,.70,t,900,False);G=Pi(c,5.);G.fill(poly([(-200,760),(2200,760),(2200,1200),(-200,1200)]),'#B59AA0');[G.fill(poly([(k*420,780),(k*420+9,780),(k*420-120,1200),(k*420-136,1200)]),'#A08892') for k in range(0,6)]
        c.save();c.translate(1000,870);c.scale(1.9*(1+.10*(12<=t<14)),1.9*(1-.16*(12<=t<14)));c.translate(0,74);dime(c,dict(DU,kugel=1.,rot=.3),2.6);c.restore();[auge(G,980+k*60,850,26,30,-.1,-.9,0.,1.6,FD1[0]) for k in(0,1)] if t<12 else [auge(G,980+k*60,850,26,30,0.,0.,1.,1.,FD1[0]) for k in(0,1)]
        y=lerp(-260,560,ab)-760*hoch;x=960+120*hoch;zi=8*sin(t*2.4)*(t>=12)
        G.group([(tube([(x-60,y-900),(x-40+zi,y-300),(x+zi,y-60)],[190,170,150]),TA1[0])],[(tube([(x-160,y-900),(x-130,y-300),(x-100,y-40)],[130,110,90]),TA1[1])]);G.group([(blob([(x-220+zi,y+40,0),(x-230+zi,y-60),(x-80+zi,y-130),(x+160+zi,y-90),(x+300+zi,y+10),(x+290+zi,y+44,0)]),TA1[0])],[(R4(x-300,y-6,700,80),'#E4D6A8')]);[G.group([(poly([(x+u+zi,y-20),(x+u+70+zi,y+44),(x+u-10+zi,y+44)]),'#F1E6CC')]) for u in(90,170,246)]
        klatsch(c,1000,680,t-12,330.,15,w=22.);t>=12 and [G.line([polar((1000+hoch*120,660-760*hoch),b,250),polar((1000+hoch*120,660-760*hoch),b,340)],14.,'#D8523E',sm=False) for b in(-.4,.2,2.9,3.5)] if t<22 else None
    return board(go)
# ================================================================== 16  round, and round, and off (0-92)
def e1c(t):
    X=300;S=3.9
    if t<20:                                                     # on one leg
        hop=abs(sin(t*.7));sx=1650+t*3
        def go(c):
            KZ(c,.74,1250-X,470);platz(c,X,t,.70,laufen=-100.,a=-1.,heb=-1.,hebab=1,loch=1.);c.translate(-X,0);riese_(c,sx,GY+130-90*hop,S,dict(px=.2,py=.8,lid=(-.1,-.1),pr=.6,brow=6.,mund='bruell',J=.7,kn=-.2,pel=(0.,-96.),fr=(60.,-50.,-.5),fl=(-6.,0.,0.),hl=(84.,-60.),hr=(92.,-64.),al=1.,ar=1.,kl='griff',kr='griff',rot=.08*sin(t*.7)),t);e=schwanzspitze(sx,GY+130-90*hop,S,t);gx,gy=e[0]-158,GY+116;f=1.62;an(c,gx,gy,f,sag,dict(SU,chest=(-10.,-262.),head=(16.,-346.),nei=.1,px=.9,py=-.3,lid=(.0,.0) if t<8 else (.3,.3),mund='zu' if t<8 else 'grins',brow=6. if t<8 else 0.,hl=((e[0]-gx)/f-20,(e[1]-gy)/f),hr=((e[0]-gx)/f+4,(e[1]-gy)/f),al=0.,ar=0.,kl='griff',kr='griff'),t);staub(c,sx,GY+130,((t+2)%4.5)/4.5,60.,'#E8DCCB','#BFAEA0')
            an(c,2080,GY+14,1.18,chef,dict(dame=1,pel=(0.,-120.-8*hop),head=(58.,-196.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.5,.5),px=.6,py=.6,hl=(76.,-150.),al=-.6,kl='griff',hr=(74.,-180.),ar=-1.,kr='zeig',br=-1.),t)
        return board(go)
    T=t-20
    if T<48:                                                     # he throws the hammer
        w=2*pi*2.5*EASE['in'](lin(0,48,T))**.62+0.;gx,gy=960,GY+150;f=1.62
        def go(c):
            z=lerp(.80,.66,sm(0,14,T));KZ(c,z,960,430,.03*sin(w));himmel(c,.71,t,600);G=Pi(c);G.fill(R4(-1500,GY-20,5000,900),'#C6AEB0');G.fill(R4(-1500,GY-20,5000,8),'#DCC8C4');fx=cos(w);tief=sin(w)
            x=gx+fx*900;y=GY-190+150*tief;sc=2.9*(1+.22*tief)
            def tier():
                for k in range(1,4): a=w-k*.16*min(1.,T/14.);xx=gx+cos(a)*900;yy=GY-190+150*sin(a);G.fill(ell(xx+cos(a)*230,yy-40,330-50*k,220-34*k),TA1[0],.22-.05*k)
                c.save();c.translate(x,y);c.scale(sc*(1 if fx>=0 else -1)*max(.35,abs(fx)),sc);c.rotate(86);c.translate(0,60);chef(c,dict(ur=1.,schwanz=0,hs=.62,hy=8.,px=.2 if T<10 else .7*sin(T*.9),py=.5*cos(T*.9),lid=(-.1,-.1),pr=.6,mund='bruell',J=.8,brow=6.,hl=(110.,-250.),hr=(90.,-260.),al=-1.2,ar=-1.4,kl='offen',kr='offen',fl=(-40.,-10.,.4),fr=(40.,-10.,-.3)),2.4,t);c.restore()
                G.group([(tube([(gx+fx*110,gy-280+20*tief),(gx+fx*420,GY-160+80*tief),(x-fx*120*abs(fx),y+10)],[16,40,90*max(.4,abs(fx))]),TA1[0])])
            tief<0 and tier();h=(fx*104,-190.+10*tief);c.save();c.translate(gx,gy);c.scale(f*(1 if fx>=0 else -1),f);sag(c,dict(SU,pel=(-20.,-110.),chest=(-36.,-236.),head=(-16.,-318.),nei=.15,rus=.2,px=.9,lid=(1.,1.) if T>30 else (.1,.1),mund='traurig',hl=(abs(h[0])-10,h[1]),hr=(abs(h[0])+12,h[1]),al=0.,ar=0.,kl='griff',kr='griff',fl=(20.,0.,-.3),fr=(50.,0.,-.3)),t=t);c.restore();tief>=0 and tier();staub(c,gx,gy,(T%9)/9.,70.,'#E8DCCB','#BFAEA0')
            [G.line([(gx+rx*cos(w-.5-u),GY-190+ry*sin(w-.5-u)) for u in np.linspace(0,1.3,9)],12.,'#FFF6DC',(1,.1),.7) for rx,ry in((1130,190),(760,120))] if T>10 else None
        return board(go)
    d=T-48;u=lin(0,16,d);X=-420;hit=16                           # and lets go
    def go(c):
        sh=ruckeln(d,hit,s=54.);KZ(c,.86,900+sh[0],470+sh[1]);x=lerp(1900,560,u)+0;y=lerp(330,GY-20,u*u)-150*sin(pi*u);platz(c,X,t,.72,laufen=-100.,a=-1.,heb=-1.,hebab=1,loch=1.);c.translate(-X,0)
        if d<hit: c.save();c.translate(lerp(1700,330,u),y);c.rotate(-20-d*28.);c.scale(2.5,2.5);c.translate(0,130);chef(c,dict(ur=1.,hs=.62,hy=8.,lid=(-.1,-.1),pr=.5,mund='bruell',hl=(110.,-250.),hr=(90.,-260.),kl='offen',kr='offen',al=-1.2,ar=-1.4,fl=(-40.,-20.,.4),fr=(50.,-20.,-.4)),2.4,t);c.restore()
        else: liegt_(c,330,GY+2-14*math.exp(-(d-hit)*.3)*abs(sin((d-hit)*.9)),t)
        klatsch(c,330,GY-120,d-hit,330.,15,w=20.);staub(c,330,GY+20,lin(hit,hit+16,d),150.,'#E8DCCB','#BFAEA0')
    return board(go)
def liegt_(c,x,y,t,s=2.8,**k):
    """on its back"""
    e=8*sin(t*.35);Pi(c,4.4).group([(tube([(x+20*s,y-52*s),(x+110*s,y-34*s),(x+190*s,y-(16+e*.6)*s),(x+262*s,y-(30+2*e)*s)],[44*s,34*s,20*s,5*s]),TA1[0])],[(tube([(x+20*s,y-28*s),(x+110*s,y-12*s),(x+190*s,y-(4+e*.6)*s),(x+262*s,y-(24+2*e)*s)],[30*s,20*s,12*s,3*s]),TA1[1])])
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(-96);c.translate(70,92);chef(c,{**dict(ur=1.,schwanz=0,hs=.62,hy=8.,lid=(1.,1.),mund='offen',J=.8,kn=.3,hl=(110.,-150.+6*sin(t*.4)),hr=(104.,-120.+6*sin(t*.4+1)),al=.2,ar=.2,kl='offen',kr='offen',fl=(50.,-30.+6*sin(t*.3),-.6),fr=(70.,-14.+6*sin(t*.3+1),-.6)),**k},2.4,t);c.restore();G=Pi(c)
    for i in range(4): a=t*.16+i*pi/2;xx,yy=x-300+110*cos(a),y-330+30*sin(a);G.group([(poly([polar((xx,yy),-pi/2+j*pi/5,(24 if j%2==0 else 10)) for j in range(10)]),'#F2B93B')],lw=2.8)
# ================================================================== 17  without a lever (0-62)
def e2(t):
    X=860;stoss=EASE['pop'](lin(30,37,t));zit=2.*sin(t*2.6)*(t>=36)
    D_=Dime([(0,lambda t:dict(DU,tripp(t,7.,40.),px=.9,lid=(0.,0.),mund='zaehne') if 0 else dict(DU,**tripp(t,7.,40.),px=.9,lid=(0.,0.),mund='zaehne')),(12,dict(DU,px=.9,py=-.1,lid=(-.1,-.1),mund='o',brow=10.,hl=(40.,-150.),hr=(100.,-150.),al=.2,ar=.0,kl='offen',kr='offen')),(22,dict(DU,px=.8,py=-.8,lid=(-.05,-.05),mund='zaehne',brow=10.,hl=(-20.,-190.),hr=(80.,-190.),al=-1.8,ar=-1.2,kl='offen',kr='offen',kn=-.15),3,'snap'),(36,dict(DU,px=.8,py=-.1,lid=(0.,0.),mund='zaehne',w=.4,hl=(20.,-110.),hr=(70.,-110.),kl='faust',kr='faust'),4,'pop')],x=lambda t:lerp(700,1080,EASE['out'](lin(0,12,t))),y=GY+128,sc=1.5)
    S_=Sag([(0,lambda t:dict(SU,**schlurf(t,14.,70.),px=.9,lid=(.2,.2))),(20,dict(SU,px=.9,py=.7,lid=(.3,.3),nei=.6,hr=(80.,-250.),ar=-1.2,kr='zeig',br=1.,mund='zu'),5,'soft'),(28,dict(SU,px=.9,py=.8,lid=(.3,.3),nei=.6,hr=(92.,-210.),ar=.9,kr='zeig',br=1.,mund='zu'),4,'soft'),(36,lambda t:dict(SU,px=.6,py=.8,lid=(.1,.1),nei=.5,chest=(-20.,-262.),head=(-4.,-346.),hr=(66.+zit*.3,-196.),ar=.9,kr='zeig',br=1.,mund='schief',brow=4.),4,'pop')],x=lambda t:lerp(2100,1500,EASE['soft'](lin(0,22,t))),y=GY+112,sc=1.5,face=-1)
    def go(c):
        if t>=42:                                                # it doesn't quite fit
            T=t-42;KZ(c,1.02,560+260,560);sq=EASE['soft'](lin(4,12,T));pl=EASE['snap'](lin(12,15,T));sh=ruckeln(T,14,s=20.);c.translate(*sh)
            def drauf(c): c.save();M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-3000,-3000,660,3000));c.clipPath(M,True);x=lerp(230,420,sm(0,5,T))+30*sq+900*pl;c.translate(x+0,GY+2);c.scale(1+.25*sq,1-.22*sq);liegt_(c,0,0,t,2.5);c.restore()
            platz(c,-260,t,.74,laufen=T*.5,a=-1.+.1*sm(8,20,T),heb=1.,hebab=1,loch=1.,wackel=.8*(T>4),wind=.4*(T>12),drauf=drauf);klatsch(c,640+260,GY-180,T-14,120.);return
        NAH(c,t,[(27,42,2.2,1360-X,720)],1.02,1290-X,600);platz(c,X,t,.73,laufen=max(0,t-36)*.4 if t>=36 else 0,a=-1.,heb=lerp(-1.,1.,stoss),hebab=1,loch=1.);c.translate(-X,0);S_.draw(c,t);D_.draw(c,t);G=Pi(c)
        if t>=31: R=random.Random(t);[G.line([(HX,GY-140),polar((HX,GY-140),R.uniform(-3.,-.1),R.uniform(40,110))],4.,'#FFF1B8',(1,.2),sm=False) for _ in range(5)]
    return board(go)
# ================================================================== 18  now! (0-150)
def skala(c,t,a,ab): KZ(c,2.7,970,GY-486);platz(c,0,t,ab,laufen=t*.5,a=a,heb=1.,hebab=1,loch=1.)
def beide(t,DP,SP,ab,aus=None,wind=0.,nah=None,extra=None,a=0.,lauf=1.):
    """the two at the box. one on the left, one on the right"""
    X=460
    def go(c):
        NAH(c,t,nah or [],1.10,1290-X,610);platz(c,X,t,ab,laufen=t*.5*lauf,a=a,heb=1.,hebab=1,loch=1.,wind=wind,drauf=aus);c.translate(-X,0);an(c,880,GY+100,1.42,sag,dict(SU,**SP),t);an(c,1110,GY+128,1.5,dime,dict(DU,**DP),t);extra and extra(c)
    return board(go)
def e3(t):
    dr=dict(px=.9,py=-.9,kn=-.2,lid=(0.,0.),mund='zaehne',hl=(60.,-150.),hr=(150.,-130.),al=.3,ar=.4,kl='faust',kr='flach')
    sr=dict(px=.7,py=-.95,nei=-.05,lid=(.3,.3),mund='zu',hl=(-60.,-120.),hr=(56.,-124.))
    raus=lambda x:min(1560,1200+x*26)
    if t<16: return board(lambda c:skala(c,t,lerp(-1.,-.42,EASE['soft'](lin(0,16,t))),.75))
    if t<46:                                                     # too early
        T=t-16;zur=EASE['in'](lin(20,29,T));x=lerp(1180,1600,EASE['pop'](lin(3,11,T)))-440*zur
        aus=lambda c:T>=3 and (c.save(),c.translate(x,GY+2),c.scale(1.35,1.35),chef(c,dict(ur=1,hs=.9,hy=4.,px=.9 if T<14 else -.9,py=.0,lid=(.1,.1),mund='bruell' if 8<=T<15 else 'zu',J=.55,brow=3.,hl=(96.,-150.),hr=(104.,-140.),al=-.4,ar=-.4,kl='offen',kr='offen'),3.,t),c.restore())
        return beide(t,{**dr,**(dict(mund='schrei',w=.4,hr=(166.,-116.),pel=(20.,-60.),nei=.2) if T<8 else dict(px=.9,py=-.1,kn=0.,mund='o',brow=8.,lid=(-.05,-.05),hr=(150.,-130.)) if T<20 else dict(px=.9,py=-.1,kn=.25*sin(T*1.3),mund='schmoll',lid=(1.,1.),hr=(120.,-130.)))},{**sr,**(dict(py=-.5) if T<8 else dict(py=-.0,nei=.35,lid=(.2,.2),px=.9) if T<20 else dict(py=0.,nei=.35,lid=(.9,.9),mund='traurig'))},.76,aus,wind=.8*(T<12)+.8*(T>22),a=-.38,extra=lambda c:klatsch(c,HX,GY-150,T,80.),lauf=1. if T<20 else -1.)
    if t<60: u=lin(46,60,t);return board(lambda c:skala(c,t,lerp(-.42,.52,EASE['soft'](u)),.77))
    if t<92:                                                     # too late
        T=t-60;zur=EASE['in'](lin(23,31,T));x=lerp(1180,1590,EASE['pop'](lin(3,11,T)))-440*zur
        aus=lambda c:T>=3 and (c.save(),c.translate(x,GY+2),c.scale(1.2,1.2),chef(c,dict(tolle=1,pel=(0.,-96.),head=(48.,-216.),px=.2,py=.0,lid=(.3,.3) if T<14 or T>=19 else (.3,1.),mund='zu',hr=(70.+16*sin(T*.9),-268.) if T<13 else (110.,-190.),ar=2.6 if T<13 else -.6,kr='griff' if T<13 else 'zeig',br=-1.,hl=(-50.,-100.),brow=2.,kn=-.06),3.2,t,vor=lambda G,q,w:w=='vorn' and T<13 and G.group([(rrect(q['hr'][0]-10,q['hr'][1]-10,40,9,3),'#3E3A46')],lw=2.)),c.restore(),13<=T<19 and glitzer(c,x+110,GY-250,(T-13)*2,40.))
        return beide(t,{**dr,**(dict(py=.0,kn=0.,mund='zu',lid=(.1,.1)) if T<8 else dict(px=.9,py=-.2,kn=0.,mund='o',brow=8.,lid=(-.05,-.05)) if T<20 else dict(px=.9,py=-.1,kn=.25*sin(T*1.3),mund='schmoll',lid=(1.,1.)))},{**sr,**(dict(px=.9,py=.4,nei=.45,hr=(lerp(200.,316.,EASE['soft'](lin(0,9,T))),-190.),ar=.4,kr='zeig',br=1.,lid=(.5,.5)) if T<9 else dict(py=.0,nei=.3,lid=(0.,0.),brow=8.,mund='o') if T<20 else dict(py=.0,nei=.5,lid=(.6,.6),mund='traurig'))},.78,aus,wind=.8*(T<12)+.8*(T>24),a=.52,extra=lambda c:klatsch(c,HX,GY-150,T,80.),lauf=1. if T<22 else -1.)
    if t<120:                                                    # so both
        T=t-92;z=1.6*sin(t*2.7)*sm(8,16,T);bl=T>=8
        D=dict(px=-.6 if bl else .9,py=-.9 if bl else .3,kn=-.05,lid=(.0,.0),mund='zaehne',w=.3 if T>12 else 0.,hl=(120.,-124.+z),hr=(158.,-120.+z),al=.2,ar=.2,kl='griff',kr='griff',brow=4.);S=dict(px=.6 if bl else .9,py=.95 if bl else .1,nei=.45,lid=(.15,.15),mund='zu',hl=(290.,-186.+z),hr=(312.,-180.+z),al=.8,ar=.8,kl='griff',kr='griff',bl=.5,br=.5,chest=(24.,-250.),head=(60.,-330.),brow=4.)
        def schweiss(c): G=Pi(c);[G.fill(move(blob([(0,-10,0),(7,2),(0,8),(-7,2)]),x+sg*18*u,y+60*u*u-20*u,0,1.3),'#BFE3EE') for x,y,sg,o in((1170,GY-170,1,0),(950,GY-420,1,7),(1130,GY-190,-1,11)) for u in(((T+o)%16)/16.,)]
        return beide(t,D,S,.80,None,nah=[(106,120,2.05,1130-460,640)],a=lerp(-.45,-.14,lin(0,28,T)),extra=schweiss)
    T=t-120;a=-.14+.14*EASE['soft'](lin(0,14,T))
    return board(lambda c:(skala(c,t if T<16 else 136,a+(.010*sin(t*2.7) if T<16 else 0.),.81),(lambda G:[G.line([polar((970,GY-430),b,226),polar((970,GY-430),b,262)],7.,'#FFFFFF',(.9,.3),sm=False) for b in np.linspace(-2.3,-.85,6)])(Pi(c)) if 17<=T<25 else None))
# ================================================================== 19  there he is (0-150)
def f1(t):
    if t<34:
        x=lerp(1180,1590,EASE['soft'](lin(0,18,t)))
        def aus(c): c.save();c.translate(x,GY+2);c.scale(1.2,1.2);chef(c,dict(pel=(0.,-58.),fl=(60.,-8.,-.3),fr=(80.,-6.,-.3),head=(62.,-150.),kn=.4,lid=(1.,1.),hl=(40.,-30.),hr=(50.,-30.)),3.2,t,vor=FL);c.restore();[Pi(c,2.6).group([(ell(x+90+u*50,GY-200-u*100,6+11*u,6+11*u),'#FFFFFF')]) for u in(((t+i*14)%42)/42. for i in range(3))] if t>=14 else None
        return beide(t,dict(px=.9,py=-.1,lid=(-.05,-.05),mund='zaehne',hl=(20.,-120.),hr=(70.,-120.),kl='faust',kr='faust') if t<20 else dict(pel=(0.,-50.),head=(56.,-128.),lid=(1.,1.),mund='o',hl=(-20.,-50.),hr=(50.,-50.),sq=.94),dict(px=.9,py=.0,nei=.35,lid=(.1,.1),mund='zu') if t<22 else dict(chest=(4.,-250.),head=(30.,-326.),nei=.7,lid=(.97,.97),mund='grins',hl=(-40.,-110.),hr=(60.,-110.)),.82,aus,wind=.7*(t<16),a=0.)
    T=t-34;X=1240;sch=EASE['out'](lin(0,20,T));cx=lerp(1080,1690,sch);wach=T>=30;rad_ab=EASE['in'](lin(46,52,T));steh=sm(26,34,T);ein=EASE['soft'](lin(92,104,T));da=T<104
    L_=Chef([(0,dict(dame=1,pel=(0.,-120.),head=(58.,-196.),fl=(44.,-20.,.2),fr=(64.,-16.,.2),lid=(.5,.5),px=.6,py=.6,hl=(60.,-96.),hr=(66.,-100.))),(24,dict(dame=1,px=.9,py=.1,lid=(.4,.4),hl=(50.,-96.),hr=(60.,-96.)),6,'soft'),(38,dict(dame=1,px=.9,py=.5,lid=(.3,.3),kn=.06,hl=(50.,-96.),hr=(60.,-96.)),5,'soft'),(53,dict(dame=1,px=.9,py=.9,lid=(.2,.2),kn=.12,brow=4.,hl=(50.,-96.),hr=(60.,-96.)),3,'snap'),(64,dict(dame=1,px=.9,py=-.2,lid=(.4,.4),kn=-.02,hl=(50.,-96.),hr=(60.,-96.)),5,'soft'),(78,dict(dame=1,px=.9,py=-.1,lid=(-.05,-.05),brow=8.,kn=-.08,hl=(50.,-96.),hr=(60.,-96.)),3,'snap'),(86,lambda t:dict(dame=1,px=.9,py=-.1,lid=(.35,.35) if (t//3)%2 else (.8,.8),unten=.3,kn=.05,hl=(40.,-150.),hr=(56.,-150.),al=2.8,ar=2.8,kl='flach',kr='flach'),4,'pop')],x=lambda t:lerp(2080,2060,steh)-170*ein,y=lambda t:GY+14+30*steh-120*sin(pi*ein)*.8,sc=1.18,face=lambda t:1 if t<24 else -1)
    flieg=T>=58 and T<76;p,sp=ring(t,1900,GY-300,46,26);schnapp=74<=T<82
    def go(c):
        NAH(c,t,[(34+62,34+90,2.1,1880-X,690)],1.24,1760-X,640);platz(c,X,t,.86,laufen=0.,a=0.,heb=1.,hebab=1,loch=1.,licht=.6);c.translate(-X,0)
        q=dict(lid=(1.,1.),kn=.3,head=(70.,-180.),hl=(100.,-110.),hr=(110.,-110.)) if T<30 else dict(px=.9,py=.0,lid=(.0,.0),brow=8.,hl=(100.,-110.),hr=(110.,-110.)) if T<44 else dict(px=.9,py=.9 if T<60 else 0.,lid=(.1,.1),brow=6.,hl=(100.,-110.),hr=(110.,-110.)) if T<64 else dict(px=.9,py=-.1,lid=(.3,.3),hl=(60.,-96.),hr=(150.,-180.),ar=-.6,kr='griff',brow=5.) if T<92 else dict(px=.9,lid=(.5,.5),unten=.35,hl=(60.,-96.),hr=(110.,-110.))
        kipp=.09*rad_ab
        def f_(c):
            c.save();c.translate(-70,-40);chef(c,q,3.2,t,vor=FL);c.restore()
            if T>=64: strauss(Pi(c,3.4),-70+162,-40-196-(8 if schnapp else 0),.25 if not schnapp else .5,.72*(1.12 if schnapp else 1.),1)
        auto(c,cx,GY+46,1.12,0.,t,ph=sch*9,stein=1,fahrer=f_,rot_=kipp,ab_=T>=46)
        if T>=46: rx=cx+190+rad_ab*0+max(0,T-52)*4;rx<2500 and rad_(Pi(c,3.4),min(rx,2280),GY+50,58,(T-46)*.1,stein=1)
        da and L_.draw(c,T);flieg and fliege(c,*(p if T<72 else (cx+130,GY-250)),t,1.3,sp if T<72 else None)
        if T<24:                                                 # nobody has seen that
            an(c,cx-420,GY+128,1.5,dime,{**DU,**tripp(t,7.,40.),**dict(hl=(110.,-90.),hr=(120.,-96.),al=0.,ar=0.,kl='flach',kr='flach',px=.9,mund='zaehne')},t);an(c,cx-560,GY+100,1.42,sag,{**SU,**schlurf(t,12.,66.),**dict(px=.9,lid=(.2,.2),hl=(150.,-150.),hr=(170.,-160.),al=0.,ar=0.,kl='flach',kr='flach',chest=(30.,-240.),head=(70.,-318.),nei=.4)},t)
        if 84<=T<104: u=(T-84)/20.;fliege(c,cx+140+u*70+26*sin(T*1.1),GY-250-u*230,t,1.3)          # it didn't taste good
        if 84<=T<90: klatsch(c,cx+140,GY-270,T-84,50.,6)
        G=Pi(c);T>=88 and [herz(G,cx+150+u*30+10*sin(t*.3+i),GY-330-u*150,1.+u,a=1-.6*u) for i in range(3) for u in(((T-88+i*8)%24)/24.,)]
        if schnapp and T<78: klatsch(c,cx+140,GY-280,T-74,60.,7)
        if ein>=1: an(c,cx+70,GY+46-44,1.12,chef,dict(dame=1,lid=(.5,.5),unten=.3,px=-.9,hl=(50.,-96.),hr=(60.,-96.)),t,-1)
    return board(go)
# ================================================================== 20  into the sunset (0-66)
def f2(t):
    x=lerp(640,1240,t/66.);s=lerp(.62,.34,t/66.);y=lerp(860,800,t/66.);D='#3A2444'
    def go(c):
        KZ(c,1.0+.05*t/66.,960,540);G=Pi(c)
        for yy,cl in((-200,'#6A4A8A'),(170,'#A85A90'),(350,'#E07A84'),(510,'#FFA66E'),(650,'#FFC98A')): G.fill(R4(-200,yy,2400,1500),cl)
        G.fill(ell(1240,770,330,330),'#FFE3A0',.4);G.fill(ell(1240,770,250,250),'#FFF1B8');G.fill(poly([(-100,800),(300,720),(520,720),(600,800)]),'#8A4A78');G.fill(poly([(1560,800),(1640,690),(1900,690),(2000,800)]),'#8A4A78');G.fill(R4(-200,796,2400,500),'#5A3458');G.fill(poly([(1200,800),(1290,800),(700,1100),(-200,1100),(-200,1000)]),'#7A4A6A')
        def schatten(f): k=skia.Paint();k.setColorFilter(skia.ColorFilters.Blend(col(D),skia.BlendMode.kSrcIn));c.saveLayer(None,k);f();c.restore()
        def zug():
            c.save();c.translate(x,y);c.scale(s,s);saurierchen(c,430,0,1.5,t,1);Pi(c).line([(250,-110),(360,-110)],8.,sm=False);auto(c,0,0,1.,0.,t,ph=t*.3,stein=1,fahrer=lambda c:(c.save(),c.translate(-110,-24),chef(c,dict(lid=(.5,.5),hr=(110.,-150.)),t=t),c.restore(),c.save(),c.translate(20,-24),chef(c,dict(dame=1,kn=-.2,head=(30.,-196.)),t=t),c.restore()));c.restore()
        schatten(zug);[herz(G,x+20+12*sin(t*.2+i),y-300*s-((t*1.6+i*24)%72),1.1,'#FFF1B8',a=1-((t*1.6+i*24)%72)/80.) for i in range(3)]
        def zwei(): an(c,300,1130,1.5,sag,dict(ur=1,hr=(20.+30*sin(t*.35),-400.),ar=-1.5,kr='offen',br=1.,nei=.1,muetze=1.),t);an(c,640,1130,1.5,dime,dict(ur=1,hr=(90.+20*sin(t*.7),-240.),ar=-1.3,kr='offen'),t)
        schatten(zwei)
    return board(go)
# ================================================================== 21  the fly (0-110)
def libelle(c,x,y,s,t,a=0.,greift=0.):
    """what it used to be"""
    G=Pi(c,4.);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);w=sin(t*2.6)
    for sg,o in((-1,.5),(1,0.)):
        for u in(-20,50): G.group([(blob([(u,-20,0),(u-40+sg*30,-150-90*w),(u-60+sg*170,-250-150*w),(u+20+sg*190,-210-140*w),(u+40+sg*40,-80-40*w)]),'#CFE6EA')],[(blob([(u,-20,0),(u-10+sg*60,-150-90*w),(u+sg*120,-210-140*w)]),'#A9CBD6')],lw=3.)
    G.group([(tube([(-60,0),(-180,10+10*sin(t*.3)),(-320,30+22*sin(t*.3-.6)),(-430,60+30*sin(t*.3-1.2))],[34,24,20,12]),'#4F8F7A')],[(poly([(-90-i*70,-60),(-66-i*70,-60),(-66-i*70,90),(-90-i*70,90)]),'#F2B93B') for i in range(6)]);G.group([(ell(0,0,90,54),'#4F8F7A')],[(ell(-20,24,90,40),'#356A5C')])
    for i,u in enumerate((-30,10,50)): h=(u+20+(60*(1-greift)),130+10*sin(t*.5+i));G.group([(tube([(u,40),(u-26,90),h],[8,7,5]),'#46505E')])
    G.group([(ell(110,-6,52,46),'#D8523E')]);[G.group([(ell(112+dx,-30,34,40,.3),'#B8E0C0')],[(ell(100+dx,-14,30,34,.3),'#7FB89A')]) for dx in(-14,34)];[G.fill(ell(122+dx,-44,8,10),'#FFFFFF') for dx in(-14,34)];G.line([(130,24),(150,30),(160,20)],4.);c.restore()
def f3(t):
    X=1240;krach_=t>=16;kn_=EASE['pop'](lin(16,20,t));z=EASE['snap'](lin(38,41,t))*(1-EASE['soft'](lin(45,50,t)));rein=t>=44;gross=EASE['pop'](lin(66,76,t));weg=EASE['in'](lin(88,108,t))
    sy=GY+20+(44*kn_ if krach_ else 0)
    p,sp=ring(t,2160,GY-430,56,36)
    if 36<=t<58: u=EASE['in'](lin(38,56,t));p=(lerp(p[0],1350,u),lerp(p[1],GY-200,u)+30*sin(t*1.1));sp=[(p[0]+i*lerp(4,26,u),p[1]-i*2) for i in range(9)]
    SITZ=dict(pel=(0.,-96.),chest=(-8.,-222.),head=(16.,-302.),fl=(64.,0.,0.),fr=(92.,0.,0.),hl=(40.,-110.),hr=(70.,-106.),nei=.4)
    S_=Sag([(0,dict(SU,**SITZ,px=.6,py=-.1,lid=(.6,.6),mund='grins')),(17,dict(SU,**SITZ,px=.2,py=.4,lid=(-.05,-.05),mund='o',brow=6.),2,'snap'),(24,dict(SU,**{**SITZ,'nei':.1},px=.9,py=-.7,lid=(.5,.5),mund='traurig'),4,'soft'),(34,dict(SU,**{**SITZ,'nei':-.15},px=.9,py=-.8,lid=(.2,.2),mund='zu'),5,'soft'),(50,dict(SU,**{**SITZ,'nei':.3},px=-.4,py=-.1,lid=(.4,.4),mund='schief'),5,'soft'),(64,dict(SU,**{**SITZ,'nei':-.2},px=-.2,py=-1.,lid=(-.1,-.1),pr=.5,mund='o',brow=14.),3,'snap')],x=2010.,y=lambda t:sy,sc=1.42)
    D_=Dime([(0,dict(DU,px=.8,py=-.1,lid=(.4,.4),mund='grins',pel=(0.,-86.),fl=(30.,-10.,.2),fr=(54.,-8.,.2),hl=(30.,-90.),hr=(56.,-90.))),(17,dict(DU,px=-.2,py=.5,lid=(-.05,-.05),mund='zaehne',pel=(0.,-70.),fl=(40.,0.,0.),fr=(60.,0.,0.),hl=(-40.,-120.),hr=(80.,-120.),kl='offen',kr='offen',brow=8.),2,'snap'),(26,dict(DU,px=.4,py=-.9,lid=(.2,.2),mund='zu',pel=(0.,-60.),fl=(40.,0.,0.),fr=(60.,0.,0.),hl=(20.,-60.),hr=(50.,-60.)),4,'soft'),(48,dict(DU,px=-.9,py=.0,lid=(.1,.1),mund='zu',pel=(0.,-60.),fl=(40.,0.,0.),fr=(60.,0.,0.),hl=(20.,-60.),hr=(50.,-60.)),3,'snap'),(63,dict(DU,px=-.4,py=-1.,kn=-.3,lid=(-.15,-.15),pr=.45,mund='schrei',brow=16.,pel=(0.,-60.),fl=(40.,0.,0.),fr=(60.,0.,0.),hl=(-30.,-170.),hr=(80.,-170.),kl='offen',kr='offen',al=-1.8,ar=-1.),2,'snap')],x=2290.,y=lambda t:sy+4,sc=1.42)
    def go(c):
        sh=ruckeln(t,16,58,68,s=16.);NAH(c,t,[(24,36,1.7,2140-X,560)],lerp(1.06,.80,sm(56,70,t)),lerp(2060,1880,sm(56,70,t))-X+sh[0],lerp(620,470,sm(56,70,t))+sh[1])
        c.save();platz(c,X,t,1.0,laufen=-max(0,t-58)*.6 if t>=58 else 0,a=lerp(0.,-1.,EASE['snap'](lin(58,64,t))),heb=-1. if t>=58 else 1.,hebab=1,loch=1.,licht=1. if not(58<=t<70 and (t//4)%2) else .4,wackel=1.6*(58<=t<70),bank_=False);c.translate(-X,0);laterne(c,2440,GY-6,1.);h=EASE['soft'](lin(88,108,t))*900
        G=Pi(c,3.4)
        if not krach_: bank(c,2150,GY+4)
        else: [G.group([(poly([(2150+u,GY+14),(2150+u+130*sg,GY+14-50*kn_*(1 if sg<0 else 1)),(2150+u+130*sg,GY-4-50*kn_),(2150+u,GY-4)]),'#C98A5A')]) for u,sg in((0,-1),(0,1))];staub(c,2150,GY+30,lin(16,28,t),70.,'#B59AA8','#8A728E')
        if t<92 or 1:
            c.save();c.translate(0,-h);S_.draw(c,min(t,95),**({'zu':[((p[0]-2010)/1.42*0+ (190+130*z),-360.*0-330-40*z)]} if 0 else {}));D_.draw(c,min(t,95));c.restore()
        if 38<=t<50: k=S_.at(t)['head'];o=(2010+(k[0]+148)*1.42,sy+(k[1]-26)*1.42);e=(o[0]+170*z,o[1]-60*z);G.group([(tube([o,((o[0]+e[0])/2,(o[1]+e[1])/2-14),e],[9,9,12]),'#E87A86')])
        t<56 and fliege(c,*p,t,1.7,sp)
        if t>=62: lx=lerp(970,2150,EASE['soft'](lin(68,86,t)));ly=lerp(GY-300,GY-900,gross)+lerp(0,330,EASE['soft'](lin(74,88,t)))-h;c.save();M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-3000,-4000,5000,GY-396 if t<72 else 4000));c.clipPath(M,True);libelle(c,lx,ly,1.5,t,-.5*(1-lin(64,76,t))-.25*weg,1. if t>84 else 0.);c.restore()
        c.restore()
        if t>=104: Pi(c).fill(R4(-900,-900,4000,3200),LI,lin(104,109,t))
    return board(go)
SZ=[(a1,104),(a2,92),(b1,116),(b2,72),(b3,78),(c1,96),(c3,60),(c2,66),(b4,78),(d1,116),(d2,69),(d3,84),(d4,88),(e1a,76),(e1b,39),(e1c,92),(e2,62),(e3,146),(f1,142),(f2,66),(f3,110)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}neu_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'neu.txt','w').write(''.join(f"file 'neu_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'neu.txt','-c','copy',OUT+'neu.mp4'])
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
