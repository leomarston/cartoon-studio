"""Empty"""
from ep10 import *
from cast9 import *
import sets,model
E8={}; EV11={**tint(PAL),**{k:PAL[k] for k in range(218,227)}}; KP.update(tint(PAL,(1.04,.96,.86),(.92,.74,.86))); KP.update({k:PAL[k] for k in range(218,227)})
def shot8(name,n):
    def d(fn): E8[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def un(fn,*a,**k):
    """the same picture before anybody coloured it in"""
    sets.BLANK[0]=1; model.UNP[0]=1
    try: return fn(*a,**k)
    finally: sets.BLANK[0]=0; model.UNP[0]=0
def LS(**k): return look(**{**dict(l=(-.5,.72,.55),lw=4.6,rim=((.5,.3,-.8),.62,'#ffa86a',.8),pal=EV11),**k})
def LW(**k): return look(**{**dict(l=(-.62,.42,.42),lw=4.8,rim=None,pal=EV11),**k})        # the only coloured thing in a white world, long shadow
def hp(p,x=0,z=0,yaw=0): return tr(dict(HO,Rkn=(0,0,1),Lkn=(0,0,1),Rft=(0,0,0),Lft=(0,0,0),foot=None,**p) if 0 else {**HO,**p},x,z,yaw)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def blobmask(cx,cy,R,seed=0,g=0,drip=0.,soft_=1.2,rag=.10):
    """a spreading spot of paint: 1 inside"""
    a=np.arctan2(YY-cy,XX-cx); d=np.hypot(XX-cx,YY-cy); r=R*(1+rag*(.55*np.sin(3*a+seed)+.35*np.sin(5*a-seed*1.7+g*.05)+.45*np.sin(8*a+seed*2.3)+.3*np.sin(13*a-seed)))
    if drip: r=r+R*drip*np.clip(np.sin(a),0,1)*(np.abs(np.sin(a*17+seed*3))**6)
    return np.clip((r-d)/soft_+.5,0,1)
def sweep(x,ang=0.,seed=0,g=0,amp=26):
    """everything behind a ragged front"""
    c,s=math.cos(ang),math.sin(ang); u=XX*c+YY*s; v=-XX*s+YY*c; return np.clip((x+amp*(np.sin(v*.012+seed)+.6*np.sin(v*.031-seed*2+g*.1)+.35*np.sin(v*.07+seed))-u)/1.4+.5,0,1)
def two_(a,b,m): m=m[...,None]; return (a*m+b*(1-m)).astype(np.uint8)
def ribbon_(fx,P_,w,c,a=255):
    """one strand of colour being pulled out of something"""
    q=np.asarray(curve(P_,False,.3)[0],float); n=len(q); t=np.linspace(0,1,n); ww=w*(np.sin(t*math.pi)**.7*.9+.1)*(1-.55*t); fx.ink(q,ww+5,'#2a2030',a); fx.ink(q,ww,c,a)
def stream(fx,src,dst,cols,g,n=9,w=26,seed=1,curl=70,L=.42,sp=.045,amt=1.):
    """colour on its way: from src (x,y,rx,ry) into the mouth"""
    r=random.Random(seed); D_=V2(dst)
    for i in range(n):
        ph=(g*sp*r.uniform(.8,1.25)+r.random())%1.35; S0=np.array([src[0]+r.uniform(-1,1)*src[2],src[1]+r.uniform(-1,1)*src[3]]); wd=w*r.uniform(.6,1.3); c=cols[i%len(cols)]; k=r.uniform(-1,1); wv=r.uniform(4,7)
        if r.random()>amt: continue
        P_=[]
        for u in np.linspace(max(0,ph-L),min(1,ph),9):
            v=u**1.25; p=S0*(1-v)+D_*v; no=np.array([-(D_-S0)[1],(D_-S0)[0]]); no=no/(np.linalg.norm(no)+1e-6); P_.append(tuple(p+no*(math.sin(u*wv+k*3)*curl*(1-u)*(.4+u)*1.5+k*curl*math.sin(u*math.pi))))
        if min(1,ph)-max(0,ph-L)>.04: ribbon_(fx,P_,wd,c)
def V2(p): return np.array([float(p[0]),float(p[1])])
STREETC=('#c9543f','#f2b03c','#3f8f8a','#8a4f86','#e8824a','#f6d27a','#4f7a5c')
CARTC=('#d8402c','#fdf4ea','#c93a2f','#f2c23c'); ICEC=('#f3a2b6','#fdf4ea')
HMAN=lambda f: dict(tin=0,face=f)
def lad(o,yaw=0): return rot(yaw)@V(o)
# ================================================================= in the kitchen
POSES=[dict(root=(0,70,0),che=(-10,0,0),hea=(6,-4,0),Rh=(-40,124,10),Lh=(40,124,10),Rel=(-1,-.5,0),Lel=(1,-.5,0),Rf=(.5,.8,0),Lf=(-.5,.8,0),Rk='fist',Lk='fist',Ra=(-16,9,0),La=(16,9,0),face=dict(open=.7,mouth='grit',brow=(-1.2,.6))),
 dict(root=(0,58,0),pel=(20,0,0),che=(30,8,0),hea=(-20,-4,0),Rh=(-30,96,40),Lh=(48,120,-14),Rf=(0,.2,1),Lf=(.2,1,0),Rk='open',Lk='fist',Ra=(-22,9,14),La=(24,9,-16),face=dict(open=.8,mouth='flat',brow=(-1.4,.8))),
 dict(root=(0,76,0),che=(8,-10,-6),hea=(-6,-10,0),Rh=(-22,70,16),Lh=(30,158,14),Rf=(.4,-.4,.6),Lf=(.1,1,0),Rk='fist',Lk='zeig' if 0 else 'fist',Ra=(-9,9,4),La=(11,14,-8),Lft=(14,18,0),face=dict(eyes='froh',mouth='grins'))]
def anti(g,t0,A,B,d=5):
    """a small dip, then there"""
    if g<t0: return A
    if g<t0+2: return dict(A,root=tuple(V(A['root'])-V(0,7,0)))
    k=E_('out',min(1,(g-t0-2)/3.)); q=mix(A,dict(B,root=tuple(V(B['root'])+V(0,6*(1-abs(1-2*min(1,(g-t0)/8.))),0))),k) if k<1 else dict(B); return dict(q,face=B['face'],Rk=B['Rk'],Lk=B['Lk'])
@shot8('a1',104)
def a1_11(f):
    """he practises, she watches"""
    g=two(f); cam=Cam((26,116,372),(22,93,-10),39,roll=-1.5); im=kitchen(cam); m=Mod(); counter(m,34,-10,130,86); lunchtin(m,(-14,86.5,40),rot(4,0,0),104,(0,0,0,0)); hy=keys(g,[(0,(24,14,0)),(20,(30,8,0),'io'),(56,(30,8,0)),(64,(18,20,0),'io'),(82,(18,20,0)),(90,(30,6,0),'io')]); p=GR(root=(-34,90,0),hea=hy,che=(8,4,0),Rh=(-62,112,26),Lh=(-14,98,26),Rf=(.35,.85,.3),Rp=(.8,-.2,.5),Rk='pinch',face=dict(smile=.4,lens=1)); mm,o=gran(p,m); w=V(o['arm']['R'][2]); tp=w+frame((.35,.85,.3),(.8,-.2,.5))@(V(*PINCH)*1.12); pepper3(m,tp-V(0,2,0),nz((-.15,.95,.1)),(-1,0,0),14,0,'it',2.5); m.box((-34,20,-4),np.eye(3),(24,21,22),3,RUST,'bx',0,None,0)
    q=anti(g,8,dict(POSES[2],Lh=(24,74,10),face=dict(open=.8,mouth='smirk',brow=(-.2,.5))),POSES[0]) if g<38 else anti(g,38,POSES[0],POSES[1]) if g<70 else anti(g,70,POSES[1],POSES[2]); boy(dict(place(dict(q,tin=0),84,96,-16),tail=None),m); im=show(im,m,cam,klook()); fx=Fx(); 
    for t0,(x,y) in((13,(84,150)),(43,(60,120)),(75,(98,170))):
        if t0<=g<t0+6: c=cam.pr(V(x,y,96))[0]; ploing(fx,c[0],c[1],190+12*(g-t0),10,9)
    return grade(lay(im,fx),shake(f,13,4,5,1) if f<30 else shake(f,43,4,5,2) if f<62 else shake(f,75,4,5,3),vig=.24)
@shot8('a2',84)
def a2_11(f):
    """she looks at him, and she looks at the chilli"""
    g=two(f); s_=keys(g,[(0,0),(8,0),(16,1,'io'),(58,1),(66,0,'io')]); dn=keys(g,[(0,0),(46,0),(58,1,'io')]); fc=dict(smile=keys(g,[(0,.2),(62,.2),(70,1.3,'io')]),brow=2.2*s_,over=s_>.4,look=(1.0,.3) if g<34 else (-1.0,-.4),lens=1); p=GR(root=(0,90,0),hea=(6+keys(g,[(8,0),(16,14,'io'),(34,14),(40,-16,'io'),(60,-16),(68,2,'io')]),6+10*s_,3*s_),che=(6,4,0),Rh=(-29,108-34*dn,24),Lh=(14,96,24),Rf=(.35,.85,.3),Rp=(.8,-.2,.5),Rk='pinch',face=fc,slide=s_); cam=Cam((22,136,120),(0,136,0),34,roll=-2); im=bgk('a2k',kitchen,Cam((22,150,220),(-20,170,-60),46,roll=-2),4.5); m,o=gran(p); w=V(o['arm']['R'][2]); tp=w+frame((.35,.85,.3),(.8,-.2,.5))@(V(*PINCH)*1.12); pepper3(m,tp-V(0,2,0),nz((-.15,.95,.1)),(-1,0,0),14,0,'it',2.5); return grade(show(im,m,cam,klook(lw=5.6,ground=None)),vig=.26)
@shot8('a3',72)
def a3_11(f):
    """nothing. she puts in nothing"""
    g=two(f); cam=tincam(); im=bgk('a3k',kitchen,cam); m=Mod(); counter(m,34,0,150,86); O=V(0,86.5,40); lid=keys(g,[(0,112),(48,112),(56,4,'in'),(58,10,'out'),(61,0,'in')]); lunchtin(m,O,np.eye(3),lid,(0,0,0,0)); o0=V(4.6,94,46); 
    if g<38: p=keys(g,[(0,o0+V(40,40,46)),(9,o0+V(0,9,0),'out'),(12,o0+V(0,4,0),'io'),(26,o0+V(0,5,0)),(36,o0+V(44,42,48),'in')])+V(math.sin(g*.5)*.8,0,0); pepper3(m,p+V(0,0,3),(-.25,.02,-1),(0,1,0),12.5,0,'it',2.3); ghand(m,p+V(0,.8,3),'pinch')
    if 42<=g: p=keys(g,[(42,V(50,130,90)),(50,V(18,112,30),'out'),(56,V(8,99,62),'in'),(62,V(6,97,62)),(64,V(6,100,62),'io'),(66,V(6,97,62),'in'),(72,V(6,97,62))]); ghand(m,p,'open',(-.35,-.35,-.8),(.1,-.95,.2))
    im=show(im,m,cam,klook((-.5,.8,.35),lw=5.2)); fx=Fx(); 
    if 56<=g<62: c=cam.pr(V(0,96,62))[0]; ploing(fx,c[0],c[1],180+8*(g-56),12,9)
    return grade(lay(im,fx),shake(f,56,6,6,1),vig=.24)
# ================================================================= in the street
CAMS=lambda g,n: Cam((-120+150*E_('io',g/n),78,500),(-40+120*E_('io',g/n),96,-120),46,roll=-1.5)
def towns(m,g=0,man=None,lit=None,ice=1,mz=-130):
    hotcart(m,(-150,0,-90),10); boy(place(man or mpose(0,face=dict(open=.7,mouth='smile')),-104,mz-26,8),m,'m',MAN); little(m,96,-60,-20,g,lit,ice)
def shoulder(g,x,z,yaw,fc=None):
    """the tin on his shoulder, because today it will be something big"""
    q=dict(walk(g,20),tin=0,che=(0,-6,0),hea=(0,-10,0),Lh=(25,124,2),Lf=(.2,.2,1),Lp=(0,1,0),Lk='open',Lel=(1,-.6,.2),face=fc or dict(open=.55,mouth='smirk',brow=(-.2,.8))); return place(q,x,z,yaw)
def tinon(m,p,yaw,lid=0): R=rot(yaw,-6,0); lunchtin(m,V(p['Lh'])+R@V(2,5,6),R@rot(90),lid,(0,0,0,0),.8)
@shot8('a4',110)
def a4_11(f):
    """far down the road something is missing"""
    g=two(f); cam=Cam((-60+50*E_('io',f/110.),74,470),(0+14*E_('io',f/110.),98,-160),48,roll=-1.5); im=street(cam); vp=cam.pr(V(0,60,-3400))[0]; r=keys(g,[(0,0),(44,0),(58,60,'io'),(76,92,'io'),(110,230,'in')])
    if r>0:
        im=two_(un(street,cam),im,blobmask(vp[0],vp[1]-20,r,2,g)); fx=Fx(); stream(fx,(vp[0],vp[1]-30,r*1.7,r*1.1),(vp[0],vp[1]-8),STREETC,g,9,10,3,26); 
        if g>=50: m=Mod(); z=keys(g,[(50,-2500),(110,-1500,'io')]); b_=abs(math.sin(g*.3))*10; hollow(dict(root=(0,60*1.5+b_,z),k=1.5,Rh=(-104,116+10*math.sin(g*.3),z+30),Lh=(104,116-10*math.sin(g*.3),z+30),Ra=(-34,b_*(math.sin(g*.3)>0),z),La=(34,b_*(math.sin(g*.3)<=0),z),face=dict(mw=14,mh=17,pull=0)),m); im=show(im,m,cam,LW(ground=None,lw=5.))
        im=lay(im,fx)
    m=Mod(); towns(m,g,None,dict(mouth='smile',open=1.,look=(-.8,0))); t=min(g,64); x=-330+t*3.1
    if g<64: p=shoulder(t,x,110,82)
    else: p=place(dict(root=(0,73,0),tin=0,hea=(keys(g,[(64,0),(70,46,'snap')]),-6,0),Lh=(25,124,2),Lf=(.2,.2,1),Lp=(0,1,0),Lk='open',Lel=(1,-.6,.2),face=dict(open=1.,mouth='flat',brow=(.8,1.2))),x,110,82)
    tinon(m,p,82); boy(p,m); im=show(im,m,cam,LS(lw=4.3)); return grade(im)
def cartman(cam,g,look_,fc,Lh=None):
    m=Mod(); hotcart(m,(-60,0,-40),12); q=dict(root=(0,72,0),tin=0,Rh=(-26,88,24),Lh=Lh or (24,90,22),Rf=(.2,.2,1),Lf=(-.2,.2,1),Rk='relax',Lk='relax' if Lh is None else 'open',hea=look_,face=fc); boy(place(q,42,-40,10),m,'m',MAN); return show(street(cam),m,cam,LS(lw=4.6))
@shot8('a5',112)
def a5_11(f):
    """his cart. then he"""
    g=two(f); cam=Cam((10,84,270),(6,82,-40),46,roll=1.5); lk_=keys(g,[(0,(0,4,0)),(10,(0,4,0)),(16,(50,2,0),'snap'),(30,(50,2,0)),(36,(-46,6,0),'snap'),(66,(-46,6,0)),(72,(0,-6,0),'snap')]); fc=dict(open=.8,mouth='smile') if g<12 else dict(open=1.,mouth='flat',brow=(1.,1.)) if g<36 else dict(open=1.,wide=.7,mouth='o',brow=(1.4,1.4)) if g<70 else dict(open=1.,wide=1.2,pin=1,mouth='schrei',brow=(1.8,1.8)); Lh=None if g<48 else keys(g,[(48,(24,90,22)),(54,(-26,84,34),'io'),(58,(-24,90,34),'io'),(62,(-26,84,34),'io'),(70,(30,130,20),'snap')])
    A=cartman(cam,g,lk_,fc,Lh); fx=Fx()
    if g>=14:
        B=un(cartman,cam,g,lk_,fc,Lh); x1=keys(g,[(14,2050),(20,1400,'io'),(34,690,'io'),(74,690)]); cx=keys(g,[(74,690),(82,1010,'io')]) if g>=74 else x1
        # the cart loses it first, then the man, from his shoes up
        M_=np.zeros((H,W),np.float32); xc=keys(g,[(14,-420),(34,900,'io')]); M1=sweep(xc,.12,1,g)*(XX<960); 
        if g>=74: M1=np.maximum(M1,blobmask(1130,1010,keys(g,[(74,0),(90,560,'io'),(106,1750,'in')]),4,g))
        im=two_(B,A,M1)
        if 14<=g<44: stream(fx,(520,640,330,190),(2250,380),CARTC,g,9,34,5,120)
        if 74<=g<106: stream(fx,(1130,620,120,300),(2250,330),('#fdf4ea','#d8402c','#c98a5a','#2c2c40'),g,8,30,8,120)
    else: im=A
    return grade(lay(im,fx),shake(f,72,5,8,2))
def tiny(cam,g,fc,lick,ice,hd,bl=None):
    m=Mod(); u=1. if lick else 0.; o,ic=little(m,0,0,-6,0,fc,1,hea=(hd[0]-12*u,hd[1]+6*u,hd[2]+4*u),Rh=(-13+3*u,28+1.5*u,15),sway=math.sin(g*.3)*1.5)
    if ice: 
        for c in m.P:
            if c.mat in(ICE,HATW): c.mat=BL0
    return show(bgk('a6u' if model.UNP[0] else 'a6c',street,Cam((-60,70,330),(70,130,-300),46,roll=-2),3.2 if not model.UNP[0] else 0),m,cam,LS(lw=5.4,ground=None))
@shot8('a6',120)
def a6_11(f):
    """it tastes of nothing"""
    g=two(f); cam=Cam((-16,38,112),(5,40,0),36,roll=-2); lick=(g//8%2) if g<24 else (48<=g<54) or (60<=g<66); fc=dict(mouth='smile',open=.12 if lick else 1.,look=(-1.2,-.4)) if g<30 else dict(mouth='flat',open=.12 if lick else 1.,look=(-1.2,-.5)) if g<72 else dict(mouth='wave',open=1.,look=(-1.2,-.5) if g<82 else (0,.2)); hd=keys(g,[(0,(-6,0,0)),(70,(-6,0,0)),(80,(-10,-8,0),'io'),(90,(2,4,0),'io')]); w=g>=30; A=tiny(cam,g,fc,lick,w,hd); fx=Fx()
    if 26<=g<44: c=(560,470); stream(fx,(c[0],c[1],50,60),(-200,120),ICEC,g,7,30,4,80,amt=1. if g<38 else .5)
    if g>=92: B=un(tiny,cam,g,fc,lick,w,hd); yl=keys(g,[(92,1180),(114,-60,'io')]); A=two_(B,A,np.clip((YY+22*np.sin(XX*.02+1)+12*np.sin(XX*.05)-yl)/1.4+.5,0,1)); stream(fx,(980,700,200,330),(-200,60),('#f2b03c','#c98a5a','#fdf4ea','#e8824a'),g,9,40,6,140) if g<116 else None
    return grade(lay(A,fx))
@shot8('a7',100)
def a7_11(f):
    """it isn't angry. it's just empty"""
    g=two(f); cam=Cam((-70,26,250),(0,130,-120),52,roll=-4); U=un(street,cam); op=keys(g,[(0,1.),(40,1.06),(48,0.,'io')]); br=1+.03*math.sin(g*.8); gulp_=keys(g,[(48,0),(54,1,'io'),(64,-1.2,'io'),(76,-1.4)]) if g>=48 else 0; fat=keys(g,[(0,1.),(46,1.10),(60,1.10),(68,1.24,'out'),(74,1.16,'io')]); fc=dict(mw=17*br,mh=20*br*max(.12,op),look=(-.2,.9),suck=STREETC[:6],g=g) if op>.12 else dict(open=1. if g>=62 else 0.,mh=1,mw=9,smile=.6 if g<84 else -.4,look=(0,-.6) if g<80 else (.9,-.5) if g<88 else (-.6,-.9),froh=0)
    lean=keys(g,[(0,8),(40,14,'io'),(50,-6,'io'),(60,-2,'io')]); m=Mod(); hollow(hp(dict(root=(0,104,0),k=1.55,fat=fat,sq=1+.03*math.sin(g*.8)*(g<46),R=(0,-4 if g<46 else 2,0),lean=lean,Rh=(-116,84+6*math.sin(g*.4),40) if g<48 else tuple(mix(V(-116,84,40),V(-52,100,90),E_('io',(g-48)/10.))),Lh=(116,84-6*math.sin(g*.4),40) if g<48 else tuple(mix(V(116,84,40),V(52,96,92),E_('io',(g-48)/10.))),Ra=(-38,0,6),La=(38,0,6),face=fc),0,-120,10),m); im=show(U,m,cam,LW(ground=None,lw=5.6)); c=cam.pr(V(6,104+59*1.55,-120+50))[0]; fx=Fx()
    if g<46: [stream(fx,(x,y,260,200),c,STREETC[i:]+STREETC[:i],g,5,38,11+i,150,sp=.05) for i,(x,y) in enumerate(((100,900),(1850,880),(150,120),(1800,150)))]
    if 78<=g<92: t=(g-78)/14.; [fx.blob(ell_(c[0]+180*t+i*70,c[1]-150*t-i*46+20*math.sin(i*2+g*.3),(50-9*i)*(1-t*.5),(42-8*i)*(1-t*.5)),STREETC[i]) for i in range(3)]
    return grade(lay(im,fx),shake(f,0,4,46,3) if f<46 else (0,0))

# ================================================================= today it will be something big
def stand(g,x,z,yaw,**k): return place(dict(dict(root=(0,72,0),tin=0,Rh=(-24,72,14),Lh=(24,72,14),face=dict(open=.8,mouth='flat')),**k),x,z,yaw)
def tinfront(m,x,z,yaw,lid,y=0,k=.86,R=None): R0=rot(yaw); lunchtin(m,V(x,0,z)+R0@V(0,74+y,34),R0 if R is None else R0@R,lid,(0,0,0,0),k)
@shot8('b1',84)
def b1_11(f):
    """somebody steps in front of it"""
    g=two(f); cam=Cam((40-20*E_('io',f/84.),40,250),(-6,96,-60),50,roll=3); im=un(street,cam); m=Mod(); hollow(hp(dict(root=(0,112,0),k=1.7,fat=1.12,sq=1+.015*math.sin(g*.3),Rh=(-104,70,40),Lh=(104,70,40),Ra=(-40,0,6),La=(40,0,6),face=dict(open=1.,mh=1,mw=8,smile=-.2,look=(-.1,-.9) if g>14 else (.8,-.2))),70,-330,-8),m); im=show(im,m,cam,LW(ground=None,lw=5.)); m=Mod(); t=min(g,24); x=-250+t*8.6
    if g<24: p=place(dict(walk(t,12),tin=0,Rh=(-20,84,30),face=dict(open=.6,mouth='grit',brow=(-1.2,.4))),x,40,88)
    else: p=stand(g,x,40,keys(g,[(24,88),(30,16,'snap')]),root=(0,keys(g,[(24,68),(30,74,'out')]),0),che=(0,-6,0),hea=(keys(g,[(60,0),(68,-40,'io')]),-8,0),Rh=keys(g,[(24,(-24,80,16)),(34,(-12,83,32),'io')]),Lh=keys(g,[(24,(24,80,16)),(34,(12,83,32),'io')]),Rk='fist',Lk='open',Rf=(1,.2,.2),Lf=(-.6,.6,.4),face=dict(open=.7,mouth='smirk',brow=(-1.2,.6),look=(-.3,.3) if g>60 else (0,0)))
    kn=(40<=g<43) or (50<=g<53); p['root']=tuple(V(p['root'])-V(0,2,0)*kn); boy(p,m); im=show(im,m,cam,LW(ground=0.,lw=5.)); fx=Fx()
    if kn: c=cam.pr(V(x,86,72))[0]; ploing(fx,c[0],c[1],80,7,8)
    return grade(lay(im,fx))
def skyup(g=0): return bgk('b2u',lambda c:np.full((H,W,3),(246,241,230),np.uint8),None)
@shot8('b2',104)
def b2_11(f):
    """seen from inside the box"""
    g=two(f); op=keys(g,[(0,0),(4,0),(14,1.,'io')]); im=skyup().copy(); cam=Cam((0,-40,0),(0,60,18),62,up=(0,0,-1)) if 0 else Cam((0,58,8),(0,140,-8),58)
    fc=dict(open=.7,mouth='grins',brow=(-.2,.8),look=(0,-1.)) if g<34 else dict(open=.9,mouth='grins',brow=(.6,.8),look=(0,-1.)) if g<44 else dict(open=1.,mouth='flat',brow=(.8,1.2),look=(-.9,-1.)) if g<54 else dict(open=1.,mouth='flat',brow=(1.2,.8),look=(.9,-1.)) if g<64 else dict(open=1.,wide=1.1,mouth='o',brow=(1.6,1.6),look=(0,-1.))
    hx=keys(g,[(34,0),(44,0),(48,16,'io'),(54,16),(58,-16,'io'),(64,-16),(68,0,'io')]); m=Mod(); p=dict(root=(0,60,-34),tin=0,che=(0,26,0),hea=(hx,34,keys(g,[(64,0),(72,10,'io')])),Rh=(-52,74,14),Lh=(52,74,14),Rk='claw',Lk='claw',face=fc); boy(p,m); im=show(im,m,cam,LW(ground=None,lw=6.)); fx=Fx()
    # a hand that looks for something
    b=int(46+10); c1,c2='#7a4a2c','#b8742c'; k=1-op; fr=lambda q,c:fx.poly(q,c); j=130
    for q,c in(([(0,0),(j,j*.8),(j,H-j*.8),(0,H)],'#a86a2e'),([(W,0),(W-j,j*.8),(W-j,H-j*.8),(W,H)],'#8a5230'),([(0,0),(W,0),(W-j,j*.8),(j,j*.8)],'#c88a34'),([(0,H),(W,H),(W-j,H-j*.8),(j,H-j*.8)],'#6e3f30')): fr(q,c); fx.ink(np.array(q+[q[0]],float),5)
    if op<1: y=H*(1-op); fx.poly([(0,0),(W,0),(W,y),(0,y)],'#d8a13a'); fx.ink(np.array([(0,y),(W,y)],float),8)
    if 70<=g<98: x=W*.5+430*math.sin((g-70)*.42)*(1-max(0,g-90)/8.); y=H+260-520*E_('out',(g-70)/6.)+(420*E_('in',(g-90)/8.) if g>90 else 0); glove(fx,x,y,1.,g)
    return grade(lay(im,fx),shake(f,14,3,5,1),vig=.34)
def glove(fx,x,y,k,g):
    c='#2f8f86'; d='#1d5a68'; W_=[(-90,520),(90,520),(100,80),(-100,80)]; P_=lambda L:[(x+a*k,y+b*k) for a,b in L]
    fing=[((-78,60),(-112,-70+14*math.sin(g*.9)),34),((-30,20),(-38,-150+20*math.sin(g*.9+1)),36),((26,20),(36,-156+20*math.sin(g*.9+2)),36),((74,50),(104,-92+14*math.sin(g*.9+3)),33)]
    for o,cc in((6,INK),(0,c)):
        for a,b,r in fing: fx.ink(np.array(P_([(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,10)])),(r*2+o*2)*k*np.ones(10)*.5,cc) if 0 else fx.poly(caps(P_([a])[0],P_([b])[0],(r+o)*k),cc)
        fx.blob(P_([(-112-o,90),(-96-o,-10-o),(0,-34-o),(96+o,-10-o),(112+o,90),(96+o,560),(-96-o,560)]),cc); fx.poly(caps(P_([(96,150)])[0],P_([(178,60+16*math.sin(g*.9))])[0],(32+o)*k),cc)
    fx.blob(P_([(20,-10),(90,10),(100,100),(90,540),(40,540),(56,120)]),d,120); [fx.ink(np.array(P_([(a+dx,y0) for a,y0 in ((0,-4),(4,40),(2,70))]),float),4*k) for dx in(-52,0,50)]
def caps(a,b,r,n=9):
    a,b=np.array(a,float),np.array(b,float); u=(b-a)/(np.linalg.norm(b-a)+1e-6); t=math.atan2(u[1],u[0]); return [tuple(b+r*np.array([math.cos(t-math.pi/2+q),math.sin(t-math.pi/2+q)])) for q in np.linspace(0,math.pi,n)]+[tuple(a+r*np.array([math.cos(t+math.pi/2+q),math.sin(t+math.pi/2+q)])) for q in np.linspace(0,math.pi,n)]
@shot8('b3',132)
def b3_11(f):
    """two of them look"""
    g=two(f); cam=Cam((14,112,300),(10,124,-40),47,roll=-1.5); im=un(street,cam); m=Mod(); dn=keys(g,[(30,0),(46,1,'io'),(104,1),(116,.25,'io')]); eye=(-.4,-1.) if g<92 else (-1.,-.7) if g<104 else (-.6,-.9); tk=keys(g,[(58,0),(66,1,'io'),(90,1),(98,0,'io')])
    tp=V(-20,0,20); inbox=tp+V(0,88,36); up=V(34,206,-20)
    hollow(hp(dict(root=(0,124-34*dn,0),k=1.6,R=(-8*dn,16*dn,-10*dn+12*tk),lean=20*dn,Rh=tuple(V(-150,60,20)*(1-tk)+rot(14)@(V(-40,176,44)-V(44,0,-120))*tk),Lh=(110,60-10*dn,40),Ra=(-40,0,6),La=(40,0,6),fing=1. if tk<.5 else .6,face=dict(open=1. if not(48<=g<52 or 80<=g<83) else 0.,mh=1,mw=8,smile=.2 if g<92 else -.7,look=eye,pup=1.1 if tk<.5 else 1.3)),44,-120,-14),m)
    sh=0; lid=78; Rt=np.eye(3); yy=0; fc=dict(open=1.,mouth='flat',brow=(1.2,1.4),look=(0,-1.))
    if g<14: Rt=rot(0,10,0)
    elif g<30: sh=(-1,1)[(g//2)%2]*6; Rt=rot(0,0,180)@rot(0,-10,0); yy=26+abs(sh); lid=30+sh; fc=dict(open=.8,mouth='grit',brow=(-.8,1.2),look=(0,-.4))
    elif g<58: Rt=rot(0,16,0); fc=dict(open=1.,mouth='flat',brow=(1.4,1.),look=(0,-1.)) if g<44 else dict(open=1.,mouth='flat',brow=(1.4,1.),look=(.9,.9))
    elif g<98: fc=dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(.8,.9))
    else: Rt=rot(0,16,0); fc=dict(open=1.,mouth='welle',brow=(1.6,1.),look=(0,-1.)) if g<116 else dict(open=1.,mouth='grit',brow=(1.6,1.6),look=(0,0),schweiss=1)
    o=V(-20,64+yy,58); o2=V(-34,190,50); oo=o*(1-tk)+o2*tk; R_=rot(6)@(Rt if tk<=0 else rot(0,40*tk,20*tk)); lunchtin(m,oo,R_,lid,(0,0,0,0),.86)
    hR,hL=(o+rot(6)@V(-17,-2,-2),o+rot(6)@V(17,-2,-2)) if g<62 or g>=98 else (V(-44,84,52),V(12,84,54)); p=stand(g,0,0,0); p=dict(tin=0,root=(-20,72,20),Ra=(-32,9,22),La=(-8,9,20),che=(6,8-6*tk,0),hea=(6+20*tk,16-40*tk if g<98 else 14,8*tk),Rh=tuple(hR),Lh=tuple(hL),Rf=(.4,.2,.9),Lf=(-.4,.2,.9),Rp=(.9,0,-.4),Lp=(-.9,0,-.4),Rk='open',Lk='open',face=fc); boy(p,m); return grade(show(im,m,cam,LW(ground=0.,lw=5.)),shake(f,14,3,14,2) if 14<=f<30 else (0,0))
BP0=dict(HD,tin=0)
def heroform(p): m=Mod(); boy(dict(p,tin=0),m); return m,dict(head=V(0,120,0),mouth=V(0,110,10),arm={})
HERO=dict(root=(0,76,0),pel=(10,0,0),che=(-16,-6,4),hea=(-12,-8,-4),Rh=(-26,72,20),Lh=(34,164,16),Rel=(-1,-.3,-.3),Lel=(1,.1,-.4),Rf=(.8,-.2,.2),Lf=(.1,1,.1),Lp=(-.2,0,1),Rk='fist',Lk='fist',Ra=(-20,9,8),La=(18,9,-8),face=dict(open=.8,mouth='grins',brow=(-.8,.8)))
def pb4_11(k): return keys(k,[(0,P(HERO,root=(0,96,0),Rh=(-50,150,0),Lh=(50,170,0))),(6,P(HERO,root=(0,66,0)),'in'),(11,P(HERO,root=(0,80,0)),'out'),(15,HERO,'io'),(44,HERO),(48,P(HERO,face=dict(open=1.,mouth='grins',brow=(1.,1.2),look=(.8,.9)))),(58,P(HERO,hea=(16,-18,6),face=dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(.8,.9))),'io'),(72,P(HERO,hea=(16,-18,6),face=dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(.8,.9)))),(84,P(HERO,Lh=(20,104,30),Lk='open',Lf=(-.2,.7,.6),Lp=(-.2,.6,-.7),Rh=(-20,98,30),Rk='open',Rf=(.2,.7,.6),Rp=(.2,.6,-.7),hea=(0,16,0),che=(0,6,0),pel=(0,0,0),face=dict(open=1.,mouth='flat',brow=(1.4,1.4),look=(0,-1.))),'io'),(110,P(HERO,Lh=(20,104,30),Lk='open',Lf=(-.2,.7,.6),Lp=(-.2,.6,-.7),Rh=(-20,98,30),Rk='open',Rf=(.2,.7,.6),Rp=(.2,.6,-.7),hea=(0,12,0),che=(0,6,0),pel=(0,0,0),face=dict(open=1.,mouth='welle',brow=(1.6,1.6),look=(0,.1),schweiss=1)))])
@shot8('b4',138)
def b4_11(f):
    """he bites into nothing, and becomes himself"""
    if f<22:
        g=two(f); cam=Cam((0,118,118),(0,113,0),34); m=Mod(); by=keys(g,[(0,0),(8,1,'io'),(12,1),(15,.4,'snap')]); fc=dict(open=.7,mouth='grit',brow=(-1.2,.6)) if g<6 else dict(open=.6,mouth='bite',mh=1.4,brow=(-1.2,.6)) if g<14 else dict(open=.1,mouth='grit',brow=(-1.4,.2)); boy(dict(root=(0,72,0),tin=0,hea=(0,-8+12*by,0),Rh=tuple(V(-24,80,20)*(1-by)+V(-7,101,26)*by),Rf=(.5,.6,.3),Rp=(.6,-.2,-.7),Rk='pinch',Lh=(24,70,14),face=fc),m); return grade(show(hot(g,('#fff6e0','#f6e0b0','#e8c890'),spin=.4),m,cam,LW(ground=None,lw=6.)))
    k=f-22; g=two(k); cols=('#fff3d0','#f2a23c','#7a2f4a')
    cam=Cam((-40,40,250),(2,100,0),48,roll=-7)
    if g<14:
        im=hot(g,cols,spin=3.); fx=Fx(); c0=cam.pr(V(0,60,0))[0]; m=Mod()
        boy(dict(CROUCH,tin=0) if g<4 else dict(CROUCH,tin=0,root=(0,76 if g<6 else 86,0),pel=(0,-8,0),che=(0,-18,0),hea=(0,-24,0),Rh=(-44,150,0),Lh=(44,150,0),Rf=(-.4,.8,.2),Lf=(.4,.8,.2),Rk='open',Lk='open') if g<8 else pb4_11(0),m); sq=(1.,1.) if g<8 else (1.35,.62) if g<10 else (.74,1.32) if g<12 else (1.12,.92); cel,T,O=draw(m,cam,LS(ground=None),lines=False); y0=cam.pr(V(0,0,0))[0][1]; cel=cv2.warpAffine(cel,np.float32([[sq[0],0,c0[0]*(1-sq[0])],[0,sq[1],y0*(1-sq[1])]]),(W,H)); rays(fx,c0[0],c0[1]-60,g,34,380,1700,cols[0],(4,18),a=190); im=lay(im,fx); im=over(im,sil(cel,'#fffdf0',(cols[1],5))); return grade(im,((g//2%2*2-1)*6,(g//4%2*2-1)*4))
    k=g-14; c3=Cam((-46,56,280),(2,100,0),41,roll=-6); im=un(street,c3); m=Mod(); boy(pb4_11(k),m); im=show(im,m,c3,LW(ground=0.)); fx=Fx(); c0=c3.pr(V(0,80,0))[0]
    if k<4: star(fx,c0[0],c0[1],(700,560,300)[k//2],seed=k,n=15,cols=((cols[1],1.),(cols[0],.72),('#fffdf0',.44)))
    if k<12: rays(fx,c0[0],c0[1],g,26,420,1700,'#f2a23c',(3,12),a=170)
    if 20<=k<27: c=c3.pr(V(34,176,16))[0]; glint(fx,c,90*(1-abs(k-23)/4.))
    if 60<=k<78: t=(k-60)/18.; c=c3.pr(V(34,170,16))[0]; fx.poly(ell_(c[0]+30*math.sin(t*9),c[1]+430*t*t,9,9,9),INK); fx.poly(ell_(c[0]+30*math.sin(t*9),c[1]+430*t*t,6,6,9),'#ffd45a')
    fin=lay(im,fx)
    if k==0: w=np.full_like(fin,255); w[:]=col3(cols[0]); fin=cv2.addWeighted(fin,.3,w,.7,0)
    return grade(fin,shake(k,0,16,12,4))

@shot8('b5',72)
def b5_11(f):
    """well, it was worth a try"""
    g=two(f); cam=Cam((-60,60,230),(30,150,-120),50,roll=-3); im=un(street,cam); tl=keys(g,[(0,0),(6,0),(14,20,'io'),(34,20),(40,0,'io')]); op=keys(g,[(40,.1),(50,1.,'io')]) if g>=40 else 0; wi=g/6.; fc=dict(open=1. if not(18<=g<21 or 25<=g<28) else 0.,mh=1,mw=8,smile=0.,look=(-.5,-.7),brow=0) if g<40 else dict(mw=18*op*(1+.04*math.sin(g)),mh=21*op*(1+.04*math.sin(g)),look=(-.4,-.8),g=g,suck=('#f2a23c','#fff3d0','#2f8f86','#e8dcc8'))
    m=Mod(); hollow(hp(dict(root=(0,112,0),k=1.7,fat=1.1+.12*op,R=(0,6*op,tl),lean=8*op,Rh=(-110,66+10*op,40),Lh=(110,66+10*op,40),Ra=(-40,0,6),La=(40,0,6),face=fc),70,-150,-20),m); im=show(im,m,cam,LW(ground=None,lw=5.4)); m=Mod(); wd=V(0,0,0) if g<42 else V(60,20,-130)
    e=E_('io',(g-44)/8.) if g>=44 else 0; p=stand(g,-46-26*E_('in',(g-60)/12.)*(g>=60)*6,36,20,hea=(keys(g,[(0,30),(44,30),(56,30)]),-8,0),root=(0,72-6*e,0),che=(20*e,-8*e,0),Rh=tuple(V(-24,74,14)*(1-e)+V(-50,96,20)*e),Lh=tuple(V(24,74,14)*(1-e)+V(46,100,10)*e),Rk='open',Lk='open',face=dict(open=.9,mouth='flat',brow=(.6,1.2),look=(.4,.8)) if g<44 else dict(open=1.,wide=1.,pin=1,mouth='welle',brow=(1.8,1.8),schweiss=1)); 
    a0=anchor(p); tail=[tuple(V(a0)+V(12*i*(.2+.8*e),-12*i*(1-e)+6*e*i+5*e*math.sin(g*.9-i*1.2),-9*i*e)) for i in range(7)]; boy(dict(p,tail=np.array(tail)),m); im=show(im,m,cam,LW(ground=0.,lw=5.4)); fx=Fx()
    if g>=46: c=cam.pr(V(70,150+59*1.7-30,-70))[0]; q=cam.pr(V(-30,90,36))[0]; stream(fx,(q[0]+30,q[1],60,150),c,('#2f8f86','#e8dcc8','#f2a23c'),g,6,16,3,70)
    return grade(lay(im,fx),shake(f,44,3,28,5) if f>=44 else (0,0))
def runback(g,x,z,per=10,fc=None): return place(dict(big(runc(g,per),1.),tin=0,face=fc or dict(open=1.,wide=1.,mouth='schrei',brow=(1.6,1.6))) if 0 else dict(runc(g,per),tin=0,face=fc or dict(open=1.,wide=.9,mouth='schrei',brow=(1.6,1.6))),x,z,0)
@shot8('b6',92)
def b6_11(f):
    """the road goes white behind him"""
    g=f if f>66 else two(f); cam=Cam((60,46,430),(-10,86,-200),54,roll=3); im=bgk('b6c',street,cam); z=keys(g,[(0,-1250),(66,120),(84,420)]); x=-20-30*math.sin(g*.06); c=cam.pr(V(0,120,-2200))[0]; q=cam.pr(V(x,0,z))[0] if z<400 else (0,2000); d_=float(np.hypot(*(V2(cam.pr(V(x,40,z))[0])-V2(c)))) if z<330 else 900; r=max(90,.62*d_) if g<54 else max(.62*d_,keys(g,[(54,300),(62,700,'in'),(76,2300,'in')]))
    A=im; M_=blobmask(c[0],c[1]+20,r,1,g*3,0,1.4,.13); im=two_(bgk('b6u',lambda c_:un(street,c_),cam),A,M_); fx=Fx()
    for i in range(16):
        a=i/16*6.283+.2*math.sin(i*4.); R0=r*(1.+.16*math.sin(i*2.7+g*.5)); p0=V2(c)+R0*np.array([math.cos(a),math.sin(a)*.96]); p1=V2(c)+R0*.45*np.array([math.cos(a+.35),math.sin(a+.35)*.96]); pm=V2(c)+R0*.74*np.array([math.cos(a+.3+.1*math.sin(g*.7+i)),math.sin(a+.3)*.96]); ribbon_(fx,[tuple(p0),tuple(pm),tuple(p1)],12+r*.045,STREETC[i%7])
    im=lay(im,fx); m=Mod(); b=abs(math.sin(g*.28))*14; hollow(dict(root=(0,60*1.9+b,-1900),k=1.9,Rh=(-140,170+16*math.sin(g*.3),-1860),Lh=(140,170-16*math.sin(g*.3),-1860),Ra=(-42,0,-1900),La=(42,0,-1900),face=dict(mw=19,mh=23,pull=0)),m); im=show(im,m,cam,LW(ground=None,lw=5.))
    if z<415: m=Mod(); boy(dict(runback(g,x,z)),m); im=show(im,m,cam,LS(ground=0.,lw=4.8))
    return grade(im,shake(f,0,5,92,4))
def wscene(cam,g,A,k='w'):
    im=pair(cam)
    def fr(m): h=atw(-1,A['Rh']) if 'spoon' in A else None; 
    return twoh(im,cam,{k:v for k,v in A.items() if k!='spoon'},None,LE(lw=5.4),None)
def gwave(g):
    """she waves, very small"""
    a=math.sin(g*.42); up=E_('out',(g-16)/8.) if g>=16 else 0; return dict(y=16,lean=8,hd=(keys(g,[(0,(0,2,0)),(10,(0,2,0)),(18,(4,16,4),'io')])),Rh=tuple(V(-22,30,20)*(1-up)+V(-34+7*a,72,26)*up),Rf=(.22*a,1,.1) if up>.4 else (.1,-.6,.7),Rp=(0,0,1),Rk='open',Lh=(24,28,24),Lk='relax',slide=0,face=dict(smile=1. if g>=18 else .2,lens=1))
@shot8('b7',128)
def b7_11(f):
    """home. she waves"""
    g=two(f); cam=Cam((8,280,-88),(-330,285,-100),26,roll=-1.5); t0=60; h=min(g,82); A=wscene(cam,g,gwave(h)); fx=Fx(); im=A
    if g>=t0:
        x=keys(g,[(t0,-200),(82,1180,'io'),(96,2300,'io')]); B=un(wscene,cam,g,gwave(h)); im=two_(B,A,sweep(x,.16,2,g,40))
        if g<98: [stream(fx,(x+120,H*y,150,170),(-300,300+300*i),('#8c4f86','#c98a5a','#f2b03c','#c42a48','#5ab0a8'),g,5,34,20+i,120) for i,y in enumerate((.3,.7))]
    return grade(lay(im,fx),shake(f,t0,5,30,2) if t0<=f<92 else (0,0))
def front_house(cam): return un(pair,cam)
@shot8('b8',96)
def b8_11(f):
    """the only thing in the picture"""
    u=1.; g=two(f); cam=Cam((120-20*u,120+16*u,420+60*u),(-150,190,-120),50,roll=0); im=un(lambda c:twoh(pair(c),c,gwave(82),None,LE(lw=4.6)),cam); m=Mod(); k_=E_('io',(g-20)/20.) if g>=20 else 0; p=dict(place(dict(root=(0,72-3*k_,0),tin=0,che=(0,6*k_,0),hea=(0,-24+44*k_,0),Rh=(-22+2*k_,74-4*k_,10),Lh=(22-2*k_,74-4*k_,10),Rk='relax',Lk='relax',face=dict(open=.8,mouth='flat')),-150,10,190)); boy(p,m); return grade(show(im,m,cam,LW(ground=0.,lw=5.)),vig=.2)
@shot8('b9',96)
def b9_11(f):
    """all right then"""
    g=two(f); cam=Cam((-6,114,108),(0,113,0),34); im=np.full((H,W,3),(246,241,230),np.uint8); a=keys(g,[(0,0),(26,0),(40,1,'io')]); b=keys(g,[(48,0),(56,1,'io'),(66,1),(74,0,'io')]) if g>=48 else 0; fc=dict(open=.62,mouth='welle',brow=(1.6,1.6),look=(0,-1.)) if g<18 else dict(open=.05,mouth='flat',brow=(1.2,1.2)) if g<28 else dict(open=.8,mouth='flat',brow=(.4,.8),look=(0,-.2)) if g<44 else dict(open=.7,mouth='flat',brow=(-1.2,.5)) if g<74 else dict(open=.66,mouth='smirk',brow=(-1.6,.6))
    p=dict(root=(0,72-3*(1-a),0),tin=0,hea=(keys(g,[(0,10),(28,6,'io'),(40,0,'io')]),18*(1-a)-4*a,0),che=(0,6*(1-a),0),Rh=tuple(V(-24,70,14)*(1-b)+V(-13,96,22)*b),Lh=tuple(V(24,70,14)*(1-b)+V(13,96,22)*b),Rf=(.6,.5,.3),Lf=(-.6,.5,.3),Rp=(.6,-.2,-.7),Lp=(-.6,-.2,-.7),Rk='fist',Lk='fist',face=fc); m=Mod(); boy(p,m); return grade(show(im,m,cam,LW(ground=None,lw=6.4)),vig=.2)
# ================================================================= as himself
@shot8('c1',88)
def c1_11(f):
    """small, but in colour"""
    g=two(f); u=.5; cam=Cam((-40+20*u,70+10*u,820),(0+10*u,170,-60),44,roll=0); im=un(street,cam); m=Mod(); bl=1. if not(50<=g<53) else 0.; hollow(hp(dict(root=(0,176+3*math.sin(g*.25),0),k=2.8,fat=1.14,R=(0,keys(g,[(0,0),(30,0),(46,10,'io')]),0),Rh=(-176,110,50),Lh=(176,110,50),Ra=(-64,0,10),La=(64,0,10),face=dict(open=bl,mh=1,mw=9,smile=-.1,look=(-.8,-.6))),130,-120,-40),m); im=show(im,m,cam,LW(ground=None,lw=5.4)); m=Mod(); t=min(g,60); x=-430+t*4.2
    p=place(dict(walk(t,20),tin=0,face=dict(open=.7,mouth='flat',brow=(-1.2,.4))),x,60,88) if g<60 else stand(g,x,60,70,root=(0,70,0),pel=(14,0,0),che=(10,4,0),hea=(0,-18,0),Rh=(-24,92,26),Lh=(26,84,20),Rk='fist',Lk='fist',Ra=(-16,9,-12),La=(16,9,12),face=dict(open=.7,mouth='flat',brow=(-1.4,.4)))
    a0=anchor(p); tail=np.array([V(a0)+V(-12*i*.95,-3*i+4*math.sin(g*.5-i*.9),2*i) for i in range(8)]); boy(dict(p,tail=tail),m); return grade(show(im,m,cam,LW(ground=0.,lw=4.6)),vig=.2)

SHAD=np.array((.60,.52,.76),np.float32)
def wallshadow(im,fig,cam,at,k=1.6,dx=0,dy=0,a=1.):
    """on the wall behind him: what he has been"""
    m=Mod(); fig(m); cel,T,O=draw(m,cam,LS(ground=None),lines=False); M_=np.float32([[k,0,at[0]*(1-k)+dx],[0,k,at[1]*(1-k)+dy]]); s_=cv2.GaussianBlur(cv2.warpAffine(cel[...,3],M_,(W,H)),(0,0),1.4)[...,None]/255.*a; return (im*(1-s_*(1-SHAD))).astype(np.uint8)
WALLC=lambda y=92,fov=42,z=-300,x=400:Cam((x,y,z),(-520,y+80,z),fov)
def wallbg(cam,k): return bgk(k,lambda c:un(street,c),cam).copy()
def boyr(m,p,spin,o):
    i0=m.snap(); boy(p,m); turn9(m,i0,spin,o)
@shot8('c2',60)
def c2_11(f):
    """he was a chilli once"""
    g=two(f) if not 14<=f<30 else f; cam=WALLC(); im=wallbg(cam,'wl'); Y=keys(g,[(10,0),(18,96,'out'),(26,104,'io'),(36,26,'in')]); Z=-300+keys(g,[(0,40),(10,40),(36,-46,'io')])
    ch=lambda m:chilli(cplace(dict(HP,root=(0,84,0)),0,-300,90),m) if g>=12 else boy(place(dict(CROUCH,tin=0),0,-300,90),m)
    c0=cam.pr(V(0,0,Z))[0]; b0=cam.pr(V(0,0,-300))[0]
    im=wallshadow(im,ch,cam,(b0[0],b0[1]),1.28,(c0[0]-b0[0])*1.1+120,-Y*2.2-40)
    hy=keys(g,[(0,330),(12,300,'io'),(17,14,'in'),(60,14)]); m=Mod(); k=2.4; wr=V(-60,hy+20,-250); u=nz(V(.0,-.05,1)) if 0 else nz(V(0,-.12 if g<17 else -.02,1)); g9=m.grp(); el=V(-60,hy+130 if g<17 else 120,-620); m.cone(el,wr,32,30,HOL,'arm','a',g9,10); F=frame(u,(0,1,0) if 0 else (1,0,0)); m.ell(wr+u*24,F,(42,44,26),HOL,'arm','a',g9,10); [m.cone(wr+u*40+F[:,0]*i*24,wr+u*(82)+F[:,0]*i*32,16,13,HOL,'arm','a',g9,8) for i in(-1,0,1)]; im=show(im,m,cam,LW(ground=0.,lw=5.4,l=(.5,.7,.3)))
    p=place(dict(CROUCH,tin=0,face=dict(open=.9,mouth='grit',brow=(-1.4,.6))),0,Z,90) if g<11 else place(dict(root=(0,84+Y,0),pel=(-10,0,0),che=(-20,-6,0),hea=(0,-10,0),Rh=(-52,134+Y,16),Lh=(50,150+Y,10),Rf=(-.4,.9,.2),Lf=(.3,1,.1),Rk='open',Lk='open',Ra=(-30,34+Y,10),La=(28,18+Y,-10),tin=0,face=dict(open=.9,mouth='grins',brow=(-1.2,.8))),0,Z,90) if g<34 else place(dict(CROUCH,tin=0,root=(0,44+34,0),Rh=(-20,70,30),Lh=(20,96,30),Ra=(-14,44,10),La=(14,44,-8),face=dict(open=.7,mouth='smirk',brow=(-1.2,.6))),-20,Z,90 if g<48 else 60)
    m=Mod(); boy(p,m); im=show(im,m,cam,LW(ground=None,lw=5.)); fx=Fx()
    if 17<=g<24: [fx.ink(np.array([(c[0]+math.cos(a)*(90+60*t),c[1]+math.sin(a)*(30+30*t)) for t in np.linspace(0,1+(g-17)*.2,8)]),np.sin(np.linspace(0,math.pi,8))*12+1) for c in(cam.pr(V(-40,0,-170))[0],) for a in np.linspace(-3.0,-.1,8)]
    return grade(lay(im,fx),shake(f,17,14,12,2),vig=.2)
@shot8('c3',56)
def c3_11(f):
    """and an egg"""
    g=f; cam=WALLC(60,44); im=wallbg(cam,'wl3'); Z=keys(g,[(0,-20),(7,-60,'in'),(38,-540,'io'),(48,-572,'out')]); a=keys(g,[(6,0),(44,-1080,'io')]); c0=cam.pr(V(0,0,Z))[0]; b0=cam.pr(V(0,0,-300))[0]; im=wallshadow(im,lambda m:egg(dict(root=(0,48,-300),rot=(90,0,a*.7),Ra=(0,30,-290),La=(0,30,-310),Rh=(0,50,-262),Lh=(0,50,-338)),m),cam,(b0[0],b0[1]),1.7,(c0[0]-b0[0])*1.12+110,-30)
    def legs_(im):
        m=Mod(); w=math.sin(g*.3)*5; 
        for s in(-1,1): z=-330+s*150; gl=m.grp(); m.cone((-40,330,z-s*30),(-40+w*s,40,z),70,58,HOL,'leg%d'%s,'l',gl,12); m.ell((-14+w*s,24,z),rot(90),(58,28,72),HOL,'leg%d'%s,'l',gl,14)
        gb=m.grp(); m.ell((-60,430,-330),np.eye(3),(160,170,240),HOL,'bel','b',gb,0); im=show(im,m,cam,LW(ground=0.,lw=5.4,l=(.5,.7,.3)))
        return im
    if g>=44: im=legs_(im)
    m=Mod()
    if 7<=g<44:
        h=26+abs(math.sin(a/57.3*.5))*10; boyr(m,dict(root=(0,h,0),pel=(0,30,0),che=(0,70,0),hea=(0,50,0),Rh=(-14,h+4,40),Lh=(14,h+4,40),Rk='fist',Lk='fist',Ra=(-9,h-6,30),La=(9,h-6,30),Rkn=(-.1,1,.4),Lkn=(.1,1,.4),tin=0,face=dict(open=.1,mouth='grit',brow=(-1.4,.4))),rot(180)@rot(0,-a,0),V(0,h+14,14)); shift(m,(0,0,0),(-150,0,Z-14))
    elif g<7: boy(place(dict(SKID,tin=0,root=(0,60-4*g*.5,0),face=dict(open=.8,mouth='grit',brow=(-1.4,.5))),-150,Z,150),m)
    else: boy(place(dict(CROUCH,tin=0,root=(0,50,0),Rh=(-40,40,30),Lh=(30,96,-20),Rk='open',Lk='fist',Ra=(-26,9,26),La=(24,9,-20),face=dict(open=.8,mouth='grins',brow=(-1.2,.6))),-150*(1-min(1,(g-44)/6.)),Z,70),m)
    im=show(im,m,cam,LW(ground=0.,lw=5.,l=(.5,.7,.3)))
    if g<44: im=legs_(im)
    fx=Fx()
    if 10<=g<44: [fx.ink(np.array([(c0[0]-(0+90*t+40*i)*(-1),c0[1]-40-60*i+6*math.sin(t*5+g)) for t in np.linspace(0,1,10)]),np.sin(np.linspace(0,math.pi,10))*4+.4,INK,150) for i in range(3)]
    return grade(lay(im,fx),vig=.2)
@shot8('c4',116)
