"""places.py: the harbour town at night. Roof A (ridge along x from -7 to 7, y=0 is the plank walk on top), an alley of four metres, roof B (11 to 23), the bell tower (x 27).
Light: one moon, behind the roofs to the right. What faces it is lit, everything else is dark: two tones."""
from cast import *
SKY,SKY2,SKY3='#17606B','#1F7C80','#114752';MOON,MOON2='#FFF0B4','#EFD58C'
RF,RFD,RFL='#5A67C4','#272459','#3A3A80';WL,WLD='#4C9AA0','#18254A';CH,CHD='#C25A5E','#4F2145';WD,WDD='#8C6FA8','#352B60';AM,AMD='#FFC23A','#E8842A';SEA,SEAD='#0E3F4E','#0A2F3E'
LGT=nz(V(.42,.52,-.74));MD=nz(V(.40,.235,-1.))     # to the light; where the moon hangs
def night(I): I.rim=MOON
class Shade(Ink):
    """draws only the shadow somebody throws on a plane (point, normal)"""
    def __init__(s,c,cam,h,p=(0,0,0),n=(0,1,0),L=None,far=9.): super().__init__(c,cam,L=LGT if L is None else L);s.h=h;s.p0,s.n=V(p),nz(V(n));s.Ld=nz(V(LGT if L is None else L));s.far=far
    def solid(s,parts,*a,**k):
        for p in parts:
            P=p.P;t=((P-s.p0)@s.n);t=np.clip(t,0,s.far)
            if t.max()<=0: continue
            Q=P-s.Ld*(t/float(s.Ld@s.n))[:,None]
            if s.cam.v(Q)[:,2].min()<.1: continue
            s.c.drawPath(path(orient(hull(s.cam(Q)))),s.paint(s.h))
    def flat(s,*a,**k): pass
    poly2=line2=line3=flat
class NoC:   # something that swallows direct drawing
    def __getattr__(s,n): return lambda *a,**k:None
def shadow(I,draw,h,clip=None,p=(0,0,0),n=(0,1,0),L=None,far=9.):
    """draw(ink) once more, but only as a shadow in colour h, inside clip (points in space)"""
    c=I.c;c.save()
    for q in clip or ():
        g=I.cam.clip(V(q))
        if g is None: c.restore();return
        c.clipPath(path(g),True)
    class C2: pass
    s=Shade(c,I.cam,h,p,n,L,far);s.tint=I.tint;s.dead=1
    draw(s);c.restore()
def sky(I,moon=1.,stars=1,clouds=1,md=None,drift=0.,seed=3,msize=1.):
    cam=I.cam;c=I.c;c.drawPaint(I.paint(SKY));R=400.
    def far(az,el): a,e=rad(az),rad(el);return cam.pos+R*V(sin(a)*cos(e),sin(e),-cos(a)*cos(e))
    # wide slabs of lighter night at the bottom
    def band(L,h): q=cam.clip(np.array([far(a,e) for a,e in L]),near=2.);q is not None and I.poly2(q,h)
    for a0 in range(-180,180,30): band([(a0,-12),(a0+30.5,-12),(a0+30.5,9+3*((a0//30)%2)),(a0+14,12-2*((a0//30)%3)),(a0,9+3*(((a0-30)//30)%2))],SKY2)
    r=random.Random(seed)
    if stars:
        for _ in range(170):
            a,e=r.uniform(-180,180),r.uniform(12,80);p=far(a,e);w=r.choice((1.3,1.8,2.6,3.6))
            if cam.z(p)<20: continue
            x,y=cam.one(p);
            if -20<x<1940 and -20<y<1100: I.poly2(np.array([(x-w,y),(x,y-w*1.7),(x+w,y),(x,y+w*1.7)]),MOON if w>2 else '#8FC9BE')
    if moon:
        d=nz(V(md) if md is not None else MD);p=cam.pos+d*R
        if cam.z(p)>10:
            n=d;C=[ring(p,n,R*.150*moon*msize,20)];q=cam(C[0]);I.poly2(q,MOON);c.save();c.clipPath(path(q),True)
            u=nz(np.cross(n,V(0,1,0)));v=np.cross(u,n)
            for x,y,s_ in((-.32,.28,.26),(.28,-.20,.20),(-.10,-.48,.15),(.42,.40,.12)): I.poly2(cam(ring(p+(u*x+v*y)*R*.150*msize,n,R*.150*s_*msize,7)),MOON2)
            I.poly2(cam(np.array([p+(u*x+v*y)*R*.150*msize for x,y in((-1.1,-.2),(-.7,-.5),(-.55,-.85),(-.1,-1.2),(-1.2,-1.2))])),MOON2);c.restore()
    if clouds:
        for i,(a,e,w,h) in enumerate(((-62,17,34,5),(-20,29,26,4),(12,12.5,30,3.6),(47,22,30,5),(80,14,40,5),(130,18,36,5),(-120,20,40,6),(170,24,40,5),(28,40,22,4),(-45,48,30,5))):
            a+=drift*(1+.3*(i%3));L=[(a-w/2,e),(a-w*.30,e+h*.35),(a-w*.22,e+h*.95),(a-w*.02,e+h*.60),(a+w*.10,e+h*1.0),(a+w*.24,e+h*.42),(a+w*.5,e+h*.12),(a+w*.33,e-h*.12),(a+w*.05,e-h*.30),(a-w*.2,e-h*.10)];q=np.array([far(*z_) for z_ in L]);band(L,SKY3)
            if cam.v(q)[:,2].min()>5: I.line2(cam(q[:7]),I.lw*.55,'#4FA9A0',t=(.1,.1))
def tone(h,d): return mixc(h,SKY,d) if d else h
class Box:
    """a house: ridge along f. origin o (middle of the ridge walk), yaw, length L, width D, roof height rh, wall height wh, cap: half width of the walk"""
    def __init__(s,o,L,D,rh,wh,yaw=0.,cap=.26,win=0,det=1,seed=0,ch=(),fog=0.,over=.28,cr=None,cw=None):
        s.o,s.L,s.D,s.rh,s.wh,s.yaw,s.cap,s.det,s.seed,s.ch,s.fog,s.over,s.win=V(o),L,D,rh,wh,yaw,cap,det,seed,ch,fog,over,win;s.B=basis(yaw);s.cr=cr or (RF,RFD,RFL);s.cw=cw or (WL,WLD)
    def P(s,f,u,l): return s.o+s.B@V(f,u,l)
    def top(s): c=s.cap;return [s.P(-s.L/2,0,c),s.P(s.L/2,0,c),s.P(s.L/2,0,-c),s.P(-s.L/2,0,-c)]
    def slope(s,g): c,L,D=s.cap,s.L/2,s.D/2;return [s.P(-L,-.0,c*g),s.P(L,-.0,c*g),s.P(L,-s.rh,D*g),s.P(-L,-s.rh,D*g)]
    def draw(s,I,shadows=()):
        cam=I.cam;P=s.P;c,L,D,rh,wh=s.cap,s.L/2,s.D/2,s.rh,s.wh;lw=I.lw;fg=s.fog;T=lambda h:tone(h,fg);sees=lambda p,n:float((s.B@V(n))@(cam.pos-p))>0;lit=lambda n:float((s.B@V(n))@LGT)>0;rf,rfd,rfl=map(T,s.cr);wl,wld=map(T,s.cw);A=[];it=[];ds=np.sqrt(rh*rh+(D-c)**2);k=clamp(1-fg*1.1,.25,1.)
        sm_=D-s.over;w=[]
        hid=lambda q:abs(q[1])>s.cap and not sees(P(q[0],0,q[1]),(0,(D-c)/ds,rh/ds*(1 if q[1]>0 else -1)))
        for q in sorted((q for q in s.ch if hid(q)),key=lambda q:-cam.z(P(q[0],0,q[1]))): s.chimney(I,q,lw*k,T)   # those on the other side stand behind the roof
        for n,q in(((1,0,0),[P(L-.2,-rh-wh,-sm_),P(L-.2,-rh-wh,sm_),P(L-.2,-rh+.0,sm_),P(L-.2,-.05,c*.8),P(L-.2,-.05,-c*.8),P(L-.2,-rh+.0,-sm_)]),((-1,0,0),[P(-L+.2,-rh-wh,-sm_),P(-L+.2,-rh-wh,sm_),P(-L+.2,-rh+.0,sm_),P(-L+.2,-.05,c*.8),P(-L+.2,-.05,-c*.8),P(-L+.2,-rh+.0,-sm_)]),((0,0,1),[P(-L+.2,-rh-wh,sm_),P(L-.2,-rh-wh,sm_),P(L-.2,-rh,sm_),P(-L+.2,-rh,sm_)]),((0,0,-1),[P(-L+.2,-rh-wh,-sm_),P(L-.2,-rh-wh,-sm_),P(L-.2,-rh,-sm_),P(-L+.2,-rh,-sm_)])):
            if sees(q[0],n): w.append((n,q,Part(np.array(q),wl if lit(n) else wld,None,flat=True)))
        w and I.solid([z_[2] for z_ in w],lw*k,rim=False,inner=.45)
        for n,q,_ in w: s.walls(I,n,q,lit(n),lw*k,T)
        rn=lambda g:(0,(D-c)/ds,rh/ds*g);R=[];lt=[]
        for g in(1,-1):
            if sees(P(0,-rh*.5,(c+D)/2*g),rn(g)): lt.append((g,lit(rn(g))));R.append(Part(np.array(s.slope(g)),rf if lit(rn(g)) else rfd,None,flat=True))
        # edges of the roof have a thickness
        for e in(1,-1):
            if sees(P(L*e,0,0),(e,0,0)):
                for g in(1,-1): R.append(Part(np.array([P(L*e,0,c*g),P(L*e,-rh,D*g),P(L*e,-rh-.13,D*g),P(L*e,-.15,c*g)]),T(WD) if lit((e,0,0)) else T(WDD),None,flat=True))
                R.append(Part(np.array([P(L*e,0,c),P(L*e,0,-c),P(L*e,-.15,-c),P(L*e,-.15,c)]),T(WD) if lit((e,0,0)) else T(WDD),None,flat=True))
        for g in(1,-1):
            if sees(P(0,-rh,D*g),(0,0,g)) and cam.pos[1]<P(0,-rh,0)[1]+30: R.append(Part(np.array([P(-L,-rh,D*g),P(L,-rh,D*g),P(L,-rh-.13,D*g),P(-L,-rh-.13,D*g)]),T(WD) if lit((0,0,g)) else T(WDD),None,flat=True))
        if sees(P(0,0,0),(0,1,0)): R.append(Part(np.array(s.top()),T(WD),None,flat=True))
        R and I.solid(R,lw*k,rim=False,inner=.5)
        for g,l_ in lt: s.tiles(I,g,l_,lw*k,T,rf,rfd,rfl)
        if sees(P(0,0,0),(0,1,0)) and s.det:
            for i in range(int(s.L/1.6)+1): f=-L+i*1.6+.5;f<L and I.line3([P(f,0,c),P(f+.02,0,-c)],lw*.5*k,t=(.7,.5))
        # the moon on the ridge: a hard bright line
        I.line3([P(-L,0,-c),P(L,0,-c)],lw*.9*k,T(MOON),t=(.6,.6)) if sees(P(0,0,0),(0,1,0)) else None
        for d in shadows: d(I)
        for q in sorted((q for q in s.ch if not hid(q)),key=lambda q:-cam.z(P(q[0],0,q[1]))): s.chimney(I,q,lw*k,T)
    def tiles(s,I,g,l_,lw,T,rf,rfd,rfl):
        if s.det<=0: return
        r=random.Random(s.seed*7+g);c,L,D,rh=s.cap,s.L/2,s.D/2,s.rh;pt=lambda f,v:s.P(f,-rh*v,(c+(D-c)*v)*g);dz=np.hypot(rh,D-c);st=(.42 if s.det>1 else .8)/dz;mk=mixc(rf,rfd,.45) if l_ else rfl;w=.38 if s.det>1 else .8;v=st;i=0
        # patches of tiles that catch some light, in the drawing's second tone
        for _ in range(int(s.L*(1.2 if s.det>1 else .5))):
            f,v0=r.uniform(-L,L-w*4),st*r.randrange(0,max(1,int(1/st)-1));n=r.randrange(2,5);I.flat([pt(f,v0),pt(f+w*n,v0),pt(f+w*n,v0+st),pt(f+w*(n-1),v0+st),pt(f+w*(n-1),v0+st*1.0),pt(f+w,v0+st)],mk)
        while v<.99:
            f=-L
            while f<L:
                n=r.randrange(5,16)*w
                if r.random()<.80: I.line3([pt(f,v),pt(min(L,f+n),v)],lw*.62,t=(.25,.1),pk=r.uniform(.2,.6))
                f+=n+r.uniform(0,2)*w
            if s.det>1:
                for _ in range(int(s.L*1.5)): f=r.uniform(-L,L);I.line3([pt(f,v-st*.96),pt(f+.01,v-st*.1)],lw*.5,t=(.8,.2))
            v+=st;i+=1
    def walls(s,I,n,q,l_,lw,T):
        r=random.Random(s.seed*13+int(n[0]*3+n[2]*5));a,b=V(q[0]),V(q[1]);W_=ln(b-a);x=(b-a)/W_;y=V(0,1,0);h=s.wh;at=lambda u,v:a+x*u+y*v
        # a hard shadow under the eaves
        I.flat([at(0,h),at(W_,h),at(W_,h-.45),at(0,h-.62)],T(INK) if not l_ else T(WLD))
        if s.win<=0: return
        nx=max(1,int(W_/2.6));ny=max(1,int(h/2.9))
        for i in range(nx):
            for j in range(ny):
                u=(i+.5)*W_/nx;v=h-1.0-2.9*j-1.25
                if v<.3 or r.random()>s.win: continue
                on=r.random()<.45;ww,hh=.42,.72;F=T(AM) if on else (T('#0F1A36') if not l_ else T('#1F4E63'));I.flat([at(u-ww-.12,v-hh-.12),at(u+ww+.12,v-hh-.12),at(u+ww+.12,v+hh+.12),at(u-ww-.12,v+hh+.12)],T(INK));I.flat([at(u-ww,v-hh),at(u+ww,v-hh),at(u+ww,v+hh),at(u-ww,v+hh)],F)
                on and I.flat([at(u-ww,v-hh),at(u+ww,v-hh),at(u+ww,v-hh*.2),at(u-ww,v-hh*.75)],T(AMD));I.line3([at(u,v-hh),at(u,v+hh)],lw*.7,T(INK),t=(1,1));I.line3([at(u-ww,v+.1),at(u+ww,v+.1)],lw*.7,T(INK),t=(1,1))
                if r.random()<.6:
                    for g in(1,-1): sh=[at(u+g*(ww+.12),v-hh-.05),at(u+g*(ww+.52),v-hh-.05),at(u+g*(ww+.52),v+hh+.05),at(u+g*(ww+.12),v+hh+.05)];I.flat(sh,T(WDD) if not l_ else T(WD));I.line3([sh[0],sh[1],sh[2],sh[3],sh[0]],lw*.5,T(INK),t=(1,1))
    def chimney(s,I,q,lw,T):
        """(f, l, height, size[, pots])"""
        f,l,h,sz=q[:4];pots=q[4] if len(q)>4 else 1;o=s.P(f,0,l);B=s.B;lo=-.0-max(0,abs(l)+sz-s.cap)*s.rh/max(.01,(s.D/2-s.cap))-.15
        bx=lambda a,b,w,d,c1,c2:solidbox(I,o,B,(-w,w),(a,b),(-d,d),c1,c2,lw)
        bx(lo,h,sz*.5,sz*.5,T(CH),T(CHD));r=random.Random(int(f*10)+s.seed)
        for n_,e1,e2 in(((0,0,1),1,0),((0,0,-1),1,0),((1,0,0),0,1),((-1,0,0),0,1)):
            nn=B@V(n_)
            if float(nn@(I.cam.pos-(o+nn*sz*.5)))<=0: continue
            l_=float(nn@LGT)>0
            for _ in range(int(9*h)): u,v=r.uniform(-.42,.30)*sz,r.uniform(lo*.0+.05,h-.1);p=o+nn*sz*.503+B@V(e1*u,v,e2*u);I.flat([p,p+B@V(e1*.16*sz,0,e2*.16*sz),p+B@V(e1*.16*sz,.075,e2*.16*sz),p+B@V(0,.075,0)],T(mixc(CHD,INK,.45)) if l_ else T(mixc(CHD,CH,.35)))
        bx(h,h+.14,sz*.62,sz*.62,T(CH),T(CHD))
        for i in range(pots): p=o+B@V((i-(pots-1)/2)*sz*.62,h+.14,0);pot(I,p,.26*min(1,sz),lw,T)
def solidbox(I,o,B,X,Y,Z,c1,c2,lw=None,inner=.6,rim=False,L=None):
    L=LGT if L is None else L;P=lambda a,b,c_:o+B@V(a,b,c_);F=[]
    for n,q in(((1,0,0),[(1,0,0),(1,0,1),(1,1,1),(1,1,0)]),((-1,0,0),[(0,0,0),(0,0,1),(0,1,1),(0,1,0)]),((0,0,1),[(0,0,1),(1,0,1),(1,1,1),(0,1,1)]),((0,0,-1),[(0,0,0),(1,0,0),(1,1,0),(0,1,0)]),((0,1,0),[(0,1,0),(1,1,0),(1,1,1),(0,1,1)]),((0,-1,0),[(0,0,0),(1,0,0),(1,0,1),(0,0,1)])):
        Q=np.array([P(X[a],Y[b],Z[c_]) for a,b,c_ in q]);nn=B@V(n)
        if float(nn@(I.cam.pos-Q[0]))>0: F.append(Part(Q,c1 if float(nn@L)>.05 else c2,None,flat=True))
    F and I.solid(F,lw,rim=rim,inner=inner)
def pot(I,p,r,lw,T=lambda h:h,up=(0,1,0),h=None,c=(OR,ORD),mouth=True):
    u=nz(V(up));h=h or r*2.1;I.solid([limb(p,p+u*h*.82,r*.80,r*.62,T(c[0]),T(c[1]),n=8),limb(p+u*h*.76,p+u*h,r*.84,r*.84,T(c[0]),T(c[1]),n=8)],lw)
    if mouth and float(u@(I.cam.pos-(p+u*h)))>0: I.flat(ring(p+u*h,u,r*.62,8),T(INK))
def tower(I,o,fog=0.,bell=None,front=True,lw=None):
    """square, four openings; o: middle of the belfry floor. bell: swing in degrees"""
    lw=lw or I.lw;T=lambda h:tone(h,fog);B=basis(0);W_=2.3;H_=4.2
    solidbox(I,o,B,(-W_,W_),(-26,-.35),(-W_,W_),T(WL),T(WLD),lw)
    for z_ in(W_+.01,):
        for y,s_ in((-5,1),(-10,.9)): a=o+V(-.0,y,z_);I.flat([a+V(-.35,-1,0),a+V(.35,-1,0),a+V(.35,.6,0),a+V(0,1.05,0),a+V(-.35,.6,0)],T(INK));I.flat([a+V(-.22,-.85,0),a+V(.22,-.85,0),a+V(.22,.5,0),a+V(0,.85,0),a+V(-.22,.5,0)],T(AM) if y==-5 else T('#0F1A36'))
    solidbox(I,o,B,(-W_-.35,W_+.35),(-.35,0),(-W_-.35,W_+.35),T(WD),T(WDD),lw)
    pil=[(x,z_) for x in(-1,1) for z_ in(-1,1)];pil.sort(key=lambda p:-I.cam.z(o+V(p[0]*W_,2,p[1]*W_)));mid=[p for p in pil[:2]];
    def pl(p): solidbox(I,o+V(p[0]*(W_-.28),0,p[1]*(W_-.28)),B,(-.28,.28),(0,H_),(-.28,.28),T(WL),T(WLD),lw)
    [pl(p) for p in pil[:2]];bell is not None and bellp(I,o+V(0,H_,0),bell,lw,T)
    if front: tower_front(I,o,fog,lw,pil)
def tower_front(I,o,fog=0.,lw=None,pil=None):
    lw=lw or I.lw;T=lambda h:tone(h,fog);B=basis(0);W_=2.3;H_=4.2
    if pil is None: pil=[(x,z_) for x in(-1,1) for z_ in(-1,1)];pil.sort(key=lambda p:-I.cam.z(o+V(p[0]*W_,2,p[1]*W_)))
    [solidbox(I,o+V(p[0]*(W_-.28),0,p[1]*(W_-.28)),B,(-.28,.28),(0,H_),(-.28,.28),T(WL),T(WLD),lw) for p in pil[2:]]
    solidbox(I,o,B,(-W_-.3,W_+.3),(H_,H_+.5),(-W_-.3,W_+.3),T(WD),T(WDD),lw);a=o+V(0,H_+.5,0);tip=a+V(0,4.6,0);F=[]
    for n,x,y in((V(1,0,0),V(0,0,1),0),(V(-1,0,0),V(0,0,1),0),(V(0,0,1),V(1,0,0),0),(V(0,0,-1),V(1,0,0),0)):
        Q=np.array([a+n*(W_+.4)+x*(W_+.4),a+n*(W_+.4)-x*(W_+.4),tip]);nn=nz(n*4.6+V(0,W_,0))
        if float(nn@(I.cam.pos-Q[0]))>0: F.append(Part(Q,T(RF) if float(nn@LGT)>0 else T(RFD),None,flat=True))
    F and I.solid(F,lw,rim=False)
def bellp(I,top,swing,lw,T=lambda h:h,s=1.,sq=1.):
    a=rad(swing);d=V(sin(a),-cos(a),0);x=V(cos(a),sin(a),0);z_=V(0,0,1)
    def rg(t,r): return ring(top+d*t*s,d,r*s,12)
    I.solid([limb(top-d*.05,top+d*.5*s,.07*s,.07*s,T(WDD),T(INK))],lw*.7,rim=False)
    I.solid([limb(top+d*1.95*s,top+d*2.35*s,.10*s,.13*s,T(BRD),T(INK),n=8)],lw*.8,rim=False)
    P=[Part(np.vstack([rg(.45,.30),rg(.62,.55*sq)]),T(BR),T(BRD),1.1*s,j=[(top+d*.62*s,.6*s)]),Part(np.vstack([rg(.60,.55*sq),rg(1.45,.72*sq)]),T(BR),T(BRD),1.4*s,j=[(top+d*1.45*s,.74*s),(top+d*.62*s,.6*s)]),Part(np.vstack([rg(1.45,.72*sq),rg(1.95,1.06*sq),rg(2.07,1.06*sq)]),T(BR),T(BRD),1.8*s,j=[(top+d*1.45*s,.74*s)])];I.solid(P,lw)
    if float(d@(I.cam.pos-(top+d*2.07*s)))>0: I.flat(ring(top+d*2.07*s,d,.92*s*sq,12),T(INK))
def wire(P,Q,sag,n=9): P,Q=V(P),V(Q);u=np.linspace(0,1,n)[:,None];return P*(1-u)+Q*u-V(0,1,0)*sag*4*u*(1-u)
def cloth(I,W_,i0,i1,h,cl,cd,sway=0.,lw=None,cut=0):
    a,b=W_[i0],W_[i1];d=V(sway*.5,-h,sway);T=np.array([a,b,b+d*(1-.12*cut)+V(0,0,sway*.2),(a+b)/2+d*(.90 if cut else 1.),a+d]);I.solid([Part(T,cl,cd,.3,flat=True,amt=1.)],lw or I.lw*.8)
_far=None
def town(I,near=True,only=None,fog0=.30,cull=True):
    """everything behind the two roofs, back to front"""
    global _far;cam=I.cam
    if _far is None:
        r=random.Random(11);_far=[]
        for zi in range(9):
            zz=-15-zi*9.5
            for xi in range(-8,18):
                if r.random()<.10: continue
                x=xi*9.+r.uniform(-1.5,1.5)+(zi%2)*4;L=r.uniform(6,9.5);D=r.uniform(6,8);y=-2.8-zi*1.55+r.uniform(-1.6,1.9)-(max(0,abs(x-14)-40)*.05);rh=r.uniform(2.4,3.8);yw=r.choice((0,0,90,90,12,-14,78));fg=min(.86,.24+zi*.085)
                _far.append(Box((x,y,zz+r.uniform(-1,1)),L,D,rh,14,yw,cap=.12,win=.62 if zi<5 else .35,det=1 if zi<3 else 0,seed=zi*40+xi,ch=[(r.uniform(-L/2+.8,L/2-.8),r.uniform(-.6,.6),r.uniform(.9,1.8),.8,r.randrange(1,3))] if zi<6 else (),fog=round(fg*5)/5 if False else fg,cr=None if r.random()<.65 else (WD,WDD,mixc(WDD,WD,.35)),cw=None if r.random()<.6 else (CH,CHD)))
    # the sea, with the moon on it
    y=-17.;sp=[V(-400,y,-92),V(420,y,-92),V(420,y,-398),V(-400,y,-398)];q=cam.clip(np.array(sp));q is not None and I.poly2(q,SEA)
    mx=MD[0]/-MD[2]
    r=random.Random(5)
    for k in range(26): z_=-96-k*k*.42-k*2;w=(3+6*r.random())*(1+k*.10);x0=cam.pos[0]+(cam.pos[2]-z_)*mx+r.uniform(-5,5)*(1+k*.05);h=.35+k*.11;q=cam.clip(np.array([V(x0-w,y+.01,z_),V(x0-w*.2,y+.01,z_-h*2.2),V(x0+w,y+.01,z_),V(x0+w*.1,y+.01,z_+h*2.2)]));q is not None and I.poly2(q,MOON if k%3 else MOON2)
    for x,h in((-60,17),(-22,14),(18,20),(64,16),(96,19)):   # masts in the harbour
        b=V(x,y,-104);I.solid([Part(np.array([b+V(-7,0,0),b+V(6.5,0,0),b+V(8,2.3,0),b+V(-8,1.7,0)]),tone(WDD,.35),None,flat=True)],I.lw*.45,rim=False);I.line3([b+V(0,1,0),b+V(0,h,0)],I.lw*.9,tone(INK,.25),t=(1,.5));I.line3([b+V(-5,h*.55,0),b+V(5,h*.72,0)],I.lw*.6,tone(INK,.25),t=(.6,.6));I.line3([b+V(-7.5,1.7,0),b+V(0,h*.95,0),b+V(7.5,2.2,0)],I.lw*.35,tone(INK,.25),t=(1,1))
    H_=sorted(_far,key=lambda h:-cam.z(h.o))
    for h in H_:
        p=cam.v(h.o)[0]
        if p[2]<4: continue
        x=960+cam.k*p[0]/p[2];m=cam.k*9/p[2]
        if x<-m or x>1920+m: continue
        if only and not only(h): continue
        lw=I.lw;I.lw=lw*clamp(22/p[2],.30,.85);h.draw(I);I.lw=lw
A=Box((0,0,0),14.,9.,3.6,16,0,win=.8,det=2,seed=1,ch=[(4.2,0,1.25,.86,0)]);B=Box((17,-.5,0),12.,9.4,3.6,16,0,win=.8,det=2,seed=5,ch=[(5.0,1.5,1.9,.8,2)]);TW=V(27.2,1.6,-1.2)
