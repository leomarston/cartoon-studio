"""samt.py: "Cat burglar". python3 samt.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/samt.mp4
He can get past anything that's red and thin and hangs in the air. Until it's made of wool"""
from posen import *
OUT='/home/claude/test/';MU='#CFF3EE'
def NAH(c,t,L,*g):
    for a,b,z,x,y in L:
        if a<=t<b: return KZ(c,z*(1+.0014*(t-a)),x,y)
    KZ(c,*g)
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.26),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def staub(c,x,y,u,r=40.,cl='#C9D4F6',cd='#8494D0',seed=1):
    if not 0<u<1: return
    G=Pic(c,3.);R=random.Random(seed);P=[(x+sg*r*(a+1.6*u),y-r*b*(.5+u)) for sg in(-1,1) for a,b in((.3,.25),(.9,.5),(1.5,.2))];G.group([(ell(p[0],p[1],r*(1-u)*R.uniform(.5,.85),r*(1-u)*R.uniform(.45,.75)),cl) for p in P],[(R4(x-6*r,y-r*.12,12*r,r),cd)])
def klatsch(c,x,y,d,r=90.,n=9,cl='#FFFFFF',w=10.):
    if 0<=d<7: G=Pic(c);[G.line([polar((x,y),a,r*(.5+.16*d)),polar((x,y),a,r*(.85+.28*d))],w*(1-d/7.)+1.5,cl,(.9,.3),sm=False) for a in [i*2*pi/n+.2 for i in range(n)]]
def stern(c,x,y,r,a=0.,n=8,cl='#FFFFFF',cd='#FFD93B'):
    """where two things meet: a star with corners"""
    P=[polar((x,y),a+i*pi/n,r*(1. if i%2==0 else .46)*(1+.22*((i*7)%3-1))) for i in range(2*n)];Q=[polar((x,y),a+i*pi/n,r*.62*(1. if i%2==0 else .46)) for i in range(2*n)];G=Pic(c,4.4);G.group([(poly(P),cd)]);G.fill(poly(Q),cl)
def striche(c,t,a=0.,n=14,cl='#DCE8FF',al=.55,v=170,seed=0):
    """speed, along a"""
    G=Pic(c);c.save();c.translate(960,540);c.rotate(math.degrees(a))
    for i in range(n): R=random.Random(i+seed);y=R.uniform(-560,560);x=(R.uniform(0,2600)-t*v*R.uniform(.8,1.3))%2800-1500;l=R.uniform(240,560);G.line([(x,y),(x+l,y)],R.uniform(4,10),cl,(.1,.8),al,sm=False)
    c.restore()
# ================================================================== 1  what he's after (0-74)
HAENG=dict(al=((-52.,-290.),(18.,-268.)),ar=((58.,-292.),(-8.,-280.)),pl='faust',pr='faust',wl=.1,wr=3.0,ll=((-12.,-112.),(-14.,-52.),(-8.,4.)),lr=((16.,-114.),(8.,-52.),(14.,4.)),fl=1.35,fr=1.35,sw=((-26.,-100.),(-12.,40.),(4.,220.),(0.,460.)),lid=(1.,1.),mu='gerade')
LS1=[((120,-20),(520,1100),8),((1960,120),(1500,1100),12),((-20,760),(1940,640),15),((1020,-20),(560,1100),18),((-20,180),(1940,60),20),((1700,-20),(1960,900),22)]
def a1(t):
    y=lerp(-760,-70,EASE['pop'](lin(36,47,t)))+6*sin(t*.12);S=Fig([(0,HAENG),(52,dict(HAENG,lid=(.3,.3),px=.2),2,'snap'),(58,dict(HAENG,lid=(.3,.3),px=-.9),3,'snap'),(64,dict(HAENG,lid=(.42,.42),px=.9,py=-.2,mu='schief'),3,'snap')],x=900.,y=lambda t:y,sc=1.2,face=-1,rot=pi,schlepp=0.)
    def go(c):
        KZ(c,1.0+.10*sm(0,74,t),lerp(960,1010,sm(0,74,t)),lerp(540,520,sm(0,74,t)));halle(c,900,t);mondstrahl(c,1420,a=.34*sm(0,6,t));sockel(c,1420,900);diamant(c,1420,498,1.35);haube(c,1420,578);funkel(c,1450,470,t-26,54.)
        for i,(a,b,f) in enumerate(LS1): i%2==0 and laser(c,a,b,lin(f,f+2,t),t)
        S.draw(c,t,rand=MU,r=(-5.,-4.))
        for i,(a,b,f) in enumerate(LS1): i%2 and laser(c,a,b,lin(f,f+2,t),t)
        if t<8: Pic(c).fill(R4(-200,-200,2400,1500),TK,1-lin(2,8,t))
    return board(go)
# ================================================================== 2  how he gets there (0-128)
TZ=(0,20,40,62,84,106);XZ=(420.,900.,1420.,1960.,2480.,2960.)
LS2=[((330,-20),(352,900)),((520,-20),(500,900)),((640,500),(1190,578)),((1150,900),(1100,-20)),((1700,900),(1760,-20)),((1060,250),(1790,230)),((1740,420),(2230,410)),((1740,640),(2230,650)),((2180,310),(2800,380)),((2170,900),(2150,-20)),((2800,900),(2830,-20))]
def a2(t):
    def x(t):
        for a,b,x0,x1 in((20,27,420,900),(40,48,936,1420),(62,80,1420,2480),(106,113,2480,2960)):
            if a<=t<b: u=lin(a,b,t);return lerp(x0,x1,u if a==62 else EASE['soft'](u))
        return 420. if t<20 else 900.+3.*max(0,min(12,t-27)) if t<40 else 1420. if t<62 else 2480. if t<106 else 2960.
    y=lambda t:905.-(150*sin(pi*lin(62,82,t)) if t<82 else 0)-60*sin(pi*lin(40,48,t))-40*sin(pi*lin(106,113,t))
    S=Fig([(0,dict(ZEHEN,px=.2)),(8,dict(ZEHEN,px=-.9),3,'snap'),(14,dict(ZEHEN,px=.9),3,'snap'),(20,LIMBO,8,'hau'),(40,dict(HAND),8,'hau'),(52,dict(HAND,ll=((-70.,-400.),(-60.,-460.),(-90.,-490.)),fl=-2.),5,'soft'),(61,PFEIL,5,'snap'),(77,dict(SPAGAT,mu='gerade'),7,'snap'),(92,dict(SPAGAT,ar=((90.,-240.),(110.,-320.)),pr='zeig',wr=-1.3,ti=.12,mu='schief'),4,'pop'),(105,dict(COOL,ar=((56.,-270.),(118.,-300.)),pr='faust',wr=-.4),8,'hau'),(116,dict(COOL,ar=((56.,-270.),(118.,-312.)),pr='zeig',wr=-.9),2,'snap')],x=x,y=y,sc=1.1,zwei=2)
    X=lerp(-420,2160,0)+0;cx=x(max(0,t-2))*.55+x(t)*.45;X=cx-820
    def go(c):
        sh=ruckeln(t,84,s=7.);KZ(c,1.15,900+sh[0],586+sh[1]);halle(c,X+900,t);c.translate(-X,0);mondstrahl(c,3260);sockel(c,3260,900);diamant(c,3260,498,1.35);haube(c,3260,578)
        [laser(c,a,b) for i,(a,b) in enumerate(LS2) if i in(1,2,3,5,7,8,9)];S.draw(c,t,rand=MU);[laser(c,a,b) for i,(a,b) in enumerate(LS2) if i in(0,4,6,10)]
        klatsch(c,2960+128,905-345,t-116,60.,7)
    return board(go)
# ================================================================== 3  a fair exchange (0-98)
def graete(G,x,y,a=0.,s=1.):
    T=lambda P:[(lambda q:(x+q[0],y+q[1]))(rot((p[0]*s,p[1]*s),a)) for p in P];G.group([(tube(T([(-40,0),(34,0)]),[4*s,4*s],False),'#F6EBD2'),(poly(T([(-62,-20),(-38,0),(-62,20),(-52,0)])),'#F6EBD2'),(blob([(*p,) for p in T([(30,-18),(62,-4),(62,8),(30,18)])]),'#F6EBD2')]+[(tube(T([(u,-18+abs(u)*.2),(u+5,0),(u,18-abs(u)*.2)]),[3*s]*3,False),'#F6EBD2') for u in(-24,-8,8)],lw=3.);G.fill(ell(*T([(46,-4)])[0],3.6*s,3.6*s),TK)
def a3(t):
    KN=(296.,-432.);tail0=((-90.,-150.),(-130.,-330.),(20.,-520.),(262.,-478.));tail1=((-90.,-150.),(-150.,-330.),(-60.,-560.),(150.,-610.))
    b=dict(COOL,al=((-70.,-270.),(-40.,-206.)),ar=((58.,-266.),(50.,-200.)),pr='ruhe',wr=1.4,pl='faust')
    S=Fig([(0,b),(6,dict(b,sw=tail0),6,'snap'),(16,dict(b,sw=tail1,px=.9,py=-.3),7,'pop'),(26,dict(b,sp=((10.,-200.),(20.,-256.),(48.,-318.),(72.,-358.)),hd=(100.,-402.),sw=tail1,ar=((160.,-330.),(250.,-352.)),pr='offen',wr=-.1,px=.9,lid=(.2,.2),pu=.4),6,'soft'),(36,dict(b,sw=tail1,ar=((84.,-290.),(92.,-356.)),pr='griff',wr=-1.2,px=.9,py=-.2,lid=(.3,.3),mu='schief',ti=.06,hd=(4.,-426.)),7,'pop'),
     (54,dict(b,sw=tail1,sp=((6.,-200.),(14.,-256.),(40.,-318.),(62.,-358.)),hd=(90.,-404.),al=((60.,-250.),(238.,-338.)),pl='griff',wl=.1,vl=1,ar=((40.,-250.),(20.,-196.)),pr='faust',px=.9),6,'soft'),(66,dict(b,sw=tail0,px=.9,py=.1),6,'snap'),(76,dict(b,ya=.1,px=0.,ti=.08,ar=((84.,-300.),(20.,-352.)),pr='zeig',wr=-1.7,mu='zu',lid=(.30,1.),hd=(-6.,-424.)),4,'pop'),(88,dict(b,sp=((0.,-150.),(10.,-190.),(26.,-240.),(36.,-280.)),hd=(50.,-326.),px=0.,py=-1.,lid=(0.,0.),ll=((-30.,-90.),(-70.,-50.),(-40.,-10.)),lr=((70.,-96.),(30.,-46.),(64.,-10.)),al=((-60.,-200.),(-110.,-160.)),ar=((90.,-200.),(130.,-160.))),4,'soft'),(93,dict(ZEHEN,al=((-10.,-440.),(-4.,-540.)),ar=((26.,-450.),(18.,-560.)),wl=-1.5,wr=-1.5,vl=0),2,'snap')],x=720.,y=lambda t:950.-(max(0,t-93)**2)*70,sc=1.3)
    def go(c):
        NAH(c,t,[(40,54,2.1,820,440),(76,88,1.9,760,440)],1.0+.0006*t,960,540);halle(c,900+2160,t);mondstrahl(c,1120);sockel(c,1120,960,310);
        d=t>=34;d or diamant(c,1120,548,1.35);t>=60 and graete(Pic(c),1120,600,0,1.1)
        def vor(G,q,out):
            if 34<=t<62: h=q['ar'][1] if t<52 else out['bag'];u=lin(52,60,t);w=q['ar'][1];diamant(c,lerp(w[0]+14,out['bag'][0],u),lerp(w[1]-44+0*u,out['bag'][1],u),lerp(1.,.45,u))
            if 46<=t<61: w=q['al'][1];graete(G,w[0]+30,w[1]-12,-.2,.8)
        o=S.draw(c,t,rand=MU,vor=vor);tip=S.welt(t,o['tip'])
        if 13<=t<72: haube(c,tip[0],tip[1]+196,.10*sin(t*.5)*(t>=16 and t<66))
        else: haube(c,1120,628)
        funkel(c,838,470,t-42,60.);klatsch(c,1120,440,t-72,130.,9)
        if t>=94: striche(c,t,pi/2,16)
    return board(go)
# ================================================================== 4  the way home (0-56)
def lauf_y(x):
    """how high the roof is under him"""
    for a,b,y,_ in DA:
        if a-10<=x<=b+10: return y-6
    return None
def ph_(t):
    if t<11: return .3-(11-t)/11.+2
    if t<19: return 2.3+.3*(t-11)/8.
    if t<38: return 2.6+(t-19)/11.
    if t<46: return 4.33+.27*(t-38)/8.
    return 4.6+(t-46)/11.
def by(t):
    if t<11: return 204.
    if t<19: u=(t-11)/8.;return lerp(204,284,u)-130*sin(pi*u)
    if t<38: return 284.
    if t<46: u=(t-38)/8.;return lerp(284,174,u)-120*sin(pi*u)
    return 174.
def b1(t):
    x=lambda t:4250.-40*t;S=Fig([(0,lambda t:gal(ph_(t),px=.9))],x=x,y=by,sc=1.,face=-1,zwei=2,schlepp=.5)
    def go(c):
        cy=lerp(60,40,t/56.);stadt(c,1.10,x(t)-90,36,t,mond=(980+x(t)*.03,420,370));t<46 and [staub(c,x(a)+60,by(a),(t-a)/9.,26.) for a in(3,19,27,46) if t>=a and by(a) in(204.,284.,174.)];S.draw(c,t)
    return board(lambda c:(go(c),))
# ================================================================== 5  only because he can (0-66)
def b2(t):
    PX,PY=MAST[0],-70.;los=22;an_=44;C_=(KAM[0]-24,250-212.)
    def go(c):
        cx=lerp(2130,2030,sm(0,10,t)) if t<los else lerp(2030,960,EASE['soft'](lin(los,an_,t)));cy=lerp(20,-20,sm(0,12,t)) if t<los else lerp(-20,-70,sm(los,an_,t));z=.92 if t<an_ else lerp(.92,1.12,EASE['soft'](lin(an_,an_+8,t)))
        stadt(c,z,cx,cy,t,mond=(700,360,230))
        if t<6: S=Fig([(0,lambda t:gal(ph_(56+t))),(3,PFEIL,3,'snap')],x=lambda t:2360.-40*t,y=lambda t:174.-max(0,t-2)*56,sc=1.,face=-1);S.draw(c,t)
        elif t<los:                                              # round the pole, like a flag
            w=pi+2*pi*1.5*((t-6)/(los-6.))**1.15;k=cos(w);kk=(1 if k>=0 else -1)*max(.30,abs(k));tief=sin(w)
            def er(a,al=1.):
                k=cos(a);kk=(1 if k>=0 else -1)*max(.30,abs(k));c.save();c.translate(PX,PY+34*sin(a));c.rotate(-14*(1 if k>0 else -1)*abs(k));c.scale(-kk,1+.10*sin(a));c.translate(-250,185);katze(c,dict(PFEIL,px=.9,mu='schief',al=((180.,-206.),(244.,-216.)),ar=((190.,-172.),(250.,-160.)),pl='griff',pr='griff',wl=-1.2,wr=-1.2),t);c.restore()
            G=Pic(c);[G.line([(PX+rx*cos(w-.4-u),PY+34*sin(w-.4-u)-8) for u in np.linspace(0,1.2,8)],9.,'#DCE8FF',(1,.1),.5) for rx in(420,300)];er(w);tief<0 and G.group([(tube([(PX,180),(PX,-240)],[9,6],False),'#C9D4F6')],lw=3.6)
        elif t<an_: u=lin(los,an_,t);x=lerp(PX-200,C_[0],u);y=lerp(PY+60,C_[1],u)-330*sin(pi*u)*.8;S=Fig([(0,PFEIL),(los+3,BALL_,3,'snap'),(an_-5,dict(ZEHEN,al=((-90.,-420.),(-150.,-450.)),ar=((90.,-420.),(150.,-450.)),wl=-2.8,wr=-.3,pl='offen',pr='offen',vr=1),5,'soft')],x=lambda t:x,y=lambda t:y,sc=1.,face=-1,rot=0.,schlepp=0.);c.save();u_=lin(los+3,an_-6,t);cy_=y-190;c.translate(x,cy_);c.rotate(-720*u_);c.translate(-x,-cy_);S.draw(c,t);c.restore()
        else:
            T=t-an_;wk=math.exp(-T*.16)*sin(T*1.1);bal=dict(ZEHEN,al=((-90.,-420.-30*wk),(-150.,-440.-70*wk)),ar=((90.,-420.+30*wk),(150.,-440.+70*wk)),wl=-2.8,wr=-.3,pl='offen',pr='offen',vr=1,ll=((-30.,-160.),(-70.,-120.),(-20.,-90.)),fl=.7,lr=((14.,-142.),(2.,-66.),(8.,-24.)),sp=((0.,-246.),(6.+10*wk,-306.),(4.+22*wk,-380.),(8.+28*wk,-430.)),hd=(18.+34*wk,-482.))
            S=Fig([(0,bal),(an_+13,dict(bal,al=((-70.,-330.),(-20.,-270.)),pl='faust',wl=.3,ar=((60.,-380.),(84.,-440.)),pr='griff',wr=-1.2,lid=(.42,.42),px=.9,mu='schief'),4,'pop')],x=C_[0],y=C_[1],sc=1.,face=-1,rot=.05*wk);o=S.draw(c,t,vor=lambda G,q,out:T>=13 and (diamant(c,q['ar'][1][0]+10,q['ar'][1][1]-38,.8)));klatsch(c,C_[0],C_[1],T,60.,7);funkel(c,C_[0]-100,C_[1]-500,T-15,46.)
    return board(go)
# ================================================================== 6  somebody's still up (0-46)
HOCKE=dict(sp=((-26.,-62.),(-36.,-120.),(8.,-164.),(38.,-184.)),sr=(40.,34.,40.,19.),hd=(68.,-216.),ya=.7,al=((14.,-96.),(2.,-18.)),ar=((56.,-100.),(26.,-16.)),wl=1.5,wr=1.5,pl='faust',pr='faust',ll=((24.,-92.),(-36.,-42.),(-14.,-8.)),lr=((54.,-86.),(-8.,-38.),(18.,-8.)),sw=((-80.,-50.),(-104.,30.),(-60.,90.),(-100.,150.)),lid=(.42,.42),mu='gerade')
BX=170.;OX,OY,OS=-40.,GY-100,1.25
def oma_(c,t,takt=0.,stk=70.,ball=(BX,GY-40.),br=40.,ba=0.,straff=0.,q=None,fa=1,t2=None):
    """she, her bench, the wool"""
    o=dict(takt=takt,no=.75,lean=.03*sin(takt*.5));o.update(q or {});c.save();c.translate(OX,OY);c.scale(OS,OS);out=oma(c,o,t,stk=stk);c.restore();bank(c,vorn=1)
    p=(OX+92*OS+4*sin(takt),OY-112*OS);
    if ball: e=(ball[0]-br*.3,ball[1]-br*.86);m=(lerp(p[0],e[0],.45),lerp(p[1],e[1],.62)+60*(1-straff));fa and faden(c,[p,m,e]);knaeuel(c,ball[0],ball[1],br,ba)
    return p
def szene(c,t,f,licht=1.):
    strasse(c,t);laterne(c,250,licht=licht,vorn=0);bank(c);f();laterne(c,250,licht=0)
def klick(t,*T): return sum(EASE['snap'](lin(a,a+3,t)) for a in T)
def c1(t):
    K=(12,22,32);k=klick(t,*K);h=max([20*sin(pi*lin(a+1,a+8,t)) for a in K]+[0])
    def go(c): KZ(c,1.42+.0010*t,90,690);szene(c,t,lambda:oma_(c,t,k*pi*.9,64.+k*5,(BX+k*7,GY-40-h),40.,-k*.5,straff=max([sin(pi*lin(a,a+5,t)) for a in K])))
    return board(go)
# ================================================================== 7  don't look (0-46)
LT=(250.,GY-560-104)
def b3(t):
    y=lambda t:lerp(-330,LT[1],lin(0,8,t)**2) if t<8 else LT[1]
    wurf=lin(26,38,t);S=Fig([(0,dict(BALL_,rot=0.)),(7,dict(HOCKE,sq=.74,lid=(1.,1.)),2,'snap'),(10,dict(HOCKE,lid=(1.,1.)),6,'pop'),(18,dict(HOCKE,hd=(70.,-232.),lid=(.42,.42),mu='schief',ar=((76.,-130.),(96.,-190.)),pr='griff',wr=-1.2),4,'pop'),(25,dict(HOCKE,hd=(70.,-236.),py=-.8,lid=(.4,.4),mu='schief',ar=((86.,-150.),(110.,-226.)),pr='offen',wr=-1.2),2,'snap'),(36,dict(HOCKE,hd=(74.,-230.),lid=(1.,1.),mu='schief',ar=((86.,-130.),(104.,-180.)),pr='griff',wr=-1.2),3,'pop')],x=LT[0],y=y,sc=1.05,face=1)
    def go(c):
        sh=ruckeln(t,8,s=12.);KZ(c,1.22,290+sh[0],180+sh[1]);strasse(c,t);laterne(c,250)
        def vor(G,q,out):
            w=q['ar'][1]
            if t>=17: d=(w[0]+8,w[1]-36);p=(108.,-216.);diamant(c,lerp(p[0],p[0],0) if 26<=t<38 else d[0],(p[1]-30-150*sin(pi*wurf)) if 26<=t<38 else d[1],.8,wurf*4*pi if 26<=t<38 else 0)
        S.draw(c,t,vor=vor);klatsch(c,LT[0],LT[1],t-8,90.,9);funkel(c,390,20,t-39,40.)
    return board(go)
# ------------------------------------------------------------------ 8  (0-100)
C2=[('b',14),('k',18),('b',9),('k',15),('b',7),('k',12),('b',5),('k',22)]
def c2(t):
    a=0
    for i,(w,n) in enumerate(C2):
        if t<a+n: break
        a+=n
    T=t-a
    if w=='b':
        h=34*abs(sin(pi*lin(2,n*.62+2,T)));return board(lambda c:(KZ(c,3.3+.02*T,BX+30,GY-70),szene(c,t,lambda:oma_(c,t,i*1.4+T*.5,84.+i*3,(BX+20+i*5+T*.6,GY-40-h),40.,-(i*.6+T*.06),straff=.5))))
    bl=dict(HOCKE,mu='schief',al=((14.,-96.),(2.,-18.)));K={1:[(0,dict(bl,px=.4)),(6,dict(bl,px=-.3,py=1.,mu='gerade',lid=(.35,.35)),4,'snap'),(12,dict(bl,px=-.3,py=1.,mu='gerade',lid=(.05,.05),pu=.55),4,'soft')],
     3:[(0,dict(bl,px=-.3,py=1.,mu='gerade',lid=(.05,.05),pu=.6)),(3,dict(bl,hd=(56.,-228.),ti=-.16,ya=-.2,px=.9,py=-.9,lid=(.5,.5),pu=.15,mu='o',J=.7),3,'pop'),(10,dict(bl,hd=(56.,-226.),ti=-.12,ya=-.1,px=-.2,py=1.,lid=(.3,.3),pu=.6,mu='o',J=.7),2,'snap')],
     5:[(0,dict(bl,px=-.3,py=1.,mu='gerade',lid=(-.05,-.05),pu=.8)),(2,dict(bl,ar=((110.,-150.),(140.,-240.)),pr='flach',wr=-1.6,px=-.3,py=1.,pu=.8,lid=(0.,0.)),2,'snap'),(5,dict(bl,hd=(40.,-212.),ti=-.4,ar=((100.,-170.),(92.,-214.)),pr='flach',wr=-2.3,lid=(1.,1.),mu='zaehne',kopfvor=1),2,'snap')],
     7:[(0,dict(bl,px=-.3,py=1.,mu='o',J=.8,lid=(-.2,-.2),pu=1.,ti=.0)),(6,lambda t:dict(bl,hd=(76.,-196.+9*sin((t+8)*.8)),ti=.10,px=-.3,py=.9+.3*sin((t+8)*.8),mu='selig',J=.7,lid=(-.2,-.2),pu=1.),4,'soft')]}[i]
    S=Fig(K,x=LT[0],y=LT[1],sc=1.05,face=1)
    return board(lambda c:(KZ(c,3.0+.012*T+(.5*sm(4,20,T) if i==7 else 0),LT[0]+76,LT[1]-236),strasse(c,t),laterne(c,250),S.draw(c,T),klatsch(c,LT[0]+110,LT[1]-230,T-6 if i==5 else -1,60.,7)))
# ================================================================== 9  and there he goes (0-66)
def wirr(c,x,y,t,r=120.,n=9,s=0):
    R=random.Random(s+int(t//2));P=[(x+R.uniform(-r,r)*1.3,y+R.uniform(-r,r*.6)) for _ in range(n)];faden(c,P)
def c3(t):
    TB=28;W_=lambda t:9*sin(t*1.7)*(4<=t<24)
    if t<TB+3:
        S=Fig([(0,dict(HOCKE,pu=1.,lid=(-.1,-.1),px=-.2,py=.9)),(3,lambda t:dict(HOCKE,sp=((-40.+W_(t),-88.),(-30.+W_(t)*.4,-116.),(20.,-120.),(48.,-128.)),hd=(84.,-150.),pu=1.,lid=(-.1,-.1),px=-.1,py=.9,sw=((-90.+W_(t)*2,-110.),(-130.-W_(t)*3,-170.),(-110.+W_(t)*4,-230.),(-150.-W_(t)*4,-280.))),4,'soft'),(24,dict(HOCKE,sp=((-34.,-60.),(-30.,-86.),(16.,-96.),(44.,-104.)),hd=(76.,-122.),pu=1.,lid=(-.1,-.1),py=.9),3,'soft'),(27,dict(PFEIL,pu=1.,lid=(-.1,-.1),mu='selig'),2,'snap')],x=lambda t:LT[0]+max(0,t-27)*20,y=lambda t:LT[1]-max(0,t-27)*50,sc=1.05,face=1,rot=0.,zwei=1)
        return board(lambda c:(KZ(c,1.5,290,150),strasse(c,t),laterne(c,250),S.draw(c,t)))
    T=t-TB-3;bx,by_=BX+190,GY-40
    def go(c):
        sh=ruckeln(T,5,s=16.);KZ(c,1.12,180+sh[0],640+sh[1])
        def f():
            nim=T>=5;oma_(c,t,t*.55,96.,None if nim else (BX+60,GY-40.),40.)
        szene(c,t,f)
        if T<5: u=T/5.;S=Fig([(0,dict(PFEIL,pu=1.,lid=(-.1,-.1),mu='selig'))],x=lambda t:lerp(420,367,u),y=lambda t:lerp(-190,490,u),sc=1.25,face=-1,rot=1.88,schlepp=0.);S.draw(c,T)
        else:
            i=(0,1,0,2,2,2)[min(5,(T-5)//6)];d=(T-5)%6;fl=(1,1,-1,1,1,1)[min(5,(T-5)//6)];q=KUGELN[i];x=330+(0,24,-20,0,0,0)[min(5,(T-5)//6)];S=Fig([(0,dict(q))],x=x,y=GY+16-(26*sin(pi*d/6.) if i<2 else 0),sc=1.25,face=fl)
            def vor(G,qq,out): a,b=qq['al'][1],qq['ar'][1];m=((a[0]+b[0])/2+(10 if i==2 else 0),(a[1]+b[1])/2-(6 if i else 10));knaeuel(c,m[0],m[1],34.,t*.5)
            wirr(c,x,GY-150,t,150.,8);S.draw(c,T,vor=vor);faden(c,[(OX+92*OS,OY-112*OS),(180,GY-90),(x-70,GY-60)]);klatsch(c,x,GY-60,T-5,130.,9)
    return board(go)
# ================================================================== 10  nothing happened (0-76)
def c4(t):
    K=(20,);k=klick(t,*K);B_=lambda q:q;gleit=22*EASE['snap'](lin(20,23,t));x0=330-gleit
    steh=dict(COOL,al=((-80.,-250.),(-60.,-210.)),pl='griff',wl=2.4,ar=((56.,-264.),(40.,-206.)),pr='faust',wr=2.6)
    S=Fig([(0,dict(KUGELN[2],sq=1.)),(22,dict(KUGELN[2],lid=(1.,-.1),pu=.7,mu='gerade'),2,'snap'),(27,dict(KUGELN[2],lid=(-.15,-.15),pu=.3,px=.9,py=-.8,mu='o',J=.7,ti=.1,hd=(30.,-262.),ohr=-.5),3,'snap'),(37,dict(steh,ya=-.4,px=-.9,lid=(.0,.0),mu='zaehne'),4,'hau'),(46,dict(steh,ya=.1,px=.0,py=-.8,lid=(.42,.42),mu='o',J=.7,ti=-.08),4,'soft'),(56,lambda t:stolz((t-56)/20.,al=((-80.,-260.),(-50.,-230.)),pl='griff',wl=.3,mu='o',J=.7,px=-.6),5,'soft')],x=lambda t:x0 if t<37 else 330+max(0,t-56)*9,y=GY+16,sc=1.25,face=lambda t:-1 if t<37 else 1)
    def go(c):
        NAH(c,t,[(27,37,2.3,250,690)],1.12,180+max(0,t-56)*4,640)
        szene(c,t,lambda:oma_(c,t,3+k*pi,100.+3*k,None))
        def vor(G,q,out):
            if t<37: a,b=q['al'][1],q['ar'][1];knaeuel(c,(a[0]+b[0])/2+10,(a[1]+b[1])/2-6,34.,.4)
        def hin(G,q,out): t>=37 and knaeuel(c,-88,-216,34.,.6)
        x=S.x(t);e=(x-70,GY-70) if t<37 else S.welt(t,(-88,-216));p=(OX+92*OS,OY-112*OS);S.draw(c,t,vor=vor,hinter=hin);faden(c,[p,(lerp(p[0],e[0],.5),GY-30-60*sin(pi*lin(20,25,t))),e])
        z=t<20 and [Pic(c).line([(x0-150-i*16,GY-330-i*26+6*sin(t*2)),(x0-120-i*16,GY-340-i*26-6*sin(t*2)),(x0-90-i*16,GY-330-i*26+6*sin(t*2))],5.,'#FFFFFF',(.4,.4),.8) for i in range(2)]
    return board(go)
# ------------------------------------------------------------------ the thread over the roofs
PF=[(60,GY-150),(300,560),(396,246),(842,244),(846,30),(954,30),(960,244),(1506,244),(1614,174),(2050,66),(2526,174),(2654,284),(3160,44),(3586,284),(3714,204)]
def dachfaden(c,bis,ende,straff=0.,t=0,w=5.,zit=0.):
    L=[p for p in PF if p[0]<bis]+[ende];Q_=[]
    for a,b in zip(L[:-1],L[1:]):
        l=hypot(b[0]-a[0],b[1]-a[1]);n=max(2,int(l/40))
        for k in range(n): u=k/n;Q_.append((lerp(a[0],b[0],u),lerp(a[1],b[1],u)+(1-straff)*min(60,l*.12)*4*u*(1-u)+zit*sin(t*2.6+u*9)*4*u*(1-u)))
    faden(c,Q_+[ende],w,sm=False)
def maul(c,t=0): return lambda G,q,out:knaeuel(c,q['hd'][0]+66,q['hd'][1]+34,34.,t*.2,rand=MO)
def poleman(c,PX,PY,a,t,vor=None):
    k=cos(a);kk=(1 if k>=0 else -1)*max(.30,abs(k));c.save();c.translate(PX,PY+34*sin(a));c.rotate(-14*(1 if k>0 else -1)*abs(k));c.scale(-kk,1+.10*sin(a));c.translate(-250,185);katze(c,dict(PFEIL,px=.9,mu='gerade',al=((180.,-206.),(244.,-216.)),ar=((190.,-172.),(250.,-160.)),pl='griff',pr='griff',wl=-1.2,wr=-1.2),t,vor=vor);c.restore()
# ================================================================== 11  over all of it (0-84)
def d1(t):
    if t<28:
        x=lambda t:430.+40*t;j0,j1=8,17;y=lambda t:244.-(330*sin(pi*lin(j0,j1,t)) if j0<=t<j1 else 0);S=Fig([(0,lambda t:gal(t/11.,mu='gerade',px=.9)),(j0,lambda t:gal(.42,mu='gerade',px=.9),2,'snap'),(j1,lambda t:gal(t/11.,mu='gerade',px=.9),3,'soft')],x=x,y=y,sc=1.,face=1)
        def go(c): stadt(c,.92,930+t*5,20,t,mond=(1500,300,190));e=S.welt(t,add(tuple(S.at(t)['hd']),(40,40)));dachfaden(c,x(t)-60,e,0.,t);S.draw(c,t,vor=maul(c,t));staub(c,x(j1),244,(t-j1)/9.,30.)
        return board(go)
    if t<56:
        T=t-28;PX,PY=MAST[0],-60.
        def go(c):
            stadt(c,.92,2050+(T-14)*7,-10,t,mond=(500,330,210))
            if T<7 or T>=21:
                x=(lambda T:1540.+40*T) if T<7 else (lambda T:2180.+42*(T-21));y=(lambda T:174.-max(0,T-3)*52) if T<7 else (lambda T:lerp(-10,174,lin(21,25,T)**2));S=Fig([(0,lambda t:gal(t/11.,px=.9)),(3,lambda t:gal(.42,px=.9),2,'snap')] if T<7 else [(0,lambda t:gal(.42,px=.9)),(26,lambda t:gal(t/11.,px=.9),2,'soft')],x=x,y=y,sc=1.);e=S.welt(T,add(tuple(S.at(T)['hd']),(40,40)));dachfaden(c,x(T)-60,e,.3,t);S.draw(c,T,vor=maul(c,t))
                if T>=21: faden(c,[(PX-12,40),(PX+14,30),(PX-12,56),(PX+14,48),(PX-12,72)],5.,False)
            else:
                w=pi+2*pi*((T-7)/14.);dachfaden(c,PX-40,(PX-6,40),.4,t);poleman(c,PX,PY,w,t,maul(c,t));sin(w)<0 and Pic(c).group([(tube([(PX,180),(PX,-240)],[9,6],False),'#C9D4F6')],lw=3.6);h=(PX-cos(w)*0,PY);faden(c,[(PX-12,44),(PX+14,34),(PX+30*cos(w),0)],5.,False)
        return board(go)
    T=t-56;X0=HAHN[0]
    def go(c):
        dr=2*pi*1.5*EASE['soft'](lin(8,20,T));stadt(c,1.0,3160+(T-14)*4,20,t,mond=(1420,260,180),dreh=dr);oben=8<=T<20
        x=lambda T:2790.+46*T if T<8 else float(X0) if T<20 else X0+46.*(T-20);y=lambda T:284.-(lin(2,8,T)*(2-lin(2,8,T)))*346 if T<8 else -62. if T<20 else lerp(-62,284,lin(20,27,T)**2)
        S=Fig([(0,lambda t:gal(t/11.,px=.9)),(2,lambda t:gal(.42,px=.9),2,'snap'),(8,dict(HOCKE,lid=(.1,.1)),2,'snap'),(20,lambda t:gal(.42,px=.9),2,'snap')],x=x,y=y,sc=1.);k=cos(dr) if oben else 1.;e=(x(T)+k*100,y(T)-180) if oben else S.welt(T,add(tuple(S.at(T)['hd']),(40,40)));dachfaden(c,min(x(T)-20,X0-10) if T<20 else x(T)-60,e,.3,t)
        c.save();c.translate(x(T),0);c.scale(k if abs(k)>.16 else .16,1);c.translate(-x(T),0);S.draw(c,T,vor=maul(c,t));c.restore();klatsch(c,X0,-62,T-8,60.,7);T>=20 and faden(c,[(X0-14,30),(X0+14,20),(X0-14,46),(X0+14,38)],5.,False)
    return board(go)
# ================================================================== 12  click (0-52)
FLACH=dict(sp=((-60.,-36.),(0.,-36.),(70.,-36.),(108.,-34.)),hd=(160.,-40.),ti=.5,ya=.7,al=((180.,-40.),(250.,-30.)),ar=((190.,-20.),(262.,-16.)),pl='flach',pr='griff',wl=0.,wr=0.,ll=((-140.,-40.),(-200.,-40.),(-250.,-24.)),lr=((-130.,-24.),(-196.,-20.),(-240.,-12.)),fl=2.9,fr=3.0,sw=((-110.,-90.),(-120.,-170.),(-80.,-240.),(-130.,-290.)),lid=(1.,1.),mu='gerade')
def d2(t):
    X0=4040.;K=(15,33);zug=klick(t,K[0]);rs=EASE['pop'](lin(33,38,t))
    halte=dict(COOL,ar=((60.,-280.),(98.,-338.)),pr='griff',wr=-1.2,al=((-76.,-270.),(-40.,-206.)))
    S=Fig([(0,dict(halte,lid=(1.,1.),mu='o',J=.8,sp=((0.,-194.),(-6.,-248.),(-6.,-312.),(4.,-356.)),hd=(18.,-404.))),(6,dict(halte,px=.8,py=.1,lid=(.42,.42),mu='schief'),6,'soft'),(15,dict(halte,sp=((0.,-200.),(-14.,-256.),(-34.,-322.),(-36.,-368.)),hd=(-24.,-420.),ar=((-40.,-330.),(-120.,-300.)),pr='griff',wr=3.0,px=-.9,py=.2,lid=(-.05,-.05),mu='gerade',ti=-.1),3,'pop'),(23,dict(halte,ar=((40.,-280.),(30.,-330.)),px=-.8,py=.4,lid=(.2,.2),mu='gerade',ti=-.12),4,'snap'),(28,dict(halte,ar=((40.,-280.),(30.,-330.)),px=.0,py=-.9,lid=(.45,.45),mu='o',J=.7,ti=.06),3,'soft'),(33,dict(PFEIL,sp=((-60.,-150.),(4.,-150.),(76.,-150.),(118.,-150.)),lid=(-.2,-.2),mu='schrei',pu=.2,flip=1),2,'snap'),(37,FLACH,3,'pop')],x=lambda t:X0-(40*zug)-240*rs,y=204.,sc=1.08,face=lambda t:1 if t<33 else -1)
    def go(c):
        sh=ruckeln(t,37,s=14.);stadt(c,1.22,3930+sh[0],20+sh[1],t,mond=(330,300,170))
        def vor(G,q,out):
            if t<33: w=q['ar'][1];knaeuel(c,w[0]+(8 if w[0]>0 else -12),w[1]-34,36.,-zug*2,rand=MO)
        o=S.draw(c,t,vor=vor);w=o['ar'][1];e=S.welt(t,(w[0]+(8 if w[0]>0 else -12)-30,w[1]-34) if t<33 else (300,-40));t>=33 and knaeuel(c,e[0],e[1],36.,-2,rand=MO)
        st=max(sin(pi*lin(a,a+9,t)) for a in K);dachfaden(c,3730,e,max(st,.95 if t>=33 else 0),t,zit=9*max(math.exp(-(t-a)*.3)*(t>=a) for a in K));klatsch(c,e[0],e[1],t-15,60.,7);staub(c,3800-200,204,lin(37,50,t),50.);t>=33 and t<38 and striche(c,t,pi,12)
    return board(go)
# ================================================================== 13  it makes a sound (0-72)
def d3(t):
    Z=(12,21,29,33);SY=-6.;X0=3960.
    b=dict(SITZ,ya=.6,sp=((0.,-60.),(6.,-120.),(22.,-190.),(36.,-232.)),hd=(56.,-282.),al=((-30.,-150.),(26.,-196.)),pl='griff',wl=0.,vl=1)
    z=lambda up:dict(b,ar=((96.,-160.),(170.,-196.+(-44 if up else 30))),pr='zeig',wr=(-.5 if up else .3))
    K=[(0,dict(b,ar=((60.,-130.),(60.,-40.)),px=.9,lid=(.1,.1),mu='gerade'))]
    for i,a in enumerate(Z): K+=[(a-4,dict(z(True),px=.9,py=.1,lid=(.1,.1),mu='gerade' if i<2 else 'zu'),3,'soft'),(a,dict(z(False),px=.9,py=.1,lid=((-.1,-.1),(.1,.1),(1.,1.),(1.,1.))[i],mu=('o','zu','schief','selig')[i],J=.7,ti=(0,.08,-.1,.12)[i]),2,'snap')]
    K+=[(41,dict(b,ar=((60.,-130.),(60.,-40.)),px=0.,py=0.,lid=(.0,.0),mu='zaehne',an=.7),3,'snap'),(46,dict(b,hd=(92.,-236.),ti=.2,ya=.8,al=((10.,-150.),(60.,-196.)),ar=((90.,-150.),(150.,-190.)),pr='griff',wr=0.,mu='fauch',J=1.2,an=.8,lid=(.2,.2),px=.9),3,'snap'),(50,dict(b,hd=(100.,-226.),ti=.25,ya=.8,al=((10.,-150.),(60.,-196.)),ar=((90.,-150.),(150.,-190.)),pr='griff',wr=0.,mu='zaehne',an=.8,lid=(1.,1.)),2,'snap'),(55,dict(b,hd=(100.,-226.),ti=.25,ya=.8,al=((10.,-150.),(60.,-196.)),ar=((90.,-150.),(150.,-190.)),pr='griff',wr=0.,mu='zaehne',an=-.2,lid=(-.3,-.3),pu=.0,schiel=1.),1,'snap')]
    S=Fig(K,x=X0,y=204.,sc=1.08,face=-1,zwei=1 if t>=55 else 2);bz=math.exp(-max(0,t-55)*.07)*(t>=55)
    def go(c):
        NAH(c,t,[],1.7,3800,-10);
    def go(c):
        z_=1.62;stadt(c,z_,3800,10,t,mond=(420,240,230));P=[];amp=max([26*math.exp(-(t-a)*.16)*(t>=a) for a in Z]+[40*bz]);h=(X0-26*1.08+0,204-196*1.08);e=(h[0]-20,h[1])
        for i in range(61): u=i/60.;x=lerp(2900,e[0],u);P.append((x,h[1]+(1-u)*30+amp*sin(t*2.5)*sin(pi*u*5)))
        faden(c,P,5.5,False)
        if bz>.02:
            for k in(-1,1): c.save();c.translate(0,k*16*bz*sin(t*2.9+k));cc=skia.Paint();cc.setAlphaf(.45);c.saveLayer(None,cc);S.draw(c,t);c.restore();c.restore()
        c.save();c.translate(0,14*bz*sin(t*2.9));S.draw(c,t);c.restore();knaeuel(c,h[0]+30,h[1]+4,36.,.5,rand=MO)
        for i,a in enumerate(Z):
            d=t-a
            if 0<=d<20: x,y=3700-i*30-d*4,-60-d*9+10*sin(d*.5);G=Pic(c,3.);G.group([(ell(x,y,13,10,-.3),'#FFFFFF'),(tube([(x+11,y-2),(x+11,y-48)],[2.6,2.6],False),'#FFFFFF'),(tube([(x+11,y-48),(x+28,y-34),(x+26,y-22)],[3.4,3.,1.5]),'#FFFFFF')],lw=3.)
        klatsch(c,X0-140,-46,t-55,80.,9)
    return board(go)
# ================================================================== 14  running (0-68)
def d4(t):
    X0=4120.
    if t<28:
        x=lambda t:4180.-t*2.2;S=Fig([(0,lambda t:gal(t/6.,mu='zaehne',px=.9,lid=(-.05,-.05)))],x=x,y=204.,sc=1.25,face=1,zwei=1,schlepp=0.)
        def go(c): stadt(c,.47,2450,190,t,mond=(1000,260,260),dreh=.5*sin(t*2.)*.5);e=(x(t)-70,204-250.);dachfaden(c,x(t)-100,e,1.,t,w=9.,zit=6.);S.draw(c,t);[staub(c,x(t)-120,204,((t+i*4)%9)/9.,46.,seed=i) for i in range(2)]
        return board(go)
    if t<44: T=t-28;k=T*.55;return board(lambda c:(KZ(c,2.0,30,650),szene(c,t,lambda:oma_(c,t,k*pi*.9,104.+T,None)),faden(c,[(OX+92*OS+4*sin(k*pi*.9),OY-112*OS),(500,420),(900,160)],5.,False)))
    T=t-44;x=lambda T:4130.-T*4-(T/24.)**3*160;S=Fig([(0,lambda t:gal(t/6.,mu='zaehne',px=.9,py=0.,lid=(-.2,-.2),br_=8.,an=-.2,pu=.1))],x=x,y=204.,sc=1.15,face=1,zwei=1,schlepp=0.)
    def go(c): stadt(c,1.3,4060,40,t,mond=(420,300,200));e=(x(T)-100,204-230.);faden(c,[(3000,-60),e],6.,False);S.draw(c,T);knaeuel(c,e[0]+4,e[1]+14,36.,-T*.1,rand=MO);[staub(c,x(T)-90+i*150,204,((T+i*4)%8)/8.,40.,seed=i) for i in range(2)];G=Pic(c);[G.fill(move(blob([(0,-11,0),(7,2),(0,9),(-7,2)]),x(T)+190-u*150,-90-60*sin(pi*u),-.6,1.3),'#CFF0FF') for i in range(3) for u in(((T+i*5)%14)/14.,)];striche(c,-t,0,10,al=.4)
    return board(go)
# ================================================================== 15  he only has to let go (0-60)
def d5(t):
    X0=4060.;weg=lin(53,56,t)
    b=dict(COOL,sp=((0.,-200.),(2.,-256.),(4.,-322.),(8.,-370.)),hd=(16.,-420.),ti=0.,ya=.35)
    halt_=lambda **k:dict(b,**{**dict(al=((-60.,-270.),(-6.,-240.)),ar=((70.,-270.),(40.,-236.)),pl='flach',pr='flach',wl=.3,wr=2.8,vl=1),**k})
    raus=lambda **k:dict(b,**{**dict(al=((-90.,-320.),(-166.,-330.)),pl='griff',wl=3.0,vl=1,ar=((70.,-266.),(50.,-200.)),pr='faust',wr=1.6),**k})
    S=Fig([(0,halt_(px=-.2,py=1.,lid=(.15,.15),mu='gerade')),(6,halt_(px=-.9,py=.1,lid=(.1,.1),mu='gerade',ti=-.05),3,'snap'),(12,halt_(px=.3,py=-.8,lid=(-.05,-.05),mu='o',J=.7,ar=((84.,-300.),(96.,-376.)),pr='zeig',wr=-1.5,br_=5.),3,'pop'),(20,raus(px=-.9,py=.0,lid=(.35,.35),mu='schief'),4,'pop'),(26,raus(ya=.8,px=.9,lid=(1.,1.),mu='zu',ti=.10,hd=(34.,-420.)),4,'soft'),(31,raus(pl='offen',ya=.8,lid=(1.,1.),mu='zu',ti=.10,hd=(34.,-420.)),2,'snap'),(36,raus(pl='offen',ya=.0,px=-.9,py=.2,lid=(-.05,1.),mu='gerade',ti=.05,hd=(22.,-420.)),3,'snap'),(41,raus(pl='offen',ya=-.5,px=-.9,py=.3,lid=(-.2,-.2),pu=1.,mu='traurig',br_=8.,an=-.5,ti=-.06),4,'soft'),(47,halt_(sp=((0.,-170.),(-6.,-220.),(-10.,-280.),(-2.,-326.)),hd=(-4.,-366.),ti=-.3,al=((-70.,-250.),(-10.,-196.)),ar=((70.,-240.),(10.,-190.)),wl=.2,wr=3.0,lid=(1.,1.),mu='selig',ll=((-50.,-150.),(-10.,-110.),(30.,-130.)),lr=((50.,-120.),(30.,-56.),(54.,-10.)),fl=-.4),3,'snap')],x=lambda t:X0-weg*weg*1700,y=204.,sc=1.15,face=1)
    def go(c):
        nah=41<=t<47;stadt(c,3.1+.02*(t-41),4070,-300,t,mond=(1500,330,240)) if nah else stadt(c,1.72,4010,-190,t,mond=(1500,330,240))
        if t>=57: G=Pic(c);staub(c,X0,204-200,(t-55)/16.,70.);[G.line([(X0+i*30-30,-60+i*22+(t-57)*4),(X0+i*30-16,-66+i*22+(t-57)*4),(X0+i*30-4,-58+i*22+(t-57)*4)],4.,KB,(.3,.3)) for i in range(4)];return
        q=S.at(t);kl=t>=20 and t<47;w=q['al'][-1];bl=(w[0]-26,w[1]+(20 if 31<=t<47 else -4)) if kl else (18,-264) if t<47 else (6,-214)
        def vor(G,q,out): (not kl) and None
        e=S.welt(t,bl);faden(c,[(2900,-60),(e[0]-30,e[1])],6.,False)
        if kl: S.draw(c,t);knaeuel(c,e[0],e[1],42.,.3+.06*sin(t*.7)*(t>=31),rand=MO)
        else:
            S.draw(c,t,vor=lambda G,q,out:knaeuel(c,bl[0],bl[1],38.,.3,rand=MO))
        if 47<=t<53: G=Pic(c);[G.fill(move(blob([(0,10,0),(-14,-4),(-7,-14),(0,-7),(7,-14),(14,-4)]),X0+u*70-40+i*50,-330-u*90,0,1.5),'#FF7A9E',1-u*.6) for i in range(2) for u in(((t-47+i*3)%9)/9.,)]
        weg and striche(c,t,pi,18)
    return board(go)
# ================================================================== 16  all the way back (0-66)
KLAMMER=dict(sp=((-20.,-120.),(-44.,-180.),(-10.,-230.),(20.,-226.)),hd=(56.,-236.),ti=.1,ya=.5,al=((40.,-190.),(70.,-150.)),ar=((56.,-190.),(80.,-140.)),pl='flach',pr='flach',wl=1.2,wr=2.4,ll=((50.,-150.),(20.,-90.),(70.,-90.)),lr=((60.,-140.),(24.,-76.),(80.,-76.)),fl=-.2,fr=-.2,sw=((60.,-60.),(130.,-50.),(200.,-80.),(260.,-60.)),lid=(-.3,-.3),pu=.1,mu='schrei',br_=10.,an=-.3,ohr=-.8)
def kl_(c,x,y,a,t,s=1.1,**k): c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.degrees(a));c.translate(-20,170);katze(c,dict(KLAMMER,**k),t,vor=lambda G,q,out:knaeuel(c,66,-176,34.,t*.4,rand=MO));c.restore()
def e1(t):
    if t<18:
        return board(lambda c:(KZ(c,2.7+.03*t,70,690),szene(c,t,lambda:oma_(c,t,t*2.1,112.+t*4,None)),faden(c,[(OX+92*OS,OY-112*OS),(500,420),(900,160)],5.,False),(lambda G:[G.line([(70+R.uniform(-150,150),690+R.uniform(-120,60)),(70+R.uniform(-190,190),690+R.uniform(-160,60))],4.,'#FFFFFF',(.1,.6),.8,sm=False) for R in [random.Random(t*7+i) for i in range(6)]])(Pic(c))))
    if t<28:                                                     # the weathercock
        T=t-18;X0=HAHN[0]
        def go(c): stadt(c,1.05,3180,20,t,mond=(1420,260,180),dreh=T*1.3 if T>4 else 0);x=3900-T*170;faden(c,[(2000,60),(x-60,-30)],6.,False);kl_(c,x,-40+20*sin(T*2.),-T*.3,t);klatsch(c,X0,-30,T-4,160.,11);striche(c,t,pi,16)
        return board(go)
    if t<41:                                                     # the pole
        T=t-28;PX=MAST[0]
        def go(c):
            stadt(c,1.05,2060,-20,t,mond=(500,330,210));w=T*1.45
            if T<3: kl_(c,2800-T*240,-40,0.,t)
            elif T<10: r=230;hi=sin(w)<0;x=PX+r*cos(w);y=-60+T*8+50*sin(w);hi and (kl_(c,x,y,.3*sin(w),t,.9),Pic(c).group([(tube([(PX,180),(PX,-240)],[9,6],False),'#C9D4F6')],lw=3.6));faden(c,[(PX-14,0),(PX+16,10),(PX-14,24),(PX+16,34),(x,y)],6.,False);hi or kl_(c,x,y,.3*sin(w),t,1.15);[Pic(c).line([(PX+r*cos(w-.3-u),-60+T*8+50*sin(w-.3-u)) for u in np.linspace(0,1.6,9)],12.,'#DCE8FF',(1,.1),.6)]
            else: kl_(c,PX-(T-9)*300,-40,1.2,t)
            striche(c,t,pi,8,al=.35)
        return board(go)
    if t<53:                                                     # the chimney
        T=t-41;hit=T>=4
        def go(c):
            sh=ruckeln(T,4,s=36.);stadt(c,1.05,930+sh[0],60+sh[1],t,mond=(1500,300,190));x=1750-T*200
            if hit: G=Pic(c);G.fill(R4(836,60,130,186),N1_);G.group([(poly([(854,250),(854,190),(880,168),(900,200),(924,160),(946,196),(946,250)]),'#A05A6E')],[(R4(854,150,40,100),'#6E3A58')],lw=4.);R=random.Random(4);[G.group([(move(rrect(-19,-10,38,20,3),900-(T-4)*R.uniform(16,70),130+R.uniform(-90,40)-(T-4)*R.uniform(-4,30)+(T-4)**2*2.2,(T-4)*R.uniform(-.6,.6)),('#A05A6E','#C27A80')[i%2])],lw=3.2) for i in range(16)]
            faden(c,[(200,400),(x-60,150)],6.,False);T<9 and kl_(c,x,140,-.4-T*.3,t);hit and (stern(c,900,120,190*(1-(T-4)/9.),.2) if T<8 else None,[staub(c,900+u*60,130,(T-3)/12.,110.,'#5A5278','#332E50',seed=u) for u in(-1,1)]);striche(c,t,pi,12)
        return board(go)
    T=t-53
    def go(c):
        sh=ruckeln(T,5,s=40.);KZ(c,1.12,240+sh[0],640+sh[1])
        def f(): p=oma_(c,t,5+t*.9,190.,None);T<6 and faden(c,[p,(480,lerp(-300,GY-60,T/5.))],5.5,False)
        szene(c,t,f)
        if T<5: kl_(c,560,lerp(-300,GY-90,T/5.),1.6,t,1.25)
        else: S=Fig([(0,dict(FLACH,al=((180.,-40.),(230.,-120.)),lid=(1.,1.)))],x=560,y=GY+24-30*abs(sin((T-5)*.7))*math.exp(-(T-5)*.25),sc=1.25,face=-1);S.draw(c,T);knaeuel(c,300,GY-26,30.);staub(c,520,GY+26,(T-4)/12.,110.);klatsch(c,520,GY-20,T-5,260.,13);faden(c,[(OX+92*OS,OY-112*OS),(180,GY-90),(290,GY-50)])
    return board(go)
# ================================================================== 17  now he's angry (0-48)
WUTA=dict(WUT,al=((-60.,-240.),(-20.,-170.)),ar=((104.,-262.),(150.,-300.)),pr='offen',pl='offen',wr=-.8,wl=.4)
def e2(t):
    K=(17,21,25);n=sum(t>=k for k in K)
    lieg=dict(FLACH,al=((180.,-40.),(230.,-120.)));S=Fig([(0,lieg),(4,dict(lieg,lid=(.3,.3),pu=0.,px=.9,hd=(164.,-70.),ti=0.,mu='zaehne',an=.9),3,'snap'),(9,dict(DUCK,pu=0.,lid=(.3,.3),mu='zaehne',an=.9,ohr=-.7),5,'hau'),(15,dict(WUTA,kr=0.,pr='faust',mu='zaehne'),6,'pop'),(17,dict(WUTA,kr=0.,al=((-60.,-240.),(-20.,-170.))),2,'snap'),(17,dict(WUTA,kr=1.,pl='faust'),2,'snap'),(21,dict(WUTA,kr=1.,ar=((90.,-300.),(120.,-370.)),al=((70.,-240.),(150.,-230.)),vl=1,wl=-.2),2,'snap'),(36,dict(WUTA,kr=1.,mu='fauch',J=1.3,ohr=-.9),3,'pop')],x=560.,y=GY+20,sc=1.25,face=-1)
    def go(c):
        sh=ruckeln(t,36,s=10.);NAH(c,t,[(27,36,4.6,456,428)],1.22,250+sh[0],650+sh[1]);szene(c,t,lambda:oma_(c,t,3+t*.35,196.,None))
        S.draw(c,t);t<36 and knaeuel(c,300,GY-26,30.);t>=36 and knaeuel(c,300,GY-26,30.);faden(c,[(OX+92*OS,OY-112*OS),(180,GY-90),(290,GY-50)])
        for i,k in enumerate(K[:2]): w=S.welt(k,tuple(S.at(k+2)['ar' if i==0 else 'al'][-1]));klatsch(c,w[0]-40,w[1]-30,t-k-1,60.,6)
    return board(go)
# ================================================================== 18  she still doesn't look (0-124)
def spitze(a,h=(64.,-84.)): p=(h[0]+120*cos(a),h[1]+120*sin(a));return (OX+p[0]*OS,OY+p[1]*OS)
HI=[(-.85,'r'),(-.30,'l'),(-1.05,'r'),(-.55,'l'),(-.15,'r'),(-.95,'l'),(-.45,'r'),(-1.1,'l'),(-.25,'r')]
def e3(t):
    F0=58;ST=4;nh=len(HI);F1=F0+ST*nh                            # the flurry
    boop=t>=F1
    def o_(t):
        if 7<=t<24: u=EASE['pop'](lin(7,12,t))*(1-EASE['soft'](lin(19,24,t)));return dict(lean=.62*u,no=.75+.3*u,ti=.1*u,hl=(lerp(-6.,60.,u),lerp(-74.,-30.,u)),hr=(lerp(100.,150.,u),lerp(-78.,-20.,u)),el=(lerp(-78,-10,u),lerp(-62,-40,u)),er=(lerp(98,120,u),lerp(-34,-30,u)))
        if 33<=t<52: u=EASE['pop'](lin(33,38,t))*(1-EASE['soft'](lin(47,52,t)));return dict(lean=-.42*u,no=.75-.7*u,ti=-.12*u,hl=(lerp(-6.,70.,u),lerp(-74.,-190.,u)),hr=(lerp(100.,166.,u),lerp(-78.,-196.,u)),el=(lerp(-78,-10,u),lerp(-62,-120,u)),er=(lerp(98,130,u),lerp(-34,-130,u)),nl=-.1,nr=-3.0)
        if F0<=t<F1: i=(t-F0)//ST;a=HI[i][0];return dict(hr=(64.,-84.),er=(100.,-40.),nr=a,wr=a,ruh=0.)
        if t>=F1 and t<F1+22: u=EASE['snap'](lin(F1,F1+2,t))*(1-EASE['soft'](lin(F1+17,F1+22,t)));return dict(hr=(lerp(64,132,u),lerp(-84,-160,u)),er=(lerp(100,140,u),lerp(-40,-80,u)),nr=lerp(-.3,-.86,u) if t<F1+17 else lerp(-2.72,-.86,u),wr=-.8,ruh=0.)
        return {}
    KA=[(0,dict(DUCK,pu=0.,mu='fauch',an=.9,lid=(.2,.2),ohr=-.7)),(4,dict(PFEIL,al=((160.,-210.),(236.,-236.)),ar=((170.,-180.),(250.,-176.)),pl='offen',pr='offen',kr=1.,gl=1.3,gr=1.4,mu='fauch',J=1.2,an=.9,pu=0.),3,'snap'),(17,dict(DREI,lid=(.2,.2),an=.9,mu='zaehne',pu=0.,sq=.86),1,'snap'),(19,dict(DREI,lid=(.2,.2),an=.9,mu='zaehne',pu=0.),4,'pop'),(26,dict(DUCK,pu=0.,mu='zaehne',an=.9,ohr=-.7),4,'hau'),(31,dict(TRITT,ti=-.1),4,'snap'),(45,dict(DREI,lid=(.2,.2),an=.9,mu='zaehne',pu=0.,sq=.86),1,'snap'),(48,dict(DREI,lid=(.2,.2),an=.9,mu='zaehne',pu=0.),4,'pop'),(53,dict(WUTA,kr=1.),4,'snap')]
    b=dict(WUT,kr=1.,sp=((-10.,-180.),(0.,-236.),(22.,-302.),(42.,-346.)),hd=(56.,-396.),vl=1)
    for i,(a,w) in enumerate(HI):
        p=spitze(a);l=((360-p[0])/1.25,(p[1]-GY-16)/1.25);aa=-.2+.5*a;zu=(l[0]-34*cos(aa),l[1]-34*sin(aa));m=lambda q:((26+q[0])/2+10,(-300+q[1])/2+26)
        wo,an_=('ar','al') if w=='r' else ('al','ar');f=F0+i*ST;K1={wo:(m(zu),zu),an_:((60.,-250.),(40.,-330.) if i%2 else (30.,-230.)),('wr' if w=='r' else 'wl'):aa,('wl' if w=='r' else 'wr'):-1.2,('gr' if w=='r' else 'gl'):1.3,('gl' if w=='r' else 'gr'):1.,'ti':.12*(-1)**i,'mu':'fauch' if i%2 else 'zaehne'};KA.append((f-2,dict(b,**K1),2,'snap'))
    KA+=[(F1-1,dict(b,hd=(52.,-392.),ti=0.,ya=.7,al=((70.,-250.),(96.,-190.)),ar=((90.,-260.),(120.,-200.)),kr=0.,pl='ruhe',pr='ruhe',wl=1.,wr=1.,an=-.3,lid=(-.2,-.2),pu=.3,schiel=1.,mu='gerade',ohr=0.),2,'snap'),(F1+17,dict(DUCK,sp=((-70.,-90.),(-20.,-110.),(50.,-100.),(86.,-110.)),hd=(130.,-120.),pu=0.,lid=(.3,.3),an=.9,mu='zaehne',ohr=-.7),4,'soft'),(F1+24,dict(ZEHEN,al=((-10.,-440.),(-4.,-540.)),ar=((26.,-450.),(18.,-560.)),pl='offen',pr='offen',kr=1.,wl=-1.5,wr=-1.5,vl=0,mu='zaehne',an=.8),2,'snap')]
    def x(t):
        if t<4: return 620.
        if t<17: return lerp(620,-560,lin(4,17,t))
        if t<31: return -560-30*EASE['soft'](lin(17,22,t))
        if t<46: return lerp(-590,470,lin(31,46,t))
        if t<53: return 470+40*EASE['soft'](lin(46,50,t))
        if t<F1+4: return lerp(510,360,EASE['soft'](lin(53,57,t)))
        return 360.+150*EASE['soft'](lin(F1+16,F1+20,t))
    y=lambda t:GY+16-(250*sin(pi*lin(4,17,t))*1.0 if 4<=t<17 else 190*sin(pi*lin(31,46,t))**.7 if 31<=t<46 else 0)-(max(0,t-F1-24)**2)*60
    S=Fig(KA,x=x,y=y,sc=1.25,face=lambda t:-1 if t<17 or t>=46 else 1,zwei=1 if F0-2<=t<F1 else 2,schlepp=.6)
    def go(c):
        T=(t-F0)/ST if F0<=t<F1 else -1;sh=ruckeln(t,17,46,*[F0+i*ST for i in range(nh)],s=7.);NAH(c,t,[(F1+3,F1+16,2.5,230,520)],1.34 if F0-3<=t<F1+30 else 1.12,200+sh[0] if F0-3<=t else 30+sh[0],(620 if F0-3<=t else 600)+sh[1]);G=Pic(c)
        szene(c,t,lambda:(S.draw(c,t) if 6<=t<15 and 0 else None,oma_(c,t,4+t*.45,200.+t*.35,None,q=o_(t))));faden(c,[(OX+92*OS,OY-112*OS),(180,GY-90),(250,GY-50)] if not(F0<=t<F1+22) else [(OX+60*OS,OY-80*OS),(120,GY-90),(250,GY-50)]);knaeuel(c,260,GY-26,30.);S.draw(c,t)
        [staub(c,x(a)+sg*60,GY+16,(t-a)/11.,60.) for a,sg in((17,1),(46,-1)) if t>=a]
        if T>=0: i=int(T);p=spitze(HI[i][0]);d=(t-F0)%ST;d<3 and stern(c,p[0]+8,p[1],(64,54,30)[d],i*.7,7)
        boop and klatsch(c,218,486,t-F1-1,50.,7)
        t>=F1+24 and striche(c,t,pi/2,14)
    return board(go)
# ================================================================== 19  one moment (0-92)
VORN=dict(sp=((0.,-120.),(0.,-170.),(0.,-230.),(0.,-262.)),sr=(20.,22.,44.,26.),hd=(0.,-310.),hs=1.25,ya=0.,no=.2,al=((-140.,-236.),(-250.,-250.)),ar=((140.,-236.),(262.,-262.)),pl='offen',pr='offen',gl=2.9,gr=3.2,wl=2.2,wr=.9,kr=1.,bl=1,br=-1,vl=1,ll=((-60.,-90.),(-90.,-56.),(-120.,-90.)),lr=((60.,-90.),(96.,-60.),(124.,-96.)),sl=.6,sr_=.6,fl=2.6,fr=.5,sw=((30.,-60.),(80.,-10.),(30.,40.),(90.,70.)),mu='fauch',J=1.4,an=.95,pu=0.,lid=(.12,.12),ohr=-.5)
STURZ=dict(PFEIL,al=((150.,-226.),(222.,-262.)),ar=((160.,-176.),(240.,-170.)),pl='offen',pr='offen',kr=1.,gl=1.3,gr=1.5,wl=-.4,wr=.2,mu='fauch',J=1.2,an=.9,pu=0.)
def finger(u,z=0): return dict(hr=(lerp(100.,118.,u),lerp(-78.,-196.-10*z,u)),er=(lerp(98.,128.,u),lerp(-34.,-104.,u)),pr='zeig' if u>.4 else 'griff',wr=lerp(-2.7,-1.45,u),n2=0 if u>.25 else 1,no=.95)
def e4(t):
    if t<16:
        def go(c): z=lerp(.5,2.6,(t/16.)**2.2);himmel(c,960,470,330,t);striche(c,t,pi/2,26,al=.5,v=240);c.translate(960+10*sin(t*2.),lerp(480,720,t/16.)+150*z);c.scale(z,z);katze(c,VORN,t)
        return board(go)
    if t<30:
        T=t-16;u=EASE['pop'](lin(2,6,T));return board(lambda c:(KZ(c,2.15,70,600),szene(c,t,lambda:oma_(c,t,14.,240.,None,q=finger(u))),klatsch(c,OX+128*OS,OY-240*OS,T-5,50.,6)))
    T=t-30;N3_=(8,17,26);zi=sum(EASE['snap'](lin(a,a+2,T))*(1-EASE['soft'](lin(a+3,a+7,T))) for a in N3_);los=48;u=1-EASE['soft'](lin(40,45,T))
    K=[(0,STURZ),(4,dict(STURZ,px=-.0,py=.9,lid=(.0,.0),an=.2,mu='o',J=.8,pu=.3),2,'snap'),(12,dict(STURZ,px=.0,py=.0,ya=.1,lid=(.45,.45),an=.1,mu='gerade',pu=.2),3,'snap'),(21,dict(STURZ,al=((150.,-236.),(206.,-300.)),pl='faust',wl=-1.3,kr=0.,pr='ruhe',px=.4,py=-.9,ya=.6,lid=(.35,.35),an=.1,mu='gerade',pu=.2),4,'pop'),(33,dict(STURZ,px=.0,py=.9,lid=(.4,.4),an=.1,mu='gerade',pu=.2,kr=0.,pl='ruhe',pr='ruhe',ar=((170.,-170.),(236.,-160.))),4,'soft'),(43,dict(STURZ),3,'snap')]
    fall=lin(los,los+6,T)**1.5
    S=Fig(K,x=lambda t:lerp(640,330,fall),y=lambda t:lerp(420,GY-40,fall)+7*sin(t*.35)*(t<43),sc=1.2,face=-1,rot=.45,schlepp=0.)
    def go(c):
        sh=ruckeln(T,los+6,s=30.);NAH(c,T,[(12,20,2.6,420,310)],1.06,240+sh[0],510+sh[1]);szene(c,t,lambda:oma_(c,t,14.+zi*.2,240.,None,q=dict(finger(u,zi),no=.95+.25*zi)));faden(c,[(OX+20*OS,OY-70*OS),(140,GY-90),(250,GY-50)]);knaeuel(c,260,GY-26,30.);S.draw(c,T);T>=los and striche(c,t,pi*.75,12)
    return board(go)
# ================================================================== 20  she looks up (0-26)
def f1(t):
    g=1-EASE['snap'](lin(8,12,t));an_=EASE['snap'](lin(12,15,t))
    return board(lambda c:(KZ(c,4.1+.03*t,OX+14,OY-196*OS+16),szene(c,t,lambda:oma_(c,t,14.,240.,None,q=dict(finger(0.),glas=g,no=lerp(.95,.1,EASE['soft'](lin(4,9,t))),lid=(.30,.30),an=.8*an_,px=.55,py=-.35,mu='streng' if t>8 else 'zu',strick=1.)))))
# ================================================================== 21  two needles (0-34)
def silh(c,f,cl):
    k=skia.Paint();k.setColorFilter(skia.ColorFilters.Blend(col(cl),skia.BlendMode.kSrcIn));c.saveLayer(None,k);f();c.restore()
def gestrick(c,y0,y1,t=0,s=92.):
    """a whole picture of stitches, from y0 to y1"""
    G=Pic(c);c.save();c.clipRect(skia.Rect.MakeLTRB(-10,y0,1930,y1));G.fill(R4(-10,y0,1940,y1-y0),ROT);j0=int(math.floor(y0/(s*.62)))-1
    for j in range(j0,int(y1/(s*.62))+2):
        y=j*s*.62;(j//4)%4==2 and G.fill(R4(-10,y,1940,s*.64),'#F6EBD2')
        for i in range(-1,int(1920/s)+2):
            x=i*s;cd=ROTD if (j//4)%4!=2 else '#CDB89A'
            for sg in(-1,1): G.line([(x+s/2+sg*s*.46,y-s*.18),(x+s/2+sg*s*.05,y+s*.52)],s*.10,cd,(.7,.7),sm=False)
    c.restore();G.line([(-20,y0),(1940,y0)],14.,TK,(1,1),sm=False)
F2P=[STURZ,dict(HAND),dict(PFEIL,sp=((-60.,-150.),(4.,-220.),(76.,-170.),(118.,-220.))),dict(BALL_),dict(SPAGAT),dict(ZEHEN)]
def f2(t):
    i=min(5,t//4);d=t-i*4
    def go(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#5A1030');c.save();c.translate(960,540);c.rotate(t*1.2);[G.fill(poly([(0,0),polar((0,0),k*pi/8,1500),polar((0,0),k*pi/8+pi/16,1500)]),'#7A1838') for k in range(16)];c.restore()
        a=(.7,-.6,.2,-1.0,.45,-.25)[i];z=1.75+.05*d;f=1 if i%2 else -1
        def er(): c.save();c.translate(960-(40*f),930);c.scale(z*f,z);katze(c,F2P[i],t,rand=None);c.restore()
        silh(c,er,'#F6EBD2')
        R=random.Random(i+3);n=4+i*3;P=[]
        for k in range(n*7): b=k*2*pi/7+i;rr=(430-60*sin(k*.8+i))*(1-.25*k/(n*7));P.append((960+rr*cos(b)*1.35,560+rr*sin(b)*.62+(k/(n*7)-.5)*420))
        faden(c,P,9.);
        for sg in(-1,1): b=a*sg+(0 if sg>0 else pi);m=(960,540);q0,q1=polar(m,b,lerp(1300,900,EASE['snap'](lin(0,2,d)))),polar(m,b+pi,lerp(200,420,EASE['snap'](lin(0,2,d))));G.group([(tube([q0,q1],[22,12],False),'#D7DEF2')],[(tube([add(q0,(0,9)),add(q1,(0,6))],[9,5],False),'#97A2CC')],lw=6.)
        d<2 and G.fill(ell(960,540,70,70),'#FFFFFF',.8)
        if t>=24: gestrick(c,lerp(1100,-60,EASE['soft'](lin(24,33,t))),1100)
    return board(go)
# ================================================================== 22  it fits (0-112)
PB=dict(pul=1,gurt=0,sp=((0.,-196.),(4.,-252.),(6.,-322.),(8.,-372.)),hd=(12.,-428.),ya=.15,al=((-74.,-304.),(-128.,-250.)),ar=((82.,-304.),(138.,-250.)),pl='faust',pr='faust',wl=2.3,wr=.8,ll=((-30.,-112.),(-52.,-52.),(-44.,-10.)),lr=((44.,-112.),(26.,-52.),(54.,-10.)),pu=.5,lid=(-.15,-.15),mu='gerade',sw=((-80.,-150.),(-160.,-160.),(-190.,-240.),(-150.,-300.)))
def f3(t):
    K=[(0,PB),(20,dict(PB,py=1.,px=0.,no=.5,hd=(14.,-420.),lid=(-.05,-.05)),4,'snap'),(30,dict(PB,ya=-.6,px=-.9,py=.2,ti=-.08),3,'snap'),(37,dict(PB,ya=.8,px=.9,py=.2,ti=.08),3,'snap'),(44,dict(PB,ya=.7,px=.9,ar=((90.,-330.),(150.,-400.)),wr=-1.,an=.8,lid=(.2,.2),mu='zaehne'),4,'hau'),(51,dict(PB,ya=.7,px=.9,ar=((100.,-290.),(166.,-240.)),wr=.5,an=.8,lid=(.2,.2),mu='zaehne'),2,'snap'),(55,dict(PB,ya=.7,px=.9,ar=((100.,-300.),(164.,-270.)),wr=.2,lid=(-.2,-.2),mu='o',J=.7,pu=.7),3,'pop'),(65,dict(PB,ya=.1,px=0.,lid=(.1,.1),mu='gerade',pu=.4),4,'soft'),(74,dict(PB,ya=.1,px=0.,lid=(.1,.1),mu='gerade',pu=.4,al=((-80.,-310.),(-140.,-290.)),ar=((86.,-310.),(146.,-290.)),wl=2.9,wr=.2),4,'soft')]
    f=EASE['in'](lin(80,92,t));au=max(0,t-92);rot_=1.50*f-.10*abs(sin(au*.8))*math.exp(-au*.35)
    S=Fig(K,x=390.,y=GY+16,sc=1.25,face=1,rot=0.)
    def go(c):
        sh=ruckeln(t,92,s=18.);cx=lerp(300,470,EASE['soft'](lin(84,98,t)));NAH(c,t,[(10,20,2.5,400,480),(30,44,2.1,400,520)],lerp(1.42,1.24,sm(84,98,t)),cx+sh[0],lerp(620,690,sm(84,98,t))+sh[1]);szene(c,t,lambda:oma_(c,t,0.,0.,None,q=dict(strick=1.,no=.75,hl=(-10.,-60.),hr=(60.,-60.),nl=-.05,nr=-.02,ruh=0.) if t>12 else {}))
        S.draw(c,t,rot=rot_+.02*sin(t*1.2)*(74<=t<82));staub(c,700,GY+16,(t-92)/12.,70.);klatsch(c,720,GY-60,t-92,190.,11)
        for i in range(2): u=((t-100+i*7)%14)/14.;t>=100 and Pic(c).line([(880+i*30,GY-250-u*60),(890+i*30,GY-262-u*60),(900+i*30,GY-250-u*60)],3.5,'#FFFFFF',(.5,.5),.0)
        if t<9: c.resetMatrix();gestrick(c,lerp(-60,1100,EASE['in'](lin(0,9,t))),1100)
    return board(go)
# ================================================================== 23  that's that (0-96)
OYS=GY+14-114*1.25
def gehen(ph,**k):
    a=2*pi*ph;q=dict(steh=1.,strick=0.,no=.2,fl=(-20.+26*cos(a),96.-max(0,18*sin(a))),fr=(26.-26*cos(a),96.-max(0,-18*sin(a))),afl=-.2*max(0,sin(a)),afr=-.2*max(0,-sin(a)),kp=(6.,-196.-5*abs(sin(a))),lean=.04+.03*sin(a),hl=(-60.,-40.),el=(-84.,-80.),hr=(96.,-40.),er=(100.,-84.),pl='ruhe',pr='ruhe',wl=1.7,wr=1.3,mu='smile');q.update(k);return q
def steif(c,x,y,t,s=1.25,**k): c.save();c.translate(x,y);c.scale(s,s);katze(c,dict(PB,ya=.1,lid=(.1,.1),pu=.35,mu='gerade',al=((-80.,-310.),(-140.,-290.)),ar=((86.,-310.),(146.,-290.)),wl=2.9,wr=.2,**k),t);c.restore()
def f4(t):
    heb=EASE['soft'](lin(26,34,t));ab=t>=66
    x=lambda t:lerp(-40,40,lin(4,11,t)) if t<11 else lerp(40,560,lin(11,26,t)) if t<26 else 560+7.5*max(0,t-66)
    hop=70*sin(pi*lin(4,11,t))
    dia=None
    if 36<=t<44: u=lin(36,44,t);dia=(560+u*70,lerp(GY-150,GY,u*u) if u<.62 else GY-20-40*sin(pi*(u-.62)/.38),u*3)
    elif 44<=t<49: dia=(630,GY-14,.3)
    elif 49<=t<55: u=lin(49,55,t);dia=(lerp(630,690,u),lerp(GY-14,GY-330,u)-60*sin(pi*u),u*8)
    def go(c):
        NAH(c,t,[(55,66,2.3,630,560)],1.12,lerp(330,560,EASE['soft'](lin(8,26,t)))+max(0,t-72)*3,650);strasse(c,t);laterne(c,250,vorn=0);bank(c);bank(c,vorn=1)
        if t<26:
            ph=(t-11)/9.;q=gehen(ph) if t>=11 else gehen(0.,fl=(-10.,90.),fr=(40.,90.),afl=.4,afr=.4) if t>=4 else dict(strick=0.,hl=(-60.,-10.),hr=(90.,-10.),pl='flach',pr='flach',el=(-86.,-60.),er=(104.,-60.),no=.2)
            y=OY if t<4 else lerp(OY,OYS,lin(4,11,t))-hop;
            t<26 and steif(c,390,GY+16,t,rot=1.5)
            c.save();c.translate(x(t),y);c.scale(OS,OS);oma(c,q,t);c.restore()
        else:
            hal=dict(hr=(110.,-176.),er=(120.,-90.),pr='griff',wr=-1.3,no=-.1,ya=.5) if 54<=t<66 else dict(hr=(96.,-60.),er=(104.,-90.),pr='offen',wr=-.6) if 49<=t<54 else {}
            q=gehen((t-66)/9. if ab else 0.,**hal);
            if 44<=t<50: q['fr']=(46.,80.);q['afr']=-.5
            q['hl']=(-30.,-60.);q['kp']=(6.,-196.);c.save();c.translate(x(t),OYS);c.scale(OS,OS)
            def tr(G,qq,out): c.save();u=heb;c.translate(lerp((390-560)/OS,-190,u),lerp((GY+16-OYS)/OS,-24,u)-30*sin(pi*u));katze(c,dict(PB,ya=.1,lid=(.1,.1),pu=.35,mu='gerade',al=((-80.,-310.),(-140.,-290.)),ar=((86.,-310.),(146.,-290.)),wl=2.9,wr=.2,rot=1.5+.05*sin(t*.7)*ab),t);c.restore()
            oma(c,q,t,hinter=tr,vor=lambda G,qq,out:54<=t<66 and diamant(c,qq['hr'][0]+10,qq['hr'][1]-44,.8));c.restore()
            54<=t<66 and funkel(c,x(t)+165,OYS-290,t-57,50.)
        dia and diamant(c,dia[0],dia[1]-20,1.,dia[2]);laterne(c,250,licht=0);klatsch(c,620,GY,t-41,50.,6)
        if t>=86: c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),TK,.55*(1 if t in(86,87) or t>=90 else .2)+.45*lin(91,95,t))
    return board(go)
# ================================================================== 24  a warm room (0-156)
FE=dict(grau=('#7A86A8','#4E5878','#A2AEC8','#F1F3FF','#A9B2D2'),rot=('#DB7F3E','#9A4E2C','#F0A868','#FFF3E0','#D9B898'),weiss=('#E4E1F0','#A9A3CC','#FFFFFF','#FFFFFF','#C9C4E0'),braun=('#8A5A44','#5A3630','#B07C60','#F1E4D4','#BFA490'),siam=('#E6D2B0','#B4946E','#F6EBD2','#6B4A42','#46302E'))
def z_klappe(G,X,Y): G.line([(-60,-34),(X*1.2-30,-14),(X*1.2-6,10),(60,40)],4.5,TK,(1,1),sm=False);G.group([(blob([(X*1.2-50,-24,0),(X*1.2-8,-24,0),(X*1.2-10,6),(X*1.2-30,14),(X*1.2-48,2)]),'#3A3350')],lw=3.)
def z_monokel(G,X,Y): G.c.drawPath(ell(X*1.2+28,-8+Y,25,25),skia.Paint(AntiAlias=True,Color=col(GU),Style=skia.Paint.kStroke_Style,StrokeWidth=5.));G.line([(X*1.2+50,2+Y),(X*1.2+66,40),(56,76)],2.6,GU);G.group([(rrect(-34,-126,68,72,5),'#3A3350'),(rrect(-56,-62,112,13,6),'#3A3350')],[(R4(-60,-76,120,13),ROT)],lw=4.)
def z_brille(G,X,Y): G.group([(tube([(-60,-40),(X,-50),(60,-40)],[8,8,8]),'#6A4A38')],lw=3.4);[G.group([(ell(X+sg*24,-48,20,16),GU)],lw=3.4) or G.group([(ell(X+sg*24,-48,13,10),'#8FE0F0')],lw=2.) for sg in(-1,1)]
def z_maske(G,X,Y): [G.line([(X*1.2+sg*52,-14),(X*1.2+sg*78,-34+20*(sg>0))],8.,ROTD,(1,.4)) for sg in(-1,1)];G.line([(-58,-30),(X,-38),(58,-30)],9.,ROTD,(1,1))
def z_krone(G,X,Y): G.group([(poly([(-34,-52),(-42,-104),(-18,-80),(0,-112),(18,-80),(42,-104),(34,-52)]),GU)],[(poly([(-50,-110),(-10,-110),(-14,-50),(-50,-50)]),GUD)],lw=4.);G.group([(ell(0,-68,7,7),'#54B0A0')],lw=2.4)
KATZEN=[(-560,'grau',z_klappe,('#4F9A6E','#2F6A50')),(-370,'rot',z_brille,('#3F78B8','#284E86')),(-180,None,None,None),(20,'weiss',z_monokel,('#8E5BA8','#5E3478')),(210,'siam',z_maske,('#54B0A0','#33786E')),(410,'braun',z_krone,('#E8A03A','#A8662A'))]
SOFA=GY-150.
def stube(c,t=0,steine=5):
    G=Pic(c,4.6);G.fill(R4(-1600,-600,3600,1500),'#E3A06A');[G.fill(R4(-1600+i*120,-600,60,1500),'#D98F5C') for i in range(30)];G.fill(R4(-1600,700,3600,200),'#A85E48');G.fill(R4(-1600,690,3600,14),'#F1C48E');G.fill(R4(-1600,GY,3600,600),'#8A4A44');[G.fill(R4(-1600,GY+30+i*50,3600,5),'#743A3A') for i in range(8)];G.fill(ell(-60,GY+120,820,86),'#C2544E');G.fill(ell(-60,GY+120,700,66),'#E9B45E');G.fill(ell(-60,GY+120,660,60),'#C2544E')
    # the window, and the night's outside
    G.group([(R4(-1010,130,250,360),'#F1E0C0')],lw=4.6);G.group([(R4(-990,150,210,320),N1_)],[(ell(-860,230,46,46),'#F4F1D8'),(R4(-990,400,90,80),'#2A3678'),(R4(-880,370,110,110),'#232E6A')],lw=3.);G.line([(-885,150),(-885,470)],8.,'#F1E0C0',(1,1),sm=False)
    # what one collects
    G.group([(R4(-560,330,900,24),'#8A4A3E')],[(R4(-560,344,900,14),'#64322E')],lw=4.4);[G.group([(poly([(u,354),(u+26,354),(u,390)]),'#64322E')],lw=3.4) for u in(-480,240)]
    F_=('#8FF0F4','#F2788E','#B8E86A','#F6C94A','#B48CF0','#8FF0F4')
    for i in range(6):
        if i<steine or i==5 and steine>5: stein(c,-490+i*130+(0 if i<5 else 0),300,F_[i],(.9,1.05,.85,1.,.95,1.)[i])
    G.group([(R4(272,232,54,98),'#7C4FA0')],[(R4(272,232,20,98),'#4B2C6E')],lw=3.8);[G.line([(299,232),(299+u,232-70+abs(u)*.5)],8.,'#5FA38B',(1,.3)) for u in(-44,-18,14,42)]
    # the sofa
    G.group([(rrect(-700,440,1260,330,60),'#7C4FA0')],[(R4(-700,440,1260,60),'#9A6CC0'),(R4(-700,690,1260,100),'#5A3478')]+[(R4(-700+i*420,440,6,330),'#5A3478') for i in(1,2)],lw=5.);G.group([(rrect(-690,SOFA-10,1240,130,30),'#8E5FB4')],[(R4(-690,SOFA+60,1240,80),'#5E3A80')],lw=5.);[G.group([(rrect(u,590,120,290,46),'#7C4FA0')],[(R4(u,590,40,290),'#5A3478')],lw=5.) for u in(-770,510)];[G.group([(R4(u,870,34,40),'#4A2A2E')],lw=4.) for u in(-720,540)]
def stein(c,x,y,cl,s=1.):
    G=Pic(c,4.);T=lambda P:[(x+p[0]*s,y+p[1]*s) for p in P];G.group([(poly(T([(-34,-22),(34,-22),(48,2),(0,34),(-48,2)])),cl)],[(poly(T([(-34,-22),(0,-22),(-18,2),(-48,2)])),mixc(cl,'#FFFFFF',.6)),(poly(T([(18,2),(48,2),(0,34)])),mixc(cl,'#2A2050',.35)),(poly(T([(0,-22),(34,-22),(18,2),(-18,2)])),mixc(cl,'#FFFFFF',.25))],lw=4.)
def sessel(c,x=860.):
    G=Pic(c,4.8);G.group([(rrect(x-170,430,340,440,90),'#4F9A8A')],[(R4(x-170,430,100,440),'#33706A')],lw=5.);G.group([(rrect(x-150,GY-190,300,120,30),'#62B09E')],[(R4(x-150,GY-130,300,80),'#3F8074')],lw=5.);[G.group([(rrect(x+u,GY-290,80,290,38),'#4F9A8A')],[(R4(x+u,GY-290,26,300),'#33706A')],lw=5.) for u in(-210,130)]
def lampe(c,x): G=Pic(c,4.6);G.fill(ell(x,330,430,430),'#FFE6A8',.22);G.fill(ell(x,330,260,260),'#FFE6A8',.22);G.group([(tube([(x,GY),(x,380)],[8,7],False),GUD)],lw=4.);G.group([(poly([(x-60,250),(x+60,250),(x+110,400),(x-110,400)]),'#FFF1C4')],[(R4(x-120,380,240,30),'#F2C46A')],lw=4.4);G.group([(ell(x,GY,70,16),GUD)],lw=4.)
def reihe(c,t,blick,pu=.25,lid=.35,mu='zu',nick=0.,er=True,erq=None,zu=0.):
    """all of them. blick: where they look, -1..1 each"""
    for i,(x,f,z,p) in enumerate(KATZEN):
        if f is None:
            if er: c.save();c.translate(x,SOFA+16);c.scale(1.02,1.02);katze(c,dict(SITZ,pul=1,gurt=0,**(erq or {})),t,rand='#FFD98A',r=(-5.,4.));c.restore()
            continue
        b=blick(i) if callable(blick) else blick;ya=b*.8;l=lerp(lid,1.,zu);c.save();c.translate(x,SOFA+16);s=(1.0,.94,0,1.,.92,1.10)[i];c.scale(s,s);katze(c,dict(SITZ,sr=(46.,38.,40.,19.) if i!=5 else (62.,60.,56.,24.),pul=1,puf=p,gurt=0,fell=FE[f],zier=z,ya=ya,px=b,py=.25 if abs(b)>.05 or pu>.6 else 0.,hd=(14.+b*10,-280.+nick*12),no=nick,pu=pu,lid=(l,l),mu=mu,ohr=0.),t+i*7,rand='#FFD98A',r=(-5.,4.));c.restore()
def g1(t):
    # in: 0  put down: 24  the stone: 36  sits: 60  look: 64  all of them: 84  the ball: 100
    ein=t<62
    def rolle(t):
        if t<104: return None
        u=lin(104,120,t);v=lin(124,140,t);return lerp(700,-620,EASE['soft'](u)) if t<124 else lerp(-620,60,EASE['soft'](v))
    bx=rolle(t);blick=0.
    if bx is not None: blick=lambda i:max(-1.,min(1.,(bx-KATZEN[i][0])/330.))
    elif 84<=t<104: blick=lambda i:(1. if KATZEN[i][0]<-180 else -1.)*EASE['snap'](lin(84,87,t))
    nick=max(sin(pi*lin(92,97,t)),0.) if t<104 else 0.;gross=bx is not None;zu=EASE['soft'](lin(142,148,t))
    if t<26: erq=None
    elif t<64: erq=dict(ya=.0,px=0.,lid=(-.1,-.1),pu=.4,mu='gerade')
    elif t<72: erq=dict(ya=-.8,px=-.9,lid=(-.1,-.1),pu=.3,mu='gerade')
    elif t<80: erq=dict(ya=.8,px=.9,lid=(-.1,-.1),pu=.3,mu='gerade')
    elif t<104: erq=dict(ya=.0,px=0.,lid=(-.15,-.15),pu=.25,mu='zaehne' if t>=88 else 'gerade')
    elif t<124: b=blick(2);erq=dict(ya=.1,px=0.,py=-.4,lid=(.5,.5),pu=.25+.4*(t>112),mu='gerade') if t<114 else dict(ya=.1,px=b,py=.7,lid=(.3,.3),pu=.7,mu='gerade')
    elif t<142: b=blick(2);erq=dict(ya=b*.8,px=b,py=.3,lid=(-.1,-.1),pu=1.,mu='o' if t<134 else 'zu',J=.6)
    else: erq=dict(ya=.1,ti=.12*zu,lid=(1.,1.) if zu>.5 else (.4,.4),mu='selig' if zu>.5 else 'zu',hd=(18.,-276.))
    def go(c):
        NAH(c,t,[(64,84,2.2,-170,590),(84,92,1.35,-80,600),(114,122,2.6,-170,560)],1.0+.03*sm(140,156,t),lerp(-60,40,EASE['soft'](lin(92,106,t))),560);stube(c,t,5 if t<50 else 6);lampe(c,1130);sessel(c)
        reihe(c,t,blick,pu=1. if gross and zu<.5 else .25,lid=-.05 if gross else .42,mu=('o' if gross and t<124 and 0 else 'zu'),nick=nick,er=t>=26,erq=erq,zu=zu)
        def tra(x,y,q,hin=None): c.save();c.translate(x,y);c.scale(OS,OS);oma(c,q,t,rand='#FFF1C4',hinter=hin);c.restore()
        if t<62:
            x=lerp(-1500,-330,lin(0,22,t)) if t<22 else -330. if t<34 else lerp(-330,700,lin(34,60,t));gehend=t<22 or t>=34;q=gehen(t/9. if gehend else 0.,hl=(-30.,-60.) if t<24 else (-60.,-40.));wurf=40<=t<48
            if wurf: q.update(hr=(60.,-250.) if t>=43 else (120.,-60.),er=(116.,-170.) if t>=43 else (120.,-90.),pr='offen',wr=-2.2 if t>=43 else .6)
            def hin(G,qq,out): t<24 and (c.save(),c.translate(-190,-24),katze(c,dict(PB,ya=.1,lid=(.1,.1),pu=.35,al=((-80.,-310.),(-140.,-290.)),ar=((86.,-310.),(146.,-290.)),wl=2.9,wr=.2,rot=1.5),t),c.restore())
            tra(x,GY+60-114*OS,q,hin)
            if 43<=t<52: u=lin(43,50,t);diamant(c,lerp(x+70,160,u),lerp(GY-380,300,u)-150*sin(pi*u),.95,u*9)
        else:
            k=t*.5;tra(860,GY-190,dict(takt=k,no=.75,mu='smile'));c.save();c.translate(860,GY-190);c.scale(OS,OS);c.restore();e=(860+92*OS,GY-190-112*OS)
            if bx is not None: faden(c,[e,(800,GY+60),(lerp(760,bx,.5),GY+110),(bx+30,GY+70)])
            knaeuel(c,bx if bx is not None else 700,GY+60,44.,(bx or 0)*.02)
        klatsch(c,-180,SOFA-10,t-26,90.,8);funkel(c,190,276,t-51,50.);klatsch(c,160,300,t-50,60.,6)
        if t>=146: G=Pic(c);[G.line([(KATZEN[i][0]+40+j*26,SOFA-330-u*60),(KATZEN[i][0]+56+j*26,SOFA-340-u*60),(KATZEN[i][0]+72+j*26,SOFA-330-u*60)],4.,'#FFF6E0',(.4,.4),1-u) for i in range(6) for j in(0,1) for u in(((t+i*5+j*9)%18)/18.,)]
        if t<5: c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),TK,1-t/5.)
    return board(go)
# ================================================================== 25  click, click (0-66)
def cape(c,G,q,out,t=0):
    x,y=q['sp'][3];w=10*sin(t*.35);T=lambda P:[(x+p[0],y+p[1])+tuple(p[2:]) for p in P];G.group([(blob(T([(14,0,0),(-60,-6),(-150,20+w),(-250,10-w,0),(-222,60+w),(-262,110-w,0),(-150,120),(-60,90),(10,40,0)])),'#54B0A0')],[(blob(T([(-20,30,0),(-100,56),(-180,70+w),(-280,60,0),(-280,160,0),(-100,160,0),(0,60,0)])),'#33786E')])
def g2(t):
    fw=dict(fell=FE['weiss'],auge=('#8FE0F0','#5AA8E0'),gurt=0)
    y=lambda t:lerp(-520,244,lin(0,8,t)**2) if t<8 else 244.
    S=Fig([(0,dict(BALL_,**fw)),(7,dict(DREI,**fw),2,'snap'),(17,dict(DREI,lid=(.42,.42),mu='schief',ti=.1,px=.6,**fw),4,'pop'),(28,dict(DREI,lid=(.1,.1),mu='gerade',ti=.1,px=-.8,py=.3,pu=.2,ohr=-.2,**fw),2,'snap'),(38,dict(DREI,lid=(-.1,-.1),mu='gerade',ti=.05,px=-.8,py=.6,pu=.7,**fw),4,'soft'),(48,dict(DREI,lid=(-.2,-.2),mu='o',J=.8,ti=0.,px=-.6,py=.7,pu=1.,**fw),4,'soft')],x=600.,y=y,sc=1.15,face=1)
    def go(c):
        z=lerp(1.12,3.6,EASE['in'](lin(34,60,t)));sh=ruckeln(t,8,s=10.);stadt(c,z,lerp(700,706,sm(30,60,t))+sh[0],lerp(110,-14,sm(30,60,t))+sh[1],t,mond=(1340,290,230),bis=1);G=Pic(c)
        S.draw(c,t,rand='#FFFFFF',hinter=lambda G,q,out:cape(c,G,q,out,t));staub(c,600,244,(t-8)/11.,46.)
        if t>=60: c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),TK)
    return board(go)
SZ=[(a1,74),(a2,128),(a3,98),(b1,56),(b2,66),(b3,48),(c1,46),(c2,102),(c3,66),(c4,78),(d1,84),(d2,52),(d3,72),(d4,68),(d5,64),(e1,68),(e2,48),(e3,124),(e4,92),(f1,26),(f2,34),(f3,112),(f4,96),(g1,158),(g2,68)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='samt'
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
