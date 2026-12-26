"""nebel.py: fog that can't decide what it is. python3 nebel.py -> /tmp/nebel.jpg
Everything it turns into is one outline of 240 points, so anything can go over into anything. No line round it: two tones, puffs at the edge that come off and go"""
from dreh import *
NH,NM,ND,NR,NA='#B4E6D8','#86C8C2','#4A8AA0','#ECFFF6','#1A1444'
def umriss(p,n=240):
    """the outer edge of a shape as n points, always the same way round"""
    best,L=None,0
    for i in range(p.countVerbs()):
        pass
    m=skia.PathMeasure(p,True,1.)
    while True:
        l=m.getLength()
        if l>L: L=l;best=[m.getPosTan(l*k/n) for k in range(n)]
        if not m.nextContour(): break
    Q=np.array([[q[0].fX,q[0].fY] for q in best],np.float64) if hasattr(best[0][0],'fX') else np.array([[q[0].x(),q[0].y()] for q in best],np.float64);A=np.sum(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]);return Q if A>0 else Q[::-1]
def passend(A,B):
    """turn B's start so nobody has to travel far"""
    a,b=A-A.mean(0),B-B.mean(0);a=a/(np.abs(a).max()+1e-6);b=b/(np.abs(b).max()+1e-6);k=min(range(0,len(A),4),key=lambda i:float(((a-np.roll(b,-i,0))**2).sum()));return np.roll(B,-k,0)
def wandel(A,B,u,t=0):
    """A, B: things it can be. on the way it's a swirl of smoke"""
    if u<=0: return A
    if u>=1: return B
    e=EA['soft'](u);P=A['P'];Q=passend(P,B['P']);M=P+(Q-P)*e;d=np.gradient(M,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;n=np.stack([d[:,1],-d[:,0]],1);k=np.arange(len(M));w=sin(pi*u);r=math.sqrt(max(1.,np.ptp(M[:,0])*np.ptp(M[:,1])));M=M+n*(w*r*(.055*np.sin(k*2*pi*7/240.+t*.6)+.035*np.sin(k*2*pi*13/240.-t*.9)))[:,None];z=.25*w
    for sch in(3,3): M=(np.roll(M,sch,0)+M*2+np.roll(M,-sch,0))/4. if 0 else M*(1-z)+z*(np.roll(M,sch,0)+np.roll(M,-sch,0))/2.
    F=A if u<.4 else B;g=max(0.,1-u/.3) if u<.4 else lin(.7,1.,u);return dict(P=M,aug=[(a[0],a[1],a[2]*g,a[3]*g)+tuple(a[4:]) for a in F['aug']] if g>.05 else [],mund=F.get('mund') if g>.9 else None,zahn=F.get('zahn') if g>.9 else None,innen=F.get('innen') if g>.9 else None,puff=1.35,weich=1)
def nebel(c,S,t,x=0.,y=0.,s=1.,fl=0,rot=0.,a=1.,lw=3.,li=(-.5,-.86),aug='hohl',px=0.,py=0.,zu=0.,cl=(NH,ND,NR),pf=1.,seed=1):
    """S: a thing. aug: hohl, rund, trau, froh, wach"""
    c.save();c.translate(x,y);fl and (c.scale(-1,1));c.rotate(rot);c.scale(s,s);li=(-li[0],li[1]) if fl else li;P=S['P'];n=len(P);k=np.arange(n);r=math.sqrt(max(1.,np.ptp(P[:,0])*np.ptp(P[:,1])));d=(np.roll(P,-3,0)-np.roll(P,3,0));d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;N=np.stack([d[:,1],-d[:,0]],1);e1,e2=np.roll(d,5,0),np.roll(d,-5,0);cr=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]);cr=np.where((d*np.roll(d,12,0)).sum(1)<-.2,1.,cr);cr=np.max([np.roll(cr,z) for z in range(-6,7,3)],0)*(0. if S.get('weich') else 1.);P=P+N*(r*(.007*np.sin(k*2*pi*9/n+t*.45)+.005*np.sin(k*2*pi*17/n-t*.7))*(cr<.6))[:,None]
    if a<1: c.saveLayerAlpha(None,int(255*a))
    R=random.Random(seed);teile=[pfad([tuple(q) for q in P])];ab=[];pf*=S.get('puff',1.)
    for j in range(0,n,8):
        f0,f1,f2=R.random(),R.random(),R.random();i=(j+int(f0*6))%n
        if cr[i]>.75: continue
        q=r*(.030+.036*f2)*pf*(1+.16*sin(t*.22+f1*9));X=P[i]-N[i]*q*.42;w=float(np.degrees(np.arctan2(d[i][1],d[i][0])));teile.append(schieb(glatt(drehen([(q*1.35*cos(b_),q*.95*sin(b_)) for b_ in np.linspace(0,2*pi,9)[:-1]],w)),float(X[0]),float(X[1])))
        if j%21==0: v=(t*.03+f1)%1.;q*=.9*(1-v);X=P[i]+N[i]*(v*r*.09*pf)+np.array([-.10*r*v,-.06*r*v]);ab.append(schieb(glatt(drehen([(-q*2.6,q*.2),(-q*.6,-q*.7),(q*.9,-q*.5),(q*1.1,q*.4),(0,q*.8)],20)),float(X[0]),float(X[1])))
    G=Zt(c,0.,li,.17);[G.f(p,mix(cl[0],cl[1],.75)) for p in ab];u=teile[0]
    for p in teile[1:]: u=skia.Op(u,p,skia.PathOp.kUnion_PathOp) or u
    if S.get('mund'): G.f(S['mund'],NA)
    dd=min(90.,r*.12);G.f(u,cl[0]);c.save();c.clipPath(u,skia.ClipOp.kIntersect,True);sh=ohne(u,schieb(u,li[0]*dd,li[1]*dd));G.f(sh,cl[1]);G.f(ohne(sh,schieb(u,li[0]*dd*.42,li[1]*dd*.42)),mix(cl[1],'#1E3A66',.35));G.f(ohne(u,schieb(u,-li[0]*min(r*.012,9./s),-li[1]*min(r*.012,9./s))),cl[2])
    for i in range(5):                                             # curls
        w=R.uniform(0,2*pi);X=np.mean(P,0)+np.array([cos(w)*np.ptp(P[:,0])*.26,sin(w)*np.ptp(P[:,1])*.24]);q=r*R.uniform(.05,.09);sg=1 if i%2 else -1
        if any(hypot(X[0]-e[0],X[1]-e[1])<q*1.5+e[2]*1.8 for e in S['aug']): continue
        G.strich([(X[0]+q*(1-j/14.)*cos(sg*(j*.55+t*.10)+w),X[1]+q*(1-j/14.)*sin(sg*(j*.55+t*.10)+w)) for j in range(13)],r*.013,mix(cl[0],cl[1],.42),spitz=(.2,.6))
    c.restore();innen=S.get('innen')
    if S.get('mund') and S.get('mundvorn',1) and S.get('auf'): G.f(S['mund'],NA)
    if S.get('zahn'): [G.f(z,'#F6FFFA') for z in S['zahn']]
    innen and innen(G,t)
    for i,e in enumerate(S['aug']):
        X,Y,w,h=e[:4];sg=e[4] if len(e)>4 else (1 if i==0 else -1)
        if w<4 or aug=='weg': continue
        if zu>.9: G.strich([(X-w,Y),(X,Y+h*.45),(X+w,Y)],h*.22+3,NA);continue
        if aug=='hohl': G.f(glatt([(X-w,Y+h*(-.95 if sg>0 and 0 else (.25 if sg<0 else -1.0)) if 0 else Y+h*(-.9*(sg<0)+.2*(sg>0)),0),(X,Y-h*.35),(X+w,Y+h*(-.9*(sg>0)+.2*(sg<0)),0),(X+w*.7,Y+h*.6),(X,Y+h*.9),(X-w*.7,Y+h*.6)]),NA);G.f(ell(X+px*w*.35+w*.1*sg,Y+h*.18,w*.20,h*.24),'#FFF6B0')
        elif aug=='trau': G.f(glatt([(X-w,Y+h*(.35*(sg>0)-.35*(sg<0))),(X,Y-h*.7),(X+w,Y+h*(.35*(sg<0)-.35*(sg>0))),(X+w*.6,Y+h*.8),(X-w*.6,Y+h*.8)]),NA);G.f(ell(X-w*.25,Y-h*.05,w*.30,h*.28),'#FFFFFF');G.f(ell(X+w*.3,Y+h*.42,w*.18,h*.16),'#FFFFFF')
        elif aug=='froh': G.strich([(X-w,Y+h*.35),(X,Y-h*.5),(X+w,Y+h*.35)],h*.30+3,NA,(.4,.4))
        else: G.f(ell(X,Y,w,h*(1-zu)),NA);G.f(ell(X+px*w*.35-w*.2,Y+py*h*.35-h*.25,w*.34,h*.32*(1-zu)),'#FFFFFF');G.f(ell(X+px*w*.35+w*.28,Y+py*h*.35+h*.3,w*.16,h*.15*(1-zu)),'#FFFFFF')
    if a<1: c.restore()
    c.restore()
def D(p,aug=(),**k): return dict(P=umriss(p),aug=list(aug),**k)
# ------------------------------------------------------------------ what it can be. y=0 the ground, looking to the right
def zz(A,B_,n,h,seed=1):
    """a row of teeth from A to B_"""
    R=random.Random(seed);o=[];ax,ay=A;bx,by=B_;L=hypot(bx-ax,by-ay);nx,ny=-(by-ay)/L,(bx-ax)/L
    for i in range(n): u0,u1=i/n,(i+1.)/n;k=h*R.uniform(.7,1.2);o.append(pfad([(ax+(bx-ax)*u0-nx*8,ay+(by-ay)*u0-ny*8),(ax+(bx-ax)*(u0+u1)/2+nx*k,ay+(by-ay)*(u0+u1)/2+ny*k),(ax+(bx-ax)*u1-nx*8,ay+(by-ay)*u1-ny*8)]))
    return o
def wolfkopf(o=1.):
    """o: how far its mouth's open"""
    K=glatt([(-560,-60),(-540,-330),(-420,-560),(-330,-650),(-360,-920,0),(-190,-730),(-60,-930,0),(10,-700),(150,-640),(330,-590),(480,-580),(545,-530),(520,-460),(440,-430,0),(250,-420,0),(60,-380,0),(-20,-300),(-60,-60),(-300,20)]);q=[(30,-350),(-60,-420,0),(200,-330,0),(400,-320,0),(450,-280),(400,-230),(200,-210),(0,-170),(-160,-60),(-240,-240)];U=glatt(drehen(q,24*o,(-60,-340)));z=lambda u,v:drehen([(u,v)],24*o,(-60,-340))[0][:2]
    return D(oder([K,U]),[(130,-560,62,40,-1)],mund=glatt([(40,-400,0),(410,-440,0),(300-30*o,-360+30*o),(*z(380,-300),0),(*z(80,-320),0)]),zahn=zz((440,-436),(110,-392),6,-(34+30*o),3)+zz(z(140,-326),z(410,-318),5,-(28+22*o),4))
def wolf(i):
    """at a gallop: six drawings"""
    i%=6;A=[dict(h=(-330,-420),b=(180,-430),v=[[(300,-250),(520,-200)],[(250,-230),(430,-130)]],e=[[(-470,-280),(-690,-250)],[(-420,-240),(-600,-160)]],k=0,m=-40),dict(h=(-300,-400),b=(200,-370),v=[[(300,-190),(330,-20)],[(220,-200),(200,-30)]],e=[[(-420,-330),(-600,-390)],[(-400,-260),(-560,-260)]],k=30,m=0),dict(h=(-230,-460),b=(200,-360),v=[[(190,-180),(60,-40)],[(130,-200),(-40,-90)]],e=[[(-300,-260),(-380,-160)],[(-240,-250),(-270,-120)]],k=40,m=60),
      dict(h=(-160,-480),b=(190,-420),v=[[(130,-280),(-20,-250)],[(80,-290),(-90,-290)]],e=[[(-60,-290),(60,-160)],[(0,-300),(150,-200)]],k=20,m=90),dict(h=(-200,-420),b=(170,-500),v=[[(290,-390),(330,-260)],[(230,-370),(230,-250)]],e=[[(-90,-210),(-40,-20)],[(-30,-230),(60,-30)]],k=-20,m=60),dict(h=(-280,-400),b=(180,-500),v=[[(330,-390),(480,-330)],[(290,-340),(410,-250)]],e=[[(-320,-200),(-420,-30)],[(-260,-190),(-300,-20)]],k=-24,m=10)][i]
    h,b,m=A['h'],A['b'],A['m'];T=[schlauch([(h[0]-60,h[1]+20),h,((h[0]+b[0])/2,(h[1]+b[1])/2-m),b,(b[0]+80,b[1]-10)],[110,170,160,200,150]),schlauch([h,(h[0]-190,h[1]-60),(h[0]-360,h[1]-20-m*.5),(h[0]-520,h[1]-120)],[70,80,64,8])]
    for q in A['v']: T.append(schlauch([(b[0]+20,b[1]+40)]+q+[(q[-1][0]+70,q[-1][1]+16)],[110,62,44,30]))
    for q in A['e']: T.append(schlauch([(h[0],h[1]+30)]+q+[(q[-1][0]+(60 if q[-1][1]>-150 else -60),q[-1][1]+16)],[130,72,44,30]))
    kx,ky=b[0]+250,b[1]-150+A['k'];w=14+A['k']*.3;o=.55+.45*(i in(0,5,4));Q=lambda L:drehen([(kx+u*.92,ky-10+v*.92)+tuple(r) for u,v,*r in L],w,(kx,ky));T.append(glatt(Q([(-330,120),(-260,-110),(-190,-170),(-230,-370,0),(-90,-230),(10,-390,0),(60,-190),(200,-130),(400,-90),(440,-40),(400,10,0),(160,20,0),(40,60),(-60,200),(-240,230)])));u_=drehen([(0,40),(300,60),(330,100),(280,130),(60,150),(-90,130)],26*o,(-40,60));T.append(glatt(Q(u_)));z=lambda L:[p[:2] for p in Q(L)]
    e=z([(110,-90)])[0];a,b_=z([(390,14),(90,24)]);return D(oder(T),[(e[0],e[1],52,36,-1)],mund=glatt([(*p,0) for p in z([(40,30),(370,10),(270,40)]+drehen([(280,64),(30,60)],26*o,(-40,60)))]),zahn=zz(a,b_,5,-46,3))
def hand(auf=1.):
    """palm down, coming at one. auf: 1 spread, 0 closed"""
    F=[]
    for i,(w,l) in enumerate(((-58,430),(-24,560),(8,580),(40,500))):
        a=rad(90-w*(.35+.65*auf));p=(-230+150*i,-420);q=pol(p,a,l*.5);e=pol(q,a+rad((1-auf)*(-50 if i<2 else 50)),l*.42);F.append(schlauch([p,q,e,pol(e,a+rad(26*(-1 if i<2 else 1)),l*.30)],[84,72,58,5]))
    F.append(schlauch([(330,-560),(500,-470),(560,-330),(500,-190)],[84,74,56,5]));return D(oder([glatt([(-330,-420),(-300,-640),(-180,-760),(-150,-1500,0),(170,-1500,0),(190,-760),(340,-640),(350,-430),(180,-340),(-180,-340)])]+F))
def spinne(t=0):
    T=[ell(-90,-420,250,210),ell(210,-360,130,116)]
    for i in range(8): sg=1 if i<4 else -1;j=i%4;f=sin(t*.5+j*1.7+(i>3));x=120-90*j;T.append(schlauch([(x,-400),(x+(180 if j<2 else -200)*(1+.2*j)+0,-640-30*f+sg*24),(x+(330 if j<2 else -360)*(1+.16*(j if j<2 else j-2)),-300-30*f+sg*20),(x+(400 if j<2 else -420)*(1+.2*(j if j<2 else j-2))+20*sg,-6-46*max(0,f))],[46,34,24,5]))
    return D(oder(T),[(180,-392,34,32,-1),(268,-384,32,30,1),(160,-446,17,16,-1),(236,-452,17,16,1)])
def buh(o=1.,arm=1.,t=0):
    """the biggest thing it knows. facing us"""
    z=20*sin(t*.35);K=glatt([(-520,20),(-420,-160),(-360,-420),(-330,-700),(-280,-900),(-330,-1150,0),(-150,-1010),(0,-1030),(150,-1010),(330,-1150,0),(280,-900),(330,-700),(360,-420),(420,-160),(520,20),(0,60)]);T=[K]
    for sg in(-1,1):
        e=(sg*(640+20*arm),-560-430*arm+z*sg);T.append(schlauch([(sg*260,-640),(sg*480,-600-60*arm),e],[120,110,96]))
        for j,w in enumerate((-46,-14,18,52)): a=rad(-90+sg*(10+w)) if arm>.4 else rad(60+w);T.append(schlauch([pol(e,a,30),pol(e,a+.10*sg,150),pol(e,a+.32*sg,270)],[44,36,4]))
    h=-640;ok=[(-210,h-60),(-110,h-90*(.4+.6*o)),(0,h-96*(.4+.6*o)),(110,h-90*(.4+.6*o)),(210,h-60)];uk=[(-210,h-60),(-170,h-40+190*o),(0,h-20+300*o),(170,h-40+190*o),(210,h-60)];m=glatt([(*ok[0],0)]+ok[1:-1]+[(*ok[-1],0)]+uk[1:-1][::-1])
    def innen(G,t_):
        if o<.12: G.strich(ok,16,NA);return
        G.f(m,NA);c=G.c;c.save();c.clipPath(m,skia.ClipOp.kIntersect,True);O=bogen(ok,8);U=bogen(uk,8)
        for L,n,q in((O,7,70*o+10),(U[::-1],7,64*o+8)):
            for i in range(n): a,b=L[int((len(L)-1)*i/n)],L[int((len(L)-1)*(i+1)/n)];X,Y=(a[0]+b[0])/2,(a[1]+b[1])/2;nx,ny=(0-X),(h+60*o-Y);l=hypot(nx,ny)+1e-6;G.f(pfad([(a[0],a[1]),(X+nx/l*q,Y+ny/l*q),(b[0],b[1])]),'#F6FFFA')
        c.restore()
    return D(oder(T),[(-120,-830,74,52,-1),(120,-830,74,52,1)],innen=innen)
def mal(S,k,dx=0.,dy=0.):
    """the same thing, bigger"""
    m=skia.Matrix();m.setScale(k,k);m.postTranslate(dx,dy)
    def f(p): q=skia.Path();p.transform(m,q);return q
    o=dict(S,P=S['P']*k+np.array([dx,dy]),aug=[(a[0]*k+dx,a[1]*k+dy,a[2]*k,a[3]*k)+tuple(a[4:]) for a in S['aug']])
    if S.get('mund'): o['mund']=f(S['mund'])
    if S.get('zahn'): o['zahn']=[f(z) for z in S['zahn']]
    if S.get('innen'):
        def inn(G,t,alt=S['innen']): G.c.save();G.c.translate(dx,dy);G.c.scale(k,k);alt(G,t);G.c.restore()
        o['innen']=inn
    return o
def puff(t=0): return D(oder([ell(0,-90,120,86),ell(-86,-70,70,58),ell(90,-74,74,60),ell(-34,-150,66,56),ell(44,-160,60,54),schlauch([(70,-46),(150,-44),(204,-74),(206,-124)],[44,38,28,12])]),[(-34,-98,19,25),(38,-98,19,25)])
def vogel(f=0.):
    """f: -1 wings down, 1 up"""
    w=lambda sg:glatt([(sg*10+70,-60),(20+sg*20,-200*f-60),(-140,-440*f-30+30*abs(f)),(-350,-520*f+40,0),(-300,-330*f+60),(-330,-270*f+90,0),(-250,-190*f+80),(-260,-130*f+110,0),(-150,30)]);return D(oder([schlauch([(-260,40),(-120,10),(60,-20),(190,-60)],[30,90,100,70]),ell(230,-90,84,76),glatt([(290,-120),(390,-90,0),(296,-54)]),glatt([(-200,10),(-420,-60,0),(-380,30),(-430,110,0),(-200,80)]),w(1),glatt([(p[0]+110,p[1]*.8-10)+tuple(p[2:]) for p in [(-20,-60),(-40,-200*f-40),(-150,-470*f-10),(-260,-520*f+60,0),(-190,-300*f+60),(-60,-100*f+80),(0,20)]])]),[(252,-104,17,20)])
def hase(h=0.,o=0.):
    """h: 0 on the ground, 1 in the air. o: ears back"""
    g=lambda x,a:schlauch([(x,-520),pol((x,-520),a,170),pol(pol((x,-520),a,170),a-.25-o*.5,170)],[46,58,20]);return D(oder([schlauch([(-240,-190-30*h),(-90,-220-60*h),(90,-250-70*h)],[150+0*h,170,130]),ell(210,-430-60*h,140,120),schieb(g(180,-1.75-o*.7),0,-60*h),schieb(g(250,-1.45-o*.7),0,-60*h),ell(-400,-230,64,60),schlauch([(-240,-120),(-160-190*h,-60+20*h),(-60-330*h,-24)],[90,60,36]),schlauch([(120,-190-60*h),(170+120*h,-90-40*h),(220+190*h,-24-60*h)],[70,46,34])]),[(236,-450-60*h,22,28)])
def wal(f=0.):
    """the size of a street"""
    y=60*f;return D(oder([glatt([(-900,-60-y),(-600,-240-y*.6),(-200,-400),(300,-420),(700,-320),(860,-160),(840,-20),(640,90),(200,130),(-300,70),(-640,20-y*.6)]),glatt([(-840,-90-y),(-1040,-300-2.2*y),(-1230,-330-2.6*y,0),(-1130,-170-2*y),(-1090,-60-1.6*y),(-1160,80-1.6*y),(-1240,210-2*y,0),(-1040,130-1.4*y),(-840,20-y)]),glatt([(260,40),(120,240+90*f),(-60,380+150*f,0),(-40,230+80*f),(40,60)]),glatt([(-100,-360),(-190,-480),(-330,-520,0),(-280,-400),(-260,-330)])]),[(610,-150,30,34)])
def dunst(c,T,y,h=200.,v=1.,cl=NM,a=.5,seed=1,W=1920,s=1.):
    """a bank of it, along the ground. three colours and it never stands still"""
    R=random.Random(seed);B_=[];H_=[]
    for i in range(int(W/(120*s))+5): w=R.uniform(130,260)*s;x=((i*150*s+R.uniform(-40,40)+T*v)%(W+700*s))-350*s;q=h*R.uniform(.5,1.1)+10*sin(T*.05+i);B_.append(ell(x,y+h*.2,w,q));H_.append((x-w*.12,y+h*.2-q*.10,w*.80,q*.74))
    p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-400,y+h*.25,W+400,y+3000))
    k=skia.Paint(AntiAlias=True,Color=col(cl,1.));c.saveLayerAlpha(None,int(255*a));c.drawPath(p,k);[c.drawPath(q,k) for q in B_];k2=skia.Paint(AntiAlias=True,Color=col(mix(cl,NH,.34),1.));[c.drawPath(ell(*q),k2) for q in H_];c.drawPath(schieb(p,0,h*.25),k2);c.restore()
if __name__=='__main__':
    def f(c):
        c.drawPaint(skia.Paint(Color=col('#1A2350')));nebel(c,wolfkopf(1.),3,330,520,.52);nebel(c,hand(1.),3,900,560,.44);nebel(c,spinne(3),3,1320,480,.40);nebel(c,buh(1.,1.),3,1690,520,.25);nebel(c,puff(),3,160,980,1.2,aug='trau');nebel(c,vogel(.8),3,520,900,.5,aug='rund');nebel(c,hase(0),3,860,1000,.5,aug='froh');nebel(c,wal(.3),3,1450,900,.36,aug='rund')
    def g(c):
        c.drawPaint(skia.Paint(Color=col('#1A2350')));[nebel(c,wolf(i),i,200+(i%6)*310,300,.30) for i in range(6)];A,B_=puff(),wolfkopf(1.);[nebel(c,wandel(mal(A,2.2),B_,i/7.,i*2),i*2,130+i*235,640,.28) for i in range(8)];A,B_=wolfkopf(1.),hand(1.);[nebel(c,wandel(A,B_,i/7.,i*2),i*2,130+i*235,1000,.28) for i in range(8)]
    cv2.imwrite('/tmp/nebel.jpg',np.vstack([bild(f),bild(g)])[...,::-1])
