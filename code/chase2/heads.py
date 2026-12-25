"""New angles of VRUMM's head, by B, for A's chase. Same brush, colours and pose dictionary as vrumm2.head.
head34(P,p,x,y,a)  turned about 40 degrees towards us
headlow(P,p,x,y,a) seen from slightly above, bending down
yanked(c,x0,x1,y,s,t) the whole monster while the cord pulls it backwards; two drawings, t even and odd
python3 heads.py -> heads.png"""
from vrumm2 import *
FLR='#5E1F2C'                                                   # the far inside of the lips
def along(L,n=9,closed=False):
    """points and directions along a curve, evenly spaced: f(0..1) -> (x,y,dx,dy)"""
    X=cr(L,closed,n);d=np.hypot(*np.diff(X,axis=0).T);s=np.r_[0,np.cumsum(d)];s/=s[-1]
    def f(t): x,y=np.interp(t,s,X[:,0]),np.interp(t,s,X[:,1]);e=.012;a=(np.interp(min(1,t+e),s,X[:,0])-np.interp(max(0,t-e),s,X[:,0]),np.interp(min(1,t+e),s,X[:,1])-np.interp(max(0,t-e),s,X[:,1]));l=hypot(*a)+1e-9;return x,y,a[0]/l,a[1]/l
    return f
def tooth(P,T,f,t,h,w,lean=0.,col=CR,up=1.,g=.72):
    """one tooth hanging from a rim. up=1 points down, -1 points up; g = how much it obeys gravity instead of the rim"""
    x,y,dx,dy=f(t);nx,ny=-dy*up*(1-g),dx*up*(1-g)+up*g;l=hypot(nx,ny)+1e-9;nx,ny=nx/l,ny/l;dx,dy=(ny*up,-nx*up);w*=1-.45*max(0.,abs(f(t)[3])-.45);A=lambda u,v:(x+dx*u*w+nx*v*h+lean*v*h*.3,y+dy*u*w+ny*v*h);P.shape(T([(*A(-.5,-.12),0),(*A(.5,-.12),0),A(.34,.72),(*A(.05,1.),0),A(-.30,.72)]),col,P.w*.75)
def tongue(P,p,m,rx,ry,a):
    """the bristle roller seen half from the front: a fat drum"""
    P.shape(ell(m[0],m[1],rx,ry,a=a),'#A5323F',P.w*.8)
    for i in range(6):
        t=(i/6.+p['roll'])%1;q=-rx*.92+t*rx*1.84;hh=ry*.92*math.sqrt(max(0,1-(q/rx)**2));P.stroke(cr(rot([(q-8,-hh),(q+6,-hh*.3),(q+8,hh*.35),(q-2,hh)],a,*m),False),P.w*1.1,False,(.15,.15),BR)
def head34(P,p,x,y,a):
    """near hinge at (x,y); the front of the hood is an arc that comes round towards us"""
    j=p['jaw'];op=-.62*j;hz=lambda L:[(q[0]*HS,q[1]*HS,*q[2:]) for q in L];U=lambda L:rot(hz(L),a+op*.62,x,y);D=lambda L:rot(hz(L),a-op*.55,x,y);sn=p['snarl'];o=min(1,j*2.2)
    Un=[(-8,14),(58,16),(128,30),(184,42)];Uf=[(184,42),(232,34),(268,8),(284,-28)]                      # upper rim: near side, then round the front
    Dn=[(-8,22),(60,34),(130,54),(186,68)];Df=[(186,68),(236,58),(272,30),(288,-10)]                       # lower lip, the same way round
    # lips=(kind, how much 0..1): 'clench' teeth on teeth, chin pushed forward; 'sag' the rubber hangs; 'puff' cheeks full of something
    lk_,la_=p.get('lips') or (None,0.)
    def S_(L,low):
        if not lk_ or la_<=0: return L
        R_=[]
        for q in L:
            u=min(1.,max(0.,(q[0]+20)/330.));b_=sin(pi*u)
            dx,dy=dict(sag=(4*u,(30*b_**1.3+16*u*u) if low else 7*b_),clench=(20*u*u,-15*u*u+5*b_) if low else (0.,-3*b_),puff=(-10*u*u,-9*b_) if low else (-6*u*u,5*b_))[lk_];R_.append((q[0]+dx*la_,q[1]+dy*la_,*q[2:]))
        return R_
    Un,Uf,Dn,Df=S_(Un,0),S_(Uf,0),S_(Dn,1),S_(Df,1)
    if lk_=='clench': o=max(o,.85*la_)
    if lk_=='puff': o*=1-la_
    Ub,Db=[(284,-28),(214,-44),(120,-34)],[(288,-10),(220,-20),(120,-8)]                                  # far side, seen through the open mouth
    cu=lambda L,T:[tuple(q) for q in T([tuple(v) for v in cr(L,False,6)])]
    fr_=p.get('front')                                          # 'up' / 'low': only what stands in front of somebody who is in the mouth
    I_=None if fr_ else P.shape(cu(Un+Uf[1:],U)+cu(Dn+Df[1:],D)[::-1],MO,P.w*.8)
    def ins():
        if j<=.10: return
        # far lip and the far row of teeth, darker, smaller
        fu,fd=along(Ub),along(Db);P.shape(cu(Db,D)+[(*q,) for q in D([(120,34),(220,20),(290,28)])],FLR,P.w*.6)
        for i in range(6): tooth(P,U,fu,.06+i*.15,20*(.5+.5*o),17,col=CRD)
        for i in range(6): tooth(P,D,fd,.08+i*.15,16*(.4+.6*o),15,col=CRD,up=1.)
        u,d=U([(176,20)])[0],D([(176,36)])[0];m=(u[0]*.30+d[0]*.70,u[1]*.30+d[1]*.70);r=(18+30*min(1,j))*HS;tongue(P,p,m,r*1.75,r*.92,a+.10)
        if j>.5: q=((u[0]*.55+d[0]*.45)-26,(u[1]*.6+d[1]*.4)-8);P.fill(ell(q[0],q[1],30*o,15*o,a=a),'#170810')      # a black throat behind it
    fr_ or P.clip(I_,ins)
    # near teeth: small along the side, big where the mouth turns towards us
    fn,ff=along(Un),along(Uf)
    for i in range(0 if fr_=='low' else 5): tooth(P,U,fn,.20+i*.18,(24+3*i)*(.45+.55*o)*(1+.2*sn),19+i)
    for i in range(0 if fr_=='low' else 5 if j<.3 else 4): t=.08+i*.19;tooth(P,U,ff,t,(42-6*abs(i-1.2))*(.45+.55*o)*(1+.25*sn),(27,29,26,21,16)[i])
    gn,gf=along(Dn),along(Df)
    for i in range(0 if fr_=='up' else 5): tooth(P,D,gn,.26+i*.17,(19+2*i)*(.30+.70*o),17+i,up=-1.)
    for i in range(0 if fr_=='up' else 4): t=.14+i*.23;tooth(P,D,gf,t,(33-4*abs(i-1))*(.30+.70*o),(25,25,20,13)[i],up=-1.)
    # rubber lip: one fat band from the hinge round to the far corner
    lip=[(-22,8),(-24,40),(56,56),(128,78),(184,96),(240,88),(286,58),(308,10),(300,-18),(284,-14),(270,26),(234,54),(186,64),(130,50),(60,30),(-4,16)]
    lip=S_(lip,1)
    puffed=lk_=='puff' and la_>.25
    if fr_!='up': P.shape(D(lip),RU);P.line(D([(20,42),(120,66),(182,82),(236,75),(276,46)]),P.w*.8,(.2,.3),RUL);P.line(D([(196,69),(203,92)]),P.w*.8,(.2,.3),RUL)
    if fr_=='low': return U,D
    # hood
    hood=[(-34,-6),(-46,-52),(-18,-104),(40,-134),(112,-142),(184,-126),(242,-88),(280,-46),(292,-26,0),(280,16),(238,44),(184,54),(126,42),(56,28),(-10,24)]
    H=P.shape(U(hood),EN,line=False)
    def sh():
        P.fill(U([(-70,-12),(56,0),(128,12),(184,22),(230,14),(262,-10),(276,-46),(330,-60,0),(330,90,0),(-70,90,0)]),END)      # the rim is a band of its own
        P.fill(U([(150,-150),(214,-104),(250,-58),(262,-10),(300,-20,0),(300,-160,0)]),END)                                      # far cheek, turned away
    P.clip(H,lambda:(sh(),P.stroke(P.pts(U([(-60,-12),(56,0),(128,12),(184,22),(230,14),(262,-10),(282,-50)]),False),P.w*.85,False,(0,0))))
    light2(P.c,P.pts(U(hood),True),END,ENL,.50,.75,(20,-26),(-3,8))
    P.line(U([(262,-10),(251,-54),(226,-92)]),P.w*.9,(.05,.5))                                                                      # the corner of the snout
    P.stroke(P.pts(U(hood),True),P.w,True)
    if puffed:                                                   # a cheek like a ball, and lips that keep it in
        ck=[(96+(88+22*la_)*cos(t)*(1+.05*cos(t)),4+(40+30*la_)*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)];X=P.shape(U(ck),EN,line=False);light2(P.c,P.pts(U(ck),True),END,ENL,.55,.8,(16,-22),(-4,9));P.stroke(P.pts(U(ck),True),P.w,True);P.line(U([(60,-34),(84,-44),(108,-42)]),P.w*.8,(.4,.5),ENL)
        for q in([(196,30),(214,38),(222,54)],[(212,20),(232,30),(238,46)]): P.line(U(q),P.w*.8,(.3,.4))
    if lk_=='clench' and la_>.3: [P.line(U(q),P.w*.95,(.35,.45)) for q in([(8,2),(26,-12),(30,-32)],[(28,8),(48,-6),(54,-28)],[(236,-34),(252,-28),(262,-14)])]
    if lk_=='sag' and la_>.3: [P.line(D(S_(q,1)),P.w*.8,(.3,.5),RUL) for q in([(92,58),(98,72),(96,84)],[(150,78),(156,90),(152,102)])]
    # creases: behind the lamps where it folds, and on the snout
    for L in ([(-20,-86),(2,-66),(4,-38)],[(4,-104),(26,-84),(30,-58)],[(150,-74),(186,-62),(212,-40)],[(136,-56),(172,-44),(198,-22)]): P.line(U(L),P.w*.9,(.35,.45))
    if sn:
        for i in range(3): P.line(U([(158+i*18,-98+i*14),(174+i*20,-108+i*16),(196+i*18,-98+i*18)]),P.w*.95,(.4,.4))
        P.line(U([(92,-10),(112,-26),(106,-44)]),P.w*.95,(.3,.5))
    P.shape(ell(x,y+4,25),GUL,P.w*.9);P.line([(x-10,y-2),(x+10,y+11)],P.w*.9,(0,0))
    # lamps side by side, the near one bigger
    for i,(ex,ey,r,bx,by) in ((1,(166,-178,35,158,-126)),(0,(74,-186,48,74,-128))):
        q=U([(ex,ey)])[0];b=U([(bx,by)])[0];P.shape([(q[0]-13,q[1]),(q[0]+13,q[1]),(b[0]+21,b[1]+2),(b[0],b[1]+12),(b[0]-21,b[1]+2)],GU,P.w*.9);eye(P,p,q[0],q[1],r*HS,i,i==1)
    return U,D
def headlow(P,p,x,y,a):
    """from above: nearly all hood, the lamps stand ON it, only the tips of the teeth look out"""
    j=p['jaw'];op=-.62*j;hz=lambda L:[(q[0]*HS,q[1]*HS,*q[2:]) for q in L];U=lambda L:rot(hz(L),a+op*.40,x,y);D=lambda L:rot(hz(L),a-op*.42,x,y);sn=p['snarl'];o=min(1,j*2.)
    rim=[(-6,40),(70,58),(160,68),(236,58),(288,26),(304,-14)];low=[(-14,30),(66,60),(160,78),(238,68),(286,34),(300,-6),(322,-12),(330,16),(306,62),(250,98),(160,112),(60,92),(-18,62)]
    P.shape(U([(-10,20),(160,40),(306,-20)])+D([(316,4),(290,50),(236,82),(160,92),(50,72),(-12,46)]),MO,P.w*.7)
    if j>.3: m=D([(150,64)])[0];tongue(P,p,m,(30+34*min(1,j))*HS,(12+16*min(1,j))*HS,a+.12)
    P.shape(D(low),RU);P.line(D([(40,80),(160,98),(250,84),(304,44)]),P.w*.8,(.25,.35),RUL)
    f=along(rim)
    for i in range(9): t=.10+i*.105;tooth(P,U,f,t,(15+9*sin(pi*t))*(.6+.6*o)*(1+.25*sn),21+5*sin(pi*t))
    hood=[(-34,30),(-60,-24),(-46,-88),(14,-134),(110,-152),(206,-130),(276,-78),(312,-20),(306,8),(290,32),(236,64),(160,74),(70,64)]
    H=P.shape(U(hood),EN,line=False)
    def sh():
        P.fill(U([(-80,12),(-20,22),(70,38),(160,46),(232,36),(282,6),(300,-40),(360,-40,0),(360,120,0),(-80,120,0)]),END)
        for ex,ey,r in ((64,-72,50),(164,-84,40)): P.fill(U(ell(ex+16,ey+34,r*1.06,r*.80)),END)                                  # shadow of the lamps on the hood
    P.clip(H,lambda:(sh(),P.stroke(P.pts(U([(-80,10),(-20,22),(70,38),(160,46),(232,36),(282,6),(312,-46)]),False),P.w*.85,False,(0,0))))
    P.stroke(P.pts(U(hood),True),P.w,True)
    for L in ([(-34,-66),(-14,-52),(-10,-28)],[(-14,-98),(6,-82),(10,-60)],[(212,-88),(244,-62),(264,-32)],[(196,-66),(228,-42),(246,-14)]): P.line(U(L),P.w*.9,(.35,.45))
    if sn: [P.line(U([(208+i*20,-112+i*22),(226+i*18,-112+i*24),(240+i*16,-98+i*24)]),P.w*.95,(.4,.4)) for i in range(3)]
    P.shape(ell(*U([(-14,14)])[0],23,19),GUL,P.w*.9);q=U([(-14,14)])[0];P.line([(q[0]-9,q[1]-5),(q[0]+9,q[1]+6)],P.w*.9,(0,0))
    for i,(ex,ey,r) in ((1,(166,-104,37)),(0,(66,-94,47))):
        q=U([(ex,ey)])[0];b=U([(ex-2,ey+r*.95)])[0];P.shape(ell(b[0],b[1],r*.62*HS,r*.34*HS),GU,P.w*.9);eye(P,p,q[0],q[1],r*HS,i,i==1)
    return U,D
def yanked(c,x0,x1,y,s=1.,t=0,w=4.6):
    """x0 cord end, x1 tip of the nose, y ground. One long pull: grip, bag, motor, neck, and last the face that doesn't want to go"""
    k=t%2;c.save();c.translate(x0,y);c.scale(s,s);P=Pen(c,w/s,None,t%2);L=max(900.,(x1-x0)/s);g=1 if k else -1
    M=lambda u:L*u;hx=L-300-(0 if k else 26);yy=lambda u:-150-34*sin(u*pi*2.1+(.0 if k else 1.3))-26*u                          # the line of the pull, a wave that jumps
    # cord, grip, pole: one straight line
    cablep(P,[(-40,-128),(M(.05),yy(.05)+6),(M(.13),yy(.13))]);P.tube([(M(.11),yy(.11)+4),(M(.15),yy(.15)),(M(.19),yy(.19))],(20,28,20),RU)
    P.stroke(cr([(M(.18),yy(.18)),(M(.27),yy(.27)-4),(M(.38),yy(.38))],False),14+P.w*1.8,False);P.stroke(cr([(M(.18),yy(.18)),(M(.27),yy(.27)-4),(M(.38),yy(.38))],False),14,False,col=GUL)
    # bag: a long drop, blown flat, its end flutters behind towards the motor
    a,b=.185,.43;h=66 if k else 80;top=[(M(a),yy(a)-8),(M(a+.05),yy(a+.05)-h*.7),(M(a+.12),yy(a+.12)-h),(M(a+.19),yy(a+.19)-h*.72),(M(b),yy(b)-16)];bot=[(M(b)-10,yy(b)+20),(M(a+.17),yy(a+.17)+h*(.9 if k else .6)),(M(a+.10),yy(a+.10)+h*(1.0 if k else 1.25)),(M(a+.04),yy(a+.04)+h*.55),(M(a),yy(a)+10)]
    X=P.shape(top+bot,BA);P.clip(X,lambda:[P.stroke(cr([(M(a),yy(a)+q*6),(M(a+.11),yy(a+.11)+q*h*.62),(M(b),yy(b)+q*8)],False),P.w*.8,False,(.1,.1),BAD) for q in(-.8,.1,.9)])
    # motor: pulled thin, wheels in the air and oval
    m0,m1=.40,.60;q=38 if k else 45;wx=M(.545);wheelo=lambda X_,Y_,r,e:(P.shape(ell(X_,Y_,r*e,r/e*.92,a=-.12*g),RU),P.shape(ell(X_,Y_,r*e*.6,r/e*.55,a=-.12*g),CR,P.w*.8),P.shape(ell(X_,Y_,r*e*.2,r/e*.19),GU,P.w*.7))
    wheelo(wx,yy(.545)+62,21,1.25)
    B=P.shape([(M(m0),yy(m0)+2),(M(.45),yy(.45)-q),(M(.51),yy(.51)-q*1.25),(M(.57),yy(.57)-q*.9),(M(m1),yy(m1)-9),(M(m1),yy(m1)+13),(M(.56),yy(.56)+q*.95),(M(.49),yy(.49)+q*1.15),(M(.43),yy(.43)+q*.65)],GU)
    P.clip(B,lambda:P.fill([(M(.38),yy(.4)+14),(M(.5),yy(.5)+10),(M(.62),yy(.6)+8),(M(.62),yy(.6)+90,0),(M(.38),yy(.4)+90,0)],GUD));[P.line([(M(.47)+i*24,yy(.48)-13),(M(.47)+i*24+18,yy(.48)-7)],P.w*1.1,(.2,.2)) for i in range(4)]
    wheelo(M(.462),yy(.462)+62+6*g,36,1.32)
    # neck: chewing gum, thinnest in the middle
    n0=(M(.59),yy(.59)+2);n1=(hx+6,yy(.86)-44);Q=[(n0[0]+(n1[0]-n0[0])*u,n0[1]+(n1[1]-n0[1])*u+sin(u*pi)*(20*g)) for u in np.linspace(0,1,9)];W_=[34,25,17,12,10,13,21,40,66];X=P.pts(Q,False,6);P.tube(Q,W_,RU);Y,l=even(X,5.,False);m=len(Y)
    for i in range(1,15): v=(i/15.);e=int(m*v);wd=np.interp(v,np.linspace(0,1,9),W_)*.5;P.stroke(cr([(Y[e][0]-3,Y[e][1]-wd),(Y[e][0]+7,Y[e][1]),(Y[e][0]-3,Y[e][1]+wd)],False),P.w*.75,False,(.1,.1),RUL)
    # head: held back by the air. Cheeks and lip flap forward, lamps still want the bunny
    hy=yy(.9)-6;T=lambda Z:[(hx+v[0],hy+v[1],*v[2:]) for v in Z]
    if k: up=[(-20,-8),(-34,-52),(6,-92),(84,-104),(170,-88),(238,-58),(300,-40),(318,-22,0),(276,-16),(250,2),(214,-6),(176,16),(128,4),(70,18),(10,14)];lo=[(-16,20),(40,40),(110,44),(168,66),(214,58),(262,88),(312,84),(330,104),(284,122),(220,102),(170,104),(100,82),(20,70),(-18,46)]
    else: up=[(-20,-8),(-40,-48),(-4,-90),(74,-110),(160,-100),(236,-78),(296,-76),(328,-62,0),(290,-44),(268,-22),(226,-30),(190,-4),(136,-12),(76,14),(10,14)];lo=[(-16,20),(44,46),(104,40),(150,58),(212,40),(252,58),(296,44),(334,54),(306,78),(250,90),(206,74),(150,92),(92,76),(20,72),(-18,46)]
    mouth=T([(-8,0),(70,-10),(170,-16),(246,-30),(304,-34,0)] if k else [(-8,0),(70,-14),(180,-34),(262,-56),(312,-66,0)])+T([(318,94,0),(262,98),(214,78),(110,70),(0,40)] if k else [(324,60,0),(252,72),(212,62),(104,64),(0,40)])
    I_=P.shape(mouth,MO,P.w*.8);tm=T([(150,34)])[0]
    def tng():
        tq=T([(60,30),(130,14 if k else 10),(214,26 if k else 0),(290,34 if k else -6),(318,48 if k else 8),(286,58 if k else 24),(200,52 if k else 32),(110,50),(50,46)]);Z=P.shape(tq,'#A5323F',P.w*.8);P.clip(Z,lambda:[P.stroke(cr(T([(92+i*42,-10),(104+i*42,30),(92+i*42,70)]),False),P.w*1.1,False,col=BR) for i in range(6)])
    P.clip(I_,tng)
    fu=along(T([(20,14),(76,14),(136,4),(190,8),(238,-6),(280,-18)] if k else [(20,14),(76,12),(136,-10),(190,-6),(240,-28),(284,-46)]));fd=along(T([(20,44),(104,46),(166,66),(214,60),(262,86),(306,86)] if k else [(20,48),(104,42),(150,58),(212,42),(252,58),(300,48)]))
    for i in range(7): tooth(P,lambda Z:Z,fu,.10+i*.135,30-2*i,20,lean=1.6)                                               # teeth blown forward too
    for i in range(6): tooth(P,lambda Z:Z,fd,.12+i*.15,23-1.5*i,18,lean=1.6,up=-1.)
    P.shape(T(lo),RU);P.line(T([(20,58),(104,64),(200,82),(280,104)] if k else [(20,60),(100,58),(190,64),(280,62)]),P.w*.8,(.2,.3),RUL)
    H=P.shape(T(up),EN,line=False);P.clip(H,lambda:P.fill(T([(-60,-16),(60,-14),(150,-22),(240,-36),(340,-44 if k else -74,0),(340,60,0),(-60,60,0)]),END));P.stroke(P.pts(T(up),True),P.w,True)
    for Z in ([(196,-62),(232,-46),(262,-36)],[(176,-44),(212,-32),(236,-20)],[(-8,-72),(14,-58),(18,-36)],[(110,-84),(150,-76),(186,-78)]): P.line(T([(v[0],v[1]-(0 if k else 12)) for v in Z]),P.w*.9,(.35,.45))
    P.shape(ell(hx,hy+10,24,21),GUL,P.w*.9);P.line([(hx-9,hy+4),(hx+9,hy+16)],P.w*.9,(0,0))
    # lamps drag behind on long stalks, wide open, looking ahead
    p={**VB,'lid':(0,0),'look':(.9,.1),'pup':.55}
    for i,(bx,ex,ey,r) in ((1,(128,70,-196,34)),(0,(66,-8,-184,44))):
        e_=T([(ex+(0 if k else -14),ey+(0 if k else 12))])[0];b_=T([(bx,-92 if k else -96)])[0];P.tube([b_,((b_[0]*2+e_[0])/3-8,(b_[1]*2+e_[1])/3+6),e_],(26,15,20),GU)
        P.shape(ell(e_[0],e_[1],(r+8)*1.22,r+6,a=.16),GUL,P.w);Z=P.shape(ell(e_[0],e_[1],r*1.24,r-1,a=.16),LA,P.w*.85);P.clip(Z,lambda:P.fill(ell(e_[0]+r*.78,e_[1]+5,r*.20,r*.34),INK))
    # air
    for i,(u,dy,l) in enumerate(((.30,-104,.16),(.52,-92,.20),(.70,-70,.16),(.36,92,.18),(.62,74,.22),(.80,120,.14))): v=u+(.02 if k else -.02);P.line([(M(v),yy(u)+dy),(M(v+l),yy(u+l)+dy*.96)],P.w*.8,(.45,.45),'#F3EBD6')
    c.restore()
HEADS.update({'34':head34,'low':headlow})
if __name__=='__main__':
    F=[]
    def cell(fn,q,x=690,y=640,a=0.,s=2.35):
        fr=Frame('#8A6A4C');c=fr.c;c.save();c.translate(x,y);c.scale(s,s);fn(Pen(c,6./s,None,1),{**VB,**q},0,0,a);c.restore();F.append(fr.arr())
    cell(head34,dict(jaw=.05,look=(.3,.3)));cell(head34,dict(jaw=.75,look=(.5,.5),snarl=1.),a=.12);cell(head34,dict(jaw=1.15,look=(.7,.1),snarl=1.,lid=(.2,.2)),a=-.08,y=600,s=2.1)
    cell(headlow,dict(jaw=.10,look=(.4,.85)),a=.18);cell(headlow,dict(jaw=.55,look=(.5,.8),snarl=1.),a=.34,y=560);cell(head34,dict(jaw=.35,dizzy=1.,lid=(0,0)),a=.2)
    for t in (0,1):
        fr=Frame('#5E7F78');yanked(fr.c,40,1860,800,1.35,t,6.);F.append(fr.arr())
    F.append(np.full_like(F[0],110));sheet(F,sys.argv[1] if len(sys.argv)>1 else 'heads.png',3,860)
