"""nacht.py: "Knight shift". python3 nacht.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/nacht.mp4
He's the last knight, and it's a duel. It only wants to clean. But whatever it swallows, it's got"""
from saal import *
OUT='/home/claude/test/'
BY=GY+72.                                                        # where feet are, on the carpet
def NAH(c,t,L,*g):
    for a,b,z,x,y in L:
        if a<=t<b: return KZ(c,z*(1+.0014*(t-a)),x,y)
    KZ(c,*g)
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.26),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def staub(c,x,y,u,r=40.,cl='#CFC6EE',cd='#9488C4',seed=1):
    if not 0<u<1: return
    G=Pic(c,3.);R=random.Random(seed);P=[(x+sg*r*(a+1.6*u),y-r*b*(.5+u)) for sg in(-1,1) for a,b in((.3,.25),(.9,.5),(1.5,.2))];G.group([(ell(p[0],p[1],r*(1-u)*R.uniform(.5,.85),r*(1-u)*R.uniform(.45,.75)),cl) for p in P],[(R4(x-6*r,y-r*.12,12*r,r),cd)])
def puste(c,x,y,u,a=0.,r=30.,n=4):
    """a cloud of dust that goes somewhere"""
    if not 0<u<1: return
    G=Pic(c,3.);G.group([(ell(x+cos(a)*u*r*(3+i*1.4)+8*sin(i*2.),y+sin(a)*u*r*(3+i)+(i%2-.5)*r*.8,r*(1-u)*(.9-.12*i)*(1+u),r*(1-u)*(.8-.12*i)*(1+u)),'#CFC6EE') for i in range(n)])
def klatsch(c,x,y,d,r=90.,n=9,cl='#FFFFFF',w=10.):
    if 0<=d<7: G=Pic(c);[G.line([polar((x,y),a,r*(.5+.16*d)),polar((x,y),a,r*(.85+.28*d))],w*(1-d/7.)+1.5,cl,(.9,.3),sm=False) for a in [i*2*pi/n+.2 for i in range(n)]]
def stern(c,x,y,r,a=0.,n=8,cl='#FFFFFF',cd='#FFD93B'):
    P=[polar((x,y),a+i*pi/n,r*(1. if i%2==0 else .46)*(1+.22*((i*7)%3-1))) for i in range(2*n)];Q=[polar((x,y),a+i*pi/n,r*.62*(1. if i%2==0 else .46)) for i in range(2*n)];G=Pic(c,4.4);G.group([(poly(P),cd)]);G.fill(poly(Q),cl)
def funkel(c,x,y,d,s=40.,n=12):
    if 0<=d<n: k=sin(pi*d/n)*s;Pic(c).fill(poly([(x,y-k),(x+k*.16,y-k*.16),(x+k,y),(x+k*.16,y+k*.16),(x,y+k),(x-k*.16,y+k*.16),(x-k,y),(x-k*.16,y-k*.16)]),'#FFFFFF')
def striche(c,t,a=0.,n=14,cl='#E6E0FF',al=.5,v=170,seed=0):
    G=Pic(c);c.save();c.translate(960,540);c.rotate(math.degrees(a))
    for i in range(n): R=random.Random(i+seed);y=R.uniform(-560,560);x=(R.uniform(0,2600)-t*v*R.uniform(.8,1.3))%2800-1500;l=R.uniform(240,560);G.line([(x,y),(x+l,y)],R.uniform(4,10),cl,(.1,.8),al,sm=False)
    c.restore()
# ------------------------------------------------------------------ how he stands and goes
def bein2(h,Z,d=1): k,e,_=ik(h,Z,90,92,-d,1.1);return (k,lin2(k,Z,.52),Z)
WACHE=dict(ar=((106.,-258.),(124.,-204.)),wr=-1.5,schwert=-pi/2+.03,al=((-84.,-258.),(-66.,-180.)),mu=0.)
def marsch(ph,wucht=1.,**k):
    """ph: 1 is two steps. he's heavy, and he knows it"""
    o={}
    for n,p in(('lr',0.),('ll',.5)):
        u=(ph+p)%1.
        if u<.55: v=u/.55;x=lerp(80,-74,v);y=0.;a=-.4*max(0,1-v/.14)+.5*max(0,(v-.8)/.2)
        else: v=(u-.55)/.45;x=lerp(-74,80,v*v*(3-2*v));y=-52*sin(pi*v)*wucht;a=.5*(1-v)-.4*v
        o[n]=(x,y-14-12*max(0,a),a)
    b=abs(sin(ph*2*pi));s=sin(ph*2*pi+.4);h=(0.,-184.-9*b);q=dict(sp=(h,(3.+2*s,-222.-9*b),(8.-2*s,-292.-8*b),(12.,-348.-8*b)),hd=(18.,-388.-7*b),ti=.03*s,ll=bein2(add(h,(-18,6)),o['ll'][:2]),lr=bein2(add(h,(20,6)),o['lr'][:2]),fl=o['ll'][2],fr=o['lr'][2],al=((-70.-16*s,-250.),(-52.-56*s,-184.-10*abs(s))),ar=((90.-12*s,-256.),(92.+34*s,-196.-10*abs(s))),wl=1.6-.4*s,wr=1.2-.4*s,rock=-.25+.12*s,sw=((-46.,-84.+8*b),(-104.,-88.+4*b),(-152.,-50.-6*b),(-172.,4.-10*b)),lid=(.25,.25),mu=.6,ya=.7);return {**q,**k}
def Ri(K,**k): return Fig(K,fn=ritter,base=R0,**k)
def zug(c,S,t,l=300.,cl='#F2F6FF',a=.62,hand='ar'):
    """the air where the sword's just been"""
    P=[];Q=[];n=22;t=int(t//S.z)*S.z
    for i in range(n):
        tt=max(0,t-2.2+i*2.2/(n-1));q=S.roh(tt)
        if q.get('schwert') is None: return
        w=tuple(q[hand][-1]);a_=float(q['schwert']);P.append(S.welt(t,polar(w,a_,l)));Q.append(S.welt(t,polar(w,a_,l*lerp(.96,.40,(i/(n-1.))**.7))))
    if hypot(P[-1][0]-P[0][0],P[-1][1]-P[0][1])>90: p1,q1=spline(P[::3]+[P[-1]],10.),spline(Q[::3]+[Q[-1]],10.);Pic(c).fill(poly([tuple(z) for z in p1]+[tuple(z) for z in q1[::-1]]),cl,a)
# ------------------------------------------------------------------ it, and what it's got by now
def hoch(c,x,y,h,t=0,s=1.,fuss=0.,beide=0,ph=0.,px=0.,py=0.,froh=0,lid=0.,hand=None,li=LI1,a=0.,buerste=1,sq=1.,ya=0.,rand=MO):
    """it on one leg, or on two. h: how high its middle is. hand: (x,y,angle,kind,sword) in the picture's numbers. two legs: ph is the walk"""
    c.save();c.translate(x,y);c.scale(s,s);H=(0.,-h)
    if h>30:
        if beide: q=marsch(ph,.8);k=(h-0.)/184.;ritter(c,dict(teile='LR',sp=((0.,-h),(0.,-h-30),(0.,-h-90),(0.,-h-120)),ll=bein2((-18.,-h+6),q['ll'][2]),lr=bein2((20.,-h+6),q['lr'][2]),fl=q['fl'],fr=q['fr']),t,rand)
        else: Z=(fuss,-14.);ritter(c,dict(teile='R',sp=((-20.,-h),(-20.,-h-30),(-20.,-h-90),(-20.,-h-120)),lr=bein2((0.,-h+6),Z),fr=0.),t,rand)
    if hand:
        w=((hand[0]-x)/s,(hand[1]-y)/s);o=(6.,-h-46.);d=hypot(w[0]-o[0],w[1]-o[1]);m1=(o[0]+(w[0]-o[0])*.10,o[1]-max(40,d*.42));wi=hand[2];m2=polar(w,wi+pi,max(34,d*.28))
        sauger(c,0,-h,t,1.,a,li,px,py,1.,froh,lid,rand,buerste=buerste,sqx=sq,ya=ya);schlauch(c,[o,m1,m2,polar(w,wi+pi,14)],10.5,rand);len(hand)>4 and hand[4] is not None and schwert_(c,polar(w,wi,14),hand[4],1.,rand);handschuh(Pn(c,4.6,rand),w,wi,hand[3],1.08,-1)
    else: sauger(c,0,-h,t,1.,a,li,px,py,1.,froh,lid,rand,buerste=buerste,sqx=sq,ya=ya)
    c.restore()
def sog(c,x,y,t,r=150.,sg=1,n=7):
    """how it pulls. (x,y): its mouth, sg: from which side"""
    G=Pic(c)
    for i in range(n): u=((t*1.7+i*3.1)%9)/9.;a=(-.7+1.1*i/(n-1));p=(x+sg*r*(1-u)*cos(a),y+r*(1-u)*sin(a)*.8-6);q_=(x+sg*r*(1-u)*.72*cos(a),y+r*(1-u)*.62*sin(a)*.8-6);G.line([p,q_],5.*(1-u)+1.5,'#FFFFFF',(.2,1),.8,sm=False)
def verschluckt(c,f,x0,y0,x1,y1,u,a=0.):
    """what's being pulled in gets long and thin. f draws it round (0,0)"""
    k=u*u;c.save();c.translate(lerp(x0,x1,k),lerp(y0,y1,k));w=atan2(y1-y0,x1-x0);c.rotate(math.degrees(w));c.scale(1+1.3*sin(pi*min(1,u*1.0)),max(.08,1-.92*k));c.rotate(math.degrees(-w+a*u));f();c.restore()
# ================================================================== 1  midnight (0-92)
def a1(t):
    std=11.985+.015*sm(4,14,t);bong=[16,28,40];sch=max([math.exp(-(t-a)*.16) for a in bong if t>=a]+[0])
    if t<30: return board(lambda c:(KZ(c,2.5-.012*t,UX,370+t*.6),saal(c,0,t+6,0.,std,schlag=sch)))
    S=Ri([(0,dict(WACHE,lid=(1.,1.))),(44,dict(WACHE,lid=(.0,1.)),3,'pop'),(50,dict(WACHE,lid=(.1,.1),br_=4.),3,'pop'),(55,dict(WACHE,lid=(.1,.1),px=-.9),2,'snap'),(60,dict(WACHE,lid=(.1,.1),px=.9),2,'snap'),(66,dict(WACHE,lid=(1.,1.),mu=-1.,no=.4),3,'snap'),(69,dict(WACHE,lid=(1.,1.),mu=1.,no=-.2,ti=-.06),2,'pop'),(76,dict(WACHE,ti=.42,ya=.2,lid=(.3,1.),mu=-.4),3,'snap'),(82,dict(WACHE,ti=-.42,ya=.2,lid=(1.,.3),mu=-.4),3,'snap'),(88,dict(WACHE,lid=(.2,.2),mu=.7),3,'pop')],x=PX,y=GY-PH,sc=1.12)
    def go(c):
        NAH(c,t,[(30,76,3.0,PX+16,GY-PH-388*1.12-4)],1.55,PX+40,GY-PH-300);saal(c,0,t,0.,12.,schlag=0,blick=lambda x:-.9 if t>74 else 0.);S.draw(c,t);u=lin(69,80,t);puste(c,PX+70,GY-PH-352*1.12,u,.15,22.,5);puste(c,PX-40,GY-PH-352*1.12,u,pi-.15,18.,4)
        for a in(76,82): d=t-a-1;klatsch(c,PX+16,GY-PH-356*1.12,d,70.,7,w=7.)
    return board(go)
# ================================================================== 2  he does his rounds (0-66)
def a2(t):
    ab=EASE['in'](lin(6,13,t));x=lambda t:lerp(PX,PX+120,lin(3,13,t)) if t<13 else PX+120 if t<17 else PX+120+(t-17)*8.4 if t<48 else PX+120+31*8.4;y=lambda t:lerp(GY-PH,BY,EASE['in'](lin(4,13,t)))-34*sin(pi*lin(2,12,t))
    gr=dict(sp=((0.,-188.),(4.,-226.),(16.,-292.),(26.,-344.)),hd=(36.,-382.),schwert=-pi/2,ar=((96.,-300.),(70.,-330.)),wr=-1.5,mu=.9,lid=(1.,1.),no=.4)
    S=Ri([(0,WACHE),(2,dict(WACHE,lr=bein2((20.,-190.),(80.,-90.)),fr=-.2,sp=((6.,-196.),(8.,-234.),(8.,-304.),(6.,-360.)),hd=(8.,-400.)),4,'soft'),(12,dict(WACHE,sq=.80,lid=(1.,1.),br_=4.),2,'snap'),(14,dict(WACHE,sq=1.),4,'pop'),(17,lambda t:marsch((t-17)/22.,schwert=-1.25,ar=((96.,-268.),(104.,-226.)),wr=-.9),4,'soft'),(48,dict(gr,lid=(.2,.2),no=0.,py=-.5,px=-.2,ya=.0),5,'pop'),(56,gr,4,'soft')],x=x,y=y,sc=1.12)
    def go(c):
        sh=ruckeln(t,12,s=20.);cx=lerp(470,640,sm(14,48,t));KZ(c,1.28,cx+sh[0],600+sh[1]);saal(c,0,t+92,0.,12.03,blick=lambda x:max(-1.,min(1.,(S.x(t)-x)/260.)) if t<48 else -.1);S.draw(c,t);staub(c,PX+120,BY,(t-12)/12.,56.);[staub(c,x(a)+60,BY,(t-a)/8.,26.) for a in(22,33,44) if t>=a]
    return board(go)
# ================================================================== 3  he's really good (0-112)
KX=1010.
def kerzen(c,t,ab=(0,0,0),x=KX,y=GY+30):
    leuchter(c,x,y,t,h=[1. if not k else .55 for k in ab],an=0)
def stumpf(c,x,y,t,fl=1): G=Pn(c,4.,None);G.group([(poly([(x-12,y+3),(x+12,y-3),(x+12,y-39),(x-12,y-39)]),'#FBF3DC')],[(R4(x-12,y-40,8,46),'#D6C6A8')],lw=3.6);fl and flamme(c,x,y-39,t)
def a3(t):
    X0=760.;H1,H2,H3=22,31,38
    b=dict(sp=((-14.,-172.),(-6.,-210.),(6.,-278.),(14.,-332.)),hd=(24.,-372.),ll=bein2((-34.,-166.),(-110.,-14.)),lr=bein2((8.,-166.),(64.,-14.)),an=.6,ya=.8,rock=-.2,mu=-.2)
    aus=lambda **k:dict(b,**{**dict(al=((-70.,-300.),(-120.,-340.)),wl=-2.4,pl='offen'),**k})
    K=[(0,aus(ar=((70.,-300.),(20.,-350.)),wr=-2.2,schwert=-2.5,lid=(.2,.2))),(14,aus(ar=((40.,-330.),(-40.,-360.)),wr=-2.6,schwert=-2.95,lid=(.35,.35),sp=((-30.,-172.),(-26.,-210.),(-24.,-278.),(-20.,-332.)),hd=(-12.,-374.)),7,'soft'),
     (H1,aus(sp=((20.,-166.),(34.,-202.),(58.,-266.),(74.,-318.)),hd=(90.,-354.),ar=((130.,-300.),(190.,-290.)),wr=.1,schwert=.12,lid=(.2,.2),rock=-.8),2,'snap'),(H2,aus(sp=((10.,-168.),(22.,-206.),(40.,-272.),(52.,-324.)),hd=(66.,-362.),ar=((40.,-300.),(-10.,-270.)),wr=2.8,schwert=2.9,rock=.5),2,'snap'),(H3,aus(sp=((24.,-164.),(40.,-200.),(66.,-262.),(82.,-314.)),hd=(100.,-350.),ar=((140.,-310.),(204.,-322.)),wr=-.15,schwert=-.06,rock=-.9),2,'snap'),
     (50,dict(b,ar=((120.,-250.),(190.,-226.)),wr=.0,schwert=.0,lid=(1.,1.),mu=.6,an=0.,ya=.4,al=((-86.,-262.),(-40.,-206.)),wl=.4),6,'pop'),(76,dict(b,ar=((120.,-262.),(196.,-262.)),wr=.0,schwert=.0,lid=(.1,.1),px=.8,mu=1.,an=0.,ya=.7,al=((-86.,-262.),(-40.,-206.)),wl=.4),4,'pop'),(94,dict(b,sp=((-10.,-178.),(-6.,-216.),(-10.,-286.),(-8.,-340.)),hd=(-4.,-384.),ar=((110.,-256.),(180.,-256.)),wr=.0,schwert=.0,lid=(.1,.1),px=.8,mu=-1.2,an=.1,br_=6.,ya=.7,al=((-86.,-262.),(-40.,-206.)),wl=.4),6,'soft'),(101,dict(b,sp=((-4.,-172.),(8.,-210.),(26.,-276.),(38.,-328.)),hd=(58.,-362.),ar=((116.,-262.),(190.,-262.)),wr=.0,schwert=.0,lid=(1.,1.),mu=1.3,an=0.,ya=.8,al=((-86.,-262.),(-40.,-206.)),wl=.4),2,'pop')]
    S=Ri(K,x=X0,y=BY,sc=1.12);w=S.at(t)['ar'][-1];sch=S.welt(t,(w[0]+14,w[1]));F_=[(56,-92,0),(61,0,1),(66,92,2)]
    def go(c):
        sh=ruckeln(t,H1,H2,H3,s=7.);NAH(c,t,[(50,56,2.0,KX,560),(90,112,1.75,960,600)],1.35,900+sh[0],610+sh[1]);saal(c,0,t+158,0.,12.1,blick=lambda x:.9 if x<900 else -.9);kerzen(c,t,[t>=H1]*3)
        if t<H1: [stumpf(c,KX+u,GY+30-268-(0 if u else 4)-48+1,t+i*5) for i,u in enumerate((-92,0,92))]
        # nothing's happened. then one after the other
        for i,(f,u,_) in enumerate(F_):
            if t<H1: continue
            x0,y0=KX+u,GY+30-268-(0 if u else 4)-47;tx,ty=sch[0]+96+i*62,sch[1]-10;d=lin(f,f+12,t)
            if t<f+12: a=EASE['in'](lin(f-3,f+3,t));x_=lerp(x0+10*a,tx,d);y_=lerp(y0,ty,d*d)-70*sin(pi*d);stumpf(c,x_,y_,t+i*5)
        S.draw(c,t);t<48 and zug(c,S,t)
        for i,(f,u,_) in enumerate(F_):
            if t>=f+12: stumpf(c,sch[0]+96+i*62,sch[1]-10-10*abs(sin((t-f-12)*.6))*math.exp(-(t-f-12)*.3),t+i*5,t<102+i*2);klatsch(c,sch[0]+96+i*62,sch[1]-14,t-f-12,40.,5,w=6.);t>=102+i*2 and puste(c,sch[0]+96+i*62,sch[1]-56,(t-102-i*2)/10.,-1.2,10.,3)
        t>=101 and puste(c,*S.welt(t,(110,-346)),(t-101)/8.,.35,16.,4)
    return board(go)
# ================================================================== 4  something hums (0-84)
def b1(t):
    vx=lambda t:TX+10-max(0,t-16)*11.5 if t<58 else TX+10-42*11.5+max(0,t-66)*11.5;kat=t>=16
    def go(c):
        zoom=t<28;KZ(c,1.95 if zoom else 1.55,TX-20 if zoom else lerp(1900,1680,sm(28,56,t)),GY-60 if zoom else 735);saal(c,0,t+270,0.,12.2,dock=1. if (t//4)%2 or t>10 else .3,li=LI1 if t>=8 else '#F2A83A');x=vx(t);wand=58<=t<66;dr=EASE['soft'](lin(60,66,t))
        c.save();
        if t<34: M=skia.Path();M.addRect(skia.Rect.MakeLTRB(-2000,-900,TX+150,2000));
        y=BY+16-(1-EASE['soft'](lin(6,22,t)))*70
        if t<20: c.clipRect(skia.Rect.MakeLTRB(TX-132,GY-100,TX+132,2000))
        q=2*math.exp(-max(0,t-58)*.3)*sin((t-58)*2.) if t>=58 else 0;sauger(c,x+q*4,y,t,1.05,ya=lerp(-1.,1.,dr) if t>=28 else lerp(0.,-1.,sm(16,24,t)),sqx=1-.10*math.exp(-abs(t-58)*.5)*(t>=57));mieze(c,x+q*7+4,y-54,.86,t,lid=.62 if not(58<=t<64) else .3,fl=-1 if t<63 else 1,ti=.10*(58<=t<62));c.restore()
        if t<20 or 1: tisch(c,TX,1. if t>10 else 0.,t,LI1) if t<30 and y<GY+30 else None
        klatsch(c,x-106,y-28,t-58,46.,6,w=7.)
        if t>=30: [Pic(c).fill(ell(x+(1 if t<62 else -1)*(130+i*40),y-6-6*sin(t+i),3.4,3.4),'#E6E0FF',.7-.15*i) for i in range(4)]
    return board(go)
# ================================================================== 5  how it looks to him (0-74)
def drache(c,t):
    """not quite how it was"""
    G=Pic(c);G.fill(R4(0,0,1920,1080),'#C8323E');[G.fill(poly([(960,1000),polar((960,1000),pi+k*pi/14+.03*sin(t*.2),1900),polar((960,1000),pi+k*pi/14+pi/28,1900)]),'#A3202F') for k in range(14)];D='#1A0A20'
    b=1+.02*sin(t*.7);c.save();c.translate(960,1080);c.scale(b,b)
    G.fill(blob([(-900,60,0),(-820,-190),(-560,-330),(0,-380),(560,-330),(820,-190),(900,60,0)]),D);[G.fill(poly([(u-46,-300+abs(u)*.24),(u+6,-300+abs(u)*.24-150),(u+46,-300+abs(u)*.24)]),D) for u in range(-560,600,140)];G.fill(blob([(-520,-190,0),(0,-150),(520,-190,0),(420,-20),(0,40),(-420,-20)]),'#FFB23E');[G.fill(poly([(u,-186+abs(u)*-.02),(u+66,-186+abs(u)*-.02),(u+33,-70)]),D) for u in range(-430,400,74)];[G.fill(poly([(u,20),(u+66,20),(u+33,-60)]),D) for u in range(-330,300,74)]
    [G.fill(poly([(sg*180,-262),(sg*420,-306),(sg*400,-236),(sg*230,-222)]),'#FFE25A') for sg in(-1,1)]
    # and who's riding it
    G.fill(blob([(-150,-350,0),(-190,-520),(-120,-640),(0,-670),(120,-640),(190,-520),(150,-350,0)]),D);[G.fill(poly([(sg*70,-640),(sg*150,-860),(sg*190,-590)]),D) for sg in(-1,1)];[G.fill(poly([(sg*24,-560),(sg*110,-600),(sg*96,-540)]),'#FFE25A') for sg in(-1,1)];G.fill(blob([(-90,-500,0),(0,-470),(90,-500,0),(0,-430)]),'#FFB23E');[G.fill(poly([(sg*96,-650),(sg*146,-800),(sg*160,-618)]),'#FFB23E') for sg in(-1,1)];[G.line([(sg*120,-500+k*26),(sg*260,-520+k*44+8*sin(t*.6+k)),(sg*390,-570+k*76+14*sin(t*.6+k))],11.,D,(1.,.2)) for sg in(-1,1) for k in range(3)];Q_=spline([(150,-380),(420,-420),(520,-600),(400,-760),(470,-900+14*sin(t*.4))],8.);G.fill(tube(Q_,[34,38,44,46,18],False),D);[G.fill(poly([add(tuple(Q_[k]),(-6,-20)),add(tuple(Q_[k]),(-6,20)),add(tuple(Q_[k]),(56,-30))]),D) for k in range(12,len(Q_)-8,14)];c.restore()
    for i in range(16): R=random.Random(i);u=((t*1.4+R.uniform(0,30))%30)/30.;G.fill(ell(R.uniform(100,1800)+30*sin(t*.2+i),1080-u*900,7*(1-u)+2,7*(1-u)+2),'#FFD25A')
def b2(t):
    if 31<=t<53: return board(lambda c:(c.translate(960,540),c.scale(1+.012*(t-31),1+.012*(t-31)),c.translate(-960,-540),drache(c,t)))
    b=dict(WACHE,ya=.75,px=.8,ar=((104.,-250.),(92.,-180.)),wr=1.5,schwert=1.75)
    S=Ri([(0,dict(b,mu=.6,lid=(.3,.3))),(6,dict(b,mu=0.,lid=(.0,.0),br_=5.,px=.9),2,'snap'),(14,dict(b,mu=-1.,lid=(-.2,-.2),pu=1.,br_=12.,an=-.5,hd=(2.,-396.),sw=((-20.,-110.),(-40.,-170.),(-20.,-230.),(-50.,-280.))),2,'pop'),(20,dict(b,vi=1.,mu=-1.,lid=(-.2,-.2),pu=1.,an=-.5,no=.3),2,'snap'),(28,dict(b,vi=0.,mu=-1.,lid=(-.1,-.1),pu=.9,an=-.3,br_=10.),2,'snap'),(53,dict(b,vi=0.,mu=-1.,lid=(-.1,-.1),pu=.9,an=-.3,br_=10.)),(59,dict(b,lid=(1.,1.),mu=-.5,an=.2),3,'soft'),(65,dict(b,lid=(.2,.2),pu=.5,mu=-.3,an=1.,ti=.05,hd=(18.,-396.)),3,'pop')],x=760.,y=BY,sc=1.12)
    return board(lambda c:(KZ(c,2.7+.006*t,800,BY-388*1.12+16),saal(c,0,t+354,0.,12.25,podest_=0),S.draw(c,t),klatsch(c,776,BY-436,t-21,80.,7) if t<31 else None))
# ================================================================== 6  he throws it down (0-116)
HW=lambda t:(1230.+max(0,t-0)*0)
def b3(t):
    X0=820.;los,liegt=26,34;VX=lambda t:lerp(1700,1290,lin(20,52,t)) if t<52 else 1290.;weg=lin(48,54,t);da=t>=66
    b=dict(ya=.75,px=.7,an=.6,lid=(.2,.2),mu=-.2,schwert=None)
    ohne=dict(nackt='r')
    S=Ri([(0,dict(b,al=((20.,-250.),(96.,-250.)),pl='griff',wl=.1,vl=1,ar=((104.,-270.),(130.,-240.)),wr=.0,pr='offen')),(8,dict(b,al=((-30.,-262.),(20.,-262.)),pl='griff',wl=3.1,vl=1,ar=((104.,-276.),(136.,-250.)),wr=.0,**ohne),3,'snap'),(17,dict(b,al=((-60.,-330.),(-90.,-400.)),pl='griff',wl=-1.8,vl=1,ar=((104.,-256.),(120.,-196.)),wr=1.,sp=((-6.,-184.),(-10.,-222.),(-18.,-290.),(-18.,-344.)),hd=(-10.,-386.),**ohne),6,'soft'),(los,dict(b,al=((70.,-270.),(150.,-230.)),pl='offen',wl=.4,vl=1,ar=((90.,-256.),(60.,-190.)),wr=1.6,sp=((6.,-180.),(16.,-216.),(36.,-280.),(48.,-332.)),hd=(64.,-370.),**ohne),2,'snap'),(38,dict(b,al=((-86.,-262.),(-40.,-206.)),pl='faust',wl=.4,ar=((104.,-256.),(100.,-190.)),wr=1.4,mu=.7,lid=(.35,.35),ti=-.08,**ohne),6,'pop'),(54,dict(b,al=((-86.,-262.),(-40.,-206.)),wl=.4,ar=((104.,-256.),(100.,-190.)),wr=1.4,mu=-.2,lid=(-.1,-.1),pu=.8,an=-.2,br_=5.,py=.6,**ohne),3,'snap'),(86,dict(b,al=((-86.,-262.),(-40.,-206.)),wl=.4,ar=((100.,-300.),(110.,-350.)),wr=-1.4,mu=-1.,lid=(-.1,-.1),pu=.8,an=-.4,br_=6.,ya=.5,px=.9,py=-.3,**ohne),4,'pop'),(100,dict(b,al=((-86.,-262.),(-40.,-206.)),wl=.4,ar=((100.,-300.),(110.,-350.)),wr=-1.4,mu=-1.,lid=(-.1,-.1),pu=.8,an=-.4,br_=6.,ya=.7,px=.9,py=.6,**ohne),3,'snap')],x=X0,y=BY,sc=1.12)
    def go(c):
        NAH(c,t,[(56,72,2.0,1290,GY-90),(84,98,2.5,870,BY-420)],1.32,1060,640);saal(c,0,t+428,0.,12.3,blick=lambda x:max(-1.,min(1.,(1150-x)/300.)));x=VX(t);y=BY+16
        fl=(lambda s=1.:handschuh(Pn(c,4.6),(0.,0.),-.2,'ruhe',1.1,-1))
        if los<=t<liegt: u=lin(los,liegt,t);c.save();c.translate(lerp(X0+170,1130,u),lerp(BY-250,BY+2,u*u)-60*sin(pi*u));c.rotate(u*500);fl();c.restore()
        elif liegt<=t<48: c.save();c.translate(1130,BY-2);c.rotate(172);fl();c.restore();klatsch(c,1130,BY,t-liegt,60.,7,w=7.)
        elif 48<=t<54: verschluckt(c,lambda:(c.rotate(172),fl()),1130,BY-2,x-96,y-14,weg)
        if t<8: pass
        S.draw(c,t,vor=lambda G,q,out:(8<=t<los) and (lambda w:(c.save(),c.translate(w[0]+(-24 if t<17 else -14),w[1]+(6 if t<17 else -26)),c.rotate(200 if t<17 else -100+12*sin(t)),fl(),c.restore()))(q['al'][-1]))
        wackel=.09*sin(t*1.9)*(54<=t<64);dick=1+.16*sin(pi*lin(53,60,t))
        if da:
            u=EASE['pop'](lin(66,71,t));wk=t>=74;h=(x+30+(24*sin(t*.55) if wk else 0),y-lerp(60,270,u));hoch(c,x,y,0,t,1.05,px=0. if t<80 else -.7,py=-.6,froh=1 if 72<=t<100 else 0,hand=(h[0],h[1],-pi/2+(.4*sin(t*.55) if wk else 0),'offen',None),ya=-.6)
            up=lin(66,76,t);t<84 and mieze(c,x-0+up*150,y-54-260*sin(pi*min(1,up*1.0))*(up<1)+(54*up),.86,t,lid=-.1,pu=1.,mu='o',auf=1.,fl=1,a=.3*sin(pi*up),ohr=-.4)
            klatsch(c,x,y-60,t-66,120.,9)
        else: sauger(c,x,y,t,1.05,ya=-1.,a=-.10*(46<=t<54)+wackel,sqx=dick,lid=0 if t<57 or t>=62 else 1.,li=LI1 if t<56 else ('#F2A83A' if (t//3)%2 else '#8FE05A'));mieze(c,x+4,y-54-6*(dick-1)*20,.86,t,lid=.62 if t<57 else .1,fl=-1,a=wackel*1.4,py=.8 if t>=57 else 0.)
        44<=t<54 and sog(c,x-100,y-14,t,150.,-1);t>=84 and t<200 and da and t>=84 and mieze(c,1690,y+4,.9,t,lid=.2,pu=.8,fl=-1)
    return board(go)
# ================================================================== 7  first try (0-104)
OL=dict(teile='lrRtk',nackt='r')                                 # without the left leg, and without the right glove
def hopp(t,p=8.,h=46.): return -h*abs(sin(pi*t/p))
def c1(t):
    X1=1150.;CH=22
    def x(t): return 820. if t<12 else lerp(820,X1,EASE['soft'](lin(12,CH,t))) if t<CH else X1
    b=dict(nackt='r',hand='l',vl=1,ya=.8,an=.9,lid=(.2,.2),mu=-.3,ar=((80.,-250.),(110.,-200.)),wr=1.)
    st=lambda **k:dict(b,**{**dict(sp=((10.,-164.),(30.,-198.),(66.,-254.),(88.,-300.)),hd=(108.,-334.),al=((130.,-220.),(182.,-150.)),wl=.5,schwert=.75,ll=bein2((-8.,-158.),(-120.,-14.)),lr=bein2((30.,-158.),(70.,-14.)),rock=-.5),**k})
    zi=lambda d:st(sp=((-6.,-176.),(4.,-212.),(20.,-276.),(30.,-326.)),hd=(36.,-364.),al=((110.,-240.),(182.,-150.)),lid=(1.,1.),mu=-1.)
    e=dict(OL,hand='l',vl=1,ya=.7,al=((110.,-240.),(182.,-150.)),wl=.5,schwert=.75,lr=bein2((30.,-170.),(60.,-14.)))
    S=Ri([(0,dict(b,al=((-84.,-258.),(-60.,-180.)),schwert=1.7,wl=1.5)),(4,dict(b,sp=((-14.,-176.),(-14.,-214.),(-14.,-284.),(-10.,-338.)),hd=(-4.,-378.),al=((0.,-350.),(-40.,-410.)),wl=-2.2,schwert=-2.5,ll=bein2((-34.,-170.),(-100.,-14.)),lr=bein2((8.,-170.),(60.,-14.)),mu=.2),6,'soft'),(13,dict(b,sp=((10.,-190.),(16.,-228.),(22.,-298.),(24.,-352.)),hd=(34.,-392.),al=((20.,-370.),(-10.,-430.)),wl=-2.0,schwert=-2.3,ll=bein2((-10.,-184.),(-130.,-60.)),lr=bein2((30.,-184.),(120.,-70.)),fl=.5,fr=-.4,mu='x' if 0 else -.8,rock=-.6),4,'soft'),(CH-1,st(),2,'snap'),
      (32,zi(0),3,'snap'),(37,st(lid=(.2,.2)),3,'snap'),(42,zi(1),3,'snap'),(46,st(lid=(.2,.2)),3,'snap'),(50,zi(2),2,'snap'),(53,st(lid=(.0,.0),px=-.9,py=.6,an=.2,mu=-.6,br_=4.),3,'snap'),(64,dict(e,lid=(-.2,-.2),pu=1.,mu=-1.,an=-.5,br_=8.,sp=((10.,-190.),(24.,-226.),(50.,-286.),(66.,-334.)),hd=(84.,-370.)),3,'snap'),(74,lambda t:dict(e,lid=(-.1,-.1),pu=.9,mu=-1.,an=-.4,br_=6.,sp=((10.+10*sin(t*.5),-176.),(20.+16*sin(t*.5),-212.),(40.+26*sin(t*.5),-276.),(54.+32*sin(t*.5),-324.)),hd=(70.+36*sin(t*.5),-360.),lr=bein2((30.+10*sin(t*.5),-170.),(60.,-14.)),ar=((90.,-300.+30*sin(t*.5)),(130.,-340.+50*sin(t*.5))),wr=-.8,px=.8),5,'soft')],x=x,y=BY,sc=1.12)
    vx=lambda t:1330. if t<14 else lerp(1330,520,lin(14,40,t)) if t<40 else 520. if t<46 else lerp(520,1080,lin(46,62,t)) if t<62 else 1080. if t<72 else lerp(1080,1480,lin(72,82,t)) if t<82 else 1480.
    auf_=EASE['pop'](lin(86,92,t));LX=X1-134.
    def go(c):
        sh=ruckeln(t,CH+1,65,s=18.);cx=lerp(1060,960,sm(26,40,t)) if t<48 else lerp(960,1230,sm(64,80,t));KZ(c,1.30,cx+sh[0],640+sh[1]);saal(c,0,t+544,0.,12.4,blick=lambda x:max(-1.,min(1.,(vx(t)-x)/300.)));VY=BY+22;h=134*auf_ if t>=86 else 0.;hy=hopp(t-92,9.,50.) if t>=92 else 0;v=vx(t)+ (0 if t<92 else 0)
        w=(v+20+20*sin(t*.5),VY-h+hy-150-90*(auf_ if t>=86 else 1));dick=1+.16*sin(pi*lin(72,80,t))
        def es(): hoch(c,v,VY+(hy if t>=92 else 0),h,t,1.05,px=-.8 if (14<=t<40 or t>=62) else .8,py=-.4,froh=1 if t>=88 else 0,hand=(w[0],w[1],-pi/2+.3*sin(t*.5),'offen' if not 14<=t<62 else 'ruhe',None),ya=(-1. if 14<=t<43 else .9) if t<72 else .6,sq=dick,buerste=t<86)
        hinter=t<64;S.draw(c,t) if not hinter else None;es();S.draw(c,t) if hinter else None
        if t<CH+3: zug(c,S,t,hand='al')
        if t>=CH and t<200: k=S.welt(CH+2,(182+300*cos(.75),-150+300*sin(.75)));klatsch(c,k[0]-60,BY+2,t-CH-1,110.,9);staub(c,k[0]-60,BY+6,(t-CH)/12.,40.);z=math.exp(-(t-CH)*.22)*sin(t*2.8);t<CH+10 and [Pic(c).line([(S.welt(t,(182,-150))[0]+u*30-8*z,BY-190),(S.welt(t,(182,-150))[0]+u*34+8*z,BY-120)],4.,'#FFFFFF',(.4,.4),.7*math.exp(-(t-CH)*.2)) for u in(-1,1)]
        t<44 and klatsch(c,520-104,VY-28,t-40,50.,6,w=7.)
        if 58<=t<70: sog(c,v+100,VY-12,t,140.,1);u=lin(63,70,t);t>=63 and verschluckt(c,lambda:(c.translate(-LX,-(BY-90)),c.translate(X1,BY),c.scale(1.12,1.12),ritter(c,dict(teile='L',ll=bein2((-8.,-158.),(-120.,-14.)),sp=st()['sp']),t)),LX,BY-90,v+96,VY-14,u)
        klatsch(c,v,VY-60,t-86,120.,9)
    return board(go)
# ================================================================== 8  so that's what it's for (0-86)
def c2(t):
    X1=1150.;GR=22;ZI=30
    e=dict(OL,hand='l',vl=1,ya=.7,pu=.9,lid=(-.1,-.1),mu=-1.,an=-.3,br_=6.)
    S=Ri([(0,lambda t:dict(e,al=((110.,-240.),(182.,-150.)),wl=.5,schwert=.75,sp=((10.+10*sin(t*.5),-176.),(20.+16*sin(t*.5),-212.),(40.+26*sin(t*.5),-276.),(54.+32*sin(t*.5),-324.)),hd=(70.+36*sin(t*.5),-360.),lr=bein2((30.+10*sin(t*.5),-170.),(60.,-14.)),px=.9)),(ZI,dict(e,schwert=None,al=((-60.,-300.),(-120.,-350.)),wl=-2.2,pl='offen',ar=((110.,-300.),(160.,-340.)),wr=-.7,sp=((-10.,-186.),(-16.,-224.),(-30.,-292.),(-32.,-346.)),hd=(-28.,-386.),lr=bein2((10.,-180.),(40.,-14.))),2,'snap'),(38,lambda t:dict(e,schwert=None,al=((-80.,-290.),(-130.,-310.-40*sin(t*.8))),wl=-2.6,pl='offen',ar=((110.,-290.),(160.,-310.+40*sin(t*.8))),wr=-.5,sp=((0.,-186.),(2.,-224.),(6.,-292.),(8.,-346.)),hd=(12.,-386.),lr=bein2((20.,-180.),(24.,-14.)),px=.9),4,'soft')],x=lambda t:X1 if t<ZI else X1-max(0,min(30,t-ZI))*3,y=lambda t:BY+(hopp(t-ZI,8.,40.) if t>=ZI else 0),sc=1.12)
    vx=lambda t:lerp(1480,1500,0) if t<0 else lerp(1480,1440,lin(0,16,t)) if t<44 else lerp(1440,1590,lin(44,60,t)) if t<60 else 1590.
    VY=BY+22;hy=hopp(t,9.,50.) if t<18 or 44<=t else 0.;h=134.+(6*sin(t*.4) if 18<=t<44 else 0)-(18 if ZI-3<=t<ZI else 0)
    gi=S.welt(t,(182.,-150.)) if t<ZI else None;W0=(1480+20,VY-134-240)
    def hand():
        g=(X1+182*1.12+4,BY-150*1.12-6);gu=EASE['soft'](lin(8,20,t))
        if t<ZI-2: return (lerp(W0[0]+20*sin(t*.5),g[0]+20,gu),lerp(W0[1]+hy,g[1]-14,gu),lerp(-pi/2,-pi*.98,gu),'offen' if t<GR else 'griff',None)
        u=EASE['pop'](lin(ZI-2,ZI+4,t));o=(g[0]+20,g[1]-14);z=(vx(t)-40,VY-h-290)
        if t<44: k=lerp(0,1,EASE['soft'](lin(36,42,t)));return (lerp(o[0],z[0],u),lerp(o[1],z[1],u),lerp(-pi*.98,-1.9,u),'griff',lerp(.75-2*pi+pi*0,-1.45-2*pi+0,u)+2*pi)
        w=(t-58)*.9 if t>=58 else 0;return (vx(t)+10+(46*sin(w) if t>=58 else 0),VY-h+hy-235-(0 if t<58 else 26*cos(w*2)),-1.6+.3*sin(w),'griff',-1.55+(.55*sin(w+.6) if t>=58 else 0))
    def go(c):
        NAH(c,t,[(33,44,2.0,1420,560)],1.30 if t<44 else 1.42,lerp(1290,1560,EASE['soft'](lin(44,58,t))),lerp(640,520,EASE['soft'](lin(44,58,t))));saal(c,0,t+648,0.,12.5,blick=lambda x:(max(-1.,min(1.,(vx(t)-x)/300.)) if x!=BI[1] or t<62 else .8*sin((t-58)*.9)),blank=lambda i:sm(62,78,t) if i==1 else 0.)
        S.draw(c,t);w=hand();hoch(c,vx(t),VY+hy,h,t,1.05,px=-.9 if t<33 else .0,py=-.7 if t>=33 else .2,froh=1 if t<10 or t>=39 else 0,lid=0,hand=w,ya=-.8 if t<44 else 0.,buerste=0)
        klatsch(c,X1+300,BY-60,t-ZI+2,80.,8);funkel(c,1640,240,t-74,56.);funkel(c,1540,420,t-78,40.)
        if t>=60: [puste(c,1590+80*sin(i*3.),250+i*40,((t-60-i*4)%14)/14.,-.6+i*.5,16.,3) for i in range(4) if t-60-i*4>=0 and t<80]
    return board(go)
# ================================================================== 9  on one leg (0-118)
HA_=[-.75,-.10,.42,-1.15,-.35,.25,-.95,-.20];VA=[-.85,-.35,.30,-1.0,-.05,.45,-.70,-.30]
def kandel(c,w,a,s=1.): c.save();c.translate(*w);c.rotate(math.degrees(a)+90);c.scale(s,s);c.translate(0,70);leuchter(c,0,0,0,h=(0,0,0),an=0);c.restore()
T0_=14;TS=8
def c3(t):
    n=len(HA_);TE=T0_+n*TS                                       # 78
    fort=lambda t:1330.+max(0,min(n*TS,t-T0_))*6.6;xk=fort(t)-(0 if t>=T0_ else (T0_-t)*13);xr=fort(t)+440.
    i=max(0,min(n-1,(t-T0_)//TS));d=t-T0_-i*TS;duell=T0_<=t<TE
    KP=lambda j:(fort(T0_+j*TS)+225.,BY-300.+150*HA_[j]*.9)
    b=dict(OL,vl=1,ya=.85,an=.9,lid=(.2,.2),pl='griff',schwert=None);K=[(0,dict(b,al=((0.,-350.),(-50.,-400.)),wl=-2.2,sp=((-8.,-184.),(-8.,-222.),(-10.,-290.),(-6.,-344.)),hd=(2.,-384.),lr=bein2((12.,-178.),(24.,-14.)),ar=((90.,-290.),(150.,-300.)),wr=-.4,mu=-.4,ka=-2.4))]
    for j in range(n):
        f=T0_+j*TS;p=KP(j);a=HA_[j];w=(p[0]-190*cos(a),p[1]-190*sin(a));l=((w[0]-fort(f))/1.12,(w[1]-BY)/1.12);le=.5+.5*(j%2);K.append((f-2,dict(b,al=((l[0]*.5+10,l[1]*.5-150),l),wl=a,ka=a,sp=((6.,-178.),(14.+6*le,-214.),(26.+16*le,-280.),(38.+20*le,-332.)),hd=(56.+20*le,-370.),ti=.10*(-1)**j,lr=bein2((26.,-172.),(30.,-14.)),ar=((90.,-290.+40*(-1)**j),(140.,-300.+70*(-1)**j)),wr=-.6*(-1)**j,mu=(-.6,.6)[j%2],rock=.3*(-1)**j,vi=0.),3,'snap'))
        j<n-1 and K.append((f+3,dict(b,al=((0.,-340.+30*(j%2)),(-30.,-390.+80*(j%2))),wl=-2.0,ka=-2.2+.5*(j%2),sp=((0.,-184.),(0.,-222.),(0.,-290.),(4.,-344.)),hd=(12.,-384.),lr=bein2((20.,-178.),(26.,-14.)),ar=((90.,-280.),(140.,-260.)),wr=-.2,mu=-.4,rock=-.2),3,'snap'))
    fall=TE+16
    K+=[(TE+1,dict(b,al=((90.,-290.),(150.,-320.)),wl=-.7,ka=-.62,sp=((10.,-172.),(26.,-206.),(54.,-266.),(72.,-314.)),hd=(94.,-348.),lr=bein2((30.,-166.),(10.,-14.)),mu=-.8,lid=(.3,.3)),3,'snap'),(fall,dict(b,teile='lrtk',ka=-1.2,al=((60.,-330.),(100.,-400.)),pl='offen',wl=-1.2,ar=((-60.,-330.),(-100.,-390.)),wr=-2.,sp=((0.,-130.),(0.,-168.),(0.,-236.),(2.,-290.)),hd=(6.,-330.),lid=(-.2,-.2),pu=1.,mu=-1.,an=-.5,br_=8.),2,'snap'),(fall+5,dict(b,teile='lrtk',al=((-70.,-120.),(-100.,-50.)),pl='flach',wl=1.6,ar=((80.,-120.),(100.,-50.)),wr=1.5,sp=((0.,-24.),(0.,-62.),(4.,-130.),(6.,-184.)),hd=(10.,-222.),lid=(-.1,-.1),pu=.9,mu=-1.,an=-.3,br_=6.,ya=.8,py=-.8,px=.7,rock=0.),3,'pop')]
    hyk=hopp(t-T0_,TS,44.) if t<TE else 0.;XE=fort(TE)
    S=Ri(K,x=lambda t:fort(t)-(0 if t>=T0_ else (T0_-t)*13),y=lambda t:BY+(hopp(t-T0_,TS,44.) if t<TE else 0.),sc=1.12,zwei=1)
    VY=BY+22
    def go(c):
        sh=ruckeln(t,*[T0_+j*TS for j in range(n)],fall+6,s=9.);cx=fort(t)+215 if t<TE else lerp(XE+215,XE+170,sm(TE,TE+20,t));NAH(c,t,[(TE+2,TE+13,2.1,XE+220,BY-330)],1.42,cx+sh[0],lerp(620,680,sm(TE+14,TE+24,t))+sh[1]);saal(c,0,t+734,0.,12.7,blick=lambda x:.9*sin((t-T0_)*pi/TS) if duell else max(-1.,min(1.,(xk-x)/300.)),blank=lambda i:1. if i==1 else 0.)
        q=S.at(t);ka=float(q['ka']);w=S.welt(t,tuple(q['al'][-1]));h=134.;senk=EASE['soft'](lin(TE+12,TE+16,t));rr=XE+440
        # it
        if duell or t<T0_ or t<TE+13:
            if duell and d<6 or t>=TE: j=i if duell else n-1;p=KP(j) if duell else (XE+225,BY-330.);a=pi-VA[j] if duell else pi+.72;k=max(0,1-d/6.) if duell else 1.
            else: j=min(n-1,i+1) if duell else 0;p=KP(j);a=pi-VA[j];k=.0
            ru=(xr-20,VY-h-330.,-2.0,-1.7);an_=lerp(ru[3],a if a<pi*1.5 else a-2*pi,1) if 0 else a
            hw=(p[0]-190*cos(a),p[1]-190*sin(a));zu=1-EASE['snap'](lin(2,5,d)) if duell and i<n-1 else 1.
            if duell and i<n-1: a2=pi-VA[i+1];p2=KP(i+1);h2=(p2[0]-190*cos(a2)+60,p2[1]-190*sin(a2)-50);vor_=EASE['soft'](lin(5,8,d));h_=(lerp(hw[0],h2[0],1-zu),lerp(hw[1],h2[1],1-zu));sa=lerp(a,a2+.7*(1-vor_)*(1 if j%2 else -1),1-zu)
            elif t<T0_: u=lin(8,T0_,t);sa=lerp(4.6,pi-VA[0],EASE['in'](u));p0=KP(0);h_=(lerp(xr-10,p0[0]-190*cos(pi-VA[0]),u),lerp(VY-h-300,p0[1]-190*sin(pi-VA[0]),u))
            else: h_,sa=hw,a
            XR=xr if t<TE else rr;hoch(c,XR,VY+(hopp(t-T0_+4,TS,34.) if t<TE else 0),h,t,1.05,px=-.9,py=-.1,hand=(h_[0],h_[1],sa,'griff',sa),ya=-.9,buerste=0,froh=1 if duell and i in(1,4,6) else 0)
        elif t<fall+8:                                           # it only sits down
            u=EASE['snap'](lin(TE+13,TE+16,t));hx=lerp(rr,XE+120,u);hoch(c,hx,VY,lerp(134,0,u),t,1.05,px=-.9,hand=(rr-60,VY-260,-1.6,'griff',-1.5),ya=-1.);sog(c,hx-100,VY-12,t,120.,-1) if t<fall+6 else None
        else:
            u=EASE['pop'](lin(fall+9,fall+15,t));hoch(c,XE+420*1.0,VY,184*u,t,1.05,px=-.6,py=.7,beide=1,ph=.02,hand=(XE+400+10*sin(t*.4),VY-184*u-250,-1.6,'griff',-1.5+.06*sin(t*.4)),ya=-.8,froh=1 if u>=1 else 0,buerste=0);klatsch(c,XE+420,VY-80,t-fall-9,140.,9)
        if fall-2<=t<fall+6: u=lin(fall-2,fall+5,t);verschluckt(c,lambda:(c.translate(0,90),c.scale(1.12,1.12),ritter(c,dict(teile='R',lr=bein2((20.,-172.),(10.,-14.))),t)),XE+10,BY-90,XE+30,VY-14,u)
        S.draw(c,t);t<fall and kandel(c,w,ka,1.)
        if t>=fall: u=lin(fall,fall+9,t);kx,ky=lerp(XE+120,XE-190,u),lerp(BY-430,BY-10,u*u)-120*sin(pi*u);kandel(c,(kx,ky),lerp(-1.2,-pi*2+.0,u),1.) if u<1 else kandel(c,(XE-190,BY-14),pi,1.)
        if duell and d<4: p=KP(i);stern(c,p[0],p[1],(74,62,40,20)[d],i*.6,8)
        TE<=t<TE+13 and t%4<2 and klatsch(c,XE+225,BY-330.,2,46.,6,w=6.);staub(c,XE,BY,(t-fall-6)/12.,70.);klatsch(c,XE-190,BY-10,t-fall-9,70.,7,w=8.)
        duell and striche(c,-t,0,8,al=.28)
    return board(go)
# ================================================================== 10  and the rest (0-84)
def topf(c,x,y,t=0,s=1.12,a=0.,fl=1,vor=None,**k):
    """what's left of him"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*fl,s);ritter(c,{**dict(teile='k',hd=(0.,-44.),ya=.3),**k},t,vor=vor);c.restore()
SW0=((-36.,-88.),(-88.,-98.),(-130.,-60.),(-146.,-4.))
def c4(t):
    X0=1860.;VX=X0+400;VY=BY+22;A1,A2_,A3=34,43,50
    b=dict(teile='lrtk',nackt='r',ya=.85,an=.9,lid=(.2,.2),pu=.5,sp=((0.,-24.),(0.,-62.),(4.,-130.),(6.,-184.)),hd=(10.,-222.))
    hau=lambda s:dict(b,**(dict(al=((40.,-150.),(150.,-150.)),pl='faust',wl=0.,vl=1,ar=((50.,-120.),(20.,-90.)),wr=0.) if s else dict(al=((-40.,-170.),(-60.,-120.)),pl='faust',wl=0.,vl=1,ar=((90.,-130.),(150.,-120.)),wr=0.)),ti=.08*(1 if s else -1),sp=((0.,-24.),(6.,-62.),(20.,-128.),(28.,-180.)),mu=-.5)
    S=Ri([(0,dict(b,al=((-70.,-120.),(-100.,-50.)),pl='flach',wl=1.6,ar=((80.,-120.),(100.,-50.)),wr=1.5,lid=(-.1,-.1),pu=.9,mu=-1.,an=-.3,br_=6.,py=-.8,px=.7)),(5,dict(b,al=((-60.,-200.),(-20.,-230.)),wl=0.,vl=1,ar=((90.,-190.),(60.,-230.)),wr=-2.,mu=-.4),4,'pop'),(11,hau(1),2,'snap'),(14,hau(0),2,'snap'),(17,hau(1),2,'snap'),(20,hau(0),2,'snap'),(24,dict(hau(1),mu=-1.,lid=(1.,1.)),2,'snap'),(27,dict(b,al=((-60.,-150.),(-40.,-90.)),wl=.6,vl=0,ar=((90.,-150.),(70.,-90.)),wr=2.,py=-1.,px=.5,lid=(-.1,-.1),pu=.8,mu=-.8,an=-.2,br_=5.),3,'soft'),(A1,dict(b,teile='rtk',ar=((90.,-150.),(110.,-90.)),wr=1.,px=-.9,py=.3,lid=(-.1,-.1),pu=.9,mu=-1.,an=-.3,br_=6.),2,'snap'),(A2_,dict(b,teile='tk',px=.9,py=.3,lid=(-.1,-.1),pu=.9,mu=-1.,an=-.3,br_=6.),2,'snap')],x=X0,y=BY,sc=1.12)
    beugt=EASE['soft'](lin(24,31,t));kommt=EASE['soft'](lin(28,33,t))*(1-EASE['soft'](lin(56,64,t)))
    def go(c):
        sh=ruckeln(t,58,s=8.);NAH(c,t,[(68,84,2.5,X0-20,BY-60)],1.42,X0+150+sh[0],650+sh[1]);saal(c,0,t+852,.1,13.4,blick=lambda x:max(-1.,min(1.,(X0-x)/300.)),blank=lambda i:1. if i==1 else 0.);hx=VX-110*beugt-120*kommt;h=lerp(184,120,beugt);h=lerp(h,30,kommt);tr=[f for f in(12,18,24) if 0<=t-f<4]
        dick=1+.14*sin(pi*lin(A1+5,A1+9,t))+.14*sin(pi*lin(A2_+4,A2_+8,t))+.2*sin(pi*lin(A3+6,A3+12,t));hoch(c,hx+(4 if tr else 0),VY,h,t,1.05,px=-.7,py=.8,beide=1,ph=.02,hand=(VX+40+8*sin(t*.4),VY-300,-1.6,'griff',-1.3),ya=-.9,a=-.22*kommt-.10*beugt*(1-kommt),sq=dick,buerste=kommt>.5,lid=1. if tr else 0,froh=0)
        if A1-2<=t<A3+8: sog(c,hx-100,VY-h-6,t,170.,-1)
        for f,te,p in((A1,'l',(X0-40,BY-140)),(A2_,'r',(X0+90,BY-140)),(A3,'t',(X0,BY-130))):
            if f<=t<f+7: verschluckt(c,lambda:(c.translate(-p[0],-p[1]),c.translate(X0,BY),c.scale(1.12,1.12),ritter(c,dict(teile=te,nackt='r',sp=b['sp'],al=((-60.,-150.),(-40.,-90.)),ar=((90.,-150.),(110.,-90.))),t)),p[0],p[1],hx-96,VY-h-10,lin(f,f+7,t))
        if t<A3: S.draw(c,t)
        else:
            d=t-A3;yh=-(222-44)*1.12;f=lin(0,8,d)
            if d<3: topf(c,X0+11,BY+yh,t,lid=(-.2,-.2),pu=1.,mu=-1.,an=-.5,br_=8.,px=0.,py=1.,ya=.2,sw=((-20.,-110.),(-30.,-170.),(-10.,-230.),(-40.,-270.)))
            elif d<8: u=lin(3,8,d);topf(c,X0+11,lerp(BY+yh,BY,u*u),t,lid=(-.2,-.2),pu=1.,mu=-1.,an=-.5,br_=8.,ya=.2,sw=((-14.,-120.),(-20.,-190.),(0.,-250.),(-20.,-290.)))
            else:
                e=d-8;v=lin(0,12,e);x=X0+11-90*EASE['out'](v);dr=2*pi*EASE['out'](v);hb=-60*abs(sin(pi*min(1,v*1.6)))*(1-v);topf(c,x,BY+hb-(44*1.12)*(1-cos(dr))*.0,t,a=0.,sq=1.,ti=-dr if v<1 else 0.,lid=(.1,1.) if e<14 else (1.,1.) if e<18 else (-.05,-.05),mu=-.8 if e<22 else -1.,pu=.6 if e<14 else .85,an=0. if e<18 else -.4,br_=0. if e<18 else 5.,ya=.2,px=0.,sw=SW0)
                klatsch(c,X0+11,BY-8,e,70.,7,w=8.)
    return board(go)
# ================================================================== 11  tadaa (0-62)
NEU=dict(kopf='sauger',mu=0.,lid=(0.,0.),buerste=0)
def d1(t):
    Z=dict(NEU,sp=((0.,-186.),(4.,-226.),(10.,-298.),(14.,-354.)),hd=(18.,-392.),ll=bein2((-18.,-180.),(-70.,-14.)),lr=bein2((20.,-180.),(66.,-14.)),al=((-96.,-250.),(-60.,-196.)),wl=.5,ar=((104.,-250.),(110.,-190.)),wr=1.2)
    FL=((4,'LR',(0,560),0.),(13,'t',(0,-900),.4),(21,'l',(-1300,-200),-1.2),(27,'r',(1300,-200),1.2),(35,'k',(0,-900),2.2));los=43
    S=Ri([(0,Z),(los-3,dict(Z,sq=.86)),(los,dict(Z,ti=-.08,froh=1,ar=((130.,-330.),(150.,-420.)),wr=-1.3,schwert=-1.2,al=((-104.,-260.),(-56.,-214.)),wl=.5),4,'pop')],x=960.,y=985.,sc=1.72)
    def go(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#1C6F7A');c.save();c.translate(960,620);c.rotate(t*.8);[G.fill(poly([(0,0),polar((0,0),k*pi/9,1500),polar((0,0),k*pi/9+pi/18,1500)]),'#23888F') for k in range(18)];c.restore();G.fill(ell(960,980,620,70),'#125460');sh=ruckeln(t,*[f+5 for f,_,_,_ in FL],los+1,s=10.);c.translate(*sh)
        te=''
        for f,k,(dx,dy),a in FL:
            if t>=f+5: te+=k
        q=S.at(t)
        if t>=los-3: S.draw(c,t)
        else:
            if te: S.draw(c,t,teile=te)
            for f,k,(dx,dy),a in FL:
                if f<=t<f+5: u=lin(f,f+5,t);v=1-u;c.save();c.translate(dx*v*v,dy*v*v);c.translate(960,520);c.rotate(math.degrees(a*v*3));c.translate(-960,-520);S.draw(c,t,teile=k);c.restore()
        P_=dict(LR=(960,930),t=(960,600),l=(780,520),r=(1140,520),k=(990,360));[klatsch(c,*P_[k],t-f-5,150.,9) for f,k,_,_ in FL];klatsch(c,960,560,t-los,420.,15,w=16.);funkel(c,1300,90,t-los-5,90.,14);funkel(c,900,240,t-los-9,50.)
    return board(go)
# ================================================================== 12  he hasn't given up (0-122)
def d2(t):
    X0=1700.;XR=X0+430;P0,P1,P2=10,19,28;biss=37;HB=t-biss
    N=dict(NEU,al=((-84.,-250.),(-66.,-176.)),wl=1.5,ar=((88.,-250.),(84.,-176.)),wr=1.5)
    hebt=lambda s:dict(N,sp=((-14.,-184.),(-20.,-222.),(-30.,-292.),(-26.,-346.)),hd=(-18.,-384.),lr=bein2((8.,-176.),(130.+26*s,-120.-16*s)),fr=-.3+.3*s,ll=bein2((-28.,-176.),(-24.,-14.)),al=((-100.,-290.),(-150.,-330.)),wl=-2.6,pl='offen',ar=((80.,-290.),(130.,-330.)),wr=-.6,pr='offen',py=.8)
    kn=dict(N,sp=((-10.,-120.),(8.,-154.),(50.,-206.),(76.,-246.)),hd=(104.,-272.),ti=.2,ll=((0.,-30.),(-50.,-30.),(-100.,-20.)),fl=1.2,lr=((70.,-110.),(64.,-60.),(70.,-14.)),al=((-20.,-160.),(40.,-60.)),wl=.4,rock=-.2)
    S=Ri([(0,dict(N,py=.9,px=.5,ti=.10,al=((-90.,-260.),(-40.,-260.)),wl=0.,ar=((100.,-260.),(130.,-250.)),wr=0.,pl='offen',pr='offen')),(14,dict(N,px=.7,py=-.3,froh=0,ar=((104.,-290.),(140.,-330.)),pr='offen',wr=-1.,al=((-84.,-250.),(-66.,-176.))),6,'soft'),(biss+2,dict(N,px=.6,py=.9,ti=.16,ar=((100.,-250.),(110.,-190.)),wr=1.),3,'pop'),(48,lambda t:hebt(sin((t-52)*1.15) if t>=53 else 0.),5,'soft'),(69,dict(hebt(1.4),ti=-.1),3,'snap'),(76,dict(N,px=.8,py=.9,ti=.12),5,'soft'),(84,dict(kn,ar=((120.,-170.),(170.,-120.)),pr='flach',wr=.5),7,'soft'),(92,lambda t:dict(kn,ar=((130.,-170.),(182.+22*sin(t*1.1),-110.-10*cos(t*1.1))),pr='flach',wr=.6+.3*sin(t*1.1),py=.4,froh=1),4,'soft'),(112,dict(kn,ar=((120.,-190.),(160.,-200.)),pr='offen',wr=-.6,py=.4,froh=1),4,'pop')],x=lambda t:XR if t<78 else lerp(XR,XR-150,sm(78,86,t)),y=BY,sc=1.12,face=-1)
    LA=X0-26
    def go(c):
        sh=ruckeln(t,biss,81,s=9.);NAH(c,t,[(0,14,2.5,X0+30,BY-70),(40,47,2.2,X0+300,BY-90),(100,122,2.2,X0+40,BY-120)],1.42,X0+190+sh[0],660+sh[1]);saal(c,0,t+936,.2,14.2,blick=lambda x:max(-1.,min(1.,(X0+100-x)/300.)),blank=lambda i:1. if i==1 else 0.);S.draw(c,t)
        zeh=S.welt(t,add(tuple(S.at(t)['lr'][-1]),(52.,-2.)));bo=dict(an=.9,lid=(.2,.2),mu=-.4,ya=.6,sw=SW0)
        if t<biss:
            k=0 if t<P0 else 1 if t<P1 else 2 if t<P2 else 3;xs=(X0,X0+84,X0+168,zeh[0]-52);a=(0,P0,P1,P2)[k];u=lin(a,a+8,t) if k else 1.;x=lerp(xs[k-1],xs[k],u) if k else X0;hb=-70*sin(pi*u) if k else 0.;kl=(t in(4,5,8,9)) if not k else u>.86 or u<.12
            topf(c,x,BY+hb+(26 if k==3 and u>=1 else 0),t,ti=-.35*sin(pi*u) if k else 0.,vi=1. if kl else .15,**bo);k and staub(c,xs[k-1],BY,(t-a)/7.,20.)
        elif t<72:
            wa=S.at(t)['fr'];c.save();c.translate(zeh[0]-8,zeh[1]+(4 if t<48 else 10));c.rotate(math.degrees(-(float(wa)))*1+(4*sin(t*2.) if t<48 else 0));topf(c,-52,34,t,vi=1.,**dict(bo,sw=((-36.,-88.),(-88.,-98.-30*sin(t*1.15)),(-130.,-60.-50*sin(t*1.15-.5)),(-146.,-4.-60*sin(t*1.15-1.)))));c.restore();t<biss+7 and klatsch(c,zeh[0],zeh[1]-10,HB,60.,7)
        elif t<81: u=lin(72,81,t);topf(c,lerp(zeh[0]-60,LA,u),lerp(zeh[1],BY,u*u)-120*sin(pi*u),t,ti=-u*4*pi,lid=(-.2,-.2),pu=1.,mu=-1.,br_=8.,an=-.5,ya=.3)
        else:
            d=t-81;hb=-34*abs(sin(d*.55))*math.exp(-d*.22);topf(c,LA,BY+hb,t,ti=(.12*sin(t*1.1) if 92<=t<112 else 0.),lid=(.1,1.) if d<9 else (-.05,-.05) if t<92 else (1.,1.) if t<112 else (-.1,-.1),mu=-.6 if t<92 else (.2 if t<112 else 0.),pu=.7,an=0. if t>=90 else .3,br_=0. if t<112 else 7.,px=.7,py=-.5 if t>=90 else 0.,ya=.5,sw=SW0);klatsch(c,LA,BY-6,d,60.,7,w=7.)
            92<=t<112 and puste(c,LA+40*sin(t*1.1),BY-90,((t-92)%7)/7.,-1.2,14.,3);t>=112 and (funkel(c,LA+26,BY-86,t-112,54.),S.draw(c,t) if 0 else None)
    return board(go)
# ================================================================== 13  how the night goes (0-112)
def d3(t):
    i=min(3,t//28);T=t-28*i;ab=(.15,.35,.55,.72)[i]+.12*T/28.;bl=lambda j:1. if j==1 or (j==0 and (i>0 or T>16)) or (j==2 and i>1) else (sm(6,20,T) if j==0 else 0.)
    N=dict(NEU,froh=1,al=((-84.,-250.),(-66.,-176.)),wl=1.5)
    if i==0:
        S=Ri([(0,lambda t:dict(N,sp=((0.,-190.),(4.,-230.),(16.+8*sin(t*.8),-302.),(22.+12*sin(t*.8),-358.)),hd=(28.+14*sin(t*.8),-396.),ar=((110.,-330.+20*cos(t*.8)),(130.+60*sin(t*.8),-420.+50*cos(t*.8))),pr='flach',wr=-1.,py=-.6))],x=500.,y=BY,sc=1.12)
        def go(c): KZ(c,1.45,620,520);saal(c,0,t+1060,ab,14.6+T*.03,blank=bl,blick=lambda x:.9*sin(T*.8));S.draw(c,T);[puste(c,560+60*k,250+50*k,((T-k*5)%15)/15.,-.4+k,16.,3) for k in range(3) if 4<=T-k*5<19];funkel(c,690,210,T-17,60.);funkel(c,560,440,T-20,44.)
        return board(go)
    if i==1:
        S=Ri([(0,lambda t:dict(N,ya=.3,sp=((0.,-184.),(0.,-222.),(6.*sin(t*.9),-292.),(8*sin(t*.9),-346.)),hd=(10*sin(t*.9),-384.),al=((-104.,-260.-30*sin(t*.9)),(-150.,-300.-90*sin(t*.9))),pl='flach',wl=-2.2,ar=((112.,-260.+30*sin(t*.9)),(156.,-300.+90*sin(t*.9))),pr='flach',wr=-.9))],x=UX,y=BY+20,sc=1.12)
        def go(c): KZ(c,1.40,UX,520);saal(c,0,t+1060,ab,15.+T*.10,blank=bl,blick=lambda x:(1. if x<UX else -1.)*.8);[puste(c,UX+(-1)**k*110,200+60*k,((T-k*3)%14)/14.,(0. if k%2==0 else pi),16.,3) for k in range(6) if T>=k*3];S.draw(c,T);funkel(c,UX+50,GY-600,T-17,60.)
        return board(go)
    if i==2:                                                     # the floor's done in one go
        x=lambda t:900.+46*t;S=Ri([(0,dict(N,sp=((-30.,-108.),(-40.,-146.),(-50.,-216.),(-48.,-270.)),hd=(-40.,-308.),ti=-.1,ll=((30.,-60.),(60.,-34.),(100.,-16.)),lr=((50.,-70.),(90.,-40.),(140.,-16.)),fl=-.2,fr=-.2,al=((-110.,-230.),(-160.,-290.)),pl='offen',wl=-2.4,ar=((40.,-250.),(90.,-300.)),pr='offen',wr=-.8,rock=-1.4))],x=x,y=BY+30,sc=1.12)
        def go(c):
            cx=1500+T*14;KZ(c,1.30,cx,640);saal(c,0,t+1060,ab,17.+T*.03,blank=bl,blick=lambda x_:max(-1.,min(1.,(x(T)-x_)/300.)));G=Pic(c)
            for k in range(14): u=x(T)-130-k*46;k*1.<=T*1.6 and G.fill(poly([(u,GY+40),(u+34,GY+40),(u-10,GY+140),(u-44,GY+140)]),'#FFFFFF',.42*(1-k/14.))
            mieze(c,1640,GY-6,.9,t,lid=.3,px=max(-1.,min(1.,(x(T)-1640)/200.)),pu=.6,fl=1 if x(T)>1640 else -1);S.draw(c,T,rand='#FFE0B0');[puste(c,x(T)+190+k*20,BY-6,((T+k*3)%9)/9.,-.5,18.,3) for k in range(2)]
        return board(go)
    # and the lights
    S=Ri([(0,dict(N,ar=((70.,-330.),(30.,-400.)),pr='griff',wr=-2.2,sp=((-6.,-186.),(-8.,-224.),(-14.,-292.),(-14.,-346.)),hd=(-8.,-384.))),(5,dict(N,ar=((120.,-300.),(190.,-330.)),pr='offen',wr=-.3,sp=((8.,-184.),(18.,-220.),(36.,-286.),(48.,-338.)),hd=(62.,-376.)),2,'snap'),(17,dict(N,ti=-.08,ar=((104.,-290.),(130.,-350.)),pr='zeig',wr=-1.3),4,'pop')],x=600.,y=BY,sc=1.12)
    def go(c):
        KZ(c,1.40,850,560);saal(c,0,t+1060,ab,17.8,blank=lambda j:1.,blick=lambda x:0.);leuchter(c,KX,GY+30,t,h=(0,0,0),an=0);S.draw(c,T)
        for k,u in enumerate((-92,0,92)):
            f=6+k*3;v=lin(f,f+8,T);x1,y1=KX+u,GY+30-268-(0 if u else 4)
            if T>=f: stumpf(c,lerp(820,x1,v),lerp(BY-370,y1,v)-150*sin(pi*v),t+k*5,1);klatsch(c,x1,y1-20,T-f-8,40.,5,w=6.)
        funkel(c,KX,GY-330,T-21,60.)
    return board(go)
# ================================================================== 14  a crumb (0-140)
def krume(c,x,y,s=1.,a=0.): G=Pic(c,3.4);G.group([(move(blob([(-12,2,0),(-8,-9),(3,-11,0),(12,-3),(9,8,0),(-3,9)]),x,y,a,s),'#E0A052')],[(move(blob([(-14,4,0),(0,2),(14,2,0),(12,14,0),(-12,14,0)]),x,y,a,s),'#A8672E')]);G.fill(ell(x+1,y-3,2.2*s,2.2*s),'#6A3A2A')
KR=[(330.,40),(520.,64),(680.,76),(830.,86),(960.,94)]
def e1(t):
    X0=300.
    def hx(t):
        if t<30: return X0
        if t<40: return lerp(X0,X0-26+0,sm(30,34,t))+ (lerp(0,26,sm(35,39,t)))
        if t<54: return X0
        if t<64: return lerp(X0,KR[1][0]-40,EASE['in'](lin(54,64,t)))
        if t<96: return KR[1][0]-40+(t-64)*14.6
        if t<106: return KR[1][0]-40+32*14.6
        return KR[1][0]-40+32*14.6-(t-106)*13.
    WA=KR[1][0]-40+32*14.6;dr=EASE['soft'](lin(100,106,t));fz=1. if t<103 else -1.
    pad=54<=t;q=dict(sw=SW0)
    if t<10: q.update(lid=(.5,.5),mu=-1.2,py=.6,an=-.4,br_=3.,ya=.3)
    elif t<20: q.update(lid=(1.,1.),mu=-1.,no=.3,an=-.4,ya=.3) if t<13 else q.update(lid=(1.,1.),mu=1.2,no=-.2,ya=.4)
    elif t<30: q.update(lid=(.3,.3),mu=-.6,px=.3,py=.9,ya=.5)
    elif t<40: q.update(lid=(.1,.1),mu=.8*sin(t*1.6),px=.3,py=1.,ya=.5)
    elif t<44: q.update(vi=1.,ya=.5,lid=(1.,1.),mu=.4)
    elif t<48: q.update(lid=(.4,.4),mu=.5*sin(t*1.8),ya=.4,px=0.)
    elif t<54: q.update(lid=(-.2,-.2),pu=1.,mu=1.,br_=9.,an=-.3,ya=.5,px=.8,py=.4)
    else:
        nom=any(f-1<=t<f+3 for _,f in KR[1:]);q.update(vi=1. if nom else 0.,lid=(.1,.1) if t<98 else (1.,1.) if t<101 else (.05,.05),pu=.9,mu=.9+.5*sin(t*1.9),ya=.8,px=.7,py=.2,an=0.)
        q['sw']=((-44.,-80.),(-104.,-78.),(-156.,-46.),(-186.,-20.)) if 60<t<96 else SW0
    KS,KJ=112,120;reit=t>=KJ
    def go(c):
        x=hx(t);cx=lerp(400,x+60,sm(54,70,t)) if t<100 else lerp(WA+60,x-40,sm(104,122,t));NAH(c,t,[(20,40,2.6,340,BY-60),(44,54,3.2,320,BY-70)],1.62,cx if t<100 or t>=100 else cx,690);saal(c,0,t+1172,.86+.08*t/140.,17.2+t*.002,blank=1.,blick=lambda x_:max(-1.,min(1.,(x-x_)/300.)))
        for i,(kx,f) in enumerate(KR):
            if i==0: 
                if 14<=t<f-3: u=EASE['out'](lin(14,24,t));krume(c,lerp(X0+20,kx,u) if t<34 else lerp(kx,X0+22,lin(34,37,t)),BY+6-14*abs(sin(u*7))*(1-u),1.15,u*8)
            elif t<f-2: krume(c,kx,BY+6,1.1,i)
            elif t<f: krume(c,lerp(kx,hx(t)+20,.5),BY+2,.9,i)
        hb=(-3*abs(sin(t*1.9)) if pad else 0)-(26*sin(pi*lin(44,50,t)) if 44<=t<50 else 0);sx=.88 if 96<=t<98 else 1.
        a=.06*sin(t*1.9) if pad and t<96 else 0.
        def alles():
            topf(c,x,BY+hb,t,1.12,a,fl=fz,sq=1/sx if sx!=1 else 1.,**q)
            if reit: mieze(c,x-6*fz,BY-104+hb,.80,t,lid=.62 if t>KJ+6 else .3,fl=fz)
        alles();pad and [Pic(c).line([(x+fz*(58+k*4),BY-4),(x+fz*(78+12*sin(t*1.9+k)),BY+6)],3.4,BARTD,(1,.3),sm=False) for k in range(3)]
        10<=t and puste(c,x+50,BY-26,(t-13)/12.,-.1,20.,5);klatsch(c,X0+30,BY-20,t-40,50.,6,w=7.);[klatsch(c,kx,BY-10,t-f,46.,6,w=7.) for kx,f in KR[1:]];klatsch(c,WA+66,BY-44,t-96,50.,6,w=7.)
        if 90<=t<KJ:                                             # she knows something to sit on when she sees it
            if t<KS+0: mieze(c,980 if 0 else WA-250,GY+16,.86,t,lid=.3,px=.9 if t<106 else .9,pu=.7,fl=1)
            else: u=lin(KS,KJ,t);mieze(c,lerp(WA-250,hx(t),u),lerp(GY+16,BY-104,u)-150*sin(pi*u),.84,t,lid=.2,pu=.7,fl=1 if u<.7 else -1,auf=1. if u<.8 else 0.)
        klatsch(c,x,BY-110,t-KJ,50.,6,w=6.)
    return board(go)
# ================================================================== 15  six (0-104)
def e2(t):
    if t<20: return board(lambda c:(KZ(c,2.5,UX,360),saal(c,0,t+1310,.95,17.985+.015*sm(2,8,t),schlag=max([math.exp(-(t-a)*.16) for a in(9,) if t>=a]+[0]),blank=1.)))
    if t<62:
        T=t-20;N=dict(NEU,al=((-84.,-250.),(-66.,-176.)),wl=1.5)
        x=lambda t:1010. if t<11 else lerp(1010,PX+120,lin(11,25,t)) if t<25 else lerp(PX+120,PX,lin(25,31,t))
        y=lambda t:BY if t<25 else lerp(BY,GY-PH,lin(25,31,t))-120*sin(pi*lin(25,31,t))
        S=Ri([(0,lambda t:dict(N,froh=1,ar=((110.,-330.+20*cos(t*.8)),(130.+50*sin(t*.8),-400.+50*cos(t*.8))),pr='flach',wr=-1.,py=-.6)),(5,dict(N,px=.9,li='#F2A83A',ar=((100.,-330.),(130.,-400.)),pr='offen',wr=-1.,sq=1.06),2,'pop'),(11,lambda t:dict(marsch((t-11)/8.,1.5),**dict(NEU,li='#F2A83A',px=.8,sp=((10.,-176.),(24.,-212.),(54.,-274.),(72.,-324.)),hd=(94.,-358.),ti=.12)),3,'snap'),(25,dict(N,li='#F2A83A',sp=((0.,-200.),(4.,-240.),(8.,-310.),(10.,-366.)),hd=(16.,-404.),ll=bein2((-20.,-190.),(-60.,-60.)),lr=bein2((20.,-190.),(60.,-80.)),al=((-100.,-300.),(-140.,-340.)),wl=-2.4,pl='offen',ar=((110.,-300.),(150.,-340.)),wr=-.7,pr='offen'),2,'snap'),(31,dict(N,**{k:v for k,v in WACHE.items() if k not in('al','mu')},sq=.86,ya=.5),2,'snap'),(33,dict(N,**{k:v for k,v in WACHE.items() if k not in('al','mu')},ya=.5),3,'pop'),(38,dict(N,**{k:v for k,v in WACHE.items() if k not in('al','mu')},ya=.5,lid=(1.,1.)),2,'snap')],x=x,y=y,sc=1.12,face=lambda t:1 if t<11 or t>=30 else -1)
        def go(c): sh=ruckeln(T,31,s=10.);KZ(c,1.36,lerp(1010,500,sm(9,26,T))+sh[0],560+sh[1]);saal(c,0,t+1310,.96,18.,blank=1.,blick=lambda x_:max(-1.,min(1.,(S.x(T)-x_)/300.)) if T<34 else 0.);T<33 and 0;S.draw(c,T,rand='#FFE0B0',**(dict(an_aus=0) if T>=40 else {}));11<=T<25 and (striche(c,-T,0,8,al=.4),[staub(c,x(a),BY,(T-a)/8.,30.) for a in(12,16,20,24) if T>=a]);klatsch(c,PX,GY-PH,T-31,120.,9);funkel(c,PX+130,GY-PH-440,T-35,40.)
        return board(go)
    T=t-62
    def go(c):
        x=lerp(1500,TX,lin(0,14,T));KZ(c,1.62,lerp(1850,2280,sm(4,24,T)),690);saal(c,0,t+1310,.96,18.,blank=1.,dock=1. if T>=20 else 0.,auf=EASE['soft'](lin(28,40,T)),tisch_=0);yy=BY-34*sm(10,16,T);q=dict(lid=(-.1,-.1),pu=.9,mu=.9+.6*sin(T*2.4),ya=.8,px=.9,sw=((-44.,-80.),(-104.,-78.),(-156.,-46.),(-186.,-20.)))
        c.save()
        if T<17: topf(c,x,yy-3*abs(sin(T*2.)),T,1.12,.05*sin(T*2.),**q);mieze(c,x-8,yy-104,.8,T,lid=.0 if T<14 else .4,pu=.8,fl=1,sq=1. if T<12 else .8)
        c.restore();tisch(c,TX,1. if T>=20 else 0.,T);T<14 and (striche(c,-T,0,8,al=.4),staub(c,x-120,BY,(T%5)/5.,30.))
        if T>=16: G=Pn(c,4.6);w=8*sin(T*.3);Q_=spline([(TX-110,GY-24),(TX-150,GY-10),(TX-186,GY-20+w)],6.);G.group([(tube(Q_,[13,13,9]),MF[0])],[(tube(Q_+np.array([-3.,5.]),[7,7,5],False),MF[1])])
        klatsch(c,TX,GY-50,T-20,60.,7,li_ if 0 else '#59E6D2',7.)
    return board(go)
# ================================================================== 16  somebody comes in in the morning (0-150)
def fuesse(c,x,y,ph,steht=0,arm=None,rand='#FFE0B0'):
    """as much of her as one sees from down here"""
    G=Pn(c,4.8,rand,(-5.,3.));RO,ROD='#4F9A8A','#2F6A64';SO,SOD='#F2D9BE','#C99E84';o={}
    for n,p in((0,0.),(1,.5)):
        u=(ph+p)%1.
        if steht: xx,yy,a=(-34. if n==0 else 34.),0.,0.
        elif u<.55: v=u/.55;xx=lerp(-74,70,v);yy=0.;a=.5*max(0,(v-.8)/.2)
        else: v=(u-.55)/.45;xx=lerp(70,-74,v*v*(3-2*v));yy=-34*sin(pi*v);a=.4*(1-v)
        o[n]=(xx,yy,a)
    for n in(0,1):
        xx,yy,a=o[n];nah_=n==1;f=(x+xx,y+yy-22);h=(x+(16 if nah_ else -16),y-300);kn=lin2(h,f,.5);cl,cd=(SO,SOD) if nah_ else (mixc(SO,SOD,.6),SOD);G.group([(tube([h,add(kn,(-8,0)),f],[36,30,22]),cl)],[(tube([add(h,(14,0)),add(kn,(8,0)),add(f,(8,0))],[20,16,12]),cd)]);G.group([(move(blob([(34,-30),(38,0),(30,22,0),(-62,22,0),(-76,6),(-60,-14),(-20,-34),(10,-40)]),f[0],f[1],-a),'#E8738A')],[(move(R4(-90,8,140,20),f[0],f[1],-a),'#A8445E')]);G.group([(ell(*rot((f[0]-44,f[1]-20),-a,f),19,17),'#F6EBD2')],lw=4.)
    s=10*sin(ph*4*pi) if not steht else 0;G.group([(blob([(x-130,y-520,0),(x+130,y-520,0),(x+146+s,y-230),(x+150+s,y-190,0),(x+50+s,y-176),(x-60+s,y-190),(x-150+s,y-184,0),(x-142,y-240)]),RO)],[(blob([(x+40,y-530,0),(x+160,y-530,0),(x+170+s,y-170,0),(x+60+s,y-170,0)]),ROD),(tube([(x-160+s,y-198),(x-60+s,y-203),(x+50+s,y-190),(x+160+s,y-204)],[6]*4),'#F6EBD2')])
def hand_(c,P,kind='flach',a=1.5,wedel=0,rand='#FFE0B0'):
    G=Pn(c,4.6,rand,(-4.,3.));w=P[-1]
    if wedel: c.save();c.translate(*w);c.rotate(math.degrees(a)-90);G.group([(tube([(0,-50),(0,70)],[7,7],False),'#7A4A36')],lw=4.);[G.group([(blob([(0,60),(sg*46,84),(sg*40+6*sin(i),150),(sg*8,176)]),('#F2D9E8','#D8B6D4')[i%2])],lw=4.) for i,sg in enumerate((-1,1))];G.group([(blob([(-24,70),(24,70),(30,140),(0,190),(-30,140)]),'#FBEFF6')],[(blob([(-40,60,0),(-6,60,0),(-10,200,0),(-40,200,0)]),'#D8B6D4')],lw=4.);c.restore()
    G.group([(tube([lin2(P[-2],w,.62),w],[19,15],False),'#F2D9BE')]+[(z,'#F2D9BE') for z in handp(w,a,kind,1.5,1)],[(ell(w[0]+12,w[1]+6,20,16),'#C99E84')]);G.group([(tube(P[:-1]+[lin2(P[-2],P[-1],.80)],[40,30,24][:len(P)]),'#4F9A8A')],[(tube([add(p,(12,6)) for p in P[:-1]+[lin2(P[-2],P[-1],.80)]],[22,16,12][:len(P)]),'#2F6A64')])
def e3(t):
    WN=dict(NEU,al=((-84.,-250.),(-66.,-176.)),wl=1.5,**{k:v for k,v in WACHE.items() if k not in('al','mu')})
    if t<72:                                                     # under the cloth
        st=30;x=lambda t:lerp(2860,TX+250,min(1,t/float(st)));heb=EASE['soft'](lin(38,46,t))*(1-EASE['soft'](lin(66,71,t)))
        def go(c):
            KZ(c,1.75,lerp(2420,TX+60,sm(14,34,t)),GY-120);saal(c,0,t+1414,.97,18.05,blank=1.,auf=1.,tisch_=0);q=dict(lid=(-.05,-.05),pu=.9,mu=.2,ya=.25,px=.5,py=-.9,sw=((-36.,-88.),(-70.,-84.),(-96.,-50.),(-104.,-10.)))
            if heb>0 or t>30: G=Pic(c);[G.group([(tube([(TX+u,GY-210),(TX+u*1.05,GY)],[9,7],False),HOD)],lw=4.) for u in(-120,120)];G.fill(R4(TX-116,GY-200,232,206),DU,.6);G.fill(ell(TX,GY-26,150,60),LI1,.22);topf(c,TX-10,GY+14,t,1.12,**dict(q,lid=(1.,1.) if 54<=t<56 else q['lid']));mieze(c,TX-16,GY-90,.74,t,lid=.0 if t<60 else .5,pu=.9,py=-.9,px=.6)
            c.save();
            if heb>0: c.translate(0,0)
            # the cloth goes up like a curtain
            k=heb;G=Pic(c,4.8);G.group([(blob([(TX-176,GY-226,0),(TX+176,GY-226,0),(TX+184,GY-120-60*k),(TX+150,GY-92-90*k,0),(TX+110,GY-118-96*k),(TX+60,GY-88-120*k,0),(TX,GY-116-92*k),(TX-60,GY-88-100*k,0),(TX-110,GY-118-60*k),(TX-150,GY-92-60*k,0),(TX-184,GY-120-20*k)]),'#E4DCF2')],[(blob([(TX-200,GY-230,0),(TX-90,GY-230,0),(TX-104,GY-80,0),(TX-200,GY-80,0)]),'#A79CCE'),(R4(TX-190,GY-230,380,14),'#FFFFFF')]) if k>0 else tisch(c,TX,1.,t);c.restore()
            if k<=0: G2=Pn(c,4.6);w=8*sin(t*.3) if t<34 else 0;Q_=spline([(TX-110,GY-24),(TX-150,GY-10),(TX-186,GY-20+w)],6.);t<40 and G2.group([(tube(Q_,[13,13,9]),MF[0])],[(tube(Q_+np.array([-3.,5.]),[7,7,5],False),MF[1])])
            steht=t>=st;fuesse(c,x(t),BY+30,(t/14.)%1.,steht)
            if t>=34: hx_=lerp(TX+260,TX+112,EASE['soft'](lin(34,40,t)));hy_=lerp(GY-420,GY-100-104*k,1) if t>=38 else lerp(GY-420,GY-96,EASE['soft'](lin(34,39,t)));t<70 and hand_(c,[(x(t)+20,GY-520),(x(t)-10,GY-330),(hx_,hy_)],'griff',2.6)
            if 56<=t<72: u=EASE['soft'](lin(56,62,t))*(1-EASE['soft'](lin(64,69,t)));p=(lerp(TX+240,TX+66,u),lerp(GY-380,GY-10,u));t<64 and krume(c,p[0]-20,p[1]+16,2.3);hand_(c,[(x(t)-40,GY-520),(x(t)-60,GY-300),p],'griff',2.4)
            t>=64 and krume(c,TX+46,GY+6,2.3)
        return board(go)
    if t<112:                                                    # and who's this
        T=t-72;S=Ri([(0,dict(WN,lid=(1.,1.),an_aus=0))],x=PX,y=GY-PH,sc=1.12,schlepp=0.)
        def go(c):
            KZ(c,1.75,PX+110,GY-330);saal(c,0,t+1414,.97,18.08,blank=1.,blick=lambda x_:(-.9 if T<22 else .0),auf=1.);S.draw(c,0,rand='#FFE0B0',an_aus=0);w=.35*sin(T*1.3) if 6<=T<20 else 0.;a=1.9+w;p=(PX+120+60*w,GY-PH-330+30*abs(w));u=EASE['soft'](lin(0,6,T))*(1-EASE['soft'](lin(32,38,T)))
            if T<22: hand_(c,[(PX+700,GY-560),(PX+420,GY-420),(lerp(PX+600,p[0]+130,u),lerp(GY-500,p[1]-10,u))],'griff',2.7+w,1)
            else: q=(PX+78,GY-PH-300) if T<27 else (PX+250,GY-PH-390);v=EASE['soft'](lin(22,25,T)) if T<27 else EASE['soft'](lin(27,30,T));o=(PX+300,GY-500) if T<27 else (PX+94,GY-PH-300);hand_(c,[(PX+700,GY-560),(PX+480,GY-380),(lerp(lerp(o[0],q[0],v),PX+700,EASE['in'](lin(33,38,T))),lerp(lerp(o[1],q[1],v),GY-560,EASE['in'](lin(33,38,T))))],'zeig',3.1 if T<27 else -2.2)
            T>=30 and funkel(c,PX+66,GY-PH-300,T-30,60.,10)
        return board(go)
    T=t-112                                                      # till tonight
    def go(c):
        z=EASE['soft'](lin(0,9,T));KZ(c,1.42,lerp(PX+240,PX+250,0),600);saal(c,0,t+1414,lerp(.97,.0,sm(8,16,T)),18.+6*sm(6,16,T),blank=1.,blick=lambda x_:-.9 if T>18 else 0.);an__=T>=20;arm=EASE['pop'](lin(26,30,T))
        S=Ri([(0,dict(WN,lid=(1.,1.),an_aus=0)),(20,dict(WN,froh=1),2,'pop'),(26,dict(WN,froh=1,sp=((0.,-150.),(8.,-186.),(30.,-250.),(48.,-298.)),hd=(70.,-330.),ti=.12,ll=((-60.,-90.),(-70.,-50.),(-34.,-14.)),lr=((70.,-96.),(60.,-50.),(38.,-14.)),ar=((130.,-190.),(180.,-110.)),pr='flach',wr=.4,schwert=None),4,'pop'),(37,dict(WN,froh=1,ar=((110.,-300.),(130.,-370.)),pr='offen',wr=-1.2,schwert=None),4,'pop')],x=PX,y=GY-PH,sc=1.12)
        x=lerp(1150,PX+196,lin(16,33,T)) if T<33 else PX+196 if T<35 else PX+196-(T-35)*0;hb=-60*sin(pi*lin(29,37,T));S.draw(c,T,an_aus=1 if an__ else 0)
        if T>=16:
            if T<37: topf(c,x,BY+hb-3*abs(sin(T*2.)),T,1.12,.05*sin(T*2.),fl=-1,lid=(.05,.05),pu=.9,mu=1.+.5*sin(T*1.9),ya=.8,px=.6,sw=((-44.,-80.),(-104.,-78.),(-156.,-46.),(-186.,-20.)));mieze(c,x+8,BY+hb-104,.8,T,lid=.62,fl=-1)
            else: x2=PX+196+(T-37)*24;topf(c,x2,BY-3*abs(sin(T*2.)),T,1.12,.05*sin(T*2.),fl=1,lid=(.05,.05),pu=.9,mu=1.+.5*sin(T*1.9),ya=.8,px=.6,sw=((-44.,-80.),(-104.,-78.),(-156.,-46.),(-186.,-20.)));mieze(c,x2-8,BY-104,.8,T,lid=.62,fl=1)
        klatsch(c,PX+200,BY-120,T-33,90.,9)
        if T>=62: c.resetMatrix();Pic(c).fill(R4(0,0,1920,1080),TK,lin(62,68,T))
    return board(go)
SZ=[(a1,92),(a2,66),(a3,112),(b1,84),(b2,80),(b3,116),(c1,104),(c2,86),(c3,118),(c4,84),(d1,62),(d2,122),(d3,112),(e1,140),(e2,104),(e3,182)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='nacht'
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
