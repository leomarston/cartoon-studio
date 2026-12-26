"""an old family ghost, a haunted towel, and what a heron looks like in pink"""
from cwthings import *
SHT,SHTB,SHD,SHDB,PNK,PNKB,SCW,SCWB,FLA,FLAD,FLAW,HOLE=range(240,252)
GHP={SHT:('#f7f3fb','#c3bfe2',None),SHTB:('#8fb4e0','#6c8cc4',None),SHD:('#a89c98','#776a80',None),SHDB:('#7f8794','#5c6078',None),PNK:('#ffa6b8','#dc7898',None),PNKB:('#ee6f92','#c04c78',None),SCW:('#fbf4ea','#cdc4dc',None),SCWB:('#e4dcee','#b8aed0',None),FLA:('#ff98ac','#dc6888',None),FLAD:('#b43c68','#8c2c58',None),FLAW:('#ffd6dc','#e8a4b8',None),HOLE:('#241a2c','#241a2c',None)}
WHT,DTY,ROS=(SHT,SHTB),(SHD,SHDB),(PNK,PNKB)
PSH={SHTB:'#8fb4e0',SHDB:'#76808e',PNKB:'#ee6f92',SCWB:'#d4cce6'}
GF0=dict(open=1.,look=(0,0),es=1.,slant=0.,mw=4.,mh=5.,mo=1,wav=0,smile=0,gl=1)
EL=lambda x,y,a,b,n=21:[(x+math.cos(t)*a,y+math.sin(t)*b) for t in np.linspace(0,6.283,n+1)[:-1]]
def eyes2(K,fc,dx,a,b,y0,cl,w=1.):
    """two holes in a sheet. the lid is a straight cut, that is where all the acting is"""
    lx,ly=fc['look']; op=fc['open']; es=fc['es']
    for s in(-1,1):
        x=s*dx+lx*a*.55; y=y0+ly*a*.45
        if op<=.12: q=1 if fc.get('froh') else -1; K.line([(x-a*1.05,y-q*a*.30),(x,y+q*a*.36),(x+a*1.05,y-q*a*.30)],w*1.5); continue
        sl=fc['slant']*s; top=lambda u:y+b*es*(op*2-1)+sl*u*a*es
        P_=[(x+math.cos(t)*a*es,min(y+math.sin(t)*b*es,top(math.cos(t)) if op<.97 or sl else 1e9)) for t in np.linspace(0,6.283,33)[:-1]]; K.fill(P_,'#241a2c')
        if op<.97 or sl: K.line([(x-a*1.25*es,top(-1.25)+.3),(x+a*1.25*es,top(1.25)+.3)],w*1.15,taper=False)
        if fc.get('gl',1): K.fill(EL(x-a*.30*es,min(y+b*.42*es,top(-.3)-b*.36*es),a*.26*es,b*.2*es,11),'#fffdf6')
def mouth2(K,fc,y0,k=1.):
    lx,ly=fc['look']; x0=lx*3.4*k; y=y0+ly*3*k
    if fc['mo']==1: K.fill(EL(x0,y-fc['mh']*.35,fc['mw'],fc['mh']),'#241a2c'); (K.fill(EL(x0,y-fc['mh']*.95,fc['mw']*.62,fc['mh']*.34),'#d8587a') if fc['mh']>8 else None)
    elif fc['mo']==2: K.line([(x0+q*k,y+1.8*k*math.sin(q*1.05)*fc['wav']+fc['smile']*(q*q*.05-1.5)*k) for q in np.linspace(-8,8,17)],1.35*k)
    elif fc['mo']==3: K.fill([(x0-9*k,y+3*k,1),(x0,y+1.6*k),(x0+9*k,y+3*k,1),(x0+6*k,y-6*k),(x0,y-8.4*k),(x0-6*k,y-6*k)],'#241a2c')
def ghost(m,o,R=None,k=1.,g=0,face={},mat=WHT,ar=(-40,46,16),al=(40,46,16),lean=(0,0),sq=1.,wave=1.,dirt=0.,tag='gh',lab=1,hem=1.,clean=None):
    """good linen, four hundred years old. o is the middle of the hem"""
    R=np.eye(3) if R is None else R; o=V(o); w=1/math.sqrt(max(.2,sq)); f=lambda x,y,z:o+R@V(x*k*w,y*k*sq,z*k*w); fc={**GF0,**face}; A,B=mat; S=lambda a:3.4*wave*math.sin(a*2+g*.42)+1.8*wave*math.sin(a*3-g*.3)
    bd=lambda y:(lean[0]*(1-min(1,y/80.))**1.6,lean[1]*(1-min(1,y/80.))**1.6); gr=m.grp(); hd=[m.ell(f(0,84,0),R,(28*k*w,29*k*sq,26*k*w),A,tag,'b',gr,0)]; ys=(76,56,38,26); rs=(27.4,28.5,30.5,33*hem); bod=[]
    for i in range(3): a,b=bd(ys[i]),bd(ys[i+1]); bod.append(m.cone(f(a[0],ys[i],a[1]),f(b[0],ys[i+1],b[1]),rs[i]*k*w,rs[i+1]*k*w,A,tag,'b',gr,3*k,1,.92))
    n=9; b0,b1=bd(27),bd(6)
    for i in range(n): a=(i+.5)/n*6.283; y1=5+S(a)+(5 if i%2 else 0); bod.append(m.cone(f(b0[0]+math.sin(a)*26*hem,30,b0[1]+math.cos(a)*23.5*hem),f(b1[0]+math.sin(a)*(33+S(a+1)*.5)*hem,y1,b1[1]+math.cos(a)*30*hem),13*k*w,6.6*k*w,A,tag,'b',gr,2.4*k))
    for s,t in((-1,ar),(1,al)):
        t=V(t); sh=V(s*20,64,4); md=(sh+t)/2+V(0,2,0); m.chain([f(*sh),f(*md),f(*t)],[12*k,9.4*k,6.4*k],A,tag,'b',gr,6*k); u=nz(t-sh); m.cone(f(*(t+u*2)),f(*(t+u*3+V(0,-13-4*math.sin(g*.42+s),0))),6.*k,2.6*k,A,tag,'b',gr,4*k)
    r=random.Random(12); D_=[]
    for i in range(15): D_.append((r.uniform(-44,44),r.uniform(8,66) if i%4 else r.uniform(96,108),r.uniform(3.5,8.5),r.uniform(0,6)))
    def cloth(K):
        for y,th in((21.5,2.5),(15.4,.8)): q=[(x,y-3.2+1.7*math.sin(x*.10+g*.3)*wave) for x in np.linspace(-56,56,25)]; K.fill([(a,b+th,1 if j in(0,24) else 0)[:2] for j,(a,b) in enumerate(q)]+[(a,b-th) for a,b in q[::-1]],PSH[B])
        K.fill([(-25,52,1),(-12,50,1),(-13,38,1),(-26,40,1)],PSH[B]); K.line([(-25,52,1),(-12,50,1),(-13,38,1),(-26,40,1),(-25,52,1)],.6,taper=False); [K.line([(x-1.6,y),(x+1.6,y+.4)],.6,taper=False) for x,y in((-26,48),(-26.6,44),(-12.4,46),(-12.8,42))]
        if dirt>0:
            for x,y,s,q in D_: K.fill([(x+math.cos(t)*s*1.5*dirt*(1+.3*math.sin(t*3+q)),y+math.sin(t)*s*dirt*(1+.3*math.cos(t*2+q))) for t in np.linspace(0,5.8,11)],'#6a5a58')
        if clean: (x0,y0),(x1,y1),t=clean; x1,y1=x0+(x1-x0)*t,y0+(y1-y0)*t; K.fill([(x0-5,y0),(x0-2,y0+3.4),((x0+x1)/2,(y0+y1)/2+4.4),(x1,y1+3.6),(x1+4,y1+.6),(x1,y1-3),((x0+x1)/2,(y0+y1)/2-2.6),(x0-2,y0-3)],'#fbf8ff')
    allp=hd+bod; m.decals.append(dict(o=f(0,0,0),R=R,prims=allp,draw=cloth,obj=tag,mats=[A],far=70*k,sc=k,wrap=34.)) if sq>.7 else None
    m.decals.append(dict(o=f(0,84,0),R=R,prims=allp,draw=lambda K:(eyes2(K,fc,10.4,6.2,9.6,3.,A,1.),mouth2(K,fc,-14.5)),obj=tag,mats=[A],far=70*k,sc=k*(1 if sq>.8 else sq**.5)))
    if lab: b=bd(18); q=f(31+b[0],19+S(1.5)*.8,14+b[1]); m.box(q+R@V(7,-1,3)*k,R@rot(18,0,-10+6*math.sin(g*.4)),(8*k,5.4*k,.9*k),.6*k,EYEW,tag+'la','l',None,0)
    if dirt>0: m.ell(f(9,112,5),R@rot(20,10,30),(9*k,1.6*k,4.6*k),SPNH,tag+'lf','l',None,0); m.cone(f(14,114,6),f(20,119,8),.9*k,.7*k,SPNH,tag+'lf','s',None,0)
    return f
def heap(m,o,R=None,k=1.,g=0,face={},mat=ROS,tag='gh',up=0.):
    """without the haunting it's only a sheet"""
    R=np.eye(3) if R is None else R; o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); A,B=mat; fc={**GF0,**face}; r=random.Random(4); gr=m.grp(); m.ell(f(0,10+up*.5,0),R,(46*k,(16+up*.5)*k,34*k),A,tag,'b',gr,0); m.ell(f(-4,20+up,4),R,(27*k,(17+up*.4)*k,22*k),A,tag,'b',gr,10*k)
    for i in range(12): a=i/12*6.283; m.ell(f(math.sin(a)*(52+r.uniform(-8,10)),5,math.cos(a)*(36+r.uniform(-5,7))),R@rot(math.degrees(a)),(11*k,6.4*k,15*k),A,tag,'b',gr,7*k)
    m.chain([f(math.sin(a)*(57+4*math.sin(a*5)),6+1.5*math.sin(a*7),math.cos(a)*(43+3*math.sin(a*4))) for a in np.linspace(-1.9,1.9,25)],[2.4*k]*25,B,tag,'st',None,0); [m.chain([f(x0,26+up*.8-abs(x0)*.25,20),f(x0*1.35,15,31),f(x0*1.6,7,41)],[1.*k,1.6*k,.7*k],B,tag,'fo%d'%x0,None,0) for x0 in(-24,17,30)]
    m.decals.append(dict(o=f(-4,22+up,0),R=R,prims=[i for i,c in enumerate(m.P) if c.grp==gr],draw=lambda K:(eyes2(K,fc,8.6,5.4,7.4,3.,A,1.),mouth2(K,{**fc,'mo':2 if fc['mo']!=1 else 1},-9.5,.9)),obj=tag,mats=[A],far=70*k,sc=k))
q_=lambda s:0.
def scarf(m,pts,head=1,face={},mat=(SCW,SCWB),k=1.,tag='sf',F=None,hr=1.):
    """a towel with somebody in it. pts from head to tail"""
    A,B=mat; Q=curve([tuple(V(p)[:2]) for p in pts],False,4.)[0] if 0 else None; P_=[V(p) for p in pts]
    # smooth: Catmull-Rom
    E_p=[2*P_[0]-P_[1]]+P_+[2*P_[-1]-P_[-2]]; S=[]
    for i in range(1,len(E_p)-2):
        for t in np.linspace(0,1,6)[:-1]: a,b,c,d=E_p[i-1:i+3]; S.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    S.append(P_[-1]); n=len(S); m.chain(S,[(5.6+.8*math.sin(i*.9))*k for i in range(n)],A,tag,'r',None,0); u=nz(S[-1]-S[-3]); [m.cone(S[-1]+u*(i*5-6)*k,S[-1]+u*(i*5-3)*k,6.6*k,6.8*k,B,tag,('b',i),None,0,cap=1*k) for i in range(2)]; sd=nz(np.cross(u,(0,.2,1))); [m.cone(S[-1]+u*3*k+sd*j*4*k,S[-1]+u*12*k+sd*j*5.6*k,1.9*k,1.1*k,A,tag,('q',j),None,0) for j in(-1,0,1)]
    if head:
        fc={**dict(open=1.,look=(0,0),slant=0.,es=1.,mw=3.6,mh=3.,teeth=0),**face}; h=S[0]; Z=nz(V(F)) if F is not None else V(0,0,1); up_=nz(V(0,1,0)-Z*Z[1]) if abs(Z[1])<.95 else V(0,0,-1); X=np.cross(up_,Z); R=np.stack([X,up_,Z],1); K=k*hr; gq=m.grp(); m.ell(h+R@V(0,3,2)*K,R,(14*K,12*K,11.5*K),A,tag,'h',gq,0); m.ell(h+R@V(0,-3,5)*K,R,(11.5*K,7.6*K,10.5*K),A,tag,'h',gq,5*K); [m.cone(h+R@V(s*5,12,0)*K,h+R@V(s*8.6,25-abs(s)*3.2,-2)*K,3.1*K,2.1*K,A,tag,('fr',s),None,0) for s in(-1.5,-.5,.5,1.5)]; m.cone(h+R@V(0,10.2,1.4)*K,h+R@V(0,13.8,.8)*K,11.6*K,9.4*K,B,tag,'bd',None,0,1,.84,R[:,2])
        m.decals.append(dict(o=h,R=R,prims=[i for i,c in enumerate(m.P) if c.grp==gq],draw=lambda K:(eyes2(K,{**GF0,**fc},5.6,3.5,5.2,5.4,A,.8),K.fill(EL(fc['look'][0]*2,-5.2,fc['mw'],fc['mh']),'#241a2c') if fc['mw']>0 else K.line([(-4,-5),(0,-6),(4,-5)],.8)),obj=tag,mats=[A],far=40*K,sc=K))
    return S
PNKMAP={FEA:FLA,FEAD:FLAD,FEAW:FLAW,LIDF:FLA}
