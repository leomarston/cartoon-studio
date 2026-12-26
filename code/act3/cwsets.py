"""a car wash in the desert, open all night"""
from sets7 import *
NG=('#16204e','#2c3a78','#5a5296','#a8689a','#ee9a86')
def cw_sky():
    w,h=2600,1300; P=Pt(w,h,301); hs=[0,330,640,900,1100]; [P.fill(R(0,hs[i],w,hs[i+1]-hs[i]+4),NG[i],NG[i+1],tex=.03) for i in range(4)]; P.fill(R(0,1096,w,210),NG[4],'#f6c08c',tex=.02); rng=np.random.default_rng(3); P.air(1500,300,900,170,'#8a86c8',.30); P.air(1900,240,420,90,'#c0a8d8',.24)
    for _ in range(320): x,y=rng.uniform(0,w),rng.uniform(0,820)**1.0; r=rng.choice([1.4,1.8,2.4,3.4],p=[.45,.3,.18,.07]); P.fill(ring_(x,y,r,7),'#fff6dc' if rng.random()<.8 else '#bfe0ff')
    for _ in range(7): x,y=rng.uniform(100,w-100),rng.uniform(60,520); [P.fill([(x-d,y),(x,y-2.2),(x+d,y),(x,y+2.2)] if a==0 else [(x,y-d),(x+2.2,y),(x,y+d),(x-2.2,y)],'#fffbe8') for a,d in((0,15),(1,19))]
    for _ in range(6): x,y,l=rng.uniform(0,w),rng.uniform(820,1010),rng.uniform(240,520); P.fill([(x-l,y),(x-l*.4,y-16),(x+l*.3,y-22),(x+l,y),(x+l*.2,y+12),(x-l*.5,y+10)],'#c77a9c',a=.6,soft=3)
    P.al[:]=1; return P.out(1.6)
def cw_mesa(k=0):
    w,h=2600,420; P=Pt(w,h,310+k); c=(('#8a4a72','#5e3a6c'),('#5c3666','#3c2a5a'))[k]; rng=np.random.default_rng(5+k); L=[(0,h,1),(0,250+40*k,1)]; x=0
    while x<w: 
        g=rng.uniform(120,320); L+=[(x+g*.4,250+40*k+rng.uniform(-10,24),1)]; x+=g
        if x<w-300: mw=rng.uniform(160,420); mh=rng.uniform(90,220)*(1-.25*k); L+=[(x,262+40*k,1),(x+34,262+40*k-mh*.55,1),(x+44,262+40*k-mh,1),(x+44+mw*.5,262+40*k-mh-rng.uniform(-8,10),1),(x+44+mw,262+40*k-mh+rng.uniform(0,14),1),(x+60+mw,262+40*k-mh*.5,1),(x+110+mw,266+40*k,1)]; x+=mw+120
    L+=[(w,262+40*k,1),(w,h,1)]; P.fill(L,*c,tex=.06,line=3,lc='#3a2450')
    for i in range(1,len(L)-6,1):
        if len(L[i])>2 and rng.random()<.35: P.line([(L[i][0]+10,L[i][1]+14),(L[i][0]+16,L[i][1]+70)],2.2,'#4a2c5c')
    return P.out(1.4)
def cw_sand():
    w,h=2000,1200; P=Pt(w,h,320); P.fill(R(0,0,w,h),'#9a5f7c','#6a4674',tex=.09); rng=np.random.default_rng(6)
    for _ in range(26): x,y,l=rng.uniform(0,w),rng.uniform(20,h),rng.uniform(80,260); P.line([(x,y),(x+l*.4,y-8),(x+l,y+4)],2.4,'#7a4a72',.2)
    for _ in range(60): x,y=rng.uniform(0,w),rng.uniform(0,h); P.fill([(x,y),(x+9,y-7),(x+20,y-3),(x+22,y+6),(x+6,y+8)],'#b47a8a','#7a4e70',line=1.8,lc='#4a2c5c')
    return P.out()
def cw_road():
    w,h=2400,420; P=Pt(w,h,322); P.fill(R(0,0,w,h),'#5c5278','#453e66',tex=.07); [P.fill(R(0,y,w,10),'#e8c98a',a=.8) for y in(26,h-40)]; [P.fill(R(40+i*300,h/2-6,170,13),'#f0dca0',a=.9) for i in range(8)]; rng=np.random.default_rng(4)
    for _ in range(9): x,y=rng.uniform(0,w),rng.uniform(40,h-40); P.line([(x,y),(x+40,y+12),(x+70,y-6),(x+120,y+8)],2.6,'#352e54')
    return P.out()
BW,BH=760,270                                              # the building, in centimetres
def cw_front():
    s=2.2; w,h=int(BW*s),int(BH*s)+60; P=Pt(w,h,330); y0=60; X=lambda x:(x+BW/2)*s; Y=lambda y:h-y*s
    P.fill(R(0,Y(218),w,218*s),'#8fcfb6','#5a9a96',tex=.05,line=5); rng=np.random.default_rng(9)
    for i in range(6): P.line([(0,Y(30+i*34)),(w,Y(30+i*34))],1.6,'#4f8c8c')
    P.fill(R(0,Y(66),w,30*s),'#f0a0b0','#c4708e',tex=.05,line=3); P.fill(R(0,Y(14),w,14*s),'#5a4a74','#443a62',line=3)
    P.fill([(-10,Y(262),1),(w+10,Y(262),1),(w+10,Y(214),1),(-10,Y(214),1)],'#f6e2c4','#d8a8a4',tex=.05,line=5); P.fill(R(0,Y(222),w,10*s),'#e8647a','#b04668',line=3)
    [P.fill(ring_(X(-350+i*41),Y(240),7*s*.5,12),'#fff0a8','#ffcf6a',line=2.4) for i in range(18)]
    # the tunnel mouth, and the little office
    P.fill([(X(20),Y(0),1),(X(20),Y(150)),(X(34),Y(184)),(X(70),Y(200)),(X(230),Y(200)),(X(266),Y(184)),(X(280),Y(150)),(X(280),Y(0),1)],'#fbe9cc','#e0b0a8',tex=.04,line=5); hole=[(X(38),Y(0),1),(X(38),Y(146)),(X(50),Y(172)),(X(76),Y(184)),(X(224),Y(184)),(X(250),Y(172)),(X(262),Y(146)),(X(262),Y(0),1)]
    P.fill(R(X(-300),Y(176),190*s,96*s),'#fbe9cc','#d8a8a0',line=5); P.fill(R(X(-290),Y(168),170*s,80*s),'#ffdf90','#f2a860',tex=.05,line=4); P.line([(X(-205),Y(168)),(X(-205),Y(88))],7,'#d8a8a0'); P.fill(R(X(-310),Y(82),210*s,9*s),'#fbe9cc','#d0989a',line=4)
    [P.fill([(X(-312+i*24),Y(196),1),(X(-288+i*24),Y(196),1),(X(-284+i*24.4),Y(166),1),(X(-296+i*24.4),Y(160)),(X(-308+i*24.4),Y(166),1)],'#e8647a' if i%2 else '#fbf0dc','#b04668' if i%2 else '#d8b8b4',line=3) for i in range(9)]
    P.fill(R(X(-272),Y(150),30*s,62*s),'#c87a5c',a=.5); P.fill(ring_(X(-160),Y(120),13*s,16),'#c87a5c',a=.5); [P.fill(R(X(-86+i*14),Y(64-i*0),9*s,64*s),'#b8c4d4','#7c88a8',line=3) for i in range(2)]; P.fill(R(X(302),Y(120),46*s,106*s),'#e8647a','#a83e60',line=4); P.fill(R(X(309),Y(112),32*s,30*s),'#fbe9cc','#d8a8a0',line=3); P.line([(X(314),Y(70)),(X(336),Y(70))],5); P.line([(X(325),Y(70)),(X(325),Y(30)),(X(345),Y(20)),(X(352),Y(60))],6,'#2c2440')
    a=P.out(); m=np.zeros((h,w),np.uint8); q=curve(hole,True)[0]; cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4); a[...,3]=np.minimum(a[...,3],255-m); L=Sheet(w,h); L.shape(hole,None,5); e=L.a[...,3]>40; a[e]=np.dstack([L.a[...,:3],L.a[...,3]])[e]; a[:Y_(h,262,s)]=0 if False else a[:Y_(h,262,s)]; return a
def Y_(h,y,s): return max(0,int(h-y*s)-6)
def cw_sign(on=1):
    w,h=560,1240; P=Pt(w,h,340+on); P.fill(R(w/2-13,470,26,h-470),'#8a92b4','#5a6088',tex=.05,line=5); [P.fill(R(w/2-26,h-60,52,60),'#5a6088',line=5)]; c=('#ff8ab0','#ffd0dc') if on else ('#8a5878','#6e4a6c'); d=('#8af0e0','#e0fffa') if on else ('#4a7484','#3e6474')
    P.fill(ring_(w/2,270,236,40),'#2a2452','#1c1840',tex=.04,line=8); P.fill(ring_(w/2,270,214,40),'#372e66','#241e4c',tex=.04)
    def tube(L,c,wd=13): P.line(L,wd+7,c[0],.02); P.line(L,wd*.45,c[1],.02)
    a=np.linspace(0,6.283,30); tube([(w/2+math.cos(t)*200,270+math.sin(t)*200) for t in a],c); tube([(130,330),(140,290),(190,280),(232,230),(330,228),(372,280),(424,292),(430,334),(130,334)],d); [tube([(x+math.cos(t)*30,336+math.sin(t)*30) for t in np.linspace(0,6.283,16)],d,9) for x in(196,366)]; tube([(208,276),(240,244),(278,244),(278,278)],d,7); tube([(292,278),(292,244),(322,244),(350,278)],d,7)
    [tube([(x+math.cos(t)*r,y+math.sin(t)*r) for t in np.linspace(0,6.283,16)],c,7) for x,y,r in((190,176,24),(250,140,17),(306,170,30),(368,190,15))]; return P.out(1.2)
def cw_tile(s=1):
    w,h=1800,560; P=Pt(w,h,350+s); P.fill(R(0,0,w,h),'#a8dcc8','#6fb0ac',tex=.05); [P.line([(i*60,60),(i*60,h)],1.5,'#5c9c9c') for i in range(31)]; [P.line([(0,60+j*50),(w,60+j*50)],1.5,'#5c9c9c') for j in range(11)]; P.fill(R(0,330,w,46),'#f0a0b0','#cc7a94',line=3); P.fill(R(0,0,w,62),'#3f7a86','#2f5f74',line=4); [P.fill(R(0,y,w,16),'#d8dce6','#8c94b0',line=3) for y in(84,116)]; [P.fill(R(120+i*300,78,26,62),'#e8647a','#a83e60',line=3) for i in range(6)]
    for i in range(3): x=240+i*560; P.fill(R(x,190,130,96),'#ffdf90','#ffb870',tex=.03,line=4); P.air(x+65,238,240,190,'#ffd890',.20)
    P.fill(R(0,h-40,w,40),'#3f5a74','#2c4460',line=3); return P.out()
def cw_floor():
    w,h=900,1800; P=Pt(w,h,356); P.fill(R(0,0,w,h),'#6a84a0','#4c6288',tex=.07); [P.line([(0,i*120),(w,i*120)],2.4,'#3c5074') for i in range(16)]; P.fill(R(w/2-40,0,80,h),'#3a4668','#2c3656',line=4); [P.fill(R(w/2-30,20+i*60,60,30),'#8c98b4','#5c6888',line=2.4) for i in range(30)]; rng=np.random.default_rng(3); [P.fill(ring_(rng.uniform(60,w-60),rng.uniform(0,h),rng.uniform(30,90),14,.5),'#9ec4d8',a=.45) for _ in range(14)]; return P.out()
def cw_ceil(): w,h=900,1800; P=Pt(w,h,358); P.fill(R(0,0,w,h),'#34607a','#28486a',tex=.06); [P.fill(R(120,60+i*300,w-240,60),'#fff4c8','#ffe6a0',line=4) for i in range(6)]; [P.fill(R(x,0,22,h),'#8c98b4','#5c6888',line=3) for x in(60,w-90)]; return P.out()
def cw_rooftop(): w,h=1700,700; P=Pt(w,h,360); P.fill(R(0,0,w,h),'#7a6a94','#5a4e7c',tex=.07); [P.line([(0,i*110),(w,i*110)],2.2,'#4a4068') for i in range(7)]; P.fill(R(0,h-50,w,50),'#f6e2c4','#d8a8a4',line=4); return P.out()
def cworld(cam,on=1,sky=1,bld=1,sg=1):
    """outside. the road runs across, the wash stands behind it"""
    d=np.zeros((H,W,3),np.float32); d[:]=(44,58,120); fw=nz(V(cam.f[0],0,cam.f[2])); rt=np.cross(fw,[0,1,0]); 
    c=cam.p+fw*9000; hang(d,cam,'cwsky',cached('cwsky',cw_sky),c-rt*9800+V(0,8600,0),rt*19600,V(0,-9800,0)); c=cam.p*V(1,0,1)*V(.96,0,.96)+fw*6000; hang(d,cam,'cwm0',cached('cwm0',lambda:cw_mesa(0)),c-rt*6200+V(0,1100,0),rt*12400,V(0,-1500,0)); c=cam.p*V(1,0,1)*V(.88,0,.88)+fw*3400; hang(d,cam,'cwm1',cached('cwm1',lambda:cw_mesa(1)),c-rt*3700+V(0,480,0),rt*7400,V(0,-900,0))
    S9=cached('cwsand',cw_sand); [hang(d,cam,'cwsand',S9,(x,-1,z if i%2 else z+1200),(1800,0,0),(0,0,1200 if i%2 else -1200)) for i,z in enumerate((-3000,-1800,-600,600,1800,3000)) for x in(-3600,-1800,0,1800,3600,5400,7200)]; Rd=cached('cwroad',cw_road); [hang(d,cam,'cwroad',Rd,(x,0,130),(1500,0,0),(0,0,270)) for x in(-3750,-2250,-750,750,2250,3750,5250,6750,8250)]
    Fl=cached('cwfl',cw_floor); hang(d,cam,'cwfl',Fl,(38,.4,-1100),(224,0,0),(0,0,1230)) if bld else None
    if bld:
        T=cached('cwtile1',lambda:cw_tile(1)); hang(d,cam,'cwtile1',T,(38,184,-900),(0,0,700),(0,-184,0),dark=.75); hang(d,cam,'cwtile1',T,(262,184,-200),(0,0,-700),(0,-184,0),dark=.62); hang(d,cam,'cwcl',cached('cwcl',cw_ceil),(38,184,-900),(224,0,0),(0,0,700),dark=.8)
        if sg: hang(d,cam,'cwsign%d'%on,cached('cwsign%d'%on,lambda:cw_sign(on)),(-560,520,-150),(235,0,0),(0,-520,0))
        F=cached('cwfront',cw_front); h_=F.shape[0]/2.2; hang(d,cam,'cwfront',F,(-BW/2,h_,-200),(BW,0,0),(0,-h_,0))
    return np.clip(d,0,255).astype(np.uint8)
def ctun(cam,z0=260,z1=-900,dk=1.):
    """inside: 300 wide, 240 high"""
    d=np.zeros((H,W,3),np.float32); d[:]=(24,28,60); L=z0-z1; hang(d,cam,'cwsky',cached('cwsky',cw_sky),(-420,460,z1-160),(840,0,0),(0,-520,0)); hang(d,cam,'cwsand',cached('cwsand',cw_sand),(-420,-.5,z1-160),(840,0,0),(0,0,170)); T=cached('cwtile1',lambda:cw_tile(1)); hang(d,cam,'cwfl',cached('cwfl',cw_floor),(-150,0,z1),(300,0,0),(0,0,L),dark=dk); hang(d,cam,'cwcl',cached('cwcl',cw_ceil),(-150,240,z1),(300,0,0),(0,0,L),dark=dk); hang(d,cam,'cwtile1',T,(-150,240,z1),(0,0,L),(0,-240,0),dark=dk); hang(d,cam,'cwtile1',T,(150,240,z0),(0,0,-L),(0,-240,0),dark=dk*.9); return np.clip(d,0,255).astype(np.uint8)

def cw_side():
    w,h=1500,656; P=Pt(w,h,371); P.fill(R(0,130,w,h-130),'#6fb0a4','#447f88',tex=.06,line=4); [P.line([(0,170+i*76),(w,170+i*76)],1.6,'#3a7078') for i in range(7)]; P.fill(R(0,480,w,66),'#cc7a94','#9c5674',line=3); P.fill(R(0,30,w,106),'#d8b4a8','#a87c90',line=4); P.fill(R(300,240,260,150),'#3a5a7c','#2c4468',line=4); P.fill(R(820,240,260,150),'#ffcf80','#e09a5a',line=4); return P.out()
def cw_chunk():
    w,h=1700,760; P=Pt(w,h,372); rng=np.random.default_rng(7); L=[(4,0,1),(w-4,0,1),(w-60,120)]; n=11; L+=[(w-60-(w-120)*i/n,150+440*math.sin(i/n*3.1416)**.8+rng.uniform(-50,60),1 if i%2 else 0) for i in range(1,n)]; L=[p if len(p)<3 or p[2] else p[:2] for p in L]; P.fill(L+[(50,120)],'#8a5674','#4a3058',tex=.09,line=6); P.fill(R(4,0,w-8,44),'#a86a86','#7a4e70',line=4); [P.line([(x,60),(x+20,140),(x-10,230)],3,'#4a2c50') for x in range(160,w-100,210)]; [P.fill([(x,y),(x+50,y-22),(x+96,y),(x+70,y+34),(x+14,y+30)],'#a06e88','#6e4868',line=3) for x,y in((260,190),(620,320),(980,210),(1290,280),(800,480))]; return P.out()
def cbuild(d,cam,T=(0,0,0),Rm=None,on=1,dep=420,sg=1,chunk=1,glow_=0):
    """the whole wash as one thing that can be picked up"""
    T=V(T); Rm=np.eye(3) if Rm is None else Rm; pv=V(0,0,-200); Q=lambda p:T+pv+Rm@(V(p)-pv); D=lambda v:Rm@V(v); F=cached('cwfront',cw_front); h_=F.shape[0]/2.2; L=[]
    add=lambda n,im,p,u,v,o=0,dk=1.:L.append((np.linalg.norm(Q(V(p)+V(u)/2+V(v)/2)-cam.p)+o,n,im,Q(p),D(u),D(v),dk)); T9=cached('cwtile1',lambda:cw_tile(1)); S9=cached('cwside',cw_side)
    z1=-200-dep; add('cwside',S9,(-380,262,-200),(0,0,-dep),(0,-262,0),0,.8); add('cwside',S9,(380,262,z1),(0,0,dep),(0,-262,0),0,.92); add('cwrf',cached('cwrf',cw_rooftop),(-380,262,z1),(760,0,0),(0,0,dep))
    add('cwtile1',T9,(38,184,z1),(0,0,dep),(0,-184,0),40,.75); add('cwtile1',T9,(262,184,-200),(0,0,-dep),(0,-184,0),40,.62); add('cwcl',cached('cwcl',cw_ceil),(38,184,z1),(224,0,0),(0,0,dep),40,.8); add('cwfl',cached('cwfl',cw_floor),(38,.4,z1),(224,0,0),(0,0,dep),60)
    if chunk: add('cwch',cached('cwch',cw_chunk),(-430,2,-150),(860,0,0),(0,-380,0),-30); add('cwch',cached('cwch',cw_chunk),(-430,2,z1),(860,0,0),(0,-380,0),30,.7); add('cwsand',cached('cwsand',cw_sand),(-430,-1,z1),(860,0,0),(0,0,dep+52),90)
    if sg: add('cwsign%d'%on,cached('cwsign%d'%on,lambda:cw_sign(on)),(-560+150,520,-160),(235,0,0),(0,-520,0),-60)
    add('cwfront',F,(-BW/2,h_,-200),(BW,0,0),(0,-h_,0),-20)
    for _,n,im,p,u,v,dk in sorted(L,key=lambda q:-q[0]): hang(d,cam,n,im,p,u,v,dark=dk)
    return Q
SPC=('#0d1234','#1c1f58','#3a2c72','#241c56')
def cw_space():
    w,h=2600,1500; P=Pt(w,h,380); [P.fill(R(0,i*375,w,380),SPC[i],SPC[(i+1)%4],tex=.03) for i in range(4)]; rng=np.random.default_rng(12); [P.air(x,y,rx,ry,c,a) for x,y,rx,ry,c,a in((700,500,700,240,'#6a4aa8',.42),(1700,900,800,260,'#3f6ab8',.36),(2000,360,420,200,'#c05a9c',.28),(420,1100,460,200,'#3a8aa0',.26))]
    for _ in range(420): P.fill(ring_(rng.uniform(0,w),rng.uniform(0,h),rng.choice([1.5,2,2.8,4],p=[.45,.3,.17,.08]),7),('#fff6dc','#fff6dc','#bfe0ff','#ffd0c0')[rng.integers(4)])
    for _ in range(12): x,y,d=rng.uniform(100,w-100),rng.uniform(80,h-80),rng.uniform(14,26); P.fill([(x-d,y),(x,y-2.6),(x+d,y),(x,y+2.6)],'#fffbe8'); P.fill([(x,y-d*1.3),(x+2.6,y),(x,y+d*1.3),(x-2.6,y)],'#fffbe8')
    P.al[:]=1; return P.out(1.6)
def space(cam,ox=0,oy=0): S9=cached('cwspace',cw_space); s=.86; x0=int((ox)%(S9.shape[1])); im=np.roll(S9[...,:3],-x0,1); y0=int(np.clip(210+oy,0,S9.shape[0]-H-1)); return im[y0:y0+H,300:300+W].copy()
