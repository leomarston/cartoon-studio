"""the library, after closing"""
from odcast2 import *
from sets7 import *
LW,LH,LZ0,LZ1=290.,470.,700.,-1500.                                           # half the width, the height, from where to where
SPN=(('#b8483c','#74283a'),('#3f7a8c','#234a68'),('#d8a24a','#8e5a3e'),('#6a8a52','#3c5a48'),('#8a5a8c','#523662'),('#c87a4a','#824434'),('#e6d8b8','#a08a90'),('#4a5a94','#2a3462'),('#7a3c44','#4a2238'))
def books(P,x0,x1,y,h,rng,k=1.,gap=.06):
    """a shelf of them, standing on y"""
    x=x0
    while x<x1-8*k:
        r=rng.random(); w=rng.uniform(9,24)*k; hh=h*rng.uniform(.62,.93)
        if r<gap: x+=rng.uniform(14,40)*k; continue
        if r<gap+.05 and x+90*k<x1:                                            # some lie down
            ww=rng.uniform(60,86)*k; yy=y
            for _ in range(int(rng.integers(2,5))): t=rng.uniform(9,15)*k; c=SPN[int(rng.integers(0,9))]; d=rng.uniform(-5,5)*k; P.fill(R(x+d,yy-t,ww,t),c[0],c[1],tex=.05,line=2.2*k); yy-=t
            x+=ww+6*k; continue
        c=SPN[int(rng.integers(0,9))]; lean=rng.uniform(5,12)*k if r>.95 else 0; P.fill([(x+lean,y-hh),(x+w+lean,y-hh+ (1 if lean else 0)),(x+w,y),(x,y)],c[0],c[1],tex=.05,line=2.2*k); q=rng.random()
        if q<.5: P.line([(x+lean*.9+2,y-hh*.84),(x+w+lean*.9-2,y-hh*.84)],2.2*k,'#f0d080'); P.line([(x+lean*.2+2,y-hh*.16),(x+w+lean*.2-2,y-hh*.16)],2.2*k,'#f0d080')
        elif q<.7: P.fill(R(x+w*.22+lean*.6,y-hh*.66,w*.56,hh*.2),'#f2e6cc',line=1.4*k)
        x+=w+lean+rng.uniform(0,1.5)*k
def shelfwall(sd):
    """one side of the hall. 700 cm x 470 cm a piece"""
    s=2.5; w,h=int(700*s),int(LH*s); P=Pt(w,h,400+sd); rng=np.random.default_rng(60+sd); P.fill(R(0,0,w,h),'#4a2c44','#33203c',tex=.05)
    Y=lambda y:h-y*s
    def bay(x0,y0,y1,rows):
        P.fill(R(x0,Y(y1),330*s-0,(y1-y0)*s),'#2c1a34','#221430',tex=.04,line=4); rh=(y1-y0)/rows
        for j in range(rows): yb=y0+j*rh; books(P,x0+12*s,x0+318*s,Y(yb+4),rh*s*.94,rng,1.15,.05); P.fill(R(x0,Y(yb+5),330*s,6*s),'#a8683e','#6e3f3c',tex=.07,line=3)
    for q in range(2):
        x0=q*350*s+10*s; bay(x0,10,226,5); bay(x0,262,446,4); 
        for xx in(x0-10*s,): P.fill(R(xx-6*s,Y(LH),22*s,LH*s),'#b87646','#6c3c3e',tex=.07,line=4); P.fill(R(xx-10*s,Y(236),30*s,20*s),'#d89a56','#8a5240',line=3); P.fill(R(xx-10*s,Y(14),30*s,14*s),'#8a5240','#5a3038',line=3)
    P.fill(R(0,Y(258),w,28*s),'#c98a4e','#7c4a40',tex=.07,line=4); [P.fill(R(i*35*s+8*s,Y(306),5*s,46*s),'#d8a05a','#8a5a44',line=2) for i in range(20)]; P.fill(R(0,Y(312),w,8*s),'#e0ac66','#96603f',line=3)
    P.fill(R(0,Y(12),w,12*s),'#5a3038','#3c2030',line=3); P.fill(R(0,0,w,22*s),'#8a5240','#4a2c3c',line=4)
    P.air(w*.5,h*.62,w*.55,h*.45,'#ffb860',.10); P.air(w*.5,0,w,h*.45,'#1a1540',.42); return P.out()
def ofloor():
    w,h=1450,1800; P=Pt(w,h,420); rng=np.random.default_rng(5); P.fill(R(0,0,w,h),'#8a5444','#6a3e42',tex=.08)
    for i in range(10): [P.fill(R(i*145,j*300-(150 if i%2 else 0),145,300),('#94604a','#84503f','#9c6a4c')[int(rng.integers(0,3))],tex=.08,line=2.2,lc='#4a2830') for j in range(8)]
    P.fill(R(w/2-270,0,540,h),'#a8323e','#8a2438',tex=.09,line=4); [P.line([(w/2+d*240,0),(w/2+d*240,h)],9,'#e6b45a') for d in(-1,1)]; [P.fill([(w/2,j*150-44+20),(w/2+60,j*150+20),(w/2,j*150+64),(w/2-60,j*150+20)],'#c84a48','#a83a42',line=2.4,lc='#6a1c30') for j in range(13)]
    return P.out()
def oceil():
    w,h=1450,1800; P=Pt(w,h,425); P.fill(R(0,0,w,h),'#241a3e','#1c1434',tex=.05); [P.fill(R(0,j*300+110,w,70),'#5a3444','#3a2238',tex=.06,line=4) for j in range(6)]; [P.fill(R(x,0,46,h),'#4a2c42','#30203a',line=3) for x in(200,w-246)]; return P.out()
def oend(k=1):
    """the far wall: a window like an eye"""
    s=2.6; w,h=int(2*LW*s),int(LH*s); P=Pt(w,h,430+k); P.fill(R(0,0,w,h),'#5a3850','#3a2444',tex=.06); cx,cy,r=w/2,h*.40,h*.31
    rng=np.random.default_rng(8); P.fill(ring_(cx,cy,r+34,40),'#c98a4e','#7c4a40',tex=.06,line=5); P.fill(ring_(cx,cy,r,40),'#22306e','#4a5aa8',tex=.05,line=5); [P.fill(ring_(cx+math.cos(a)*rr,cy+math.sin(a)*rr,rng.choice([2,3,4]),8),'#fff4d0') for a,rr in[(rng.uniform(0,6.28),r*rng.uniform(.1,.95)) for _ in range(50)]]
    P.fill(ring_(cx+r*.28,cy-r*.22,r*.36,30),'#fff2c4','#f0d490',tex=.05,line=3); [P.fill(ring_(cx+r*a,cy-r*b,r*q,14),'#e4c684') for a,b,q in((.18,.30,.07),(.38,.12,.10),(.40,.36,.05))]
    for a in np.linspace(0,3.1416,5)[:-1]: P.line([(cx-math.cos(a)*r,cy-math.sin(a)*r),(cx+math.cos(a)*r,cy+math.sin(a)*r)],11,'#3a2438')
    P.fill(ring_(cx,cy,r*.17,20),'#c98a4e','#7c4a40',line=4); 
    for sd in(-1,1): bx=cx+sd*w*.36; books9=None; P.fill(R(bx-w*.115,h*.66,w*.23,h*.34),'#2c1a34','#221430',line=4); [ (books(P,bx-w*.105,bx+w*.105,h*(.76+.115*j),h*.10,rng,1.2,.05),P.fill(R(bx-w*.115,h*(.76+.115*j),w*.23,12),'#a8683e','#6e3f3c',line=3)) for j in range(3)]
    P.fill([(cx-150,h,1),(cx-150,h*.80),(cx-110,h*.735),(cx,h*.71),(cx+110,h*.735),(cx+150,h*.80),(cx+150,h,1)],'#7c4a40','#4a2838',tex=.06,line=5); P.line([(cx,h*.71),(cx,h)],5); [P.fill(ring_(cx+d*22,h*.87,9,12),'#e8b84a',line=3) for d in(-1,1)]
    return P.out()
LMPZ=(1180,830,480,130,-220,-570,-920,-1270)
def olamp():
    w,h=300,520; P=Pt(w,h,440); P.line([(150,0),(150,330)],7,'#3a2438'); P.fill([(150-26,322,1),(150+26,322,1),(150+120,430,1),(150-120,430,1)],'#3f9a72','#1c5a54',tex=.06,line=5); P.fill([(150-120,428,1),(150+120,428,1),(150+96,446),(150-96,446)],'#fff0b4','#ffd070',line=4); P.fill(ring_(150,316,18,12),'#d8a05a','#8a5a44',line=4); return P.out()
def opool():
    w,h=512,512; y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot(x-w/2,y-h/2)/(w/2); a=np.clip(1-d,0,1)**1.3; o=np.zeros((h,w,4),np.float32); o[...,:3]=np.array((255,190,104),np.float32)*(a*.62)[...,None]; o[...,3]=a*62; return np.clip(o,0,255).astype(np.uint8)
def olib(cam,dk=1.,lamps=1,moon=1.):
    """the hall, cut fine so that no board changes its sharpness halfway"""
    d=np.zeros((H,W,3),np.float32); d[:]=(26,20,50); S0,S1=[cached('odw%d'%q,lambda q=q:shelfwall(q)) for q in(0,1)]; F=cached('odf',ofloor); C=cached('odc',oceil); fwd=cam.f[2]<0
    hang(d,cam,'odend1',cached('odend1',oend),(-LW,LH,LZ1) if fwd else (LW,LH,2000),(2*LW if fwd else -2*LW,0,0),(0,-LH,0),dark=dk)
    n=4; hs=F.shape[0]//n; ws=S0.shape[1]//2; zs=[(-1500+700*i,i) for i in (range(-1,6) if abs(cam.f[2])<.3 else range(5))]; zs=zs if fwd else zs[::-1]
    for z,i in zs:
        for j in (range(n) if fwd else range(n-1,-1,-1)): hang(d,cam,'odc%d'%j,C[j*hs:(j+1)*hs],(-LW,LH,z+j*700/n),(2*LW,0,0),(0,0,700/n),dark=dk*.9); hang(d,cam,'odf%d'%j,F[j*hs:(j+1)*hs],(-LW,0,z+j*700/n),(2*LW,0,0),(0,0,700/n),dark=dk)
        for j in((1,0) if fwd else (0,1)): hang(d,cam,'odw0%d'%j,S0[:,j*ws:(j+1)*ws],(-LW,LH,z+700-j*350),(0,0,-350),(0,-LH,0),dark=dk*.92)
        for j in((0,1) if fwd else (1,0)): hang(d,cam,'odw1%d'%j,S1[:,j*ws:(j+1)*ws],(LW,LH,z+j*350),(0,0,350),(0,-LH,0),dark=dk*.80)
    if lamps:
        P9=cached('odpool',opool)
        for z in LMPZ: hang(d,cam,'odpool',P9,(-230,.6,z-230),(460,0,0),(0,0,460)); [hang(d,cam,'odpool',P9,(sx*(LW-1),330,z-190),(0,0,380),(0,-330,0)) for sx in(-1,1)]
        L=cached('odlamp',olamp); r_=nz(np.cross(cam.f,(0,1,0))); 
        for z in sorted(LMPZ,key=lambda z:-abs(z-cam.p[2])):
            if (V(0,330,z)-cam.p)@cam.f<60: continue
            hang(d,cam,'odlamp',L,V(0,LH,z)-r_*52,r_*104,(0,-180,0),dark=min(1.,dk+.2)); p=cam.pr(V(0,312,z))[0]; k=cam.F/((V(0,312,z)-cam.p)@cam.f); d=glow(np.clip(d,0,255).astype(np.uint8),p[0],p[1],max(30,150*k),'#ffc878',(.10+.26*min(1,k/1.2))*min(1,dk+.15)).astype(np.float32)
    if fwd and moon: p=cam.pr(V(34,300,LZ1))[0]; k=cam.F/((V(0,300,LZ1)-cam.p)@cam.f); d=glow(np.clip(d,0,255).astype(np.uint8),p[0],p[1],300*k,'#c8d8ff',.22*moon).astype(np.float32)
    return np.clip(d,0,255).astype(np.uint8)
# ------------------------------------------------------------------ the front desk, with the hole where the books come home
def odwall():
    s=2.6; w,h=int(900*s),int(430*s); P=Pt(w,h,450); X=lambda x:(x+450)*s; Y=lambda y:h-y*s; P.fill(R(0,0,w,h),'#6a3f58','#40284a',tex=.06); rng=np.random.default_rng(12)
    P.fill(R(0,Y(150),w,150*s),'#8a5240','#5a3240',tex=.07,line=4); [P.fill(R(X(-450+i*90)+14,Y(136),90*s-28,118*s),'#7a4639','#50303c',tex=.06,line=3) for i in range(10)]; P.fill(R(0,Y(160),w,12*s),'#c98a4e','#7c4a40',line=4); P.fill(R(0,Y(12),w,12*s),'#4a2a36',line=3)
    # the hole
    P.fill(R(X(-236),Y(258),132*s,96*s),'#c98a4e','#8a5a3c',tex=.06,line=5); P.fill(R(X(-226),Y(248),112*s,76*s),'#e8b84a','#a8703a',tex=.05,line=4); P.fill(R(X(-212),Y(236),84*s,46*s),'#241430','#120a1e',line=5); [P.fill(ring_(X(x),Y(y),6,10),'#8a5a3c',line=2) for x in(-221,-119) for y in(243,177)]
    P.fill([(X(-196),Y(184)),(X(-170),Y(174)),(X(-144),Y(184)),(X(-144),Y(181)),(X(-170),Y(170.5)),(X(-196),Y(181))],'#7a4a2c',line=2)
    # clock
    P.fill(ring_(X(0),Y(296),66*s,40),'#8a5240','#4a2c3c',tex=.06,line=6); P.fill(ring_(X(0),Y(296),57*s,40),'#e8b84a','#a8703a',line=4); P.fill(ring_(X(0),Y(296),51*s,40),'#f6ecd4','#d4bcae',tex=.04,line=4); [P.line([(X(math.sin(a)*44),Y(296+math.cos(a)*44)),(X(math.sin(a)*(34 if i%3==0 else 39)),Y(296+math.cos(a)*(34 if i%3==0 else 39)))],10 if i%3==0 else 5,'#3a2438') for i,a in enumerate(np.linspace(0,6.283,13)[:-1])]
    # shelves on the right with parcels, and a window on the far left
    P.fill(R(X(110),Y(400),320*s,236*s),'#2c1a34','#221430',tex=.04,line=5); 
    for j in range(3): yb=170+j*76; books(P,X(118),X(424),Y(yb+4),66*s,rng,1.2,.04); P.fill(R(X(110),Y(yb+5),320*s,6*s),'#c98a4e','#7c4a40',tex=.06,line=3)
    P.fill(R(X(102),Y(408),336*s,8*s),'#c98a4e','#7c4a40',line=4); [P.fill(R(X(x),Y(406),8*s,246*s),'#b87646','#6c3c3e',line=3) for x in(102,430)]
    P.fill(R(X(-430),Y(390),130*s,220*s),'#c98a4e','#7c4a40',line=5); P.fill(R(X(-422),Y(382),114*s,204*s),'#26337a','#5464b4',tex=.04,line=4); P.fill(ring_(X(-384),Y(330),22*s,24),'#fff2c4','#f0d490',line=3); [P.fill(ring_(X(-420+rng.random()*108),Y(190+rng.random()*180),3,8),'#fff4d0') for _ in range(16)]; P.line([(X(-365),Y(382)),(X(-365),Y(178))],9,'#6a3c44'); P.line([(X(-422),Y(290)),(X(-308),Y(290))],9,'#6a3c44')
    P.air(X(0),Y(180),w*.4,h*.4,'#ffc070',.16); P.air(w*.5,0,w*.8,h*.3,'#1a1540',.42); return P.out()
def odeskf():
    w,h=1000,250; P=Pt(w,h,455); P.fill(R(0,0,w,h),'#a8623c','#6a3a3c',tex=.08,line=5); [P.fill(R(24+i*240,34,216,180),'#94543a','#5e343a',tex=.06,line=4) for i in range(4)]; P.fill(R(0,0,w,20),'#d89a56','#8a5240',line=4); P.fill(R(0,h-22,w,22),'#5a3038',line=4); return P.out()
def odeskt(): w,h=1000,200; P=Pt(w,h,456); P.fill(R(0,0,w,h),'#d8924e','#b87446',tex=.09,line=5); P.fill(R(300,34,360,130),'#3f8a6a','#2c6a5a',tex=.05,line=4); return P.out()
def odfl(): w,h=1400,900; P=Pt(w,h,457); rng=np.random.default_rng(3); P.fill(R(0,0,w,h),'#8a5444','#6a3e42',tex=.08); [P.fill(R(i*140,j*300-(150 if i%2 else 0),140,300),('#94604a','#84503f','#9c6a4c')[int(rng.integers(0,3))],tex=.08,line=2.2,lc='#4a2830') for j in range(4) for i in range(10)]; return P.out()
DX0,DX1,DY,DZ0,DZ1=-250,70,96,-190,-110
def odtop(im,cam,dk=1.):
    d=im.astype(np.float32); hang(d,cam,'odeskt',cached('odeskt',odeskt),(DX0,DY,DZ0),(DX1-DX0,0,0),(0,0,DZ1-DZ0),dark=dk); hang(d,cam,'odeskf',cached('odeskf',odeskf),(DX0,DY,DZ1),(DX1-DX0,0,0),(0,-DY,0),dark=dk); return np.clip(d,0,255).astype(np.uint8)
def odesk(cam,t=0.,dk=1.,top=1):
    """t: minutes to midnight left (0 = twelve)"""
    d=np.zeros((H,W,3),np.float32); d[:]=(26,20,50); hang(d,cam,'odwall',cached('odwall',odwall),(-450,430,-260),(900,0,0),(0,-430,0),dark=dk); hang(d,cam,'odfl',cached('odfl',odfl),(-450,0,-260),(900,0,0),(0,0,700),dark=dk)
    fx=Fx(); c=cam.pr(V(0,296,-259))[0]; k=cam.F/((V(0,296,-259)-cam.p)@cam.f)
    for a,L,w in((-t/60.*2*math.pi,40,3.2),(-t/720.*2*math.pi,26,4.4)): e=cam.pr(V(math.sin(a)*L,296+math.cos(a)*L,-259))[0]; fx.ink([tuple(c),tuple((c+e)/2),tuple(e)],np.array([w,w*.9,w*.5])*k,'#3a2438')
    fx.blob([(c[0]+math.cos(a)*4.5*k,c[1]+math.sin(a)*4.5*k) for a in np.linspace(0,6.283,13)[:-1]],'#c8343c'); d=lay(np.clip(d,0,255).astype(np.uint8),fx).astype(np.float32)
    if not top: return np.clip(d,0,255).astype(np.uint8)
    hang(d,cam,'odeskt',cached('odeskt',odeskt),(DX0,DY,DZ0),(DX1-DX0,0,0),(0,0,DZ1-DZ0),dark=dk); hang(d,cam,'odeskf',cached('odeskf',odeskf),(DX0,DY,DZ1),(DX1-DX0,0,0),(0,-DY,0),dark=dk)
    return np.clip(d,0,255).astype(np.uint8)
