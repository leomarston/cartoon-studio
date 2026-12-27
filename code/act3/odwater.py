"""OVERDUE 2: the hall under water, and the reader"""
from od1 import *
KRK,KRKD,KRKS,EYK,EYP,LIDK,PAGB,SAIL,WOODB=74,75,76,77,78,79,80,81,84
ODP3={KRK:('#9a62c8','#5c3a92','#c896e8'),KRKD:('#7a48a8','#43297a',None),KRKS:('#f2dcc4','#b498b8',None),EYK:('#fff4c8','#e8c890',None),EYP:('#2a1238','#1a0a28',None),LIDK:('#8450b4','#4c2f84',None),PAGB:('#f0e0bc','#c0a888',None),SAIL:('#ead8ac','#b89a88',None),WOODB:('#8a5240','#54303c',None)}
for d,(a,b) in((PALO,((1,1,1),(1,1,1))),(PALN,((.94,.90,1.0),(.84,.80,1.0))),(PALD,((.84,.92,1.08),(.64,.74,1.02))),(PALG,((1.04,.98,.86),(.92,.80,.86)))): d.update(tint(ODP3,a,b) if a!=(1,1,1) else ODP3)
WC=('#1f6f8a','#154a72','#2f98a8','#bff2ec')
def owater(v=0):
    """the surface, from above. two of them, slightly different"""
    w,h=1160,1400; P=Pt(w,h,480+v); rng=np.random.default_rng(80+v); P.fill(R(0,0,w,h),WC[0],tex=.10); [P.fill([(rng.uniform(0,w),y),(rng.uniform(0,w),y+rng.uniform(10,40)),(rng.uniform(0,w),y+rng.uniform(40,90)),(rng.uniform(0,w),y+rng.uniform(0,60))],WC[1],a=.30,soft=12) for y in np.linspace(60,h-150,9)]
    for _ in range(34): x,y=rng.uniform(0,w),rng.uniform(0,h); L=rng.uniform(90,260); q=rng.uniform(5,13); P.fill([(x,y),(x+L*.3,y-q),(x+L*.6,y+q*.2),(x+L,y-q*.3),(x+L*.62,y+q*1.2),(x+L*.3,y+q*.4)],WC[2],a=.75)
    for _ in range(22): x,y=rng.uniform(0,w),rng.uniform(0,h); L=rng.uniform(40,130); P.line([(x,y),(x+L*.5,y-6),(x+L,y+2)],4.5,WC[3])
    return P.out()
def water(im,cam,h,g,x0=-LW,x1=LW,z0=-1500,z1=2000,foam=1,bright=1.):
    """lay the sea into the hall: everything below h goes under"""
    d=im.astype(np.float32); T=[cached('odwav%d'%v,lambda v=v:owater(v)) for v in(0,1)]; v=int(g//8)%2; off=(g*1.7)%700; fwd=cam.f[2]<0; zs=[z0-700+off+700*i for i in range(int((z1-z0)/700)+2)]; zs=zs if fwd else zs[::-1]; n=4; hs=T[0].shape[0]//n
    for z in zs:
        for j in (range(n) if fwd else range(n-1,-1,-1)):
            a,b=max(z0,z+j*175),min(z1,z+(j+1)*175)
            if b-a<4: continue
            hang(d,cam,'odwav%d%d'%(v,j),T[v][j*hs:(j+1)*hs],(x0,h,a),(x1-x0,0,0),(0,0,b-a),dark=bright)
    im=np.clip(d,0,255).astype(np.uint8); fx=Fx()
    if foam:
        for L in([(x0+1,z) for z in range(int(z0),int(z1),45)],[(x1-1,z) for z in range(int(z0),int(z1),45)],[(x,z0+2) for x in range(int(x0),int(x1)+1,40)]):
            Q=[V(x,h+2.6*math.sin(z*.05+x*.06+g*.35),z) for x,z in L]; Q=[q for q in Q if (q-cam.p)@cam.f>30]
            if len(Q)>3: S_=[cam.pr(q)[0] for q in Q]; w=np.array([min(9,cam.F/((q-cam.p)@cam.f)*2.6) for q in Q]); fx.ink(S_,w,WC[3])
    return lay(im,fx)
def wshow(im,m,cam,lk,h,g=0,deep=30.,foam=1):
    """figures standing in it: what is below the surface is a shadow, and there is a white line round them"""
    lk.ground=h+.5; cel,T,O=draw(m,cam,lk); o=im
    if lk.gs is not None: q=lk.gs[...,None]*(1-np.array((.46,.50,.66),np.float32)); o=(im.astype(np.float32)*(1-q)).astype(np.uint8)
    if not (O>0).any(): return o
    y=np.full((H,W),1e4,np.float32); hit=(O>0); P=lk.P; wv=h+2.2*np.sin(P[...,0]*.09+g*.4)+1.6*np.sin(P[...,2]*.07-g*.3); y[lk.sl]=np.where(hit[lk.sl],P[...,1]-wv,1e4)
    # outer half of the line belongs to the nearest piece of figure
    ym=cv2.erode(np.where(hit,y,1e4).astype(np.float32),np.ones((9,9),np.uint8)); y=np.where(hit,y,ym)
    k=np.where(y>=0,1.,np.clip(.34*(1+y/deep),0,.34)).astype(np.float32); k=cv2.GaussianBlur(k,(0,0),.7)[...,None]; o=over(o,np.clip(cel.astype(np.float32)*k,0,255).astype(np.uint8))
    if foam: b=((y<1.5)&(y>-4.5)&(y<1e3)).astype(np.float32); b=cv2.GaussianBlur(cv2.dilate(b,np.ones((3,3),np.uint8)),(0,0),1.1)[...,None]; o=(o*(1-b*.95)+np.array(col3(WC[3]),np.float32)*b*.95).astype(np.uint8)
    return o
def spl(P,n=20):
    P=np.array(P,float); t=np.linspace(0,len(P)-1,n); E=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for u in t: i=min(int(u),len(P)-2); f=u-i; a,b,c,d=E[i:i+4]; o.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    return np.array(o)
def tent(m,P,r0=15,tag='tn',curl=0,side=(0,0,1),n=20,r1=2.6,suck=1,cs=1):
    """an arm along these points; suckers on the side it is told. gives where the tip is and which way it points"""
    Q=list(spl(P,n)); d=nz(Q[-1]-Q[-2]); s_=V(side)
    if curl:
        up=nz(np.cross(np.cross(d,s_),d)) if abs(d@nz(s_))<.98 else V(0,1,0); R_=abs(curl); c=Q[-1]
        for j,a in enumerate(np.linspace(.4,5.2,9)): c=c+(d*math.cos(a)+up*math.sin(a)*np.sign(curl))*R_*(1-j*.09); Q.append(c)
    N=len(Q); rs=[r1+(r0-r1)*(1-i/(N-1.))**.85 for i in range(N)]; m.chain(Q,rs,KRK,tag,'t',None,0)
    if suck:
        for i in range(1,N-1,1 if N<26 else 2):
            t=nz(Q[i+1]-Q[i-1]); e=s_-t*(s_@t); L=np.linalg.norm(e); 
            if L<.12: continue
            e/=L; b=np.cross(t,e); F_=np.stack([t,b,e],1); r=rs[i]*.40
            for q in((-1,1) if rs[i]>7 else (0,)): c=Q[i]+e*rs[i]*.86+b*q*rs[i]*.44; m.ell(c,F_,(r,r,r*.5),KRKS,tag+'s',(i,q),None,0)
    return Q[-1],d
KF=dict(open=1.,look=(0,0),brow=0.,mouth=0.,sq=1.)
def kraken(m,o,R=np.eye(3),k=1.,face=None,g=0,tag='kr'):
    """o: the middle of his face. he fills the hall. brow <0 cross, >0 worried; mouth 0..1"""
    q={**KF,**(face or {})}; o=V(o); f=lambda x,y,z:o+R@V(x,y*q['sq'],z)*k; br=1+.012*math.sin(g*.1); g_=m.grp(); hd=[m.ell(f(0,88,-24),R,(92*k*br,104*k*q['sq'],84*k*br),KRK,tag,'h',g_,0),m.ell(f(0,8,0),R,(80*k,54*k,66*k),KRK,tag,'h',g_,26*k),m.ell(f(0,-44,4),R,(66*k,44*k,58*k),KRK,tag,'h',g_,22*k),m.ell(f(0,160,-52),R,(54*k*br,58*k,52*k),KRK,tag,'h',g_,30*k)]
    for i,(x,y,z,r) in enumerate(((-52,150,28,13),(-28,176,20,9),(46,162,24,11),(66,122,30,8),(-70,112,34,8),(20,190,4,7),(-8,140,58,8),(16,120,64,5.5))): u=nz(V(x,y-88,z+24)/V(92,104,84)); p=V(u[0]*92,88+u[1]*104*q['sq'],-24+u[2]*84); m.ell(f(*(p*V(1,1/q['sq'],1))),R@frame((0,1,0),(u[0],u[1]*.6,u[2])),(r*k,r*k*.9,2.4*k),KRKD,tag+'p',i,None,0)
    op=q['open']; lx,ly=q['look']
    for s in(-1,1):
        e=f(s*46,30,50); Re=R@rot(s*16,-4,0); m.ell(e,Re,(31*k,31*k*q['sq'],24*k),KRK,tag+'e%d'%s,'b',None,0); w=e+Re@V(0,1,8)*k; m.ell(w,Re,(25*k,25*k,20*k),EYK if op>.06 else LIDK,tag+'e%d'%s,'w',None,0)
        if op>.06:
            D_=nz(Re@V(lx*.55,ly*.5,1)); pr=q.get('pup',1.); m.ell(w+D_*13.4*k,frame((0,1,0),D_),(13*k*pr,6.4*k*pr,8.4*k),EYP,tag+'e%d'%s,'p',None,0); m.ell(w+D_*19.4*k+Re@V(-5,3.4,0)*k*pr,Re,(3.*k,2.6*k,2.4*k),MAR,tag+'e%d'%s,'g',None,0)
            m.ell(w+Re@V(0,4+op*36,-1)*k,Re@rot(0,0,-s*q['brow']*16),(28*k,26*k,25*k),LIDK,tag+'l%d'%s,'l',None,0); (m.ell(w+Re@V(0,-34-6*op,0)*k,Re,(27*k,20*k,24*k),LIDK,tag+'l%d'%s,'u',None,0) if op<.8 else None)
    if op<=.06: [m.chain([f(s*46+x,30-3-7*(1-(x/23.)**2)+0,50)+R@rot(s*16,-4,0)@V(0,0,(8+20*math.sqrt(max(0,1-(x/25.)**2-.05))+1.6))*k for x in np.linspace(-21,21,11)],[.9*k,1.5*k,1.9*k,2.1*k,2.2*k,2.2*k,2.2*k,2.1*k,1.9*k,1.5*k,.9*k],EYP,tag+'z%d'%s,'z',None,0) for s in(-1,1)]
    M_=q['mouth']; m.ell(f(0,-22,60),R,(17*k,(4+17*M_)*k,8*k),EYP,tag+'m','m',None,0); m.cone(f(0,-20+10*M_,60),f(0,-29+8*M_,75),9.5*k,1.2*k,BLT,tag+'m','a',None,0); m.cone(f(0,-28-14*M_,60),f(0,-25-13*M_,71),7.5*k,1.4*k,BLT,tag+'m','b',None,0)
    return dict(f=f,R=R,k=k)
def boat(m,o,yaw=0,k=1.,roll=0,pit=0,tag='pb'):
    """a page, folded by somebody small"""
    R_=rot(yaw,pit,roll); o=V(o); f=lambda x,y,z:o+R_@V(x,y,z)*k
    for s in(-1,1): u=R_@nz(V(s*.9,.55,0)); m.cone(f(s*3.4,4.5,-13),f(s*3.4,4.5,13),5.6*k,5.6*k,PAGB,tag,('h',s),None,0,.16,1.,u,cap=.3*k)
    m.cone(f(0,2,0),f(0,20,0),9.4*k,.4*k,PAGB,tag,'t',None,0,1.,.14,R_[:,0],cap=.3*k)
LW2=lambda **k: LK(pal=PALD,**k)
def flood(cam,h,g,k=.74): return water(olib(cam,k,0,1.3),cam,h,g,bright=k+.12)
if __name__=='__main__':
    cam=Cam((60,196,420),(-6,196,-300),54); g=6; im=flood(cam,110,g); m=Mod(); kraken(m,(20,170,-330),rot(-4),1.,dict(brow=-1.,look=(-.3,-.3)),g); 
    for i,(P) in enumerate((((-120,60,-300),(-210,190,-240),(-190,330,-170),(-90,350,-140)),((150,60,-300),(236,200,-250),(210,340,-200),(120,330,-150)),((-60,70,-200),(-150,130,-60),(-170,240,20),(-110,250,60)),((110,60,-210),(190,150,-80),(180,260,0),(110,240,30)))): p,d=tent(m,P,20,'a%d'%i,8*(-1)**i); tome(m,V(p)+V(-10,-6,8),rot(20*(-1)**i,60,0),1.,.8,tag='bk%d'%i,c=(GLB,BLT,LMPG,INKR)[i])
    im=wshow(im,m,cam,LW2(lw=4.8),110,g); m=Mod(); trolley(m,(-60,40,150),70,1.,6,g,1,roll=4); Gat(m,(-60,122,150),20,**dict(root=(0,60,0),che=(0,10,0),Rh=(-30,96,24),Lh=(30,96,24),Rk='fist',Lk='fist',Rf=(0,1,.2),Lf=(0,1,.2),Ra=(-10,14,8),La=(12,14,-8),face=dict(mouth='grit',brow=(-1,.8)))); boat(m,(60,112,190),30,1.2); im=wshow(im,m,cam,LW2(lw=4.8),110,g)
    cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
