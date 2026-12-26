"""neun.py: "What's under hole nine". python3 neun.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/neun.mp4
Two are paid by the hour to sweep leaves. Neither wants to, so they play for it. So the ball is gone, so somebody puts his nose in the hole. But that's a nose as well"""
from riese import *
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
def NAH(c,t,L,*g):
    """a cut inside a shot. L: [(from, to, how close, x, y)], g: where the camera is the rest of the time"""
    for a,b,z,x,y in L:
        if a<=t<b: return KZ(c,z*(1+.0012*(t-a)),x,y)
    KZ(c,*g)
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.24),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def halt(t,*H):
    for a,d in H:
        if t>=a+d: t-=d
        elif t>=a: return a
    return t
def staub(c,x,y,u,r=40.,cl='#EBDDB2',cd='#C9B27E',seed=1):
    if not 0<u<1: return
    G=Pi(c,2.8);R=random.Random(seed);P=[(x+sg*r*(a+1.6*u),y-r*b*(.5+u)) for sg in(-1,1) for a,b in((.3,.25),(.9,.5),(1.5,.2))];G.group([(ell(p[0],p[1],r*(1-u)*R.uniform(.5,.85),r*(1-u)*R.uniform(.45,.75)),cl) for p in P],[(R4(x-6*r,y-r*.12,12*r,r),cd)])
def klatsch(c,x,y,d,r=90.,n=9,cl='#FFFBEA',w=9.):
    """something hits something: short lines, and gone"""
    if 0<=d<7: G=Pi(c);[G.line([polar((x,y),a,r*(.5+.16*d)),polar((x,y),a,r*(.8+.26*d))],w*(1-d/7.)+1.5,cl,(.9,.3),sm=False) for a in [i*2*pi/n+.2 for i in range(n)]]
def eile(c,t,cl='#FFF6DC',n=10,a=.8,y0=80,y1=1000,v=130,vert=False):
    G=Pi(c)
    for i in range(n):
        R=random.Random(i);y=R.uniform(y0,y1);x=(R.uniform(0,2700)-t*v*R.uniform(.8,1.3))%2900-500;l=R.uniform(200,460);G.line([(x,y),(x+l,y)] if not vert else [(y*1.9,x),(y*1.9,x+l)],R.uniform(4,9),cl,(.1,.8),a,sm=False)
def glitzer(c,x,y,d,s=30.):
    if 0<=d<12: k=sin(pi*d/12.)*s;G=Pi(c);G.fill(poly([(x,y-k),(x+k*.18,y-k*.18),(x+k,y),(x+k*.18,y+k*.18),(x,y+k),(x-k*.18,y+k*.18),(x-k,y),(x-k*.18,y-k*.18)]),'#FFFFFF')
def besen(G,x,y,a=0.,s=1.):
    """(x,y): the lower end, a: how it leans"""
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(tube([(0,-40),(0,-270)],[6,6],sm=False),'#D9A05A')]);G.group([(poly([(-14,-66),(14,-66),(44,0),(-44,0)]),'#E3B84E')],[(poly([(6,-70),(20,-70),(50,4),(14,4)]),'#B98A36'),(R4(-60,-62,120,9),'#C9583A')]);[G.line([(k*18,-6),(k*8,-44)],2.,sm=False) for k in(-1,0,1)];c.restore()
def ballchen(G,x,y,r=15.,a=0.,sx=1.,sy=1.):
    G.group([(ell(x,y,r*sx,r*sy),'#FBF7EA')],[(ell(x+r*.5,y+r*.55,r,r),'#D8D2C0')],lw=2.8);[G.fill(ell(*polar((x,y),a+k*2.1,r*.5),1.9,1.9),'#B9B29C') for k in range(3)]
def schlaeger(G,a_,w,l=150.,s=1.,cl='#C9583A'):
    """from the hand a_ into the direction w"""
    e=polar(a_,w,l*s);b=polar(a_,w+pi,34*s);G.group([(tube([b,e],[4*s,4*s],sm=False),'#D8D6CE')],lw=2.6);G.group([(tube([b,a_],[7*s,7*s],sm=False),'#4A3436')],lw=2.6);G.group([(tube([polar(e,w-pi/2,8*s),polar(e,w-pi/2,-34*s)],[9*s,8*s],sm=False),cl)],lw=2.8)
def hh(q,g='hr'): return q[g]
Q_=lambda A,t:{a:b for a,b in A.pre(t).items() if a[0]!='_'}
# ================================================================== 1  all of it (0-78)
def a1(t):
    ZE=lambda x,y,a,**k:dict(hr=(x,y),ar=a,kr='zeig',br=-1. if x>0 else 1.,mund='offen',lid=(.2,.2),brow=8.,**k)
    B_=Chef([(0,dict(ZE(150,-180,-.1),kn=.06,px=.9)),(16,dict(ZE(120,-120,.5),kn=.16,px=.8,py=.6),4,'snap'),(28,dict(ZE(-130,-230,pi+.3),kn=-.16,px=-.9,py=-.2),5,'snap'),(42,dict(hl=(140.,-150.),al=-.2,hr=(60.,-90.),ar=.5,kr='faust',kl='griff',mund='zu',lid=(.3,.3),brow=0.,px=.9),6,'pop'),(60,dict(hl=(64.,-96.),al=.5,hr=(56.,-90.),ar=.5,lid=(.6,.6),px=.9,kn=.0,mund='zu'),6,'soft')],x=lambda t:560.-190*sm(66,78,t),y=GY+130,sc=1.25)
    fol=lambda t:(.9,.2) if t<18 else (.4,.9) if t<32 else (-.9,.2) if t<46 else (.8,.6)
    S_=Sag([(0,lambda t:dict(px=fol(t)[0],py=fol(t)[1],lid=(.45,.45),nei=.45+.22*fol(t)[1],head=(26.+10*fol(t)[0],-352.),chest=(-6.+5*fol(t)[0],-268.))),(48,dict(px=.5,py=.9,lid=(.3,.3),nei=.55,mund='schief')),(62,dict(px=-.95,py=.5,lid=(.35,.35),nei=.4,hr=(-130.,-190.),ar=pi-.2,kr='zeig',br=1.),5,'snap')],x=1120.,y=GY+110,sc=1.08,face=-1)
    D_=Dime([(0,lambda t:dict(px=fol(t+2)[0],py=fol(t+2)[1],lid=(.2,.2),kn=.18*fol(t+2)[1]-.08,head=(52.+8*fol(t+2)[0],-150.),nei=.08*fol(t+2)[0])),(48,dict(px=.6,py=.4,mund='schmoll',lid=(.3,.3))),(62,dict(px=.9,py=-.7,kn=-.12,hr=(130.,-190.),ar=-.3,kr='zeig',br=-1.,mund='grins',lid=(.1,.1)),4,'pop')],x=1500.,y=GY+120,sc=1.12,face=-1)
    wurf=U('in',66,74,t)
    def go(c):
        NAH(c,t,[(38,60,2.05,690,720)],1.26+.05*sm(0,60,t),1010,640);platz(c,330,t,sand=0.,matte_=dict(leer=True));S_.draw(c,t);D_.draw(c,t);q=B_.pre(t);h=B_.welt(t,q['hl']) if t>=42 else None;B_.draw(c,t,vor=(lambda G,q,w:w=='hinten' and besen(G,q['hl'][0]+4,q['hl'][1]+150,.05*sin(t*.2),1.)) if 42<=t<62 else None)
        if t>=62: besen(Pi(c),735+20*sm(62,66,t),GY+96,.02*sin(t*.3)+.10*math.exp(-(t-62)*.2)*sin((t-62)*.8),1.25)
        laub(c,330,1.,True);flug(c,t,26)
    return board(go)
# ================================================================== 2  the time it takes (0-54)
def a2(t):
    dr=pi*EASE['pop'](lin(10,20,t));z=EASE['pop'](lin(28,33,t));d=max(0,t-30)
    def go(c):
        KZ(c,1.62-.12*sm(24,34,t),1130,GY-170);platz(c,0,t,uhr=False,matte_=dict(leer=t<30,dx=0. if t<30 else 60*math.exp(-d*.07)*cos(d*.42)));G=Pi(c)
        c.save();c.translate(1230,GY-78-64-46*sin(pi*lin(10,20,t)));c.rotate(math.degrees(dr));c.translate(0,64);sanduhr(c,0,0,.02+.05*sm(20,54,t) if t>=16 else .985,1.24,t=t);c.restore()
        u=sm(0,8,t)-sm(20,27,t)
        if u>.02: w=(1230+40*0,GY-142-46*sin(pi*lin(10,20,t)));a_=(w[0]-60-(1-u)*560,w[1]-10-(1-u)*180);G.group([(tube(schlauch((a_[0]-420,a_[1]-230),a_,-.12),[24,22,20,20]),TF)]);hand(G,a_,.05,TF,'griff' if 6<t<21 else 'offen',1.75)
        if 24<=t<30: v=lin(24,30,t);c.save();c.translate(lerp(700,911,v),GY-190-150*sin(pi*v*.8)+90*v);c.rotate(-80*v);chef(c,dict(lid=(1.,1.),hr=(60.,-190.),hl=(80.,-180.),fl=(-30.,-10.,.3),fr=(40.,-20.,-.3)),t=t);c.restore()
        30<=t<44 and flug(c,(t-30)*2,14,seed=8,x0=560,x1=1300,y0=GY-560,y1=GY-60,vy=9.);laub(c,0,1.,True)
    return board(go)
# ================================================================== 3  not me (0-70)
def b1(t):
    sch=EASE['snap'](lin(40,45,t));kipp=1.52*EASE['in'](lin(46,55,t));nb=max(0,t-55)
    S_=Sag([(0,dict(px=.7,py=.9,lid=(.35,.35),nei=.75)),(14,dict(px=.95,py=.2,lid=(.4,.4),nei=.35),4,'soft'),(26,dict(px=-.7,py=-.9,lid=(.25,.25),nei=-.10,rus=.1,mund='o'),5,'soft'),(56,dict(px=.7,py=.9,lid=(.5,.5),nei=.8,mund='zu'),4,'soft')],x=lambda t:640.-120*EASE['snap'](lin(40,45,t)),y=lambda t:GY+120-26*sin(pi*lin(40,45,t)),sc=1.15)
    D_=Dime([(0,dict(px=.8,py=.5,lid=(.15,.15))),(14,dict(px=.95,py=-.5,lid=(.3,.3),kn=-.10),3,'snap'),(27,dict(px=-.9,py=-.8,lid=(.1,.1),kn=-.25,mund='o'),3,'snap'),(56,dict(px=.8,py=.9,lid=(.2,.2),mund='schmoll'),3,'snap')],x=lambda t:1290.+110*EASE['snap'](lin(41,46,t)),y=lambda t:GY+126-34*sin(pi*lin(41,46,t)),sc=1.18,face=-1)
    def go(c):
        sh=ruckeln(t,55,s=6.);NAH(c,t,[(13,20,2.9,700,610),(20,27,2.9,1205,825)],1.36,960+sh[0],690+sh[1]);platz(c,1240,t,sand=.05);S_.draw(c,t);D_.draw(c,t);G=Pi(c);w=.06*sin(t*.22)*(t<40)+.10*sin((t-40)*.8)*(40<=t<46);besen(G,965,GY+116,w+kipp-(.10*math.exp(-nb*.3)*abs(sin(nb*.9)) if t>=55 else 0),1.3);laub(c,1240,1.,True);staub(c,1180,GY+112,lin(55,66,t),40.)
        if t>=55: R=random.Random(1);[blatt(G,1180+R.uniform(-170,170)+R.uniform(-3,3)*nb,GY+104-R.uniform(9,15)*nb+.75*nb*nb,nb*.3+i,1.5,LAUB[i%5]) for i in range(16) if nb<20]
        flug(c,t+80,22)
        for x,f in((520+176,-1),(1296,1)):                       # both whistle
            if 28<=t<54 and (t//3+f)%3!=0: k=(t-28)%14;G.line([(x+f*(10+k*3),GY-380+(150 if f>0 else 0)-k*5),(x+f*(20+k*3),GY-392+(150 if f>0 else 0)-k*5),(x+f*(30+k*3),GY-384+(150 if f>0 else 0)-k*5)],4.,'#FFFFFF')
    return board(go)
# ================================================================== 4  or (0-40)
def b2(t):
    D_=Dime([(0,dict(px=.0,py=.6,lid=(.2,.2),mund='zu',hr=(70.,-40.),hl=(-40.,-40.),kr='griff')),(4,dict(px=.4,py=-.1,lid=(.25,.25),w=.55,mund='grins',hr=(136.,-206.),ar=-1.2,kr='griff',br=-1.,kn=.05,brow=3.),4,'pop'),(20,dict(px=-.6,py=-.4,lid=(.2,.2),w=.55,mund='zaehne',hr=(136.,-196.),ar=-1.2,kr='griff',hl=(-70.,-190.),al=-1.6,kl='griff',bl=1.,kn=-.05,brow=6.),4,'pop')],x=830.,y=1400,sc=3.1)
    def go(c):
        KZ(c,1.0+.05*sm(4,40,t),960,540);c.save();c.translate(0,140);platz(c,1500,t,sand=.05);c.restore()
        c.save();c.translate(1560,1560);c.scale(-2.7,2.7);sag(c,dict(px=.8,py=.6,lid=(.5,.5) if t<26 else (.25,.25),nei=.5+.2*sm(24,30,t)),t=t);c.restore() if 1 else None
        def vor(G,q,w):
            if w=='vorn': x,y=polar(q['hr'],-1.2,34);ballchen(G,x,y,20.,t*.05)
            if w=='hinten' and t>=20: schlaeger(G,q['hl'],-1.75,170,1.1)
        D_.draw(c,t,vor=vor);p=D_.welt(t,(150,-250));glitzer(c,p[0]+20,p[1]-20,t-8,70.)
    return board(go)
# ================================================================== 5  this is how it's done (0-84)
def wackel(t,*W):
    """he gets ready with everything he's got. W: (from, to, how fast, how far)"""
    return sum(k*sin((t-a)*f)*sin(pi*lin(a,b,t)) for a,b,f,k in W)
def b3(t0):
    t=halt(t0,(67,3));w=wackel(t,(8,24,.75,16),(28,44,1.1,22),(47,57,1.9,26));sw=EASE['soft'](lin(58,64,t));hit=EASE['in'](lin(64,67,t));nach=EASE['out'](lin(67,72,t));sp=lin(70,84,t)
    wa=lerp(lerp(1.35,1.35+2.7,sw),.55,hit)-1.9*nach-0;hx,hy=lerp(lerp(96,-20,sw),110,hit)+(-30)*nach,lerp(lerp(-74,-190,sw),-80,hit)-120*nach
    D_=Dime([(0,lambda t:dict(pel=(-6.+w*1.0,-58.+abs(w)*.15),nei=.20-w*.006,head=(50.-w*.4,-138.),fl=(-46.,0.,0.),fr=(34.,0.,0.),hl=(hx-6,hy+4),hr=(hx,hy),al=.8,ar=.8,kl='griff',kr='griff',bl=1.,br=-1.,px=.9,py=.55,lid=(.2,.2) if t<48 else (1.,.25),w=.4,mund='schmoll' if t<64 else 'schrei')),(68,lambda t:dict(pel=(10.,-64.),nei=.0,head=(56.,-156.),hl=(hx-6,hy+4),hr=(hx,hy),al=-1.,ar=-1.,kl='griff',kr='griff',fl=(-46.,0.,0.),fr=(34.,0.,0.),px=.9,py=-.3,lid=(0.,0.),mund='o',brow=6.),2)],x=900.,y=GY+66,sc=1.45)
    S_=Sag([(0,dict(px=.8,py=.6,lid=(.4,.4),nei=.55,rus=.5)),(24,dict(px=.8,py=.6,lid=(.55,.55),nei=.55,rus=.5),8,'soft'),(44,dict(px=.8,py=.6,lid=(.75,.75),nei=.7,rus=.6),8,'soft'),(68,dict(px=.95,py=.0,lid=(.1,.1),nei=.2,rus=.2,brow=6.),3,'snap')],x=440.,y=GY+90,sc=1.2)
    def go(c):
        sh=ruckeln(t,67,s=20.);KZ(c,1.30+.28*sm(44,58,t)-.28*sm(66,70,t),760+sh[0]+110*sm(44,58,t)-20*sm(66,70,t),690+60*sm(44,58,t)-60*sm(66,70,t)+sh[1]);platz(c,1000,t,sand=.07);S_.draw(c,t);G=Pi(c);ty=GY+44
        if t<67: ballchen(G,1056,ty,17.)
        else: d=t-67;d<9 and ballchen(G,1056+d*110,ty-d*4,17.,d,1.6,.7);d<6 and [G.line([(1056+d*110-60,ty+k*12-d*4),(1056+d*20,ty+k*12)],6.,'#FFFFFF',(.9,.1),sm=False) for k in(-1,0,1)]
        def vor(G,q,wo): wo=='mitte' and schlaeger(G,q['hr'],wa,120.)
        D_.draw(c,t,vor=vor);klatsch(c,1056,ty,t-67,120.);laub(c,1000,1.,True);flug(c,t+140,20)
        1<=t-64<=4 and G.line([polar((900+30,GY-60),a,215) for a in np.linspace(-2.6,.75,9)[:3+2*(t-64)]],16.,'#FFFFFF',(.2,1.),.7)
    return board(go)
# ================================================================== 6  where it goes (0-66)
def b4(t):
    bx=1350+1400*(1-(1-lin(0,34,t))**1.9)+72*lin(34,46,t);hu=lambda v:150*math.exp(-((v-2945)/190.)**4) if abs(v-2945)<420 else 0.;fall=lin(50,54,t);bx=bx+38*EASE['soft'](lin(46,51,t));by=GY-4-hu(bx)*.86-16;X=bx-900 if t<30 else lerp(bx-900,2050,sm(30,44,t));z=1.0+.55*sm(32,46,t)
    def go(c):
        KZ(c,z,lerp(960,2860-X,sm(32,46,t)),lerp(600,GY-190,sm(32,46,t)));sh=ruckeln(t,18,s=8.);c.translate(*sh);platz(c,X,t,sand=.08,sails=t*.12);G=Pi(c);x=bx-X
        drin=1846<bx<1962
        if fall<1 and not drin:
            if fall>0: M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-100,-900,3000,GY-32-150+14));c.save();c.clipPath(M,True)
            ballchen(G,x,by-14*0+(70*fall*fall) if fall>0 else by-(24*abs(sin(t*.9))*(t<30)),17.,bx*.03,1+.5*(t<20),1-.25*(t<20));fall>0 and c.restore()
            t<26 and [G.line([(x-40-i*8,by+k*11),(x-190+i*30,by+k*11)],5.,'#FFFFFF',(.9,.1),.9,sm=False) for i,k in enumerate((-1,0,1))]
        klatsch(c,2866-X,GY-186,t-54,60.,7);laub(c,X,1.,True);staub(c,1980-X,GY,lin(18,27,t),34.)
    return board(go)
# ================================================================== 7  yes (0-56)
def b5(t):
    P=[dict(hl=(-60.,-250.),hr=(110.,-250.),al=-1.8,ar=-1.3,nei=-.18,head=(38.,-160.),mund='schrei',fl=(-60.,0.,0.),fr=(50.,0.,0.),lid=(1.,1.)),dict(pel=(-26.,-52.),nei=.30,head=(80.,-126.),hl=(30.,-60.),hr=(120.,-70.),al=.4,ar=.2,mund='zaehne',w=.5,fl=(-56.,0.,0.),fr=(30.,0.,0.)),dict(pel=(24.,-58.),nei=-.30,head=(20.,-164.),hl=(-110.,-110.),hr=(20.,-240.),al=2.8,ar=-1.6,mund='zaehne',w=.5,fl=(-30.,0.,0.),fr=(60.,0.,0.)),dict(pel=(-26.,-52.),nei=.30,head=(80.,-126.),hl=(10.,-240.),hr=(130.,-100.),al=-1.5,ar=.2,mund='schrei',fl=(-56.,0.,0.),fr=(30.,0.,0.)),dict(pel=(24.,-58.),nei=-.30,head=(20.,-164.),hl=(-110.,-110.),hr=(20.,-240.),al=2.8,ar=-1.6,mund='zaehne',w=.5,fl=(-30.,0.,0.),fr=(60.,0.,0.)),dict(pel=(0.,-60.),nei=.10,head=(60.,-146.),hr=(150.,-150.),ar=.0,kr='zeig',hl=(10.,-90.),kl='flach',al=.2,mund='lach',lid=(.1,.1),px=.9,w=.2)]
    sp=120*sin(pi*lin(2,12,t))
    D_=Dime([(0,P[0])]+[(12+i*6,P[1+i],3,'snap') for i in range(4)]+[(38,P[5],4,'pop')],x=620.,y=lambda t:GY+110-120*sin(pi*lin(2,12,t)),sc=1.4)
    S_=Sag([(0,dict(px=.8,py=.4,lid=(.45,.45),nei=.45)),(18,dict(px=.8,py=.5,lid=(.97,.97),nei=.6),4,'soft'),(26,dict(px=.8,py=.5,lid=(.5,.5),nei=.6),4,'soft'),(34,dict(px=.2,py=.9,pel=(-10.,-116.),chest=(60.,-210.),head=(110.,-262.),nei=1.1,lid=(.6,.6),hr=(110.,-60.),ar=1.4,br=-1.),8,'soft'),(46,dict(px=.7,py=.1,lid=(.55,.55),nei=.5,hr=(96.,-190.),ar=-.9,kr='griff',br=-1.,mund='traurig'),6,'soft')],x=1290.,y=GY+110,sc=1.2,face=-1)
    def go(c):
        NAH(c,t,[(17,30,2.9,1215,600)],1.34,950,680);platz(c,1330,t,sand=.10)
        def vor(G,q,w): t>=42 and w=='mitte' and besen(G,q['hr'][0]-4,q['hr'][1]+176,-.06,1.)
        t<42 and besen(Pi(c),1165,GY+104,-1.45,1.2);S_.draw(c,t,vor=vor);D_.draw(c,t);laub(c,1330,1.,True);flug(c,t+200,20);staub(c,620,GY+116,lin(12,22,t),40.)
        t>=38 and [Pi(c).line([(860+i*20,GY-130+i*26-14*i*i*0),(890+i*18,GY-140+i*34)],5.,'#FFFFFF') for i in(-1,0,1) if (t//4)%2]
    return board(go)
# ================================================================== 8  give it back (0-62)
def huegelclip(c,xa,xb,y):
    """what's below the front rim of a hole can't be seen"""
    p=skia.Path();p.addRect(skia.Rect.MakeLTRB(xa,y,xb,y+400));c.clipPath(p,skia.ClipOp.kDifference,True)
HY=GY-32-150+8                                                   # how high hole nine is
def b6(t):
    D_=Dime([(0,lambda t:dict(pel=(0.,-46.),nei=.9,head=(98.,-86.),kn=.35,hr=(116.+10*sin(t*.9),20.+12*sin(t*.63)),ar=1.5,br=-1.,hl=(40.,-20.),al=1.5,mund='zaehne',lid=(1.,.3),px=-.4,py=-.8,fl=(-40.,0.,0.),fr=(10.,0.,.0))),(20,dict(pel=(0.,-56.),nei=.3,head=(70.,-130.),hr=(80.,-110.),ar=-1.4,kr='offen',br=-1.,hl=(30.,-60.),px=.6,py=.6,lid=(.1,.1),mund='traurig'),4,'snap'),(30,dict(pel=(0.,-46.),nei=.9,head=(100.,-70.),kn=.7,hr=(80.,-20.),ar=1.4,hl=(60.,-10.),px=.9,py=.9,lid=(1.,0.),mund='o'),4,'snap'),(42,dict(pel=(0.,-60.),nei=-.05,head=(44.,-152.),hr=(130.,20.),ar=1.2,kr='zeig',hl=(-120.,-170.),al=pi+.1,kl='zeig',bl=1.,px=-.9,py=-.2,lid=(.1,.1),mund='grins',w=.4),4,'pop')],x=2790.-2100,y=GY-182,sc=1.12)
    S_=Sag([(0,dict(px=.8,py=-.1,lid=(.5,.5),nei=.35)),(46,dict(px=.95,py=.95,lid=(.15,.15),nei=.35,brow=6.),4,'snap'),(54,dict(px=.9,py=-.1,lid=(.55,.55),nei=.2,mund='traurig'),4,'soft')],x=2360.-2100,y=GY+100,sc=1.18)
    def go(c):
        KZ(c,1.46,560,630);platz(c,2100,t,sand=.13);S_.draw(c,t,vor=lambda G,q,w:w=='mitte' and besen(G,-96,-6,-.10,1.));c.save();huegelclip(c,2822-2100,2899-2100,HY+3);D_.draw(c,t);c.restore();G=Pi(c);laub(c,2100,1.,True);flug(c,t+260,18)
        if 42<=t<58: a,b=(556,GY-374),(490,GY-290);[G.fill(ell(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-20*sin(pi*u),5,5),'#FFFFFF') for u in np.arange(0,min(1.,(t-42)/7.)+.01,.2)]
    return board(go)
# ================================================================== 9  in (0-44)
IN_=dict(pel=(-20.,-118.),chest=(96.,-226.),head=(200.,-268.),nei=1.50,rus=.06,hl=(110.,-150.),hr=(150.,-160.),al=.3,ar=.3,kl='flach',kr='flach',bl=1.,br=-1.,fl=(-60.,0.,0.),fr=(10.,0.,0.),bauch=.3)
def c1(t):
    S_=Sag([(0,dict(pel=(-20.,-124.),chest=(40.,-256.),head=(110.,-330.),nei=.8,rus=.4,hl=(110.,-150.),hr=(140.,-160.),al=.3,ar=.3,kl='flach',kr='flach',br=-1.,lid=(.5,.5),px=.8,py=.9)),(8,lambda t:dict(IN_,head=(198.+3*sin(t*.8),-266.+22*sin(t*.55)*(t>22)),lid=(.55,.55) if t<30 else (.25,.25),px=.7*sin(t*.35),py=-.5),9,'soft')],x=2620.-2100,y=GY+70,sc=1.18)
    D_=Dime([(0,lambda t:dict(px=-.8,py=.4,lid=(.25,.25),hl=(-44.,-86.),hr=(46.,-84.),al=2.4,ar=.4,kl='faust',kr='faust',bl=-1.,br=1.,fr=(26.,0.,-.35*abs(sin(t*.55))),mund='schmoll'))],x=3085.-2100,y=GY-150,sc=1.0,face=-1)
    def go(c): KZ(c,1.42,760,600);platz(c,2100,t,sand=.16,l1=48.);D_.draw(c,t);c.save();huegelclip(c,2812-2100,2909-2100,HY+3);S_.draw(c,t);c.restore();laub(c,2100,1.,True);flug(c,t+320,16)
    return board(go)
# ================================================================== 10  what's down there (0-60)
def c2(t):
    def go(c):
        G=Pi(c,4.);zu=.16*sin(pi*lin(34,40,t))+.22*sin(pi*lin(44,50,t))+.42*EASE['soft'](lin(53,60,t));G.fill(R4(0,0,1920,1080),'#4A262E');wl=lambda y:470+60*sin(y*.006+.6)+300*zu*sin(pi*clamp(y/1080.));wr=lambda y:1450+50*sin(y*.007+2.)-300*zu*sin(pi*clamp(y/1080.));Y=range(-20,1121,60)
        G.fill(poly([(wl(y),y) for y in Y]+[(wr(y),y) for y in reversed(Y)]),'#7A3E44');G.fill(poly([(wl(y)+90,y) for y in Y]+[(wr(y)-90,y) for y in reversed(Y)]),'#9A5452');G.fill(poly([(740,-20),(1180,-20),(1060,620),(880,620)]),'#F6E2B8',.16)
        [G.line([(wl(y),y),(wl(y)-60,y+26)],7.,'#3A1C24') for y in range(80,1100,170)];[G.line([(wr(y),y),(wr(y)+60,y+26)],7.,'#3A1C24') for y in range(150,1100,170)]
        zx=lambda k:960+260*sin(t*.16+.4)*k*(t<30)+(lerp(120,10,sm(30,36,t))*k if t>=30 else 0);tip=(zx(1.),lerp(180,700,EASE['soft'](lin(2,18,t)))+40*sin(t*.4)*(t<36));bx,by=990,800
        def haar(x,y,sg,l,i):                                    # hairs. he couldn't know
            d=hypot(tip[0]-(x+sg*l*.7),tip[1]-y);k=math.exp(-(d/170.)**2);z=.5*k*sin(t*1.7+i)+.25*(t>=34)*sin(t*2.3+i);G.line([(x,y),(x+sg*l*.5,y-26+40*k),(x+sg*l,y+30+70*z)],15.,'#2E161C',(1.,.15))
        for i,(y,l) in enumerate(((210,250),(400,300),(590,270),(760,330),(930,260))): haar(wl(y)-8,y,1,l,i);haar(wr(y+70)+8,y+70,-1,l*.95,i+7)
        if t<53: ballchen(G,bx,by-(8*sin(t*2.) if 36<=t<44 else 0),44.,.3)
        Z=[(960,-60),(960+90*sin(t*.2),tip[1]*.35),((960+tip[0])/2-70*sin(t*.23),tip[1]*.7),tip]
        if 36<=t<53: Z=[(960,-60),(940,300),(1010,600),(1070,780),(1010,870),(925,820),(950,735)]
        t<53 and G.group([(tube(Z,[34]*(len(Z)-1)+[40]),'#E87A86')],[(tube([add(p,(16,6)) for p in Z],[20]*len(Z)),'#C95A6A')],lw=5.)
        53<=t and (lambda v:(G.group([(tube([(960,-60),(960,-60+500*(1-v))],[34,40]),'#E87A86')],lw=5.)))(lin(53,57,t));t>=53 and ballchen(G,bx,by,44.,.3)
    return board(go,'#4A262E')
# ================================================================== 11  it breathes in (0-66)
def c3(t):
    na=.35*sin(pi*lin(4,10,t))+.5*sin(pi*lin(14,21,t))+1.*EASE['soft'](lin(28,52,t));l2=38*(1+.35*sin(pi*lin(4,10,t))-.45*sin(pi*lin(11,14,t))+.55*sin(pi*lin(14,21,t))+.75*sm(28,40,t));zg=sm(28,50,t);ru=1 if t<52 else 0
    S_=Sag([(0,lambda t:dict(IN_,lid=(.4,.4),px=.2)),(12,lambda t:dict(IN_,lid=(.05,.05),px=.95,py=.2),3,'snap'),(28,lambda t:dict(IN_,lid=(0.,0.),px=.9,py=.0,pr=.7,muetze=1.-.35*zg,fl=(-60.-30*zg,-16*zg,.4*zg),fr=(10.-20*zg,-8*zg,.3*zg),head=(200.+5*sin(t*1.9)*zg,-268.),schw=(120.,-160.),ohr=-1.2*zg),6,'soft')],x=2620.-2100,y=GY+70,sc=1.18)
    D_=Dime([(0,dict(px=-.9,py=.5,lid=(.2,.2),mund='schmoll')),(8,dict(px=-.3,py=.95,lid=(0.,0.),mund='zu',brow=6.,head=(48.,-154.)),3,'snap'),(20,dict(px=-.3,py=.95,lid=(-.1,-.1),pr=.6,mund='o',brow=12.,head=(40.,-164.),nei=-.1),3,'snap'),(31,lambda t:dict(pel=(0.,-84.-26*sm(31,46,t)),nei=1.25*sm(31,46,t),head=(56.+30*sm(31,46,t),-150.+60*sm(31,46,t)),fl=(-70.-40*sm(31,46,t),-90*sm(31,46,t),1.2*sm(31,46,t)),fr=(-40.-60*sm(31,46,t),-60*sm(31,46,t),1.2*sm(31,46,t)),hl=(100.,-120.),hr=(104.,-96.),al=0.,ar=0.,kl='griff',kr='griff',mund='zaehne',lid=(-.1,-.1),pr=.6,muetze=1.-.4*zg,px=-.5,ohr=-1.*zg,brow=8.),5,'soft')],x=lambda t:3085.-2100+(76 if t>=31 else 0)*sm(31,35,t),y=GY-140,sc=1.0,face=-1)
    def go(c):
        z=1.42-.22*sm(26,46,t);KZ(c,z,lerp(760,800,zg),600,.03*sin(t*1.3)*zg*ru);platz(c,2100,t if ru else 52,sand=.18,nase=na,l1=48*(1+.1*na),l2=l2,sog=(2990,1.25*zg) if t>=28 else None);D_.draw(c,min(t,58));c.save();huegelclip(c,2812-2100,2909-2100,HY+3-12*na);S_.draw(c,min(t,58));c.restore();G=Pi(c)
        if t<50: laub(c,2100,1.-.75*zg,True)
        if 30<=t<52:                                             # everything goes in there
            R=random.Random(t//2)
            for i in range(34): R=random.Random(i);u=((t-30)*.055*R.uniform(.8,1.3)+R.random())%1.;a=R.uniform(-2.9,.3);r=950*(1-u)**1.4;x,y=polar((3030-2100,HY-10),a,r);blatt(G,x,y,a+u*5,1.6*(1-u*.4),LAUB[i%5])
            [G.line([polar((930,HY-10),a,260+R.uniform(0,300)+((t*37+i*90)%300)*-1+300),polar((930,HY-10),a,480+R.uniform(0,300)-((t*37+i*90)%300)+300)],5.,'#FFF6DC',(.3,.9),.6,sm=False) for i,a in enumerate(np.linspace(-2.8,.1,11))]
        if t>=52: blatt(G,1240-60*sin((t-52)*.2),GY-420+(t-52)*7,sin((t-52)*.3),1.9,LAUB[2])
    return board(go)
# ================================================================== 12  bless you (0-40)
def c4(t0):
    t=halt(t0,(2,4))
    def go(c):
        sh=ruckeln(t,2,s=60.);KZ(c,lerp(1.05,.62,EASE['out'](lin(2,12,t))),lerp(860,700,lin(2,12,t))+sh[0],lerp(600,330,EASE['out'](lin(2,12,t)))+sh[1]);platz(c,2100,t,sand=.18,nase=-.35*(t>=2)*math.exp(-(t-2)*.12)*cos((t-2)*.7),l1=48+16*math.exp(-max(0,t-2)*.1)*(t>=2),l2=38+22*math.exp(-max(0,t-2)*.1)*(t>=2),laub_=0.,flag=False);G=Pi(c,5.);d=t-2
        if d>=0:
            for x,s_ in((760,-1),(930,1)):                       # out of both
                h=1700*EASE['out'](lin(0,5,d));w=lerp(150,30,lin(8,24,d));a_=1-lin(14,26,d)
                a_>0 and [G.fill(poly([(x-34*k,HY),(x+34*k,HY),(x+(w*2.6)*k+s_*170,HY-h),(x-(w*2.6)*k+s_*170,HY-h)]),cl,a_*q) for k,cl,q in((1.25,'#FFF6DC',.55),(.8,'#FFFFFF',.75))]
            for i in range(230): R=random.Random(i);x0=760 if i%2 else 930;a=-pi/2+R.gauss(.0,.42)+(-.12 if i%2 else .12);v=R.uniform(40,125);d_=d-R.uniform(0,5);X_,Y_=x0+cos(a)*v*d_*.8,HY+sin(a)*v*d_+.9*d_*d_*.6;d_>0 and blatt(G,X_,Y_,d_*.5+i,R.uniform(1.6,2.8),LAUB[i%5])
            for x,cl,s_ in((760,'#D8523E',-1),(930,'#F2B93B',1)): fahne(G,x+s_*d*26,HY-d*74+d*d*.9,cl,t,a=s_*d*.35) if d<26 else None
            q=dict(fl=(-80.,-40.,.6),fr=(70.,-60.,-.5),hl=(-130.,-330.),hr=(120.,-350.),kl='offen',kr='offen',al=-2.2,ar=-.9,lid=(-.1,-.1),pr=.5,mund='schrei',nei=-.6+.5*sin(d*.8),rus=-.4,muetze=.3,brow=10.);c.save();c.translate(720-d*17,HY+80-d*84+d*d*1.05);c.rotate(-d*17);c.translate(0,200);sag(c,q,t=t);c.restore()
            c.save();c.translate(1000+d*15,HY-20-d*96+d*d*1.2);c.rotate(d*26);c.translate(0,90);dime(c,dict(fl=(-60.,-20.,.6),fr=(50.,-30.,-.6),hl=(-90.,-190.),hr=(120.,-190.),kl='offen',kr='offen',al=-2.4,ar=-.6,lid=(-.1,-.1),pr=.5,mund='schrei',muetze=.3,brow=10.),t=t);c.restore();ballchen(G,900+d*30,HY-d*120,18.)
        else:
            c.save();c.translate(3085-2100+76,GY-140);c.scale(-1,1);dime(c,dict(pel=(0.,-110.),nei=1.25,head=(86.,-90.),fl=(-110.,-90.,1.2),fr=(-100.,-60.,1.2),hl=(100.,-120.),hr=(104.,-96.),al=0.,ar=0.,kl='griff',kr='griff',mund='zaehne',lid=(-.1,-.1),pr=.6,muetze=.6,px=-.5,ohr=-1.),t=t);c.restore();fahne(G,3054-2100,HY-2,'#F2B93B',t);fahne(G,2884-2100,HY-2,'#D8523E',t);c.save();huegelclip(c,712,809,HY+3);c.translate(520,GY+70);c.scale(1.18,1.18);sag(c,dict(IN_,lid=(0.,0.),px=.9,pr=.6),t=t);c.restore()
    return board(go)
# ================================================================== 13  look at that (0-62)
def c5(t):
    fs=EASE['in'](lin(0,8,t));liegt=8<=t<26
    B=((14,0.),(22,120.),(28,60.),(32,0.));by=0.
    if t<14: by=900*(1-EASE['in'](lin(4,14,t)))
    elif t<22: by=130*sin(pi*lin(14,22,t))
    elif t<28: by=56*sin(pi*lin(22,28,t))
    S_=Sag([(0,dict(rot=1.50,dy=-58.,lid=(1.,1.),nei=-1.32,rus=-.05,hl=(-70.,-420.),hr=(60.,-430.),al=-1.6,ar=-1.4,kl='offen',kr='offen',fl=(-40.,-16.,.6),fr=(30.,-24.,.6))),(24,dict(pel=(0.,-100.),chest=(-20.,-226.),head=(16.,-306.),px=.5,lid=(.2,.2)),9,'pop'),(38,dict(px=-.9,lid=(.1,.1),nei=.3,brow=5.),3,'snap'),(46,dict(px=.95,py=.1,lid=(.3,.3),mund='zu',nei=.3),3,'snap'),(52,dict(px=.95,py=.1,lid=(.35,.35),mund='grins',nei=.2,unten=.15),5,'soft')],x=lambda t:430.+230*sm(24,33,t),y=lambda t:GY+110-1100*(1-EASE['in'](lin(0,8,t))),sc=1.18)
    D_=Dime([(0,dict(kugel=1.,rot=0.)),(33,dict(kugel=0.,px=.6,lid=(0.,0.),mund='o',brow=8.),4,'pop'),(40,dict(px=-.9,lid=(0.,0.),mund='o',brow=8.),3,'snap'),(47,dict(px=.9,py=-.5,lid=(.1,.1),mund='zu'),3,'snap'),(52,dict(px=.9,py=-.5,lid=(.2,.2),mund='zaehne',w=.25,unten=.15),4,'pop')],x=lambda t:1330.-0*t,y=lambda t:GY+118,sc=1.22,face=-1)
    def go(c):
        sh=ruckeln(t,8,14,s=22.);KZ(c,1.24,980+sh[0],640+sh[1]);platz(c,1000,t,sand=.22,laub_=0.);S_.draw(c,t,muetze=-9.+10*lin(26,41,t));c.save();c.translate(0,-by);D_.draw(c,t,**({'rot':t*.55} if t<33 else {'muetze':-9.+10*lin(33,47,t)}));c.restore();staub(c,660,GY+120,lin(8,20,t),80.);staub(c,1330,GY+120,lin(14,24,t),46.);G=Pi(c)
        for i,(x,y,a) in enumerate(((420,GY-20,38),(1050,GY-10,42),(1530,GY-30,46),(820,GY+60,50),(1240,GY-250,44))): glitzer(c,x,y,t-a,44.)
    return board(go)
# ================================================================== 14  why's it getting so airy (0-64)
def insel_(c,X,t,**k): c.save();platz(c,X,t,insel=True,hinten=False,laub_=0.,**k);franse(Pi(c,3.4),max(-300,-300-X),3490-X,GY+200,l=60);c.restore()
def d1(t):
    tf=1500*EASE['soft'](lin(12,58,t))**1.25
    S_=Sag([(0,dict(px=.95,py=.2,lid=(.3,.3),mund='grins',nei=.2,hr=(70.,-250.),ar=-1.2,kr='offen',br=-1.,unten=.15)),(5,dict(px=.95,py=.0,lid=(.25,.25),mund='grins',nei=.15,hr=(192.,-286.),ar=-.9,kr='flach',br=1.,unten=.15),4,'snap'),(26,dict(px=.2,py=.9,lid=(.1,.1),mund='grins',nei=.15,hr=(192.,-286.),ar=-.9,kr='flach',br=1.),3,'soft'),(38,dict(px=-.9,py=.6,lid=(0.,0.),mund='zu',nei=.1,hr=(192.,-286.),ar=-.9,kr='flach',br=1.,brow=8.),3,'snap'),(48,dict(px=.0,py=.0,pr=.55,lid=(-.1,-.1),mund='o',nei=.05,rus=.1,hr=(192.,-286.),ar=-.9,kr='flach',br=1.,brow=14.),3,'snap')],x=760.,y=GY+110,sc=1.25)
    D_=Dime([(0,dict(px=.9,py=-.6,lid=(.2,.2),mund='zaehne',w=.25,hr=(40.,-200.),ar=-1.2,kr='offen')),(5,dict(px=.9,py=-.5,lid=(1.,1.),mund='lach',hr=(136.,-222.),ar=-1.,kr='flach',br=-1.,fl=(-50.,10.,.4),fr=(-6.,14.,.5),nei=-.2,head=(44.,-162.)),3,'snap'),(28,dict(px=.2,py=.9,lid=(.1,.1),mund='zaehne',hr=(136.,-272.),ar=-1.,kr='flach',br=-1.,nei=-.1),3,'snap'),(40,dict(px=.9,py=.7,lid=(0.,0.),mund='zu',hr=(136.,-272.),ar=-1.,kr='flach',br=-1.,brow=6.),3,'snap'),(50,dict(px=.0,py=.0,pr=.5,lid=(-.1,-.1),mund='o',hr=(136.,-272.),ar=-1.,kr='flach',br=-1.,brow=14.),3,'snap')],x=1190.,y=lambda t:GY+118-90*sin(pi*lin(3,13,t)),sc=1.30,face=-1)
    def go(c):
        sh=ruckeln(t,8,s=8.);NAH(c,t,[(47,64,2.25,965,680)],1.42,985+sh[0]+1.5*sin(t*1.9)*(14<t<58),660+sh[1]+1.5*cos(t*2.3)*(14<t<58));platz(c,1000,t,tief=tf,sand=.24,laub_=0.);G=Pi(c)
        for i in range(5): y=-300+((i*330+tf*1.6)%1700)-150;x=(260,1500,700,1750,1050)[i];t>16 and G.fill(uni([ell(x,y,150,40),ell(x+80,y-30,84,48),ell(x-70,y-18,70,34)]),'#FDF4DE',.95) if y<GY-190 else None
        if 30<=t<52:                                             # a bird. going down
            y=lerp(-120,GY-130,lin(30,52,t));f=sin(t*1.3);G.group([(blob([(1010,y),(1050,y-16),(1096,y-10),(1110,y+4),(1080,y+16),(1030,y+14)]),'#5A6A86'),(poly([(1016,y+2),(976,y-14),(984,y+16)]),'#46546C')],lw=2.8);G.group([(blob([(1040,y,0),(1036,y-60*f),(1070,y-74*f),(1078,y,0)]),'#7488A8')],lw=2.8);G.fill(ell(1098,y-3,3,3),LI)
        S_.draw(c,t);D_.draw(c,t);klatsch(c,1008,GY-262,t-8,130.)
    return board(go)
# ================================================================== 15  it wasn't a hill (0-92)
def grube(c,x,y,b=1.,t=0):
    """what's left when it has got up. drawn before it"""
    G=Pi(c,4.);G.group([(ell(x,y,560*b,74*b),'#7C5945')],[(ell(x,y+26*b,540*b,70*b),'#5E4236')])
def d2(t):
    auf=.42*EASE['pop'](lin(4,22,t))+.58*EASE['pop'](lin(28,48,t));st=EASE['soft'](lin(52,64,t))*(1-EASE['soft'](lin(76,86,t)));bl=1.-.75*EASE['snap'](lin(66,70,t))
    q=dict(dy=2210*(1-auf),lid=lerp(.98,.35,sm(70,76,t)) if t<82 else .35 if t%34>2 else 1.,px=lerp(.2,.8,sm(80,86,t)),maul=.75*st,hl=(-900.-120*st,1500.-1700*st),hr=(330.+460*st,1540.-1500*st),al=1.6-3.2*st,ar=1.5-2.7*st,kipp=-.05*st+.03*sin(t*.3)*(t<50),nase=.0,brow=20*st)
    def go(c):
        sh=ruckeln(t,8,33,s=18.);KZ(c,1.0,960+sh[0]+2*sin(t*2.1)*(t<48),540+sh[1]);welt(c,0,t,880);gu=EASE['out'](lin(3,8,t));gu>0 and grube(c,870,948,.92*(.5+.5*gu));c.save();M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-100,-2000,2100,952));c.clipPath(M,True)
        c.save();c.translate(960,150);c.scale(.355,.355);riese(c,q,t,insel=dict(sand=.26,flag=False),obendrauf=lambda c:zwei(c,t));c.restore();c.restore()
        G=Pi(c,4.);p=blob([(320,1000,0),(340,946),(430,966),(560,990),(870,1004),(1180,990),(1310,962),(1400,944),(1440,1000,0),(1500,1100,0),(300,1100,0)]);rand_(G,p,99 if t<5 else 0)
        for i in range(30):                                      # what falls off
            R=random.Random(i);t0=R.uniform(6,48);d=t-t0;x=R.uniform(560,1240);y0=lerp(880,190,min(1.,auf))+R.uniform(0,500)*auf;0<d<22 and G.group([(poly([(x-9,y0+d*d*1.3),(x+4,y0-9+d*d*1.3),(x+11,y0+6+d*d*1.3)]),ERD)],lw=2.2)
        staub(c,870,956,lin(6,22,t),110.,'#D9B48E','#B58C68');staub(c,870,956,lin(30,46,t),130.,'#D9B48E','#B58C68',3)
    return board(go)
def rand_(G,p,zu=0):
    """its front edge. zu: nobody would think there was a hole"""
    if zu>=99: G.fill(R4(-300,936,2600,300),GR);[G.line([(x,940),(x+4,926),(x+9,940)],3.,GRD,(1,.3),sm=False) for x in range(360,1400,46)];return
    G.group([(p,ER)],[(R4(200,1010,1500,200),ERD)]);G.fill(R4(-300,1030,2600,200),GR);G.fill(poly([(-300,960),(330,960),(300,1040),(-300,1040)]),GR);G.fill(poly([(2300,960),(1420,960),(1470,1040),(2300,1040)]),GR)
def zwei(c,t,x=2250,mode=0):
    """both, from far away, on the edge of it"""
    c.save();c.translate(x,GY+40);c.scale(1.2,1.2);sag(c,dict(px=.5,py=.9,lid=(0.,0.),pr=.6,nei=.7,hl=(-80.,-300.),hr=(70.,-300.),al=-2.,ar=-1.,kl='offen',kr='offen'),7.,t);c.restore();c.save();c.translate(x+330,GY+40);c.scale(-1.2,1.2);dime(c,dict(px=.5,py=.9,lid=(0.,0.),pr=.6,hl=(30.,-150.),hr=(90.,-140.),al=-1.,ar=-1.,mund='o'),7.,t);c.restore()
# ================================================================== 16  and he (0-42)
def oben(c,X,t,wolk=0.,**k):
    """up there: nothing behind but sky"""
    himmel(c,wolken=wolk,t=t);G=Pi(c)
    for i in range(5): x=(i*560-wolk*.8)%2900-450;y=GY+20+60*sin(i*2.);G.fill(uni([ell(x,y,240,60),ell(x+130,y-40,130,70),ell(x-110,y-26,110,54)]),'#FDF4DE',.95)
    platz(c,X,t,insel=True,hinten=False,**{'laub_':0.,**k})
def d3(t):
    a=.05*sin(t*.16)
    def go(c):
        KZ(c,1.72,1080,GY-160,a);oben(c,0,t,t*8,uhr=False,matte_=dict(dx=70*sin(t*.16)),flag=False);x=1230+22*sin(t*.16-.5);sanduhr(c,x,GY-78,.40+.0009*t,1.0,t=t);G=Pi(c)
        for i in range(3):                                       # asleep: three little bubbles
            u=((t+i*14)%42)/42.;G.group([(ell(830+70*sin(t*.16)+u*60+14*sin(t*.3+i),GY-220-u*170,6+13*u,6+13*u),'#FFFFFF')],lw=2.4)
    return board(go)
# ================================================================== 17  one, two, three (0-150)
def d4(t0):
    ST=(12,50,90);t=t0;hop=sum(-math.exp(-(t-a)*.16)*abs(sin((t-a)*.42))*(26+10*i) for i,a in enumerate(ST) if t>=a);X=420+0*t
    # the hourglass
    u1=lin(12,30,t);ux,uy=(1230-X,GY-78) if t<12 else (lerp(1230-X,1449,u1),GY-78-330*sin(pi*u1*.86)+130*u1)
    D_=Dime([(0,dict(px=-.6,py=-.2,lid=(0.,0.),mund='o',brow=8.)),(14,dict(px=.6,py=-.9,lid=(-.1,-.1),mund='schrei',kn=-.2,brow=10.),2,'snap'),(20,dict(pel=(-20.,-60.),nei=1.2,head=(80.,-70.),fl=(-130.,-60.,1.),fr=(-120.,-30.,1.),hl=(130.,-60.),hr=(140.,-40.),al=-.3,ar=-.1,kl='offen',kr='offen',mund='zaehne',lid=(-.1,-.1),pr=.6),3,'snap'),(30,dict(pel=(-20.,-42.),nei=1.35,head=(84.,-54.),fl=(-130.,-6.,1.2),fr=(-124.,-2.,1.2),hl=(110.,-20.),hr=(126.,-14.),al=-.6,ar=-.6,kl='offen',kr='offen',mund='zaehne',lid=(.0,.0),py=-.9),2,'snap'),(42,dict(px=.7,py=.2,lid=(.1,.1),hl=(70.,-100.),hr=(78.,-90.),al=0.,ar=0.,kl='flach',kr='flach',mund='zaehne'),5,'pop'),(52,dict(px=-.8,py=-.9,lid=(-.1,-.1),hl=(70.,-100.),hr=(78.,-90.),al=0.,ar=0.,kl='flach',kr='flach',mund='o',brow=10.),2,'snap'),(92,lambda t:dict(tripp(t,7.,46.),hl=(60.,-190.),hr=(80.,-180.),al=-1.,ar=-.8,kl='offen',kr='offen',px=.0,py=-.95,kn=-.3,mund='schrei',lid=(-.1,-.1)),3,'snap'),(108,dict(pel=(0.,-44.),head=(56.,-120.),hl=(-30.,-196.),hr=(90.,-196.),al=-1.4,ar=-1.4,kl='flach',kr='flach',fl=(-60.,0.,0.),fr=(50.,0.,0.),mund='zaehne',lid=(1.,1.),w=.3,sq=.9),2,'snap'),(126,dict(pel=(0.,-54.),head=(56.,-138.),hl=(-30.,-204.),hr=(90.,-204.),al=-1.4,ar=-1.4,kl='flach',kr='flach',px=-.7,py=-.6,lid=(.1,.1),mund='zaehne'),6,'soft')],x=lambda t:1420.-X+300*(EASE['out'](lin(18,34,t)))-(610*sm(92,107,t)),y=lambda t:GY+110-110*sin(pi*lin(18,30,t)),sc=1.12,face=lambda t:1 if t<92 else -1)
    mx,my=1900-X,GY-248;u2=lin(50,66,t);sx,sy=(lerp(mx,1270-X+90,u2),my-250*sin(pi*u2)+40*u2)
    S_=Sag([(0,dict(px=.8,py=.2,lid=(0.,0.),mund='zu',brow=6.)),(14,dict(px=.9,py=-.5,lid=(-.05,-.05),mund='o',brow=10.),3,'snap'),(52,dict(px=.95,py=-.9,lid=(-.1,-.1),nei=-.3,rus=-.2,mund='o',brow=12.),2,'snap'),(62,dict(px=.95,py=-.6,lid=(-.1,-.1),nei=-.45,rus=-.3,chest=(16.,-262.),head=(60.,-344.),mund='zu'),2,'snap'),(72,dict(px=.6,py=.6,lid=(.45,.45),nei=.3,rus=.4,hr=(90.,-210.),ar=-.6,kr='griff',mund='grins'),5,'soft'),(92,lambda t:dict(schlurf(t,13.,80.),px=-.3,py=-.95,nei=-.3,rus=-.1,hl=(40.,-330.),hr=(90.,-320.),al=-1.2,ar=-1.,kl='offen',kr='offen',lid=(-.1,-.1),mund='schrei',brow=10.),3,'snap'),(108,dict(pel=(0.,-96.),chest=(-10.,-214.),head=(10.,-296.),nei=.2,hl=(50.,-250.),hr=(110.,-246.),al=-.4,ar=-.4,kl='flach',kr='flach',br=1.,lid=(1.,1.),mund='traurig'),2,'snap'),(126,dict(pel=(0.,-120.),chest=(-6.,-256.),head=(20.,-340.),nei=.6,hl=(50.,-250.),hr=(110.,-246.),al=-.4,ar=-.4,kl='flach',kr='flach',br=1.,px=.7,py=.8,lid=(.3,.3),mund='zu'),6,'soft')],x=lambda t:1180.-X-390*sm(92,106,t),y=GY+104,sc=1.14)
    # and the boss
    u3=lin(90,109,t);cx,cy=lerp(911-X,(930-X)+30,u3),GY-120-560*sin(pi*u3*.93)+0*u3
    def go(c):
        sh=ruckeln(t,*ST,s=26.);z=1.26-.26*sm(88,96,t)+.40*sm(112,124,t);KZ(c,z,lerp(lerp(930,1020,sm(48,56,t)),660,sm(90,106,t))+sh[0],lerp(660,560,sm(88,96,t))+110*sm(112,124,t)+sh[1]+hop*.7,.035*sin(t*.081-.9))
        liegt=t<90;oben(c,X,t,t*22,uhr=False,matte_=dict(leer=not liegt,dx=50*sin(t*.081*1)+30*math.exp(-max(0,t-90)*.1)*sin(t*.7)*(t>=90)),flag=False,sails=t*.05+(.9*lin(50,60,t)),**{}) if t<50 else oben(c,X,t,t*22,uhr=False,matte_=dict(leer=not liegt,dx=50*sin(t*.081)+40*math.exp(-max(0,t-90)*.1)*sin(t*.7)*(t>=90)),flag=False,sails=t*.05,muehle3=True)
        G=Pi(c)
        def fluegel(x,y,a,s=1.):                                 # one of its sails
            c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);c.translate(-86,0);G.group([(tube([(0,0),(150,0)],[5,4],sm=False),ST)]);G.group([(poly([(36,4),(148,4),(148,42),(36,34)]),'#F6EDD6')],[(poly([(36,20),(150,24),(150,44),(36,40)]),'#D9C7A0')],lw=2.6);[G.line([(r_,4),(r_,38)],2.) for r_ in(74,111)];c.restore()
        def vs(G,q,w):
            if w=='vorn' and 72<=t<92: h=q['hr'];c.save();c.translate(h[0]+10,h[1]-40);fluegel(0,0,-1.2,.95);c.restore()
        ztip=None
        if 58<=t<74: p=S_.at(t);K_=(S_.x(t)+p['head'][0]*1.14,S_.y(t)+p['head'][1]*1.14);v=EASE['snap'](lin(59,65,t))*(1-.75*EASE['soft'](lin(67,73,t)));ziel=(1300-X+190,GY-420) if t>=65 else (sx,sy);nase=(K_[0]+165,K_[1]-104);ztip=(lerp(nase[0],ziel[0],v),lerp(nase[1],ziel[1],v))
        def chef_(x,y,a): c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(1.12,1.12);c.translate(0,92);chef(c,dict(lid=(1.,1.),hr=(76.,-60.),hl=(66.,-40.),al=1.2,ar=1.2,fl=(-10.,14.,.6),fr=(34.,16.,.6),kn=.25,bart=2*sin(t*.3)),t=t);c.restore()
        if t<12: sanduhr(c,ux,uy,.44,.95,t=t)
        S_.draw(c,t,vor=vs,**({'zu':[((ztip[0]-S_.x(t))/1.14-0,(ztip[1]-S_.y(t))/1.14)]} if 0 else {}))
        if ztip: G.group([(tube([nase,lerp2(add(nase,(0,-14)),ztip,.5),ztip],[8,8,11]),'#E87A86')]);
        if t>=109: chef_(960-X+14+0,GY-196+(-8 if t<112 else 0)+14*math.exp(-(t-109)*.3)*cos((t-109)*.9),-1.45+.03*sin(t*.2))
        D_.draw(c,t,vor=(lambda G,q,w:w=='vorn' and 42<=t<92 and sanduhr(c,q['hr'][0]+22,q['hr'][1]+6,.46,.72,t=t)))
        if 12<=t<42: sanduhr(c,*((ux,uy) if t<30 else (D_.x(t)+138*1.12,GY+92-30*(1-lin(30,33,t)))),.45,.95,a=(6.28*EASE['soft'](u1) if t<30 else 0),t=t)
        if t>=92: sanduhr(c,1640-X,GY+118,.47,.86,t=t)
        if 50<=t<74: fluegel(*((sx,sy) if t<66 else (ztip[0]+10,ztip[1]-10)),t*.55 if t<66 else -.8)
        if 90<=t<109: chef_(cx,cy,-1.3-2*pi*EASE['soft'](u3))
        klatsch(c,960-X,GY-150,t-109,120.);klatsch(c,D_.x(30)+120,GY+40,t-30,80.) if t<40 else None;t<76 and klatsch(c,*(ztip or (0,-900)),t-66,70.);staub(c,1640-X,GY+116,lin(30,42,t),40.)
    return board(go)
# ================================================================== 18  a hat (0-70)
def d5(t):
    hut=EASE['pop'](lin(10,15,t))*(1-EASE['snap'](lin(33,37,t)));lid=lerp(1.,.62,sm(16,22,t))-.4*sm(26,31,t) if t<34 else 1.;X=0
    S_=Sag([(0,dict(chest=(20.,-250.),head=(60.,-330.),nei=.8,hl=(120.,-170.),hr=(150.,-170.),al=-.2,ar=-.2,kl='flach',kr='flach',br=1.,px=.8,py=.7,lid=(.3,.3))),(14,dict(chest=(-10.,-262.),head=(6.,-350.),nei=.6,hl=(60.,-300.),hr=(90.,-300.),al=-1.3,ar=-1.1,kl='offen',kr='offen',br=1.,px=.8,py=.8,lid=(-.1,-.1),pr=.6,mund='o',brow=10.),3,'snap'),(42,dict(chest=(0.,-250.),head=(20.,-330.),nei=.75,hl=(-40.,-130.),hr=(60.,-130.),px=.8,py=.7,lid=(.97,.97),mund='traurig'),6,'soft'),(50,dict(chest=(0.,-256.),head=(20.,-338.),nei=.75,hl=(-40.,-130.),hr=(60.,-130.),px=.8,py=.8,lid=(.35,.35)),3,'soft'),(57,dict(chest=(-6.,-268.),head=(16.,-356.),nei=.3,hl=(-40.,-130.),hr=(80.,-380.),ar=-1.4,kr='zeig',br=1.,px=.9,py=.3,lid=(-.05,-.05),mund='grins',brow=10.),3,'pop')],x=560.,y=GY+86,sc=1.05)
    D_=Dime([(0,dict(pel=(0.,-66.),head=(56.,-164.),hl=(100.,-170.),hr=(110.,-160.),al=-.3,ar=-.3,kl='flach',kr='flach',px=.8,py=-.1,mund='zaehne',lid=(.1,.1))),(14,dict(head=(40.,-166.),nei=-.1,hl=(20.,-200.),hr=(70.,-200.),al=-1.4,ar=-1.2,kl='offen',kr='offen',px=.8,py=-.3,mund='zaehne',lid=(-.1,-.1),pr=.55,brow=12.),2,'snap'),(31,dict(pel=(16.,-70.),head=(66.,-170.),nei=.15,hl=(40.,-140.),hr=(222.,-256.),ar=.3,kr='griff',br=1.,px=.8,py=-.5,mund='zaehne',lid=(0.,0.)),3,'snap'),(38,dict(pel=(0.,-60.),head=(52.,-152.),hl=(20.,-90.),hr=(70.,-90.),px=.8,py=-.3,mund='zaehne',lid=(.3,.3)),5,'soft'),(44,dict(pel=(0.,-52.),head=(52.,-138.),hl=(-20.,-60.),hr=(60.,-60.),px=.8,py=-.3,mund='o',lid=(1.,1.),sq=.94),5,'soft'),(60,dict(px=.95,py=-.9,kn=-.15,lid=(.0,.0),mund='zu'),3,'snap')],x=1020.,y=GY+104,sc=1.05,face=-1)
    def go(c):
        KZ(c,1.86+.05*sm(16,30,t),835,GY-190,.03*sin(t*.09));oben(c,X,t,t*10+900,uhr=False,flag=False,matte_=dict(dx=8*sin(t*.09),hut=hut,lid=lid,px=.8*sin((t-20)*.35) if t>=20 else 0.));S_.draw(c,t);D_.draw(c,t);G=Pi(c)
        for i in range(3):
            u=((t-38+i*14)%42)/42.;t>=40+i*8 and G.group([(ell(790+u*30+14*sin(t*.3+i),GY-190-u*150,5+11*u,5+11*u),'#FFFFFF')],lw=2.4)
    return board(go)
# ================================================================== 19  the same, only bigger (0-66)
def kopfbild(c,s,x,y,q,t,insel=None,drauf=None,wolk=0.,a=0.):
    """its head: own point (x,y) in the middle of the picture"""
    himmel(c,wolken=wolk,t=t);G=Pi(c)
    for i in range(4): X_=(i*640-wolk*.8)%2900-450;G.fill(uni([ell(X_,820,240,70),ell(X_+130,770,130,80),ell(X_-110,790,110,60)]),'#FDF4DE',.95)
    c.save();c.translate(960,540);c.rotate(math.degrees(a));c.scale(s,s);c.translate(-x,-y);riese(c,{'koerper':0,**q},t,6./s*1.05,insel={'flag':False,'muehle3':True,'uhr':True,'sand':.55,**(insel or {})},obendrauf=drauf);c.restore()
def d6(t):
    bl=EASE['snap'](lin(8,11,t))-EASE['snap'](lin(12,15,t));up=sm(18,24,t);duck=EASE['snap'](lin(21,24,t))*(1-EASE['pop'](lin(31,36,t)));zeig=EASE['snap'](lin(42,45,t))
    def drauf(c):
        c.save();c.clipRect(skia.Rect.MakeLTRB(0,-900,3500,GY+80));c.translate(1660,GY+130+320*duck);c.scale(1.35,1.35);sag(c,dict(chest=(0.,-250.),head=(16.,-326.),nei=.95 if t<40 else .5,rus=.4,px=.6 if t<40 else .9,py=.95 if t<40 else .2,lid=(.1,.1) if zeig<.5 else (1.,1.),hl=(110.,-330.) if zeig>.5 else (-90.,-96.),hr=(66.,-360.) if zeig>.5 else (100.,-96.),kl='flach',kr='griff',al=0.,ar=-1.4,br=1.,muetze=1.),t=t);c.restore()
        if zeig>.4: c.save();c.translate(1660,GY+130);c.scale(1.35,1.35);kappe(Pi(c),18,-352+8*(t<45),.05,1.30);c.restore()     # over the eyes
        c.save();c.clipRect(skia.Rect.MakeLTRB(0,-900,3500,GY+80));c.translate(2480,GY+120+260*duck);c.scale(-1.35,1.35);dime(c,dict(head=(52.,-152.+(12*abs(sin((t-52)*.8)) if t>=52 else 0)),px=.6 if t<42 else .9,py=.95 if t<42 else -.4,lid=(0.,0.),mund='zaehne' if t>=50 else 'zu',hl=(-20.,-60.),hr=(90.,-60.),brow=6. if t>=42 else 0.,w=.4 if t>=50 else 0.),t=t);c.restore()
    return board(lambda c:kopfbild(c,1.66,150,58,dict(lid=max(.0,.12+.85*max(0.,bl)),px=lerp(.7,-.1,up) if t<40 else -.1,py=lerp(.1,-.95,up),pr=1.1),t,drauf=drauf,wolk=t*10+1200,a=.02*sin(t*.09)))
# ================================================================== 20  who's the ball (0-76)
def band_(c,P,w=26,n=0.):
    """the carpet when it's in the air"""
    G=Pi(c);G.group([(tube(P,[w]*len(P)),TE)],[(tube([add(p,(4,w*.62)) for p in P],[w*.30]*len(P)),KA),(tube([add(p,(0,-w*.80)) for p in P],[w*.16]*len(P)),KA)])
def e1(t):
    X=1000;rr=EASE['pop'](lin(8,14,t));gib=EASE['soft'](lin(18,26,t));ku=t>=66
    S_=Sag([(0,dict(chest=(40.,-220.),head=(90.,-280.),nei=.9,hl=(120.,-40.),hr=(140.,-40.),al=.6,ar=.6,kl='griff',kr='griff',br=-1.,px=.7,py=.9,lid=(.2,.2))),(8,dict(chest=(-40.,-256.),head=(-20.,-340.),nei=.3,hl=(80.,-300.),hr=(110.,-300.),al=-.3,ar=-.3,kl='griff',kr='griff',br=1.,px=.8,py=.3,lid=(.1,.1),mund='schief'),4,'pop'),(18,dict(chest=(10.,-262.),head=(44.,-344.),nei=.55,hl=(-40.,-120.),hr=(230.,-150.),ar=.1,kr='griff',br=-1.,px=.9,py=.6,lid=(.35,.35)),6,'soft'),(30,dict(chest=(-6.,-268.),head=(20.,-352.),nei=.5,hl=(-40.,-120.),hr=(80.,-230.),ar=-1.2,kr='griff',br=-1.,px=.9,py=.6,lid=(.4,.4)),4,'snap'),(54,dict(chest=(-6.,-268.),head=(20.,-346.),nei=.75,hl=(-40.,-120.),hr=(80.,-230.),ar=-1.2,kr='griff',br=-1.,px=.9,py=.6,lid=(.62,.62)),5,'soft')],x=560.,y=GY+100,sc=1.2)
    D_=Dime([(0,dict(px=.9,py=.2,lid=(.1,.1))),(10,dict(px=.9,py=-.4,lid=(0.,0.),brow=6.),3,'snap'),(22,dict(px=.5,py=.6,lid=(.1,.1),hr=(80.,-110.),ar=0.,kr='griff',br=-1.,hl=(70.,-90.),al=0.,kl='griff'),4,'soft'),(34,dict(px=.9,py=-.9,lid=(-.1,-.1),pr=.6,brow=12.,hr=(80.,-110.),ar=0.,kr='griff',br=-1.,hl=(70.,-90.),al=0.,kl='griff',mund='o'),2,'snap'),(42,lambda t:dict(kn=.22*sin((t-42)*1.5),px=.8,py=-.6,lid=(0.,0.),brow=10.,hr=(80.,-110.),ar=0.,kr='griff',br=-1.,hl=(90.+22*sin((t-42)*1.5),-170.),al=-1.2,kl='offen',mund='zaehne'),2,'snap'),(58,dict(pel=(0.,-52.),px=.6,py=.3,lid=(.55,.55),hr=(80.,-96.),ar=0.,kr='griff',br=-1.,hl=(60.,-80.),al=0.,kl='griff',mund='schmoll'),5,'soft'),(66,dict(kugel=1.),1)],x=1090.,y=lambda t:GY+100-70*sin(pi*lin(63,69,t)),sc=1.25,face=-1)
    def go(c):
        sh=ruckeln(t,10,s=9.);NAH(c,t,[(33,42,2.9,1000,790),(42,50,2.7,680,590),(50,61,2.6,1010,790)],1.34,850+sh[0],700+sh[1],.012*sin(t*.09));oben(c,X,t,t*10+1700,uhr=False,matte_=dict(leer=False),flag=True,muehle3=True,kahl=(1300+260*rr) if t>=8 else None)
        def teppich():
            if t>=8:
                h=S_.welt(t,S_.at(t)['hr']) if t<27 else D_.welt(t,D_.at(t)['hr']) if not ku else (D_.x(t)-20,D_.y(t)-70);h=(h[0]+16*(t<27),h[1]);fu=(1590-X,GY-6);band_(c,[h,((h[0]+fu[0])/2-30+60*(t>=27),h[1]+90+10*sin(t*.4)),(fu[0]-60*(t<27)-(0),fu[1]-50),fu],24)
                (t<27) and hand(Pi(c,3.2),h,-.2,AFB,'griff',1.3)
        t>=27 and teppich()
        S_.draw(c,t,vor=(lambda G,q,w:w=='mitte' and schlaeger(G,q['hr'],1.35 if t>=30 else 0,170.,1.1)) if t>=30 else None);D_.draw(c,t,**({'rot':-.4} if ku else {}))
        t<27 and teppich()
        if ku: G=Pi(c);kappe(G,D_.x(t)-4,D_.y(t)-74*1.25-86*(1-EASE['in'](lin(69,75,t)))-84,.1,1.)
    return board(go)
# ================================================================== 21  this is how he does it (0-66)
def e2(t0):
    t=halt(t0,(52,4));X=1000;w=wackel(t,(4,24,.42,26),(26,42,.62,34));sw=EASE['soft'](lin(42,49,t));hit=EASE['in'](lin(49,52,t));nach=EASE['out'](lin(52,58,t));wa=lerp(lerp(1.15,1.15+2.9,sw),.62,hit)-2.2*nach;hx,hy=lerp(lerp(110,-60,sw),130,hit)-60*nach,lerp(lerp(-150,-330,sw),-140,hit)-220*nach
    S_=Sag([(0,lambda t:dict(pel=(w,-124.),chest=(16.-w*.6,-256.),head=(46.-w*.3,-336.+abs(w)*.2),nei=.85,rus=.5,bauch=1.+w*.02,hl=(hx-8,hy+6),hr=(hx,hy),al=.8,ar=.8,kl='griff',kr='griff',bl=1.,br=-1.,px=.9,py=.8,lid=(.4,.4) if t<30 else (.97,.45),mund='schief')),(50,lambda t:dict(pel=(10.,-128.),chest=(20.,-268.),head=(50.,-352.),nei=.3,rus=.2,hl=(hx-8,hy+6),hr=(hx,hy),al=-1.,ar=-1.,kl='griff',kr='griff',bl=1.,br=1.,px=.95,py=.0,lid=(.0,.0),brow=8.,mund='o'),2)],x=480.,y=GY+96,sc=1.3)
    def go(c):
        sh=ruckeln(t,52,s=34.);KZ(c,1.30+.2*sm(30,42,t)-.2*sm(50,54,t),780+sh[0],690+30*sm(30,42,t)+sh[1],.012*sin(t*.09));oben(c,X,t,t*10+2300,uhr=False,flag=True,muehle3=True,kahl=1560);G=Pi(c);bx,by=742,GY+20-54
        if t<52:
            c.save();c.translate(bx,by+3*sin(t*2.1)*(t>=26));c.rotate(-20);kugel(c,66,0.,G);c.restore();ang=1 if t>=26 else 0;[auge(G,bx+30+k*24,by-14,10,12,(-.9 if t%24<12 else .9)*ang or .8,-.2,0.,.7,GF) for k in(0,1)] if t>=22 else None;kappe(G,bx-6,by-58,.05,.95);band_(c,[(bx-30,by+20),(bx+60,by+76),(590+20,GY-2)],22)
        else:
            d=t-52;d<9 and [G.line([(bx+d*150-90,by+k*22),(bx+d*40,by+k*22)],8.,'#FFFFFF',(.9,.1),sm=False) for k in(-1,0,1)];d<8 and (lambda x:(c.save(),c.translate(x,by-d*3),c.scale(1.5,.72),kugel(c,66,d*1.2,G),c.restore(),band_(c,[(x-60,by),(x-200,by-30+20*sin(d)),(x-420,by+30)],20)))(bx+d*150);kappe(G,bx-6-d*6,by-58-d*30+d*d*2.2,-d*.5,.95)
        S_.draw(c,t,vor=lambda G,q,wo:wo=='mitte' and schlaeger(G,q['hr'],wa,150.,1.15));klatsch(c,bx-20,by,t-52,190.,11,w=13.)
        1<=t-49<=4 and G.line([polar((560,GY-130),a,250) for a in np.linspace(-2.7,.75,9)[:3+2*(t-49)]],22.,'#FFFFFF',(.2,1.),.7)
    return board(go)
# ================================================================== 22  through five, up nine (0-50)
def e3(t):
    bx=1500+1500*EASE['out'](lin(-14,30,t))**1. if 0 else lerp(1420,2945,lin(0,30,t));hu=lambda v:150*math.exp(-((v-2945)/190.)**4) if abs(v-2945)<420 else 0.;ab=t-30;by=GY-60-hu(bx)*.9
    if ab>0: bx=2945+ab*62;by=GY-60-135-ab*46+ab*ab*.55
    X=lerp(bx-820,2050,sm(20,32,t)) if t<32 else 2050+30*sm(32,50,t);z=1.16
    def go(c):
        sh=ruckeln(t,9,31,s=22.);KZ(c,z,960+sh[0],640+sh[1]-130*sm(28,44,t));mu=9<=t;oben(c,X,t,t*10+2900,uhr=False,flag=t<27,muehle3=True,sails=t*.1+(1.1*(t-9) if mu else 0),kahl=min(3420,bx+(0 if t<30 else 400)),falten=0.);G=Pi(c);x=bx-X
        eile(c,t,n=9,a=.7,y0=200,y1=900,v=150) if t<30 else None
        P=[(x-20,by+6)]+[(x-20-k*150,(lerp(by,GY-30-hu(bx-k*150)*.9,min(1.,k*.4)) if ab<=0 else by+ (GY-200-by)*min(1.,k/3.)*0+k*k*9*1.+k*ab*6*.6)-44*sin(t*.9-k*1.2)*(k>0)*(.6+.2*k)) for k in range(0,7)];band_(c,P,23)
        if not(1846<bx<1950): c.save();c.translate(x,by);c.rotate(math.degrees(-.5*min(1.,max(0,(bx-2700)/200.))*(ab<4)));c.scale(1.22,.84);kugel(c,62,bx*.016,G);c.restore()
        klatsch(c,1950-X,GY-60,t-10,150.);klatsch(c,2945-X,GY-220,t-31,110.)
        for k in range(8): d=t-9;R=random.Random(k);0<d<16 and G.group([(poly([(1900-X+R.uniform(-30,30)*d-9,GY-90-R.uniform(14,34)*d+1.8*d*d),(1900-X+R.uniform(-30,30)*d*0+R.uniform(-20,20)*d+8,GY-96-R.uniform(14,34)*d*0-24*d+1.8*d*d),(1900-X+R.uniform(-20,20)*d+4,GY-78-24*d+1.8*d*d)]),'#E9D3A6')],lw=2.2)
    return board(go)
# ================================================================== 23  good night (0-74)
def e4(t):
    # where the ball is, in the giant's numbers
    if t<12: u=lin(0,12,t);p=(lerp(540,1230,EASE['out'](u)),-90-230*sin(pi*u*.8)+230*u)
    elif t<26: u=lin(12,26,t);p=(1230-2250*EASE['soft'](u)**.9+0,140+70*sin(pi*u)*1.-0)
    else: p=(-1200,200)
    u=clamp((1000-p[0])/1900.) if 12<=t<26 else (0. if t<12 else 1.);bd=(0.,u) if t>=13 and u>0 else None;wieder=lin(34,44,t);sch=.28*sin((t-44)*.32)*math.exp(-max(0,t-44)*.03)
    zd=EASE['snap'](lin(44,48,t));mu=.0;gz=sm(62,74,t)
    q=dict(lid=0. if t<26 else 1.,px=clamp((p[0]-150)/500.,-1,1),py=clamp((p[1]-200)/260.,-1,1),pr=.7,brow=26*(1-sm(26,40,t))+12*zd,band=bd,maul=.10*sin(pi*lin(26,40,t))+.42*gz,kipp=-.05*sin(pi*lin(24,40,t))+.02*sin(t*.12),koerper=1)
    def go(c):
        def drauf(c): zwei_s(c,t,2500)
        kopfbild(c,.86,120,250,q,t,drauf=drauf,insel=dict(kahl=3420,flag=False),wolk=t*4+400);c.save();c.translate(960,540);c.scale(.86,.86);c.translate(-120,-250);G=Pi(c,6.)
        if t<26:
            if t<13: L=[p]+[(lerp(p[0],540,k/4.),lerp(p[1],-60,k/4.)-60*sin(pi*k/4.)*(1-.3*k/4)) for k in range(1,5)]
            else: L=[p,(p[0]+130,p[1]+14*sin(t)),(p[0]+260,p[1]+6)] if p[0]>900 else [p,(p[0]+70,p[1]+8),(p[0]+120,p[1]+6)]
            band_(c,L,34);t>=12 and p[0]>860 and band_(c,[(p[0]+240,p[1]),(1180,60),(1010,-20),(700,-60)],34);c.save();c.translate(*p);c.scale(1.12,.92);kugel(c,56,-t*.9,G);c.restore()
        if t>=34: baumel(c,(918,250),lerp(-1.6,.0,EASE['soft'](wieder))+sch,190,t,min(1.,wieder*1.4))
        c.restore()
    return board(go)
def zwei_s(c,t,x):
    c.save();c.translate(x,GY+40);c.scale(1.2,1.2);sag(c,dict(px=.9,py=.8,lid=(0.,0.),pr=.7,nei=.7,hl=(70.,-250.),hr=(100.,-250.),al=-.6,ar=-.4,kl='offen',kr='offen',mund='o'),6.,t);c.restore()
def baumel(c,o,a,l,t,zeigs=1.,mund='zaehne'):
    """what's left of the carpet, with him on the end of it"""
    e=(o[0]+l*sin(a),o[1]+l*cos(a));G=Pi(c,6.);G.group([(poly([(o[0]-52,o[1]),(o[0]+46,o[1]),(lerp(o[0],e[0],.6)+34,lerp(o[1],e[1],.6)),(e[0]+12,e[1]),(e[0]-12,e[1]),(lerp(o[0],e[0],.6)-34,lerp(o[1],e[1],.6))]),TE)],[(poly([(o[0]+20,o[1]),(o[0]+60,o[1]),(e[0]+30,e[1]),(e[0]+2,e[1])]),TED)]);c.save();c.translate(*e);c.rotate(math.degrees(-a*.8+.12*sin(t*.5)));c.scale(-.56,.56);c.translate(-30,232);dime(c,dict(hl=(24.,-236.),hr=(36.,-230.),al=-1.5,ar=-1.5,kl='griff',kr='griff',fl=(-30.+16*sin(t*.9),6.,.6),fr=(26.-16*sin(t*.9),0.,.4),px=.5,py=.6,lid=(-.05,-.05),pr=.6,mund=mund,brow=10.,muetze=0.),6.5,t);c.restore();return e
# ================================================================== 24  don't breathe in (0-78)
def e5(t):
    ma=.42+.62*EASE['soft'](lin(0,14,t))-1.04*EASE['in'](lin(38,47,t));sog=EASE['soft'](lin(12,26,t));zz=lin(32,37,t);hoch=EASE['in'](lin(38,46,t))
    q=dict(lid=1.,band=(0.,1.),maul=max(0.,ma)+.10*abs(sin((t-54)*.5))*(54<=t<70),kipp=-.10*sm(0,14,t)*(1-sm(38,48,t))+.05*sm(50,78,t),brow=30*sm(0,14,t)*(1-sm(40,50,t)),koerper=1)
    a_=-1.15*sog+.10*sin(t*1.7)*sog*(t<34)+.15*sin(t*.4)*(1-sog)
    def go(c):
        sh=ruckeln(t,47,s=30.)
        def drauf(c): c.save();c.translate(3180,GY+50);c.scale(1.25,1.25);sag(c,dict(chest=(50.,-226.),head=(100.,-290.),nei=1.25,rus=.2,hl=(60.,-90.),hr=(130.,-80.),kl='flach',kr='flach',px=.7,py=.9,lid=(0.,0.),pr=.7,brow=8.) if t<47 else dict(chest=(-30.,-250.),head=(-20.,-336.),nei=.7,px=.7,py=.6,lid=(.5,.5),mund='traurig',hr=(80.,-130.)),6.,t);c.restore();t>=48 and (lambda :(c.save(),c.translate(2860,GY+40-0),c.scale(1.3,1.3),dime(c,dict(pel=(0.,-44.),head=(52.,-126.),hl=(-60.,-20.),hr=(70.,-20.),px=.0,py=.0,pr=.45,lid=(0.,0.) if t<70 else (1.,1.),mund='o',muetze=0.,ohr=-.6),6.,t),c.restore()))()
        c.save();c.translate(*sh);kopfbild(c,1.16,560,250,q,t,drauf=drauf,insel=dict(kahl=3420,flag=False),wolk=t*4+800);c.translate(960,540);c.scale(1.16,1.16);c.translate(-560,-250);G=Pi(c,6.)
        if 10<=t<38: [G.line([(1400-((t*46+i*170)%700),240+i*52+20*sin(i*2.)),(1520-((t*46+i*170)%700),232+i*56)],7.,'#FFFFFF',(.2,.9),.8,sm=False) for i in range(6)]
        o=(918,250);e=(o[0]+190*sin(a_),o[1]+190*cos(a_));mund_=wx(3180)+(100+44)*1.25*SK,-0+(50-40-262*1.25+170*1.25*1.)*SK
        mund_=(wx(3180)+(100+40)*1.25*SK,(50+(-290+160)*1.25)*SK)
        if t<40: baumel(c,o,a_,190,t,1.,'schrei' if t>10 else 'zaehne')
        elif t<48: e=(lerp(e[0],880,hoch),lerp(e[1],-60,hoch));c.save();c.translate(*e);c.rotate(-60*hoch);c.scale(-.56,.56);c.translate(-30,120);dime(c,dict(hl=(-60.,-190.),hr=(110.,-190.),al=-2.,ar=-1.,kl='offen',kr='offen',mund='schrei',lid=(-.1,-.1),pr=.5,muetze=0.,ohr=1.),6.5,t);c.restore()
        if 32<=t<48: z_=(lerp(mund_[0],e[0]+6,EASE['in'](zz)),lerp(mund_[1],e[1]+(70 if t<40 else 0),EASE['in'](zz)));G.group([(tube([mund_,((mund_[0]+z_[0])/2+60*(1-hoch),(mund_[1]+z_[1])/2),z_],[9,9,13]),'#E87A86')],lw=5.);zz>=1 and G.group([(ell(z_[0],z_[1],34,15),'#E87A86')],lw=5.)
        klatsch(c,900,370,t-47,120.,w=14.);c.restore()
        if t>=58: u=((t-58)%30)/30.;Pi(c,3.4).group([(ell(1560+u*60,560-u*200,14+34*u,14+34*u),'#FFFFFF')],lw=3.)
    return board(go)
# ================================================================== 25  like a dog (0-104)
def f1(t):
    k=(t-36)/8.;fx=1. if t<36 else cos(pi*min(k,3.)) if k<3 else -1.;gx=lerp(560,880,sm(2,30,t));sch=lambda a:max(0.,sin(pi*lin(a,a+11,t)));l1_,l2_=sch(4),sch(18);hin=EASE['in'](lin(66,76,t))
    q=dict(dy=2210*hin,lid=1.,band=(0.,1.),hl=(-700.,900.) if t<34 else (-900.,1500.),hr=(620.+60*sin(t*.4),760.+80*sin(t*.6)) if t<34 else (330.,1540.),al=0. if t<34 else 1.6,ar=-.2 if t<34 else 1.5,fl=(-560.+60*l1_,2230.-330*l1_,-.3*l1_),fr=(60.+60*l2_,2230.-330*l2_,-.3*l2_),kipp=.03*sin(t*.4),maul=.06,rot=.05*sin(t*.22)*(t<34)+.06*sin((t-36)*.8)*(36<=t<60),sq=1.)
    if 36<=t<62: s_=abs(sin(pi*k));q.update(fl=(-560.,2230.-260*max(0,sin(pi*k)),0.),fr=(60.,2230.-260*max(0,-sin(pi*k)),0.))
    def go(c):
        sh=ruckeln(t,15,29,76,s=30.);KZ(c,1.0,960+sh[0],540+sh[1]);welt(c,0,t,880);t<80 and grube(c,870,948,.92);c.save();M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-100,-2000,2100,952));t>=26 and c.clipPath(M,True);fx_=(1 if fx>=0 else -1)*max(.56,abs(fx))
        c.save();c.translate(gx,150);c.scale(.355*fx_,.355);c.translate(240,0);riese(c,q,t,insel=dict(sand=.9,flag=False,kahl=3420,muehle3=True,uhr=False));c.restore();c.restore()
        if t>=26 or 1: G=Pi(c,4.);p=blob([(320,1000,0),(340,946),(430,966),(560,990),(870,1004),(1180,990),(1310,962),(1400,944),(1440,1000,0),(1500,1100,0),(300,1100,0)]);t>=26 and rand_(G,p,99 if t>=80 else 0)
        staub(c,870,956,lin(76,98,t),190.,'#D9B48E','#B58C68');staub(c,870,930,lin(78,96,t),120.,'#E3C6A0','#C39C74',4);staub(c,gx+30,952,lin(15,26,t),60.,'#D9B48E','#B58C68')
        if t>=86: u=lin(86,104,t);Pi(c,3.4).group([(ell(690,850-u*160,10+50*u,10+50*u),'#FFFFFF')],lw=3.)
    return board(go)
# ================================================================== 26  time's up (0-30)
def f2(t):
    def go(c):
        c.translate(1920,0);c.scale(-1,1);KZ(c,2.3,1150,GY-150);platz(c,0,t,laub_=0.,uhr=False,falten=1.,matte_=dict(dx=6*sin(t*.1)));on=EASE['in'](lin(2,7,t));x,y=1230,GY-78-60*(1-on);sanduhr(c,x,y,lerp(.955,1.,lin(4,24,t)),1.0,a=.10*sin(t*2.4)*(t<14)*(1-on*.6),t=t);G=Pi(c)
        z=EASE['soft'](lin(10,18,t));w=(1262+z*420,GY-112-60*(1-on)+z*160+2*sin(t*2.7));G.group([(tube([w,(w[0]+130,w[1]+90),(w[0]+330,w[1]+150)],[8.5,9,10]),GH)]);hand(G,w,pi+.2,GH,'offen' if t>8 else 'griff',.95,-1)
    return board(go)
# ================================================================== 27  very nice (0-116)
def spiegel(c): c.translate(1920,0);c.scale(-1,1)
def f3(t):
    kz=lambda t,p:.5+.5*sin(t*p)
    X=1500;AT=lambda t:dict(chest=(-6.,-268.+5*sin(t*.8)*max(.25,1-t/70.)),head=(26.,-352.+7*sin(t*.8-.6)*max(.25,1-t/70.)))
    S_=Sag([(0,lambda t:dict(AT(t),px=.2,py=.0,lid=(.1,.1),mund='grins',nei=.35,hl=(-56.,-120.),hr=(54.,-118.),kl='flach',kr='flach')),(26,lambda t:dict(AT(t),px=.95,py=.5,lid=(.1,.1),mund='grins',nei=.35,hl=(-56.,-120.),hr=(54.,-118.),kl='flach',kr='flach')),(82,lambda t:dict(AT(t),px=.6,py=.3,lid=(.45,.45),mund='grins',nei=.4,unten=.15),6)],x=700.,y=GY+100,sc=1.16)
    D_=Dime([(0,lambda t:dict(sq=1+.04*sin(t*1.1)*max(0.,1-t/60.),px=.2,lid=(0.,0.),mund='zaehne',hl=(-50.,-66.),hr=(58.,-62.),kl='flach',kr='flach',ohr=-.5+.5*sm(20,60,t))),(28,lambda t:dict(sq=1+.04*sin(t*1.1)*max(0.,1-t/60.),px=.9,py=-.4,lid=(0.,0.),mund='zaehne',hl=(-50.,-66.),hr=(58.,-62.),kl='flach',kr='flach')),(84,dict(px=.9,py=-.4,lid=(.2,.2),mund='grins',w=.3),5,'pop')],x=1010.,y=GY+106,sc=1.18)
    B_=Chef([(0,lambda t:dict(tr_(t),px=.8,py=.5,lid=(.35,.35))),(30,dict(px=.2,py=.95,kn=.20,lid=(.2,.2),hl=(-60.,-90.),hr=(-40.,-86.),head=(66.,-184.)),6,'soft'),(44,dict(px=-.9,py=.7,kn=.05,lid=(.2,.2),hl=(-60.,-90.),hr=(-40.,-86.),brow=6.),5,'soft'),(54,dict(px=.9,py=.0,kn=-.05,lid=(.05,.05),hl=(-60.,-90.),hr=(-40.,-86.),brow=12.,bart=-3.),4,'snap'),(68,lambda t:dict(px=.9,py=-.1,kn=.12*sin((t-68)*.7)*(t<82),lid=(.4,.4),hr=(158.,-132.),ar=-.9,kr='daumen',br=-1.,hl=(-60.,-90.),brow=4.,mund='zu',unten=.2),4,'pop'),(92,dict(px=-.95,py=-.4,kn=-.18,lid=(.1,.1),hl=(-40.,-90.),hr=(60.,-110.),brow=10.,head=(50.,-200.)),5,'soft'),(102,dict(px=.9,py=-.4,kn=.10,lid=(.1,.1),hl=(-40.,-90.),hr=(60.,-110.),brow=10.),5,'soft'),(110,dict(px=.5,py=.0,kn=.0,lid=(.5,.5),pel=(0.,-98.),hl=(-70.,-150.),hr=(110.,-150.),al=-2.4,ar=-.6,kl='offen',kr='offen'),3,'pop')],x=lambda t:1620.-260*sm(0,28,t),y=GY+112,sc=1.24,face=-1)
    def go(c):
        spiegel(c);NAH(c,t,[(28,46,2.25,900,700),(46,66,3.0,1300,760),(66,84,1.95,1130,720)],1.30,1030-20*sm(0,30,t),690);platz(c,X,t,laub_=0.,falten=1.,muehle3=True,muehlkopf=-1,sails=.5);besen(Pi(c),856,GY+100,.0,1.1);S_.draw(c,t);D_.draw(c,t,muetze=1.);B_.draw(c,t);G=Pi(c)
        for i,(x,y,a) in enumerate(((1240,GY-20,34),(480,GY+10,40),(900,GY-30,46))): glitzer(c,x,y,t-a,40.)
        for i in range(4):                                       # it was hard work
            u=((t*1.0+i*9)%30)/30.;t<62 and G.fill(move(blob([(0,-9,0),(6,2),(0,7),(-6,2)]),(735,1040,700,1000)[i]+(30 if i%2 else -46)*u,(GY-400,GY-190,GY-380,GY-210)[i]+70*u*u-16*u,0,1.2),'#BFE3EE')
    return board(go)
def tr_(t): p=2*pi*t/18.;f=lambda a:(22*cos(a),-max(0.,12*sin(a)),0.);return dict(pel=(0.,-92.-3*abs(sin(p))),fl=f(p),fr=f(p+pi),hl=(-60.,-90.),hr=(-40.,-86.),kn=.05*sin(p),head=(58.+4*sin(p),-196.))
# ================================================================== 28  oh yes. those (0-60)
HAUF=[(random.Random(i).uniform(-200,2100),random.Random(i+900).random(),random.Random(i+1800).uniform(0,6.3),LAUB[i%5]) for i in range(1500)]
def haufen(c,h,t=0,x0=250,x1=1750):
    """the lot. h: how high it lies"""
    if h<=0: return
    G=Pi(c,2.);top=lambda x:GY+110-h*(330+34*sin(x*.011)+20*sin(x*.027+1.))*(1-abs((x-1010)/1250.)**4);xs=list(range(-300,2300,40));G.fill(poly([(-300,1500)]+[(x,top(x)+16) for x in xs]+[(2300,1500)]),'#C9703A')
    for x,u,a,cl in HAUF: y=top(x)+u*u*420+8;blatt(G,x,y,a,1.9,cl)
def f4(t):
    X=1500;pl=EASE['in'](lin(38,42,t));h=EASE['pop'](lin(40,45,t))
    S_=Sag([(0,dict(px=.6,py=.3,lid=(.45,.45),mund='grins',nei=.4,unten=.15)),(12,dict(px=.95,py=-.2,lid=(.4,.4),nei=.4)),(26,dict(px=.7,py=-1.,lid=(-.05,-.05),nei=-.25,rus=-.1,mund='o',brow=8.),4,'snap')],x=700.,y=GY+100,sc=1.16)
    D_=Dime([(0,dict(px=.9,py=-.4,lid=(.2,.2),mund='grins')),(10,dict(px=.9,py=-.8,lid=(.1,.1),mund='zu')),(27,dict(px=.5,py=-1.,kn=-.3,lid=(-.05,-.05),mund='o',brow=8.),3,'snap')],x=1010.,y=GY+106,sc=1.18)
    B_=Chef([(0,dict(px=.5,py=.0,lid=(.5,.5),hl=(-60.,-90.),hr=(-40.,-86.))),(20,dict(px=.7,py=.6,lid=(.0,.0),kn=.05,hl=(-60.,-90.),hr=(-40.,-86.)),3,'snap'),(28,dict(px=.5,py=-1.,lid=(0.,0.),kn=-.35,hl=(-60.,-90.),hr=(-40.,-86.),brow=8.),4,'snap')],x=1360.,y=GY+112,sc=1.24,face=-1)
    def go(c):
        spiegel(c);sh=ruckeln(t,42,s=34.);NAH(c,t,[(12,25,3.0,1290,740)],1.36+.05*sm(0,36,t),1040+sh[0],680+sh[1]);platz(c,X,t,laub_=0.,falten=1.,muehle3=True,muehlkopf=-1,sails=.5);besen(Pi(c),856,GY+100,0.,1.1);S_.draw(c,t);D_.draw(c,t);B_.draw(c,t);G=Pi(c)
        u=lin(0,20,t);k=B_.welt(t,(108,-182));lx,ly=(k[0]+120*sin(t*.32)*(1-u),lerp(GY-900,k[1],u));t<44 and blatt(G,lx,ly,.6*sin(t*.32+1) if t<20 else .2,2.0,LAUB[0])
        if 32<=t<46:                                             # here it comes
            for i in range(620): R=random.Random(i);y=lerp(-1500,GY+60,pl)+R.uniform(-900,260);blatt(G,R.uniform(-100,2100),y,R.uniform(0,6),R.uniform(1.6,2.6),LAUB[i%5])
        if 28<=t<46: a_=sm(28,40,t)*(1-sm(42,46,t));G.fill(R4(-600,-600,3400,2600),'#4A3A5A',.26*a_)
        haufen(c,h,t);t>=43 and flug(c,t,40,seed=4,vy=7.,y0=-200,y1=GY)
    return board(go)
# ================================================================== 29  or (0-104)
def g1(t):
    arm=EASE['pop'](lin(8,14,t))*(1-EASE['soft'](lin(26,33,t)));X=1500
    S_=Sag([(0,dict(px=.0,py=.0,lid=(.5,.5),nei=.25,rus=.15,mund='zu')),(38,dict(px=.95,py=.5,lid=(.5,.5),nei=.25,rus=.15),4,'soft'),(58,dict(px=.95,py=-.05,lid=(.3,.3),nei=.05,rus=.0),7,'soft'),(74,dict(px=.95,py=-.05,lid=(.4,.4),nei=.05,rus=.0,mund='grins',unten=.22),8,'soft')],x=700.,y=GY+74,sc=1.16)
    D_=Dime([(0,dict(px=.0,py=.0,lid=(.45,.45),mund='schmoll')),(36,dict(px=-.95,py=-.5,lid=(.4,.4),mund='schmoll'),3,'snap'),(60,dict(px=.95,py=-.1,lid=(.2,.2),mund='zu'),4,'soft'),(72,dict(px=.95,py=-.1,lid=(.2,.2),mund='zaehne',w=.45,unten=.1),5,'pop')],x=1010.,y=GY-86,sc=1.18)
    def go(c):
        spiegel(c);NAH(c,t,[(35,57,2.3,890,590),(57,68,2.7,1455,575),(68,84,2.3,900,590)],1.44+.10*sm(40,90,t),1010+30*sm(56,80,t),610);platz(c,X,t,laub_=0.,falten=1.,muehle3=True,muehlkopf=-1,sails=.5);c.save();c.translate(0,0);S_.draw(c,t);D_.draw(c,t);c.restore();G=Pi(c);bx,by=1330,GY-196
        c.save();c.translate(bx+130,by-6);c.scale(-1.24,1.24);chef_hut(c,t);c.restore();haufen(c,1.,t)
        if arm>.02 or t>=20:                                     # he isn't awake at all
            h=(1300+26,by+150-190*arm)
            if t<22: sanduhr(c,h[0]-10,h[1]+10,0.02,.74,t=t)
            else: sanduhr(c,1316,by-30,.02+.001*(t-22),.74,t=t)
            G.group([(tube([(1400,by+190),(1380,by+110-60*arm),(h[0]+30,h[1])],[13,12,12]),TF)]) if arm>.02 else None;arm>.02 and hand(G,(h[0]+26,h[1]),pi,TF,'griff' if t<22 else 'offen',1.2,-1)
        for i in range(3): u=((t-34+i*14)%42)/42.;t>=36+i*10 and G.group([(ell(1390+u*30+12*sin(t*.3+i),by-30-u*150,5+11*u,5+11*u),'#FFFFFF')],lw=2.4)
        if t>=82:                                                # there's still a tongue
            v=EASE['soft'](lin(82,104,t));q=S_.at(t);n_=(S_.x(t)+(q['head'][0]+146)*1.16,S_.y(t)+(q['head'][1]+10)*1.16);G.group([(tube([n_,(n_[0]+40*v,n_[1]+4),(n_[0]+110*v,n_[1]-16*v+8*sin(t*.5)),(n_[0]+190*v,n_[1]-10*v+14*sin(t*.5-.8))],[7,7,7,9]),'#E87A86')],lw=2.6)
        flug(c,t+44,12,seed=4,vy=5.,y0=-200,y1=GY)
    return board(go)
def chef_hut(c,t):
    G=Pi(c);w=2*sin(t*.12);G.group([(blob([(-28,-26+w,0),(-24,-52+w),(6,-62+w),(30,-50+w),(36,-34+w,0),(34,30),(-26,30)]),'#8C3F4A')],[(poly([(-60,-80),(-8,-80),(-14,60),(-60,60)]),'#5E2A3A')]);G.group([(ell(2,-64+w,9,8),'#F2B93B')],lw=2.8)
# ================================================================== 30  (0-60)
def g2(t):
    n=t-18
    def go(c):
        spiegel(c);sh=ruckeln(t,18,s=26.);KZ(c,1.0,960+sh[0],540+sh[1]);welt(c,0,t,880);c.save();M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-100,-2000,2100,952));c.clipPath(M,True);c.save();c.translate(960,150+785);c.scale(.355,.355);riese(c,dict(koerper=0,lid=1.),t,insel=dict(flag=False,muehle3=True,uhr=False,laub_=1. if t<18 else .2));c.restore();c.restore()
        G=Pi(c,4.);p=blob([(320,1000,0),(340,946),(430,966),(560,990),(870,1004),(1180,990),(1310,962),(1400,944),(1440,1000,0),(1500,1100,0),(300,1100,0)]);rand_(G,p,99)
        if n>=0:
            x0=1150;h=820*EASE['out'](lin(0,5,n));a_=1-lin(12,24,n);w=lerp(70,16,lin(8,24,n));a_>0 and [G.fill(poly([(x0-8*k,905),(x0+8*k,905),(x0+w*k,905-h),(x0-w*k,905-h)]),cl,a_*q) for k,cl,q in((1.7,'#FFF6DC',.6),(1.,'#FFFFFF',.8))]
            for i in range(300): R=random.Random(i);a=-pi/2+R.gauss(0,.40);v=R.uniform(16,58);d=n-R.uniform(0,5);X_,Y_=x0+cos(a)*v*d*.8,900+sin(a)*v*d+.42*d*d;d>0 and Y_<940 and blatt(G,X_,Y_,d*.5+i,R.uniform(.8,1.3),LAUB[i%5])
            for k,(f,q,vx,vy,ro) in enumerate(((sag,dict(hl=(-130.,-330.),hr=(120.,-350.),kl='offen',kr='offen',fl=(-80.,-40.,.6),fr=(70.,-60.,-.5),lid=(0.,0.),mund='schrei',nei=-.4),-7,-43,-15),(dime,dict(hl=(-90.,-190.),hr=(120.,-190.),kl='offen',kr='offen',fl=(-60.,-20.,.6),fr=(50.,-30.,-.6),lid=(0.,0.),mund='schrei'),8,-49,22),(chef,dict(lid=(1.,1.),hl=(60.,-96.),hr=(70.,-90.)),1,-36,9))): c.save();c.translate(x0+vx*n,890+vy*n+.72*n*n);c.rotate(ro*n);c.scale(.36,.36);c.translate(0,120);n<44 and f(c,q,5.,t);c.restore()
        if t>=56: G.fill(R4(-300,-300,2600,1800),LI,lin(55,59,t))
    return board(go)
SZ=[(a1,78),(a2,54),(b1,70),(b2,40),(b3,87),(b4,64),(b5,56),(b6,62),(c1,44),(c2,60),(c3,66),(c4,38),(c5,62),(d1,64),(d2,92),(d3,42),(d4,150),(d5,70),(d6,66),(e1,76),(e2,70),(e3,50),(e4,74),(e5,78),(f1,104),(f2,30),(f3,118),(f4,60),(g1,106),(g2,62)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}neun_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'neun.txt','w').write(''.join(f"file 'neun_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'neun.txt','-c','copy',OUT+'neun.mp4'])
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
