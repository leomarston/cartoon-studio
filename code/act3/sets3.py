"""a bank, a vault, what is under the road, somebody's shower, a cell"""
from sets2 import *
def cached(n,fn):
    f='/tmp/act3_%s.npy'%n
    if os.path.exists(f): return np.load(f)
    o=fn(); np.save(f,o); return o
def ring_(x,y,r,n=40,k=1.): return [(x+math.cos(a)*r,y+math.sin(a)*r*k) for a in np.linspace(0,6.283,n+1)[:-1]]
Q=3.2
def bank_back():
    w,h=int(760*Q),int(320*Q); P=Pt(w,h,80); rng=np.random.default_rng(8); P.fill(R(0,0,w,h),'#cfe0cf','#8fb3ab',tex=.07)
    for x in range(0,w,150): P.fill(R(x+5,150,140,470),'#d9e8d6','#9dbfb4',tex=.10,line=1.6,lc='#5d8583')
    for _ in range(26): x,y=rng.uniform(0,w),rng.uniform(150,620); P.line([(x,y),(x+rng.uniform(-40,40),y+40),(x+rng.uniform(-70,70),y+rng.uniform(70,130))],1.4,'#86aaa2',1)
    P.fill(R(0,0,w,120),'#e9d9a8','#b79a72',tex=.05,line=3); P.fill(R(0,112,w,20),'#7a5a48','#503a44',tex=.04,line=2.6)
    for x in range(20,w,64): P.fill(R(x,34,38,50),'#c9ad74','#8f7058',tex=.04,line=2)
    P.fill(R(0,h-330,w,330),'#3f7472','#274a58',tex=.06,line=3); P.fill(R(0,h-344,w,20),'#d9b45c','#94703f',tex=.05,line=2.6); P.fill(R(0,h-50,w,50),'#22384a',tex=.05,line=2.6)
    for x in range(30,w,230): P.fill(R(x,h-290,190,200),'#4d8782','#2c5562',tex=.06,line=2.4); P.fill(R(x+18,h-270,154,160),'#3a6d6c','#26505c',tex=.05,line=1.8)
    cx,cy=w/2,h-128*Q; P.fill(ring_(cx,cy,118*Q),'#e2c06a','#94703f',tex=.06,line=4); P.fill(ring_(cx,cy,107*Q),'#5e6f80','#36425a',tex=.06,line=3.4)
    for a in np.linspace(0,6.283,25)[:-1]: P.fill(ring_(cx+math.cos(a)*112*Q,cy+math.sin(a)*112*Q,9,10),'#fbe7a6','#a8854a',line=1.8)
    P.fill(ring_(cx,cy,96*Q),'#141a2c','#0b0e1c',tex=.05,line=4)
    for s in(-1,1):                                          # columns, and a counter with a brass grille on each side
        for x in(cx+s*165*Q,cx+s*345*Q):
            P.fill(R(x-30*Q/1.6,120,60*Q/1.6,h-170),'#f2f0de','#a9bdb6',g=0,tex=.06,line=3.2); [P.line([(x-22*Q/1.6+k*15*Q/1.6,150),(x-22*Q/1.6+k*15*Q/1.6,h-90)],1.8,'#8fa8a6') for k in range(4)]; P.fill(R(x-42*Q/1.6,104,84*Q/1.6,34),'#e2c06a','#94703f',line=3); P.fill(R(x-42*Q/1.6,h-90,84*Q/1.6,44),'#e2c06a','#94703f',line=3)
        x0=cx+s*255*Q; ww=130*Q; P.fill(R(x0-ww/2,h-250*1.0*Q/1.0*.72,ww,150*Q*.72),'#20303f',tex=.04,line=3)
        for k in range(9): x=x0-ww/2+14+k*(ww-28)/8; P.line([(x,h-180*Q),(x,h-74*Q)],4.4,'#d9b45c'); P.line([(x+2,h-180*Q),(x+2,h-74*Q)],1.2)
        for y in(h-150*Q,h-108*Q): P.line([(x0-ww/2,y),(x0+ww/2,y)],5,'#d9b45c')
        P.fill(R(x0-ww/2-10,h-190*Q,ww+20,26),'#e2c06a','#94703f',line=3); P.fill([(x0-ww/2,h-190*Q,1),(x0,h-214*Q),(x0+ww/2,h-190*Q,1)],'#e2c06a','#94703f',line=3)
    P.fill(ring_(cx,74,60,24),'#f6efdb','#cbbf9f',line=3.4); [P.line([(cx+math.cos(a)*46,74+math.sin(a)*46),(cx+math.cos(a)*54,74+math.sin(a)*54)],3.4) for a in np.linspace(0,6.283,13)[:-1]]; P.line([(cx,74),(cx+4,40)],4); P.line([(cx,74),(cx-24,84)],5)
    P.air(cx,h*.42,760,560,'#fff3c4',.26); P.air(0,h*.9,760,760,'#1e2a48',.45); P.air(w,h*.9,760,760,'#1e2a48',.45); P.air(w/2,-60,1800,220,'#22304a',.45); return P.out()
def bank_side(left):
    def fn():
        w,h=int(520*Q),int(320*Q); P=Pt(w,h,84+left); P.fill(R(0,0,w,h),'#bcd2c4','#7ba09c',tex=.07); P.fill(R(0,0,w,120),'#dcc998','#a5896a',tex=.05,line=3); P.fill(R(0,h-330,w,330),'#386a69','#223f4f',tex=.06,line=3); P.fill(R(0,h-344,w,20),'#d9b45c','#94703f',line=2.6); P.fill(R(0,h-50,w,50),'#1f3344',line=2.6)
        for x in(190,700,1210):
            if left: P.fill([(x,h-360,1),(x,260),(x+60,190),(x+150,170),(x+240,190),(x+300,260),(x+300,h-360,1)],'#ffe4a0','#f7a860',tex=.04,line=5); [P.line([(x+q,176),(x+q,h-362)],7,'#5a4a50') for q in(100,200)]; [P.line([(x,y),(x+300,y)],7,'#5a4a50') for y in(320,480)]
            else: P.fill(R(x,200,260,330),'#b98a4c','#6f4a40',tex=.05,line=4); P.fill(R(x+24,224,212,282),('#7fa39c','#d8a868','#8f6a7c')[x//500],'#4d5a70',tex=.10,line=2.6); P.fill([(x+70,506,1),(x+90,380),(x+130,330),(x+176,380),(x+196,506,1)],'#33303f',tex=.05); P.fill(ring_(x+132,316,40,18),'#e0b490','#a87a68',line=2.4); P.fill([(x+92,300,1),(x+100,262),(x+132,250),(x+166,262),(x+172,300,1)],('#e9e2d2','#4a3440','#2f3557')[x//500],line=2.4); P.line([(x+112,312),(x+122,310)],3); P.line([(x+142,310),(x+152,312)],3); P.fill([(x+108,334),(x+132,324),(x+156,334),(x+146,342),(x+132,336),(x+118,342)],('#e9e2d2','#4a3440','#6d3a2c')[x//500],line=1.8)
        P.air(w*.5,h*.2,900,420,'#fff0c0',.22); P.air(w if left else 0,h,900,700,'#1c2642',.5); return P.out()
    return cached('bside%d'%left,fn)
def bank_floor():
    s_=2.2; w,h=int(760*s_),int(520*s_); P=Pt(w,h,88); q=95
    P.fill(R(0,0,w,h),'#e2e6d2','#a9bdb4',tex=.05)
    for i in range(-2,int(w/q)+3):
        for j in range(-1,int(h/q)+2):
            if (i+j)%2==0: x,y=i*q,j*q; P.fill([(x,y-q,1),(x+q,y,1),(x,y+q,1),(x-q,y,1)],'#4f8a86','#356a70',tex=.07,line=1.6,lc='#2b4c58')
    P.air(w/2,h*.1,560,360,'#fff6d2',.42); P.air(w/2,h,1100,420,'#1c2642',.42); return P.out()
def bank_ceil():
    w,h=1200,800; P=Pt(w,h,89); P.fill(R(0,0,w,h),'#a9b49c','#6c7f84',tex=.05); [P.fill(R(40+i*195,40+j*190,150,144),'#c2c9a8','#7e9088',tex=.05,line=2.6) for i in range(6) for j in range(4)]; return P.out()
def bank_front():
    w,h=int(760*Q),int(320*Q); P=Pt(w,h,87); P.fill(R(0,0,w,h),'#c4d8ca','#86aca6',tex=.07); P.fill(R(0,0,w,120),'#dcc998','#a5896a',tex=.05,line=3); P.fill(R(0,h-330,w,330),'#386a69','#223f4f',tex=.06,line=3); P.fill(R(0,h-344,w,20),'#d9b45c','#94703f',line=2.6)
    x,y,ww,hh=w/2-330,190,660,h-190; P.fill(R(x-40,y-40,ww+80,hh+40),'#e2c06a','#94703f',tex=.05,line=4); P.fill(R(x,y,ww,hh),'#ffd98a','#f08a52',tex=.05,line=4); P.fill([(x,y+hh*.62,1),(x+110,y+hh*.40,1),(x+110,y+hh*.54,1),(x+230,y+hh*.54,1),(x+230,y+hh*.36,1),(x+340,y+hh*.36,1),(x+340,y+hh*.5,1),(x+470,y+hh*.5,1),(x+470,y+hh*.42,1),(x+ww,y+hh*.42,1),(x+ww,y+hh,1),(x,y+hh,1)],'#a85a70','#6a3a5c',tex=.05); [P.line([(x+q*ww,y),(x+q*ww,y+hh)],16 if q==.5 else 9,'#94703f') for q in(.25,.5,.75)]; P.line([(x,y+150),(x+ww,y+150)],10,'#94703f'); [P.fill(R(x+ww/2+s*34-8,y+hh*.55,16,130),'#fbe7a6',line=2.4) for s in(-1,1)]
    for x in(180,560,1750,2130): P.fill(R(x,200,170,420),'#4d6a78','#2c4354',tex=.05,line=4)
    return P.out()
def bank(cam):
    """760 wide, 320 high, back wall at z=-260 with the round hole of the vault, middle (0,128), radius 96"""
    d=np.zeros((H,W,3),np.float32); d[:]=(30,42,58); F=cached('bfloor',bank_floor); q=F.shape[0]//4; hang(d,cam,'bceil',cached('bceil',bank_ceil),(-380,320,-260),(760,0,0),(0,0,520))
    if cam.p[2]<250 and cam.f[2]>-.3: B2=cached('bfront',bank_front); k_=B2.shape[1]//4; [hang(d,cam,'bfr%d'%i,B2[:,i*k_:(i+1)*k_],(380-i*190,320,260),(-190,0,0),(0,-320,0)) for i in range(4)]
    for i in range(4): hang(d,cam,'bfl%d'%i,F[i*q:(i+1)*q],(-380,0,-260+i*130),(760,0,0),(0,0,130))
    hang(d,cam,'bback',cached('bback',bank_back),(-380,320,-260),(760,0,0),(0,-320,0)); L=bank_side(1); Rr=bank_side(0); k=L.shape[1]//3
    for i in range(3): hang(d,cam,'bsl%d'%i,L[:,i*k:(i+1)*k],(-380,320,260-i*173.3),(0,0,-173.3),(0,-320,0)); hang(d,cam,'bsr%d'%i,Rr[:,i*k:(i+1)*k],(380,320,-260+i*173.3),(0,0,173.3),(0,-320,0))
    return np.clip(d,0,255).astype(np.uint8)
# ------------------------------------------------ inside
def boxes(seed,w_,h_,c=('#7f95a8','#4a5c78'),door=0):
    def fn():
        w,h=int(w_*Q),int(h_*Q); P=Pt(w,h,seed); rng=np.random.default_rng(seed); P.fill(R(0,0,w,h),'#5a6c84','#364560',tex=.05); bw,bh=104,78
        for j in range(int(h/bh)+1):
            for i in range(int(w/bw)+1):
                x,y=i*bw,j*bh; P.fill(R(x+3,y+3,bw-6,bh-6),c[0] if rng.random()>.14 else '#93a9b6',c[1],tex=.06,line=2.2,lc='#1b2238'); P.fill(ring_(x+bw*.76,y+bh*.5,8,10),'#e2c06a','#94703f',line=1.6); P.fill(R(x+16,y+20,34,13),'#dfe4d8','#aab4b8',line=1.4)
        if door: cx,cy=w/2,h-128*Q; P.fill(ring_(cx,cy,112*Q),'#a9b8c4','#5e6f86',tex=.05,line=4); P.fill(ring_(cx,cy,98*Q),'#6b7c92','#3c4a64',tex=.05,line=4); P.fill(ring_(cx,cy,92*Q),'#8fa2b4','#54657e',tex=.05,line=3); [P.fill(R(cx+math.cos(a)*70*Q-16,cy+math.sin(a)*70*Q-16,32,32),'#c3ced4','#6b7c92',line=2.4) for a in np.linspace(0,6.283,9)[:-1]]; P.fill(ring_(cx,cy,34*Q),'#c9a552','#7a5a40',tex=.05,line=3.4); P.fill(ring_(cx,cy,22*Q),'#e2c06a','#94703f',line=3)
        P.air(w/2,h*.45,700,520,'#d6f0ff',.24); P.air(0,h,760,700,'#141a34',.5); P.air(w,h,760,700,'#141a34',.5); return P.out()
    return cached('vbox%d'%seed,fn)
def vfloor():
    w,h=1000,1000; P=Pt(w,h,97); P.fill(R(0,0,w,h),'#6d8096','#44546e',tex=.06); [P.fill(R(i*125+3,j*125+3,119,119),'#7c90a4','#4c5d78',tex=.05,line=1.8,lc='#26304a') for i in range(8) for j in range(8)]; P.air(w/2,h*.4,420,360,'#e0f4ff',.32); return P.out()
def vault(cam,to_door=0):
    """400 wide, 280 high, 400 deep. to_door: we look at the inside of the round door"""
    d=np.zeros((H,W,3),np.float32); d[:]=(26,32,54); F=cached('vfloor',vfloor); q=F.shape[0]//4
    for i in range(4): hang(d,cam,'vfl%d'%i,F[i*q:(i+1)*q],(-200,0,-200+i*100),(400,0,0),(0,0,100)); hang(d,cam,'vce%d'%i,F[i*q:(i+1)*q],(-200,280,-200+i*100),(400,0,0),(0,0,100),dark=.62)
    hang(d,cam,'vb%d'%to_door,boxes(91+to_door,400,280,door=to_door),(-200,280,-200),(400,0,0),(0,-280,0)); L=boxes(94,400,280); k=L.shape[1]//2
    for i in range(2): hang(d,cam,'vl%d'%i,L[:,i*k:(i+1)*k],(-200,280,200-i*200),(0,0,-200),(0,-280,0)); hang(d,cam,'vr%d'%i,L[:,i*k:(i+1)*k],(200,280,-200+i*200),(0,0,200),(0,-280,0))
    return np.clip(d,0,255).astype(np.uint8)
# ------------------------------------------------ under the road
PIPE=[(90,430),(90,330),(120,300),(400,300),(430,270),(430,170),(460,140),(720,140),(750,170),(750,300),(780,330),(1000,330),(1030,300),(1030,120),(1060,90),(1330,90),(1360,120),(1360,430)]
BR=[[(750,300),(750,430)],[(430,170),(430,-10)],[(1030,300),(1030,430)],[(1000,330),(1000,330)]]
def under_():
    s_=2.4; w,h=int(1500*s_),int(440*s_); P=Pt(w,h,101); rng=np.random.default_rng(12); T=lambda p:(p[0]*s_,h-p[1]*s_)
    P.fill(R(0,0,w,h),'#7c4a44','#3a2440',tex=.12)
    for k,(y,c) in enumerate(((150,'#8f5a48'),(430,'#6a3d46'),(720,'#4f2f44'))): P.fill([(0,y+rng.uniform(-20,20),1),*[(x,y+rng.uniform(-26,26)) for x in range(160,w,220)],(w,y,1),(w,y+190,1),*[(x,y+190+rng.uniform(-26,26)) for x in range(w-160,0,-220)],(0,y+190,1)],c,tex=.12)
    P.fill(R(0,0,w,52),'#56566c','#3c3a54',tex=.08,line=3.4); P.fill(R(0,52,w,22),'#a9806a','#6d4a50',tex=.10,line=2)
    for _ in range(70):
        x,y,r=rng.uniform(0,w),rng.uniform(110,h),rng.uniform(9,34); P.fill([(x+math.cos(a)*r*rng.uniform(.8,1.2),y+math.sin(a)*r*.7*rng.uniform(.8,1.2)) for a in np.linspace(0,5.4,7)],('#9a7264','#6d5866','#b38a72')[int(rng.integers(0,3))],'#43304a',tex=.06,line=2)
    for x,y in((560,820),(1900,260),(2850,860)): P.fill([(x,y-16),(x+110,y-22),(x+130,y-40),(x+156,y-26),(x+146,y),(x+156,y+22),(x+130,y+36),(x+110,y+16),(x,y+12),(x-22,y+34),(x-46,y+20),(x-34,y),(x-48,y-22),(x-22,y-38)],'#eadfc6','#a8948c',tex=.04,line=2.6)
    def pipe(Z,lw=1.):
        mk=np.zeros((h,w),np.uint8); cv2.polylines(mk,[np.round(np.array([T(p) for p in Z],float)*16).astype(np.int32)],False,255,int(104*s_/2.4),cv2.LINE_AA,4); P.L.a[mk>90]=0
        q=np.array([T(p) for p in Z],float); q=curve([tuple(v) for v in q],False)[0] if 0 else q
        for wd,c in((104,'#191326'),(97,'#7f93a0'),(82,'#191326'),(76,'#2f4256')): cv2.polylines(P.a,[np.round(q*16).astype(np.int32)],False,tuple(float(v) for v in hx(c)),int(wd*s_/2.4*lw),cv2.LINE_AA,4); 
        cv2.polylines(P.a,[np.round((q+[0,-17])*16).astype(np.int32)],False,tuple(float(v) for v in hx('#3d566a')),int(20*s_/2.4),cv2.LINE_AA,4)
    [pipe(z) for z in BR[:3]]; pipe(PIPE)
    for (a,b) in zip(PIPE[:-1],PIPE[1:]):
        L_=math.dist(a,b)
        if L_>80:
            for t in((.2,.8) if L_>160 else (.5,)): x,y=T((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)); v=abs(b[1]-a[1])>abs(b[0]-a[0]); P.fill(R(x-(62 if v else 13),y-(13 if v else 62),124 if v else 26,26 if v else 124),'#93a7b0','#56687e',tex=.05,line=3); P.fill(R(x-(38 if v else 15),y-(15 if v else 38),76 if v else 30,30 if v else 76),'#2f4256') 
    P.al[:]=1; P.air(w*.5,0,2600,240,'#f0a070',.25); P.air(w*.5,h,2600,300,'#140c24',.5); return P.out()
def under(cam):
    d=np.zeros((H,W,3),np.float32); d[:]=(48,28,54); U=cached('under',under_); k=U.shape[1]//5
    for i in range(5): hang(d,cam,'un%d'%i,U[:,i*k:(i+1)*k],(i*300,440,0),(300,0,0),(0,-440,0))
    return np.clip(d,0,255).astype(np.uint8)
def along(t,Z=PIPE):
    """a point on the pipe, t in units of length, and which way it goes"""
    for a,b in zip(Z[:-1],Z[1:]):
        L_=math.dist(a,b)
        if t<=L_ or (a,b)==(Z[-2],Z[-1]): u=t/L_; return V(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,0),nz(V(b[0]-a[0],b[1]-a[1],0))
        t-=L_
PLEN=sum(math.dist(a,b) for a,b in zip(PIPE[:-1],PIPE[1:]))
# ------------------------------------------------ somebody's bathroom, and a cell
def bath_():
    w,h=1500,1000; P=Pt(w,h,111); rng=np.random.default_rng(4)
    for r in range(16):
        for c in range(18): P.fill(R(c*88+(r%2)*44-44,r*66,85,63),('#bfe0e6','#a9d2dc','#d2ecec')[int(rng.integers(0,3))],'#7fb0c6',tex=.05,line=1.4,lc='#5b8ea8')
    P.fill(R(0,560,w,34),'#e87a8c','#a84c70',tex=.05,line=2.6); P.fill([(0,0,1),(230,0,1),(260,200),(220,420),(270,700),(230,1000,1),(0,1000,1)],'#f2b84c','#b5704a',tex=.05,line=3.4); [P.line([(40+k*58,0),(56+k*52,400),(34+k*56,1000)],2,'#9a5a40',1) for k in range(4)]; P.air(w*.6,h*.3,560,460,'#ffffff',.35); P.air(w,h,760,600,'#3a4a84',.35); return P.out()
def bath(cam):
    d=np.zeros((H,W,3),np.float32); d[:]=(150,190,206); hang(d,cam,'bath',cached('bath',bath_),(-260,300,-60),(520,0,0),(0,-347,0)); return np.clip(d,0,255).astype(np.uint8)
def cell_():
    w,h=1400,900; P=Pt(w,h,121); rng=np.random.default_rng(6); P.fill(R(0,0,w,h),'#6d7590','#41466a',tex=.08); bricks(P,0,0,w,h,('#8189a2','#747c98','#9098ac','#33385a'),rng,n=420,bh=34); P.fill(R(560,130,280,210),'#2b2a48','#e07a5c',tex=.04,line=5); [P.fill(R(590+i*58,126,18,218),'#454a66','#262a44',line=2.6) for i in range(5)]; P.fill([(560,340,1),(840,340,1),(1010,900,1),(420,900,1)],'#ffb884',a=.20,soft=14); P.air(0,h,700,700,'#171a36',.55); P.air(w,h,700,700,'#171a36',.55); return P.out()
def cell(cam):
    d=np.zeros((H,W,3),np.float32); d[:]=(40,42,66); F=cached('vfloor',vfloor); q=F.shape[0]//2; C=cached('cell',cell_)
    for i in range(2): hang(d,cam,'cfl%d'%i,F[i*q:(i+1)*q],(-210,0,-160+i*160),(420,0,0),(0,0,160),dark=.74)
    hang(d,cam,'cell',C,(-210,270,-160),(420,0,0),(0,-270,0)); hang(d,cam,'cella',C[:,:500],(-210,270,160),(0,0,-320),(0,-270,0),dark=.7); hang(d,cam,'cellb',C[:,900:],(210,270,-160),(0,0,320),(0,-270,0),dark=.7); return np.clip(d,0,255).astype(np.uint8)
if __name__=='__main__':
    from model import Cam
    L=[bank(Cam((0,110,420),(0,130,-100),46)),bank(Cam((-150,40,200),(120,170,-200),58,roll=4)),vault(Cam((0,120,190),(0,120,-100),60)),vault(Cam((-60,60,190),(30,140,-100),60,roll=-4),1),under(Cam((420,215,560),(420,215,0),44)),under(Cam((1050,215,560),(1050,215,0),44)),bath(Cam((0,150,240),(0,150,0),46)),cell(Cam((0,120,270),(0,120,0),50))]
    L=[cv2.resize(i,(960,540),interpolation=cv2.INTER_AREA) for i in L]; cv2.imwrite('/tmp/act3_sets3.jpg',cv2.cvtColor(np.vstack([np.hstack(L[i:i+2]) for i in range(0,8,2)]),cv2.COLOR_RGB2BGR),[1,90])
