def ell_(x,y,a,b,n=17,r=0.): c_,s_=math.cos(r),math.sin(r); return [(x+math.cos(q)*a*c_-math.sin(q)*b*s_,y+math.cos(q)*a*s_+math.sin(q)*b*c_) for q in np.linspace(0,6.283,n)[:-1]]
def meatb(fx,p,r,g=0): x,y=p; fx.poly(ell_(x,y,r+3,r+3),INK); fx.poly(ell_(x,y,r,r),'#9a5638'); a=g*.5; fx.blob([(x+math.cos(a+q)*r*(.98 if abs(q)<1.3 else .55),y+math.sin(a+q)*r*(.98 if abs(q)<1.3 else .55)) for q in np.linspace(-1.5,1.5,8)]+[(x-math.cos(a)*r*.1,y-math.sin(a)*r*.1)],'#d8402c'); fx.poly(ell_(x-r*.3,y-r*.35,r*.22,r*.14),'#f0a070')
def creamb(fx,p,r,g=0): x,y=p; [fx.poly(ell_(x+dx*r,y+dy*r,q*r+3,q*r*.86+3),INK) for dx,dy,q in((0,.3,1.),(0,-.35,.72),(.05,-.95,.42))]; [ (fx.poly(ell_(x+dx*r,y+dy*r,q*r,q*r*.86),'#d8c0d0'),fx.poly(ell_(x+dx*r-r*.08,y+dy*r-r*.08,q*r*.88,q*r*.70),'#fdf4ea')) for dx,dy,q in((0,.3,1.),(0,-.35,.72),(.05,-.95,.42))]
def splat(fx,p,r,kind='m',seed=0,flat=1.,drip=0.):
    x,y=p; q=random.Random(seed); c={'m':('#b8402c','#d8583a'),'c':('#e0c8d4','#fdf4ea')}[kind]; R_=[q.uniform(.6,1.25) for _ in range(11)]; o=[(x+math.cos(i/11*6.283)*r*R_[i],y+math.sin(i/11*6.283)*r*R_[i]*flat) for i in range(11)]
    if r<2: return
    fx.blob([(a+(a-x)/r*4,b+(b-y)/r*4) for a,b in o],INK); [fx.blob(ell_(x+dx*r*.5,y+drip*r*l*.5,r*.11+3,r*.2+drip*r*l*.5+3),INK) for dx,l in((-.7,.8),(.1,1.2),(.8,.6)) if drip>.05]; fx.blob(o,c[0]); [fx.blob(ell_(x+dx*r*.5,y+drip*r*l*.5,r*.11,r*.2+drip*r*l*.5),c[0]) for dx,l in((-.7,.8),(.1,1.2),(.8,.6)) if drip>.05]; fx.blob([(x+(a-x)*.62-r*.06,y+(b-y)*.62-r*.06) for a,b in o],c[1])
RX=lambda g:keys(g,[(-9,-190),(0,-190),(30,130,'lin'),(60,-130,'lin'),(84,90,'lin')])
SHOTS9=[(6,-1,60,40,0),(12,1,80,-30,1),(18,-1,96,-80,2),(23,1,60,60,3),(28,-1,70,90,4),(33,1,110,-90,5),(38,-1,50,-20,6),(43,1,70,10,7),(48,-1,88,60,8),(53,1,60,-60,9),(58,-1,72,20,10),(63,1,90,70,11)]
@shot5('e1',84)
def e1_8(f):
    """over their heads"""
    g=f; g2=two(f); cam=Cam((0,168,420),(0,226,-300),54,roll=2*math.sin(f*.05)); im=bgk('e1',pair,Cam((0,168,420),(0,226,-300),54)); cam=Cam((0,168,420),(0,226,-300),54); fl=14
    def arm(sd): 
        k=min([abs(g-t0) for t0,s,_,_,_ in SHOTS9 if s==sd]+[9]); return max(0,1-k/7.)
    aA,aB=arm(-1),arm(1); A=dict(lean=8+14*aA,hd=(0,4+8*aA,0),Rh=(-22,30+46*(1-aA),6+44*aA),Lh=(18,30+30*aA,14),Rk='claw',Lk='claw',Rf=(0,.6,.6),face=dict(smile=-1.,brow=-1.8,over=1),slide=1.); B=dict(lean=4+12*aB,hd=(0,2+6*aB,0),Rh=(-20,38+34*(1-aB),6+42*aB),Lh=(18,38+20*aB,14),Rk='claw',Lk='claw',Rf=(0,.6,.6),face=dict(smile=-.8,brow=-1.4)); im=twoh(im,cam,A,B,LE(lw=4.2),lambda m:(spot(m,-1,lid=-1,out=10,x=12),scake(m,1,out=10,x=-12))); m=Mod(); rx=RX(g)
    duck=dict(che=(0,14,0),hea=(0,4,0),Rh=(-19,146,8),Lh=(19,146,8),Rk='open',Lk='open',Rf=(.8,.5,0),Lf=(-.8,.5,0)); dx=1 if (rx-RX(g-1))>=0 else -1; boy(place(dict(runc(g,12),**duck,face=dict(open=1.,mouth='schrei')),rx-30*dx,-40,62*dx),m); nina(m,place(dict(runc(g+5,12),**duck,face=dict(open=1.,mouth='schrei')),rx+34*dx,-70,62*dx)); im=show(im,m,cam,LE(ground=0.,lw=4.2)); fx=Fx(); fly=[]
    for t0,sd,h,dz,i in SHOTS9:
        a=V(sd*(HX-10),WY0+70,WZ); b=V(-sd*HX,WY0+20+h*.9,WZ+dz*1.2); t=(g-t0)/fl
        if t>=1: q=cam.pr(b)[0]; d=np.linalg.norm(b-cam.p); splat(fx,q,cam.F*26/d*min(1,.6+(t-1)*3),'m' if sd<0 else 'c',i,1.35,min(1.,(t-1)*.5)) if not(abs(b[2]-WZ)<70 and b[1]<WY1 and b[1]>WY0) else None
        elif t>=0: w0=a+(b-a)*t+V(0,52*4*t*(1-t),70*math.sin(t*3.14)); fly.append((w0,sd,i))
    for w0,sd,i in fly:
        q=cam.pr(w0)[0]; r_=cam.F*13/np.linalg.norm(w0-cam.p); (meatb if sd<0 else creamb)(fx,q,r_,g+i)
    return grade(lay(im,fx),shake(f,[t0+fl for t0,*_ in SHOTS9 if t0+fl<=f][-1],5,5,f) if f>=20 else (0,0))
def closeg(sd): return Cam((40*sd,262,-96),(330*sd,284 if sd<0 else 292,-100),24,roll=0)
@shot5('e2',64)
def e2_8(f):
    """she has been hit by a cake"""
    g=two(f); cam=closeg(-1); im=bgk('e2',pair,cam); hit=12; wp=keys(g,[(28,0.),(33,1.,'io')]) if g>=28 else 0; A=dict(lean=6,hd=keys(g,[(0,(0,0,0)),(hit,(0,0,0)),(hit+2,(0,-22,0),'snap'),(hit+10,(0,0,0),'io'),(40,(0,0,0)),(46,(0,12,0),'io')]),Rh=(-22,30,16) if g<24 else keys(g,[(24,(-22,30,16)),(28,(-18,52,26),'io'),(36,(-18,52,26)),(42,(-26,30,18),'io')]),Rf=(.5,.8,0),Lf=(-.5,.8,0),Rk='open',Lk='open',Lh=(22,30,16) if g<24 else keys(g,[(24,(22,30,16)),(28,(18,52,26),'io'),(36,(18,52,26)),(42,(26,30,18),'io')]),face=dict(smile=-1.,brow=-1.6,lens=1)); fr=lambda m:spot(m,-1,lid=-1,out=8,x=26)
    im=twoh(im,cam,A,None,LE(lw=5.6),fr); fx=Fx(); hc=cam.pr(atw(-1,(0,67,14)))[0]
    if hit-5<=g<hit: t=(g-hit+5)/5.; creamb(fx,(hc[0]+(1-t)*200,hc[1]-(1-t)*160),70+190*(1-t)**2,g)
    if g>=hit:
        k=E_('out',(g-hit)/3.); w=4*math.sin(g*.8)*max(0,1-(g-hit)/14.); fx.a[:]=0 if 0 else fx.a; splat(fx,(hc[0]+w,hc[1]),190*k,'c',5,1.02,min(1.2,(g-hit)*.03)); 
        if wp>0:
            for s in(-1,1): c=(hc[0]+s*62,hc[1]-14); fx.poly(ell_(c[0],c[1],56*wp+4,50*wp+4),INK); fx.poly(ell_(c[0],c[1],56*wp,50*wp),'#c8dcf0'); fx.poly(ell_(c[0]-14*wp,c[1]-14*wp,16*wp,9*wp,r=-.6),'#ffffff')
            if g>=44: [fx.poly([(hc[0]+s*20,hc[1]-46),(hc[0]+s*66,hc[1]-84),(hc[0]+s*122,hc[1]-78),(hc[0]+s*68,hc[1]-66)],'#8a7f9c') for s in(-1,1)] if 0 else None; (glint(fx,(hc[0]-76,hc[1]-30),70*(1-abs(g-49)/6.)) if 44<=g<54 else None)
    im=lay(im,fx)
    return grade(im,shake(f,hit,12,10,1))
@shot5('e3',64)
def e3_8(f):
    """and she by a plate of spaghetti"""
    g=two(f); cam=closeg(1); im=bgk('e3',pair,cam); hit=12; bl=keys(g,[(36,0.),(40,1.,'snap'),(44,1.),(52,0.,'io')]) if g>=36 else 0; B=dict(lean=2,hd=keys(g,[(0,(0,0,0)),(hit,(0,0,0)),(hit+2,(0,16,0),'snap'),(hit+12,(0,0,0),'io'),(56,(0,-4,0))]),Rh=(-20,30,16),Lh=(20,30,16),face=dict(lens=1,smile=-.6,brow=0 if g<40 else 1.,mouth='o' if 36<=g<48 else None))
    im=twoh(im,cam,None,B,LE(lw=5.6),lambda m:scake(m,1,out=8,x=-30)); fx=Fx(); hc=cam.pr(atw(1,(0,62,12)))[0]
    if hit-5<=g<hit: t=(g-hit+5)/5.; meatb(fx,(hc[0]-(1-t)*240,hc[1]-150-(1-t)*160),60+150*(1-t)**2,g)
    if g>=hit:
        dr=min(1,(g-hit)/6.); r=random.Random(4); sw=8*math.sin(g*.5)*max(.2,1-(g-hit)/26.)
        for i in range(17):
            x0=hc[0]-150+i*19+r.uniform(-6,6); y0=hc[1]-170-60*math.sin(i/16*3.14)+r.uniform(-14,14); L_=(150+r.uniform(0,150))*dr; mid=i==9; t=np.linspace(0,1,14); up_=bl if mid else 0; X=x0+sw*t+10*np.sin(t*6+i)+ (0 if not mid else -40*up_*t); Y=y0+L_*t*(1-up_*1.35)+(-60*up_*np.sin(t*3.14)); q=np.stack([X,Y],1); fx.ink(q,8.5,INK); fx.ink(q,5.4,'#f2cc78' if i%3 else '#e8b058')
        splat(fx,(hc[0]+sw*.3,hc[1]-226),104*dr,'m',3,.52); meatb(fx,(hc[0]+34+sw*.4,hc[1]-262),40,4)
        fx.poly(ell_(hc[0]-46,hc[1]-272,30,11,r=-.5),'#2c6040'); fx.poly(ell_(hc[0]-46,hc[1]-272,26,8,r=-.5),'#5fa648')
    return grade(lay(im,fx),shake(f,hit,12,10,1))
# ---------------------------------------------------------------- popcorn
PCS=[]
def pcs():
    if PCS: return PCS
    for k in range(7):
        r=random.Random(k*7+1); fx=Fx(); n=r.choice((4,5,5)); L_=[(400+math.cos(i/n*6.283+k)*104*r.uniform(.8,1.2),400+math.sin(i/n*6.283+k)*96*r.uniform(.8,1.2),r.uniform(84,124)) for i in range(n)]+[(400,400,108)]
        for x,y,q in L_: fx.poly(ell_(x,y,q+17,q+17,33),INK)
        for x,y,q in L_: fx.poly(ell_(x,y,q,q,33),'#dcb488')
        for x,y,q in L_: fx.poly(ell_(x-q*.12,y-q*.16,q*.86,q*.82,33),'#fff4d6')
        for x,y,q in L_[:-1]: t=np.linspace(-.9,.9,9)+math.atan2(400-y,400-x); fx.ink(np.stack([x+np.cos(t)*q*.86,y+np.sin(t)*q*.86],1),np.sin(np.linspace(0,3.14,9))*10+.8,'#b88a5c')
        fx.poly(ell_(412,412,36,26,r=k),'#c8803a'); fx.poly(ell_(408,406,22,14,r=k),'#f2c050'); PCS.append(skia.Image.fromarray(fx.a[120:680,120:680].copy(),colorType=skia.kRGBA_8888_ColorType))
    return PCS
def popc(fx,x,y,r,a=0.,i=0,dark=0.):
    if r<1.2 or not(-r*2<x<W+r*2 and -r*2<y<H+r*2): return
    im=pcs()[i%7]; c=fx.c; c.save(); c.translate(float(x),float(y)); c.rotate(float(a)); s=r/210.; c.scale(s,s); p=skia.Paint(AntiAlias=True); 
    if dark>.01: p.setColorFilter(skia.ColorFilters.Blend(skia.Color(58,34,84,int(255*dark)),skia.BlendMode.kSrcATop))
    c.drawImage(im,-280,-280,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),p); c.restore()
def pfield(fx,cam,L,zz=(-900,250),xx=(-HX,HX),step=30.,g=0,r0=11.,bump=7.,near=60,zmax=None,fill='#e8c698'):
    """a sea of it, level L"""
    zs=np.arange(zz[0],zz[1],step); q=[V(xx[0],L-6,zz[0]),V(xx[1],L-6,zz[0]),V(xx[1],L-6,zz[1]),V(xx[0],L-6,zz[1])]
    for z in zs:
        r=random.Random(int(z)); 
        for x in np.arange(xx[0],xx[1]+1,step*.86):
            jx,jz,h=r.uniform(-.4,.4)*step,r.uniform(-.4,.4)*step,r.uniform(-1,1)*bump; P0=V(x+jx,L+h,z+jz); d=(P0-cam.p)@cam.f
            if d<near: continue
            s=cam.pr(P0)[0]; k=cam.F/d; popc(fx,s[0],s[1],r0*k*r.uniform(.9,1.3)*(step/22.),r.uniform(0,360),r.randrange(7),dark=min(.5,max(0,(d-300)/2600.))+ .10*r.random())
MANF=lambda f: dict(tin=0,face=f)
@shot5('e4',150)
def e4_8(f):
    """under the only umbrella in the street"""
    g=two(f); cam=Cam((-16,92,236),(-14,96,-60),46,roll=0) if f<92 else Cam((0,82,166),(0,80,-10),40,roll=0); im=bgk('e4a' if f<92 else 'e4b',pair,cam) if 1 else 0; m=Mod(); hitu=[(6,-52,0),(16,20,1),(26,-90,0),(36,-10,1),(46,34,0),(58,-60,1),(70,0,0)]; bob=sum(4*math.exp(-(f-t)/3.)*(f>=t) for t,_,_ in hitu); R0=lambda t:max(0,1-abs(g-t)/3.)
    if f<92:
        hotcart(m,(0,0,-60),0,'cart',.6*math.sin(f*1.7)*min(1,bob)); jump=sum(R0(t+1) for t,_,_ in hitu)*3
        lk=keys(g,[(0,0),(60,0),(66,1,'io')]) if g>=60 else 0; corn=g>=30; cy=keys(g,[(30,0),(36,1,'back')]) if g>=30 else 0; fm=keys(g,[(0,dict(open=.4,mouth='welle',brow=(1.4,.2))),(30,dict(open=.4,mouth='welle',brow=(1.4,.2))),(36,dict(open=.9,mouth='grins',brow=(1.2,.4)),'snap'),(50,dict(open=1.,mouth='o',brow=(1.4,1.4),look=(0,.6)),'snap'),(76,dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(0,.4)),'io')])
        p=dict(root=(0,74-jump,0),che=(0,8-6*cy,0),hea=(0,6-10*cy,0),Rh=(-18,96,30),Lh=tuple(V(18,96,30)*(1-cy)+V(16,120,40)*cy),Rf=(.4,.3,.8),Lf=(0,1,.1),Rk='claw',Lk='fist',tin=0,face=fm); boy(place(p,10,-112,0),m,'m',MAN); cb=V(10+16,136,-72)
        if corn: cob(m,V(10,0,-112)+V(p['Lh'])+V(0,6,2),.9,g>=46,g>=56)
        crouch=dict(root=(0,34-jump*.6,0),pel=(0,10,0),che=(0,20-14*lk,0),Ra=(-12,9,4),La=(12,9,-8),Rkn=(-.6,.4,1),Lkn=(.6,.4,1)); hl=lambda s:(s*(8-4*lk),(16+8*R0(1)) *(1-lk)-22*lk,s*6*(1-lk)); fk=lambda e:dict(open=1.,mouth='flat' if g<66 else 'o',brow=(1.2,1.2),look=(e*lk*.5,lk*1.)) if g<60 or 1 else 0
        boy(place(dict(crouch,hea=hl(1),Rh=(-14,64+26*(1-lk),24),Lh=(14,64+26*(1-lk),24),Rk='open',Lk='open',Rf=(.5,.8,0),Lf=(-.5,.8,0),tin=0,face=fk(1)),-56,8,20),m); nina(m,place(dict(crouch,hea=hl(-1),Rh=(-14,64+26*(1-lk),24),Lh=(14,64+26*(1-lk),24),Rk='open',Lk='open',Rf=(.5,.8,0),Lf=(-.5,.8,0),face=fk(-1)),58,8,-20))
        im=show(im,m,cam,LE(ground=0.,lw=4.8)); fx=Fx()
        for t0,x,k in hitu:
            P1=V(-30+x*.6,186-abs(x*.2),-34); q=cam.pr(P1)[0]
            if t0-5<=f<t0: t=(f-t0+5)/5.; (creamb if k else meatb)(fx,(q[0]+(1-t)*(260 if k else -260),q[1]-(1-t)*260),44,f)
            elif f>=t0: splat(fx,q,64*E_('out',(f-t0+1)/4.),'c' if k else 'm',t0,.55,min(1.4,(f-t0)*.03))
        cq=cam.pr(V(26,140,-70))[0]
        if 40<=g<52: r=random.Random(2); [fx.poly(ell_(cq[0]-60*(1-t)*3+r.uniform(-16,16)+(1-t)*-90,cq[1]-220*(1-t)+r.uniform(-20,16),3.4,3.4,7),'#ffffff') for i in range(40) for t in [min(1.2,max(0,(g-40-i*.12)/6.))] if t<1.1]
        if 50<=g<56: t=(g-50)/6.; q=(cq[0]+(1-t)*240,cq[1]-(1-t)*260); fx.blob(ell_(q[0],q[1],25,21),INK); fx.blob(ell_(q[0],q[1],22,18),'#c8782c'); fx.poly(ell_(q[0]-6,q[1]-6,7,4),'#ffd890')
        r=random.Random(5)
        for i in range(9):                                   # what misses
            t0=r.uniform(0,88); t=(f-t0)/9.; s=r.choice((-1,1)); x=W/2+s*r.uniform(620,900)
            if 0<=t<1: (creamb if i%2 else meatb)(fx,(x+s*60*t,H*1.05*t*t),38,f)
        return grade(lay(im,fx),shake(f,max([t for t,_,_ in hitu if t<=f]+[-99]),4,4,f))
    k=g-92; kk=f-92; m.box((0,24,-40),np.eye(3),(90,30,14),4,CARTR,'cart','b',None,0); tug=keys(k,[(0,0),(10,1,'io'),(14,-9,'snap'),(19,8,'snap'),(24,0,'io'),(30,0),(33,0)]) if k<34 else 0; sn=keys(k,[(30,0),(34,1,'snap')]) if k>=30 else 0; bt=keys(k,[(44,0),(50,1,'io')]) if k>=44 else 0
    fb=keys(k,[(0,dict(open=.8,mouth='smirk',brow=(0,.8),look=(.4,-1.))),(12,dict(open=.6,mouth='grit',brow=(-1.6,.4),look=(.4,-1.)),'snap'),(24,dict(open=.7,mouth='flat',brow=(-.8,.6),look=(1.,0)),'io'),(33,dict(open=1.,mouth='o',brow=(1.,1.2),look=(.3,-1.)),'snap'),(40,dict(open=.8,mouth='grins',brow=(.2,.8),look=(1.,0)),'snap'),(50,dict(eyes='zu',mouth='voll'),'snap')]); fn=keys(k,[(0,dict(open=.8,mouth='smirk',brow=(0,.8),look=(-.4,-1.))),(12,dict(open=.6,mouth='grit',brow=(-1.6,.4),look=(-.4,-1.)),'snap'),(24,dict(open=.7,mouth='flat',brow=(-.8,.6),look=(-1.,0)),'io'),(33,dict(open=1.,mouth='o',brow=(1.,1.2),look=(-.3,-1.)),'snap'),(40,dict(open=.8,mouth='grins',brow=(.2,.8),look=(-1.,0)),'snap'),(50,dict(eyes='zu',mouth='voll'),'snap')])
    c0=V(tug,66,22); hx9=lambda s:(1-bt)*V(s*(17+12*sn)+tug,64-4*sn,22)+bt*V(s*27,84,19); base=dict(root=(0,34,0),pel=(0,8,0),Ra=(-12,9,4),La=(12,9,-8),Rkn=(-.6,.4,1),Lkn=(.6,.4,1))
    hb,hn=hx9(-1),hx9(1); R1,R2=rot(26),rot(-26); loc=lambda R,x,v:tuple(R.T@(V(v)-V(x,0,-6))); hy=keys(k,[(0,0),(24,0),(28,22,'io'),(44,22),(50,4,'io')])
    boy(place(dict(base,che=(0,8,-tug*.6),hea=(hy,(10 if k<24 else 0)-4*(k>=50),0),Lh=loc(R1,-44,hb),Rh=(-18,44,26),Lk='fist',Lf=(.9,0,.3),Rk='relax',tin=0,face=fb),-44,-6,26),m); nina(m,place(dict(base,che=(0,8,-tug*.6),hea=(-hy,(10 if k<24 else 0)-4*(k>=50),0),Rh=loc(R2,44,hn),Lh=(18,44,26),Rk='fist',Rf=(-.9,0,.3),Lk='relax',face=fn),44,-6,-26))
    if k<31: cob(m,c0+V(0,2,2),1.05,1,1,axis=V(1,0,0))
    else:
        for s,h in((-1,hb),(1,hn)):
            if k<50: cob(m,h+V(-s*8,3,2),1.05,1,1,axis=V(-s*1.*(1-bt)+s*.95*bt,.25+.15*bt,-.35*bt),half=1,tag='cb%d'%s)
    im=show(im,m,cam,LE(ground=0.,lw=5.2)); fx=Fx()
    if 30<=k<35: c=cam.pr(V(0,68,24))[0]; star(fx,c[0],c[1],120,seed=3,cols=(('#ffe07a',1.),('#fffdf0',.6)))
    if 50<=k<54: [star(fx,*cam.pr(V(s*36,92,12))[0],90,seed=4,cols=(('#fff6c8',1.),)) for s in(-1,1)]
    return grade(lay(im,fx),shake(f,92+31,5,5,1) if f<136 else shake(f,142,5,5,1))
def cob(m,o,k=1.,salt=0,car=0,axis=None,half=0,tag='cob'):
    """one end white with salt, the other in caramel"""
    a=nz(V(.18,1,.05) if axis is None else axis); o=V(o); F=frame(a,(0,0,1)); L=(24 if half else 38)*k; r=6.0*k; s0,s1=(-.5,.5) if not half else(-.25,.75); rad=lambda t:r*(1-.10*t-.55*max(0,t-(s1-.30))**1.25*2.2)
    m.chain([o+a*L*t for t in np.linspace(s0,s1,9)],[rad((t-s0)*1.0+s0) for t in np.linspace(s0,s1,9)],POPY,tag,'c',None,0)
    for i in range(12): q=i/12*6.283; m.world([o+a*L*t+F@V(math.sin(q),0,math.cos(q))*(rad(t)+.12) for t in np.linspace(s0,s1-.06,12)],.42,1.2)
    for t in np.linspace(s0+.06,s1-.08,8 if half else 12): m.world([o+a*L*t+F@V(math.sin(q),0,math.cos(q))*(rad(t)+.12) for q in np.linspace(0,6.283,25)],.42,1.2)
    [m.chain([o+a*L*(s0-.04)+F@V(math.sin(q)*r*.5,0,math.cos(q)*r*.5),o+a*L*(s0+.10)+F@V(math.sin(q)*r*1.25,0,math.cos(q)*r*1.25),o+a*L*(s0+.24)+F@V(math.sin(q)*r*1.75,0,math.cos(q)*r*1.75)],[3.0*k,3.0*k,.5*k],HERB,tag+'l',i,None,0,1.,.6) for i,q in enumerate((0.7,2.3,3.9,5.5))]
    if car: g2=m.grp(); m.chain([o+a*L*t for t in(s1-.26,s1-.12,s1+.01)],[rad(s1-.26)+.9*k,rad(s1-.12)+1.0*k,rad(s1)+.8*k],CARAM,tag+'k','k',g2,0); [m.chain([o+a*L*(s1-.22)+F@V(math.sin(q)*r*.9,0,math.cos(q)*r*.9),o+a*L*(s1-.44)+F@V(math.sin(q)*r*1.04,0,math.cos(q)*r*1.04)],[1.9*k,1.4*k],CARAM,tag+'k','k',g2,1.6*k) for q in(.2,1.6,3.0,4.6)]
    if salt: m.chain([o+a*L*t for t in((s0+.18,s0+.34) if half else (s0+.16,s0+.34))],[r*1.09]*2,CRM,tag+'s','s',None,0)
@shot5('f1',72)
def f1_8(f):
    """oh. oh no"""
    g=two(f); cam=Cam((0,86,150-22*E_('io',f/60.)),(0,86,-10),40,roll=0); im=bgk('e4b',pair,Cam((0,82,166),(0,80,-10),40)); m=Mod(); m.box((0,24,-40),np.eye(3),(90,30,14),4,CARTR,'cart','b',None,0); fr=g>=20; tr_=(1 if g>=44 else 0)*math.sin(f*2.6)*(g-44)*.07; ch=0 if fr else 1.6*math.sin(g*1.0); pin=dict(open=1.,wide=1.2,pin=1,mouth='voll',brow=(1.8,1.8)); lk=keys(g,[(26,0),(30,1.,'snap'),(38,1.),(42,0.,'snap')]) if g>=26 else 0
    base=dict(root=(0,34,0),pel=(0,8,0),Ra=(-12,9,4),La=(12,9,-8),Rkn=(-.6,.4,1),Lkn=(.6,.4,1),Rh=(-18,46,28),Lh=(18,46,28),Rk='claw',Lk='claw'); f1=dict(eyes='froh',mouth='voll') if not fr else dict(pin,look=(lk*1.2,0)); f2=dict(eyes='froh',mouth='voll') if not fr else dict(pin,look=(-lk*1.2,0))
    boy(place(dict(base,che=(tr_*3,4,tr_*2),hea=(-10+26*lk+tr_*4,ch,tr_*4),tin=0,face=f1),-40,-6,14),m); nina(m,place(dict(base,che=(-tr_*3,4,-tr_*2),hea=(10-26*lk-tr_*4,ch,-tr_*4),face=f2),40,-6,-14)); im=show(im,m,cam,LE(ground=0.,lw=5.4)); fx=Fx(); r=random.Random(3)
    for i,(t0,x,y) in enumerate(((22,-52,130),(30,50,136),(36,-24,122),(41,26,124),(45,-64,112),(48,66,114),(51,-40,138),(53,40,142),(55,-14,112),(57,14,110),(59,-60,126),(60,60,128),(61,-30,130),(62,30,132))):
        if g>=t0: t=(g-t0)/5.; q=cam.pr(V(x*.92,y-25,4))[0]; r_=62*(1.35-.35*min(1,t))*min(1,.4+t*2); popc(fx,q[0]+(tr_*8 if g>44 else 0),q[1],r_,i*70,i); (ploing(fx,q[0],q[1],r_*1.2,7,6) if g-t0<4 else None)
    im=lay(im,fx); 
    if f>=64: im=cv2.addWeighted(im,1-(f-63)/9.,np.full_like(im,255),(f-63)/9.,0)
    return grade(im,(int(tr_*10),int(tr_*7)) if g>=44 else (0,0))
@shot5('f2',64)
def f2_8(f):
    """the whole street"""
    g=f; cam=Cam((0,430-40*E_('io',f/64.),360),(0,110,-160),56,roll=0); im=bgk('f2',pair,Cam((0,430,360),(0,110,-160),56)); cam=Cam((0,430,360),(0,110,-160),56); m=Mod(); up_=keys(g,[(0,0),(26,620,'out')]); 
    if g<20: i0=m.snap(); hotcart(m,(0,up_,-60),0,'cart',up_*.05)
    im=show(im,m,cam,LE(ground=0.,lw=4.4)) if m.P else im; fx=Fx(); r=random.Random(12); L_=[]
    for i in range(520):
        t0=r.uniform(0,34)*(i/520.)**.5; t=(g-t0)/24.; a=r.uniform(0,6.28); v=r.uniform(60,360); u=r.uniform(420,860)
        if t<0: continue
        y=60+u*t-620*t*t; x=math.cos(a)*v*t*1.1; z=-60+math.sin(a)*v*t*1.5; 
        if y<14: y=14+ (i%7)*3; tt=(u+math.sqrt(u*u+4*620*46))/(2*620); x=math.cos(a)*v*tt*1.1; z=-60+math.sin(a)*v*tt*1.5
        if abs(x)>HX-10: x=math.copysign(HX-10-(i%5)*6,x)
        P0=V(x,y,z); d=(P0-cam.p)@cam.f
        if d>30: L_.append((d,P0,i,t))
    for d,P0,i,t in sorted(L_,key=lambda q:-q[0]): q=cam.pr(P0)[0]; popc(fx,q[0],q[1],cam.F/d*15,i*47+t*400*(1 if P0[1]>60 else 0),i,dark=.06*(i%4))
    if g<10: c=cam.pr(V(0,60,-60))[0]; star(fx,c[0],c[1],900*(1-g/14.),seed=g//2,n=17,cols=(('#ffd45a',1.),('#fff6c8',.7),('#ffffff',.42)))
    return grade(lay(im,fx),shake(f,0,22,26,1))
@shot5('f3',72)
def f3_8(f):
    """up to the windows"""
    g=two(f); cam=Cam((0,318,452),(0,262,-300),52); im=bgk('f3',pair,cam); L=keys(g,[(0,10),(44,190,'io'),(60,208,'io'),(72,208)]); stop=g>=14; A=dict(lean=8 if stop else 14,hd=(0,keys(g,[(12,0),(20,24,'io'),(46,16),(56,4,'io')]),0),Rh=(-24,64 if g<30 else 64-20*E_('io',(g-30)/12.),16),Lh=(20,40,18),Rk='claw',Lk='claw',Rf=(0,1,.2),slide=1.,face=dict(over=1,smile=-.2,brow=1. if stop else -1.4)); B=dict(lean=4,hd=(0,keys(g,[(12,0),(20,24,'io'),(46,16),(56,4,'io')]),0),Rh=(-22,66 if g<30 else 66-20*E_('io',(g-30)/12.),14),Lh=(18,42,16),Rk='claw',Lk='claw',Rf=(0,1,.2),face=dict(lens=0,over=1,brow=1.2 if stop else -1.4,mouth='o' if stop else None))
    im=twoh(im,cam,A,B,LE(lw=4.4)); fx=Fx()
    if g<34: [ (meatb if sd<0 else creamb)(fx,cam.pr(atw(sd,(-24,76-18*max(0,(g-24)/8.)**2*1.,18)))[0],cam.F*13/540,2) for sd in(-1,1)]
    if L>0: pfield(fx,cam,L+5*math.sin(g*.5),(-1100,300),step=36.,g=g,r0=14.,bump=11+10*(1-g/72.))
    r=random.Random(4)
    for i in range(70): t=(g+r.uniform(0,30))/24.; x=r.uniform(-300,300); z=r.uniform(-500,250); y=L+60+r.uniform(150,420)-((g*r.uniform(5,9)+r.uniform(0,300))%420); q,_,zc=cam.pr(V(x,y,z)); popc(fx,q[0],q[1],cam.F/max(60,(V(x,y,z)-cam.p)@cam.f)*13,i*31+g*9,i) if y>L else None
    return grade(lay(im,fx),(((g//2)%2*2-1)*3,((g//4)%2*2-1)*3) if g<46 else (0,0))
def nib(g,sd,t0):
    """catch one, look at it, eat it, stop"""
    hy=keys(g,[(t0,(-10,40,30)),(t0+12,(-10,40,30)),(t0+18,(-4,56 if sd<0 else 50,27),'io'),(t0+23,(-3,56 if sd<0 else 50,24),'in'),(t0+30,(-12,36,26),'io')]) if g>=t0 else (-20,26,16); return hy
@shot5('f4',150)
def f4_8(f):
    """salty. sweet"""
    g=two(f); c1=Cam((-40,268,-100),(-330,280,-100),30); c2=Cam((40,268,-100),(330,286,-100),30); a=bgk('f4a',pair,c1); b=bgk('f4b',pair,c2); out=[]
    for sd,cam,bg,t0 in((-1,c1,a,16),(1,c2,b,20)):
        h=nib(g,sd,t0); e0,e1=t0+23,t0+24; ch=1.4*math.sin(g*.9) if t0+25<=g<74 else 0; wide=78<=g; look_=E_('io',(g-104)/8.); nod=keys(g,[(122,0),(127,-8,'io'),(133,14,'io'),(140,2,'io')]) if g>=122 else 0; hd=(sd*0-26*look_*(1 if sd<0 else -1)*-1*(1),keys(g,[(0,8),(t0,8),(t0+4,18,'io'),(t0+16,10,'io'),(t0+24,-2,'io')])+ch+nod,0)
        if sd<0: P0=dict(lean=5,hd=hd,Rh=h,Lh=(20,26,18),Rk='pinch',Lk='relax',Rf=(.5,.5,.4),slide=1. if g>=80 else 0.,face=dict(over=1 if g>=80 else 0,smile=-.6 if g<112 else 1.2,brow=keys(g,[(0,0),(78,0),(82,2.,'snap'),(104,1.,'io')]),look=(1.4*look_,0)))
        else: P0=dict(lean=2,hd=hd,Rh=h,Lh=(18,26,16),Rk='pinch',Lk='relax',Rf=(.5,.5,.4),face=dict(lens=0 if g>=84 else 1,over=1 if g>=84 else 0,smile=-.4 if g<112 else 1.6,brow=keys(g,[(0,0),(82,0),(86,2.2,'snap'),(104,1.,'io')]),look=(-1.4*look_,0)))
        im=twoh(bg,cam,P0 if sd<0 else None,P0 if sd>0 else None,LE(lw=5.6)); fx=Fx(); q=cam.pr(atw(sd,V(h)+V(1,4,2)))[0]
        if g<t0: s=cam.pr(atw(sd,(-10,44,32)))[0]; t=g/float(t0); popc(fx,s[0]+60*math.sin(t*5)*(1-t),s[1]-(1-t)*620,38,g*11,2 if sd<0 else 4)
        elif g<t0+23: popc(fx,q[0],q[1]-18,38,20,2 if sd<0 else 4)
        r=random.Random(sd+5)
        for i in range(24): x=r.uniform(-200,W+200)+30*math.sin(g*.08+i); y=(r.uniform(0,H+200)+g*r.uniform(5,9))%(H+200)-100; popc(fx,x,y,r.uniform(16,30),i*40+g*r.uniform(-6,6),i,dark=.12)
        for j in range(2):
            for i in range(16): popc(fx,-60+i*136+j*60,H-70+j*66+18*math.sin(i*2.1+j)+3*math.sin(g*.2+i),86,i*53+j*90,i+j*3,dark=.10*(1-j)+.05*(i%2))
        out.append(offs(lay(im,fx),-430 if sd<0 else 430))
    im=split(*out)
    return grade(im)
@shot5('f5',92)
def f5_8(f):
    """who's who"""
    g=two(f); cam=Cam((0,262,130),(0,240,-60),46,roll=0); im=bgk('f5',pair,cam); L=206; u1=keys(g,[(8,-120),(14,8,'back'),(17,0,'io')]) if g>=8 else -120; u2=keys(g,[(16,-120),(22,8,'back'),(25,0,'io')]) if g>=16 else -120; lg=g>=52; b=2.4*math.sin(g*1.1) if lg else 0; lk=keys(g,[(28,0),(34,1.,'io')]) if g>=28 else 0; pt=keys(g,[(40,0),(45,1.,'back'),(56,1.),(62,0.,'io')]) if g>=40 else 0
    m=Mod(); cs=dict(Ra=(-9,20,0),La=(9,20,0),tin=0); hb=boy(place(dict(cs,root=(0,72+u1,0),che=(0,2+b,0),hea=(20*lk,-4+b*1.4-(8 if lg else 0),4 if lg else 0),Rh=(-34,96+u1,24),Lh=tuple(V(34,94+u1,24)*(1-pt)+V(30,128+u1,34)*pt),Rk='open',Lk='open' if pt<.3 else 'point' if 0 else 'fist',face=dict(eyes='froh',mouth='schrei',rot=1) if lg else dict(open=1.,mouth='o' if g>=34 else 'flat',brow=(1.,1.2),look=(1.*lk,.4*lk))),-42,-62,0,dy=128-1),m)[1]; bow(m,hb['head']+hb['Rh']@V(7.6,18,6),hb['Rh']@rot(16,-14,-18),1.05,'bwb')
    nsc=dict(NIN,noscarf=0,hair=lambda m,h,Rh,lag,ob:bobplain(m,h,Rh,lag,ob)); folk(m,nsc,place(dict(cs,root=(0,72+u2,0),che=(0,2-b,0),hea=(-20*lk,-4-b*1.4-(8 if lg else 0),-4 if lg else 0),Lh=(34,96+u2,24),Rh=tuple(V(-34,94+u2,24)*(1-pt)+V(-30,128+u2,34)*pt),Rk='open',Lk='open',face=dict(eyes='froh',mouth='schrei',rot=1) if lg else dict(open=1.,mouth='o' if g>=34 else 'flat',brow=(1.,1.2),look=(-1.*lk,.4*lk))),42,-62,0,dy=128-1),'n',.98)
    fb=Fx(); pfield(fb,cam,L,(-1100,-66),step=30.,g=g,r0=13.); im=lay(im,fb); im=show(im,m,cam,LE(ground=None,lw=5.2)); fx=Fx(); pfield(fx,cam,L,(-52,110),step=26.,g=g,r0=13.,bump=9,near=30); r=random.Random(3)
    for t0,x in((8,-42),(16,42)):
        t=(g-t0)/14.
        if 0<=t<1:
            for i in range(26): a=r.uniform(.2,2.94); v=r.uniform(40,130); P0=V(x+math.cos(a)*v*t,L+20+math.sin(a)*v*t*1.7-210*t*t,-50+r.uniform(-20,40)); q=cam.pr(P0)[0]; popc(fx,q[0],q[1],r.uniform(26,48),i*50+g*20,i)
    for i in range(30): x=r.uniform(-100,W+100)+20*math.sin(g*.1+i); y=(r.uniform(0,H)+g*r.uniform(5,8))%(H*.8)-60; popc(fx,x,y,r.uniform(12,22),i*40+g*5,i,dark=.1)
    hx3=cam.pr(V(6+40*math.sin(g*.05),L+10+2*math.sin(g*.4),-150))[0]
    return grade(lay(im,fx))
def bobplain(m,h,Rh,lag,ob):
    global bow
    b_=globals()['bow']; import cast6
    k=cast6.bow; cast6.bow=lambda *a,**q:None
    try: bobhair(m,h,Rh,lag,ob)
    finally: cast6.bow=k
# ---------------------------------------------------------------- one pot
@shot5('g1',132)
def g1_8(f):
    """too many cooks"""
    g=two(f); cam=Cam((0,132,214),(0,126,-20),40,roll=0); im=bgk('g1',pair,Cam((0,132,250),(0,160,-200),46),1.4); m=Mod(); table(m,0,10,0,150,'t1'); P0=V(0,63,8); m.cone(P0,P0+V(0,36,0),34,36,COATB,'pt','b',None,0,cap=2,mat2=SAUC); [m.chain([P0+V(s*34,26,-5),P0+V(s*43,27,0),P0+V(s*34,26,5)],[2.4]*3,MOUS,'pt',s,None,0) for s in(-1,1)]
    fast=g>=62 and g<92; el=keys(g,[(20,0),(24,1.,'snap'),(27,0,'io'),(32,-1.,'snap'),(36,0,'io')]) if 20<=g<40 else 0; st=g*.36 if g<40 else 14.4; stop=g>=92; sl=E_('io',(g-94)/8.); ta=keys(g,[(94,0),(100,1,'io'),(106,1),(110,0,'io')]) if g>=94 else 0; nod=keys(g,[(114,0),(118,-8,'io'),(123,14,'io'),(130,0,'io')]) if g>=114 else 0
    sg=(40<=g<52) or fast; sr=(50<=g<62) or fast; wig=math.sin(f*2.0)*4
    spg=V(-8+7*math.cos(st),101,10+5*math.sin(st)); spr_=V(8-7*math.cos(st+1),101,10+5*math.sin(st+1))
    gR=(spg+V(-4,24,2)) if not sg else V(-26,150+wig*1.4,16); gR=gR*(1-ta)+V(-19,104,6)*ta; rL=(spr_+V(4,24,2)) if not sr else V(26,156-wig*1.4,16); rL=rL*(1-ta)+V(22,113,4)*ta
    lk1=keys(g,[(20,0),(24,1,'snap'),(48,1),(56,1),(92,.4),(94,0,'io')]) if g>=20 else 0
    i0=m.snap(); gran(dict(root=(-56-4*el,48,-26),che=(16+4*el,8,-6*el),hea=(16+34*lk1,(8 if not stop else 0)+nod,0),Lh=tuple((gR-V(-56,0,-26))/1.2+V(-56,0,-26)),Rh=(-78,70,0),Lk='fist',Lf=(.6,-.2,.5) if not sg else (.4,.8,.3),Rk='relax',slide=1. if g>=20 and not stop else 0.,face=dict(over=1 if g>=20 and not stop else 0,brow=-1.6 if 20<=g<92 else .4,smile=-.8 if 20<=g<100 else 1.2,look=(1.2*lk1,0))),m); rescale(m,i0,1.2,(-56,0,-26)); i0=m.snap(); rosa(dict(root=(58-4*el,64,-30),che=(-14+4*el,4,-6*el),hea=(-14-34*lk1,(8 if not stop else 0)+nod,0),Rh=tuple(rL),Lh=(82,84,-4),Rk='fist',Rf=(-.6,-.2,.5) if not sr else (-.4,.8,.3),Lk='relax',face=dict(lens=0 if g>=20 and not stop else 1,over=1 if g>=20 and not stop else 0,brow=-1.4 if 20<=g<92 else .6,smile=-.6 if 20<=g<100 else 1.6,look=(-1.2*lk1,0))),m)
    for s,h,on in((-1,gR,sg),(1,rL,sr)):
        if on: m.cone(h+V(-s*2,-2,4),h+V(-s*9,-13,6),4.4,5.0,LENS if s<0 else PIPB,'sh%d'%s,'b',None,0,cap=.8); m.cone(h+V(-s*9,-13,6),h+V(-s*11,-17,6.6),5.0,4.2,CHROME if s<0 else CRM,'sh%d'%s,'t',None,0,cap=.6)
        else: swood(m,h,nz(V(-s*.25,-1,.05)) if ta<.3 else nz(V(s*.95,.05,-.22 if s<0 else -.42)),1.25)
    im=show(im,m,cam,LE(ground=0.,lw=5.)); fx=Fx(); r=random.Random(f//2)
    for s,h,on,c in((-1,gR,sg,'#ffffff'),(1,rL,sr,'#ffd9e6')):
        if on:
            for i in range(26 if not fast else 60): t=r.random(); P1=h+V(-s*11,-18,6)*(1-t)+V(-s*24+r.uniform(-14,14)*t,-52,4)*t; q=cam.pr(P1)[0]; fx.poly(ell_(q[0],q[1],4.4,4.4,7),INK if 0 else c)
    q=cam.pr(V(0,104,6))[0]; steam(fx,jet(q[0]-60,q[1],-.1,-1,330,g,n=7,r0=12,r1=46)) if g>=92 or 1 else None
    if g>=104 and g<112: [glint(fx,cam.pr(V(x,y,0))[0],60*(1-abs(g-107)/5.)) for x,y in((-46,124),(47,133))]
    return grade(lay(im,fx),shake(f,24,4,4,1) if f<30 else shake(f,32,4,4,1) if f<40 else (((g//2)%2*2-1)*2,0) if fast else (0,0))
@shot5('g2',128)
def g2_8(f):
    """nobody checked what's in it"""
    g=two(f); cam=Cam((0,106,204),(0,94,-20),42,roll=0); im=bgk('g2',pair,Cam((0,106,250),(0,140,-200),46),1.6); m=Mod(); table(m,0,20,0,150,'t1'); cl=keys(g,[(0,150),(9,0,'in'),(11,5,'out'),(13,0,'in'),(26,0),(34,170,'in')]); lift=g>=26; E1=dict(root=(0,48,0),pel=(0,-4,0),Ra=(-9,9,26),La=(9,9,26),Rkn=(-.2,.3,1),Lkn=(.2,.3,1),Rft=(-8,0,0),Lft=(8,0,0),tin=0)
    bite_=58; up_=keys(g,[(34,0),(44,1.,'io'),(50,1.),(bite_,2.,'in')]) if g>=34 else 0; ws=[90,94,98]
    def fc(i): return keys(g,[(0,dict(open=.8,mouth='grins',brow=(0,.8),look=((-1,1,-1)[i]*.4,-.6))),(30,dict(open=1.,mouth='o',brow=(1.2,1.2),look=((1,-1,0)[i]*.3,-1.)),'snap'),(40,dict(eyes='froh',mouth='grins'),'snap'),(bite_-5,dict(open=.8,mouth='schrei',brow=(.2,.8)),'snap'),(bite_,dict(eyes='froh',mouth='voll',rot=1),'snap'),(ws[i],dict(open=1.,wide=1.2,pin=1,mouth='voll',brow=(1.8,1.8)),'snap'),(108,dict(open=1.,wide=1.2,pin=1,mouth='voll',brow=(1.8,1.8),look=((.9,-.9,0)[i],0)),'snap')])
    for i,(x,z,yw,fn) in enumerate(((-62,-22,14,lambda p:boy(p,m)),(62,-22,-14,lambda p:nina(m,p)),(0,-52,0,lambda p:boy(dict(p),m,'m',MAN)))):
        chew=1.4*math.sin(g*1.0+i) if bite_<=g<ws[i] else 0; h=V(-18,74+10*min(1,up_),32) if up_<=1 else V(-18,84,32)*(2-up_)+V(-8,100 if i<2 else 104,25)*(up_-1); s=-1 if i!=1 else 1; h=h if g<bite_+4 else h*(1-E_('io',(g-bite_-4)/7.))+V(-20,72,33)*E_('io',(g-bite_-4)/7.); p=dict(E1,che=(0,8,0),hea=((14,-14,0)[i]*-1*(0 if g<108 else 1.4),keys(g,[(0,8),(30,12),(34,10),(bite_-4,-4,'io'),(bite_,6,'in'),(bite_+6,0,'io')])+chew,0),Rh=tuple(h),Lh=(18,70,32),Rk='fist',Rf=(.2,1,.2),Lk='claw',Lf=(-.6,.1,.6),face=fc(i)); P1=place(p,x,z,yw); fn(P1); R=rot(yw); w0=V(P1['Rh']); d=nz(R@V(.35,1,.1)); m.cone(w0-d*6,w0+d*10,.9,.8,CHROME,'fk%d'%i,'h',None,0); [m.cone(w0+d*10+R@V(e,0,0),w0+d*17+R@V(e,0,0),.6,.4,CHROME,'fk%d'%i,e,None,0) for e in(-2,0,2)]
        if 44<=g<bite_: m.ell(w0+d*17,np.eye(3),(6,5.2,6),SPNG,'pc%d'%i,'b',None,0); m.ell(w0+d*17+V(0,3.6,0),np.eye(3),(5,3.2,5),CRM,'pc%d'%i,'c',None,0)
    m.cone((0,62.6,26),(0,65,26),30,38,CHROME,'plt','p',None,0,cap=.8); (pie(m,V(0,65,26),1. if g<44 else .92,g>=44) if g>=10 else None)
    if cl<140: g_=m.grp(); i0=m.snap(); m.ell((0,66+cl,26),np.eye(3),(33,29,33),CHROME,'clo','d',g_,0); m.box((0,66+cl-16,26),np.eye(3),(40,16,40),1,-1,'clo','d',g_,0,op=1); m.ell((0,98+cl,26),np.eye(3),(4,4,4),GOLD,'clo','k',None,0); 
    if g<40:
        for s,mt,sl_ in((-1,SKG,PLUM),(1,OSKN,ODRE)): h=V(s*30,92+cl,34) if g<16 or lift else V(s*30,92+keys(g,[(16,0),(24,130,'in')]),34) if 0 else V(s*30,92+cl,34); m.cone(h+V(s*70,70,-20),h+V(s*8,8,-2),9,6,sl_,'ar%d'%s,'a',None,0,cap=1,mat2=DARK); m.cone(h+V(s*8,8,-2),h,4,3.4,mt,'ar%d'%s,'b',None,0); hand(m,h,nz(V(-s*.8,-.5,-.1)),V(0,-1,0),-s,'claw','hh%d'%s,g_mat=mt,skin=mt,sc=1.3)
    im=show(im,m,cam,LE(ground=None,lw=5.)); fx=Fx(); c=cam.pr(V(0,84,30))[0]
    if 28<=g<60: k=E_('out',(g-28)/6.)*(1 if g<48 else (60-g)/12.); im=glow(im,c[0],c[1],560,'#ffd46a',.42*k); rays(fx,c[0],c[1],g,16,150,1500,'#fff6c8',(4,14),a=int(110*k))
    if 13<=g<17 or 9<=g<11: ploing(fx,c[0],c[1]+30,230,11,8)
    return grade(lay(im,fx),shake(f,9,5,5,1) if f<20 else shake(f,bite_,3,4,1))
def pie(m,o,k=1.,cut=0):
    """salty at the bottom, sweet on top, or the other way round"""
    o=V(o); m.cone(o,o+V(0,9,0)*k,20*k,24*k,SPNG,'pie','c',None,0,cap=1.4*k); g=m.grp(); m.ell(o+V(0,9,0)*k,np.eye(3),(22*k,9*k,22*k),SAUC,'piet','t',g,0); [m.ell(o+V(math.sin(a)*12,16,math.cos(a)*12)*k,np.eye(3),(5.4*k,5*k,5.4*k),MEA if i%2 else CRM,'pie%d'%i,'b',None,0) for i,a in enumerate(np.linspace(0,6.283,8)[:-1])]; m.ell(o+V(0,20,0)*k,np.eye(3),(8*k,6*k,8*k),PUF,'piec','p',None,0); m.ell(o+V(0,28,0)*k,np.eye(3),(3.4*k,)*3,BERR,'pieb','b',None,0); m.cone(o+V(6,18,2)*k,o+V(13,36,4)*k,2.4*k,1.2*k,HERB,'pieh','h',None,0)
@shot5('g3',50)
def g3_8(f):
    """here we go again"""
    g=two(f); fx=Fx(); outs=[]
    for i,(c,bf) in enumerate(((BROWN9,lambda m,p,q:boy(dict(CROUCH,tin=0),m)),(('#fff6d8','#f2c84a','#a8601e'),lambda m,p,q:boy(dict(CROUCH,tin=0),m,'m',MAN)),(PINK9,lambda m,p,q:nina(m,dict(CROUCH,tin=0))))):
        im=hot(g+i*9,c,spin=(2.4,-2.4,2.4)[i]); cam=Cam((0,50,250),(0,70,0),44,roll=(-3,0,3)[i]); m=Mod(); k=max(0,min(5,(g-10)//4))
        if g<10: bf(m,0,0)
        else: [lambda:meatpuff(m,k),lambda:meatpuff(m,k,1),lambda:meatpuff(m,k,2)][i]()
        cel,T,O=draw(m,cam,look(ground=None),lines=False); fy=Fx(); rays(fy,W/2,H*.52,g+i*50,30,380,1700,'#ffffff',(4,16),a=170); outs.append(offs(over(lay(im,fy),sil(cel,'#fffdf4',(c[1],6))),(-620,0,620)[i]))
    im=outs[1]
    for i,x0,o in((0,W*.345,outs[0]),(2,W*.655,outs[2])):
        M_=np.zeros((H,W),np.uint8); P_=[(-20,-10),(x0+90,-10),(x0-90,H+20),(-20,H+20)] if i==0 else [(x0+90,-10),(W+20,-10),(W+20,H+20),(x0-90,H+20)]; cv2.fillPoly(M_,[np.round(np.array(P_)*16).astype(np.int32)],255,cv2.LINE_AA,4); M_=M_[...,None]/255.; im=(im*(1-M_)+o*M_).astype(np.uint8); cv2.line(im,(int(x0+90),-10),(int(x0-90),H+20),(28,20,36),25,cv2.LINE_AA); cv2.line(im,(int(x0+90),-10),(int(x0-90),H+20),(255,250,236),13,cv2.LINE_AA)
    if f>=34: w=min(1,(f-33)/5.); im=cv2.addWeighted(im,1-w,np.full_like(im,255),w,0)
    fin=grade(im,((g//2%2*2-1)*6,(g//4%2*2-1)*4) if f<38 else (0,0),vig=.12)
    if f>=40: fin=(fin*max(0,1-(f-39)/7.)).astype(np.uint8)
    return fin
def meatpuff(m,k,kind=0):
    y,sq=((60,.5),(112,1.6),(64,.62),(92,1.2),(80,1.),(80,1.))[k]
    if kind==0: meatboy(dict(root=(0,y,0),sq=sq,Rh=(-70,120,0),Lh=(70,120,0),Ra=(-18,9,0),La=(18,9,0)),m); [m.ell((x,y+30*sq+q,0),np.eye(3),(r_,r_*sq,r_),PUF,'pp',i,None,0) for i,(x,q,r_) in enumerate(((-22,6,16),(0,16,20),(22,6,16)))]
    elif kind==1: g=m.grp(); [m.ell((x*1.1,y+q*sq,0),np.eye(3),(r_,r_*sq,r_),POPC,'pc','b',g,4) for x,q,r_ in((0,0,30),(-26,14,22),(26,10,23),(-8,32,22),(14,30,18),(-20,-14,16),(20,-16,17))]; [m.cone((s*10,y-22,0),(s*13,9,0),5,5,PANT,'l%d'%s,0,None,0) for s in(-1,1)]; [m.box((s*14,4,6),np.eye(3),(8,4,14),3,MOUS,'s%d'%s,0,None,0) for s in(-1,1)]; [m.cone((s*30,y+6,0),(s*70,118,0),5,4,POPC,'a%d'%s,0,None,0) for s in(-1,1)]
    else: lollygirl(dict(root=(0,y,0),sq=sq,k=.95,Rh=(-60,110,0),Lh=(60,110,0),foot=(0,8,0)),m); [m.chain([(s*18,y+10,8),(s*34,y-6,10),(s*24,y-30,12)],[3,3,2],SAUC,'nd',s,None,0) for s in(-1,1)]
ORDER5='a1 a2 a3 a4 b1 b2 b3 c1 c2 c3 c4 c5 c6 d1 d2 d3 d4 e1 e2 e3 e4 f1 f2 f3 f4 f5 g1 g2 g3'.split()
if __name__=='__main__':
    t=0
    for n in ORDER5: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
